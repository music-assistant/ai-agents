"""Tests for refresh_requests.py. Run: python -m pytest scripts/test_refresh_requests.py"""

import os
import sys
from datetime import datetime, timedelta, timezone

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import refresh_requests as rr  # noqa: E402

NOW = datetime(2026, 12, 5, 12, 0, tzinfo=timezone.utc)
HEAD = "abc" + "0" * 37
SINCE = lambda key: NOW - timedelta(minutes=5)  # noqa: E731
JUDGED = lambda key, head: True  # noqa: E731  gpt-results holds an ok judge of every head


def gate(**kw):
    return {"pushes": {}, "starts": [], "ended": [], "cutoffs": {}, **kw}


def refresh(key="server#1", status="pending", queued=NOW, **kw):
    repo, number = key.split("#")
    rid = f"{repo}-{number}-refresh-{HEAD[:12]}-{queued:%y%m%d%H%M}"
    return rid, {"repo": repo, "pr": int(number), "action": "refresh", "head_sha": HEAD, "request_id": rid, "requested_by": "", "comments": [],
                 "status": status, "attempt": 1, "last": True, "queued_at": queued.isoformat(),
                 "started_at": NOW.isoformat() if status == "started" else None, "moved": 0, "tries": 0, **kw}


def test_wants_refresh_for_talk_only():
    g = gate()
    ids = rr.want(g, {"server#1": ["new comment"]}, {"server#1": HEAD}, set(), NOW, SINCE, JUDGED)
    assert len(ids) == 1 and __import__("re").fullmatch(r"server-1-refresh-abc[0-9a-f]{9}-\d{10}", ids[0])
    request = g["refreshes"][ids[0]]
    assert request["action"] == "refresh" and request["request_id"] == ids[0] and request["status"] == "pending"
    assert request["requested_by"] == "" and request["comments"] == [] and request["attempt"] == 1


def test_no_refresh_with_push_reason():
    g = gate()
    assert rr.want(g, {"server#1": ["new comment", "new commit"]}, {"server#1": HEAD}, set(), NOW, SINCE, JUDGED) == []
    assert not g["refreshes"]


def test_no_refresh_for_drafts():
    assert rr.want(gate(), {"server#1": ["new comment"]}, {"server#1": HEAD}, {"server#1"}, NOW, SINCE, JUDGED) == []


def test_backlog_change_wants_refresh():
    assert len(rr.want(gate(), {"server#1": ["backlog#206 changed"]}, {"server#1": HEAD}, set(), NOW, SINCE, JUDGED)) == 1


def test_one_pending_per_pr():
    g = gate()
    work, heads = {"server#1": ["new comment"]}, {"server#1": HEAD}
    assert len(rr.want(g, work, heads, set(), NOW, SINCE, JUDGED)) == 1
    assert rr.want(g, work, heads, set(), NOW + timedelta(minutes=5), SINCE, JUDGED) == []
    assert len(g["refreshes"]) == 1


def test_push_drops_pending_refresh():
    for status in ("pending", "started"):
        rid, request = refresh()
        g = gate(refreshes={rid: request}, refreshes_ended={}, pushes={"p": {"repo": "server", "pr": 1, "status": status}})
        assert rr.want(g, {"server#1": ["new comment"]}, {"server#1": HEAD}, set(), NOW, SINCE, JUDGED) == []
        assert g["refreshes"] == {} and g["refreshes_ended"] == {}


def test_start_respects_caps(monkeypatch):
    monkeypatch.setattr(rr.pushes, "MAX_RUNNING", 5)
    started = {"repo": "server", "pr": 9, "status": "started"}
    g = gate(pushes={f"p{i}": {**started, "pr": i} for i in range(3)}, refreshes=dict(refresh(f"server#{i}", queued=NOW + timedelta(minutes=i)) for i in range(10, 14)))
    assert len(rr.start_order(g, NOW)) == 2
    g = gate(refreshes=dict(refresh(f"server#{i}", queued=NOW + timedelta(minutes=i)) for i in range(10, 22)))
    order = rr.start_order(g, NOW)
    assert len(order) == 5 and order == sorted(order, key=lambda rid: g["refreshes"][rid]["queued_at"])
    # 8 already started within the hour, as ended ones: only 2 more
    ended = {f"e{i}": {"repo": "server", "pr": i, "head_sha": HEAD, "outcome": "done", "at": NOW.isoformat(),
                       "started_at": (NOW - timedelta(minutes=30)).isoformat()} for i in range(8)}
    g["refreshes_ended"] = ended
    assert len(rr.start_order(g, NOW)) == 2
    for e in ended.values():
        e["started_at"] = (NOW - timedelta(hours=2)).isoformat()
    assert len(rr.start_order(g, NOW)) == 5


