"""Tests of support_fix, and of how support_act carries a fix, on the fake GitHub with server faked too. Run:
python -m pytest scripts/test_support_fix.py"""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import poll_replies as pr  # noqa: E402
import support_act  # noqa: E402
import support_fix  # noqa: E402
import support_publish  # noqa: E402
import support_status  # noqa: E402
from test_support_act import NUMBER, act, asked, entry, fake, labels, ok, says, statuses  # noqa: E402, F401
from test_support_publish import STATE, VISIBLE, tracked, world  # noqa: E402, F401

TRIAGE = "music-assistant/pr-triage"
MERGED, RELEASED = "2026-12-15T10:00:00Z", "2026-12-16T04:40:00Z"


@pytest.fixture
def follow(world, monkeypatch):
    """world after its draft was published, with the responses folder's tree served for the follow."""
    assert support_publish.main() == 0
    behind = pr.api

    def api(method, path, token, body=None, **more):
        if path == f"repos/{TRIAGE}/git/trees/responses:responses":
            return {"tree": [{"path": f"{key}.json"} for key in world.responses]}
        return behind(method, path, token, body, **more)

    monkeypatch.setattr(pr, "api", api)
    world.pull = next(iter(world.server.pulls.values()))
    return world


def follows(fake):
    return support_fix.main()


def merge(fake, pull=None, release=True):
    """Merge the PR into dev; with release, a beta release has the merge commit."""
    server, pull = fake.server, pull or fake.pull
    merged = server.commit("d" * 40, [server.head])
    pull.update(state="closed", merged_at=MERGED, merge_commit_sha=merged)
    if release:
        tagged = server.commit("e" * 40, [merged])
        server.tags["2.11.0rc11"] = tagged
        server.releases = [{"tag_name": "2.11.0.dev2026121603", "draft": True, "published_at": RELEASED},
                           {"tag_name": "2.11.0rc11", "draft": False, "published_at": RELEASED},
                           {"tag_name": "2.11.0rc10", "draft": False, "published_at": "2026-12-15T04:40:00Z"}]
        server.tags["2.11.0rc10"] = server.head


def requests_to_test(fake):
    return [b["body"] for _, b in fake.posted if b["body"].endswith(f"{pr.marker(f'support-7-fix-{fake.pull['number']}', 'issue', 'test')}")]


def shown(fake):
    [status] = statuses(fake)
    return status["body"]


# --- the follow -----------------------------------------------------------------------------------

def test_a_pr_in_review_changes_nothing(follow):
    edits = list(follow.edits)
    assert follows(follow) == 0 and follow.edits == edits and tracked(follow)["stage"] == "review"


def test_a_merge_without_a_release_waits_on_a_maintainer(follow):
    merge(follow, release=False)
    assert follows(follow) == 0
    assert tracked(follow)["stage"] == "merged" and "merged, not in a release yet" in shown(follow)
    assert "**Waiting on:** a maintainer" in shown(follow) and requests_to_test(follow) == []
    assert "needs-attention" in labels(follow) and "waiting-for-user" not in labels(follow)


def test_a_release_with_the_fix_asks_the_reporter_once_to_test_that_build(follow):
    merge(follow)
    assert follows(follow) == 0
    [asked_once] = requests_to_test(follow)
    assert asked_once.startswith(pr.WRITER_NOTE) and "is in 2.11.0rc11, a beta release, which you opt in to" in asked_once
    assert f"music-assistant/server#{follow.pull['number']}" in asked_once and "Please reply here whether it works." in asked_once
    assert tracked(follow) == {"number": follow.pull["number"], "ours": True, "stage": "testing", "build": "2.11.0rc11", "superseded": None}
    assert "**Waiting on:** you" in shown(follow) and "in 2.11.0rc11, to be confirmed" in shown(follow)
    # support's sweep never reminds or closes an issue labelled Fix to be Confirmed
    assert {"Fix to be Confirmed", "waiting-for-user"} <= set(labels(follow)) and "needs-attention" not in labels(follow)
    # Another pass, and another, ask nothing more
    assert follows(follow) == 0 and follows(follow) == 0 and len(requests_to_test(follow)) == 1


