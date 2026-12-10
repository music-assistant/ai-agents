#!/usr/bin/env python3
"""Check a review or reply that the routine prepared, and post it as Bot-MArley. No model runs here.

Usage: post_checked.py request|approval|draft|post
The steps of post-review.yml run one mode each, in the folder where review.json is.

Environment:
  REPO, PR, HEAD_SHA, REPLY_TO, ALLOW_REPEAT, MARK_DRAFT   the dispatch's inputs
  GH_TOKEN            Bot-MArley's token, to read the PR and to post
  STATE_TOKEN         token that reads this repo's gpt-results and poller-state branches
  GITHUB_REPOSITORY   this repo (music-assistant/pr-triage)
  REVIEWS_BY          "github" when Actions writes the reviews
"""
import json
import os
import re
import sys
from pathlib import Path

# With -I a script doesn't find the modules beside it
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True
import poll_replies as pr  # noqa: E402

BOT_ID = 344840164  # Bot-MArley
BUMP_AUTHORS = {"dependabot[bot]", "renovate[bot]", "musicassistant-bot[bot]"}
# A PR text saying the change wasn't tried on a real device, e.g. "Not tested on a real BluOS device"
NOT_ON_HARDWARE = (
    r"\b(?:not|never|untested|haven'?t|hasn'?t|wasn'?t|isn'?t|don'?t|didn'?t|couldn'?t|without)\b[^.\n]{0,40}"
    r"\b(?:real|actual|physical)\b[^.\n]{0,30}"
    r"\b(?:hardware|devices?|speakers?|players?|renderers?|receivers?|amps?|amplifiers?|soundbars?|TVs?)\b"
)
ALREADY_POSTED = "Bot-MArley already posted this head's review from Actions"
# The only paths a frontend or models approval may touch (rulings U8, U9)
FRONTEND_OPEN = ("src/", "tests/", "public/", "docs/")
FRONTEND_FILES = ("README.md",)
MODELS_OPEN = ("music_assistant_models/", "tests/")
MODELS_DEPENDENCY_FILES = ("pyproject.toml", "uv.lock")
# A footer is a trailing attribution line, not a mention somewhere in the text
FOOTER = re.compile(r"(generated (by|with)\s.*claude|^co-authored-by:)", re.IGNORECASE | re.MULTILINE)


def request_problems(review, head_sha, reply_to, mark_draft):
    """What is wrong with the request body the routine built."""
    problems = []
    if review.get("event") not in ("APPROVE", "COMMENT", "REPLY"):
        problems.append("event must be APPROVE, COMMENT or REPLY")
    if review.get("commit_id") != head_sha:
        problems.append("commit_id doesn't match head_sha")
    if not str(review.get("body", "")).startswith("> [!NOTE]"):
        problems.append("body must start with the attribution note")
    if set(review) - {"event", "commit_id", "body", "comments"}:
        problems.append("unexpected fields")
    if review.get("event") == "REPLY" and review.get("comments"):
        problems.append("a REPLY can't have inline comments")
    if review.get("event") != "REPLY" and reply_to:
        problems.append("reply_to is only for a REPLY")
    if mark_draft and (review.get("event") != "REPLY" or reply_to):
        problems.append("mark_draft is only for a REPLY in the PR conversation")
    texts = [review.get("body", "")] + [c.get("body", "") for c in review.get("comments", [])]
    if any(FOOTER.search("\n".join(t.rstrip().splitlines()[-3:])) for t in texts):
        problems.append("a footer slipped through")
    if review.get("event") == "APPROVE" and any("[CRITICAL]" in t for t in texts):
        problems.append("an approval can't carry a [CRITICAL] finding")
    return problems


def comment_problems(posted, live, by_act):
    """What is wrong with a COMMENT review: while Actions writes the reviews, only act posts on a head it has posted."""
    if live and posted and not by_act:
        return [ALREADY_POSTED]
    return []


