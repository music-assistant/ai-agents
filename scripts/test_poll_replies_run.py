"""End-to-end tests of poll_replies.main() against a fake GitHub. Run: python -m pytest scripts/test_poll_replies_run.py"""

import copy
import http.client
import io
import json
import os
import sys
import time
from datetime import timedelta

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import poll_replies as pr  # noqa: E402
from fake_github import FakeGitHub, comment  # noqa: E402


@pytest.fixture
def gh(monkeypatch):
    monkeypatch.setenv("GITHUB_REPOSITORY", "music-assistant/ai-agents")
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
    assert "It keeps trying, and catches up on the last 24 hours once it can." in gh.discord[0]


def test_notify_never_pings(monkeypatch):
    sent = []
    monkeypatch.setenv("ALARM_WEBHOOK_URL", "https://example.invalid/hook")
    monkeypatch.setattr(pr.urllib.request, "urlopen", lambda req, timeout: sent.append(json.loads(req.data)) or io.BytesIO())
    pr.notify("@everyone " + "x" * 3000)
    assert sent[0]["allowed_mentions"] == {"parse": []}
    assert len(sent[0]["content"]) == 1900


def test_marker_text():
    assert pr.marker("issue-5", "a" * 40, "review") == f"<!-- marley issue-5 {'a' * 40} review -->"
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
    monkeypatch.setattr(pr, "notify", lambda text: sent.append(text) or True)
    urls = [f"https://github.com/music-assistant/server/pull/1#issuecomment-{n}" for n in range(1000, 1040)]
    pr.notify_list("These failed:", urls)
    assert len(sent) > 1 and all(m.startswith("These failed:") and len(m) <= 1900 for m in sent)
    assert all(any(url in m for m in sent) for url in urls)


def test_nothing_is_sent_for_an_empty_list(monkeypatch):
    sent = []
    monkeypatch.setattr(pr, "notify", lambda text: sent.append(text) or True)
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


# --- late, closed and held requests ----------------------------------------------------------------

REQUESTS = [("approve", "approve_requests"), ("merge", "merge_requests")]
ALL_REQUESTS = REQUESTS + [("add to board", "board_requests"), ("link backlog#3", "link_requests")]


def look_back_two_hours(gh):
    gh.state["last_seen"] = (pr.NOW - timedelta(hours=2)).isoformat()


def own_pr_by_admin(gh):
    gh.admin("alice")
    gh.prs["server#1"]["user"]["login"] = "alice"


@pytest.mark.parametrize("command,key", REQUESTS)
def test_an_old_approve_or_merge_is_not_bound_to_todays_head(gh, monkeypatch, command, key):
    own_pr_by_admin(gh)
    look_back_two_hours(gh)
    gh.add(comment(5, "server", 1, f"@Bot-MArley {command}", minutes_ago=31))
    gh.run(monkeypatch)
    assert gh.state[key] == {} and gh.fired == []
    assert "Please ask again" in gh.posted[0][1]["body"]


@pytest.mark.parametrize("command,key", REQUESTS)
def test_a_fresh_approve_or_merge_is_still_recorded(gh, monkeypatch, command, key):
    own_pr_by_admin(gh)
    look_back_two_hours(gh)
    gh.add(comment(5, "server", 1, f"@Bot-MArley {command}", minutes_ago=29))
    gh.run(monkeypatch)
    assert gh.state[key]["server#1"]["by"] == "alice"


def test_a_held_request_on_a_closed_pr_gets_a_line(gh, monkeypatch):
    gh.hold("server#1", action="review", comment_id=5, by="alice")
    gh.prs["server#1"].update(state="closed", merged_at=None)
    gh.run(monkeypatch)
    assert "closed before I got to your `review`" in gh.posted[0][1]["body"]
    assert gh.state["pending"] == {}


def test_a_held_request_on_a_merged_pr_says_merged(gh, monkeypatch):
    gh.hold("server#1", action="review_again", comment_id=5, by="alice")
    gh.prs["server#1"].update(state="closed", merged_at="2026-01-01T00:00:00Z")
    gh.run(monkeypatch)
    assert "merged before I got to your `review again`" in gh.posted[0][1]["body"]


def test_a_held_reply_on_a_closed_pr_gets_nothing(gh, monkeypatch):
    gh.hold("server#1", action="reply", comment_id=5, by="alice")
    gh.prs["server#1"].update(state="closed", merged_at=None)
    gh.run(monkeypatch)
    assert gh.posted == [] and gh.state["pending"] == {}


def test_the_closed_line_is_posted_once_and_carries_its_marker(gh, monkeypatch):
    gh.hold("server#1", action="review", comment_id=5, by="alice")
    gh.prs["server#1"].update(state="closed", merged_at=None)
    saved = copy.deepcopy(gh.state)
    gh.run(monkeypatch)
    gh.state = saved
    gh.run(monkeypatch)
    assert len(gh.posted) == 1 and pr.marker("issue-5", None, "closed") in gh.posted[0][1]["body"]


def test_a_closed_line_that_cant_be_posted_is_listed_and_the_entry_goes(gh, monkeypatch):
    gh.hold("server#1", action="review", comment_id=5, by="alice")
    gh.prs["server#1"].update(state="closed", merged_at=None)
    gh.broken.add("POST repos/music-assistant/server/issues/1/comments")
    gh.run(monkeypatch)
    assert gh.state["pending"] == {} and "server/pull/1#issuecomment-5" in gh.discord[0]


def test_a_held_request_survives_two_hours_and_is_reported_after_a_day(gh, monkeypatch):
    gh.fire_works = False
    gh.hold("server#1", action="review", comment_id=5, by="alice", hours_ago=2)
    gh.run(monkeypatch)
    assert "server#1" in gh.state["pending"]
    gh.state["pending"]["server#1"]["queued_at"] = (pr.NOW - timedelta(hours=25)).isoformat()
    gh.run(monkeypatch)
    assert gh.state["pending"] == {} and "server/pull/1" in gh.discord[0]


def test_a_muted_held_entry_is_dropped_without_a_message(gh, monkeypatch):
    gh.hold("server#1", action="review", comment_id=5, by="alice", hours_ago=30)
    gh.state["muted"] = ["server#1"]
    gh.run(monkeypatch)
    assert gh.state["pending"] == {} and gh.discord == []


def test_the_too_old_list_is_sent_after_the_state_is_saved(gh, monkeypatch):
    gh.hold("server#1", action="review", comment_id=5, by="alice", hours_ago=30)
    seen = []
    monkeypatch.setattr(pr, "notify_list", lambda intro, items: seen.append((copy.deepcopy(gh.state["pending"]), list(items))) or True)
    gh.run(monkeypatch)
    assert [s for s in seen if s[1]] == [({}, ["https://github.com/music-assistant/server/pull/1"])]


def test_a_reply_to_the_bot_gets_eyes(gh, monkeypatch):
    gh.add(comment(5, "server", 1, "@Bot-MArley why?", login="carol"))
    gh.run(monkeypatch)
    assert gh.reactions == ["issue:5"]


def test_a_request_that_waited_for_an_earlier_comment_is_not_bound(gh, monkeypatch):
    own_pr_by_admin(gh)
    gh.add(comment(4, "server", 1, "@Bot-MArley help", minutes_ago=3))
    gh.add(comment(5, "server", 1, "@Bot-MArley approve", minutes_ago=2))
    fail_once(gh, monkeypatch)
    assert "issue:5" in gh.state["failed"]
    gh.later(6)
    gh.run(monkeypatch)
    assert gh.state["approve_requests"] == {} and "Please ask again" in gh.posted[-1][1]["body"]


