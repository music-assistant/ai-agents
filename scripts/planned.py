"""What the hourly routine would post or dispatch for one PR, by TRIAGE.md's rules. A pure function: nothing is read or sent here.

plan() returns items {"action", "detail"}, plus "text" when a post would carry text and "data" when a dispatch would.
An item made by note() is a note for a maintainer, not an action: see is_note().

facts: pull, comments, reviews, timeline, entry, answer, poller, team (lower-case set), backlog (linked issue numbers),
linked_on_issue ({issue: bool}), checks ({name: conclusion}) and titles ({issue: title} of the backlog items offered).
Optional: done (action_ledger.of_key), queue_runs and board_runs (the Queue merge and Board update workflows' runs) and bump_green
(CI read again for a bump that waits only for it); after_talk() also reads review_comments, None when they couldn't be read.
"""
from datetime import datetime

import action_ledger
import board_update
import bump_check
import clean_text
from poll_replies import changes_requested, checks_off
from post_checked import BOT_ID, draft_problems

ASK_START = "Changes in this area must be tested on real hardware"
REFUSED_HARDWARE = "it needs a test on real hardware that the author hasn't confirmed"  # review_act.NO_HARDWARE
NOT_HERE = "dependency bumps and PRs outside server, frontend and models are approved by the hourly review"  # review_act.NOT_HERE
OFFER_EXISTING = ("This looks like part of [backlog#{n}](https://github.com/music-assistant/backlog/issues/{n}){title}. "
                  "A maintainer can comment @Bot-MArley link backlog#{n} and I'll link it here.")
OFFER_NEW = ("This looks like it belongs on the board. A maintainer can comment @Bot-MArley add to board "
             "and I'll write up the backlog item and link it here.")
OFFER_MARKERS = ("looks like part of [backlog#", "belongs on the board")
DRAFT_MARK = "marking this as a draft"
BUMP_APPROVED = ("Looks good to me :raised_hands: Approved: {what}, CI is green, and the lockfile changes only what the bump brings in, "
                 "from the official registries or, for our own packages, our own releases.")
KINDS = {"patch": "a patch update of", "minor": "a minor update of", "owned": "an update of our own package", None: "an update of"}
TITLE_LIMIT = 120
JUDGED = ("ask hardware", "draft", "board offer", "approve bump")  # the actions that rest on the judge's entry for the head
AFTER_TALK = "waiting for the refresh after newer talk"
TALK_UNREAD = "waiting: the talk since the judgement couldn't be read"
OLD_JUDGEMENT = "waiting: judged before the hold check, until the next judgement"
MOVES = ("ready_for_review", "convert_to_draft")  # the timeline events that count as talk


def note(action, detail):
    return {"action": action, "detail": detail, "note": True}


def is_note(item):
    return item.get("note") is True


def clean_title(title):
    """A backlog item's title as an offer may quote it, or None when it can't be quoted."""
    if not title:
        return None
    try:
        text = clean_text.clean(title, set()).strip()
    except clean_text.Refused:
        return None
    return text if text and "\n" not in text and "\r" not in text and len(text) <= TITLE_LIMIT else None


def device_name(device):
    """The judge's device as a post may name it: cleaned like a title (clean_title), or the word "device" when nothing usable is left."""
    try:
        text = clean_text.clean(device or "", set()).strip()
    except clean_text.Refused:
        return "device"
    return text if text and "\n" not in text and "\r" not in text else "device"


def _bot(item):
    return ((item or {}).get("user") or {}).get("id") == BOT_ID


def asked(comment, author):
    """The bot's hardware ask, not its draft notice; or its refusal to approve for want of a hardware test, told to the author."""
    body = comment.get("body") or ""
    if not _bot(comment):
        return False
    return (ASK_START in body and DRAFT_MARK not in body) or (REFUSED_HARDWARE in body and f"@{author.lower()} " in body.lower())


def _approved(review, head):
    return _bot(review) and review.get("state") == "APPROVED" and review.get("commit_id") == head


def _opener(pull):
    """The author's mention, never a bot account's."""
    author = pull["user"]["login"]
    return "" if author.endswith("[bot]") else f"@{author} "


def dev_sentence(repo, number, device):
    """The DEV app hint, in server only: the app installs server PRs, not libraries."""
    if repo != "server":
        return ""
    return (f"If you have a {device}, the Music Assistant DEV SERVER app is an easy way to try this PR with it: stop your Music Assistant app, "
            f"install the DEV app, set its server_repo option to pr-{number} and start it "
            "(see [its README](https://github.com/music-assistant/home-assistant-addon/blob/main/music_assistant_dev/README.md)).")


def _said(*parts):
    return " ".join(part for part in parts if part)


