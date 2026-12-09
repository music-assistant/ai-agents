#!/usr/bin/env python3
"""Turn what happens on support's open issues into requests, and start support.yml for them.

Runs every five minutes, and on the support-wake event the relay in support sends, from support-router.yml. A new issue, a
reporter's reply, a body edit by the reporter and a Team comment that mentions Bot-MArley each make a request; `stop` and `start`
from the Team mute and unmute an issue. A reporter's comment on an issue the sweep auto-closed reopens it, and is then a reply. No AI here, and no issue text leaves it: a request carries only numbers, logins, comment
IDs and fixed words. Requests go pending, then started, and end by their entry in responses/support-{n}.json.

Environment:
  BOT_TOKEN          Bot-MArley's token: reads support's issues and comments, adds reactions, reopens auto-closed issues
  STATE_TOKEN        token with contents:write and actions:write on this repo, for the support-state branch and support.yml
  GITHUB_REPOSITORY  this repo (music-assistant/pr-triage)
  ALARM_WEBHOOK_URL  Discord webhook for alarms (optional: without it nothing is sent)
  SUPPORT_ISSUES     on: route; anything else: do nothing at all
  SUPPORT_SINCE      ISO time with its zone; issues created before it are only taken over on their next comment (unset or not
                     such a time: no issue is treated as new, and the log says so)
  DRY_RUN=1          print what would happen, change nothing
"""
import base64
import hashlib
import json
import os
import urllib.error
from datetime import datetime, timedelta, timezone

import poll_replies as pr
import responses
from requests_state import next_step

REPO = "support"
STATE_BRANCH, STATE_PATH = "support-state", "support.json"
WORKFLOW, TITLE = "support.yml", "Support"  # what support.yml calls its runs, before the request ID
SKIP_LABELS = {"triage/hold", "triage/skip"}
EVENTS = ("edited", "reply", "team", "new")  # the stronger last, for a request that takes in another
ENDED = ("done", "held", "failed", "muted", "off")  # the outcomes of support_act's entries
TOLD = ("issue", "event", "request_id", "comments", "requested_by")  # what a dispatch carries
MAX_COMMENTS = 50  # the newest comments a dispatch names, so a flood can't outgrow the dispatch input
MAX_STARTS_PER_HOUR = 30
MAX_STARTS_PER_ISSUE_PER_HOUR = 3
MAX_STARTS_PER_REQUESTER_PER_HOUR = 3  # for a requester outside the Team
STARTED_TTL = timedelta(hours=24)
SETTLE = timedelta(minutes=2)  # how old a request's newest event must be before it starts, so a burst makes one run
UNFINISHED = "Bot-MArley couldn't finish answering these support issues:"
AUTO_CLOSED = "auto-closed"
SWEPT = (AUTO_CLOSED, "stale", "triage/reminded-1", "triage/reminded-2")  # the sweep's labels, gone when its close is undone
COMMENTED_WHILE_CLOSED = "support#{}: the reporter commented on it while it was closed. Reopen it if it needs an answer."
NO_SINCE = "SUPPORT_SINCE isn't an ISO time with its zone, like 2026-12-08T00:00:00Z: no issue is treated as new"
EDITOR = ("query($number: Int!) { repository(owner: \"music-assistant\", name: \"support\") "
          "{ issue(number: $number) { editor { login } } } }")

DRY = os.environ.get("DRY_RUN") == "1"
NOW = datetime.now(timezone.utc)


def log(msg):
    print(msg, flush=True)


def request_id(issue, event, ref):
    return f"support-{issue}-{event}-{ref}"


