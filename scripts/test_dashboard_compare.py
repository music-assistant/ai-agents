"""Tests for dashboard_compare.py: where the shadow dashboard disagrees with the routine's. Run: python -m pytest scripts/test_dashboard_compare.py"""

import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import dashboard_compare as cmp  # noqa: E402

NOW = datetime(2026, 12, 5, 12, 0, tzinfo=timezone.utc)
SINCE = "2026-12-05T05:00:00+00:00"


def entry(**over):
    return {"size": "S", "verdict": "ready to merge", "status": "needs maintainer attention", "attention_since": SINCE,
            "reviewed_head_sha": "a" * 40, "badges": [], **over}


def rows(text):
    return [line for line in text.splitlines() if line.startswith("| server#")]


def test_agreeing_pr_has_no_rows():
    text = cmp.compare({"server#1": entry()}, {"server#1": entry()}, NOW)
    assert text.startswith("# Compare, 2026-12-05 12:00 UTC")
    assert rows(text) == []
    assert "PRs compared: 1" in text and "Verdicts agreeing: 1, differing: 0" in text and "Statuses agreeing: 1, differing: 0" in text


def test_verdict_and_status_rows():
    theirs = entry(verdict="ready to merge", status="needs maintainer attention")
    ours = entry(verdict="almost ready", status="waiting for author")
    text = cmp.compare({"server#1": theirs}, {"server#1": ours}, NOW)
    assert "| server#1 | verdict | ready to merge | almost ready |" in rows(text)
    assert "| server#1 | status | needs maintainer attention | waiting for author |" in rows(text)
    assert "Verdicts agreeing: 0, differing: 1" in text and "Statuses agreeing: 0, differing: 1" in text


def test_known_gaps_not_rows():
    theirs = entry(badges=[*cmp.KNOWN_GAPS, "hardware test asked"])
    assert rows(cmp.compare({"server#1": theirs}, {"server#1": entry()}, NOW)) == []
    text = cmp.compare({"server#1": entry(badges=["approve requested"])}, {"server#1": entry(badges=["draft"])}, NOW)
    assert "| server#1 | badges | approve requested | draft |" in rows(text)


def test_attention_since_within_hour_agrees():
    close = entry(attention_since="2026-12-05T05:59:00+00:00")
    far = entry(attention_since="2026-12-05T07:00:01+00:00")
    assert rows(cmp.compare({"server#1": entry()}, {"server#1": close}, NOW)) == []
    assert len(rows(cmp.compare({"server#1": entry()}, {"server#1": far}, NOW))) == 1


def test_only_in_lists():
    text = cmp.compare({"server#1": entry(), "server#2": entry(), "server#9": {"closed": True}}, {"server#1": entry(), "server#3": entry()}, NOW)
    theirs, _, ours = text.partition("## Only here")
    assert "## Only in the routine" in theirs and "server#2" in theirs and "server#3" not in theirs and "server#9" not in theirs
    assert "server#3" in ours and "server#2" not in ours


def test_carried_counted_not_compared():
    text = cmp.compare({"server#1": entry()}, {"server#1": entry(verdict="almost ready")}, NOW, carried={"server#1"})
    assert rows(text) == [] and "Carried over: 1" in text and "PRs compared: 1" in text


def test_free_form_routine_entries_do_not_crash():
    theirs = {"server#1": {"title": "x"}, "server#2": "junk", "server#3": entry(badges="draft", attention_since="soon", behind="behind main")}
    ours = {"server#1": entry(), "server#2": entry(), "server#3": entry()}
    text = cmp.compare(theirs, ours, NOW)
    assert "| server#1 | verdict | - | ready to merge |" in rows(text)
    assert "| server#3 | attention_since | soon | " + SINCE + " |" in rows(text)


def test_cells_are_escaped():
    text = cmp.compare({"server#1": entry(badges=["a|b <x>"])}, {"server#1": entry()}, NOW)
    assert r"a\|b &lt;x&gt;" in text


def test_the_routines_draft_statuses_agree_with_draft():
    for routine_status in ("draft (not reviewed)", "draft, not reviewed", "draft"):
        text = cmp.compare({"server#1": entry(status=routine_status)}, {"server#1": entry(status="draft")}, NOW)
        assert rows(text) == [] and "Statuses agreeing: 1, differing: 0" in text
    text = cmp.compare({"server#1": entry(status="draft (not reviewed)")}, {"server#1": entry(status="waiting for author")}, NOW)
    assert "| server#1 | status | draft (not reviewed) | waiting for author |" in rows(text)


