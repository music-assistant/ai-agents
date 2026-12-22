"""End-to-end tests of replies and rechecks as requests. Run: python -m pytest scripts/test_poll_replies_requests.py"""

import base64
import io
import json
import os
import random
import re
import sys
from collections import Counter
from datetime import timedelta
from pathlib import Path

import pytest
import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import poll_replies as pr  # noqa: E402
import requests_state as rules  # noqa: E402
from fake_github import FakeGitHub, comment  # noqa: E402

DISPATCH = "POST repos/music-assistant/pr-triage/actions/workflows/respond.yml/dispatches"
RUNS = "GET repos/music-assistant/pr-triage/actions/workflows/respond.yml/runs"
ENTRIES = "GET repos/music-assistant/pr-triage/contents/responses/"
LOST = "I couldn't finish answering this. A maintainer has been told."
MOVED = "The PR kept changing while I was checking it. Please ask again when it has settled."
OUT = "Bot-MArley's answers are failing: the last two requests on different PRs got no usable answer. I keep trying."
UNFINISHED = "Bot-MArley couldn't finish answering these comments:"
HEADS = {n: str(n) * 40 for n in range(1, 8)}


@pytest.fixture
def gh(monkeypatch):
    monkeypatch.setenv("GITHUB_REPOSITORY", "music-assistant/pr-triage")
    monkeypatch.setenv("BOT_TOKEN", "bot")
    monkeypatch.setenv("STATE_TOKEN", "state")
    monkeypatch.delenv("POLL_SINCE", raising=False)
    monkeypatch.delenv("COMMANDS_BY", raising=False)
    monkeypatch.delenv("REVIEWS_BY", raising=False)
    # carol, the author, asks most of the time here; her own limit has a test of its own
    monkeypatch.setattr(rules, "MAX_STARTS_PER_REQUESTER_PER_HOUR", 100)
    gh = FakeGitHub()
    for number in range(2, 8):
        gh.prs[f"server#{number}"] = dict(gh.prs["server#1"], number=number, head={"sha": HEADS[number]})
    return gh


def poll(gh, monkeypatch, mode="github", minutes=0):
    """One poll in a mode, some minutes after the one before."""
    monkeypatch.setenv("COMMANDS_BY", mode)
    gh.later(minutes)
    gh.run(monkeypatch)


def poll_dies(gh, monkeypatch, mode="github", minutes=0):
    with pytest.raises(RuntimeError):
        poll(gh, monkeypatch, mode, minutes)


def ask(gh, id, number=1, body="@Bot-MArley why?", login="carol", **more):
    """A comment written a minute ago, by the fake's clock."""
    item = comment(id, "server", number, body, login=login, **more)
    item["created_at"] = item["updated_at"] = (gh.now - timedelta(minutes=1)).isoformat()
    gh.add(item)


def started(gh, monkeypatch, id=5, number=1, body="@Bot-MArley why?"):
    """The ID of a request, after the poll that takes it up."""
    ask(gh, id, number, body)
    poll(gh, monkeypatch)
    return f"server-{number}-issue-{id}"


def sent(gh):
    return [(d["request_id"], d["attempt"]) for d in gh.dispatched]


def lines(gh):
    """What was posted, without the note, the mention and the marker."""
    return [body["body"].removeprefix(f"{pr.NOTE}\n\n").split("\n\n<!--")[0].split(" ", 1)[1] for _, body in gh.posted]


def hold_back(gh, number=1, starts=10):
    """Use up a PR's starts for an hour."""
    gh.state["starts"] = [{"key": f"server#{number}", "time": gh.now.isoformat(), "retry": False}] * starts


# --- the rules -------------------------------------------------------------------------------------

@pytest.mark.parametrize("outcome, run, tries, moved, age, step", [
    ("done", None, 0, 0, 0, "end"), ("done", "in_progress", 1, 2, 999, "end"), ("failed", "completed", 0, 0, 9, "end"),
    ("failed", None, 1, 0, 9, "end"),
    ("incomplete", "in_progress", 0, 0, 0, "again"), ("incomplete", "completed", 0, 2, 9, "again"), ("incomplete", None, 1, 0, 0, "give-up"),
    ("moved", "in_progress", 0, 0, 0, "again"), ("moved", "completed", 1, 1, 9, "again"), ("moved", "completed", 0, 2, 9, "give-up"),
    ("posting", "queued", 0, 0, 999, "wait"), ("posting", "in_progress", 1, 0, 999, "wait"), (None, "queued", 1, 0, 999, "wait"),
    (None, "in_progress", 0, 0, 999, "wait"), (None, None, 0, 0, 1.99, "wait"), (None, None, 1, 0, 0, "wait"),
    ("posting", None, 0, 0, 1, "wait"),
    (None, None, 0, 0, 2, "again"), (None, None, 0, 2, 2, "again"), ("posting", None, 0, 0, 9, "again"), (None, "completed", 0, 0, 0, "again"),
    ("posting", "completed", 0, 0, 0, "again"),
    (None, None, 1, 0, 2, "give-up"), (None, "completed", 1, 0, 0, "give-up"), ("posting", "completed", 1, 0, 0, "give-up"),
    ("posting", None, 1, 0, 9, "give-up"), ("something", "completed", 0, 0, 0, "again"),
])
def test_next_step_follows_the_table(outcome, run, tries, moved, age, step):
    request = {"attempt": 3, "tries": tries, "moved": moved, "started_at": (pr.NOW - timedelta(minutes=age)).isoformat()}
    entry = outcome and {"attempt": 3, "outcome": outcome}
    assert pr.next_step(request, entry, run, pr.NOW) == step


def test_a_request_answers_at_most_ten_threads_and_the_conversation():
    requests = {}

    def add(kind, id, thread=None):
        rules.add_comment(requests, "server", 1, "reply", {"kind": kind, "id": id, "thread": thread, "by": "carol", "role": "author"}, "carol", HEADS[1], pr.NOW)

    for id in range(1, 10):
        add("review", id)
    add("issue", 10)
    add("review", 11, thread=3)
    add("review", 12)
    add("issue", 13)
    add("review", 14, thread=12)
    assert {rid: [c["id"] for c in r["comments"]] for rid, r in requests.items()} == {
        "server-1-review-1": [*range(1, 12), 13], "server-1-review-12": [12, 14]}


@pytest.mark.parametrize("outcome", ["done", "failed", "incomplete", "moved"])
@pytest.mark.parametrize("attempt", [1, 3, None])
def test_the_entry_of_another_attempt_is_ignored(outcome, attempt):
    request = {"attempt": 2, "tries": 0, "moved": 0, "started_at": pr.NOW.isoformat()}
    assert pr.next_step(request, {"attempt": attempt, "outcome": outcome}, "queued", pr.NOW) == "wait"


@pytest.mark.parametrize("value, mode", [
    (None, "claude"), ("", "claude"), ("claude", "claude"), ("shadow", "shadow"), ("github", "github"), ("GitHub", "claude"),
    ("github ", "claude"), ("on", "claude"), ("shadow,github", "claude")])
def test_commands_by(monkeypatch, value, mode):
    if value is None:
        monkeypatch.delenv("COMMANDS_BY", raising=False)
    else:
        monkeypatch.setenv("COMMANDS_BY", value)
    assert pr.commands_by() == mode


@pytest.mark.parametrize("status, run", [
    ("completed", "completed"), ("in_progress", "in_progress"), ("queued", "queued"), ("pending", "queued"), ("waiting", "queued"),
    ("requested", "queued")])
def test_run_of_reads_githubs_states(status, run):
    assert pr.run_of("server-1-issue-5", 2, [{"display_title": "Respond server-1-issue-5 attempt 2", "status": status}]) == run


@pytest.mark.parametrize("title", ["Respond server-1-issue-5 attempt 1", "Respond server-1-issue-5 attempt 22",
                                   "Respond server-1-issue-55 attempt 2", "respond server-1-issue-5 attempt 2", None])
def test_run_of_takes_only_the_attempts_own_title(title):
    assert pr.run_of("server-1-issue-5", 2, [{"display_title": title, "status": "completed"}]) is None


def test_run_of_takes_the_newest_run():
    title = "Respond server-1-issue-5 attempt 2"
    runs = [{"display_title": title, "status": "in_progress"}, {"display_title": title, "status": "completed"}]
    assert pr.run_of("server-1-issue-5", 2, runs) == "in_progress"


@pytest.mark.parametrize("count, pages", [(0, 1), (99, 1), (100, 2), (150, 2), (250, 2)])
def test_a_second_page_of_runs_is_listed_only_when_the_first_is_full(gh, monkeypatch, count, pages):
    gh.runs = [{"display_title": str(n), "status": "completed"} for n in range(count)]
    monkeypatch.setattr(pr, "api", gh.api)
    assert [r["display_title"] for r in pr.list_runs("state")] == [str(n) for n in range(min(count, 200))]
    assert gh.calls == [f"{RUNS}?event=workflow_dispatch&per_page=100&page={n + 1}" for n in range(pages)]


# --- making and starting requests ------------------------------------------------------------------

def test_a_reply_becomes_a_request_and_starts_respond(gh, monkeypatch):
    ask(gh, 5)
    poll(gh, monkeypatch)
    assert [d["request_id"] for d in gh.dispatched] == ["server-1-issue-5"] and gh.fired == []
    assert gh.reactions == ["issue:5"]
    assert gh.state["requests"] == {"server-1-issue-5": {
        "repo": "server", "pr": 1, "action": "reply", "head_sha": "a" * 40, "requested_by": "carol",
        "comments": [{"kind": "issue", "id": 5, "thread": None, "by": "carol", "role": "author"}],
        "status": "started", "attempt": 1, "queued_at": gh.now.isoformat(), "started_at": gh.now.isoformat(), "moved": 0, "tries": 0}}
    assert gh.state["starts"] == [{"key": "server#1", "time": gh.now.isoformat(), "retry": False, "by": "carol"}]
    assert gh.state["pending"] == {} and gh.state["fires"] == []


@pytest.mark.parametrize("dry_run, tries, inputs", [(False, 0, ("false", "false")), (True, 0, ("true", "false")), (False, 1, ("false", "true"))])
def test_start_dispatches_from_main_with_the_workflows_own_token(monkeypatch, dry_run, tries, inputs):
    calls = []
    monkeypatch.setenv("GITHUB_REPOSITORY", "music-assistant/pr-triage")
    monkeypatch.setattr(pr, "api", lambda method, path, token, body: calls.append((method, path, token, body)) or {})
    request = {"repo": "server", "pr": 1, "action": "recheck", "head_sha": "a" * 40, "requested_by": "carol", "attempt": 2, "tries": tries,
               "comments": [{"kind": "review", "id": 5, "thread": 4, "by": "carol", "role": "author"}], "queued_at": "not sent"}
    assert pr.start(request, dry_run, "state") is True
    (method, path, token, body), = calls
    assert (f"{method} {path}", token) == (DISPATCH, "state") and body["ref"] == "main"
    told = json.loads(base64.b64decode(body["inputs"].pop("request")))
    assert told == {k: request[k] for k in ("repo", "pr", "action", "head_sha", "requested_by", "comments")}
    assert body["inputs"] == {"repo": "server", "pr": "1", "request_id": "server-1-review-5", "attempt": "2",
                              "dry_run": inputs[0], "last": inputs[1]}


def test_the_dispatch_holds_no_text(gh, monkeypatch):
    ask(gh, 5, body="@Bot-MArley is this `secret` text?")
    poll(gh, monkeypatch)
    assert gh.dispatched[0]["request"] == {
        "repo": "server", "pr": 1, "action": "reply", "head_sha": "a" * 40, "requested_by": "carol",
        "comments": [{"kind": "issue", "id": 5, "thread": None, "by": "carol", "role": "author"}]}


def test_an_inline_reply_is_a_request_of_its_thread(gh, monkeypatch):
    item = comment(4, "server", 1, "finding", kind="review")
    item["user"] = {"login": "Bot-MArley", "id": pr.BOT_ID, "type": "User"}
    gh.add(item)
    ask(gh, 5, body="but why?", kind="review", reply_to=4)
    poll(gh, monkeypatch)
    assert sent(gh) == [("server-1-review-5", 1)] and gh.dispatched[0]["request"]["comments"][0]["thread"] == 4


def test_a_reply_and_a_review_both_start(gh, monkeypatch):
    gh.add(comment(5, "server", 1, "@Bot-MArley why?", login="carol", minutes_ago=2))
    gh.add(comment(6, "server", 1, "@Bot-MArley review", minutes_ago=1))
    poll(gh, monkeypatch)
    assert [f["action"] for f in gh.fired] == ["review"] and gh.dispatched[0]["comments"] == ["issue-5"]
    assert [c["id"] for c in gh.fired[0]["comments"]] == [6]


@pytest.mark.parametrize("command", ["review", "review again", "approve"])
def test_what_needs_a_review_still_wakes_the_routine(gh, monkeypatch, command):
    gh.prs["server#1"]["user"] = {"login": "alice"}
    gh.admin("alice")
    ask(gh, 5, body=f"@Bot-MArley {command}", login="alice")
    poll(gh, monkeypatch)
    assert [f["action"] for f in gh.fired] == [command.replace(" ", "_")] and gh.dispatched == [] and gh.state["requests"] == {}


@pytest.mark.parametrize("first, second, action, by", [
    ("why?", "recheck", "recheck", "alice"), ("recheck", "why?", "recheck", "carol"), ("why?", "how?", "reply", "carol")])
def test_two_comments_in_one_poll_are_one_request(gh, monkeypatch, first, second, action, by):
    gh.add(comment(5, "server", 1, f"@Bot-MArley {first}", login="carol", minutes_ago=2))
    gh.add(comment(6, "server", 1, f"@Bot-MArley {second}", login="alice", minutes_ago=1))
    poll(gh, monkeypatch)
    assert sent(gh) == [("server-1-issue-5", 1)] and gh.dispatched[0]["comments"] == ["issue-5", "issue-6"]
    assert gh.dispatched[0]["action"] == action and gh.dispatched[0]["request"]["requested_by"] == by


def test_a_comment_joins_a_request_that_waits(gh, monkeypatch):
    hold_back(gh)
    ask(gh, 5)
    poll(gh, monkeypatch)
    gh.prs["server#1"]["head"] = {"sha": "b" * 40}
    ask(gh, 6, body="@Bot-MArley recheck")
    poll(gh, monkeypatch, minutes=5)
    assert gh.dispatched == [] and list(gh.state["requests"]) == ["server-1-issue-5"]
    assert gh.state["requests"]["server-1-issue-5"]["head_sha"] == "b" * 40
    poll(gh, monkeypatch, minutes=60)
    assert gh.dispatched[0]["comments"] == ["issue-5", "issue-6"] and gh.dispatched[0]["action"] == "recheck"


def test_a_comment_during_a_run_is_a_new_request(gh, monkeypatch):
    started(gh, monkeypatch)
    ask(gh, 6)
    poll(gh, monkeypatch, minutes=5)
    assert sent(gh) == [("server-1-issue-5", 1), ("server-1-issue-6", 1)]
    assert [d["comments"] for d in gh.dispatched] == [["issue-5"], ["issue-6"]]


def test_a_comment_doesnt_join_another_prs_request(gh, monkeypatch):
    hold_back(gh)
    ask(gh, 5, 1)
    ask(gh, 6, 2)
    poll(gh, monkeypatch)
    assert sent(gh) == [("server-2-issue-6", 1)] and gh.state["requests"]["server-1-issue-5"]["status"] == "pending"


@pytest.mark.parametrize("how", ["lost", "refused_late"])
def test_a_comment_doesnt_join_a_request_whose_earlier_run_may_have_posted(gh, monkeypatch, how):
    # Act skips what it finds posted for this request, so an answer to the new comment would never be posted
    if how == "refused_late":
        gh.refused_late[DISPATCH] = 502
    rid = started(gh, monkeypatch)
    gh.end_run(rid)
    hold_back(gh)
    poll(gh, monkeypatch, minutes=1)
    assert gh.state["requests"][rid]["status"] == "pending"
    ask(gh, 6)
    poll(gh, monkeypatch, minutes=1)
    assert [c["id"] for c in gh.state["requests"][rid]["comments"]] == [5] and "server-1-issue-6" in gh.state["requests"]


def test_the_head_is_read_fresh_for_each_attempt(gh, monkeypatch):
    rid = started(gh, monkeypatch)
    gh.end_run(rid, "incomplete", "timeout")
    gh.prs["server#1"]["head"] = {"sha": "b" * 40}
    poll(gh, monkeypatch, minutes=5)
    assert [d["request"]["head_sha"] for d in gh.dispatched] == ["a" * 40, "b" * 40]


def test_the_head_is_read_again_after_the_comment_was_read(gh, monkeypatch):
    ask(gh, 5)
    gh.when("repos/music-assistant/server/issues/comments/5/reactions", lambda: gh.prs["server#1"].update(head={"sha": "b" * 40}))
    poll(gh, monkeypatch)
    assert gh.dispatched[0]["request"]["head_sha"] == "b" * 40


def test_pending_requests_start_oldest_first(gh, monkeypatch):
    gh.state["starts"] = [{"key": "x#1", "time": gh.now.isoformat(), "retry": False}] * 60
    for number in (3, 1, 2):
        ask(gh, 10 + number, number)
        poll(gh, monkeypatch, minutes=1)
    assert gh.dispatched == []
    gh.state["requests"] = dict(sorted(gh.state["requests"].items()))
    poll(gh, monkeypatch, minutes=60)
    assert [d["pr"] for d in gh.dispatched] == [3, 1, 2]


# --- where a poll can die --------------------------------------------------------------------------

def settle(gh, monkeypatch, polls=8):
    """Polls until nothing is left, with every run answering; the fake's saves work again."""
    gh.failing_puts, gh.lost_puts = set(), set()
    for _ in range(polls):
        for run in gh.runs:
            if run["status"] != "completed":
                _, rid, _, attempt = run["display_title"].split(" ")
                gh.end_run(rid, "done", attempt=int(attempt))
        poll(gh, monkeypatch, minutes=5)
    assert gh.state["requests"] == {}


def test_the_request_is_saved_as_started_before_the_dispatch(gh, monkeypatch):
    saved = []
    gh.when(DISPATCH.removeprefix("POST "), lambda: saved.append(json.loads(json.dumps(gh.state))))
    rid = started(gh, monkeypatch)
    request = saved[0]["requests"][rid]
    assert (request["status"], request["attempt"], len(saved[0]["starts"])) == ("started", 1, 1)


# The saves of a poll that starts one request: 1 after reading, 2 before the dispatch, 3 before the wake-ups, 4 at the end.
# Each is tried twice.
@pytest.mark.parametrize("puts, landed, dispatched_by_then", [
    ({1, 2}, False, 0), ({1}, True, 0), ({2, 3}, False, 0), ({2}, True, 0), ({3, 4}, False, 1), ({3}, True, 1), ({4, 5}, False, 1),
    ({4}, True, 1)])
def test_a_poll_that_dies_at_any_save_loses_nothing_and_repeats_nothing(gh, monkeypatch, puts, landed, dispatched_by_then):
    ask(gh, 5)
    if landed:
        gh.lost_puts = puts
    else:
        gh.failing_puts = puts
    poll_dies(gh, monkeypatch)
    assert len(gh.dispatched) == dispatched_by_then
    settle(gh, monkeypatch)
    # Only a poll that died between its save and its dispatch costs an attempt
    assert sent(gh) == [("server-1-issue-5", 2 if puts == {2} and landed else 1)] and gh.discord == []


def test_a_poll_that_dies_after_the_dispatch_doesnt_dispatch_again(gh, monkeypatch):
    ask(gh, 5)
    gh.failing_puts = {3, 4}
    poll_dies(gh, monkeypatch)
    poll(gh, monkeypatch, minutes=5)
    assert sent(gh) == [("server-1-issue-5", 1)] and gh.state["requests"]["server-1-issue-5"]["status"] == "started"


# The saves of a poll that retries a request are the same four
@pytest.mark.parametrize("puts, landed, attempts", [
    ({1, 2}, False, [1, 2]), ({1}, True, [1, 2]), ({2, 3}, False, [1, 2]), ({2}, True, [1]), ({3, 4}, False, [1, 2]), ({3}, True, [1, 2]),
    ({4, 5}, False, [1, 2]), ({4}, True, [1, 2])])