def main():
    if os.environ.get("SUPPORT_ISSUES") != "on":
        log("SUPPORT_ISSUES isn't on: routing nothing")
        return
    triage, bot, state_token = os.environ["GITHUB_REPOSITORY"], os.environ["BOT_TOKEN"], os.environ["STATE_TOKEN"]
    store = Store(triage, state_token)
    state = store.state
    team, leads = pr.team_list(triage, state_token), pr.leads_list(triage, state_token)
    reopen_auto_closed(state, bot)
    state["last_seen"] = route_issues(state, bot, team, leads, support_since()).isoformat()
    store.save()
    unfinished = follow(state, triage, state_token)
    state["starts"] = [s for s in state["starts"] if pr.parse_time(s["time"]) > NOW - timedelta(hours=1)]
    start(store, team)
    store.save()
    if unfinished:
        pr.notify_list(UNFINISHED, unfinished)


class Store:
    """support.json on the support-state branch, made on the first save."""

    def __init__(self, repo, token):
        self.repo, self.token, self.sha = repo, token, None
        self.state = {"last_seen": (NOW - timedelta(minutes=10)).isoformat(), "issues": {}, "pending": [], "started": [], "starts": []}
        if pr.api("GET", f"repos/{repo}/branches/{STATE_BRANCH}", token):
            meta = pr.api("GET", f"repos/{repo}/contents/{STATE_PATH}?ref={STATE_BRANCH}", token)
            if not meta:
                raise RuntimeError(f"{STATE_BRANCH} exists but {STATE_PATH} can't be read; not starting from scratch")
            self.state, self.sha = json.loads(base64.b64decode(meta["content"])), meta["sha"]

    def save(self):
        if DRY:
            return
        if not self.sha and not pr.api("GET", f"repos/{self.repo}/branches/{STATE_BRANCH}", self.token):
            main = pr.api("GET", f"repos/{self.repo}/git/ref/heads/main", self.token)["object"]["sha"]
            pr.api("POST", f"repos/{self.repo}/git/refs", self.token, {"ref": f"refs/heads/{STATE_BRANCH}", "sha": main})
        body = {"message": "Update support state", "branch": STATE_BRANCH,
                "content": base64.b64encode(json.dumps(self.state, indent=1).encode()).decode()}
        if self.sha:
            body["sha"] = self.sha
        self.sha = pr.api("PUT", f"repos/{self.repo}/contents/{STATE_PATH}", self.token, body)["content"]["sha"]


def since_of(state):
    """Where the listings start: last_seen, but no further back than the lookback, less the overlap."""
    reached = max(pr.parse_time(state["last_seen"]), NOW - pr.MAX_LOOKBACK)
    return reached, (reached - pr.OVERLAP).strftime("%Y-%m-%dT%H:%M:%SZ")


def reopen_auto_closed(state, token):
    """Reopen an issue labelled auto-closed when its reporter comments and a bot closed it last, so that routing answers the comment
    as a reply. When a person closed it last, or the reopen fails, only tell Discord, once per run and issue, with the mark in
    closed_told."""
    since = since_of(state)[1]
    told = state.setdefault("closed_told", {})
    try:
        for issue in pr.paged(f"repos/{pr.ORG}/{REPO}/issues?state=closed&labels={AUTO_CLOSED}&since={since}&sort=updated&direction=asc", token):
            number, labels = str(issue["number"]), {label["name"] for label in issue.get("labels", [])}
            record = state["issues"].get(number) or {}
            if "pull_request" in issue or labels & SKIP_LABELS or record.get("muted"):
                continue
            reporter, seen = issue["user"]["login"].lower(), max(record.get("handled_comment", 0), told.get(number, 0))
            newest = [c["id"] for c in pr.paged(f"repos/{pr.ORG}/{REPO}/issues/{number}/comments?since={since}", token)
                      if c["id"] > seen and not pr.is_bot(c.get("user")) and login_of(c) == reporter]
            if not newest:
                continue
            closer = (pr.api("GET", f"repos/{pr.ORG}/{REPO}/issues/{number}", token) or {}).get("closed_by")
            if closer and pr.is_bot(closer) and reopen(issue, token):
                continue
            if pr.notify(COMMENTED_WHILE_CLOSED.format(number)):
                told[number] = max(newest)
    except Exception as err:
        log(f"warning: couldn't watch support's auto-closed issues: {err}")


