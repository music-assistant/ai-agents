"""Tests for review.yml: the parsed document, the conditions of its steps, and its scripts as bash.
What only Linux can do is skipped elsewhere. Run: python -m pytest scripts/test_review_workflow.py"""

import ast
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
import review_gather  # noqa: E402
import review_judge  # noqa: E402
import sandbox_run  # noqa: E402
from test_respond_workflow import CHANNELS, CLOSED, Loader, bash, evaluate, strings, value_of  # noqa: E402

linux = pytest.mark.skipif(sys.platform != "linux", reason="runs a step as bash")
WORKFLOWS = HERE.parent / ".github/workflows"
ACTORS = ["github-actions[bot]", "Bot-MArley"]
CHECKOUT = "actions/checkout@9c091bb21b7c1c1d1991bb908d89e4e9dddfe3e0"
UPLOAD = "actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9"
DOWNLOAD = "actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333"
ARTIFACT = "review-${{ inputs.request_id }}-${{ inputs.attempt }}"
DIRS = {"BOT_BOX": "${{ github.workspace }}/box", "BOT_HOME": "/home/runner/bot-home", "BOT_OUT": "/home/runner/bot-out",
        "BOT_LOGS": "/home/runner/bot-logs", "BOT_JUDGE_HOME": "/home/runner/bot-judge-home", "BOT_JUDGE_OUT": "/home/runner/bot-judge-out",
        "BOT_WRITER_HOME": "/home/runner/bot-writer-home", "BOT_WRITER_OUT": "/home/runner/bot-writer-out"}
FILES = {"GATHERED": "/home/runner/bot-gathered.json", "LETTERS": "/home/runner/bot-letters.json", "BOT_ANSWER": "/home/runner/bot-answer",
         "MERGED": "/home/runner/bot-merged.json"}
INPUTS = {"REPO": "repo", "PR": "pr", "REQUEST_ID": "request_id", "ATTEMPT": "attempt", "REQUEST": "request"}
ACT_INPUTS = {**INPUTS, "ACTION": "action", "HEAD_SHA": "head_sha", "LAST": "last"}
GIVEN = {name: "${{ inputs.%s }}" % value for name, value in INPUTS.items()}
ACT_GIVEN = {name: "${{ inputs.%s }}" % value for name, value in ACT_INPUTS.items()}
GUARD = ("${{ always() && github.ref == 'refs/heads/main' "
         "&& contains(fromJSON('[\"github-actions[bot]\", \"Bot-MArley\"]'), github.actor) "
         "&& contains(fromJSON('[\"github-actions[bot]\", \"Bot-MArley\"]'), github.triggering_actor) "
         "&& github.run_attempt == 1 && %sinputs.shadow%s }}")