def test_a_poll_that_dies_while_retrying_repeats_nothing(gh, monkeypatch, puts, landed, attempts):
    rid = started(gh, monkeypatch)
    gh.end_run(rid, "incomplete", "timeout")
    if landed:
        gh.lost_puts = {gh.puts + n for n in puts}
    else:
        gh.failing_puts = {gh.puts + n for n in puts}
    poll_dies(gh, monkeypatch, minutes=1)
    settle(gh, monkeypatch)
    assert sent(gh) == [(rid, n) for n in attempts]
    # The second try that never left is a lost run, and the second failure
    assert lines(gh) == ([] if len(attempts) == 2 else [LOST]) and len(gh.discord) == (len(attempts) == 1)


def test_one_failed_save_before_the_dispatch_changes_nothing(gh, monkeypatch):
    ask(gh, 5)
    gh.failing_puts = {2}
    poll(gh, monkeypatch)
    assert sent(gh) == [("server-1-issue-5", 1)]


def test_a_dispatch_that_fails_leaves_the_request_to_the_next_poll(gh, monkeypatch):
    gh.refused[DISPATCH] = 500
    rid = started(gh, monkeypatch)
    assert gh.state["requests"][rid]["status"] == "pending" and len(gh.state["starts"]) == 1 and gh.dispatched == []
    assert gh.discord == []
    gh.refused.clear()
    poll(gh, monkeypatch, minutes=1)
    assert [d["request_id"] for d in gh.dispatched] == [rid]
    assert gh.state["requests"][rid]["tries"] == 0 and not gh.dispatched[0]["last"]


def test_a_dispatch_that_gets_a_404_failed(gh, monkeypatch):
    gh.missing.add(DISPATCH)
    rid = started(gh, monkeypatch)
    assert gh.state["requests"][rid]["status"] == "pending"


@pytest.mark.parametrize("how", ["broken", "lost_reply", "garbled"])
def test_a_dispatch_that_was_cut_off_stays_started(gh, monkeypatch, how):
    getattr(gh, how).add(DISPATCH if how != "garbled" else DISPATCH.removeprefix("POST "))
    rid = started(gh, monkeypatch)
    assert gh.state["requests"][rid]["status"] == "started" and len(gh.state["starts"]) == 1
    getattr(gh, how).clear()
    settle(gh, monkeypatch)
    assert sent(gh) == ([(rid, 1)] if how == "lost_reply" else [(rid, 2)])


def test_a_dispatch_that_landed_and_was_refused_is_never_sent_twice_with_one_attempt(gh, monkeypatch):
    gh.refused_late[DISPATCH] = 502
    rid = started(gh, monkeypatch)
    gh.refused_late.clear()
    settle(gh, monkeypatch)
    assert sent(gh) == [(rid, 1), (rid, 2)]


# Saves 1 and 2 as above, then 3 puts the request back
@pytest.mark.parametrize("failing, lost", [({3, 4}, set()), (set(), {3})])
def test_a_poll_that_dies_putting_a_request_back_loses_nothing(gh, monkeypatch, failing, lost):
    ask(gh, 5)
    gh.refused[DISPATCH] = 500
    gh.failing_puts, gh.lost_puts = failing, lost
    poll_dies(gh, monkeypatch)
    gh.refused.clear()
    settle(gh, monkeypatch)
    assert sent(gh) == [("server-1-issue-5", 2)] and gh.discord == []


def test_a_request_put_back_is_saved_at_once(gh, monkeypatch):
    ask(gh, 5, 1)
    ask(gh, 6, 2)
    gh.refused[DISPATCH] = 500
    seen = []
    real = gh.api

    def api(method, path, *rest, **more):
        if path.endswith("pulls/2"):
            seen.append(gh.state.get("requests", {}).get("server-1-issue-5", {}).get("status"))
        return real(method, path, *rest, **more)
    gh.api = api
    poll(gh, monkeypatch)
    assert seen[-1] == "pending" and gh.state["requests"]["server-1-issue-5"]["attempt"] == 1


def test_one_refused_dispatch_doesnt_hold_back_the_next_request(gh, monkeypatch):
    ask(gh, 5, 1)
    ask(gh, 6, 2)
    real = gh.api

    def api(method, path, token, body=None, **more):
        gh.refused = {DISPATCH: 422} if path.endswith("dispatches") and body["inputs"]["pr"] == "1" else {}
        return real(method, path, token, body, **more)
    gh.api = api
    poll(gh, monkeypatch)
    assert sent(gh) == [("server-2-issue-6", 1)]


# The saves of the poll that gives a request up: 1 after reading, 2 before the wake-ups, 3 at the end, 4 after the reports
@pytest.mark.parametrize("puts", [{1, 2}, {2, 3}, {3, 4}, {4, 5}])
@pytest.mark.parametrize("landed", [False, True])
def test_a_poll_that_dies_while_giving_up_posts_and_tells_once(gh, monkeypatch, puts, landed):
    rid = started(gh, monkeypatch)
    gh.end_run(rid)
    poll(gh, monkeypatch, minutes=5)
    gh.end_run(rid)
    if landed:
        gh.lost_puts = {gh.puts + min(puts)}
    else:
        gh.failing_puts = {gh.puts + n for n in puts}
    poll_dies(gh, monkeypatch, minutes=5)
    gh.failing_puts, gh.lost_puts = set(), set()
    poll(gh, monkeypatch, minutes=5)
    poll(gh, monkeypatch, minutes=5)
    assert lines(gh) == [LOST] and gh.state["requests"] == {} and len(gh.dispatched) == 2
    # As today, a message whose sending couldn't be saved is sent again
    assert len(gh.discord) == (2 if puts == {4, 5} and not landed else 1) and len(set(gh.discord)) == 1


def test_a_fixed_line_whose_post_landed_and_raised_is_there_once(gh, monkeypatch):
    rid = started(gh, monkeypatch)
    gh.end_run(rid)
    poll(gh, monkeypatch, minutes=5)
    gh.end_run(rid)
    gh.lost_reply.add("POST repos/music-assistant/server/issues/1/comments")
    poll(gh, monkeypatch, minutes=5)
    poll(gh, monkeypatch, minutes=5)
    assert lines(gh) == [LOST] and gh.state["requests"] == {} and len(gh.discord) == 1


# --- following a run -------------------------------------------------------------------------------

@pytest.mark.parametrize("outcome", ["done", "failed"])
def test_a_finished_entry_ends_the_request(gh, monkeypatch, outcome):
    rid = started(gh, monkeypatch)
    gh.end_run(rid, outcome)
    poll(gh, monkeypatch, minutes=1)
    assert gh.state["requests"] == {} and len(gh.dispatched) == 1 and gh.posted == [] and gh.discord == []


def test_a_request_waits_while_its_run_goes_on(gh, monkeypatch):
    rid = started(gh, monkeypatch)
    for status in ("queued", "pending", "in_progress"):
        gh.runs[0]["status"] = status
        poll(gh, monkeypatch, minutes=30)
    assert gh.state["requests"][rid]["status"] == "started" and len(gh.dispatched) == 1


def test_a_run_not_listed_yet_is_waited_for_and_then_lost(gh, monkeypatch):
    gh.unlisted = True
    rid = started(gh, monkeypatch)
    poll(gh, monkeypatch, minutes=1.9)
    assert len(gh.dispatched) == 1
    poll(gh, monkeypatch, minutes=0.2)
    assert sent(gh) == [(rid, 1), (rid, 2)]


def test_the_two_minutes_count_from_the_dispatch_not_from_the_polls_start(gh, monkeypatch):
    gh.unlisted = True
    ask(gh, 5)
    gh.when("repos/music-assistant/server/pulls/1", lambda: gh.later(3))  # a slow poll
    poll(gh, monkeypatch)
    poll(gh, monkeypatch, minutes=0.5)
    assert len(gh.dispatched) == 1


def test_an_ended_run_of_an_earlier_dispatch_doesnt_count(gh, monkeypatch):
    rid = started(gh, monkeypatch)
    gh.end_run(rid)
    poll(gh, monkeypatch, minutes=5)
    poll(gh, monkeypatch, minutes=30)
    assert sent(gh) == [(rid, 1), (rid, 2)] and gh.state["requests"][rid]["status"] == "started"
    del gh.runs[0]  # the new run isn't listed, the ended one is
    gh.state["requests"][rid]["started_at"] = gh.now.isoformat()
    poll(gh, monkeypatch, minutes=1)
    assert gh.state["requests"][rid]["status"] == "started" and lines(gh) == []


def test_an_entry_of_an_earlier_attempt_doesnt_count(gh, monkeypatch):
    rid = started(gh, monkeypatch)
    gh.end_run(rid)
    poll(gh, monkeypatch, minutes=5)
    gh.end_run(rid, "done", attempt=1)  # the first run was only late
    poll(gh, monkeypatch, minutes=5)
    assert gh.state["requests"][rid]["status"] == "started" and len(gh.dispatched) == 2


def test_an_entry_of_another_request_doesnt_count(gh, monkeypatch):
    rid = started(gh, monkeypatch)
    gh.responses["server-1"] = [{"action": "review"}, {"request_id": "server-1-issue-55", "attempt": 1, "outcome": "done"}]
    poll(gh, monkeypatch, minutes=1)
    assert rid in gh.state["requests"]


def test_an_incomplete_request_is_tried_once_more_and_then_given_up(gh, monkeypatch):
    rid = started(gh, monkeypatch)
    gh.end_run(rid, "incomplete", "timeout")
    poll(gh, monkeypatch, minutes=1)
    assert [(d["attempt"], d["last"]) for d in gh.dispatched] == [(1, False), (2, True)] and gh.discord == []
    gh.end_run(rid, "incomplete", "timeout")
    for _ in range(3):
        poll(gh, monkeypatch, minutes=5)
    assert len(gh.dispatched) == 2 and gh.state["requests"] == {} and gh.posted == []  # act posted the line
    assert gh.discord == [f"{UNFINISHED} https://github.com/music-assistant/server/pull/1#issuecomment-5"]


@pytest.mark.parametrize("posting", [False, True])
def test_a_lost_run_is_started_once_more_and_then_given_up_with_a_line(gh, monkeypatch, posting):
    rid = started(gh, monkeypatch)
    for _ in range(2):
        gh.end_run(rid, "posting" if posting else None)
        poll(gh, monkeypatch, minutes=1)
    poll(gh, monkeypatch, minutes=5)
    assert [(d["attempt"], d["last"]) for d in gh.dispatched] == [(1, False), (2, True)]
    assert lines(gh) == [LOST] and gh.posted[0][1]["body"].endswith("<!-- marley issue-5 - failed -->")
    assert gh.discord == [f"{UNFINISHED} https://github.com/music-assistant/server/pull/1#issuecomment-5"]
    assert gh.state["requests"] == {}


def test_a_pr_that_keeps_moving_gets_three_runs_and_a_line(gh, monkeypatch):
    rid = started(gh, monkeypatch, body="@Bot-MArley recheck")
    for head in "bcd":
        gh.prs["server#1"]["head"] = {"sha": head * 40}
        gh.end_run(rid, "moved")
        poll(gh, monkeypatch, minutes=1)
    poll(gh, monkeypatch, minutes=5)
    assert [(d["attempt"], d["last"], d["request"]["head_sha"][0]) for d in gh.dispatched] == [(1, False, "a"), (2, False, "b"), (3, False, "c")]
    assert lines(gh) == [MOVED] and gh.posted[0][1]["body"].endswith("<!-- marley issue-5 - moved -->")
    assert len(gh.discord) == 1 and gh.state["requests"] == {}


def test_moves_and_failures_are_counted_apart(gh, monkeypatch):
    rid = started(gh, monkeypatch, body="@Bot-MArley recheck")
    for outcome in ("moved", "incomplete", "moved"):
        gh.end_run(rid, outcome, "timeout")
        poll(gh, monkeypatch, minutes=1)
    assert [(d["attempt"], d["last"]) for d in gh.dispatched] == [(1, False), (2, False), (3, True), (4, True)]
    assert (gh.state["requests"][rid]["tries"], gh.state["requests"][rid]["moved"]) == (1, 2)


def test_the_fixed_line_answers_the_requests_last_comment_in_its_thread(gh, monkeypatch):
    gh.add(comment(4, "server", 1, "hm", login="dave", minutes_ago=3, kind="review"))
    gh.add(comment(5, "server", 1, "@Bot-MArley why?", login="carol", minutes_ago=2))
    gh.add(comment(6, "server", 1, "@Bot-MArley and this?", login="bob", minutes_ago=1, kind="review", reply_to=4))
    poll(gh, monkeypatch)
    for _ in range(2):
        gh.end_run("server-1-issue-5")
        poll(gh, monkeypatch, minutes=5)
    path, body = gh.posted[0]
    assert path.endswith("pulls/1/comments/4/replies") and "@bob " in body["body"] and "<!-- marley review-6 - failed -->" in body["body"]
    assert gh.discord == [f"{UNFINISHED} https://github.com/music-assistant/server/pull/1#discussion_r6"]


def test_a_fixed_line_that_cant_be_posted_still_ends_the_request_and_tells_discord(gh, monkeypatch):
    rid = started(gh, monkeypatch)
    gh.broken.add("POST repos/music-assistant/server/issues/1/comments")
    for _ in range(2):
        gh.end_run(rid)
        poll(gh, monkeypatch, minutes=5)
    assert gh.state["requests"] == {} and len(gh.discord) == 1 and gh.posted == []


def test_the_runs_are_listed_once_before_any_entry_is_read(gh, monkeypatch):
    for number in (1, 2, 3):
        started(gh, monkeypatch, number, number)
    gh.end_run("server-2-issue-2", "done")
    gh.calls.clear()
    poll(gh, monkeypatch, minutes=1)
    calls = ["list" if c.startswith(RUNS) else "read" for c in gh.calls if c.startswith((RUNS, ENTRIES))]
    assert calls == ["list", "read", "read", "read"]


@pytest.mark.parametrize("status", [None, "pending"])
def test_without_a_started_request_nothing_is_listed_or_read(gh, monkeypatch, status):
    if status:
        hold_back(gh)
        started(gh, monkeypatch)
    gh.calls.clear()
    poll(gh, monkeypatch)
    assert not any(c.startswith((RUNS, ENTRIES)) for c in gh.calls)


@pytest.mark.parametrize("when", [RUNS, ENTRIES])
@pytest.mark.parametrize("outcome, left", [("done", "ended"), ("posting", "waits")])
def test_a_run_that_ends_between_the_listing_and_the_read_isnt_lost(gh, monkeypatch, when, outcome, left):
    rid = started(gh, monkeypatch)
    gh.end_run(rid)
    poll(gh, monkeypatch, minutes=1)  # the second try: a lost run would be given up with a line
    if when == RUNS and outcome == "posting":
        left = "given up"  # it ended before the listing, so its entry is final
    gh.when(when.removeprefix("GET "), lambda: gh.end_run(rid, outcome))
    poll(gh, monkeypatch, minutes=1)
    assert (rid in gh.state["requests"]) == (left == "waits") and lines(gh) == ([LOST] if left == "given up" else [])
    assert len(gh.dispatched) == 2


def test_runs_that_get_a_404_are_not_lost_runs(gh, monkeypatch):
    rid = started(gh, monkeypatch)
    gh.missing.add(RUNS)
    poll(gh, monkeypatch, minutes=30)
    assert gh.state["requests"][rid]["status"] == "started" and len(gh.dispatched) == 1


def test_an_entry_that_cant_be_read_doesnt_hold_back_the_next_polls(gh, monkeypatch):
    for number in (1, 2, 3):
        started(gh, monkeypatch, number, number)
    gh.responses["server-1"] = "no JSON"
    gh.end_run("server-2-issue-2", "done")
    gh.end_run("server-3-issue-3", "done")
    poll(gh, monkeypatch, minutes=1)
    poll(gh, monkeypatch, minutes=1)
    assert list(gh.state["requests"]) == ["server-1-issue-1"]


def test_reading_stops_after_the_first_failed_read(gh, monkeypatch):
    put(gh, 4, "started")
    gh.broken.add(ENTRIES + "server-101.json")
    poll(gh, monkeypatch, "github")
    assert [c[len(ENTRIES):].split(".")[0] for c in gh.calls if c.startswith(ENTRIES)] == ["server-100", "server-101"]


@pytest.mark.parametrize("failing, times, false_lines", [(RUNS, 1, 0), (ENTRIES, 1, 1), (RUNS, 10 ** 6, 0)])
def test_a_poller_that_was_off_for_a_day_reads_before_it_gives_up(gh, monkeypatch, failing, times, false_lines):
    put(gh, 10, "started", minutes_ago=25 * 60)
    for rid, request in gh.state["requests"].items():
        gh.responses[f"server-{request['pr']}"] = [{"request_id": rid, "attempt": 1, "outcome": "done", "writer": "ok"}]
    real, left = gh.api, iter(range(times))

    def api(method, path, *rest, **more):
        if f"{method} {path}".startswith(failing) and next(left, None) is not None:
            raise RuntimeError("down")
        return real(method, path, *rest, **more)
    gh.api = api
    poll(gh, monkeypatch)
    assert gh.state["requests"] == {} and lines(gh) == [LOST] * false_lines and len(gh.discord) == false_lines


def test_old_requests_whose_reads_hang_still_end(gh, monkeypatch):
    put(gh, 30, "started", minutes_ago=25 * 60)
    for polls in range(40):
        real = slow(gh, ENTRIES, 30)
        poll(gh, monkeypatch)
        gh.api = real
        gh.later(5)
    assert gh.state["requests"] == {} and len(gh.posted) == 30


def test_a_younger_request_isnt_read_after_a_failed_listing(gh, monkeypatch):
    put(gh, 1, "started", minutes_ago=24 * 60)
    gh.broken.add(RUNS)
    poll(gh, monkeypatch)
    assert not any(c.startswith(ENTRIES) for c in gh.calls) and len(gh.state["requests"]) == 1


@pytest.mark.parametrize("broken", [RUNS, ENTRIES])
def test_what_wasnt_looked_at_is_still_given_up_after_a_day(gh, monkeypatch, broken):
    for number in (1, 2):
        started(gh, monkeypatch, number, number)
    gh.broken.add(broken)
    poll(gh, monkeypatch, minutes=24 * 60 + 1)
    assert gh.state["requests"] == {} and lines(gh) == [LOST, LOST]


@pytest.mark.parametrize("broken", [ENTRIES, RUNS, "garbled", "no-list", "no-objects"])
def test_what_cant_be_read_means_wait_and_stops_nothing_else(gh, monkeypatch, broken):
    rid = started(gh, monkeypatch)
    gh.end_run(rid)
    if broken == "garbled":
        gh.garbled.add(ENTRIES.removeprefix("GET "))
    elif broken == "no-list":
        gh.responses["server-1"] = "{}"
    elif broken == "no-objects":
        gh.responses["server-1"] = ["text"]
    else:
        gh.broken.add(broken)
    ask(gh, 6, 2)
    ask(gh, 7, 3, "@Bot-MArley review", login="alice")
    poll(gh, monkeypatch, minutes=30)
    assert sent(gh) == [(rid, 1), ("server-2-issue-6", 1)] and gh.state["requests"][rid]["status"] == "started"
    assert [f["pr"] for f in gh.fired] == [3]


def test_a_read_that_fails_for_a_day_gives_the_request_up(gh, monkeypatch, capsys):
    rid = started(gh, monkeypatch)
    gh.broken.add(ENTRIES)
    capsys.readouterr()
    poll(gh, monkeypatch, minutes=24 * 60)
    assert rid in gh.state["requests"] and rid in capsys.readouterr().out
    poll(gh, monkeypatch, minutes=1)
    assert gh.state["requests"] == {} and lines(gh) == [LOST] and len(gh.discord) == 1 and len(gh.dispatched) == 1


def test_a_run_that_hangs_for_a_day_gives_the_request_up(gh, monkeypatch):
    started(gh, monkeypatch)
    poll(gh, monkeypatch, minutes=24 * 60 + 1)
    assert gh.state["requests"] == {} and lines(gh) == [LOST] and len(gh.discord) == 1 and len(gh.dispatched) == 1


def test_the_day_of_a_started_request_counts_from_its_start(gh, monkeypatch):
    gh.state["starts"] = [{"key": "x#1", "time": (gh.now + timedelta(hours=22)).isoformat(), "retry": False}] * 60
    rid = started(gh, monkeypatch)
    poll(gh, monkeypatch, minutes=23 * 60 + 30)
    assert gh.state["requests"][rid]["status"] == "started"
    poll(gh, monkeypatch, minutes=24 * 60)
    assert rid in gh.state["requests"] and lines(gh) == []
    poll(gh, monkeypatch, minutes=1)
    assert gh.state["requests"] == {} and lines(gh) == [LOST]


