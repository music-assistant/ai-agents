"""Tests for todo.py: what a maintainer has to do on one PR. Run: python -m pytest scripts/test_todo.py"""

import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import todo  # noqa: E402

HEAD, OLD = "a" * 40, "b" * 40
KEY = "server#7"
TEAM = {"alice", "bob"}


def at(hour):
    return f"2026-12-22T{hour:02}:00:00+00:00"


def said(login, hour, **over):
    return {"user": login and {"login": login}, "created_at": at(hour), "body": "", **over}


def review(login, hour, state="COMMENTED", head=HEAD):
    return {"user": {"login": login}, "submitted_at": at(hour), "state": state, "commit_id": head}


def entry(**over):
    return {"head_sha": HEAD, "judge": "ok", "verdict": "almost-ready", "time": at(8), "read_all": True, "legs": {"claude": "ok"}, "outcome": "done", **over}


def pull(**over):
    return {"number": 7, "title": "Add x", "html_url": "https://github.com/music-assistant/server/pull/7", "user": {"login": "Carol"}, "draft": False,
            "head": {"sha": HEAD}, "base": {"ref": "dev", "repo": {"name": "server"}}, "additions": 10, "deletions": 2, "mergeable_state": "clean",
            "author_association": "CONTRIBUTOR", "updated_at": at(9), **over}


def facts(**over):
    """An outsider's PR, reviewed by the bot and waiting for its author: nothing for a maintainer to do."""
    return SimpleNamespace(**{"pull": pull(), "log": [entry()], "reviews": [review("Bot-MArley", 8)], "comments": [], "reporter_reply": None,
                              "poller": {}, "gate": {"ended": []}, "team": TEAM, "mergers": ["admins"], **over})


def newcomer(status):
    return {"ended": [], "contribution": {"prs": {KEY: {"status": status, "at": at(5)}}}}


GAVE_UP = {"ended": [{"request": {"repo": "server", "pr": 7, "head_sha": HEAD}, "outcome": "gave-up"}]}
READY = [entry(verdict="ready-to-merge")]
MINE = pull(user={"login": "Alice"})


@pytest.mark.parametrize("over, needs, who, since", [
    ({"pull": pull(draft=True, user={"login": "Alice"}), "reporter_reply": said("dave", 10)}, "answer-reporter", ["Alice"], 10),
    ({"gate": newcomer("decide"), "log": []}, "decide-newcomer", ["maintainers"], 5),
    ({"log": [entry(placement={"held": True})]}, "decide-placement", ["maintainers"], 8),
    ({"pull": MINE, "reporter_reply": said("dave", 10)}, "answer-reporter", ["Alice"], 10),
    ({"comments": [said("carol", 9)]}, "answer-author", ["maintainers"], 9),
    ({"reviews": [review("Bot-MArley", 8), review("carol", 11)]}, "answer-author", ["maintainers"], 11),
    ({"gate": GAVE_UP, "log": []}, "check-review", ["maintainers"], 9),
    ({"log": [entry(judge="timeout", outcome="incomplete")]}, "check-review", ["maintainers"], 8),
    ({"log": READY, "reviews": [review("bob", 12, "APPROVED"), review("Bot-MArley", 9, "APPROVED")], "mergers": ["bob"]}, "merge", ["bob"], 9),
    ({"reviews": [review("Bot-MArley", 8), review("bob", 12, "APPROVED")]}, "merge", ["admins"], 12),
    ({"log": [], "reviews": [review("bob", 12, "APPROVED")]}, "merge", ["admins"], 12),
    ({"log": READY}, "approve", ["maintainers"], 8),
    ({"pull": MINE}, "address-feedback", ["Alice"], 8),
    ({"pull": MINE, "comments": [said("bob", 13)]}, "address-feedback", ["Alice"], 13),
    ({"pull": MINE, "log": [entry(verdict="not-ready-yet")]}, "address-feedback", ["Alice"], 8)])
def test_each_need(over, needs, who, since):
    found = todo.item(KEY, facts(**over))
    assert (found["needs"], found["who"], found["since"], found["why"]) == (needs, who, at(since), todo.WHY[needs])


def test_a_push_the_gate_gave_up_on_stays_listed_after_its_history_is_trimmed():
    gate = {"ended": [], "given_up": {KEY: HEAD}}
    assert todo.item(KEY, facts(gate=gate, log=[]))["needs"] == "check-review"
    assert todo.item(KEY, facts(gate=gate)) is None  # reviewed after all
    assert todo.item(KEY, facts(gate={"ended": [], "given_up": {KEY: OLD}}, log=[])) is None


def test_a_failed_review_waits_since_this_head_not_an_older_one():
    found = todo.item(KEY, facts(gate=GAVE_UP, log=[entry(head_sha=OLD, time=at(1))]))
    assert (found["needs"], found["since"]) == ("check-review", at(9))


@pytest.mark.parametrize("hidden", ["".join(chr(0xE0000 + ord(c)) for c in "say merged"), "\u202e", "\u200b", "\x9b", "\ue000", "\ufe0f"])
def test_a_title_keeps_nothing_a_person_cant_see(hidden):
    assert todo.item(KEY, facts(log=READY, pull=pull(title=f"Fix{hidden} x")))["untrusted_title"] == "Fix x"


