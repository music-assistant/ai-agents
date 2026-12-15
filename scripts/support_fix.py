#!/usr/bin/env python3
"""Follow the server PR that a support issue's status links to, every hour from support-daily.yml. No model runs here.

A fix waits on a maintainer while it is in review, merged without a release, or closed. Once a published release has its merge commit,
the reporter is asked once to test that build, the issue gets Fix to be Confirmed (which support's sweep never reminds or closes) and
the status waits on them. Their answer is the writer's: support_act turns FTBC_CONFIRMED and FTBC_STILL_BROKEN into the fix's stage.
A closed PR is followed by a merged one that names the issue, when there is one. Muted, held and taken-over issues are left alone,
and nothing closes an issue or a PR.

Environment:
  BOT_TOKEN          Bot-MArley's token: reads support and server, posts the test request, edits the status and labels
  STATE_TOKEN        reads support.json and the entries on this repo
  GITHUB_REPOSITORY  this repo (music-assistant/pr-triage)
  SUPPORT_ISSUES, SUPPORT_PUBLISH   both on, or nothing happens
"""
import os
import re
import sys
from pathlib import Path
from urllib.parse import quote

# With -I a script doesn't find the modules beside it
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True
import poll_replies as pr  # noqa: E402
import responses  # noqa: E402
import support_act as act  # noqa: E402
import support_router  # noqa: E402
import support_status  # noqa: E402
from respond_act import now, write  # noqa: E402
from respond_gather import api  # noqa: E402

SERVER = f"{pr.ORG}/server"
REPO = support_router.REPO
SUMMARIES = {"review": "A possible fix is in review.", "merged": "The fix is merged, but not in a release yet.",
             "testing": "The fix is in a release. Waiting for the reporter to test it.",
             "closed": "The proposed fix was closed without merging. A maintainer will look at this."}
MAX_RELEASES = 10  # the releases after a merge that are compared with it in one pass
CAUSE = re.compile(r"^\*\*Cause:\*\* (.+)$", re.M)


def main():
    if not (os.environ.get("SUPPORT_ISSUES") == os.environ.get("SUPPORT_PUBLISH") == "on"):
        print("SUPPORT_ISSUES or SUPPORT_PUBLISH isn't on: following nothing")
        return 0
    triage, tokens = os.environ["GITHUB_REPOSITORY"], {"bot": os.environ["BOT_TOKEN"], "state": os.environ["STATE_TOKEN"]}
    muted = {int(n) for n, record in support_router.Store(triage, tokens["state"]).state["issues"].items() if record.get("muted")}
    tree = api("GET", f"repos/{triage}/git/trees/{responses.BRANCH}:responses", tokens["state"]) or {}
    filed = {int(found[1]) for item in tree.get("tree", []) if (found := re.fullmatch(r"support-(\d+)\.json", item["path"]))}
    failed = False
    for issue in pr.paged(f"repos/{pr.ORG}/{REPO}/issues?state=open", tokens["bot"]):
        if "pull_request" in issue or issue["number"] not in filed:
            continue
        try:
            line = follow(issue, muted, triage, tokens)
        except Exception as err:  # its words may name what an issue holds: only its kind and code
            line, failed = f"failed: {type(err).__name__} {getattr(err.__cause__, 'code', '')}".rstrip(), True
        if line:
            print(f"support#{issue['number']}: {line}")
    return int(failed)


def follow(issue, muted, triage, tokens):
    """Move one issue's fix on, as far as GitHub shows it went. Returns what happened, or None for an issue that follows no fix."""
    number, labels = issue["number"], {label["name"] for label in issue.get("labels") or []}
    comments = act.issue_comments(number, tokens["bot"])
    found = support_status.find(comments)
    old = support_status.parse(found["body"]) if found else {}
    fix = support_status.fix_of(old) or published(responses.read(pr.api, triage, REPO, number, tokens["state"]))
    if fix is None:
        return None
    if number in muted or labels & support_router.SKIP_LABELS or old.get("took_over") is True:
        return "muted, held or taken over: left alone"
    new = advance(fix, number, tokens["bot"])
    if new == support_status.fix_of(old):
        return f"{new['stage']}, unchanged"
    if act.is_muted(number, triage, tokens["state"]):
        return "muted: left alone"
    if new["stage"] == "testing":
        rid = f"support-{number}-fix-{new['number']}"
        # Once per fix: a pass after a lost status edit finds the request already there
        if not act.posted(comments, rid, "test"):
            act.made(lambda: write(REPO, number, None, act.body(test_request(new), rid, "test"), tokens["bot"]),
                     lambda: act.posted(act.issue_comments(number, tokens["bot"]), rid, "test"))
    save_status(number, new, tokens["bot"], old, found)
    return new["stage"]


def published(entries):
    """The fix an entry says was published or found, which the status doesn't show yet when its edit was lost; or None."""
    for entry in reversed(entries):
        done = entry.get("publish")
        if isinstance(done, dict) and done.get("state") in ("published", "existing") and support_status.is_number(done.get("pr")):
            return {"number": done["pr"], "ours": done["state"] == "published", "stage": "review", "build": None, "superseded": None}
    return None


