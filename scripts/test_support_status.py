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


def test_body_is_the_note_the_status_and_the_marker():
    body = support_status.render(STATE, VISIBLE)
    assert body.startswith(f"{poll_replies.WRITER_NOTE}\n\n")
    assert "Needs your log." in body and "Waiting on" in body and "you" in body and "The provider token expired." in body
    assert body.rstrip().endswith(" -->") and support_status.MARKER in body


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
    visible, hidden = body.split(support_status.MARKER)
    assert "<!--" not in visible and hidden.count("-->") == 1 and hidden.count("<") == 0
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