def approval_problems(pr_json, files, legs, request, comment, permission, body, *, live, by_act, posted, claude):
    """Why an approval is refused, except a head that moved, which the caller checks against its own head. legs is {"grok": saved, "sage": saved}, each {} when missing; claude is the saved
    review of Claude's leg or None. While live, act, a head that has been posted and a head with a Claude result need all three legs."""
    repo, number = pr_json["base"]["repo"]["name"], pr_json["number"]
    problems = []
    requested_by = None
    if request:
        on_this_pr = (comment.get("issue_url") or comment.get("pull_request_url") or "").endswith(
            (f"/{repo}/issues/{number}", f"/{repo}/pulls/{number}"))
        if (request.get("by") == pr_json["user"]["login"] == (comment.get("user") or {}).get("login") and on_this_pr
                and pr.find_command(comment.get("body") or "") == "approve"
                and permission.get("permission") == "admin"):
            requested_by = request["by"]
            if f"@{requested_by}".lower() not in body.lower():
                problems.append(f"an approval on request must name @{requested_by}")
        else:
            print(f"::warning::the approve request on poller-state isn't the PR author's own approve comment as an admin of {repo}; ignoring it")
    needed = [("GPT", legs["grok"]), ("OHF-Sage", legs["sage"])]
    if live and (by_act or posted or claude is not None):
        needed.append(("Claude", claude or {}))
    for name, saved in needed:
        status = saved.get("status")
        if status != "ok":
            problems.append(f"{name}'s review of this head is {status or 'missing'}, not ok")
    if pr_json["state"] != "open" or pr_json.get("draft"):
        problems.append("PR must be open and not a draft")
    if pr_json["user"]["login"] in BUMP_AUTHORS:
        pass  # a dependency bump by a known bot; the routine checks the version change itself
    elif repo in ("frontend", "models"):
        problems += frontend_or_models_problems(pr_json, files, requested_by)
    elif repo != "server":
        problems.append("outside server, frontend and models, only dependency bumps by dependabot/renovate/musicassistant-bot are approved")
    else:
        if pr_json["base"]["ref"] != "dev":
            problems.append("base must be dev")
        if pr_json["author_association"] in ("FIRST_TIME_CONTRIBUTOR", "FIRST_TIMER", "NONE"):
            problems.append("first-time contributors are never auto-approved")
        scope = []  # the rules an admin's approve request lifts
        if pr_json["additions"] + pr_json["deletions"] >= 1000:
            scope.append("XL PRs are never auto-approved")
        names = set()
        for f in files:
            if f["filename"] == "requirements_all.txt":
                problems.append("requirements_all.txt changes: a dependency change needs a maintainer's approval")
                continue
            m = re.match(r"(?:music_assistant|tests)/providers/([^/]+)/", f["filename"])
            if not m:
                scope.append(f"{f['filename']} is outside providers")
                continue
            names.add(m.group(1))
            if f["filename"].endswith("manifest.json") and (f["status"] == "added" or re.search(r"^[+-].*\"requirements\"", f.get("patch", ""), re.M)):
                problems.append(f"{f['filename']} adds or changes requirements")
        if len(names) != 1:
            scope.append(f"must touch exactly one provider, touches {sorted(names)}")
        for name in names:
            if re.search(r"sonos|airplay|spotify|sendspin|squeezelite", name, re.I):
                scope.append(f"provider {name} is excluded from auto-approval")
        if not requested_by:
            problems += scope
        # The routine checks that hardware testing was confirmed; this only catches a body that says it wasn't
        if re.search(NOT_ON_HARDWARE, pr_json.get("body") or "", re.I):
            problems.append("the PR says it wasn't tested on real hardware")
    return problems


def frontend_or_models_problems(pr_json, files, requested_by):
    """approval_problems' rules for a person's frontend or models PR (rulings U1, U2): a request lifts none of them, and models is approved
    only on one."""
    repo, problems = pr_json["base"]["repo"]["name"], []
    if repo == "models" and not requested_by:
        problems.append("models PRs are approved only on their author's request")
    if pr_json["base"]["ref"] != "main":
        problems.append("base must be main")
    if pr_json["author_association"] in ("FIRST_TIME_CONTRIBUTOR", "FIRST_TIMER", "NONE"):
        problems.append("first-time contributors are never auto-approved")
    if pr_json["additions"] + pr_json["deletions"] >= 300:
        problems.append(f"L and XL {repo} PRs are never auto-approved")
    if repo == "frontend":
        folders, names, where = FRONTEND_OPEN, FRONTEND_FILES, "src, tests, public, docs and README.md"
    else:
        folders, names, where = MODELS_OPEN, (), "music_assistant_models and tests"
    for path in dict.fromkeys(p for f in files for p in (f["filename"], f.get("previous_filename")) if p):
        if repo == "models" and path in MODELS_DEPENDENCY_FILES:
            problems.append(f"{path} changes: a dependency change needs a maintainer's approval")
        elif not (path.startswith(folders) or path in names):
            problems.append(f"{path} is outside {where}")
    # The routine checks that hardware testing was confirmed; this only catches a body that says it wasn't
    if re.search(NOT_ON_HARDWARE, pr_json.get("body") or "", re.I):
        problems.append("the PR says it wasn't tested on real hardware")
    return problems


