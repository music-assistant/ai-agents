"""Tests of the rules for push requests. Run: python -m pytest scripts/test_push_requests.py"""

import os
import sys
from datetime import datetime, timedelta, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import push_requests as push  # noqa: E402
import requests_state as rules  # noqa: E402

NOW = datetime(2026, 12, 4, 12, 0, tzinfo=timezone.utc)
HEAD_A, HEAD_B = "a" * 40, "b" * 40


def new_gate():
    return {"pushes": {}, "starts": [], "ended": [], "cutoffs": {}, "attempts": []}


def start(gate, rid, at=NOW):
    request = gate["pushes"][rid]
    request.update(status="started", attempt=request["attempt"] + 1, started_at=at.isoformat())
    gate["starts"].append({"key": rules.pr_of(request), "time": at.isoformat(), "retry": rules.is_retry(request)})


def test_a_new_head_gets_a_pending_push():
    gate = new_gate()
    rid = push.want(gate, "server", 7, HEAD_A, NOW)
    assert rid == rules.push_id("server", 7, HEAD_A)
    assert gate["pushes"][rid] == {
        "repo": "server", "pr": 7, "action": "push", "head_sha": HEAD_A, "requested_by": "", "comments": [],
        "status": "pending", "attempt": 0, "queued_at": NOW.isoformat(), "started_at": None, "moved": 0, "tries": 0}


def test_a_head_with_a_push_gets_no_second_one():
    gate = new_gate()
    rid = push.want(gate, "server", 7, HEAD_A, NOW)
    assert push.want(gate, "server", 7, HEAD_A, NOW) is None
    start(gate, rid)
    assert push.want(gate, "server", 7, HEAD_A, NOW) is None
    push.end(gate, rid, "done", "ok", NOW)
    assert push.want(gate, "server", 7, HEAD_A, NOW) is None


def test_a_new_head_replaces_a_pending_older_one():
    gate = new_gate()
    old = push.want(gate, "server", 7, HEAD_A, NOW)
    other = push.want(gate, "server", 8, HEAD_A, NOW)
    new = push.want(gate, "server", 7, HEAD_B, NOW)
    assert set(gate["pushes"]) == {new, other}
    assert old not in gate["pushes"]


def test_a_started_push_is_never_replaced():
    gate = new_gate()
    old = push.want(gate, "server", 7, HEAD_A, NOW)
    start(gate, old)
    new = push.want(gate, "server", 7, HEAD_B, NOW)
    assert set(gate["pushes"]) == {old, new}


def test_drop_pending_removes_only_the_pending_ones_keep_refuses():
    gate = new_gate()
    gone, kept, running = (push.want(gate, "server", n, HEAD_A, NOW) for n in (1, 2, 3))
    start(gate, running)
    dropped = push.drop_pending(gate, lambda r: r["pr"] == 2)
    assert dropped == [gone]
    assert set(gate["pushes"]) == {kept, running}


def test_a_second_new_head_within_the_hour_waits():
    gate = new_gate()
    first = push.want(gate, "server", 7, HEAD_A, NOW)
    start(gate, first, NOW)
    second = gate["pushes"][push.want(gate, "server", 7, HEAD_B, NOW)]
    assert push.held(second, gate, NOW + timedelta(minutes=59))
    assert not push.held(second, gate, NOW + timedelta(hours=1, seconds=1))


def test_another_pr_is_not_held_by_this_prs_hour():
    gate = new_gate()
    start(gate, push.want(gate, "server", 7, HEAD_A, NOW), NOW)
    other = gate["pushes"][push.want(gate, "server", 8, HEAD_A, NOW)]
    assert not push.held(other, gate, NOW + timedelta(minutes=1))


def test_a_retry_isnt_held_by_the_pr_hour_but_by_those_running():
    gate = new_gate()
    rid = push.want(gate, "server", 7, HEAD_A, NOW)
    start(gate, rid, NOW)
    request = gate["pushes"][rid]
    request.update(status="pending", tries=1)
    later = NOW + timedelta(minutes=5)
    assert not push.held(request, gate, later)
    for n in range(10, 10 + push.MAX_RUNNING):
        start(gate, push.want(gate, "server", n, HEAD_A, NOW), NOW - timedelta(hours=2))
    gate["starts"] = []  # only those that are started count here
    assert push.held(request, gate, later)


def test_a_start_past_the_hourly_limit_waits():
    gate = new_gate()
    gate["starts"] = [{"key": f"server#{n}", "time": (NOW - timedelta(minutes=n)).isoformat(), "retry": False}
                      for n in range(1, push.MAX_STARTS_PER_HOUR)]
    request = gate_request(99)
    assert not push.held(request, gate, NOW)
    gate["starts"].append({"key": "server#50", "time": (NOW - timedelta(minutes=30)).isoformat(), "retry": True})
    assert push.held(request, gate, NOW)
    assert not push.held(request, gate, NOW + timedelta(minutes=40))  # the oldest have left the hour


