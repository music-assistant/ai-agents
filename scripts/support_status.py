"""MArley's status comment on a support issue: a visible part and the issue's state in a hidden HTML comment."""

import json
import re

import poll_replies
from clean_text import clean

MARKER = "<!-- marley-status "
WAITING = {"reporter": "you", "team": "a maintainer", "marley": "Bot-MArley", "release": "the next release"}
STRING = re.compile(r'"(?:[^"\\]|\\.)*"')
ESCAPED = {"-": "\\u002d", "<": "\\u003c", ">": "\\u003e"}


def render(state, visible):
    """The comment's body. The JSON holds no "-", "<" or ">" in a string, so that nothing in it can end the HTML comment."""
    text = json.dumps(state, separators=(",", ":"))
    text = STRING.sub(lambda s: re.sub("[-<>]", lambda c: ESCAPED[c[0]], s[0]), text)
    lines = [f"**Status:** {clean(visible['summary'], ())}", f"**Waiting on:** {WAITING[visible['waiting_on']]}"]
    if visible.get("cause"):
        lines.append(f"**Cause:** {clean(visible['cause'], ())}")
    return f"{poll_replies.WRITER_NOTE}\n\n" + "\n\n".join(lines) + f"\n\n{MARKER}{text} -->"


def parse(body):
    """The state in a body, or {} when its marker is missing or its JSON is broken."""
    if MARKER not in body:
        return {}
    try:
        found = json.loads(body.split(MARKER, 1)[1].split(" -->", 1)[0])
    except ValueError:
        return {}
    return found if isinstance(found, dict) else {}


def find(comments):
    """The first comment by Bot-MArley that holds the marker, or None."""
    for comment in comments:
        if (comment.get("user") or {}).get("id") == poll_replies.BOT_ID and MARKER in (comment.get("body") or ""):
            return comment
    return None
