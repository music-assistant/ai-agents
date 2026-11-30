"""End-to-end tests of poll_replies.main() against a fake GitHub. Run: python -m pytest scripts/test_poll_replies_run.py"""

import copy
import io
import json
import os
import sys
from datetime import timedelta

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import poll_replies as pr  # noqa: E402
from fake_github import FakeGitHub, comment  # noqa: E402


@pytest.fixture
def gh(monkeypatch):
    monkeypatch.setenv("GITHUB_REPOSITORY", "music-assistant/pr-triage")
    monkeypatch.setenv("BOT_TOKEN", "bot")
    monkeypatch.setenv("STATE_TOKEN", "state")
    monkeypatch.delenv("POLL_SINCE", raising=False)
    return FakeGitHub()


def test_old_state_starts_from_the_global_position(gh):
    old = pr.NOW - timedelta(minutes=20)
    assert pr.position({"last_seen": old.isoformat()}, "server") == old


def test_positions_are_per_repo_and_capped():
    state = {"last_seen": pr.NOW.isoformat(),
             "positions": {"server": (pr.NOW - timedelta(days=3)).isoformat()}}
    assert pr.position(state, "server") == pr.NOW - timedelta(hours=24)
    assert pr.position(state, "frontend") == pr.NOW


def test_a_repo_that_cant_be_listed_keeps_its_position(gh, monkeypatch):
    before = gh.state["last_seen"]
    gh.broken.add("repos/music-assistant/server/issues/comments")
    gh.run(monkeypatch)
    assert gh.state["positions"]["server"] == before
    assert gh.state["positions"]["frontend"] == pr.NOW.isoformat()


def test_a_comment_missed_by_a_failed_listing_is_found_later(gh, monkeypatch):
    gh.add(comment(5, "server", 1, "@Bot-MArley review", minutes_ago=5))
    gh.broken.add("repos/music-assistant/server/issues/comments")
    gh.run(monkeypatch)
    assert gh.fired == []
    gh.broken.clear()
    gh.run(monkeypatch)
    assert [f["action"] for f in gh.fired] == ["review"]


def test_three_failed_listings_are_reported_once_for_all_repos(gh, monkeypatch):
    gh.broken.add("repos/music-assistant/server/issues/comments")
    gh.broken.add("repos/music-assistant/models/issues/comments")
    for _ in range(4):
        gh.run(monkeypatch)
    assert len(gh.discord) == 1
    assert "server" in gh.discord[0] and "models" in gh.discord[0]


def test_notify_never_pings(monkeypatch):
    sent = []
    monkeypatch.setenv("ALARM_WEBHOOK_URL", "https://example.invalid/hook")
    monkeypatch.setattr(pr.urllib.request, "urlopen", lambda req, timeout: sent.append(json.loads(req.data)) or io.BytesIO())
    pr.notify("@everyone " + "x" * 3000)
    assert sent[0]["allowed_mentions"] == {"parse": []}
    assert len(sent[0]["content"]) == 1900


def test_marker_text():
    assert pr.marker("issue-5", "a" * 40, "review") == "<!-- marley issue-5 aaaaaaaaaaaa review -->"
    assert pr.marker("issue-5", None, "answer") == "<!-- marley issue-5 - answer -->"


def test_a_comment_that_fails_is_handled_at_the_next_poll(gh, monkeypatch):
    gh.add(comment(5, "server", 1, "@Bot-MArley review"))
    gh.broken.add("repos/music-assistant/server/pulls/1")
    gh.run(monkeypatch)
    assert gh.fired == [] and "issue:5" not in gh.state["seen"]
    gh.broken.clear()
    gh.run(monkeypatch)
    assert [f["action"] for f in gh.fired] == ["review"]
    assert gh.state["failed"] == {} and "issue:5" in gh.state["seen"]


def test_three_failed_tries_are_reported_and_dropped(gh, monkeypatch):
    gh.add(comment(5, "server", 1, "@Bot-MArley review"))
    gh.broken.add("repos/music-assistant/server/pulls/1")
    for _ in range(5):
        gh.run(monkeypatch)
        gh.later(6)
    assert len(gh.discord) == 1 and "server/pull/1#issuecomment-5" in gh.discord[0]
    assert "@Bot-MArley review" not in gh.discord[0]
    assert gh.state["failed"] == {} and "issue:5" in gh.state["seen"]


