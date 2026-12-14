"""Refresh requests: the judgements again that the gate starts on Actions for a PR whose only change is talk, labels or a backlog edit.

Only rules, no GitHub: everything here works on the gate's state, which holds `refreshes` {id: request} and `refreshes_ended`
{id: {repo, pr, head_sha, outcome, at, queued_at, started_at, since}}, next to the pushes'. A refresh is never retried and posts nothing.
"""
import re
from datetime import datetime, timedelta

import poll_replies
import push_requests as pushes
import requests_state as rules
import responses

REFRESH_REASONS = ("new comment", "new review", "description edited", "title, labels or draft state changed", "board item requested",
                   "board link requested")
BACKLOG = re.compile(r"^backlog#\d+ changed$")
MAX_REFRESHES_PER_HOUR = 10
KEPT_FOR = timedelta(hours=24)  # a pending refresh waits this long to start, an ended one is remembered this long
UNANSWERED = ("lost", "incomplete")  # a refresh that ended so judged nothing again, and answers no news
MAX_UNANSWERED = 3  # refreshes of one head that ended so, after which its news counts as answered


def wanted(reasons):
    """Whether a PR's reasons are all ones a refresh answers, apart from a push review's hand-off to the routine: the talk that came
    with it is news the review may not have seen."""
    talk = [r for r in reasons if r != "reviewed on Actions"]
    return bool(talk) and all(r in REFRESH_REASONS or BACKLOG.match(r) for r in talk)


def want(gate, work, heads, drafts, now, since_of, judge_saved, asked=frozenset()):
    """Queue a refresh for each PR in work whose reasons are only talk, labels or a backlog edit; returns the IDs. A PR with a push
    in flight gets none, and its pending refresh goes. At most one refresh of a PR is pending or started, and none is queued again for
    news that an earlier refresh of the same head was queued for: since_of(key) is the time from which the gate counted the PR's news,
    so a refresh queued after it, in any state, already answers that news (a refresh is never retried), unless it ended UNANSWERED
    and fewer than MAX_UNANSWERED of that head did. Only a head with an ok judge on Actions gets one: an ended push of it with an ok
    judge says so, or else judge_saved(key, head), whether gpt-results holds one, which is asked last. A PR in asked, a refresh someone
    started the gate for, needs no news, and no earlier refresh answers it; the rest holds, and when one doesn't, the log says why."""
    refreshes = gate.setdefault("refreshes", {})
    gate.setdefault("refreshes_ended", {})
    pushing = {rules.pr_of(r) for r in gate.get("pushes", {}).values()}
    for rid, request in list(refreshes.items()):
        if request["status"] == "pending" and rules.pr_of(request) in pushing:
            del refreshes[rid]
            poll_replies.log(f"dropping {rid} ({rules.pr_of(request)}): a push of its PR is in flight")
    queued = []
    for key in sorted(set(work) | set(asked)):
        if key not in asked and (not wanted(work[key]) or key in heads and answered(gate, key, heads[key], since_of(key))):
            continue
        why = ("it isn't an open PR" if key not in heads else "it's a draft" if key in drafts else "a push of it is in flight" if key in pushing
               else "a refresh of it is already queued" if any(rules.pr_of(r) == key for r in refreshes.values()) else None)
        if why is None:
            ended = pushes.ended_for(gate, key, heads[key])
            if not (ended and ended["judge"] == "ok" or judge_saved(key, heads[key])):
                why = "Actions hasn't judged its head"
        if why:
            if key in asked:
                poll_replies.log(f"not refreshing {key}: {why}")
            continue
        repo, number = key.split("#")
        rid = rules.refresh_id(repo, int(number), heads[key], now)
        if rid in refreshes or rid in gate["refreshes_ended"]:
            continue
        refreshes[rid] = {"repo": repo, "pr": int(number), "action": "refresh", "head_sha": heads[key], "request_id": rid,
                          "requested_by": "", "comments": [], "status": "pending", "attempt": 1, "last": True,
                          "queued_at": now.isoformat(), "started_at": None, "moved": 0, "tries": 0, "since": since_of(key).isoformat()}
        queued.append(rid)
    return queued


