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
    assert backlog_refs("<!--\nNew feature: link the project board item (music-assistant/backlog#123)\n-->\nPart of music-assistant/backlog#7") == {7}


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


# --- moving and closing items, and linking on request -----------------------------------------------

import base64  # noqa: E402
import json  # noqa: E402

import board_update as bu  # noqa: E402
from poll_replies import BOT_ID, link_issue  # noqa: E402

DONE_BODY = "- [x] One\n- [x] Two\n  - [X] nested\n"


def test_complete_needs_every_requirement_ticked():
    assert bu.complete(DONE_BODY)
    assert not bu.complete(DONE_BODY + "- [ ] Three\n")
    assert not bu.complete("**Problem.** No checklist at all.")


def test_start_status_moves_later_and_next_only():
    assert bu.start_status("Later") == bu.start_status(" next ") == "In Progress"
    assert bu.start_status("Epics") is bu.start_status("Done") is bu.start_status(None) is None


def test_bot_comments_link_only_with_the_marker():
    pr = {"body": "A PR"}
    offer = {"user": {"id": BOT_ID}, "body": "This looks like part of music-assistant/backlog#7."}
    linked = {"user": {"id": BOT_ID}, "body": f"Linked to music-assistant/backlog#8\n\n{bu.LINKED}"}
    human = {"user": {"id": 1}, "body": "Part of music-assistant/backlog#9"}
    assert bu.backlog_refs(bu.linking_texts(pr, [offer, linked, human])) == {8, 9}


def test_link_command():
    assert find_command("@Bot-MArley link backlog#12") == "link"
    assert find_command("@bot-marley link to backlog #12.") == "link"
    assert link_issue("ok\n@Bot-MArley link to backlog#12\n") == 12
    assert find_command("@Bot-MArley link backlog#12 please") is None
    assert find_command("@Bot-MArley link backlog") is None
    assert find_command("```\n@Bot-MArley link backlog#12\n```") is None


def test_gate_fires_for_a_new_link_request():
    since = datetime(2026, 11, 19, 10, tzinfo=timezone.utc)
    poller = {"link_requests": {"server#1": {"issue": 5, "by": "marcelveldt", "time": "2026-11-19T10:30:00Z"}}}
    assert nt.request_reasons("server#1", "h", poller, {}, since) == ["board link requested"]


class FakeGitHub:
    """Just enough of the REST and GraphQL APIs for board_update.main()."""

    def __init__(self, status="Later", issue_body="- [ ] One\n- [x] Two\n", pr_body="", merged=True,
                 poller=None, other_open_pr=False, on_board=True):
        self.status, self.on_board, self.writes = status, on_board, []
        self.prs = {("server", "1"): {"html_url": "https://github.com/music-assistant/server/pull/1", "body": pr_body,
                                      "merged_at": "2026-11-20T10:00:00Z" if merged else None, "state": "closed"},
                    ("frontend", "2"): {"html_url": "https://github.com/music-assistant/frontend/pull/2",
                                        "body": "Part of music-assistant/backlog#5", "state": "open"}}
        self.issue = {"html_url": "https://github.com/music-assistant/backlog/issues/5", "body": issue_body,
                      "state": "open", "number": 5}
        self.poller = poller or {}
        self.timeline = [{"event": "cross-referenced", "source": {"issue": {
            "html_url": self.prs[("frontend", "2")]["html_url"], "state": "open"}}}] if other_open_pr else []

    def api(self, method, path, token, body=None, **_):
        if path.endswith("contents/poller.json?ref=poller-state"):
            return {"content": base64.b64encode(json.dumps(self.poller).encode()).decode()}
        if method == "GET" and "/pulls/" in path:
            repo, number = path.split("/")[2], path.rsplit("/", 1)[1]
            return self.prs.get((repo, number))
        if method == "GET" and path == "repos/music-assistant/backlog/issues/5":
            return self.issue
        if method == "PATCH":
            self.issue.update(body)
            self.writes.append(("patch", body))
            return self.issue
        if method == "POST" and path.endswith("/comments"):
            self.writes.append(("comment", path.split("/")[2], body["body"]))
            return {}
        if path == "graphql" and "updateProjectV2ItemFieldValue" in body["query"]:
            self.status = {"o1": "Later", "o2": "Next", "o3": "In Progress", "o4": "Epics", "o5": "Done"}[body["variables"]["o"]]
            self.writes.append(("status", self.status))
            return {"data": {}}
        if path == "graphql":
            nodes = [{"id": "item", "project": {"number": 2}, "fieldValueByName": {"name": self.status}}] if self.on_board else []
            return {"data": {
                "organization": {"projectV2": {"id": "proj", "field": {"id": "f", "options": [
                    {"id": f"o{i}", "name": n} for i, n in enumerate(["Later", "Next", "In Progress", "Epics", "Done"], 1)]}}},
                "repository": {"issue": {"projectItems": {"nodes": nodes}}}}}
        raise AssertionError(f"unexpected {method} {path}")

    def paged(self, path, token):
        return iter(self.timeline if path.endswith("/timeline") else [])


