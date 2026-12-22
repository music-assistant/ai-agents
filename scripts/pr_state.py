#!/usr/bin/env python3
"""Build one PR's state.json entry from its saved review results. Pure functions: no API calls, nothing is written."""

import os
import sys
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import requests_state as rules  # noqa: E402

BOT = "Bot-MArley"
SIZES = ((50, "S"), (300, "M"), (1000, "L"))  # below the limit; XL from 1000 up (TRIAGE.md step 7)
FIRST_TIME_CONTRIBUTOR = ("FIRST_TIME_CONTRIBUTOR", "FIRST_TIMER")
NEWCOMER_BADGES = {"decide": "newcomer: is this needed?", "missing": "newcomer: no issue or request linked"}  # contribution.py's held PRs
PLACEMENT_BADGE = "placement: community catalog?"  # a new provider whose review waits for a maintainer to decide where it belongs


def current(log, head):
    """The latest entry of the responses log for the head whose judge was ok, whatever its action."""
    return next((e for e in reversed(log) if e.get("head_sha") == head and e.get("judge") == "ok" and not e.get("covered_by")), None)


def newcomer(gate, key):
    """The PR's record of the contribution check, or {}."""
    return (gate.get("contribution") or {}).get("prs", {}).get(key) or {}


def size_of(pull):
    lines = pull.get("additions", 0) + pull.get("deletions", 0)
    return next((name for limit, name in SIZES if lines < limit), "XL")


def base_fields(pull):
    """The entry's fields that change when the base branch moves, which leaves the PR's updated_at as it was."""
    return {"merge_conflict": pull.get("mergeable_state") == "dirty", "behind": pull.get("mergeable_state") == "behind"}


def login_of(item):
    """The login of a review or comment, lowercased: logins match without regard to case."""
    return ((item.get("user") or {}).get("login") or "").lower()


def auto_approved_at(reviews):
    """When the bot last approved the PR, on any head; None if it never did."""
    times = [r["submitted_at"] for r in reviews if login_of(r) == BOT.lower() and r.get("state") == "APPROVED" and r.get("submitted_at")]
    return max(times, default=None)


def review_failed(log, head, gate, key):
    """The gate gave up on the head's push, or the head's latest attempt ended incomplete with no ok judge anywhere."""
    if any(rules.pr_of(e["request"]) == key and e["request"]["head_sha"] == head and e["outcome"] == "gave-up" for e in gate["ended"]):
        return True
    mine = [e for e in log if e.get("head_sha") == head]
    return bool(mine) and mine[-1].get("outcome") == "incomplete" and mine[-1].get("judge") != "ok" and current(log, head) is None


def spec_of(judge):
    return ((judge or {}).get("answer") or {}).get("spec") or []


def team_approvals(reviews, head, team):
    """The approvals of the head that still stand: each maintainer's latest review on it that isn't a comment, if it is APPROVED."""
    latest, team = {}, {name.lower() for name in team}
    for r in sorted(reviews, key=lambda r: r.get("submitted_at") or ""):
        if r.get("commit_id") == head and login_of(r) in team and r.get("state") != "COMMENTED":
            latest[login_of(r)] = r
    return [r for r in latest.values() if r.get("state") == "APPROVED"]


def when(iso):
    return datetime.fromisoformat(iso.replace("Z", "+00:00"))


def status_of(entry, pull, reviews, comments, reporter_reply, team, bot, previous, commits=(), now=None):
    """(status, attention_since) by the routine's rules (TRIAGE.md step 8). `previous` is last run's built entry, or {}.
    `comments` are the PR's issue comments, `commits` GitHub's PR commits, of which only the author's own count; a commit dated after
    `now` is ignored, as its date is the author's to set. A draft needs attention only for a reporter's reply."""
    kept = previous.get("attention_since") if previous.get("status") == "needs maintainer attention" else None
    if pull.get("draft"):
        if reporter_reply is None:
            return "draft", None
        return "needs maintainer attention", kept or reporter_reply["created_at"]
    author, bot, team = pull["user"]["login"].lower(), bot.lower(), {name.lower() for name in team}
    events = [r["submitted_at"] for r in team_approvals(reviews, entry["head_sha"], team) if r.get("submitted_at")]
    if (entry["verdict"] == "ready to merge" or PLACEMENT_BADGE in entry.get("badges", [])) and entry.get("reviewed_at"):
        events.append(entry["reviewed_at"])
    if entry.get("undecided_since"):  # a maintainer says whether a newcomer's change is needed
        events.append(entry["undecided_since"])
    if reporter_reply is not None:
        events.append(reporter_reply["created_at"])
    ours = [t for t, who in ((r.get("submitted_at"), login_of(r)) for r in reviews) if t and (who in (*team, bot) and who != author)]
    ours += [c["created_at"] for c in comments if login_of(c) in (*team, bot) and login_of(c) != author]
    theirs = [r["submitted_at"] for r in reviews if login_of(r) == author and r.get("submitted_at")]
    theirs += [c["created_at"] for c in comments if login_of(c) == author]
    # A push doesn't add the link a newcomer's PR waits for; their comment may be a question
    own = [] if NEWCOMER_BADGES["missing"] in entry.get("badges", []) else [
        c for c in commits if ((c.get("author") or {}).get("login") or "").lower() == author]
    theirs += [d for d in (c["commit"]["committer"]["date"] for c in own) if now is None or when(d) <= now]
    if ours and theirs and when(max(theirs, key=when)) > when(max(ours, key=when)):
        events.append(max(theirs, key=when))
    if not events:
        return "waiting for author", None
    return "needs maintainer attention", kept or min(events, key=when)


