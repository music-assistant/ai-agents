#!/usr/bin/env python3
"""Decide whether the hourly triage run has anything to do, and wake the pr-review routine only if it has.

Mirrors "Which PRs to review" and "Reporter replies on team PRs" in TRIAGE.md, against state.json on main:
a quiet hour then costs no Claude session at all. Once a day the routine runs anyway, for the SLA flags,
the auto approved column and pruning.

With PUSHES_BY and REVIEWS_BY both `github`, the gate also reviews new heads on Actions: it starts review.yml with action `push`
for each, follows it through its retries for 24 hours, keeps those PRs from the routine while a push is in flight, and hands
them back afterwards. A `bot-push` event wakes it for that alone: only the schedule or a person wakes the routine.

Environment:
  BOT_TOKEN            reads the monitored repositories (Bot-MArley's token)
  STATE_TOKEN          reads and writes ai-agents (state.json on main, poller.json, gate.json on gate-state), starts review.yml
  EVENT                what started the run; only schedule or workflow_dispatch may wake the routine
  PUSHES_BY, REVIEWS_BY  `github` both: pushes are reviewed on Actions
  TRIAGE_BY            `github`: Actions takes the hourly actions, so the routine is told not to, and each PR's news counts from its
                       latest push, refresh or wake-up; `shadow`: the routine takes them
  DASHBOARD_BY         `github`, with TRIAGE_BY github: the dashboard writes state.json on main, so the routine is never woken, and the
                       alarm is raised when state.json hasn't been saved for STALE_AFTER
  GITHUB_REPOSITORY    music-assistant/ai-agents
  TRIAGE_FIRE_URL      the pr-review routine's API trigger URL (without it, nothing is fired: a dry run)
  TRIAGE_FIRE_TOKEN    its token
  ALARM_WEBHOOK_URL    optional Discord webhook, also told when the triage run stops saving its state
  DRY_RUN=1            print what would happen, change nothing
  CONTRIBUTION_CHECKS  `live`: a newcomer's PR that doesn't show its change is needed gets no review yet (contribution.py);
                       `dry-run`: each scheduled run only logs which
  CONTRIBUTION_CHECK_REPOS  the repositories that covers, such as `server,frontend`
  FORCE=1              fire even if nothing changed
  REFRESH              PRs to refresh now though they have no news, such as "server#8449 mobile-app#1548"; refreshes post nothing
"""

import base64
import json
import os
import re
import sys
import urllib.error
import urllib.request
import uuid
from datetime import datetime, timedelta, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import contribution  # noqa: E402
import poll_replies  # noqa: E402
import push_requests as pushes  # noqa: E402
import refresh_requests as refreshes  # noqa: E402
import requests_state as rules  # noqa: E402
import responses  # noqa: E402
import review_results  # noqa: E402
from poll_replies import BOT_ID, ORG, REPOS, api, notify, paged, parse_time, pushes_by, team_list, triage_by  # noqa: E402

NOW = datetime.now(timezone.utc)
DRY = os.environ.get("DRY_RUN") == "1"
DAILY = timedelta(hours=24)
RUN_GRACE = timedelta(minutes=75)  # a fired run that hasn't saved state yet is still going
ALARM_AFTER = 2  # wake-ups in a row that never led to a saved state before the gate raises the alarm
STALE_AFTER = timedelta(hours=3)  # while the dashboard owns main: how old its state.json may get before the gate raises the alarm
DASHBOARD_STOPPED = ("Bot-MArley's dashboard has saved nothing since {time}: check the latest Dashboard runs. This closes on its own once a "
                     "run saves again.")
TRIAGE_BACK = "Bot-MArley's triage run is back: a run saved its state at {time}."
DASHBOARD_BACK = "Bot-MArley's dashboard is back: a run saved its state at {time}."
NUMBER = re.compile(r"(\d+)\s*$")
GATE_BRANCH, GATE_PATH = "gate-state", "gate.json"
WRITE_PREFIX = "bot-write/"  # write_main's short-lived branches
PUSH_KEYS = {"pushes": dict, "starts": list, "ended": list, "cutoffs": dict, "attempts": list,  # the pushes' state, kept across wake-ups
             "given_up": dict}  # {key: head}: no push of it starts again until the PR's head moves or it closes
REFRESH_KEYS = ("refreshes", "refreshes_ended")  # the refreshes' state, kept across wake-ups
CUTOFF_KEYS = ("handled", "since", "held")  # from the first github run on: the start of each PR's latest handled run, the fallback,
# and the reasons only the routine answers that a start's new cutoff left out, kept until a wake-up hands them to it
REVIEW_RETRIES = ("retry incomplete review", "gpt review failed", "sage review failed", "no gpt review", "no sage review",
                  "retry failed post")  # state_reasons' retries of the routine's own review, of a head Actions has since taken
ROUTINE_ONLY = REVIEW_RETRIES + ("approve requested", "merge requested")  # what a refresh never answers
REPORTER_REPLIED = re.compile(r"^reporter replied on support#\d+$")
ADOPT_PER_RUN = 15
GAVE_UP_PUSH = "Bot-MArley couldn't finish these reviews on Actions within 24 hours:"
BUILD_JOB = "Build the dashboard"  # the job of dashboard.yml that takes the hourly actions