def run(fake, action, pr="server#1", data=None):
    saved = bu.api, bu.paged, bu.team_list, dict(os.environ)
    bu.api, bu.paged, bu.team_list = fake.api, fake.paged, lambda *a: {"marcelveldt"}
    os.environ.update(ACTION=action, PR=pr, ISSUE="5", BOT_TOKEN="t", STATE_TOKEN="t", GITHUB_REPOSITORY="music-assistant/ai-agents",
                      DATA=base64.b64encode(json.dumps(data or {}).encode()).decode())
    try:
        bu.main()
        return 0
    except SystemExit as exit_:
        return exit_.code
    finally:
        bu.api, bu.paged, bu.team_list = saved[:3]
        os.environ.clear()
        os.environ.update(saved[3])


def test_link_needs_the_pr_or_a_maintainer():
    fake = FakeGitHub(merged=False)
    assert run(fake, "link") == 1 and not fake.writes
    fake = FakeGitHub(merged=False, poller={"link_requests": {"server#1": {"issue": 5, "by": "someone", "time": "x"}}})
    assert run(fake, "link") == 1 and not fake.writes


def test_link_on_request_comments_on_the_pr_only_and_starts_the_item():
    fake = FakeGitHub(merged=False, poller={"link_requests": {"server#1": {"issue": 5, "by": "MarcelVeldt", "time": "x"}}})
    assert run(fake, "link") == 0
    [(_, repo, text)] = [w for w in fake.writes if w[0] == "comment"]
    assert repo == "server" and bu.LINKED in text and "backlog/issues/5" in text
    assert ("status", "In Progress") in fake.writes


def test_link_by_the_pr_itself_only_starts_the_item():
    fake = FakeGitHub(merged=False, pr_body="Part of music-assistant/backlog#5")
    assert run(fake, "link") == 0
    assert fake.writes == [("status", "In Progress")]


def test_link_by_the_pr_itself_leaves_epics_alone():
    fake = FakeGitHub(status="Epics", merged=False, pr_body="Part of music-assistant/backlog#5")
    assert run(fake, "link") == 0
    assert fake.writes == []


def test_last_tick_moves_to_done_and_closes():
    fake = FakeGitHub(status="In Progress", pr_body="Closes music-assistant/backlog#5")
    assert run(fake, "tick", data={"items": ["One"]}) == 0
    assert ("status", "Done") in fake.writes
    assert fake.issue["state"] == "closed" and fake.issue["state_reason"] == "completed"


def test_partial_tick_another_open_pr_or_an_epic_stays_open():
    fake = FakeGitHub(status="In Progress", issue_body="- [ ] One\n- [ ] Two\n", pr_body="Closes music-assistant/backlog#5")
    assert run(fake, "tick", data={"items": ["One"]}) == 0 and fake.issue["state"] == "open"
    fake = FakeGitHub(status="In Progress", pr_body="Closes music-assistant/backlog#5", other_open_pr=True)
    assert run(fake, "tick", data={"items": ["One"]}) == 0 and fake.issue["state"] == "open"
    fake = FakeGitHub(status="Epics", pr_body="Closes music-assistant/backlog#5")
    assert run(fake, "tick", data={"items": ["One"]}) == 0 and fake.issue["state"] == "open"
    assert not [w for w in fake.writes if w[0] == "status"]


def test_complete_item_off_the_board_is_left_for_a_maintainer():
    fake = FakeGitHub(pr_body="Closes music-assistant/backlog#5", on_board=False)
    assert run(fake, "tick", data={"items": ["One"]}) == 1 and fake.issue["state"] == "open"