@pytest.mark.parametrize("command,key", ALL_REQUESTS)
def test_a_given_up_comment_leaves_no_request_behind(gh, monkeypatch, command, key):
    own_pr_by_admin(gh)
    gh.add(comment(5, "server", 1, f"@Bot-MArley {command}", minutes_ago=0.5))
    gh.broken.add("POST repos/music-assistant/server/issues/1/comments")
    gh.run(monkeypatch)
    for _ in range(4):
        gh.later(6)
        gh.run(monkeypatch)
    assert "issue:5" in gh.state["seen"] and "server/pull/1#issuecomment-5" in gh.discord[0]
    assert gh.state[key] == {}


def test_firing_never_moves_an_approval_to_a_new_head(gh, monkeypatch):
    own_pr_by_admin(gh)
    gh.add(comment(5, "server", 1, "@Bot-MArley approve"))
    gh.fire_works = False
    gh.run(monkeypatch)
    assert "server#1" in gh.state["pending"] and gh.state["approve_requests"]["server#1"]["head_sha"] == "a" * 40
    gh.prs["server#1"]["head"]["sha"] = "b" * 40
    gh.fire_works = True
    gh.run(monkeypatch)
    assert gh.fired[0]["head_sha"] == "b" * 40
    assert gh.state["approve_requests"]["server#1"]["head_sha"] == "a" * 40


def test_a_failed_comment_edited_into_a_stop_mutes_and_drops_the_requests(gh, monkeypatch):
    record_requests(gh)
    gh.fire_works = False
    gh.add(comment(5, "server", 1, "@Bot-MArley help", minutes_ago=2))
    gh.broken.add("POST repos/music-assistant/server/issues/1/comments")
    gh.run(monkeypatch)
    assert "issue:5" in gh.state["failed"] and gh.state["pending"]
    gh.comments["server"][0]["body"] = "@Bot-MArley stop"
    gh.broken.clear()
    gh.later(6)
    gh.run(monkeypatch)
    assert gh.state["muted"] == ["server#1"] and gh.state["pending"] == {} and gh.state["failed"] == {}
    for name in ("approve_requests", "merge_requests", "board_requests", "link_requests"):
        assert gh.state[name] == {}


def test_a_stop_leaves_another_prs_failed_comments(gh, monkeypatch):
    gh.prs["server#2"] = dict(gh.prs["server#1"], number=2)
    gh.add(comment(4, "server", 2, "@Bot-MArley help", minutes_ago=3))
    gh.add(comment(5, "server", 1, "@Bot-MArley stop", minutes_ago=1))
    gh.broken.add("POST repos/music-assistant/server/issues/2/comments")
    gh.run(monkeypatch)
    assert gh.state["muted"] == ["server#1"] and "issue:4" in gh.state["failed"]


@pytest.mark.parametrize("body", ["> @Bot-MArley stop", "```\n@Bot-MArley stop\n```", "@Bot-MArley stop by fixing X"])
def test_text_that_only_contains_a_stop_doesnt_mute(gh, monkeypatch, body):
    gh.add(comment(5, "server", 1, body))
    gh.broken.add("repos/music-assistant/server/pulls/1")
    gh.run(monkeypatch)
    assert gh.state["muted"] == []


def test_a_stop_logs_the_failed_comments_it_drops(gh, monkeypatch, capsys):
    gh.add(comment(3, "server", 1, "@Bot-MArley help", minutes_ago=4))
    gh.broken.add("POST repos/music-assistant/server/issues/1/comments")
    gh.run(monkeypatch)
    gh.add(comment(5, "server", 1, "@Bot-MArley stop", minutes_ago=0))
    capsys.readouterr()
    gh.run(monkeypatch)
    assert "dropping https://github.com/music-assistant/server/pull/1#issuecomment-3" in capsys.readouterr().out


@pytest.mark.parametrize("error", [ConnectionResetError("reset"), http.client.IncompleteRead(b"")])
def test_a_wake_up_that_hits_a_network_error_is_kept_pending(monkeypatch, error):
    monkeypatch.setenv("RESPONDER_FIRE_URL", "https://example.invalid/fire")
    monkeypatch.setenv("RESPONDER_FIRE_TOKEN", "t")

    def boom(req, timeout):
        raise error
    monkeypatch.setattr(pr.urllib.request, "urlopen", boom)
    assert pr.fire({"repo": "server", "pr": 1, "action": "review"}) is False


@pytest.mark.parametrize("command", ["approve", "merge"])
def test_a_late_request_answer_carries_its_marker_and_is_posted_once(gh, monkeypatch, command):
    own_pr_by_admin(gh)
    look_back_two_hours(gh)
    gh.add(comment(5, "server", 1, f"@Bot-MArley {command}", minutes_ago=31))
    saved = copy.deepcopy(gh.state)
    gh.run(monkeypatch)
    gh.state = saved
    gh.run(monkeypatch)
    assert len(gh.posted) == 1 and pr.marker("issue-5", None, "late") in gh.posted[0][1]["body"]


def test_a_refused_request_keeps_its_own_answer_when_old(gh, monkeypatch):
    gh.admin("alice")  # not the PR's author: approve only works on your own PR
    look_back_two_hours(gh)
    gh.add(comment(5, "server", 1, "@Bot-MArley approve", minutes_ago=31))
    gh.run(monkeypatch)
    assert "only works on your own" in gh.posted[0][1]["body"]


def test_a_muted_pr_keeps_its_own_answer_for_an_old_request(gh, monkeypatch):
    own_pr_by_admin(gh)
    gh.state["muted"] = ["server#1"]
    look_back_two_hours(gh)
    gh.add(comment(5, "server", 1, "@Bot-MArley approve", minutes_ago=31))
    gh.run(monkeypatch)
    assert "I'm muted" in gh.posted[0][1]["body"]


def test_a_refused_merge_keeps_its_own_answer_when_old(gh, monkeypatch):
    own_pr_by_admin(gh)
    gh.prs["server#1"]["base"]["ref"] = "main"
    look_back_two_hours(gh)
    gh.add(comment(5, "server", 1, "@Bot-MArley merge", minutes_ago=31))
    gh.run(monkeypatch)
    assert "I can't queue" in gh.posted[0][1]["body"]


def test_a_closed_pr_keeps_its_own_answer_for_an_old_request(gh, monkeypatch):
    own_pr_by_admin(gh)
    gh.prs["server#1"].update(state="closed")
    look_back_two_hours(gh)
    gh.add(comment(5, "server", 1, "@Bot-MArley approve", minutes_ago=31))
    gh.run(monkeypatch)
    assert "closed before I got to your `approve`" in gh.posted[0][1]["body"]


# --- told first, recorded second ---------------------------------------------------------------------

POST_ISSUE_COMMENT = "POST repos/music-assistant/server/issues/1/comments"


def ask(gh, command, minutes_ago=2):
    own_pr_by_admin(gh)
    gh.add(comment(5, "server", 1, f"@Bot-MArley {command}", minutes_ago=minutes_ago))


def push(gh, sha="b"):
    gh.prs["server#1"]["head"]["sha"] = sha * 40


@pytest.mark.parametrize("command,key", REQUESTS)
def test_a_lost_save_doesnt_move_a_request_to_a_head_its_writer_never_saw(gh, monkeypatch, command, key):
    ask(gh, command)
    saved = copy.deepcopy(gh.state)
    gh.run(monkeypatch)
    assert "Noted for aaaaaaa" in gh.posted[0][1]["body"]
    gh.state = saved
    gh.fired.clear()
    push(gh)
    gh.run(monkeypatch)
    assert gh.state[key] == {} and len(gh.posted) == 1 and gh.fired == []


