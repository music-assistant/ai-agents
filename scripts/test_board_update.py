"""Tests for board_update.py and the board parts of the poller and gate. Run: python -m pytest scripts/test_board_update.py"""

import os
import sys
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import needs_triage as nt  # noqa: E402
from board_update import backlog_refs, tick  # noqa: E402
from poll_replies import find_command  # noqa: E402

BODY = """**Problem.** Something.

- [ ] Scope check: one provider's folders only
- [x] AI review verdict
- [ ] `DEVELOPMENT.md`: community providers
  - [ ] nested item
"""


def test_tick_only_exact_unticked_requirements():
    body, ticked, missing = tick(BODY, ["Scope check: one provider's folders only", "AI review verdict", "Not there"])
    assert ticked == ["Scope check: one provider's folders only"]
    assert missing == ["AI review verdict", "Not there"]
    assert "- [x] Scope check: one provider's folders only" in body
    assert body.replace("- [x] Scope check", "- [ ] Scope check") == BODY


def test_tick_nested_and_crlf():
    body, ticked, _ = tick(BODY.replace("\n", "\r\n"), ["nested item"])
    assert ticked == ["nested item"] and "  - [x] nested item\r" in body


def test_backlog_refs():
    text = "Closes music-assistant/backlog#206, see https://github.com/music-assistant/backlog/issues/385 and #12"
    assert backlog_refs(text) == {206, 385}
    assert backlog_refs("") == set()


def test_add_to_board_command():
    assert find_command("@Bot-MArley add to board") == "add_to_board"
    assert find_command("thanks!\n@bot-marley  add to  board.\n") == "add_to_board"
    assert find_command("@Bot-MArley add to board please") is None
    assert find_command("```\n@Bot-MArley add to board\n```") is None


def test_gate_fires_for_a_new_board_request():
    since = datetime(2026, 11, 19, 10, tzinfo=timezone.utc)
    poller = {"board_requests": {"server#1": {"by": "marcelveldt", "time": "2026-11-19T10:30:00Z"},
                                 "server#2": {"by": "marcelveldt", "time": "2026-11-19T09:30:00Z"}}}
    assert nt.request_reasons("server#1", "h", poller, {}, since) == ["board item requested"]
    assert nt.request_reasons("server#2", "h", poller, {}, since) == []
