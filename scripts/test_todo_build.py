"""Tests for todo_build.py: which PRs it reads again and what it writes. Run: python -m pytest scripts/test_todo_build.py"""

import base64
import json
import re
import sys
from datetime import timedelta
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import dashboard_build  # noqa: E402
import needs_triage  # noqa: E402
import poll_replies as pr  # noqa: E402
import todo_build as build  # noqa: E402
from fake_github import comment  # noqa: E402
from test_dashboard_build import TRIAGE, Fake, b64, pull, push_entry  # noqa: E402

LATER = "2026-12-05T09:00:00Z"
FILES = {f"repos/{TRIAGE}/contents/todo.json", f"repos/{TRIAGE}/contents/cache.json"}


class TodoFake(Fake):
    """The dashboard tests' GitHub with the branch todo and its two files."""

    def __init__(self):
        super().__init__()
        self.sent_by = []  # (method, path, token, body) of every call that isn't a read

    def api(self, method, path, token, body=None, accept=None, raw=False, errors="strict"):
        if method != "GET":
            self.sent_by.append((method, path, token, body))
        return super().api(method, path, token, body, accept, raw, errors)

    def _triage(self, method, rest, body, raw, query=""):
        if rest == "branches/todo":
            return {"name": "todo"} if "todo" in self.branches else None
        if rest == "contents/todo.json" or rest == "contents/cache.json" and (body or {}).get("branch", query) in ("todo", "ref=todo"):
            path = rest.removeprefix("contents/")
            if method == "GET":
                text = self.texts.get(("todo", path))
                return text if raw or text is None else {"content": b64(text), "sha": self.text_shas[("todo", path)]}
            assert "todo" in self.branches and body.get("sha") == self.text_shas.get(("todo", path))
            self.texts[("todo", path)] = base64.b64decode(body["content"]).decode()
            self.text_shas[("todo", path)] = f"t{len(self.puts)}"
            return {"content": {"sha": self.text_shas[("todo", path)]}}
        return super()._triage(method, rest, body, raw, query)

    def todo(self):
        text = self.texts.get(("todo", "todo.json"))
        return text and json.loads(text)

    def needs(self):
        return {item["pr"]: item["needs"] for item in self.todo()["items"]}


def ready(gh, number, **over):
    gh.responses[f"server-{number}"] = [push_entry(number, verdict="ready-to-merge", **over)]


@pytest.fixture
def gh(monkeypatch):
    """server#1, ready since 07:00, server#2, ready since 06:00, and server#3, waiting for its author."""
    for name, value in (("TODO_FILE", "on"), ("GITHUB_REPOSITORY", TRIAGE), ("BOT_TOKEN", "bot"), ("STATE_TOKEN", "state")):
        monkeypatch.setenv(name, value)
    monkeypatch.delenv("DRY_RUN", raising=False)
    gh = TodoFake()
    gh.prs = {f"server#{n}": pull(n) for n in (1, 2, 3)}
    ready(gh, 1)
    ready(gh, 2, time="2026-12-05T06:00:00+00:00")
    gh.responses["server-3"] = [push_entry(3)]
    for target in (pr, needs_triage):
        monkeypatch.setattr(target, "api", gh.api)
    monkeypatch.setattr(pr, "clock", lambda: gh.now)
    monkeypatch.setattr(pr, "CALLS_LEFT", {})
    yield gh
    for method, path, token, body in gh.sent_by:  # whatever a test does, only these are ever sent
        assert token == "state"
        assert method == "PUT" and path in FILES and body["branch"] == "todo" or (
            method == "POST" and path == f"repos/{TRIAGE}/git/refs" and body["ref"] == "refs/heads/todo")


def run(gh, minutes=0):
    """One run, so many minutes later: the calls it made and the paths it wrote."""
    gh.now += timedelta(minutes=minutes)
    calls, puts = len(gh.calls), len(gh.puts)
    assert build.main() == 0
    return gh.calls[calls:], [path.rpartition("/")[2] for path, _ in gh.puts[puts:]]


