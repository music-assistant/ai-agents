"""Tests of support_publish on the fake GitHub, with server faked too. Run:
python -m pytest scripts/test_support_publish.py"""

import hashlib
import json
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import poll_replies as pr  # noqa: E402
import responses  # noqa: E402
import support_act  # noqa: E402
import support_publish as publish  # noqa: E402
import support_replay as replay  # noqa: E402
import support_status  # noqa: E402
from fake_github import FakeServer, comment  # noqa: E402
from test_support_act import NUMBER, RID, TOKENS, entry, fake, labels, statuses  # noqa: E402, F401

RUN = "12"
SOURCE = "        self.mass.players.update_sleep_timer(queue.queue_id, mode, expires_at)\n"
BRANCH = f"marley/support-{NUMBER}"
STATE = {"v": 1, "verdict": "LIKELY_CAUSE", "confidence": "likely", "waiting_on": "reporter", "asks": 0, "last_comment": 501,
         "fix_pr": None, "repro": None, "body": "b0dy5ha", "updated": "2026-12-08T10:00:00Z", "took_over": False}
VISIBLE = {"summary": "Likely the end-of-item timer.", "waiting_on": "reporter", "cause": "The next item was already queued."}
CLOSING = re.compile(r"(?i)\b(close[sd]?|fix(e[sd])?|resolve[sd]?)\b:?\s+(https://github\.com/\S+/issues/\d+|[\w.-]*/?[\w.-]*#\d+)")


@pytest.fixture
def world(fake, monkeypatch, tmp_path):
    """fake's support#7, whose entry claimed run 12 for replay and whose status waits on dave; server's dev, and the
    evidence a passing candidate leaves."""
    for name in ("SUPPORT_REPLAY", "SUPPORT_PUBLISH"):
        monkeypatch.setenv(name, "on")
    for name, value in {"ISSUE": str(NUMBER), "REQUEST_ID": RID, "GITHUB_RUN_ID": RUN, "EVIDENCE": str(tmp_path / "evidence"),
                        "BOT_TOKEN": "bot", "STATE_TOKEN": "state"}.items():
        monkeypatch.setenv(name, value)
    fake.responses["support-7"] = [{"request_id": RID, "issue": NUMBER, "attempt": 1, "outcome": "done", "posted": ["link"],
                                    "replay_run": RUN, "verdict": "LIKELY_CAUSE"}]
    status = comment(600, "support", NUMBER, support_status.render(STATE, VISIBLE), on="issues")
    status["user"] = {"login": "Bot-MArley", "id": pr.BOT_ID, "type": "User"}
    fake.add(status)
    server = FakeServer(SOURCE, replay.SOURCE)
    server.install(monkeypatch, pr.api)
    fake.server, fake.evidence = server, tmp_path / "evidence"
    evidence(fake)
    return fake


def evidence(fake, **change):
    folder = fake.evidence
    folder.mkdir(exist_ok=True)
    changed = replay.candidate(SOURCE)
    result = {"issue": NUMBER, "run": int(RUN), "request_id": RID, "recipe": "prequeued-sleep", "state": "candidate-passed",
              "stage": "candidate", "revision": fake.server.head, "test_sha256": hashlib.sha256(replay.REGRESSION.encode()).hexdigest(),
              "baseline": "missing-stop", "regression": "passed", "existing": "passed"} | change
    (folder / "result.json").write_text(json.dumps(result, indent=2) + "\n")
    (folder / replay.TEST).write_bytes(replay.REGRESSION.encode())
    (folder / "candidate.diff").write_bytes(replay.diff_of(SOURCE, changed))


def run(fake):
    return publish.main()


def tracked(fake):
    [status] = statuses(fake)
    return support_status.fix_of(support_status.parse(status["body"]))


def server_writes(fake):
    return [w for w in fake.server.writes if "/pulls" in w or "/git/" in w]


# --- publishing -----------------------------------------------------------------------------------

