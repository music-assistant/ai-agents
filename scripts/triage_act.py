"""Take the hourly actions planned.plan() lists, each once (Rulings R4, R5): a post as Bot-MArley, or a dispatch of board-update.yml or
queue-merge.yml with the workflow's token. Each outcome goes to the ledger (action_ledger), and GitHub is read again before each action.

run holds triage, bot (Bot-MArley's token), token (the workflow's, with actions: write), team, ledger, now and dry.
Outcomes: "posted {url}" ("posted {url} (draft failed)" when the reply landed but the PR wasn't moved to draft), "dispatched",
"skipped: {why}" (a check said no, and nothing is recorded) and "failed: {why}" ("failed: gave up after N tries" once its tries are spent).
"""
import base64
import json
import re

import action_ledger
import clean_text
import planned
import poll_replies as pr
import post_checked

RID = "{repo}-{N}-triage"
DRAFT_FAILED = " (draft failed)"  # ends the outcome of a reply that was posted while the PR couldn't be moved to draft
PARTS = {"ask hardware": "hardware-ask", "draft": "hardware-draft", "board offer": "board-offer", "approve bump": "approve-bump"}
# Board link, create and tick go ahead on a draft (TRIAGE.md 280); an offer goes in a review, and drafts aren't reviewed (284)
NOT_ON_DRAFTS = ("ask hardware", "draft", "board offer", "approve bump", "queue merge")


def act(key, items, pull, run):
    """The items, each action among them taken with its outcome added; notes as they are. Never raises."""
    return [item if planned.is_note(item) else _attempt(key, item, pull["head"]["sha"], run) for item in items]


def act_ticks(ticks, run):
    """The run's ticks and the failed ones the ledger replays (Ruling R13), each sent once with its outcome. Never raises."""
    found = {}
    for tick in [*ticks, *action_ledger.replays(run.ledger)]:
        found.setdefault(action_ledger.ident(tick["key"], tick["action"], str(tick["issue"])), tick)
    return [_attempt(tick["key"], tick, None, run) for tick in found.values()]


def _attempt(key, item, head, run):
    """The item with the outcome of taking it, or of the check that stopped it."""
    action = item["action"]
    if run.dry:
        pr.log(f"would {action} on {key}")
        return item
    target = None if action == "board create" else action_ledger.target_of(item, head)
    if target is not None and (said := _ledger_says(run.ledger, key, action, target)):
        return {**item, "outcome": said}
    try:
        pull, poller = _fresh(key, run)
    except Exception as err:  # no try of the action, but a read: a tick is kept to send again, anything else is planned again
        why = type(err).__name__
        pr.log(f"warning: couldn't read {key} again before {action}: {why}")
        if target is not None:
            action_ledger.record(run.ledger, key, item, target, head, "failed", run.now, why=why, data=_data(item), tried=False)
        return _given_up({**item, "outcome": f"failed: {why}"}, key, target, run)
    try:
        if action == "board create":
            request = ((poller.get("board_requests") or {}).get(key) or {}).get("id")
            if request is None:
                return {**item, "outcome": "skipped: the board request is gone"}
            target = action_ledger.target_of(item, head, request)
        outcome = (_ledger_says(run.ledger, key, action, target) or _stale(key, action, head, pull, poller)
                   or (_post if action in PARTS else _dispatch)(key, item, head, target, pull, run))
    except Exception as err:
        why = type(err).__name__
        pr.log(f"warning: {action} on {key} failed: {why}")
        if target is not None:
            action_ledger.record(run.ledger, key, item, target, head, "failed", run.now, why=why, data=_data(item))
        outcome = f"failed: {why}"
    return _given_up({**item, "outcome": outcome}, key, target, run)


def _given_up(item, key, target, run):
    """The item, its outcome the give-up once its tries or reads are spent."""
    if item["outcome"].startswith("failed: ") and target is not None and (
            spent := action_ledger.gave_up(run.ledger.get("done") or {}, key, item["action"], target)):
        return {**item, "outcome": f"failed: gave up after {action_ledger.failures(spent)} tries"}
    return item


def _fresh(key, run):
    """The PR and poller.json, read again."""
    repo, _, number = key.partition("#")
    pull = pr.api("GET", f"repos/{pr.ORG}/{repo}/pulls/{number}", run.bot)
    poller = post_checked.saved(f"repos/{run.triage}/contents/{pr.STATE_PATH}?ref={pr.STATE_BRANCH}", run.token)
    if pull is None or poller is None:
        raise RuntimeError("the PR or poller.json can't be read")
    return pull, poller


def _ledger_says(ledger, key, action, target):
    """Why the ledger stops the action, or None."""
    done = ledger.get("done") or {}
    if spent := action_ledger.gave_up(done, key, action, target):
        return f"failed: gave up after {action_ledger.failures(spent)} tries"
    return "skipped: already done" if action_ledger.settled(done, key, action, target) else None


def _stale(key, action, head, pull, poller):
    """Why the plan no longer holds for the PR as it is now, or None."""
    if key in poller.get("muted", []):
        why = "muted"
    elif action == "board tick":
        why = None if pull.get("merged_at") else "not merged"
    elif pull["state"] != "open":
        why = "closed"
    elif pull["head"]["sha"] != head:
        why = "the head moved"
    else:
        why = "a draft" if pull.get("draft") and action in NOT_ON_DRAFTS else None
    return why and f"skipped: {why}"