def test_a_comment_deleted_before_its_retry_is_dropped_quietly(gh, monkeypatch):
    gh.add(comment(5, "server", 1, "@Bot-MArley review"))
    gh.broken.add("repos/music-assistant/server/pulls/1")
    gh.run(monkeypatch)
    gh.broken.clear()
    gh.comments["server"].clear()
    gh.run(monkeypatch)
    assert gh.state["failed"] == {} and gh.discord == [] and gh.fired == []


def test_a_poll_that_died_before_saving_doesnt_answer_twice(gh, monkeypatch):
    gh.add(comment(5, "server", 1, "@Bot-MArley help"))
    saved = copy.deepcopy(gh.state)
    gh.run(monkeypatch)
    gh.state = saved
    gh.run(monkeypatch)
    assert len(gh.posted) == 1


def test_only_the_bots_own_marker_counts(gh, monkeypatch):
    gh.add(comment(4, "server", 1, pr.marker("issue-5", None, "answer"), login="mallory"))
    gh.add(comment(5, "server", 1, "@Bot-MArley help"))
    gh.run(monkeypatch)
    assert len(gh.posted) == 1


def test_an_answer_that_cant_be_posted_is_retried(gh, monkeypatch):
    gh.add(comment(5, "server", 1, "@Bot-MArley help"))
    gh.broken.add("POST repos/music-assistant/server/issues/1/comments")
    gh.run(monkeypatch)
    assert gh.state["failed"]["issue:5"]["tries"] == 1
    gh.broken.clear()
    gh.run(monkeypatch)
    assert len(gh.posted) == 1 and gh.state["failed"] == {}


def test_a_failed_comment_is_tried_once_per_poll(gh, monkeypatch):
    gh.add(comment(5, "server", 1, "@Bot-MArley review"))
    gh.broken.add("repos/music-assistant/server/pulls/1")
    gh.run(monkeypatch)
    gh.later(6)
    gh.run(monkeypatch)
    assert gh.state["failed"]["issue:5"]["tries"] == 2 and gh.discord == []


def fail_once(gh, monkeypatch, repo="server", pr_number=1):
    gh.broken.add(f"repos/music-assistant/{repo}/pulls/{pr_number}")
    gh.run(monkeypatch)
    gh.broken.clear()


def bot_comment(id, minutes_ago):
    item = comment(id, "server", 1, "Earlier review", minutes_ago=minutes_ago)
    item["user"] = {"login": "Bot-MArley", "id": pr.BOT_ID, "type": "User"}
    return item


def test_an_answer_that_gets_a_404_is_retried(gh, monkeypatch):
    gh.add(comment(5, "server", 1, "@Bot-MArley help"))
    gh.missing.add("POST repos/music-assistant/server/issues/1/comments")
    gh.run(monkeypatch)
    assert gh.state["failed"]["issue:5"]["tries"] == 1 and "issue:5" not in gh.state["seen"]


def test_a_stop_that_failed_does_not_override_a_later_start(gh, monkeypatch):
    gh.add(comment(4, "server", 1, "@Bot-MArley stop", minutes_ago=3))
    gh.add(comment(5, "server", 1, "@Bot-MArley start", minutes_ago=2))
    gh.broken.add("POST repos/music-assistant/server/issues/1/comments")
    gh.run(monkeypatch)
    assert gh.state["failed"]["issue:5"]["tries"] == 0
    gh.broken.clear()
    gh.run(monkeypatch)
    assert gh.state["muted"] == [] and gh.state["failed"] == {}
    assert len(gh.posted) == 2


def test_a_later_link_wins_over_a_failed_earlier_one(gh, monkeypatch):
    gh.add(comment(4, "server", 1, "@Bot-MArley link backlog#12", minutes_ago=3))
    gh.add(comment(5, "server", 1, "@Bot-MArley link backlog#13", minutes_ago=2))
    gh.broken.add("POST repos/music-assistant/server/issues/1/comments")
    gh.run(monkeypatch)
    gh.broken.clear()
    gh.run(monkeypatch)
    assert gh.state["link_requests"]["server#1"]["issue"] == 13


def test_a_failed_pr_doesnt_hold_back_another_pr(gh, monkeypatch):
    gh.prs["server#2"] = dict(gh.prs["server#1"], number=2)
    gh.add(comment(4, "server", 1, "@Bot-MArley review", minutes_ago=3))
    gh.add(comment(5, "server", 2, "@Bot-MArley review", login="bob", minutes_ago=2))
    gh.broken.add("repos/music-assistant/server/pulls/1")
    gh.run(monkeypatch)
    assert [f["pr"] for f in gh.fired] == [2] and list(gh.state["failed"]) == ["issue:4"]