def read(calls):
    """The numbers of server's PRs that were read one by one."""
    return {int(m.group(1)) for c in calls if (m := re.search(r"/server/pulls/(\d+)(?:\?|$)", c))}


@pytest.mark.parametrize("value", [None, "", "true", "ON"])
def test_off_unless_on(gh, monkeypatch, value):
    monkeypatch.delenv("TODO_FILE") if value is None else monkeypatch.setenv("TODO_FILE", value)
    assert build.main() == 0
    assert gh.calls == []


def test_the_first_run_builds_everything(gh):
    calls, puts = run(gh)
    assert read(calls) == {1, 2, 3} and puts == ["todo.json", "cache.json"]
    found = gh.todo()
    assert (found["version"], found["checked_at"]) == (1, gh.now.isoformat(timespec="seconds")) and "untrusted_title" in found["note"]
    assert [item["pr"] for item in found["items"]] == ["server#2", "server#1"]


def test_an_unchanged_pr_isnt_read_again(gh):
    run(gh)
    calls, puts = run(gh, 5)
    assert read(calls) == set() and puts == []


def test_a_changed_pr_is_rebuilt(gh):
    run(gh)
    gh.prs["server#3"]["updated_at"] = LATER
    gh.comments["server"].append({**comment(5, "server", 3, "Done, please look.", login="carol"), "created_at": LATER})
    gh.reviews["server#3"] = [{"user": {"login": "Bot-MArley"}, "submitted_at": "2026-12-05T08:00:00Z", "state": "COMMENTED", "commit_id": "a" * 40}]
    calls, puts = run(gh, 5)
    assert read(calls) == {3} and puts == ["todo.json", "cache.json"] and gh.needs()["server#3"] == "answer-author"


def test_a_new_contribution_status_rebuilds(gh, monkeypatch):
    run(gh)
    records = {"server#3": {"status": "decide", "at": LATER}}
    real = needs_triage.read_json
    monkeypatch.setattr(needs_triage, "read_json", lambda repo, path, ref, token: ({"contribution": {"prs": records}}, "g1")
                        if path == needs_triage.GATE_PATH else real(repo, path, ref, token))
    calls, _ = run(gh, 5)
    assert read(calls) == {3} and gh.needs()["server#3"] == "decide-newcomer"


def test_a_closed_pr_leaves(gh):
    run(gh)
    gh.prs["server#2"]["state"] = "closed"
    calls, _ = run(gh, 5)
    assert read(calls) == set() and gh.needs() == {"server#1": "approve"}


def test_a_failed_listing_keeps_its_items_and_the_time_of_the_last_look(gh):
    run(gh)
    looked = gh.todo()["checked_at"]
    gh.broken.add(f"GET repos/{pr.ORG}/server/pulls?")
    run(gh, 90)
    assert set(gh.needs()) == {"server#1", "server#2"} and gh.todo()["checked_at"] == looked
    gh.broken.clear()
    run(gh, 5)
    assert gh.todo()["checked_at"] == gh.now.isoformat(timespec="seconds")


def test_nothing_is_published_before_everything_was_listed(gh):
    gh.broken.add(f"GET repos/{pr.ORG}/frontend/pulls?")
    run(gh)
    assert gh.todo() is None
    gh.broken.clear()
    calls, _ = run(gh, 5)
    assert read(calls) == set() and set(gh.needs()) == {"server#1", "server#2"}


def test_a_failed_pr_keeps_its_item_and_is_tried_again(gh):
    run(gh)
    gh.prs["server#1"]["updated_at"], gh.prs["server#1"]["title"] = LATER, "New title"
    gh.broken.add(f"GET repos/{pr.ORG}/server/pulls/1/reviews")
    run(gh, 5)
    assert next(i for i in gh.todo()["items"] if i["pr"] == "server#1")["untrusted_title"] == "PR 1"
    gh.broken.clear()
    calls, _ = run(gh, 5)
    assert read(calls) == {1}
    assert next(i for i in gh.todo()["items"] if i["pr"] == "server#1")["untrusted_title"] == "New title"