def reopen(issue, token):
    """Reopen an issue without the sweep's labels. False, logged, when GitHub doesn't take it."""
    number = issue["number"]
    if DRY:
        log(f"[dry run] would reopen support#{number}")
        return True
    keep = [label["name"] for label in issue.get("labels", []) if label["name"] not in SWEPT]
    try:
        done = pr.api("PATCH", f"repos/{pr.ORG}/{REPO}/issues/{number}", token, {"state": "open", "state_reason": "reopened", "labels": keep})
    except Exception as err:
        log(f"warning: couldn't reopen support#{number}: {err}")
        return False
    log(f"reopened support#{number}: its reporter commented after it was auto-closed" if done is not None
        else f"warning: couldn't reopen support#{number}: not found")
    return done is not None


def route_issues(state, token, team, leads, opened_after):
    """Route the open issues updated since last_seen, oldest first. Returns how far last_seen may move: to now, or to the last issue
    handled before the first that failed or couldn't be listed."""
    reached, since = since_of(state)
    failed, page = False, 1
    while True:
        try:
            items = pr.api("GET", f"repos/{pr.ORG}/{REPO}/issues?state=open&since={since}&sort=updated&direction=asc&per_page=100&page={page}",
                           token) or []
        except Exception as err:
            log(f"warning: couldn't list support's issues: {err}")
            return reached
        for issue in items:
            labels = {label["name"] for label in issue.get("labels", [])}
            try:
                if "pull_request" not in issue and issue["state"] == "open" and not labels & SKIP_LABELS:
                    route_issue(state, issue, since, token, team, leads, opened_after)
            except Exception as err:
                log(f"warning: couldn't route support#{issue['number']}: {err}")
                failed = True
            if not failed:
                reached = pr.parse_time(issue["updated_at"])
        if len(items) < 100:
            return reached if failed else NOW
        page += 1


def route_issue(state, issue, since, token, team, leads, opened_after):
    """Diff one issue against support.json: apply the Team's stop and start, then make at most one request of what is new.
    opened_after: SUPPORT_SINCE, or None."""
    number, reporter = issue["number"], issue["user"]["login"].lower()
    record = state["issues"].get(str(number))
    handled = record["handled_comment"] if record else 0
    batch = sorted((c for c in pr.paged(f"repos/{pr.ORG}/{REPO}/issues/{number}/comments?since={since}", token)
                    if c["id"] > handled and not pr.is_bot(c.get("user"))), key=lambda c: c["id"])
    muted, said = bool(record and record["muted"]), []
    for c in batch:
        if name := command_of(c, team):
            muted = name == "stop"
            pr.react(token, REPO, c, "issue")
        else:
            said.append(c)
    sha = hashlib.sha256((issue.get("body") or "").encode()).hexdigest()
    mentions = [c for c in said if login_of(c) in team and login_of(c) != reporter and pr.MENTION.search(c.get("body") or "")]
    event = requested_by = None
    if record is None and opened_after and pr.parse_time(issue["created_at"]) >= opened_after:
        event = "new"
    elif mentions:
        event, requested_by = "team", mentions[-1]["user"]["login"]
    elif any(login_of(c) == reporter for c in said):
        event, requested_by = "reply", issue["user"]["login"]
    elif record and sha != record["body_sha"] and editor_of(number, token) == reporter:
        event = "edited"

    newest = max([handled] + [c["id"] for c in batch])
    if event and not muted:
        context = said
        if handled:  # also what came in earlier runs since the last request
            context = [c for c in pr.paged(f"repos/{pr.ORG}/{REPO}/issues/{number}/comments", token)
                       if c["id"] > handled and not pr.is_bot(c.get("user")) and not command_of(c, team)]
        comments = [{"id": c["id"], "by": c["user"]["login"], "role": role(c["user"]["login"], reporter, team, leads)}
                    for c in sorted(context, key=lambda c: c["id"])]
        ref = sha[:12] if event in ("new", "edited") else str(comments[-1]["id"])
        # The body's last change is no later than the issue's updated_at
        newest_at = issue["updated_at"] if event in ("new", "edited") else max((c["created_at"] for c in context), key=pr.parse_time)
        queue(state, {"issue": number, "event": event, "request_id": request_id(number, event, ref), "comments": comments,
                      "requested_by": requested_by, "reporter": issue["user"]["login"], "attempt": 0, "newest_at": newest_at})
        handled = max([newest] + [c["id"] for c in comments])
    elif muted:
        handled = newest
    elif not handled and said:
        handled = said[0]["id"] - 1  # kept as context for the next request
    state["issues"][str(number)] = {"body_sha": sha, "handled_comment": handled, "muted": muted}


