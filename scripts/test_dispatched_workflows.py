"""Tests for the workflows the triage run and dashboard.yml dispatch: queue-merge.yml and board-update.yml. Run: python -m pytest scripts/test_dispatched_workflows.py"""

import json
import re
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import poll_replies as pr  # noqa: E402

HEAD = "a" * 40
QUEUE = yaml.safe_load((HERE.parent / ".github/workflows/queue-merge.yml").read_text())
JOB = QUEUE["jobs"]["queue"]
CHECK, QUEUE_IT, MERGE_IT = (next(s for s in JOB["steps"] if s["name"] == name)
                             for name in ("Check the request, the requester and the approval", "Queue it", "Merge it"))


def inputs():
    return (QUEUE.get("on") or QUEUE[True])["workflow_dispatch"]["inputs"]


def test_queue_merge_takes_the_repo_from_a_fixed_choice():
    repo = inputs()["repo"]
    # Not required: a dispatch that leaves it out gets the default
    assert repo["type"] == "choice" and repo["options"] == ["server", "frontend", "models"] and repo["default"] == "server" and "required" not in repo
    assert JOB["env"]["REPO"] == "${{ inputs.repo }}"
    # Checked again before any use: a dispatch through the API isn't held to the choice
    first = CHECK["run"].splitlines()[1]
    assert first.startswith('[[ "$REPO" =~ ^(server|frontend|models)$ ]] || {') and CHECK["run"].index(first) < CHECK["run"].index("gh api")


def test_queue_merge_run_name_and_concurrency_name_the_repo():
    title = re.sub(r"\$\{\{ inputs\.(\w+) \}\}", lambda m: {"repo": "server", "pr": "7", "head_sha": HEAD}[m[1]], QUEUE["run-name"])
    assert title == f"Queue server#7 {HEAD}"
    assert QUEUE["concurrency"]["group"] == "queue-merge-${{ inputs.repo }}-${{ inputs.pr }}"


def test_queue_merge_keeps_its_permissions_and_pinned_checkout():
    assert QUEUE["permissions"] == {} and JOB["permissions"] == {"contents": "read"}
    assert JOB["steps"][0]["uses"] == "actions/checkout@9c091bb21b7c1c1d1991bb908d89e4e9dddfe3e0"


def test_only_server_is_queued_and_frontend_and_models_are_squash_merged():
    assert QUEUE_IT["if"] == "inputs.repo == 'server'" and MERGE_IT["if"] == "inputs.repo != 'server'"
    assert 'pulls/$PR/merge-async" -f merge_action=merge_queue -f sha="$HEAD_SHA"' in QUEUE_IT["run"]
    assert "merge-async" not in MERGE_IT["run"] and "merge_queue" not in MERGE_IT["run"]
    assert 'gh api -X PUT "repos/music-assistant/$REPO/pulls/$PR/merge" -f merge_method=squash -f sha="$HEAD_SHA"' in MERGE_IT["run"]


def test_every_path_and_key_uses_the_input_repo():
    runs = "\n".join(step.get("run", "") for step in JOB["steps"])
    assert "music-assistant/server" not in runs and "server#" not in runs and "/server/" not in runs
    assert '--arg key "$REPO#$PR"' in runs and 'f"{repo}#{number}" in poller.get("muted", [])' in runs
    assert '(f"/{repo}/issues/{number}", f"/{repo}/pulls/{number}")' in runs
    assert 'repos/music-assistant/$REPO/collaborators/$by/permission' in runs
    # The manifests are server's alone, and are read only there
    manifests = runs.index("manifest.json?ref=")
    assert runs.rindex('if [ "$REPO" != server ]; then', 0, manifests) < runs.rindex("else", 0, manifests)


def script():
    """The check step's Python, as the runner hands it to python3."""
    text = CHECK["run"]
    return text.split("<<'PY'\n", 1)[1].rsplit("\nPY", 1)[0]


TEAM = {"alice", "bob", "dave", "erin", "frank"}