def test_a_retry_that_fails_again_keeps_the_later_comments_waiting(gh, monkeypatch):
    gh.add(comment(4, "server", 1, "@Bot-MArley stop", minutes_ago=3))
    gh.add(comment(5, "server", 1, "@Bot-MArley start", minutes_ago=2))
    gh.broken.add("POST repos/music-assistant/server/issues/1/comments")
    gh.run(monkeypatch)
    gh.later(6)
    gh.run(monkeypatch)
    assert gh.state["failed"]["issue:4"]["tries"] == 2 and gh.state["failed"]["issue:5"]["tries"] == 0


def test_an_authors_reply_is_still_aimed_at_the_bot_on_a_retry(gh, monkeypatch):
    gh.add(bot_comment(3, minutes_ago=5))
    gh.add(comment(4, "server", 1, "@Bot-MArley help", minutes_ago=3))
    gh.add(comment(6, "server", 1, "I pushed a fix", login="carol", minutes_ago=1))
    gh.broken.add("repos/music-assistant/server/pulls/1/reviews")
    gh.run(monkeypatch)
    assert gh.fired == [] and "issue:6" in gh.state["failed"]
    gh.broken.clear()
    gh.run(monkeypatch)
    assert [f["action"] for f in gh.fired] == ["reply"]


def test_a_long_list_of_given_up_comments_is_sent_in_pieces(monkeypatch):
    sent = []
    monkeypatch.setattr(pr, "notify", sent.append)
    urls = [f"https://github.com/music-assistant/server/pull/1#issuecomment-{n}" for n in range(1000, 1040)]
    pr.notify_list("These failed:", urls)
    assert len(sent) > 1 and all(m.startswith("These failed:") and len(m) <= 1900 for m in sent)
    assert all(any(url in m for m in sent) for url in urls)


def test_nothing_is_sent_for_an_empty_list(monkeypatch):
    sent = []
    monkeypatch.setattr(pr, "notify", sent.append)
    pr.notify_list("These failed:", [])
    assert sent == []


def test_a_fetch_that_returns_garbage_doesnt_stop_the_poll(gh, monkeypatch):
    gh.prs["frontend#2"] = dict(gh.prs["server#1"], number=2)
    gh.add(comment(5, "server", 1, "@Bot-MArley review"))
    fail_once(gh, monkeypatch)
    gh.add(comment(6, "frontend", 2, "@Bot-MArley review", login="bob"))
    gh.garbled.add("repos/music-assistant/server/issues/comments/5")
    gh.run(monkeypatch)
    assert [f["pr"] for f in gh.fired] == [2] and "issue:5" in gh.state["failed"]


def test_a_fetch_that_fails_counts_as_a_try(gh, monkeypatch):
    gh.add(comment(5, "server", 1, "@Bot-MArley review"))
    fail_once(gh, monkeypatch)
    gh.later(6)
    gh.broken.add("repos/music-assistant/server/issues/comments/5")
    gh.run(monkeypatch)
    assert gh.state["failed"]["issue:5"]["tries"] == 2
    gh.broken.clear()
    gh.run(monkeypatch)
    assert [f["action"] for f in gh.fired] == ["review"]


def test_a_failed_comment_whose_author_is_a_bot_is_dropped(gh, monkeypatch):
    gh.add(comment(5, "server", 1, "@Bot-MArley review"))
    fail_once(gh, monkeypatch)
    gh.comments["server"][0]["user"] = {"login": "alice", "id": pr.BOT_ID, "type": "User"}
    gh.run(monkeypatch)
    assert gh.fired == [] and gh.state["failed"] == {}


def test_tries_at_the_same_time_count_once(gh, monkeypatch):
    gh.add(comment(5, "server", 1, "@Bot-MArley review"))
    gh.broken.add("repos/music-assistant/server/pulls/1")
    for _ in range(5):
        gh.run(monkeypatch)
    assert gh.state["failed"]["issue:5"]["tries"] == 1 and gh.discord == []


def test_a_comment_older_than_the_lookback_is_given_up(gh, monkeypatch):
    gh.add(comment(5, "server", 1, "@Bot-MArley review"))
    fail_once(gh, monkeypatch)
    gh.later(25 * 60)
    gh.run(monkeypatch)
    assert gh.fired == [] and gh.state["failed"] == {} and "issue:5" in gh.state["seen"]
    assert len(gh.discord) == 1 and "server/pull/1#issuecomment-5" in gh.discord[0]