PRS_QUERY = """
query($owner: String!, $name: String!, $cursor: String) {
  repository(owner: $owner, name: $name) {
    pullRequests(states: OPEN, first: 50, after: $cursor) {
      pageInfo { hasNextPage endCursor }
      nodes {
        number title body isDraft headRefOid createdAt lastEditedAt
        author { __typename login }
        labels(first: 30) { nodes { name } }
        commits(last: 20) { nodes { commit { oid messageHeadline parents { totalCount } } } }
        editor { __typename login }
        comments(last: 30) { nodes { createdAt author { __typename login } } }
        reviews(last: 30) { nodes { submittedAt author { __typename login } } }
        timelineItems(last: 20, itemTypes: [RENAMED_TITLE_EVENT, LABELED_EVENT, UNLABELED_EVENT,
                                            READY_FOR_REVIEW_EVENT, REOPENED_EVENT]) {
          nodes { __typename ... on RenamedTitleEvent { createdAt actor { __typename login } }
                  ... on LabeledEvent { createdAt actor { __typename login } }
                  ... on UnlabeledEvent { createdAt actor { __typename login } }
                  ... on ReadyForReviewEvent { createdAt actor { __typename login } }
                  ... on ReopenedEvent { createdAt actor { __typename login } } }
        }
      }
    }
  }
}
"""


def log(msg):
    print(msg, flush=True)


def is_person(actor):
    """A person, not a bot: GraphQL shows bots as __typename Bot, without the [bot] suffix."""
    if not actor:
        return False
    login = (actor.get("login") or "").lower()
    return actor.get("__typename") != "Bot" and login != "bot-marley" and not login.endswith("[bot]")


def after(value, since):
    return bool(value) and parse_time(value) > since


def graphql(token, query, variables):
    out = api("POST", "graphql", token, {"query": query, "variables": variables})
    if out.get("errors"):
        raise RuntimeError(f"GraphQL: {json.dumps(out['errors'])[:300]}")
    return out["data"]


def open_prs(repo, token):
    cursor = None
    while True:
        page = graphql(token, PRS_QUERY, {"owner": ORG, "name": repo, "cursor": cursor})["repository"]["pullRequests"]
        yield from page["nodes"]
        if not page["pageInfo"]["hasNextPage"]:
            return
        cursor = page["pageInfo"]["endCursor"]


def numbers(values):
    found = []
    for value in values or []:
        m = NUMBER.search(str(value))
        if m:
            found.append(int(m.group(1)))
    return found


def activity_reasons(pr, since):
    """Why a PR's own activity since the last run needs a look: new people activity, not bots."""
    reasons = []
    if any(after(c["createdAt"], since) and is_person(c["author"]) for c in pr["comments"]["nodes"]):
        reasons.append("new comment")
    if any(after(r["submittedAt"], since) and is_person(r["author"]) for r in pr["reviews"]["nodes"]):
        reasons.append("new review")
    if any(after(e.get("createdAt"), since) and is_person(e.get("actor")) for e in pr["timelineItems"]["nodes"]):
        reasons.append("title, labels or draft state changed")
    if after(pr.get("lastEditedAt"), since) and is_person(pr.get("editor")):
        reasons.append("description edited")
    return reasons


def state_reasons(key, pr, entry):
    """Why the recorded state says this PR needs another look, whatever happened on GitHub."""
    if entry is None or entry.get("closed"):
        return ["not reviewed yet"]
    head = pr["headRefOid"]
    reasons = []
    if entry.get("reviewed_head_sha") != head:
        reasons.append("base branch merged in" if only_base_merges(pr, entry.get("reviewed_head_sha")) else "new commit")
    if entry.get("review_incomplete") and entry.get("incomplete_retry_head") != head:
        reasons.append("retry incomplete review")
    for model in ("gpt", "sage"):
        result = entry.get(model)
        if isinstance(result, dict) and result.get("status") not in (None, "ok"):
            reasons.append(f"{model} review {result.get('status')}")
        if entry.get(f"no_{model}_review"):
            reasons.append(f"no {model} review")
    failed = entry.get("post_failed")
    if isinstance(failed, dict) and failed.get("head") in (None, head) and (failed.get("attempts") or 0) < 3:
        reasons.append("retry failed post")
    return reasons


def only_base_merges(pr, reviewed):
    """True when every commit after the reviewed head merges the base branch in, so the PR's own diff may be unchanged."""
    commits = [n["commit"] for n in (pr.get("commits") or {}).get("nodes", [])]
    oids = [c["oid"] for c in commits]
    if not reviewed or reviewed not in oids:
        return False
    newer = commits[oids.index(reviewed) + 1:]
    return bool(newer) and all(c["parents"]["totalCount"] > 1 and c["messageHeadline"].startswith(
        ("Merge branch", "Merge remote-tracking branch")) for c in newer)


def request_reasons(key, head, poller, entry, since):
    reasons = []
    for kind in ("approve", "merge"):
        record = poller.get(f"{kind}_requests", {}).get(key)
        if not record or record.get("head_sha") != head:
            continue
        handled = (entry or {}).get(f"{kind}_request") or {}
        if after(record.get("time"), since) or (kind == "merge" and handled.get("head") != head):
            reasons.append(f"{kind} requested")
    board = poller.get("board_requests", {}).get(key)
    if board and after(board.get("time"), since):
        reasons.append("board item requested")
    link = poller.get("link_requests", {}).get(key)
    if link and after(link.get("time"), since):
        reasons.append("board link requested")
    return reasons


