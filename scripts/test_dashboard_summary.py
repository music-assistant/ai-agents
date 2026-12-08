"""Tests of the run summary, reporter replies and test reminders. Run: python -m pytest scripts/test_dashboard_summary.py"""

import json
import os
import sys
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dashboard as d  # noqa: E402
import dashboard_summary as ds  # noqa: E402

NOW = datetime(2026, 12, 5, 12, 30, tzinfo=timezone.utc)


def comment(login, at, body="x", kind="User", url=None):
    return {"user": {"login": login, "type": kind}, "created_at": at, "body": body, "html_url": url or f"https://github.com/music-assistant/support/issues/1#c-{at}"}


def test_support_links_from_body_and_comments():
    pull = {"body": "Fixes music-assistant/support#12 and https://github.com/music-assistant/support/issues/7"}
    comments = [{"body": "see music-assistant/support#12 and music-assistant/support#3"}, {"body": None}]
    assert ds.support_links(pull, comments) == [3, 7, 12]
    assert ds.support_links({"body": None}, []) == []


def test_reporter_reply_after_author():
    thread = [
        comment("rep", "2026-12-01T09:00:00Z"),
        comment("Dev", "2026-12-01T10:00:00Z", "please test"),
        comment("github-actions[bot]", "2026-12-01T11:00:00Z", kind="Bot"),
        comment("bot-marley", "2026-12-01T11:30:00Z"),
        comment("other", "2026-12-01T12:00:00Z"),
        comment("rep", "2026-12-01T13:00:00Z"),
    ]
    found = ds.reporter_reply(thread, "dev")
    assert found["user"]["login"] == "other"
    assert ds.reporter_reply(thread[:2], "dev") is None
    assert ds.reporter_reply([thread[2], thread[3]], "dev") is None


def test_reminder_due_after_7_days():
    asked = comment("Dev", "2026-11-28T12:00:00Z", "Could you TRY this build?")
    assert ds.reminder_due([asked], "dev", NOW) is True
    assert ds.reminder_due([asked], "dev", datetime(2026, 12, 5, 11, 59, tzinfo=timezone.utc)) is False
    assert ds.reminder_due([asked, comment("rep", "2026-11-29T00:00:00Z")], "dev", NOW) is False
    assert ds.reminder_due([asked, comment("x[bot]", "2026-11-29T00:00:00Z", kind="Bot")], "dev", NOW) is True
    assert ds.reminder_due([comment("Dev", "2026-11-28T12:00:00Z", "retrying later")], "dev", NOW) is False
    assert ds.reminder_due([], "dev", NOW) is False


def entry(status, since=None, **over):
    return {"status": status, "attention_since": since, "title": "T", **over}


def test_summary_order_and_omits_empty(tmp_path, monkeypatch):
    previous = {"server#1": entry("waiting for author"), "server#2": entry("needs maintainer attention", "2026-12-04T00:00:00Z")}
    current = {"server#1": entry("needs maintainer attention", "2026-12-05T10:00:00Z"),
               "server#2": entry("needs maintainer attention", "2026-12-04T00:00:00Z"),
               "server#3": entry("needs maintainer attention", "2026-11-20T00:00:00Z")}
    text = ds.summary(NOW, previous, current, ["server#1"], ["server#2"], [("server#3", 9, comment("rep", "2026-12-05T09:00:00Z", url="https://x/c"))],
                      [("server#2", 4)], [("server#1", "server#2")], ["server#3"])
    lines = text.splitlines()
    heads = ["Run at 12:30 UTC (shadow).", "Newly needs maintainer attention:", "Auto-approved:", "Reviews posted:", "Reporter replied:",
             "No reply to a test request for 7 days:", "New schema collisions:", "Over the SLA:", "Reviews that failed on Actions:"]
    assert len(lines) == len(heads)
    for line, head in zip(lines, heads):
        assert line.startswith("- " + head)
    assert "[server#1](https://github.com/music-assistant/server/pull/1)" in lines[1]
    assert "server#2" not in lines[1]
    assert "[server#3](https://github.com/music-assistant/server/pull/3) on support#9 (https://x/c)" in lines[4]
    state = tmp_path / "state.json"
    state.write_text(json.dumps({"prs": {}}))
    monkeypatch.setattr(d, "STATE", str(state))
    full = d.with_matrix(text)
    assert "### Per PR" not in text and "| status |" not in text
    assert full.startswith(text.rstrip("\n"))
    quiet = ds.summary(NOW, {}, {}, [], [], [], [], [], [])
    assert quiet.strip() == "- Run at 12:30 UTC (shadow)."


def test_sla_over_7_days():
    current = {"server#5": entry("needs maintainer attention", "2026-11-27T12:00:00Z"),
               "server#6": entry("needs maintainer attention", "2026-11-29T00:00:00Z"),
               "server#7": entry("waiting for author", "2026-11-01T00:00:00Z")}
    text = ds.summary(NOW, current, current, [], [], [], [], [], [])
    assert "- Over the SLA: [server#5](https://github.com/music-assistant/server/pull/5) (8 days)" in text
    assert "server#6" not in text and "server#7" not in text