def runs_of(checks):
    """{name: conclusion} as the head's check runs, one per name."""
    return [{"name": name, "status": "completed" if conclusion else "in_progress", "conclusion": conclusion} for name, conclusion in checks.items()]


def check(tmp_path, monkeypatch, repo, merge=None, checks=None, reviews=None, permission="read", author="zed", base="main", runs=None):
    """Run the check step's Python on these files, as the step writes them. Returns its exit message, or None when it passes.
    checks is {name: conclusion}; runs, the check runs themselves."""
    merge = {"head_sha": HEAD, "by": "bob", "kind": "issue", "id": 5} if merge is None else merge
    files = {
        "pr.json": {"number": 7, "state": "open", "draft": False, "head": {"sha": HEAD}, "user": {"login": author},
                    "base": {"ref": base, "repo": {"name": repo}}},
        "poller.json": {"merge_requests": {f"{repo}#7": merge}}, "merge.json": merge,
        "comment.json": {"user": {"login": merge.get("by")}, "issue_url": f"https://api.github.com/repos/music-assistant/{repo}/issues/7",
                         "body": "@Bot-MArley merge"},
        "permission.json": {"permission": permission}, "base-manifest.json": None, "head-manifest.json": None,
    }
    for name, value in files.items():
        (tmp_path / name).write_text(json.dumps(value))
    (tmp_path / "checks.jsonl").write_text("\n".join(json.dumps(r) for r in (runs if runs is not None else runs_of(checks or {}))))
    approved = [{"state": "APPROVED", "commit_id": HEAD, "user": {"login": "Bot-MArley", "id": pr.BOT_ID}}]
    (tmp_path / "files.jsonl").write_text("")
    (tmp_path / "reviews.jsonl").write_text("\n".join(json.dumps(r) for r in (approved if reviews is None else reviews)))
    monkeypatch.chdir(tmp_path)
    for name, value in {"REPO": repo, "HEAD_SHA": HEAD, "PR": "7", "GITHUB_REPOSITORY": "music-assistant/pr-triage", "STATE_TOKEN": "t"}.items():
        monkeypatch.setenv(name, value)
    monkeypatch.setattr(pr, "team_list", lambda repo, token: TEAM)
    try:
        exec(script(), {"__name__": "__main__"})
    except SystemExit as stop:
        return str(stop)
    return None


FRONTEND_GREEN = {"Test and Lint": "success", "Verify": "success", "Build": None}


def test_a_team_members_request_on_an_approved_green_frontend_head_passes(tmp_path, monkeypatch):
    assert check(tmp_path, monkeypatch, "frontend", checks=FRONTEND_GREEN) is None


def test_frontend_and_models_are_held_to_their_checks(tmp_path, monkeypatch):
    assert check(tmp_path, monkeypatch, "frontend", checks={"Test and Lint": "success"}) == "::error::not queueing: Verify isn't green"
    assert check(tmp_path, monkeypatch, "models", checks={"lint": "success", "test (3.14)": None}) == "::error::not queueing: CI isn't green"
    assert check(tmp_path, monkeypatch, "models", checks={}) == "::error::not queueing: CI isn't green"
    assert check(tmp_path, monkeypatch, "models", checks={"lint": "success", "Verify": "skipped"}) is None


def test_a_frontend_request_from_someone_who_may_not_ask_is_refused(tmp_path, monkeypatch):
    merge = {"head_sha": HEAD, "by": "carol", "kind": "issue", "id": 5}
    assert check(tmp_path, monkeypatch, "frontend", merge=merge, checks=FRONTEND_GREEN, permission="admin") == (
        "::error::not queueing: only a maintainer, or a repo admin on their own PR, can ask")
    assert check(tmp_path, monkeypatch, "frontend", merge=merge, checks=FRONTEND_GREEN, permission="admin", author="carol") is None


def test_a_frontend_head_without_an_approval_or_into_another_branch_is_refused(tmp_path, monkeypatch):
    assert check(tmp_path, monkeypatch, "frontend", checks=FRONTEND_GREEN, reviews=[]) == (
        "::error::not queueing: this commit has no approval from Bot-MArley or a maintainer")
    assert check(tmp_path, monkeypatch, "models", checks={"lint": "success"}, base="dev") == "::error::not queueing: it isn't a PR into main"