def backlog_reasons(entry, token, team, since):
    entry = entry or {}
    for number in numbers(entry.get("backlog_links") or entry.get("backlog")):  # the dashboard's name for them
        issue = api("GET", f"repos/{ORG}/backlog/issues/{number}", token)
        if not issue or not after(issue.get("updated_at"), since):
            continue
        comments = list(paged(f"repos/{ORG}/backlog/issues/{number}/comments?since={since:%Y-%m-%dT%H:%M:%SZ}", token))
        if any((c["user"] or {}).get("login", "").lower() in team for c in comments) or not comments:
            return [f"backlog#{number} changed"]
    return []


def reporter_reasons(pr, entry, token, since):
    author = ((pr.get("author") or {}).get("login") or "").lower()
    for number in numbers((entry or {}).get("support_issues")):
        comments = paged(f"repos/{ORG}/support/issues/{number}/comments?since={since:%Y-%m-%dT%H:%M:%SZ}", token)
        for c in comments:
            login = ((c.get("user") or {}).get("login") or "").lower()
            user = c.get("user") or {}
            if (after(c["created_at"], since) and login != author and user.get("id") != BOT_ID
                    and user.get("type") != "Bot" and not login.endswith("[bot]")):
                return [f"reporter replied on support#{number}"]
    return []


def read_text(repo, path, ref, token):
    """(text, sha) of a file on a branch; (None, None) when it isn't there."""
    meta = api("GET", f"repos/{repo}/contents/{path}?ref={ref}", token)
    if not meta:
        return None, None
    raw = meta["content"] and base64.b64decode(meta["content"])
    if not raw:  # files over 1 MB come back without content
        raw = api("GET", f"repos/{repo}/contents/{path}?ref={ref}", token,
                  accept="application/vnd.github.raw", raw=True).encode()
    return raw.decode(), meta["sha"]


def read_json(repo, path, ref, token):
    text, sha = read_text(repo, path, ref, token)
    return (None, None) if text is None else (json.loads(text), sha)


def find_work(state, poller, bot_token, team, since_of=None, nodes=None):
    """(work, heads): the reasons of each open PR that needs a look, and {key: {"head", "draft"}} of every open PR.
    since_of(key): the time from which a PR's activity counts; last_run_at without it. nodes: a dict that takes each PR as read."""
    last_run = parse_time(state["last_run_at"])
    since_of = since_of or (lambda key: last_run)
    prs = state.get("prs", {})
    work, heads = {}, {}
    for repo in REPOS:
        for pr in open_prs(repo, bot_token):
            key = f"{repo}#{pr['number']}"
            if nodes is not None:
                nodes[key] = pr
            heads[key] = {"head": pr["headRefOid"], "draft": pr["isDraft"]}
            entry, since = prs.get(key), since_of(key)
            reasons = []
            if not pr["isDraft"]:
                reasons += state_reasons(key, pr, entry)
                reasons += activity_reasons(pr, since)
                reasons += request_reasons(key, pr["headRefOid"], poller, entry, since)
                reasons += backlog_reasons(entry, bot_token, team, since)
            if ((pr.get("author") or {}).get("login") or "").lower() in team:
                reasons += reporter_reasons(pr, entry, bot_token, since)
            if reasons:
                work[key] = sorted(set(reasons))
    return work, heads


def fire(payload):
    url, token = os.environ.get("TRIAGE_FIRE_URL"), os.environ.get("TRIAGE_FIRE_TOKEN")
    if DRY or not url or not token:
        log(f"[dry run] would wake the triage run: {json.dumps(payload)[:2000]}")
        return False
    req = urllib.request.Request(url, method="POST", data=json.dumps({"text": json.dumps(payload)}).encode(), headers={
        "Authorization": f"Bearer {token}",
        "anthropic-beta": "experimental-cc-routine-2026-04-01",
        "anthropic-version": "2023-06-01",
        "Content-Type": "application/json",
    })
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            log(f"woke the triage run: {resp.read()[:200]!r}")
        return True
    except urllib.error.HTTPError as err:
        log(f"warning: waking the triage run failed: {err.code} {err.read()[:300]!r}")
    except (urllib.error.URLError, TimeoutError) as err:
        log(f"warning: waking the triage run failed: {err}")
    return False


def dashboard_running(triage_repo, token):
    """Whether the build job of a dashboard.yml run in progress, which may still be taking the hourly actions, hasn't finished; False
    when that can't be read. The run's other jobs act on nothing."""
    try:
        runs = api("GET", f"repos/{triage_repo}/actions/workflows/dashboard.yml/runs?status=in_progress&per_page=1", token)
        run = next(iter((runs or {}).get("workflow_runs") or []), None)
        jobs = api("GET", f"repos/{triage_repo}/actions/runs/{run['id']}/jobs", token) if run else None
    except Exception as err:
        log(f"warning: couldn't list the dashboard's runs: {type(err).__name__}")
        return False
    return any(job.get("name") == BUILD_JOB and job.get("status") != "completed" for job in (jobs or {}).get("jobs") or [])


def ensure_branch(repo, token, branch):
    """Make the branch from main's head, with main's files, if it isn't there; returns whether it was made."""
    if api("GET", f"repos/{repo}/branches/{branch}", token):
        return False
    main = api("GET", f"repos/{repo}/git/ref/heads/main", token)["object"]["sha"]
    api("POST", f"repos/{repo}/git/refs", token, {"ref": f"refs/heads/{branch}", "sha": main})
    return True


