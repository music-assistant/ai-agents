"""Tests of one PR's state entry. Run: python -m pytest scripts/test_pr_state.py"""

import os
import sys
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pr_state as ps  # noqa: E402

NOW = datetime(2026, 12, 5, 12, 0, tzinfo=timezone.utc)
HEAD = "a" * 40
KEY = "server#7"
TEAM = ["kahrendt", "OzGav"]


def entry(**over):
    base = {"request_id": "r1", "attempt": 1, "action": "push", "head_sha": HEAD, "read_all": True,
            "legs": {"claude": "ok", "grok": "ok", "sage": "ok"}, "judge": "ok", "verdict": "almost-ready", "posted": []}
    return {**base, **over}


def pull(**over):
    base = {"title": "Add x", "user": {"login": "dev"}, "draft": False, "head": {"sha": HEAD}, "base": {"ref": "dev"},
            "additions": 10, "deletions": 5, "mergeable_state": "clean", "author_association": "CONTRIBUTOR"}
    return {**base, **over}


def gate(ended=()):
    return {"pushes": {}, "starts": [], "ended": list(ended), "cutoffs": {}, "attempts": []}


POLLER = {"muted": [], "approve_requests": {}, "merge_requests": {}}


def build(log, p=None, reviews=(), judge=None, posted=None, poller=POLLER, g=None, comments=(), reply=None, previous=None, commits=()):
    return ps.entry_of(KEY, p or pull(), list(reviews), log, judge, posted, poller, g or gate(), TEAM, NOW,
                       list(comments), reply, previous or {}, list(commits))


def test_latest_ok_entry_for_head_wins():
    log = [entry(), entry(action="refresh", judge="failed", verdict=None, request_id="r2")]
    assert ps.current(log, HEAD)["verdict"] == "almost-ready"
    assert build(log)["verdict"] == "almost ready"


def test_no_current_entry():
    out = build([entry(head_sha="b" * 40)])
    assert out["verdict"] is None and out["reviewed_head_sha"] is None


def test_size_thresholds():
    sizes = {n: ps.size_of({"additions": n, "deletions": 0}) for n in (49, 50, 299, 300, 999, 1000)}
    assert sizes == {49: "S", 50: "M", 299: "M", 300: "L", 999: "L", 1000: "XL"}
    assert ps.size_of({"additions": 600, "deletions": 400}) == "XL"


def test_flags_from_entry():
    out = build([entry(read_all=False, legs={"claude": "ok", "grok": "failed", "sage": "ok"})])
    assert out["no_gpt_review"] is True and out["review_incomplete"] is True and out["no_sage_review"] is False
    assert build([entry(legs={"claude": "ok", "grok": "failed", "sage": "ok"})])["review_incomplete"] is False
    assert build([entry(legs={"claude": "failed", "grok": "ok", "sage": "ok"})])["review_incomplete"] is True
    assert build([entry()])["review_incomplete"] is False
    assert build([entry(read_all=False)])["review_incomplete"] is True
    assert build([entry()], pull(mergeable_state="dirty"))["merge_conflict"] is True
    assert build([entry()], pull(mergeable_state="behind"))["behind"] is True


def test_approval_blocked_only_when_ready():
    blocked = ["not tested on real hardware"]
    assert build([entry(verdict="ready-to-merge", blocked=blocked)])["approval_blocked"] == "not tested on real hardware"
    assert build([entry(verdict="almost-ready", blocked=blocked)])["approval_blocked"] is None
    assert build([entry(verdict="ready-to-merge")])["approval_blocked"] is None