BEFORE, AFTER, PREVIOUS = "2026-12-05T03:00:00+00:00", "2026-12-05T09:00:00+00:00", "2026-12-05T06:00:00+00:00"


def action_rows(text):
    return [line for line in text.partition("## Actions")[2].splitlines() if line.startswith("| server#")]


def actions(theirs, last, key="server#1"):
    """The action rows with the previous run's entries `last` (None: a cold start)."""
    return action_rows(cmp.compare({key: theirs}, {key: entry()}, NOW, since=PREVIOUS, last=last))


def did(item):
    return cmp.routine_did(item, cmp.dashboard.when(PREVIOUS))


def test_routine_hardware_shapes():
    for shape in ({"status": "asked", "at": AFTER}, {"value": "asked", "at": AFTER}):
        assert did({"hardware_test": shape}) == {"ask hardware"}
    assert did({"hardware_test": {"status": "drafted", "at": AFTER}}) == {"draft"}
    assert did({"hardware_test": "drafted", "hardware_test_at": AFTER}) == {"draft"}
    for quiet in ("asked", "drafted", "not needed", "confirmed", {"status": "asked"}, {"status": "asked", "at": BEFORE}, {"status": "not needed", "at": AFTER},
                  {"status": "confirmed", "link": "u"}, {"status": "needed-unconfirmed"}, {"note": "x"}, {}, None, 7, ["asked"], {"status": None, "at": AFTER}):
        assert did({"hardware_test": quiet}) == set()


def test_routine_did_other_fields():
    assert did({"board_linked": [422], "board_offered": True, "board_created": "https://x/1"}) == set()
    merge = {"by": "a", "head_sha": "b", "time": AFTER}
    assert did({"merge_request": {**merge, "outcome": "queued"}}) == {"queue merge"}
    assert did({"merge_request": {**merge, "outcome": "queue-merge workflow failed: HTTP 403"}}) == {"queue merge"}
    assert did({"merge_request": {"by": "a", "head_sha": "b", "at": AFTER, "outcome": "queued"}}) == {"queue merge"}
    assert did({"merge_request": {**merge, "outcome": "blocked: no approval on the head; ask again"}}) == set()
    assert did({"merge_request": {**merge, "outcome": "Waiting: lint"}}) == set()
    assert did({"merge_request": {**merge, "outcome": ""}}) == set()
    assert did({"merge_request": {**merge, "outcome": "queued", "time": BEFORE}}) == set()
    assert did({"merge_request": "junk", "board_linked": 5}) == set()
    assert did({"author": "dependabot[bot]", "auto_approved_at": AFTER}) == {"approve bump"}
    assert did({"author": "dependabot[bot]", "auto_approved_at": BEFORE}) == set()
    assert did({"author": "someone", "auto_approved_at": AFTER}) == set()
    assert did("junk") == set()
    assert cmp.routine_did({"author": "dependabot[bot]", "auto_approved_at": AFTER}) == set()


def test_actions_section_rows():
    theirs = entry(author="dependabot[bot]", auto_approved_at=AFTER, board_offered=True, hardware_test={"status": "asked", "at": BEFORE})
    last = {"server#1": entry(planned=[{"action": "ask hardware", "detail": "x", "text": "t"}, {"action": "board link", "detail": "backlog#1"}])}
    text = cmp.compare({"server#1": theirs}, {"server#1": entry()}, NOW, since=PREVIOUS, last=last)
    assert "## Actions" in text
    assert "Routine-only rows need a time; not compared: board link, board offer, board create, and hardware asks, drafts or merge requests with no time." in text
    assert action_rows(text) == ["| server#1 | approve bump | did | - |", "| server#1 | ask hardware | - | would do |",
                                 "| server#1 | board link | - | would do |"]


def test_untimed_board_action_the_routine_has_is_agreement():
    # server#8720: the routine linked the backlog item, but board_linked carries no time
    last = {"server#1": entry(planned=[{"action": "board link", "detail": "backlog#613"}, {"action": "board offer", "detail": "x", "text": "t"}])}
    assert actions(entry(board_linked=[613], board_offered=True), last) == []
    assert actions(entry(board_linked=[613]), last) == ["| server#1 | board offer | - | would do |"]
    assert actions(entry(board_linked=[], board_offered=False), last) == ["| server#1 | board link | - | would do |",
                                                                          "| server#1 | board offer | - | would do |"]
    assert cmp.routine_has("junk") == set()