def _post(key, item, head, target, pull, run):
    """Post the item's text as Bot-MArley, once per PR (once per head for an approval), with the marker that shows it was posted."""
    action, (repo, _, number) = item["action"], key.partition("#")
    base, rid, part = f"repos/{pr.ORG}/{repo}", RID.format(repo=repo, N=number), PARTS[action]
    comments = list(pr.paged(f"{base}/issues/{number}/comments", run.bot))
    reviews = list(pr.paged(f"{base}/pulls/{number}/reviews", run.bot))
    if _marked([*comments, *reviews], rid, part, head if action == "approve bump" else None):
        return "skipped: already posted"
    body = f"{pr.WRITER_NOTE}\n\n{item['text']}\n\n{pr.marker(rid, head, part)}"
    review, mark_draft = {"event": "APPROVE" if action == "approve bump" else "REPLY", "commit_id": head, "body": body}, action == "draft"
    if problems := _refusals(action, body, head, pull, comments, reviews, run) or post_checked.request_problems(review, head, "", mark_draft):
        return "skipped: " + "; ".join(problems)
    try:
        url = post_checked.post(review, repo, int(number), head, "", mark_draft, False, run.bot)["posted"]
    except RuntimeError:
        # The reply may have landed with only the draft failing: then it must never be posted again (TRIAGE.md 58)
        url = _marked(list(pr.paged(f"{base}/issues/{number}/comments", run.bot)), rid, part) if mark_draft else None
        if not url:
            raise
        action_ledger.record(run.ledger, key, item, target, head, "posted", run.now, url=url, why="draft failed")
        return f"posted {url}{DRAFT_FAILED}"
    action_ledger.record(run.ledger, key, item, target, head, "posted", run.now, url=url, why=None if url else "already posted")
    return f"posted {url}" if url else "posted: already approved"


def _dispatch(key, item, head, target, pull, run):
    """Dispatch the workflow that takes a board or queue action, with exactly that workflow's inputs."""
    action = item["action"]
    if action == "queue merge":
        if any(r.get("display_title") == f"Queue {key} {head}" for r in pr.list_runs(run.token, "queue-merge.yml")):
            return "skipped: a Queue run for this head exists"  # Ruling R14
        workflow, inputs = "queue-merge.yml", {"repo": key.partition("#")[0], "pr": str(item["data"]["pr"]), "head_sha": head}
    else:
        try:
            data = _cleaned(_data(item) or item.get("data", {}), {pull["user"]["login"]} | {name.lower() for name in run.team})
        except clean_text.Refused:
            action_ledger.record(run.ledger, key, item, target, head, "failed", run.now, why="refused text")
            return "failed: refused text"
        workflow = "board-update.yml"
        inputs = {"action": action.removeprefix("board "), "pr": key, "issue": str(item.get("issue") or ""),
                  "data": base64.b64encode(json.dumps(data).encode()).decode()}
    if pr.api("POST", f"repos/{run.triage}/actions/workflows/{workflow}/dispatches", run.token, {"ref": "main", "inputs": inputs}) is None:
        raise RuntimeError("the workflow can't be found")
    action_ledger.record(run.ledger, key, item, target, head, "dispatched", run.now, data=_data(item))
    return "dispatched"


def _refusals(action, body, head, pull, comments, reviews, run):
    """Why GitHub as it is now refuses this post."""
    repo, number, author = pull["base"]["repo"]["name"], pull["number"], pull["user"]["login"]
    if action == "ask hardware":
        return ["already asked"] if any(planned.asked(c, author) for c in comments) else []
    if action == "draft":
        drafted_by = [e["actor"]["id"] for e in pr.paged(f"repos/{pr.ORG}/{repo}/issues/{number}/timeline", run.bot)
                      if e.get("event") == "convert_to_draft" and e.get("actor")]
        return post_checked.draft_problems(pull, comments, drafted_by, {name.lower() for name in run.team}, head)
    if action == "board offer":
        mine = [c for c in [*comments, *reviews] if (c.get("user") or {}).get("id") == post_checked.BOT_ID]
        return ["already offered"] if any(m in (c.get("body") or "") for c in mine for m in planned.OFFER_MARKERS) else []
    fresh, files, legs, request, comment, permission, posted, claude = post_checked.approval_inputs(repo, number, head, run.bot, run.token,
                                                                                                      run.triage, True)
    problems = post_checked.approval_problems(fresh, files, legs, request, comment, permission, body, live=True, by_act=True, posted=posted,
                                              claude=claude)
    return problems + (["PR head moved"] if fresh["head"]["sha"] != head else [])


def _cleaned(data, people):
    """The board data with the judge's title and body cleaned (Ruling R16); raises clean_text.Refused."""
    return {name: clean_text.clean(value, people) if name in ("title", "body") else value for name, value in data.items()}


def _data(item):
    """What a tick's dispatch sends, kept in the ledger so that a failed tick can be sent again; None for any other action."""
    return {"items": item["items"]} if item["action"] == "board tick" else None


def _marked(items, rid, part, head=None):
    """The link of the bot's post whose marker names this request and part, and this head when given; else None."""
    heads = re.escape(head) if head else r"\S+"
    last = re.compile(rf"<!-- marley {re.escape(rid)} {heads} {re.escape(part)} -->")
    for c in items:
        text = (c.get("body") or "").replace("\r\n", "\n").strip()
        if (c.get("user") or {}).get("id") == post_checked.BOT_ID and last.fullmatch(text.rsplit("\n", 1)[-1]):
            return c["html_url"]
    return None