def test_badges_order_and_values():
    log = [entry(legs={"claude": "ok", "grok": "failed", "sage": "failed"},
                 open_points=[{"point": "p", "raised_by": ["kahrendt"], "team": True}], placement={"verdict": "community", "signals": [], "held": True})]
    judge = {"status": "ok", "answer": {"spec": [{"requirement": "a", "status": "met"}, {"requirement": "b", "status": "not-met"},
                                                {"requirement": "c", "status": "not-applicable"}]}}
    ended = [{"request": {"repo": "server", "pr": 7, "head_sha": HEAD}, "outcome": "gave-up", "judge": "failed"}]
    poller = {"muted": [KEY], "approve_requests": {KEY: {"head_sha": HEAD}}, "merge_requests": {KEY: {"head_sha": HEAD}}}
    reviews = [{"user": {"login": "kahrendt"}, "state": "APPROVED", "commit_id": HEAD}]
    out = build(log, pull(author_association="FIRST_TIMER"), reviews, judge, poller=poller, g=gate(ended))
    assert out["badges"] == ["review failed on Actions", "no GPT review", "no Sage review", "open maintainer point",
                             "placement: community catalog?", "maintainer approved", "muted", "approve requested", "merge requested", "spec 1/2",
                             "first-time contributor"]


def test_a_newcomers_held_pr_has_a_badge_and_only_an_undecided_one_needs_a_maintainer():
    def held(status):
        return build([], g={**gate(), "contribution": {"prs": {KEY: {"status": status, "at": "2026-12-22T18:00:00+00:00"}}}})
    assert held("missing")["badges"] == ["newcomer: no issue or request linked"] and held("missing")["status"] == "waiting for author"
    asked = held("decide")
    assert asked["badges"] == ["newcomer: is this needed?"]
    assert (asked["status"], asked["attention_since"]) == ("needs maintainer attention", "2026-12-22T18:00:00+00:00")
    assert held("passed")["badges"] == held("accepted")["badges"] == []


def test_a_question_on_a_newcomers_held_pr_needs_a_maintainer_but_a_push_doesnt():
    p, g = pull(), {**gate(), "contribution": {"prs": {KEY: {"status": "missing", "at": "2026-12-22T18:00:00+00:00"}}}}
    author = p["user"]["login"]
    note = {"user": {"login": "Bot-MArley"}, "created_at": "2026-09-01T10:00:00Z"}
    push = {"author": {"login": author}, "commit": {"committer": {"date": "2026-09-01T11:00:00Z"}}}
    asked = {"user": {"login": author}, "created_at": "2026-09-01T12:00:00Z"}
    assert build([], p, g=g, comments=[note], commits=[push])["status"] == "waiting for author"
    assert build([], p, g=g, comments=[note, asked], commits=[push])["status"] == "needs maintainer attention"
    assert build([], p, comments=[note], commits=[push])["status"] == "needs maintainer attention"


def test_no_badges_for_a_clean_pr():
    assert build([entry()])["badges"] == []


def test_review_failed_from_an_incomplete_head_without_ok_entry():
    log = [entry(outcome="incomplete", judge="failed", verdict=None)]
    assert build(log)["badges"] == ["review failed on Actions"]
    assert "review failed on Actions" not in build([*log, entry()])["badges"]


def test_other_head_requests_and_approvals_dont_count():
    poller = {"muted": [], "approve_requests": {KEY: {"head_sha": "c" * 40}}, "merge_requests": {}}
    reviews = [{"user": {"login": "kahrendt"}, "state": "APPROVED", "commit_id": "c" * 40}]
    assert build([entry()], reviews=reviews, poller=poller)["badges"] == []


def test_auto_approved_at_from_bot_review():
    reviews = [{"user": {"login": "Bot-MArley"}, "state": "APPROVED", "submitted_at": "2026-12-04T10:00:00Z", "commit_id": "old"},
               {"user": {"login": "Bot-MArley"}, "state": "COMMENTED", "submitted_at": "2026-12-05T10:00:00Z"},
               {"user": {"login": "someone"}, "state": "APPROVED", "submitted_at": "2026-12-05T11:00:00Z"}]
    assert build([entry()], reviews=reviews)["auto_approved_at"] == "2026-12-04T10:00:00Z"
    assert build([entry()])["auto_approved_at"] is None