def write_text(repo, token, branch, path, text, sha, message):
    """PUT a file on a branch, first made from main if it isn't there; returns the file's new sha. sha is the file's, None for a new one."""
    if not sha:
        ensure_branch(repo, token, branch)
    body = {"message": message, "branch": branch, "content": base64.b64encode(text.encode()).decode()}
    if sha:
        body["sha"] = sha
    return ((api("PUT", f"repos/{repo}/contents/{path}", token, body) or {}).get("content") or {}).get("sha")



def write_main(repo, token, files, message):
    """Write files on main through a pull request merged at once, since main's ruleset refuses a direct push. files: {path: (text,
    sha)}, sha being main's for the file when it was read (None for a new file), so a file main has changed since fails the write."""
    branch = f"{WRITE_PREFIX}{uuid.uuid4().hex[:12]}"
    head = api("GET", f"repos/{repo}/git/ref/heads/main", token)["object"]["sha"]
    api("POST", f"repos/{repo}/git/refs", token, {"ref": f"refs/heads/{branch}", "sha": head})
    try:
        for path, (text, sha) in files.items():
            body = {"message": message, "branch": branch, "content": base64.b64encode(text.encode()).decode(), **({"sha": sha} if sha else {})}
            commit = api("PUT", f"repos/{repo}/contents/{path}", token, body)["commit"]["sha"]
        pull = api("POST", f"repos/{repo}/pulls", token, {"title": message, "head": branch, "base": "main"})
        api("PUT", f"repos/{repo}/pulls/{pull['number']}/merge", token, {"merge_method": "squash", "sha": commit})
    finally:
        try:
            api("DELETE", f"repos/{repo}/git/refs/heads/{branch}", token)
        except Exception as err:
            print(f"warning: couldn't delete the branch {branch}: {type(err).__name__}")

def save_gate(repo, token, gate, sha):
    """Save gate.json; returns its new sha."""
    if DRY:
        return sha
    return write_text(repo, token, GATE_BRANCH, GATE_PATH, json.dumps(gate, indent=1), sha, "Update gate state")


def missed(gate, last_run):
    """True when the last run the gate woke never saved its state."""
    return bool(gate.get("fired_at")) and parse_time(gate["fired_at"]) > last_run


def after_wake(gate, last_run, woke, prs, daily, actions="routine"):
    """The gate state after a wake-up attempt. A failed wake-up, or one after a run that never saved its state,
    adds to `misses`; anything else resets it. actions: who the payload said acts, kept with fired_at for dashboard_build.may_act."""
    new = {key: value for key, value in gate.items()
           if key.startswith("alarm_") or key in PUSH_KEYS or key in REFRESH_KEYS or key in CUTOFF_KEYS}
    new.update({"fired_at": NOW.isoformat() if woke else gate.get("fired_at"),
                "fired_actions": actions if woke else gate.get("fired_actions"), "prs": prs, "daily": daily,
                "misses": gate.get("misses", 0) + 1 if missed(gate, last_run) or not woke else 0})
    return new


def raise_alarm(repo, token, gate, last_run, text=None, title="Bot-MArley's triage run has stopped"):
    text = text or (f"Bot-MArley's triage run has saved nothing since {last_run.isoformat()}: the last {gate['misses']} "
                    "wake-ups never led to a saved state. Most likely the Claude account behind the routines is out of "
                    "usage, and the responder has stopped too; otherwise the routine itself is failing, so check its "
                    "latest session. This closes on its own once a run saves its state again.")
    log("alarm: " + text)
    gate.update({"alarm_at": NOW.isoformat(), "alarm_last_run": last_run.isoformat(), "alarm_issue": None})
    if DRY:
        return
    try:
        issue = api("POST", f"repos/{repo}/issues", token, {"title": title, "body": text})
        gate["alarm_issue"] = issue["number"]
        text += f"\nhttps://github.com/{repo}/issues/{issue['number']}"
    except RuntimeError as err:
        log(f"warning: couldn't open the alarm issue: {err}")
    notify(text)


def stale_dashboard(gate, last_run):
    """While the dashboard owns main: the alarm's text when its state.json is older than STALE_AFTER and no alarm is open, else None."""
    if "alarm_at" in gate or NOW - last_run <= STALE_AFTER:
        return None
    return DASHBOARD_STOPPED.format(time=last_run.isoformat())


def clear_alarm(repo, token, gate, last_run, back=TRIAGE_BACK):
    """Close the alarm once a run has saved its state again, saying `back`. Returns whether the gate state changed."""
    if "alarm_at" not in gate or last_run <= parse_time(gate["alarm_last_run"]):
        return False
    text = back.format(time=last_run.isoformat())
    log(text)
    if not DRY and gate.get("alarm_issue"):
        try:
            api("POST", f"repos/{repo}/issues/{gate['alarm_issue']}/comments", token, {"body": text})
            api("PATCH", f"repos/{repo}/issues/{gate['alarm_issue']}", token, {"state": "closed", "state_reason": "completed"})
        except RuntimeError as err:
            log(f"warning: couldn't close the alarm issue: {err}")
    notify(text)
    for key in ("alarm_at", "alarm_last_run", "alarm_issue"):
        gate.pop(key, None)
    gate["misses"] = 0
    return True


def pr_url(request):
    return f"https://github.com/{ORG}/{request['repo']}/pull/{request['pr']}"


def handled_since(gate, key):
    """In github mode, the time from which a PR's news counts: the start of its latest push, refresh or wake-up of the routine, or else
    `since`."""
    return parse_time(gate["handled"].get(key) or gate["since"])