@pytest.mark.parametrize("command,key", REQUESTS)
def test_a_lost_save_with_the_head_unchanged_records_it_and_posts_nothing_more(gh, monkeypatch, command, key):
    ask(gh, command)
    saved = copy.deepcopy(gh.state)
    gh.run(monkeypatch)
    gh.state = saved
    gh.fired.clear()
    gh.run(monkeypatch)
    assert gh.state[key]["server#1"]["head_sha"] == "a" * 40 and len(gh.posted) == 1
    assert [f["action"] for f in gh.fired] == (["approve"] if command == "approve" else [])


@pytest.mark.parametrize("moved", [False, True])
@pytest.mark.parametrize("command,key", REQUESTS)
def test_a_post_that_landed_but_raised_is_recorded_only_if_its_head_is_current(gh, monkeypatch, command, key, moved):
    ask(gh, command)
    gh.lost_reply.add(POST_ISSUE_COMMENT)
    gh.run(monkeypatch)
    assert gh.state[key] == {} and len(gh.posted) == 1
    gh.lost_reply.clear()
    if moved:
        push(gh)
    gh.later(6)
    gh.run(monkeypatch)
    assert len(gh.posted) == 1 and gh.state["failed"] == {}
    if moved:
        assert gh.state[key] == {}
    else:
        assert gh.state[key]["server#1"]["head_sha"] == "a" * 40


@pytest.mark.parametrize("command,key", REQUESTS)
def test_a_post_that_fails_records_nothing_and_the_retry_asks_again(gh, monkeypatch, command, key):
    ask(gh, command)
    gh.broken.add(POST_ISSUE_COMMENT)
    gh.run(monkeypatch)
    assert gh.state[key] == {}
    gh.broken.clear()
    gh.later(6)
    gh.run(monkeypatch)
    assert gh.state[key] == {} and "Please ask again" in gh.posted[0][1]["body"]


@pytest.mark.parametrize("command,key", REQUESTS)
def test_a_second_request_that_is_given_up_leaves_the_first_ones_record(gh, monkeypatch, command, key):
    ask(gh, command, minutes_ago=0.5)
    first = {"head_sha": "c" * 40, "by": "alice", "kind": "issue", "id": 4, "time": pr.NOW.isoformat()}
    gh.state[key] = {"server#1": first}
    gh.broken.add(POST_ISSUE_COMMENT)
    for _ in range(5):
        gh.run(monkeypatch)
        gh.later(6)
    assert gh.state["failed"] == {} and "issue:5" in gh.state["seen"]
    assert gh.state[key] == {"server#1": first}


def settle(gh, how):
    if how == "closed":
        gh.prs["server#1"].update(state="closed")
    elif how == "retargeted":
        gh.prs["server#1"]["base"]["ref"] = "main"
    elif how == "not_allowed":
        gh.admins.clear()
    elif how == "permission_404":
        gh.missing.add("GET repos/music-assistant/server/collaborators/alice/permission")
    elif how == "pr_404":
        del gh.prs["server#1"]
    elif how == "deleted":
        gh.comments["server"].clear()
    elif how == "edited":
        gh.comments["server"][0]["body"] = "thanks, done"


SETTLES = ([(c, k, h) for c, k in REQUESTS for h in ("closed", "retargeted", "not_allowed", "permission_404", "pr_404", "deleted", "edited")]
           + [(c, k, h) for c, k in ALL_REQUESTS[2:] for h in ("closed", "pr_404", "deleted", "edited")])


@pytest.mark.parametrize("failure", ["broken", "lost_reply"])
@pytest.mark.parametrize("command,key,how", SETTLES)
def test_a_retry_that_settles_another_way_leaves_no_record(gh, monkeypatch, command, key, how, failure):
    ask(gh, command)
    (gh.broken if failure == "broken" else gh.lost_reply).add(POST_ISSUE_COMMENT)
    gh.run(monkeypatch)
    gh.broken.clear()
    gh.lost_reply.clear()
    settle(gh, how)
    gh.later(6)
    gh.run(monkeypatch)
    assert gh.state[key] == {}


def test_an_approve_edited_into_a_merge_doesnt_take_the_approves_noted(gh, monkeypatch):
    ask(gh, "approve")
    gh.lost_reply.add(POST_ISSUE_COMMENT)
    gh.run(monkeypatch)
    gh.lost_reply.clear()
    gh.comments["server"][0]["body"] = "@Bot-MArley merge"
    gh.later(6)
    gh.run(monkeypatch)
    assert gh.state["merge_requests"] == {} and gh.state["approve_requests"] == {}
    assert "Please ask again" in gh.posted[-1][1]["body"]


def test_a_link_edited_to_another_issue_doesnt_take_the_first_ones_noted(gh, monkeypatch):
    ask(gh, "link backlog#12")
    gh.lost_reply.add(POST_ISSUE_COMMENT)
    gh.run(monkeypatch)
    gh.lost_reply.clear()
    gh.comments["server"][0]["body"] = "@Bot-MArley link backlog#13"
    gh.later(6)
    gh.run(monkeypatch)
    assert gh.state["link_requests"]["server#1"]["issue"] == 13 and "backlog#13" in gh.posted[-1][1]["body"]


@pytest.mark.parametrize("command,key", REQUESTS)
def test_a_request_exactly_thirty_minutes_old_is_recorded(gh, monkeypatch, command, key):
    look_back_two_hours(gh)
    ask(gh, command, minutes_ago=30)
    gh.run(monkeypatch)
    assert gh.state[key]["server#1"]["id"] == 5


@pytest.mark.parametrize("command,key", REQUESTS)
def test_a_request_a_second_over_thirty_minutes_is_not(gh, monkeypatch, command, key):
    look_back_two_hours(gh)
    ask(gh, command, minutes_ago=30 + 1 / 60)
    gh.run(monkeypatch)
    assert gh.state[key] == {} and "Please ask again" in gh.posted[0][1]["body"]


@pytest.mark.parametrize("command,key", REQUESTS)
def test_the_head_is_read_fresh_when_a_request_is_recorded(gh, monkeypatch, command, key):
    own_pr_by_admin(gh)
    gh.add(comment(4, "server", 1, "@Bot-MArley help", minutes_ago=3))
    gh.broken.add(POST_ISSUE_COMMENT)
    gh.run(monkeypatch)
    gh.broken.clear()
    gh.add(comment(5, "server", 1, f"@Bot-MArley {command}", minutes_ago=0))
    gh.when("repos/music-assistant/server/issues/comments?", lambda: push(gh))
    gh.later(6)
    gh.run(monkeypatch)
    assert gh.state[key]["server#1"]["head_sha"] == "b" * 40
    assert "Noted for bbbbbbb" in gh.posted[-1][1]["body"]


def test_a_too_old_request_is_reported_even_when_a_later_prs_response_is_garbled(gh, monkeypatch):
    gh.prs["server#2"] = dict(gh.prs["server#1"], number=2)
    gh.hold("server#1", action="review", comment_id=5, by="alice", hours_ago=30)
    gh.hold("server#2", action="reply", comment_id=6, by="alice")
    gh.garbled.add("repos/music-assistant/server/pulls/2")
    gh.run(monkeypatch)
    assert "server/pull/1" in gh.discord[0] and list(gh.state["pending"]) == ["server#2"]


def test_a_poll_that_dies_at_the_final_save_tells_discord_at_the_end_of_the_next(gh, monkeypatch):
    gh.hold("server#1", action="review", comment_id=5, by="alice", hours_ago=30)
    gh.failing_puts = {gh.puts + 2, gh.puts + 3}  # the save and its retry
    with pytest.raises(RuntimeError):
        gh.run(monkeypatch)
    assert gh.discord == []
    gh.run(monkeypatch)
    assert "server/pull/1" in gh.discord[0]


