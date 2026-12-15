"""Tests for support.yml: the parsed document held against respond.yml, whose two jobs it copies, and its check as bash.
What only Linux can do is skipped elsewhere. Run: python -m pytest scripts/test_support_workflow.py"""

import functools
import re
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import poll_replies as pr  # noqa: E402
import support_router  # noqa: E402
import test_respond_workflow as respond  # noqa: E402
from test_code_map import code_map_steps  # noqa: E402

linux = respond.linux
CHECKOUT, UPLOAD, DOWNLOAD = respond.CHECKOUT, respond.UPLOAD, respond.DOWNLOAD
ARTIFACT = "support-${{ inputs.request_id }}-${{ inputs.attempt }}"
SUPPORT_SCRIPTS = "${{ github.workspace }}/support-scripts/.github/scripts"
INPUTS = {"ISSUE": "issue", "REQUEST_ID": "request_id", "ATTEMPT": "attempt", "LAST": "last", "REQUEST": "request"}
GIVEN = {name: "${{ inputs.%s }}" % value for name, value in INPUTS.items()}
CHECK_RUN = r"""echo "at=$EPOCHSECONDS" >> "$GITHUB_OUTPUT"
refuse() { echo "::error::$1"; exit 1; }
for actor in "$GITHUB_ACTOR" "$GITHUB_TRIGGERING_ACTOR"; do
  case "$actor" in 'github-actions[bot]'|Bot-MArley) ;; *) refuse "not an actor that may start this" ;; esac
done
[ "$GITHUB_REF" = refs/heads/main ] || refuse "not on main"
[ "$GITHUB_RUN_ATTEMPT" = 1 ] || refuse "runs of this are never run again"
[[ $ISSUE =~ ^[1-9][0-9]*$ ]] || refuse "issue must be a number"
[[ $REQUEST_ID =~ ^"support-$ISSUE"-(new|edited|reply|team)-[0-9a-f]{1,20}$ ]] || refuse "request_id must be one of this issue"
[[ $ATTEMPT =~ ^[1-9][0-9]{0,8}$ ]] || refuse "attempt must be a number"
[[ $LAST =~ ^(true|false)$ ]] || refuse "last must be true or false"
[[ $REQUEST =~ ^[A-Za-z0-9+/]+={0,2}$ ]] || refuse "request must be base64"
[[ $SUPPORT_SCRIPTS_SHA =~ ^[0-9a-f]{40}$ ]] || refuse "SUPPORT_SCRIPTS_SHA must be a full commit SHA"
"""
VENV = '"$RUNNER_TEMP/support-venv'
REQUESTS_RUN = (f'python3 -m venv {VENV}"\n'
                f'{VENV}/bin/python" -m pip install --require-hashes --only-binary :all: --no-deps -r scripts/support-requirements.txt\n')
GATHER_RUN = f'{VENV}/bin/python" -I scripts/support_gather.py'
REQUIREMENTS = HERE / "support-requirements.txt"
TOKEN_RUN = respond.TOKEN_RUN.replace("--agent-timeout 10 --max-ai-credits 150", "--agent-timeout 38 --max-ai-credits 450").replace("sandbox_run.py respond", "sandbox_run.py support")


@functools.cache
def parsed(name):
    return yaml.load((respond.WORKFLOWS / name).read_text(encoding="utf-8"), respond.Loader)


def flow():
    return parsed("support.yml")


def steps(job, name="support.yml"):
    return parsed(name)["jobs"][job]["steps"]


def step(job, name):
    found, = [s for s in steps(job) if s["name"] == name]
    return found


def key(s):
    return s.get("id", s["name"])


def places(pattern, document=None):
    """Where the document has it: ".../job/step/..." without the words jobs and steps."""
    return {"/".join(part for part in path if part not in ("jobs", "steps"))
            for path, text in respond.strings(flow() if document is None else document) if re.search(pattern, text)}


def runs(document=None):
    return [(path, text) for path, text in respond.strings(flow() if document is None else document) if path and path[-1] == "run"]


# ---- the document ----

def test_the_top_of_the_document():
    assert set(flow()) == {"name", "run-name", True, "permissions", "concurrency", "defaults", "jobs"}
    assert flow()["defaults"] == {"run": {"shell": "bash"}}
    assert set(flow()["jobs"]) == {"answer", "act", "replay", "publish"}
    assert flow()["concurrency"] == {"group": "support-${{ inputs.issue }}", "cancel-in-progress": False, "queue": "max"}
    assert flow()["jobs"]["act"]["concurrency"] == {"group": "support-act-${{ inputs.issue }}", "cancel-in-progress": False, "queue": "max"}


def test_the_run_names_itself_as_the_router_looks_for_it():
    assert flow()["run-name"] == "Support ${{ inputs.request_id }} attempt ${{ inputs.attempt }}"
    rid = "support-12-reply-345"
    title = re.sub(r"\$\{\{ inputs\.(\w+) \}\}", lambda m: {"request_id": rid, "attempt": "2"}[m[1]], flow()["run-name"])
    assert pr.run_of(rid, 2, [{"display_title": title, "status": "in_progress"}], support_router.TITLE) == "in_progress"


def dispatched(monkeypatch, **more):
    """The inputs support_router.dispatch sends."""
    sent = []
    monkeypatch.setattr(pr, "api", lambda method, path, token, body: sent.append((path, body)) or {})
    monkeypatch.setattr(support_router, "DRY", False)
    monkeypatch.setenv("GITHUB_REPOSITORY", "music-assistant/pr-triage")
    request = {"issue": 12, "event": "reply", "request_id": "support-12-reply-345", "comments": [{"id": 345, "by": "alice", "role": "reporter"}],
               "requested_by": "alice", "reporter": "alice", "attempt": 1, **more}
    assert support_router.dispatch(request, "token")
    (path, body), = sent
    assert path.endswith(f"/workflows/{support_router.WORKFLOW}/dispatches") and support_router.WORKFLOW == "support.yml" and body["ref"] == "main"
    return body["inputs"]