def test_planned_last_run_and_done_since_agree():
    theirs = entry(author="dependabot[bot]", auto_approved_at=AFTER)
    assert actions(theirs, {"server#1": entry(planned=[{"action": "approve bump", "detail": "a bot's dependency bump meets the rules"}])}) == []


def test_planned_last_run_but_not_done_is_would_do():
    assert actions(entry(), {"server#1": entry(planned=[{"action": "draft", "detail": "x"}])}) == ["| server#1 | draft | - | would do |"]


def test_done_since_but_not_planned_last_run_is_did():
    theirs = entry(author="dependabot[bot]", auto_approved_at=AFTER)
    assert actions(theirs, {"server#1": entry(planned=[])}) == ["| server#1 | approve bump | did | - |"]


def test_no_last_entry_no_rows():
    theirs = entry(author="dependabot[bot]", auto_approved_at=AFTER)
    assert actions(theirs, None) == [] and actions(theirs, {}) == [] and actions(theirs, {"server#2": entry(planned=[])}) == []
    assert actions(theirs, {"server#1": entry()}) == []  # a carried entry has no plan


def test_waiting_and_question_notes_are_not_actions():
    last = {"server#1": entry(planned=[{"action": "queue merge", "detail": "waiting: lint is still running", "note": True},
                                        {"action": "board offer", "detail": "question: can't tell where this belongs", "note": True}])}
    assert actions(entry(), last) == []


def test_backport_compared():
    text = cmp.compare({"server#1": entry(backport=True), "server#2": entry(backport=False), "server#3": entry(backport=None)},
                       {"server#1": entry(backport=True), "server#2": entry(backport=True), "server#3": entry(backport=False)}, NOW)
    assert "Backport agreeing: 2, differing: 1" in text
    assert "backport" not in cmp.KNOWN_GAPS


def test_carried_has_no_action_rows():
    theirs = entry(author="dependabot[bot]", auto_approved_at=AFTER, backport=True)
    last = {"server#1": entry(planned=[{"action": "draft", "detail": "x"}])}
    text = cmp.compare({"server#1": theirs}, {"server#1": entry()}, NOW, carried={"server#1"}, since=PREVIOUS, last=last)
    assert action_rows(text) == [] and "Backport agreeing: 0, differing: 0" in text
    assert action_rows(cmp.compare({"server#1": theirs}, {"server#1": entry()}, NOW, since=PREVIOUS, last=last)) == [
        "| server#1 | approve bump | did | - |", "| server#1 | draft | - | would do |"]


def test_done_since_that_the_shadow_would_have_done_too_is_no_row():
    # Ruling R17: the routine asked at :43 on a PR that changed at :30, after the shadow's run; the shadow, judging as if it hadn't, asks too
    theirs = entry(hardware_test={"status": "asked", "at": AFTER})
    text = cmp.compare({"server#1": theirs}, {"server#1": entry(if_undone=["ask hardware"])}, NOW, since=PREVIOUS, last={"server#1": entry(planned=[])})
    assert action_rows(text) == []


def test_done_since_that_the_shadow_wouldnt_do_even_undone_is_did():
    theirs = entry(hardware_test={"status": "asked", "at": AFTER})
    for ours in (entry(if_undone=["draft"]), entry(), entry(if_undone="ask hardware"), entry(if_undone=[None])):
        text = cmp.compare({"server#1": theirs}, {"server#1": ours}, NOW, since=PREVIOUS, last={"server#1": entry(planned=[])})
        assert action_rows(text) == ["| server#1 | ask hardware | did | - |"]


def test_compare_without_actions_in_github_mode():
    last = {"server#1": entry(planned=[{"action": "ask hardware", "detail": "x", "text": "t"}])}
    text = cmp.compare({"server#1": entry(size="XL"), "server#2": entry()}, {"server#1": entry()}, NOW, since=PREVIOUS, last=last, actions=False)
    assert "## Actions" not in text and "Backport" not in text and "| PR | action |" not in text and "Routine-only rows" not in text
    assert "| server#1 | size | XL | S |" in text and "## Only in the routine\n\n- server#2" in text
    assert "## Actions" in cmp.compare({"server#1": entry()}, {"server#1": entry()}, NOW, since=PREVIOUS, last=last)