def test_follow_ends_on_entry():
    rid, request = refresh(status="started", queued=NOW - timedelta(minutes=10))
    request["started_at"] = (NOW - timedelta(minutes=10)).isoformat()
    g = gate(refreshes={rid: request})
    rr.follow(g, [], lambda r: [{"request_id": rid, "attempt": 1, "outcome": "done"}], NOW)
    assert g["refreshes"] == {} and g["refreshes_ended"][rid]["outcome"] == "done"


def test_follow_ends_a_run_that_is_gone_as_lost_and_keeps_a_queued_one():
    rid, request = refresh(status="started")
    request["started_at"] = (NOW - timedelta(minutes=10)).isoformat()
    g = gate(refreshes={rid: dict(request)})
    rr.follow(g, [], lambda r: [], NOW)
    assert g["refreshes_ended"][rid]["outcome"] == "lost"
    g = gate(refreshes={rid: dict(request)})
    runs = [{"display_title": f"Review {rid} attempt 1", "status": "queued", "created_at": NOW.isoformat()}]
    rr.follow(g, runs, lambda r: [], NOW)
    assert rid in g["refreshes"] and not g.get("refreshes_ended")
    runs[0]["status"] = "completed"  # ended with no entry
    rr.follow(g, runs, lambda r: [], NOW)
    assert g["refreshes_ended"][rid]["outcome"] == "lost"


def test_follow_waits_for_a_run_that_started_just_now_and_when_the_listing_cannot_hold_it():
    rid, request = refresh(status="started")
    g = gate(refreshes={rid: request})
    rr.follow(g, [], lambda r: [], NOW + timedelta(seconds=30))
    assert rid in g["refreshes"]
    request["started_at"] = (NOW - timedelta(hours=1)).isoformat()
    runs = [{"display_title": f"Review other attempt 1", "status": "completed", "created_at": (NOW - timedelta(minutes=5)).isoformat()}] * 200
    rr.follow(g, runs, lambda r: [], NOW)
    assert rid in g["refreshes"]
    rr.follow(g, None, lambda r: [], NOW + timedelta(hours=24))
    assert g["refreshes_ended"][rid]["outcome"] == "lost"


def test_prune_drops_old_pending():
    old, young = refresh("server#1", queued=NOW - timedelta(hours=25)), refresh("server#2", queued=NOW - timedelta(hours=1))
    started = refresh("server#3", status="started", queued=NOW - timedelta(hours=25))
    g = gate(refreshes=dict([old, young, started]), refreshes_ended={
        "a": {"repo": "server", "pr": 4, "head_sha": HEAD, "outcome": "done", "at": (NOW - timedelta(hours=25)).isoformat()},
        "b": {"repo": "server", "pr": 5, "head_sha": HEAD, "outcome": "done", "at": NOW.isoformat()}})
    rr.prune(g, NOW)
    assert set(g["refreshes"]) == {young[0], started[0]} and set(g["refreshes_ended"]) == {"b"}


def test_a_refresh_queued_at_the_cutoff_doesnt_answer_the_news_counted_from_it():
    """In github mode the cutoff is the start of the PR's latest refresh, which a refresh queued and started in one run equals."""
    ended = {"x": {"repo": "server", "pr": 1, "head_sha": HEAD, "outcome": "done", "at": NOW.isoformat(), "queued_at": (NOW - timedelta(hours=1)).isoformat(),
                   "started_at": (NOW - timedelta(hours=1)).isoformat()}}
    g = gate(refreshes_ended=dict(ended))
    assert len(rr.want(g, {"server#1": ["new comment"]}, {"server#1": HEAD}, set(), NOW, lambda key: NOW - timedelta(hours=1), JUDGED)) == 1