def test_only_dispatches_start_it_with_the_inputs_the_router_sends(monkeypatch):
    assert set(flow()[True]) == {"workflow_dispatch"}
    given = flow()[True]["workflow_dispatch"]["inputs"]
    assert {name: value["type"] for name, value in given.items()} == {
        "issue": "number", "request_id": "string", "attempt": "string", "last": "boolean", "request": "string"}
    assert all(value["required"] is True and set(value) <= {"description", "required", "type"} for value in given.values())
    assert set(dispatched(monkeypatch)) == set(given)


def test_the_jobs_have_nothing_unknown():
    answer, act = flow()["jobs"]["answer"], flow()["jobs"]["act"]
    assert set(answer) == {"name", "runs-on", "timeout-minutes", "permissions", "env", "steps"}
    assert set(act) == {"name", "needs", "if", "runs-on", "timeout-minutes", "permissions", "concurrency", "steps", "outputs"}
    assert answer["runs-on"] == act["runs-on"] == "ubuntu-latest" and act["needs"] == "answer"
    assert answer["env"] == parsed("respond.yml")["jobs"]["write"]["env"]


ORDER = {
    "answer": [("check", None), ("checkout", CHECKOUT), ("sandbox", "./.github/actions/sandbox"), ("support", CHECKOUT), ("requests", None),
               ("folders", None), ("gather", None), ("graphify", None), ("code-map", None), ("remove", None), ("write", None), ("after", None), ("wipe", None), ("deep", None),
               ("search", None), ("copy", None), ("answer", None), ("upload", UPLOAD), ("Say what happened", None), ("Remove what the sandbox wrote", None)],
    "act": [("download", DOWNLOAD), ("Check out the scripts", CHECKOUT), ("post", None)],
    "replay": [("Check out replay scripts", CHECKOUT), ("Build the test runtime without server or issue data", None),
               ("Check out server", CHECKOUT), ("replay", None), ("Save evidence", UPLOAD)],
    "publish": [("Get the evidence", DOWNLOAD), ("Check out the scripts", CHECKOUT), ("Publish", None)],
}


@pytest.mark.parametrize("job", ORDER)
def test_the_steps_and_their_order(job):
    assert [(key(s), s.get("uses")) for s in steps(job)] == ORDER[job]
    for s in steps(job):
        assert set(s) <= {"name", "id", "if", "uses", "with", "env", "run", "timeout-minutes", "continue-on-error"}
        assert ("run" in s) != ("uses" in s)


def test_every_use_is_pinned():
    uses = [text for path, text in respond.strings(flow()) if path and path[-1] == "uses"]
    assert uses and all(u == "./.github/actions/sandbox" or re.fullmatch(r"[\w-]+/[\w-]+@[0-9a-f]{40}", u) for u in uses)


@pytest.mark.parametrize("job", ORDER)
def test_every_step_has_a_limit_and_the_jobs_cuts_none_off(job):
    # The token step runs four models at most: 38 minutes of agent and two of sandbox
    assert all(type(s["timeout-minutes"]) is int and 0 < s["timeout-minutes"] <= (40 if key(s) == "write" else 12) for s in steps(job))
    assert sum(s["timeout-minutes"] for s in steps(job)) <= flow()["jobs"][job]["timeout-minutes"]
    assert flow()["jobs"]["answer"]["timeout-minutes"] == 92


def test_only_the_token_step_and_the_download_may_fail():
    assert {key(s): s["continue-on-error"] for job in ORDER for s in steps(job) if "continue-on-error" in s} == {
        "graphify": True, "code-map": True, "write": True, "download": "${{ needs.answer.result != 'success' }}"}


# ---- tokens ----

def test_permissions_are_empty_at_the_top_and_no_job_has_both_a_model_and_a_write_token():
    assert flow()["permissions"] == {}
    assert flow()["jobs"]["answer"]["permissions"] == {"contents": "read"}
    # issues: write is Bot-MArley's, through BOT_TOKEN; the job's own token writes only this repo's state
    assert flow()["jobs"]["act"]["permissions"] == flow()["jobs"]["publish"]["permissions"] == {"contents": "write"}
    assert places(r"(?i)secrets") == {
        "answer/Gather what the writer reads/env/GH_MODELS_TOKEN", "answer/Write the answer/env/COPILOT_GITHUB_TOKEN",
        "act/Post and save/env/BOT_TOKEN", "act/Post and save/env/ALARM_WEBHOOK_URL", "publish/Publish/env/BOT_TOKEN",
        "publish/Publish/env/ALARM_WEBHOOK_URL"}
    assert step("answer", "Gather what the writer reads")["env"]["GH_MODELS_TOKEN"] == "${{ secrets.GH_MODELS_TOKEN }}"
    assert step("answer", "Write the answer")["env"]["COPILOT_GITHUB_TOKEN"] == "${{ secrets.COPILOT_GITHUB_TOKEN }}"
    assert step("act", "Post and save")["env"]["BOT_TOKEN"] == "${{ secrets.BOT_GITHUB_TOKEN }}"
    assert step("act", "Post and save")["env"]["ALARM_WEBHOOK_URL"] == "${{ secrets.ALARM_WEBHOOK_URL }}"
    assert places(r"(?i)github\s*\.\s*token|github\s*\[|toJSON") == {
        "answer/Gather what the writer reads/env/READ_TOKEN", "act/Post and save/env/STATE_TOKEN", "publish/Publish/env/STATE_TOKEN"}
    for name, job in flow()["jobs"].items():
        model = any(re.search(r"\bawf\b|COPILOT|sandbox", text) for _, text in respond.strings(job))
        writes = "write" in job["permissions"].values() or any("BOT_GITHUB_TOKEN" in text for _, text in respond.strings(job))
        assert not (model and writes), name
    assert [name for name, job in flow()["jobs"].items() if any("awf" in text for _, text in respond.strings(job))] == ["answer"]


