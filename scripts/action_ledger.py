"""What Actions has done on each PR, so that no action is taken twice (Ruling R4). A pure module: the build reads and writes the file.

The file is {"done": {id: record}}, and a record is {"key", "action", "target", "head", "time", "outcome", "tries", "reads"?, "url"?, "why"?, "data"?}:
"tries" counts the action's own failures, "reads" the failed reads of GitHub before it, and MAX_TRIES of either gives it up.
A tick's data is what its dispatch sends, {"items": [...]}, so that a failed tick can be sent again once its PR has left the build.
"""
from datetime import datetime, timedelta

PATH = "actions.json"
MAX_TRIES = 3
KEPT = timedelta(days=30)
SETTLED = ("posted", "dispatched")
ONCE = ("ask hardware", "draft", "board offer")
PER_ISSUE = ("board link", "board tick")
HELD = "acting held"  # the why of an action recorded while acting was held: never tried, so not a failure the routine records


def target_of(item, head, request_id=None):
    """What an action is taken on: nothing for those once per PR, the issue for a link or tick, the request for a create, else the head."""
    action = item["action"]
    if action in ONCE:
        return ""
    if action in PER_ISSUE:
        return str(item["issue"])
    if action == "board create":
        return str(request_id)
    return head


def ident(key, action, target):
    return f"{key}|{action}|{target}"


def of_key(ledger, key):
    return {i: record for i, record in (ledger.get("done") or {}).items() if record["key"] == key}


def _spent(record):
    return record["tries"] >= MAX_TRIES or record.get("reads", 0) >= MAX_TRIES


def failures(record):
    """How many times the action failed, its failed reads included."""
    return record["tries"] + record.get("reads", 0)


def settled(done, key, action, target):
    """True once the action was posted or dispatched, or failed MAX_TRIES times, or its reads did."""
    record = done.get(ident(key, action, target))
    return bool(record) and (record["outcome"] in SETTLED or _spent(record))


def gave_up(done, key, action, target):
    """The record of an action that failed MAX_TRIES times, or whose reads did, else None."""
    record = done.get(ident(key, action, target))
    return record if record and record["outcome"] not in SETTLED and _spent(record) else None


def record(ledger, key, item, target, head, outcome, now, url=None, why=None, data=None, tried=True):
    """Record an action's outcome: posted, dispatched or failed. A failure counts one more try, or one more read when the action wasn't
    tried. A failure never replaces a posted or dispatched record, so that nothing is sent twice."""
    done = ledger.setdefault("done", {})
    i = ident(key, item["action"], target)
    old = done.get(i) or {}
    if outcome == "failed" and old.get("outcome") in SETTLED:
        return
    tries = old.get("tries", 0) + (1 if outcome == "failed" and tried else 0)
    reads = old.get("reads", 0) + (1 if outcome == "failed" and not tried else 0)
    extra = {name: value for name, value in (("reads", reads or None), ("url", url), ("why", why), ("data", data)) if value is not None}
    done[i] = {"key": key, "action": item["action"], "target": target, "head": head, "time": now.isoformat(), "outcome": outcome, "tries": tries, **extra}


def replays(ledger):
    """The ticks to send again: failed, with their data and tries and reads left."""
    return [{"key": r["key"], "action": "board tick", "issue": int(r["target"]), "items": r["data"]["items"]}
            for r in (ledger.get("done") or {}).values()
            if r["action"] == "board tick" and r["outcome"] == "failed" and r.get("data") and not _spent(r)]


def routine_fields(ledger, key, asked=None):
    """The fields the routine records in state.json (TRIAGE.md) for what Actions did on the PR, so that a rollback finds them: only those
    the ledger has. asked: poller.json's merge request of the PR, which says who asked."""
    fields = {}
    for r in sorted(of_key(ledger, key).values(), key=lambda r: datetime.fromisoformat(r["time"])):
        if r.get("why") == HELD:
            continue
        action, done = r["action"], r["outcome"] in SETTLED
        if action in ("ask hardware", "draft") and done:
            fields["hardware_test"] = {"value": "asked" if action == "ask hardware" else "drafted", "at": r["time"]}
        elif action == "board link" and done:
            fields["board_linked"] = sorted({*fields.get("board_linked", []), int(r["target"])})
        elif action == "board offer" and done:
            fields["board_offered"] = True
        elif action == "board create" and done:
            fields["board_created"] = r.get("url") or True
        elif action == "queue merge":
            by = (asked or {}).get("by") if (asked or {}).get("head_sha") == r["head"] else None
            fields["merge_request"] = {"head": r["head"], "by": by, "outcome": r["outcome"]}
    return fields


def prune(ledger, open_keys, now):
    """Drop the records of PRs no longer open once they are older than KEPT."""
    done = ledger.get("done") or {}
    for i in [i for i, r in done.items() if r["key"] not in open_keys and now - datetime.fromisoformat(r["time"]) > KEPT]:
        del done[i]