def test_a_request_recorded_for_another_repo_doesnt_count(tmp_path, monkeypatch):
    assert check(tmp_path, monkeypatch, "frontend", merge={}, checks=FRONTEND_GREEN) == "::error::not queueing: no merge request covers this head"


def test_a_failed_run_isnt_hidden_by_a_green_run_of_the_same_name(tmp_path, monkeypatch):
    runs = [{"name": "test (3.14)", "status": "completed", "conclusion": "failure"}, {"name": "test (3.14)", "status": "completed", "conclusion": "success"}]
    assert check(tmp_path, monkeypatch, "models", runs=runs) == "::error::not queueing: CI isn't green"
    assert check(tmp_path, monkeypatch, "frontend", runs=runs_of({"Test and Lint": "failure"}) + runs_of(FRONTEND_GREEN)) == (
        "::error::not queueing: Test and Lint isn't green")


def team_review(login, state, at, uid=2000):
    return {"state": state, "commit_id": HEAD, "user": {"login": login, "id": uid}, "submitted_at": at}


def test_a_team_members_open_change_request_stops_a_models_merge(tmp_path, monkeypatch):
    green = {"lint": "success"}
    approved = team_review("alice", "APPROVED", "2026-12-08T10:00:00Z")
    asked = team_review("dave", "CHANGES_REQUESTED", "2026-12-08T11:00:00Z", uid=2001)
    assert check(tmp_path, monkeypatch, "models", checks=green, reviews=[approved, asked]) == (
        "::error::not queueing: a maintainer's change request is still open")
    then = team_review("dave", "APPROVED", "2026-12-08T12:00:00Z", uid=2001)
    assert check(tmp_path, monkeypatch, "models", checks=green, reviews=[approved, asked, then]) is None


def test_a_change_request_leaves_a_server_merge_request_as_it_was(tmp_path, monkeypatch):
    approved = team_review("alice", "APPROVED", "2026-12-08T10:00:00Z")
    asked = team_review("dave", "CHANGES_REQUESTED", "2026-12-08T11:00:00Z", uid=2001)
    assert check(tmp_path, monkeypatch, "server", reviews=[approved, asked], base="dev", permission="admin", author="bob") is None


WORKFLOWS = {name: yaml.safe_load((HERE.parent / ".github/workflows" / name).read_text()) for name in ("queue-merge.yml", "board-update.yml")}
ACTORS = "github.actor == 'Bot-MArley' || github.actor == 'github-actions[bot]'"


def test_queue_and_board_accept_both_actors():
    for workflow in WORKFLOWS.values():
        assert workflow["jobs"] and all(job["if"] == ACTORS for job in workflow["jobs"].values())


