"""Tests for respond.yml: the parsed document, the conditions of its steps, and its scripts as bash.
What only Linux can do is skipped elsewhere. Run: python -m pytest scripts/test_respond_workflow.py"""

import functools
import json
import os
import re
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import poll_replies as pr  # noqa: E402

linux = pytest.mark.skipif(sys.platform != "linux", reason="runs a step as bash")
WORKFLOWS = HERE.parent / ".github/workflows"
ACTORS = ["github-actions[bot]", "Bot-MArley"]
CHECKOUT = "actions/checkout@9c091bb21b7c1c1d1991bb908d89e4e9dddfe3e0"
UPLOAD = "actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9"
DOWNLOAD = "actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333"
ARTIFACT = "respond-${{ inputs.request_id }}-${{ inputs.attempt }}"
DIRS = {"BOT_BOX": "${{ github.workspace }}/box", "BOT_HOME": "/home/runner/bot-home", "BOT_OUT": "/home/runner/bot-out",
        "BOT_LOGS": "/home/runner/bot-logs"}
INPUTS = {"REPO": "repo", "PR": "pr", "REQUEST_ID": "request_id", "ATTEMPT": "attempt", "LAST": "last", "REQUEST": "request"}
GIVEN = {name: "${{ inputs.%s }}" % value for name, value in INPUTS.items()}
CLEANING = "${{ always() && steps.sandbox.outcome == 'success' }}"
TOKEN_RUN = r"""[[ $COPILOT_GITHUB_TOKEN =~ ^github_pat_[A-Za-z0-9_]{36,}$ ]] || { echo '::error::the token is missing or not a fine-grained one'; exit 1; }
export GITHUB_WORKSPACE=$BOT_BOX
exec awf --allow-domains api.githubcopilot.com --image-tag "$IMAGE_TAG" --home "$BOT_HOME" --container-workdir "$BOT_BOX" \
  --agent-timeout 10 --max-ai-credits 150 --no-steering-budget --proxy-logs-dir "$BOT_LOGS/proxy" --audit-dir "$BOT_LOGS/audit" \
  --session-state-dir "$BOT_LOGS/session" --mount "$BOT_OUT:$BOT_OUT:rw" --env "BOT_OUT=$BOT_OUT" \
  -- python3 -I /opt/bot/sandbox_run.py respond > "$BOT_LOGS/stdout" 2> "$BOT_LOGS/stderr"
"""


@functools.cache
def parsed(name):
    return yaml.safe_load((WORKFLOWS / name).read_text(encoding="utf-8"))


def flow():
    return parsed("respond.yml")


def steps(job):
    return flow()["jobs"][job]["steps"]


def step(job, name):
    found, = [s for s in steps(job) if s["name"] == name]
    return found


def key(s):
    return s.get("id", s["name"])


def strings(value, path=()):
    """Every string of a parsed document, with where it is. A step's place is its name. A mapping's keys have the mapping's place."""
    if isinstance(value, dict):
        for k, v in value.items():
            yield path, str(k)
            yield from strings(v, (*path, str(k)))
    elif isinstance(value, list):
        for i, v in enumerate(value):
            yield from strings(v, (*path, v["name"] if isinstance(v, dict) and "name" in v else str(i)))
    elif isinstance(value, str):
        yield path, value


def places(pattern):
    """Where the document has it: ".../job/step/..." without the words jobs and steps."""
    return {"/".join(part for part in path if part not in ("jobs", "steps")) for path, text in strings(flow()) if re.search(pattern, text)}


# ---- the document ----

def test_the_top_of_the_document():
    assert set(flow()) == {"name", "run-name", True, "permissions", "concurrency", "defaults", "jobs"}
    assert flow()["permissions"] == {}
    assert flow()["defaults"] == {"run": {"shell": "bash"}}
    assert set(flow()["jobs"]) == {"write", "act"}


def test_the_run_names_itself_as_the_router_looks_for_it():
    assert flow()["run-name"] == "Respond ${{ inputs.request_id }} attempt ${{ inputs.attempt }}"
    title = re.sub(r"\$\{\{ inputs\.(\w+) \}\}", lambda m: {"request_id": "server-1-issue-2", "attempt": "3"}[m[1]], flow()["run-name"])
    assert pr.run_of("server-1-issue-2", 3, [{"display_title": title, "status": "in_progress"}]) == "in_progress"


def test_both_groups_are_per_pr_and_cancel_nothing():
    def group(name):
        return {"group": name + "-${{ inputs.repo }}-${{ inputs.pr }}", "cancel-in-progress": False, "queue": "max"}
    assert flow()["concurrency"] == group("respond")
    assert flow()["jobs"]["act"]["concurrency"] == group("post-review")
    assert parsed("post-review.yml")["concurrency"] == group("post-review")


def test_only_dispatches_start_it_and_the_repos_are_the_routers():
    assert set(flow()[True]) == {"workflow_dispatch"}
    given = flow()[True]["workflow_dispatch"]["inputs"]
    assert {name: value["type"] for name, value in given.items()} == {
        "repo": "choice", "pr": "number", "request_id": "string", "attempt": "string", "last": "boolean", "dry_run": "boolean", "request": "string"}
    assert all(value["required"] is True and set(value) <= {"description", "required", "type", "options"} for value in given.values())
    assert given["repo"]["options"] == pr.REPOS == parsed("post-review.yml")[True]["workflow_dispatch"]["inputs"]["repo"]["options"]


