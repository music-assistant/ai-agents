"""Tests for review_answer.py, the shapes of the review legs' answers. Run: python -m pytest scripts/test_review_answer.py"""

import copy
import json
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import review_answer  # noqa: E402

GROK = {"severity": "problem", "file": "a.py", "line": 3, "explanation": "It breaks."}
SAGE = {**GROK, "principle": "Keep it simple.", "citation_url": "https://music-assistant.github.io/pr-triage/simple.md"}
FINDING = {**GROK, "fix": None}
EARLIER = {"point": "The old point.", "status": "still-open", "file": "a.py", "line": 7}
FACT = {"fact": "Every provider calls it.", "file": "b.py", "line": None}
UNREAD = {"file": "uv.lock", "why": "a lockfile"}
CLAUDE = {"findings": [FINDING, {**FINDING, "line": None, "fix": "Do this."}], "earlier": [EARLIER, {**EARLIER, "file": None, "line": None, "status": "fixed"}],
          "blast_radius": [FACT], "unread": [UNREAD], "summary": "One problem."}


def error(words):
    """The one fixed error that has these words."""
    found = [text for text in review_answer.ERRORS if words in text]
    assert len(found) == 1, words
    return found[0]


def wrong(errors):
    return bool(errors) and len(errors) == len(set(errors)) and all(text in review_answer.ERRORS for text in errors)


# ---- Grok and Sage ----

def test_good_findings_have_no_errors():
    assert review_answer.leg_errors([], "grok") == review_answer.leg_errors([], "sage") == []
    assert review_answer.leg_errors([GROK, {**GROK, "line": None, "severity": "critical"}, {**GROK, "severity": "minor"}], "grok") == []
    assert review_answer.leg_errors([SAGE] * 50, "sage") == []
    assert review_answer.leg_errors([{**GROK, "explanation": "a" * 1000, "file": "f" * 1000}], "grok") == []


WRONG_FINDINGS = [
    ("grok", None, "one JSON array"), ("grok", {"findings": []}, "one JSON array"), ("grok", "[]", "one JSON array"),
    ("grok", [GROK] * 51, "at most 50 findings"),
    ("grok", [{**GROK, "severity": "major"}], "severity must be"), ("grok", [{**GROK, "severity": None}], "severity must be"),
    ("grok", [{**GROK, "line": "3"}], "line must be"), ("grok", [{**GROK, "line": 3.0}], "line must be"), ("grok", [{**GROK, "line": True}], "line must be"),
    ("grok", [{**GROK, "line": 0}], "line must be"), ("grok", [{**GROK, "line": -1}], "line must be"), ("grok", [{**GROK, "line": 2 ** 63}], "line must be"),
    ("grok", [{k: v for k, v in GROK.items() if k != "line"}], "keys severity, file, line and explanation"),
    ("grok", [{**GROK, "more": 1}], "keys severity, file, line and explanation"), ("grok", [SAGE], "keys severity, file, line and explanation"),
    ("grok", [None], "keys severity, file, line and explanation"), ("grok", [[GROK]], "keys severity, file, line and explanation"),
    ("grok", [{**GROK, "explanation": "a" * 1001}], "explanation must be"), ("grok", [{**GROK, "explanation": " "}], "explanation must be"),
    ("grok", [{**GROK, "explanation": None}], "explanation must be"), ("grok", [{**GROK, "file": None}], "the file of a finding"),
    ("grok", [{**GROK, "file": "f" * 1001}], "the file of a finding"),
    ("sage", [GROK], "citation_url, and no others"), ("sage", [{**SAGE, "fix": None}], "citation_url, and no others"),
    ("sage", [{**SAGE, "principle": None}], "principle and citation_url must be"), ("sage", [{**SAGE, "citation_url": "u" * 1001}], "principle and citation_url must be"),
    ("sage", [SAGE, {**SAGE, "severity": "high"}], "severity must be")]


@pytest.mark.parametrize("leg, findings, words", WRONG_FINDINGS, ids=range(len(WRONG_FINDINGS)))
def test_a_wrong_finding_is_told_in_fixed_words(leg, findings, words):
    assert review_answer.leg_errors(findings, leg) == [error(words)]


def test_every_wrong_thing_is_told_once():
    errors = review_answer.leg_errors([{**GROK, "severity": "x", "line": "x"}, {**GROK, "severity": "y"}, {"x": 1}], "grok")
    assert errors == [error("keys severity, file, line and explanation"), error("severity must be"), error("line must be")]


# ---- Claude ----

def changed(**more):
    return {**copy.deepcopy(CLAUDE), **more}


def test_a_good_answer_has_no_errors():
    assert review_answer.claude_errors(CLAUDE) == []
    assert review_answer.claude_errors(changed(findings=[], earlier=[], blast_radius=[], unread=[], summary="")) == []
    assert review_answer.claude_errors(changed(findings=[{**FINDING, "explanation": "a" * 1000, "fix": "b" * 1000}] * 13)) == []