def test_every_steps_env_is_the_one_listed():
    outcomes = " ".join(f"{s['id']}=${{{{ steps.{s['id']}.outcome }}}}" for s in steps("answer") if "id" in s)
    there = "${{ steps.download.outcome == 'success' && '/home/runner/bot-answer/%s' || '' }}"
    envs = {
        "check": {**GIVEN, "SUPPORT_SCRIPTS_SHA": "${{ vars.SUPPORT_SCRIPTS_SHA }}"},
        # Only what support_gather reads: the other inputs are act's to check
        "gather": {"REQUEST": "${{ inputs.request }}", "READ_TOKEN": "${{ github.token }}", "GH_MODELS_TOKEN": "${{ secrets.GH_MODELS_TOKEN }}",
                   "SUPPORT_SCRIPTS": SUPPORT_SCRIPTS, "WRITER_MODEL": "${{ vars.WRITER_MODEL }}", "SUPPORT_CHECK_MODEL": "${{ vars.SUPPORT_CHECK_MODEL }}"},
        "write": {"IMAGE_TAG": "${{ steps.sandbox.outputs.image-tag }}", "COPILOT_GITHUB_TOKEN": "${{ secrets.COPILOT_GITHUB_TOKEN }}"},
        "copy": {"WRITE": "${{ steps.gather.outputs.write }}"},
        "Say what happened": {"OUTCOMES": outcomes, "STARTED": "${{ steps.check.outputs.at }}", "FOLDERS": "${{ steps.folders.outputs.at }}",
                              "REMOVED": "${{ steps.remove.outputs.at }}", "SEARCHED": "${{ steps.after.outputs.at }}"},
        "post": {**GIVEN, "GATHERED": there % "gathered.json", "RESULT": there % "result.json", "BOT_TOKEN": "${{ secrets.BOT_GITHUB_TOKEN }}",
                 "STATE_TOKEN": "${{ github.token }}", "ALARM_WEBHOOK_URL": "${{ secrets.ALARM_WEBHOOK_URL }}",
                 "SUPPORT_ISSUES": "${{ vars.SUPPORT_ISSUES }}", "SUPPORT_REPLAY": "${{ vars.SUPPORT_REPLAY }}"},
        "replay": {"ISSUE": GIVEN["ISSUE"], "REQUEST_ID": GIVEN["REQUEST_ID"]},
        "Publish": {"ISSUE": GIVEN["ISSUE"], "REQUEST_ID": GIVEN["REQUEST_ID"], "EVIDENCE": "/home/runner/replay-evidence",
                    "BOT_TOKEN": "${{ secrets.BOT_GITHUB_TOKEN }}", "STATE_TOKEN": "${{ github.token }}",
                    "ALARM_WEBHOOK_URL": "${{ secrets.ALARM_WEBHOOK_URL }}", "SUPPORT_ISSUES": "${{ vars.SUPPORT_ISSUES }}",
                    "SUPPORT_REPLAY": "${{ vars.SUPPORT_REPLAY }}", "SUPPORT_PUBLISH": "${{ vars.SUPPORT_PUBLISH }}"},
    }
    assert {key(s): s.get("env", {}) for job in ORDER for s in steps(job)} == {name: envs.get(name, {}) for job in ORDER for name, _ in ORDER[job]}
    # The name's own place is its mapping's
    assert places(r"GH_MODELS_TOKEN") == {"answer/Gather what the writer reads/env", "answer/Gather what the writer reads/env/GH_MODELS_TOKEN"}


def test_the_copilot_step_execs_awf_and_nothing_else():
    written = step("answer", "Write the answer")
    assert written == {
        "name": "Write the answer", "id": "write", "if": "steps.gather.outputs.write == 'true'", "continue-on-error": True, "timeout-minutes": 40,
        "env": {"IMAGE_TAG": "${{ steps.sandbox.outputs.image-tag }}", "COPILOT_GITHUB_TOKEN": "${{ secrets.COPILOT_GITHUB_TOKEN }}"},
        "run": TOKEN_RUN}
    # respond's, but for the mode and the agent's limit
    theirs = respond.step("write", "Write the answer")
    assert {**theirs, "timeout-minutes": 40, "run": TOKEN_RUN} == written
    assert theirs["run"].replace("--agent-timeout 10 --max-ai-credits 150", "--agent-timeout 38 --max-ai-credits 450").replace("sandbox_run.py respond", "sandbox_run.py support") == TOKEN_RUN
    run = written["run"].replace("\\\n", " ").strip().split("\n")
    assert len(run) == 4 and run[0].startswith("[[ ") and run[1].startswith("export ") and run[2] == respond.CLOSED.strip() and run[3].startswith("exec awf ")
    assert not re.search(r"[;&|`]|\$\(|<", run[3][:run[3].index(" > ")]) and run[3].endswith('> "$BOT_LOGS/stdout" 2> "$BOT_LOGS/stderr"')
    assert " --max-ai-credits 450 " in run[3] and " -- python3 -I /opt/bot/sandbox_run.py support > " in run[3]