def dispatched(monkeypatch, **more):
    """The inputs start() sends."""
    sent = []
    monkeypatch.setattr(pr, "api", lambda method, path, token, body: sent.append((path, body)) or {})
    monkeypatch.setattr(pr, "DRY", False)
    monkeypatch.setenv("GITHUB_REPOSITORY", "music-assistant/pr-triage")
    request = {"repo": "server", "pr": 1234, "action": "reply", "head_sha": "a" * 40, "requested_by": "alice", "attempt": 1, "tries": 0,
               "comments": [{"kind": "issue", "id": 99, "by": "alice", "thread": None}], **more}
    assert pr.start(request, False, "token")
    (path, body), = sent
    assert path.endswith("/workflows/respond.yml/dispatches") and body["ref"] == "main"
    return body["inputs"]


def test_the_inputs_are_those_the_router_sends(monkeypatch):
    assert set(dispatched(monkeypatch)) == set(flow()[True]["workflow_dispatch"]["inputs"])


def test_the_permissions_are_exactly_these():
    assert flow()["jobs"]["write"]["permissions"] == {"contents": "read"}
    assert flow()["jobs"]["act"]["permissions"] == {"contents": "write", "actions": "write"}


def test_the_jobs_have_nothing_unknown():
    write, act = flow()["jobs"]["write"], flow()["jobs"]["act"]
    assert set(write) == {"name", "runs-on", "timeout-minutes", "permissions", "env", "steps"}
    assert set(act) == {"name", "needs", "if", "runs-on", "timeout-minutes", "permissions", "concurrency", "steps"}
    assert write["runs-on"] == act["runs-on"] == "ubuntu-latest"
    assert (write["timeout-minutes"], act["timeout-minutes"], act["needs"]) == (30, 5, "write")
    # Each of its own, beside the others
    assert write["env"] == {**DIRS, "GATHERED": "/home/runner/bot-gathered.json", "BOT_ANSWER": "/home/runner/bot-answer"}


ORDER = {
    "write": [("check", None), ("checkout", CHECKOUT), ("sandbox", "./.github/actions/sandbox"), ("folders", None), ("gather", None),
              ("remove", None), ("write", None), ("after", None), ("wipe", None), ("deep", None), ("search", None), ("copy", None),
              ("answer", None), ("upload", UPLOAD), ("Say what happened", None), ("Remove what the sandbox wrote", None)],
    "act": [("Get what was written", DOWNLOAD), ("Check out the scripts", CHECKOUT), ("Post and save", None)],
}


@pytest.mark.parametrize("job", ORDER)
def test_the_steps_and_their_order(job):
    assert [(key(s), s.get("uses")) for s in steps(job)] == ORDER[job]
    for s in steps(job):
        assert set(s) <= {"name", "id", "if", "uses", "with", "env", "run", "timeout-minutes", "continue-on-error"}
        assert ("run" in s) != ("uses" in s)


@pytest.mark.parametrize("name", ["respond.yml", "post-review.yml"])
def test_every_use_is_pinned(name):
    uses = [text for path, text in strings(parsed(name)) if path and path[-1] == "uses"]
    assert uses and all(u == "./.github/actions/sandbox" or re.fullmatch(r"[\w-]+/[\w-]+@[0-9a-f]{40}", u) for u in uses)


@pytest.mark.parametrize("job", ORDER)
def test_every_step_has_a_limit(job):
    assert all(type(s["timeout-minutes"]) is int and 0 < s["timeout-minutes"] <= 12 for s in steps(job))


def test_the_jobs_limit_never_cuts_the_model_off():
    limits = [s["timeout-minutes"] for s in steps("write")]
    assert sum(limits[:[key(s) for s in steps("write")].index("write") + 1]) <= 30
    assert sum(s["timeout-minutes"] for s in steps("act")) <= 5


def test_only_the_token_step_and_the_download_may_fail():
    assert [key(s) for job in ORDER for s in steps(job) if "continue-on-error" in s] == ["write", "Get what was written"]


# ---- secrets, tokens, inputs ----

def test_the_secrets_are_where_they_belong_and_nowhere_else():
    assert places(r"(?i)secrets") == {
        "write/Write the answer/env/COPILOT_GITHUB_TOKEN", "act/Post and save/env/BOT_TOKEN", "act/Post and save/env/ALARM_WEBHOOK_URL"}
    assert step("write", "Write the answer")["env"]["COPILOT_GITHUB_TOKEN"] == "${{ secrets.COPILOT_GITHUB_TOKEN }}"
    assert step("act", "Post and save")["env"]["BOT_TOKEN"] == "${{ secrets.BOT_GITHUB_TOKEN }}"
    assert step("act", "Post and save")["env"]["ALARM_WEBHOOK_URL"] == "${{ secrets.ALARM_WEBHOOK_URL }}"


def test_the_jobs_own_token_is_where_it_belongs_and_nowhere_else():
    assert places(r"(?i)github\s*\.\s*token|github\s*\[|toJSON") == {"write/Gather what the writer reads/env/READ_TOKEN", "act/Post and save/env/STATE_TOKEN"}