def mark_handled(gate, key, when):
    """Move the PR's cutoff to when; nothing before the first github run, which starts keeping them."""
    if "handled" in gate:
        gate["handled"][key] = when.isoformat()


def live_reasons(reasons):
    """The reasons a refresh can answer in github mode: none of those only the routine answered, and no new head, since a refresh
    is only for a head Actions has judged, which state.json may not have recorded yet."""
    return [r for r in reasons if r not in ROUTINE_ONLY + pushes.PUSH_REASONS and not REPORTER_REPLIED.match(r)]


def routine_only(reasons):
    """The reasons only the routine answers."""
    return [r for r in reasons if r in ROUTINE_ONLY or REPORTER_REPLIED.match(r)]


def mark_started(gate, key, when, routine_reasons):
    """A push or refresh of the PR starts: move its cutoff, and keep the PR's reasons only the routine answers, which the new cutoff
    may leave out, in `held` until a wake-up hands them to the routine."""
    if "handled" not in gate:
        return
    mark_handled(gate, key, when)
    if routine_reasons:
        held = gate.setdefault("held", {})
        held[key] = sorted(set(held.get(key, [])) | set(routine_reasons))


def follow_pushes(gate, triage_repo, token, live):
    """End the started pushes that are finished, and make pending again those to start once more; with the switch off (not live)
    those end too, as they are. Each finished attempt goes into `attempts`, for the router. Returns the PRs given up on."""
    started = [(rid, r) for rid, r in gate["pushes"].items() if r["status"] == "started"]
    if not started:
        return []
    try:
        # Before any entry is read, so the entry of a run listed as ended is final
        runs = poll_replies.list_runs(token, "review.yml")
    except Exception as err:
        log(f"warning: couldn't list the runs of review.yml: {err}")
        runs = None
    gave_up = []
    for rid, request in started:
        entry, step = None, "wait"
        too_old = parse_time(request["started_at"]) < NOW - poll_replies.PENDING_TTL
        if runs is not None or too_old:
            try:
                entry = responses.find(responses.read(api, triage_repo, request["repo"], request["pr"], token), rid)
                run = "queued" if runs is None else poll_replies.run_of(rid, request["attempt"], runs, poll_replies.TITLES["review.yml"])
                if run is None and poll_replies.beyond_listing(request, runs):
                    run = "queued"  # not known to be gone; the 24-hour rule ends it
                step = pushes.step(request, entry, run, NOW)
            except Exception as err:
                log(f"warning: couldn't look at {rid}: {err}")
                runs = None  # the rest waits for the next run
        if step == "wait":
            if not too_old:
                continue
            step = "give-up"
        pushes.attempted(gate, request, entry, NOW)
        outcome = rules.current_outcome(request, entry)
        if outcome:  # a lost run leaves the judge of the attempt before
            request["judge"] = entry.get("judge")
        judge = request.get("judge")
        if step == "again" and live:
            if retry_at := rules.failure_step(request, NOW)[1]:
                request["retry_at"] = retry_at.isoformat()
            request["tries"] += 1
            request["status"] = "pending"
            log(f"{rid} is to start again")
            continue
        if step == "give-up":
            outcome = "gave-up"
            gave_up.append(pr_url(request))
            gate["given_up"][rules.pr_of(request)] = request["head_sha"]
        pushes.end(gate, rid, outcome, judge, NOW)
        log(f"{rid} ended: {outcome or 'no answer'}")
    return gave_up


def start_pushes(gate, work, heads, state, token, save, untold, judged=None):
    """Drop the pending pushes of PRs that closed, became drafts or moved on, ask for a push of each new head that state.json
    hasn't reviewed and Actions hasn't given up on, and with judged (see adopt) of the routine's heads too, give up on those pending for 24 hours (into untold, for
    Discord), and start the pending ones within the pace: first attempts before retries, each oldest first. Each is saved as started
    before its dispatch, with its PR's cutoff (mark_started)."""
    def current(request):
        pr = heads.get(rules.pr_of(request))
        return bool(pr) and not pr["draft"] and pr["head"] == request["head_sha"]

    for rid in pushes.drop_pending(gate, current):
        log(f"dropping {rid}: its PR closed, is a draft or has another head")
    reviewed = state.get("prs", {})
    for key, reasons in sorted(work.items()):
        pr = heads[key]
        if (pr["draft"] or not set(reasons) & set(pushes.PUSH_REASONS) or (reviewed.get(key) or {}).get("reviewed_head_sha") == pr["head"]
                or gate["given_up"].get(key) == pr["head"]):
            continue
        repo, number = key.split("#")
        if rid := pushes.want(gate, repo, int(number), pr["head"], NOW):
            log(f"queued {rid}")
    for rid in adopt(gate, heads, state, judged, NOW) if judged else []:
        log(f"queued {rid}: the routine reviewed its head")
    for rid, request in list(gate["pushes"].items()):
        if request["status"] == "pending" and parse_time(request["queued_at"]) < NOW - poll_replies.PENDING_TTL:
            pushes.end(gate, rid, "gave-up", request.get("judge"), NOW)
            gate["given_up"][rules.pr_of(request)] = request["head_sha"]
            untold.append(pr_url(request))
            log(f"{rid} ended: gave-up (pending for 24 hours)")
    save(gate)
    pending = sorted(((rid, r) for rid, r in gate["pushes"].items() if r["status"] == "pending"),
                     key=lambda item: (rules.is_retry(item[1]), parse_time(item[1]["queued_at"])))
    refused = 0  # in a row
    for rid, request in pending:
        if refused == poll_replies.MAX_REFUSALS:
            break  # the next run tries the rest
        if pushes.held(request, gate, NOW):
            log(f"rate limit: keeping {rid} pending")
            continue
        # A run that dies from here on leaves a started push without a run, which the next runs see
        request.update(status="started", attempt=request["attempt"] + 1, started_at=NOW.isoformat())
        request.pop("retry_at", None)
        gate["starts"].append({"key": rules.pr_of(request), "time": NOW.isoformat(), "retry": rules.is_retry(request)})
        mark_started(gate, rules.pr_of(request), NOW, routine_only(work.get(rules.pr_of(request), ())))
        save(gate)
        if poll_replies.start(request, False, token):
            refused = 0
        else:
            refused += 1
            request["status"] = "pending"
            save(gate)