def test_a_passing_candidate_becomes_one_draft_with_the_tested_files_linked_both_ways(world):
    assert run(world) == 0
    server = world.server
    [pull] = server.pulls.values()
    assert pull["draft"] is True and pull["head"]["label"] == f"music-assistant:{BRANCH}" and pull["title"] == publish.TITLE
    # One commit on dev's head, holding exactly what was tested
    head = server.refs[BRANCH]
    assert server.commits[head]["parents"] == [server.head]
    tree = server.trees[server.commits[head]["tree"]]
    assert tree["base"] == server.commits[server.head]["tree"]
    assert tree["files"] == {replay.SOURCE: replay.candidate(SOURCE), publish.TEST_PATH: replay.REGRESSION}
    # The issue links the PR, waits on a maintainer and leaves the sweep's label
    fix = tracked(world)
    assert fix == {"number": pull["number"], "ours": True, "stage": "review", "build": None, "superseded": None}
    [status] = statuses(world)
    assert f"**Fix:** [music-assistant/server#{pull['number']}]({support_status.PULLS}{pull['number']}), in review" in status["body"]
    assert "**Waiting on:** a maintainer" in status["body"] and "The next item was already queued." in status["body"]
    assert "needs-attention" in labels(world) and "waiting-for-user" not in labels(world)
    assert entry(world)["publish"] == {"state": "published", "time": entry(world)["publish"]["time"], "pr": pull["number"]}
    assert entry(world)["posted"] == ["link"] and entry(world)["replay_run"] == RUN


def test_the_body_is_servers_template_attributed_with_sanitized_evidence_and_no_closing_reference(world):
    run(world)
    [pull] = world.server.pulls.values()
    body = pull["body"]
    assert body.startswith(pr.WRITER_NOTE + "\n\n# What does this implement/fix?")
    assert "- related issue https://github.com/music-assistant/support/issues/7" in body and not CLOSING.search(body)
    assert "- [x] Bugfix" in body and body.count("- [x]") == 1
    assert f"https://github.com/music-assistant/pr-triage/actions/runs/{RUN}" in body and world.server.head in body
    assert hashlib.sha256(replay.REGRESSION.encode()).hexdigest() in body
    # Nothing the issue or a model wrote: no reporter, no comment, no summary
    for said in ("dave", "Here is more.", "The radio stops", VISIBLE["summary"], VISIBLE["cause"]):
        assert said not in body
    assert "Co-Authored" not in body and "Generated with" not in body


def test_the_same_run_again_and_a_later_request_open_no_second_pr(world, monkeypatch):
    assert run(world) == 0
    first = dict(world.server.pulls)
    writes = list(world.server.writes)
    # The same run's entry says it was published: nothing is written again
    assert run(world) == 0 and world.server.writes == writes
    # A later request of the issue claims another run: the PR from the branch is found, not opened again
    world.responses["support-7"].append({"request_id": "support-7-reply-777", "issue": NUMBER, "attempt": 1, "outcome": "done",
                                         "replay_run": "13"})
    monkeypatch.setenv("REQUEST_ID", "support-7-reply-777")
    monkeypatch.setenv("GITHUB_RUN_ID", "13")
    for path in world.evidence.iterdir():
        path.unlink()
    evidence(world, run=13, request_id="support-7-reply-777")
    assert run(world) == 0 and world.server.pulls == first and len(statuses(world)) == 1


def test_a_closed_pr_from_the_branch_is_never_opened_again(world):
    run(world)
    [pull] = world.server.pulls.values()
    pull["state"] = "closed"
    world.responses["support-7"][0].pop("publish")
    statuses(world)[0]["body"] = support_status.render(STATE, VISIBLE)
    writes = len(world.server.writes)
    assert run(world) == 0 and len(world.server.pulls) == 1 and world.server.writes[writes:] == []
    assert tracked(world)["stage"] == "closed" and "**Waiting on:** a maintainer" in statuses(world)[0]["body"]


def test_a_lost_answer_to_the_pr_is_found_not_opened_twice(world):
    world.server.lost = {f"POST repos/{pr.ORG}/server/pulls"}
    assert run(world) == 0 and len(world.server.pulls) == 1
    assert tracked(world)["number"] == next(iter(world.server.pulls))