def test_every_hour_the_listed_ones_are_read_again(gh):
    gh.prs["server#4"] = pull(4, created_at="2026-12-05T06:00:00Z", **SUPPORT_PR)
    run(gh)
    assert "server#4" not in gh.needs()
    gh.prs["server#1"]["mergeable_state"] = "dirty"
    gh.comments["support"].append(comment(6, "support", 50, "It works", login="dave"))
    assert read(run(gh, 59)[0]) == set()
    calls, _ = run(gh, 2)
    assert read(calls) == {1, 2, 4} and gh.needs()["server#4"] == "answer-reporter"
    assert next(i for i in gh.todo()["items"] if i["pr"] == "server#1")["flags"] == ["merge-conflict"]
    assert read(run(gh, 5)[0]) == set()


def test_checked_at_moves_hourly(gh):
    run(gh)
    before = gh.todo()
    assert run(gh, 59)[1] == []
    assert "todo.json" in run(gh, 2)[1]
    after = gh.todo()
    assert after.pop("checked_at") > before.pop("checked_at") and after == before


def test_few_calls_left_keeps_the_old_items(gh):
    run(gh)
    looked = gh.todo()["checked_at"]
    gh.prs["server#3"]["updated_at"] = LATER
    pr.CALLS_LEFT["bot"] = str(build.FLOOR - 1)
    calls, _ = run(gh, 90)
    assert read(calls) == set() and gh.todo()["checked_at"] == looked and set(gh.needs()) == {"server#1", "server#2"}
    pr.CALLS_LEFT["bot"] = str(build.FLOOR)
    assert read(run(gh, 5)[0]) == {1, 2, 3}


def test_a_repo_that_cant_be_listed_makes_no_pr_be_read_over_and_over(gh):
    run(gh)
    gh.broken.add(f"GET repos/{pr.ORG}/frontend/pulls?")
    assert read(run(gh, 61)[0]) == {1, 2}
    assert read(run(gh, 5)[0]) == set()


def test_who_may_merge_comes_from_the_providers_manifest(gh, monkeypatch):
    gh.files["server#1"] = ["music_assistant/providers/spotify/api.py"]
    gh.reviews["server#1"] = [{"user": {"login": "bob"}, "submitted_at": LATER, "state": "APPROVED", "commit_id": "a" * 40}]
    monkeypatch.setattr(pr, "manifest_at", lambda name, ref, token: {"codeowners": ["@alice"]} if name == "spotify" else None)
    run(gh)
    found = next(i for i in gh.todo()["items"] if i["pr"] == "server#1")
    assert (found["needs"], found["who"]) == ("merge", ["alice"])


def test_the_file_names_the_prs_that_couldnt_be_read(gh):
    run(gh)
    assert gh.todo()["unread"] == []
    gh.prs["server#3"]["updated_at"] = LATER
    gh.broken.add(f"GET repos/{pr.ORG}/server/pulls/3/reviews")
    run(gh, 5)
    assert gh.todo()["unread"] == ["server#3"]
    gh.broken.clear()
    run(gh, 5)
    assert gh.todo()["unread"] == []


def test_a_manifest_that_is_no_json_leaves_the_merge_to_the_admins(gh, monkeypatch):
    gh.files["server#1"] = ["music_assistant/providers/spotify/manifest.json"]
    gh.reviews["server#1"] = [{"user": {"login": "bob"}, "submitted_at": LATER, "state": "APPROVED", "commit_id": "a" * 40}]
    monkeypatch.setattr(pr, "manifest_at", lambda name, ref, token: {"codeowners": ["@alice"]} if ref == "dev" else json.loads("{"))
    run(gh)
    found = next(i for i in gh.todo()["items"] if i["pr"] == "server#1")
    assert (found["needs"], found["who"]) == ("merge", ["admins"])


def support_reads(calls):
    return [int(m.group(1)) for c in calls if (m := re.search(r"/support/issues/(\d+)/comments", c))]


