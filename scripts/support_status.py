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
PULLS = "https://github.com/music-assistant/server/pull/"
BUILD = re.compile(r"[0-9]+\.[0-9]+\.[0-9]+(?:\.dev[0-9]+|b[0-9]+|rc[0-9]+)?")  # a server release's tag
# A fix's stages: open for review, merged but in no release, in a release the reporter was asked to test, what they said, or closed
STAGES = ("review", "merged", "testing", "confirmed", "still-broken", "closed")
TESTED = {"FTBC_CONFIRMED": "confirmed", "FTBC_STILL_BROKEN": "still-broken"}  # the writer's verdict on the reporter's test
TESTING = "Fix to be Confirmed"  # support's label while the reporter tests a build, which its sweep never reminds or closes


def section(state, visible):
    """The status: the hidden state, then what it shows. The JSON holds no "-", "<" or ">" in a string, so that nothing in it can
    end the HTML comment."""
    text = json.dumps(state, separators=(",", ":"))
    text = STRING.sub(lambda s: re.sub("[-<>]", lambda c: ESCAPED[c[0]], s[0]), text)
    lines = [f"**Status:** {clean(visible['summary'], ())}", f"**Waiting on:** {WAITING[visible['waiting_on']]}"]
    if visible.get("cause"):
        lines.append(f"**Cause:** {clean(visible['cause'], ())}")
    if fix := fix_of(state):
        lines.append(f"**Fix:** {fix_line(fix)}")
    return f"{MARKER}{text} -->\n\n" + "\n\n".join(lines)


def fix_of(state):
    """The server PR the status follows, or None when it follows none or its record isn't one."""
    fix = state.get("fix_pr")
    if not (isinstance(fix, dict) and set(fix) == {"number", "ours", "stage", "build", "superseded"} and is_number(fix["number"])
            and isinstance(fix["ours"], bool) and fix["stage"] in STAGES and (fix["superseded"] is None or is_number(fix["superseded"]))):
        return None
    # A build exactly from the request to test it on
    tested = fix["stage"] in ("testing", "confirmed", "still-broken")
    if not (isinstance(fix["build"], str) and BUILD.fullmatch(fix["build"]) if tested else fix["build"] is None):
        return None
    return fix


def waits_on_team(fix):
    """Whether a maintainer has the next step: everything but a release the reporter was asked to test."""
    return fix is not None and fix["stage"] != "testing"


def fix_line(fix):
    number, build = fix["number"], fix["build"]
    said = {"review": "in review", "merged": "merged, not in a release yet", "testing": f"in {build}, to be confirmed",
            "confirmed": f"confirmed working in {build}", "still-broken": f"still broken in {build}", "closed": "closed without merging"}
    line = f"[music-assistant/server#{number}]({PULLS}{number}), {said[fix['stage']]}"
    return line + (f", in place of music-assistant/server#{fix['superseded']}" if fix["superseded"] else "")


def is_number(value):
    """A PR or issue number as GitHub gives one."""
    return type(value) is int and 0 < value < 2 ** 31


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