def ask_text(pull, device):
    repo, number, device = pull["base"]["repo"]["name"], pull["number"], device_name(device)
    return _opener(pull) + _said(f"{ASK_START} before they can be merged. Have you tested this on a real {device}? If so, please say what you tested.",
                                 dev_sentence(repo, number, device))


def draft_text(pull, device):
    repo, number, device = pull["base"]["repo"]["name"], pull["number"], device_name(device)
    return _opener(pull) + _said(f"{ASK_START} before they can be merged, so I'm {DRAFT_MARK} until someone can test it.",
                                 dev_sentence(repo, number, device),
                                 f"Once it's been tested on a real {device}, please say what you tested and mark it ready for review.")


def bump_text(pull, bump):
    """The bump approval's text (Ruling R8): one group per kind of bump's kinds, or of the title's for an entry saved without them; each name in a
    code span, so that a scoped npm name mentions no one."""
    groups = {}
    for name, kind in (bump.get("kinds") or bump_check.kinds(pull, [])).items():
        groups.setdefault(kind, []).append(f"`{name}`")
    return BUMP_APPROVED.format(what=" and ".join(f"{KINDS[kind]} {' and '.join(names)}" for kind, names in groups.items()))


def offer_text(pull, triage, titles):
    """The one line offering the board, or None when the judge didn't find a single fit."""
    board = triage["board"]
    if board["fit"] == "new":
        return _opener(pull) + OFFER_NEW
    if board["fit"] == "existing" and len(board["items"]) == 1:
        n = board["items"][0]
        if not titles.get(n):
            return None
        title = f" ({titles[n]})"
        return _opener(pull) + OFFER_EXISTING.format(n=n, title=title)
    return None


def _hardware(facts, triage, pull, head):
    hardware = (facts["entry"] or {}).get("hardware") or {}
    if not hardware.get("needed") or hardware.get("ok") or pull.get("draft") or not _person(pull["user"]):
        return []
    device = triage.get("device") or "device"
    drafted_by = [e["actor"]["id"] for e in facts["timeline"] if e.get("event") == "convert_to_draft" and e.get("actor")]
    problems = draft_problems(pull, facts["comments"], drafted_by, facts["team"], head) if triage.get("author_says_untested") else []
    if triage.get("author_says_untested") and not problems:
        return [{"action": "draft", "detail": "the author says it wasn't tested on real hardware", "text": draft_text(pull, device)}]
    if any(asked(c, pull["user"]["login"]) for c in facts["comments"]):
        return []
    why = f"can't draft it ({'; '.join(problems)})" if problems else "the author hasn't said whether it was tested on real hardware"
    return [{"action": "ask hardware", "detail": why, "text": ask_text(pull, device)}]


def _board(key, facts, triage, pull):
    board, poller, team, backlog = triage["board"], facts["poller"], facts["team"], facts["backlog"]
    items, covers = [], board.get("covers")
    linked = {int(k): v for k, v in facts["linked_on_issue"].items()}
    todo = [(n, "") for n in backlog if linked.get(n) is False]
    asked = poller.get("link_requests", {}).get(key)
    if asked and asked["by"].lower() in team and linked.get(asked["issue"]) is not True and asked["issue"] not in (n for n, _ in todo):
        todo.append((asked["issue"], f", requested by {asked['by']}"))
    if covers:
        items += [{"action": "board link", "detail": f"backlog#{n}{who}", "issue": n, "data": {"body": covers}} for n, who in todo]
    asked = poller.get("board_requests", {}).get(key)
    if asked and asked["by"].lower() in team and board.get("draft") and not backlog:
        items.append({"action": "board create", "detail": f"requested by {asked['by']}", "data": board["draft"]})
    offered = any(_bot(c) and any(m in (c.get("body") or "") for m in OFFER_MARKERS) for c in [*facts["comments"], *facts["reviews"]])
    titles = {int(k): v for k, v in (facts.get("titles") or {}).items()}
    if backlog or offered or triage.get("bugfix") or triage.get("held"):
        return items
    if board["fit"] == "unsure" and board["items"]:
        items.append(note("board offer", f"question: can't tell where this belongs on the board ({covers or 'no summary'}); candidates {board['items']}"))
    elif board["fit"] == "existing" and len(board["items"]) == 1 and not titles.get(board["items"][0]):
        items.append(note("board offer", f"question: backlog#{board['items'][0]} has no title to quote"))
    elif text := offer_text(pull, triage, titles):
        items.append({"action": "board offer", "detail": "adds functionality and links no backlog item", "text": text})
    return items


