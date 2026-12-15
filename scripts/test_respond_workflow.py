"""Tests for respond.yml: the parsed document, the conditions of its steps, and its scripts as bash.
What only Linux can do is skipped elsewhere. Run: python -m pytest scripts/test_respond_workflow.py"""

import ast
import functools
import json
import math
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
import respond_act  # noqa: E402
from test_code_map import code_map_steps  # noqa: E402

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
CHECK_RUN = r"""echo "at=$EPOCHSECONDS" >> "$GITHUB_OUTPUT"
refuse() { echo "::error::$1"; exit 1; }
for actor in "$GITHUB_ACTOR" "$GITHUB_TRIGGERING_ACTOR"; do
  case "$actor" in 'github-actions[bot]'|Bot-MArley) ;; *) refuse "not an actor that may start this" ;; esac
done
[ "$GITHUB_REF" = refs/heads/main ] || refuse "not on main"
[ "$GITHUB_RUN_ATTEMPT" = 1 ] || refuse "runs of this are never run again"
case "$REPO" in REPOS) ;; *) refuse "unknown repo" ;; esac
[[ $PR =~ ^[1-9][0-9]*$ ]] || refuse "pr must be a number"
[[ $REQUEST_ID =~ ^"$REPO-$PR"-(issue|review)-[1-9][0-9]*$ ]] || refuse "request_id must be one of this PR"
[[ $ATTEMPT =~ ^[1-9][0-9]{0,8}$ ]] || refuse "attempt must be a number"
[[ $LAST =~ ^(true|false)$ ]] || refuse "last must be true or false"
[[ $DRY_RUN =~ ^(true|false)$ ]] || refuse "dry_run must be true or false"
[[ $REQUEST =~ ^[A-Za-z0-9+/]+={0,2}$ ]] || refuse "request must be base64"
""".replace("REPOS)", "|".join(pr.REPOS) + ")")
FOLDERS_RUN = """mkdir -m 700 "$BOT_BOX" "$BOT_HOME" "$BOT_OUT" "$BOT_LOGS"
echo "at=$EPOCHSECONDS" >> "$GITHUB_OUTPUT"
"""
COPY_RUN = """copy() {
  [ -f "$1" ] && [ ! -L "$1" ] && [ "$(stat -c %s "$1")" -lt 1000000 ] || { echo "::error::not a plain file under 1 MB: $2"; exit 1; }
  cp -P "$1" "$BOT_ANSWER/$2"
}
mkdir -m 700 "$BOT_ANSWER"
copy "$GATHERED" gathered.json
if [ "$WRITE" = true ] && { [ -e "$BOT_OUT/result.json" ] || [ -L "$BOT_OUT/result.json" ]; }; then
  copy "$BOT_OUT/result.json" result.json
fi
"""
CHANNELS = ("GITHUB_ENV", "GITHUB_OUTPUT", "GITHUB_STEP_SUMMARY", "GITHUB_PATH", "GITHUB_STATE")
CLOSED = "export " + " ".join(f"{name}=/dev/null" for name in CHANNELS) + "\n"
TOKEN_RUN = r"""[[ $COPILOT_GITHUB_TOKEN =~ ^github_pat_[A-Za-z0-9_]{36,}$ ]] || { echo '::error::the token is missing or not a fine-grained one'; exit 1; }
export GITHUB_WORKSPACE=$BOT_BOX
export GITHUB_ENV=/dev/null GITHUB_OUTPUT=/dev/null GITHUB_STEP_SUMMARY=/dev/null GITHUB_PATH=/dev/null GITHUB_STATE=/dev/null
exec awf --allow-domains api.githubcopilot.com --image-tag "$IMAGE_TAG" --home "$BOT_HOME" --container-workdir "$BOT_BOX" \
  --agent-timeout 10 --max-ai-credits 150 --no-steering-budget --proxy-logs-dir "$BOT_LOGS/proxy" --audit-dir "$BOT_LOGS/audit" \
  --session-state-dir "$BOT_LOGS/session" --mount "$BOT_OUT:$BOT_OUT:rw" --env "BOT_OUT=$BOT_OUT" \
  -- python3 -I /opt/bot/sandbox_run.py respond > "$BOT_LOGS/stdout" 2> "$BOT_LOGS/stderr"
"""