def test_a_given_up_comment_is_told_even_when_the_poll_dies_at_the_final_save(gh, monkeypatch):
    gh.add(comment(5, "server", 1, "@Bot-MArley review"))
    gh.broken.add("repos/music-assistant/server/pulls/1")
    for _ in range(2):
        gh.run(monkeypatch)
        gh.later(6)
    assert gh.discord == []
    gh.failing_puts = {gh.puts + 2, gh.puts + 3}  # the save and its retry
    with pytest.raises(RuntimeError):
        gh.run(monkeypatch)
    assert gh.discord == []
    gh.later(6)
    gh.run(monkeypatch)
    assert "server/pull/1#issuecomment-5" in gh.discord[0] and gh.state["reports"] == {}


def test_a_held_request_whose_pr_answers_404_is_dropped_and_reported(gh, monkeypatch):
    gh.hold("server#1", action="review", comment_id=5, by="alice")
    del gh.prs["server#1"]
    gh.run(monkeypatch)
    assert gh.state["pending"] == {} and "server/pull/1" in gh.discord[0]


def test_a_held_request_whose_pr_cant_be_read_stays_pending(gh, monkeypatch):
    gh.hold("server#1", action="review", comment_id=5, by="alice")
    gh.broken.add("repos/music-assistant/server/pulls/1")
    gh.run(monkeypatch)
    assert "server#1" in gh.state["pending"] and gh.discord == []


def held_by_two_people(gh):
    gh.add(comment(11, "server", 1, "@Bot-MArley review", kind="review", minutes_ago=60))
    gh.add(comment(12, "server", 1, "looks good", login="bob", kind="review", reply_to=11, minutes_ago=60))
    gh.add(comment(13, "server", 1, "@Bot-MArley review", kind="review", reply_to=11, minutes_ago=60))
    gh.hold("server#1", action="review", comment_id=11, by="alice")
    gh.state["pending"]["server#1"]["comments"] = [
        {"kind": "review", "id": 11, "thread": 11, "by": "alice", "role": "maintainer"},
        {"kind": "review", "id": 12, "thread": 11, "by": "bob", "role": "maintainer"},
        {"kind": "review", "id": 13, "thread": 11, "by": "alice", "role": "maintainer"},
        {"kind": "issue", "id": 14, "thread": None, "by": "bob", "role": "maintainer"}]
    gh.prs["server#1"].update(state="closed", merged_at=None)


def test_the_closed_line_answers_the_newest_comment_of_the_requester_in_its_thread(gh, monkeypatch):
    held_by_two_people(gh)
    gh.run(monkeypatch)
    path, body = gh.posted[0]
    assert len(gh.posted) == 1 and path.endswith("/pulls/1/comments/11/replies")
    assert pr.marker("review-13", None, "closed") in body["body"] and "@alice " in body["body"]


def test_a_closed_line_that_fails_in_a_review_thread_lists_that_comments_url(gh, monkeypatch):
    held_by_two_people(gh)
    gh.broken.add("POST repos/music-assistant/server/pulls/1/comments/11/replies")
    gh.run(monkeypatch)
    assert "server/pull/1#discussion_r13" in gh.discord[0]


def test_a_garbled_admin_check_doesnt_stop_the_wake_up(gh, monkeypatch):
    gh.hold("server#1", action="review", comment_id=5, by="alice")
    gh.garbled.add("repos/music-assistant/server/collaborators/carol/permission")
    gh.run(monkeypatch)
    assert gh.fired[0]["author_is_admin"] is None


# --- which answer counts, for which head, and what Discord is told -----------------------------------

def bot_says(gh, id, body, kind="issue"):
    item = comment(id, "server", 1, body, kind=kind, minutes_ago=2)
    item["user"] = {"login": "Bot-MArley", "id": pr.BOT_ID, "type": "User"}
    gh.add(item)


def noted_body(login="alice", head="a" * 40, request="issue-5", part="approve"):
    return f"{pr.NOTE}\n\n@{login} Noted for {head[:7]}: on it.\n\n{pr.marker(request, head, part)}"


@pytest.mark.parametrize("kind", ["issue", "review"])
def test_a_noted_in_the_routers_form_counts_only_from_the_bot(gh, monkeypatch, kind):
    own_pr_by_admin(gh)
    gh.add(comment(4, "server", 1, noted_body(request=f"{kind}-5"), login="mallory", kind=kind, minutes_ago=2))
    gh.add(comment(5, "server", 1, "@Bot-MArley approve", kind=kind, minutes_ago=1))
    gh.run(monkeypatch)
    assert len(gh.posted) == 1 and gh.state["approve_requests"]["server#1"]["id"] == 5


@pytest.mark.parametrize("body", [
    noted_body() + "\n\nMore from the responder.",
    noted_body().replace(pr.NOTE + "\n\n", ""),
    noted_body(login="bob"),
    noted_body(login="alice2"),
    noted_body().replace("\n\n<!--", " <!--"),
    noted_body(request="issue-55"),
])
def test_a_bot_comment_that_isnt_the_routers_noted_for_this_request_doesnt_count(gh, monkeypatch, body):
    own_pr_by_admin(gh)
    bot_says(gh, 4, body)
    gh.add(comment(5, "server", 1, "@Bot-MArley approve", minutes_ago=1))
    gh.run(monkeypatch)
    assert len(gh.posted) == 1 and gh.state["approve_requests"]["server#1"]["id"] == 5


@pytest.mark.parametrize("first,second", [(4, 5), (55, 5), (5, 55)])
def test_another_comments_noted_for_the_same_command_doesnt_count(gh, monkeypatch, first, second):
    own_pr_by_admin(gh)
    gh.add(comment(first, "server", 1, "@Bot-MArley merge", minutes_ago=3))
    gh.add(comment(second, "server", 1, "@Bot-MArley merge", minutes_ago=2))
    gh.run(monkeypatch)
    assert len(gh.posted) == 2 and gh.state["merge_requests"]["server#1"]["id"] == second


@pytest.mark.parametrize("sha", ["a" * 12 + "b" * 28, "a" * 39 + "b"])
@pytest.mark.parametrize("command,key", REQUESTS)
def test_a_head_that_shares_the_start_of_the_answered_one_is_another_head(gh, monkeypatch, command, key, sha):
    ask(gh, command)
    saved = copy.deepcopy(gh.state)
    gh.run(monkeypatch)
    gh.state = saved
    push(gh, sha)
    gh.run(monkeypatch)
    assert gh.state[key] == {} and len(gh.posted) == 1


def test_a_board_request_doesnt_take_a_merges_noted(gh, monkeypatch):
    ask(gh, "merge")
    gh.lost_reply.add(POST_ISSUE_COMMENT)
    gh.run(monkeypatch)
    gh.lost_reply.clear()
    gh.comments["server"][0]["body"] = "@Bot-MArley add to board"
    gh.later(6)
    gh.run(monkeypatch)
    assert len(gh.posted) == 2 and "backlog issue" in gh.posted[-1][1]["body"] and gh.state["board_requests"]["server#1"]["id"] == 5


@pytest.mark.parametrize("command,key,part", [("add to board", "board_requests", "board"), ("link backlog#3", "link_requests", "link-3")])
def test_board_and_link_are_not_bound_to_a_head(gh, monkeypatch, command, key, part):
    ask(gh, command)
    gh.lost_reply.add(POST_ISSUE_COMMENT)
    gh.run(monkeypatch)
    gh.lost_reply.clear()
    push(gh)
    gh.later(6)
    gh.run(monkeypatch)
    assert gh.state[key]["server#1"]["id"] == 5 and len(gh.posted) == 1
    assert pr.marker("issue-5", None, part) in gh.posted[0][1]["body"]


