"""Tests for needs_triage.py. Run: python -m pytest scripts/test_needs_triage.py"""

import os
import sys
from datetime import datetime, timezone
from pathlib import Path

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


def test_an_approval_whose_post_failed_wakes_the_run_until_it_lands_the_head_moves_or_three_attempts():
    failed = {"reviewed_head_sha": "h2", "post_failed": {"head": "h2", "event": "APPROVE", "attempts": 1, "error": "dispatch denied"}}
    assert nt.state_reasons("server#1", pr(), failed) == ["retry failed post"]
    assert nt.state_reasons("server#1", pr(), {**failed, "post_failed": {**failed["post_failed"], "attempts": 3}}) == []
    assert nt.state_reasons("server#1", pr(), {"reviewed_head_sha": "h2"}) == []
    assert nt.state_reasons("server#1", pr(headRefOid="h3"), {**failed, "reviewed_head_sha": "h3"}) == []


def test_triage_records_a_post_that_didnt_land_where_the_gate_reads_it():
    text = (Path(__file__).resolve().parent.parent / "TRIAGE.md").read_text(encoding="utf-8")
    assert "or the dispatch itself failed (refused, denied by a permission check, or an error)" in text
    assert "with the head commit as `head`, the event as `event` and the attempt count as `attempts`" in text
    assert "Remove `post_failed` once the post lands, or when a retry finds nothing left to post on that head" in text
    assert "Never record a post that didn't land only as a badge" in text
    assert "- `retry failed post`: " in text and "approvals (including the retry of one whose post failed)" in text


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
    assert nt.clear_alarm("music-assistant/ai-agents", "t", dict(gate), RUN) is False
    later = datetime(2026, 11, 23, 13, 44, tzinfo=timezone.utc)
    cleared = dict(gate)
    assert nt.clear_alarm("music-assistant/ai-agents", "t", cleared, later) is True
    assert "alarm_at" not in cleared and cleared["misses"] == 0


# --- the gate's run, with pushes on Actions -------------------------------------------------------

import copy  # noqa: E402
import re  # noqa: E402
import json  # noqa: E402
from datetime import timedelta  # noqa: E402

import pytest  # noqa: E402

import poll_replies as poll  # noqa: E402
import push_requests as pq  # noqa: E402
import requests_state as rules  # noqa: E402
from fake_github import FakeGitHub  # noqa: E402
from fake_github import comment as fake_comment  # noqa: E402

KEY, OLD, HEAD = "server#1", "a" * 40, "b" * 40
RID = rules.push_id("server", 1, HEAD)
DISPATCHES = "repos/music-assistant/ai-agents/actions/workflows/review.yml/dispatches"


def new_commit(number=1, **kw):
    return pr(number=number, headRefOid=HEAD, commits={"nodes": [commit(OLD), commit(HEAD)]}, **kw)


def said(at, author=PERSON):
    return {"nodes": [{"createdAt": at.isoformat(), "author": author}]}


class Gate:
    """The gate's run on a FakeGitHub: state.json on main, the open PRs of server, and the run's event and switches."""

    def __init__(self):
        self.gh = FakeGitHub()
        self.nodes = [new_commit()]
        self.state = {"last_run_at": (self.gh.now - timedelta(hours=2)).isoformat(), "prs": {KEY: {"reviewed_head_sha": OLD}}}

    def run(self, monkeypatch, event="schedule", pushes="github", reviews="github", triage=None, dashboard=None, refresh=None):
        gh = self.gh
        gh.state_json["main"] = json.dumps(self.state)
        env = {"GITHUB_REPOSITORY": gh.triage_repo, "STATE_TOKEN": "state", "BOT_TOKEN": "bot", "EVENT": event, "PUSHES_BY": pushes,
               "REVIEWS_BY": reviews, "TRIAGE_BY": triage, "DASHBOARD_BY": dashboard, "FORCE": None, "REFRESH": refresh}
        for name, value in env.items():
            if value is None:
                monkeypatch.delenv(name, raising=False)
            else:
                monkeypatch.setenv(name, value)
        for module in (nt, poll):
            monkeypatch.setattr(module, "NOW", gh.now)
            monkeypatch.setattr(module, "api", gh.api)
            monkeypatch.setattr(module, "notify", gh.take)
        monkeypatch.setattr(poll, "clock", lambda: gh.now)
        monkeypatch.setattr(nt, "fire", gh.wake)
        monkeypatch.setattr(nt, "open_prs", lambda repo, token: copy.deepcopy(self.nodes) if repo == "server" else [])
        nt.main()

    def end_push(self, outcome, judge="ok"):
        self.gh.end_run(RID, outcome)
        self.gh.responses["server-1"][-1]["judge"] = judge


def with_pushes(**kw):
    gate = {"pushes": {}, "starts": [], "ended": [], "cutoffs": {}}
    gate.update(kw)
    return gate


def test_find_work_keeps_its_old_call_and_counts_activity_from_each_prs_cutoff(monkeypatch):
    nodes = [new_commit(1), pr(number=2, comments=said(SINCE - timedelta(minutes=30))), pr(number=3, isDraft=True)]
    monkeypatch.setattr(nt, "open_prs", lambda repo, token: copy.deepcopy(nodes) if repo == "server" else [])
    state = {"last_run_at": SINCE.isoformat(), "prs": {f"server#{n}": {"reviewed_head_sha": "h2"} for n in (2, 3)}}
    work, heads = nt.find_work(state, {}, "t", set())
    assert work == {KEY: ["not reviewed yet"]}
    assert heads == {KEY: {"head": HEAD, "draft": False}, "server#2": {"head": "h2", "draft": False}, "server#3": {"head": "h2", "draft": True}}
    earlier = {"server#2": SINCE - timedelta(hours=1)}
    work, _ = nt.find_work(state, {}, "t", set(), lambda key: earlier.get(key, SINCE))
    assert work == {KEY: ["not reviewed yet"], "server#2": ["new comment"]}


def test_a_new_commit_starts_a_push_and_stays_out_of_the_routines_payload(monkeypatch):
    gate = Gate()
    gate.nodes.append(pr(number=2, headRefOid=HEAD, comments=said(gate.gh.now - timedelta(minutes=10))))
    gate.state["prs"]["server#2"] = {"reviewed_head_sha": HEAD}
    seen = []
    gate.gh.when(DISPATCHES, lambda: seen.append(copy.deepcopy(gate.gh.gate)))
    gate.run(monkeypatch)
    sent = gate.gh.review_dispatched
    assert [{k: d[k] for k in ("repo", "pr", "action", "request_id", "attempt", "last", "head_sha", "shadow")} for d in sent] == [
        {"repo": "server", "pr": "1", "action": "push", "request_id": RID, "attempt": "1", "last": "false", "head_sha": HEAD, "shadow": "false"}]
    assert sent[0]["request"] == {"repo": "server", "pr": 1, "action": "push", "head_sha": HEAD, "requested_by": "", "comments": []}
    assert seen[0]["pushes"][RID]["status"] == "started" and seen[0]["pushes"][RID]["attempt"] == 1  # saved before the dispatch
    assert gate.gh.fired == [{"since": gate.state["last_run_at"], "daily": False, "prs": [{"key": "server#2", "reasons": ["new comment"]}],
                              "actions": "routine"}]
    saved = gate.gh.gate
    assert saved["pushes"][RID]["status"] == "started" and saved["cutoffs"] == {KEY: gate.state["last_run_at"]}
    assert saved["starts"] == [{"key": KEY, "time": gate.gh.now.isoformat(), "retry": False}]


@pytest.mark.parametrize("event, fires", [("repository_dispatch", False), ("schedule", True), ("workflow_dispatch", True), (None, False)])
def test_only_the_schedule_or_a_person_wakes_the_routine(monkeypatch, event, fires):
    gate = Gate()
    gate.state["last_run_at"] = (gate.gh.now - timedelta(hours=25)).isoformat()  # the daily run is due
    gate.nodes.append(pr(number=2, comments=said(gate.gh.now - timedelta(minutes=10))))
    gate.state["prs"]["server#2"] = {"reviewed_head_sha": "h2"}
    gate.run(monkeypatch, event=event)
    assert [d["request_id"] for d in gate.gh.review_dispatched] == [RID]
    assert bool(gate.gh.fired) is fires


def test_a_routine_still_running_skips_only_the_routines_part(monkeypatch):
    gate = Gate()
    fired_at = (gate.gh.now - timedelta(minutes=10)).isoformat()
    gate.gh.gate, gate.gh.gate_sha = {"fired_at": fired_at, "prs": 1, "daily": False, "misses": 0}, "g0"
    gate.nodes.append(pr(number=2, comments=said(gate.gh.now - timedelta(minutes=5))))
    gate.state["prs"]["server#2"] = {"reviewed_head_sha": "h2"}
    gate.run(monkeypatch)
    assert gate.gh.fired == [] and [d["request_id"] for d in gate.gh.review_dispatched] == [RID]
    assert gate.gh.gate["fired_at"] == fired_at and gate.gh.gate["pushes"][RID]["status"] == "started"


