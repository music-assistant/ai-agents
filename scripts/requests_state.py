"""Replies, rechecks, reviews and approvals as requests in poller.json: how one is made, when it may start, and what follows from its run.

Only rules, no GitHub: everything here works on the state it is given, and the poller does what comes out of it.
"""
import re
from datetime import datetime, timedelta

ACTIONS = ("reply", "recheck")  # what respond.yml answers; the stronger one last
REVIEW_ACTIONS = ("review", "review_again")  # what review.yml answers, the stronger one last
PUSH = ("push",)  # review.yml too: the review of a new head that the gate starts, with no comment and no requester
REFRESH = ("refresh",)  # review.yml too: a judgement again of the saved legs that posts nothing, with no comment and no requester
BOUND = ("approve",)  # review.yml too, but for one commit: it is never joined by another comment, and never retried after a move
STRENGTH = ("reply", "recheck", "approve", "review", "review_again")  # which action a wake-up keeps when it takes a request
MAX_STARTS_PER_HOUR = 60
MAX_STARTS_PER_PR_PER_HOUR = 10
MAX_RETRIES_PER_HOUR = 10  # so an outage can't use up what new requests need
MAX_STARTS_PER_REQUESTER_PER_HOUR = 3  # for a requester who isn't a maintainer
MAX_ANSWERS = 10  # threads and the conversation that one request answers
MAX_MOVES = 3
LISTED_WITHIN = timedelta(minutes=2)  # GitHub lists a new run late
REVIEW_GAP = timedelta(hours=1)  # between the second try at a review and each one after
REVIEW_TIME = timedelta(hours=24)  # from queued_at, how long a review is tried
OUT = ("Bot-MArley's answers are failing:", "the last two requests on different PRs got no usable answer. I keep trying.")
BACK = ("Bot-MArley's answers work again", "(they failed for {minutes} minutes).")
LEGS = ("grok", "sage", "claude")
LEG_OUT = ("Bot-MArley's {leg} reviews are failing:",
           "the last two reviews on different PRs got no result. Reviews post without it, and nothing is approved.")
LEG_BACK = ("Bot-MArley's {leg} reviews work again", "(out for {minutes} minutes; {heads} heads lack it).")
COPILOT_DOWN = ("Copilot looks down:", "no leg got a result on the last two reviews.")
POSTED_WITHOUT = "Bot-MArley posted a review without {parts}"
APPROVAL_HELD = ", and couldn't approve because of it"
APPROVE_WITHOUT = "Bot-MArley couldn't approve without {parts}"
UNFINISHED_REVIEW = "Bot-MArley couldn't finish a review: the judge {why}"
ALSO_WITHOUT = ", and it ran without {parts}"
EXIT_REASON = re.compile(r"[a-z]{1,20}(-[a-z]{1,20}){0,2}")  # the sandbox's word for why a part's CLI exited
PART_NAMES = {"grok": "Grok", "sage": "Sage", "claude": "Claude"}
WHY_NOT = {"timeout": "timed out", "exit": "exited with an error", "no-json": "gave no answer", "bad-shape": "gave an answer of the wrong shape",
           "crash": "crashed", "forced-out": "was forced out", "no-run": "didn't run", "failed": "had no project standards"}
POSTED_WITHOUT_EVERY = timedelta(hours=1)
APPROVE_MOVED_LINE = "The PR changed after you asked me to approve it. Please ask again for the new commit."


def push_id(repo, pr, head):
    return f"{repo}-{pr}-push-{head[:12]}"


def refresh_id(repo, pr, head, at):
    return f"{repo}-{pr}-refresh-{head[:12]}-{at:%y%m%d%H%M}"


def request_id(request):
    if request["action"] == "refresh":
        return request["request_id"]
    if request["action"] == "push":
        return push_id(request["repo"], request["pr"], request["head_sha"])
    first = request["comments"][0]
    return f"{request['repo']}-{request['pr']}-{first['kind']}-{first['id']}"


def pr_of(request):
    return f"{request['repo']}#{request['pr']}"


def workflow_of(request):
    return "review.yml" if request.get("action") in REVIEW_ACTIONS + BOUND + PUSH + REFRESH else "respond.yml"


