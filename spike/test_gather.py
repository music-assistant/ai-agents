"""Tests for gather.py. Run: python -m pytest spike/test_gather.py

All but the first need support's ma_triage: SUPPORT_SCRIPTS names the folder that holds it."""
import json
import os
import sys
from datetime import timedelta
from pathlib import Path

import pytest

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
sys.path[:0] = [str(SCRIPTS), str(Path(__file__).resolve().parent)]
import gather  # noqa: E402
import poll_replies as pr  # noqa: E402
import prove  # noqa: E402
from fake_github import FakeGitHub, FakeWeb, comment, issue  # noqa: E402

needs_ma_triage = pytest.mark.skipif(not os.environ.get("SUPPORT_SCRIPTS"), reason="SUPPORT_SCRIPTS is unset: there is no ma_triage to gather with")
NUMBER, FIX = 7357, 8663
BOT = {"login": "Bot-MArley", "id": pr.BOT_ID, "type": "User"}
TOKEN = "gh" + "p_" + "F4k3" * 9  # made up, and put together here so no file holds a token's shape
FILES = "https://github.com/user-attachments/files/500"
LOG = f"""2026-12-05 19:37:15.206 INFO (MainThread) [music_assistant] alice@example.com {TOKEN}
2026-12-05 19:37:15.288 ERROR (MainThread) [music_assistant] alice@example.com {TOKEN}
Traceback (most recent call last):
KeyError: 'level'
"""


def test_only_what_was_there_before_the_fix_is_kept():
    def at(created, updated=None):
        return {"created_at": f"2026-12-06T{created}Z", "updated_at": f"2026-12-06T{updated or created}Z"}
    early, same, late, edited = at("02:32:07"), at("02:32:08"), at("02:32:09"), at("01:00:00", "03:00:00")
    assert gather.before_fix([early, same, late], "2026-12-06T02:32:08Z") == [early]
    # An edit may be about the fix
    assert gather.before_fix([edited], "2026-12-06T02:32:08Z") == []


@pytest.fixture
def fake(monkeypatch, tmp_path):
    """support#7357 by dave, whose fix came five minutes ago, on the fake GitHub and a fake web."""
    monkeypatch.setenv("GITHUB_REPOSITORY", "music-assistant/ai-agents")
    monkeypatch.setenv("READ_TOKEN", "read")
    gh, web = FakeGitHub(), FakeWeb()
    gh.edits, gh.errors = {"lastEditedAt": None, "timelineItems": {"nodes": []}}, {}

    def api(method, path, token, body=None, **kwargs):
        if path == "graphql":
            assert "mutation" not in body["query"] and body["variables"] == {"owner": "music-assistant", "name": "support", "number": NUMBER}
            return {"data": {"repository": {"issue": gh.edits}}, **gh.errors}
        return gh.api(method, path, token, body, **kwargs)
    monkeypatch.setattr(pr, "api", api)
    web.install(monkeypatch)
    gh.pages, gh.folder = web.pages, tmp_path / "gathered"
    gh.issues[NUMBER] = issue(NUMBER, "It raises AttributeError.", "dave")
    gh.prs[f"server#{FIX}"] = {**gh.prs["server#1"], "number": FIX, "created_at": (pr.NOW - timedelta(minutes=5)).isoformat()}
    return gh


def said(fake, id, body, login="dave", minutes_ago=30, user=None):
    item = comment(id, "support", NUMBER, body, login=login, minutes_ago=minutes_ago, on="issues")
    fake.add({**item, "user": user or item["user"]})


@needs_ma_triage
def test_prove_reads_only_what_the_reporter_and_the_maintainers_wrote(fake):
    said(fake, 1, "It is a TypeError now.")
    said(fake, 2, "Bot one: IndexError", user=BOT)
    said(fake, 3, "I see a LookupError.", login="alice")
    said(fake, 4, "Me too, a RuntimeError.", login="erin")
    said(fake, 5, "Triage: OSError", user={"login": "musicassistant-bot[bot]", "id": 5, "type": "Bot"})
    said(fake, 6, "Bot two: KeyError", user=BOT, minutes_ago=20)
    said(fake, 7, "Fixed the ValueError.", login="alice", minutes_ago=5)
    said(fake, 8, "Bot three: EOFError", user=BOT, minutes_ago=4)
    assert gather.main([str(NUMBER), str(fake.folder)]) == 0
    diagnosis = (fake.folder / "diagnosis.md").read_text()
    assert 0 < diagnosis.index("Bot one: IndexError") < diagnosis.index("Bot two: KeyError") and "Bot three" not in diagnosis
    assert sorted(path.name for path in (fake.folder / "issue").iterdir()) == ["comments.md", "facts.md", "issue.md"]
    report = prove.report_of(fake.folder / "issue")
    for name, there in {"AttributeError": True, "TypeError": True, "LookupError": True, "RuntimeError": False, "OSError": False, "IndexError": False,
                        "KeyError": False, "ValueError": False, "EOFError": False}.items():
        assert prove.is_reported(name, report) is there, name


