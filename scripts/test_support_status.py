"""Tests for support_status.py. Run: python -m pytest scripts/test_support_status.py"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import poll_replies  # noqa: E402
import support_status  # noqa: E402

STATE = {"v": 1, "verdict": "config", "confidence": "high", "waiting_on": "reporter", "asks": 1, "last_comment": 42,
         "fix_pr": None, "repro": None, "updated": "2026-12-08T10:00:00Z"}
VISIBLE = {"summary": "Needs your log.", "cause": "The provider token expired.", "waiting_on": "reporter"}


def test_round_trip():
    assert support_status.parse(support_status.render(STATE, VISIBLE)) == STATE


def test_body_is_the_note_the_marker_and_the_status():
    body = support_status.render(STATE, VISIBLE)
    assert body.startswith(f"{poll_replies.WRITER_NOTE}\n\n{support_status.MARKER}")
    assert body.endswith(" -->\n\n**Status:** Needs your log.\n\n**Waiting on:** you\n\n**Cause:** The provider token expired.")


def test_waiting_words():
    for key, word in {"reporter": "you", "team": "a maintainer", "marley": "Bot-MArley", "release": "the next release"}.items():
        assert f"**Waiting on:** {word}" in support_status.render(STATE, VISIBLE | {"waiting_on": key})


def test_no_cause_no_cause_line():
    assert "Cause" not in support_status.render(STATE, VISIBLE | {"cause": None})


def test_model_text_with_html_comment_ends_keeps_the_json_and_the_visible_part():
    body = support_status.render(STATE | {"verdict": "x"}, {"summary": "a --> b <!-- c", "cause": None, "waiting_on": "reporter"})
    assert support_status.parse(body)["verdict"] == "x"
    assert body.count("<!--") == 1


def test_html_comment_ends_in_the_state_and_cause_stay_out_of_the_json():
    body = support_status.render(STATE | {"verdict": "a --> b <!-- c"}, VISIBLE | {"cause": "x --> y <!-- z"})
    hidden, visible = body.split(support_status.MARKER)[1].split(" -->", 1)
    assert "<!--" not in visible and "-->" not in hidden and "<" not in hidden
    assert support_status.parse(body)["verdict"] == "a --> b <!-- c"


def test_broken_or_missing_json_is_empty():
    assert support_status.parse("no marker here") == {}
    assert support_status.parse(f"hi\n{support_status.MARKER}{{broken -->") == {}
    assert support_status.parse(f"hi\n{support_status.MARKER}[1, 2] -->") == {}


def test_find_takes_the_first_comment_of_the_bot_with_the_marker():
    body = support_status.render(STATE, VISIBLE)
    comments = [{"id": 1, "user": {"id": 5}, "body": body}, {"id": 2, "user": {"id": poll_replies.BOT_ID}, "body": "plain"},
                {"id": 3, "user": {"id": poll_replies.BOT_ID}, "body": body}, {"id": 4, "user": {"id": poll_replies.BOT_ID}, "body": body}]
    assert support_status.find(comments)["id"] == 3


def test_a_marker_in_someone_elses_comment_is_not_ours():
    assert support_status.find([{"id": 1, "user": {"id": 5}, "body": support_status.render(STATE, VISIBLE)}]) is None


REPLY = f"{poll_replies.WRITER_NOTE}\n\nThanks, @dave!\n\n---\n\n"
TAIL = "\n\n<!-- marley support-7-new-abc issue reply -->"


def test_a_reply_that_carries_the_status_keeps_its_text_and_marker_when_the_status_changes():
    body = REPLY + support_status.section(STATE, VISIBLE) + TAIL
    assert support_status.parse(body) == STATE and support_status.find([{"id": 1, "user": {"id": poll_replies.BOT_ID}, "body": body}])
    status = support_status.section(STATE | {"asks": 2}, VISIBLE | {"summary": "Got the log."})
    assert support_status.replaced(body.replace("\n", "\r\n"), status) == REPLY + status + TAIL


def test_a_status_alone_is_made_again_also_an_old_one_with_its_marker_last():
    status = support_status.section(STATE, VISIBLE)
    old = f"{poll_replies.WRITER_NOTE}\n\n**Status:** Before.\n\n**Waiting on:** you\n\n{support_status.MARKER}{{\"v\":1}} -->"
    assert support_status.replaced(old, status) == support_status.render(STATE, VISIBLE)
    assert support_status.replaced(support_status.render(STATE, VISIBLE | {"summary": "Before."}), status) == support_status.render(STATE, VISIBLE)