def draft_problems(pr_json, comments, drafted_by, team, head_sha):
    """Why a move to draft is refused. team is the lower-cased logins of the Maintainers list."""
    author, problems = pr_json["user"]["login"], []
    if len(team) < 5:
        problems.append("couldn't read the Maintainers list from CLAUDE.md")
    if pr_json["state"] != "open" or pr_json.get("draft"):
        problems.append("PR must be open and not a draft")
    if pr_json["head"]["sha"] != head_sha:
        problems.append("PR head moved")
    if author.lower() in team or author.endswith("[bot]"):
        problems.append("Maintainers' and bots' PRs are never moved to draft")
    if BOT_ID in drafted_by:
        problems.append("Bot-MArley moved this PR to draft before")
    texts = [pr_json.get("body") or ""] + [c["body"] or "" for c in comments if c["user"]["login"] == author]
    if not any(re.search(NOT_ON_HARDWARE, t, re.I) for t in texts):
        problems.append("the PR doesn't say it wasn't tested on real hardware")
    return problems


def post(review, repo, number, head_sha, reply_to, mark_draft, allow_repeat, token):
    """Post the review or reply. Returns {"posted": url or None, "skipped": reason or None}.

    Raises RuntimeError when the head moved or GitHub refuses."""
    base = f"repos/{pr.ORG}/{repo}"
    if review["event"] == "REPLY":
        path = f"{base}/pulls/{number}/comments/{reply_to}/replies" if reply_to else f"{base}/issues/{number}/comments"
        url = pr.api("POST", path, token, {"body": review["body"]})["html_url"]
        if mark_draft:
            # Converting to draft is GraphQL-only; the reply above says why it's happening
            pull = pr.api("GET", f"{base}/pulls/{number}", token)
            done = pr.api("POST", "graphql", token, {
                "query": "mutation($id: ID!) { convertPullRequestToDraft(input: {pullRequestId: $id}) { pullRequest { isDraft } } }",
                "variables": {"id": pull["node_id"]}}) or {}
            drafted = (((done.get("data") or {}).get("convertPullRequestToDraft") or {}).get("pullRequest") or {}).get("isDraft")
            if done.get("errors") or drafted is not True:
                raise RuntimeError(f"the reply was posted ({url}) but the PR couldn't be moved to draft")
            print("draft: true")
        return {"posted": url, "skipped": None}
    pull = pr.api("GET", f"{base}/pulls/{number}", token)
    if pull is None or pull["head"]["sha"] != head_sha:
        raise RuntimeError(f"PR head moved from {head_sha} to {(pull or {}).get('head', {}).get('sha')}; not posting a stale review")
    state = {"APPROVE": "APPROVED", "COMMENT": "COMMENTED"}[review["event"]]
    already = [r for r in pr.paged(f"{base}/pulls/{number}/reviews", token)
               if (r.get("user") or {}).get("id") == BOT_ID and r.get("commit_id") == head_sha and r.get("state") == state
               and (r.get("body") or "").strip()]  # an inline reply's wrapper has no body
    if already and not allow_repeat:
        return {"posted": None, "skipped": "already posted"}
    return {"posted": pr.api("POST", f"{base}/pulls/{number}/reviews", token, review)["html_url"], "skipped": None}


def saved(path, token):
    """A JSON file of this repo's branches, or None when it is missing or can't be read."""
    try:
        text = pr.api("GET", path, token, accept="application/vnd.github.raw", raw=True)
        return json.loads(text) if text is not None else None
    except (RuntimeError, ValueError):
        return None


def team_of(claude_md):
    """The Maintainers list is the last line of CLAUDE.md's "## Maintainers" section, comma-separated."""
    section = claude_md.split("## Maintainers", 1)[-1].split("\n## ", 1)[0]
    return {n.strip().lower() for n in section.strip().splitlines()[-1].split(",")}