def test_an_ended_push_hands_the_pr_back_with_the_activity_since_its_cutoff(monkeypatch):
    gate = Gate()
    gate.nodes[0]["comments"] = said(gate.gh.now - timedelta(minutes=30))
    gate.run(monkeypatch)
    assert gate.gh.fired == [] and gate.gh.gate["cutoffs"] == {KEY: gate.state["last_run_at"]}
    gate.gh.later(5)
    gate.state["last_run_at"] = gate.gh.now.isoformat()  # the routine ran for something else, after the comment
    gate.end_push("done")
    gate.gh.later(60)
    gate.gh.fire_works = False
    gate.run(monkeypatch)
    assert gate.gh.fire_tries == 1 and KEY in gate.gh.gate["cutoffs"]  # a failed wake-up keeps it
    assert [(e["outcome"], e["judge"]) for e in gate.gh.gate["ended"]] == [("done", "ok")] and gate.gh.gate["pushes"] == {}
    gate.gh.fire_works = True
    gate.gh.later(60)
    gate.run(monkeypatch)
    assert gate.gh.fired == [{"since": gate.state["last_run_at"], "daily": False,
                              "prs": [{"key": KEY, "reasons": ["new comment", "reviewed on Actions"]}],
                              "actions": "routine"}]
    assert gate.gh.gate["cutoffs"] == {} and len(gate.gh.review_dispatched) == 1


def test_a_pr_handed_back_drops_the_retries_of_the_routines_own_review(monkeypatch):
    gate = Gate()
    gate.state["prs"][KEY].update(review_incomplete=True, gpt={"status": "failed"}, no_sage_review=True, post_failed={"attempts": 1})
    gate.nodes[0]["comments"] = said(gate.gh.now - timedelta(minutes=30))
    gate.run(monkeypatch, event="repository_dispatch")
    gate.end_push("done")
    gate.gh.later(60)
    gate.run(monkeypatch)
    assert gate.gh.fired[-1]["prs"] == [{"key": KEY, "reasons": ["new comment", "reviewed on Actions"]}]


def test_a_push_given_up_after_24_hours_is_told_on_discord_and_handed_back(monkeypatch):
    gate = Gate()
    gate.run(monkeypatch, event="repository_dispatch")
    gate.end_push("incomplete", judge="crash")
    gate.gh.later(60)
    gate.run(monkeypatch, event="repository_dispatch")  # the first retry starts at once
    assert [d["attempt"] for d in gate.gh.review_dispatched] == ["1", "2"]
    assert gate.gh.gate["starts"][-1]["retry"] is True
    gate.end_push("incomplete", judge="crash")
    gate.gh.later(24 * 60)
    gate.run(monkeypatch, event="repository_dispatch")
    assert gate.gh.discord == [f"{nt.GAVE_UP_PUSH} https://github.com/music-assistant/server/pull/1"]
    assert gate.gh.posted == [] and not [c for c in gate.gh.calls if c.startswith("POST repos/music-assistant/server/")]
    assert gate.gh.fired == [] and len(gate.gh.review_dispatched) == 2
    assert [e["outcome"] for e in gate.gh.gate["ended"]] == ["gave-up"] and gate.gh.gate["given_up"] == {KEY: HEAD}
    gate.run(monkeypatch)
    assert gate.gh.fired[-1]["prs"] == [{"key": KEY, "reasons": ["review failed on Actions"]}]
    assert len(gate.gh.discord) == 1 and len(gate.gh.review_dispatched) == 2


def test_a_head_given_up_on_is_never_pushed_again_until_it_moves_or_the_pr_closes(monkeypatch):
    gate = Gate()
    gate.gh.refused["POST " + DISPATCHES] = 422
    gate.run(monkeypatch, event="repository_dispatch")
    gate.gh.later(25 * 60)
    gate.run(monkeypatch, event="repository_dispatch")  # pending for 24 hours: given up
    del gate.gh.refused["POST " + DISPATCHES]
    assert gate.gh.gate["given_up"] == {KEY: HEAD} and gate.gh.gate["pushes"] == {}
    gate.gh.gate["ended"] = []  # its ended record is gone, as after 48 hours or 100 newer ones
    gate.gh.later(60)
    gate.run(monkeypatch, event="repository_dispatch")
    assert gate.gh.gate["pushes"] == {} and gate.gh.review_dispatched == []
    assert gate.gh.gate["given_up"] == {KEY: HEAD}
    gate.nodes = [pr(number=1, headRefOid="c" * 40)]  # a new head
    gate.run(monkeypatch, event="repository_dispatch")
    assert gate.gh.gate["given_up"] == {} and [d["head_sha"] for d in gate.gh.review_dispatched] == ["c" * 40]


def test_a_closed_prs_given_up_head_is_forgotten(monkeypatch):
    gate = Gate()
    gate.gh.gate, gate.gh.gate_sha = with_pushes(attempts=[], given_up={"server#9": "d" * 40}), "g0"
    gate.run(monkeypatch, event="repository_dispatch")
    assert gate.gh.gate["given_up"] == {}


def test_an_incomplete_run_is_retried_hourly_after_the_first_retry(monkeypatch):
    gate = Gate()
    gate.run(monkeypatch, event="repository_dispatch")
    for _ in range(2):
        gate.end_push("incomplete", judge="crash")
        gate.gh.later(10)
        gate.run(monkeypatch, event="repository_dispatch")
    assert [d["attempt"] for d in gate.gh.review_dispatched] == ["1", "2"]
    push = gate.gh.gate["pushes"][RID]
    assert push["status"] == "pending" and push["tries"] == 2 and push["retry_at"] == (gate.gh.now + rules.REVIEW_GAP).isoformat()
    gate.gh.later(61)
    gate.run(monkeypatch, event="repository_dispatch")
    assert [d["attempt"] for d in gate.gh.review_dispatched] == ["1", "2", "3"] and "retry_at" not in gate.gh.gate["pushes"][RID]


def test_a_push_whose_runs_keep_getting_lost_is_retried_hourly_and_given_up_after_24_hours(monkeypatch):
    gate = Gate()
    queued = gate.gh.now
    gate.run(monkeypatch, event="repository_dispatch")
    for _ in range(100):
        if gate.gh.gate["pushes"][RID]["status"] == "started":
            gate.gh.end_run(RID)  # no entry: the run was lost
        gate.gh.later(30)
        gate.run(monkeypatch, event="repository_dispatch")
        if gate.gh.discord:
            break
    assert gate.gh.now > queued + timedelta(hours=23)
    assert gate.gh.discord == [f"{nt.GAVE_UP_PUSH} https://github.com/music-assistant/server/pull/1"] and gate.gh.gate["pushes"] == {}
    starts = sorted(poll.parse_time(r["created_at"]) for r in gate.gh.review_runs)
    assert len(starts) > 10 and all(b - a >= rules.REVIEW_GAP for a, b in zip(starts[1:], starts[2:]))  # hourly after the first retry


@pytest.mark.parametrize("pushes, reviews", [(None, "github"), ("github", "claude"), ("shadow", "github"), ("github", None)])
def test_with_the_switch_off_the_gate_is_todays_and_drops_its_pending_pushes(monkeypatch, capsys, pushes, reviews):
    today = Gate()
    today.run(monkeypatch, pushes=pushes, reviews=reviews)
    assert today.gh.fired == [{"since": today.state["last_run_at"], "daily": False, "prs": [{"key": KEY, "reasons": ["new commit"]}],
                              "actions": "routine"}]
    assert today.gh.review_dispatched == [] and set(today.gh.gate) == {"fired_at", "fired_actions", "prs", "daily", "misses"}
    assert not [c for c in today.gh.calls if "actions/workflows" in c or "responses/" in c]
    gate = Gate()
    pending = with_pushes()
    rid = pq.want(pending, "server", 1, HEAD, gate.gh.now - timedelta(minutes=5))
    gate.gh.gate, gate.gh.gate_sha = pending, "g0"
    capsys.readouterr()
    gate.run(monkeypatch, pushes=pushes, reviews=reviews)
    assert gate.gh.fired == today.gh.fired and gate.gh.review_dispatched == []
    assert gate.gh.gate["pushes"] == {} and f"dropping {rid}" in capsys.readouterr().out


def test_with_the_switch_off_a_started_push_that_would_retry_ends_and_the_pr_goes_back_with_todays_reasons(monkeypatch):
    gate = Gate()
    gate.run(monkeypatch, event="repository_dispatch")
    gate.end_push("incomplete", judge="crash")
    gate.gh.later(60)
    gate.run(monkeypatch, event="repository_dispatch", pushes=None)
    assert len(gate.gh.review_dispatched) == 1 and gate.gh.gate["pushes"] == {}
    assert [(e["outcome"], e["judge"], e["request"]["attempt"]) for e in gate.gh.gate["ended"]] == [("incomplete", "crash", 1)]
    gate.gh.later(60)
    gate.run(monkeypatch, pushes=None)
    assert gate.gh.fired == [{"since": gate.state["last_run_at"], "daily": False, "prs": [{"key": KEY, "reasons": ["new commit"]}],
                              "actions": "routine"}]
    assert len(gate.gh.review_dispatched) == 1


def test_with_the_switch_off_a_running_push_keeps_its_pr_out_until_it_ends(monkeypatch):
    gate = Gate()
    gate.run(monkeypatch, event="repository_dispatch")
    gate.gh.later(10)
    gate.run(monkeypatch, pushes=None)
    assert gate.gh.fired == [] and gate.gh.gate["pushes"][RID]["status"] == "started"
    gate.end_push("done", judge="ok")
    gate.gh.later(60)
    gate.run(monkeypatch, pushes=None)
    assert gate.gh.fired[-1]["prs"] == [{"key": KEY, "reasons": ["new commit"]}]  # not "reviewed on Actions": the routine's own rules
    assert [(e["outcome"], e["judge"]) for e in gate.gh.gate["ended"]] == [("done", "ok")]