def test_a_status_edit_lost_after_the_request_asks_no_second_time(follow, monkeypatch):
    merge(follow)
    real = support_act.write_status

    def lost(*args):
        raise RuntimeError("timed out")

    monkeypatch.setattr(support_act, "write_status", lost)
    assert follows(follow) == 1 and len(requests_to_test(follow)) == 1 and tracked(follow)["stage"] == "review"
    monkeypatch.setattr(support_act, "write_status", real)
    assert follows(follow) == 0 and len(requests_to_test(follow)) == 1 and tracked(follow)["stage"] == "testing"


@pytest.mark.parametrize("build, channel", [("2.11.0.dev2026121603", "a nightly release, which you opt in to"),
                                            ("2.11.0", "a stable release.")])
def test_the_channel_of_the_build(build, channel):
    fix = {"number": 9000, "ours": True, "stage": "testing", "build": build, "superseded": None}
    assert f"is in {build}, {channel}" in support_fix.test_request(fix)


def test_a_release_without_the_merge_commit_is_not_the_build(follow):
    merge(follow)
    follow.server.tags["2.11.0rc11"] = follow.server.head
    assert follows(follow) == 0 and tracked(follow)["stage"] == "merged" and requests_to_test(follow) == []


def test_a_pr_closed_unmerged_waits_on_a_maintainer_and_asks_nobody(follow):
    follow.pull["state"] = "closed"
    assert follows(follow) == 0
    assert tracked(follow)["stage"] == "closed" and "closed without merging" in shown(follow) and requests_to_test(follow) == []
    assert "**Waiting on:** a maintainer" in shown(follow) and "needs-attention" in labels(follow)


def test_a_merged_pr_that_names_the_issue_supersedes_a_closed_one(follow):
    follow.pull["state"] = "closed"
    follows(follow)
    server = follow.server
    other = {"number": 4242, "state": "closed", "merged_at": None, "merge_commit_sha": None, "head": {"label": "carol:fix"}}
    server.pulls[4242] = other
    merge(follow, other)
    server.search = [{"number": 4242, "state": "closed", "user": {"id": 5}, "body": "Closes music-assistant/support#7",
                      "pull_request": {"merged_at": MERGED}}]
    assert follows(follow) == 0
    assert tracked(follow) == {"number": 4242, "ours": False, "stage": "testing", "build": "2.11.0rc11", "superseded": follow.pull["number"]}
    assert f"in place of music-assistant/server#{follow.pull['number']}" in shown(follow)
    assert [b for _, b in follow.posted if "support-7-fix-4242" in b["body"]]


@pytest.mark.parametrize("setup", [
    lambda w: w.support["issues"]["7"].update(muted=True),
    lambda w: w.issues[NUMBER]["labels"].append({"name": "triage/skip"}),
    lambda w: statuses(w)[0].update(body=support_status.render({**support_status.parse(statuses(w)[0]["body"]), "took_over": True}, VISIBLE)),
])
def test_muted_held_and_taken_over_issues_are_left_alone(follow, setup):
    merge(follow)
    setup(follow)
    body = shown(follow)
    assert follows(follow) == 0 and shown(follow) == body and requests_to_test(follow) == []


def test_a_fix_the_status_lost_is_linked_from_the_entry(follow):
    statuses(follow)[0]["body"] = support_status.render(STATE, VISIBLE)
    assert follows(follow) == 0 and tracked(follow)["number"] == follow.pull["number"] and tracked(follow)["stage"] == "review"


@pytest.mark.parametrize("name", ["SUPPORT_ISSUES", "SUPPORT_PUBLISH"])
def test_a_switch_off_follows_nothing(follow, monkeypatch, name):
    merge(follow)
    monkeypatch.setenv(name, "off")
    calls = len(follow.calls)
    assert follows(follow) == 0 and len(follow.calls) == calls and requests_to_test(follow) == []


# --- what act does with a fix ---------------------------------------------------------------------

def in_stage(fake, stage):
    [status] = statuses(fake)
    state = support_status.parse(status["body"])
    status["body"] = support_status.render({**state, "fix_pr": {**state["fix_pr"], "stage": stage, "build": "2.11.0rc11"}}, VISIBLE)


def reply(fake, verdict, waiting="reporter", rid="support-7-reply-801"):
    status = {"summary": "Thanks.", "waiting_on": waiting, "cause": None}
    return act(fake, ok(says(verdict=verdict, state="waiting-for-user", status=status, reply="Thanks for testing.")),
               request=asked(request_id=rid, comments=[{"id": 801, "by": "dave", "role": "reporter"}]))