def test_support_links_count_only_from_the_author_and_the_maintainers(gh):
    link = "https://github.com/music-assistant/support/issues/{}"
    gh.prs["server#4"] = pull(4, created_at=LATER, user={"login": "alice", "type": "User"}, body=link.format(50))
    gh.comments["server"] += [comment(7, "server", 4, link.format(51), login="mallory"), comment(8, "server", 4, link.format(52), login="bob")]
    assert support_reads(run(gh)[0]) == [50, 52]


def test_only_so_many_support_issues_are_read(gh):
    links = " ".join(f"https://github.com/music-assistant/support/issues/{n}" for n in range(1, 100))
    gh.prs["server#4"] = pull(4, created_at=LATER, user={"login": "alice", "type": "User"}, body=links)
    assert len(support_reads(run(gh)[0])) == build.MAX_SUPPORT


def test_a_maintainers_approval_is_enough_to_read_who_may_merge(gh, monkeypatch):
    gh.files["server#3"] = ["music_assistant/providers/spotify/api.py"]
    gh.reviews["server#3"] = [{"user": {"login": "bob"}, "submitted_at": LATER, "state": "APPROVED", "commit_id": "a" * 40}]
    monkeypatch.setattr(pr, "manifest_at", lambda name, ref, token: {"codeowners": ["@alice"]})
    run(gh)
    assert next(i["who"] for i in gh.todo()["items"] if i["pr"] == "server#3") == ["alice"]


SUPPORT_PR = {"user": {"login": "alice", "type": "User"}, "body": "https://github.com/music-assistant/support/issues/50"}


def on_support(gh, *comments):
    """alice's PR of 08:00 on support issue 50, with these (login, time) comments there: what it needs."""
    gh.prs["server#4"] = pull(4, created_at="2026-12-05T08:00:00Z", **SUPPORT_PR)
    gh.comments["support"] += [{**comment(20 + n, "support", 50, "Hi", login=login), "created_at": time} for n, (login, time) in enumerate(comments)]
    run(gh)
    return gh.needs().get("server#4")


def test_a_support_comment_from_before_the_pr_is_no_reply(gh):
    assert on_support(gh, ("dave", "2026-12-04T08:00:00Z")) is None


def test_a_maintainers_support_comment_is_no_reply(gh):
    assert on_support(gh, ("bob", LATER)) is None


def test_an_old_comment_doesnt_hide_a_new_reply(gh):
    assert on_support(gh, ("dave", "2026-12-04T08:00:00Z"), ("bob", "2026-12-05T08:30:00Z"), ("dave", LATER)) == "answer-reporter"
    assert next(i["since"] for i in gh.todo()["items"] if i["pr"] == "server#4") == "2026-12-05T09:00:00+00:00"


def test_a_push_the_gate_gives_up_on_rebuilds(gh, monkeypatch):
    del gh.responses["server-3"]
    run(gh)
    real = needs_triage.read_json
    monkeypatch.setattr(needs_triage, "read_json", lambda repo, path, ref, token: ({"given_up": {"server#3": "a" * 40}}, "g1")
                        if path == needs_triage.GATE_PATH else real(repo, path, ref, token))
    calls, _ = run(gh, 5)
    assert read(calls) == {3} and gh.needs()["server#3"] == "check-review"


def test_few_actions_calls_left_leave_the_rest_to_the_other_workflows(gh):
    run(gh)
    looked = gh.todo()["checked_at"]
    gh.prs["server#3"]["updated_at"] = LATER
    pr.CALLS_LEFT["state"] = str(dashboard_build.CALLS_FLOOR - 1)
    calls, _ = run(gh, 90)
    assert read(calls) == set() and gh.todo()["checked_at"] == looked
    pr.CALLS_LEFT["state"] = str(dashboard_build.CALLS_FLOOR)
    assert read(run(gh, 5)[0]) == {1, 2, 3}


def test_a_deleted_author_stops_nothing(gh):
    gh.prs["server#1"]["user"] = None
    run(gh)
    assert set(gh.needs()) == {"server#1", "server#2"}