def test_no_run_has_an_expression():
    assert not [path for path, text in strings(flow()) if path and path[-1] == "run" and "${{" in text]


def test_inputs_are_only_where_these_say():
    found = {("/".join(part for part in path if part not in ("jobs", "steps")), i)
             for path, text in strings(flow()) for i in re.findall(r"inputs\s*(?:\.\s*(\w+)|\W)", text) if path[:1] != ("True",)}
    env = {(f"{step}/env/{name}", value) for step in ("write/Check the dispatch", "write/Gather what the writer reads", "act/Post and save")
           for name, value in INPUTS.items()}
    names = {("run-name", "request_id"), ("run-name", "attempt"), ("concurrency/group", "repo"), ("concurrency/group", "pr"),
             ("act/concurrency/group", "repo"), ("act/concurrency/group", "pr"),
             ("write/Hand over the answer/with/name", "request_id"), ("write/Hand over the answer/with/name", "attempt"),
             ("act/Get what was written/with/name", "request_id"), ("act/Get what was written/with/name", "attempt")}
    assert found == env | names | {("write/Check the dispatch/env/DRY_RUN", "dry_run"), ("act/Post and save/env/ONLY_DRAFT", "dry_run")}
    assert not places(r"github\s*\.\s*event")


# ---- the steps ----

def test_the_check_reads_every_input():
    assert step("write", "Check the dispatch")["env"] == {**GIVEN, "DRY_RUN": "${{ inputs.dry_run }}"}


@pytest.mark.parametrize("job, paths", [("write", ["/scripts/", "/.github/actions/", "/.github/prompts/", "/CLAUDE.md"]), ("act", ["/scripts/", "/CLAUDE.md"])])
def test_the_checkouts(job, paths):
    given, = [s["with"] for s in steps(job) if s.get("uses") == CHECKOUT]
    # No ref and no repository: the commit of the dispatch, which is on main
    assert {**given, "sparse-checkout": given["sparse-checkout"].split()} == {
        "persist-credentials": False, "sparse-checkout-cone-mode": False, "sparse-checkout": paths}


def test_the_sandbox_gets_nothing():
    assert set(step("write", "Install the sandbox")) == {"name", "id", "timeout-minutes", "uses"}


def test_gathering():
    s = step("write", "Gather what the writer reads")
    assert s["run"].strip() == "python3 -I scripts/respond_gather.py"
    assert s["env"] == {**GIVEN, "READ_TOKEN": "${{ github.token }}", "WRITER_MODEL": "${{ vars.WRITER_MODEL }}"}


def test_the_token_step_is_the_reviewed_one():
    assert step("write", "Write the answer") == {
        "name": "Write the answer", "id": "write", "if": "steps.gather.outputs.write == 'true'", "continue-on-error": True, "timeout-minutes": 12,
        "env": {"IMAGE_TAG": "${{ steps.sandbox.outputs.image-tag }}", "COPILOT_GITHUB_TOKEN": "${{ secrets.COPILOT_GITHUB_TOKEN }}"},
        "run": TOKEN_RUN}


def test_the_token_step_runs_nothing_but_awf():
    run = step("write", "Write the answer")["run"].replace("\\\n", " ").strip().split("\n")
    assert len(run) == 3 and run[0].startswith("[[ ") and run[1].startswith("export ") and run[2].startswith("exec awf ")
    assert not re.search(r"[;&|`]|\$\(|<", run[2][:run[2].index(" > ")]) and run[2].endswith('> "$BOT_LOGS/stdout" 2> "$BOT_LOGS/stderr"')


@pytest.mark.parametrize("name, run", [
    ("Search what the writer left", 'echo "at=$EPOCHSECONDS" >> "$GITHUB_OUTPUT"\nbash /opt/bot/sandbox_after.sh'),
    ("Wipe Docker's storage", 'sudo "GITHUB_ACTIONS=$GITHUB_ACTIONS" "RUNNER_ENVIRONMENT=$RUNNER_ENVIRONMENT" bash /opt/bot/wipe.sh'),
    ("Nothing may be left in Docker's folders", "sudo python3 -I /opt/bot/sandbox_check.py deep-after"),
    ("Nothing may be left", 'sudo python3 -I /opt/bot/sandbox_check.py search /tmp /var/lib/docker/containers "$BOT_HOME" "$BOT_OUT" "$BOT_LOGS" "$BOT_BOX"')])
def test_the_cleaning_is_the_reviewed_one(name, run):
    s = step("write", name)
    assert s["run"].strip() == run and s["if"] == CLEANING and "env" not in s


def test_token_shaped_files_go_before_there_is_a_token():
    s = step("write", "Remove token-shaped files")
    assert s["run"].strip().split("\n") == ['python3 -I /opt/bot/sandbox_check.py remove "$BOT_BOX"', 'echo "at=$EPOCHSECONDS" >> "$GITHUB_OUTPUT"']
    assert s["if"] == "steps.gather.outputs.write == 'true'" and "env" not in s