def queue(state, request):
    """Add a request, or fold it into the issue's request that was never started, which keeps the stronger event and waits for the
    newest one."""
    waiting = next((r for r in state["pending"] if r["issue"] == request["issue"] and not r["attempt"]), None)
    if not waiting:
        state["pending"].append(request)
        return
    known = {c["id"] for c in waiting["comments"]}
    waiting["comments"] += [c for c in request["comments"] if c["id"] not in known]
    if EVENTS.index(request["event"]) >= EVENTS.index(waiting["event"]):
        waiting.update({k: request[k] for k in ("event", "request_id", "requested_by")})
    waiting["newest_at"] = max(waiting["newest_at"], request["newest_at"], key=pr.parse_time)


def follow(state, triage, token):
    """End the started requests whose entry has ended them, and make pending again a lost run's. Returns the issues given up on."""
    if not state["started"]:
        return []
    try:
        runs = pr.list_runs(token, WORKFLOW)
    except Exception as err:
        log(f"warning: couldn't list the runs of {WORKFLOW}: {err}")
        return []
    given_up = []
    for request in list(state["started"]):
        rid = request["request_id"]
        try:
            entry = responses.find(responses.read(pr.api, triage, REPO, request["issue"], token), rid)
        except Exception as err:
            log(f"warning: couldn't read the entry of {rid}: {err}")
            continue
        step = step_of(request, entry, pr.run_of(rid, request["attempt"], runs, TITLE))
        if step == "wait":
            continue
        state["started"].remove(request)
        if step == "again":
            state["pending"].insert(0, {k: v for k, v in request.items() if k != "at"})
        elif step == "give-up":
            given_up.append(f"https://github.com/{pr.ORG}/{REPO}/issues/{request['issue']}")
        log(f"{rid} attempt {request['attempt']}: {step}")
    return given_up


def step_of(request, entry, run):
    """What follows for a started request: end, wait, again or give-up, as requests_state.next_step says for a reply."""
    outcome = entry.get("outcome") if entry and entry.get("attempt") == request["attempt"] else None
    if outcome in ENDED:
        return "end"
    if NOW - pr.parse_time(request["at"]) > STARTED_TTL:
        return "give-up"
    if outcome == "incomplete":  # once more, as the last attempt; act ends that one failed, so this is never expected twice
        return "again" if request["attempt"] == 1 else "give-up"
    as_reply = {"attempt": request["attempt"], "tries": request["attempt"] - 1, "moved": 0, "started_at": request["at"]}
    return next_step(as_reply, entry, run, NOW)