def test_an_attempt_that_stopped_after_its_commit_is_finished_with_that_commit(world):
    world.server.refused = {f"POST repos/{pr.ORG}/server/pulls": 502}
    assert run(world) == 1 and world.server.pulls == {} and entry(world).get("publish") is None
    made = world.server.refs[BRANCH]
    world.server.refused = {}
    assert run(world) == 0 and world.server.refs[BRANCH] == made and len(world.server.pulls) == 1
    assert sum(w.endswith("/git/commits") for w in world.server.writes) == 1


def test_a_branch_left_at_an_older_dev_commit_moves_on_to_the_new_one(world):
    server = world.server
    old = server.head
    server.head = server.commit("b" * 40, [old])
    server.files[(server.head, replay.SOURCE)] = SOURCE
    server.refs[BRANCH] = old
    for path in world.evidence.iterdir():
        path.unlink()
    evidence(world)
    assert run(world) == 0 and server.commits[server.refs[BRANCH]]["parents"] == [server.head]


@pytest.mark.parametrize("theirs", ["someone's commit", "other files on dev's head"])
def test_a_branch_with_anything_else_on_it_is_never_overwritten(world, theirs):
    server = world.server
    other = server.commit("c" * 40, [server.head] if theirs != "someone's commit" else [])
    server.refs[BRANCH] = other
    assert run(world) == 1
    assert server.refs[BRANCH] == other and server.pulls == {} and entry(world)["publish"]["reason"] == "branch"
    assert tracked(world) is None and "Bot-MArley didn't publish a fix (branch) for support#7 (support-7-reply-501)" in world.discord


def found(number, login, body, state="open", merged_at=None):
    return {"number": number, "state": state, "user": {"login": login, "id": number}, "body": body, "pull_request": {"merged_at": merged_at}}


@pytest.mark.parametrize("item, stage", [
    (found(77, "Alice", "For https://github.com/music-assistant/support/issues/7."), "review"),
    (found(78, "mallory", "Closes music-assistant/support#7", "closed", "2026-12-15T10:00:00Z"), "merged")])
def test_a_maintainers_open_pr_or_a_merged_pr_that_names_the_issue_is_followed_instead(world, item, stage):
    world.server.search = [found(55, "alice", "Fixes music-assistant/support#7", "closed"),
                           found(66, "alice", "See music-assistant/support#70"), item]
    # Merged on a branch dev doesn't have yet, as a fix merged after the replay's commit would be
    world.server.pulls[78] = {"number": 78, "merged_at": "2026-12-15T10:00:00Z", "merge_commit_sha": world.server.commit("f" * 40, []),
                              "head": {"label": "mallory:fix"}}
    assert run(world) == 0
    assert set(world.server.pulls) == {78} and world.server.refs == {} and server_writes(world) == []
    assert tracked(world) == {"number": item["number"], "ours": False, "stage": stage, "build": None, "superseded": None}
    assert entry(world)["publish"]["state"] == "existing" and entry(world)["publish"]["pr"] == item["number"]


def test_a_strangers_open_pr_that_names_the_issue_doesnt_stop_the_draft(world):
    world.server.search = [found(77, "mallory", "Fixes https://github.com/music-assistant/support/issues/7")]
    assert run(world) == 0 and len(world.server.pulls) == 1 and tracked(world)["ours"] is True


# --- what publishes nothing -----------------------------------------------------------------------

def bad(world, word):
    before = labels(world)
    assert run(world) == 1
    assert world.server.pulls == {} and world.server.refs == {} and server_writes(world) == []
    assert tracked(world) is None and labels(world) == before
    assert any(f"({word})" in line for line in world.discord) and all("Here is more" not in line for line in world.discord)


@pytest.mark.parametrize("change", [
    {"state": "reproduced"}, {"issue": 8}, {"run": 11}, {"request_id": "support-7-reply-502"}, {"recipe": "other"},
    {"existing": "test-failed"}, {"regression": "failed"}, {"baseline": "passed"}, {"test_sha256": "0" * 64}, {"issue": True},
    {"run": "12"}, {"extra": 1}])