def adopt(gate, heads, state, judged, now):
    """Queue a push of each open, non-draft PR's head that state.json reviewed (the routine's), that has no push in any state, wasn't
    given up on, and has no ok judge on Actions (judged(key, head), asked last): at most ADOPT_PER_RUN, and none while any push is
    pending, so that new heads never wait behind them. Returns the IDs."""
    if any(r["status"] == "pending" for r in gate["pushes"].values()):
        return []
    reviewed, queued = state.get("prs", {}), []
    known = {(rules.pr_of(r), r["head_sha"]) for r in (*gate["pushes"].values(), *(e["request"] for e in gate["ended"]))}
    known |= set(gate["given_up"].items())
    for key, pr in sorted(heads.items()):
        if len(queued) == ADOPT_PER_RUN:
            break
        if pr["draft"] or (reviewed.get(key) or {}).get("reviewed_head_sha") != pr["head"] or (key, pr["head"]) in known:
            continue
        if not judged(key, pr["head"]):
            repo, number = key.split("#")
            queued.append(pushes.want(gate, repo, int(number), pr["head"], now))
    return queued


def judge_saved(triage_repo, token):
    """refresh_requests.want's judge_saved: whether gpt-results holds an ok judge of the PR's head; False when it can't be read."""
    def saved(key, head):
        repo, number = key.split("#")
        try:
            found, _ = read_json(triage_repo, review_results.result_path(repo, int(number), head, "judge"), review_results.BRANCH, token)
        except Exception as err:
            log(f"warning: couldn't read the saved judge of {key}: {type(err).__name__}")
            return False
        return isinstance(found, dict) and found.get("status") == "ok" and found.get("head_sha") == head
    return saved


def asked_refreshes(text):
    """The PRs named in REFRESH, such as "server#8449 mobile-app#1548", for a refresh someone started the gate for; anything else is
    logged and left out."""
    asked = set()
    for name in re.split(r"[\s,]+", text or ""):
        if re.fullmatch(r"[a-z0-9-]+#[1-9]\d*", name) and name.split("#")[0] in REPOS:
            asked.add(name)
        elif name:
            log(f"ignoring {name!r}: not a PR such as server#123")
    return asked


def run_refreshes(gate, work, heads, triage_repo, token, save, since_of, routine_reasons=None, asked=frozenset()):
    """Follow the started refreshes, drop and queue the pending ones for the PRs whose only news is talk, labels or a backlog edit, and
    start those within the caps: after the pushes, which take the running slots first. A refresh never touches the routine's work.
    routine_reasons: {key: the reasons only the routine answers}, for mark_started. asked: the PRs someone started the gate to refresh."""
    refreshes.prune(gate, NOW)
    if any(r["status"] == "started" for r in gate.get("refreshes", {}).values()):
        try:
            runs = poll_replies.list_runs(token, "review.yml")
        except Exception as err:
            log(f"warning: couldn't list the runs of review.yml: {err}")
            runs = None
        before = set(gate["refreshes"])
        refreshes.follow(gate, runs, lambda r: responses.read(api, triage_repo, r["repo"], r["pr"], token), NOW)
        for rid in sorted(before - set(gate["refreshes"])):
            ended = gate["refreshes_ended"][rid]
            log(f"{rid} ended: {ended['outcome']}")
            # One that judged nothing again gives its news back, unless something else started on the PR since
            key = rules.pr_of(ended)
            if (since := refreshes.give_back(gate, rid)) and gate.get("handled", {}).get(key) == ended["started_at"]:
                gate["handled"][key] = since
    drafts = {key for key, pr in heads.items() if pr["draft"]}
    for rid in refreshes.want(gate, work, {key: pr["head"] for key, pr in heads.items()}, drafts, NOW, since_of, judge_saved(triage_repo, token),
                              asked):
        log(f"queued {rid}")
    save(gate)
    refused = 0  # in a row
    for rid in refreshes.start_order(gate, NOW):
        if refused == poll_replies.MAX_REFUSALS:
            break  # the next run tries the rest
        request = gate["refreshes"][rid]
        request.update(status="started", started_at=NOW.isoformat())
        mark_started(gate, rules.pr_of(request), NOW, (routine_reasons or {}).get(rules.pr_of(request)))
        save(gate)  # before the dispatch, so that a run that dies leaves a started refresh the next runs see
        if poll_replies.start(request, False, token):
            refused = 0
        else:
            refused += 1
            request.update(status="pending", started_at=None)
            save(gate)