def answered(gate, key, head, since):
    """Whether a refresh of the head queued after since, the PR's news cutoff, answers that news: any that didn't end UNANSWERED, or
    any at all once MAX_UNANSWERED of the head did."""
    given_up = unanswered(gate, key, head) >= MAX_UNANSWERED
    return any(rules.pr_of(r) == key and r["head_sha"] == head and datetime.fromisoformat(r["queued_at"]) > since
               and (given_up or r.get("outcome") not in UNANSWERED) for r in (*gate["refreshes"].values(), *gate["refreshes_ended"].values()))


def unanswered(gate, key, head):
    """How many refreshes of the PR's head ended UNANSWERED."""
    return sum(rules.pr_of(r) == key and r["head_sha"] == head and r["outcome"] in UNANSWERED for r in gate.get("refreshes_ended", {}).values())


def give_back(gate, rid):
    """The cutoff an ended refresh was queued with, for its news to count again: only when it ended UNANSWERED and fewer than
    MAX_UNANSWERED refreshes of its head did; else None."""
    ended = gate["refreshes_ended"][rid]
    if ended["outcome"] not in UNANSWERED or unanswered(gate, rules.pr_of(ended), ended["head_sha"]) >= MAX_UNANSWERED:
        return None
    return ended.get("since")


def running(gate):
    return sum(r["status"] == "started" for r in gate.get("refreshes", {}).values())


def start_order(gate, now):
    """The pending refreshes that may start now, oldest first: within the running cap that they share with the pushes, and the hourly
    limit counted from the refreshes' own start times."""
    refreshes = gate.get("refreshes", {})
    since = (now - timedelta(hours=1)).isoformat()
    starts = [r.get("started_at") for r in (*refreshes.values(), *gate.get("refreshes_ended", {}).values())]
    recent = sum(bool(s) and s > since for s in starts)
    pushing = sum(r["status"] == "started" for r in gate.get("pushes", {}).values())
    room = min(pushes.MAX_RUNNING - pushing - running(gate), MAX_REFRESHES_PER_HOUR - recent)
    pending = sorted((r["queued_at"], rid) for rid, r in refreshes.items() if r["status"] == "pending")
    return [rid for _, rid in pending[:max(room, 0)]]


def end(gate, rid, outcome, now):
    """Move a refresh into `refreshes_ended`."""
    request = gate["refreshes"].pop(rid)
    gate.setdefault("refreshes_ended", {})[rid] = {"repo": request["repo"], "pr": request["pr"], "head_sha": request["head_sha"],
                                                   "outcome": outcome, "at": now.isoformat(), "queued_at": request["queued_at"],
                                                   "started_at": request["started_at"], "since": request.get("since")}


def follow(gate, runs, entries_of, now):
    """End the started refreshes that are finished: by the outcome of their entry in responses/, or as `lost` when their run is gone
    or nothing came of them in 24 hours. runs: the listing of review.yml's runs, or None when it couldn't be read. entries_of(request):
    the PR's responses log."""
    for rid, request in list(gate.get("refreshes", {}).items()):
        if request["status"] != "started":
            continue
        started = datetime.fromisoformat(request["started_at"])
        try:
            outcome = rules.current_outcome(request, responses.find(entries_of(request), rid))
        except Exception as err:
            poll_replies.log(f"warning: couldn't read the entry of {rid} ({rules.pr_of(request)}): {type(err).__name__}")
            continue  # the next run looks again
        if outcome:
            end(gate, rid, outcome, now)
            continue
        if now - started >= KEPT_FOR:
            end(gate, rid, "lost", now)
        elif runs is not None:
            run = poll_replies.run_of(rid, request["attempt"], runs, poll_replies.TITLES["review.yml"])
            if run is None and poll_replies.beyond_listing(request, runs):
                run = "queued"  # not known to be gone; the 24-hour rule ends it
            if run not in ("queued", "in_progress") and not (run is None and now - started < rules.LISTED_WITHIN):
                end(gate, rid, "lost", now)


def prune(gate, now):
    """Drop the pending refreshes older than 24 hours and the ended ones older than that."""
    for rid, request in list(gate.get("refreshes", {}).items()):
        if request["status"] == "pending" and datetime.fromisoformat(request["queued_at"]) < now - KEPT_FOR:
            del gate["refreshes"][rid]
            poll_replies.log(f"dropping {rid} ({rules.pr_of(request)}): it didn't start within 24 hours")
    for rid, ended in list(gate.get("refreshes_ended", {}).items()):
        if datetime.fromisoformat(ended["at"]) < now - KEPT_FOR:
            del gate["refreshes_ended"][rid]
