"""End-to-end tests of poll_replies.main() against a fake GitHub. Run: python -m pytest scripts/test_poll_replies_run.py"""

import io
import json
import os
import sys
from datetime import timedelta

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import poll_replies as pr  # noqa: E402
from fake_github import FakeGitHub, comment  # noqa: E402


@pytest.fixture
def gh(monkeypatch):
    monkeypatch.setenv("GITHUB_REPOSITORY", "music-assistant/pr-triage")
    monkeypatch.setenv("BOT_TOKEN", "bot")
    monkeypatch.setenv("STATE_TOKEN", "state")
    monkeypatch.delenv("POLL_SINCE", raising=False)
    return FakeGitHub()


def test_old_state_starts_from_the_global_position(gh):
    old = pr.NOW - timedelta(minutes=20)
    assert pr.position({"last_seen": old.isoformat()}, "server") == old


def test_positions_are_per_repo_and_capped():
    state = {"last_seen": pr.NOW.isoformat(),
             "positions": {"server": (pr.NOW - timedelta(days=3)).isoformat()}}
    assert pr.position(state, "server") == pr.NOW - timedelta(hours=24)
    assert pr.position(state, "frontend") == pr.NOW


def test_a_repo_that_cant_be_listed_keeps_its_position(gh, monkeypatch):
    before = gh.state["last_seen"]
    gh.broken.add("repos/music-assistant/server/issues/comments")
    gh.run(monkeypatch)
    assert gh.state["positions"]["server"] == before
    assert gh.state["positions"]["frontend"] == pr.NOW.isoformat()


def test_a_comment_missed_by_a_failed_listing_is_found_later(gh, monkeypatch):
    gh.add(comment(5, "server", 1, "@Bot-MArley review", minutes_ago=5))
    gh.broken.add("repos/music-assistant/server/issues/comments")
    gh.run(monkeypatch)
    assert gh.fired == []
    gh.broken.clear()
    gh.run(monkeypatch)
    assert [f["action"] for f in gh.fired] == ["review"]


def test_three_failed_listings_are_reported_once_for_all_repos(gh, monkeypatch):
    gh.broken.add("repos/music-assistant/server/issues/comments")
    gh.broken.add("repos/music-assistant/models/issues/comments")
    for _ in range(4):
        gh.run(monkeypatch)
    assert len(gh.discord) == 1
    assert "server" in gh.discord[0] and "models" in gh.discord[0]


def test_notify_never_pings(monkeypatch):
    sent = []
    monkeypatch.setenv("ALARM_WEBHOOK_URL", "https://example.invalid/hook")
    monkeypatch.setattr(pr.urllib.request, "urlopen", lambda req, timeout: sent.append(json.loads(req.data)) or io.BytesIO())
    pr.notify("@everyone " + "x" * 3000)
    assert sent[0]["allowed_mentions"] == {"parse": []}
    assert len(sent[0]["content"]) == 1900
