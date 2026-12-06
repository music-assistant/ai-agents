"""Tests for summary_answer.py and the summarise prompt. Run: python -m pytest scripts/test_summary_answer.py"""

import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import summary_answer  # noqa: E402

REQUEST = [{"id": 1, "key": "server#7", "issue": 9, "asked": "Does it work now?", "reply": "Yes, thanks"},
           {"id": 2, "key": "frontend#8", "issue": 10, "asked": "Can you test?", "reply": "Still broken"}]


def says(*items):
    return {"summaries": [{"id": i, "line": line} for i, line in items]}


def test_a_good_answer_has_no_errors():
    assert summary_answer.answer_errors(says((1, "reporter confirmed the fix"), (2, "reporter reports a new problem")), REQUEST) == []


def test_a_line_of_the_longest_length_is_right():
    assert summary_answer.answer_errors(says((1, "x" * 120), (2, "y")), REQUEST) == []


def test_a_missing_id_is_an_error():
    assert summary_answer.answer_errors(says((1, "ok")), REQUEST) == [summary_answer.ERRORS[5]]


def test_a_repeated_id_is_an_error():
    assert summary_answer.answer_errors(says((1, "ok"), (1, "again"), (2, "ok")), REQUEST) == [summary_answer.ERRORS[5]]


def test_an_unknown_id_is_an_error():
    assert summary_answer.answer_errors(says((1, "ok"), (3, "ok")), REQUEST) == [summary_answer.ERRORS[3]]


def test_a_long_line_is_an_error():
    assert summary_answer.answer_errors(says((1, "x" * 121), (2, "ok")), REQUEST) == [summary_answer.ERRORS[4]]


@pytest.mark.parametrize("line", ["", "  ", "a\nb", "a\rb", None, 5])
def test_a_line_that_isnt_one_plain_line_is_an_error(line):
    assert summary_answer.answer_errors(says((1, line), (2, "ok")), REQUEST) == [summary_answer.ERRORS[4]]


def test_an_extra_key_is_an_error():
    assert summary_answer.answer_errors({**says((1, "ok"), (2, "ok")), "more": []}, REQUEST) == [summary_answer.ERRORS[0]]


@pytest.mark.parametrize("answer", [None, [], "x", {}, {"summaries": None}, {"summaries": "x"}, {"summaries": [None]}, {"summaries": [{"id": 1}]},
                                    {"summaries": [{"id": 1, "line": "a", "x": 1}]}, {"summaries": [{"id": True, "line": "a"}]},
                                    {"summaries": [{"id": [1], "line": "a"}]}])
def test_whatever_the_answer_is_it_doesnt_raise(answer):
    assert summary_answer.answer_errors(answer, REQUEST)


@pytest.mark.parametrize("item, errors", [
    ({"id": 1, "line": "ok"}, []),
    ({"id": 2, "line": "ok"}, []),
    ({"id": 9, "line": "ok"}, [summary_answer.ERRORS[3]]),
    ({"id": True, "line": "ok"}, [summary_answer.ERRORS[3]]),
    ({"id": 1, "line": "a\nb"}, [summary_answer.ERRORS[4]]),
    ({"id": 1, "line": "x" * 121}, [summary_answer.ERRORS[4]]),
    ({"id": 1}, [summary_answer.ERRORS[2]]),
    ("x", [summary_answer.ERRORS[2]]),
])
def test_one_item_is_checked_by_itself(item, errors):
    assert summary_answer.item_errors(item, {1, 2}) == errors


def test_the_keys_and_the_line_length_are_fixed():
    assert summary_answer.KEYS == {"summaries"} and summary_answer.LINE == 120


def test_an_answer_with_a_good_line_and_a_bad_one_is_usable():
    assert summary_answer.usable_errors(says((1, "ok"), (9, "x")), REQUEST) == []
    assert summary_answer.usable_errors(says((1, "x" * 121), (2, "ok")), REQUEST) == []
    assert summary_answer.usable_errors(says((1, "ok")), REQUEST) == []


def test_an_answer_with_no_good_line_isnt_usable():
    assert summary_answer.usable_errors(says((9, "x")), REQUEST) == [summary_answer.ERRORS[3]]
    assert summary_answer.usable_errors(says(), REQUEST) == [summary_answer.ERRORS[5]]


@pytest.mark.parametrize("answer", [None, {}, {"summaries": None}, {**says((1, "ok")), "more": 1}])
def test_a_wrong_top_level_isnt_usable(answer):
    assert summary_answer.usable_errors(answer, REQUEST)