def test_the_day_of_a_pending_request_counts_from_its_comment(gh, monkeypatch):
    rid = started(gh, monkeypatch)
    poll(gh, monkeypatch, minutes=23 * 60 + 59)
    hold_back(gh)
    gh.end_run(rid)
    poll(gh, monkeypatch, minutes=1)
    assert gh.state["requests"][rid]["status"] == "pending"
    poll(gh, monkeypatch, minutes=1)
    assert gh.state["requests"] == {} and gh.discord == [f"{pr.DROPPED} https://github.com/music-assistant/server/pull/1"]


@pytest.mark.parametrize("body, told", [("@Bot-MArley why?", []), ("@Bot-MArley recheck", [LOST])])
def test_a_reply_given_up_on_a_closed_pr_gets_no_line(gh, monkeypatch, body, told):
    rid = started(gh, monkeypatch, body=body)
    gh.end_run(rid)
    poll(gh, monkeypatch, minutes=1)
    gh.end_run(rid)
    gh.prs["server#1"].update(state="closed")
    poll(gh, monkeypatch, minutes=1)
    assert gh.state["requests"] == {} and lines(gh) == told and len(gh.discord) == 1


def test_whether_the_pr_closed_is_read_fresh_when_giving_up(gh, monkeypatch):
    rid = started(gh, monkeypatch)
    gh.end_run(rid)
    poll(gh, monkeypatch, minutes=1)
    gh.end_run(rid)
    ask(gh, 6, body="@Bot-MArley stop")  # not allowed, but the PR is read for it
    gh.when(RUNS.removeprefix("GET "), lambda: gh.prs["server#1"].update(state="closed"))
    poll(gh, monkeypatch, minutes=1)
    assert gh.state["requests"] == {} and lines(gh) == []


def test_an_answer_found_after_a_day_still_counts(gh, monkeypatch):
    rid = started(gh, monkeypatch)
    gh.end_run(rid, "done")
    poll(gh, monkeypatch, minutes=25 * 60)
    assert gh.state["requests"] == {} and gh.posted == [] and gh.discord == []


# --- limits ----------------------------------------------------------------------------------------

@pytest.mark.parametrize("starts, minutes_ago, key, retries, goes", [
    (59, 1, "x#1", 0, True), (60, 1, "x#1", 0, False), (60, 59, "x#1", 0, False), (60, 60, "x#1", 0, True),
    (9, 1, "server#1", 0, True), (10, 1, "server#1", 0, False), (10, 60, "server#1", 0, True), (10, 1, "server#2", 0, True),
    (20, 1, "x#1", 20, True)])
def test_the_limits(gh, monkeypatch, starts, minutes_ago, key, retries, goes):
    time = (gh.now - timedelta(minutes=minutes_ago)).isoformat()
    gh.state["starts"] = [{"key": key, "time": time, "retry": n < retries} for n in range(starts)]
    ask(gh, 5)
    poll(gh, monkeypatch)
    assert len(gh.dispatched) == goes and len(gh.state["requests"]) == 1 and gh.discord == []
    poll(gh, monkeypatch, minutes=61)
    assert sent(gh)[0] == ("server-1-issue-5", 1)


@pytest.mark.parametrize("before", [True, False])
def test_a_run_older_than_a_full_listing_is_waited_for(gh, monkeypatch, before):
    rid = started(gh, monkeypatch)
    gh.later(1 if before else -1)
    gh.runs[:0] = [{"display_title": f"Respond other-{n} attempt 1", "status": "completed", "created_at": gh.now.isoformat()} for n in range(200)]
    poll(gh, monkeypatch, minutes=5)
    # Started before every run the listing shows, its own can't be in it; otherwise it would be
    assert sent(gh) == [(rid, 1)] + ([] if before else [(rid, 2)])
    if before:
        poll(gh, monkeypatch, minutes=24 * 60)
        assert rid not in gh.state["requests"] and sent(gh) == [(rid, 1)]


def test_a_run_a_full_listing_shows_is_followed(gh, monkeypatch):
    rid = started(gh, monkeypatch)
    gh.end_run(rid)
    gh.runs[0]["created_at"] = (gh.now + timedelta(seconds=10)).isoformat()  # a run is made a little after its start is saved
    gh.later(1)
    gh.runs[:0] = [{"display_title": f"Respond other-{n} attempt 1", "status": "completed", "created_at": gh.now.isoformat()} for n in range(199)]
    poll(gh, monkeypatch, minutes=5)
    assert sent(gh) == [(rid, 1), (rid, 2)]  # it ended without an entry


def test_the_limits_of_a_requester_and_a_request():
    assert (rules.MAX_STARTS_PER_REQUESTER_PER_HOUR, rules.MAX_ANSWERS) == (3, 10)


@pytest.mark.parametrize("login, goes", [("carol", 3), ("Dave", 3), ("alice", 4), ("Bob", 4)])
def test_one_requester_outside_the_team_starts_three_an_hour(gh, monkeypatch, login, goes):
    monkeypatch.setattr(rules, "MAX_STARTS_PER_REQUESTER_PER_HOUR", 3)
    other = "alice" if login in ("carol", "Dave") else "carol"  # carol and Dave are the authors, outside the Team
    if login == "Dave":
        for number in (1, 2, 3, 4):
            gh.prs[f"server#{number}"] = {**gh.prs[f"server#{number}"], "user": {**gh.prs["server#1"]["user"], "login": "Dave"}}
    for number in (1, 2, 3, 4):
        ask(gh, 10 + number, number, login=login)
    ask(gh, 20, 5, login=other)
    want = [(f"server-{n}-issue-{10 + n}", 1) for n in (1, 2, 3, 4)]
    poll(gh, monkeypatch)
    assert sorted(sent(gh)) == want[:goes] + [("server-5-issue-20", 1)]
    for rid, _ in sent(gh):
        gh.end_run(rid, "done")
    poll(gh, monkeypatch, minutes=59)
    assert len(gh.dispatched) == goes + 1
    poll(gh, monkeypatch, minutes=2)
    assert sorted(sent(gh)) == want + [("server-5-issue-20", 1)]
    assert sorted(s["by"] for s in gh.state["starts"]) == sorted([login.lower()] * 4 + [other])


@pytest.mark.parametrize("retries, outcome, goes", [(9, "incomplete", True), (10, "incomplete", False), (10, "moved", False), (10, None, False)])
def test_ten_retries_an_hour(gh, monkeypatch, retries, outcome, goes):
    rid = started(gh, monkeypatch)
    gh.state["starts"] = [{"key": "x#1", "time": gh.now.isoformat(), "retry": n < retries} for n in range(20)]
    gh.end_run(rid, outcome, "timeout")
    ask(gh, 6, 2)
    poll(gh, monkeypatch, minutes=1)
    assert sent(gh) == [(rid, 1)] + [(rid, 2)] * goes + [("server-2-issue-6", 1)]  # a held retry holds back nothing new
    poll(gh, monkeypatch, minutes=1)
    assert len(gh.dispatched) == 2 + goes
    poll(gh, monkeypatch, minutes=60)
    assert (rid, 2) in sent(gh) and not any(d["attempt"] > 2 for d in gh.dispatched)


def test_a_retry_is_counted_as_one(gh, monkeypatch):
    rid = started(gh, monkeypatch)
    gh.end_run(rid, "moved")
    poll(gh, monkeypatch, minutes=1)
    assert [s["retry"] for s in gh.state["starts"]] == [False, True]


def test_a_start_after_one_github_refused_is_no_retry(gh, monkeypatch):
    gh.refused[DISPATCH] = 500
    started(gh, monkeypatch)
    gh.refused.clear()
    poll(gh, monkeypatch, minutes=1)
    assert [s["retry"] for s in gh.state["starts"]] == [False, False]


@pytest.mark.parametrize("refused, tried", [("rrrrr", 3), ("rrgrrgrr", 8), ("rrgrrrg", 6), ("ggrrrg", 5), ("rrcrrcrrr", 9)])
def test_three_refusals_in_a_row_end_the_starts_of_a_poll(gh, monkeypatch, refused, tried):
    # g: GitHub takes it, r: refuses it, c: the call is cut off
    put(gh, len(refused), "pending")
    real, seen = gh.api, []

    def api(method, path, token, body=None, **more):
        if path.endswith("dispatches"):
            how = refused[len(seen)]
            seen.append(how)
            gh.refused = {DISPATCH: 422} if how == "r" else {}
            gh.broken = {DISPATCH} if how == "c" else set()
        return real(method, path, token, body, **more)
    gh.api = api
    poll(gh, monkeypatch)
    assert len(seen) == tried and len(gh.state["requests"]) == len(refused)


def test_after_three_refusals_what_needs_no_call_is_still_dropped(gh, monkeypatch):
    put(gh, 5, "pending")
    gh.state["muted"] = ["server#104"]
    gh.refused[DISPATCH] = 422
    poll(gh, monkeypatch)
    assert "server-104-issue-1004" not in gh.state["requests"] and len(gh.state["requests"]) == 4


def test_refusals_are_counted_anew_in_each_poll(gh, monkeypatch):
    put(gh, 5, "pending")
    gh.refused[DISPATCH] = 422
    for _ in range(2):
        poll(gh, monkeypatch)
    assert gh.calls.count(DISPATCH) == 6


@pytest.mark.parametrize("prs", [1, 3, 30])
@pytest.mark.parametrize("how", ["422", "500", "404", "502 that landed", "every second one 422"])
def test_an_hour_of_refusals_is_bounded(gh, monkeypatch, how, prs):
    put(gh, 30, "pending", prs)
    real, asked = gh.api, []

    def api(method, path, token, body=None, **more):
        if path.endswith("dispatches"):
            asked.append(body["inputs"]["pr"])
            gh.refused = {"422": {DISPATCH: 422}, "500": {DISPATCH: 500}}.get(how, {})
            gh.refused_late = {DISPATCH: 502} if "landed" in how else {}
            gh.missing = {DISPATCH} if how == "404" else set()
            if "second" in how and len(asked) % 2:
                gh.refused = {DISPATCH: 422}
        return real(method, path, token, body, **more)
    gh.api = api
    for _ in range(12):
        poll(gh, monkeypatch, minutes=5)
    assert 10 <= len(asked) <= 60 and max(Counter(asked).values()) <= 10
    assert sum(c.startswith(("POST ", "PUT ")) for c in gh.calls) < 250
    assert len({(d["request_id"], d["attempt"]) for d in gh.dispatched}) == len(gh.dispatched)


# What the 60 starts an hour and the stop after 3 refusals still cost: 15 minutes while 9 or more are refused for the first time,
# and 20 when polls every 2 minutes let 6 or more use up the hour's starts
@pytest.mark.parametrize("bad, every, refused_before, first_at, longest", [
    *((bad, every, True, 0, 10) for bad in range(1, 11) for every in (5, 2)),
    *((bad, 5, False, 0, 10 if bad < 9 else 15) for bad in (3, 8, 9, 10)), (6, 2, True, 10, 20), (10, 2, True, 10, 20)])
def test_requests_github_refuses_for_good_hold_back_no_other(gh, monkeypatch, bad, every, refused_before, first_at, longest):
    monkeypatch.setattr(pr, "REPOS", ["server"])
    put(gh, bad, "pending", minutes_ago=0)
    for request in gh.state["requests"].values():
        request["attempt"] = int(refused_before)
    bad_prs = {str(100 + n) for n in range(bad)}
    real, begin, asked, waits = gh.api, gh.now, {}, {}

    def api(method, path, token, body=None, **more):
        if path.endswith("dispatches"):
            gh.refused = {DISPATCH: 422} if body["inputs"]["pr"] in bad_prs else {}
        return real(method, path, token, body, **more)
    gh.api = api
    for minute in range(0, 8 * 60 + 60, every):
        if minute % 30 == first_at and minute < 8 * 60:
            number = 1 + len(asked) % 7
            asked[f"server-{number}-issue-{500 + len(asked)}"] = gh.now
            ask(gh, 499 + len(asked), number)
        poll(gh, monkeypatch)
        for d in gh.dispatched:
            waits.setdefault(d["request_id"], gh.now - asked[d["request_id"]])
        gh.end_run(gh.dispatched[-1]["request_id"], "done") if gh.dispatched else None
        gh.now = begin + timedelta(minutes=minute + every)
    assert len(asked) == 16 and set(waits) == set(asked) and max(waits.values()) <= timedelta(minutes=longest)


def test_a_retry_keeps_its_place_before_new_requests(gh, monkeypatch):
    put(gh, 3, "pending")
    first, second, third = gh.state["requests"].values()
    first.update(attempt=1)  # refused
    second.update(attempt=1, tries=1)
    third.update(queued_at=gh.now.isoformat())
    poll(gh, monkeypatch)
    assert [d["pr"] for d in gh.dispatched] == [101, 102, 100]


# --- the time a poll may take ----------------------------------------------------------------------

class Cut(BaseException):
    """What the end of the job does to a poll."""


def put(gh, count, status, prs=30, minutes_ago=10):
    """Requests of as many PRs, as if earlier polls had left them."""
    when = (gh.now - timedelta(minutes=minutes_ago)).isoformat()
    gh.state["requests"] = gh.state.get("requests", {})
    for n in range(count):
        number = 100 + n % prs
        gh.prs.setdefault(f"server#{number}", dict(gh.prs["server#1"], number=number))
        gh.state["requests"][f"server-{number}-issue-{1000 + n}"] = {
            "repo": "server", "pr": number, "action": "reply", "head_sha": "a" * 40, "requested_by": "carol",
            "comments": [{"kind": "issue", "id": 1000 + n, "thread": None, "by": "carol", "role": "author"}], "status": status,
            "attempt": 1 if status == "started" else 0, "queued_at": when, "started_at": when if status == "started" else None,
            "moved": 0, "tries": 0}


def slow(gh, prefix, seconds, fails=True):
    """The calls that start so take so long, and fail if they hang; after four minutes the poll is cut off."""
    real, begin = gh.api, gh.now

    def api(method, path, *rest, **more):
        if f"{method} {path}".startswith(prefix):
            gh.calls.append(f"{method} {path}")
            gh.now += timedelta(seconds=seconds)
            if gh.now - begin > timedelta(minutes=4):
                raise Cut()
            if fails:
                raise RuntimeError(f"{method} {path}: timed out")
        return real(method, path, *rest, **more)
    gh.api = api
    return real


HANGS = [("started", RUNS), ("started", ENTRIES), ("started", (RUNS, ENTRIES)), ("pending", DISPATCH),
         ("pending", tuple(f"GET repos/music-assistant/server/pulls/{n}" for n in range(100, 130)))]


@pytest.mark.parametrize("mode", ["github", "claude", "shadow"])
@pytest.mark.parametrize("status, prefix", HANGS)
def test_a_hanging_call_doesnt_keep_the_review_from_being_woken(gh, monkeypatch, status, prefix, mode):
    put(gh, 30, status)
    gh.state["fires"] = [{"key": f"x#{n}", "time": gh.now.isoformat(), "action": "reply", "head_sha": ""} for n in range(10)]
    ask(gh, 5, body="@Bot-MArley review", login="alice")
    begin = gh.now
    slow(gh, prefix, 30)
    poll(gh, monkeypatch, mode)
    assert [f["action"] for f in gh.fired] == ["review"] and gh.now - begin <= timedelta(seconds=120)
    assert gh.state["fires"][-1]["action"] == "review" and "issue:5" in gh.state["seen"]


@pytest.mark.parametrize("prefix", ["POST repos/music-assistant/server/issues/1", "GET repos/music-assistant/server/issues/1",
                                    "GET repos/music-assistant/server/pulls/1"])
def test_fixed_lines_that_hang_dont_keep_the_review_from_being_woken(gh, monkeypatch, prefix):
    put(gh, 30, "started", minutes_ago=25 * 60)
    for request in gh.state["requests"].values():
        request["tries"] = 1
    ask(gh, 5, 2, body="@Bot-MArley review", login="alice")
    slow(gh, prefix, 30)
    poll(gh, monkeypatch)
    assert [f["action"] for f in gh.fired] == ["review"] and 0 < len(gh.state["requests"]) < 30


def test_what_is_left_when_the_time_is_up_comes_first_in_the_next_poll(gh, monkeypatch):
    put(gh, 30, "started")
    for n in range(30):
        gh.runs.append({"display_title": f"Respond server-{100 + n}-issue-{1000 + n} attempt 1", "status": "in_progress"})
    for polls in range(1, 5):
        real = slow(gh, ENTRIES, 10, fails=False)
        poll(gh, monkeypatch)
        gh.api = real
        assert len({c for c in gh.calls if c.startswith(ENTRIES)}) == min(30, 9 * polls)


@pytest.mark.parametrize("seconds, read", [(0, 30), (44, 3), (45, 2), (46, 2), (89, 2), (90, 1), (91, 1)])
def test_the_time_for_requests_is_ninety_seconds(gh, monkeypatch, seconds, read):
    put(gh, 30, "started")
    for n in range(30):
        gh.runs.append({"display_title": f"Respond server-{100 + n}-issue-{1000 + n} attempt 1", "status": "in_progress"})
    slow(gh, ENTRIES, seconds, fails=False)
    gh.calls.clear()
    poll(gh, monkeypatch)
    assert len({c for c in gh.calls if c.startswith(ENTRIES)}) == read


def test_the_time_is_shared_by_following_and_starting(gh, monkeypatch):
    put(gh, 1, "started")
    gh.runs.append({"display_title": "Respond server-100-issue-1000 attempt 1", "status": "in_progress"})
    ask(gh, 5)
    slow(gh, ENTRIES, 90, fails=False)
    poll(gh, monkeypatch)
    assert gh.dispatched == [] and gh.state["requests"]["server-1-issue-5"]["status"] == "pending"


def test_the_time_before_the_requests_doesnt_count(gh, monkeypatch):
    ask(gh, 5)
    slow(gh, "POST repos/music-assistant/server/issues/comments/5/reactions", 100, fails=False)
    poll(gh, monkeypatch)
    assert len(gh.dispatched) == 1


def test_when_the_time_is_up_what_needs_no_call_is_still_dropped(gh, monkeypatch):
    put(gh, 1, "started")
    gh.runs.append({"display_title": "Respond server-100-issue-1000 attempt 1", "status": "in_progress"})
    put(gh, 3, "pending", minutes_ago=25 * 60)
    gh.state["requests"]["server-100-issue-1000"].update(status="started", attempt=1, started_at=gh.now.isoformat())
    slow(gh, ENTRIES, 90, fails=False)
    poll(gh, monkeypatch)
    assert list(gh.state["requests"]) == ["server-100-issue-1000"] and len(gh.discord) == 1


def test_the_state_is_saved_before_the_wake_ups(gh, monkeypatch):
    for number in (1, 2):
        ended(gh, monkeypatch, number, number, "moved", "ok")
    gh.end_run("server-1-issue-1", "done")
    ask(gh, 5, 3, body="@Bot-MArley review", login="alice")
    seen = []
    real = gh.wake
    monkeypatch.setattr(gh, "wake", lambda payload: seen.append(sorted(gh.state["requests"])) or real(payload))
    poll(gh, monkeypatch, minutes=1)
    assert seen == [["server-2-issue-2"]]


def test_a_poll_cut_off_at_any_call_loses_nothing_and_repeats_nothing(gh, monkeypatch):
    def scene():
        """A run that was lost, one to give up, one that answered, a new reply and a review."""
        gh = FakeGitHub()
        gh.prs.update({f"server#{n}": dict(gh.prs["server#1"], number=n) for n in range(2, 8)})
        gh.state["positions"] = {}
        put(gh, 3, "started", 3)
        for n, entry in enumerate(({}, {"tries": 1, "attempt": 2}, {})):
            request = gh.state["requests"][f"server-{100 + n}-issue-{1000 + n}"]
            request.update(entry)
            gh.runs.append({"display_title": f"Respond server-{100 + n}-issue-{1000 + n} attempt {request['attempt']}", "status": "completed"})
        gh.responses["server-102"] = [{"request_id": "server-102-issue-1002", "attempt": 1, "outcome": "done", "writer": "ok"}]
        ask(gh, 5)
        ask(gh, 6, 2, body="@Bot-MArley review", login="alice")
        return gh

    whole = scene()
    poll(whole, monkeypatch)
    for number in range(len(whole.calls)):
        for landed in (False, True):
            gh, count = scene(), iter(range(10 ** 6))
            real = gh.api

            def api(*args, **more):
                at_the_end = next(count) == number
                if at_the_end and not landed:
                    raise Cut()
                result = real(*args, **more)
                if at_the_end:
                    raise Cut()
                return result
            gh.api = api
            with pytest.raises(Cut):
                poll(gh, monkeypatch)
            gh.api = real
            settle(gh, monkeypatch)
            assert len(set(sent(gh))) == len(sent(gh)), (number, landed)
            assert {r for r, _ in sent(gh)} >= {"server-1-issue-5"} and lines(gh).count(LOST) in (1, 2), (number, landed)
            # As today, a message is sent again when the save after it, the last call, is cut off
            assert len(set(gh.discord)) == len(gh.discord) or number == len(whole.calls) - 1 and not landed, (number, landed)
            assert not any(r.startswith("server-102") for r, _ in sent(gh)) and gh.fired, (number, landed)