def test_two_reports_with_one_intro_both_reach_discord(gh, monkeypatch):
    gh.prs["server#2"] = dict(gh.prs["server#1"], number=2)
    gh.add(comment(5, "server", 1, "@Bot-MArley review", minutes_ago=0.5))
    gh.add(comment(6, "server", 2, "@Bot-MArley review", minutes_ago=0.5))
    gh.broken.update({"repos/music-assistant/server/pulls/1", "repos/music-assistant/server/pulls/2"})
    for _ in range(5):
        gh.run(monkeypatch)
        gh.later(6)
    assert len(gh.discord) == 1 and "server/pull/1#issuecomment-5" in gh.discord[0] and "server/pull/2#issuecomment-6" in gh.discord[0]


@pytest.mark.parametrize("command,key,prefix", [
    ("approve", "approve_requests", "repos/music-assistant/server/collaborators/alice/permission"),
    ("merge", "merge_requests", "repos/music-assistant/server/pulls/1/files")])
def test_the_record_holds_the_head_the_answer_names_even_if_the_head_moves_meanwhile(gh, monkeypatch, command, key, prefix):
    ask(gh, command)
    gh.when(prefix, lambda: push(gh))
    gh.run(monkeypatch)
    assert gh.state[key]["server#1"]["head_sha"] == "a" * 40 and "Noted for aaaaaaa" in gh.posted[0][1]["body"]


@pytest.mark.parametrize("command,key", REQUESTS)
def test_a_pr_that_closed_after_the_polls_earlier_read_gets_the_closed_line_and_no_record(gh, monkeypatch, command, key):
    own_pr_by_admin(gh)
    gh.add(comment(4, "server", 1, "@Bot-MArley help", minutes_ago=3))
    gh.broken.add(POST_ISSUE_COMMENT)
    gh.run(monkeypatch)
    gh.broken.clear()
    gh.add(comment(5, "server", 1, f"@Bot-MArley {command}", minutes_ago=0))
    gh.when("repos/music-assistant/server/issues/comments?", lambda: gh.prs["server#1"].update(state="closed"))
    gh.later(6)
    gh.run(monkeypatch)
    assert gh.state[key] == {} and "closed before I got to your" in gh.posted[-1][1]["body"]


def test_a_command_on_a_pr_that_cant_be_found_is_retried_and_then_reported(gh, monkeypatch):
    gh.add(comment(5, "server", 1, "@Bot-MArley review", minutes_ago=0.5))
    del gh.prs["server#1"]
    gh.run(monkeypatch)
    assert "issue:5" in gh.state["failed"]
    for _ in range(4):
        gh.later(6)
        gh.run(monkeypatch)
    assert "server/pull/1#issuecomment-5" in gh.discord[0]


def test_an_approve_whose_permission_read_is_404_is_retried_and_then_reported(gh, monkeypatch):
    ask(gh, "approve")
    gh.missing.add("GET repos/music-assistant/server/collaborators/alice/permission")
    gh.run(monkeypatch)
    assert gh.state["failed"]["issue:5"]["tries"] == 1 and gh.discord == []
    for _ in range(2):
        gh.later(6)
        gh.run(monkeypatch)
    assert gh.state["approve_requests"] == {} and gh.state["failed"] == {} and "server/pull/1#issuecomment-5" in gh.discord[0]


def test_a_500_from_discord_keeps_the_reports_for_the_next_poll(gh, monkeypatch):
    gh.hold("server#1", action="review", comment_id=5, by="alice", hours_ago=30)
    gh.discord_down = True
    gh.run(monkeypatch)
    assert gh.discord == [] and gh.state["reports"] == {pr.DROPPED: ["https://github.com/music-assistant/server/pull/1"]}
    gh.discord_down = False
    gh.run(monkeypatch)
    assert "server/pull/1" in gh.discord[0] and gh.state["reports"] == {}


def test_notify_reports_whether_discord_took_the_message(monkeypatch):
    monkeypatch.delenv("ALARM_WEBHOOK_URL", raising=False)
    assert pr.notify("x") is True
    monkeypatch.setenv("ALARM_WEBHOOK_URL", "https://example.invalid/hook")
    monkeypatch.setattr(pr.urllib.request, "urlopen", lambda req, timeout: io.BytesIO())
    assert pr.notify("x") is True

    def refuse(error):
        def raiser(req, timeout):
            raise error
        return raiser
    for error in (pr.urllib.error.HTTPError("u", 500, "boom", {}, None), pr.http.client.IncompleteRead(b""), ConnectionResetError()):
        monkeypatch.setattr(pr.urllib.request, "urlopen", refuse(error))
        assert pr.notify("x") is False


# --- answers that are already there ------------------------------------------------------------------

def answer_form(login, request="issue-5", part="answer"):
    return f"{pr.NOTE}\n\n@{login} Hello.\n\n{pr.marker(request, None, part)}"


@pytest.mark.parametrize("kind", ["issue", "review"])
def test_an_answer_in_the_routers_form_counts_only_from_the_bot(gh, monkeypatch, kind):
    gh.add(comment(4, "server", 1, answer_form("alice", f"{kind}-5"), login="mallory", kind=kind, minutes_ago=2))
    gh.add(comment(5, "server", 1, "@Bot-MArley help", kind=kind, minutes_ago=1))
    gh.run(monkeypatch)
    assert len(gh.posted) == 1


@pytest.mark.parametrize("body", [
    f"@alice Hello.\n\n{pr.marker('issue-5', None, 'answer')}",
    f"{pr.marker('issue-5', None, 'answer')}",
    f"{answer_form('alice')}\n\nMore from the responder.",
])
def test_a_bot_comment_of_the_wrong_form_doesnt_suppress_an_answer(gh, monkeypatch, body):
    bot_says(gh, 4, body)
    gh.add(comment(5, "server", 1, "@Bot-MArley help", minutes_ago=1))
    gh.run(monkeypatch)
    assert len(gh.posted) == 1


@pytest.mark.parametrize("change", [
    lambda body: body.replace("\n", "\r\n"),
    lambda body: body + "   ",
    lambda body: body + "\n\n\n",
    lambda body: body + " \r\n \r\n",
    lambda body: "\n\n" + body,
], ids=["crlf", "trailing spaces", "trailing blank lines", "trailing crlf blanks", "leading blank lines"])
@pytest.mark.parametrize("command", ["help", "approve"])
def test_a_posted_answer_is_still_found_after_github_reshapes_its_body(gh, monkeypatch, command, change):
    own_pr_by_admin(gh)
    gh.add(comment(5, "server", 1, f"@Bot-MArley {command}", minutes_ago=2))
    saved = copy.deepcopy(gh.state)
    gh.run(monkeypatch)
    posted = gh.comments["server"][-1]
    posted["body"] = change(posted["body"])
    gh.state = saved
    gh.run(monkeypatch)
    assert len(gh.posted) == 1
    if command == "approve":
        assert gh.state["approve_requests"]["server#1"]["id"] == 5


def test_two_reports_of_one_intro_stay_when_discord_refuses(gh, monkeypatch):
    gh.prs["server#2"] = dict(gh.prs["server#1"], number=2)
    gh.hold("server#1", action="review", comment_id=5, by="alice", hours_ago=30)
    gh.hold("server#2", action="review", comment_id=6, by="alice", hours_ago=30)
    gh.discord_down = True
    gh.run(monkeypatch)
    assert len(gh.state["reports"][pr.DROPPED]) == 2
    gh.discord_down = False
    gh.run(monkeypatch)
    assert "server/pull/1" in gh.discord[0] and "server/pull/2" in gh.discord[0] and gh.state["reports"] == {}


@pytest.mark.parametrize("refused", ["first", "last"])
def test_a_list_counts_as_sent_only_if_every_message_was_taken(monkeypatch, refused):
    calls = []

    def notify(text):
        calls.append(text)
        return not (len(calls) == (1 if refused == "first" else 2))
    monkeypatch.setattr(pr, "notify", notify)
    urls = [f"https://github.com/music-assistant/server/pull/1#issuecomment-{n}" for n in range(1000, 1040)]
    assert pr.notify_list("These failed:", urls) is False
    assert len(calls) == 2


