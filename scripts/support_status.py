"""MArley's status comment on a support issue: a visible part and the issue's state in a hidden HTML comment."""

import json
import re

import poll_replies
from clean_text import clean

MARKER = "<!-- marley-status "
WAITING = {"reporter": "you", "team": "a maintainer", "marley": "Bot-MArley", "release": "the next release"}
STRING = re.compile(r'"(?:[^"\\]|\\.)*"')
ESCAPED = {"-": "\\u002d", "<": "\\u003c", ">": "\\u003e"}
REPLY_END = re.compile(r"\n\n<!-- marley \S+ issue reply -->$")  # the end of a reply, which may carry the status before it


def section(state, visible):
    """The status: the hidden state, then what it shows. The JSON holds no "-", "<" or ">" in a string, so that nothing in it can
    end the HTML comment."""
    text = json.dumps(state, separators=(",", ":"))
    text = STRING.sub(lambda s: re.sub("[-<>]", lambda c: ESCAPED[c[0]], s[0]), text)
    lines = [f"**Status:** {clean(visible['summary'], ())}", f"**Waiting on:** {WAITING[visible['waiting_on']]}"]
    if visible.get("cause"):
        lines.append(f"**Cause:** {clean(visible['cause'], ())}")
    return f"{MARKER}{text} -->\n\n" + "\n\n".join(lines)


def render(state, visible):
    """A comment of the status alone."""
    return alone(section(state, visible))


def alone(status):
    return f"{poll_replies.WRITER_NOTE}\n\n{status}"


def replaced(body, status):
    """The body of the comment that holds the status, with status from section in place of its own. A reply that carries the
    status keeps its text and its marker; a comment of the status alone is made again."""
    body = body.replace("\r\n", "\n").strip()
    if MARKER in body and (tail := REPLY_END.search(body)):
        return body[:body.index(MARKER)] + status + tail[0]
    return alone(status)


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
