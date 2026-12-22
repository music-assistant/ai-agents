"""Tests for the rule behind the Contribution check. Run: python -m pytest scripts/test_contribution.py"""
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import contribution as con  # noqa: E402

NOW = datetime(2026, 12, 22, 18, tzinfo=timezone.utc)
KEY = "server#1"


def node(body="", labels=(), head="a", login="newbie", kind="User", draft=False, made=NOW):
    return {"number": 1, "isDraft": draft, "headRefOid": head, "body": body, "createdAt": made.isoformat(),
            "author": {"__typename": kind, "login": login}, "labels": {"nodes": [{"name": name} for name in labels]}}


def facts(**kw):
    return {"merged": 0, "reviews": 0, "issues": 0, "board": 0, "votes": [], **kw}


@pytest.mark.parametrize("kind, found, status", [
    ("bugfix", facts(issues=1), "passed"),
    ("bugfix", facts(), "missing"),
    ("new-feature", facts(board=1), "passed"),
    ("new-feature", facts(votes=[51]), "passed"),
    ("new-feature", facts(votes=[50]), "decide"),
    ("new-feature", facts(votes=[3, 60]), "passed"),
    ("new-feature", facts(issues=1), "decide"),
    ("enhancement", facts(), "missing"),
    ("new-feature", facts(reviews=9), "missing"),
    ("refactor", facts(), "missing"),
    (None, facts(), "missing"),
    ("documentation", facts(), "passed"),
    ("dependencies", facts(), "passed"),
    ("new-feature", facts(merged=1), "known"),
])
def test_the_rule(kind, found, status):
    assert con.decide(kind, found) == status


@pytest.mark.parametrize("text, links", [
    ("music-assistant/support#12", [("support", "issue", 12)]),
    ("fixes https://github.com/music-assistant/support/issues/12.", [("support", "issue", 12)]),
    ("https://github.com/orgs/music-assistant/discussions/7", [("support", "discussion", 7)]),
    ("https://github.com/music-assistant/support/discussions/7#discussioncomment-1", [("support", "discussion", 7)]),
    ("[x](https://github.com/music-assistant/backlog/issues/3) music-assistant/backlog#3", [("backlog", "issue", 3)]),
    ("- related issue <link to issue> <!-- music-assistant/support#12 -->", []),
    ("https://github.com/music-assistant/server/pull/5 #6", []),
    ("https://github.com/someone/music-assistant/issues/5 evil-music-assistant/support#5", []),
    ("https://github.com/orgs/music-assistant/projects/2", []),
    (None, []),
])
def test_the_links_of_a_description(text, links):
    assert con.links_of(text) == links


def test_no_more_than_ten_links_are_read():
    assert len(con.links_of(" ".join(f"music-assistant/support#{n}" for n in range(1, 40)))) == con.MAX_LINKS


def test_the_type_is_the_label_or_the_one_ticked_box():
    ticked = "- [ ] Bugfix — `bugfix`\n- [x] New feature — `new-feature`\n- [x] Worth a mention — `noteworthy-change`\r\n"
    assert con.kind_of(node(ticked)) == "new-feature"
    assert con.kind_of(node(ticked, ["bugfix", "noteworthy-change"])) == "bugfix"
    assert con.kind_of(node(ticked + "- [x] Bugfix — `bugfix`")) is None
    assert con.kind_of(node(ticked.replace("\n", "\r\n"))) == "new-feature"
    assert con.kind_of(node()) is None


class Hub:
    def __init__(self, monkeypatch):
        self.facts, self.asked, self.store = facts(), 0, {}
        monkeypatch.setattr(con, "look_up", self.look_up)

    def look_up(self, login, repo, links, token):
        self.asked += 1
        if self.facts is None:
            raise RuntimeError("down")
        return self.facts

    def run(self, *nodes, team=("boss",), released=(), reviewed=lambda key: False, recheck=False, now=NOW):
        con.update(self.store, {f"server#{i}": n for i, n in enumerate(nodes, 1)}, set(team), set(released), reviewed, now, recheck, "t")
        return self.store["prs"].get(KEY, {}).get("status")


@pytest.fixture
def hub(monkeypatch):
    return Hub(monkeypatch)


def test_a_pr_is_looked_at_again_only_when_it_changes_or_on_a_recheck(hub):
    assert hub.run(node("x")) == hub.run(node("x")) == "missing" and hub.asked == 1
    assert hub.run(node("x"), recheck=True) == "missing" and hub.asked == 2
    hub.facts = facts(votes=[4])
    assert hub.run(node("linked now"), now=NOW + timedelta(hours=1)) == "decide"
    since = hub.store["prs"][KEY]["at"]
    hub.run(node("linked now"), recheck=True, now=NOW + timedelta(hours=2))
    assert hub.store["prs"][KEY]["at"] == since  # how long it has waited
    hub.facts = facts(votes=[51])
    assert hub.run(node("linked now"), recheck=True) == "passed"
    asked = hub.asked
    assert hub.run(node("linked now"), recheck=True) == "passed" and hub.asked == asked


