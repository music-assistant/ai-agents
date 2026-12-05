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