def test_posted_and_spec_and_optional_fields():
    judge = {"answer": {"spec": [{"requirement": "a", "status": "met", "evidence": "e"}]}}
    out = build([entry(schema={"x@y": 3})], judge=judge, posted={"url": "u", "head_sha": HEAD})
    assert out["posted"] == "u" and out["schema"] == {"x@y": 3} and out["spec"] == judge["answer"]["spec"]
    assert out["open_points"] == [] and out["hardware"] is None and out["request_id"] == "r1"
    assert build([entry()], posted={"url": "u", "head_sha": "c" * 40})["posted"] is None


ATTN = "needs maintainer attention"
WAIT = "waiting for author"


def status(log=None, p=None, reviews=(), comments=(), reply=None, previous=None, commits=()):
    out = build(log or [entry()], p, reviews, comments=comments, reply=reply, previous=previous, commits=commits)
    return out["status"], out["attention_since"]


def said(login, at):
    return {"user": {"login": login}, "created_at": at}


def test_status_draft():
    reviews = [{"user": {"login": "kahrendt"}, "state": "APPROVED", "commit_id": HEAD, "submitted_at": "2026-12-05T01:00:00Z"}]
    assert status(p=pull(draft=True), reviews=reviews) == ("draft", None)


def test_team_approval_needs_attention():
    reviews = [{"user": {"login": "kahrendt"}, "state": "APPROVED", "commit_id": HEAD, "submitted_at": "2026-12-05T01:00:00Z"}]
    assert status(reviews=reviews) == (ATTN, "2026-12-05T01:00:00Z")


def test_ready_needs_attention():
    log = [entry(verdict="ready-to-merge", time="2026-12-04T09:00:00Z")]
    assert status(log) == (ATTN, "2026-12-04T09:00:00Z")


def test_reporter_reply_needs_attention():
    assert status(reply={"created_at": "2026-12-05T03:00:00Z"}) == (ATTN, "2026-12-05T03:00:00Z")


def test_author_answered_needs_attention():
    reviews = [{"user": {"login": "Bot-MArley"}, "state": "COMMENTED", "submitted_at": "2026-12-04T10:00:00Z"}]
    assert status(reviews=reviews, comments=[said("dev", "2026-12-04T12:00:00Z")]) == (ATTN, "2026-12-04T12:00:00Z")
    commits = [{"author": {"login": "dev"}, "commit": {"committer": {"date": "2026-12-04T13:00:00Z"}}}]
    assert status(reviews=reviews, commits=commits) == (ATTN, "2026-12-04T13:00:00Z")
    own_review = [*reviews, {"user": {"login": "dev"}, "state": "COMMENTED", "submitted_at": "2026-12-04T14:00:00Z"}]
    assert status(reviews=own_review) == (ATTN, "2026-12-04T14:00:00Z")


def test_bot_review_after_author_waits():
    reviews = [{"user": {"login": "Bot-MArley"}, "state": "COMMENTED", "submitted_at": "2026-12-04T10:00:00Z"}]
    assert status(reviews=reviews, comments=[said("dev", "2026-12-04T09:00:00Z")]) == (WAIT, None)
    assert status(comments=[said("dev", "2026-12-04T09:00:00Z"), said("kahrendt", "2026-12-04T10:00:00Z")]) == (WAIT, None)
    assert status() == (WAIT, None)  # no team or bot word at all
    assert status(comments=[said("dev", "2026-12-04T09:00:00Z")]) == (WAIT, None)


def test_attention_since_kept_while_status_holds():
    previous = {"status": ATTN, "attention_since": "2026-11-20T00:00:00Z"}
    assert status(reply={"created_at": "2026-12-05T03:00:00Z"}, previous=previous) == (ATTN, "2026-11-20T00:00:00Z")


def test_attention_since_resets_after_waiting():
    previous = {"status": WAIT, "attention_since": None}
    assert status(reply={"created_at": "2026-12-05T03:00:00Z"}, previous=previous) == (ATTN, "2026-12-05T03:00:00Z")


def test_attention_since_is_the_earliest_event():
    log = [entry(verdict="ready-to-merge", time="2026-12-04T09:00:00Z")]
    assert status(log, reply={"created_at": "2026-12-05T03:00:00Z"}) == (ATTN, "2026-12-04T09:00:00Z")