class Loader(yaml.SafeLoader):
    """Refuses a key that is there twice, of which PyYAML would keep the last."""

    def construct_mapping(self, node, deep=False):
        keys = [self.construct_object(k, deep=True) for k, _ in node.value]
        if len(set(keys)) != len(keys):
            raise ValueError(f"a key is there twice: {sorted(map(str, keys))}")
        return super().construct_mapping(node, deep)


@functools.cache
def parsed(name):
    return yaml.load((WORKFLOWS / name).read_text(encoding="utf-8"), Loader)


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
    assert (write["timeout-minutes"], act["timeout-minutes"], act["needs"]) == (55, 5, "write")
    # Each of its own, beside the others
    assert write["env"] == {**DIRS, "GATHERED": "/home/runner/bot-gathered.json", "BOT_ANSWER": "/home/runner/bot-answer"}


ORDER = {
    "write": [("check", None), ("checkout", CHECKOUT), ("sandbox", "./.github/actions/sandbox"), ("folders", None), ("gather", None),
              ("graphify", None), ("code-map", None), ("remove", None), ("write", None), ("after", None), ("wipe", None), ("deep", None), ("search", None), ("copy", None),
              ("answer", None), ("upload", UPLOAD), ("Say what happened", None), ("Remove what the sandbox wrote", None)],
    "act": [("download", DOWNLOAD), ("Check out the scripts", CHECKOUT), ("Post and save", None)],
}


@pytest.mark.parametrize("job", ORDER)
def test_the_steps_and_their_order(job):
    assert [(key(s), s.get("uses")) for s in steps(job)] == ORDER[job]
    for s in steps(job):
        assert set(s) <= {"name", "id", "if", "uses", "with", "env", "run", "timeout-minutes", "continue-on-error"}
        assert ("run" in s) != ("uses" in s)


@pytest.mark.parametrize("text", ["a: 1\na: 2", "a:\n  - b: 1\n    c: 2\n    b: 1", "{on: 1, true: 2}", "a: {b: 1, 'b': 2}"])
def test_a_key_that_is_there_twice_is_refused(text):
    with pytest.raises(ValueError, match="twice"):
        yaml.load(text, Loader)


@pytest.mark.parametrize("name", ["respond.yml", "post-review.yml"])
def test_every_use_is_pinned(name):
    uses = [text for path, text in strings(parsed(name)) if path and path[-1] == "uses"]
    assert uses and all(u == "./.github/actions/sandbox" or re.fullmatch(r"[\w-]+/[\w-]+@[0-9a-f]{40}", u) for u in uses)


@pytest.mark.parametrize("job", ORDER)
def test_every_step_has_a_limit(job):
    assert all(type(s["timeout-minutes"]) is int and 0 < s["timeout-minutes"] <= 12 for s in steps(job))


@pytest.mark.parametrize("job", ORDER)
def test_the_jobs_limit_cuts_no_step_off(job):
    assert sum(s["timeout-minutes"] for s in steps(job)) <= flow()["jobs"][job]["timeout-minutes"]


def test_only_the_token_step_and_the_download_may_fail():
    assert {key(s): s["continue-on-error"] for job in ORDER for s in steps(job) if "continue-on-error" in s} == {
        "graphify": True, "code-map": True, "write": True, "download": "${{ needs.write.result != 'success' }}"}


# ---- secrets, tokens, inputs ----

def test_the_secrets_are_where_they_belong_and_nowhere_else():
    assert places(r"(?i)secrets") == {
        "write/Write the answer/env/COPILOT_GITHUB_TOKEN", "act/Post and save/env/BOT_TOKEN", "act/Post and save/env/ALARM_WEBHOOK_URL"}
    assert step("write", "Write the answer")["env"]["COPILOT_GITHUB_TOKEN"] == "${{ secrets.COPILOT_GITHUB_TOKEN }}"
    assert step("act", "Post and save")["env"]["BOT_TOKEN"] == "${{ secrets.BOT_GITHUB_TOKEN }}"
    assert step("act", "Post and save")["env"]["ALARM_WEBHOOK_URL"] == "${{ secrets.ALARM_WEBHOOK_URL }}"


def test_the_jobs_own_token_is_where_it_belongs_and_nowhere_else():
    assert places(r"(?i)github\s*\.\s*token|github\s*\[|toJSON") == {"write/Gather what the writer reads/env/READ_TOKEN", "act/Post and save/env/STATE_TOKEN"}