def test_an_answer_keeps_the_fix_and_waits_on_a_maintainer_while_there_is_no_build(follow):
    assert reply(follow, "NEEDS_REPORTER_INFO")["outcome"] == "done"
    assert tracked(follow)["stage"] == "review" and "**Waiting on:** a maintainer" in shown(follow)
    assert "needs-attention" in labels(follow) and "waiting-for-user" not in labels(follow)


@pytest.mark.parametrize("verdict, stage, words", [("FTBC_CONFIRMED", "confirmed", "confirmed working in 2.11.0rc11"),
                                                   ("FTBC_STILL_BROKEN", "still-broken", "still broken in 2.11.0rc11")])
def test_the_reporters_word_on_the_build_ends_the_test_and_hands_back_to_a_maintainer(follow, verdict, stage, words):
    in_stage(follow, "testing")
    reply(follow, verdict)
    assert tracked(follow)["stage"] == stage and words in shown(follow) and "**Waiting on:** a maintainer" in shown(follow)
    assert follow.issues[NUMBER]["state"] == "open" and "needs-attention" in labels(follow)
    assert "Fix to be Confirmed" not in labels(follow) and "waiting-for-user" not in labels(follow)
    # The follow asks nothing again once they answered
    merge(follow)
    assert follows(follow) == 0 and requests_to_test(follow) == [] and tracked(follow)["stage"] == stage


def test_another_answer_while_testing_keeps_waiting_as_the_writer_says(follow):
    in_stage(follow, "testing")
    reply(follow, "NEEDS_REPORTER_INFO")
    assert tracked(follow)["stage"] == "testing" and "**Waiting on:** you" in shown(follow)


def test_a_held_answer_leaves_the_fix_as_it_was(follow):
    in_stage(follow, "testing")
    act(follow, ok(says(verdict="FTBC_CONFIRMED"), check="hold"), request=asked(request_id="support-7-reply-802"))
    assert tracked(follow)["stage"] == "testing"


def test_a_takeover_is_kept_in_the_status(follow):
    act(follow, ok(says(team_took_over=True, reply=None)), request=asked(request_id="support-7-reply-803"))
    assert support_status.parse(shown(follow))["took_over"] is True and tracked(follow)["stage"] == "review"


def test_an_issue_that_follows_a_fix_claims_no_second_replay(follow, monkeypatch):
    monkeypatch.setenv("GITHUB_RUN_ID", "99")
    act(follow, ok(says(verdict="LIKELY_CAUSE", reproduce=support_act.SLEEP_PLAN)), request=asked(request_id="support-7-reply-804"))
    assert "replay_run" not in entry(follow, "support-7-reply-804")


def test_a_maintainers_merged_fix_supersedes_the_draft_while_it_is_still_open(follow):
    server = follow.server
    other = {"number": 4242, "state": "closed", "merged_at": None, "merge_commit_sha": None, "head": {"label": "alice:fix"}}
    server.pulls[4242] = other
    merge(follow, other)
    server.search = [{"number": 4242, "state": "closed", "user": {"login": "alice", "id": 5}, "body": "Closes music-assistant/support#7",
                      "pull_request": {"merged_at": MERGED}}]
    assert follows(follow) == 0 and follow.pull["state"] == "open"
    assert tracked(follow)["number"] == 4242 and tracked(follow)["superseded"] == follow.pull["number"]


def test_a_strangers_open_pr_supersedes_nothing(follow):
    follow.pull["state"] = "closed"
    follow.server.search = [{"number": 4243, "state": "open", "user": {"login": "mallory", "id": 6},
                             "body": "Closes music-assistant/support#7", "pull_request": {"merged_at": None}}]
    assert follows(follow) == 0 and tracked(follow)["number"] == follow.pull["number"] and tracked(follow)["stage"] == "closed"


def test_a_pr_merged_before_the_draft_was_opened_only_mentioned_the_issue(follow):
    follow.server.search = [{"number": 4244, "state": "closed", "user": {"login": "alice", "id": 5},
                             "body": "Related to music-assistant/support#7", "pull_request": {"merged_at": "2026-12-01T10:00:00Z"}}]
    assert follows(follow) == 0 and tracked(follow)["number"] == follow.pull["number"] and tracked(follow)["stage"] == "review"
    follow.pull["state"] = "closed"
    assert follows(follow) == 0 and tracked(follow)["number"] == follow.pull["number"] and tracked(follow)["stage"] == "closed"