# --- inline comments drafted before they were sent ---------------------------------------------------

def drafted_inline(id, body, drafted=8, reply_to=None, login="alice"):
    """An inline comment written `drafted` minutes ago as part of a review submitted now."""
    return comment(id, "server", 1, body, login=login, kind="review", reply_to=reply_to,
                   minutes_ago=drafted, updated_minutes_ago=0)


def bot_thread(gh):
    root = comment(20, "server", 1, "Earlier finding", kind="review", minutes_ago=60)
    root["user"] = {"login": "Bot-MArley", "id": pr.BOT_ID, "type": "User"}
    gh.add(root)


def test_an_inline_reply_drafted_before_the_last_poll_is_queued(gh, monkeypatch):
    bot_thread(gh)
    gh.run(monkeypatch)
    gh.add(drafted_inline(21, "I disagree", reply_to=20))
    gh.run(monkeypatch)
    assert [f["action"] for f in gh.fired] == ["reply"]


def test_an_inline_review_command_drafted_before_the_last_poll_is_queued(gh, monkeypatch):
    gh.run(monkeypatch)
    gh.add(drafted_inline(21, "@Bot-MArley review"))
    gh.run(monkeypatch)
    assert [f["action"] for f in gh.fired] == ["review"]


def test_an_issue_comment_edited_after_the_last_poll_is_still_dropped_by_its_created_time(gh, monkeypatch):
    gh.run(monkeypatch)
    gh.add(comment(21, "server", 1, "@Bot-MArley review", minutes_ago=8, updated_minutes_ago=0))
    gh.run(monkeypatch)
    assert gh.fired == [] and "issue:21" not in gh.state["seen"]


def test_an_edited_issue_comment_keeps_its_place_in_the_order(gh, monkeypatch):
    gh.add(comment(4, "server", 1, "@Bot-MArley stop", minutes_ago=2, updated_minutes_ago=0))
    gh.add(comment(5, "server", 1, "@Bot-MArley start", minutes_ago=1))
    gh.run(monkeypatch)
    assert gh.state["muted"] == []


@pytest.mark.parametrize("hours_ago,seen", [(5, True), (25, False)])
def test_an_old_inline_comment_with_a_fresh_updated_time_is_left_alone(gh, monkeypatch, hours_ago, seen):
    gh.add(comment(21, "server", 1, "@Bot-MArley review", kind="review", minutes_ago=hours_ago * 60, updated_minutes_ago=0))
    if seen:
        gh.state["seen"] = ["review:21"]
    gh.run(monkeypatch)
    assert gh.fired == [] and gh.posted == [] and gh.reactions == []


def test_a_start_submitted_after_a_stop_wins_even_when_it_was_drafted_before_it(gh, monkeypatch):
    gh.run(monkeypatch)
    gh.add(drafted_inline(21, "@Bot-MArley start", drafted=8))
    gh.add(comment(22, "server", 1, "@Bot-MArley stop", minutes_ago=1))
    gh.run(monkeypatch)
    assert gh.state["muted"] == []


def test_a_stop_submitted_after_a_start_wins_even_when_it_was_drafted_before_it(gh, monkeypatch):
    gh.run(monkeypatch)
    gh.add(drafted_inline(21, "@Bot-MArley stop", drafted=8))
    gh.add(comment(22, "server", 1, "@Bot-MArley start", minutes_ago=1))
    gh.run(monkeypatch)
    assert gh.state["muted"] == ["server#1"]


@pytest.mark.parametrize("command,key", REQUESTS)
def test_an_approve_or_merge_drafted_long_before_it_was_submitted_is_not_recorded(gh, monkeypatch, command, key):
    own_pr_by_admin(gh)
    gh.run(monkeypatch)
    gh.add(drafted_inline(21, f"@Bot-MArley {command}", drafted=40))
    gh.run(monkeypatch)
    assert gh.state[key] == {} and "Please ask again" in gh.posted[0][1]["body"]


# --- a poll that meets errors ------------------------------------------------------------------------

def provider_pr(gh, number=1, owner="dave", head_manifest=None):
    """A server PR by carol that changes one provider, owned by owner on the base branch."""
    gh.prs[f"server#{number}"] = dict(gh.prs["server#1"], number=number)
    gh.files[f"server#{number}"] = ["music_assistant/providers/demo/__init__.py"]
    manifest = {"codeowners": [f"@{owner}"], "tier": "community"}
    gh.manifests[("demo", "dev")] = manifest
    gh.manifests[("demo", "a" * 40)] = head_manifest or manifest


def test_a_merge_on_a_manifest_that_isnt_an_object_stops_nothing_else(gh, monkeypatch):
    provider_pr(gh, 2, head_manifest=["x"])
    gh.prs["server#3"] = dict(gh.prs["server#1"], number=3)
    gh.add(comment(5, "server", 2, "@Bot-MArley merge", login="dave", minutes_ago=3))
    gh.add(comment(6, "server", 1, "@Bot-MArley review", minutes_ago=2))
    gh.add(comment(7, "server", 3, "@Bot-MArley stop", login="bob", minutes_ago=1))
    gh.run(monkeypatch)
    assert [f["pr"] for f in gh.fired] == [1] and gh.state["muted"] == ["server#3"]
    assert gh.state["failed"]["issue:5"]["tries"] == 1
    for _ in range(3):
        gh.later(6)
        gh.run(monkeypatch)
    assert gh.state["failed"] == {} and "issue:5" in gh.state["seen"] and gh.state["merge_requests"] == {}
    assert len(gh.discord) == 1 and "server/pull/2#issuecomment-5" in gh.discord[0]


def test_a_closed_line_that_fails_in_an_unexpected_way_is_listed(gh, monkeypatch):
    gh.hold("server#1", action="review", comment_id=5, by="alice")
    gh.prs["server#1"].update(state="closed")
    gh.garbled.add("repos/music-assistant/server/issues/1/comments")
    gh.run(monkeypatch)
    assert gh.state["pending"] == {} and "server/pull/1#issuecomment-5" in gh.discord[0]


def test_a_failed_wake_up_isnt_followed_by_others_in_the_same_poll(gh, monkeypatch):
    gh.fire_works = False
    for number in range(1, 31):
        gh.prs[f"server#{number}"] = dict(gh.prs["server#1"], number=number)
        gh.hold(f"server#{number}", action="review", comment_id=number, by="alice", hours_ago=30 if number == 20 else 0)
    gh.run(monkeypatch)
    assert gh.fire_tries == 1 and len(gh.state["pending"]) == 29
    reads = [c for c in gh.calls if c.startswith("GET repos/music-assistant/server/pulls/") and "comments" not in c]
    assert reads == ["GET repos/music-assistant/server/pulls/1"]
    assert "server/pull/20" in gh.discord[0]


def test_a_muted_held_request_is_still_dropped_after_a_failed_wake_up(gh, monkeypatch):
    gh.fire_works = False
    gh.prs["server#2"] = dict(gh.prs["server#1"], number=2)
    gh.hold("server#1", action="review", comment_id=5, by="alice")
    gh.hold("server#2", action="review", comment_id=6, by="alice")
    gh.state["muted"] = ["server#2"]
    gh.run(monkeypatch)
    assert list(gh.state["pending"]) == ["server#1"]


@pytest.mark.parametrize("landed", [False, True])
def test_one_failed_save_after_a_wake_up_doesnt_wake_twice(gh, monkeypatch, landed):
    gh.hold("server#1", action="review", comment_id=5, by="alice")
    (gh.lost_puts if landed else gh.failing_puts).add(2)
    try:
        gh.run(monkeypatch)
    except RuntimeError:
        pass  # what counts is what the next poll does
    gh.run(monkeypatch)
    assert len(gh.fired) == 1 and gh.state["pending"] == {}


