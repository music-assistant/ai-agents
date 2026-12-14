"""Tests of support_sweep: support's reminders and auto-closes, run by ma_triage's sweep as Bot-MArley.
Run: python -m pytest scripts/test_support_sweep.py

They need support's ma_triage: SUPPORT_SCRIPTS names the folder that holds it."""

import base64
import json
import os
import sys
from datetime import datetime, timedelta, timezone

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import poll_replies as pr  # noqa: E402
import support_status  # noqa: E402
import support_sweep  # noqa: E402

pytestmark = pytest.mark.skipif(not os.environ.get("SUPPORT_SCRIPTS"), reason="SUPPORT_SCRIPTS is unset: there is no ma_triage to sweep with")

BOT = {"login": "Bot-MArley", "id": pr.BOT_ID, "type": "User"}
REPORTER = {"login": "dave", "id": 2001, "type": "User"}
TEAM = {"login": "alice", "id": 2002, "type": "User"}
WAITING = "waiting-for-user"


def ago(days):
    return (datetime.now(timezone.utc) - timedelta(days=days)).strftime("%Y-%m-%dT%H:%M:%SZ")


def issue(number, days, labels=(WAITING,)):
    return {"number": number, "created_at": ago(days), "user": REPORTER, "labels": [{"name": name} for name in labels]}


def note(id, user, days, body="Thanks, I'll look."):
    return {"id": id, "user": user, "created_at": ago(days), "body": body}


def status(id, waiting_on, days=1):
    visible = {"summary": "Looked at the log.", "waiting_on": waiting_on, "cause": None}
    return note(id, BOT, days, support_status.render({"v": 1, "waiting_on": waiting_on}, visible))


class Fake:
    """The part of ma_triage's GitHubClient that its sweep uses."""

    def __init__(self):
        self.issues, self.comments, self.posted, self.labelled, self.closed = [], {}, [], [], []

    def list_issues_with_label(self, label, *, state="open"):
        assert state == "open"
        return [i for i in self.issues if label in {lbl["name"] for lbl in i["labels"]}]

    def list_comments(self, number):
        return list(self.comments.get(number, []))

    def create_comment(self, number, body):
        self.posted.append((number, body))

    def add_labels(self, number, labels):
        self.labelled.append((number, list(labels)))

    def close_issue(self, number, reason="not_planned"):
        self.closed.append((number, reason))


@pytest.fixture
def fake(monkeypatch):
    config, _, lifecycle = support_sweep.load()
    # What the sweep patches in ma_triage is put back after each test
    for module, name in ((config, "DISCLOSURE_FOOTER"), (lifecycle, "_is_bot_comment"), (lifecycle, "sweep_issue")):
        monkeypatch.setattr(module, name, getattr(module, name))
    return Fake()


def test_a_bot_marley_comment_is_not_reporter_activity_and_a_reporter_comment_is(fake):
    config, _, lifecycle = support_sweep.load()
    asked = issue(5, days=10)
    reply, marley = note(1, REPORTER, 4), note(2, BOT, 1, "Could you attach the log?")
    # Bot-MArley is a user, and its answer holds none of ma_triage's markers: ma_triage alone takes it for the reporter
    assert lifecycle.last_user_activity(asked, [reply, marley]) == marley["created_at"]
    fake.issues, fake.comments = [asked], {5: [reply, marley, status(3, "reporter")]}
    assert support_sweep.run(fake, set()) == ["#5: sent gentle reminder (4.0d idle)"]
    assert lifecycle.last_user_activity(asked, [reply, marley]) == reply["created_at"]
    assert lifecycle.last_user_activity(asked, [marley]) == asked["created_at"]
    # A comment of anyone else still counts
    later = note(4, TEAM, 2)
    assert lifecycle.last_user_activity(asked, [reply, marley, later]) == later["created_at"]
    assert [number for number, _ in fake.posted] == [5] and fake.labelled == [(5, [config.LABEL_REMINDED_1])] and fake.closed == []