def approval_inputs(repo, number, head_sha, bot, state, triage, live):
    """Everything approval_problems reads, from GitHub."""
    base = f"repos/{pr.ORG}/{repo}"
    pull = pr.api("GET", f"{base}/pulls/{number}", bot)
    if pull is None:
        raise RuntimeError("the PR can't be found")
    files = list(pr.paged(f"{base}/pulls/{number}/files", bot))
    stem = f"results/{repo}-{number}-{head_sha}"
    ref = "?ref=gpt-results"
    leg = lambda suffix: saved(f"repos/{triage}/contents/{stem}{suffix}.json{ref}", state) or {}  # noqa: E731
    legs = {"grok": leg(""), "sage": leg("-sage")}
    # A repo admin's `@Bot-MArley approve` on their own PR for this head, recorded by the reply poller, with the
    # comment it came from and the requester's permission on the PR's repo, to check it against GitHub
    poller = saved(f"repos/{triage}/contents/poller.json?ref=poller-state", state) or {}
    request = (poller.get("approve_requests") or {}).get(f"{repo}#{number}") or {}
    if request.get("head_sha") != head_sha:
        request = {}
    comment, permission = {}, {}
    by, rid = request.get("by") or "", str(request.get("id") or "")
    if re.fullmatch(r"[A-Za-z0-9-]+", by) and re.fullmatch(r"[0-9]+", rid):
        where = "pulls" if request.get("kind") == "review" else "issues"
        try:
            comment = pr.api("GET", f"{base}/{where}/comments/{rid}", bot) or {}
            permission = pr.api("GET", f"{base}/collaborators/{by}/permission", bot) or {}
        except RuntimeError:
            pass
    posted, claude = False, None  # only read while live
    if live:
        posted = pr.api("GET", f"repos/{triage}/contents/{stem}-posted.json{ref}", state) is not None
        claude = saved(f"repos/{triage}/contents/{stem}-claude.json{ref}", state)
    return pull, files, legs, request, comment, permission, posted, claude


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    env = os.environ
    repo, number, head_sha = env["REPO"], int(env["PR"]), env["HEAD_SHA"]
    reply_to, mark_draft = env.get("REPLY_TO", ""), env.get("MARK_DRAFT") == "true"
    live, by_act = env.get("REVIEWS_BY") == "github", False  # a dispatch is always from the routine
    triage, bot, state = env.get("GITHUB_REPOSITORY", ""), env.get("GH_TOKEN", ""), env.get("STATE_TOKEN", "")
    review = json.loads(Path("review.json").read_text())
    try:
        if mode == "request":
            problems = request_problems(review, head_sha, reply_to, mark_draft)
            what = "request"
        elif mode == "approval":
            what = "approval"
            if review["event"] == "COMMENT":
                if not live:
                    return 0
                stem = f"results/{repo}-{number}-{head_sha}"
                posted = pr.api("GET", f"repos/{triage}/contents/{stem}-posted.json?ref=gpt-results", state) is not None
                problems = comment_problems(posted, live, by_act)
                what = "comment"
            elif review["event"] != "APPROVE":
                return 0
            else:
                pull, files, legs, request, comment, permission, posted, claude = approval_inputs(repo, number, head_sha, bot, state, triage, live)
                problems = approval_problems(pull, files, legs, request, comment, permission, review["body"],
                                             live=live, by_act=by_act, posted=posted, claude=claude)
                if pull["head"]["sha"] != head_sha:
                    problems.append("PR head moved")
        elif mode == "draft":
            what = "draft"
            base = f"repos/{pr.ORG}/{repo}"
            pull = pr.api("GET", f"{base}/pulls/{number}", bot)
            comments = list(pr.paged(f"{base}/issues/{number}/comments", bot))
            drafted_by = [e["actor"]["id"] for e in pr.paged(f"{base}/issues/{number}/timeline", bot)
                          if e.get("event") == "convert_to_draft" and e.get("actor")]
            claude_md = pr.api("GET", f"repos/{triage}/contents/CLAUDE.md", state, accept="application/vnd.github.raw", raw=True)
            problems = draft_problems(pull, comments, drafted_by, team_of(claude_md or ""), head_sha)
        elif mode == "post":
            result = post(review, repo, number, head_sha, reply_to, mark_draft, env.get("ALLOW_REPEAT") == "true", bot)
            if result["skipped"]:
                print("Bot-MArley already posted this kind of review on this head; nothing to do")
            else:
                print(result["posted"])
            return 0
        else:
            print("usage: post_checked.py request|approval|draft|post", file=sys.stderr)
            return 2
    except RuntimeError as err:
        print(f"::error::{err}")
        return 1
    if problems:
        print(f"::error::{what} refused: " + "; ".join(problems) if what != "request" else "::error::" + "; ".join(problems))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
