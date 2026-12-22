"""Push requests: the reviews of new heads that the gate starts on Actions, and when each may start, end or be given up.

Only rules, no GitHub: everything here works on the gate's state, a dict with `pushes` {id: request}, `starts` [{key, time, retry}],
`ended` [{request, time, outcome, judge}], `attempts` [{request, entry, time}] and `cutoffs` {key: iso}. Times in it are ISO strings.
"""
from datetime import datetime, timedelta

import requests_state as rules

PUSH_REASONS = ("not reviewed yet", "new commit", "base branch merged in")  # the reasons the routine hands to Actions
MAX_STARTS_PER_HOUR = 50
MAX_RUNNING = 15
MAX_RETRIES_PER_HOUR = 5  # so an outage can't use up what new heads need
PR_GAP = timedelta(hours=1)  # between the first attempts of one PR
ENDED_KEPT = 100
ENDED_FOR = timedelta(hours=48)
ATTEMPT_FIELDS = ("attempt", "outcome", "legs", "reused", "judge", "posted", "errors", "approval_held")  # what the router reads of an entry


def want(gate, repo, pr, head, now):
    """Add a pending push for a head that has none, in any state, and return its ID. A pending push of the PR for another head goes."""
    key = f"{repo}#{pr}"
    if any(r["head_sha"] == head for r in (*gate["pushes"].values(), *(e["request"] for e in gate["ended"])) if rules.pr_of(r) == key):
        return None
    for rid, request in list(gate["pushes"].items()):
        if rules.pr_of(request) == key and request["status"] == "pending":
            del gate["pushes"][rid]
    rid = rules.push_id(repo, pr, head)
    gate["pushes"][rid] = {"repo": repo, "pr": pr, "action": "push", "head_sha": head, "requested_by": "", "comments": [],
                           "status": "pending", "attempt": 0, "queued_at": now.isoformat(), "started_at": None, "moved": 0, "tries": 0}
    return rid


def drop_pending(gate, keep):
    """Remove the pending pushes that keep refuses; returns their IDs. Started pushes stay."""
    dropped = [rid for rid, r in gate["pushes"].items() if r["status"] == "pending" and not keep(r)]
    for rid in dropped:
        del gate["pushes"][rid]
    return dropped


def held(request, gate, now):
    """Whether a limit keeps a push from starting now. Retries don't count toward the PR's hour, but do toward the others, and have
    an hourly limit of their own."""
    recent = [s for s in gate["starts"] if datetime.fromisoformat(s["time"]) > now - timedelta(hours=1)]
    first_attempt = not rules.is_retry(request)
    return (bool(request.get("retry_at")) and datetime.fromisoformat(request["retry_at"]) > now
            or len(recent) >= MAX_STARTS_PER_HOUR
            or sum(r["status"] == "started" for r in gate["pushes"].values()) >= MAX_RUNNING
            or not first_attempt and sum(s["retry"] for s in recent) >= MAX_RETRIES_PER_HOUR
            or first_attempt and any(s["key"] == rules.pr_of(request) and not s["retry"]
                                     and datetime.fromisoformat(s["time"]) > now - PR_GAP for s in gate["starts"]))


def step(request, entry, run, now):
    """What follows for a started push: the router's step, except that a moved push ends, as the new head gets its own, and a lost
    run is tried again like an `incomplete` one, hourly until REVIEW_TIME."""
    if rules.current_outcome(request, entry) == "moved":
        return "end"
    step = rules.next_step(request, entry, run, now)
    return rules.failure_step(request, now)[0] if step in ("again", "give-up") else step


def end(gate, rid, outcome, judge, now):
    """Move a push into `ended`, keeping the last ENDED_KEPT and those from within ENDED_FOR."""
    request = gate["pushes"].pop(rid)
    gate["ended"] = recent(gate["ended"] + [{"request": request, "time": now.isoformat(), "outcome": outcome, "judge": judge}], now)


def attempted(gate, request, entry, now):
    """Keep a finished attempt of a push for the router's legs' health, in `attempts`, trimmed like `ended`: the request as it ran,
    and the fields the router reads of its entry, as a retry can replace that entry before the router reads it."""
    kept = None if entry is None else {k: entry[k] for k in ATTEMPT_FIELDS if k in entry}
    gate["attempts"] = recent(gate["attempts"] + [{"request": dict(request), "entry": kept, "time": now.isoformat()}], now)


def recent(items, now):
    """The last ENDED_KEPT of items, from within ENDED_FOR."""
    return [i for i in items if datetime.fromisoformat(i["time"]) > now - ENDED_FOR][-ENDED_KEPT:]


def ended_for(gate, key, head):
    """The `ended` entry of the PR's push for a head, if there is one."""
    return next((e for e in gate["ended"] if rules.pr_of(e["request"]) == key and e["request"]["head_sha"] == head), None)


def routine_reason(ended):
    """What the routine is told about a head whose push ended: None for a moved one, which has a newer push. A review is posted when
    the judge of the last attempt was ok, even if the push was given up on."""
    if ended["outcome"] == "moved":
        return None
    return "reviewed on Actions" if ended["judge"] == "ok" else "review failed on Actions"


def reviewed_pending(request):
    """Whether a push waits to start again although its last attempt posted a review (its judge was ok): its PR needn't wait for it,
    and the push ends once the PR is handed back."""
    return request["status"] == "pending" and request.get("judge") == "ok"


def handed_back(gate, key, head):
    """What the routine is told about the PR's head, by routine_reason: for a push that ended, and for one that waits to start again
    after posting, as if it had ended now. None while Actions still has the head, or for a moved push."""
    waiting = next((r for r in gate["pushes"].values() if rules.pr_of(r) == key and r["head_sha"] == head and reviewed_pending(r)), None)
    ended = {"outcome": "incomplete", "judge": waiting["judge"]} if waiting else ended_for(gate, key, head)
    return ended and routine_reason(ended)


def end_handed_back(gate, work, now):
    """End the pushes that wait after posting and whose PR is in work as reviewed on Actions; returns their IDs."""
    rids = [rid for rid, r in gate["pushes"].items() if reviewed_pending(r) and "reviewed on Actions" in work.get(rules.pr_of(r), ())]
    for rid in rids:
        end(gate, rid, "incomplete", "ok", now)
    return rids


def cutoff(gate, key, last_run):
    """The PR's kept cutoff for the activity the routine counts, or last_run."""
    kept = gate["cutoffs"].get(key)
    return datetime.fromisoformat(kept) if kept else last_run


def keep_cutoff(gate, key, last_run):
    """Keep last_run as the PR's cutoff, unless one is kept already."""
    gate["cutoffs"].setdefault(key, last_run.isoformat())


def release(gate, keys):
    for key in keys:
        gate["cutoffs"].pop(key, None)