def test_an_issue_comment_that_isnt_on_a_pr_is_just_seen(gh, monkeypatch):
    item = comment(5, "server", 1, "@Bot-MArley review")
    item["html_url"] = "https://github.com/music-assistant/server/issues/1#issuecomment-5"
    gh.add(item)
    gh.run(monkeypatch)
    assert gh.state["failed"] == {} and "issue:5" in gh.state["seen"]


def review_comment(id, body, minutes_ago=1):
    return comment(id, "server", 1, body, kind="review", minutes_ago=minutes_ago)


def test_a_review_comment_answer_isnt_posted_twice(gh, monkeypatch):
    gh.add(review_comment(5, "@Bot-MArley help"))
    saved = copy.deepcopy(gh.state)
    gh.run(monkeypatch)
    gh.state = saved
    gh.run(monkeypatch)
    assert len(gh.posted) == 1 and "/pulls/1/comments/5/replies" in gh.posted[0][0]


def test_a_review_comment_answer_that_cant_be_posted_is_retried(gh, monkeypatch):
    gh.add(review_comment(5, "@Bot-MArley help"))
    gh.broken.add("POST repos/music-assistant/server/pulls/1/comments/5/replies")
    gh.run(monkeypatch)
    assert gh.state["failed"]["review:5"]["tries"] == 1
    gh.broken.clear()
    gh.run(monkeypatch)
    assert len(gh.posted) == 1 and gh.state["failed"] == {} and "review:5" in gh.state["seen"]


def test_a_review_comment_that_fails_is_fetched_from_the_review_route(gh, monkeypatch):
    gh.add(review_comment(5, "@Bot-MArley review", minutes_ago=5))  # old enough that only the retry finds it
    fail_once(gh, monkeypatch)
    gh.run(monkeypatch)
    assert [f["action"] for f in gh.fired] == ["review"]


def test_a_connection_reset_is_a_runtime_error(monkeypatch):
    def reset(req, timeout):
        raise ConnectionResetError("reset")
    monkeypatch.setattr(pr.urllib.request, "urlopen", reset)
    with pytest.raises(RuntimeError):
        pr.api("GET", "repos/x/y", "t")


def record_requests(gh):
    """A PR with a pending review and an approve, merge, board and link request recorded."""
    when = pr.NOW.isoformat()
    gh.state["pending"]["server#1"] = {"repo": "server", "pr": 1, "action": "review", "head_sha": "a" * 40,
                                       "requested_by": "alice", "comments": [], "author_review": False, "queued_at": when}
    for name in ("approve_requests", "merge_requests", "board_requests", "link_requests"):
        gh.state[name] = {"server#1": {"by": "alice", "time": when}}


def test_a_stop_takes_effect_before_the_prs_other_comments_are_handled(gh, monkeypatch):
    record_requests(gh)
    gh.add(review_comment(4, "@Bot-MArley help", minutes_ago=3))
    gh.add(comment(5, "server", 1, "@Bot-MArley stop", minutes_ago=1))
    gh.missing.add("POST repos/music-assistant/server/pulls/1/comments/4/replies")
    gh.run(monkeypatch)
    assert gh.state["muted"] == ["server#1"] and gh.fired == [] and gh.state["pending"] == {}
    for name in ("approve_requests", "merge_requests", "board_requests", "link_requests"):
        assert gh.state[name] == {}
    assert gh.state["failed"] == {} and {"review:4", "issue:5"} <= set(gh.state["seen"])


def test_a_stop_mutes_even_when_the_pr_cant_be_read(gh, monkeypatch):
    gh.add(comment(5, "server", 1, "@Bot-MArley stop"))
    gh.broken.add("repos/music-assistant/server/pulls/1")
    gh.run(monkeypatch)
    assert gh.state["muted"] == ["server#1"] and "issue:5" in gh.state["failed"]


def test_a_stop_from_a_non_maintainer_waits_its_turn(gh, monkeypatch):
    gh.add(comment(4, "server", 1, "@Bot-MArley help", minutes_ago=3))
    gh.add(comment(5, "server", 1, "@Bot-MArley stop", login="carol", minutes_ago=1))
    gh.broken.add("POST repos/music-assistant/server/issues/1/comments")
    gh.run(monkeypatch)
    assert gh.state["muted"] == [] and gh.state["failed"]["issue:5"]["tries"] == 0