def test_the_artifact():
    s = step("write", "Hand over the answer")
    assert s["with"] == {"name": ARTIFACT, "path": "/home/runner/bot-answer", "retention-days": 1, "if-no-files-found": "error"}
    assert s["with"]["path"] == flow()["jobs"]["write"]["env"]["BOT_ANSWER"] and "env" not in s
    users = {s["name"] for s in steps("write") if "BOT_ANSWER" in s.get("run", "")}
    assert users == {"Copy the two files", "Search what is handed over", "Say what happened", "Remove what the sandbox wrote"}


def test_what_is_handed_over_is_searched_right_before():
    s = step("write", "Search what is handed over")
    assert s["run"].strip() == 'python3 -I /opt/bot/sandbox_check.py search "$BOT_ANSWER"' and "env" not in s
    assert s["if"] == "steps.copy.outcome == 'success'"
    names = [key(s) for s in steps("write")]
    assert names[names.index("copy"):][:3] == ["copy", "answer", "upload"]


def test_nothing_of_the_checkout_is_in_the_box():
    """It's awf's whole workspace. The folder is made after the checkout, and fails if it's there, so it starts empty."""
    names = [key(s) for s in steps("write")]
    assert names.index("checkout") < names.index("sandbox") < names.index("folders") < names.index("gather")
    where = step("write", "Check out the scripts")["with"]
    assert "path" not in where and not any(line.startswith("/box") for line in where["sparse-checkout"].split())
    # What is handed over is neither in the workspace, which holds the box, nor in /tmp
    env = flow()["jobs"]["write"]["env"]
    assert env["GATHERED"].startswith("/home/runner/bot-") and env["BOT_ANSWER"].startswith("/home/runner/bot-")


def test_the_act_job():
    download, checkout, act = steps("act")
    assert download["with"] == {"name": ARTIFACT, "path": "/home/runner/bot-answer"} and download["continue-on-error"] is True
    assert "env" not in download and "env" not in checkout
    assert act["run"].strip() == "python3 -I scripts/respond_act.py"
    # Without DRY_RUN, which is the poller's own
    assert act["env"] == {**GIVEN, "ONLY_DRAFT": "${{ inputs.dry_run }}", "GATHERED": "/home/runner/bot-answer/gathered.json",
                          "RESULT": "/home/runner/bot-answer/result.json", "BOT_TOKEN": "${{ secrets.BOT_GITHUB_TOKEN }}", "STATE_TOKEN": "${{ github.token }}",
                          "ALARM_WEBHOOK_URL": "${{ secrets.ALARM_WEBHOOK_URL }}"}


def test_only_this_is_removed_at_the_end():
    s = steps("write")[-1]
    assert s["if"] == "always()" and "env" not in s
    assert s["run"].strip() == 'sudo rm -rf "$BOT_BOX" "$BOT_HOME" "$BOT_OUT" "$BOT_LOGS" "$GATHERED" "$BOT_ANSWER" /tmp/gh-aw "$RUNNER_TEMP/copilot.tgz"'


# ---- the conditions ----

STATUS = r"\b(always|success|failure|cancelled)\(\)"


def evaluate(text, values, ok, cancelled):
    """An `if:` of GitHub's: &&, ||, !, ==, !=, strings, dotted names, the four status functions, contains and fromJSON. Anything
    else is an error, so eval gets only these, from our own file. Names that aren't there are ''. Without a status function
    success() comes first, as on GitHub."""
    text = str(text).strip()
    if text.startswith("${{"):
        assert text.endswith("}}") and text.count("${{") == 1
        text = text[3:-2].strip()
    text = text or "success()"
    if not re.search(STATUS, text):
        text = f"success() && ({text})"
    known = {"always": lambda: True, "success": lambda: ok and not cancelled, "failure": lambda: not ok and not cancelled,
             "cancelled": lambda: cancelled, "contains": lambda where, what: str(what).lower() in [str(w).lower() for w in where], "fromJSON": json.loads}
    tokens = re.findall(r"'[^']*'|&&|\|\||==|!=|[!(),]|[\w.-]+|\S", text)
    python = []
    for i, token in enumerate(tokens):
        if token in ("&&", "||", "!"):
            python.append({"&&": "and", "||": "or", "!": "not"}[token])
        elif token[0] == "'" or token in ("==", "!=", "(", ")", ",") or token in known and tokens[i + 1:i + 2] == ["("]:
            python.append(token)
        elif re.fullmatch(r"[a-z][\w-]*(\.[\w-]+)+", token):
            python.append(repr(values.get(token, "")))
        else:
            raise ValueError(f"not understood: {token}")
    return bool(eval(" ".join(python), {"__builtins__": {}}, known))


@pytest.mark.parametrize("text, ok, cancelled, right", [
    ("", True, False, True), ("", False, False, False), ("", True, True, False), ("always()", False, True, True), ("a.b == 'x'", True, False, True),
    ("a.b == 'x'", False, False, False), ("${{ always() && a.b != 'x' }}", True, False, False), ("!cancelled()", False, False, True),
    ("failure()", False, False, True), ("always() && contains(fromJSON('[\"X\",\"y\"]'), a.b)", False, False, True),
    ("always() && (a.c == '' || a.b == 'z')", False, False, True)])
def test_the_evaluator(text, ok, cancelled, right):
    assert evaluate(text, {"a.b": "x"}, ok, cancelled) is right