def test_starts_are_kept_for_two_hours(gh, monkeypatch):
    gh.state["starts"] = [{"key": "x#1", "time": (gh.now - timedelta(minutes=m)).isoformat(), "retry": False} for m in (121, 120, 119)]
    poll(gh, monkeypatch)
    assert len(gh.state["starts"]) == 1


def test_claudes_limits_dont_count_requests(gh, monkeypatch):
    for n in range(4):
        for number in range(1, 8):
            started(gh, monkeypatch, 100 * number + n, number)
    assert len(gh.dispatched) == 28 and gh.state["fires"] == []
    ask(gh, 9, body="@Bot-MArley review", login="alice")
    poll(gh, monkeypatch)
    assert [f["action"] for f in gh.fired] == ["review"]


def test_a_wake_up_doesnt_count_as_a_start(gh, monkeypatch):
    gh.state["fires"] = [{"key": "server#1", "time": gh.now.isoformat(), "action": "reply", "head_sha": "a" * 40}] * 20
    started(gh, monkeypatch)
    assert len(gh.dispatched) == 1 and len(gh.state["starts"]) == 1


# --- stop, closed, muted, too old ------------------------------------------------------------------

def test_stop_drops_the_prs_requests(gh, monkeypatch):
    started(gh, monkeypatch, 5, 1)
    started(gh, monkeypatch, 6, 2)
    hold_back(gh, 1)
    ask(gh, 7, 1)
    poll(gh, monkeypatch, minutes=1)
    assert {i: r["status"] for i, r in gh.state["requests"].items()} == {
        "server-1-issue-5": "started", "server-2-issue-6": "started", "server-1-issue-7": "pending"}
    ask(gh, 8, 1, "@Bot-MArley stop", login="alice")
    poll(gh, monkeypatch, minutes=1)
    assert list(gh.state["requests"]) == ["server-2-issue-6"] and gh.discord == []


@pytest.mark.parametrize("status", ["pending", "started"])
def test_a_stop_that_is_taken_back_in_the_same_poll_still_drops_the_requests(gh, monkeypatch, status):
    if status == "pending":
        hold_back(gh)
    rid = started(gh, monkeypatch)
    assert gh.state["requests"][rid]["status"] == status
    ask(gh, 6, body="@Bot-MArley stop", login="alice")
    ask(gh, 7, body="@Bot-MArley start", login="alice")
    poll(gh, monkeypatch, minutes=1)
    assert gh.state["requests"] == {} and gh.state["muted"] == []


@pytest.mark.parametrize("body, merged, told", [
    ("@Bot-MArley recheck", True, "This PR was merged before I got to your `recheck`, so there's nothing left to do."),
    ("@Bot-MArley recheck", False, "This PR was closed before I got to your `recheck`, so there's nothing left to do."),
    ("@Bot-MArley why?", True, None)])
def test_a_request_whose_pr_closed_before_its_start(gh, monkeypatch, body, merged, told):
    hold_back(gh)
    ask(gh, 5, body=body)
    poll(gh, monkeypatch)
    gh.prs["server#1"].update(state="closed", merged_at="2026-11-01T00:00:00Z" if merged else None)
    poll(gh, monkeypatch, minutes=61)
    assert gh.state["requests"] == {} and gh.dispatched == [] and lines(gh) == ([told] if told else []) and gh.discord == []
    assert told is None or gh.posted[0][1]["body"].endswith("<!-- marley issue-5 - closed -->")


def test_a_lost_run_of_a_pr_that_closed_isnt_started_again(gh, monkeypatch):
    rid = started(gh, monkeypatch)
    gh.end_run(rid)
    gh.prs["server#1"].update(state="closed")
    poll(gh, monkeypatch, minutes=1)
    assert gh.state["requests"] == {} and len(gh.dispatched) == 1 and gh.posted == []


def test_a_closed_line_that_cant_be_posted_is_listed(gh, monkeypatch):
    hold_back(gh)
    ask(gh, 5, body="@Bot-MArley recheck")
    poll(gh, monkeypatch)
    gh.prs["server#1"].update(state="closed")
    gh.broken.add("POST repos/music-assistant/server/issues/1/comments")
    poll(gh, monkeypatch, minutes=61)
    assert gh.discord == [f"{pr.UNANSWERED} https://github.com/music-assistant/server/pull/1#issuecomment-5"]
    assert gh.state["requests"] == {}


@pytest.mark.parametrize("status", ["pending", "started"])
def test_a_muted_prs_request_is_dropped_in_silence(gh, monkeypatch, status):
    if status == "pending":
        hold_back(gh)
    rid = started(gh, monkeypatch)
    assert gh.state["requests"][rid]["status"] == status
    if status == "started":
        gh.end_run(rid)
        poll(gh, monkeypatch, minutes=1)
        gh.end_run(rid)
    dispatched = len(gh.dispatched)
    gh.state["muted"] = ["server#1"]  # by a poller that doesn't know requests
    gh.state["starts"] = []
    poll(gh, monkeypatch, minutes=5)
    assert gh.state["requests"] == {} and gh.posted == [] and gh.discord == [] and len(gh.dispatched) == dispatched


def test_a_request_waits_a_day_at_most(gh, monkeypatch):
    gh.refused[DISPATCH] = 422
    started(gh, monkeypatch)
    poll(gh, monkeypatch, minutes=24 * 60)
    assert len(gh.state["requests"]) == 1 and gh.discord == []
    poll(gh, monkeypatch, minutes=1)
    assert gh.state["requests"] == {} and gh.discord == [f"{pr.DROPPED} https://github.com/music-assistant/server/pull/1"]


def test_a_request_whose_pr_cant_be_found_is_dropped_and_reported(gh, monkeypatch):
    hold_back(gh)
    started(gh, monkeypatch)
    del gh.prs["server#1"]
    poll(gh, monkeypatch, minutes=61)
    assert gh.state["requests"] == {} and gh.discord == [f"{pr.DROPPED} https://github.com/music-assistant/server/pull/1"]


def test_a_request_whose_pr_cant_be_read_waits(gh, monkeypatch):
    hold_back(gh)
    started(gh, monkeypatch)
    gh.garbled.add("repos/music-assistant/server/pulls/1")
    ask(gh, 6, 2)
    poll(gh, monkeypatch, minutes=61)
    assert sent(gh) == [("server-2-issue-6", 1)] and gh.state["requests"]["server-1-issue-5"]["status"] == "pending"


# --- shadow, claude and dry runs -------------------------------------------------------------------

@pytest.mark.parametrize("body, action", [("@Bot-MArley why?", "reply"), ("@Bot-MArley recheck", "recheck")])
def test_shadow_wakes_the_responder_and_dispatches_a_dry_run_that_is_never_tracked(gh, monkeypatch, body, action):
    ask(gh, 5, body=body)
    poll(gh, monkeypatch, "shadow")
    assert [f["action"] for f in gh.fired] == [action] and gh.dispatched[0]["dry_run"] is True and gh.state["requests"] == {}
    assert sent(gh) == [("server-1-issue-5", 1)] and gh.dispatched[0]["last"] is False
    assert gh.dispatched[0]["request"] == {k: v for k, v in gh.fired[0].items() if k != "author_is_admin"}
    assert gh.state["starts"] == [] and gh.state["health"] == {}


def test_shadow_dry_runs_only_replies_and_rechecks(gh, monkeypatch):
    ask(gh, 5, body="@Bot-MArley review", login="alice")
    ask(gh, 6)
    poll(gh, monkeypatch, "shadow")
    assert [f["action"] for f in gh.fired] == ["review"] and len(gh.fired[0]["comments"]) == 2 and gh.dispatched == []


def test_shadow_dry_runs_nothing_when_the_wake_up_failed(gh, monkeypatch):
    gh.fire_works = False
    ask(gh, 5)
    poll(gh, monkeypatch, "shadow")
    assert gh.dispatched == [] and "server#1" in gh.state["pending"]


def test_shadow_dry_runs_after_the_wake_up_is_saved(gh, monkeypatch):
    seen = []
    gh.when(DISPATCH.removeprefix("POST "), lambda: seen.append((len(gh.fired), len(gh.state["fires"]), dict(gh.state["pending"]))))
    ask(gh, 5)
    poll(gh, monkeypatch, "shadow")
    assert seen == [(1, 1, {})]


@pytest.mark.parametrize("how", ["broken", "lost_reply", "refused", "missing", "garbled"])
def test_a_dry_run_that_cant_be_dispatched_is_logged_and_forgotten(gh, monkeypatch, capsys, how):
    if how == "refused":
        gh.refused[DISPATCH] = 500
    else:
        getattr(gh, how).add(DISPATCH if how != "garbled" else DISPATCH.removeprefix("POST "))
    ask(gh, 5, 1)
    ask(gh, 6, 2)
    poll(gh, monkeypatch, "shadow")
    assert [f["pr"] for f in gh.fired] == [1, 2] and gh.state["pending"] == {} and gh.state["requests"] == {}
    assert "server-1-issue-5" in capsys.readouterr().out and gh.discord == []
    poll(gh, monkeypatch, "shadow", minutes=30)
    assert len(gh.fired) == 2


@pytest.mark.parametrize("mode", ["claude", None, "nonsense"])
def test_an_unknown_mode_is_claude(gh, monkeypatch, mode):
    ask(gh, 5)
    if mode:
        monkeypatch.setenv("COMMANDS_BY", mode)
    gh.run(monkeypatch)
    assert [f["action"] for f in gh.fired] == ["reply"] and gh.dispatched == []
    assert not any("respond.yml" in c or "/responses/" in c for c in gh.calls)
    assert (gh.state["requests"], gh.state["starts"], gh.state["health"]) == ({}, [], {})


def test_claudes_state_is_todays_and_three_empty_keys(gh, monkeypatch):
    gh.run(monkeypatch)
    assert set(gh.state) == {"last_seen", "fires", "muted", "pending", "seen", "author_reviews", "positions", "list_failures", "failed",
                             "reports", "approve_requests", "merge_requests", "board_requests", "link_requests",
                             "requests", "starts", "health"}
    assert (gh.state["requests"], gh.state["starts"], gh.state["health"]) == ({}, [], {})


@pytest.mark.parametrize("mode", ["claude", "shadow"])
def test_what_wakes_the_responder_and_how_often_the_state_is_saved_is_the_same(gh, monkeypatch, mode):
    ask(gh, 5)
    ask(gh, 6, 2, "@Bot-MArley review", login="alice")
    poll(gh, monkeypatch, mode)
    assert [f["action"] for f in gh.fired] == ["review", "reply"] and gh.puts == 4


@pytest.mark.parametrize("mode", ["claude", "shadow", "github"])
def test_a_dry_poll_dispatches_wakes_and_saves_nothing(gh, monkeypatch, mode):
    rid = started(gh, monkeypatch)
    gh.end_run(rid)
    poll(gh, monkeypatch, minutes=5)
    gh.end_run(rid)
    ask(gh, 6, 2)
    before, puts = json.dumps(gh.state), gh.puts
    monkeypatch.setattr(pr, "DRY", True)
    poll(gh, monkeypatch, mode, minutes=5)
    assert len(gh.dispatched) == 2 and gh.puts == puts and json.dumps(gh.state) == before and gh.posted == []


def test_start_in_a_dry_poll_calls_nothing(monkeypatch, capsys):
    monkeypatch.setattr(pr, "DRY", True)
    monkeypatch.setattr(pr, "api", None)
    request = {"repo": "server", "pr": 1, "attempt": 1, "tries": 0, "action": "reply", "comments": [{"kind": "issue", "id": 5}]}
    assert pr.start(request, False, "state") is True and "server-1-issue-5" in capsys.readouterr().out


# --- switching -------------------------------------------------------------------------------------

@pytest.mark.parametrize("before, after", [("claude", "github"), ("github", "claude"), ("shadow", "github"), ("github", "shadow")])
@pytest.mark.parametrize("ends", ["done", None])
def test_switching_with_requests_on_their_way_ends_each_once(gh, monkeypatch, before, after, ends):
    # PR 1's is started, PR 2's is still pending: both of its limits are used up
    gh.state["fires"] = [{"key": "server#2", "time": gh.now.isoformat(), "action": "reply", "head_sha": HEADS[2]}] * 3
    hold_back(gh, 2)
    ask(gh, 5, 1)
    ask(gh, 6, 2)
    poll(gh, monkeypatch, before)
    if before == "github":
        assert {r: q["status"] for r, q in gh.state["requests"].items()} == {"server-1-issue-5": "started", "server-2-issue-6": "pending"}
        assert sent(gh) == [("server-1-issue-5", 1)]
        gh.end_run("server-1-issue-5", ends)
    else:
        assert list(gh.state["pending"]) == ["server#2"] and [f["pr"] for f in gh.fired] == [1]
    switched = len(gh.dispatched)
    for _ in range(8):
        poll(gh, monkeypatch, after, minutes=15)
    assert gh.state["requests"] == {} and gh.state["pending"] == {} and gh.discord == [] and gh.posted == []
    woken = Counter(c["id"] for f in gh.fired for c in f["comments"])
    if before == "github":
        assert woken == ({6: 1} if ends else {5: 1, 6: 1})
        new = [d["request_id"] for d in gh.dispatched[switched:]]
        assert all(d["dry_run"] for d in gh.dispatched[switched:])
        # The run that died is the routine's now, like what had not started
        assert sorted(new) == ((["server-1-issue-5"] if not ends else []) + ["server-2-issue-6"] if after == "shadow" else [])
    else:
        assert woken == {5: 1, 6: 1} and all(d["dry_run"] for d in gh.dispatched) and len(gh.dispatched) == switched


@pytest.mark.parametrize("after", ["claude", "shadow"])
def test_a_started_request_is_followed_to_its_end_after_a_switch(gh, monkeypatch, after):
    rid = started(gh, monkeypatch)
    for _ in range(2):
        poll(gh, monkeypatch, after, minutes=5)
        assert gh.state["requests"][rid]["status"] == "started" and gh.state["pending"] == {}
    gh.end_run(rid, "done")
    poll(gh, monkeypatch, after, minutes=5)
    assert gh.state["requests"] == {} and gh.fired == [] and len(gh.dispatched) == 1


def test_a_request_handed_back_joins_the_prs_wake_up(gh, monkeypatch):
    gh.fire_works = False
    hold_back(gh)
    ask(gh, 5, body="@Bot-MArley review", login="alice")
    ask(gh, 6, body="@Bot-MArley recheck")
    poll(gh, monkeypatch)
    ask(gh, 7)
    poll(gh, monkeypatch, "claude", minutes=1)
    held, = gh.state["pending"].values()
    assert (held["action"], held["requested_by"]) == ("review", "alice") and gh.state["requests"] == {}
    assert sorted(c["id"] for c in held["comments"]) == [5, 6, 7]


@pytest.mark.parametrize("held, body, action, by", [
    ("reply", "@Bot-MArley recheck", "recheck", "carol"), ("recheck", "@Bot-MArley why?", "recheck", "alice"),
    ("review", "@Bot-MArley recheck", "review", "alice")])
def test_handing_back_keeps_the_stronger_action_and_the_older_time(gh, monkeypatch, held, body, action, by):
    gh.fire_works = False
    hold_back(gh)
    ask(gh, 5, body=body)
    poll(gh, monkeypatch)
    first = gh.now.isoformat()
    gh.later(30)
    gh.hold("server#1", held, 4, "alice")
    gh.state["pending"]["server#1"]["author_review"] = held == "review"
    poll(gh, monkeypatch, "claude")
    entry = gh.state["pending"]["server#1"]
    assert (entry["action"], entry["requested_by"], entry["queued_at"]) == (action, by, first)
    assert entry["author_review"] is (held == "review") and [c["id"] for c in entry["comments"]] == [5, 4]


def test_handing_back_keeps_an_older_wake_ups_time(gh, monkeypatch):
    gh.fire_works = False
    gh.hold("server#1", "reply", 4, "alice", hours_ago=2)
    first = gh.state["pending"]["server#1"]["queued_at"]
    hold_back(gh)
    ask(gh, 5)
    poll(gh, monkeypatch)
    poll(gh, monkeypatch, "claude")
    assert gh.state["pending"]["server#1"]["queued_at"] == first


def test_handing_back_to_a_wake_up_without_a_time(gh, monkeypatch):
    gh.fire_works = False
    hold_back(gh)
    ask(gh, 5)
    poll(gh, monkeypatch)
    first = gh.now.isoformat()
    gh.hold("server#1", "reply", 4, "alice")
    del gh.state["pending"]["server#1"]["queued_at"]  # as an old poller wrote it
    poll(gh, monkeypatch, "claude", minutes=1)
    assert gh.state["pending"]["server#1"]["queued_at"] == first and gh.state["requests"] == {}


def test_two_requests_handed_back_keep_their_order(gh, monkeypatch):
    gh.fire_works = False
    gh.refused[DISPATCH] = 500
    for id in (5, 6, 7):
        ask(gh, id)
        poll(gh, monkeypatch, minutes=1)
    assert len(gh.state["requests"]) == 3
    poll(gh, monkeypatch, "claude", minutes=1)
    assert [c["id"] for c in gh.state["pending"]["server#1"]["comments"]] == [5, 6, 7]


def test_a_handed_back_request_has_the_shape_of_a_wake_up(gh, monkeypatch):
    hold_back(gh)
    ask(gh, 5)
    poll(gh, monkeypatch)
    gh.fire_works = False
    poll(gh, monkeypatch, "claude", minutes=1)
    assert gh.state["pending"]["server#1"] == {
        "repo": "server", "pr": 1, "action": "reply", "head_sha": "a" * 40, "requested_by": "carol", "author_review": False,
        "comments": [{"kind": "issue", "id": 5, "thread": None, "by": "carol", "role": "author"}],
        "queued_at": (gh.now - timedelta(minutes=1)).isoformat()}


@pytest.mark.parametrize("landed", [False, True])
def test_a_poll_that_dies_while_handing_back_loses_nothing(gh, monkeypatch, landed):
    hold_back(gh)
    ask(gh, 5)
    poll(gh, monkeypatch)
    gh.fire_works = False
    if landed:
        gh.lost_puts = {gh.puts + 2}
    else:
        gh.failing_puts = {gh.puts + 2, gh.puts + 3}
    poll_dies(gh, monkeypatch, "claude", 1)
    assert ("server-1-issue-5" in gh.state["requests"]) is not landed and ("server#1" in gh.state["pending"]) is landed
    gh.fire_works = True
    poll(gh, monkeypatch, "claude", minutes=1)
    poll(gh, monkeypatch, "claude", minutes=30)
    assert len(gh.fired) == 1 and gh.state["requests"] == {}


# --- health ----------------------------------------------------------------------------------------

def ended(gh, monkeypatch, id, number, outcome, writer):
    """A request whose first run ends so."""
    rid = started(gh, monkeypatch, id, number)
    gh.end_run(rid, outcome, writer)
    poll(gh, monkeypatch, minutes=5)


@pytest.mark.parametrize("writer", ["timeout", "exit", "no-json", "bad-shape"])
def test_writer_out_and_back(gh, monkeypatch, writer):
    ended(gh, monkeypatch, 11, 1, "incomplete", writer)
    assert gh.discord == []
    ended(gh, monkeypatch, 21, 2, "failed", writer)
    assert gh.discord == [OUT]
    gh.later(30)
    ended(gh, monkeypatch, 31, 3, "done", "ok")
    assert len(gh.discord) == 1
    ended(gh, monkeypatch, 41, 4, "done", "ok")
    assert gh.discord[1:] == ["Bot-MArley's answers work again (they failed for 40 minutes)."]
    assert gh.state["health"] == {"writer": {"failed": [], "out_since": None, "ok": []}}