def gate_request(pr):
    return {
        "repo": "server", "pr": pr, "action": "push", "head_sha": HEAD_A, "requested_by": "", "comments": [],
        "status": "pending", "attempt": 0, "queued_at": NOW.isoformat(), "started_at": None, "moved": 0, "tries": 0}


def test_a_retry_counts_toward_the_hourly_limit():
    gate = new_gate()
    gate["starts"] = [{"key": f"server#{n}", "time": NOW.isoformat(), "retry": n < 5} for n in range(push.MAX_STARTS_PER_HOUR)]
    assert push.held(gate_request(99), gate, NOW)


def test_the_sixth_retry_in_an_hour_waits():
    gate = new_gate()
    gate["starts"] = [{"key": f"server#{n}", "time": (NOW - timedelta(minutes=n)).isoformat(), "retry": True} for n in range(1, 5)]
    retry, first = gate_request(99), gate_request(98)
    retry["tries"] = 1
    assert not push.held(retry, gate, NOW)
    gate["starts"].append({"key": "server#50", "time": (NOW - timedelta(minutes=30)).isoformat(), "retry": True})
    assert push.held(retry, gate, NOW) and not push.held(first, gate, NOW)
    assert not push.held(retry, gate, NOW + timedelta(minutes=31))  # the oldest has left the hour


def test_a_retry_at_in_the_future_holds():
    request = gate_request(7)
    request["retry_at"] = (NOW + timedelta(minutes=10)).isoformat()
    assert push.held(request, new_gate(), NOW)
    assert not push.held(request, new_gate(), NOW + timedelta(minutes=11))


def test_a_pending_push_with_room_isnt_held():
    assert not push.held(gate_request(7), new_gate(), NOW)


def test_moved_ends_without_a_retry():
    request = gate_request(7)
    request.update(status="started", attempt=1, started_at=NOW.isoformat())
    entry = {"attempt": 1, "outcome": "moved"}
    for moved in range(5):
        request["moved"] = moved
        assert push.step(request, entry, "completed", NOW) == "end"


def test_other_outcomes_follow_the_routers_steps():
    request = gate_request(7)
    request.update(status="started", attempt=1, started_at=NOW.isoformat())
    assert push.step(request, {"attempt": 1, "outcome": "done"}, "completed", NOW) == "end"
    assert push.step(request, None, "in_progress", NOW) == "wait"
    assert push.step(request, None, "completed", NOW + timedelta(minutes=5)) == "again"


def test_incomplete_is_retried_at_once_then_hourly_then_given_up_after_24_hours():
    request = gate_request(7)
    request.update(status="started", attempt=1, started_at=NOW.isoformat())
    entry = {"attempt": 1, "outcome": "incomplete"}
    assert push.step(request, entry, "completed", NOW) == "again"
    assert rules.failure_step(request, NOW) == ("again", None)
    request["tries"] = 1
    assert rules.failure_step(request, NOW) == ("again", NOW + timedelta(hours=1))
    assert push.step(request, entry, "completed", NOW) == "again"
    late = NOW + timedelta(hours=23, minutes=30)
    assert push.step(request, entry, "completed", late) == "give-up"


def test_a_lost_run_is_retried_like_incomplete():
    request = gate_request(7)
    request.update(status="started", attempt=2, started_at=NOW.isoformat(), tries=1)
    for run in ("completed", None):
        assert push.step(request, None, run, NOW + timedelta(minutes=5)) == "again"
        assert push.step(request, {"attempt": 1, "outcome": "done"}, run, NOW + timedelta(minutes=5)) == "again"  # an older attempt's
        assert push.step(request, None, run, NOW + timedelta(hours=23, minutes=30)) == "give-up"


def test_ended_moves_the_request_out_of_pushes():
    gate = new_gate()
    rid = push.want(gate, "server", 7, HEAD_A, NOW)
    request = gate["pushes"][rid]
    push.end(gate, rid, "gave-up", "failed", NOW)
    assert gate["pushes"] == {}
    assert gate["ended"] == [{"request": request, "time": NOW.isoformat(), "outcome": "gave-up", "judge": "failed"}]


def test_ended_keeps_100_and_48_hours():
    gate = new_gate()
    old = push.want(gate, "server", 1, HEAD_A, NOW)
    push.end(gate, old, "done", "ok", NOW)
    now = NOW + timedelta(hours=49)
    for n in range(2, 105):
        push.end(gate, push.want(gate, "server", n, HEAD_A, now), "done", "ok", now)
    assert len(gate["ended"]) == 100
    assert all(e["request"]["pr"] != 1 for e in gate["ended"])
    assert gate["ended"][-1]["request"]["pr"] == 104
    assert gate["ended"][0]["request"]["pr"] == 5


