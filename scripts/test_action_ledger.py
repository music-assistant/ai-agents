"""Tests for action_ledger.py: what Actions has done on each PR, so nothing is done twice.
Run: python -m pytest scripts/test_action_ledger.py"""

import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import action_ledger as ledger_  # noqa: E402

KEY = "server#7"
HEAD = "a" * 40
NOW = datetime(2026, 12, 7, 10, 0, tzinfo=timezone.utc)


def test_target_of_each_action():
    for action in ("ask hardware", "draft", "board offer"):
        assert ledger_.target_of({"action": action, "detail": "x"}, HEAD) == ""
    for action in ("board link", "board tick"):
        assert ledger_.target_of({"action": action, "issue": 5}, HEAD) == "5"
    assert ledger_.target_of({"action": "board create", "data": {}}, HEAD, 123) == "123"
    for action in ("approve bump", "queue merge"):
        assert ledger_.target_of({"action": action}, HEAD) == HEAD
    assert ledger_.ident(KEY, "board link", "5") == "server#7|board link|5"


def test_settled_by_outcome_or_tries():
    item = {"action": "ask hardware"}
    for outcome in ledger_.SETTLED:
        ledger = {}
        ledger_.record(ledger, KEY, item, "", HEAD, outcome, NOW, url="u")
        assert ledger_.settled(ledger["done"], KEY, "ask hardware", "")
        assert ledger_.gave_up(ledger["done"], KEY, "ask hardware", "") is None
    ledger = {}
    assert not ledger_.settled({}, KEY, "ask hardware", "")
    for _ in range(ledger_.MAX_TRIES - 1):
        ledger_.record(ledger, KEY, item, "", HEAD, "failed", NOW, why="HTTPError")
    assert not ledger_.settled(ledger["done"], KEY, "ask hardware", "") and ledger_.gave_up(ledger["done"], KEY, "ask hardware", "") is None
    ledger_.record(ledger, KEY, item, "", HEAD, "failed", NOW, why="HTTPError")
    assert ledger_.settled(ledger["done"], KEY, "ask hardware", "")
    assert ledger_.gave_up(ledger["done"], KEY, "ask hardware", "")["tries"] == ledger_.MAX_TRIES
    assert ledger_.of_key(ledger, KEY) == ledger["done"] and ledger_.of_key(ledger, "server#8") == {}


def test_failed_counts_tries():
    ledger = {}
    item = {"action": "board link", "issue": 5}
    ledger_.record(ledger, KEY, item, "5", HEAD, "failed", NOW, why="RuntimeError", data={"body": "b"})
    ledger_.record(ledger, KEY, item, "5", HEAD, "failed", NOW + timedelta(hours=1), why="RuntimeError", data={"body": "b"})
    [record] = ledger["done"].values()
    assert record == {"key": KEY, "action": "board link", "target": "5", "head": HEAD, "time": (NOW + timedelta(hours=1)).isoformat(),
                      "outcome": "failed", "tries": 2, "why": "RuntimeError", "data": {"body": "b"}}
    ledger_.record(ledger, KEY, item, "5", HEAD, "dispatched", NOW + timedelta(hours=2))
    assert ledger["done"]["server#7|board link|5"]["tries"] == 2 and ledger["done"]["server#7|board link|5"]["outcome"] == "dispatched"
    assert "why" not in ledger["done"]["server#7|board link|5"]


def test_failed_reads_count_apart_from_tries_and_give_up_alike():
    ledger, tick = {}, {"key": KEY, "action": "board tick", "issue": 5, "items": ["Plays"]}
    for _ in range(ledger_.MAX_TRIES - 1):
        ledger_.record(ledger, KEY, tick, "5", None, "failed", NOW, why="RuntimeError", data={"items": ["Plays"]}, tried=False)
    [record] = ledger["done"].values()
    assert (record["tries"], record["reads"]) == (0, ledger_.MAX_TRIES - 1) and ledger_.replays(ledger) == [tick]
    assert not ledger_.settled(ledger["done"], KEY, "board tick", "5")
    ledger_.record(ledger, KEY, tick, "5", None, "failed", NOW, why="RuntimeError", data={"items": ["Plays"]}, tried=False)
    assert ledger_.settled(ledger["done"], KEY, "board tick", "5") and ledger_.replays(ledger) == []
    assert ledger_.failures(ledger_.gave_up(ledger["done"], KEY, "board tick", "5")) == ledger_.MAX_TRIES


def test_a_failure_never_replaces_a_settled_record():
    ledger, item = {}, {"action": "board tick", "issue": 5}
    for outcome in ledger_.SETTLED:
        ledger_.record(ledger, KEY, item, "5", None, outcome, NOW, data={"items": ["Plays"]})
        for tried in (True, False):
            ledger_.record(ledger, KEY, item, "5", None, "failed", NOW + timedelta(hours=1), why="RuntimeError", data={"items": ["Plays"]}, tried=tried)
        assert ledger["done"]["server#7|board tick|5"] == {"key": KEY, "action": "board tick", "target": "5", "head": None, "time": NOW.isoformat(),
                                                           "outcome": outcome, "tries": 0, "data": {"items": ["Plays"]}}
    assert ledger_.replays(ledger) == []