def test_every_steps_env_is_the_one_listed():
    outcomes = " ".join(f"{s['id']}=${{{{ steps.{s['id']}.outcome }}}}" for s in steps("write") if "id" in s)
    there = "${{ steps.download.outcome == 'success' && '/home/runner/bot-answer/%s' || '' }}"
    envs = {
        "check": {**GIVEN, "DRY_RUN": "${{ inputs.dry_run }}"},
        "gather": {**GIVEN, "ONLY_DRAFT": "${{ inputs.dry_run }}", "READ_TOKEN": "${{ github.token }}", "WRITER_MODEL": "${{ vars.WRITER_MODEL }}"},
        "write": {"IMAGE_TAG": "${{ steps.sandbox.outputs.image-tag }}", "COPILOT_GITHUB_TOKEN": "${{ secrets.COPILOT_GITHUB_TOKEN }}"},
        "copy": {"WRITE": "${{ steps.gather.outputs.write }}"},
        "Say what happened": {"OUTCOMES": outcomes, "STARTED": "${{ steps.check.outputs.at }}", "FOLDERS": "${{ steps.folders.outputs.at }}",
                              "REMOVED": "${{ steps.remove.outputs.at }}", "SEARCHED": "${{ steps.after.outputs.at }}"},
        # Without DRY_RUN, which is the poller's own
        "Post and save": {**GIVEN, "ONLY_DRAFT": "${{ inputs.dry_run }}", "GATHERED": there % "gathered.json", "RESULT": there % "result.json",
                          "BOT_TOKEN": "${{ secrets.BOT_GITHUB_TOKEN }}", "STATE_TOKEN": "${{ github.token }}",
                          "ALARM_WEBHOOK_URL": "${{ secrets.ALARM_WEBHOOK_URL }}"},
    }
    assert {key(s): s.get("env", {}) for job in ORDER for s in steps(job)} == {name: envs.get(name, {}) for job in ORDER for name, _ in ORDER[job]}


def test_no_run_changes_what_later_steps_get_or_tells_the_summary():
    for path, text in strings(flow()):
        if path and path[-1] == "run":
            # Only the token step names them, to close them
            assert not re.search(r"(?i)GITHUB_(ENV|PATH|STATE|STEP_SUMMARY)|BASH_ENV", text.replace(CLOSED, "") if path[-2] == "Write the answer" else text)
            assert set(re.findall(r"::([\w-]+)(?: [^:]*)?::|(##\[)", text)) <= {("error", "")}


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
    assert found == env | names | {("write/Check the dispatch/env/DRY_RUN", "dry_run"), ("write/Gather what the writer reads/env/ONLY_DRAFT", "dry_run"),
                                   ("act/Post and save/env/ONLY_DRAFT", "dry_run")}
    assert not places(r"github\s*\.\s*event")


# ---- the steps ----

@pytest.mark.parametrize("job, paths", [("write", ["/scripts/", "/.github/actions/", "/.github/prompts/"]), ("act", ["/scripts/"])])
def test_the_checkouts(job, paths):
    given, = [s["with"] for s in steps(job) if s.get("uses") == CHECKOUT]
    # No ref and no repository: the commit of the dispatch, which is on main
    assert {**given, "sparse-checkout": given["sparse-checkout"].split()} == {
        "persist-credentials": False, "sparse-checkout-cone-mode": False, "sparse-checkout": paths}


@pytest.mark.parametrize("name, run", [("check", CHECK_RUN), ("folders", FOLDERS_RUN), ("copy", COPY_RUN)])
def test_the_scripts_are_these(name, run):
    found, = [s for s in steps("write") if key(s) == name]
    assert found["run"] == run


def test_the_summary_can_only_read_one_file_and_print():
    first, *program, last = step("write", "Say what happened")["run"].rstrip("\n").split("\n")
    assert (first, last) == ("python3 -I - <<'PY'", "PY")
    tree = ast.parse("\n".join(program))
    calls = {ast.unparse(node.func) for node in ast.walk(tree) if isinstance(node, ast.Call)}
    assert calls == {
        "int", "outcome.split", "os.environ['OUTCOMES'].split", "json.loads", "Path", "isinstance", "result.get", "type", "print", "time.time",
        "' '.join", "(Path(os.environ['BOT_ANSWER']) / 'result.json').read_bytes", "error.isascii", "error.isidentifier", "len"}
    assert {ast.unparse(node) for node in ast.walk(tree) if isinstance(node, (ast.Import, ast.ImportFrom))} == {"import json, os, time", "from pathlib import Path"}
    assert not [node for node in ast.walk(tree) if isinstance(node, ast.Call) and ast.unparse(node.func) == "print" and node.keywords]