GATE_SAVE = "PUT repos/music-assistant/ai-agents/contents/gate.json"
GAVE_UP_LINE = f"{nt.GAVE_UP_PUSH} https://github.com/music-assistant/server/pull/1"


def give_up_due(monkeypatch, judge="crash"):
    """A gate whose push the next run gives up on: incomplete twice, the second time a day after it was queued."""
    gate = Gate()
    gate.run(monkeypatch, event="repository_dispatch")
    gate.end_push("incomplete", judge=judge)
    gate.gh.later(60)
    gate.run(monkeypatch, event="repository_dispatch")
    gate.end_push("incomplete", judge=judge)
    gate.gh.later(24 * 60)
    return gate


def waiting_for_an_hourly_retry(monkeypatch, judge):
    """A gate whose push waits for its hourly retry: incomplete twice with this judge, and its PR held from the routine so far."""
    gate = Gate()
    gate.run(monkeypatch)
    for _ in range(2):
        gate.end_push("incomplete", judge=judge)
        gate.gh.later(10)
        gate.run(monkeypatch, event="repository_dispatch")
    push = gate.gh.gate["pushes"][RID]
    assert push["status"] == "pending" and push["retry_at"] and gate.gh.fired == [] and KEY in gate.gh.gate["cutoffs"]
    gate.gh.later(10)
    return gate


def test_a_push_waiting_for_an_hourly_retry_after_posting_goes_to_the_routine_as_reviewed_once(monkeypatch):
    gate = waiting_for_an_hourly_retry(monkeypatch, "ok")
    gate.run(monkeypatch)
    assert gate.gh.fired == [{"since": gate.state["last_run_at"], "daily": False, "prs": [{"key": KEY, "reasons": ["reviewed on Actions"]}],
                              "actions": "routine"}]
    assert gate.gh.gate["pushes"] == {} and gate.gh.gate["cutoffs"] == {}
    assert [(e["outcome"], e["judge"]) for e in gate.gh.gate["ended"]] == [("incomplete", "ok")]
    gate.state["prs"][KEY]["reviewed_head_sha"] = HEAD  # the routine took it
    gate.state["last_run_at"] = gate.gh.now.isoformat()
    for _ in range(3):
        gate.gh.later(60)
        gate.run(monkeypatch)
    assert len(gate.gh.fired) == 1 and len(gate.gh.review_dispatched) == 2


def test_a_push_waiting_after_posting_stays_pending_when_waking_the_routine_fails(monkeypatch):
    gate = waiting_for_an_hourly_retry(monkeypatch, "ok")
    gate.gh.fire_works = False
    gate.run(monkeypatch)
    assert gate.gh.fire_tries == 1 and gate.gh.fired == []
    assert gate.gh.gate["pushes"][RID]["status"] == "pending" and gate.gh.gate["ended"] == [] and KEY in gate.gh.gate["cutoffs"]


def test_a_pr_whose_push_ended_on_hand_back_goes_back_again_until_the_routine_saves(monkeypatch):
    gate = waiting_for_an_hourly_retry(monkeypatch, "ok")
    gate.run(monkeypatch)
    gate.gh.later(90)  # past RUN_GRACE, and state.json still hasn't the head
    gate.run(monkeypatch)
    assert [f["prs"] for f in gate.gh.fired] == [[{"key": KEY, "reasons": ["reviewed on Actions"]}]] * 2
    assert gate.gh.gate["pushes"] == {} and len(gate.gh.gate["ended"]) == 1 and len(gate.gh.review_dispatched) == 2


def test_a_wake_up_ends_only_the_pushes_handed_back_as_reviewed(monkeypatch, capsys):
    monkeypatch.setattr(nt, "fire", lambda payload: True)
    gate = with_pushes(attempts=[])
    crashed, posted = pq.want(gate, "server", 1, HEAD, nt.NOW), pq.want(gate, "server", 2, HEAD, nt.NOW)
    gate["pushes"][crashed].update(attempt=2, tries=2, judge="crash")
    gate["pushes"][posted].update(attempt=2, tries=2, judge="ok")
    work = {KEY: ["new comment"], "server#2": ["reviewed on Actions"]}
    gate = nt.wake_routine("music-assistant/ai-agents", "t", {"last_run_at": RUN.isoformat()}, gate, work, RUN)
    assert list(gate["pushes"]) == [crashed] and gate["pushes"][crashed]["status"] == "pending"
    assert [(e["request"]["pr"], e["outcome"], e["judge"]) for e in gate["ended"]] == [(2, "incomplete", "ok")]
    assert f"{posted} ended: incomplete" in capsys.readouterr().out


def test_a_push_waiting_for_an_hourly_retry_without_a_posted_review_keeps_its_pr_held(monkeypatch):
    gate = waiting_for_an_hourly_retry(monkeypatch, "crash")
    gate.run(monkeypatch)
    assert gate.gh.fired == [] and KEY in gate.gh.gate["cutoffs"]


def test_a_push_given_up_after_posting_goes_to_the_routine_as_reviewed(monkeypatch):
    gate = give_up_due(monkeypatch, judge="ok")
    gate.run(monkeypatch, event="repository_dispatch")
    assert gate.gh.discord == [GAVE_UP_LINE] and [(e["outcome"], e["judge"]) for e in gate.gh.gate["ended"]] == [("gave-up", "ok")]
    gate.run(monkeypatch)
    assert gate.gh.fired[-1]["prs"] == [{"key": KEY, "reasons": ["reviewed on Actions"]}] and gate.gh.discord == [GAVE_UP_LINE]


def test_a_push_that_github_keeps_refusing_is_given_up_after_24_hours(monkeypatch):
    gate = Gate()
    gate.gh.refused["POST " + DISPATCHES] = 422
    gate.run(monkeypatch, event="repository_dispatch")
    for _ in range(24):
        assert gate.gh.gate["pushes"][RID]["status"] == "pending" and gate.gh.discord == []
        gate.gh.later(61)
        gate.run(monkeypatch, event="repository_dispatch")
    assert gate.gh.discord == [GAVE_UP_LINE] and gate.gh.gate["pushes"] == {}
    assert [e["outcome"] for e in gate.gh.gate["ended"]] == ["gave-up"] and gate.gh.posted == []
    gate.run(monkeypatch)
    assert gate.gh.fired[-1]["prs"] == [{"key": KEY, "reasons": ["review failed on Actions"]}]
    assert gate.gh.discord == [GAVE_UP_LINE]


def test_a_give_up_is_told_once_and_only_after_it_was_saved(monkeypatch):
    gate = give_up_due(monkeypatch)
    gate.gh.broken.add(GATE_SAVE)
    with pytest.raises(RuntimeError):
        gate.run(monkeypatch, event="repository_dispatch")
    assert gate.gh.discord == []
    gate.gh.broken.clear()
    gate.gh.broken.add("repos/music-assistant/ai-agents/contents/CLAUDE.md")  # the run dies after following
    with pytest.raises(RuntimeError):
        gate.run(monkeypatch, event="repository_dispatch")
    assert gate.gh.discord == [GAVE_UP_LINE] and gate.gh.gate["pushes"] == {}
    gate.gh.broken.clear()
    gate.run(monkeypatch)
    assert gate.gh.discord == [GAVE_UP_LINE]


def test_a_failing_save_while_starting_pushes_still_wakes_the_routine(monkeypatch, capsys):
    gate = Gate()
    gate.nodes.append(pr(number=2, comments=said(gate.gh.now - timedelta(minutes=10))))
    gate.state["prs"]["server#2"] = {"reviewed_head_sha": "h2"}
    gate.gh.fail_first.add(GATE_SAVE)
    gate.run(monkeypatch)
    assert gate.gh.review_dispatched == [] and "warning: starting pushes failed" in capsys.readouterr().out
    assert gate.gh.fired == [{"since": gate.state["last_run_at"], "daily": False, "prs": [{"key": "server#2", "reasons": ["new comment"]}],
                              "actions": "routine"}]
    assert gate.gh.gate["fired_at"] == gate.gh.now.isoformat()


def test_a_failing_save_after_following_still_wakes_the_routine_and_tells_after_the_next_save(monkeypatch):
    gate = give_up_due(monkeypatch)
    gate.gh.fail_first.add(GATE_SAVE)
    gate.run(monkeypatch)
    assert gate.gh.fired[-1]["prs"] == [{"key": KEY, "reasons": ["review failed on Actions"]}]
    assert gate.gh.discord == [GAVE_UP_LINE] and [e["outcome"] for e in gate.gh.gate["ended"]] == ["gave-up"]


def test_a_forged_wake_with_nothing_new_starts_nothing(monkeypatch):
    gate = Gate()
    gate.state["prs"][KEY]["reviewed_head_sha"] = HEAD
    gate.nodes[0]["comments"] = said(gate.gh.now - timedelta(minutes=5))
    gate.run(monkeypatch, event="repository_dispatch")
    assert gate.gh.review_dispatched == [] and gate.gh.fired == [] and gate.gh.gate is None