def test_a_second_failure_on_one_pr_is_no_outage(gh, monkeypatch):
    ended(gh, monkeypatch, 11, 1, "incomplete", "exit")
    ended(gh, monkeypatch, 12, 1, "incomplete", "exit")
    assert gh.discord == []
    ended(gh, monkeypatch, 21, 2, "incomplete", "exit")
    assert gh.discord == [OUT]


def test_an_answer_between_two_failures_means_no_outage(gh, monkeypatch):
    ended(gh, monkeypatch, 11, 1, "incomplete", "exit")
    ended(gh, monkeypatch, 21, 2, "done", "ok")
    ended(gh, monkeypatch, 31, 3, "incomplete", "exit")
    assert gh.discord == []


def test_an_outage_is_told_once_and_ends_after_two_prs(gh, monkeypatch):
    for number in range(1, 5):
        ended(gh, monkeypatch, 10 * number, number, "incomplete", "exit")
    assert gh.discord.count(OUT) == 1 and len(gh.state["health"]["writer"]["failed"]) == 2
    ended(gh, monkeypatch, 51, 5, "done", "ok")
    ended(gh, monkeypatch, 52, 5, "done", "ok")
    assert not any("work again" in m for m in gh.discord)


@pytest.mark.parametrize("outcome, writer", [
    ("moved", "ok"), ("done", None), (None, None), ("posting", "ok"), ("incomplete", "ok"), ("failed", "ok"), ("incomplete", None),
    ("done", "exit")])
def test_what_says_nothing_about_the_writer(gh, monkeypatch, outcome, writer):
    for number in (1, 2):
        ended(gh, monkeypatch, number, number, outcome, writer)
    assert OUT not in gh.discord and not any(gh.state["health"].get("writer", {}).values())


@pytest.mark.parametrize("outcome, writer", [("moved", "ok"), ("done", None), (None, None), ("incomplete", "ok"), ("done", "exit")])
def test_what_says_nothing_about_the_writer_ends_no_outage(gh, monkeypatch, outcome, writer):
    gh.state["health"] = {"writer": {"failed": ["x#1", "x#2"], "out_since": gh.now.isoformat(), "ok": ["x#3"]}}
    ended(gh, monkeypatch, 1, 1, outcome, writer)
    assert gh.state["health"]["writer"]["out_since"] and gh.state["health"]["writer"]["ok"] == ["x#3"]


@pytest.mark.parametrize("outcome, writer", [("moved", "ok"), ("done", None), ("incomplete", "ok"), ("done", "exit")])
def test_what_says_nothing_about_the_writer_doesnt_come_between_two_failures(gh, monkeypatch, outcome, writer):
    ended(gh, monkeypatch, 1, 1, "incomplete", "exit")
    ended(gh, monkeypatch, 2, 2, outcome, writer)
    ended(gh, monkeypatch, 3, 3, "incomplete", "exit")
    assert OUT in gh.discord


def test_a_first_run_that_github_refused_once_still_counts(gh, monkeypatch):
    for number in (1, 2):
        gh.refused[DISPATCH] = 500
        started(gh, monkeypatch, number, number)
        gh.refused.clear()
        poll(gh, monkeypatch, minutes=1)
        gh.end_run(f"server-{number}-issue-{number}", "incomplete", "exit")
        poll(gh, monkeypatch, minutes=5)
    assert gh.discord == [OUT]


def test_only_first_runs_say_something_about_the_writer(gh, monkeypatch):
    ended(gh, monkeypatch, 1, 1, "incomplete", "exit")
    ended(gh, monkeypatch, 2, 2, "moved", "ok")
    gh.end_run("server-2-issue-2", "failed", "exit")
    poll(gh, monkeypatch, minutes=5)
    assert gh.discord == [] and gh.state["health"]["writer"]["failed"] == ["server#1"]


def test_a_retry_that_works_ends_no_outage(gh, monkeypatch):
    for number in (1, 2):
        ended(gh, monkeypatch, number, number, "incomplete", "exit")
    for number in (1, 2):
        gh.end_run(f"server-{number}-issue-{number}", "done", "ok")
    poll(gh, monkeypatch, minutes=5)
    assert gh.discord == [OUT]


@pytest.mark.parametrize("landed", [False, True])
def test_writer_out_is_still_told_when_the_poll_dies(gh, monkeypatch, landed):
    ended(gh, monkeypatch, 1, 1, "incomplete", "exit")
    rid = started(gh, monkeypatch, 2, 2)
    gh.end_run(rid, "failed", "exit")
    if landed:
        gh.lost_puts = {gh.puts + 2}
    else:
        gh.failing_puts = {gh.puts + 2, gh.puts + 3}
    poll_dies(gh, monkeypatch, minutes=5)
    assert gh.discord == []
    poll(gh, monkeypatch, minutes=5)
    poll(gh, monkeypatch, minutes=5)
    assert gh.discord.count(OUT) == 1


def test_writer_out_waits_until_discord_takes_it(gh, monkeypatch):
    ended(gh, monkeypatch, 1, 1, "incomplete", "exit")
    gh.discord_down = True
    ended(gh, monkeypatch, 2, 2, "failed", "exit")
    gh.discord_down = False
    poll(gh, monkeypatch, minutes=5)
    poll(gh, monkeypatch, minutes=5)
    assert gh.discord == [OUT]


# --- everything at once ----------------------------------------------------------------------------

class Act:
    """What respond.yml does, on the fake: posts a request's answer once, whatever the attempt, and saves the entry."""

    def __init__(self, gh, rng):
        self.gh, self.rng = gh, rng
        self.answered, self.posted, self.told = Counter(), set(), set()

    def step(self):
        for run in list(self.gh.runs):
            if run["status"] == "completed" or self.rng.random() < 0.4:
                continue
            _, rid, _, attempt = run["display_title"].split(" ")
            if run["status"] == "queued" and self.rng.random() < 0.5:
                run["status"] = self.rng.choice(["pending", "in_progress", "in_progress"])
                continue
            job = next(d for d in self.gh.dispatched if d["request_id"] == rid and d["attempt"] == int(attempt))
            how = self.rng.choice(["done"] * 4 + ["incomplete", "moved", "dies", "dies after posting"])
            if f"{job['repo']}#{job['pr']}" in self.gh.state["muted"]:
                how = "muted"
            if how in ("done", "dies after posting") and rid not in self.posted:
                self.posted.add(rid)
                self.answered.update(job["comments"])
            outcome = {"dies": None, "dies after posting": "posting", "muted": "done"}.get(how, how)
            if how == "incomplete" and job["last"]:
                outcome = "failed"
                self.told.update(job["comments"])
            self.gh.end_run(rid, outcome, "exit" if outcome in ("incomplete", "failed") else "ok", attempt=int(attempt))


def random_story(gh, monkeypatch, seed, modes):
    """Random comments, polls, run endings and failures, with the invariants checked after each poll. Returns what happened."""
    rng = random.Random(seed)
    act, asked, gone, stats, times, comments = Act(gh, rng), {}, set(), Counter(), [], {}
    mode = rng.choice(modes)
    for turn in range(60):
        for broken in (gh.refused, gh.refused_late, gh.broken, gh.lost_reply, gh.missing):
            broken.clear()
        gh.unlisted, gh.failing_puts, gh.lost_puts, gh.seconds = False, set(), set(), 0
        if turn < 30:  # then the comments and the failures stop, and everything has to end
            mode = rng.choice(modes) if rng.random() < 0.15 else mode
            for _ in range(rng.randrange(3)):
                id, number = 1000 + len(asked), rng.randrange(1, 4)
                ask(gh, id, number, rng.choice(["@Bot-MArley why?"] * 3 + ["@Bot-MArley recheck", "@Bot-MArley review"]),
                    login=rng.choice(["alice", "carol"]))
                asked[f"issue-{id}"] = f"server#{number}"
            if rng.random() < 0.02:
                id, number = 1000 + len(asked), rng.randrange(1, 4)
                ask(gh, id, number, "@Bot-MArley stop", login="alice")
                asked[f"issue-{id}"] = None
            if rng.random() < 0.05:
                gh.prs[f"server#{rng.randrange(1, 4)}"]["head"] = {"sha": f"{rng.randrange(16):x}" * 40}
            if rng.random() < 0.5:
                kind = rng.choice(["refused", "refused_late", "broken", "lost_reply", "missing", "entries", "runs", "unlisted", "lines", "pr",
                                   "slow"])
                if kind.startswith("refused"):
                    getattr(gh, kind)[DISPATCH] = rng.choice([422, 500, 502])
                elif kind in ("broken", "lost_reply", "missing"):
                    getattr(gh, kind).add(DISPATCH)
                elif kind == "slow":
                    gh.seconds = rng.choice([5, 20])
                elif kind == "unlisted":
                    gh.unlisted = True
                else:
                    gh.broken.add({"entries": ENTRIES, "runs": RUNS, "lines": "POST repos/music-assistant/server/issues/1/comments",
                                   "pr": "GET repos/music-assistant/server/pulls/1"}[kind])
            if rng.random() < 0.3:
                put = gh.puts + rng.randrange(1, 6)
                gh.failing_puts, gh.lost_puts = rng.choice([({put, put + 1}, set()), (set(), {put}), ({put}, set())])
        minutes = rng.choice([1, 1, 5, 5, 9, 20, 40, 150]) if turn < 30 else 61
        before, sent_before = set(gh.state.get("requests", {})), len(gh.dispatched)
        died = False
        try:
            poll(gh, monkeypatch, mode, minutes)
        except RuntimeError:
            died = True
            stats["died"] += 1
        after = gh.state.get("requests", {})
        assert not gone & set(after), "a request that ended came back"
        gone |= before - set(after)
        comments.update({rid: [f"{c['kind']}-{c['id']}" for c in r["comments"]] for rid, r in after.items()})
        new = gh.dispatched[sent_before:]
        assert mode != "claude" or not new
        assert all(d["dry_run"] == (mode == "shadow") for d in new)
        assert all(r["tries"] <= 1 and r["moved"] <= 2 for r in after.values())
        assert died or gh.seconds or all(
            pr.parse_time(r["queued_at" if r["status"] == "pending" else "started_at"]) >= pr.NOW - timedelta(hours=24) for r in after.values())
        real = [d for d in gh.dispatched if not d["dry_run"]]
        assert len({(d["request_id"], d["attempt"]) for d in real}) == len(real), "dispatched twice with one attempt"
        times += [(pr.NOW, d["pr"], after[d["request_id"]]["tries"] + after[d["request_id"]]["moved"] > 0) for d in new if not d["dry_run"]]
        hour = [t for t in times if t[0] > pr.NOW - timedelta(hours=1)]
        assert len(hour) <= rules.MAX_STARTS_PER_HOUR and sum(t[2] for t in hour) <= rules.MAX_RETRIES_PER_HOUR
        assert max(Counter(t[1] for t in hour).values(), default=0) <= rules.MAX_STARTS_PER_PR_PER_HOUR
        act.step()
    assert gh.state["requests"] == {} and gh.state["pending"] == {}
    assert max(act.answered.values(), default=0) <= 1, "answered twice"
    # Every comment was answered, sent to the routine, told a fixed line or told to Discord; `stop` is the exception
    told = " ".join(gh.discord)
    reached = {f"issue-{id}" for id in re.findall(r"#issuecomment-(\d+)", told)}
    reached |= set(act.answered) | act.told | {f"{c['kind']}-{c['id']}" for f in gh.fired for c in f["comments"]}
    reached |= set(re.findall(r"<!-- marley (issue-\d+) ", " ".join(body["body"] for _, body in gh.posted)))
    for ids in comments.values():
        if ids[-1].replace("issue-", "issuecomment-") in told:
            reached.update(ids)  # Discord gets the link of the last one
    for id, key in asked.items():
        if key and id not in reached and key not in gh.state["muted"]:
            assert f"/pull/{key.split('#')[1]} " in f"{told} ", f"{id} was lost"  # dropped after a day, by its PR
    stats["runs"] = len(gh.dispatched)
    return stats


@pytest.mark.parametrize("modes", [["github"], ["claude"], ["claude", "github"], ["claude", "shadow", "github"]], ids="-".join)
def test_random_stories_keep_the_invariants(monkeypatch, modes):
    for name, value in (("GITHUB_REPOSITORY", "music-assistant/pr-triage"), ("BOT_TOKEN", "bot"), ("STATE_TOKEN", "state")):
        monkeypatch.setenv(name, value)
    monkeypatch.setattr(pr, "log", lambda msg: None)
    monkeypatch.setattr(pr, "REPOS", ["server"])
    total = Counter()
    for seed in range(75):
        for name, limit, low in (("MAX_STARTS_PER_HOUR", 60, 5), ("MAX_STARTS_PER_PR_PER_HOUR", 10, 3), ("MAX_RETRIES_PER_HOUR", 10, 2)):
            monkeypatch.setattr(rules, name, low if seed % 2 else limit)
        gh = FakeGitHub()
        gh.prs.update({f"server#{n}": dict(gh.prs["server#1"], number=n, head={"sha": HEADS[n]}) for n in (2, 3)})
        try:
            total += random_story(gh, monkeypatch, seed, modes)
        except AssertionError as err:
            raise AssertionError(f"seed {seed}: {err}") from err
    assert total["died"] > 100 and (total["runs"] > 500) == ("github" in modes)


# --- shadow reviews --------------------------------------------------------------------------------

REVIEW_DISPATCH = "POST repos/music-assistant/pr-triage/actions/workflows/review.yml/dispatches"


def ask_review(gh, command="review", id=5):
    gh.prs["server#1"]["user"] = {"login": "alice"}
    gh.admin("alice")
    ask(gh, id, body=f"@Bot-MArley {command}", login="alice")


@pytest.mark.parametrize("command", ["review", "review again"])
def test_a_shadow_review_is_started_beside_the_wake_up(gh, monkeypatch, command):
    monkeypatch.setenv("REVIEWS_BY", "shadow")
    ask_review(gh, command)
    poll(gh, monkeypatch, "claude")
    action = command.replace(" ", "_")
    assert [f["action"] for f in gh.fired] == [action] and len(gh.review_dispatched) == 1
    sent = gh.review_dispatched[0]
    assert {k: v for k, v in sent.items() if k != "request"} == {
        "repo": "server", "pr": "1", "action": action, "request_id": "server-1-issue-5", "attempt": "1", "last": "true",
        "head_sha": gh.prs["server#1"]["head"]["sha"], "shadow": "true"}
    assert sent["request"]["action"] == action and [c["id"] for c in sent["request"]["comments"]] == [5]
    assert sent["request"]["head_sha"] == gh.prs["server#1"]["head"]["sha"] and sent["request"]["requested_by"] == "alice"
    assert gh.dispatched == [] and gh.state["starts"] == [] and gh.state["requests"] == {}
    assert [f["action"] for f in gh.state["fires"]] == [action]


@pytest.mark.parametrize("command", ["approve", "recheck", "why?"])
def test_shadow_gives_no_review_dispatch_for_other_commands(gh, monkeypatch, command):
    monkeypatch.setenv("REVIEWS_BY", "shadow")
    ask_review(gh, command)
    poll(gh, monkeypatch, "claude")
    assert len(gh.fired) == 1 and gh.review_dispatched == []


@pytest.mark.parametrize("value", [None, "claude", "nonsense"])
def test_without_shadow_no_review_is_dispatched(gh, monkeypatch, value):
    if value:
        monkeypatch.setenv("REVIEWS_BY", value)
    ask_review(gh)
    poll(gh, monkeypatch, "claude")
    assert [f["action"] for f in gh.fired] == ["review"] and gh.review_dispatched == []
    assert not any("review.yml" in c for c in gh.calls)


def test_a_failed_shadow_dispatch_leaves_the_wake_up_recorded_once(gh, monkeypatch, capsys):
    monkeypatch.setenv("REVIEWS_BY", "shadow")
    gh.refused[REVIEW_DISPATCH] = 500
    ask_review(gh)
    poll(gh, monkeypatch, "claude")
    poll(gh, monkeypatch, "claude", minutes=30)
    assert len(gh.fired) == 1 and len(gh.state["fires"]) == 1 and gh.state["pending"] == {}
    assert gh.state["starts"] == [] and gh.review_dispatched == [] and gh.discord == []
    assert gh.calls.count(REVIEW_DISPATCH) == 1 and "starting server-1-issue-5 failed" in capsys.readouterr().out


def test_a_failed_wake_up_starts_no_shadow_review(gh, monkeypatch):
    monkeypatch.setenv("REVIEWS_BY", "shadow")
    gh.fire_works = False
    ask_review(gh)
    poll(gh, monkeypatch, "claude")
    assert gh.review_dispatched == [] and list(gh.state["pending"]) == ["server#1"]


def test_commands_by_github_and_reviews_by_shadow_work_together(gh, monkeypatch):
    monkeypatch.setenv("REVIEWS_BY", "shadow")
    ask_review(gh, id=5)
    ask(gh, 6, 2, "@Bot-MArley why?")
    poll(gh, monkeypatch, "github")
    assert [f["action"] for f in gh.fired] == ["review"] and [d["request_id"] for d in gh.dispatched] == ["server-2-issue-6"]
    assert [d["request_id"] for d in gh.review_dispatched] == ["server-1-issue-5"] and len(gh.state["starts"]) == 1


def test_a_dry_poll_dispatches_no_shadow_review(gh, monkeypatch, capsys):
    monkeypatch.setenv("REVIEWS_BY", "shadow")
    monkeypatch.setattr(pr, "DRY", True)
    ask_review(gh)
    poll(gh, monkeypatch, "claude")
    assert gh.review_dispatched == [] and "[dry run] would start server-1-issue-5" in capsys.readouterr().out


# --- the workflow ----------------------------------------------------------------------------------

def test_the_workflow_passes_the_mode_and_may_start_workflows():
    path = Path(__file__).resolve().parent.parent / ".github/workflows/reply-poller.yml"
    flow = yaml.safe_load(path.read_text(encoding="utf-8"))
    job, = flow["jobs"].values()
    assert flow["permissions"] == {} and job["permissions"] == {"contents": "write", "actions": "write"}
    step, = [s for s in job["steps"] if "run" in s]
    assert step["run"].strip() == "python3 scripts/poll_replies.py" and step["env"]["COMMANDS_BY"] == "${{ vars.COMMANDS_BY }}"
    assert step["env"]["REVIEWS_BY"] == "${{ vars.REVIEWS_BY }}"
    assert step["env"]["PUSHES_BY"] == "${{ vars.PUSHES_BY }}"
    assert step["env"]["STATE_TOKEN"] == "${{ github.token }}"
    checkout, = [s for s in job["steps"] if "uses" in s]
    assert checkout["with"] == {"sparse-checkout": "scripts", "persist-credentials": False}


def test_the_headers_say_what_commands_by_does():
    flow = (Path(__file__).resolve().parent.parent / ".github/workflows/reply-poller.yml").read_text(encoding="utf-8")
    head = " ".join(line for line in flow.splitlines() if line.startswith("# "))
    for text in (head, pr.__doc__.split("Environment:")[0]):
        assert "COMMANDS_BY" in text and "respond.yml" in text and "shadow" in text


# --- what is on the PR already ---------------------------------------------------------------------

BOT = {"login": "Bot-MArley", "id": pr.BOT_ID, "type": "User"}
REAL_API = pr.api
WRITTEN = "> [!NOTE]\n> This comment was written with AI and posted by Bot-MArley on behalf of the Music Assistant maintainers."
WRITTEN_BEFORE = WRITTEN.replace("with AI", "by Claude")


def give_up(gh, monkeypatch, outcome=None, kind="issue"):
    """What the router does about a request whose run was lost, or that moved too often. Returns what Discord has to be told."""
    monkeypatch.setattr(pr, "api", gh.api)
    told = []
    request = {"repo": "server", "pr": 1, "action": "recheck", "comments": [{"kind": kind, "id": 5, "thread": 50 if kind == "review" else None, "by": "carol"}]}
    pr.give_up_request("bot", request, outcome, lambda *args, **more: gh.prs["server#1"], lambda intro, item: told.append((intro, item)))
    return told


def bot_post(gh, part, kind="issue", rid="server-1-issue-5", head="b" * 40, start=WRITTEN, end="", reply_to=50, number=1, user=BOT):
    body = f"{start}\n\nBecause.\n\n{pr.marker(rid, head, part)}{end}"
    gh.add({**comment(70, "server", number, body, kind=kind, reply_to=reply_to if kind == "review" else None), "user": dict(user)})