def test_the_sandbox_gets_nothing():
    assert set(step("write", "Install the sandbox")) == {"name", "id", "timeout-minutes", "uses"}


def test_gathering():
    s = step("write", "Gather what the writer reads")
    assert s["run"].strip() == "python3 -I scripts/respond_gather.py"


def test_the_token_step_is_the_reviewed_one():
    assert step("write", "Write the answer") == {
        "name": "Write the answer", "id": "write", "if": "steps.gather.outputs.write == 'true'", "continue-on-error": True, "timeout-minutes": 12,
        "env": {"IMAGE_TAG": "${{ steps.sandbox.outputs.image-tag }}", "COPILOT_GITHUB_TOKEN": "${{ secrets.COPILOT_GITHUB_TOKEN }}"},
        "run": TOKEN_RUN}


def test_the_token_step_runs_nothing_but_awf():
    run = step("write", "Write the answer")["run"].replace("\\\n", " ").strip().split("\n")
    assert len(run) == 4 and run[0].startswith("[[ ") and run[1].startswith("export ") and run[2] == CLOSED.strip() and run[3].startswith("exec awf ")
    assert not re.search(r"[;&|`]|\$\(|<", run[3][:run[3].index(" > ")]) and run[3].endswith('> "$BOT_LOGS/stdout" 2> "$BOT_LOGS/stderr"')


@linux
def test_awf_has_no_way_to_what_later_steps_get(tmp_path):
    (tmp_path / "bin").mkdir()
    (tmp_path / "logs").mkdir()
    (tmp_path / "bin/awf").write_text("#!/bin/bash\nenv\n")
    (tmp_path / "bin/awf").chmod(0o755)
    channels = {name: str(tmp_path / name) for name in CHANNELS}
    done = bash(step("write", "Write the answer")["run"], tmp_path, **channels, PATH=f"{tmp_path / 'bin'}:{os.environ['PATH']}",
                COPILOT_GITHUB_TOKEN="github_pat_" + "a" * 40, BOT_BOX=str(tmp_path), BOT_HOME="h", BOT_OUT="o", BOT_LOGS=str(tmp_path / "logs"), IMAGE_TAG="t")
    seen = dict(line.split("=", 1) for line in (tmp_path / "logs/stdout").read_text().splitlines() if "=" in line)
    assert done.returncode == 0 and {name: seen[name] for name in CHANNELS} == dict.fromkeys(CHANNELS, "/dev/null")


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
    download, _, act = steps("act")
    assert download["with"] == {"name": ARTIFACT, "path": "/home/runner/bot-answer"}
    assert act["run"].strip() == "python3 -I scripts/respond_act.py" and "if" not in act


def test_only_this_is_removed_at_the_end():
    s = steps("write")[-1]
    assert s["if"] == "always()" and "env" not in s
    assert s["run"].replace("\\\n", " ").split() == ['sudo', 'rm', '-rf', '"$BOT_BOX"', '"$BOT_HOME"', '"$BOT_OUT"', '"$BOT_LOGS"', '"$GATHERED"', '"$BOT_ANSWER"',
                                                     '/tmp/gh-aw', '"$RUNNER_TEMP/copilot.tgz"', '"$RUNNER_TEMP/code-map-venv"', '"$RUNNER_TEMP/code-map"']


# ---- the conditions ----

def tokens_of(text):
    text = str(text).strip()
    if text.startswith("${{"):
        assert text.endswith("}}") and text.count("${{") == 1
        text = text[3:-2]
    return re.findall(r"'(?:[^']|'')*'|[0-9]+|&&|\|\||==|!=|[!(),]|[A-Za-z_][\w.-]*|\S", text)


def number(value):
    """What GitHub makes of a value that is compared with one of another kind."""
    try:
        return float(value or 0)
    except ValueError:
        return math.nan


def equal(a, b):
    return a.lower() == b.lower() if isinstance(a, str) and isinstance(b, str) else number(a) == number(b)