WRONG_ANSWERS = [
    (None, "keys findings, earlier"), ([CLAUDE], "keys findings, earlier"), ({}, "keys findings, earlier"), (changed(more=1), "keys findings, earlier"),
    ({k: v for k, v in CLAUDE.items() if k != "unread"}, "keys findings, earlier"),
    (changed(findings=None), "must be lists"), (changed(earlier={}), "must be lists"), (changed(blast_radius="x"), "must be lists"), (changed(unread=1), "must be lists"),
    (changed(findings=[FINDING] * 51), "at most 50 findings"),
    (changed(findings=[GROK]), "explanation and fix, and no others"), (changed(findings=[{**FINDING, "more": 1}]), "explanation and fix, and no others"),
    (changed(findings=[{**FINDING, "severity": "Critical"}]), "severity must be"), (changed(findings=[{**FINDING, "line": "1"}]), "line must be"),
    (changed(findings=[{**FINDING, "explanation": "a" * 1001}]), "explanation must be"), (changed(findings=[{**FINDING, "fix": ""}]), "fix must be"),
    (changed(findings=[{**FINDING, "fix": "b" * 1001}]), "fix must be"), (changed(findings=[{**FINDING, "fix": 1}]), "fix must be"),
    (changed(earlier=[{**EARLIER, "status": "open"}]), "status must be"), (changed(earlier=[{**EARLIER, "status": None}]), "status must be"),
    (changed(earlier=[{**EARLIER, "more": 1}]), "keys point, status, file and line"), (changed(earlier=["x"]), "keys point, status, file and line"),
    (changed(earlier=[{**EARLIER, "point": ""}]), "a point must be"), (changed(earlier=[{**EARLIER, "file": 1}]), "an earlier point's file"),
    (changed(earlier=[{**EARLIER, "line": 1.5}]), "line must be"),
    (changed(blast_radius=[{k: v for k, v in FACT.items() if k != "file"}]), "keys fact, file and line"), (changed(blast_radius=[{**FACT, "fact": None}]), "a fact must be"),
    (changed(blast_radius=[{**FACT, "file": None}]), "the file of a finding"), (changed(blast_radius=[{**FACT, "line": False}]), "line must be"),
    (changed(unread=[{"file": "x"}]), "keys file and why"), (changed(unread=[{**UNREAD, "why": ""}]), "why must be"), (changed(unread=[{**UNREAD, "file": None}]), "the file of a finding"),
    (changed(summary=None), "summary must be"), (changed(summary="a" * 1001), "summary must be"),
    (changed(findings=[{**FINDING, "explanation": "a" * 1000, "fix": "b" * 1000}] * 15), "the whole must have at most 30000"),
    (changed(unread=[{"file": "f" * 1000, "why": "w" * 1000}] * 20), "the whole must have at most 30000")]


@pytest.mark.parametrize("answer, words", WRONG_ANSWERS, ids=range(len(WRONG_ANSWERS)))
def test_a_wrong_answer_is_told_in_fixed_words(answer, words):
    assert review_answer.claude_errors(answer) == [error(words)]


def test_the_whole_is_counted_as_compact_json():
    """Exactly at the limit as compact JSON, far over it in the default form."""
    last = {"file": "", "why": "w"}
    answer = changed(findings=[], earlier=[], blast_radius=[], unread=[{"file": "é" * 1000, "why": "w" * 1000}] * 14 + [last], summary="")
    room = 30000 - len(json.dumps(answer, ensure_ascii=False, separators=(",", ":")))
    last["file"], answer["summary"] = "é" * min(room, 1000), "s" * (room - min(room, 1000))
    assert 1000 < room < 1900 and len(json.dumps(answer, ensure_ascii=False, separators=(",", ":"))) == 30000
    assert review_answer.claude_errors(answer) == [] and len(json.dumps(answer)) > 30000
    answer["summary"] += "s"
    assert review_answer.claude_errors(answer) == [error("the whole must have at most 30000")]


# ---- whatever comes ----

def deep(depth):
    value = []
    for _ in range(depth):
        value = [value]
    return value


ODD = [None, True, 1, 1.5, "", [], {}, [None], [[]], [{}], {"findings": {}}, deep(sys.getrecursionlimit() * 5), 10 ** 5000,
       [{"severity": [], "line": {}, "file": deep(5000)}]]


def fixed(errors):
    return isinstance(errors, list) and all(text in review_answer.ERRORS for text in errors)


@pytest.mark.parametrize("value", ODD, ids=range(len(ODD)))
def test_no_value_makes_the_checks_raise(value):
    for leg in ("grok", "sage"):
        assert fixed(review_answer.leg_errors(value, leg)) and fixed(review_answer.leg_errors([{**SAGE, "explanation": value}], leg))
    assert wrong(review_answer.claude_errors(value))
    for name in CLAUDE:
        assert fixed(review_answer.claude_errors(changed(**{name: value})))
    for name in (*FINDING, "more"):
        assert fixed(review_answer.claude_errors(changed(findings=[{**FINDING, name: value}])))
    for name, part in (("earlier", EARLIER), ("blast_radius", FACT), ("unread", UNREAD)):
        for key in part:
            assert fixed(review_answer.claude_errors(changed(**{name: [{**part, key: value}]})))


def test_the_errors_are_as_short_as_the_prompt_can_take():
    assert sum(map(len, review_answer.ERRORS)) < 2000 and len(set(review_answer.ERRORS)) == len(review_answer.ERRORS)


def test_the_shape_check_needs_nothing_but_python(tmp_path):
    (tmp_path / "review_answer.py").write_bytes((HERE / "review_answer.py").read_bytes())
    code = "import sys; sys.path.insert(0, sys.argv[1]); import review_answer; print(review_answer.leg_errors(None, 'grok') != [], review_answer.claude_errors([]) != [])"
    done = subprocess.run([sys.executable, "-I", "-c", code, str(tmp_path)], capture_output=True, text=True)
    assert (done.stdout.strip(), done.stderr) == ("True True", "")