def _approvals(facts, head):
    """Who approved the head: each reviewer's latest review counts."""
    latest = {}
    for review in sorted(facts["reviews"], key=lambda r: r.get("submitted_at") or ""):
        if review.get("state") in ("APPROVED", "CHANGES_REQUESTED", "DISMISSED"):
            latest[(review["user"] or {}).get("id"), (review["user"] or {}).get("login", "").lower()] = review
    return [uid for (uid, login), r in latest.items()
            if r["state"] == "APPROVED" and r.get("commit_id") == head and (uid == BOT_ID or login in facts["team"])]


def _bump(facts, head):
    """A bump's approval; one whose only reasons are CI's waits for it (Ruling R7), and is planned once CI, read again, is green."""
    bump = (facts["entry"] or {}).get("bump") or {}
    if not bump or any(_approved(r, head) for r in facts["reviews"]):
        return []
    waits = not bump.get("approve") and bump.get("why") and set(bump["why"]) <= set(bump_check.CI)
    if waits and not facts.get("bump_green"):
        return [note("approve bump", "waiting: CI isn't green yet")]
    if bump.get("approve") or waits:
        return [{"action": "approve bump", "detail": "a bot's dependency bump meets the rules", "text": bump_text(facts["pull"], bump)}]
    return []


def _merge(key, facts, pull, head):
    """Server's PR is queued and frontend's and models' are merged (Ruling U12), by queue-merge.yml either way."""
    asked = facts["poller"].get("merge_requests", {}).get(key)
    if not asked:
        return []
    repo = key.partition("#")[0]
    queued = repo == "server"
    if asked["head_sha"] != head:
        return [note("queue merge", "waiting: the request is for an older head, so they ask again")]
    if run := next((r for r in facts.get("queue_runs") or [] if r.get("display_title") == f"Queue {key} {head}"), None):
        # Ruling R14: a Queue run ends queueing for its head, and a failed one is left to a maintainer
        failed = run.get("status") == "completed" and run.get("conclusion") != "success"
        verb = "queue" if queued else "merge"
        return [note("queue merge", f"question: needs a maintainer to {verb}, since its Queue run failed ({run.get('html_url')})")] if failed else []
    if not _approvals(facts, head):
        return [note("queue merge", "waiting: the head isn't approved by Bot-MArley or a maintainer yet")]
    if not queued and changes_requested(facts["reviews"], facts["team"]):
        return [note("queue merge", "waiting: a maintainer's change request is still open")]
    if off := checks_off(repo, facts["checks"]):
        failed, running = any(off.values()), None in off.values()
        said = ", ".join(f"{name} is {state or ('still running' if state is None else 'not reported')}" for name, state in off.items())
        when = f"{'queues' if queued else 'merges'} when green; " if running and not failed else ""
        return [note("queue merge", f"waiting: {when}{said}")]
    green = "lint and test are green" if queued else "its checks are green"
    return [{"action": "queue merge", "detail": f"approved, and {green}", "data": {"repo": repo, "pr": pull["number"], "head_sha": head}}]


def _board_runs(key, facts):
    """Ruling R15: a note for each dispatched board action whose run, the first of its name since, failed. It isn't tried again."""
    notes = []
    for record in (facts.get("done") or {}).values():
        if not record["action"].startswith("board ") or record["outcome"] != "dispatched":
            continue
        verb, since = record["action"].removeprefix("board "), datetime.fromisoformat(record["time"])
        runs = [r for r in facts.get("board_runs") or [] if r.get("display_title") == f"Board {verb} {key}"]
        run = min((r for r in runs if datetime.fromisoformat(r["created_at"]) >= since), key=lambda r: r["created_at"], default=None)
        if run and run.get("status") == "completed" and run.get("conclusion") != "success":
            issue = f" for backlog#{record['target']}" if record["action"] in action_ledger.PER_ISSUE else ""
            notes.append(note(record["action"], f"question: the Board {verb} run{issue} failed ({run.get('html_url')})"))
    return notes


def _undone(key, facts, items, head):
    """The items less the actions the ledger settles; an action that failed MAX_TRIES times becomes a note."""
    done, kept = facts.get("done") or {}, []
    request = (facts["poller"].get("board_requests", {}).get(key) or {}).get("id")
    for item in items:
        target = None if is_note(item) else action_ledger.target_of(item, head, request)
        if target is None or not action_ledger.settled(done, key, item["action"], target):
            kept.append(item)
        elif spent := action_ledger.gave_up(done, key, item["action"], target):
            kept.append(note(item["action"], f"question: gave up after {action_ledger.failures(spent)} failed tries ({spent.get('why') or 'no reason given'})"))
    return kept


def judged(items):
    """Whether the items take an action that rests on the judge's entry."""
    return any(item["action"] in JUDGED and not is_note(item) for item in items)