def contains(where, what):
    if not isinstance(where, list):
        raise ValueError("only lists are understood")  # in a text GitHub looks for a part of it
    return any(equal(w, what) for w in where)


def value_of(text, values, ok=True, cancelled=False):
    """The value of an expression of GitHub's: || && == != ! in the order they bind, brackets, strings, whole numbers, dotted
    names (one that isn't there is ''), the four status functions, contains and fromJSON. Anything else is an error."""
    functions = {"always": lambda: True, "success": lambda: ok and not cancelled, "failure": lambda: not ok and not cancelled,
                 "cancelled": lambda: cancelled, "contains": contains, "fromJSON": json.loads}
    tokens = tokens_of(text)

    def take(*wanted):
        return tokens.pop(0) if tokens and tokens[0] in wanted else None

    def either():
        left = both()
        while take("||"):
            right = both()
            left = left or right
        return left

    def both():
        left = same()
        while take("&&"):
            right = same()
            left = left and right
        return left

    def same():
        left = single()
        while sign := take("==", "!="):
            left = equal(left, single()) == (sign == "==")
        return left

    def single():
        if take("!"):
            return not single()
        if take("("):
            inner = either()
            assert take(")")
            return inner
        token = tokens.pop(0)
        if token[0] == "'":
            return token[1:-1].replace("''", "'")
        if token.isdigit():
            return int(token)
        if token in functions and take("("):
            found = []
            while not take(")"):
                found.append(either())
                take(",")
            return functions[token](*found)
        if re.fullmatch(r"[a-z][\w-]*(\.[\w-]+)+", token):
            return values.get(token, "")
        raise ValueError(f"not understood: {token}")

    found = either()
    if tokens:
        raise ValueError(f"not understood: {tokens}")
    return found


def evaluate(text, values, ok, cancelled):
    """Whether a step or job with this `if:` runs. Without a call of a status function success() comes first, as on GitHub."""
    tokens = tokens_of(text)
    asks = any(a in ("always", "success", "failure", "cancelled") and b == "(" for a, b in zip(tokens, tokens[1:]))
    runs = bool(value_of(text, values, ok, cancelled)) if tokens else True
    return runs and (asks or ok and not cancelled)


@pytest.mark.parametrize("text, ok, cancelled, right", [
    ("", True, False, True), ("", False, False, False), ("", True, True, False), ("always()", False, True, True), ("a.b == 'x'", True, False, True),
    ("a.b == 'x'", False, False, False), ("${{ always() && a.b != 'x' }}", True, False, False), ("!cancelled()", False, False, True),
    ("failure()", False, False, True), ("always() && contains(fromJSON('[\"X\",\"y\"]'), a.b)", False, False, True),
    ("always() && (a.c == '' || a.b == 'z')", False, False, True),
    # ! binds before ==, which binds before &&, which binds before ||
    ("always() && !a.b == 'x'", True, False, False), ("always() && !(a.b == 'x')", True, False, False), ("always() && !(a.b == 'y')", True, False, True),
    ("always() && a.b == 'x' || a.b == 'y' && a.c == 'z'", True, False, True), ("always() && !a.c", True, False, True),
    ("always() && a.b == 'X'", True, False, True), ("always() && a.b != 'X'", True, False, False),
    ("a.b != 'always()'", False, False, False), ("a.b != 'always()'", True, False, True), ("a.always == ''", False, False, False),
    ("always() && a.n == 1", True, False, True), ("always() && a.n == 2", True, False, False), ("always() && a.c == 1", True, False, False),
    ("always() && a.b == 0", True, False, False), ("always() && a.b == 'x''y'", True, False, False)])
def test_the_evaluator(text, ok, cancelled, right):
    assert evaluate(text, {"a.b": "x", "a.n": "1"}, ok, cancelled) is right


@pytest.mark.parametrize("text", ["a.b ~ 'x'", "a", "a.b == 'x' 'y'", "(a.b == 'x'", "hashFiles('x')", "a.b[0]", "a.b && ", "'x",
                                  "contains('xyz', 'y')", "contains(a.b, 'x')", "contains(fromJSON('{\"x\": 1}'), 'x')"])
def test_the_evaluator_refuses_what_it_doesnt_know(text):
    with pytest.raises((ValueError, AssertionError, IndexError)):
        evaluate(text, {}, True, False)