def test_an_ended_refresh_answers_the_news_it_was_queued_for_and_not_later_news():
    work, heads = {"server#1": ["new comment"]}, {"server#1": HEAD}
    ended = {"x": {"repo": "server", "pr": 1, "head_sha": HEAD, "outcome": "done", "at": NOW.isoformat(), "queued_at": (NOW - timedelta(minutes=30)).isoformat(),
                   "started_at": None}}
    g = gate(refreshes_ended=dict(ended))
    assert len(rr.want(g, work, heads, set(), NOW, lambda key: NOW - timedelta(minutes=10), JUDGED)) == 1  # the news came after it
    g = gate(refreshes_ended=dict(ended))
    assert rr.want(g, work, heads, set(), NOW, lambda key: NOW - timedelta(minutes=40), JUDGED) == []  # the same news
    assert rr.want(g, work, {"server#1": "d" * 40}, set(), NOW, lambda key: NOW - timedelta(minutes=40), JUDGED) != []  # another head


def test_no_refresh_for_a_head_without_a_saved_ok_actions_judge():
    asked = []

    def judged(key, head):
        asked.append((key, head))
        return False
    g = gate()
    assert rr.want(g, {"server#1": ["new comment"]}, {"server#1": HEAD}, set(), NOW, SINCE, judged) == [] and not g["refreshes"]
    assert asked == [("server#1", HEAD)]


def test_a_refresh_for_a_head_with_a_saved_ok_actions_judge():
    asked = []

    def judged(key, head):
        asked.append((key, head))
        return key == "server#2"
    work = {"server#1": ["new comment"], "server#2": ["new comment"]}
    ids = rr.want(gate(), work, {"server#1": HEAD, "server#2": HEAD}, set(), NOW, SINCE, judged)
    assert [rid.split("-refresh-")[0] for rid in ids] == ["server-2"] and asked == [("server#1", HEAD), ("server#2", HEAD)]


def test_an_ended_push_with_an_ok_judge_of_the_head_is_enough_without_reading_gpt_results():
    def judged(key, head):
        raise AssertionError("gpt-results was read")
    push = {"repo": "server", "pr": 1, "action": "push", "head_sha": HEAD}
    g = gate(ended=[{"request": push, "time": NOW.isoformat(), "outcome": "done", "judge": "ok"}])
    assert len(rr.want(g, {"server#1": ["new comment"]}, {"server#1": HEAD}, set(), NOW, SINCE, judged)) == 1
    g = gate(ended=[{"request": push, "time": NOW.isoformat(), "outcome": "incomplete", "judge": "timeout"}])
    assert rr.want(g, {"server#1": ["new comment"]}, {"server#1": HEAD}, set(), NOW, SINCE, lambda key, head: False) == []


def test_each_dropped_pending_refresh_is_logged_with_its_pr_and_why(capsys):
    rid, request = refresh()
    g = gate(refreshes={rid: request}, refreshes_ended={}, pushes={"p": {"repo": "server", "pr": 1, "status": "pending"}})
    rr.want(g, {}, {}, set(), NOW, SINCE, JUDGED)
    assert capsys.readouterr().out == f"dropping {rid} (server#1): a push of its PR is in flight\n"
    old = refresh("server#2", queued=NOW - timedelta(hours=25))
    rr.prune(gate(refreshes=dict([old])), NOW)
    assert capsys.readouterr().out == f"dropping {old[0]} (server#2): it didn't start within 24 hours\n"


def test_follow_logs_an_entry_it_cannot_read_and_looks_again_next_time(capsys):
    rid, request = refresh(status="started")
    g = gate(refreshes={rid: request})

    def broken(r):
        raise ValueError("garbled")
    rr.follow(g, [], broken, NOW)
    assert rid in g["refreshes"] and capsys.readouterr().out == f"warning: couldn't read the entry of {rid} (server#1): ValueError\n"


def test_an_asked_refresh_needs_no_news_and_no_earlier_refresh_answers_it():
    ended = {"x": {"repo": "server", "pr": 1, "head_sha": HEAD, "outcome": "done", "at": NOW.isoformat(),
                   "queued_at": (NOW - timedelta(minutes=30)).isoformat(), "started_at": None}}
    g = gate(refreshes_ended=ended)
    assert rr.want(g, {}, {"server#1": HEAD}, set(), NOW, lambda key: NOW - timedelta(minutes=40), JUDGED) == []
    assert len(rr.want(g, {}, {"server#1": HEAD}, set(), NOW, lambda key: NOW - timedelta(minutes=40), JUDGED, asked={"server#1"})) == 1