def advance(fix, number, token):
    """The fix as its PR stands now. A release to test, or the reporter's word on it, isn't undone here."""
    if fix["stage"] in ("testing", "confirmed", "still-broken"):
        return fix
    pull = api("GET", f"repos/{SERVER}/pulls/{fix['number']}", token)
    if pull is None:
        raise RuntimeError("the fix's PR can't be found")
    if pull.get("merged_at"):
        build = build_of(pull["merge_commit_sha"], pull["merged_at"], token)
        return {**fix, "stage": "testing" if build else "merged", "build": build}
    # A PR that merged after this one was opened, and names the issue, replaces it: one merged before only mentioned it
    opened = pr.parse_time(pull["created_at"])
    if other := [item for item in others(number, token, besides=fix["number"])
                 if pr.parse_time(item["pull_request"]["merged_at"]) > opened]:
        return advance(found(other[0], fix["number"]), number, token)
    return {**fix, "stage": "review" if pull["state"] == "open" else "closed"}


def others(number, token, team=(), besides=None):
    """The server PRs by someone other than Bot-MArley that name support issue `number` in their body, merged first: the merged ones,
    and the open ones of the maintainers in team. Search finds candidates; a PR counts only when its body has the exact link or
    reference, so a stranger's PR is never followed before a maintainer merged it."""
    named = re.compile(rf"music-assistant/support(?:/issues/|#){number}(?![0-9])")
    query = f'repo:{SERVER} is:pr "music-assistant/support/issues/{number}" OR "music-assistant/support#{number}"'
    found = api("GET", f"search/issues?q={quote(query, safe='')}", token) or {}
    items = [item for item in found.get("items") or [] if item["number"] != besides and (item.get("user") or {}).get("id") != pr.BOT_ID
             and named.search(item.get("body") or "") and ((item.get("pull_request") or {}).get("merged_at") or item.get("state") == "open"
             and ((item.get("user") or {}).get("login") or "").lower() in team)]
    return sorted(items, key=lambda item: (not (item.get("pull_request") or {}).get("merged_at"), item["number"]))


def found(item, superseded=None):
    """The fix to follow for a server PR from a search, as advance moves it on from there."""
    merged = bool((item.get("pull_request") or {}).get("merged_at"))
    return {"number": item["number"], "ours": False, "stage": "merged" if merged else "review", "build": None, "superseded": superseded}


def build_of(merge_sha, merged_at, token):
    """The first published release, beta and nightly included, whose tag has the merge commit; None when none has it yet."""
    if not re.fullmatch(r"[0-9a-f]{40}", merge_sha or ""):
        return None
    since = pr.parse_time(merged_at)
    releases = sorted((r for r in api("GET", f"repos/{SERVER}/releases?per_page=30", token) or []
                       if not r.get("draft") and r.get("published_at") and pr.parse_time(r["published_at"]) >= since
                       and support_status.BUILD.fullmatch(r.get("tag_name") or "")), key=lambda r: pr.parse_time(r["published_at"]))
    for release in releases[:MAX_RELEASES]:
        compared = api("GET", f"repos/{SERVER}/compare/{merge_sha}...{release['tag_name']}", token) or {}
        if compared.get("status") in ("ahead", "identical"):
            return release["tag_name"]
    return None


def test_request(fix):
    build = fix["build"]
    channel = "nightly" if ".dev" in build else "beta" if re.search(r"(b|rc)[0-9]+$", build) else "stable"
    opt_in = "" if channel == "stable" else ", which you opt in to"
    return (f"The fix from music-assistant/server#{fix['number']} is in {build}, a {channel} release{opt_in}. To test it: update to "
            f"{build} or later, play a track with another one queued after it, set the sleep timer to stop at the end of the current "
            "track, and check that playback stops when that track ends. Please reply here whether it works.")


def save_status(number, fix, token, old, found):
    """Put the fix in the status, and its labels on the issue: a test to do waits on the reporter, anything else on a maintainer.
    The rest of the hidden state, and the cause shown, are kept."""
    waiting = "team" if support_status.waits_on_team(fix) else "reporter"
    cause = CAUSE.search(found["body"]) if found else None
    visible = {"summary": SUMMARIES.get(fix["stage"], act.HELD_STATUS["summary"]), "waiting_on": waiting, "cause": cause and cause[1]}
    state = {"v": 1, **old, "waiting_on": waiting, "fix_pr": fix, "updated": now()}
    act.write_status(number, found, support_status.section(state, visible), token)
    if waiting == "team":
        act.relabel(number, [act.NEEDS_TEAM], [act.WAITING_USER], token)
    else:
        act.relabel(number, [support_status.TESTING, act.WAITING_USER], [act.NEEDS_TEAM], token)


if __name__ == "__main__":
    sys.exit(main())