def test_evidence_that_isnt_exactly_a_passing_candidate_publishes_nothing(world, change):
    evidence(world, **change)
    bad(world, "evidence")
    assert entry(world)["publish"]["state"] == "refused" and entry(world)["publish"]["reason"] == "evidence"


@pytest.mark.parametrize("how", ["diff", "test", "extra file", "missing file", "large", "no folder", "not json"])
def test_altered_or_missing_files_publish_nothing(world, how):
    folder = world.evidence
    if how == "diff":
        (folder / "candidate.diff").write_bytes(b"--- a\n+++ b\n+import os\n")
    elif how == "test":
        (folder / replay.TEST).write_bytes(replay.REGRESSION.encode() + b"\nimport os\n")
    elif how == "extra file":
        (folder / "run.sh").write_text("echo hi\n")
    elif how == "missing file":
        (folder / "candidate.diff").unlink()
    elif how == "large":
        (folder / "result.json").write_text(" " * (publish.MAX_EVIDENCE + 1))
    elif how == "not json":
        (folder / "result.json").write_text("{")
    else:
        for path in folder.iterdir():
            path.unlink()
        folder.rmdir()
    bad(world, "evidence")


def test_evidence_of_a_dev_that_moved_on_is_stale(world):
    world.server.head = world.server.commit("b" * 40, [world.server.head])
    world.server.files[(world.server.head, replay.SOURCE)] = SOURCE
    bad(world, "stale")


def test_a_server_source_the_recipe_cant_change_publishes_nothing(world):
    world.server.files[(world.server.head, replay.SOURCE)] = "nothing to anchor on\n"
    bad(world, "server")


@pytest.mark.parametrize("repo", [None, {"permissions": {"push": False}}, {"permissions": {"pull": True}}, {}])
def test_unless_bot_marley_can_push_to_server_nothing_is_published(world, repo):
    world.server.repo = repo
    bad(world, "permission")


def test_github_refusing_the_bots_writes_fails_without_a_pr_or_a_status(world):
    world.server.refused = {"POST repos/music-assistant/server/git/refs": 403}
    assert run(world) == 1 and world.server.pulls == {} and tracked(world) is None
    assert any("(failed: RuntimeError 403)" in line for line in world.discord)


@pytest.mark.parametrize("setup, word", [
    (lambda w: w.responses["support-7"][0].update(replay_run="11"), "unclaimed"),
    (lambda w: w.responses["support-7"][0].update(outcome="held"), "unclaimed"),
    (lambda w: w.responses.pop("support-7"), "unclaimed"),
    (lambda w: w.support["issues"]["7"].update(muted=True), "muted"),
    (lambda w: w.issues[NUMBER]["labels"].append({"name": "triage/hold"}), "held"),
    (lambda w: w.issues[NUMBER].update(state="closed"), "closed"),
])
def test_an_unclaimed_muted_held_or_closed_issue_publishes_nothing(world, setup, word):
    setup(world)
    bad(world, word)


def test_a_maintainer_takeover_publishes_nothing(world):
    [status] = statuses(world)
    status["body"] = support_status.render({**STATE, "took_over": True}, VISIBLE)
    assert run(world) == 1 and world.server.pulls == {} and entry(world)["publish"]["reason"] == "taken-over"


@pytest.mark.parametrize("name", ["SUPPORT_ISSUES", "SUPPORT_REPLAY", "SUPPORT_PUBLISH"])
def test_any_switch_off_publishes_nothing_and_reads_nothing(world, monkeypatch, name):
    monkeypatch.setenv(name, "On")
    calls = len(world.calls)
    assert run(world) == 0 and world.server.writes == [] and len(world.calls) == calls and "publish" not in entry(world)


