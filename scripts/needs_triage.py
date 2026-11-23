#!/usr/bin/env python3
"""Decide whether the hourly triage run has anything to do, and wake the pr-review routine only if it has.

Mirrors "Which PRs to review" and "Reporter replies on team PRs" in TRIAGE.md, against state.json on main:
a quiet hour then costs no Claude session at all. Once a day the routine runs anyway, for the SLA flags,
the auto approved column and pruning.

Environment:
  BOT_TOKEN            reads the monitored repositories (Bot-MArley's token)
  STATE_TOKEN          reads and writes pr-triage (state.json on main, poller.json, gate.json on gate-state)
  GITHUB_REPOSITORY    music-assistant/pr-triage
  TRIAGE_FIRE_URL      the pr-review routine's API trigger URL (without it, nothing is fired: a dry run)
  TRIAGE_FIRE_TOKEN    its token
  ALARM_WEBHOOK_URL    optional Discord webhook, also told when the triage run stops saving its state
  DRY_RUN=1            print what would happen, change nothing
  FORCE=1              fire even if nothing changed
"""

import base64
import json
import os
import re
import sys
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from poll_replies import BOT_ID, ORG, REPOS, api, paged, parse_time, team_list  # noqa: E402

NOW = datetime.now(timezone.utc)
DRY = os.environ.get("DRY_RUN") == "1"
DAILY = timedelta(hours=24)
RUN_GRACE = timedelta(minutes=75)  # a fired run that hasn't saved state yet is still going
ALARM_AFTER = 2  # wake-ups in a row that never led to a saved state before the gate raises the alarm
NUMBER = re.compile(r"(\d+)\s*$")
GATE_BRANCH, GATE_PATH = "gate-state", "gate.json"