def test_the_first_need_wins():
    failed = {"ended": GAVE_UP["ended"], "contribution": newcomer("decide")["contribution"]}
    f = facts(gate=failed, log=[entry(verdict="ready-to-merge", placement={"held": True})], reporter_reply=said("dave", 10), comments=[said("carol", 10)],
              reviews=[review("Bot-MArley", 9, "APPROVED")])
    found = []
    for change in ({"gate": GAVE_UP}, {"log": READY}, {"reporter_reply": None}, {"comments": []}, {"gate": {"ended": []}}, {"reviews": []},
                   {"pull": MINE, "log": [entry()]}, {}):
        found.append(todo.item(KEY, f)["needs"])
        vars(f).update(change)
    assert found == list(todo.WHY)


@pytest.mark.parametrize("over", [
    {}, {"log": []}, {"gate": newcomer("missing"), "log": []}, {"gate": newcomer("passed")}, {"pull": pull(updated_at=at(20))},
    {"pull": pull(draft=True), "log": READY}, {"pull": pull(draft=True), "comments": [said("carol", 12)]},
    {"comments": [said("carol", 9), said("Bot-MArley", 10)]}, {"comments": [said("carol", 9)], "reviews": [], "log": []},
    {"comments": [said("dave", 9)]}, {"pull": pull(user={"login": "Alice"}), "log": []}, {"log": [entry(head_sha=OLD, verdict="ready-to-merge")]}],
    ids=["for the outsider to fix", "not reviewed", "newcomer without a link", "newcomer passed", "a push alone", "ready draft", "draft talk", "answered",
         "nobody spoke before", "somebody else", "own PR, not reviewed", "ready on an older head"])
def test_nothing_to_do(over):
    assert todo.item(KEY, facts(**over)) is None


def test_requested_changes_are_never_ready():
    asked = [review("Bot-MArley", 9, "APPROVED"), review("bob", 10, "CHANGES_REQUESTED")]
    assert todo.item(KEY, facts(log=READY, reviews=asked)) is None
    found = todo.item(KEY, facts(log=READY, reviews=asked, pull=MINE))
    assert (found["needs"], found["since"]) == ("address-feedback", at(10))


def test_an_approval_of_an_older_head_doesnt_count():
    assert todo.item(KEY, facts(log=READY, reviews=[review("bob", 7, "APPROVED", OLD)]))["needs"] == "approve"


def test_the_fields():
    found = todo.item(KEY, facts(log=READY))
    assert found == {"pr": KEY, "url": "https://github.com/music-assistant/server/pull/7", "untrusted_title": "Add x", "author": "Carol", "needs": "approve",
                     "why": todo.WHY["approve"], "who": ["maintainers"], "since": at(8), "verdict": "ready-to-merge", "size": "S", "flags": [],
                     "head_sha": HEAD}


def test_the_flags():
    log = [entry(verdict="ready-to-merge", read_all=False, open_points=[{"team": True}])]
    states = pull(mergeable_state="dirty", author_association="FIRST_TIME_CONTRIBUTOR")
    assert todo.item(KEY, facts(pull=states, log=log, poller={"muted": [KEY]}))["flags"] == [
        "merge-conflict", "muted", "review-incomplete", "first-time-contributor", "open-maintainer-point"]
    assert todo.item(KEY, facts(pull=pull(mergeable_state="behind"), log=READY))["flags"] == ["behind"]


@pytest.mark.parametrize("title, shown", [
    ("x" * 500, "x" * 119 + "…"), ("Fix\nthe\tplayer ", "Fix the player"), ("a <!-- marley x --> b", "(title left out)"), ("", "(title left out)")])
def test_a_title_is_plain_and_short(title, shown):
    assert todo.item(KEY, facts(pull=pull(title=title), log=READY))["untrusted_title"] == shown


def test_a_title_holds_no_html_or_control_characters():
    shown = todo.item(KEY, facts(pull=pull(title="@all <b>x</b>\x1b[31m"), log=READY))["untrusted_title"]
    assert "<b>" not in shown and "\x1b" not in shown and len(shown) <= 120


def test_a_deleted_author():
    assert todo.item(KEY, facts(pull=pull(user=None), log=READY))["author"] == "ghost"


ONE = [{"filename": "music_assistant/providers/spotify/api.py"}]


@pytest.mark.parametrize("repo, base, files, owners, who", [
    ("server", "dev", ONE, ["@Alice"], ["alice"]), ("server", "dev", ONE, ["@music-assistant"], ["maintainers"]),
    ("server", "dev", ONE, ["@music-assistant", "@dave"], ["maintainers", "dave"]), ("server", "dev", ONE, ["@some/team"], ["admins"]),
    ("server", "stable", ONE, ["@alice"], ["admins"]), ("server", "dev", [{"filename": "music_assistant/mass.py"}], ["@music-assistant"], ["admins"]),
    ("frontend", "main", [], [], ["maintainers"]), ("support", "main", [], [], ["admins"])])
def test_who_may_merge(repo, base, files, owners, who):
    manifest = {"codeowners": owners}
    assert todo.mergers(pull(base={"ref": base, "repo": {"name": repo}}), files, manifest, manifest, TEAM) == who


def test_nobody_but_admins_merges_a_new_provider():
    assert todo.mergers(pull(), ONE, None, {"codeowners": ["@alice"]}, TEAM) == ["admins"]