def test_a_state_that_changed_meanwhile_is_not_overwritten(gh, monkeypatch):
    gh.when("repos/music-assistant/server/issues/comments?", lambda: setattr(gh, "sha", "theirs"))
    before = copy.deepcopy(gh.state)
    with pytest.raises(RuntimeError):
        gh.run(monkeypatch)
    assert gh.puts == 1 and gh.state == before


@pytest.mark.parametrize("code,tries", [(409, 1), (500, 2), (404, 2)])
def test_a_save_is_retried_once_unless_github_answers_409(gh, monkeypatch, code, tries):
    with monkeypatch.context() as fake:
        fake.setattr(pr, "api", gh.api)
        store = pr.StateStore("music-assistant/ai-agents", "state")
    puts = []

    def refuse(req, timeout):
        puts.append(req.get_method())
        raise pr.urllib.error.HTTPError(req.full_url, code, "no", {}, io.BytesIO())
    monkeypatch.setattr(pr.urllib.request, "urlopen", refuse)
    with pytest.raises(TypeError if code == 404 else RuntimeError):
        store.save()
    assert puts == ["PUT"] * tries


@pytest.mark.parametrize("url", ["hook-secret", "https://discord.invalid/hook-secret /x"])
def test_a_webhook_url_that_cant_be_used_is_not_an_error_and_never_logged(monkeypatch, capsys, url):
    monkeypatch.setenv("ALARM_WEBHOOK_URL", url)
    assert pr.notify("x") is False
    out = capsys.readouterr().out
    assert out.startswith("warning: the alarm webhook failed: ") and "hook-secret" not in out


def test_a_failed_comment_that_is_also_seen_is_dropped_and_not_handled(gh, monkeypatch):
    gh.add(comment(5, "server", 1, "@Bot-MArley help"))
    fail_once(gh, monkeypatch)
    gh.state["seen"].append("issue:5")  # as a poller that doesn't know `failed` leaves it
    gh.reactions.clear()
    gh.run(monkeypatch)
    assert gh.state["failed"] == {} and gh.posted == [] and gh.reactions == []
    assert gh.state["seen"].count("issue:5") == 1


def respond_with(monkeypatch, headers):
    response = type("Response", (io.BytesIO,), {"headers": headers})(b"{}")
    monkeypatch.setattr(pr.urllib.request, "urlopen", lambda req, timeout: response)


def test_what_is_left_of_a_tokens_calls_is_from_its_last_response(monkeypatch):
    monkeypatch.setattr(pr, "CALLS_LEFT", {}, raising=False)
    for token, headers in [("bot", {"x-ratelimit-remaining": "42"}), ("bot", {"x-ratelimit-remaining": "41"}),
                           ("state", {"x-ratelimit-remaining": "900"}), ("bot", {})]:
        respond_with(monkeypatch, headers)
        pr.api("GET", "repos/x/y", token)
    assert pr.CALLS_LEFT == {"bot": "41", "state": "900"}

    def refuse(req, timeout):
        raise pr.urllib.error.HTTPError(req.full_url, 403, "no", {"x-ratelimit-remaining": "0"}, io.BytesIO())
    monkeypatch.setattr(pr.urllib.request, "urlopen", refuse)
    with pytest.raises(RuntimeError):
        pr.api("GET", "repos/x/y", "bot")
    assert pr.CALLS_LEFT == {"bot": "0", "state": "900"}


def test_a_poll_logs_what_is_left_of_the_bots_calls_once(gh, monkeypatch, capsys):
    monkeypatch.setattr(pr, "CALLS_LEFT", {"bot": "4321", "state": "900"}, raising=False)
    gh.gate, gh.gate_sha = {"ended": []}, "g1"  # without one, the poll logs that it is missing
    gh.run(monkeypatch)
    assert capsys.readouterr().out == "API calls left this hour: 4321\n"


# --- the limits on wake-ups --------------------------------------------------------------------------

def add_fires(gh, keys, minutes_ago, action="review"):
    gh.state["fires"] += [{"key": key, "time": (gh.now - timedelta(minutes=minutes_ago)).isoformat(), "action": action, "head_sha": "a" * 40}
                          for key in keys]


def hold_several(gh, actions):
    """One held request per action, on server#1, server#2 and so on."""
    for number, action in enumerate(actions, 1):
        gh.prs[f"server#{number}"] = dict(gh.prs["server#1"], number=number)
        gh.hold(f"server#{number}", action=action, comment_id=number, by="alice")


@pytest.mark.parametrize("minutes_ago,fired", [(59, 1), (61, 3)])
def test_the_responder_is_woken_twenty_times_an_hour_at_most(gh, monkeypatch, minutes_ago, fired):
    add_fires(gh, [f"frontend#{n}" for n in range(19)], minutes_ago)
    hold_several(gh, ["review"] * 3)
    gh.run(monkeypatch)
    assert len(gh.fired) == fired and len(gh.state["pending"]) == 3 - fired


@pytest.mark.parametrize("replies,fired", [(9, ["review", "recheck", "reply"]), (10, ["review", "recheck"])])
def test_replies_wake_the_responder_ten_times_an_hour_at_most(gh, monkeypatch, replies, fired):
    add_fires(gh, [f"frontend#{n}" for n in range(replies)], 59, action="reply")
    hold_several(gh, ["reply", "reply", "review", "recheck"])
    gh.run(monkeypatch)
    assert [f["action"] for f in gh.fired] == fired


@pytest.mark.parametrize("earlier,fired", [([50, 40], 1), ([50, 40, 30], 0), ([70, 50, 40], 1)])
def test_a_pr_wakes_the_responder_three_times_an_hour_at_most(gh, monkeypatch, earlier, fired):
    for minutes_ago in earlier:
        add_fires(gh, ["server#1"], minutes_ago)
    hold_several(gh, ["review"])
    gh.run(monkeypatch)
    assert len(gh.fired) == fired


@pytest.mark.parametrize("key,minutes_ago,fired", [("server#1", 9, 0), ("server#1", 10, 1), ("server#2", 9, 1)])
def test_a_pr_waits_ten_minutes_between_wake_ups(gh, monkeypatch, key, minutes_ago, fired):
    add_fires(gh, [key], minutes_ago)
    hold_several(gh, ["review"])
    gh.run(monkeypatch)
    assert len(gh.fired) == fired


def test_held_requests_fire_in_order_of_priority(gh, monkeypatch):
    order = ["review_again", "review", "approve", "recheck", "reply"]
    hold_several(gh, order[::-1])
    gh.run(monkeypatch)
    assert [f["action"] for f in gh.fired] == order


def test_the_head_is_read_fresh_before_firing(gh, monkeypatch):
    gh.add(comment(5, "server", 1, "@Bot-MArley review"))
    gh.when("repos/music-assistant/frontend/issues/comments?", lambda: push(gh))  # after server's comments were handled
    gh.run(monkeypatch)
    assert gh.fired[0]["head_sha"] == "b" * 40


def test_the_authors_review_works_once_per_commit(gh, monkeypatch):
    def review(id):
        gh.add(comment(id, "server", 1, "@Bot-MArley review", login="carol", minutes_ago=1))
        gh.run(monkeypatch)
    review(5)
    assert [(r["key"], r["head_sha"]) for r in gh.state["author_reviews"]] == [("server#1", "a" * 40)]
    gh.state["fires"].clear()
    review(6)
    assert len(gh.fired) == 1 and "already been reviewed on request" in gh.posted[0][1]["body"]
    push(gh)
    review(7)
    assert [f["head_sha"] for f in gh.fired] == ["a" * 40, "b" * 40]


