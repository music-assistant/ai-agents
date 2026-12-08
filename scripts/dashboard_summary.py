#!/usr/bin/env python3
"""Reporter replies on support issues, 7-day test reminders and the run summary. Pure functions: no API calls, nothing is written."""

import os
import re
import sys
from datetime import timedelta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dashboard  # noqa: E402
import planned as planning  # noqa: E402
import pr_state  # noqa: E402
import triage_act  # noqa: E402

SUPPORT = re.compile(r"(?:music-assistant/support#|github\.com/music-assistant/support/issues/)(\d+)")
TEST_ASK = re.compile(r"\b(test|try)\b", re.I)
REMINDER_DAYS = 7


def support_links(pull, comments):
    """The support issue numbers a PR's body and comments link to, sorted and unique."""
    texts = [pull.get("body")] + [c.get("body") for c in comments]
    return sorted({int(n) for text in texts if text for n in SUPPORT.findall(text)})


def _is_bot(comment):
    user = comment.get("user") or {}
    login = (user.get("login") or "").lower()
    return login.endswith("[bot]") or user.get("type") == "Bot" or login == pr_state.BOT.lower()


def _after_author(issue_comments, author):
    """(author's last comment or None, the others' non-bot comments after it, oldest first)."""
    thread = sorted(issue_comments, key=lambda c: pr_state.when(c["created_at"]))
    mine = [c for c in thread if pr_state.login_of(c) == author.lower()]
    last = mine[-1] if mine else None
    after = [c for c in thread if pr_state.login_of(c) != author.lower() and not _is_bot(c)
             and (last is None or pr_state.when(c["created_at"]) > pr_state.when(last["created_at"]))]
    return last, after


def reporter_reply(issue_comments, author):
    """The first non-bot comment by someone other than `author`, after `author`'s last comment there."""
    return next(iter(_after_author(issue_comments, author)[1]), None)


def asked(issue_comments, author):
    """`author`'s last comment there, which a reporter's reply answers; None if there is none."""
    return _after_author(issue_comments, author)[0]


def reminder_due(issue_comments, author, now):
    """The author's last comment asks for a test, nobody else has replied, and it is older than 7 days."""
    last, after = _after_author(issue_comments, author)
    return bool(last and TEST_ASK.search(last.get("body") or "") and not after
                and now - pr_state.when(last["created_at"]) > timedelta(days=REMINDER_DAYS))


def _link(key):
    repo, _, number = key.partition("#")
    return f"[{key}](https://github.com/music-assistant/{repo}/pull/{number})"


def _links(keys):
    return ", ".join(_link(k) for k in keys)


def _replied(key, issue, comment, lines):
    line = lines.get(str(comment.get("id")))
    return f"Reporter replied: {_link(key)} on support#{issue} ({dashboard.cell_text(comment.get('html_url') or '')})" + (f": {line}" if line else "")


def _requirements(t):
    return f"{len(t['items'])} requirement{'' if len(t['items']) == 1 else 's'} on backlog#{t['issue']} for {_link(t['key'])}"


def _draft_failed(item):
    """The reply's link when act posted it but couldn't move the PR to draft, else None."""
    outcome = item.get("outcome") or ""
    if outcome.startswith("posted ") and outcome.endswith(triage_act.DRAFT_FAILED):
        return outcome.removeprefix("posted ").removesuffix(triage_act.DRAFT_FAILED)
    return None


def _acted(planned, ticks):
    """The bullets of what Actions did this run: each action posted or dispatched, each tick sent or not."""
    return [*(f"Done: {item['action']} on {_link(key)}: {item['outcome']}" for key, items in planned.items() for item in items
              if (item.get("outcome") or "").startswith(("posted", "dispatched")) and not _draft_failed(item)),
            *(f"Done: tick {_requirements(t)}" for t in ticks if t.get("outcome") == "dispatched"),
            *(f"Not ticked: {_requirements(t)}: {t['outcome'].removeprefix('failed: ')}" for t in ticks if (t.get("outcome") or "").startswith("failed: "))]


def summary(run_at, previous, current, posted_since, approvals_since, replies, reminders, collisions_new, gave_up, planned=None, ticks=None, lines=None,
            live=False, held=None, shadow=True):
    """The run summary for dashboard.with_matrix. `previous` and `current` map key -> built entry; `replies` are (key, issue, comment),
    `reminders` (key, issue); `collisions_new` key pairs; the rest lists of keys (`gave_up`: reviews that failed on Actions). `planned` maps key -> the items the
    shadow would act on, `ticks` lists planned.ticks(): each action, tick and question note is a bullet; waiting notes are left to the entry.
    `lines` maps str(comment ID) -> the writer's line on that reply, which its bullet ends with.
    live: Actions took the actions, and `planned` and `ticks` carry their outcomes: what was done, and each tick that wasn't, is a bullet.
    held: when acting was held for a routine run told to act, the time that run was fired at.
    shadow: the header says the run is the shadow's; False while the build owns main."""
    needs = dashboard.ROWS[0]
    newly = [k for k, e in current.items() if e.get("status") == needs and (previous.get(k) or {}).get("status") != needs]
    over = []
    for key, entry in current.items():
        since = dashboard.when(entry.get("attention_since"))
        days = (run_at - since).total_seconds() / 86400 if since else 0
        if entry.get("status") == needs and days > dashboard.AUTO_DAYS:
            over.append(f"{_link(key)} ({days:.0f} days)")
    bullets = [
        f"Run at {run_at:%H:%M} UTC{' (shadow)' if shadow else ''}.",
        f"Acting held: the routine run fired at {held:%H:%M} UTC hasn't saved its state yet." if held else "",
        f"Newly needs maintainer attention: {_links(sorted(newly, key=dashboard.sort_key))}" if newly else "",
        f"Auto-approved: {_links(approvals_since)}" if approvals_since else "",
        f"Reviews posted: {_links(posted_since)}" if posted_since else "",
        *(_replied(key, n, c, lines or {}) for key, n, c in replies),
        *(f"No reply to a test request for 7 days: {_link(key)} on support#{n}" for key, n in reminders),
        f"New schema collisions: {', '.join(f'{_link(a)} with {_link(b)}' for a, b in collisions_new)}" if collisions_new else "",
        *(f"Over the SLA: {text}" for text in over),
        f"Reviews that failed on Actions: {_links(gave_up)}" if gave_up else "",
        *(_acted(planned or {}, ticks or []) if live else
          [*(f"Would do (shadow): {item['action']} on {_link(key)}: {item['detail']}"
             for key, items in (planned or {}).items() for item in items if not planning.is_note(item)),
           *(f"Would do (shadow): tick {_requirements(t)}" for t in ticks or [])]),
        *(f"Question for a maintainer: {dashboard.cell_text(item['detail'].removeprefix('question: '))} on {_link(key)}"
          for key, items in (planned or {}).items() for item in items if planning.is_note(item) and item["detail"].startswith("question:")),
        *(f"Question for a maintainer: the reply was posted ({url}) but the PR couldn't be moved to draft on {_link(key)}"
          for key, items in (planned or {}).items() for item in items if (url := _draft_failed(item))),
    ]
    return "".join(f"- {b}\n" for b in bullets if b)