# Each job's permissions and its steps' run text before Actions could dispatch them (116d9ac8c)
CHECKS = {
    ("queue-merge.yml", "queue"): ({"contents": "read"}, {
        "Check the request, the requester and the approval": r"""set -euo pipefail
[[ "$REPO" =~ ^(server|frontend|models)$ ]] || { echo "::error::repo must be server, frontend or models"; exit 1; }
[[ "$PR" =~ ^[0-9]+$ ]] || { echo "::error::pr must be a number"; exit 1; }
[[ "$HEAD_SHA" =~ ^[0-9a-f]{40}$ ]] || { echo "::error::head_sha must be a full commit SHA"; exit 1; }
gh api "repos/music-assistant/$REPO/pulls/$PR" > pr.json
gh api --paginate "repos/music-assistant/$REPO/pulls/$PR/files?per_page=100" --jq '.[]' > files.jsonl
gh api --paginate "repos/music-assistant/$REPO/pulls/$PR/reviews?per_page=100" --jq '.[]' > reviews.jsonl
GH_TOKEN=$STATE_TOKEN gh api "repos/$GITHUB_REPOSITORY/contents/poller.json?ref=poller-state" \
  -H "Accept: application/vnd.github.raw" > poller.json
jq --arg key "$REPO#$PR" '.merge_requests[$key] // {}' poller.json > merge.json
# The comment the request came from, the requester's permission on the PR's repo, and outside server the head's
# check runs, or in server the provider's manifest on the base branch and at this head (null when missing)
echo '{}' > comment.json
echo '{}' > permission.json
: > checks.jsonl
echo null > base-manifest.json
echo null > head-manifest.json
by=$(jq -r '.by // empty' merge.json)
id=$(jq -r '.id // empty' merge.json)
if [[ "$by" =~ ^[A-Za-z0-9-]+$ && "$id" =~ ^[0-9]+$ ]]; then
  where=$(jq -r 'if .kind == "review" then "pulls" else "issues" end' merge.json)
  gh api "repos/music-assistant/$REPO/$where/comments/$id" > comment.json || echo '{}' > comment.json
  gh api "repos/music-assistant/$REPO/collaborators/$by/permission" > permission.json || echo '{}' > permission.json
fi
if [ "$REPO" != server ]; then
  gh api --paginate "repos/music-assistant/$REPO/commits/$HEAD_SHA/check-runs?per_page=100" \
    --jq '.check_runs[]' > checks.jsonl
else
  provider=$(python3 -c 'import json, sys; sys.path.insert(0, "scripts"); from poll_replies import owned_provider; print(owned_provider([json.loads(l) for l in open("files.jsonl") if l.strip()]) or "")')
  if [[ "$provider" =~ ^[a-z0-9_]+$ ]]; then
    base_ref=$(jq -r .base.ref pr.json)
    for side in base head; do
      ref=$([ $side = base ] && echo "$base_ref" || echo "$HEAD_SHA")
      gh api "repos/music-assistant/$REPO/contents/music_assistant/providers/$provider/manifest.json?ref=$ref" \
        -H "Accept: application/vnd.github.raw" > "$side-manifest.json" 2>/dev/null || echo null > "$side-manifest.json"
    done
  fi
fi
python3 - <<'PY'
import json, os, sys
sys.path.insert(0, "scripts")
from poll_replies import BOT_ID, changes_requested, checks_of, checks_off, find_command, merge_refusals, team_list
pr = json.load(open("pr.json"))
files = [json.loads(line) for line in open("files.jsonl") if line.strip()]
reviews = [json.loads(line) for line in open("reviews.jsonl") if line.strip()]
checks = checks_of(json.loads(line) for line in open("checks.jsonl") if line.strip())
poller, merge, comment, permission, base_manifest, head_manifest = (json.load(open(f)) for f in (
    "poller.json", "merge.json", "comment.json", "permission.json", "base-manifest.json", "head-manifest.json"))
repo, head, number = os.environ["REPO"], os.environ["HEAD_SHA"], os.environ["PR"]
team = team_list(os.environ["GITHUB_REPOSITORY"], os.environ["STATE_TOKEN"])
problems = []
if len(team) < 5:
    problems.append("couldn't read the Maintainers list from CLAUDE.md")
if pr["state"] != "open" or pr.get("draft"):
    problems.append("PR must be open and not a draft")
if pr["head"]["sha"] != head:
    problems.append("PR head moved")
if f"{repo}#{number}" in poller.get("muted", []):
    problems.append("PR is muted (@Bot-MArley stop)")
if merge.get("head_sha") != head:
    problems.append("no merge request covers this head")
else:
    on_this_pr = (comment.get("issue_url") or comment.get("pull_request_url") or "").endswith(
        (f"/{repo}/issues/{number}", f"/{repo}/pulls/{number}"))
    if not (merge.get("by") == (comment.get("user") or {}).get("login") and on_this_pr
            and find_command(comment.get("body") or "") == "merge"):
        problems.append("the merge request isn't its requester's own merge comment on this PR")
    else:
        problems += merge_refusals(merge["by"], pr, files, base_manifest, head_manifest, team,
                                   permission.get("permission") == "admin")
# An approval of this exact commit, by Bot-MArley or a maintainer
approvers = sorted({r["user"]["login"] for r in reviews
                    if r.get("state") == "APPROVED" and r.get("commit_id") == head and r.get("user")
                    and (r["user"]["id"] == BOT_ID or r["user"]["login"].lower() in team)})
if not approvers:
    problems.append("this commit has no approval from Bot-MArley or a maintainer")
# Server's merge queue runs CI itself and GitHub holds its change requests; frontend and models are merged as they are now
if repo != "server":
    if changes_requested(reviews, team):
        problems.append("a maintainer's change request is still open")
    problems += [f"{name} isn't green" for name in checks_off(repo, checks)]
if problems:
    sys.exit("::error::not queueing: " + "; ".join(problems))
print(f"queueing at @{merge['by']}'s request; approved by {', '.join(approvers)}")
PY
""",
        "Queue it": r"""set -euo pipefail
gh api -X PUT "repos/music-assistant/$REPO/pulls/$PR/merge-async" -f merge_action=merge_queue -f sha="$HEAD_SHA" > response.json
cat response.json
id=$(jq -r '.id // empty' response.json)
[ -n "$id" ] || exit 0  # already queued or merged
for _ in $(seq 1 12); do
  status=$(gh api "repos/music-assistant/$REPO/pulls/$PR/merge-async/$id" --jq .status)
  echo "status: $status"
  case "$status" in
    enqueued|merged) exit 0 ;;
    failed) gh api "repos/music-assistant/$REPO/pulls/$PR/merge-async/$id"; exit 1 ;;
  esac
  sleep 10
done
echo "::warning::queue request still $status after 2 minutes; the next triage run checks the PR"
""",
        "Merge it": r"""set -euo pipefail
# A refused merge (behind main, unresolved conversations) fails the run, and a maintainer merges it
gh api -X PUT "repos/music-assistant/$REPO/pulls/$PR/merge" -f merge_method=squash -f sha="$HEAD_SHA"
""",
    }),
    ("board-update.yml", "update"): ({"contents": "read"}, {
        "Check and apply": r"""python3 scripts/board_update.py""",
    }),
}