@needs_ma_triage
def test_a_title_or_body_changed_since_the_fix_stops_it(fake, capsys):
    def ago(minutes):
        return (pr.NOW - timedelta(minutes=minutes)).isoformat()

    def renamed(*minutes):
        return {"nodes": [{"createdAt": ago(m)} for m in minutes]}
    for at, (edited, renames, code) in enumerate([(None, renamed(), 0), (ago(6), renamed(6), 0), (ago(5), renamed(), 1), (ago(4), renamed(), 1),
                                                  (None, renamed(5), 1), (ago(6), renamed(4), 1)]):
        fake.edits = {"lastEditedAt": edited, "timelineItems": renames}
        folder = fake.folder / str(at)
        assert gather.main([str(NUMBER), str(folder)]) == code, at
        assert capsys.readouterr().out == ("gathering failed: ChangedSinceTheFix\n" if code else "")
        assert folder.exists() is not bool(code)


@needs_ma_triage
def test_edits_that_cant_be_read_stop_it(fake):
    # An answer with errors may say that nothing changed
    fake.errors = {"errors": [{"type": "FORBIDDEN", "path": ["repository", "issue", "lastEditedAt"]}]}
    assert gather.main([str(NUMBER), str(fake.folder)]) == 1 and not fake.folder.exists()
    fake.edits, fake.errors = None, {}
    assert gather.main([str(NUMBER), str(fake.folder)]) == 1 and not fake.folder.exists()


@needs_ma_triage
def test_the_attachments_are_redacted(fake):
    fake.issues[NUMBER]["body"] += f"\n{FILES}1/music-assistant.log\n"
    fake.pages[f"{FILES}1/music-assistant.log"] = LOG.encode()
    assert gather.main([str(NUMBER), str(fake.folder)]) == 0
    text = (fake.folder / "issue/log.md").read_text()
    assert "KeyError: 'level'" in text and "alice@example.com" not in text and TOKEN not in text
    assert not (fake.folder / "diagnosis.md").exists() and "a log file" in (fake.folder / "issue/facts.md").read_text()


@needs_ma_triage
def test_only_the_reporters_attachment_is_read(fake):
    said(fake, 1, f"{FILES}1/music-assistant.log", login="erin")
    fake.pages[f"{FILES}1/music-assistant.log"] = LOG.encode()
    assert gather.main([str(NUMBER), str(fake.folder)]) == 0
    assert not (fake.folder / "issue/log.md").exists()


@needs_ma_triage
def test_a_diagnostics_report_is_given_as_support_gives_it(fake):
    name = "2/music-assistant-diagnostics-2026.json"
    said(fake, 1, FILES + name)
    fake.pages[FILES + name] = json.dumps({
        "schema_version": 2, "system": {"version": "2.10.0"}, "log_tail": [f"alice@example.com {TOKEN}"],
        "exceptions": [{"type": "KeyError", "message": f"'level' alice@example.com {TOKEN}", "count": 3, "traceback": "Traceback\nKeyError: 'level'"}]}).encode()
    assert gather.main([str(NUMBER), str(fake.folder)]) == 0
    texts = {path.name: path.read_text() for path in (fake.folder / "issue").iterdir()}
    assert sorted(texts) == ["comments.md", "facts.md", "issue.md", "log.md"]
    assert not any("alice@example.com" in text or TOKEN in text or "log_tail" in text for text in texts.values())
    assert prove.is_reported("KeyError", texts["log.md"]) and "KeyError x3" in texts["facts.md"]
    # Today's newest release says something about the time after the fix
    assert "2.10.0; latest stable unknown; outdated: no" in texts["facts.md"]


@needs_ma_triage
def test_an_attachment_that_cant_be_read_fails_and_prints_no_text(fake, capsys):
    fake.issues[NUMBER]["body"] += f"\n{FILES}3/music-assistant.log\n"
    assert gather.main([str(NUMBER), str(fake.folder)]) == 1
    assert capsys.readouterr() == ("gathering failed: RuntimeError\n", "")