def test_planned_actions_and_ticks_are_bullets_and_notes_are_not():
    planned = {"server#1": [{"action": "ask hardware", "detail": "unsaid"}, {"action": "queue merge", "detail": "waiting: lint is failure", "note": True}], "server#2": []}
    ticks = [{"key": "server#3", "issue": 5, "items": ["a", "b"]}]
    text = ds.summary(NOW, {}, {}, [], [], [], [], [], [], planned=planned, ticks=ticks)
    assert text.splitlines()[1:] == [
        "- Would do (shadow): ask hardware on [server#1](https://github.com/music-assistant/server/pull/1): unsaid",
        "- Would do (shadow): tick 2 requirements on backlog#5 for [server#3](https://github.com/music-assistant/server/pull/3)"]


def test_new_question_notes_in_summary():
    planned = {"server#1": [{"action": "board offer", "detail": "question: backlog#12 has no title to quote", "note": True},
                            {"action": "queue merge", "detail": "waiting: lint is failure", "note": True}],
               "server#2": [{"action": "board offer", "detail": "question: x", "note": False}]}
    text = ds.summary(NOW, {}, {}, [], [], [], [], [], [], planned=planned)
    assert text.splitlines()[1:] == [
        "- Would do (shadow): board offer on [server#2](https://github.com/music-assistant/server/pull/2): question: x",
        "- Question for a maintainer: backlog#12 has no title to quote on [server#1](https://github.com/music-assistant/server/pull/1)"]


def test_a_question_quotes_the_judges_words_as_a_cell():
    covers = "Adds <!-- x --> the | sync\n<b>now</b>"
    planned = {"server#1": [{"action": "board offer", "detail": f"question: can't tell where this belongs on the board ({covers}); candidates [3, 4]",
                             "note": True}]}
    [line] = ds.summary(NOW, {}, {}, [], [], [], [], [], [], planned=planned).splitlines()[1:]
    assert line == ("- Question for a maintainer: can't tell where this belongs on the board (Adds &lt;!-- x --&gt; the \\| sync &lt;b&gt;now&lt;/b&gt;); "
                    "candidates [3, 4] on [server#1](https://github.com/music-assistant/server/pull/1)")


def test_github_mode_lists_what_was_done():
    link1 = "[server#1](https://github.com/music-assistant/server/pull/1)"
    planned = {"server#1": [{"action": "ask hardware", "detail": "unsaid", "outcome": "posted https://github.com/c/1"},
                            {"action": "queue merge", "detail": "approved", "outcome": "dispatched"},
                            {"action": "board offer", "detail": "x", "outcome": "skipped: already offered"},
                            {"action": "approve bump", "detail": "x", "outcome": "failed: RuntimeError"},
                            {"action": "board link", "detail": "backlog#5"},
                            {"action": "queue merge", "detail": "question: its Queue run failed", "note": True}],
               "server#2": [{"action": "draft", "detail": "untested", "outcome": "posted https://github.com/c/2 (draft failed)"}]}
    ticks = [{"key": "server#3", "issue": 5, "items": ["a", "b"], "outcome": "dispatched"},
             {"key": "server#3", "issue": 6, "items": ["a"], "outcome": "failed: RuntimeError"},
             {"key": "server#4", "issue": 7, "items": ["a"], "outcome": "failed: gave up after 3 tries"},
             {"key": "server#4", "issue": 8, "items": ["a"], "outcome": "skipped: muted"}]
    text = ds.summary(NOW, {}, {}, [], [], [], [], [], [], planned=planned, ticks=ticks, live=True)
    assert text.splitlines()[1:] == [
        f"- Done: ask hardware on {link1}: posted https://github.com/c/1",
        f"- Done: queue merge on {link1}: dispatched",
        "- Done: tick 2 requirements on backlog#5 for [server#3](https://github.com/music-assistant/server/pull/3)",
        "- Not ticked: 1 requirement on backlog#6 for [server#3](https://github.com/music-assistant/server/pull/3): RuntimeError",
        "- Not ticked: 1 requirement on backlog#7 for [server#4](https://github.com/music-assistant/server/pull/4): gave up after 3 tries",
        "- Question for a maintainer: its Queue run failed on " + link1,
        "- Question for a maintainer: the reply was posted (https://github.com/c/2) but the PR couldn't be moved to draft on "
        "[server#2](https://github.com/music-assistant/server/pull/2)"]
    assert "Would do" not in text


def test_a_held_run_says_so():
    held = datetime(2026, 12, 5, 12, 5, tzinfo=timezone.utc)
    text = ds.summary(NOW, {}, {}, [], [], [], [], [], [], live=True, held=held)
    assert text.splitlines() == ["- Run at 12:30 UTC (shadow).", "- Acting held: the routine run fired at 12:05 UTC hasn't saved its state yet."]
    assert "Acting held" not in ds.summary(NOW, {}, {}, [], [], [], [], [], [], live=True)