# Each as respond has it, and in respond's order: what changes is only what is respond's own
SAME = ["remove", "write", "after", "wipe", "deep", "search", "copy", "answer", "upload", "Say what happened", "Remove what the sandbox wrote"]


def test_every_search_and_wipe_step_of_respond_is_here_in_the_same_order():
    theirs, ours = steps("write", "respond.yml"), steps("answer")
    assert [key(s) for s in theirs if key(s) in SAME] == [key(s) for s in ours if key(s) in SAME] == SAME
    # After gathering, the same steps in the same order, and nothing else
    assert [key(s) for s in ours][[key(s) for s in ours].index("gather"):] == [key(s) for s in theirs][[key(s) for s in theirs].index("gather"):]
    by_key = {key(s): s for s in ours}
    for s in theirs:
        if key(s) not in SAME:
            continue
        mine = dict(by_key[key(s)])
        if key(s) == "write":
            mine = {**mine, "timeout-minutes": s["timeout-minutes"], "run": s["run"]}
        if key(s) == "upload":
            assert mine["with"] == {**s["with"], "name": ARTIFACT}
            mine = {**mine, "with": s["with"]}
        if key(s) == "Say what happened":
            def pairs(text):
                return re.findall(r"([\w-]+)=\$\{\{ steps\.([\w-]+)\.outcome \}\}", text)
            assert pairs(mine["env"]["OUTCOMES"]) == [*pairs(s["env"]["OUTCOMES"])[:3], ("support", "support"), ("requests", "requests"),
                                                      *pairs(s["env"]["OUTCOMES"])[3:]]
            assert len(pairs(s["env"]["OUTCOMES"])) == len(s["env"]["OUTCOMES"].split()) // 3 == 16
            mine = {**mine, "env": {**mine["env"], "OUTCOMES": s["env"]["OUTCOMES"]}}
        if key(s) == "Remove what the sandbox wrote":
            theirs_words, at = s["run"].replace("\\\n", " ").split(), s["run"].split().index('"$RUNNER_TEMP/copilot.tgz"') + 1
            assert mine["run"].replace("\\\n", " ").split() == [*theirs_words[:at], '"$RUNNER_TEMP/support-venv"', *theirs_words[at:]]
            mine = {**mine, "run": s["run"]}
        assert mine == s, key(s)
    # The first three as well, and the checkout of this repo
    for name in ("checkout", "sandbox", "folders"):
        assert by_key[name] == {key(s): s for s in theirs}[name]


def test_the_cleaning_runs_whatever_failed_while_there_was_a_sandbox():
    for name in ("after", "wipe", "deep", "search"):
        assert {key(s): s for s in steps("answer")}[name]["if"] == respond.CLEANING
    assert step("answer", "Say what happened")["if"] == step("answer", "Remove what the sandbox wrote")["if"] == "always()"


# ---- what reaches a shell ----

def test_no_issue_text_or_model_output_reaches_a_run_step_through_expressions():
    assert runs() and not [path for path, text in runs() if "${{" in text]
    for path, text in runs():
        # Only the token step names them, to close them
        assert not re.search(r"(?i)GITHUB_(ENV|PATH|STATE|STEP_SUMMARY)|BASH_ENV", text.replace(respond.CLOSED, "") if path[-2] == "Write the answer" else text)
        assert set(re.findall(r"::([\w-]+)(?: [^:]*)?::|(##\[)", text)) <= {("error", "")}
    # The inputs are numbers, IDs, fixed words and base64, and go to a step only through its env
    found = {("/".join(part for part in path if part not in ("jobs", "steps")), i)
             for path, text in respond.strings(flow()) for i in re.findall(r"inputs\s*(?:\.\s*(\w+)|\W)", text) if path[:1] != ("True",)}
    env = {(f"{where}/env/{name}", value) for where in ("answer/Check the dispatch", "act/Post and save") for name, value in INPUTS.items()}
    names = {("run-name", "request_id"), ("run-name", "attempt"), ("concurrency/group", "issue"), ("act/concurrency/group", "issue"),
             ("answer/Hand over the answer/with/name", "request_id"), ("answer/Hand over the answer/with/name", "attempt"),
             ("act/Get what was written/with/name", "request_id"), ("act/Get what was written/with/name", "attempt")}
    names |= {("publish/concurrency/group", "issue"), ("publish/Publish/env/ISSUE", "issue"), ("publish/Publish/env/REQUEST_ID", "request_id"),
              ("replay/Replay the timer/env/ISSUE", "issue"), ("replay/Replay the timer/env/REQUEST_ID", "request_id")}
    assert found == env | names | {("answer/Gather what the writer reads/env/REQUEST", "request")}
    assert not places(r"github\s*\.\s*event")
    # Of the steps' outputs only gather's word, the times, the image's tag and the outcomes are read
    outputs = {m for _, text in respond.strings(flow()) for m in re.findall(r"steps\.([\w-]+)\.outputs\.([\w-]+)", text)}
    assert outputs == {("gather", "write"), ("check", "at"), ("folders", "at"), ("remove", "at"), ("after", "at"), ("sandbox", "image-tag"),
                       ("post", "recipe"), ("replay", "state")}


def test_the_scripts_run_by_the_jobs():
    assert step("answer", "Gather what the writer reads")["run"] == GATHER_RUN
    assert step("answer", "Gather what the writer reads")["timeout-minutes"] == 10
    assert step("act", "Post and save")["run"].strip() == "python3 -I scripts/support_act.py" and "if" not in step("act", "Post and save")
    assert step("answer", "Install requests")["run"] == REQUESTS_RUN and set(step("answer", "Install requests")) == {"name", "id", "timeout-minutes", "run"}