def play(job, broken=(), write="true", cancelled=None):
    """Run a job's conditions: which step ended how, and whether the job is green. A step that's cancelled cancels the job."""
    values, ended, ok, stopped = {}, {}, True, False
    for s in steps(job):
        name = key(s)
        if not evaluate(s.get("if", ""), values, ok, stopped):
            outcome = "skipped"
        elif name == cancelled:
            outcome, stopped = "cancelled", True
        elif name in broken:
            outcome = "failure"
            ok = ok and s.get("continue-on-error") is True
        else:
            outcome = "success"
            if name == "gather":
                values["steps.gather.outputs.write"] = write
        values[f"steps.{name}.outcome"] = ended[name] = outcome
    return ended, ok and not stopped


NAMES = [name for name, _ in ORDER["write"]]
BEFORE = NAMES[:NAMES.index("write")]
CLEAN = ["after", "wipe", "deep", "search"]


def ran(ended, name):
    return ended[name] != "skipped"


def test_nothing_fails():
    ended, green = play("write")
    assert green and set(ended.values()) == {"success"}


def test_nothing_left_to_write():
    ended, green = play("write", write="false")
    assert green and {name for name, outcome in ended.items() if outcome == "skipped"} == {"remove", "write"}


@pytest.mark.parametrize("how", ["broken", "cancelled"])
@pytest.mark.parametrize("name", BEFORE)
def test_a_step_before_the_token_that_fails_keeps_it_away(name, how):
    ended, green = play("write", **{how: name if how == "cancelled" else [name]})
    assert not green and not ran(ended, "write") and not any(ran(ended, n) for n in ("copy", "answer", "upload"))
    assert all(ran(ended, n) == (NAMES.index(name) > NAMES.index("sandbox")) for n in CLEAN)


@pytest.mark.parametrize("write", ["", "yes", "true "])
def test_without_gathers_word_there_is_no_token_and_no_upload(write):
    ended, _ = play("write", write=write)
    assert not any(ran(ended, n) for n in ("remove", "write", "copy", "answer", "upload"))


def test_the_token_steps_failure_decides_nothing():
    ended, green = play("write", broken=["write"])
    assert green and ran(ended, "upload") and all(ended[n] == "success" for n in CLEAN)


def test_a_cancelled_token_step_is_cleaned_and_hands_nothing_over():
    ended, green = play("write", cancelled="write")
    assert not green and all(ran(ended, n) for n in CLEAN) and not ran(ended, "copy") and not ran(ended, "upload")


@pytest.mark.parametrize("write", ["true", "false"])
@pytest.mark.parametrize("how", ["broken", "cancelled"])
@pytest.mark.parametrize("name", [*CLEAN, "copy", "answer"])
def test_a_check_that_fails_makes_the_job_red_and_keeps_the_files(name, how, write):
    ended, green = play("write", write=write, **{how: name if how == "cancelled" else [name]})
    assert not green and not ran(ended, "upload") and all(ran(ended, n) for n in CLEAN)


@pytest.mark.parametrize("pair", [(a, b) for i, a in enumerate(NAMES) for b in NAMES[i + 1:]], ids="-".join)
def test_two_that_fail(pair):
    ended, green = play("write", broken=pair)
    checks = [*BEFORE, *CLEAN, "copy", "answer"]
    if any(name in checks for name in pair):
        assert not green and not ran(ended, "upload")
    assert all(ran(ended, n) == (ended["sandbox"] == "success") for n in CLEAN)
    if ran(ended, "write"):
        assert all(ended[n] == "success" for n in BEFORE)


@pytest.mark.parametrize("name", NAMES)
def test_the_end_always_runs(name):
    for how in ({"broken": [name]}, {"cancelled": name}):
        ended, _ = play("write", **how)
        assert ran(ended, "Say what happened") and ran(ended, "Remove what the sandbox wrote")


@pytest.mark.parametrize("name", [*CLEAN, "remove", "gather"])
def test_the_copy_wants_each_check_by_name(name):
    """Also when a step didn't run, which success() doesn't see."""
    good = {**{f"steps.{n}.outcome": "success" for n in NAMES}, "steps.gather.outputs.write": "true"}
    condition = step("write", "Copy the two files")["if"]
    assert evaluate(condition, good, True, False)
    for outcome in ("skipped", "failure", "cancelled", ""):
        assert not evaluate(condition, {**good, f"steps.{name}.outcome": outcome}, True, False)


@pytest.mark.parametrize("outcome", ["skipped", "failure", "cancelled", ""])
def test_the_upload_wants_the_last_search_by_name(outcome):
    condition = step("write", "Hand over the answer")["if"]
    good = {f"steps.{n}.outcome": "success" for n in NAMES}
    assert evaluate(condition, good, True, False)
    assert not evaluate(condition, {**good, "steps.answer.outcome": outcome}, True, False)