@pytest.mark.parametrize("outcome", [None, "moved", "posting"])
@pytest.mark.parametrize("head", ["a" * 40, "b" * 40, None])
@pytest.mark.parametrize("part, kind", [("conversation", "issue"), ("recheck", "issue"), ("thread-50", "review")])
def test_no_line_when_an_answer_to_the_request_is_there(gh, monkeypatch, part, kind, head, outcome):
    bot_post(gh, part, kind, head=head)
    assert give_up(gh, monkeypatch, outcome) == [(UNFINISHED, "https://github.com/music-assistant/server/pull/1#issuecomment-5")]
    assert not gh.posted


def test_a_post_with_the_earlier_wording_still_counts(gh, monkeypatch):
    assert WRITTEN_BEFORE == "> [!NOTE]\n> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers."
    bot_post(gh, "conversation", start=WRITTEN_BEFORE)
    assert give_up(gh, monkeypatch) == [(UNFINISHED, "https://github.com/music-assistant/server/pull/1#issuecomment-5")]
    assert not gh.posted
    text = f"{WRITTEN_BEFORE}\n\nBecause.\n\n{pr.marker('server-1-issue-5', 'b' * 40, 'review')}"
    assert pr.acted("server-1-issue-5", "b" * 40, [{"body": text, "user": dict(BOT)}])


@pytest.mark.parametrize("more", [
    {"rid": "server-1-issue-55"}, {"rid": "server-11-issue-5"}, {"number": 2}, {"user": {**BOT, "id": 7}}, {"end": "\n\nmore"}, {"start": "Hi"}, {"part": "thread-50"},
    {"part": "conversation", "kind": "review"}, {"part": "thread-51", "kind": "review"}, {"part": "thread-None", "kind": "review", "reply_to": None}, {"part": "conversation x"},
    {"part": "conversation", "kind": "review", "reply_to": None}, {"part": "recheck", "kind": "review", "reply_to": None}, {"start": "> [!NOTE]\n> x"}, {"start": "> [!NOTE]"},
    {"start": WRITTEN + " Really."}, {"start": WRITTEN[:-1]}, {"start": "x\n" + WRITTEN}, {"start": pr.NOTE}],
    ids=range(19))
def test_any_other_comment_takes_no_line_away(gh, monkeypatch, more):
    bot_post(gh, **{"part": "conversation", **more})
    assert len(give_up(gh, monkeypatch)) == 1 and lines(gh) == [LOST]


def review_give_up(gh, monkeypatch, outcome=None, action="review"):
    """give_up for a review.yml request on head b, whose run was lost or ended with this outcome."""
    monkeypatch.setattr(pr, "api", gh.api)
    told = []
    request = {"repo": "server", "pr": 1, "action": action, "head_sha": "b" * 40,
               "comments": [{"kind": "issue", "id": 5, "thread": None, "by": "carol"}]}
    pr.give_up_request("bot", request, outcome, lambda *args, **more: gh.prs["server#1"], lambda intro, item: told.append((intro, item)))
    return told


def act_review(gh, part, head="b" * 40, rid="server-1-issue-5"):
    """A review of Bot-MArley's that act posted for the request."""
    gh.reviews.setdefault("server#1", []).append({"id": 80, "body": f"{WRITTEN}\n\nBecause.\n\n{pr.marker(rid, head, part)}", "user": dict(BOT),
                                                  "state": "APPROVED" if part == "approval" else "COMMENTED", "commit_id": head})


@pytest.mark.parametrize("outcome", [None, "posting"])
@pytest.mark.parametrize("part", ["review", "approval", "followup-1", "line", "link", "approval-waits", "approval-refused"])
def test_no_line_when_act_answered_the_review_request_on_its_head(gh, monkeypatch, part, outcome):
    if part in ("review", "approval", "followup-1"):
        act_review(gh, part)
    else:
        bot_post(gh, part)
    assert review_give_up(gh, monkeypatch, outcome) == [(UNFINISHED, "https://github.com/music-assistant/server/pull/1#issuecomment-5")]
    assert not gh.posted


@pytest.mark.parametrize("more", [{"head": "c" * 40}, {"rid": "server-1-issue-55"}, {"part": "answer"}], ids=["other-head", "other-request", "not-acts"])
def test_any_other_post_of_act_takes_no_line_away(gh, monkeypatch, more):
    act_review(gh, **{"part": "review", **more})
    review_give_up(gh, monkeypatch)
    assert lines(gh) == [LOST]


def test_an_approve_that_moved_gets_its_line_after_acts_earlier_line(gh, monkeypatch):
    bot_post(gh, "approval-waits")
    review_give_up(gh, monkeypatch, "moved", action="approve")
    assert lines(gh) == [APPROVE_MOVED]


def test_the_line_of_a_request_in_a_thread_looks_at_its_own_id(gh, monkeypatch):
    gh.add({**comment(50, "server", 1, "[PROBLEM] x", kind="review"), "user": dict(BOT)})
    bot_post(gh, "thread-50", "review", rid="server-1-issue-5")
    give_up(gh, monkeypatch, kind="review")
    assert lines(gh) == [LOST]


@pytest.mark.parametrize("path", ["issues", "pulls"])
def test_without_knowing_what_is_there_no_line_is_posted(gh, monkeypatch, path):
    gh.broken.add(f"GET repos/music-assistant/server/{path}/1/comments")
    assert len(give_up(gh, monkeypatch)) == 1 and not gh.posted


def test_a_request_whose_answer_landed_gets_no_line_from_the_poll(gh, monkeypatch):
    rid = started(gh, monkeypatch)
    bot_post(gh, "conversation")
    for _ in range(2):
        gh.end_run(rid)
        poll(gh, monkeypatch, minutes=5)
    assert gh.state["requests"] == {} and not gh.posted and any(UNFINISHED in text for text in gh.discord)


class Body:
    def __init__(self, data):
        self.data, self.headers = data, {}

    def __enter__(self):
        return self

    def __exit__(self, *args):
        pass

    def read(self):
        return self.data


@pytest.mark.parametrize("data, text", [(b"+caf\xe9\n", "+caf�\n"), ("+café\n".encode(), "+café\n"), (b"\xff\xfe\x00", "��\0"), (b"", "")])
def test_a_raw_answer_may_hold_any_bytes_where_that_is_asked_for(monkeypatch, data, text):
    monkeypatch.setattr(pr.urllib.request, "urlopen", lambda req, timeout: Body(data))
    assert REAL_API("GET", "x", "token", raw=True, errors="replace") == text


def test_a_raw_answer_of_odd_bytes_is_an_error_everywhere_else(monkeypatch):
    monkeypatch.setattr(pr.urllib.request, "urlopen", lambda req, timeout: Body(b"caf\xe9"))
    with pytest.raises(UnicodeDecodeError):
        REAL_API("GET", "x", "token", raw=True)
    with pytest.raises(UnicodeDecodeError):
        pr.team_list("music-assistant/pr-triage", "token")


# --- reviews and approvals as requests of review.yml -----------------------------------------------

REVIEW_RUNS = "GET repos/music-assistant/pr-triage/actions/workflows/review.yml/runs"
APPROVE_MOVED = "The PR changed after you asked me to approve it. Please ask again for the new commit."
HOUR = timedelta(hours=1)


def review_request(action="review", tries=0, moved=0, queued_ago=timedelta(0), **more):
    return {"repo": "server", "pr": 1, "action": action, "tries": tries, "moved": moved, "attempt": 1,
            "queued_at": (pr.NOW - queued_ago).isoformat(), "started_at": pr.NOW.isoformat(), **more}


def review_started(gh, monkeypatch, command="review", id=5, number=1, login="alice", reviews_by="github"):
    """The ID of a review request, after the poll that takes it up. alice is a maintainer, carol the author of the PR."""
    monkeypatch.setenv("REVIEWS_BY", reviews_by)
    gh.admin(login)
    ask(gh, id, number, f"@Bot-MArley {command}", login=login)
    poll(gh, monkeypatch)
    return f"server-{number}-issue-{id}"


def test_the_workflow_of_a_request():
    assert [rules.workflow_of({"action": a}) for a in ("reply", "recheck", "review", "review_again", "approve")] == [
        "respond.yml", "respond.yml", "review.yml", "review.yml", "review.yml"]
    assert rules.REVIEW_ACTIONS == ("review", "review_again") and rules.BOUND == ("approve",)


def test_a_push_has_its_own_id_and_workflow():
    request = {"repo": "server", "pr": 7, "action": "push", "head_sha": "a" * 40, "requested_by": "", "comments": []}
    assert rules.request_id(request) == "server-7-push-aaaaaaaaaaaa" == rules.push_id("server", 7, "a" * 40)
    assert rules.workflow_of(request) == "review.yml" and rules.PUSH == ("push",)


def test_a_refresh_has_its_own_id_and_workflow():
    from datetime import datetime
    rid = rules.refresh_id("server", 7, "a" * 40, datetime(2026, 12, 5, 18, 15))
    request = {"repo": "server", "pr": 7, "action": "refresh", "head_sha": "a" * 40, "requested_by": "", "comments": [], "request_id": rid}
    assert rid == "server-7-refresh-aaaaaaaaaaaa-2612051815" == rules.request_id(request)
    assert rules.workflow_of(request) == "review.yml" and rules.REFRESH == ("refresh",)


def test_a_comment_joins_only_a_waiting_request_of_its_workflow_and_never_an_approve():
    requests = {}

    def add(id, action, head=HEADS[1]):
        rules.add_comment(requests, "server", 1, action, {"kind": "issue", "id": id, "thread": None, "by": "carol", "role": "author"}, "carol", head, pr.NOW)

    add(1, "reply")
    add(2, "review")
    add(3, "approve")
    add(4, "reply")
    add(5, "review")
    add(6, "approve")
    assert {rid: (r["action"], [c["id"] for c in r["comments"]]) for rid, r in requests.items()} == {
        "server-1-issue-1": ("reply", [1, 4]), "server-1-issue-2": ("review", [2, 5]),
        "server-1-issue-3": ("approve", [3]), "server-1-issue-6": ("approve", [6])}


def test_a_review_request_keeps_its_author_review_and_the_stronger_action_sets_it():
    requests = {}

    def add(id, action, author_review, login):
        rules.add_comment(requests, "server", 1, action, {"kind": "issue", "id": id, "thread": None, "by": login, "role": "x"}, login, HEADS[1], pr.NOW,
                          author_review)

    add(1, "review", True, "carol")
    add(2, "review", False, "alice")
    (request,) = requests.values()
    assert request["author_review"] is True and request["requested_by"] == "carol"
    add(3, "review_again", False, "alice")
    assert (request["action"], request["author_review"], request["requested_by"]) == ("review_again", False, "alice")
    add(4, "review", True, "carol")
    assert (request["action"], request["author_review"]) == ("review_again", False)


@pytest.mark.parametrize("request_, step", [
    (review_request(tries=0), "again"),
    (review_request(tries=1, queued_ago=HOUR), "again"),
    (review_request(tries=7, queued_ago=timedelta(hours=22, minutes=59)), "again"),
    (review_request(tries=7, queued_ago=timedelta(hours=23, minutes=1)), "give-up"),
    (review_request(tries=1, queued_ago=timedelta(hours=30)), "give-up"),
    (review_request(tries=0, queued_ago=timedelta(hours=30)), "again"),
    (review_request("approve", tries=1, queued_ago=HOUR), "again"),
    (review_request("review_again", tries=1, queued_ago=timedelta(hours=23, minutes=1)), "give-up"),
])
def test_an_incomplete_review_tries_again_at_once_then_hourly_until_a_day_after_it_was_queued_step(request_, step):
    assert pr.next_step(request_, {"attempt": 1, "outcome": "incomplete"}, "completed", pr.NOW) == step


@pytest.mark.parametrize("tries, queued_ago, step", [(0, timedelta(0), "again"), (0, timedelta(hours=30), "again"), (1, timedelta(0), "give-up"),
                                                     (1, HOUR, "give-up")])
@pytest.mark.parametrize("action", ["review", "review_again", "approve"])
@pytest.mark.parametrize("entry", [None, {"attempt": 1, "outcome": "posting"}])
def test_a_lost_review_run_is_started_once_more_like_a_lost_reply(action, entry, tries, queued_ago, step):
    # The spec's hourly rule is for `incomplete` only; a run with no usable entry gets one more start and then the fixed line
    request = review_request(action, tries=tries, queued_ago=queued_ago)
    assert pr.next_step(request, entry, "completed", pr.NOW) == step


@pytest.mark.parametrize("action, moved, step", [
    ("review", 0, "again"), ("review", 1, "again"), ("review", 2, "give-up"), ("review_again", 1, "again"), ("review_again", 2, "give-up"),
    ("approve", 0, "give-up"), ("approve", 1, "give-up"), ("recheck", 0, "again"), ("recheck", 2, "give-up")])
def test_a_moved_request_is_tried_again_unless_it_is_an_approve(action, moved, step):
    assert pr.next_step(review_request(action, moved=moved), {"attempt": 1, "outcome": "moved"}, "completed", pr.NOW) == step


def test_a_review_that_is_done_or_still_running_follows_the_same_rules_as_a_reply():
    request = review_request(tries=1, queued_ago=timedelta(hours=30))
    assert pr.next_step(request, {"attempt": 1, "outcome": "done"}, "completed", pr.NOW) == "end"
    assert pr.next_step(request, None, "in_progress", pr.NOW) == "wait"


@pytest.mark.parametrize("request_, last", [
    (review_request(tries=0), False), (review_request(tries=1, queued_ago=HOUR), False),
    (review_request(tries=1, queued_ago=timedelta(hours=22, minutes=59)), False),
    (review_request(tries=1, queued_ago=timedelta(hours=23, minutes=1)), True),
    (review_request(tries=0, queued_ago=timedelta(hours=30)), False),
    (review_request(moved=1), False), (review_request(moved=2), True), (review_request("review_again", moved=2), True),
    (review_request("approve"), False), (review_request("approve", moved=2), False), (review_request("approve", tries=1, queued_ago=HOUR), False),
    (review_request("approve", tries=1, queued_ago=timedelta(hours=23, minutes=1)), True),
    ({"action": "reply", "tries": 0, "moved": 2, "queued_at": pr.NOW.isoformat()}, False),
    ({"action": "recheck", "tries": 1, "moved": 0, "queued_at": pr.NOW.isoformat()}, True)])
def test_last_is_true_when_one_more_failure_would_give_up(request_, last):
    assert rules.is_last(request_, pr.NOW) is last
    if rules.workflow_of(request_) == "review.yml":
        # The same rule as next_step's: a failure now gives up exactly when this attempt is the last
        outcomes = ("incomplete",) if request_["action"] == "approve" else ("incomplete", "moved")
        steps = {pr.next_step(request_, {"attempt": 1, "outcome": o}, "completed", pr.NOW) for o in outcomes}
        assert ("give-up" in steps) is last


def test_a_retry_that_waits_for_its_hour_is_held():
    request = {"repo": "server", "pr": 1, "requested_by": "alice", "tries": 1, "moved": 0}
    assert not rules.held(request, [], pr.NOW, {"alice"})
    assert rules.held({**request, "retry_at": (pr.NOW + timedelta(minutes=1)).isoformat()}, [], pr.NOW, {"alice"})
    assert not rules.held({**request, "retry_at": pr.NOW.isoformat()}, [], pr.NOW, {"alice"})
    assert not rules.held({**request, "retry_at": (pr.NOW - timedelta(minutes=1)).isoformat()}, [], pr.NOW, {"alice"})


def test_run_of_and_list_runs_take_the_workflows_title_and_path(gh, monkeypatch):
    runs = [{"display_title": "Review server-1-issue-5 attempt 2", "status": "in_progress"}]
    assert pr.run_of("server-1-issue-5", 2, runs, "Review") == "in_progress"
    assert pr.run_of("server-1-issue-5", 2, runs, "Respond") is None and pr.run_of("server-1-issue-5", 2, runs) is None
    monkeypatch.setattr(pr, "api", gh.api)
    assert pr.list_runs("state", "review.yml") == []
    assert gh.calls == [f"{REVIEW_RUNS}?event=workflow_dispatch&per_page=100&page=1"]


@pytest.mark.parametrize("value, mode", [(None, "claude"), ("", "claude"), ("claude", "claude"), ("shadow", "shadow"), ("github", "github"),
                                         ("GitHub", "claude"), ("on", "claude")])
def test_reviews_by(monkeypatch, value, mode):
    if value is None:
        monkeypatch.delenv("REVIEWS_BY", raising=False)
    else:
        monkeypatch.setenv("REVIEWS_BY", value)
    assert pr.reviews_by() == mode


@pytest.mark.parametrize("value, mode", [(None, "off"), ("", "off"), ("shadow", "shadow"), ("github", "github"), ("GitHub", "off"),
                                         ("routine", "off"), ("claude", "off")])
def test_triage_by_values(monkeypatch, value, mode):
    if value is None:
        monkeypatch.delenv("TRIAGE_BY", raising=False)
    else:
        monkeypatch.setenv("TRIAGE_BY", value)
    assert pr.triage_by() == mode


@pytest.mark.parametrize("value, mode", [(None, "off"), ("", "off"), ("github", "github"), ("shadow", "off"), ("GitHub", "off"), ("on", "off")])
def test_dashboard_by_values(monkeypatch, value, mode):
    if value is None:
        monkeypatch.delenv("DASHBOARD_BY", raising=False)
    else:
        monkeypatch.setenv("DASHBOARD_BY", value)
    assert pr.dashboard_by() == mode


def test_a_reply_and_a_review_on_one_pr_start_two_requests(gh, monkeypatch):
    monkeypatch.setenv("REVIEWS_BY", "github")
    ask(gh, 5)
    ask(gh, 6, body="@Bot-MArley review")
    poll(gh, monkeypatch)
    assert {rid: (r["action"], r["status"]) for rid, r in gh.state["requests"].items()} == {
        "server-1-issue-5": ("reply", "started"), "server-1-issue-6": ("review", "started")}
    assert [d["request_id"] for d in gh.dispatched] == ["server-1-issue-5"] and gh.fired == []
    (sent_,) = gh.review_dispatched
    assert {k: v for k, v in sent_.items() if k != "request"} == {
        "repo": "server", "pr": "1", "action": "review", "request_id": "server-1-issue-6", "attempt": "1", "shadow": "false",
        "head_sha": "a" * 40, "last": "false"}
    assert sent_["request"]["comments"][0]["id"] == 6 and gh.state["requests"]["server-1-issue-6"]["author_review"] is True
    assert "author_review" not in gh.state["requests"]["server-1-issue-5"]
    assert len(gh.state["starts"]) == 2


def test_review_again_takes_over_a_waiting_review(gh, monkeypatch):
    monkeypatch.setenv("REVIEWS_BY", "github")
    ask(gh, 5, body="@Bot-MArley review", login="alice")
    ask(gh, 6, body="@Bot-MArley review again", login="bob")
    poll(gh, monkeypatch)
    (rid, request), = gh.state["requests"].items()
    assert rid == "server-1-issue-5" and (request["action"], request["requested_by"], request["author_review"]) == ("review_again", "bob", False)
    assert [c["id"] for c in request["comments"]] == [5, 6]
    assert [(d["action"], d["last"]) for d in gh.review_dispatched] == [("review_again", "false")] and gh.fired == []


def test_an_approve_is_never_merged(gh, monkeypatch):
    monkeypatch.setenv("REVIEWS_BY", "github")
    gh.admin("carol")
    ask(gh, 5, body="@Bot-MArley approve")
    ask(gh, 6, body="@Bot-MArley review")
    ask(gh, 7, body="@Bot-MArley approve")
    poll(gh, monkeypatch)
    assert {rid: r["action"] for rid, r in gh.state["requests"].items()} == {
        "server-1-issue-5": "approve", "server-1-issue-6": "review", "server-1-issue-7": "approve"}
    assert sorted((d["request_id"], d["last"]) for d in gh.review_dispatched) == [
        ("server-1-issue-5", "false"), ("server-1-issue-6", "false"), ("server-1-issue-7", "false")]
    assert gh.fired == [] and all("author_review" not in r for r in gh.state["requests"].values() if r["action"] == "approve")