def test_the_artifact():
    assert step("answer", "Hand over the answer")["with"] == {"name": ARTIFACT, "path": "/home/runner/bot-answer", "retention-days": 1, "if-no-files-found": "error"}
    assert step("act", "Get what was written")["with"] == {"name": ARTIFACT, "path": "/home/runner/bot-answer"}


def test_the_act_job_is_responds_but_for_its_group_permissions_and_script():
    theirs, ours = parsed("respond.yml")["jobs"]["act"], flow()["jobs"]["act"]
    assert {k: v for k, v in ours.items() if k not in ("needs", "permissions", "concurrency", "steps", "outputs")} == {
        k: v for k, v in theirs.items() if k not in ("needs", "permissions", "concurrency", "steps")}
    download, checkout, _ = steps("act")
    assert {**download, "with": {}, "continue-on-error": ""} == {**theirs["steps"][0], "with": {}, "continue-on-error": ""}
    assert checkout == theirs["steps"][1]


def test_replay_receives_only_the_recipe_after_act_on_a_fresh_read_only_runner():
    job = flow()["jobs"]["replay"]
    assert flow()["jobs"]["act"]["outputs"] == {"recipe": "${{ steps.post.outputs.recipe }}"}
    assert job["needs"] == "act" and job["runs-on"] == "ubuntu-latest" and job["permissions"] == {"contents": "read"}
    assert " ".join(job["if"].split()) == ("vars.SUPPORT_REPLAY == 'on' && needs.act.outputs.recipe == 'prequeued-sleep' "
                                         "&& github.ref == 'refs/heads/main' && github.run_attempt == 1")
    scripts, build, server, run, upload = job["steps"]
    assert scripts["with"]["persist-credentials"] is False
    assert build["run"] == "docker build -t support-replay - < scripts/support-replay.Dockerfile"
    assert server["with"] == {"repository": "music-assistant/server", "ref": "dev", "path": "server", "persist-credentials": False}
    assert run["run"] == "python3 -I scripts/support_replay.py"
    assert upload["if"] == "always()" and upload["with"]["path"] == "evidence" and upload["with"]["retention-days"] == 7
    assert job["outputs"] == {"state": "${{ steps.replay.outputs.state }}"}


def test_publish_reads_the_evidence_of_its_own_run_and_runs_only_after_a_passing_candidate():
    job, act = flow()["jobs"]["publish"], flow()["jobs"]["act"]
    assert job["needs"] == ["act", "replay"] and job["runs-on"] == "ubuntu-latest" and job["timeout-minutes"] == 5
    assert set(job) == {"name", "needs", "if", "runs-on", "timeout-minutes", "permissions", "concurrency", "steps"}
    # act's group: one issue's status is written by one job at a time
    assert job["concurrency"] == act["concurrency"]
    for publish in ("on", "off", "", "On"):
        for replay in ("on", "off"):
            for state in ("candidate-passed", "reproduced", "skipped", "failed", ""):
                for ref, attempt in (("refs/heads/main", 1), ("refs/heads/other", 1), ("refs/heads/main", 2)):
                    values = {"vars.SUPPORT_PUBLISH": publish, "vars.SUPPORT_REPLAY": replay, "needs.replay.outputs.state": state,
                              "github.ref": ref, "github.run_attempt": attempt}
                    wanted = publish.lower() == replay == "on" and state == "candidate-passed" and ref == "refs/heads/main" and attempt == 1
                    assert respond.evaluate(job["if"], values, True, False) == wanted, values
    download, scripts, run = job["steps"]
    assert download["with"] == {"name": "support-replay-${{ github.run_id }}", "path": "/home/runner/replay-evidence"}
    assert "continue-on-error" not in download and scripts == steps("act")[1]
    assert run["run"] == "python3 -I scripts/support_publish.py" and "if" not in run


# ---- the checks of the actor, the ref and the run ----

def test_actor_ref_and_run_attempt_are_checked_in_both_jobs():
    assert step("answer", "Check the dispatch")["run"] == CHECK_RUN
    assert [key(s) for s in steps("answer")][0] == "check" and "if" not in steps("answer")[0]
    assert flow()["jobs"]["act"]["if"] == parsed("respond.yml")["jobs"]["act"]["if"]
    for result in ("success", "failure", "cancelled", "skipped"):
        for ref in ("refs/heads/main", "refs/heads/other", ""):
            for actor in (*respond.ACTORS, "alice", ""):
                for attempt in ("1", "2", "11", ""):
                    values = {"github.ref": ref, "github.actor": actor, "github.triggering_actor": actor, "needs.answer.result": result,
                              "github.run_attempt": attempt}
                    runs_act = respond.evaluate(flow()["jobs"]["act"]["if"], values, result == "success", result == "cancelled")
                    assert runs_act == (ref == "refs/heads/main" and actor in respond.ACTORS and attempt == "1")


GOOD = {"GITHUB_ACTOR": "github-actions[bot]", "GITHUB_TRIGGERING_ACTOR": "github-actions[bot]", "GITHUB_REF": "refs/heads/main", "GITHUB_RUN_ATTEMPT": "1",
        "ISSUE": "12", "REQUEST_ID": "support-12-reply-345", "ATTEMPT": "1", "LAST": "false", "REQUEST": "eyJhIjogMX0=", "SUPPORT_SCRIPTS_SHA": "0123456789abcdef" * 2 + "01234567"}


def check(tmp_path, env):
    return respond.bash(step("answer", "Check the dispatch")["run"], tmp_path, **env)


@linux
@pytest.mark.parametrize("change", [{}, {"GITHUB_ACTOR": "Bot-MArley"}, {"GITHUB_TRIGGERING_ACTOR": "Bot-MArley"}, {"REQUEST_ID": "support-12-new-0123456789ab"},
                                    {"REQUEST_ID": "support-12-edited-abcdef012345"}, {"REQUEST_ID": "support-12-team-99999999999"}, {"ATTEMPT": "2", "LAST": "true"}],
                         ids=str)