def test_reminders_carry_the_note_and_skip_muted_and_team_waiting(fake):
    config, _, lifecycle = support_sweep.load()
    footer = config.DISCLOSURE_FOOTER
    for number in range(1, 8):
        days = {5: 8, 6: 15}.get(number, 4)
        fake.issues.append(issue(number, days, (WAITING, config.LABEL_REMINDED_1) if number == 5 else (WAITING,)))
        fake.comments[number] = [note(10 * number, REPORTER, days)]
    fake.comments[3].append(status(31, "team"))
    fake.comments[4].append(status(41, "marley"))
    fake.comments[5].append(status(51, "reporter"))
    fake.comments[7].append(status(71, "release"))
    results = support_sweep.run(fake, {2})
    assert results[1:4] == ["#2: muted, skipped", "#3: waiting on the maintainers, skipped", "#4: waiting on Bot-MArley, skipped"]
    assert [number for number, _ in fake.posted] == [1, 5, 6, 7]
    messages = {1: config.REMINDER_1_MESSAGE, 5: config.REMINDER_2_MESSAGE.format(days=config.AUTO_CLOSE_DAYS), 6: config.AUTO_CLOSE_MESSAGE,
                7: config.REMINDER_1_MESSAGE}
    for number, body in fake.posted:
        # One voice: the note first, ma_triage's marker kept so its sweep still knows the reminder, and no footer of the App's
        assert body == f"{pr.WRITER_NOTE}\n\n{config.REMINDER_MARKER}\n\n{messages[number]}"
        assert footer.strip() and footer.strip() not in body and "AI-powered" not in body
        assert lifecycle._is_bot_comment({"user": BOT, "body": body}) and lifecycle._is_bot_comment({"user": TEAM, "body": body})
    assert fake.closed == [(6, "not_planned")]
    assert fake.labelled == [(1, [config.LABEL_REMINDED_1]), (5, [config.LABEL_REMINDED_2]), (6, [config.LABEL_AUTO_CLOSED]),
                             (7, [config.LABEL_REMINDED_1])]


def test_exempt_issues_are_still_skipped_by_ma_triage(fake):
    config, _, _ = support_sweep.load()
    fake.issues = [issue(1, 20, (WAITING, config.LABEL_HOLD))]
    fake.comments = {1: []}
    assert support_sweep.run(fake, set()) == ["#1: exempt, skipped"] and fake.posted == fake.closed == []


def api_with_state(muted, calls):
    state = {"issues": {str(n): {"body_sha": "x", "handled_comment": 0, "muted": n in muted} for n in (1, 2, 3)}}

    def api(method, path, token, body=None, **more):
        calls.append((method, path, token))
        if path == "repos/music-assistant/pr-triage/branches/support-state":
            return {"name": "support-state"}
        if path == "repos/music-assistant/pr-triage/contents/support.json?ref=support-state":
            return {"sha": "s1", "content": base64.b64encode(json.dumps(state).encode()).decode()}
        raise AssertionError(path)
    return api


def test_main_sweeps_as_bot_marley_with_the_muted_issues_of_support_json(fake, monkeypatch):
    calls, ran = [], []
    monkeypatch.setattr(pr, "api", api_with_state({2, 3}, calls))
    monkeypatch.setattr(support_sweep, "run", lambda gh, muted: ran.append((gh, muted)) or [])
    monkeypatch.setenv("GITHUB_REPOSITORY", "music-assistant/pr-triage")
    monkeypatch.setenv("SUPPORT_ISSUES", "on")
    monkeypatch.setenv("BOT_TOKEN", "bot-token")
    monkeypatch.setenv("STATE_TOKEN", "state-token")
    monkeypatch.delenv("DRY_RUN", raising=False)
    assert support_sweep.main() == 0
    (gh, muted), = ran
    assert muted == {2, 3} and gh.repo == "music-assistant/support" and gh.dry_run is False
    assert gh._session.headers["Authorization"] == "Bearer bot-token"
    assert {token for _, _, token in calls} == {"state-token"}


@pytest.mark.parametrize("value", [None, "", "off", "true"])
def test_main_does_nothing_unless_support_issues_is_on(monkeypatch, value):
    monkeypatch.setattr(pr, "api", lambda *a, **k: pytest.fail("called GitHub"))
    monkeypatch.setattr(support_sweep, "run", lambda gh, muted: pytest.fail("swept"))
    if value is None:
        monkeypatch.delenv("SUPPORT_ISSUES", raising=False)
    else:
        monkeypatch.setenv("SUPPORT_ISSUES", value)
    assert support_sweep.main() == 0