def test_replays_only_failed_ticks_with_tries_left():
    ledger = {}
    tick = {"key": KEY, "action": "board tick", "issue": 5, "items": ["Plays"]}
    ledger_.record(ledger, KEY, tick, "5", HEAD, "failed", NOW, why="RuntimeError", data={"items": ["Plays"]})
    ledger_.record(ledger, KEY, {**tick, "issue": 6}, "6", HEAD, "dispatched", NOW, data={"items": ["Stops"]})
    ledger_.record(ledger, KEY, {"action": "board link", "issue": 7}, "7", HEAD, "failed", NOW, data={"body": "b"})
    ledger_.record(ledger, "server#8", {**tick, "key": "server#8"}, "5", HEAD, "failed", NOW)
    for _ in range(ledger_.MAX_TRIES):
        ledger_.record(ledger, "server#9", {**tick, "key": "server#9"}, "5", HEAD, "failed", NOW, data={"items": ["Plays"]})
    assert ledger_.replays(ledger) == [tick]
    assert ledger_.replays({}) == []


def test_prune_keeps_open_and_recent():
    ledger = {}
    old, recent = NOW - ledger_.KEPT - timedelta(hours=1), NOW - ledger_.KEPT + timedelta(hours=1)
    ledger_.record(ledger, KEY, {"action": "ask hardware"}, "", HEAD, "posted", old)
    ledger_.record(ledger, "server#8", {"action": "ask hardware"}, "", HEAD, "posted", old)
    ledger_.record(ledger, "server#9", {"action": "ask hardware"}, "", HEAD, "posted", recent)
    ledger_.prune(ledger, {KEY}, NOW)
    assert sorted(r["key"] for r in ledger["done"].values()) == [KEY, "server#9"]


def test_routine_fields_from_the_ledger():
    ledger = {}
    assert ledger_.routine_fields(ledger, KEY) == {}
    ledger_.record(ledger, KEY, {"action": "ask hardware"}, "", HEAD, "posted", NOW, url="u1")
    ledger_.record(ledger, KEY, {"action": "draft"}, "", HEAD, "posted", NOW + timedelta(hours=1), url="u2")
    for issue in (9, 5):
        ledger_.record(ledger, KEY, {"action": "board link", "issue": issue}, str(issue), HEAD, "dispatched", NOW)
    ledger_.record(ledger, KEY, {"action": "board link", "issue": 6}, "6", HEAD, "failed", NOW, why="RuntimeError")
    ledger_.record(ledger, KEY, {"action": "board tick", "issue": 5}, "5", None, "dispatched", NOW, data={"items": ["Plays"]})
    ledger_.record(ledger, KEY, {"action": "board offer"}, "", HEAD, "posted", NOW, url="u3")
    ledger_.record(ledger, KEY, {"action": "board create"}, "123", HEAD, "dispatched", NOW)
    ledger_.record(ledger, KEY, {"action": "queue merge"}, HEAD, HEAD, "dispatched", NOW)
    ledger_.record(ledger, "server#8", {"action": "board offer"}, "", HEAD, "posted", NOW)
    asked = {"head_sha": HEAD, "by": "alice", "time": NOW.isoformat()}
    assert ledger_.routine_fields(ledger, KEY, asked) == {
        "hardware_test": {"value": "drafted", "at": (NOW + timedelta(hours=1)).isoformat()}, "board_linked": [5, 9], "board_offered": True,
        "board_created": True, "merge_request": {"head": HEAD, "by": "alice", "outcome": "dispatched"}}
    # who asked only for that head; a create with its issue's URL; a failed or held action isn't done, but a merge request's outcome is
    ledger = {}
    ledger_.record(ledger, KEY, {"action": "ask hardware"}, "", HEAD, "failed", NOW, why="acting held")
    ledger_.record(ledger, KEY, {"action": "board create"}, "123", HEAD, "dispatched", NOW, url="https://github.com/music-assistant/backlog/issues/12")
    ledger_.record(ledger, KEY, {"action": "queue merge"}, HEAD, HEAD, "failed", NOW, why="RuntimeError")
    assert ledger_.routine_fields(ledger, KEY, {**asked, "head_sha": "b" * 40}) == {
        "board_created": "https://github.com/music-assistant/backlog/issues/12", "merge_request": {"head": HEAD, "by": None, "outcome": "failed"}}
    assert ledger_.routine_fields(ledger, KEY)["merge_request"]["by"] is None


def test_routine_fields_skip_held_records():
    ledger = {}
    ledger_.record(ledger, KEY, {"action": "queue merge"}, HEAD, HEAD, "failed", NOW, why=ledger_.HELD)
    ledger_.record(ledger, KEY, {"action": "board link", "issue": 5}, "5", HEAD, "failed", NOW, why=ledger_.HELD)
    assert ledger_.routine_fields(ledger, KEY, {"head_sha": HEAD, "by": "alice"}) == {}
    ledger_.record(ledger, KEY, {"action": "queue merge"}, HEAD, HEAD, "dispatched", NOW + timedelta(hours=1))  # tried once acting resumed
    assert ledger_.routine_fields(ledger, KEY)["merge_request"] == {"head": HEAD, "by": None, "outcome": "dispatched"}
