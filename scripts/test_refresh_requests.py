"""Tests for refresh_requests.py. Run: python -m pytest scripts/test_refresh_requests.py"""

import os
import sys
from datetime import datetime, timedelta, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import refresh_requests as rr  # noqa: E402

NOW = datetime(2026, 12, 5, 12, 0, tzinfo=timezone.utc)
HEAD = "abc" + "0" * 37
SINCE = lambda key: NOW - timedelta(minutes=5)  # noqa: E731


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
    ids = rr.want(g, {"server#1": ["new comment"]}, {"server#1": HEAD}, set(), NOW, SINCE)
    assert len(ids) == 1 and __import__("re").fullmatch(r"server-1-refresh-abc[0-9a-f]{9}-\d{10}", ids[0])
    request = g["refreshes"][ids[0]]
    assert request["action"] == "refresh" and request["request_id"] == ids[0] and request["status"] == "pending"
    assert request["requested_by"] == "" and request["comments"] == [] and request["attempt"] == 1


def test_no_refresh_with_push_reason():
    g = gate()
    assert rr.want(g, {"server#1": ["new comment", "new commit"]}, {"server#1": HEAD}, set(), NOW, SINCE) == []
    assert not g["refreshes"]


def test_no_refresh_for_drafts():
    assert rr.want(gate(), {"server#1": ["new comment"]}, {"server#1": HEAD}, {"server#1"}, NOW, SINCE) == []


def test_backlog_change_wants_refresh():
    assert len(rr.want(gate(), {"server#1": ["backlog#206 changed"]}, {"server#1": HEAD}, set(), NOW, SINCE)) == 1


def test_one_pending_per_pr():
    g = gate()
    work, heads = {"server#1": ["new comment"]}, {"server#1": HEAD}
    assert len(rr.want(g, work, heads, set(), NOW, SINCE)) == 1
    assert rr.want(g, work, heads, set(), NOW + timedelta(minutes=5), SINCE) == []
    assert len(g["refreshes"]) == 1


def test_push_drops_pending_refresh():
    for status in ("pending", "started"):
        rid, request = refresh()
        g = gate(refreshes={rid: request}, refreshes_ended={}, pushes={"p": {"repo": "server", "pr": 1, "status": status}})
        assert rr.want(g, {"server#1": ["new comment"]}, {"server#1": HEAD}, set(), NOW, SINCE) == []
        assert g["refreshes"] == {} and g["refreshes_ended"] == {}


def test_start_respects_caps():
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


def test_an_ended_refresh_answers_the_news_it_was_queued_for_and_not_later_news():
    work, heads = {"server#1": ["new comment"]}, {"server#1": HEAD}
    ended = {"x": {"repo": "server", "pr": 1, "head_sha": HEAD, "outcome": "lost", "at": NOW.isoformat(), "queued_at": (NOW - timedelta(minutes=30)).isoformat(),
                   "started_at": None}}
    g = gate(refreshes_ended=dict(ended))
    assert len(rr.want(g, work, heads, set(), NOW, lambda key: NOW - timedelta(minutes=10))) == 1  # the news came after it
    g = gate(refreshes_ended=dict(ended))
    assert rr.want(g, work, heads, set(), NOW, lambda key: NOW - timedelta(minutes=40)) == []  # the same news
    assert rr.want(g, work, {"server#1": "d" * 40}, set(), NOW, lambda key: NOW - timedelta(minutes=40)) != []  # another head