def test_a_good_dispatch_passes(tmp_path, change):
    done = check(tmp_path, {**GOOD, **change})
    assert done.returncode == 0 and done.stdout == done.stderr == ""
    assert re.fullmatch(r"at=[0-9]{10}\n", (tmp_path / "output").read_text())


@linux
@pytest.mark.parametrize("more", [{}, {"attempt": 2}, {"event": "new", "request_id": "support-12-new-0123456789ab", "comments": [], "requested_by": None}])
def test_what_the_router_sends_passes(tmp_path, monkeypatch, more):
    sent = dispatched(monkeypatch, **more)
    assert check(tmp_path, {**GOOD, **{name: sent[value] for name, value in INPUTS.items()}}).returncode == 0


BAD = [
    ("GITHUB_ACTOR", ["alice", "", "bot-marley", "Bot-MArley2"]),
    ("GITHUB_TRIGGERING_ACTOR", ["alice", ""]),
    ("GITHUB_REF", ["refs/heads/other", "refs/tags/main", ""]),
    ("GITHUB_RUN_ATTEMPT", ["2", "0", ""]),
    ("ISSUE", ["0", "012", "-1", "", "12 ", "12\n", "$(id)", "13"]),
    ("REQUEST_ID", ["support-13-reply-345", "support-12-reply-", "support-12-comment-345", "support-12-reply-34g", "support-12-reply-" + "1" * 21,
                    "server-12-issue-345", "support-12-reply-345\n", " support-12-reply-345", "Support-12-reply-345", "support-12-REPLY-345", ""]),
    ("ATTEMPT", ["0", "01", "", "x", "1\n", "1234567890"]),
    ("LAST", ["", "True", "1", "true\n"]),
    ("REQUEST", ["", "{}", "a b", "YQ===", "$(id)"]),
    ("SUPPORT_SCRIPTS_SHA", ["", "main", "0123456", "0123456789ABCDEF" * 2 + "01234567", "0123456789abcdef" * 2 + "012345678",
                             "0123456789abcdef" * 2 + "0123456\n", "0123456789abcdef" * 2 + "0123456g"]),
]


@linux
@pytest.mark.parametrize("change", [{name: value} for name, values in BAD for value in values], ids=ascii)
def test_a_bad_dispatch_is_refused_in_fixed_words(tmp_path, change):
    done = check(tmp_path, {**GOOD, **change})
    assert done.returncode == 1 and done.stderr == ""
    assert re.fullmatch(r"::error::[A-Za-z0-9 _]+\n", done.stdout)


@linux
@pytest.mark.parametrize("name", [*INPUTS, "SUPPORT_SCRIPTS_SHA", "GITHUB_ACTOR", "GITHUB_TRIGGERING_ACTOR", "GITHUB_REF", "GITHUB_RUN_ATTEMPT"])
def test_a_missing_value_is_refused(tmp_path, name):
    assert check(tmp_path, {k: v for k, v in GOOD.items() if k != name}).returncode != 0


@linux
@pytest.mark.parametrize("job, name", [(job, s["name"]) for job in ORDER for s in steps(job) if "run" in s] if (respond.WORKFLOWS / "support.yml").exists() else [])
def test_every_script_is_valid_bash(tmp_path, job, name):
    (tmp_path / "step.sh").write_text(step(job, name)["run"])
    subprocess.run(["bash", "-n", tmp_path / "step.sh"], check=True, timeout=30)


# ---- support's scripts ----

def test_the_support_checkout_is_pinned_to_a_full_sha_and_keeps_no_credentials():
    s = step("answer", "Check out support's triage scripts")
    assert s["uses"] == CHECKOUT and "env" not in s and "if" not in s
    assert s["with"] == {"repository": "music-assistant/support", "ref": "${{ vars.SUPPORT_SCRIPTS_SHA }}", "path": "support-scripts",
                         "sparse-checkout": ".github/scripts", "persist-credentials": False}
    # The variable is a full SHA, or the run stops before anything is checked out
    assert "SUPPORT_SCRIPTS_SHA must be a full commit SHA" in step("answer", "Check the dispatch")["run"]
    assert places(r"SUPPORT_SCRIPTS_SHA") == {"answer/Check the dispatch/env", "answer/Check the dispatch/env/SUPPORT_SCRIPTS_SHA",
                                              "answer/Check the dispatch/run", "answer/Check out support's triage scripts/with/ref"}
    # After the sandbox's install, which wants nothing but this repo's scripts checked out before it, and outside the box
    names = [key(s) for s in steps("answer")]
    assert names.index("checkout") < names.index("sandbox") < names.index("support") < names.index("requests") < names.index("folders") < names.index("gather")
    assert step("answer", "Gather what the writer reads")["env"]["SUPPORT_SCRIPTS"] == SUPPORT_SCRIPTS
    assert not s["with"]["path"].startswith("box") and flow()["jobs"]["answer"]["env"]["BOT_BOX"] == "${{ github.workspace }}/box"


def test_nothing_is_installed_as_root_or_into_the_systems_python():
    assert step("answer", "Install requests")["run"] == REQUESTS_RUN
    for path, text in runs():
        assert not re.search(r"break-system-packages|sudo[^\n]*pip|pip[^\n]*--user", text), path
    assert [path[-2] for path, text in runs() if re.search(r"\bpip\b", text)] == ["Install requests", "Install graphify"]


