"""What the hourly routine would post or dispatch for one PR, by TRIAGE.md's rules. A pure function: nothing is read or sent here.

plan() returns items {"action", "detail"}, plus "text" when a post would carry text and "data" when a dispatch would.
An item made by note() is a note for a maintainer, not an action: see is_note().

facts: pull, comments, reviews, timeline, entry, answer, poller, team (lower-case set), backlog (linked issue numbers),
linked_on_issue ({issue: bool}), checks ({name: conclusion}) and titles ({issue: title} of the backlog items offered).
"""
import clean_text
from post_checked import BOT_ID, draft_problems

ASK_START = "Changes in this area must be tested on real hardware"
REFUSED_HARDWARE = "it needs a test on real hardware that the author hasn't confirmed"  # review_act.NO_HARDWARE
NOT_HERE = "dependency bumps and PRs outside server are approved by the hourly review"  # review_act.NOT_HERE
OFFER_EXISTING = ("This looks like part of [backlog#{n}](https://github.com/music-assistant/backlog/issues/{n}){title}. "
                  "A maintainer can comment @Bot-MArley link backlog#{n} and I'll link it here.")
OFFER_NEW = ("This looks like it belongs on the board. A maintainer can comment @Bot-MArley add to board "
             "and I'll write up the backlog item and link it here.")
OFFER_MARKERS = ("looks like part of [backlog#", "belongs on the board")
DRAFT_MARK = "marking this as a draft"
GREEN = ("lint", "test")
TITLE_LIMIT = 120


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


def _bot(item):
    return ((item or {}).get("user") or {}).get("id") == BOT_ID


def _asked(comment, author):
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
    repo, number = pull["base"]["repo"]["name"], pull["number"]
    return _opener(pull) + _said(f"{ASK_START} before they can be merged. Have you tested this on a real {device}? If so, please say what you tested.",
                                 dev_sentence(repo, number, device))


def draft_text(pull, device):
    repo, number = pull["base"]["repo"]["name"], pull["number"]
    return _opener(pull) + _said(f"{ASK_START} before they can be merged, so I'm {DRAFT_MARK} until someone can test it.",
                                 dev_sentence(repo, number, device),
                                 f"Once it's been tested on a real {device}, please say what you tested and mark it ready for review.")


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
    if not hardware.get("needed") or hardware.get("ok") or pull.get("draft"):
        return []
    device = triage.get("device") or "device"
    drafted_by = [e["actor"]["id"] for e in facts["timeline"] if e.get("event") == "convert_to_draft" and e.get("actor")]
    problems = draft_problems(pull, facts["comments"], drafted_by, facts["team"], head) if triage.get("author_says_untested") else []
    if triage.get("author_says_untested") and not problems:
        return [{"action": "draft", "detail": "the author says it wasn't tested on real hardware", "text": draft_text(pull, device)}]
    if any(_asked(c, pull["user"]["login"]) for c in facts["comments"]):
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
        items += [{"action": "board link", "detail": f"backlog#{n}{who}", "data": {"body": covers}} for n, who in todo]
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


def _merge(key, facts, pull, head):
    asked = facts["poller"].get("merge_requests", {}).get(key)
    if not asked:
        return []
    if asked["head_sha"] != head:
        return [note("queue merge", "waiting: the request is for an older head, so they ask again")]
    if not _approvals(facts, head):
        return [note("queue merge", "waiting: the head isn't approved by Bot-MArley or a Team member yet")]
    checks = facts["checks"]
    off = [f"{name} is {checks.get(name) or ('still running' if name in checks else 'not reported')}" for name in GREEN if checks.get(name) != "success"]
    if off:
        failed = any(checks.get(name) not in (None, "success") for name in GREEN if name in checks)
        running = any(name in checks and checks[name] is None for name in GREEN)
        return [note("queue merge", "waiting: " + ("queues when green; " if running and not failed else "") + ", ".join(off))]
    return [{"action": "queue merge", "detail": "approved, and lint and test are green", "data": {"pr": pull["number"], "head_sha": head}}]


def plan(key, facts):
    """The actions the hourly run would take on this PR, ordered hardware, board, bump, merge."""
    pull, poller = facts["pull"], facts["poller"]
    if key in poller.get("muted", []) or pull["state"] != "open":
        return []
    head, entry = pull["head"]["sha"], facts["entry"] or {}
    triage = (facts["answer"] or {}).get("triage")
    items = []
    if triage:
        # A maintainer's hold silences the asks and the offer; what a maintainer asked for still goes ahead
        items += ([] if triage.get("held") else _hardware(facts, triage, pull, head)) + _board(key, facts, triage, pull)
    if (entry.get("bump") or {}).get("approve") and not any(_approved(r, head) for r in facts["reviews"]):
        items.append({"action": "approve bump", "detail": "a bot's dependency bump meets the rules"})
    return items + _merge(key, facts, pull, head)


def if_undone(key, facts):
    """The actions plan() would list were each one's own sign of being done not there (Ruling R17): what the routine did since the shadow's
    last run counts as agreed when the shadow, judging as if it hadn't, would do it too. A merge request has no such sign in plan()."""
    pull, head = facts["pull"], facts["pull"]["head"]["sha"]
    undone = {
        "ask hardware": {"comments": [c for c in facts["comments"] if not _asked(c, pull["user"]["login"])]},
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


def ticks(key, pull, answer, backlog):
    """The requirements a merged PR met, per backlog issue it links."""
    items = [row["requirement"] for row in (answer or {}).get("spec", []) if row.get("status") == "met"]
    if not pull.get("merged_at") or not items:
        return []
    return [{"key": key, "issue": n, "items": items} for n in backlog]