def play(job, broken=(), write="true", cancelled=None, result="success", code_map="on"):
    """Run a job's conditions: which step ended how, and whether the job is green. A step that's cancelled cancels the job."""
    values, ended, ok, stopped = {"needs.write.result": result, "vars.CODE_MAP": code_map}, {}, True, False
    for s in steps(job):
        name = key(s)
        if not evaluate(s.get("if", ""), values, ok, stopped):
            outcome = "skipped"
        elif name == cancelled:
            outcome, stopped = "cancelled", True
        elif name in broken:
            outcome = "failure"
            may = s.get("continue-on-error", False)
            ok = ok and bool(value_of(may, values) if isinstance(may, str) else may)
        else:
            outcome = "success"
            if name == "gather":
                values["steps.gather.outputs.write"] = write
        values[f"steps.{name}.outcome"] = ended[name] = outcome
    return ended, ok and not stopped


NAMES = [name for name, _ in ORDER["write"]]
MAP = ["graphify", "code-map"]
BEFORE = [name for name in NAMES[:NAMES.index("write")] if name not in MAP]
CLEAN = ["after", "wipe", "deep", "search"]


def ran(ended, name):
    return ended[name] != "skipped"


def test_nothing_fails():
    ended, green = play("write")
    assert green and set(ended.values()) == {"success"}


def test_nothing_left_to_write():
    ended, green = play("write", write="false")
    assert green and {name for name, outcome in ended.items() if outcome == "skipped"} == {"graphify", "code-map", "remove", "write"}


def test_the_code_map_is_made_after_gather_without_a_token_before_the_search():
    assert [step("write", name) for name in ("Install graphify", "Map the code")] == code_map_steps(
        "review", "vars.CODE_MAP == 'on' && steps.gather.outputs.write == 'true'")
    names = [key(s) for s in steps("write")]
    assert names.index("gather") < names.index("graphify") < names.index("code-map") < names.index("remove") < names.index("write")


@pytest.mark.parametrize("code_map", ["", "off", "yes", "true"])
def test_without_code_map_on_there_is_no_map_and_nothing_else_changes(code_map):
    ended, green = play("write", code_map=code_map)
    assert green and [n for n, outcome in ended.items() if outcome != "success"] == MAP and set(map(ended.get, MAP)) == {"skipped"}


@pytest.mark.parametrize("how", [["graphify"], ["code-map"], ["graphify", "code-map"]], ids="-".join)
def test_a_map_that_fails_changes_nothing_else(how):
    ended, green = play("write", broken=how)
    assert green and {n: o for n, o in ended.items() if n not in MAP} == {n: o for n, o in play("write")[0].items() if n not in MAP}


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
    for attempt in ("1", "2", "10", "11", "0", "", "x"):
        runs = evaluate(flow()["jobs"]["act"]["if"], {**values, "github.run_attempt": attempt}, result == "success", result == "cancelled")
        assert runs == (ref == "refs/heads/main" and actor in ACTORS and again in ACTORS and attempt == "1")


RESULTS = ["success", "failure", "cancelled", "skipped"]


@pytest.mark.parametrize("result", RESULTS)
def test_act_goes_on_without_the_files_only_when_write_wasnt_green(result):
    ended, green = play("act", broken=["download"], result=result)
    assert green == ran(ended, "Post and save") == (result != "success")


@pytest.mark.parametrize("result", RESULTS)
def test_act_goes_on_with_the_files(result):
    ended, green = play("act", result=result)
    assert green and set(ended.values()) == {"success"}


@pytest.mark.parametrize("result", RESULTS)
@pytest.mark.parametrize("how", [{"cancelled": "download"}, {"broken": ["Check out the scripts"]}, {"cancelled": "Check out the scripts"}], ids=str)
def test_nothing_else_lets_act_go_on(result, how):
    ended, green = play("act", result=result, **how)
    assert not green and not ran(ended, "Post and save")


@pytest.mark.parametrize("outcome", ["success", "failure", "cancelled", "skipped", ""])
def test_act_gets_the_files_only_from_a_download_that_ended_well(outcome):
    """One that failed may have left some. An empty path is a file that isn't there, which counts as `exit`."""
    env = step("act", "Post and save")["env"]
    found = {name: value_of(env[name], {"steps.download.outcome": outcome}) for name in ("GATHERED", "RESULT")}
    right = {"GATHERED": "/home/runner/bot-answer/gathered.json", "RESULT": "/home/runner/bot-answer/result.json"}
    assert found == (right if outcome == "success" else {"GATHERED": "", "RESULT": ""})