def test_only_gather_runs_the_venvs_python_and_the_end_removes_it():
    assert {path[-2] for path, text in runs() if "support-venv" in text} == {"Install requests", "Gather what the writer reads", "Remove what the sandbox wrote"}
    assert ' "$RUNNER_TEMP/support-venv" ' in step("answer", "Remove what the sandbox wrote")["run"]
    # Every other Python is the system's, but for graphify's own venv
    for path, text in runs():
        if path[-2] not in ("Install requests", "Gather what the writer reads", "Install graphify"):
            assert not re.search(r"bin/python|venv", text.replace(' "$RUNNER_TEMP/support-venv"', "").replace("$RUNNER_TEMP/code-map-venv", "")), path


def test_the_code_map_is_made_from_the_tracebacks_after_gather_without_a_token():
    assert [step("answer", name) for name in ("Install graphify", "Map the code")] == code_map_steps(
        "support", "vars.CODE_MAP == 'on' && steps.gather.outputs.write == 'true'")
    # respond's, but for the mode
    assert [{**respond.step("write", name), "run": respond.step("write", name)["run"].replace(" review ", " support ")}
            for name in ("Install graphify", "Map the code")] == code_map_steps("support", "vars.CODE_MAP == 'on' && steps.gather.outputs.write == 'true'")


def requirements():
    """The file's requirements, each with its continuation lines joined."""
    text = REQUIREMENTS.read_text(encoding="utf-8").replace("\r\n", "\n")
    return [line for line in text.replace(" \\\n", " ").split("\n") if line.strip() and not line.startswith("#")]


def test_the_requirements_pin_every_package_exactly_with_hashes():
    lines = requirements()
    for line in lines:
        assert re.fullmatch(r"[a-z0-9-]+==[0-9][0-9a-z.]* +(--hash=sha256:[0-9a-f]{64} *)+", line), line
    pinned = dict(line.split()[0].split("==") for line in lines)
    assert set(pinned) == {"requests", "certifi", "charset-normalizer", "idna", "urllib3"}
    # One exact 2.x in support's range, requests>=2.31,<3
    assert pinned["requests"] == "2.34.2" and (2, 31) <= tuple(map(int, pinned["requests"].split(".")))[:2] < (3,)


# ---- support-daily.yml: the sweep and SUPPORT.md ----

SWEEP_CRON, DASHBOARD_CRON = "0 7 * * *", "15 * * * *"
PIN_RUN = '[[ $SUPPORT_SCRIPTS_SHA =~ ^[0-9a-f]{40}$ ]] || { echo "::error::SUPPORT_SCRIPTS_SHA must be a full commit SHA"; exit 1; }\n'


def daily():
    return parsed("support-daily.yml")


def daily_step(job, name):
    found, = [s for s in steps(job, "support-daily.yml") if s["name"] == name]
    return found


def test_daily_runs_on_its_two_schedules_and_by_hand_with_no_permissions_at_the_top():
    assert set(daily()) == {"name", True, "permissions", "defaults", "jobs"}
    assert daily()[True] == {"schedule": [{"cron": SWEEP_CRON}, {"cron": DASHBOARD_CRON}], "workflow_dispatch": None}
    assert daily()["permissions"] == {} and daily()["defaults"] == {"run": {"shell": "bash"}}
    assert set(daily()["jobs"]) == {"sweep", "dashboard", "fixes"}
    assert daily()["jobs"]["sweep"]["permissions"] == daily()["jobs"]["fixes"]["permissions"] == {"contents": "read"}
    # Only to write SUPPORT.md on main, through a pull request it merges: Bot-MArley's token is the sweep's, and the dashboard has none
    assert daily()["jobs"]["dashboard"]["permissions"] == {"contents": "write", "pull-requests": "write"}
    for name, job in daily()["jobs"].items():
        assert set(job) == {"name", "if", "runs-on", "timeout-minutes", "permissions", "concurrency", "steps"}, name
        assert job["concurrency"] == {"group": f"support-{name}", "cancel-in-progress": False}
        assert sum(s["timeout-minutes"] for s in job["steps"]) <= job["timeout-minutes"]


@pytest.mark.parametrize("job, cron", [("sweep", SWEEP_CRON), ("dashboard", DASHBOARD_CRON)])
def test_each_job_runs_on_its_schedule_or_by_hand_and_only_while_support_issues_is_on(job, cron):
    for switch in ("on", "On", "off", "", "true"):
        for event, schedule in (("schedule", SWEEP_CRON), ("schedule", DASHBOARD_CRON), ("workflow_dispatch", ""), ("push", "")):
            values = {"vars.SUPPORT_ISSUES": switch, "github.event_name": event, "github.event.schedule": schedule}
            runs_job = respond.evaluate(daily()["jobs"][job]["if"], values, True, False)
            assert runs_job == (switch.lower() == "on" and (event == "workflow_dispatch" or event == "schedule" and schedule == cron)), values