# act sees a refused dispatch by itself: of a write job that was lost there may be no word at all
@pytest.mark.parametrize("result", ["success", "failure", "cancelled", "skipped"])
@pytest.mark.parametrize("ref", ["refs/heads/main", "refs/heads/other", "refs/tags/main", ""])
@pytest.mark.parametrize("actor", [*ACTORS, "alice", "bot-marley2", ""])
@pytest.mark.parametrize("again", [*ACTORS, "alice", ""])
def test_act_runs_whatever_write_did_and_only_for_the_two(result, ref, actor, again):
    values = {"github.ref": ref, "github.actor": actor, "github.triggering_actor": again, "needs.write.result": result}
    runs = evaluate(flow()["jobs"]["act"]["if"], values, result == "success", result == "cancelled")
    assert runs == (ref == "refs/heads/main" and actor in ACTORS and again in ACTORS)


def test_act_goes_on_without_the_artifact():
    ended, green = play("act", broken=["Get what was written"])
    assert green and ended["Post and save"] == "success"
    assert not ran(play("act", broken=["Check out the scripts"])[0], "Post and save")


# ---- the scripts as bash ----

RUNS = [(job, s["name"]) for job in ORDER for s in steps(job) if "run" in s] if (WORKFLOWS / "respond.yml").exists() else []


def test_there_are_scripts():
    assert len(RUNS) == 14


def bash(text, tmp_path, **env):
    """A step as the runner starts it, with GITHUB_OUTPUT as a file."""
    (tmp_path / "step.sh").write_text(text)
    return subprocess.run(["bash", "--noprofile", "--norc", "-eo", "pipefail", tmp_path / "step.sh"], capture_output=True, text=True, timeout=30,
                          stdin=subprocess.DEVNULL, cwd=tmp_path, env={"PATH": os.environ["PATH"], "GITHUB_OUTPUT": str(tmp_path / "output"), **env})


@linux
@pytest.mark.parametrize("job, name", RUNS)
def test_every_script_is_valid_bash(tmp_path, job, name):
    (tmp_path / "step.sh").write_text(step(job, name)["run"])
    subprocess.run(["bash", "-n", tmp_path / "step.sh"], check=True, timeout=30)


GOOD = {"GITHUB_ACTOR": "github-actions[bot]", "GITHUB_TRIGGERING_ACTOR": "github-actions[bot]", "GITHUB_REF": "refs/heads/main", "REPO": "server", "PR": "1234",
        "REQUEST_ID": "server-1234-issue-99", "ATTEMPT": "1", "LAST": "false", "DRY_RUN": "true", "REQUEST": "eyJhIjogMX0="}


def check(tmp_path, env):
    return bash(step("write", "Check the dispatch")["run"], tmp_path, **env)


@linux
@pytest.mark.parametrize("change", [{}, {"GITHUB_ACTOR": "Bot-MArley"}, {"GITHUB_TRIGGERING_ACTOR": "Bot-MArley"}, {"REQUEST_ID": "server-1234-review-7"},
                                    {"ATTEMPT": "12"}, {"LAST": "true"}, {"DRY_RUN": "false"}, {"REQUEST": "YQ=="}, {"REQUEST": "YWFh"}]
                         + [{"REPO": repo, "REQUEST_ID": f"{repo}-1234-issue-99"} for repo in pr.REPOS], ids=str)
def test_a_good_dispatch_passes(tmp_path, change):
    done = check(tmp_path, {**GOOD, **change})
    assert done.returncode == 0 and done.stdout == done.stderr == ""
    assert re.fullmatch(r"at=[0-9]{10}\n", (tmp_path / "output").read_text())


@linux
@pytest.mark.parametrize("more", [{}, {"attempt": 3, "tries": 1}, {"comments": [{"kind": "review", "id": 5, "by": "bob", "thread": 4}], "requested_by": "bob"}])
def test_what_the_router_sends_passes(tmp_path, monkeypatch, more):
    sent = dispatched(monkeypatch, **more)
    given = {name: sent[value] for name, value in {**INPUTS, "DRY_RUN": "dry_run"}.items()}
    assert check(tmp_path, {**GOOD, **given}).returncode == 0


BAD = [
    ("GITHUB_ACTOR", ["alice", "", "github-actions", "github-actionsb", "bot-marley", "Bot-MArley2", "Bot-MArley\n", "github-actions[bot]x"]),
    ("GITHUB_TRIGGERING_ACTOR", ["alice", "", "Bot-MArley "]),
    ("GITHUB_REF", ["refs/heads/other", "refs/tags/main", "main", "", "refs/heads/main2"]),
    ("REPO", ["Server", "pr-triage", "", "server ", "server|frontend", "*", "server\nfrontend"]),
    ("PR", ["0", "01234", "-1", "1.5", "1e3", "", "1234 ", "12345", "1234\n", "$(id)"]),
    ("REQUEST_ID", ["server-1234-issue-0", "server-1234-issue-", "server-1234-pullreview-9", "server-1235-issue-99", "frontend-1234-issue-99",
                    "server-1234-issue-99\n", "server-1234-issue-99x", " server-1234-issue-99", "server-1234-issue-09", "", "x",
                    "server-1234-issue-99\nserver-1234-issue-99", "server-1234-issue-9%0A", "server-1234-issue-99::", "Server-1234-issue-99"]),
    ("ATTEMPT", ["0", "01", "-1", "", "1.0", "x", "1 ", "1\n", "1234567890"]),
    ("LAST", ["", "True", "1", "yes", "true ", "true\n", "truefalse"]),
    ("DRY_RUN", ["", "True", "1", "no", "false ", "false\n"]),
    ("REQUEST", ["", "{}", "a b", "YWFh\n", "YQ===", "=", "$(id)", "YWFhé", "YQ==YQ=="]),
]
# What only the ID shows: its own numbers must be right whatever the other inputs say
TWO = [{"PR": "0", "REQUEST_ID": "server-0-issue-99"}, {"PR": "01", "REQUEST_ID": "server-01-issue-99"}, {"PR": "a", "REQUEST_ID": "server-a-issue-99"},
       {"PR": "", "REQUEST_ID": "server--issue-99"}, {"REPO": "other", "REQUEST_ID": "other-1234-issue-99"}, {"PR": ".*"}, {"PR": "....", "REQUEST_ID": "server-1234-issue-99"}]