def test_an_empty_path_is_no_file():
    assert respond_act.load("") is None


# ---- the scripts as bash ----

RUNS = [(job, s["name"]) for job in ORDER for s in steps(job) if "run" in s] if (WORKFLOWS / "respond.yml").exists() else []


def test_there_are_scripts():
    assert len(RUNS) == 16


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


GOOD = {"GITHUB_ACTOR": "github-actions[bot]", "GITHUB_TRIGGERING_ACTOR": "github-actions[bot]", "GITHUB_REF": "refs/heads/main", "GITHUB_RUN_ATTEMPT": "1", "REPO": "server", "PR": "1234",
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
    ("GITHUB_RUN_ATTEMPT", ["2", "10", "11", "0", "01", "", "1\n", "x"]),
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
@pytest.mark.parametrize("name", [*INPUTS, "DRY_RUN", "GITHUB_ACTOR", "GITHUB_TRIGGERING_ACTOR", "GITHUB_REF", "GITHUB_RUN_ATTEMPT"])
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


@linux
def test_the_two_files_are_copied_and_nothing_else(copying):
    for folder in (copying.out / "run1", copying.out / "run2", Path(copying.home["BOT_LOGS"]) / "proxy", Path(copying.home["BOT_BOX"]), Path(copying.home["BOT_HOME"])):
        folder.mkdir(parents=True)
        (folder / "stdout.jsonl").write_text("words")
    for path in (copying.out / "other.json", copying.out / "gathered.json", Path(copying.home["BOT_LOGS"]) / "stdout", Path(copying.home["BOT_LOGS"]) / "stderr"):
        path.write_text("words")
    before = {p for p in copying.tmp.rglob("*")}
    done, files = copying.run()
    assert (done.returncode, done.stdout, done.stderr) == (0, "", "")
    assert files == {"gathered.json": '{"head": "x"}', "result.json": '{"status": "ok"}'}
    answer = Path(copying.home["BOT_ANSWER"])
    assert {p for p in copying.tmp.rglob("*")} - before == {answer, answer / "gathered.json", answer / "result.json", copying.tmp / "step.sh"}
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
    lines = done.stdout.splitlines()
    found = dict(line.split(": ", 1) for line in lines)
    assert len(found) == len(lines)
    return found


def test_the_log_is_told_of_every_step():
    assert step("write", "Say what happened")["if"] == "always()"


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
@pytest.mark.parametrize("status", ["ok", "timeout", "exit", "no-json", "bad-shape", "crash"])
def test_the_log_says_the_writers_status(tmp_path, home, status):
    lines = said(tmp_path, home, json.dumps({"status": status, "seconds": 1, "credits": None, "answer": {"text": "words"}}))
    del lines["checks"]
    assert lines == {"setup": "60 s", "gather": "20 s", "sandbox and model": "100 s", "model": "1.0 s", "sandbox start and end": "99.0 s",
                     "writer": status, "credits": "-", "failed": "none"}


@linux
@pytest.mark.parametrize("error, says", [("JSONDecodeError", "crash (JSONDecodeError)"), (None, "crash"), ("words words", "crash"), ("ghs_" + "a" * 36, "crash"),
                                         ("wörds", "crash"), (["KeyError"], "crash"), ("::error::", "crash")], ids=range(7))
def test_a_crash_is_told_with_the_errors_name_only(tmp_path, home, error, says):
    assert said(tmp_path, home, json.dumps({"status": "crash", "error": error}))["writer"] == says


@linux
def test_an_error_name_goes_only_with_a_crash(tmp_path, home):
    assert said(tmp_path, home, json.dumps({"status": "exit", "error": "KeyError"}))["writer"] == "exit"


@linux
@pytest.mark.parametrize("outcomes, says", [("write=failure answer=success", "no result"), ("write=failure answer=failure", "none"),
                                            ("write=success answer=success", "none"), ("write=skipped answer=success", "none")])
def test_a_writer_without_a_result_is_told_apart(tmp_path, home, outcomes, says):
    assert said(tmp_path, home, OUTCOMES=outcomes)["writer"] == says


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