def talk_after(facts, since):
    """Whether a person commented, reviewed, commented on the diff, or moved the PR between draft and ready after since."""
    said = [(c.get("user"), c.get("created_at")) for c in [*facts["comments"], *facts["review_comments"]]]
    said += [(r.get("user"), r.get("submitted_at")) for r in facts["reviews"]]
    said += [(e.get("actor"), e.get("created_at")) for e in facts["timeline"] if e.get("event") in MOVES]
    return any(_person(user) and at and datetime.fromisoformat(at) > since for user, at in said)


def after_talk(items, facts):
    """The items with each judged action a note while it waits for the refresh: a person spoke after the review read the conversation
    (the entry's talk_at, else its time), or that can't be told because facts["review_comments"] is None (unread) or the entry has no time."""
    entry = facts["entry"] or {}
    time = entry.get("talk_at") or entry.get("time")
    if facts.get("review_comments") is None or not time:
        why = TALK_UNREAD
    elif talk_after(facts, datetime.fromisoformat(time)):
        why = AFTER_TALK
    else:
        return items
    return [note(item["action"], why) if item["action"] in JUDGED and not is_note(item) else item for item in items]


def _person(user):
    login = ((user or {}).get("login") or "").lower()
    return (bool(login) and (user or {}).get("id") != BOT_ID and login != "bot-marley" and not login.endswith("[bot]")
            and (user or {}).get("type") != "Bot")


def plan(key, facts):
    """The actions the hourly run would take on this PR, ordered hardware, board, bump, merge, less those the ledger in facts["done"] settles."""
    pull, poller = facts["pull"], facts["poller"]
    if key in poller.get("muted", []) or pull["state"] != "open":
        return []
    head = pull["head"]["sha"]
    triage = (facts["answer"] or {}).get("triage")
    items = []
    if triage:
        # A maintainer's hold silences the asks and the offer; what a maintainer asked for still goes ahead
        found = ([] if triage.get("held") else _hardware(facts, triage, pull, head)) + _board(key, facts, triage, pull)
        # A judgement from before the hold check can't tell a held PR, so its asks and offer wait for the next judgement
        old = "held" not in triage
        items += [note(i["action"], OLD_JUDGEMENT) if old and i["action"] in JUDGED and not is_note(i) else i for i in found]
    items += _board_runs(key, facts) + _bump(facts, head) + _merge(key, facts, pull, head)
    return _undone(key, facts, items, head)


def if_undone(key, facts):
    """The actions plan() would list were each one's own sign of being done not there (Ruling R17): what the routine did since the shadow's
    last run counts as agreed when the shadow, judging as if it hadn't, would do it too. A merge request has no such sign in plan()."""
    pull, head = facts["pull"], facts["pull"]["head"]["sha"]
    undone = {
        "ask hardware": {"comments": [c for c in facts["comments"] if not asked(c, pull["user"]["login"])]},
        "draft": {"pull": {**pull, "draft": False},
                  "timeline": [e for e in facts["timeline"] if not (e.get("event") == "convert_to_draft" and (e.get("actor") or {}).get("id") == BOT_ID)]},
        "board link": {"linked_on_issue": {issue: False for issue in facts["linked_on_issue"]}},
        "approve bump": {"reviews": [r for r in facts["reviews"] if not _approved(r, head)]},
        "queue merge": {},
    }
    return [action for action, cleared in undone.items() if any(item["action"] == action and not is_note(item) for item in plan(key, {**facts, **cleared}))]


def backport(entry, answer):
    """Ready to merge with nothing but NOT_HERE blocking its approval (or a bot's bump the routine would approve), a bugfix, and it applies to stable."""
    approvable = all(reason == NOT_HERE for reason in entry.get("blocked") or [])
    ready = ((entry.get("verdict") or "").replace(" ", "-") == "ready-to-merge" and approvable) or bool((entry.get("bump") or {}).get("approve"))
    return ready and bool(((answer or {}).get("triage") or {}).get("bugfix")) and entry.get("backport_applies") is True


def ticks(key, pull, answer, backlog, bodies):
    """The requirements a merged PR met, per backlog issue it links: each issue only those that are unticked task lines of its body (Ruling R13).
    bodies: {issue: its body}."""
    met = [row["requirement"] for row in (answer or {}).get("spec", []) if row.get("status") == "met"]
    if not pull.get("merged_at") or not met:
        return []
    found = []
    for n in backlog:
        lines = (board_update.TASK.match(line.rstrip("\r")) for line in (bodies.get(n) or "").split("\n"))
        unticked = {m.group(3) for m in lines if m and m.group(2) == " "}
        if items := [item for item in met if item.strip() in unticked]:
            found.append({"key": key, "action": "board tick", "issue": n, "items": items})
    return found
