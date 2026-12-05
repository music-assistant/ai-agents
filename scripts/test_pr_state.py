"""Tests of one PR's state entry. Run: python -m pytest scripts/test_pr_state.py"""

import os
import sys
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pr_state as ps  # noqa: E402

NOW = datetime(2026, 12, 5, 12, 0, tzinfo=timezone.utc)
HEAD = "a" * 40
KEY = "server#7"
TEAM = ["kahrendt", "OzGav"]


def entry(**over):
    base = {"request_id": "r1", "attempt": 1, "action": "push", "head_sha": HEAD, "read_all": True,
            "legs": {"claude": "ok", "grok": "ok", "sage": "ok"}, "judge": "ok", "verdict": "almost-ready", "posted": []}
    return {**base, **over}


def pull(**over):
    base = {"title": "Add x", "user": {"login": "dev"}, "draft": False, "head": {"sha": HEAD}, "base": {"ref": "dev"},
            "additions": 10, "deletions": 5, "mergeable_state": "clean", "author_association": "CONTRIBUTOR"}
    return {**base, **over}


def gate(ended=()):
    return {"pushes": {}, "starts": [], "ended": list(ended), "cutoffs": {}, "attempts": []}


POLLER = {"muted": [], "approve_requests": {}, "merge_requests": {}}


def build(log, p=None, reviews=(), judge=None, posted=None, poller=POLLER, g=None):
    return ps.entry_of(KEY, p or pull(), list(reviews), log, judge, posted, poller, g or gate(), TEAM, NOW)


def test_latest_ok_entry_for_head_wins():
    log = [entry(), entry(action="refresh", judge="failed", verdict=None, request_id="r2")]
    assert ps.current(log, HEAD)["verdict"] == "almost-ready"
    assert build(log)["verdict"] == "almost ready"


def test_no_current_entry():
    out = build([entry(head_sha="b" * 40)])
    assert out["verdict"] is None and out["reviewed_head_sha"] is None


def test_size_thresholds():
    sizes = {n: ps.size_of({"additions": n, "deletions": 0}) for n in (49, 50, 299, 300, 999, 1000)}
    assert sizes == {49: "S", 50: "M", 299: "M", 300: "L", 999: "L", 1000: "XL"}
    assert ps.size_of({"additions": 600, "deletions": 400}) == "XL"


def test_flags_from_entry():
    out = build([entry(read_all=False, legs={"claude": "ok", "grok": "failed", "sage": "ok"})])
    assert out["no_gpt_review"] is True and out["review_incomplete"] is True and out["no_sage_review"] is False
    assert build([entry(legs={"claude": "ok", "grok": "failed", "sage": "ok"})])["review_incomplete"] is False
    assert build([entry(legs={"claude": "failed", "grok": "ok", "sage": "ok"})])["review_incomplete"] is True
    assert build([entry()])["review_incomplete"] is False
    assert build([entry(read_all=False)])["review_incomplete"] is True
    assert build([entry()], pull(mergeable_state="dirty"))["merge_conflict"] is True
    assert build([entry()], pull(mergeable_state="behind"))["behind"] is True


def test_approval_blocked_only_when_ready():
    blocked = ["not tested on real hardware"]
    assert build([entry(verdict="ready-to-merge", blocked=blocked)])["approval_blocked"] == "not tested on real hardware"
    assert build([entry(verdict="almost-ready", blocked=blocked)])["approval_blocked"] is None
    assert build([entry(verdict="ready-to-merge")])["approval_blocked"] is None


def test_badges_order_and_values():
    log = [entry(legs={"claude": "ok", "grok": "failed", "sage": "failed"},
                 open_points=[{"point": "p", "raised_by": ["kahrendt"], "team": True}])]
    judge = {"status": "ok", "answer": {"spec": [{"requirement": "a", "status": "met"}, {"requirement": "b", "status": "not-met"},
                                                {"requirement": "c", "status": "not-applicable"}]}}
    ended = [{"request": {"repo": "server", "pr": 7, "head_sha": HEAD}, "outcome": "gave-up", "judge": "failed"}]
    poller = {"muted": [KEY], "approve_requests": {KEY: {"head_sha": HEAD}}, "merge_requests": {KEY: {"head_sha": HEAD}}}
    reviews = [{"user": {"login": "kahrendt"}, "state": "APPROVED", "commit_id": HEAD}]
    out = build(log, pull(author_association="FIRST_TIMER"), reviews, judge, poller=poller, g=gate(ended))
    assert out["badges"] == ["review failed on Actions", "no GPT review", "no Sage review", "open maintainer point",
                             "maintainer approved", "muted", "approve requested", "merge requested", "spec 1/2",
                             "first-time contributor"]


def test_no_badges_for_a_clean_pr():
    assert build([entry()])["badges"] == []


def test_review_failed_from_an_incomplete_head_without_ok_entry():
    log = [entry(outcome="incomplete", judge="failed", verdict=None)]
    assert build(log)["badges"] == ["review failed on Actions"]
    assert "review failed on Actions" not in build([*log, entry()])["badges"]


def test_other_head_requests_and_approvals_dont_count():
    poller = {"muted": [], "approve_requests": {KEY: {"head_sha": "c" * 40}}, "merge_requests": {}}
    reviews = [{"user": {"login": "kahrendt"}, "state": "APPROVED", "commit_id": "c" * 40}]
    assert build([entry()], reviews=reviews, poller=poller)["badges"] == []


def test_auto_approved_at_from_bot_review():
    reviews = [{"user": {"login": "Bot-MArley"}, "state": "APPROVED", "submitted_at": "2026-12-04T10:00:00Z", "commit_id": "old"},
               {"user": {"login": "Bot-MArley"}, "state": "COMMENTED", "submitted_at": "2026-12-05T10:00:00Z"},
               {"user": {"login": "someone"}, "state": "APPROVED", "submitted_at": "2026-12-05T11:00:00Z"}]
    assert build([entry()], reviews=reviews)["auto_approved_at"] == "2026-12-04T10:00:00Z"
    assert build([entry()])["auto_approved_at"] is None


def test_posted_and_spec_and_optional_fields():
    judge = {"answer": {"spec": [{"requirement": "a", "status": "met", "evidence": "e"}]}}
    out = build([entry(schema={"x@y": 3})], judge=judge, posted={"url": "u", "head_sha": HEAD})
    assert out["posted"] == "u" and out["schema"] == {"x@y": 3} and out["spec"] == judge["answer"]["spec"]
    assert out["open_points"] == [] and out["hardware"] is None and out["request_id"] == "r1"
    assert build([entry()], posted={"url": "u", "head_sha": "c" * 40})["posted"] is None