def test_an_asked_refresh_still_needs_an_open_ready_pr_an_ok_judge_and_nothing_in_flight(capsys):
    asked, heads = {"server#1"}, {"server#1": HEAD}
    assert rr.want(gate(), {}, {}, set(), NOW, SINCE, JUDGED, asked=asked) == []
    assert rr.want(gate(), {}, heads, {"server#1"}, NOW, SINCE, JUDGED, asked=asked) == []
    assert rr.want(gate(), {}, heads, set(), NOW, SINCE, lambda key, head: False, asked=asked) == []
    rid, pending = refresh()
    assert rr.want(gate(refreshes={rid: pending}), {}, heads, set(), NOW, SINCE, JUDGED, asked=asked) == []
    pushing = {"server-1-push-x": {"repo": "server", "pr": 1, "head_sha": HEAD, "status": "started"}}
    assert rr.want(gate(pushes=pushing), {}, heads, set(), NOW, SINCE, JUDGED, asked=asked) == []
    logged = capsys.readouterr().out
    for why in ("it isn't an open PR", "it's a draft", "Actions hasn't judged its head", "a refresh of it is already queued",
                "a push of it is in flight"):
        assert f"not refreshing server#1: {why}" in logged


def test_board_requests_want_a_refresh():
    assert rr.wanted(["board item requested"])
    assert rr.wanted(["board link requested", "new comment"])


def test_merge_request_alone_is_not():
    assert not rr.wanted(["merge requested"])


def test_talk_that_comes_with_a_push_review_handoff_wants_a_refresh():
    # server#8449: a maintainer's question came in the same gate run that handed the Actions review to the routine
    reasons = ["description edited", "new comment", "new review", "reviewed on Actions"]
    assert len(rr.want(gate(), {"server#1": reasons}, {"server#1": HEAD}, set(), NOW, SINCE, JUDGED)) == 1


def test_a_push_review_handoff_alone_or_with_a_push_reason_is_not():
    assert not rr.wanted(["reviewed on Actions"])
    assert not rr.wanted(["new comment", "reviewed on Actions", "new commit"])
    assert not rr.wanted(["new comment", "review failed on Actions"])


def ended_refresh(rid, outcome, head=HEAD, since=NOW - timedelta(hours=2)):
    return {"repo": "server", "pr": 1, "head_sha": head, "outcome": outcome, "at": NOW.isoformat(), "queued_at": (NOW - timedelta(minutes=30)).isoformat(),
            "started_at": (NOW - timedelta(minutes=30)).isoformat(), "since": since.isoformat()}


@pytest.mark.parametrize("outcome", rr.UNANSWERED)
def test_a_refresh_that_judged_nothing_again_doesnt_answer_its_news_until_three_did(outcome):
    work, heads, since = {"server#1": ["new comment"]}, {"server#1": HEAD}, lambda key: NOW - timedelta(hours=2)
    g = gate(refreshes_ended={"x": ended_refresh("x", outcome), "y": ended_refresh("y", "lost", head="d" * 40)})
    [rid] = rr.want(g, work, heads, set(), NOW, since, JUDGED)
    assert g["refreshes"][rid]["since"] == since("server#1").isoformat()
    g = gate(refreshes_ended={name: ended_refresh(name, outcome) for name in "xyz"})
    assert rr.want(g, work, heads, set(), NOW, since, JUDGED) == []  # three of the head ended so: given up


def test_a_refresh_that_judged_again_answers_its_news():
    g = gate(refreshes_ended={"x": ended_refresh("x", "done")})
    assert rr.want(g, {"server#1": ["new comment"]}, {"server#1": HEAD}, set(), NOW, lambda key: NOW - timedelta(hours=2), JUDGED) == []


def test_give_back_returns_the_cutoff_of_a_refresh_that_judged_nothing_again():
    since = NOW - timedelta(hours=2)
    g = gate(refreshes_ended={"x": ended_refresh("x", "lost", since=since), "d": ended_refresh("d", "done")})
    assert rr.give_back(g, "x") == since.isoformat() and rr.give_back(g, "d") is None
    g["refreshes_ended"].update(y=ended_refresh("y", "incomplete"), z=ended_refresh("z", "lost"))
    assert rr.give_back(g, "x") is None  # the third: its news is given up on


def test_an_ended_refresh_keeps_the_cutoff_it_was_queued_with():
    rid, request = refresh(status="started", since="2026-12-05T10:00:00+00:00")
    g = gate(refreshes={rid: request})
    rr.end(g, rid, "lost", NOW)
    assert g["refreshes_ended"][rid]["since"] == "2026-12-05T10:00:00+00:00"