def check_contributions(gate, nodes, state, poller, team, triage_repo, bot_token, state_token):
    """Judge the newcomers' PRs (contribution.py) and return those whose review waits. Whatever fails here holds nothing new."""
    mode, scheduled = contribution.mode(), os.environ.get("EVENT") == "schedule"
    if mode == "off" or mode == "dry-run" and not scheduled:
        gate.pop("contribution", None)
        return set()
    nodes = {key: node for key, node in nodes.items() if key.split("#")[0] in contribution.repos()}
    released = {key for key, entry in state.get("prs", {}).items() if entry.get("reviewed_head_sha")}
    released |= {rules.pr_of(r) for r in (poller.get("requests") or {}).values()
                 if r["action"] in ("review", "review_again") and r["requested_by"].lower() in team}

    def reviewed(key):
        repo, number = key.split("#")
        return any(e.get("action") in ("review", "review_again") and e.get("outcome") == "done"
                   for e in responses.read(api, triage_repo, repo, int(number), state_token))

    store = gate.setdefault("contribution", {}) if mode == "live" else {}
    if mode == "live":  # each repository counts from its own start
        store["since"] = {repo: store.get("since", {}).get(repo, NOW.isoformat()) for repo in contribution.repos()}
    contribution.update(store, nodes, team, released if mode == "live" else set(), reviewed, NOW, scheduled, bot_token)
    if mode == "dry-run":
        for key, record in store["prs"].items():
            if record["status"] != "known":
                log(f"[contribution dry run] {key}: {record['status']} ({record['kind']}, {record['reviews']} reviews)")
        gate.pop("contribution", None)
        return set()
    waiting = contribution.held(gate)
    if waiting:
        log(f"no review yet, contribution check: {', '.join(sorted(waiting))}")
    return waiting


def routine_work(gate, work, heads, state, last_run, live, github=False):
    """The routine's share of the work: no PR with a push in flight, whose activity cutoff is kept instead, and, while live, a PR
    whose head a push ended on, or waits to start again on after posting (ended once a wake-up hands the PR back), and that
    state.json hasn't reviewed, with what came of it in place of the reasons that went to Actions and the retries of the routine's
    own review. With github, a push that waits after posting is in flight too: its hourly retry finishes the review."""
    if "pushes" not in gate:
        return work
    pushes.release(gate, [key for key in gate["cutoffs"] if key not in heads])  # closed PRs
    flying = {rules.pr_of(r) for r in gate["pushes"].values() if github or not pushes.reviewed_pending(r)}
    for key in sorted(flying & set(heads)):
        work.pop(key, None)
        pushes.keep_cutoff(gate, key, last_run)
    if not live:  # the routine's own rules see to a head that Actions reviewed
        return work
    reviewed = state.get("prs", {})
    for key, reasons in work.items():
        reason = pushes.handed_back(gate, key, heads[key]["head"])
        if reason and (reviewed.get(key) or {}).get("reviewed_head_sha") != heads[key]["head"]:
            work[key] = sorted({r for r in reasons if r not in pushes.PUSH_REASONS + REVIEW_RETRIES} | {reason})
    return work


def wake_routine(triage_repo, state_token, state, gate, work, last_run):
    """Wake the routine if there is work, or the daily run is due; returns the gate state after it."""
    daily = NOW - last_run >= DAILY
    log(f"last run {state['last_run_at']}; {len(work)} PR(s) need triage" + ("; daily run due" if daily else ""))
    for key, reasons in work.items():
        log(f"  {key}: {', '.join(reasons)}")
    if not work and not daily and os.environ.get("FORCE") != "1":
        log("nothing to do: not waking the triage run")
        return gate
    actions = "github" if triage_by() == "github" else "routine"
    # Back from github: a dashboard run that started before the switch may still be acting
    if actions == "routine" and gate.get("fired_actions") == "github" and dashboard_running(triage_repo, state_token):
        log("a dashboard run is in progress: not waking the triage run")
        return gate
    payload = {"since": state["last_run_at"], "daily": daily,
               "prs": [{"key": k, "reasons": r} for k, r in sorted(work.items())], "actions": actions}
    woke = fire(payload)
    if woke:
        # A PR with a push or a running refresh may have talk that neither answers yet: its cutoff stays, for a refresh after them
        busy = {rules.pr_of(r) for r in gate.get("pushes", {}).values()}
        busy |= {rules.pr_of(r) for r in gate.get("refreshes", {}).values() if r["status"] == "started"}
        for key in work:
            gate.get("held", {}).pop(key, None)
            if key not in busy:
                mark_handled(gate, key, NOW)
    if woke and "cutoffs" in gate:
        pushes.release(gate, work)
        for rid in pushes.end_handed_back(gate, work, NOW) if actions == "routine" else []:  # with github, the hourly retry goes on
            log(f"{rid} ended: incomplete (handed back to the routine as reviewed on Actions)")
    gate = after_wake(gate, last_run, woke, len(work), daily, actions)
    if gate["misses"]:
        log(f"{gate['misses']} wake-up(s) in a row without a saved state")
    if gate["misses"] >= ALARM_AFTER and "alarm_at" not in gate:
        raise_alarm(triage_repo, state_token, gate, last_run)
    return gate


