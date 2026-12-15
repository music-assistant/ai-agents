"""Tests for support_answer.py, the shape of a support answer and of its check. Run: python -m pytest scripts/test_support_answer.py"""

import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import support_answer  # noqa: E402

GATHERED = {"issue": 42, "reporter": "rep", "team": ["lead1"], "people": ["rep"], "codeowners": ["owner"],
            "provider_labels": ["sonos", "spotify"], "repo_labels": ["sonos", "spotify", "bug"], "status_comment_id": None, "write": True}
GOOD = {
    "verdict": "NEEDS_REPORTER_INFO", "confidence": "likely", "reply": "Could you attach the diagnostics file?", "providers": ["sonos"],
    "state": "waiting-for-user", "duplicate_of": None, "ping_codeowners": False, "team_took_over": False,
    "status": {"summary": "Waiting for the diagnostics", "waiting_on": "reporter", "cause": None},
    "reproduce": None, "summary": "Asked for the diagnostics file",
}


def errors(**changed):
    return support_answer.answer_errors({**GOOD, **changed}, GATHERED)


def test_a_good_answer_has_no_errors():
    assert errors() == []
    assert errors(reproduce={"steps": "Play a radio station", "evidence": "The traceback in log.md", "paths": ["music_assistant/providers/sonos"]}) == []
    assert errors(verdict="CONFIRMED_FROM_CODE", confidence="certain", state="needs-attention",
                  status={"summary": "s", "waiting_on": "team", "cause": "The player ID is read before it is set."}) == []


def test_the_verdicts_are_the_plans():
    assert support_answer.VERDICTS == (
        "NEEDS_REPORTER_INFO", "NOT_A_BUG", "FEATURE_REQUEST", "DUPLICATE", "COMMUNITY_PROVIDER", "ALREADY_FIXED", "FIXED_BY_OPEN_PR",
        "CONFIRMED_FROM_CODE", "LIKELY_CAUSE", "NEEDS_DECISION", "NEEDS_HARDWARE_TEST", "FTBC_CONFIRMED", "FTBC_STILL_BROKEN", "NOTHING_TO_SAY")


def test_reply_may_be_null_only_for_nothing_to_say_or_a_team_takeover():
    assert errors(reply=None)
    assert errors(verdict="NOTHING_TO_SAY", reply=None) == []
    assert errors(team_took_over=True, reply=None) == []
    # And then it must be: nothing is posted, so nothing is written
    assert errors(verdict="NOTHING_TO_SAY")
    assert errors(team_took_over=True)


def test_providers_outside_the_gathered_labels_are_an_error():
    assert errors(providers=[]) == [] and errors(providers=["sonos", "spotify"]) == []
    for providers in (["bug"], ["Sonos"], ["sonos", "sonos"], "sonos", [["sonos"]], None):
        assert errors(providers=providers), providers


def test_duplicate_needs_duplicate_of_and_nothing_else_has_it():
    assert errors(verdict="DUPLICATE", duplicate_of=7) == []
    assert errors(verdict="DUPLICATE")
    assert errors(duplicate_of=7)
    for wrong in (0, -1, True, 7.0, "7", 42):
        assert errors(verdict="DUPLICATE", duplicate_of=wrong), wrong


@pytest.mark.parametrize("changed", [
    {"verdict": "REPRODUCED"}, {"verdict": None}, {"confidence": "sure"}, {"reply": ""}, {"reply": " "}, {"reply": "x" * 4001}, {"reply": 5},
    {"state": "duplicate"}, {"state": None}, {"ping_codeowners": 1}, {"team_took_over": "no"},
    {"status": None}, {"status": {"summary": "s", "waiting_on": "reporter"}}, {"status": {"summary": "x" * 301, "waiting_on": "reporter", "cause": None}},
    {"status": {"summary": "s", "waiting_on": "you", "cause": None}}, {"status": {"summary": "s", "waiting_on": "team", "cause": "x" * 1001}},
    {"status": {"summary": "s", "waiting_on": "team", "cause": ""}}, {"status": {"summary": "", "waiting_on": "team", "cause": None}},
    {"reproduce": {"steps": "s", "evidence": "e"}}, {"reproduce": {"steps": "s", "evidence": "e", "paths": "a.py"}},
    {"reproduce": {"steps": "", "evidence": "e", "paths": []}}, {"reproduce": {"steps": "s", "evidence": "e", "paths": ["a" * 301]}}, {"reproduce": []},
    {"summary": "x" * 301}, {"summary": ""}, {"summary": None}], ids=range(26))