def test_daily_secrets_tokens_and_uses():
    found = {"/".join(part for part in path if part not in ("jobs", "steps"))
             for path, text in respond.strings(daily()) if re.search(r"(?i)secrets|github\s*\.\s*token", text)}
    assert found == {"sweep/Remind and close/env/BOT_TOKEN", "sweep/Remind and close/env/STATE_TOKEN", "dashboard/Build SUPPORT.md/env/STATE_TOKEN",
                     "fixes/Follow fixes/env/BOT_TOKEN", "fixes/Follow fixes/env/STATE_TOKEN"}
    assert daily_step("fixes", "Follow fixes")["env"] == {"BOT_TOKEN": "${{ secrets.BOT_GITHUB_TOKEN }}", "STATE_TOKEN": "${{ github.token }}",
                                                          "SUPPORT_ISSUES": "${{ vars.SUPPORT_ISSUES }}", "SUPPORT_PUBLISH": "${{ vars.SUPPORT_PUBLISH }}"}
    assert daily_step("sweep", "Remind and close")["env"] == {
        "BOT_TOKEN": "${{ secrets.BOT_GITHUB_TOKEN }}", "STATE_TOKEN": "${{ github.token }}", "SUPPORT_SCRIPTS": SUPPORT_SCRIPTS,
        "SUPPORT_ISSUES": "${{ vars.SUPPORT_ISSUES }}"}
    assert daily_step("dashboard", "Build SUPPORT.md")["env"] == {"STATE_TOKEN": "${{ github.token }}", "SUPPORT_ISSUES": "${{ vars.SUPPORT_ISSUES }}"}
    uses = [text for path, text in respond.strings(daily()) if path and path[-1] == "uses"]
    assert uses and all(re.fullmatch(r"[\w-]+/[\w-]+@[0-9a-f]{40}", u) for u in uses)
    texts = [(path, text) for path, text in respond.strings(daily()) if path and path[-1] == "run"]
    assert texts and not [path for path, text in texts if "${{" in text]


def test_the_sweep_checks_out_supports_scripts_and_installs_requests_as_support_yml_does():
    assert [s["name"] for s in steps("sweep", "support-daily.yml")] == [
        "Check the pin", "Check out the scripts", "Check out support's triage scripts", "Install requests", "Remind and close"]
    assert daily_step("sweep", "Check the pin")["env"] == {"SUPPORT_SCRIPTS_SHA": "${{ vars.SUPPORT_SCRIPTS_SHA }}"}
    # support.yml's check of the pin
    assert daily_step("sweep", "Check the pin")["run"] == PIN_RUN and "[[ $SUPPORT_SCRIPTS_SHA =~ ^[0-9a-f]{40}$ ]] ||" in CHECK_RUN
    ours, theirs = daily_step("sweep", "Check out support's triage scripts"), step("answer", "Check out support's triage scripts")
    assert {k: v for k, v in ours.items() if k != "id"} == {k: v for k, v in theirs.items() if k != "id"}
    ours, theirs = daily_step("sweep", "Install requests"), step("answer", "Install requests")
    assert ours["run"] == theirs["run"] == REQUESTS_RUN
    assert daily_step("sweep", "Check out the scripts")["with"] == {"persist-credentials": False, "sparse-checkout": "/scripts/\n",
                                                                     "sparse-checkout-cone-mode": False}
    assert daily_step("sweep", "Remind and close")["run"] == f'{VENV}/bin/python" -I scripts/support_sweep.py'


def test_the_dashboard_job_runs_the_systems_python_on_this_repos_scripts():
    assert [s["name"] for s in steps("dashboard", "support-daily.yml")] == ["Check out the scripts", "Build SUPPORT.md"]
    assert daily_step("dashboard", "Check out the scripts") == daily_step("sweep", "Check out the scripts")
    assert daily_step("dashboard", "Build SUPPORT.md")["run"] == "python3 -I scripts/support_dashboard.py"


def test_the_fixes_job_runs_hourly_only_while_support_issues_and_support_publish_are_on():
    assert [s["name"] for s in steps("fixes", "support-daily.yml")] == ["Check out the scripts", "Follow fixes"]
    assert daily_step("fixes", "Check out the scripts") == daily_step("sweep", "Check out the scripts")
    assert daily_step("fixes", "Follow fixes")["run"] == "python3 -I scripts/support_fix.py"
    for issues in ("on", "off"):
        for publish in ("on", "off", ""):
            for event, schedule in (("schedule", SWEEP_CRON), ("schedule", DASHBOARD_CRON), ("workflow_dispatch", "")):
                values = {"vars.SUPPORT_ISSUES": issues, "vars.SUPPORT_PUBLISH": publish, "github.event_name": event,
                          "github.event.schedule": schedule}
                wanted = issues == publish == "on" and (event == "workflow_dispatch" or schedule == DASHBOARD_CRON)
                assert respond.evaluate(daily()["jobs"]["fixes"]["if"], values, True, False) == wanted, values


@linux
@pytest.mark.parametrize("value, right", [("0123456789abcdef" * 2 + "01234567", 0), ("", 1), ("main", 1), ("0123456789ABCDEF" * 2 + "01234567", 1)])
def test_the_pin_check(tmp_path, value, right):
    done = respond.bash(daily_step("sweep", "Check the pin")["run"], tmp_path, SUPPORT_SCRIPTS_SHA=value)
    assert done.returncode == right


def test_the_relay_sends_only_an_event_type_and_ignores_bots_and_prs():
    relay = yaml.safe_load((HERE / "fixtures" / "support" / "marley-relay.yml").read_text(encoding="utf-8"))
    assert relay[True] == {"issues": {"types": ["opened", "edited", "reopened"]}, "issue_comment": {"types": ["created"]}}
    assert relay["permissions"] == {} and set(relay["jobs"]) == {"wake"}
    condition = " ".join(relay["jobs"]["wake"]["if"].split())
    for part in ("github.repository_owner == 'music-assistant'", "!github.event.issue.pull_request",
                 "github.event.sender.type == 'User'", "github.event.sender.id != 344840164"):
        assert part in condition
    sent = [s for s in relay["jobs"]["wake"]["steps"] if "run" in s]
    run, = sent
    assert run["run"].count("-f ") == 1 and "-f event_type=support-wake" in run["run"]
    assert "client_payload" not in run["run"] and "${{" not in run["run"] and "-F" not in run["run"]
    assert run["env"] == {"GH_TOKEN": "${{ steps.token.outputs.token }}"}
    assert "repos/music-assistant/pr-triage/dispatches" in run["run"]
