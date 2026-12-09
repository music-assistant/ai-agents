"""Tests for dashboard.yml: its triggers, permissions, switch and what the build is told. Run: python -m pytest scripts/test_dashboard_workflow.py"""

import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from test_respond_workflow import CHECKOUT, CLEANING, COPY_RUN, DOWNLOAD, TOKEN_RUN, UPLOAD, Loader, strings  # noqa: E402

import needs_triage  # noqa: E402
import yaml  # noqa: E402

WORKFLOWS = HERE.parent / ".github/workflows"
FLOW = yaml.load((WORKFLOWS / "dashboard.yml").read_text(encoding="utf-8"), Loader)
GATE = yaml.load((WORKFLOWS / "triage-gate.yml").read_text(encoding="utf-8"), Loader)
RESPOND = yaml.load((WORKFLOWS / "respond.yml").read_text(encoding="utf-8"), Loader)
JOB = FLOW["jobs"]["build"]
BUILD, = [s for s in JOB["steps"] if s.get("id") == "build"]
SUMMARISE, SAVE = FLOW["jobs"]["summarise"], FLOW["jobs"]["save-summaries"]


def test_triggers():
    on = FLOW[True]
    assert on == {"schedule": [{"cron": "15 * * * *"}], "workflow_dispatch": None}


def test_permissions_minimal():
    assert FLOW["permissions"] == {}
    # actions: the board and queue dispatches, in shadow too (R22); pull-requests: main's files go through a pull request
    assert JOB["permissions"] == {"contents": "write", "actions": "write", "pull-requests": "write"}
    assert set(FLOW["jobs"]) == {"build", "summarise", "save-summaries"}


def test_the_gate_holds_on_the_build_jobs_name():
    assert JOB["name"] == needs_triage.BUILD_JOB


def test_concurrency_group():
    assert FLOW["concurrency"] == {"group": "dashboard", "cancel-in-progress": False}


def test_build_runs_in_shadow_and_github():
    assert JOB["if"] == """contains(fromJSON('["shadow","github"]'), vars.TRIAGE_BY)"""
    assert JOB["timeout-minutes"] == 10
    assert BUILD["env"]["DASHBOARD_BY"] == "${{ vars.DASHBOARD_BY }}"


def test_checkout_pinned_without_credentials():
    checkout = JOB["steps"][0]
    assert checkout["uses"] == "actions/checkout@9c091bb21b7c1c1d1991bb908d89e4e9dddfe3e0"
    assert checkout["with"]["persist-credentials"] is False
    assert BUILD["run"] == "python3 -I scripts/dashboard_build.py"


def test_env_names_match_gate():
    gate_env = GATE["jobs"]["gate"]["steps"][-1]["env"]
    env = BUILD["env"]
    assert set(env) == {"TRIAGE_BY", "DASHBOARD_BY", "PUSHES_BY", "REVIEWS_BY", "BOT_TOKEN", "STATE_TOKEN"}
    for name, value in env.items():
        assert gate_env[name] == value


def test_every_required_env_var_is_provided():
    source = (HERE / "dashboard_build.py").read_text(encoding="utf-8")
    required = set(re.findall(r'os\.environ\[\s*"(\w+)"\s*\]', source))
    assert required
    provided = set(BUILD["env"]) | {"GITHUB_REPOSITORY", "GITHUB_OUTPUT", "RUNNER_TEMP"}  # Actions sets these itself
    assert required <= provided, required - provided


def respond_step(name):
    found, = [s for s in RESPOND["jobs"]["write"]["steps"] if s["name"] == name]
    return found


def step(job, name):
    found, = [s for s in job["steps"] if s["name"] == name]
    return found


def places(pattern):
    """Where dashboard.yml has it: "job/step/..." without the words jobs and steps."""
    return {"/".join(part for part in path if part not in ("jobs", "steps")) for path, text in strings(FLOW) if re.search(pattern, text)}


def test_summarise_jobs():
    assert JOB["outputs"] == {"summarise": "${{ steps.build.outputs.summarise }}"}
    assert (SUMMARISE["needs"], SUMMARISE["if"]) == ("build", "needs.build.outputs.summarise == 'true'")
    assert SAVE["needs"] == ["build", "summarise"]
    assert SUMMARISE["permissions"] == {"contents": "read"} and SAVE["permissions"] == {"contents": "write"}
    assert {name for name, job in FLOW["jobs"].items() if "write" in job["permissions"].values()} == {"build", "save-summaries"}
    uses = {text for path, text in strings(FLOW) if path and path[-1] == "uses"}
    assert uses == {CHECKOUT, UPLOAD, DOWNLOAD, "./.github/actions/sandbox"}
    # The Copilot token only in the step that starts awf, and no other secret but the build's
    token_step = "summarise/Write the summaries"
    assert places("COPILOT") == {f"{token_step}/env", f"{token_step}/env/COPILOT_GITHUB_TOKEN", f"{token_step}/run"}
    assert places(r"(?i)secrets") == {"build/Build the dashboard/env/BOT_TOKEN", "summarise/Write the summaries/env/COPILOT_GITHUB_TOKEN"}
    assert places(r"(?i)github\s*\.\s*token") == {"build/Build the dashboard/env/STATE_TOKEN", "save-summaries/Save the summaries/env/STATE_TOKEN"}
    assert not [path for path, text in strings(FLOW) if path and path[-1] == "run" and "${{" in text]