@pytest.mark.parametrize("name, value", [("ISSUE", "8"), ("ISSUE", "7 "), ("REQUEST_ID", "support-7-reply-50x"), ("GITHUB_RUN_ID", "0")])
def test_inputs_that_dont_belong_together_publish_nothing(world, monkeypatch, name, value):
    monkeypatch.setenv(name, value)
    assert run(world) == 1 and world.server.writes == [] and "publish" not in entry(world)


def test_a_lost_status_edit_leaves_the_published_fix_in_the_entry_for_the_follow(world, monkeypatch):
    def lost(*args):
        raise RuntimeError("timed out")

    monkeypatch.setattr(support_act, "write_status", lost)
    assert run(world) == 1 and len(world.server.pulls) == 1
    assert entry(world)["publish"]["state"] == "published" and tracked(world) is None


def test_an_attempt_stopped_after_its_commit_is_finished_on_a_dev_that_moved_on(world):
    server = world.server
    server.refused = {f"POST repos/{pr.ORG}/server/pulls": 502}
    assert run(world) == 1 and server.pulls == {}
    stranded = server.refs[BRANCH]
    server.refused = {}
    server.head = server.commit("b" * 40, [server.head])
    server.files[(server.head, replay.SOURCE)] = SOURCE
    for path in world.evidence.iterdir():
        path.unlink()
    evidence(world)
    assert run(world) == 0 and len(server.pulls) == 1
    assert server.refs[BRANCH] != stranded and server.commits[server.refs[BRANCH]]["parents"] == [server.head]


def test_a_branch_someone_moves_while_it_is_written_is_refused_not_overwritten(world):
    server = world.server

    def moved():
        server.refs[BRANCH] = server.commit("c" * 40, [])

    real = server.on_git

    def on_git(method, rest, body):
        result = real(method, rest, body)
        if rest == "git/commits":
            moved()
        return result

    server.on_git = on_git
    assert run(world) == 1 and server.pulls == {} and entry(world)["publish"]["reason"] == "branch"


def test_a_merged_pr_dev_already_had_when_the_bug_reproduced_doesnt_stop_the_draft(world):
    server = world.server
    old = server.commit("f" * 40, [])
    server.commits[server.head]["parents"] = [old]
    server.pulls[79] = {"number": 79, "merged_at": "2026-12-01T10:00:00Z", "merge_commit_sha": old, "head": {"label": "alice:logging"}}
    server.search = [found(79, "alice", "Related to music-assistant/support#7", "closed", "2026-12-01T10:00:00Z")]
    assert run(world) == 0 and tracked(world)["ours"] is True and len(server.pulls) == 2


def test_a_maintainers_commit_on_an_older_dev_is_never_moved_even_with_the_bots_message(world):
    server = world.server
    old = server.head
    server.head = server.commit("b" * 40, [old])
    server.files[(server.head, replay.SOURCE)] = SOURCE
    for path in world.evidence.iterdir():
        path.unlink()
    evidence(world)
    theirs = server.commit("e" * 40, [old], f"{publish.TITLE}\n\nRelated to music-assistant/support#7.")
    server.refs[BRANCH] = theirs
    assert run(world) == 1 and server.refs[BRANCH] == theirs and entry(world)["publish"]["reason"] == "branch"


def test_a_push_while_a_stranded_commit_is_moved_on_is_left_alone(world):
    server = world.server
    server.refused = {f"POST repos/{pr.ORG}/server/pulls": 502}
    assert run(world) == 1
    server.refused = {}
    server.head = server.commit("b" * 40, [server.head])
    server.files[(server.head, replay.SOURCE)] = SOURCE
    for path in world.evidence.iterdir():
        path.unlink()
    evidence(world)
    real = server.on_git

    def on_git(method, rest, body):
        result = real(method, rest, body)
        if rest == "git/commits":
            server.refs[BRANCH] = server.commit("d" * 40, [server.refs[BRANCH]])
        return result

    server.on_git = on_git
    assert run(world) == 1 and server.pulls == {} and entry(world)["publish"]["reason"] == "branch"
    assert server.commits[server.refs[BRANCH]]["tree"] == "d" * 40