def test_a_maintainers_review_is_not_limited_or_counted(gh, monkeypatch):
    by_author = {"key": "server#1", "head_sha": "a" * 40, "time": pr.NOW.isoformat()}
    gh.state["author_reviews"] = [by_author]
    gh.add(comment(5, "server", 1, "@Bot-MArley review"))
    gh.run(monkeypatch)
    assert len(gh.fired) == 1 and gh.state["author_reviews"] == [by_author]


# --- who the bot listens to --------------------------------------------------------------------------

@pytest.mark.parametrize("body", ["@Bot-MArley why?", "@Bot-MArley review", "@Bot-MArley help"])
def test_a_strangers_mention_wakes_nobody(gh, monkeypatch, body):
    gh.add(comment(5, "server", 1, body, login="mallory"))
    gh.run(monkeypatch)
    assert gh.fired == [] and gh.posted == [] and gh.reactions == [] and "issue:5" in gh.state["seen"]


def test_an_inline_reply_in_another_persons_thread_is_not_for_the_bot(gh, monkeypatch):
    gh.add(comment(20, "server", 1, "Why this?", login="bob", kind="review", minutes_ago=60))
    gh.add(comment(21, "server", 1, "Because", login="carol", kind="review", reply_to=20))
    gh.run(monkeypatch)
    assert gh.fired == [] and gh.reactions == []


def test_a_codeowners_merge_is_recorded(gh, monkeypatch):
    provider_pr(gh, owner="dave")
    gh.add(comment(5, "server", 1, "@Bot-MArley merge", login="dave"))
    gh.run(monkeypatch)
    assert gh.state["merge_requests"]["server#1"] == {"head_sha": "a" * 40, "by": "dave", "kind": "issue", "id": 5,
                                                      "provider": "demo", "time": pr.NOW.isoformat()}
    assert "Noted for aaaaaaa" in gh.posted[0][1]["body"] and "by my review or a maintainer," in gh.posted[0][1]["body"]


def test_a_merge_from_someone_who_is_neither_author_team_nor_codeowner_is_ignored(gh, monkeypatch):
    # Being a codeowner only in the PR's own version of the manifest doesn't count
    provider_pr(gh, owner="dave", head_manifest={"codeowners": ["@mallory"], "tier": "community"})
    gh.add(comment(5, "server", 1, "@Bot-MArley merge", login="mallory"))
    gh.run(monkeypatch)
    assert gh.state["merge_requests"] == {} and gh.posted == [] and gh.reactions == []


@pytest.mark.parametrize("login", ["carol", "alice"])
def test_a_merge_from_the_author_or_a_maintainer_who_may_not_ask_is_told_why(gh, monkeypatch, login):
    provider_pr(gh, owner="dave")
    gh.add(comment(5, "server", 1, "@Bot-MArley merge", login=login))
    gh.run(monkeypatch)
    assert gh.state["merge_requests"] == {} and "only the codeowners" in gh.posted[0][1]["body"]


# --- what the state keeps ----------------------------------------------------------------------------

def test_seen_keeps_the_newest_two_thousand(gh, monkeypatch):
    gh.state["seen"] = [f"issue:{n}" for n in range(1000, 3000)]
    gh.add(comment(5, "server", 1, "Hello", login="mallory"))
    gh.run(monkeypatch)
    assert gh.state["seen"] == [f"issue:{n}" for n in range(1001, 3000)] + ["issue:5"]


def test_a_recovered_listing_starts_its_count_again(gh, monkeypatch):
    def poll(working):
        gh.broken = set() if working else {"repos/music-assistant/server/issues/comments"}
        gh.run(monkeypatch)
    for working in (False, False, True, False, False):
        poll(working)
    assert gh.discord == []
    poll(False)
    assert len(gh.discord) == 1


@pytest.mark.parametrize("key", ["approve_requests", "merge_requests", "board_requests", "link_requests"])
def test_a_request_is_kept_for_thirty_days(gh, monkeypatch, key):
    gh.state[key] = {f"server#{days}": {"time": (pr.NOW - timedelta(days=days)).isoformat()} for days in (29, 31)}
    gh.run(monkeypatch)
    assert list(gh.state[key]) == ["server#29"]

# --- commands: huge comments ---

@pytest.mark.parametrize("body", ["@bot-marley stop" + " " * 65_000 + "x", "@bot-marley link backlog#1" + "\t" * 65_000 + "x",
                                  "@bot-marley stop !" + " " * 65_000 + "x"])
def test_a_huge_comment_is_searched_for_commands_quickly(body):
    start = time.perf_counter()
    assert pr.find_command(body) is None and pr.link_issue(body) is None
    assert time.perf_counter() - start < 1


@pytest.mark.parametrize("tail,found", [("", True), (" ", True), (".", True), ("!", True), (" .", True), (". ", True), (" \t! \t", True),
                                        ("..", False), (". !", False), ("!.", False), (" x", False), (".x", False), ("?", False)])
def test_what_may_follow_a_command(tail, found):
    for name in ("stop", "start", "help", "approve", "merge", "review again", "add to board"):
        expected = name.replace(" ", "_") if found else "review" if name == "review again" else None
        assert pr.find_command(f"@Bot-MArley {name}{tail}") == expected
        assert pr.find_command(f"hi\n@Bot-MArley {name}{tail}\nbye") == expected
    assert pr.link_issue(f"@Bot-MArley link to backlog#12{tail}") == (12 if found else None)


@pytest.mark.parametrize("status, starts", [("missing", 0), ("decide", 0), ("passed", 1), ("accepted", 1), (None, 1)])
def test_an_authors_review_waits_for_the_contribution_check(gh, monkeypatch, status, starts):
    gh.gate, gh.gate_sha = {"contribution": {"prs": {"server#1": {"status": status}} if status else {}}}, "g1"
    gh.add(comment(5, "server", 1, "@Bot-MArley review", login="carol", minutes_ago=1))
    gh.run(monkeypatch)
    assert len(gh.fired) == starts and any("Bot-MArley / Contribution" in body["body"] for _, body in gh.posted) == (not starts)


def test_a_maintainers_review_never_waits_for_the_contribution_check(gh, monkeypatch):
    gh.gate, gh.gate_sha = {"contribution": {"prs": {"server#1": {"status": "missing"}}}}, "g1"
    gh.add(comment(5, "server", 1, "@Bot-MArley review"))
    gh.run(monkeypatch)
    assert len(gh.fired) == 1


@pytest.mark.parametrize("since, starts", [("2000-01-01T00:00:00+00:00", 0), ("2999-01-01T00:00:00+00:00", 1), (None, 1)])
@pytest.mark.parametrize("command", ["review", "recheck"])
def test_an_author_cant_get_ahead_of_the_contribution_check(gh, monkeypatch, command, since, starts):
    gh.gate, gh.gate_sha = {"contribution": {"since": {"server": since} if since else {"frontend": "2000-01-01T00:00:00+00:00"}, "prs": {}}}, "g1"
    gh.add(comment(5, "server", 1, f"@Bot-MArley {command}", login="carol", minutes_ago=1))
    gh.run(monkeypatch)
    assert len(gh.fired) == starts and any("haven't looked at this new PR" in body["body"] for _, body in gh.posted) == (not starts)


@pytest.mark.parametrize("text, starts", [("Which issue do I link?", 0), ("@Bot-MArley which issue do I link?", 1)])
def test_a_question_after_the_contribution_comment_is_for_a_maintainer(gh, monkeypatch, text, starts):
    note = comment(4, "server", 1, f"{pr.NOTE}\n\nAction needed\n\n{pr.CONTRIBUTION_MARK}", login="Bot-MArley", minutes_ago=5)
    note["user"]["id"] = pr.BOT_ID
    gh.add(note)
    gh.add(comment(5, "server", 1, text, login="carol", minutes_ago=1))
    gh.run(monkeypatch)
    assert len(gh.fired) == starts
