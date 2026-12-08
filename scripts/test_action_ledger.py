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