def add_comment(requests, repo, pr, action, comment, login, head, now, author_review=False):
    """Add a comment to a request of the PR and of its workflow that waits for its first start and has room for its answer,
    with the stronger action, else make a new request. An approve takes no comment and joins no request.
    author_review: whether the PR's author asked for a review; a review request keeps it, for when it ends."""
    # An earlier run of a request that was dispatched before may have posted, and it doesn't know the new comment
    current = None if action in BOUND else next((
        r for r in requests.values() if pr_of(r) == f"{repo}#{pr}" and not r["attempt"] and r["action"] not in BOUND
        and workflow_of(r) == workflow_of({"action": action}) and len(answers_of(r["comments"] + [comment])) <= MAX_ANSWERS), None)
    if current:
        current["comments"].append(comment)
        current["head_sha"] = head
        order = ACTIONS if action in ACTIONS else REVIEW_ACTIONS
        if order.index(action) > order.index(current["action"]):
            current.update(action=action, requested_by=login)
            if action in REVIEW_ACTIONS:
                current["author_review"] = author_review
        return
    request = {"repo": repo, "pr": pr, "action": action, "head_sha": head, "requested_by": login, "comments": [comment],
               "status": "pending", "attempt": 0, "queued_at": now.isoformat(), "started_at": None, "moved": 0, "tries": 0}
    if action in REVIEW_ACTIONS:
        request["author_review"] = author_review
    requests[request_id(request)] = request


def answers_of(comments):
    """The answers comments get: one per thread, and one for the conversation."""
    return {c["thread"] or c["id"] if c["kind"] == "review" else None for c in comments}


def is_retry(request):
    return request["tries"] + request["moved"] > 0


def held(request, starts, now, team):
    """Whether a limit keeps a request from starting now. team: the maintainers' logins, in lower case."""
    recent = [s for s in starts if datetime.fromisoformat(s["time"]) > now - timedelta(hours=1)]
    by = request["requested_by"].lower()
    return (len(recent) >= MAX_STARTS_PER_HOUR
            or sum(s["key"] == pr_of(request) for s in recent) >= MAX_STARTS_PER_PR_PER_HOUR
            or bool(request.get("retry_at")) and datetime.fromisoformat(request["retry_at"]) > now
            or is_retry(request) and sum(s["retry"] for s in recent) >= MAX_RETRIES_PER_HOUR
            or by not in team and sum(s.get("by") == by for s in recent) >= MAX_STARTS_PER_REQUESTER_PER_HOUR)


def hand_over(requests, wake_ups, live=()):
    """Move the pending requests whose workflow isn't in live into the responder's wake-ups, as if their comments had been queued there."""
    pending = [r for r in requests.values() if r["status"] == "pending" and workflow_of(r) not in live]
    # Each goes before what's there, so the oldest comes first
    for request in sorted(pending, key=lambda r: datetime.fromisoformat(r["queued_at"]), reverse=True):
        del requests[request_id(request)]
        event = {k: request[k] for k in ("repo", "pr", "action", "head_sha", "requested_by", "comments")}
        event.update(author_review=request.get("author_review", False), queued_at=request["queued_at"])
        current = wake_ups.setdefault(pr_of(request), event)
        if current is event:
            continue
        current["comments"] = request["comments"] + current["comments"]
        current["queued_at"] = min(current.get("queued_at", request["queued_at"]), request["queued_at"], key=datetime.fromisoformat)
        if STRENGTH.index(request["action"]) > STRENGTH.index(current["action"]):
            current.update(action=request["action"], requested_by=request["requested_by"], author_review=event["author_review"])


def current_outcome(request, entry):
    """The outcome of the request's current attempt; None without an entry, or with an older attempt's."""
    return entry.get("outcome") if entry and entry.get("attempt") == request["attempt"] else None


def failure_step(request, now):
    """What follows a run that ended `incomplete`, as (step, retry_at). A reply is tried once more. A review or an approve is
    tried again at once, then each hour (retry_at) until REVIEW_TIME after it was queued."""
    if workflow_of(request) == "respond.yml":
        return lost_step(request), None
    if request["tries"] == 0:
        return "again", None
    later = now + REVIEW_GAP
    if later > datetime.fromisoformat(request["queued_at"]) + REVIEW_TIME:
        return "give-up", None
    return "again", later


def lost_step(request):
    """What follows a run that ended or is missing with no entry, in either workflow: one more start, then the fixed line."""
    return "again" if request["tries"] == 0 else "give-up"


def is_last(request, now):
    """Whether a failure of the attempt that is to start would end the request, by the rules next_step gives up by: an `incomplete`
    that is out of hourly tries, or the last move a review may make. A lost run is not counted: it gives up after any retry."""
    if workflow_of(request) == "respond.yml":
        return bool(request["tries"])
    return (request["action"] not in BOUND and request["moved"] >= MAX_MOVES - 1) or failure_step(request, now)[0] == "give-up"


def next_step(request, entry, run, now):
    """What follows for a started request from its entry in responses/ and its run's status: end, wait, again or give-up."""
    outcome = current_outcome(request, entry)
    if outcome in ("done", "failed"):
        return "end"
    if outcome == "moved":
        return "give-up" if request.get("action") in BOUND or request["moved"] >= MAX_MOVES - 1 else "again"
    if outcome == "incomplete":
        return failure_step(request, now)[0]
    if run in ("queued", "in_progress"):  # no entry, or it died while posting
        return "wait"
    if run is None and now - datetime.fromisoformat(request["started_at"]) < LISTED_WITHIN:
        return "wait"
    return lost_step(request)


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


