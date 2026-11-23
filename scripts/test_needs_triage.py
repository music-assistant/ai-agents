"""Tests for needs_triage.py. Run: python -m pytest scripts/test_needs_triage.py"""

import os
import sys
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import needs_triage as nt  # noqa: E402

SINCE = datetime(2026, 11, 19, 10, 0, tzinfo=timezone.utc)
PERSON = {"__typename": "User", "login": "OzGav"}
BOT = {"__typename": "Bot", "login": "copilot-pull-request-reviewer"}
MARLEY = {"__typename": "User", "login": "Bot-MArley"}


def pr(**kw):
    base = {"number": 1, "title": "t", "isDraft": False, "headRefOid": "h2", "lastEditedAt": None, "editor": None,
            "author": {"login": "someone"}, "comments": {"nodes": []}, "reviews": {"nodes": []},
            "timelineItems": {"nodes": []}}
    base.update(kw)
    return base


def test_people_activity_counts_and_bots_dont():
    p = pr(comments={"nodes": [{"createdAt": "2026-11-19T10:30:00Z", "author": BOT},
                               {"createdAt": "2026-11-19T10:31:00Z", "author": MARLEY}]},
           reviews={"nodes": [{"submittedAt": "2026-11-19T10:32:00Z", "author": BOT}]})
    assert nt.activity_reasons(p, SINCE) == []
    p["comments"]["nodes"].append({"createdAt": "2026-11-19T10:40:00Z", "author": PERSON})
    assert nt.activity_reasons(p, SINCE) == ["new comment"]


def test_old_activity_and_edits_by_bots_dont_count():
    p = pr(comments={"nodes": [{"createdAt": "2026-11-19T09:59:00Z", "author": PERSON}]},
           lastEditedAt="2026-11-19T10:30:00Z", editor=BOT)
    assert nt.activity_reasons(p, SINCE) == []
    p["editor"] = PERSON
    assert nt.activity_reasons(p, SINCE) == ["description edited"]


def test_state_reasons():
    assert nt.state_reasons("server#1", pr(), None) == ["not reviewed yet"]
    assert nt.state_reasons("server#1", pr(), {"reviewed_head_sha": "h2"}) == []
    assert nt.state_reasons("server#1", pr(), {"reviewed_head_sha": "h1"}) == ["new commit"]
    entry = {"reviewed_head_sha": "h2", "review_incomplete": True, "incomplete_retry_head": "h2",
             "gpt": {"status": "failed"}, "post_failed": {"head": "h2", "attempts": 3}}
    assert nt.state_reasons("server#1", pr(), entry) == ["gpt review failed"]


def test_requests_only_for_current_head():
    poller = {"merge_requests": {"server#1": {"head_sha": "h1", "time": "2026-11-19T10:30:00Z"}},
              "approve_requests": {"server#1": {"head_sha": "h2", "time": "2026-11-19T10:30:00Z"}}}
    assert nt.request_reasons("server#1", "h2", poller, {}, SINCE) == ["approve requested"]


def test_numbers_reads_every_link_style():
    assert nt.numbers(["6682", "music-assistant/support#6892", 7033, "#12", "x"]) == [6682, 6892, 7033, 12]


def commit(oid, headline="Fix it", parents=1):
    return {"commit": {"oid": oid, "messageHeadline": headline, "parents": {"totalCount": parents}}}


def test_base_merge_only_is_its_own_reason():
    merge = commit("h2", "Merge branch 'dev' into feature", 2)
    p = pr(commits={"nodes": [commit("h1"), merge]})
    assert nt.state_reasons("server#1", p, {"reviewed_head_sha": "h1"}) == ["base branch merged in"]
    p = pr(commits={"nodes": [commit("h1"), merge, commit("h3")]}, headRefOid="h3")
    assert nt.state_reasons("server#1", p, {"reviewed_head_sha": "h1"}) == ["new commit"]
    p = pr(commits={"nodes": [merge]})
    assert nt.state_reasons("server#1", p, {"reviewed_head_sha": "h0"}) == ["new commit"]


RUN = datetime(2026, 11, 20, 19, 43, tzinfo=timezone.utc)


def test_wake_ups_without_a_saved_state_count_as_misses():
    saved = {"fired_at": "2026-11-20T19:42:00+00:00"}
    assert nt.after_wake(saved, RUN, True, 3, False)["misses"] == 0
    unsaved = {"fired_at": "2026-11-20T22:42:00+00:00", "misses": 1}
    gate = nt.after_wake(unsaved, RUN, True, 3, False)
    assert gate["misses"] == 2 and gate["fired_at"] == nt.NOW.isoformat()
    failed = nt.after_wake(saved, RUN, False, 3, False)
    assert failed["misses"] == 1 and failed["fired_at"] == saved["fired_at"]


def test_alarm_fields_survive_a_wake_up_and_clear_after_a_saved_run():
    gate = {"fired_at": "2026-11-21T00:50:00+00:00", "misses": 2, "alarm_at": "2026-11-21T00:50:00+00:00",
            "alarm_last_run": RUN.isoformat(), "alarm_issue": None}
    assert nt.after_wake(gate, RUN, True, 3, False)["alarm_at"] == gate["alarm_at"]
    assert nt.clear_alarm("music-assistant/pr-triage", "t", dict(gate), RUN) is False
    later = datetime(2026, 11, 23, 13, 44, tzinfo=timezone.utc)
    cleared = dict(gate)
    assert nt.clear_alarm("music-assistant/pr-triage", "t", cleared, later) is True
    assert "alarm_at" not in cleared and cleared["misses"] == 0