def test_a_stop_drops_older_failed_comments_so_they_cant_unmute(gh, monkeypatch):
    gh.add(review_comment(3, "@Bot-MArley help", minutes_ago=4))
    gh.add(comment(4, "server", 1, "@Bot-MArley start", minutes_ago=3))
    gh.broken.add("POST repos/music-assistant/server/pulls/1/comments/3/replies")
    gh.run(monkeypatch)
    assert set(gh.state["failed"]) == {"review:3", "issue:4"}
    gh.add(comment(5, "server", 1, "@Bot-MArley stop", minutes_ago=0))
    gh.run(monkeypatch)
    assert gh.state["muted"] == ["server#1"] and gh.state["failed"] == {}
    gh.broken.clear()
    gh.run(monkeypatch)
    assert gh.state["muted"] == ["server#1"]


def test_a_start_after_a_stop_with_a_failed_answer_still_unmutes(gh, monkeypatch):
    gh.add(comment(4, "server", 1, "@Bot-MArley stop", minutes_ago=3))
    gh.add(comment(5, "server", 1, "@Bot-MArley start", minutes_ago=2))
    gh.fail_first.add("POST repos/music-assistant/server/issues/1/comments")
    gh.run(monkeypatch)
    gh.run(monkeypatch)
    assert gh.state["muted"] == [] and gh.state["failed"] == {} and len(gh.posted) == 2


def test_a_later_link_wins_when_the_earlier_one_fails_and_the_later_succeeds(gh, monkeypatch):
    gh.add(comment(4, "server", 1, "@Bot-MArley link backlog#12", minutes_ago=3))
    gh.add(comment(5, "server", 1, "@Bot-MArley link backlog#13", minutes_ago=2))
    gh.fail_first.add("POST repos/music-assistant/server/issues/1/comments")
    gh.run(monkeypatch)
    gh.run(monkeypatch)
    assert gh.state["link_requests"]["server#1"]["issue"] == 13 and gh.state["failed"] == {}


def test_a_later_issue_comment_wins_over_a_failed_review_comment(gh, monkeypatch):
    gh.add(review_comment(4, "@Bot-MArley link backlog#12", minutes_ago=3))
    gh.add(comment(5, "server", 1, "@Bot-MArley link backlog#13", minutes_ago=2))
    gh.fail_first.add("POST repos/music-assistant/server/pulls/1/comments/4/replies")
    gh.run(monkeypatch)
    gh.run(monkeypatch)
    assert gh.state["link_requests"]["server#1"]["issue"] == 13 and gh.state["failed"] == {}


def test_comments_of_both_kinds_are_applied_in_the_order_they_were_written(gh, monkeypatch):
    gh.add(review_comment(4, "@Bot-MArley link backlog#12", minutes_ago=3))
    gh.add(comment(5, "server", 1, "@Bot-MArley link backlog#13", minutes_ago=2))
    gh.run(monkeypatch)
    assert gh.state["link_requests"]["server#1"]["issue"] == 13


def test_an_older_comment_that_fails_later_is_retried_first(gh, monkeypatch):
    gh.add(comment(5, "server", 1, "@Bot-MArley link backlog#13", minutes_ago=0.5))
    gh.broken.add("POST repos/music-assistant/server/issues/1/comments")
    gh.run(monkeypatch)
    gh.add(comment(4, "server", 1, "@Bot-MArley link backlog#12", minutes_ago=1))
    gh.run(monkeypatch)
    assert list(gh.state["failed"]) == ["issue:5", "issue:4"]
    gh.broken.clear()
    gh.run(monkeypatch)
    assert gh.state["link_requests"]["server#1"]["issue"] == 13 and gh.state["failed"] == {}


def test_a_garbled_listing_counts_as_a_failed_listing(gh, monkeypatch):
    gh.add(comment(6, "frontend", 2, "@Bot-MArley review", login="bob"))
    gh.prs["frontend#2"] = dict(gh.prs["server#1"], number=2)
    before = gh.state["last_seen"]
    gh.garbled.add("repos/music-assistant/server/issues/comments?")
    gh.run(monkeypatch)
    assert gh.state["positions"]["server"] == before and [f["pr"] for f in gh.fired] == [2]


def test_a_cut_off_response_is_a_runtime_error(monkeypatch):
    def cut(req, timeout):
        raise pr.http.client.IncompleteRead(b"")
    monkeypatch.setattr(pr.urllib.request, "urlopen", cut)
    with pytest.raises(RuntimeError):
        pr.api("GET", "repos/x/y", "t")


def test_the_giving_up_message_covers_old_comments_too(gh, monkeypatch):
    gh.add(comment(5, "server", 1, "@Bot-MArley review"))
    fail_once(gh, monkeypatch)
    gh.later(25 * 60)
    gh.run(monkeypatch)
    assert "or 24 hours" in gh.discord[0]