def test_pending_pushes_of_closed_draft_or_moved_prs_go(monkeypatch):
    gate = Gate()
    pending = with_pushes()
    for number in (1, 2, 3):
        pq.want(pending, "server", number, OLD, gate.gh.now - timedelta(hours=2))
    gate.gh.gate, gate.gh.gate_sha = pending, "g0"
    gate.nodes = [pr(number=1, headRefOid=OLD, isDraft=True), new_commit(2)]  # 3 is closed; 2 moved on
    gate.state["prs"] = {}
    gate.run(monkeypatch, event="repository_dispatch")
    assert [d["request_id"] for d in gate.gh.review_dispatched] == [rules.push_id("server", 2, HEAD)]
    assert list(gate.gh.gate["pushes"]) == [rules.push_id("server", 2, HEAD)]


def test_a_burst_starts_as_many_as_may_run_at_once(monkeypatch):
    gate = Gate()
    numbers = range(1, pq.MAX_RUNNING + 3)
    gate.nodes = [new_commit(n) for n in numbers]
    gate.state["prs"] = {f"server#{n}": {"reviewed_head_sha": OLD} for n in numbers}
    gate.run(monkeypatch, event="repository_dispatch")
    assert len(gate.gh.review_dispatched) == pq.MAX_RUNNING
    assert sorted(r["status"] for r in gate.gh.gate["pushes"].values()) == ["pending"] * 2 + ["started"] * pq.MAX_RUNNING


def test_a_new_head_starts_before_an_older_due_retry(monkeypatch):
    gate = Gate()
    pending = with_pushes()
    retry = pq.want(pending, "server", 1, HEAD, gate.gh.now - timedelta(hours=2))
    pending["pushes"][retry].update(attempt=1, tries=1)
    # One start is left in the hour
    pending["starts"] = [{"key": f"server#{n}", "time": (gate.gh.now - timedelta(minutes=10)).isoformat(), "retry": False}
                         for n in range(50, 49 + pq.MAX_STARTS_PER_HOUR)]
    gate.gh.gate, gate.gh.gate_sha = pending, "g0"
    gate.nodes.append(new_commit(2))
    gate.state["prs"]["server#2"] = {"reviewed_head_sha": OLD}
    gate.run(monkeypatch, event="repository_dispatch")
    assert [d["request_id"] for d in gate.gh.review_dispatched] == [rules.push_id("server", 2, HEAD)]
    assert gate.gh.gate["pushes"][retry]["status"] == "pending"


def test_a_refused_dispatch_leaves_the_push_pending(monkeypatch):
    gate = Gate()
    gate.gh.refused["POST " + DISPATCHES] = 422
    gate.run(monkeypatch, event="repository_dispatch")
    push = gate.gh.gate["pushes"][RID]
    assert push["status"] == "pending" and push["attempt"] == 1


def router(gate, monkeypatch, minutes=0):
    """One poll of the router on the gate's FakeGitHub, with the switches of the gate's last run."""
    monkeypatch.setenv("COMMANDS_BY", "github")
    gate.gh.later(minutes)
    gate.gh.run(monkeypatch)


def ended_with_legs(gate, rid, number, outcome, **legs):
    gate.gh.end_run(rid, outcome)
    gate.gh.responses[f"server-{number}"][-1].update(legs={"grok": "ok", "sage": "ok", "claude": "ok", **legs}, judge="ok")


def test_a_pushs_failed_first_attempt_counts_in_the_legs_health_when_it_is_retried(monkeypatch):
    gate = Gate()
    gate.gh.prs["server#2"] = dict(gate.gh.prs["server#1"], number=2)
    gate.run(monkeypatch, event="repository_dispatch")
    router(gate, monkeypatch)
    ended_with_legs(gate, RID, 1, "incomplete", sage="exit")
    gate.gh.later(5)
    gate.run(monkeypatch, event="repository_dispatch")
    assert [d["attempt"] for d in gate.gh.review_dispatched] == ["1", "2"] and gate.gh.gate["pushes"][RID]["tries"] == 1
    assert [(a["request"]["attempt"], a["request"]["tries"], a["entry"]["legs"]["sage"]) for a in gate.gh.gate["attempts"]] == [(1, 0, "exit")]
    # A review request's first attempt on another PR fails the same leg
    gate.gh.admin("alice")
    asked = fake_comment(7, "server", 2, "@Bot-MArley review")
    asked["created_at"] = asked["updated_at"] = (gate.gh.now - timedelta(minutes=1)).isoformat()
    gate.gh.add(asked)
    router(gate, monkeypatch, minutes=1)
    ended_with_legs(gate, "server-2-issue-7", 2, "done", sage="timeout")
    router(gate, monkeypatch, minutes=5)
    out = f"{rules.LEG_OUT[0].format(leg='sage')} {rules.LEG_OUT[1]}"
    assert gate.gh.discord == [out]
    # The push's retry fails another leg: a retry says nothing about the legs
    legs = copy.deepcopy(gate.gh.state["health"]["legs"])
    ended_with_legs(gate, RID, 1, "incomplete", grok="exit")
    gate.gh.later(5)
    gate.run(monkeypatch, event="repository_dispatch")
    assert gate.gh.gate["pushes"][RID]["status"] == "pending" and len(gate.gh.gate["attempts"]) == 2
    router(gate, monkeypatch, minutes=5)
    assert gate.gh.state["health"]["legs"] == legs and gate.gh.discord == [out]


def test_after_wake_keeps_the_pushes():
    kept = with_pushes(pushes={RID: {"status": "started"}}, starts=[{"key": KEY}], ended=[{"outcome": "done"}], cutoffs={KEY: "t"},
                       attempts=[{"time": "t"}])
    gate = nt.after_wake({**kept, "fired_at": None, "misses": 0, "alarm_at": "a"}, RUN, True, 1, False)
    assert {k: gate[k] for k in kept} == kept and gate["alarm_at"] == "a"


# --- refreshes: shadow and github --------------------------------------------------------------------

def talk_gate():
    gate = Gate()
    gate.state["prs"][KEY] = {"reviewed_head_sha": HEAD}
    gate.nodes = [pr(number=2, headRefOid="h2", comments=said(gate.gh.now - timedelta(minutes=10)))]
    gate.state["prs"]["server#2"] = {"reviewed_head_sha": "h2"}
    gate.gh.results[JUDGE_OF("server", 2, "h2")] = {"status": "ok", "head_sha": "h2"}  # Actions judged the head
    return gate


def JUDGE_OF(repo, number, head):
    return f"results/{repo}-{number}-{head}-judge.json"


@pytest.mark.parametrize("triage", [None, "claude"])
def test_refreshes_only_when_shadow_or_github(monkeypatch, triage):
    gate = talk_gate()
    gate.run(monkeypatch, triage=triage)
    assert "refreshes" not in gate.gh.gate and "refreshes_ended" not in gate.gh.gate
    assert gate.gh.review_dispatched == []


def test_a_shadow_gate_queues_and_starts_a_refresh_for_talk(monkeypatch):
    gate = talk_gate()
    gate.run(monkeypatch, triage="shadow")
    [sent] = gate.gh.review_dispatched
    assert sent["action"] == "refresh" and sent["attempt"] == "1" and sent["head_sha"] == "h2" and sent["shadow"] == "false"
    assert re.fullmatch(r"server-2-refresh-h2-\d{10}", sent["request_id"])
    assert sent["request"] == {"repo": "server", "pr": 2, "action": "refresh", "head_sha": "h2", "requested_by": "", "comments": []}
    saved = gate.gh.gate
    [request] = saved["refreshes"].values()
    assert request["status"] == "started" and request["request_id"] == sent["request_id"]
    assert saved["starts"] == [] and saved["cutoffs"] == {} and saved["attempts"] == []  # the push machinery is untouched


@pytest.mark.parametrize("event, pushes, reviews", [("repository_dispatch", "github", "github"), ("schedule", "shadow", "github"),
                                                    ("schedule", "github", "claude")])
def test_no_refresh_on_a_bot_push_or_while_the_gate_is_not_live(monkeypatch, event, pushes, reviews):
    gate = talk_gate()
    gate.run(monkeypatch, event=event, pushes=pushes, reviews=reviews, triage="shadow")
    assert gate.gh.review_dispatched == [] and "refreshes" not in (gate.gh.gate or {})


