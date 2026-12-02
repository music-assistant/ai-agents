"""Replies and rechecks as requests in poller.json: how one is made, when it may start, and what follows from its run.

Only rules, no GitHub: everything here works on the state it is given, and the poller does what comes out of it.
"""
from datetime import datetime, timedelta

ACTIONS = ("reply", "recheck")  # what becomes a request; the stronger one last
MAX_STARTS_PER_HOUR = 60
MAX_STARTS_PER_PR_PER_HOUR = 10
MAX_RETRIES_PER_HOUR = 10  # so an outage can't use up what new requests need
MAX_STARTS_PER_REQUESTER_PER_HOUR = 3  # for a requester outside the Team
MAX_ANSWERS = 10  # threads and the conversation that one request answers
MAX_MOVES = 3
LISTED_WITHIN = timedelta(minutes=2)  # GitHub lists a new run late
OUT = ("Bot-MArley's answers are failing:", "the last two requests on different PRs got no usable answer. I keep trying.")
BACK = ("Bot-MArley's answers work again", "(they failed for {minutes} minutes).")


def request_id(request):
    first = request["comments"][0]
    return f"{request['repo']}-{request['pr']}-{first['kind']}-{first['id']}"


def pr_of(request):
    return f"{request['repo']}#{request['pr']}"


def add_comment(requests, repo, pr, action, comment, login, head, now):
    """Add a comment to a request of the PR that waits for its first start and has room for its answer, with the stronger
    action, else make a new request."""
    # An earlier run of a request that was dispatched before may have posted, and it doesn't know the new comment
    current = next((r for r in requests.values() if pr_of(r) == f"{repo}#{pr}" and not r["attempt"]
                    and len(answers_of(r["comments"] + [comment])) <= MAX_ANSWERS), None)
    if current:
        current["comments"].append(comment)
        current["head_sha"] = head
        if ACTIONS.index(action) > ACTIONS.index(current["action"]):
            current.update(action=action, requested_by=login)
        return
    request = {"repo": repo, "pr": pr, "action": action, "head_sha": head, "requested_by": login, "comments": [comment],
               "status": "pending", "attempt": 0, "queued_at": now.isoformat(), "started_at": None, "moved": 0, "tries": 0}
    requests[request_id(request)] = request


def answers_of(comments):
    """The answers comments get: one per thread, and one for the conversation."""
    return {c["thread"] or c["id"] if c["kind"] == "review" else None for c in comments}


def is_retry(request):
    return request["tries"] + request["moved"] > 0


def held(request, starts, now, team):
    """Whether a limit keeps a request from starting now. team: the Team's logins, in lower case."""
    recent = [s for s in starts if datetime.fromisoformat(s["time"]) > now - timedelta(hours=1)]
    by = request["requested_by"].lower()
    return (len(recent) >= MAX_STARTS_PER_HOUR
            or sum(s["key"] == pr_of(request) for s in recent) >= MAX_STARTS_PER_PR_PER_HOUR
            or is_retry(request) and sum(s["retry"] for s in recent) >= MAX_RETRIES_PER_HOUR
            or by not in team and sum(s.get("by") == by for s in recent) >= MAX_STARTS_PER_REQUESTER_PER_HOUR)


def hand_over(requests, wake_ups):
    """Move the pending requests into the responder's wake-ups, as if their comments had been queued there."""
    pending = [r for r in requests.values() if r["status"] == "pending"]
    # Each goes before what's there, so the oldest comes first
    for request in sorted(pending, key=lambda r: datetime.fromisoformat(r["queued_at"]), reverse=True):
        del requests[request_id(request)]
        event = {k: request[k] for k in ("repo", "pr", "action", "head_sha", "requested_by", "comments")}
        event.update(author_review=False, queued_at=request["queued_at"])
        current = wake_ups.setdefault(pr_of(request), event)
        if current is event:
            continue
        current["comments"] = request["comments"] + current["comments"]
        current["queued_at"] = min(current.get("queued_at", request["queued_at"]), request["queued_at"], key=datetime.fromisoformat)
        if current["action"] == "reply" and request["action"] == "recheck":
            current.update(action=request["action"], requested_by=request["requested_by"])


def current_outcome(request, entry):
    """The outcome of the request's current attempt; None without an entry, or with an older attempt's."""
    return entry.get("outcome") if entry and entry.get("attempt") == request["attempt"] else None


def next_step(request, entry, run, now):
    """What follows for a started request from its entry in responses/ and its run's status: end, wait, again or give-up."""
    outcome = current_outcome(request, entry)
    if outcome in ("done", "failed"):
        return "end"
    if outcome == "moved":
        return "again" if request["moved"] < MAX_MOVES - 1 else "give-up"
    if outcome != "incomplete":  # no entry, or it died while posting
        if run in ("queued", "in_progress"):
            return "wait"
        if run is None and now - datetime.fromisoformat(request["started_at"]) < LISTED_WITHIN:
            return "wait"
    return "again" if request["tries"] == 0 else "give-up"


def note_writer(health, request, entry, now):
    """Count what a request's first run says about the writer. Returns what Discord has to be told, as (intro, item), or None."""
    outcome, key = current_outcome(request, entry), pr_of(request)
    if is_retry(request) or outcome is None:
        return None
    ok = entry.get("writer") == "ok"
    writer = health.setdefault("writer", {"failed": [], "out_since": None, "ok": []})
    if outcome in ("incomplete", "failed") and not ok and entry.get("writer"):
        if not writer["out_since"] and key not in writer["failed"]:
            writer["failed"].append(key)
            if len(writer["failed"]) == 2:
                writer["out_since"] = now.isoformat()
                return OUT
    elif outcome == "done" and ok:
        if not writer["out_since"]:
            writer["failed"] = []
        elif key not in writer["ok"]:
            writer["ok"].append(key)
            if len(writer["ok"]) == 2:
                minutes = int((now - datetime.fromisoformat(writer["out_since"])).total_seconds() // 60)
                writer.update(failed=[], out_since=None, ok=[])
                return BACK[0], BACK[1].format(minutes=minutes)
    return None