def test_superseded_approval_doesnt_count():
    def review(state, at):
        return {"user": {"login": "kahrendt"}, "state": state, "commit_id": HEAD, "submitted_at": at}
    approved = review("APPROVED", "2026-12-05T01:00:00Z")
    changes = review("CHANGES_REQUESTED", "2026-12-05T02:00:00Z")
    comment = review("COMMENTED", "2026-12-05T03:00:00Z")
    assert "maintainer approved" not in build([entry()], reviews=[approved, changes])["badges"]
    assert status(reviews=[changes, approved, changes])[0] == WAIT
    assert "maintainer approved" in build([entry()], reviews=[approved, comment])["badges"]
    assert status(reviews=[approved, comment]) == (ATTN, "2026-12-05T01:00:00Z")


def test_draft_with_reporter_reply_needs_attention():
    reply = {"created_at": "2026-12-05T03:00:00Z"}
    assert status(p=pull(draft=True), reply=reply) == (ATTN, "2026-12-05T03:00:00Z")
    previous = {"status": ATTN, "attention_since": "2026-11-20T00:00:00Z"}
    assert status(p=pull(draft=True), reply=reply, previous=previous) == (ATTN, "2026-11-20T00:00:00Z")


def test_team_author_reply_after_another_maintainer_needs_attention():
    reviews = [{"user": {"login": "OzGav"}, "state": "COMMENTED", "submitted_at": "2026-12-04T10:00:00Z"}]
    p = pull(user={"login": "kahrendt"})
    assert status(p=p, reviews=reviews, comments=[said("kahrendt", "2026-12-04T12:00:00Z")]) == (ATTN, "2026-12-04T12:00:00Z")


def test_logins_match_without_case():
    p = pull(user={"login": "Dev"})
    reviews = [{"user": {"login": "marvinschenkel"}, "state": "APPROVED", "commit_id": HEAD, "submitted_at": "2026-12-05T01:00:00Z"},
               {"user": {"login": "bot-marley"}, "state": "APPROVED", "submitted_at": "2026-12-04T10:00:00Z"}]
    out = ps.entry_of(KEY, p, reviews, [entry()], None, None, POLLER, gate(), ["MarvinSchenkel"], NOW, [said("DEV", "2026-12-04T09:00:00Z")], None, {}, [])
    assert "maintainer approved" in out["badges"] and out["status"] == ATTN and out["auto_approved_at"] == "2026-12-04T10:00:00Z"


def test_future_commit_dates_are_ignored():
    reviews = [{"user": {"login": "Bot-MArley"}, "state": "COMMENTED", "submitted_at": "2026-12-04T10:00:00Z"}]
    commits = [{"author": {"login": "dev"}, "commit": {"committer": {"date": "2026-12-06T00:00:00Z"}}}]
    assert status(reviews=reviews, commits=commits) == (WAIT, None)


def test_only_the_authors_own_commits_count_as_the_authors_answer():
    reviews = [{"user": {"login": "Bot-MArley"}, "state": "COMMENTED", "submitted_at": "2026-12-04T10:00:00Z"}]

    def pushed(author):
        return [{"author": author, "commit": {"committer": {"date": "2026-12-04T13:00:00Z"}}}]
    assert status(reviews=reviews, commits=pushed({"login": "DEV"})) == (ATTN, "2026-12-04T13:00:00Z")
    assert status(reviews=reviews, commits=pushed({"login": "kahrendt"})) == (WAIT, None)  # a maintainer pushed to the PR
    assert status(reviews=reviews, commits=pushed(None)) == (WAIT, None)  # GitHub knows no account for the commit


def test_a_held_new_provider_needs_a_maintainer_from_its_review_on():
    held = entry(time="2026-12-05T02:00:00Z", placement={"verdict": "community", "signals": ["No demand."], "held": True})
    assert status([held]) == (ATTN, "2026-12-05T02:00:00Z")
    assert status([{**held, "placement": {"verdict": "community", "signals": [], "held": False, "lifted": True}}]) == (WAIT, None)
    assert "placement: community catalog?" not in build([entry(placement={"verdict": "server", "signals": [], "held": False})])["badges"]