CLEANING = "${{ always() && steps.sandbox.outcome == 'success' }}"
LEGS_MINUTES = sorted({review_gather.limits_of(lines, attempt)["leg_seconds"] // 60 for lines in (0, 999, 1000, 10 ** 6) for attempt in (1, 2, 9)})
LEGS_CREDITS = sorted({review_gather.limits_of(lines, attempt)["leg_credits"] for lines in (0, 999, 1000, 10 ** 6) for attempt in (1, 2, 9)})
CHECK_RUN = r"""echo "at=$EPOCHSECONDS" >> "$GITHUB_OUTPUT"
refuse() { echo "::error::$1"; exit 1; }
for actor in "$GITHUB_ACTOR" "$GITHUB_TRIGGERING_ACTOR"; do
  case "$actor" in 'github-actions[bot]'|Bot-MArley) ;; *) refuse "not an actor that may start this" ;; esac
done
[ "$GITHUB_REF" = refs/heads/main ] || refuse "not on main"
[ "$GITHUB_RUN_ATTEMPT" = 1 ] || refuse "runs of this are never run again"
[[ $SHADOW =~ ^(true|false)$ ]] || refuse "shadow must be true or false"
case "$REPO" in REPOS) ;; *) refuse "unknown repo" ;; esac
[[ $PR =~ ^[1-9][0-9]*$ ]] || refuse "pr must be a number"
[[ $ACTION =~ ^(review|review_again|approve|push|refresh)$ ]] || refuse "action must be review or review_again or approve or push or refresh"
[[ $REQUEST_ID =~ ^"$REPO-$PR"-((issue|review)-[1-9][0-9]*|push-[0-9a-f]{12}|refresh-[0-9a-f]{12}-[0-9]{10})$ ]] || refuse "request_id must be one of this PR"
[[ $ACTION != push || $REQUEST_ID == "$REPO-$PR-push-${HEAD_SHA:0:12}" ]] || refuse "a push's request_id must name its head"
[[ $ACTION != push || $SHADOW == false ]] || refuse "a push is never a shadow"
[[ $ACTION == push || $REQUEST_ID != "$REPO-$PR-push-"* ]] || refuse "only a push has a push's request_id"
[[ $ACTION != refresh || $REQUEST_ID == "$REPO-$PR-refresh-${HEAD_SHA:0:12}-"* ]] || refuse "a refresh's request_id must name its head"
[[ $ACTION != refresh || $SHADOW == false ]] || refuse "a refresh is never a shadow"
[[ $ACTION == refresh || $REQUEST_ID != "$REPO-$PR-refresh-"* ]] || refuse "only a refresh has a refresh's request_id"
[[ $ATTEMPT =~ ^[1-9][0-9]{0,8}$ ]] || refuse "attempt must be a number"
[[ $LAST =~ ^(true|false)$ ]] || refuse "last must be true or false"
[[ $HEAD_SHA =~ ^[0-9a-f]{40}$ ]] || refuse "head_sha must be 40 hex digits"
[[ $REQUEST =~ ^[A-Za-z0-9+/]+={0,2}$ ]] || refuse "request must be base64"
echo "checked=true" >> "$GITHUB_OUTPUT"
""".replace("REPOS)", "|".join(pr.REPOS) + ")")
FOLDERS_RUN = """mkdir -m 700 "$BOT_BOX" "$BOT_HOME" "$BOT_OUT" "$BOT_LOGS" "$BOT_JUDGE_HOME" "$BOT_JUDGE_OUT" "$BOT_WRITER_HOME" "$BOT_WRITER_OUT"
echo "at=$EPOCHSECONDS" >> "$GITHUB_OUTPUT"
"""
LIMITS_RUN = r"""[[ $LEG_MINUTES =~ ^(20|30)$ ]] || { echo "::error::the legs' minutes aren't one of the limits"; exit 1; }
[[ $LEG_CREDITS =~ ^(600|2000)$ ]] || { echo "::error::the legs' credits aren't one of the limits"; exit 1; }
{
  echo "agent_minutes=$((LEG_MINUTES + 2))"
  echo "step_minutes=$((LEG_MINUTES + 4))"
  echo "leg_credits=$LEG_CREDITS"
} >> "$GITHUB_OUTPUT"
"""
JUDGE_INPUT_RUN = """python3 -I /opt/bot/sandbox_check.py search "$BOT_OUT"
python3 -I scripts/review_judge.py
echo "at=$EPOCHSECONDS" >> "$GITHUB_OUTPUT"
"""
AFTER_LEGS_RUN = """echo "at=$EPOCHSECONDS" >> "$GITHUB_OUTPUT"
bash /opt/bot/sandbox_after.sh
"""
AFTER_JUDGE_RUN = """echo "at=$EPOCHSECONDS" >> "$GITHUB_OUTPUT"
BOT_OUT=$BOT_JUDGE_OUT BOT_HOME=$BOT_JUDGE_HOME bash /opt/bot/sandbox_after.sh
"""
COPY_RUN = """copy() {
  [ -f "$1" ] && [ ! -L "$1" ] && [ ! -L "${1%/*}" ] && [ "$(stat -c %s "$1")" -lt 1000000 ] || { echo "::error::not a plain file under 1 MB: $2"; exit 1; }
  cp -P "$1" "$BOT_ANSWER/$2"
}
there() { [ -e "$1" ] || [ -L "$1" ]; }
mkdir -m 700 "$BOT_ANSWER"
copy "$GATHERED" gathered.json
if there "$LETTERS"; then copy "$LETTERS" letters.json; fi
for leg in claude grok sage; do
  if there "$BOT_OUT/$leg/result.json"; then copy "$BOT_OUT/$leg/result.json" "$leg.json"; fi
done
if there "$MERGED"; then copy "$MERGED" judge.json
elif there "$BOT_JUDGE_OUT/judge/result.json"; then copy "$BOT_JUDGE_OUT/judge/result.json" judge.json; fi
if there "$BOT_WRITER_OUT/writer/result.json"; then copy "$BOT_WRITER_OUT/writer/result.json" writer.json; fi
"""
TOKEN_CHECK = r"""[[ $COPILOT_GITHUB_TOKEN =~ ^github_pat_[A-Za-z0-9_]{36,}$ ]] || { echo '::error::the token is missing or not a fine-grained one'; exit 1; }
export GITHUB_WORKSPACE=$BOT_BOX
""" + CLOSED
LEGS_RUN = TOKEN_CHECK + r"""exec awf --allow-domains api.githubcopilot.com --image-tag "$IMAGE_TAG" --home "$BOT_HOME" --container-workdir "$BOT_BOX" \
  --agent-timeout "$AGENT_MINUTES" --max-ai-credits "$LEG_CREDITS" --no-steering-budget --proxy-logs-dir "$BOT_LOGS/proxy" --audit-dir "$BOT_LOGS/audit" \
  --session-state-dir "$BOT_LOGS/session" --mount "$BOT_OUT:$BOT_OUT:rw" --env "BOT_OUT=$BOT_OUT" \
  -- python3 -I /opt/bot/sandbox_run.py legs > "$BOT_LOGS/stdout" 2> "$BOT_LOGS/stderr"
"""
JUDGE_RUN = TOKEN_CHECK + r"""exec awf --allow-domains api.githubcopilot.com --image-tag "$IMAGE_TAG" --home "$BOT_JUDGE_HOME" --container-workdir "$BOT_BOX" \
  --agent-timeout 7 --max-ai-credits 150 --no-steering-budget --proxy-logs-dir "$BOT_LOGS/judge-proxy" --audit-dir "$BOT_LOGS/judge-audit" \
  --session-state-dir "$BOT_LOGS/judge-session" --mount "$BOT_JUDGE_OUT:$BOT_JUDGE_OUT:rw" --env "BOT_OUT=$BOT_JUDGE_OUT" \
  -- python3 -I /opt/bot/sandbox_run.py judge > "$BOT_LOGS/judge-stdout" 2> "$BOT_LOGS/judge-stderr"
"""
WRITER_INPUT_RUN = """python3 -I /opt/bot/sandbox_check.py search "$BOT_JUDGE_OUT"
python3 -I scripts/review_write.py input
"""
AFTER_WRITER_RUN = "BOT_OUT=$BOT_WRITER_OUT BOT_HOME=$BOT_WRITER_HOME bash /opt/bot/sandbox_after.sh"
MERGE_RUN = """python3 -I /opt/bot/sandbox_check.py search "$BOT_WRITER_OUT"
python3 -I scripts/review_write.py merge
"""
WRITER_RUN = TOKEN_CHECK + r"""exec awf --allow-domains api.githubcopilot.com --image-tag "$IMAGE_TAG" --home "$BOT_WRITER_HOME" --container-workdir "$BOT_BOX" \
  --agent-timeout 5 --max-ai-credits 100 --no-steering-budget --proxy-logs-dir "$BOT_LOGS/writer-proxy" --audit-dir "$BOT_LOGS/writer-audit" \
  --session-state-dir "$BOT_LOGS/writer-session" --mount "$BOT_WRITER_OUT:$BOT_WRITER_OUT:rw" --env "BOT_OUT=$BOT_WRITER_OUT" \
  -- python3 -I /opt/bot/sandbox_run.py write > "$BOT_LOGS/writer-stdout" 2> "$BOT_LOGS/writer-stderr"
"""
WRITER_STEPS = ["writer-input", "writer", "after-writer", "merge"]
LEGS_LIMIT = "${{ fromJSON(steps.limits.outputs.step_minutes) }}"
TIMES = {"STARTED": "check", "FOLDERS": "folders", "REMOVED": "remove", "LEGS_DONE": "after-legs", "JUDGE_START": "judge-input", "JUDGE_DONE": "after-judge"}


@functools.cache
def parsed(name):
    return yaml.load((WORKFLOWS / name).read_text(encoding="utf-8"), Loader)


def flow():
    return parsed("review.yml")


def steps(job):
    return flow()["jobs"][job]["steps"]


def step(job, name):
    found, = [s for s in steps(job) if key(s) == name or s["name"] == name]
    return found


def key(s):
    return s.get("id", s["name"])


def places(pattern):
    """Where the document has it: ".../job/step/..." without the words jobs and steps."""
    return {"/".join(part for part in path if part not in ("jobs", "steps")) for path, text in strings(flow()) if re.search(pattern, text)}


# ---- the document ----

def test_the_top_of_the_document():
    assert set(flow()) == {"name", "run-name", True, "permissions", "concurrency", "defaults", "jobs"}
    assert flow()["permissions"] == {}
    assert flow()["defaults"] == {"run": {"shell": "bash"}}
    assert set(flow()["jobs"]) == {"review", "save", "act"}


def test_the_run_names_itself_by_the_request():
    assert flow()["run-name"] == "Review ${{ inputs.request_id }} attempt ${{ inputs.attempt }}"


def test_the_group_is_per_pr_and_cancels_nothing():
    assert flow()["concurrency"] == {"group": "review-${{ inputs.repo }}-${{ inputs.pr }}", "cancel-in-progress": False, "queue": "max"}


def test_only_dispatches_start_it_and_the_repos_are_the_routers():
    assert set(flow()[True]) == {"workflow_dispatch"}
    given = flow()[True]["workflow_dispatch"]["inputs"]
    assert {name: value["type"] for name, value in given.items()} == {
        "repo": "choice", "pr": "number", "action": "choice", "request_id": "string", "attempt": "string", "last": "boolean", "head_sha": "string", "shadow": "boolean", "request": "string"}
    assert all(value["required"] is True and set(value) <= {"description", "required", "type", "options"} for value in given.values())
    assert given["repo"]["options"] == pr.REPOS
    assert given["action"]["options"] == list(review_gather.REQUEST_ACTIONS)
    assert "must be true" not in given["shadow"]["description"]


def test_the_inputs_are_those_the_router_sends_for_a_shadow_review(monkeypatch):
    sent = []
    monkeypatch.setattr(pr, "api", lambda method, path, token, body: sent.append((path, body)) or {})
    monkeypatch.setattr(pr, "DRY", False)
    monkeypatch.setenv("GITHUB_REPOSITORY", "music-assistant/pr-triage")
    request = {"repo": "server", "pr": 1234, "action": "review", "head_sha": "a" * 40, "requested_by": "alice",
               "comments": [{"kind": "issue", "id": 99, "by": "alice", "thread": None}]}
    assert pr.start_review(request, "token")
    (path, body), = sent
    assert path.endswith("/workflows/review.yml/dispatches")
    given = flow()[True]["workflow_dispatch"]["inputs"]
    assert set(body["inputs"]) == set(given) and all(given[name]["required"] for name in body["inputs"])
    assert body["inputs"]["last"] == "true" and body["inputs"]["head_sha"] == "a" * 40


def test_the_inputs_are_those_the_router_sends_for_a_live_review_or_approve(monkeypatch):
    monkeypatch.setattr(pr, "DRY", False)
    monkeypatch.setenv("GITHUB_REPOSITORY", "music-assistant/pr-triage")
    given = flow()[True]["workflow_dispatch"]["inputs"]
    for action, tries in (("review", 0), ("review_again", 1), ("approve", 0)):
        sent = []
        monkeypatch.setattr(pr, "api", lambda method, path, token, body: sent.append((path, body)) or {})
        request = {"repo": "server", "pr": 7, "action": action, "head_sha": "c" * 40, "requested_by": "carol", "attempt": 3, "tries": tries,
                   "moved": 0, "queued_at": pr.NOW.isoformat(), "comments": [{"kind": "issue", "id": 5, "by": "carol", "thread": None, "role": "author"}]}
        assert pr.start(request, False, "token") is True
        (path, body), = sent
        assert path.endswith("/workflows/review.yml/dispatches")
        assert set(body["inputs"]) == set(given) and all(given[name]["required"] for name in body["inputs"])
        assert {k: v for k, v in body["inputs"].items() if k != "request"} == {
            "repo": "server", "pr": "7", "request_id": "server-7-issue-5", "action": action, "attempt": "3", "shadow": "false",
            "head_sha": "c" * 40, "last": "false"}


def test_the_permissions_are_exactly_these():
    assert flow()["jobs"]["review"]["permissions"] == {"contents": "read"}
    assert flow()["jobs"]["save"]["permissions"] == {"contents": "write"}
    assert flow()["jobs"]["act"]["permissions"] == {"contents": "write", "actions": "write"}


def test_the_jobs_have_nothing_unknown():
    review, save = flow()["jobs"]["review"], flow()["jobs"]["save"]
    assert set(review) == {"name", "runs-on", "timeout-minutes", "permissions", "env", "outputs", "steps"}
    assert set(save) == {"name", "needs", "if", "runs-on", "timeout-minutes", "permissions", "steps"}
    assert review["runs-on"] == save["runs-on"] == "ubuntu-latest"
    assert (review["timeout-minutes"], save["timeout-minutes"], save["needs"]) == (105, 5, "review")
    assert review["env"] == {**DIRS, **FILES}
    # When each part began or ended, which the save job keeps
    assert review["outputs"] == {**{name.lower(): f"${{{{ steps.{at}.outputs.at }}}}" for name, at in TIMES.items()},
                                 "checked": "${{ steps.check.outputs.checked }}"}


ORDER = {
    "review": [("check", None), ("checkout", CHECKOUT), ("sandbox", "./.github/actions/sandbox"), ("folders", None), ("gather", None), ("limits", None),
               ("remove", None), ("legs", None), ("after-legs", None), ("judge-input", None), ("judge", None), ("after-judge", None),
               ("writer-input", None), ("writer", None), ("after-writer", None), ("merge", None), ("wipe", None),
               ("deep", None), ("search", None), ("copy", None), ("answer", None), ("upload", UPLOAD), ("Say what happened", None),
               ("Remove what the sandbox wrote", None)],
    "save": [("download", DOWNLOAD), ("Check out the scripts", CHECKOUT), ("Save the shadow review", None)],
    "act": [("download", DOWNLOAD), ("Check out the scripts", CHECKOUT), ("Post the review", None)],
}


@pytest.mark.parametrize("job", ORDER)
def test_the_steps_and_their_order(job):
    assert [(key(s), s.get("uses")) for s in steps(job)] == ORDER[job]
    for s in steps(job):
        assert set(s) <= {"name", "id", "if", "uses", "with", "env", "run", "timeout-minutes", "continue-on-error"}
        assert ("run" in s) != ("uses" in s)


def test_every_use_is_pinned():
    uses = [text for path, text in strings(flow()) if path and path[-1] == "uses"]
    assert uses and all(u == "./.github/actions/sandbox" or re.fullmatch(r"[\w-]+/[\w-]+@[0-9a-f]{40}", u) for u in uses)


def limit(s, minutes):
    """A step's limit when the legs have these minutes."""
    return minutes + 4 if s["timeout-minutes"] == LEGS_LIMIT else s["timeout-minutes"]


@pytest.mark.parametrize("job", ORDER)
def test_every_step_has_a_limit(job):
    for s in steps(job):
        assert s["timeout-minutes"] == LEGS_LIMIT if key(s) == "legs" else type(s["timeout-minutes"]) is int and 0 < s["timeout-minutes"] <= 11


def test_the_legs_limits_are_these():
    assert LEGS_MINUTES == [20, 30] and LEGS_CREDITS == [600, 2000]


@pytest.mark.parametrize("minutes", LEGS_MINUTES)
def test_the_jobs_limit_cuts_no_step_off(minutes):
    """At the 20-minute legs and at the 30 of a later attempt."""
    assert sum(limit(s, minutes) for s in steps("review")) <= flow()["jobs"]["review"]["timeout-minutes"]
    assert sum(s["timeout-minutes"] for s in steps("save")) <= flow()["jobs"]["save"]["timeout-minutes"]
    assert sum(s["timeout-minutes"] for s in steps("act")) <= flow()["jobs"]["act"]["timeout-minutes"]


@pytest.mark.parametrize("minutes", LEGS_MINUTES)
def test_each_limit_is_above_the_one_inside_it(minutes):
    """The step's limit above AWF's, and AWF's above the CLIs' own seconds."""
    agent, step_minutes = minutes + 2, minutes + 4
    assert '--agent-timeout "$AGENT_MINUTES"' in step("review", "legs")["run"] and "agent_minutes=$((LEG_MINUTES + 2))" in LIMITS_RUN
    assert "step_minutes=$((LEG_MINUTES + 4))" in LIMITS_RUN and limit(step("review", "legs"), minutes) == step_minutes
    assert minutes * 60 < agent * 60 < step_minutes * 60
    judge = step("review", "judge")
    assert sandbox_run.JUDGE_SECONDS < 7 * 60 < judge["timeout-minutes"] * 60 and "--agent-timeout 7 " in judge["run"]


def test_the_judges_limits_are_one_in_gather_the_sandbox_and_awf():
    minutes, credits = map(int, re.search(r"--agent-timeout (\d+) --max-ai-credits (\d+) ", step("review", "judge")["run"]).groups())
    for lines in (0, 999, 1000, 10 ** 6):
        for attempt in (1, 2, 9):
            limits = review_gather.limits_of(lines, attempt)
            assert limits["judge_seconds"] == sandbox_run.JUDGE_SECONDS and limits["judge_credits"] == credits
    assert minutes == sandbox_run.JUDGE_SECONDS // 60 + 2  # AWF's minutes are the CLI's and two, as for the legs


def test_the_legs_seconds_are_the_minutes_the_limits_step_checks():
    for lines in (0, 999, 1000):
        for attempt in (1, 2):
            limits = review_gather.limits_of(lines, attempt)
            assert limits["leg_seconds"] // 60 in LEGS_MINUTES and limits["leg_seconds"] % 60 == 0 and limits["leg_credits"] in LEGS_CREDITS


def test_only_the_token_steps_and_the_download_may_fail():
    assert {key(s): s["continue-on-error"] for job in ORDER for s in steps(job) if "continue-on-error" in s} == {
        "legs": True, "judge": True, "writer": True, "download": "${{ needs.review.result != 'success' }}"}
    assert step("act", "download")["continue-on-error"] == step("save", "download")["continue-on-error"]


# ---- secrets, tokens, inputs ----

def test_the_secrets_are_where_they_belong_and_nowhere_else():
    assert places(r"(?i)secrets") == {"review/Run the legs/env/COPILOT_GITHUB_TOKEN", "review/Run the judge/env/COPILOT_GITHUB_TOKEN",
                                      "review/Run the writer/env/COPILOT_GITHUB_TOKEN", "act/Post the review/env/BOT_TOKEN",
                                      "act/Post the review/env/ALARM_WEBHOOK_URL"}
    assert all(s["env"]["COPILOT_GITHUB_TOKEN"] == "${{ secrets.COPILOT_GITHUB_TOKEN }}"
               for s in (step("review", "legs"), step("review", "judge"), step("review", "writer")))


def test_the_save_job_has_no_copilot_token_and_no_secret():
    assert not [text for path, text in strings(flow()["jobs"]["save"]) if re.search(r"(?i)secret|copilot", text)]


def test_the_jobs_own_token_is_where_it_belongs_and_nowhere_else():
    assert places(r"(?i)github\s*\.\s*token|github\s*\[|toJSON") == {"review/Gather what the reviewers read/env/READ_TOKEN",
                                                                         "save/Save the shadow review/env/STATE_TOKEN",
                                                                         "act/Post the review/env/STATE_TOKEN"}


def test_act_holds_the_bot_token_and_review_never_does():
    assert places(r"BOT_GITHUB_TOKEN") == {"act/Post the review/env/BOT_TOKEN"}
    assert step("act", "Post the review")["env"]["BOT_TOKEN"] == "${{ secrets.BOT_GITHUB_TOKEN }}"
    assert not [text for path, text in strings(flow()["jobs"]["review"]) if re.search(r"(?i)BOT_GITHUB_TOKEN|BOT_TOKEN", text)]


def test_no_step_with_a_model_has_a_write_token():
    """A step that runs a model: the sandbox's. Its job may not write, and it has neither the job's token nor the bot's."""
    modelled = [(job, s) for job in ("review", "save", "act") for s in steps(job) if "COPILOT_GITHUB_TOKEN" in s.get("env", {}) or "awf" in s.get("run", "")]
    assert {(job, key(s)) for job, s in modelled} == {("review", "legs"), ("review", "judge"), ("review", "writer")}
    assert flow()["jobs"]["review"]["permissions"] == {"contents": "read"}
    for _, s in modelled:
        assert not [text for path, text in strings(s) if re.search(r"(?i)github\.token|BOT_GITHUB_TOKEN|BOT_TOKEN|STATE_TOKEN", text)]
    # Nothing that holds a write token runs a model or the sandbox
    for job in ("save", "act"):
        assert not [text for path, text in strings(flow()["jobs"][job]) if re.search(r"(?i)copilot|awf|sandbox", text)]


def test_every_steps_env_is_the_one_listed():
    outcomes = " ".join(f"{s['id']}=${{{{ steps.{s['id']}.outcome }}}}" for s in steps("review") if "id" in s)
    token = {"IMAGE_TAG": "${{ steps.sandbox.outputs.image-tag }}", "COPILOT_GITHUB_TOKEN": "${{ secrets.COPILOT_GITHUB_TOKEN }}"}
    models = {name: "${{ vars.%s }}" % name for name in ("GPT_MODEL", "GPT_EFFORT", "SAGE_MODEL", "SAGE_EFFORT", "REVIEW_MODEL", "WRITER_MODEL",
                                                             "JUDGE_MODEL", "JUDGE_EFFORT", "REVIEW_WRITER")}
    times = {name: f"${{{{ steps.{at}.outputs.at }}}}" for name, at in TIMES.items()}
    envs = {
        "check": {**ACT_GIVEN, "SHADOW": "${{ inputs.shadow }}"},
        "gather": {**GIVEN, "READ_TOKEN": "${{ github.token }}", **models, "LEG_FORCE_OUT": "${{ vars.LEG_FORCE_OUT }}", "SHADOW": "${{ inputs.shadow }}"},
        "limits": {"LEG_MINUTES": "${{ steps.gather.outputs.leg_minutes }}", "LEG_CREDITS": "${{ steps.gather.outputs.leg_credits }}"},
        "legs": {**token, "AGENT_MINUTES": "${{ steps.limits.outputs.agent_minutes }}", "LEG_CREDITS": "${{ steps.limits.outputs.leg_credits }}"},
        "judge-input": {"REQUEST_ID": "${{ inputs.request_id }}"},
        "judge": token,
        "writer": token,
        "Say what happened": {"OUTCOMES": outcomes, **times},
        "Save the shadow review": {**GIVEN, "ANSWER": "${{ steps.download.outcome == 'success' && '/home/runner/bot-answer' || '' }}",
                                   "STATE_TOKEN": "${{ github.token }}", **{name: f"${{{{ needs.review.outputs.{name.lower()} }}}}" for name in TIMES}},
        "Post the review": {**ACT_GIVEN, "ANSWER": "${{ steps.download.outcome == 'success' && '/home/runner/bot-answer' || '' }}",
                            **{name: f"${{{{ needs.review.outputs.{name.lower()} }}}}" for name in TIMES}, "BOT_TOKEN": "${{ secrets.BOT_GITHUB_TOKEN }}",
                            "STATE_TOKEN": "${{ github.token }}", "ALARM_WEBHOOK_URL": "${{ vars.DISCORD_POSTS == 'on' && secrets.ALARM_WEBHOOK_URL || '' }}", "REVIEWS_BY": "${{ vars.REVIEWS_BY }}",
                            "TRIAGE_BY": "${{ vars.TRIAGE_BY }}", "SERVER_REVIEW_CHECKS": "${{ vars.SERVER_REVIEW_CHECKS }}",
                            "SERVER_REVIEW_CHECK_PRS": "${{ vars.SERVER_REVIEW_CHECK_PRS }}",
                            **{name: "${{ vars.%s }}" % name for name in ("GPT_MODEL", "SAGE_MODEL", "REVIEW_MODEL", "WRITER_MODEL", "JUDGE_MODEL")}},
    }
    assert {key(s): s.get("env", {}) for job in ORDER for s in steps(job)} == {name: envs.get(name, {}) for job in ORDER for name, _ in ORDER[job]}


def test_no_run_changes_what_later_steps_get_or_tells_the_summary():
    for path, text in strings(flow()):
        if path and path[-1] == "run":
            # Only the token steps name them, to close them
            assert not re.search(r"(?i)GITHUB_(ENV|PATH|STATE|STEP_SUMMARY)|BASH_ENV", text.replace(CLOSED, "") if path[-2] in ("Run the legs", "Run the judge", "Run the writer") else text)
            assert set(re.findall(r"::([\w-]+)(?: [^:]*)?::|(##\[)", text)) <= {("error", "")}


def test_no_run_has_an_expression():
    assert not [path for path, text in strings(flow()) if path and path[-1] == "run" and "${{" in text]


def test_inputs_are_only_where_these_say():
    found = {("/".join(part for part in path if part not in ("jobs", "steps")), i)
             for path, text in strings(flow()) for i in re.findall(r"inputs\s*(?:\.\s*(\w+)|\W)", text) if path[:1] != ("True",)}
    env = {(f"{s}/env/{name}", value) for s in ("review/Gather what the reviewers read", "save/Save the shadow review")
           for name, value in INPUTS.items()}
    env |= {(f"{s}/env/{name}", value) for s in ("review/Check the dispatch", "act/Post the review") for name, value in ACT_INPUTS.items()}
    names = {("run-name", "request_id"), ("run-name", "attempt"), ("concurrency/group", "repo"), ("concurrency/group", "pr"),
             ("review/Hand over the results/with/name", "request_id"), ("review/Hand over the results/with/name", "attempt"),
             ("save/Get the results/with/name", "request_id"), ("save/Get the results/with/name", "attempt"),
             ("act/Get the results/with/name", "request_id"), ("act/Get the results/with/name", "attempt"),
             ("act/concurrency/group", "repo"), ("act/concurrency/group", "pr")}
    assert found == env | names | {("review/Check the dispatch/env/SHADOW", "shadow"), ("review/Gather what the reviewers read/env/SHADOW", "shadow"),
                                   ("review/Give the judge the findings/env/REQUEST_ID", "request_id"), ("save/if", "shadow"), ("act/if", "shadow")}
    assert not places(r"github\s*\.\s*event")


# ---- the steps ----

@pytest.mark.parametrize("job, paths", [("review", ["/scripts/", "/.github/actions/", "/.github/prompts/"]), ("save", ["/scripts/"]), ("act", ["/scripts/"])])
def test_the_checkouts(job, paths):
    given, = [s["with"] for s in steps(job) if s.get("uses") == CHECKOUT]
    assert {**given, "sparse-checkout": given["sparse-checkout"].split()} == {
        "persist-credentials": False, "sparse-checkout-cone-mode": False, "sparse-checkout": paths}


@pytest.mark.parametrize("name, run", [("check", CHECK_RUN), ("folders", FOLDERS_RUN), ("limits", LIMITS_RUN), ("judge-input", JUDGE_INPUT_RUN),
                                       ("after-legs", AFTER_LEGS_RUN), ("after-judge", AFTER_JUDGE_RUN), ("copy", COPY_RUN),
                                       ("writer-input", WRITER_INPUT_RUN), ("after-writer", AFTER_WRITER_RUN), ("merge", MERGE_RUN)])
def test_the_scripts_are_these(name, run):
    assert step("review", name)["run"] == run


def test_the_sandbox_gets_nothing():
    assert set(step("review", "sandbox")) == {"name", "id", "timeout-minutes", "uses"}


def test_gathering():
    s = step("review", "gather")
    assert s["run"].strip() == "python3 -I scripts/review_gather.py" and "if" not in s and s["timeout-minutes"] == 8


def test_the_limits_are_checked_without_the_token_before_it():
    s = step("review", "limits")
    assert "if" not in s and s["timeout-minutes"] == 1
    names = [key(s) for s in steps("review")]
    assert names.index("gather") < names.index("limits") < names.index("legs")


def test_the_token_steps_are_the_reviewed_ones():
    assert step("review", "legs") == {
        "name": "Run the legs", "id": "legs", "if": "steps.gather.outputs.legs != '0'", "continue-on-error": True, "timeout-minutes": LEGS_LIMIT,
        "env": {"IMAGE_TAG": "${{ steps.sandbox.outputs.image-tag }}", "COPILOT_GITHUB_TOKEN": "${{ secrets.COPILOT_GITHUB_TOKEN }}",
                "AGENT_MINUTES": "${{ steps.limits.outputs.agent_minutes }}", "LEG_CREDITS": "${{ steps.limits.outputs.leg_credits }}"},
        "run": LEGS_RUN}
    assert step("review", "judge") == {
        "name": "Run the judge", "id": "judge", "if": "steps.judge-input.outputs.judge == 'true'", "continue-on-error": True, "timeout-minutes": 11,
        "env": {"IMAGE_TAG": "${{ steps.sandbox.outputs.image-tag }}", "COPILOT_GITHUB_TOKEN": "${{ secrets.COPILOT_GITHUB_TOKEN }}"},
        "run": JUDGE_RUN}


@pytest.mark.parametrize("name", ["legs", "judge"])
def test_a_token_step_runs_nothing_but_awf(name):
    run = step("review", name)["run"].replace("\\\n", " ").strip().split("\n")
    assert len(run) == 4 and run[0].startswith("[[ ") and run[1].startswith("export ") and run[2] == CLOSED.strip() and run[3].startswith("exec awf ")
    assert not re.search(r"[;&|`]|\$\(|<", run[3][:run[3].index(" > ")]) and run[3].endswith('2> "$BOT_LOGS/stderr"' if name == "legs" else '2> "$BOT_LOGS/judge-stderr"')


def test_the_judge_sees_neither_the_legs_output_nor_their_home():
    legs, judge = step("review", "legs")["run"], step("review", "judge")["run"]
    assert "$BOT_JUDGE" not in legs and re.findall(r"\$BOT_(?:OUT|HOME)\b", judge) == []
    assert re.findall(r"--mount \S+", legs) == ['--mount "$BOT_OUT:$BOT_OUT:rw"'] and re.findall(r"--mount \S+", judge) == ['--mount "$BOT_JUDGE_OUT:$BOT_JUDGE_OUT:rw"']
    # Each sandbox's logs go to folders of their own
    assert not set(re.findall(r'"\$BOT_LOGS/[\w-]+"', legs)) & set(re.findall(r'"\$BOT_LOGS/[\w-]+"', judge))


@linux
@pytest.mark.parametrize("name", ["legs", "judge", "writer"])
def test_awf_has_no_way_to_what_later_steps_get(tmp_path, name):
    (tmp_path / "bin").mkdir()
    (tmp_path / "logs").mkdir()
    (tmp_path / "bin/awf").write_text('#!/bin/bash\nenv\necho "ARGS=$*"\n')
    (tmp_path / "bin/awf").chmod(0o755)
    channels = {n: str(tmp_path / n) for n in CHANNELS}
    done = bash(step("review", name)["run"], tmp_path, **channels, PATH=f"{tmp_path / 'bin'}:{os.environ['PATH']}", COPILOT_GITHUB_TOKEN="github_pat_" + "a" * 40,
                BOT_BOX=str(tmp_path), BOT_HOME="h", BOT_OUT="o", BOT_JUDGE_HOME="jh", BOT_JUDGE_OUT="jo", BOT_WRITER_HOME="wh", BOT_WRITER_OUT="wo",
                BOT_LOGS=str(tmp_path / "logs"), IMAGE_TAG="t", AGENT_MINUTES="22", LEG_CREDITS="2000")
    lines = (tmp_path / "logs" / {"legs": "stdout", "judge": "judge-stdout", "writer": "writer-stdout"}[name]).read_text().splitlines()
    seen = dict(line.split("=", 1) for line in lines if "=" in line)
    assert done.returncode == 0 and {n: seen[n] for n in CHANNELS} == dict.fromkeys(CHANNELS, "/dev/null")
    limits = {"legs": "--agent-timeout 22 --max-ai-credits 2000 ", "judge": "--agent-timeout 7 --max-ai-credits 150 ",
              "writer": "--agent-timeout 5 --max-ai-credits 100 "}
    assert limits[name] in seen["ARGS"]


@pytest.mark.parametrize("name, run", [
    ("wipe", 'sudo "GITHUB_ACTIONS=$GITHUB_ACTIONS" "RUNNER_ENVIRONMENT=$RUNNER_ENVIRONMENT" bash /opt/bot/wipe.sh'),
    ("deep", "sudo python3 -I /opt/bot/sandbox_check.py deep-after"),
    ("search", 'sudo python3 -I /opt/bot/sandbox_check.py search /tmp /var/lib/docker/containers "$BOT_HOME" "$BOT_OUT" "$BOT_LOGS" "$BOT_BOX" '
               '"$BOT_JUDGE_HOME" "$BOT_JUDGE_OUT" "$BOT_WRITER_HOME" "$BOT_WRITER_OUT"')])
def test_the_cleaning_is_the_reviewed_one(name, run):
    s = step("review", name)
    assert s["run"].strip() == run and s["if"] == CLEANING and "env" not in s


@pytest.mark.parametrize("name", ["after-legs", "after-judge"])
def test_each_sandbox_is_searched_after_it_whatever_happened(name):
    assert step("review", name)["if"] == CLEANING and "env" not in step("review", name)


def test_the_last_search_covers_every_folder_a_sandbox_had():
    assert all(f'"${name}"' in step("review", "search")["run"] for name in DIRS)


def test_token_shaped_files_go_before_there_is_a_token():
    s = step("review", "remove")
    assert s["run"].strip().split("\n") == ['python3 -I /opt/bot/sandbox_check.py remove "$BOT_BOX"', 'echo "at=$EPOCHSECONDS" >> "$GITHUB_OUTPUT"']
    assert "if" not in s and "env" not in s


def test_the_judges_input_is_made_after_the_legs_are_searched():
    assert step("review", "judge-input")["if"] == "steps.after-legs.outcome == 'success'"


def test_the_artifact():
    s = step("review", "upload")
    assert s["with"] == {"name": ARTIFACT, "path": "/home/runner/bot-answer", "retention-days": 1, "if-no-files-found": "error"}
    assert s["with"]["path"] == flow()["jobs"]["review"]["env"]["BOT_ANSWER"] and "env" not in s
    users = {s["name"] for s in steps("review") if "BOT_ANSWER" in s.get("run", "")}
    assert users == {"Copy the files", "Search what is handed over", "Say what happened", "Remove what the sandbox wrote"}


def test_what_is_handed_over_is_searched_right_before():
    s = step("review", "answer")
    assert s["run"].strip() == 'python3 -I /opt/bot/sandbox_check.py search "$BOT_ANSWER"' and "env" not in s
    assert s["if"] == "steps.copy.outcome == 'success'"
    names = [key(s) for s in steps("review")]
    assert names[names.index("copy"):][:3] == ["copy", "answer", "upload"]


def test_nothing_of_the_checkout_is_in_the_box():
    names = [key(s) for s in steps("review")]
    assert names.index("checkout") < names.index("sandbox") < names.index("folders") < names.index("gather")
    where = step("review", "checkout")["with"]
    assert "path" not in where and not any(line.startswith("/box") for line in where["sparse-checkout"].split())
    env = flow()["jobs"]["review"]["env"]
    assert all(env[name].startswith("/home/runner/bot-") for name in [*FILES, *DIRS] if name != "BOT_BOX")


def test_the_act_job():
    job = flow()["jobs"]["act"]
    assert set(job) == {"name", "needs", "if", "runs-on", "timeout-minutes", "permissions", "concurrency", "steps"}
    assert (job["needs"], job["timeout-minutes"], job["runs-on"]) == ("review", 8, "ubuntu-latest")
    assert job["if"] == GUARD % ("!", " && needs.review.outputs.checked == 'true'")
    assert flow()["jobs"]["save"]["if"] == GUARD % ("", "")
    download, _, act = steps("act")
    assert download["with"] == {"name": ARTIFACT, "path": "/home/runner/bot-answer"}
    assert act["run"].strip() == "python3 -I scripts/review_act.py" and "if" not in act


def test_act_gets_triage_by():
    # review_act records the shadow's bump and backport fields only while TRIAGE_BY is shadow
    assert step("act", "Post the review")["env"].get("TRIAGE_BY") == "${{ vars.TRIAGE_BY }}"


def test_act_joins_post_reviews_group_at_job_level():
    assert flow()["jobs"]["act"]["concurrency"] == {"group": "post-review-${{ inputs.repo }}-${{ inputs.pr }}", "cancel-in-progress": False, "queue": "max"}
    assert parsed("post-review.yml")["concurrency"] == flow()["jobs"]["act"]["concurrency"]
    assert "concurrency" not in flow()["jobs"]["save"]


def test_the_save_job():
    download, _, save = steps("save")
    assert download["with"] == {"name": ARTIFACT, "path": "/home/runner/bot-answer"}
    assert save["run"].strip() == "python3 -I scripts/review_save.py" and "if" not in save


def test_only_this_is_removed_at_the_end():
    s = steps("review")[-1]
    assert s["if"] == "always()" and "env" not in s
    assert s["run"].strip() == ('sudo rm -rf "$BOT_BOX" "$BOT_HOME" "$BOT_OUT" "$BOT_LOGS" "$BOT_JUDGE_HOME" "$BOT_JUDGE_OUT" "$BOT_WRITER_HOME" "$BOT_WRITER_OUT" "$MERGED" "$GATHERED" "$LETTERS" '
                                '"$BOT_ANSWER" /tmp/gh-aw "$RUNNER_TEMP/copilot.tgz"')


def test_the_summary_can_only_read_its_files_and_print():
    first, *program, last = step("review", "Say what happened")["run"].rstrip("\n").split("\n")
    assert (first, last) == ("python3 -I - <<'PY'", "PY")
    tree = ast.parse("\n".join(program))
    calls = {ast.unparse(node.func) for node in ast.walk(tree) if isinstance(node, ast.Call)}
    assert calls == {
        "int", "outcome.split", "os.environ['OUTCOMES'].split", "took", "json.loads", "Path", "isinstance", "result.get", "type", "print", "time.time",
        "' '.join", "(Path(os.environ['BOT_ANSWER']) / f'{name}.json').read_bytes", "error.isascii", "error.isidentifier", "len"}
    assert {ast.unparse(node) for node in ast.walk(tree) if isinstance(node, (ast.Import, ast.ImportFrom))} == {"import json, os, time", "from pathlib import Path"}
    assert not [node for node in ast.walk(tree) if isinstance(node, ast.Call) and ast.unparse(node.func) == "print" and node.keywords]


# ---- the conditions ----

def play(job, broken=(), cancelled=None, judge="true", result="success", legs="3", writer="", write="true"):
    """Run a job's conditions: which step ended how, and whether the job is green. A step that's cancelled cancels the job.
    writer is REVIEW_WRITER's value, and write the word the writer's input step leaves."""
    values, ended, ok, stopped = {"needs.review.result": result, "steps.gather.outputs.legs": legs, "vars.REVIEW_WRITER": writer}, {}, True, False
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
            if name == "judge-input":
                values["steps.judge-input.outputs.judge"] = judge
            if name == "writer-input":
                values["steps.writer-input.outputs.write"] = write
        values[f"steps.{name}.outcome"] = ended[name] = outcome
    return ended, ok and not stopped


NAMES = [name for name, _ in ORDER["review"]]
BEFORE = NAMES[:NAMES.index("legs")]
CLEAN = ["after-legs", "after-judge", "wipe", "deep", "search"]
HANDED = ["copy", "answer", "upload"]


def ran(ended, name):
    return ended[name] != "skipped"


def test_nothing_fails():
    ended, green = play("review")
    assert green and {n for n, outcome in ended.items() if outcome != "success"} == set(WRITER_STEPS)
    assert all(ended[n] == "skipped" for n in WRITER_STEPS)


def test_with_no_leg_ok_there_is_no_judge_and_the_legs_are_handed_over():
    ended, green = play("review", judge="false")
    assert green and [n for n, outcome in ended.items() if outcome == "skipped"] == ["judge", *WRITER_STEPS] and ended["upload"] == "success"


def test_the_legs_step_is_skipped_when_no_leg_runs():
    ended, green = play("review", legs="0")
    assert green and ended["legs"] == "skipped" and ended["after-legs"] == "success" and ended["judge-input"] == "success"
    assert ended["copy"] == ended["upload"] == "success"
    for legs in ("1", "2", "3"):
        assert play("review", legs=legs)[0]["legs"] == "success"


@pytest.mark.parametrize("judge", ["", "yes", "true ", "false"])
def test_without_the_judge_inputs_word_there_is_no_judge(judge):
    ended, _ = play("review", judge=judge)
    assert not ran(ended, "judge")


@pytest.mark.parametrize("how", ["broken", "cancelled"])
@pytest.mark.parametrize("name", BEFORE)
def test_a_step_before_the_token_that_fails_keeps_it_away(name, how):
    ended, green = play("review", **{how: name if how == "cancelled" else [name]})
    assert not green and not ran(ended, "legs") and not ran(ended, "judge") and not any(ran(ended, n) for n in HANDED)
    assert all(ran(ended, n) == (NAMES.index(name) > NAMES.index("sandbox")) for n in CLEAN)


@pytest.mark.parametrize("name", ["legs", "judge"])
def test_a_token_steps_failure_decides_nothing(name):
    ended, green = play("review", broken=[name])
    assert green and ran(ended, "upload") and all(ended[n] == "success" for n in CLEAN)


def test_a_failed_legs_step_still_gets_judged():
    ended, _ = play("review", broken=["legs"])
    assert ended["judge-input"] == ended["judge"] == "success"


@pytest.mark.parametrize("name", ["legs", "judge-input", "judge"])
def test_a_cancelled_sandbox_is_cleaned_and_hands_nothing_over(name):
    ended, green = play("review", cancelled=name)
    assert not green and all(ran(ended, n) for n in CLEAN) and not any(ran(ended, n) for n in HANDED)
    assert name != "legs" or not ran(ended, "judge")


@pytest.mark.parametrize("judge", ["true", "false"])
@pytest.mark.parametrize("how", ["broken", "cancelled"])
@pytest.mark.parametrize("name", [*CLEAN, "judge-input", "copy", "answer"])
def test_a_check_that_fails_makes_the_job_red_and_keeps_the_files(name, how, judge):
    ended, green = play("review", judge=judge, **{how: name if how == "cancelled" else [name]})
    assert not green and not ran(ended, "upload") and all(ran(ended, n) for n in CLEAN)


def test_a_legs_search_that_fails_keeps_the_judge_away():
    ended, _ = play("review", broken=["after-legs"])
    assert not ran(ended, "judge-input") and not ran(ended, "judge")


@pytest.mark.parametrize("pair", [(a, b) for i, a in enumerate(NAMES) for b in NAMES[i + 1:]], ids="-".join)
def test_two_that_fail(pair):
    ended, green = play("review", broken=pair)
    checks = [*BEFORE, *CLEAN, "judge-input", "copy", "answer"]
    if any(name in checks for name in pair):
        assert not green and not ran(ended, "upload")
    assert all(ran(ended, n) == (ended["sandbox"] == "success") for n in CLEAN)
    for token_step in ("legs", "judge"):
        if ran(ended, token_step):
            assert all(ended[n] == "success" for n in BEFORE)
    if ran(ended, "judge"):
        assert ended["after-legs"] == ended["judge-input"] == "success"


@pytest.mark.parametrize("name", NAMES)
def test_the_end_always_runs(name):
    for how in ({"broken": [name]}, {"cancelled": name}):
        ended, _ = play("review", **how)
        assert ran(ended, "Say what happened") and ran(ended, "Remove what the sandbox wrote")


@pytest.mark.parametrize("name", [*CLEAN, "gather", "limits", "remove", "judge-input"])
def test_the_copy_wants_each_check_by_name(name):
    """Also when a step didn't run, which success() doesn't see."""
    good = {f"steps.{n}.outcome": "success" for n in NAMES}
    condition = step("review", "copy")["if"]
    assert evaluate(condition, good, True, False)
    for outcome in ("skipped", "failure", "cancelled", ""):
        assert not evaluate(condition, {**good, f"steps.{name}.outcome": outcome}, True, False)


@pytest.mark.parametrize("outcome", ["skipped", "failure", "cancelled", ""])
def test_the_upload_wants_the_last_search_by_name(outcome):
    condition = step("review", "upload")["if"]
    good = {f"steps.{n}.outcome": "success" for n in NAMES}
    assert evaluate(condition, good, True, False)
    assert not evaluate(condition, {**good, "steps.answer.outcome": outcome}, True, False)


# ---- the writer ----

def test_the_writer_steps_run_only_when_review_writer_is_on():
    for name in WRITER_STEPS:
        assert "vars.REVIEW_WRITER == 'on'" in step("review", name)["if"]


def test_the_writer_runs_in_its_own_sandbox_with_its_limits():
    run = step("review", "writer")["run"]
    assert "--agent-timeout 5 --max-ai-credits 100" in run and '--home "$BOT_WRITER_HOME"' in run and "sandbox_run.py write" in run
    assert step("review", "writer") == {
        "name": "Run the writer", "id": "writer", "if": "vars.REVIEW_WRITER == 'on' && steps.writer-input.outputs.write == 'true'",
        "continue-on-error": True, "timeout-minutes": 9,
        "env": {"IMAGE_TAG": "${{ steps.sandbox.outputs.image-tag }}", "COPILOT_GITHUB_TOKEN": "${{ secrets.COPILOT_GITHUB_TOKEN }}"},
        "run": WRITER_RUN}
    # The step's limit above AWF's, and AWF's above the CLI's own seconds
    assert sandbox_run.WRITER_SECONDS < 5 * 60 < 9 * 60


def test_the_writer_sees_neither_the_legs_nor_the_judges_output_or_home():
    run = step("review", "writer")["run"]
    assert re.findall(r"\$BOT_(?:OUT|HOME|JUDGE_\w+)\b", run) == [] and re.findall(r"--mount \S+", run) == ['--mount "$BOT_WRITER_OUT:$BOT_WRITER_OUT:rw"']
    legs, judge, writer = (set(re.findall(r'"\$BOT_LOGS/[\w-]+"', step("review", name)["run"])) for name in ("legs", "judge", "writer"))
    assert writer and not writer & (legs | judge)


def test_every_search_covers_the_writers_folders():
    assert '"$BOT_WRITER_HOME" "$BOT_WRITER_OUT"' in step("review", "search")["run"]


def test_the_writer_comes_after_the_judge_is_searched_and_before_docker_is_wiped():
    names = [key(s) for s in steps("review")]
    assert names[names.index("after-judge"):names.index("wipe") + 1] == ["after-judge", *WRITER_STEPS, "wipe"]
    assert step("review", "after-writer")["if"] == "${{ always() && vars.REVIEW_WRITER == 'on' && steps.sandbox.outcome == 'success' }}"


def test_with_the_writer_on_nothing_fails():
    ended, green = play("review", writer="on")
    assert green and set(ended.values()) == {"success"}


# GitHub's == ignores case: On is on, as gather has it too
@pytest.mark.parametrize("writer", ["", "off", "on ", "true"])
def test_the_writer_runs_only_for_on(writer):
    ended, green = play("review", writer=writer)
    assert green and not any(ran(ended, n) for n in WRITER_STEPS) and ended["upload"] == "success"


@pytest.mark.parametrize("judge", ["true", "false"])
def test_a_judge_that_isnt_ok_isnt_written_and_is_handed_over_as_it_is(judge):
    ended, green = play("review", writer="on", judge=judge, write="false")
    assert green and not ran(ended, "writer") and not ran(ended, "merge") and ended["after-writer"] == ended["upload"] == "success"


def test_a_failed_writer_is_merged_and_handed_over():
    ended, green = play("review", writer="on", broken=["writer"])
    assert green and ended["after-writer"] == ended["merge"] == ended["upload"] == "success"


@pytest.mark.parametrize("name, how", [(name, how) for name in WRITER_STEPS for how in ("broken", "cancelled") if (name, how) != ("writer", "broken")])
def test_a_writer_step_that_fails_or_is_cancelled_hands_nothing_over(name, how):
    ended, green = play("review", writer="on", **{how: name if how == "cancelled" else [name]})
    assert not green and not any(ran(ended, n) for n in HANDED) and all(ran(ended, n) for n in [*CLEAN, "after-writer"])
    assert name == "merge" or not ran(ended, "merge")


@pytest.mark.parametrize("name", ["writer-input", "after-writer", "merge"])
def test_with_the_writer_on_the_copy_wants_its_checks_by_name(name):
    good = {f"steps.{n}.outcome": "success" for n in NAMES} | {"vars.REVIEW_WRITER": "on", "steps.writer-input.outputs.write": "true"}
    condition = step("review", "copy")["if"]
    assert evaluate(condition, good, True, False)
    for outcome in ("skipped", "failure", "cancelled", ""):
        assert not evaluate(condition, {**good, f"steps.{name}.outcome": outcome}, True, False)


@pytest.mark.parametrize("write, copied", [("false", True), ("true", False), ("", False), ("yes", False)])
def test_without_a_merge_only_a_judge_the_writer_never_had_is_copied(write, copied):
    """The judge's own ok answer is facts for the writer: never handed over unmerged."""
    values = {f"steps.{n}.outcome": "success" for n in NAMES} | {"vars.REVIEW_WRITER": "on", "steps.writer-input.outputs.write": write,
                                                                 "steps.writer.outcome": "skipped", "steps.merge.outcome": "skipped"}
    assert evaluate(step("review", "copy")["if"], values, True, False) == copied


def test_with_the_writer_off_the_copy_wants_none_of_its_steps():
    good = {f"steps.{n}.outcome": "success" for n in NAMES if n not in WRITER_STEPS}
    assert evaluate(step("review", "copy")["if"], good, True, False)


# The save job looks at the actor, the ref, the run's attempt and the shadow itself: of a review job that was lost there may be no word at all
@pytest.mark.parametrize("result", ["success", "failure", "cancelled", "skipped"])
@pytest.mark.parametrize("ref", ["refs/heads/main", "refs/heads/other", ""])
@pytest.mark.parametrize("actor", [*ACTORS, "alice", ""])
@pytest.mark.parametrize("again", [*ACTORS, "alice"])
@pytest.mark.parametrize("shadow", [True, False])
def test_save_runs_whatever_review_did_only_for_the_two_and_only_in_shadow(result, ref, actor, again, shadow):
    values = {"github.ref": ref, "github.actor": actor, "github.triggering_actor": again, "needs.review.result": result, "inputs.shadow": shadow}
    for attempt in ("1", "2", "11", "0", ""):
        runs = evaluate(flow()["jobs"]["save"]["if"], {**values, "github.run_attempt": attempt}, result == "success", result == "cancelled")
        assert runs == (ref == "refs/heads/main" and actor in ACTORS and again in ACTORS and attempt == "1" and shadow)


@pytest.mark.parametrize("result", ["success", "failure", "cancelled", "skipped"])
@pytest.mark.parametrize("ref", ["refs/heads/main", "refs/heads/other", ""])
@pytest.mark.parametrize("actor", [*ACTORS, "alice", ""])
@pytest.mark.parametrize("again", [*ACTORS, "alice"])
@pytest.mark.parametrize("shadow", [True, False])
@pytest.mark.parametrize("checked", ["true", "", "false"])
def test_save_runs_only_in_shadow_and_act_only_outside_it_after_a_passed_check(result, ref, actor, again, shadow, checked):
    values = {"github.ref": ref, "github.actor": actor, "github.triggering_actor": again, "needs.review.result": result, "inputs.shadow": shadow,
              "needs.review.outputs.checked": checked}
    for attempt in ("1", "2", "0", ""):
        both = {**values, "github.run_attempt": attempt}
        allowed = ref == "refs/heads/main" and actor in ACTORS and again in ACTORS and attempt == "1"
        assert evaluate(flow()["jobs"]["save"]["if"], both, result == "success", result == "cancelled") == (allowed and shadow)
        assert evaluate(flow()["jobs"]["act"]["if"], both, result == "success", result == "cancelled") == (allowed and not shadow and checked == "true")


RESULTS = ["success", "failure", "cancelled", "skipped"]


@pytest.mark.parametrize("result", RESULTS)
def test_save_goes_on_without_the_files_only_when_review_wasnt_green(result):
    ended, green = play("save", broken=["download"], result=result)
    assert green == ran(ended, "Save the shadow review") == (result != "success")


@pytest.mark.parametrize("result", RESULTS)
@pytest.mark.parametrize("how", [{"cancelled": "download"}, {"broken": ["Check out the scripts"]}], ids=str)
def test_nothing_else_lets_save_go_on(result, how):
    ended, green = play("save", result=result, **how)
    assert not green and not ran(ended, "Save the shadow review")


@pytest.mark.parametrize("outcome", ["success", "failure", "cancelled", "skipped", ""])
def test_save_gets_the_files_only_from_a_download_that_ended_well(outcome):
    found = value_of(step("save", "Save the shadow review")["env"]["ANSWER"], {"steps.download.outcome": outcome})
    assert found == ("/home/runner/bot-answer" if outcome == "success" else "")


# ---- the scripts as bash ----

RUNS = [(job, s["name"]) for job in ORDER for s in steps(job) if "run" in s] if (WORKFLOWS / "review.yml").exists() else []


def test_there_are_scripts():
    assert len(RUNS) == 23


@linux
@pytest.mark.parametrize("job, name", RUNS)
def test_every_script_is_valid_bash(tmp_path, job, name):
    (tmp_path / "step.sh").write_text(step(job, name)["run"])
    subprocess.run(["bash", "-n", tmp_path / "step.sh"], check=True, timeout=30)


GOOD = {"GITHUB_ACTOR": "github-actions[bot]", "GITHUB_TRIGGERING_ACTOR": "github-actions[bot]", "GITHUB_REF": "refs/heads/main", "GITHUB_RUN_ATTEMPT": "1",
        "REPO": "server", "PR": "1234", "ACTION": "review", "REQUEST_ID": "server-1234-issue-99", "ATTEMPT": "1", "SHADOW": "true", "REQUEST": "eyJhIjogMX0=",
        "LAST": "false", "HEAD_SHA": "0123456789abcdef0123456789abcdef01234567"}


def check(tmp_path, env):
    return bash(step("review", "check")["run"], tmp_path, **env)


@linux
@pytest.mark.parametrize("change", [{}, {"GITHUB_ACTOR": "Bot-MArley"}, {"ACTION": "review_again"}, {"ACTION": "approve"}, {"SHADOW": "false"}, {"LAST": "true"}, {"REQUEST_ID": "server-1234-review-7"}, {"ATTEMPT": "12"},
                                    {"REQUEST": "YQ=="}] + [{"REPO": repo, "REQUEST_ID": f"{repo}-1234-issue-99"} for repo in pr.REPOS], ids=str)
def test_a_good_dispatch_passes(tmp_path, change):
    done = check(tmp_path, {**GOOD, **change})
    assert done.returncode == 0 and done.stdout == done.stderr == ""
    assert re.fullmatch(r"at=[0-9]{10}\nchecked=true\n", (tmp_path / "output").read_text())


@linux
def test_shadow_false_is_accepted(tmp_path):
    done = check(tmp_path, {**GOOD, "SHADOW": "false"})
    assert done.returncode == 0 and done.stdout == done.stderr == ""


PUSH = {"ACTION": "push", "SHADOW": "false", "REQUEST_ID": "server-1234-push-0123456789ab"}


@linux
def test_a_push_is_accepted_for_its_own_head_and_never_in_shadow(tmp_path):
    assert set(flow()[True]) == {"workflow_dispatch"}
    assert flow()[True]["workflow_dispatch"]["inputs"]["action"]["options"] == ["review", "review_again", "approve", "push", "refresh"]
    assert check(tmp_path, {**GOOD, **PUSH}).returncode == 0
    for n, (change, said) in enumerate((({"SHADOW": "true"}, "a push is never a shadow"), ({"REQUEST_ID": "server-1234-push-aaaaaaaaaaaa"}, "a push's request_id must name its head"),
                                         ({"REQUEST_ID": "server-1234-push-0123456789"}, "request_id must be one of this PR"))):
        (tmp_path / str(n)).mkdir()
        done = check(tmp_path / str(n), {**GOOD, **PUSH, **change})
        assert done.returncode == 1 and done.stdout == f"::error::{said}" + chr(10)


@linux
@pytest.mark.parametrize("action", ["review", "review_again", "approve"])
def test_only_a_push_has_a_push_request_id(tmp_path, action):
    done = check(tmp_path, {**GOOD, "ACTION": action, "REQUEST_ID": "server-1234-push-0123456789ab"})
    assert done.returncode == 1 and done.stdout == "::error::only a push has a push's request_id" + chr(10)


@linux
@pytest.mark.parametrize("head", ["", "abc", "0123456789abcdef0123456789abcdef0123456g", "0123456789ABCDEF0123456789ABCDEF01234567"])
def test_approve_needs_a_head_sha(tmp_path, head):
    done = check(tmp_path, {**GOOD, "ACTION": "approve", "HEAD_SHA": head})
    assert done.returncode == 1 and done.stdout == "::error::head_sha must be 40 hex digits\n"


BAD = [
    ("GITHUB_ACTOR", ["alice", "", "bot-marley", "Bot-MArley2"]),
    ("GITHUB_TRIGGERING_ACTOR", ["alice", ""]),
    ("GITHUB_REF", ["refs/heads/other", "main", ""]),
    ("GITHUB_RUN_ATTEMPT", ["2", "0", ""]),
    ("SHADOW", ["", "True", "1", "true ", "true\n", "false\n"]),
    ("LAST", ["", "True", "1", "false\n", "yes"]),
    ("HEAD_SHA", ["", "0123", "0123456789ABCDEF0123456789ABCDEF01234567", "0123456789abcdef0123456789abcdef0123456", "0123456789abcdef0123456789abcdef012345678",
                  "0123456789abcdef0123456789abcdef01234567\n", "g123456789abcdef0123456789abcdef01234567"]),
    ("REPO", ["Server", "pr-triage", "", "server|frontend", "*"]),
    ("PR", ["0", "01234", "-1", "", "1234 ", "12345", "$(id)"]),
    ("ACTION", ["reply", "", "review ", "Review", "review\n", "review|approve"]),
    ("REQUEST_ID", ["server-1234-issue-0", "server-1234-pullreview-9", "server-1235-issue-99", "server-1234-issue-99\n", ""]),
    ("ATTEMPT", ["0", "01", "", "x", "1234567890"]),
    ("REQUEST", ["", "{}", "a b", "YWFh\n", "$(id)"]),
]


@linux
def test_checked_is_written_last_and_only_after_every_refusal(tmp_path):
    done = check(tmp_path, GOOD)
    assert done.returncode == 0 and re.fullmatch(r"at=[0-9]{10}\nchecked=true\n",(tmp_path / "output").read_text())
    for n, change in enumerate(({"ACTION": "approve", "HEAD_SHA": "abc"}, {"ACTION": "push"}, {"REQUEST": "$(id)"})):
        (tmp_path / str(n)).mkdir()
        done = check(tmp_path / str(n), {**GOOD, **change})
        assert done.returncode == 1 and "checked" not in (tmp_path / str(n) / "output").read_text()


@linux
@pytest.mark.parametrize("change", [{name: value} for name, values in BAD for value in values], ids=ascii)
def test_a_bad_dispatch_is_refused_in_fixed_words(tmp_path, change):
    done = check(tmp_path, {**GOOD, **change})
    assert done.returncode == 1 and done.stderr == ""
    assert re.fullmatch(r"::error::[A-Za-z0-9 _]+\n", done.stdout)


@linux
@pytest.mark.parametrize("name", [*ACT_INPUTS, "SHADOW", "GITHUB_ACTOR", "GITHUB_REF", "GITHUB_RUN_ATTEMPT"])
def test_a_missing_value_is_refused(tmp_path, name):
    assert check(tmp_path, {k: v for k, v in GOOD.items() if k != name}).returncode != 0


@linux
@pytest.mark.parametrize("minutes", LEGS_MINUTES)
@pytest.mark.parametrize("credits", LEGS_CREDITS)
def test_the_limits_step_passes_the_limits_on(tmp_path, minutes, credits):
    done = bash(step("review", "limits")["run"], tmp_path, LEG_MINUTES=str(minutes), LEG_CREDITS=str(credits))
    assert done.returncode == 0 and done.stdout == done.stderr == ""
    assert (tmp_path / "output").read_text() == f"agent_minutes={minutes + 2}\nstep_minutes={minutes + 4}\nleg_credits={credits}\n"


@linux
@pytest.mark.parametrize("name, value", [("LEG_MINUTES", v) for v in ("", "5", "10", "020", "20 ", "20\n", "2e1", "$(id)", "100")]
                         + [("LEG_CREDITS", v) for v in ("", "60", "6000", "600 ", "2000\n", "-600")])
def test_the_limits_step_refuses_anything_else(tmp_path, name, value):
    done = bash(step("review", "limits")["run"], tmp_path, **{"LEG_MINUTES": "20", "LEG_CREDITS": "600", name: value})
    assert done.returncode == 1 and re.fullmatch(r"::error::[A-Za-z0-9 _']+\n", done.stdout) and not (tmp_path / "output").exists()


@pytest.fixture
def home(tmp_path):
    """The job's env, in a folder of the test's own."""
    (tmp_path / "home").mkdir()
    return {name: str(tmp_path / "home" / Path(value).name) for name, value in flow()["jobs"]["review"]["env"].items()}


@linux
def test_the_folders_are_private_and_new(tmp_path, home):
    run = step("review", "folders")["run"]
    assert bash(run, tmp_path, **home).returncode == 0
    made = {p.name: p.stat().st_mode & 0o777 for p in (tmp_path / "home").iterdir()}
    assert made == {Path(home[name]).name: 0o700 for name in DIRS}
    assert bash(run, tmp_path, **home).returncode != 0


class Copying:
    def __init__(self, tmp_path, home):
        self.tmp, self.home = tmp_path, home
        self.box, self.out, self.judged = Path(home["BOT_BOX"]), Path(home["BOT_OUT"]), Path(home["BOT_JUDGE_OUT"])
        for folder in (self.box, *(self.out / leg for leg in review_judge.LEGS), self.judged / "judge"):
            folder.mkdir(parents=True)
        Path(home["GATHERED"]).write_text('{"head": "x"}')
        Path(home["LETTERS"]).write_text('{"A": "grok"}')
        (self.box / "comments.json").write_text("[]")
        (self.box / "memory-index.md").write_text("- a-rule")
        for leg in review_judge.LEGS:
            (self.out / leg / "result.json").write_text(f'{{"status": "{leg}"}}')
        (self.judged / "judge" / "result.json").write_text('{"status": "judge"}')

    def run(self):
        done = bash(step("review", "copy")["run"], self.tmp, **self.home)
        there = Path(self.home["BOT_ANSWER"])
        return done, {p.name: p.read_text() for p in there.iterdir()} if there.exists() else None


@pytest.fixture
def copying(tmp_path, home):
    return Copying(tmp_path, home)


@linux
def test_the_files_are_copied_and_nothing_else(copying):
    for folder in (copying.out / "claude" / "claude1", Path(copying.home["BOT_LOGS"]) / "proxy", copying.box / "repo"):
        folder.mkdir(parents=True)
        (folder / "stdout.jsonl").write_text("words")
    (copying.box / "legs.json").write_text("words")
    before = set(copying.tmp.rglob("*"))
    done, files = copying.run()
    assert (done.returncode, done.stdout, done.stderr) == (0, "", "")
    # Nothing of the box: both sandboxes could change it
    assert files == {"gathered.json": '{"head": "x"}', "letters.json": '{"A": "grok"}',
                     **{f"{leg}.json": f'{{"status": "{leg}"}}' for leg in review_judge.LEGS}, "judge.json": '{"status": "judge"}'}
    answer = Path(copying.home["BOT_ANSWER"])
    assert set(copying.tmp.rglob("*")) - before == {answer, copying.tmp / "step.sh", *(answer / name for name in files)}
    assert answer.stat().st_mode & 0o777 == 0o700


@linux
def test_what_never_ran_left_nothing_to_copy(copying):
    for path in (Path(copying.home["LETTERS"]), copying.judged / "judge" / "result.json", copying.out / "grok" / "result.json"):
        path.unlink()
    done, files = copying.run()
    assert done.returncode == 0 and set(files) == {"gathered.json", "claude.json", "sage.json"}


@linux
@pytest.mark.parametrize("which", ["GATHERED", "claude", "LETTERS", "grok", "judge"])
@pytest.mark.parametrize("make", [lambda p: p.symlink_to("/etc/hostname"), lambda p: p.symlink_to("/nowhere"), lambda p: p.mkdir(), os.mkfifo if hasattr(os, "mkfifo") else None,
                                  lambda p: p.write_bytes(b"x" * 1_000_000)], ids=["link", "dangling", "folder", "pipe", "large"])
def test_only_plain_files_under_a_megabyte_are_copied(copying, which, make):
    path = {"GATHERED": Path(copying.home["GATHERED"]), "claude": copying.out / "claude" / "result.json", "LETTERS": Path(copying.home["LETTERS"]),
            "grok": copying.out / "grok" / "result.json", "judge": copying.judged / "judge" / "result.json"}[which]
    path.unlink()
    make(path)
    done, files = copying.run()
    assert done.returncode == 1 and re.fullmatch(r"::error::not a plain file under 1 MB: [\w-]+\.(json|md)\n", done.stdout) and done.stderr == ""


@linux
@pytest.mark.parametrize("leg", ["grok", "judge"])
def test_a_result_in_a_linked_folder_isnt_copied(copying, tmp_path, leg):
    folder = copying.out / leg if leg != "judge" else copying.judged / "judge"
    (tmp_path / "elsewhere").mkdir()
    (tmp_path / "elsewhere" / "result.json").write_text('{"status": "ok"}')
    for path in folder.iterdir():
        path.unlink()
    folder.rmdir()
    folder.symlink_to(tmp_path / "elsewhere")
    done, _ = copying.run()
    assert done.returncode == 1 and done.stdout == f"::error::not a plain file under 1 MB: {leg}.json\n"


@linux
def test_what_gather_wrote_must_be_there(copying):
    Path(copying.home["GATHERED"]).unlink()
    assert copying.run()[0].returncode == 1


@linux
def test_the_merged_result_is_handed_over_as_the_judges_with_the_writers(copying):
    Path(copying.home["MERGED"]).write_text('{"status": "merged"}')
    (Path(copying.home["BOT_WRITER_OUT"]) / "writer").mkdir(parents=True)
    (Path(copying.home["BOT_WRITER_OUT"]) / "writer" / "result.json").write_text('{"status": "writer"}')
    done, files = copying.run()
    assert (done.returncode, done.stdout, done.stderr) == (0, "", "")
    assert files["judge.json"] == '{"status": "merged"}' and files["writer.json"] == '{"status": "writer"}'


@linux
@pytest.mark.parametrize("which", ["judge", "writer"])
def test_the_writers_files_must_be_plain_too(copying, which):
    path = Path(copying.home["MERGED"]) if which == "judge" else Path(copying.home["BOT_WRITER_OUT"]) / "writer" / "result.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.symlink_to("/etc/hostname")
    done, _ = copying.run()
    assert done.returncode == 1 and done.stdout == f"::error::not a plain file under 1 MB: {which}.json\n"


def test_nothing_is_copied_from_the_box():
    assert "$BOT_BOX" not in step("review", "copy")["run"]


@linux
def test_a_folder_that_is_there_already_is_refused(copying):
    Path(copying.home["BOT_ANSWER"]).mkdir()
    assert copying.run()[0].returncode != 0


# ---- what the log says ----

AT = {"STARTED": "1000000000", "FOLDERS": "1000000060", "REMOVED": "1000000080", "LEGS_DONE": "1000000680", "JUDGE_START": "1000000690",
      "JUDGE_DONE": "1000000990"}


def said(tmp_path, home, results=None, **env):
    if results is not None:
        Path(home["BOT_ANSWER"]).mkdir()
        for name, text in results.items():
            (Path(home["BOT_ANSWER"]) / f"{name}.json").write_text(text)
    done = bash(step("review", "Say what happened")["run"], tmp_path, **{**home, **AT, "OUTCOMES": "check=success answer=success", **env})
    assert done.returncode == 0 and done.stderr == ""
    lines = done.stdout.splitlines()
    found = dict(line.split(": ", 1) for line in lines)
    assert len(found) == len(lines)
    return found


def test_the_log_is_told_of_every_step():
    assert step("review", "Say what happened")["if"] == "always()"


@linux
def test_the_log_says_how_long_it_took_and_what_came_of_it(tmp_path, home):
    lines = said(tmp_path, home, {"grok": '{"status": "ok", "seconds": 81.26, "credits": 12.5, "answer": ["secret words"]}',
                                  "sage": '{"status": "timeout", "seconds": 600, "credits": null}', "claude": '{"status": "crash", "error": "KeyError"}',
                                  "judge": '{"status": "ok", "seconds": 61, "credits": 30}'})
    assert re.fullmatch(r"[0-9]+ s", lines.pop("checks"))
    assert lines == {"setup": "60 s", "gather": "20 s", "legs' sandbox": "600 s", "judge's sandbox": "300 s", "grok": "ok 81.3 s 12.5 credits",
                     "sage": "timeout 600.0 s -", "claude": "crash (KeyError) - -", "judge": "ok 61.0 s 30.0 credits", "failed": "none"}


@linux
def test_the_log_says_why_a_leg_exited_only_in_the_sandboxs_words(tmp_path, home):
    lines = said(tmp_path, home, {"grok": '{"status": "exit", "reason": "rate-limited", "seconds": 56, "credits": null}',
                                  "sage": '{"status": "exit", "reason": "429 from https://example.invalid", "seconds": 5, "credits": null}',
                                  "claude": '{"status": "exit", "seconds": 5, "credits": null}'})
    assert (lines["grok"], lines["sage"], lines["claude"]) == ("exit (rate-limited) 56.0 s -", "exit 5.0 s -", "exit 5.0 s -")


@linux
def test_the_log_names_what_failed(tmp_path, home):
    assert said(tmp_path, home, OUTCOMES="check=success after-legs=failure wipe=cancelled copy=skipped deep=")["failed"] == "after-legs wipe"


@linux
def test_the_log_bears_what_is_missing(tmp_path, home):
    lines = said(tmp_path, home, **{name: "" for name in AT})
    assert {lines[k] for k in ("setup", "gather", "legs' sandbox", "judge's sandbox", "checks")} == {"-"}
    assert {lines[k] for k in ("grok", "sage", "claude", "judge")} == {"none - -"}


@linux
@pytest.mark.parametrize("result", [
    "", "words", "[]", "null", '"words"', "[" * 100_000, '{"status": "::error::words"}', '{"status": {"a": "words"}, "credits": "words"}',
    '{"status": "ok\\n::warning::words", "seconds": "words", "credits": ["words"]}', '{"status": "ok", "seconds": NaN, "credits": Infinity}',
    '{"status": "ok", "seconds": -5, "credits": 1e300}', '{"status": "crash", "error": "words words"}'], ids=range(12))
def test_the_log_has_nothing_of_the_models(tmp_path, home, result):
    lines = said(tmp_path, home, dict.fromkeys(("grok", "sage", "claude", "judge"), result))
    assert all(lines[name] in ("ok - -", "none - -", "crash - -") for name in ("grok", "sage", "claude", "judge"))
    assert "words" not in str(lines)


@linux
@pytest.mark.parametrize("outcome", ["failure", "cancelled", "skipped", ""])
def test_the_results_are_read_only_after_the_last_search(tmp_path, home, outcome):
    lines = said(tmp_path, home, {"judge": '{"status": "ok", "seconds": 5, "credits": 5}'}, OUTCOMES=f"copy=success answer={outcome}")
    assert lines["judge"] == "none - -"


REFRESH = {"ACTION": "refresh", "SHADOW": "false", "REQUEST_ID": "server-1234-refresh-0123456789ab-2612051815"}


@linux
def test_refresh_is_an_action(tmp_path):
    assert flow()[True]["workflow_dispatch"]["inputs"]["action"]["options"] == ["review", "review_again", "approve", "push", "refresh"]
    assert check(tmp_path, {**GOOD, **REFRESH}).returncode == 0
    for n, (env, said) in enumerate((({**REFRESH, "REQUEST_ID": "server-1234-refresh-aaaaaaaaaaaa-2612051815"}, "a refresh's request_id must name its head"),
                                     ({**REFRESH, "SHADOW": "true"}, "a refresh is never a shadow"),
                                     ({"ACTION": "review", "REQUEST_ID": REFRESH["REQUEST_ID"]}, "only a refresh has a refresh's request_id"),
                                     ({**REFRESH, "REQUEST_ID": "server-1234-refresh-0123456789ab-26120518"}, "request_id must be one of this PR"))):
        (tmp_path / str(n)).mkdir()
        done = check(tmp_path / str(n), {**GOOD, **env})
        assert done.returncode == 1 and done.stdout == f"::error::{said}" + chr(10)