def test_refresh_keeps_pr_in_routine_work(monkeypatch):
    gate = talk_gate()
    gate.run(monkeypatch, triage="shadow")
    assert gate.gh.fired == [{"since": gate.state["last_run_at"], "daily": False, "prs": [{"key": "server#2", "reasons": ["new comment"]}],
                              "actions": "routine"}]
    assert "refreshes" in gate.gh.gate  # kept across the wake-up
    first = copy.deepcopy(gate.gh.gate)
    gate.gh.later(nt.RUN_GRACE.total_seconds() // 60 + 1)  # the routine's run never saved, so the gate wakes it again
    gate.run(monkeypatch, triage="shadow")  # the started refresh keeps the PR in the payload and is not queued again
    assert gate.gh.gate["refreshes"] == first["refreshes"] and len(gate.gh.review_dispatched) == 1
    assert len(gate.gh.fired) == 2 and gate.gh.fired[-1]["prs"] == [{"key": "server#2", "reasons": ["new comment"]}]


def test_a_refresh_that_ended_leaves_the_refreshes_ended(monkeypatch):
    gate = talk_gate()
    gate.run(monkeypatch, triage="shadow")
    rid = gate.gh.review_dispatched[0]["request_id"]
    gate.gh.end_run(rid, "done")
    gate.gh.later(60)
    gate.run(monkeypatch, triage="shadow")
    assert gate.gh.gate["refreshes_ended"][rid]["outcome"] == "done"
    assert len(gate.gh.review_dispatched) == 1  # the same news, which the routine hasn't saved yet, is not refreshed again


def test_no_refresh_for_a_head_actions_never_judged(monkeypatch):
    gate = talk_gate()
    gate.gh.results.clear()  # the routine reviewed the head itself
    gate.run(monkeypatch, triage="shadow")
    assert gate.gh.review_dispatched == [] and gate.gh.gate["refreshes"] == {}
    assert gate.gh.fired[-1]["prs"] == [{"key": "server#2", "reasons": ["new comment"]}]  # the routine still gets it


def test_refreshes_start_only_in_the_running_slots_the_pushes_and_started_refreshes_leave(monkeypatch):
    monkeypatch.setattr(pq, "MAX_RUNNING", 5)
    gate = Gate()
    gate.nodes = [new_commit(number=n) for n in (1, 2, 3)]
    gate.state["prs"] = {f"server#{n}": {"reviewed_head_sha": OLD} for n in (1, 2, 3)}
    for n in (10, 11, 12):
        gate.nodes.append(pr(number=n, headRefOid=f"h{n}", comments=said(gate.gh.now - timedelta(minutes=10))))
        gate.state["prs"][f"server#{n}"] = {"reviewed_head_sha": f"h{n}"}
        gate.gh.results[JUDGE_OF("server", n, f"h{n}")] = {"status": "ok", "head_sha": f"h{n}"}
    rid = f"server-20-refresh-h20-{gate.gh.now:%y%m%d%H%M}"
    gate.gh.gate = {"refreshes": {rid: {"repo": "server", "pr": 20, "action": "refresh", "head_sha": "h20", "request_id": rid, "requested_by": "",
                                        "comments": [], "status": "started", "attempt": 1, "last": True, "queued_at": gate.gh.now.isoformat(),
                                        "started_at": gate.gh.now.isoformat(), "moved": 0, "tries": 0}}, "refreshes_ended": {}}
    gate.gh.gate_sha = "g0"
    gate.gh.review_runs.insert(0, {"display_title": f"Review {rid} attempt 1", "status": "queued", "created_at": gate.gh.now.isoformat()})
    gate.run(monkeypatch, triage="shadow")
    sent = [(d["action"], d["pr"]) for d in gate.gh.review_dispatched]
    assert sent == [("push", "1"), ("push", "2"), ("push", "3"), ("refresh", "10")]  # 3 pushes, 1 started refresh: one slot is left
    assert sum(r["status"] == "started" for r in (*gate.gh.gate["pushes"].values(), *gate.gh.gate["refreshes"].values())) == 5


# --- the gate with TRIAGE_BY=github: a cutoff per PR, refreshes on every live run, adoption, and who acts ----------

def test_since_seeded_once(monkeypatch):
    gate = Gate()
    first = gate.state["last_run_at"]
    gate.run(monkeypatch, triage="github")
    assert gate.gh.gate["since"] == first and gate.gh.gate["handled"] == {KEY: gate.gh.now.isoformat()}  # the push's start
    gate.gh.gate["handled"]["server#99"] = gate.gh.now.isoformat()  # a PR that has closed since: kept a day, in case it opens again
    gate.gh.later(90)
    gate.state["last_run_at"] = gate.gh.now.isoformat()
    gate.run(monkeypatch, triage="github")
    assert gate.gh.gate["since"] == first and set(gate.gh.gate["handled"]) == {KEY, "server#99"}
    gate.gh.later(24 * 60)
    gate.state["last_run_at"] = gate.gh.now.isoformat()
    gate.run(monkeypatch, triage="github")
    assert set(gate.gh.gate["handled"]) == {KEY}


def test_cutoff_moves_with_each_started_push_or_refresh(monkeypatch):
    gate = Gate()
    gate.nodes[0]["comments"] = said(gate.gh.now - timedelta(minutes=30))
    gate.run(monkeypatch, triage="github")
    gate.end_push("done")
    gate.gh.later(60)
    gate.run(monkeypatch, triage="github")  # the comment came before the push started: the push review saw it
    assert gate.gh.fired == [{"since": gate.state["last_run_at"], "daily": False, "prs": [{"key": KEY, "reasons": ["reviewed on Actions"]}],
                              "actions": "github"}]
    assert [d["action"] for d in gate.gh.review_dispatched] == ["push"]
    gate.state["prs"][KEY]["reviewed_head_sha"] = HEAD  # the routine recorded the push review
    gate.nodes[0]["comments"]["nodes"].append({"createdAt": (gate.gh.now + timedelta(minutes=10)).isoformat(), "author": PERSON})
    gate.gh.later(20)
    gate.run(monkeypatch, event="repository_dispatch", triage="github")
    assert [d["action"] for d in gate.gh.review_dispatched] == ["push", "refresh"]
    assert gate.gh.gate["handled"][KEY] == gate.gh.now.isoformat()
    gate.gh.end_run(gate.gh.review_dispatched[-1]["request_id"], "done")
    gate.gh.later(60)
    gate.run(monkeypatch, event="repository_dispatch", triage="github")  # the comment came before the refresh started
    assert len(gate.gh.review_dispatched) == 2
    gate.nodes[0]["comments"]["nodes"].append({"createdAt": (gate.gh.now - timedelta(minutes=5)).isoformat(), "author": PERSON})
    gate.run(monkeypatch, event="repository_dispatch", triage="github")  # one after it
    assert [d["action"] for d in gate.gh.review_dispatched] == ["push", "refresh", "refresh"]


def test_a_pr_that_closes_and_opens_again_gets_a_refresh_for_its_news(monkeypatch):
    gate = Gate()
    gate.run(monkeypatch, triage="github")
    gate.end_push("done")
    gate.state["prs"][KEY]["reviewed_head_sha"] = HEAD
    gate.nodes[0]["comments"]["nodes"].append({"createdAt": (gate.gh.now + timedelta(minutes=10)).isoformat(), "author": PERSON})
    gate.gh.later(20)
    gate.run(monkeypatch, event="repository_dispatch", triage="github")
    gate.gh.end_run(gate.gh.review_dispatched[-1]["request_id"], "done")
    node = gate.nodes.pop(0)  # it closes
    gate.gh.later(60)
    gate.run(monkeypatch, event="repository_dispatch", triage="github")
    gate.nodes.insert(0, node)  # and opens again, with a maintainer's comment
    node["comments"]["nodes"].append({"createdAt": (gate.gh.now + timedelta(minutes=5)).isoformat(), "author": PERSON})
    gate.gh.later(10)
    gate.run(monkeypatch, event="repository_dispatch", triage="github")
    assert [d["action"] for d in gate.gh.review_dispatched] == ["push", "refresh", "refresh"]


def test_a_refresh_asked_for_by_hand_starts_without_news(monkeypatch, capsys):
    gate = talk_gate()
    gate.nodes[0]["comments"] = {"nodes": []}
    gate.run(monkeypatch, event="workflow_dispatch", triage="github")
    assert gate.gh.review_dispatched == []
    gate.run(monkeypatch, event="workflow_dispatch", triage="github", refresh="server#2, frontend#x server#77")
    assert [(d["action"], d["pr"]) for d in gate.gh.review_dispatched] == [("refresh", "2")]
    logged = capsys.readouterr().out
    assert "ignoring 'frontend#x': not a PR such as server#123" in logged and "not refreshing server#77: it isn't an open PR" in logged


def test_refreshes_on_a_repository_dispatch_run(monkeypatch):
    gate = talk_gate()
    gate.run(monkeypatch, event="repository_dispatch", triage="github")
    assert [(d["action"], d["pr"]) for d in gate.gh.review_dispatched] == [("refresh", "2")] and gate.gh.fired == []


def test_live_reasons_set_aside_what_only_the_routine_answers():
    reasons = ["approve requested", "merge requested", "reporter replied on support#5", "retry failed post", "no sage review", "new comment"]
    assert nt.live_reasons(reasons) == ["new comment"]


@pytest.mark.parametrize("routine_only", ["merge requested", "no gpt review"])
@pytest.mark.parametrize("triage, refreshed", [("github", True), ("shadow", False)])
def test_routine_only_reasons_dont_block_a_refresh(monkeypatch, routine_only, triage, refreshed):
    gate = talk_gate()
    if routine_only == "merge requested":
        gate.gh.state["merge_requests"] = {"server#2": {"head_sha": "h2", "time": (gate.gh.now - timedelta(minutes=5)).isoformat()}}
    else:
        gate.state["prs"]["server#2"]["no_gpt_review"] = True
    gate.run(monkeypatch, triage=triage)
    assert gate.gh.fired[-1]["prs"] == [{"key": "server#2", "reasons": sorted([routine_only, "new comment"])}]
    assert [d["action"] for d in gate.gh.review_dispatched] == (["refresh"] if refreshed else [])


def test_talk_that_comes_with_a_push_reviews_hand_off_refreshes(monkeypatch):
    gate = Gate()
    gate.run(monkeypatch, triage="github")
    gate.end_push("done")
    gate.nodes[0]["comments"] = said(gate.gh.now + timedelta(minutes=20))
    gate.gh.later(60)
    gate.run(monkeypatch, triage="github")  # state.json hasn't the head yet: the routine hasn't recorded the push review
    assert gate.gh.fired[-1]["prs"] == [{"key": KEY, "reasons": ["new comment", "reviewed on Actions"]}]
    assert [d["action"] for d in gate.gh.review_dispatched] == ["push", "refresh"]


def test_board_request_refreshes_once(monkeypatch):
    gate = talk_gate()
    gate.nodes[0]["comments"] = {"nodes": []}
    gate.gh.state["board_requests"] = {"server#2": {"time": (gate.gh.now - timedelta(minutes=5)).isoformat()}}
    gate.run(monkeypatch, triage="github")
    [sent] = gate.gh.review_dispatched
    assert sent["action"] == "refresh" and gate.gh.fired[-1]["prs"] == [{"key": "server#2", "reasons": ["board item requested"]}]
    gate.gh.end_run(sent["request_id"], "done")
    gate.gh.later(90)
    gate.run(monkeypatch, triage="github")
    assert len(gate.gh.review_dispatched) == 1 and len(gate.gh.fired) == 1


@pytest.mark.parametrize("event", ["schedule", "workflow_dispatch", "repository_dispatch"])
def test_adoption_queues_routine_heads_without_a_judge(monkeypatch, event):
    gate = Gate()
    gate.nodes = [pr(number=n, headRefOid=f"h{n}", isDraft=n == 2) for n in range(1, 21)]
    gate.state["prs"] = {f"server#{n}": {"reviewed_head_sha": f"h{n}"} for n in range(1, 21)}
    gate.gh.results[JUDGE_OF("server", 3, "h3")] = {"status": "ok", "head_sha": "h3"}  # judged on Actions
    pushed = with_pushes(attempts=[])  # a push of 5's head, whose review failed
    pq.end(pushed, pq.want(pushed, "server", 5, "h5", gate.gh.now - timedelta(hours=2)), "done", "crash", gate.gh.now - timedelta(hours=1))
    gate.gh.gate, gate.gh.gate_sha = pushed, "g0"
    gate.run(monkeypatch, event=event, triage="github")
    queued = {r["pr"] for r in gate.gh.gate["pushes"].values()}
    if event != "schedule":
        assert queued == set() and gate.gh.review_dispatched == []
        return
    assert len(queued) == nt.ADOPT_PER_RUN and not queued & {2, 3, 5}
    assert all(r["head_sha"] == f"h{r['pr']}" for r in gate.gh.gate["pushes"].values())
    assert len(gate.gh.review_dispatched) == pq.MAX_RUNNING


def test_no_adoption_of_a_head_given_up_on(monkeypatch):
    gate = Gate()
    gate.nodes = [pr(number=n, headRefOid=f"h{n}") for n in (1, 2)]
    gate.state["prs"] = {f"server#{n}": {"reviewed_head_sha": f"h{n}"} for n in (1, 2)}
    gate.gh.gate, gate.gh.gate_sha = with_pushes(attempts=[], given_up={"server#1": "h1"}), "g0"
    gate.run(monkeypatch, triage="github")
    assert [(r["pr"], r["head_sha"]) for r in gate.gh.gate["pushes"].values()] == [(2, "h2")]


def test_payload_says_who_acts(monkeypatch):
    gate = talk_gate()
    gate.run(monkeypatch, triage="github")
    assert gate.gh.fired[-1]["actions"] == "github" and gate.gh.gate["fired_actions"] == "github"

    def news():  # the routine saved its state, and someone spoke since
        gate.gh.later(90)
        gate.state["last_run_at"] = (gate.gh.now - timedelta(minutes=10)).isoformat()
        gate.nodes[0]["comments"]["nodes"].append({"createdAt": (gate.gh.now - timedelta(minutes=5)).isoformat(), "author": PERSON})
    news()
    gate.gh.fire_works = False
    gate.run(monkeypatch, triage="shadow")
    assert gate.gh.fire_tries == 2 and gate.gh.gate["fired_actions"] == "github"  # a failed wake-up keeps what the last one said
    news()
    gate.gh.fire_works = True
    gate.run(monkeypatch, triage="shadow")
    assert gate.gh.fired[-1]["actions"] == "routine" and gate.gh.gate["fired_actions"] == "routine"


def test_after_wake_keeps_handled_and_since():
    kept = {"handled": {KEY: RUN.isoformat()}, "since": RUN.isoformat()}
    fired_at = (RUN - timedelta(hours=1)).isoformat()
    gate = nt.after_wake({**kept, "fired_at": fired_at, "fired_actions": "github", "misses": 0}, RUN, False, 1, False, "routine")
    assert {k: gate[k] for k in kept} == kept and gate["fired_at"] == fired_at and gate["fired_actions"] == "github"
    gate = nt.after_wake(gate, RUN, True, 1, False, "routine")
    assert {k: gate[k] for k in kept} == kept and gate["fired_at"] == nt.NOW.isoformat() and gate["fired_actions"] == "routine"


DASHBOARD_RUNNING = "GET repos/music-assistant/ai-agents/actions/workflows/dashboard.yml/runs?status=in_progress&per_page=1"
BUILD_JOB = "GET repos/music-assistant/ai-agents/actions/runs/7/jobs"


@pytest.mark.parametrize("triage", ["shadow", None])
def test_no_routine_fire_while_the_dashboard_runs(monkeypatch, capsys, triage):
    """Only at the switch back from github: the last fire told the routine not to act, and a running build may still be acting."""
    gate = talk_gate()
    fired_at = (gate.gh.now - timedelta(hours=3)).isoformat()
    gate.gh.gate, gate.gh.gate_sha = {"fired_at": fired_at, "fired_actions": "github", "prs": 1, "daily": False, "misses": 0}, "g0"
    gate.gh.dashboard_runs = [{"id": 7, "status": "in_progress"}]
    gate.gh.dashboard_jobs = {7: [{"name": nt.BUILD_JOB, "status": "in_progress"}, {"name": "Summarise the reporters' replies", "status": "queued"}]}
    gate.run(monkeypatch, triage=triage)
    assert gate.gh.fire_tries == 0 and gate.gh.gate["fired_at"] == fired_at and gate.gh.gate["misses"] == 0
    assert "  server#2: new comment" in capsys.readouterr().out
    assert [c for c in gate.gh.calls if "dashboard.yml" in c or "actions/runs/" in c] == [DASHBOARD_RUNNING, BUILD_JOB]
    gate.gh.dashboard_runs = [{"status": "completed"}]
    gate.gh.later(60)
    gate.run(monkeypatch, triage=triage)
    assert gate.gh.fired[-1]["actions"] == "routine"


@pytest.mark.parametrize("jobs", [[{"name": nt.BUILD_JOB, "status": "completed"}, {"name": "Summarise the reporters' replies", "status": "in_progress"}],
                                  None])
def test_a_dashboard_run_whose_build_is_done_or_cant_be_read_holds_no_fire(monkeypatch, jobs):
    gate = talk_gate()
    gate.gh.gate, gate.gh.gate_sha = {"fired_at": (gate.gh.now - timedelta(hours=3)).isoformat(), "fired_actions": "github", "prs": 1,
                                      "daily": False, "misses": 0}, "g0"
    gate.gh.dashboard_runs = [{"id": 7, "status": "in_progress"}]
    if jobs is None:
        gate.gh.broken.add("repos/music-assistant/ai-agents/actions/runs/7/jobs")  # fails open
    else:
        gate.gh.dashboard_jobs = {7: jobs}
    gate.run(monkeypatch, triage="shadow")
    assert gate.gh.fired[-1]["actions"] == "routine" and BUILD_JOB in gate.gh.calls


def test_a_running_dashboard_holds_no_fire_after_one_that_told_the_routine_to_act(monkeypatch):
    gate = talk_gate()
    fired_at = (gate.gh.now - timedelta(hours=3)).isoformat()
    gate.gh.gate, gate.gh.gate_sha = {"fired_at": fired_at, "fired_actions": "routine", "prs": 1, "daily": False, "misses": 0}, "g0"
    gate.gh.dashboard_runs = [{"status": "in_progress"}]
    gate.run(monkeypatch, triage="shadow")
    assert gate.gh.fired[-1]["actions"] == "routine" and not [c for c in gate.gh.calls if "dashboard.yml" in c]


def test_a_running_dashboard_holds_no_fire_that_tells_the_routine_not_to_act(monkeypatch):
    gate = talk_gate()
    gate.gh.dashboard_runs = [{"status": "in_progress"}]
    gate.run(monkeypatch, triage="github")
    assert gate.gh.fired[-1]["actions"] == "github" and not [c for c in gate.gh.calls if "dashboard.yml" in c]


def test_backlog_links_or_backlog(monkeypatch):
    read = []
    monkeypatch.setattr(nt, "api", lambda method, path, token: read.append(path) or {"updated_at": "2026-11-19T10:30:00Z"})
    monkeypatch.setattr(nt, "paged", lambda path, token: [])
    assert nt.backlog_reasons({"backlog": [5]}, "t", set(), SINCE) == ["backlog#5 changed"]
    assert nt.backlog_reasons({"backlog_links": ["music-assistant/backlog#7"], "backlog": [5]}, "t", set(), SINCE) == ["backlog#7 changed"]
    assert read == ["repos/music-assistant/backlog/issues/5", "repos/music-assistant/backlog/issues/7"]


@pytest.mark.parametrize("triage", [None, "shadow", "claude"])
def test_shadow_and_unset_payload_is_todays_plus_who_acts(monkeypatch, triage):
    gate = Gate()
    gate.nodes = [pr(number=2, comments=said(gate.gh.now - timedelta(minutes=10)))]  # the routine's head, never judged on Actions
    gate.state["prs"] = {"server#2": {"reviewed_head_sha": "h2"}}
    gate.run(monkeypatch, triage=triage)
    assert gate.gh.fired == [{"since": gate.state["last_run_at"], "daily": False, "prs": [{"key": "server#2", "reasons": ["new comment"]}],
                              "actions": "routine"}]
    assert "handled" not in gate.gh.gate and "since" not in gate.gh.gate
    assert gate.gh.gate["pushes"] == {}  # no adoption, though no push is pending


def test_a_pr_handed_to_the_routine_counts_its_news_from_the_wake_up(monkeypatch):
    gate = Gate()
    gate.nodes = [pr(number=2)]
    gate.state["prs"] = {"server#2": {"reviewed_head_sha": "h2"}}
    gate.gh.state["approve_requests"] = {"server#2": {"head_sha": "h2", "time": (gate.gh.now - timedelta(minutes=5)).isoformat()}}
    gate.run(monkeypatch, event="workflow_dispatch", triage="github")
    assert gate.gh.fired[-1]["prs"] == [{"key": "server#2", "reasons": ["approve requested"]}]
    assert gate.gh.gate["handled"] == {"server#2": gate.gh.now.isoformat()}
    gate.gh.later(90)
    gate.run(monkeypatch, event="workflow_dispatch", triage="github")
    assert len(gate.gh.fired) == 1


def test_no_adoption_while_a_push_is_pending(monkeypatch):
    gate = Gate()  # server#1 has a new head
    gate.nodes += [pr(number=n, headRefOid=f"h{n}") for n in (2, 3)]
    gate.state["prs"].update({f"server#{n}": {"reviewed_head_sha": f"h{n}"} for n in (2, 3)})
    gate.gh.refused["POST " + DISPATCHES] = 422
    gate.run(monkeypatch, triage="github")
    assert [(r["pr"], r["status"]) for r in gate.gh.gate["pushes"].values()] == [(1, "pending")]
    del gate.gh.refused["POST " + DISPATCHES]
    gate.gh.later(61)
    gate.run(monkeypatch, triage="github")  # the new head starts; it was still pending when adoption was asked
    assert [(r["pr"], r["status"]) for r in gate.gh.gate["pushes"].values()] == [(1, "started")]
    gate.gh.later(61)
    gate.run(monkeypatch, triage="github")
    assert sorted(r["pr"] for r in gate.gh.gate["pushes"].values()) == [1, 2, 3]
    assert [d["pr"] for d in gate.gh.review_dispatched] == ["1", "2", "3"]


@pytest.mark.parametrize("kind", ["merge", "approve"])
def test_routine_only_news_survives_a_push_start(monkeypatch, kind):
    gate = Gate()
    gate.gh.state[f"{kind}_requests"] = {KEY: {"head_sha": HEAD, "time": (gate.gh.now - timedelta(minutes=5)).isoformat()}}
    gate.run(monkeypatch, event="repository_dispatch", triage="github")  # the push starts after the request
    gate.end_push("done")
    gate.gh.later(60)
    gate.run(monkeypatch, triage="github")
    assert gate.gh.fired[-1]["prs"] == [{"key": KEY, "reasons": [f"{kind} requested", "reviewed on Actions"]}]
    assert gate.gh.gate["handled"][KEY] == gate.gh.now.isoformat()  # handed to the routine now


def test_routine_only_news_survives_a_refresh_start(monkeypatch):
    gate = talk_gate()
    gate.gh.state["approve_requests"] = {"server#2": {"head_sha": "h2", "time": (gate.gh.now - timedelta(minutes=5)).isoformat()}}
    gate.run(monkeypatch, event="repository_dispatch", triage="github")
    [sent] = gate.gh.review_dispatched
    gate.gh.end_run(sent["request_id"], "done")
    gate.gh.later(60)
    gate.run(monkeypatch, triage="github")
    assert gate.gh.fired[-1]["prs"] == [{"key": "server#2", "reasons": ["approve requested"]}]  # the refresh answered the comment
    assert len(gate.gh.review_dispatched) == 1


def test_talk_after_a_refresh_starts_gets_a_refresh_while_routine_news_waits_for_the_routine(monkeypatch):
    gate = talk_gate()
    gate.gh.state["approve_requests"] = {"server#2": {"head_sha": "h2", "time": (gate.gh.now - timedelta(minutes=5)).isoformat()}}
    gate.run(monkeypatch, event="repository_dispatch", triage="github")
    [first] = gate.gh.review_dispatched
    gate.nodes[0]["comments"]["nodes"].append({"createdAt": (gate.gh.now + timedelta(minutes=5)).isoformat(), "author": PERSON})
    gate.gh.later(10)
    gate.gh.end_run(first["request_id"], "done")
    gate.run(monkeypatch, event="repository_dispatch", triage="github")
    gate.gh.later(60)
    gate.run(monkeypatch, triage="github")
    gate.gh.later(10)
    gate.run(monkeypatch, event="repository_dispatch", triage="github")
    assert [d["action"] for d in gate.gh.review_dispatched] == ["refresh", "refresh"]
    assert [f["prs"] for f in gate.gh.fired] == [[{"key": "server#2", "reasons": ["approve requested"]}]]
    assert "server#2" not in gate.gh.gate["held"]


def test_talk_a_refresh_judged_nothing_again_on_gets_another_until_three_did(monkeypatch):
    gate = talk_gate()
    for n in range(1, 4):
        gate.run(monkeypatch, event="repository_dispatch", triage="github")
        assert [d["action"] for d in gate.gh.review_dispatched] == ["refresh"] * n
        gate.gh.end_run(gate.gh.review_dispatched[-1]["request_id"])  # lost: no entry
        gate.gh.later(10)
        gate.run(monkeypatch, event="repository_dispatch", triage="github")  # ends it, and gives its news back
        assert gate.gh.gate["refreshes"] == {}
        gate.gh.later(10)
    assert gate.gh.gate["handled"]["server#2"] == gate.gh.gate["refreshes_ended"][gate.gh.review_dispatched[-1]["request_id"]]["started_at"]
    gate.run(monkeypatch, event="repository_dispatch", triage="github")
    assert len(gate.gh.review_dispatched) == 3


def test_talk_while_a_refresh_runs_is_refreshed_after_it_although_the_routine_was_woken(monkeypatch):
    gate = talk_gate()
    gate.run(monkeypatch, event="repository_dispatch", triage="github")
    [first] = gate.gh.review_dispatched
    gate.nodes[0]["comments"]["nodes"].append({"createdAt": (gate.gh.now + timedelta(minutes=5)).isoformat(), "author": PERSON})
    gate.gh.later(10)
    gate.run(monkeypatch, triage="github")  # the refresh is still running
    assert gate.gh.fired[-1]["prs"] == [{"key": "server#2", "reasons": ["new comment"]}] and len(gate.gh.review_dispatched) == 1
    gate.gh.end_run(first["request_id"], "done")
    gate.gh.later(10)
    gate.run(monkeypatch, event="repository_dispatch", triage="github")
    assert [d["action"] for d in gate.gh.review_dispatched] == ["refresh", "refresh"]


def test_in_github_mode_a_push_waiting_for_an_hourly_retry_after_posting_stays_with_actions_until_the_retry(monkeypatch):
    gate = waiting_for_an_hourly_retry(monkeypatch, "ok")
    gate.nodes[0]["comments"] = said(gate.gh.now - timedelta(minutes=5))
    gate.run(monkeypatch, triage="github")  # neither handed back nor ended
    assert gate.gh.fired == [] and gate.gh.gate["pushes"][RID]["status"] == "pending" and gate.gh.gate["ended"] == []
    gate.gh.later(60)  # past its retry_at
    gate.run(monkeypatch, triage="github")
    assert [d["action"] for d in gate.gh.review_dispatched] == ["push"] * 3 and gate.gh.gate["pushes"][RID]["status"] == "started"
    gate.end_push("done")
    gate.gh.later(10)
    gate.run(monkeypatch, triage="github")  # the retry saw the talk that came before it
    assert gate.gh.fired == [{"since": gate.state["last_run_at"], "daily": False, "prs": [{"key": KEY, "reasons": ["reviewed on Actions"]}],
                              "actions": "github"}]
    assert gate.gh.gate["pushes"] == {} and [(e["outcome"], e["judge"]) for e in gate.gh.gate["ended"]] == [("done", "ok")]
    gate.gh.later(10)
    gate.nodes[0]["comments"]["nodes"].append({"createdAt": (gate.gh.now - timedelta(minutes=5)).isoformat(), "author": PERSON})
    gate.run(monkeypatch, event="repository_dispatch", triage="github")  # talk after it gets a refresh
    assert [d["action"] for d in gate.gh.review_dispatched][-1] == "refresh"


@pytest.mark.parametrize("event", ["schedule", "workflow_dispatch"])
def test_owning_main_never_fires(monkeypatch, capsys, event):
    gate = talk_gate()
    gate.state["last_run_at"] = (gate.gh.now - timedelta(hours=2, minutes=30)).isoformat()
    gate.run(monkeypatch, event=event, triage="github", dashboard="github")
    assert gate.gh.fire_tries == 0 and "fired_at" not in gate.gh.gate
    assert [d["action"] for d in gate.gh.review_dispatched] == ["refresh"]  # the rest of the gate goes on
    assert "not waking the triage run" in capsys.readouterr().out
    gate.gh.later(60)
    gate.run(monkeypatch, event=event, triage="shadow", dashboard="github")  # DASHBOARD_BY counts only with TRIAGE_BY github
    assert gate.gh.fired[-1]["actions"] == "routine"


def test_stale_dashboard_alarm_once_and_cleared(monkeypatch):
    gate = talk_gate()
    gh, opened = gate.gh, []
    real = gh.api

    def api(method, path, token, body=None, *args, **kwargs):
        if method == "POST" and path == f"repos/{gh.triage_repo}/issues":
            opened.append(body)
            return {"number": 41}
        if "/issues/41" in path:
            gh.calls.append(f"{method} {path}")
            return {}
        return real(method, path, token, body, *args, **kwargs)
    gh.api = api
    saved = gh.now - timedelta(hours=2, minutes=30)
    gate.state["last_run_at"] = saved.isoformat()
    gate.run(monkeypatch, triage="github", dashboard="github")
    assert nt.stale_dashboard(gh.gate, saved) is None and "alarm_at" not in gh.gate and gh.discord == []
    gh.later(40)  # main's state.json is now more than 3 hours old
    gate.run(monkeypatch, triage="github", dashboard="github")
    text = nt.DASHBOARD_STOPPED.format(time=saved.isoformat())
    assert opened == [{"title": "Bot-MArley's dashboard has stopped", "body": text}]
    assert gh.discord == [f"{text}\nhttps://github.com/{gh.triage_repo}/issues/41"]
    assert gh.gate["alarm_issue"] == 41 and gh.gate["alarm_last_run"] == saved.isoformat()
    gh.later(60)
    gate.run(monkeypatch, triage="github", dashboard="github")
    assert len(opened) == 1 and len(gh.discord) == 1  # raised once
    gate.state["last_run_at"] = (gh.now - timedelta(minutes=5)).isoformat()  # a dashboard run saved again
    gh.later(60)
    gate.run(monkeypatch, triage="github", dashboard="github")
    assert "alarm_at" not in gh.gate and len(gh.discord) == 2 and gh.discord[1] == nt.DASHBOARD_BACK.format(time=gate.state["last_run_at"])
    assert f"PATCH repos/{gh.triage_repo}/issues/41" in gh.calls and len(opened) == 1


class MainWrites:
    """The API calls write_main makes, answered as GitHub would; fail names a call ("METHOD path-prefix") that raises."""

    def __init__(self, fail=None):
        self.calls, self.fail, self.commits = [], fail, 0

    def __call__(self, method, path, token, body=None, *args, **kwargs):
        self.calls.append((method, path, body))
        if self.fail and f"{method} {path}".startswith(self.fail):
            raise RuntimeError("refused in the test")
        if path.endswith("git/ref/heads/main"):
            return {"object": {"sha": "m" * 40}}
        if method == "PUT" and "/contents/" in path:
            self.commits += 1
            return {"content": {"sha": f"f{self.commits}"}, "commit": {"sha": f"c{self.commits}"}}
        if method == "POST" and path.endswith("/pulls"):
            return {"number": 77}
        return {}


def test_write_main_goes_through_a_pull_request_it_merges(monkeypatch):
    # main's ruleset refuses a direct push: "Changes must be made through a pull request"
    fake = MainWrites()
    monkeypatch.setattr(nt, "api", fake)
    nt.write_main("o/r", "tok", {"DASHBOARD.md": ("# D\n", "s1"), "state.json": ("{}", None)}, "Dashboard run")
    (_, _, ref), = [c for c in fake.calls if c[0] == "POST" and c[1].endswith("git/refs")]
    branch = ref["ref"].removeprefix("refs/heads/")
    assert ref["sha"] == "m" * 40 and branch.startswith(nt.WRITE_PREFIX)
    puts = [(p, b) for m, p, b in fake.calls if m == "PUT" and "/contents/" in p]
    assert [p for p, _ in puts] == ["repos/o/r/contents/DASHBOARD.md", "repos/o/r/contents/state.json"]
    assert all(b["branch"] == branch for _, b in puts) and puts[0][1]["sha"] == "s1" and "sha" not in puts[1][1]
    (_, _, pull), = [c for c in fake.calls if c[0] == "POST" and c[1] == "repos/o/r/pulls"]
    assert pull["head"] == branch and pull["base"] == "main" and pull["title"] == "Dashboard run"
    merge, = [b for m, p, b in fake.calls if p == "repos/o/r/pulls/77/merge"]
    assert merge == {"merge_method": "squash", "sha": "c2"}  # only what it wrote
    assert fake.calls[-1][:2] == ("DELETE", f"repos/o/r/git/refs/heads/{branch}")


def test_write_main_drops_its_branch_when_a_write_fails(monkeypatch):
    fake = MainWrites(fail="PUT repos/o/r/contents/state.json")
    monkeypatch.setattr(nt, "api", fake)
    with pytest.raises(RuntimeError):
        nt.write_main("o/r", "tok", {"DASHBOARD.md": ("# D\n", "s1"), "state.json": ("{}", "s2")}, "Dashboard run")
    assert not [c for c in fake.calls if c[1].endswith("/pulls") or c[1].endswith("/merge")]
    assert fake.calls[-1][0] == "DELETE"


def test_write_main_keeps_a_merged_write_when_its_branch_stays(monkeypatch, capsys):
    fake = MainWrites(fail="DELETE")
    monkeypatch.setattr(nt, "api", fake)
    nt.write_main("o/r", "tok", {"SUPPORT.md": ("# S\n", "s1")}, "Support dashboard")
    assert any(p.endswith("/merge") for _, p, _ in fake.calls)
    assert "warning: couldn't delete the branch" in capsys.readouterr().out


# --- the contribution check -----------------------------------------------------------------------

import contribution  # noqa: E402


def newcomer(number=1, **kw):
    made = dict(author={"__typename": "User", "login": "newbie"}, body="", labels={"nodes": [{"name": "new-feature"}]},
                createdAt="2999-01-01T00:00:00Z")
    return new_commit(number, **{**made, **kw})


@pytest.fixture
def first_pr(monkeypatch):
    gate = Gate()
    gate.nodes, gate.state["prs"] = [newcomer()], {}
    gate.facts = {"merged": 0, "reviews": 0, "issues": 0, "board": 0, "votes": []}
    monkeypatch.setattr(contribution, "look_up", lambda *_: gate.facts)
    monkeypatch.setenv("CONTRIBUTION_CHECKS", "live")
    monkeypatch.setenv("CONTRIBUTION_CHECK_REPOS", "server")
    return gate


def pushes_of(gate):
    return gate.gh.gate.get("pushes", {})


def test_a_newcomers_pr_waits_until_it_links_what_its_for(first_pr, monkeypatch):
    first_pr.run(monkeypatch, triage="github", dashboard="github")
    assert not pushes_of(first_pr) and first_pr.gh.gate["contribution"]["prs"][KEY]["status"] == "missing"
    first_pr.facts = {**first_pr.facts, "board": 1}
    first_pr.nodes = [newcomer(body="music-assistant/backlog#3")]
    first_pr.run(monkeypatch, "repository_dispatch", triage="github", dashboard="github")
    assert list(pushes_of(first_pr)) == [RID]


def test_a_repository_added_later_counts_from_then(first_pr, monkeypatch):
    first_pr.run(monkeypatch, triage="github", dashboard="github")
    start = first_pr.gh.gate["contribution"]["since"]["server"]
    monkeypatch.setenv("CONTRIBUTION_CHECK_REPOS", "server,frontend")
    first_pr.gh.now += timedelta(minutes=9)
    first_pr.run(monkeypatch, triage="github", dashboard="github")
    since = first_pr.gh.gate["contribution"]["since"]
    assert since["server"] == start and since["frontend"] == first_pr.gh.now.isoformat()


def test_a_maintainers_review_request_ends_the_wait(first_pr, monkeypatch):
    first_pr.run(monkeypatch, triage="github", dashboard="github")
    first_pr.gh.responses["server-1"] = [{"action": "review", "outcome": "done", "head_sha": OLD}]
    first_pr.run(monkeypatch, triage="github", dashboard="github")
    assert first_pr.gh.gate["contribution"]["prs"][KEY]["status"] == "accepted" and list(pushes_of(first_pr)) == [RID]


@pytest.mark.parametrize("mode", [None, "dry-run"])
def test_nothing_waits_unless_the_check_is_live(first_pr, monkeypatch, capsys, mode):
    monkeypatch.setenv("CONTRIBUTION_CHECKS", mode or "")
    first_pr.run(monkeypatch, triage="github", dashboard="github")
    assert list(pushes_of(first_pr)) == [RID] and "contribution" not in first_pr.gh.gate
    assert ("[contribution dry run] server#1: missing" in capsys.readouterr().out) == (mode == "dry-run")


def test_a_check_that_breaks_holds_no_review(first_pr, monkeypatch, capsys):
    monkeypatch.setattr(contribution, "update", lambda *_: 1 / 0)
    first_pr.run(monkeypatch, triage="github", dashboard="github")
    assert list(pushes_of(first_pr)) == [RID] and "contribution check failed" in capsys.readouterr().out
