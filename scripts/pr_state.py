#!/usr/bin/env python3
"""Build one PR's state.json entry from its saved review results. Pure functions: no API calls, nothing is written."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import requests_state as rules  # noqa: E402

BOT = "Bot-MArley"
SIZES = ((50, "S"), (300, "M"), (1000, "L"))  # below the limit; XL from 1000 up (TRIAGE.md step 7)
FIRST_TIME_CONTRIBUTOR = ("FIRST_TIME_CONTRIBUTOR", "FIRST_TIMER")


def current(log, head):
    """The latest entry of the responses log for the head whose judge was ok, whatever its action."""
    return next((e for e in reversed(log) if e.get("head_sha") == head and e.get("judge") == "ok"), None)


def size_of(pull):
    lines = pull.get("additions", 0) + pull.get("deletions", 0)
    return next((name for limit, name in SIZES if lines < limit), "XL")


def login_of(review):
    return (review.get("user") or {}).get("login")


def auto_approved_at(reviews):
    """When the bot last approved the PR, on any head; None if it never did."""
    times = [r["submitted_at"] for r in reviews if login_of(r) == BOT and r.get("state") == "APPROVED" and r.get("submitted_at")]
    return max(times, default=None)


def review_failed(log, head, gate, key):
    """The gate gave up on the head's push, or the head's latest attempt ended incomplete with no ok judge anywhere."""
    if any(rules.pr_of(e["request"]) == key and e["request"]["head_sha"] == head and e["outcome"] == "gave-up" for e in gate["ended"]):
        return True
    mine = [e for e in log if e.get("head_sha") == head]
    return bool(mine) and mine[-1].get("outcome") == "incomplete" and mine[-1].get("judge") != "ok" and current(log, head) is None


def spec_of(judge):
    return ((judge or {}).get("answer") or {}).get("spec") or []


def badges_of(key, head, entry, log, reviews, judge, poller, gate, team, association, failed=None):
    """The scripted badges, in a fixed order. dashboard.badges() adds its own (size, SLA, draft, behind, conflict, and so on)."""
    legs = (entry or {}).get("legs", {})
    spec = [row for row in spec_of(judge) if row.get("status") != "not-applicable"]
    found = [
        ("review failed on Actions", review_failed(log, head, gate, key) if failed is None else failed),
        ("no GPT review", entry is not None and legs.get("grok") != "ok"),
        ("no Sage review", entry is not None and legs.get("sage") != "ok"),
        ("open maintainer point", any(p.get("team") for p in (entry or {}).get("open_points", []))),
        ("maintainer approved", any(r.get("state") == "APPROVED" and r.get("commit_id") == head and login_of(r) in team for r in reviews)),
        ("muted", key in poller.get("muted", [])),
        ("approve requested", poller.get("approve_requests", {}).get(key, {}).get("head_sha") == head),
        ("merge requested", poller.get("merge_requests", {}).get(key, {}).get("head_sha") == head),
        (f"spec {sum(row['status'] == 'met' for row in spec)}/{len(spec)}", bool(spec_of(judge))),
        ("first-time contributor", association in FIRST_TIME_CONTRIBUTOR),
    ]
    return [name for name, on in found if on]


def entry_of(key, pull, reviews, log, judge, posted, poller, gate, team, now):
    """The state entry of the PR: what the routine's `state.json` holds for it, minus status and attention_since."""
    repo, number = key.split("#")
    head = pull["head"]["sha"]
    entry = current(log, head)
    verdict = entry.get("verdict") if entry else None
    legs = entry.get("legs", {}) if entry else {}
    blocked = entry.get("blocked", []) if entry else []
    return {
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
        "merge_conflict": pull.get("mergeable_state") == "dirty",
        "behind": pull.get("mergeable_state") == "behind",
        "approval_blocked": "; ".join(blocked) if verdict == "ready-to-merge" and blocked else None,
        "schema": entry.get("schema") if entry else None,
        "auto_approved_at": auto_approved_at(reviews),
        "badges": badges_of(key, head, entry, log, reviews, judge, poller, gate, team, pull.get("author_association")),
        "open_points": entry.get("open_points", []) if entry else [],
        "hardware": entry.get("hardware") if entry else None,
        "spec": spec_of(judge),
        "posted": posted.get("url") if posted and posted.get("head_sha") == head else None,
        "request_id": entry.get("request_id") if entry else None,
    }