def start(store, team):
    """Start the pending requests in order, within the limits, one per issue at a time and once their newest event has settled; each is
    saved as started before its dispatch."""
    state = store.state
    for request in list(state["pending"]):
        rid = request["request_id"]
        if state["issues"].get(str(request["issue"]), {}).get("muted"):
            log(f"dropping {rid} (muted)")
            state["pending"].remove(request)
            continue
        if any(r["issue"] == request["issue"] for r in state["started"]):
            log(f"support#{request['issue']} has a run going; keeping {rid} pending")
            continue
        if NOW - pr.parse_time(request["newest_at"]) < SETTLE:
            log(f"{rid} changed less than {SETTLE} ago; keeping it pending")
            continue
        if held(request, state["starts"], team):
            log(f"rate limit: keeping {rid} pending")
            continue
        at = state["pending"].index(request)
        started = {**request, "attempt": request["attempt"] + 1, "at": NOW.isoformat()}
        state["pending"].remove(request)
        state["started"].append(started)
        state["starts"].append({"time": NOW.isoformat(), "issue": request["issue"], "by": requester(request)})
        store.save()
        if not dispatch(started, store.token):
            state["started"].remove(started)
            state["pending"].insert(at, request)
            store.save()
            return  # the next run tries again


def held(request, starts, team):
    """Whether a limit keeps a request from starting now. team: the Team's logins, in lower case."""
    recent = [s for s in starts if pr.parse_time(s["time"]) > NOW - timedelta(hours=1)]
    by = requester(request)
    return (len(recent) >= MAX_STARTS_PER_HOUR
            or sum(s["issue"] == request["issue"] for s in recent) >= MAX_STARTS_PER_ISSUE_PER_HOUR
            or by not in team and sum(s["by"] == by for s in recent) >= MAX_STARTS_PER_REQUESTER_PER_HOUR)


def dispatch(request, token):
    """Dispatch support.yml for a started request. False when GitHub answered with an error; True also when the call was cut off and
    may have landed."""
    rid = request["request_id"]
    if DRY:
        log(f"[dry run] would start {rid} attempt {request['attempt']}")
        return True
    # A lost run is started once more, and that is the last attempt
    told = {k: request[k] for k in TOLD}
    told["comments"] = sorted(told["comments"], key=lambda c: c["id"])[-MAX_COMMENTS:]
    inputs = {"issue": str(request["issue"]), "request_id": rid, "attempt": str(request["attempt"]),
              "last": "true" if request["attempt"] > 1 else "false",
              "request": base64.b64encode(json.dumps(told).encode()).decode()}
    path = f"repos/{os.environ['GITHUB_REPOSITORY']}/actions/workflows/{WORKFLOW}/dispatches"
    try:
        found = pr.api("POST", path, token, {"ref": "main", "inputs": inputs}) is not None
    except Exception as err:
        log(f"warning: starting {rid} failed: {err}")
        return not isinstance(err.__cause__, urllib.error.HTTPError)
    log(f"started {rid} attempt {request['attempt']}" if found else f"warning: starting {rid} failed: {path} not found")
    return found


def command_of(comment, team):
    """`stop` or `start` when a Team member's comment is that command, else None."""
    if login_of(comment) not in team:
        return None
    name = pr.find_command(comment.get("body") or "")
    return name if name in ("stop", "start") else None


def support_since():
    """SUPPORT_SINCE: issues opened after it are answered before anyone comments. None, logged, when it isn't a time with its zone."""
    try:
        found = pr.parse_time(os.environ.get("SUPPORT_SINCE") or "")
    except ValueError:
        found = None
    if found is None or found.tzinfo is None:
        log(NO_SINCE)
        return None
    return found


def editor_of(number, token):
    """The login of whoever last edited an issue's body, in lower case, or None."""
    found = pr.api("POST", "graphql", token, {"query": EDITOR, "variables": {"number": number}})
    if (found or {}).get("errors"):
        raise RuntimeError(f"the editor of support#{number} can't be read")
    editor = ((((found or {}).get("data") or {}).get("repository") or {}).get("issue") or {}).get("editor")
    return editor["login"].lower() if editor else None


def login_of(comment):
    return comment["user"]["login"].lower()


def role(login, reporter, team, leads):
    found = pr.role_of(login, reporter, team, leads)
    return "reporter" if found == "author" else found


def requester(request):
    """Who a request counts against, in lower case: whoever asked, else the reporter."""
    return (request["requested_by"] or request["reporter"]).lower()



if __name__ == "__main__":
    main()