def test_an_attempt_keeps_the_request_as_it_ran_and_what_the_router_reads_of_its_entry():
    gate = new_gate()
    request = gate_request(7)
    request.update(status="started", attempt=1, started_at=NOW.isoformat())
    read = {"attempt": 1, "outcome": "incomplete", "legs": {"grok": "ok", "sage": "exit", "claude": "ok"}, "reused": [], "judge": "ok",
            "posted": ["u"], "errors": {"sage": "boom"}, "approval_held": True}
    push.attempted(gate, request, {**read, "request_id": "server-7-push-x", "writer": "ok", "said": ["a finding"]}, NOW)
    ran = dict(request)
    request.update(status="pending", tries=1)
    push.attempted(gate, request, None, NOW + timedelta(minutes=5))
    assert gate["attempts"] == [{"request": ran, "entry": read, "time": NOW.isoformat()},
                                {"request": request, "entry": None, "time": (NOW + timedelta(minutes=5)).isoformat()}]
    assert gate["attempts"][0]["request"]["tries"] == 0


def test_attempts_keep_100_and_48_hours():
    gate = new_gate()
    push.attempted(gate, gate_request(1), None, NOW)
    now = NOW + timedelta(hours=49)
    for n in range(2, 105):
        push.attempted(gate, gate_request(n), None, now)
    assert [a["request"]["pr"] for a in gate["attempts"]] == list(range(5, 105))


def test_ended_for_finds_the_head_of_the_pr():
    gate = new_gate()
    rid = push.want(gate, "server", 7, HEAD_A, NOW)
    push.end(gate, rid, "done", "ok", NOW)
    assert push.ended_for(gate, "server#7", HEAD_A)["outcome"] == "done"
    assert push.ended_for(gate, "server#7", HEAD_B) is None
    assert push.ended_for(gate, "server#8", HEAD_A) is None


def test_routine_reason():
    ended = lambda outcome, judge: {"outcome": outcome, "judge": judge}  # noqa: E731
    assert push.routine_reason(ended("moved", "ok")) is None
    assert push.routine_reason(ended("done", "ok")) == "reviewed on Actions"
    assert push.routine_reason(ended("failed", "failed")) == "review failed on Actions"
    assert push.routine_reason(ended("gave-up", "ok")) == "reviewed on Actions"  # its review was posted
    assert push.routine_reason(ended("gave-up", None)) == "review failed on Actions"
    assert push.routine_reason(ended("done", None)) == "review failed on Actions"
    assert push.PUSH_REASONS == ("not reviewed yet", "new commit", "base branch merged in")


def test_a_push_waiting_to_start_again_after_posting_is_handed_back_as_reviewed():
    gate = new_gate()
    rid = push.want(gate, "server", 7, HEAD_A, NOW)
    request = gate["pushes"][rid]
    assert push.handed_back(gate, "server#7", HEAD_A) is None and not push.reviewed_pending(request)
    request.update(attempt=2, tries=2, judge="ok")
    assert push.handed_back(gate, "server#7", HEAD_A) == "reviewed on Actions" and push.reviewed_pending(request)
    assert push.handed_back(gate, "server#7", HEAD_B) is None and push.handed_back(gate, "server#8", HEAD_A) is None
    request["status"] = "started"
    assert push.handed_back(gate, "server#7", HEAD_A) is None and not push.reviewed_pending(request)
    request.update(status="pending", judge="crash")
    assert push.handed_back(gate, "server#7", HEAD_A) is None and not push.reviewed_pending(request)
    push.end(gate, rid, "gave-up", "crash", NOW)
    assert push.handed_back(gate, "server#7", HEAD_A) == "review failed on Actions"


def test_a_push_waiting_after_posting_ends_once_its_pr_is_handed_back_as_reviewed():
    gate = new_gate()
    rids = [push.want(gate, "server", n, HEAD_A, NOW) for n in (7, 8, 9)]
    for rid, judge in zip(rids, ("ok", "ok", "crash")):
        gate["pushes"][rid].update(attempt=2, tries=2, judge=judge)
    request = gate["pushes"][rids[0]]
    work = {"server#7": ["new comment", "reviewed on Actions"], "server#8": ["new comment"], "server#9": ["new comment"]}
    assert push.end_handed_back(gate, work, NOW) == [rids[0]]
    assert set(gate["pushes"]) == set(rids[1:])
    assert gate["ended"] == [{"request": request, "time": NOW.isoformat(), "outcome": "incomplete", "judge": "ok"}]
    assert push.handed_back(gate, "server#7", HEAD_A) == "reviewed on Actions"
    assert push.want(gate, "server", 7, HEAD_A, NOW) is None


def test_the_cutoff_is_kept_from_the_first_hold():
    gate = new_gate()
    first, later = NOW - timedelta(hours=3), NOW - timedelta(hours=1)
    assert push.cutoff(gate, "server#7", first) == first
    push.keep_cutoff(gate, "server#7", first)
    push.keep_cutoff(gate, "server#7", later)
    assert push.cutoff(gate, "server#7", NOW) == first
    assert push.cutoff(gate, "server#8", later) == later
    push.release(gate, ["server#7", "server#9"])
    assert gate["cutoffs"] == {}
    assert push.cutoff(gate, "server#7", NOW) == NOW