def note_legs(health, request, entry, now):
    """Count what a review request's first run says about each leg. Returns what Discord has to be told, as a list of (intro, item).
    A leg that was forced out or reused from an earlier run says nothing; any other status than ok is a failure."""
    outcome, key = current_outcome(request, entry), pr_of(request)
    legs = entry.get("legs") if entry else None
    if is_retry(request) or outcome is None or not isinstance(legs, dict):
        return []
    went_out, messages = [], []
    reused = entry.get("reused") if isinstance(entry.get("reused"), list) else []
    for leg in LEGS:
        status = legs.get(leg)
        if status == "forced-out" or leg in reused:
            continue
        state = health.setdefault("legs", {}).setdefault(leg, {})
        for name, default in (("failed", []), ("out_since", None), ("ok", []), ("lacking", [])):
            state.setdefault(name, default)
        if status != "ok":
            if state["out_since"]:
                if key not in state["lacking"]:
                    state["lacking"].append(key)
            elif key not in state["failed"]:
                state["failed"].append(key)
                if len(state["failed"]) == 2:
                    state.update(out_since=now.isoformat(), lacking=list(state["failed"]), ok=[])
                    went_out.append(leg)
        elif not state["out_since"]:
            state["failed"] = []
        elif key not in state["ok"]:
            state["ok"].append(key)
            if len(state["ok"]) == 2:
                minutes = int((now - datetime.fromisoformat(state["out_since"])).total_seconds() // 60)
                messages.append((LEG_BACK[0].format(leg=leg), LEG_BACK[1].format(minutes=minutes, heads=len(state["lacking"]))))
                state.update(failed=[], out_since=None, ok=[], lacking=[])
    if len(went_out) == len(LEGS):
        return [COPILOT_DOWN, *messages]
    return [(LEG_OUT[0].format(leg=leg), LEG_OUT[1]) for leg in went_out] + messages


def note_posted_without(health, request, entry):
    """Keep a PR whose review was posted while a part wasn't ok, or whose approval is held for that, with what Discord is told of it.
    True when it was one."""
    legs = entry.get("legs") if entry else None
    if current_outcome(request, entry) is None or not isinstance(legs, dict):
        return False
    missing = any(legs.get(leg) != "ok" for leg in LEGS) or entry.get("judge") != "ok"
    if not missing or not (entry.get("posted") or request["action"] in BOUND):
        return False
    waiting = health.get("posted_without")
    if not isinstance(waiting, dict):  # a state from before the texts kept only the PRs
        waiting = health["posted_without"] = dict.fromkeys(waiting or [], POSTED_WITHOUT.format(parts="every leg"))
    waiting[pr_of(request)] = posted_without_text(request, entry)
    return True


def posted_without_text(request, entry):
    """What went wrong on a review, for Discord: which part failed and why, and what came of it."""
    errors = entry.get("errors") if isinstance(entry.get("errors"), dict) else {}

    def why(part, status):
        error, said = errors.get(part), WHY_NOT.get(status, "failed")
        named = isinstance(error, str) and (status == "crash" and error.isidentifier()
                                            or status == "exit" and error != "unknown" and EXIT_REASON.fullmatch(error))
        return f"{said}: {error}" if named else said

    failed = [f"{name} ({why(leg, entry['legs'].get(leg))})" for leg, name in PART_NAMES.items() if entry["legs"].get(leg) != "ok"]
    parts = " and ".join(failed) if len(failed) < 3 else f"{', '.join(failed[:-1])} and {failed[-1]}"
    if entry.get("judge") != "ok":
        return UNFINISHED_REVIEW.format(why=why("judge", entry.get("judge"))) + (ALSO_WITHOUT.format(parts=parts) if failed else "")
    if request["action"] in BOUND:
        return APPROVE_WITHOUT.format(parts=parts)
    return POSTED_WITHOUT.format(parts=parts) + (APPROVAL_HELD if entry.get("approval_held") is True else "")


def due_posted_without(health, now):
    """(text, PR) of each PR kept by note_posted_without that Discord is to be told of now, at most once an hour; they are then forgotten."""
    waiting, last = health.get("posted_without") or {}, health.get("posted_without_at")
    if not waiting or last and now - datetime.fromisoformat(last) < POSTED_WITHOUT_EVERY:
        return []
    health.update(posted_without={}, posted_without_at=now.isoformat())
    if not isinstance(waiting, dict):
        waiting = dict.fromkeys(waiting, POSTED_WITHOUT.format(parts="every leg"))
    return [(text, key) for key, text in waiting.items()]