def test_the_build_hands_over_its_replies():
    upload = step(JOB, "Hand over the replies")
    assert upload["if"] == "steps.build.outputs.summarise == 'true'" and upload["uses"] == UPLOAD
    assert upload["with"] == {"name": "replies", "path": "${{ runner.temp }}/replies.json", "retention-days": 1, "if-no-files-found": "error",
                              "overwrite": True}
    assert step(SUMMARISE, "Get the replies")["with"] == {"name": "replies", "path": SUMMARISE["env"]["BOT_REPLIES"]}


def test_summarise_is_respond_writes_sandbox():
    assert [s["name"] for s in SUMMARISE["steps"]] == [
        "Check out the scripts", "Install the sandbox", "Make the folders", "Get the replies", "Put the replies in the box", "Remove token-shaped files",
        "Write the summaries", "Search what the writer left", "Wipe Docker's storage", "Nothing may be left in Docker's folders", "Nothing may be left",
        "Copy the two files", "Search what is handed over", "Hand over the summaries", "Remove what the sandbox wrote"]
    for name in ("Check out the scripts", "Install the sandbox", "Make the folders", "Search what the writer left", "Wipe Docker's storage",
                 "Nothing may be left in Docker's folders", "Nothing may be left", "Search what is handed over"):
        assert step(SUMMARISE, name) == respond_step(name)
        if name.startswith(("Search what the writer", "Wipe", "Nothing")):
            assert step(SUMMARISE, name)["if"] == CLEANING
    write = step(SUMMARISE, "Write the summaries")
    assert {k: v for k, v in write.items() if k not in ("name", "run")} == {k: v for k, v in respond_step("Write the answer").items() if k not in ("name", "run", "if")}
    assert write["run"] == TOKEN_RUN.replace("sandbox_run.py respond >", "sandbox_run.py summarise >")
    remove = step(SUMMARISE, "Remove token-shaped files")
    assert remove == {k: v for k, v in respond_step("Remove token-shaped files").items() if k != "if"}
    env = SUMMARISE["env"]
    assert env == {**{k: v for k, v in RESPOND["jobs"]["write"]["env"].items() if k != "GATHERED"}, "BOT_REPLIES": "/home/runner/bot-replies"}
    assert sum(s["timeout-minutes"] for s in SUMMARISE["steps"]) <= SUMMARISE["timeout-minutes"]
    names = [s["name"] for s in SUMMARISE["steps"]]
    assert names.index("Install the sandbox") < names.index("Get the replies") < names.index("Write the summaries")


def test_the_box_gets_the_replies_and_the_model():
    gather = step(SUMMARISE, "Put the replies in the box")
    assert gather["env"] == {"WRITER_MODEL": "${{ vars.WRITER_MODEL }}"}
    assert 'cp "$BOT_REPLIES/replies.json" "$BOT_BOX/replies.json"' in gather["run"]
    assert "printf '%s' \"$WRITER_MODEL\" > \"$BOT_BOX/model.txt\"" in gather["run"]


def test_what_summarise_hands_over():
    copy = step(SUMMARISE, "Copy the two files")
    assert copy["run"] == COPY_RUN.replace('copy "$GATHERED" gathered.json', 'copy "$BOT_REPLIES/replies.json" replies.json').replace(
        '[ "$WRITE" = true ] && { [ -e "$BOT_OUT/result.json" ] || [ -L "$BOT_OUT/result.json" ]; }', '[ -e "$BOT_OUT/result.json" ] || [ -L "$BOT_OUT/result.json" ]')
    for check in ("gather", "remove", "after", "wipe", "deep", "search"):
        assert f"steps.{check}.outcome == 'success'" in copy["if"]
    upload = step(SUMMARISE, "Hand over the summaries")
    assert upload["if"] == "steps.answer.outcome == 'success'" and upload["uses"] == UPLOAD
    assert upload["with"] == {"name": "summaries", "path": SUMMARISE["env"]["BOT_ANSWER"], "retention-days": 1, "if-no-files-found": "error", "overwrite": True}
    end = SUMMARISE["steps"][-1]
    assert end["if"] == "always()"
    assert end["run"].strip() == 'sudo rm -rf "$BOT_BOX" "$BOT_HOME" "$BOT_OUT" "$BOT_LOGS" "$BOT_REPLIES" "$BOT_ANSWER" /tmp/gh-aw "$RUNNER_TEMP/copilot.tgz"'


def test_save_summaries_runs_no_model():
    replies, download, checkout, save = SAVE["steps"]
    assert (replies["uses"], replies["with"]) == (DOWNLOAD, {"name": "replies", "path": "/home/runner/bot-replies"})
    assert (download["uses"], download["with"]) == (DOWNLOAD, {"name": "summaries", "path": "/home/runner/bot-answer"})
    assert checkout["uses"] == CHECKOUT and checkout["with"]["persist-credentials"] is False and checkout["with"]["sparse-checkout"].split() == ["/scripts/"]
    assert save["env"] == {"ANSWER": "/home/runner/bot-answer", "REPLIES": "/home/runner/bot-replies", "STATE_TOKEN": "${{ github.token }}"}
    assert save["run"] == "python3 -I scripts/summary_save.py"


def test_save_runs_after_a_failed_summarise():
    # A failed writer still counts a try for each reply it was handed; one that never ran counts none
    assert SAVE["needs"] == ["build", "summarise"]
    assert SAVE["if"] == "always() && needs.build.outputs.summarise == 'true' && needs.summarise.result != 'skipped'"
    assert step(SAVE, "Get the summaries")["continue-on-error"] is True
    assert all("continue-on-error" not in s for s in SAVE["steps"] if s["name"] != "Get the summaries")