def test_an_incomplete_review_tries_again_at_once_then_hourly_for_24_hours(gh, monkeypatch):
    rid = review_started(gh, monkeypatch)
    start, times = gh.now, [gh.now]
    for _ in range(200):
        if rid not in gh.state["requests"]:
            break
        if gh.state["requests"][rid]["status"] == "started":
            gh.end_run(rid, "incomplete", None)
        poll(gh, monkeypatch, minutes=10)
        times += [gh.now] * (len(gh.review_dispatched) - len(times))
    assert rid not in gh.state["requests"]
    assert [d["attempt"] for d in gh.review_dispatched] == [str(n) for n in range(1, 23)]
    assert [d["last"] for d in gh.review_dispatched] == ["false"] * 21 + ["true"]
    # The second run follows the first at once, each later one an hour after the failure of the one before
    assert times[1] - times[0] == timedelta(minutes=10)
    assert all(timedelta(hours=1) <= later - earlier < timedelta(hours=2) for earlier, later in zip(times[1:], times[2:]))
    assert times[-1] - start < timedelta(hours=24)
    assert gh.posted == [] and gh.discord == [f"{UNFINISHED} https://github.com/music-assistant/server/pull/1#issuecomment-5"]


def test_a_review_that_fails_waits_an_hour_before_its_third_run(gh, monkeypatch):
    rid = review_started(gh, monkeypatch)
    gh.end_run(rid, "incomplete", None)
    poll(gh, monkeypatch, minutes=1)
    assert [d["attempt"] for d in gh.review_dispatched] == ["1", "2"] and "retry_at" not in gh.state["requests"][rid]
    gh.end_run(rid, "incomplete", None)
    poll(gh, monkeypatch, minutes=1)
    failed = gh.now
    assert gh.state["requests"][rid]["status"] == "pending" and gh.state["requests"][rid]["retry_at"] == (failed + HOUR).isoformat()
    poll(gh, monkeypatch, minutes=59)
    assert len(gh.review_dispatched) == 2
    poll(gh, monkeypatch, minutes=1)
    assert [d["attempt"] for d in gh.review_dispatched] == ["1", "2", "3"] and "retry_at" not in gh.state["requests"][rid]


def test_an_approve_that_moved_gives_up_with_its_line(gh, monkeypatch):
    gh.admin("carol")
    monkeypatch.setenv("REVIEWS_BY", "github")
    ask(gh, 5, body="@Bot-MArley approve")
    poll(gh, monkeypatch)
    rid = "server-1-issue-5"
    assert [(d["action"], d["last"]) for d in gh.review_dispatched] == [("approve", "false")]
    gh.prs["server#1"]["head"] = {"sha": "b" * 40}
    gh.end_run(rid, "moved", None)
    poll(gh, monkeypatch, minutes=1)
    assert len(gh.review_dispatched) == 1 and gh.state["requests"] == {}
    assert lines(gh)[-1] == APPROVE_MOVED and gh.posted[-1][1]["body"].endswith("<!-- marley issue-5 - moved -->")
    assert gh.discord == []  # an ordinary push: the PR's line is the whole answer


def test_a_moved_review_is_retried_with_the_new_head_and_given_up_after_three_runs(gh, monkeypatch):
    rid = review_started(gh, monkeypatch)
    for head in "bcd":
        gh.prs["server#1"]["head"] = {"sha": head * 40}
        gh.end_run(rid, "moved", None)
        poll(gh, monkeypatch, minutes=1)
    assert [(d["attempt"], d["head_sha"][0], d["request"]["head_sha"][0], d["last"]) for d in gh.review_dispatched] == [
        ("1", "a", "a", "false"), ("2", "b", "b", "false"), ("3", "c", "c", "true")]
    assert lines(gh)[-1] == MOVED and gh.state["requests"] == {} and len(gh.discord) == 1


def test_a_live_review_dispatch_carries_shadow_false_and_the_head(gh, monkeypatch):
    rid = review_started(gh, monkeypatch, "review again")
    gh.prs["server#1"]["head"] = {"sha": "e" * 40}
    gh.end_run(rid, "moved", None)
    poll(gh, monkeypatch, minutes=1)
    assert [(d["shadow"], d["head_sha"], d["last"], d["attempt"], d["action"]) for d in gh.review_dispatched] == [
        ("false", "a" * 40, "false", "1", "review_again"), ("false", "e" * 40, "false", "2", "review_again")]
    assert gh.review_dispatched[1]["request"]["head_sha"] == "e" * 40
    assert not any(c.startswith("POST") and "respond.yml" in c for c in gh.calls) and gh.dispatched == []


def test_shadow_still_wakes_the_routine_and_dispatches_a_shadow_review(gh, monkeypatch):
    monkeypatch.setenv("REVIEWS_BY", "shadow")
    ask(gh, 5, body="@Bot-MArley review", login="alice")
    poll(gh, monkeypatch)
    assert [f["action"] for f in gh.fired] == ["review"] and gh.state["requests"] == {} and gh.review_runs == []
    (sent_,) = gh.review_dispatched
    assert (sent_["shadow"], sent_["last"], sent_["attempt"], sent_["head_sha"]) == ("true", "true", "1", "a" * 40)


def test_unset_reviews_by_wakes_only_the_routine(gh, monkeypatch):
    gh.admin("carol")
    ask(gh, 5, body="@Bot-MArley review", login="alice")
    ask(gh, 6, body="@Bot-MArley approve")
    poll(gh, monkeypatch)
    (woken,) = gh.fired  # one wake-up for the PR, with the stronger action
    assert woken["action"] == "review" and [c["id"] for c in woken["comments"]] == [5, 6]
    assert gh.state["requests"] == {} and gh.review_dispatched == []
    assert not any("review.yml" in c for c in gh.calls)


def test_an_authors_review_counts_as_done_only_when_complete(gh, monkeypatch):
    rid = review_started(gh, monkeypatch, login="carol")
    assert gh.state["requests"][rid]["author_review"] is True
    gh.end_run(rid, "incomplete", None)
    poll(gh, monkeypatch, minutes=1)
    assert gh.state["author_reviews"] == []
    gh.end_run(rid, "done", None)
    poll(gh, monkeypatch, minutes=1)
    assert gh.state["requests"] == {} and gh.state["author_reviews"] == [{"key": "server#1", "head_sha": "a" * 40, "time": gh.now.isoformat()}]
    ask(gh, 6, body="@Bot-MArley review", login="carol")
    poll(gh, monkeypatch, minutes=1)
    assert gh.state["requests"] == {} and len(gh.review_dispatched) == 2 and "already been reviewed" in lines(gh)[-1]


def test_a_maintainers_review_is_not_an_authors_review(gh, monkeypatch):
    rid = review_started(gh, monkeypatch)
    gh.end_run(rid, "done", None)
    poll(gh, monkeypatch, minutes=1)
    assert gh.state["requests"] == {} and gh.state["author_reviews"] == []


def test_a_review_that_ends_with_no_answer_or_failed_adds_no_author_review(gh, monkeypatch):
    rid = review_started(gh, monkeypatch, login="carol")
    gh.end_run(rid, "failed", None)
    poll(gh, monkeypatch, minutes=1)
    assert gh.state["requests"] == {} and gh.state["author_reviews"] == []


def test_requests_of_a_workflow_that_isnt_live_are_handed_to_the_routine(gh, monkeypatch):
    hold_back(gh)
    monkeypatch.setenv("REVIEWS_BY", "github")
    ask(gh, 5)
    ask(gh, 6, body="@Bot-MArley review")
    poll(gh, monkeypatch)
    assert {r["action"]: r["status"] for r in gh.state["requests"].values()} == {"reply": "pending", "review": "pending"}
    monkeypatch.delenv("REVIEWS_BY")
    poll(gh, monkeypatch, minutes=1)
    assert [r["action"] for r in gh.state["requests"].values()] == ["reply"] and gh.state["pending"] == {}
    assert [(f["action"], [c["id"] for c in f["comments"]]) for f in gh.fired] == [("review", [6])]
    assert gh.state["author_reviews"] == [{"key": "server#1", "head_sha": "a" * 40, "time": gh.now.isoformat()}]


def test_with_only_reviews_live_replies_go_to_the_routine_and_reviews_start(gh, monkeypatch):
    monkeypatch.setenv("REVIEWS_BY", "github")
    ask(gh, 5)
    ask(gh, 6, body="@Bot-MArley review")
    poll(gh, monkeypatch, "claude")
    assert [f["action"] for f in gh.fired] == ["reply"] and gh.dispatched == []
    assert [d["request_id"] for d in gh.review_dispatched] == ["server-1-issue-6"]
    assert {r["action"] for r in gh.state["requests"].values()} == {"review"}
    gh.end_run("server-1-issue-6", "done", None)
    poll(gh, monkeypatch, "claude", minutes=1)
    assert gh.state["requests"] == {} and gh.state["author_reviews"] != []


def test_the_runs_of_both_workflows_are_listed_once_each(gh, monkeypatch):
    monkeypatch.setenv("REVIEWS_BY", "github")
    ask(gh, 5)
    ask(gh, 6, body="@Bot-MArley review")
    poll(gh, monkeypatch)
    gh.calls.clear()
    poll(gh, monkeypatch, minutes=1)
    assert [c.split("?")[0] for c in gh.calls if "/runs" in c] == [RUNS, REVIEW_RUNS]


def approve_moved(gh):
    """Nothing was dispatched on the new head, and the PR got the one line."""
    assert all(d["head_sha"] == "a" * 40 for d in gh.review_dispatched)
    assert [line for line in lines(gh) if line == APPROVE_MOVED] == [APPROVE_MOVED] and gh.state["requests"] == {}
    assert not any(UNFINISHED in text for text in gh.discord)


@pytest.mark.parametrize("how", ["held", "refused"])
def test_an_approve_that_waits_before_its_first_start_is_not_carried_to_a_new_head(gh, monkeypatch, how):
    gh.admin("carol")
    monkeypatch.setenv("REVIEWS_BY", "github")
    if how == "held":
        monkeypatch.setattr(rules, "MAX_STARTS_PER_HOUR", 0)
    else:
        gh.refused[REVIEW_DISPATCH] = 500
    ask(gh, 5, body="@Bot-MArley approve")
    poll(gh, monkeypatch)
    assert [d["head_sha"] for d in gh.review_dispatched] == []
    gh.refused.clear()
    gh.prs["server#1"]["head"] = {"sha": "b" * 40}
    monkeypatch.setattr(rules, "MAX_STARTS_PER_HOUR", 60)
    poll(gh, monkeypatch, minutes=1)
    assert gh.review_dispatched == []
    approve_moved(gh)
    assert gh.posted[-1][1]["body"].endswith("<!-- marley issue-5 - moved -->")


def test_an_incomplete_approve_is_not_retried_on_a_new_head(gh, monkeypatch):
    gh.admin("carol")
    monkeypatch.setenv("REVIEWS_BY", "github")
    ask(gh, 5, body="@Bot-MArley approve")
    poll(gh, monkeypatch)
    gh.end_run("server-1-issue-5", "incomplete", None)
    gh.prs["server#1"]["head"] = {"sha": "b" * 40}
    poll(gh, monkeypatch, minutes=1)
    assert [d["attempt"] for d in gh.review_dispatched] == ["1"]
    approve_moved(gh)
    poll(gh, monkeypatch, minutes=5)
    approve_moved(gh)


def test_an_incomplete_approve_on_its_head_is_retried_and_an_approves_first_run_is_not_last(gh, monkeypatch):
    gh.admin("carol")
    monkeypatch.setenv("REVIEWS_BY", "github")
    ask(gh, 5, body="@Bot-MArley approve")
    poll(gh, monkeypatch)
    gh.end_run("server-1-issue-5", "incomplete", None)
    poll(gh, monkeypatch, minutes=1)
    assert [(d["attempt"], d["last"], d["head_sha"][0]) for d in gh.review_dispatched] == [("1", "false", "a"), ("2", "false", "a")]


# --- the health of the review legs -----------------------------------------------------------------

LEG_OUT = "Bot-MArley's {leg} reviews are failing: the last two reviews on different PRs got no result. Reviews post without it, and nothing is approved."
COPILOT_DOWN = "Copilot looks down: no leg got a result on the last two reviews."


def leg_entry(grok="ok", sage="ok", claude="ok", judge="ok", posted=(), outcome="done"):
    return {"request_id": "server-1-issue-5", "attempt": 1, "outcome": outcome, "legs": {"grok": grok, "sage": sage, "claude": claude},
            "judge": judge, "posted": list(posted)}


def legs_of(health, number, entry, minutes=0, action="review", **more):
    """What note_legs says about the first run of a review request on a PR of server."""
    request = review_request(action, pr=number, **more)
    return rules.note_legs(health, request, entry, pr.NOW + timedelta(minutes=minutes))


def test_two_failed_first_attempts_on_different_prs_put_a_leg_out():
    health = {}
    assert legs_of(health, 1, leg_entry(sage="timeout")) == []
    assert legs_of(health, 2, leg_entry(sage="no-json"), minutes=3) == [(rules.LEG_OUT[0].format(leg="sage"), rules.LEG_OUT[1])]
    assert health["legs"]["sage"]["out_since"] == (pr.NOW + timedelta(minutes=3)).isoformat()
    assert health["legs"]["grok"]["failed"] == [] and health["legs"]["claude"]["out_since"] is None
    assert legs_of(health, 3, leg_entry(sage="exit"), minutes=4) == []  # told once


@pytest.mark.parametrize("status", ["timeout", "exit", "no-json", "bad-shape", "crash", "no-run", "failed"])
def test_every_status_but_ok_is_a_failure(status):
    health = {}
    legs_of(health, 1, leg_entry(grok=status))
    assert legs_of(health, 2, leg_entry(grok=status)) == [(rules.LEG_OUT[0].format(leg="grok"), rules.LEG_OUT[1])]


def test_the_same_pr_twice_doesnt():
    health = {}
    for _ in range(3):
        assert legs_of(health, 1, leg_entry(claude="timeout")) == []
    assert health["legs"]["claude"]["out_since"] is None


def test_an_ok_between_two_failures_means_no_leg_is_out():
    health = {}
    legs_of(health, 1, leg_entry(grok="exit"))
    legs_of(health, 2, leg_entry())
    assert legs_of(health, 3, leg_entry(grok="exit")) == []


def test_a_forced_out_leg_never_counts():
    health = {}
    for number in range(1, 5):
        assert legs_of(health, number, leg_entry(grok="forced-out")) == []
    assert "grok" not in health.get("legs", {})
    # nor does it come between two failures, or bring a leg back
    legs_of(health, 5, leg_entry(grok="exit"))
    legs_of(health, 6, leg_entry(grok="forced-out"))
    assert legs_of(health, 7, leg_entry(grok="exit")) == [(rules.LEG_OUT[0].format(leg="grok"), rules.LEG_OUT[1])]
    for number in (8, 9, 10):
        assert legs_of(health, number, leg_entry(grok="forced-out")) == []
    assert health["legs"]["grok"]["out_since"] and health["legs"]["grok"]["ok"] == []


def test_a_reused_leg_never_counts():
    health = {}
    legs_of(health, 1, leg_entry(grok="exit"))
    # A reused ok comes from an earlier run: it doesn't come between two failures, or bring a leg back
    assert legs_of(health, 2, {**leg_entry(), "reused": ["grok"]}) == []
    assert legs_of(health, 3, leg_entry(grok="exit")) == [(rules.LEG_OUT[0].format(leg="grok"), rules.LEG_OUT[1])]
    for number in (4, 5, 6):
        assert legs_of(health, number, {**leg_entry(), "reused": ["grok"]}) == []
    assert health["legs"]["grok"]["out_since"] and health["legs"]["grok"]["ok"] == []


def test_back_says_how_long_and_how_many_heads():
    health = {}
    legs_of(health, 1, leg_entry(sage="exit"))
    legs_of(health, 2, leg_entry(sage="exit"), minutes=10)
    legs_of(health, 3, leg_entry(sage="timeout"), minutes=20)
    legs_of(health, 3, leg_entry(sage="timeout"), minutes=21)  # the same PR is one head
    assert legs_of(health, 4, leg_entry(), minutes=30) == []
    assert legs_of(health, 4, leg_entry(), minutes=31) == []  # two different PRs
    assert legs_of(health, 5, leg_entry(), minutes=40) == [(rules.LEG_BACK[0].format(leg="sage"), "(out for 30 minutes; 3 heads lack it).")]
    assert health["legs"]["sage"] == {"failed": [], "out_since": None, "ok": [], "lacking": []}


def test_three_legs_out_is_one_copilot_message():
    health = {}
    assert legs_of(health, 1, leg_entry("exit", "exit", "exit")) == []
    assert legs_of(health, 2, leg_entry("exit", "exit", "exit")) == [rules.COPILOT_DOWN]
    assert rules.COPILOT_DOWN == (COPILOT_DOWN.split(":")[0] + ":", COPILOT_DOWN.split(": ", 1)[1])
    assert all(health["legs"][leg]["out_since"] for leg in ("grok", "sage", "claude"))
    assert legs_of(health, 3, leg_entry("exit", "exit", "exit")) == []
    # two out at once are two messages
    health = {}
    legs_of(health, 1, leg_entry("exit", "exit"))
    assert len(legs_of(health, 2, leg_entry("exit", "exit"))) == 2


def test_the_third_leg_going_out_later_is_its_own_message():
    health = {}
    legs_of(health, 1, leg_entry("exit", "exit"))
    assert len(legs_of(health, 2, leg_entry("exit", "exit"))) == 2
    legs_of(health, 3, leg_entry("exit", "exit", "exit"))
    assert legs_of(health, 4, leg_entry("exit", "exit", "exit")) == [(rules.LEG_OUT[0].format(leg="claude"), rules.LEG_OUT[1])]


@pytest.mark.parametrize("entry, request_more", [
    (None, {}), ({"attempt": 1, "outcome": "done"}, {}), ({**leg_entry(sage="exit"), "attempt": 2}, {}),
    ({**leg_entry(sage="exit"), "legs": "exit"}, {}), ({**leg_entry(sage="exit"), "outcome": None}, {}),
    (leg_entry(sage="exit"), {"tries": 1}), (leg_entry(sage="exit"), {"moved": 1})])
def test_what_says_nothing_about_the_legs(entry, request_more):
    health = {}
    for number in (1, 2, 3):
        assert legs_of(health, number, entry, **request_more) == []
    assert health.get("legs", {}).get("sage", {}).get("out_since") is None


def test_only_review_requests_count_in_the_poll(gh, monkeypatch):
    # a respond.yml entry has no legs, and its writer status doesn't touch them
    ended(gh, monkeypatch, 11, 1, "incomplete", "exit")
    ended(gh, monkeypatch, 21, 2, "failed", "exit")
    assert gh.discord == [OUT] and "legs" not in gh.state["health"]


def test_an_old_state_without_the_new_keys_still_loads(gh, monkeypatch):
    gh.state["health"] = {"writer": {"failed": [], "out_since": None, "ok": []}}
    leg_ended(gh, monkeypatch, 11, 1, sage="exit")
    assert gh.state["health"]["writer"] == {"failed": [], "out_since": None, "ok": []}
    assert gh.state["health"]["legs"]["sage"]["failed"] == ["server#1"]
    gh.state["health"] = {"legs": {"sage": {"failed": ["server#1"]}}}
    leg_ended(gh, monkeypatch, 21, 2, sage="exit")
    assert gh.discord == [LEG_OUT.format(leg="sage")]


def leg_ended(gh, monkeypatch, id, number, outcome="done", **entry):
    """A review request of a PR whose first run ends with these legs."""
    rid = review_started(gh, monkeypatch, "review", id, number)
    gh.end_run(rid, outcome)
    gh.responses[f"server-{number}"][-1].update({k: v for k, v in leg_entry(**entry).items() if k not in ("request_id", "attempt", "outcome")})
    poll(gh, monkeypatch, minutes=5)


def test_a_leg_out_and_back_is_told_through_the_poll(gh, monkeypatch):
    leg_ended(gh, monkeypatch, 11, 1, sage="exit")
    assert gh.discord == []
    leg_ended(gh, monkeypatch, 21, 2, sage="timeout")
    assert gh.discord == [LEG_OUT.format(leg="sage")]
    gh.later(20)
    leg_ended(gh, monkeypatch, 31, 3)
    leg_ended(gh, monkeypatch, 41, 4)
    assert gh.discord[1:] == ["Bot-MArley's sage reviews work again (out for 30 minutes; 2 heads lack it)."]