def badges_of(key, head, entry, log, reviews, judge, poller, gate, team, association):
    """The scripted badges, in a fixed order. dashboard.badges() adds its own (size, SLA, draft, behind, conflict, and so on)."""
    legs = (entry or {}).get("legs", {})
    spec = [row for row in spec_of(judge) if row.get("status") != "not-applicable"]
    found = [
        ("review failed on Actions", review_failed(log, head, gate, key)),
        ("no GPT review", entry is not None and legs.get("grok") != "ok"),
        ("no Sage review", entry is not None and legs.get("sage") != "ok"),
        ("open maintainer point", any(p.get("team") for p in (entry or {}).get("open_points", []))),
        (PLACEMENT_BADGE, bool(((entry or {}).get("placement") or {}).get("held"))),
        *((badge, newcomer(gate, key).get("status") == status) for status, badge in NEWCOMER_BADGES.items()),
        ("maintainer approved", bool(team_approvals(reviews, head, team))),
        ("muted", key in poller.get("muted", [])),
        ("approve requested", poller.get("approve_requests", {}).get(key, {}).get("head_sha") == head),
        ("merge requested", poller.get("merge_requests", {}).get(key, {}).get("head_sha") == head),
        (f"spec {sum(row.get('status') == 'met' for row in spec)}/{len(spec)}", bool(spec_of(judge))),
        ("first-time contributor", association in FIRST_TIME_CONTRIBUTOR),
    ]
    return [name for name, on in found if on]


def entry_of(key, pull, reviews, log, judge, posted, poller, gate, team, now, comments=(), reporter_reply=None, previous=None, commits=()):
    """The state entry of the PR: what the routine's `state.json` holds for it, with its status and attention_since."""
    repo, number = key.split("#")
    head = pull["head"]["sha"]
    entry = current(log, head)
    verdict = entry.get("verdict") if entry else None
    legs = entry.get("legs", {}) if entry else {}
    blocked = entry.get("blocked", []) if entry else []
    built = {
        "repo": repo,
        "number": int(number),
        "title": pull["title"],
        "author": pull["user"]["login"],
        "draft": bool(pull.get("draft")),
        "head_sha": head,
        "base": pull["base"]["ref"],
        "size": size_of(pull),
        "reviewed_head_sha": entry["head_sha"] if entry else None,
        "verdict": verdict.replace("-", " ") if verdict else None,
        "review_incomplete": bool(entry) and (not entry.get("read_all") or legs.get("claude") != "ok"),
        "no_gpt_review": bool(entry) and legs.get("grok") != "ok",
        "no_sage_review": bool(entry) and legs.get("sage") != "ok",
        **base_fields(pull),
        "approval_blocked": "; ".join(blocked) if verdict == "ready-to-merge" and blocked else None,
        "schema": entry.get("schema") if entry else None,
        "auto_approved_at": auto_approved_at(reviews),
        "badges": badges_of(key, head, entry, log, reviews, judge, poller, gate, team, pull.get("author_association")),
        "open_points": entry.get("open_points", []) if entry else [],
        "hardware": entry.get("hardware") if entry else None,
        "spec": spec_of(judge),
        "posted": posted.get("url") if posted and posted.get("head_sha") == head else None,
        "request_id": entry.get("request_id") if entry else None,
        "reviewed_at": entry.get("time") if entry else None,
    }
    if newcomer(gate, key).get("status") == "decide":
        built["undecided_since"] = newcomer(gate, key)["at"]
    built["status"], built["attention_since"] = status_of(built, pull, reviews, comments, reporter_reply, team, BOT, previous or {}, commits, now)
    return built