def main():
    triage_repo = os.environ["GITHUB_REPOSITORY"]
    state_token, bot_token = os.environ["STATE_TOKEN"], os.environ["BOT_TOKEN"]
    state, _ = read_json(triage_repo, "state.json", "main", state_token)
    poller, _ = read_json(triage_repo, "poller.json", "poller-state", state_token)
    gate, gate_sha = read_json(triage_repo, GATE_PATH, GATE_BRANCH, state_token)
    gate = gate or {}
    last_run = parse_time(state["last_run_at"])
    last_fired = parse_time(gate["fired_at"]) if gate.get("fired_at") else None
    live = pushes_by() == "github" and poll_replies.reviews_by() == "github"
    github = triage_by() == "github"
    owns_main = github and poll_replies.dashboard_by() == "github"  # the dashboard writes state.json on main: the routine is never woken
    routine = os.environ.get("EVENT") in ("schedule", "workflow_dispatch") and not owns_main
    if owns_main:
        log("the dashboard writes state.json on main: not waking the triage run")
    refresh = live and (github or routine and triage_by() == "shadow")  # unlike routine, not held back by a routine run in progress
    if live or any(key in gate for key in PUSH_KEYS):
        for key, kind in PUSH_KEYS.items():
            gate.setdefault(key, kind())
        gate["starts"] = [s for s in gate["starts"] if parse_time(s["time"]) > NOW - 2 * pushes.PR_GAP]
    saved = {"sha": gate_sha, "text": json.dumps(gate, sort_keys=True)}
    untold = []  # the PRs given up on, told once the gate state that ends them is saved
    if github:
        gate.setdefault("since", state["last_run_at"])
        gate.setdefault("handled", {})

    def save(gate):
        text = json.dumps(gate, sort_keys=True)
        if text != saved["text"]:
            saved.update(sha=save_gate(triage_repo, state_token, gate, saved["sha"]), text=text)
        if untold:
            poll_replies.notify_list(GAVE_UP_PUSH, untold)
            untold.clear()

    clear_alarm(triage_repo, state_token, gate, last_run, DASHBOARD_BACK if owns_main else TRIAGE_BACK)
    if owns_main and (stale := stale_dashboard(gate, last_run)):
        raise_alarm(triage_repo, state_token, gate, last_run, stale, "Bot-MArley's dashboard has stopped")
    if "pushes" in gate:
        untold += follow_pushes(gate, triage_repo, state_token, live)
        if not live:  # started ones run to their end, but nothing starts again
            for rid in pushes.drop_pending(gate, lambda request: False):
                log(f"dropping {rid}: pushes aren't reviewed on Actions")
        try:
            save(gate)  # before Discord is told of a give-up, so that a later failure can't tell it twice
        except Exception as err:  # the routine's hourly wake-up never waits on the pushes; the end of the run saves again
            log(f"warning: couldn't save the pushes: {err}")
    if routine and last_fired and last_fired > last_run and NOW - last_fired < RUN_GRACE:
        log(f"a run fired at {gate['fired_at']} hasn't saved its state yet; not firing again")
        routine = False
    if live or routine:
        team = team_list(triage_repo, state_token)
        since_of = ((lambda key: handled_since(gate, key)) if github
                    else (lambda key: pushes.cutoff(gate, key, last_run)) if "cutoffs" in gate else None)
        nodes = {}
        work, heads = find_work(state, poller or {}, bot_token, team, since_of, nodes)
        for key, head in list(gate.get("given_up", {}).items()):  # the PR's head moved, or it closed
            if (heads.get(key) or {}).get("head") != head:
                del gate["given_up"][key]
        # A closed PR's cutoff stays as long as its ended refreshes do: if it opens again, they mustn't answer its news from then
        handled = gate.get("handled", {})
        for key in [key for key, at in handled.items() if key not in heads and parse_time(at) < NOW - refreshes.KEPT_FOR]:
            del handled[key]
        for key in [key for key in gate.get("held", {}) if key not in heads]:  # closed PRs
            del gate["held"][key]
        for key, reasons in gate.get("held", {}).items():
            work[key] = sorted(set(work.get(key, [])) | set(reasons))
        if live:
            waiting = set()
            try:
                waiting = check_contributions(gate, nodes, state, poller or {}, team, triage_repo, bot_token, state_token)
            except Exception as err:  # a review never waits on a check that broke
                log(f"warning: the contribution check failed: {type(err).__name__}: {err}")
            for rid in pushes.drop_pending(gate, lambda request: rules.pr_of(request) not in waiting):
                log(f"dropping {rid}: its PR waits for the contribution check")
            adopting = github and os.environ.get("EVENT") == "schedule"
            try:
                start_pushes(gate, {key: why for key, why in work.items() if key not in waiting}, heads, state, state_token, save, untold, judge_saved(triage_repo, state_token) if adopting else None)
            except Exception as err:  # the routine's hourly wake-up never waits on the pushes
                log(f"warning: starting pushes failed: {err}")
        if refresh:
            try:
                refreshable = {key: live_reasons(reasons) for key, reasons in work.items()} if github else work
                run_refreshes(gate, refreshable, heads, triage_repo, state_token, save, since_of or (lambda key: last_run),
                              {key: routine_only(reasons) for key, reasons in work.items()}, asked_refreshes(os.environ.get("REFRESH")))
            except Exception as err:  # the routine's hourly wake-up never waits on the refreshes
                log(f"warning: refreshing failed: {err}")
        if routine:
            gate = wake_routine(triage_repo, state_token, state, gate, routine_work(gate, work, heads, state, last_run, live, github), last_run)
    save(gate)


if __name__ == "__main__":
    main()