@pytest.mark.parametrize("skipped", [node(login="Boss"), node(kind="Bot"), node(login="Bot-MArley"), {**node(), "author": None}])
def test_maintainers_and_bots_are_left_alone(hub, skipped):
    assert hub.run(skipped) is None and hub.asked == 0


def test_only_prs_opened_since_it_went_live(hub):
    hub.store["since"] = {"server": NOW.isoformat(), "frontend": (NOW + timedelta(days=9)).isoformat()}
    assert hub.run(node(made=NOW - timedelta(minutes=1))) is None
    assert hub.run(node(made=NOW + timedelta(minutes=1))) == "missing"


def test_someone_with_a_merged_pr_is_asked_about_once(hub):
    hub.facts = facts(merged=1)
    assert hub.run(node()) == hub.run(node("edited", head="b"), recheck=True) == "known" and hub.asked == 1


def test_a_maintainers_review_accepts_it_for_good(hub):
    assert hub.run(node()) == "missing"
    assert hub.run(node(), released=[KEY], recheck=True) == "accepted"
    assert hub.run(node("edited", head="b"), recheck=True) == "accepted" and hub.store["prs"][KEY]["head"] == "b"


def test_a_review_that_ended_before_the_gate_saw_it_counts_on_the_next_push(hub):
    assert hub.run(node()) == "missing"
    assert hub.run(node(head="b"), reviewed=lambda key: True) == "accepted"


def test_a_pr_that_was_reviewed_before_is_never_held(hub):
    assert hub.run(node(), released=[KEY]) == "accepted"


def test_a_draft_is_looked_at_too(hub):  # its author can ask for a review of it
    assert hub.run(node(draft=True)) == "missing"


@pytest.mark.parametrize("text", ["\n", " \n", "<!--", "- [x] `", "- [x]", "music-assistant/", "<!-- -->"])
def test_no_description_takes_long(text):
    body = (text * 65536)[:65536]
    start = time.perf_counter()
    con.kind_of(node(body)), con.links_of(body)
    assert time.perf_counter() - start < 1


def test_only_whole_comments_are_left_out():
    assert con.visible("a<!-- b --->c<!---->d<!-- e") == "acd<!-- e" and con.visible(None) == ""


def test_what_cant_be_read_holds_nothing_and_keeps_what_was_known(hub):
    hub.facts = None
    assert hub.run(node()) is None and con.held({"contribution": hub.store}) == set()
    hub.facts = facts()
    assert hub.run(node()) == "missing" and con.held({"contribution": hub.store}) == {KEY}
    hub.facts = None
    assert hub.run(node(head="b")) == "missing" and hub.store["prs"][KEY]["head"] == "b"


def test_a_closed_pr_is_forgotten(hub):
    hub.run(node())
    con.update(hub.store, {}, set(), set(), None, NOW, False, "t")
    assert hub.store["prs"] == {}


def test_the_lookup_counts_only_links_that_exist(monkeypatch):
    sent = []
    out = {"data": {"merged": {"issueCount": 0}, "reviews": {"issueCount": 3}, "l0": {"issue": {"number": 1}}, "l1": {"issue": None},
                    "l2": {"discussion": {"upvoteCount": 60}}, "l3": {"issue": {"number": 4}}}, "errors": [{"type": "NOT_FOUND"}]}
    monkeypatch.setattr(con.poll, "api", lambda method, path, token, body: sent.append(body["query"]) or out)
    links = [("support", "issue", 1), ("support", "issue", 2), ("support", "discussion", 3), ("backlog", "issue", 4)]
    assert con.look_up("newbie", "server", links, "t") == facts(reviews=3, issues=1, board=1, votes=[60])
    assert "org:music-assistant is:pr is:merged author:newbie" in sent[0] and "repo:music-assistant/server is:pr reviewed-by:newbie" in sent[0]
    out["errors"] = [{"type": "RATE_LIMITED"}]
    with pytest.raises(RuntimeError):
        con.look_up("newbie", "server", links, "t")


def test_the_switches(monkeypatch):
    monkeypatch.delenv("CONTRIBUTION_CHECKS", raising=False)
    monkeypatch.delenv("CONTRIBUTION_CHECK_REPOS", raising=False)
    assert con.mode() == "off" and con.repos() == []
    monkeypatch.setenv("CONTRIBUTION_CHECKS", "on")
    monkeypatch.setenv("CONTRIBUTION_CHECK_REPOS", "frontend, server,models")
    assert con.mode() == "off" and con.repos() == ["server", "frontend"]