def test_their_checks_are_unchanged():
    jobs = {(name, job_name): (job["permissions"], {step["name"]: step["run"] for step in job["steps"] if "run" in step})
            for name, workflow in WORKFLOWS.items() for job_name, job in workflow["jobs"].items()}
    assert jobs == CHECKS
    assert all(workflow["permissions"] == {} for workflow in WORKFLOWS.values())


ACTIONS_BULLET = (
    '- When the payload has `"actions": "github"`, GitHub Actions takes this run\'s actions on GitHub: hardware asks and drafts, '
    "approvals, the board's links, offers, items and ticks, and merge queueing. Post, approve, dispatch and move to draft nothing, "
    "and request no reviews. Do everything else as usual, record what you find on GitHub in `state.json` (Actions' posts and runs "
    "count as yours), and keep the dashboard current."
)


def test_triage_md_has_the_actions_bullet():
    section = (HERE.parent / "TRIAGE.md").read_text(encoding="utf-8").split("\n## Which PRs to review\n", 1)[1]
    assert next(line for line in section.splitlines() if line.startswith("- ")) == ACTIONS_BULLET


BULLET = ("- While the repo variables `TRIAGE_BY` and `DASHBOARD_BY` are both `github`, the routines are off: reviews, replies, the hourly actions "
          "and the dashboard run on GitHub Actions, with the models in the repo variables `REVIEW_MODEL`, `WRITER_MODEL`, `GPT_MODEL` and "
          "`SAGE_MODEL`. The rest of this section applies to the routines, which run again only after a rollback.")


def test_claude_md_bullet():
    text = (HERE.parent / "CLAUDE.md").read_text(encoding="utf-8")
    section = text.split("## Models and subagents\n", 1)[1]
    assert section.splitlines()[0] == BULLET
    gate = yaml.safe_load((HERE.parent / ".github/workflows/triage-gate.yml").read_text())
    assert gate["jobs"]["gate"]["steps"][-1]["env"]["DASHBOARD_BY"] == "${{ vars.DASHBOARD_BY }}"