def test_a_wrong_field_is_an_error(changed):
    assert errors(**changed)


@pytest.mark.parametrize("answer", [None, [], "x", {}, {**GOOD, "labels": []}, {k: v for k, v in GOOD.items() if k != "summary"}], ids=range(6))
def test_another_shape_is_one_error(answer):
    assert support_answer.answer_errors(answer, GATHERED) == [support_answer.ERRORS[0]]


def test_the_whole_has_a_limit():
    long = {"steps": "x" * 4000, "evidence": "x" * 4000, "paths": ["a" * 300] * 10}
    assert errors(reply="x" * 4000, reproduce=long, status={"summary": "x" * 300, "waiting_on": "team", "cause": "x" * 1000}) == []
    assert errors(reply="x" * 4000, reproduce={**long, "paths": ["a" * 300] * 50}) == ["the whole must have at most 20000 characters"]


@pytest.mark.parametrize("value", [None, 1, 1.5, True, "x", [], {}, [None], [[]], [{}], {"a": []}], ids=range(11))
def test_it_never_raises(value):
    for key in GOOD:
        assert isinstance(errors(**{key: value}), list)
    assert isinstance(errors(status={"summary": value, "waiting_on": value, "cause": value}), list)
    assert isinstance(errors(reproduce={"steps": value, "evidence": value, "paths": value}), list)
    assert isinstance(support_answer.check_errors({"verdict": value, "reason": value, "text": value}), list)


def test_errors_are_fixed_words():
    assert set(errors(verdict="EVIL", reply="EVIL" * 2000, providers=["EVIL"])) <= set(support_answer.ERRORS)
    assert not any("EVIL" in error for error in support_answer.ERRORS + support_answer.CHECK_ERRORS)


# ---- the check ----

def test_a_good_check_has_no_errors():
    assert not support_answer.check_errors({"verdict": "post", "reason": "No release claims.", "text": None, "evidence": []})
    for verdict in ("revise", "hold"):
        assert support_answer.check_errors({"verdict": verdict, "reason": "It asks for the version, which facts.md has.", "text": None}) == []
    assert support_answer.check_errors({"verdict": "revise", "reason": "r", "text": "Thanks! Could you ..."}) == []


@pytest.mark.parametrize("evidence", [None, {}, [None], [{"use": "now", "tag": "2.10.16", "quote": ""}]])
def test_post_needs_well_formed_evidence(evidence):
    assert support_answer.check_errors({"verdict": "post", "reason": "OK", "text": None, "evidence": evidence})


@pytest.mark.parametrize("target", ["2.11.0rc10", "2.11.0rc1.dev123", "12.11.0rc1"])
def test_an_upgrade_citation_must_match_the_whole_tag(target):
    notes = "\n## 2.11.0rc1 (RC, 2026-12-01) [later]\n\n> Added a setting\n"
    post = {"verdict": "post", "reason": "Checked.", "text": None,
            "evidence": [{"use": "upgrade", "tag": "2.11.0rc1", "quote": "Added a setting"}]}
    assert support_answer.version_verdict(post, f"Upgrade to {target}.", notes)["verdict"] == "revise"
    assert support_answer.version_verdict(post, "Upgrade to 2.11.0rc1.", notes) == post


@pytest.mark.parametrize("check", [
    None, [], {}, {"verdict": "post", "reason": "r"}, {"verdict": "post", "reason": "r", "text": None, "more": 1},
    {"verdict": "ok", "reason": "r", "text": None}, {"verdict": "post", "reason": "", "text": None}, {"verdict": "post", "reason": "x" * 501, "text": None},
    {"verdict": "post", "reason": None, "text": None}, {"verdict": "revise", "reason": "r", "text": ""}, {"verdict": "revise", "reason": "r", "text": "x" * 4001}],
    ids=range(11))
def test_a_wrong_check_is_an_error(check):
    found = support_answer.check_errors(check)
    assert found and set(found) <= set(support_answer.CHECK_ERRORS)