@linux
@pytest.mark.parametrize("change", [{name: value} for name, values in BAD for value in values] + TWO, ids=ascii)
def test_a_bad_dispatch_is_refused_in_fixed_words(tmp_path, change):
    done = check(tmp_path, {**GOOD, **change})
    assert done.returncode == 1 and done.stderr == ""
    assert re.fullmatch(r"::error::[A-Za-z0-9 _]+\n", done.stdout)


@linux
@pytest.mark.parametrize("name", [*INPUTS, "DRY_RUN", "GITHUB_ACTOR", "GITHUB_TRIGGERING_ACTOR", "GITHUB_REF"])
def test_a_missing_value_is_refused(tmp_path, name):
    assert check(tmp_path, {k: v for k, v in GOOD.items() if k != name}).returncode != 0


@pytest.fixture
def home(tmp_path):
    """The job's env, in a folder of the test's own."""
    (tmp_path / "home").mkdir()
    return {name: str(tmp_path / "home" / Path(value).name) for name, value in flow()["jobs"]["write"]["env"].items()}


@linux
def test_the_folders_are_private_and_new(tmp_path, home):
    run = step("write", "Make the folders")["run"]
    assert bash(run, tmp_path, **home).returncode == 0
    made = {p.name: p.stat().st_mode & 0o777 for p in (tmp_path / "home").iterdir()}
    assert made == {Path(home[name]).name: 0o700 for name in DIRS}
    assert re.fullmatch(r"at=[0-9]{10}\n", (tmp_path / "output").read_text())
    assert bash(run, tmp_path, **home).returncode != 0


@linux
@pytest.mark.parametrize("name", sorted(DIRS))
def test_a_folder_that_is_there_before_is_refused(tmp_path, home, name):
    Path(home[name]).mkdir()
    assert bash(step("write", "Make the folders")["run"], tmp_path, **home).returncode != 0


class Copying:
    def __init__(self, tmp_path, home):
        self.tmp, self.home, self.out = tmp_path, home, Path(home["BOT_OUT"])
        self.out.mkdir()
        Path(home["GATHERED"]).write_text('{"head": "x"}')
        (self.out / "result.json").write_text('{"status": "ok"}')

    def run(self, write="true"):
        done = bash(step("write", "Copy the two files")["run"], self.tmp, WRITE=write, **self.home)
        there = Path(self.home["BOT_ANSWER"])
        return done, {p.name: p.read_text() for p in there.iterdir()} if there.exists() else None


@pytest.fixture
def copying(tmp_path, home):
    return Copying(tmp_path, home)


def test_the_copy_knows_what_gather_said():
    assert step("write", "Copy the two files")["env"] == {"WRITE": "${{ steps.gather.outputs.write }}"}


@linux
def test_the_two_files_are_copied_and_nothing_else(copying):
    (copying.out / "run1").mkdir()
    (copying.out / "other.json").write_text("x")
    done, files = copying.run()
    assert done.returncode == 0 and files == {"gathered.json": '{"head": "x"}', "result.json": '{"status": "ok"}'}
    assert Path(copying.home["BOT_ANSWER"]).stat().st_mode & 0o777 == 0o700


@linux
def test_with_nothing_to_write_only_gathered_is_copied(copying):
    done, files = copying.run("false")
    assert done.returncode == 0 and set(files) == {"gathered.json"}


@linux
def test_a_writer_that_never_started_left_no_result(copying):
    (copying.out / "result.json").unlink()
    done, files = copying.run()
    assert done.returncode == 0 and set(files) == {"gathered.json"}


@linux
@pytest.mark.parametrize("which", ["GATHERED", "BOT_OUT"])
@pytest.mark.parametrize("make", [lambda p: p.symlink_to("/etc/hostname"), lambda p: p.symlink_to("/nowhere"), lambda p: p.mkdir(), os.mkfifo if hasattr(os, "mkfifo") else None,
                                  lambda p: p.write_bytes(b"x" * 1_000_000)], ids=["link", "dangling", "folder", "pipe", "large"])
def test_only_plain_files_under_a_megabyte_are_copied(copying, which, make):
    path = Path(copying.home["GATHERED"]) if which == "GATHERED" else copying.out / "result.json"
    path.unlink()
    make(path)
    done, files = copying.run()
    assert done.returncode == 1 and re.fullmatch(r"::error::not a plain file under 1 MB: (gathered|result)\.json\n", done.stdout)
    assert path.name.replace("bot-", "") not in files and done.stderr == ""