def test_posted_without_is_sent_at_most_hourly():
    health = {}
    entry = leg_entry(claude="exit", posted=["https://github.com/music-assistant/server/pull/1#r1"])
    assert rules.note_posted_without(health, review_request(pr=1), entry) is True
    assert rules.note_posted_without(health, review_request(pr=1), entry) is True
    assert rules.note_posted_without(health, review_request(pr=2), entry) is True
    text = "Bot-MArley posted a review without Claude (exited with an error)"
    assert rules.due_posted_without(health, pr.NOW) == [(text, "server#1"), (text, "server#2")]  # no PR twice
    assert rules.due_posted_without(health, pr.NOW) == []
    rules.note_posted_without(health, review_request(pr=3), entry)
    assert rules.due_posted_without(health, pr.NOW + timedelta(minutes=59)) == []
    assert rules.due_posted_without(health, pr.NOW + HOUR) == [(text, "server#3")]
    assert health["posted_without_at"] == (pr.NOW + HOUR).isoformat() and health["posted_without"] == {}


def test_posted_without_kept_as_a_list_by_an_older_poll_is_still_told():
    health = {"posted_without": ["server#1"]}
    rules.note_posted_without(health, review_request(pr=2), leg_entry(sage="timeout", posted=["u"]))
    assert rules.due_posted_without(health, pr.NOW) == [("Bot-MArley posted a review without every leg", "server#1"),
                                                        ("Bot-MArley posted a review without Sage (timed out)", "server#2")]
    assert rules.due_posted_without({"posted_without": ["server#3"]}, pr.NOW) == [("Bot-MArley posted a review without every leg", "server#3")]


@pytest.mark.parametrize("action, entry, text", [
    ("review", leg_entry(sage="timeout", posted=["u"]), "Bot-MArley posted a review without Sage (timed out)"),
    ("review", {**leg_entry(sage="timeout", posted=["u"]), "approval_held": True},
     "Bot-MArley posted a review without Sage (timed out), and couldn't approve because of it"),
    ("review", {**leg_entry(sage="timeout", posted=["u"]), "approval_held": False}, "Bot-MArley posted a review without Sage (timed out)"),
    ("review_again", {**leg_entry(grok="crash", claude="no-json", posted=["u"]), "errors": {"grok": "OSError"}},
     "Bot-MArley posted a review without Grok (crashed: OSError) and Claude (gave no answer)"),
    ("review", {**leg_entry(grok="crash", posted=["u"]), "errors": {"grok": "not a name!"}}, "Bot-MArley posted a review without Grok (crashed)"),
    ("review", leg_entry("forced-out", "bad-shape", "odd", posted=["u"]),
     "Bot-MArley posted a review without Grok (was forced out), Sage (gave an answer of the wrong shape) and Claude (failed)"),
    ("review", {**leg_entry(judge="crash", posted=["u"]), "errors": {"judge": "TimeoutError"}},
     "Bot-MArley couldn't finish a review: the judge crashed: TimeoutError"),
    ("review", leg_entry(sage="failed", judge="timeout", posted=["u"]),
     "Bot-MArley couldn't finish a review: the judge timed out, and it ran without Sage (had no project standards)"),
    ("review", {**leg_entry(grok="exit", posted=["u"]), "errors": {"grok": "rate-limited"}},
     "Bot-MArley posted a review without Grok (exited with an error: rate-limited)"),
    ("review", {**leg_entry(grok="exit", posted=["u"]), "errors": {"grok": "unknown"}}, "Bot-MArley posted a review without Grok (exited with an error)"),
    ("review", {**leg_entry(grok="exit", posted=["u"]), "errors": {"grok": "Rate Limited!"}}, "Bot-MArley posted a review without Grok (exited with an error)"),
    ("review", {**leg_entry(grok="timeout", posted=["u"]), "errors": {"grok": "rate-limited"}}, "Bot-MArley posted a review without Grok (timed out)"),
    ("approve", leg_entry(claude="timeout"), "Bot-MArley couldn't approve without Claude (timed out)")])
def test_posted_without_says_which_part_failed_why_and_what_came_of_it(action, entry, text):
    health = {}
    assert rules.note_posted_without(health, review_request(action), entry) is True
    assert rules.due_posted_without(health, pr.NOW) == [(text, "server#1")]


@pytest.mark.parametrize("action, entry, counts", [
    ("review", leg_entry(sage="exit", posted=["u"]), True),
    ("review", leg_entry(grok="forced-out", posted=["u"]), True),
    ("review", leg_entry(judge="forced-out", posted=["u"]), True),
    ("review", leg_entry(judge="crash", posted=["u"]), True),
    ("approve", leg_entry(claude="timeout"), True),
    ("review", leg_entry(posted=["u"]), False),
    ("review", leg_entry(sage="exit"), False),
    ("approve", leg_entry(posted=["u"]), False),
    ("review", {**leg_entry(sage="exit", posted=["u"]), "outcome": None}, False),
    ("review", {**leg_entry(sage="exit", posted=["u"]), "attempt": 2}, False)])
def test_what_posted_without_a_leg_counts(action, entry, counts):
    assert rules.note_posted_without({}, review_request(action), entry) is counts


def test_posted_without_is_told_through_the_poll_with_pr_urls(gh, monkeypatch):
    base = "https://github.com/music-assistant/server/pull"
    leg_ended(gh, monkeypatch, 11, 1, sage="exit", posted=[f"{base}/1#r1"])
    leg_ended(gh, monkeypatch, 21, 2, claude="exit", posted=["x"])
    leg_ended(gh, monkeypatch, 31, 3, sage="exit", posted=["x"])
    leg_ended(gh, monkeypatch, 41, 4)
    sage = "Bot-MArley posted a review without Sage (exited with an error):"
    assert gh.discord == [f"{sage} {base}/1"]  # the first, at the poll after it
    gh.later(60)
    poll(gh, monkeypatch, minutes=1)
    assert gh.discord[1:] == [f"Bot-MArley posted a review without Claude (exited with an error): {base}/2", f"{sage} {base}/3"]
    poll(gh, monkeypatch, minutes=5)
    assert len(gh.discord) == 3


def test_alarms_parse_no_mentions(monkeypatch):
    sent_ = []
    monkeypatch.setenv("ALARM_WEBHOOK_URL", "https://example.invalid/hook")
    monkeypatch.setattr(pr.urllib.request, "urlopen", lambda req, timeout: sent_.append(json.loads(req.data)) or io.BytesIO())
    health = {}
    messages = legs_of(health, 1, leg_entry("exit", "exit", "exit")) + legs_of(health, 2, leg_entry("exit", "exit", "exit"))
    legs_of(health, 3, leg_entry(sage="exit"))
    messages += [(rules.LEG_BACK[0].format(leg="sage"), rules.LEG_BACK[1].format(minutes=5, heads=2))]
    for intro, item in messages:
        assert pr.notify_list(intro, [item]) is True
    assert pr.notify_list(rules.POSTED_WITHOUT.format(parts="Sage (timed out)") + ":", ["https://github.com/music-assistant/server/pull/1"]) is True
    assert len(sent_) == len(messages) + 1
    assert all(body["allowed_mentions"] == {"parse": []} for body in sent_)
    assert not any("@" in body["content"] for body in sent_)


# --- the legs' health from the push attempts the gate followed ------------------------------------

def push_request(number, head="a" * 40, tries=0, moved=0):
    return {"repo": "server", "pr": number, "action": "push", "head_sha": head, "requested_by": "", "comments": [], "status": "started",
            "attempt": 1, "queued_at": pr.NOW.isoformat(), "started_at": pr.NOW.isoformat(), "moved": moved, "tries": tries}


def push_attempt(number, minutes=0, tries=0, moved=0, **entry):
    """A push attempt as the gate keeps it: the request as it ran, the fields of its entry, and when the gate followed it."""
    request = push_request(number, tries=tries, moved=moved)
    return {"request": request, "entry": {k: v for k, v in leg_entry(**entry).items() if k != "request_id"},
            "time": (pr.NOW + timedelta(minutes=minutes)).isoformat()}


def follow(health, attempts, minutes=0):
    return pr.follow_pushes(health, attempts, pr.NOW + timedelta(minutes=minutes))


def test_the_first_poll_counts_no_old_pushes():
    health = {}
    old = [push_attempt(1, -30, sage="exit"), push_attempt(2, -20, sage="exit")]
    assert follow(health, old) == []
    assert health["pushes_seen"] == pr.NOW.isoformat()
    assert "legs" not in health
    assert follow(health, old) == []  # still counts none of them
    assert "legs" not in health


def test_a_failed_push_and_a_failed_request_on_different_prs_put_a_leg_out():
    health = {}
    follow(health, [])
    legs_of(health, 1, leg_entry(sage="exit"))  # a review request on server#1
    assert follow(health, [push_attempt(2, 1, sage="timeout")], minutes=2) == [(rules.LEG_OUT[0].format(leg="sage"), rules.LEG_OUT[1])]
    assert health["legs"]["sage"]["out_since"]


def test_a_push_retry_changes_nothing():
    health = {}
    follow(health, [])
    attempts = [push_attempt(1, 1, tries=1, sage="exit", posted=["u"]), push_attempt(2, 2, tries=1, sage="exit", posted=["u"]),
                push_attempt(3, 3, moved=1, sage="exit", posted=["u"])]
    assert follow(health, attempts, minutes=5) == []
    assert "legs" not in health  # as for a review request's retry; what it posted without is still told, as a request's is
    assert sorted(health["posted_without"]) == ["server#1", "server#2", "server#3"]


def test_a_lost_attempt_says_nothing():
    health = {}
    follow(health, [])
    lost = [dict(push_attempt(n, n), entry=None) for n in (1, 2)]
    assert follow(health, lost, minutes=3) == [] and "legs" not in health and health["pushes_seen"] == lost[1]["time"]


def test_an_attempt_already_counted_is_not_counted_twice():
    health = {}
    follow(health, [])
    first, second = push_attempt(1, 1, sage="exit"), push_attempt(2, 2, sage="exit")
    assert follow(health, [first], minutes=3) == []
    assert follow(health, [first, second], minutes=3) == [(rules.LEG_OUT[0].format(leg="sage"), rules.LEG_OUT[1])]
    assert health["pushes_seen"] == second["time"]
    assert follow(health, [first, second], minutes=4) == []
    assert health["legs"]["sage"]["failed"] == ["server#1", "server#2"]


def test_pushes_are_counted_in_time_order():
    health = {}
    follow(health, [])
    follow(health, [push_attempt(2, 2, sage="exit"), push_attempt(1, 1, sage="exit")], minutes=3)
    assert health["legs"]["sage"]["failed"] == ["server#1", "server#2"]


def test_a_push_posted_without_a_leg_joins_the_hourly_message():
    health = {}
    follow(health, [])
    follow(health, [push_attempt(4, 1, claude="exit", posted=["u"])], minutes=2)
    assert rules.due_posted_without(health, pr.NOW + timedelta(minutes=3)) == [("Bot-MArley posted a review without Claude (exited with an error)", "server#4")]


def test_an_attempt_that_cant_be_counted_keeps_pushes_seen_before_its_group():
    health = {}
    follow(health, [])
    a, b, c = push_attempt(1, 1, sage="exit"), push_attempt(2, 2, sage="exit"), push_attempt(3, 2, sage="exit")
    del b["request"]["repo"]
    with pytest.raises(KeyError):
        follow(health, [a, b, c], minutes=3)
    assert health["pushes_seen"] == a["time"]


def gate_with(gh, *attempts):
    gh.gate, gh.gate_sha = {"attempts": list(attempts)}, "g1"


def pushes_on(monkeypatch):
    monkeypatch.setenv("PUSHES_BY", "github")
    monkeypatch.setenv("REVIEWS_BY", "github")


@pytest.mark.parametrize("pushes, reviews", [(None, "github"), ("github", "claude"), ("shadow", "github"), ("github", None)])
def test_with_the_switch_off_gate_json_is_not_read(gh, monkeypatch, pushes, reviews):
    for name, value in (("PUSHES_BY", pushes), ("REVIEWS_BY", reviews)):
        if value is None:
            monkeypatch.delenv(name, raising=False)
        else:
            monkeypatch.setenv(name, value)
    gh.state["health"] = {"pushes_seen": pr.NOW.isoformat()}
    gate_with(gh, push_attempt(1, 1, sage="exit"), push_attempt(2, 2, sage="exit"))
    gh.run(monkeypatch)
    assert not [c for c in gh.calls if "gate.json" in c]
    assert gh.state["health"]["pushes_seen"] == pr.NOW.isoformat() and "legs" not in gh.state["health"]


def test_a_missing_gate_json_is_a_log_line_and_nothing_else(gh, monkeypatch, capsys):
    pushes_on(monkeypatch)
    poll(gh, monkeypatch)
    assert gh.discord == [] and "pushes_seen" not in gh.state["health"]
    assert "no gate.json on gate-state yet" in capsys.readouterr().out


def test_a_gate_json_that_cant_be_read_does_not_stop_the_poll(gh, monkeypatch, capsys):
    gh.gate, gh.gate_sha = "not a gate", "g1"
    pushes_on(monkeypatch)
    poll(gh, monkeypatch)
    assert "couldn't" in capsys.readouterr().out and gh.state["last_seen"] == pr.NOW.isoformat()
    gh.broken.add("GET repos/music-assistant/pr-triage/contents/gate.json")
    gh.gate = {"attempts": []}
    poll(gh, monkeypatch, minutes=5)
    assert gh.discord == []


def test_a_push_and_a_request_that_failed_send_one_message_through_the_poll(gh, monkeypatch):
    gate_with(gh)
    pushes_on(monkeypatch)
    poll(gh, monkeypatch)
    assert gh.state["health"]["pushes_seen"] == pr.NOW.isoformat()
    leg_ended(gh, monkeypatch, 11, 1, sage="exit")
    attempt = push_attempt(2, 8, sage="exit")
    gh.gate["attempts"].append(attempt)
    poll(gh, monkeypatch, minutes=5)
    assert gh.discord == [LEG_OUT.format(leg="sage")]
    poll(gh, monkeypatch, minutes=5)
    assert gh.discord == [LEG_OUT.format(leg="sage")]  # told once
    assert gh.state["health"]["pushes_seen"] == attempt["time"]


# ---- approve and merge in frontend and models (rulings U3, U4) ----

def other_repo_pr(gh, repo, author="carol", base="main"):
    """repo#1 by author into base, on head a…a."""
    gh.prs[f"{repo}#1"] = {"number": 1, "state": "open", "user": {"login": author}, "merged_at": None, "head": {"sha": "a" * 40},
                           "base": {"ref": base}}


def command(gh, repo, body, login):
    gh.add(comment(5, repo, 1, body, login=login))


@pytest.mark.parametrize("repo", ["frontend", "models"])
def test_approve_request_reads_the_prs_own_repo(gh, monkeypatch, repo):
    other_repo_pr(gh, repo)
    gh.admin("carol", repo)
    command(gh, repo, "@Bot-MArley approve", "carol")
    gh.run(monkeypatch)
    assert gh.state["approve_requests"][f"{repo}#1"]["by"] == "carol" and "Noted for aaaaaaa" in gh.posted[0][1]["body"]
    assert f"GET repos/music-assistant/{repo}/collaborators/carol/permission" in gh.calls


def test_a_server_admin_who_isnt_a_frontend_admin_cant_ask_for_an_approval(gh, monkeypatch):
    other_repo_pr(gh, "frontend")
    gh.admin("carol", "server")
    command(gh, "frontend", "@Bot-MArley approve", "carol")
    gh.run(monkeypatch)
    assert gh.state["approve_requests"] == {} and gh.posted == [] and gh.reactions == []


@pytest.mark.parametrize("repo, base", [("frontend", "dev"), ("models", "dev"), ("server", "main")])
def test_approve_only_works_into_the_repos_default_branch(gh, monkeypatch, repo, base):
    other_repo_pr(gh, repo, base=base)
    gh.admin("carol", repo)
    command(gh, repo, "@Bot-MArley approve", "carol")
    gh.run(monkeypatch)
    wanted = "dev" if repo == "server" else "main"
    assert gh.state["approve_requests"] == {}
    assert f"`approve` only works on your own {repo} PRs into {wanted}. On someone else's PR, approve it yourself." in gh.posted[0][1]["body"]


def test_approve_outside_server_frontend_and_models_is_refused(gh, monkeypatch):
    other_repo_pr(gh, "client")
    gh.admin("carol", "client")
    command(gh, "client", "@Bot-MArley approve", "carol")
    gh.run(monkeypatch)
    assert gh.state["approve_requests"] == {} and "`approve` only works on server, frontend and models PRs." in gh.posted[0][1]["body"]


@pytest.mark.parametrize("repo", ["frontend", "models"])
def test_team_merge_request_on_a_frontend_or_models_pr_is_recorded(gh, monkeypatch, repo):
    other_repo_pr(gh, repo, author="zed")
    command(gh, repo, "@Bot-MArley merge", "bob")
    gh.run(monkeypatch)
    assert gh.state["merge_requests"][f"{repo}#1"]["by"] == "bob"
    assert "Noted for aaaaaaa: I'll merge it once this commit is approved, by my review or another maintainer" in gh.posted[0][1]["body"]


@pytest.mark.parametrize("repo", ["frontend", "models"])
def test_an_admins_merge_request_on_their_own_pr_is_recorded(gh, monkeypatch, repo):
    other_repo_pr(gh, repo, author="carol")
    gh.admin("carol", repo)
    command(gh, repo, "@Bot-MArley merge", "carol")
    gh.run(monkeypatch)
    assert gh.state["merge_requests"][f"{repo}#1"]["by"] == "carol"


def test_non_team_non_admin_merge_request_refused_on_frontend(gh, monkeypatch):
    other_repo_pr(gh, "frontend", author="carol")
    gh.admin("carol", "server")
    command(gh, "frontend", "@Bot-MArley merge", "carol")
    gh.run(monkeypatch)
    assert gh.state["merge_requests"] == {}
    assert gh.posted[0][1]["body"].split("\n\n")[1] == (
        "@carol I can't merge this one: only a maintainer, or a repo admin on their own PR, can ask. A maintainer can merge it.")


def test_a_merge_request_from_someone_else_on_frontend_is_ignored(gh, monkeypatch):
    other_repo_pr(gh, "frontend", author="zed")
    command(gh, "frontend", "@Bot-MArley merge", "mallory")
    gh.run(monkeypatch)
    assert gh.state["merge_requests"] == {} and gh.posted == [] and gh.reactions == []


def test_a_merge_request_into_another_branch_than_main_is_refused_on_models(gh, monkeypatch):
    other_repo_pr(gh, "models", author="zed", base="dev")
    command(gh, "models", "@Bot-MArley merge", "bob")
    gh.run(monkeypatch)
    assert gh.state["merge_requests"] == {} and "I can't merge this one: it isn't a PR into main." in gh.posted[0][1]["body"]


def test_merge_outside_server_frontend_and_models_is_refused(gh, monkeypatch):
    other_repo_pr(gh, "client", author="zed")
    command(gh, "client", "@Bot-MArley merge", "bob")
    gh.run(monkeypatch)
    assert gh.state["merge_requests"] == {} and "`merge` only works on server, frontend and models PRs" in gh.posted[0][1]["body"]


def test_merge_refusals_for_frontend_and_models():
    team = {"alice", "bob"}
    pull = {"base": {"ref": "main", "repo": {"name": "frontend"}}, "user": {"login": "carol"}}
    assert pr.merge_refusals("bob", pull, [], None, None, team, False) == []
    assert pr.merge_refusals("carol", pull, [], None, None, team, True) == []
    assert pr.merge_refusals("carol", pull, [], None, None, team, False) == ["only a maintainer, or a repo admin on their own PR, can ask"]
    assert pr.merge_refusals("dave", pull, [], None, None, team, True) == ["only a maintainer, or a repo admin on their own PR, can ask"]
    assert pr.merge_refusals("bob", {**pull, "base": {"ref": "dev", "repo": {"name": "models"}}}, [], None, None, team, False) == [
        "it isn't a PR into main"]


def test_author_is_admin_reads_the_prs_own_repo(gh, monkeypatch):
    other_repo_pr(gh, "frontend")
    gh.admin("carol", "frontend")
    gh.admin("carol", "server")
    gh.prs["frontend#2"] = {**gh.prs["frontend#1"], "number": 2, "user": {"login": "zed"}}
    gh.admin("zed", "server")
    gh.hold("frontend#1", action="review", comment_id=5, by="carol")
    gh.hold("frontend#2", action="review", comment_id=6, by="zed")
    gh.run(monkeypatch)
    assert sorted((p["pr"], p["author_is_admin"]) for p in gh.fired) == [(1, True), (2, False)]