PRS_QUERY = """
query($owner: String!, $name: String!, $cursor: String) {
  repository(owner: $owner, name: $name) {
    pullRequests(states: OPEN, first: 50, after: $cursor) {
      pageInfo { hasNextPage endCursor }
      nodes {
        number title isDraft headRefOid lastEditedAt
        author { login }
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
    for number in numbers((entry or {}).get("backlog_links")):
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


def read_json(repo, path, ref, token):
    meta = api("GET", f"repos/{repo}/contents/{path}?ref={ref}", token)
    if not meta:
        return None, None
    raw = meta["content"] and base64.b64decode(meta["content"])
    if not raw:  # files over 1 MB come back without content
        raw = api("GET", f"repos/{repo}/contents/{path}?ref={ref}", token,
                  accept="application/vnd.github.raw", raw=True).encode()
    return json.loads(raw), meta["sha"]


def find_work(state, poller, bot_token, team):
    since = parse_time(state["last_run_at"])
    prs = state.get("prs", {})
    work = {}
    for repo in REPOS:
        for pr in open_prs(repo, bot_token):
            key = f"{repo}#{pr['number']}"
            entry = prs.get(key)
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
    return work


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


def save_gate(repo, token, gate, sha):
    if DRY:
        return
    if not sha and not api("GET", f"repos/{repo}/branches/{GATE_BRANCH}", token):
        main = api("GET", f"repos/{repo}/git/ref/heads/main", token)["object"]["sha"]
        api("POST", f"repos/{repo}/git/refs", token, {"ref": f"refs/heads/{GATE_BRANCH}", "sha": main})
    body = {"message": "Update gate state", "branch": GATE_BRANCH,
            "content": base64.b64encode(json.dumps(gate, indent=1).encode()).decode()}
    if sha:
        body["sha"] = sha
    api("PUT", f"repos/{repo}/contents/{GATE_PATH}", token, body)


def missed(gate, last_run):
    """True when the last run the gate woke never saved its state."""
    return bool(gate.get("fired_at")) and parse_time(gate["fired_at"]) > last_run


def after_wake(gate, last_run, woke, prs, daily):
    """The gate state after a wake-up attempt. A failed wake-up, or one after a run that never saved its state,
    adds to `misses`; anything else resets it."""
    new = {key: value for key, value in gate.items() if key.startswith("alarm_")}
    new.update({"fired_at": NOW.isoformat() if woke else gate.get("fired_at"), "prs": prs, "daily": daily,
                "misses": gate.get("misses", 0) + 1 if missed(gate, last_run) or not woke else 0})
    return new


def notify(text):
    url = os.environ.get("ALARM_WEBHOOK_URL")
    if DRY or not url:
        return
    req = urllib.request.Request(url, method="POST", data=json.dumps({"content": text[:1900]}).encode(),
                                 headers={"Content-Type": "application/json", "User-Agent": "pr-triage-gate"})
    try:
        urllib.request.urlopen(req, timeout=15).close()
    except (urllib.error.URLError, TimeoutError) as err:
        log(f"warning: the alarm webhook failed: {err}")


def raise_alarm(repo, token, gate, last_run):
    text = (f"Bot-MArley's triage run has saved nothing since {last_run.isoformat()}: the last {gate['misses']} "
            "wake-ups never led to a saved state. Most likely the Claude account behind the routines is out of "
            "usage, and the responder has stopped too; otherwise the routine itself is failing, so check its "
            "latest session. This closes on its own once a run saves its state again.")
    log("alarm: " + text)
    gate.update({"alarm_at": NOW.isoformat(), "alarm_last_run": last_run.isoformat(), "alarm_issue": None})
    if DRY:
        return
    try:
        issue = api("POST", f"repos/{repo}/issues", token, {"title": "Bot-MArley's triage run has stopped", "body": text})
        gate["alarm_issue"] = issue["number"]
        text += f"\nhttps://github.com/{repo}/issues/{issue['number']}"
    except RuntimeError as err:
        log(f"warning: couldn't open the alarm issue: {err}")
    notify(text)


def clear_alarm(repo, token, gate, last_run):
    """Close the alarm once a run has saved its state again. Returns whether the gate state changed."""
    if "alarm_at" not in gate or last_run <= parse_time(gate["alarm_last_run"]):
        return False
    text = f"Bot-MArley's triage run is back: a run saved its state at {last_run.isoformat()}."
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


def main():
    triage_repo = os.environ["GITHUB_REPOSITORY"]
    state_token, bot_token = os.environ["STATE_TOKEN"], os.environ["BOT_TOKEN"]
    state, _ = read_json(triage_repo, "state.json", "main", state_token)
    poller, _ = read_json(triage_repo, "poller.json", "poller-state", state_token)
    gate, gate_sha = read_json(triage_repo, GATE_PATH, GATE_BRANCH, state_token)
    gate = gate or {}
    last_run = parse_time(state["last_run_at"])
    last_fired = parse_time(gate["fired_at"]) if gate.get("fired_at") else None
    cleared = clear_alarm(triage_repo, state_token, gate, last_run)

    if last_fired and last_fired > last_run and NOW - last_fired < RUN_GRACE:
        log(f"a run fired at {gate['fired_at']} hasn't saved its state yet; not firing again")
        if cleared:
            save_gate(triage_repo, state_token, gate, gate_sha)
        return
    team = team_list(triage_repo, state_token)
    work = find_work(state, poller or {}, bot_token, team)
    daily = NOW - last_run >= DAILY
    log(f"last run {state['last_run_at']}; {len(work)} PR(s) need triage" + ("; daily run due" if daily else ""))
    for key, reasons in work.items():
        log(f"  {key}: {', '.join(reasons)}")
    if not work and not daily and os.environ.get("FORCE") != "1":
        log("nothing to do: not waking the triage run")
        if cleared:
            save_gate(triage_repo, state_token, gate, gate_sha)
        return
    payload = {"since": state["last_run_at"], "daily": daily,
               "prs": [{"key": k, "reasons": r} for k, r in sorted(work.items())]}
    gate = after_wake(gate, last_run, fire(payload), len(work), daily)
    if gate["misses"]:
        log(f"{gate['misses']} wake-up(s) in a row without a saved state")
    if gate["misses"] >= ALARM_AFTER and "alarm_at" not in gate:
        raise_alarm(triage_repo, state_token, gate, last_run)
    save_gate(triage_repo, state_token, gate, gate_sha)


if __name__ == "__main__":
    main()