@linux
def test_a_file_just_under_a_megabyte_is_copied(copying):
    (copying.out / "result.json").write_bytes(b"x" * 999_999)
    assert copying.run()[0].returncode == 0


@linux
def test_gathered_must_be_there(copying):
    Path(copying.home["GATHERED"]).unlink()
    assert copying.run()[0].returncode == 1


@linux
def test_a_folder_that_is_there_already_is_refused(copying):
    Path(copying.home["BOT_ANSWER"]).mkdir()
    assert copying.run()[0].returncode != 0


# ---- what the log says ----

TIMES = {"STARTED": "1000000000", "FOLDERS": "1000000060", "REMOVED": "1000000080", "SEARCHED": "1000000180"}


def said(tmp_path, home, result=None, **env):
    if result is not None:
        Path(home["BOT_ANSWER"]).mkdir()
        (Path(home["BOT_ANSWER"]) / "result.json").write_text(result)
    done = bash(step("write", "Say what happened")["run"], tmp_path, **{**home, **TIMES, "OUTCOMES": "check=success answer=success", **env})
    assert done.returncode == 0 and done.stderr == ""
    return dict(line.split(": ", 1) for line in done.stdout.splitlines())


def test_the_log_is_told_of_every_step():
    s = step("write", "Say what happened")
    ids = [s["id"] for s in steps("write") if "id" in s]
    assert s["if"] == "always()"
    assert s["env"] == {
        "OUTCOMES": " ".join(f"{i}=${{{{ steps.{i}.outcome }}}}" for i in ids), "STARTED": "${{ steps.check.outputs.at }}",
        "FOLDERS": "${{ steps.folders.outputs.at }}", "REMOVED": "${{ steps.remove.outputs.at }}", "SEARCHED": "${{ steps.after.outputs.at }}"}


@linux
def test_the_log_says_how_long_it_took_and_what_came_of_it(tmp_path, home):
    lines = said(tmp_path, home, '{"status": "ok", "seconds": 81.26, "credits": 12.5, "answer": {"text": "secret words"}}')
    checks = lines.pop("checks")
    assert re.fullmatch(r"[0-9]+ s", checks)
    assert lines == {"setup": "60 s", "gather": "20 s", "sandbox and model": "100 s", "model": "81.3 s", "sandbox start and end": "18.7 s",
                     "writer": "ok", "credits": "12.5", "failed": "none"}


@linux
def test_the_log_names_what_failed(tmp_path, home):
    assert said(tmp_path, home, OUTCOMES="check=success after=failure wipe=cancelled copy=skipped deep=")["failed"] == "after wipe"


@linux
def test_without_a_write_the_gathering_ends_at_the_search(tmp_path, home):
    lines = said(tmp_path, home, REMOVED="")
    assert lines["gather"] == "120 s" and lines["sandbox and model"] == lines["model"] == lines["sandbox start and end"] == "-" and lines["writer"] == "none"


@linux
def test_the_log_bears_what_is_missing(tmp_path, home):
    lines = said(tmp_path, home, **{name: "" for name in TIMES})
    assert {lines[k] for k in ("setup", "gather", "sandbox and model", "checks")} == {"-"}


@linux
@pytest.mark.parametrize("result", [
    "", "words", "[]", "null", '["words"]', '"words"', "5", "[" * 100_000, '{"status": "::error::words"}', '{"status": ["ok"]}', '{"status": {"a": "words"}, "credits": "words"}',
    '{"status": "ok\\n::warning::words", "seconds": "words", "credits": ["words"]}', '{"status": "ok", "seconds": NaN, "credits": Infinity}',
    '{"status": "ok", "seconds": -5, "credits": 1e300}', '{"status": "ok", "seconds": true, "credits": null}', '{"status": "ok", "credits": ' + "9" * 5000 + "}"], ids=range(16))
def test_the_log_has_nothing_of_the_model(tmp_path, home, result):
    lines = said(tmp_path, home, result)
    assert lines["writer"] in ("ok", "none") and lines["credits"] == lines["model"] == lines["sandbox start and end"] == "-"
    assert "words" not in str(lines)


@linux
@pytest.mark.parametrize("status", ["ok", "timeout", "exit", "no-json", "bad-shape"])
def test_the_log_says_the_writers_status(tmp_path, home, status):
    assert said(tmp_path, home, json.dumps({"status": status, "seconds": 1, "credits": None}))["writer"] == status


@linux
@pytest.mark.parametrize("outcome", ["failure", "cancelled", "skipped", ""])
def test_the_result_is_read_only_after_the_last_search(tmp_path, home, outcome):
    lines = said(tmp_path, home, '{"status": "ok", "seconds": 5, "credits": 5}', OUTCOMES=f"copy=success answer={outcome}")
    assert (lines["writer"], lines["credits"], lines["model"]) == ("none", "-", "-")


@linux
def test_the_result_is_read_only_where_the_checks_put_it(tmp_path, home):
    Path(home["BOT_OUT"]).mkdir()
    (Path(home["BOT_OUT"]) / "result.json").write_text('{"status": "ok"}')
    assert said(tmp_path, home)["writer"] == "none"
