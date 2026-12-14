"""Tests for review_decide.py: what a live review may post. Run: python -m pytest scripts/test_review_decide.py"""

import itertools
import re
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import clean_text  # noqa: E402
import review_answer  # noqa: E402
import poll_replies as pr  # noqa: E402
import sandbox_check  # noqa: E402
from review_decide import _new_side, body, confirmed, hardware_ok, late_approval, maintainer_changes_requested, place_inline, plan, push_plan, verdict, verify_points  # noqa: E402

RID = "server-1234-issue-99"
H = "a" * 40
LATER = "b" * 40
F = {"file": "a.py", "line": 3, "severity": "problem", "reason": "Nothing guards it."}
CRITICAL = {"file": "a.py", "line": 3, "severity": "critical", "reason": "It loses data."}
JUDGE = {"decisions": [], "spec": [], "human_points": [], "hardware": {"needed": False, "evidence": []}, "vendored": [], "verdict": "almost-ready",
         "review": "A short review.", "inline": [], "memory_candidates": [], "summary": "Fine."}
PULL = {"user": {"login": "author"}, "body": "", "mergeable": True, "head": {"sha": H}}
TEAM = {"marcelveldt", "kahrendt"}


def issue(number, login, at):
    return {"id": number, "user": {"login": login}, "created_at": at, "body": "text"}


def inline(number, login, at, position=1, commit=H, reply=None):
    return {"id": number, "user": {"login": login}, "created_at": at, "body": "text", "position": position, "commit_id": commit,
            "original_commit_id": commit, "in_reply_to_id": reply, "path": "a.py", "line": 3}


def review(number, login, at, state="APPROVED", commit=LATER):
    return {"id": number, "user": {"login": login}, "submitted_at": at, "state": state, "commit_id": commit, "body": ""}


TALK = {
    "pull": PULL,
    "issue": [issue(1, "marcelveldt", "2026-01-01T10:00:00Z"), issue(2, "author", "2026-01-01T11:00:00Z"),
              issue(3, "marcelveldt", "2026-01-01T12:00:00Z"), issue(4, "stranger", "2026-01-01T10:00:00Z"),
              issue(5, "kahrendt", "2026-01-01T13:00:00Z"), issue(6, "bystander", "2026-01-01T14:00:00Z"),
              issue(8, "copilot-pull-request-reviewer[bot]", "2026-01-01T10:00:00Z")],
    "review": [inline(10, "stranger", "2026-01-01T10:00:00Z", position=None), inline(11, "stranger", "2026-01-01T10:00:00Z")],
    "reviews": [review(20, "marcelveldt", "2026-01-02T10:00:00Z"), review(21, "kahrendt", "2026-01-02T10:00:00Z", commit=H)],
}


def point(raised, settled, status="addressed"):
    return {"point": "p", "raised_by": raised, "settled_by": settled, "status": status}


def status_of(raised, settled, status="addressed", talk=TALK, author="author"):
    return verify_points([point(raised, settled, status)], talk, TEAM, author)[0]["status"]


# --- confirmed ------------------------------------------------------------------------------------

def test_confirmed_keeps_confirmed_and_downgraded_at_their_final_severity():
    judge = {**JUDGE, "decisions": [
        {"ids": ["A1", "B1"], "decision": "confirmed", "severity": "problem", "reason": "Unguarded.", "file": "a.py", "line": 3},
        {"ids": ["A2"], "decision": "downgraded", "severity": "minor", "reason": "Rare.", "file": "a.py", "line": None},
        {"ids": ["C1"], "decision": "rejected", "severity": None, "reason": "Checked.", "file": "b.py", "line": 4}]}
    assert confirmed(judge) == [{"file": "a.py", "line": 3, "severity": "problem", "reason": "Unguarded."},
                                {"file": "a.py", "line": None, "severity": "minor", "reason": "Rare."}]


# --- verify_points --------------------------------------------------------------------------------

def test_an_authors_reply_does_not_settle_a_maintainers_point():
    point = {"raised_by": "issue-1", "settled_by": ["issue-2"], "status": "addressed"}  # issue-2 is the author's
    assert verify_points([{**point, "raised_by": ["issue-1"]}], TALK, {"marcelveldt"}, "author")[0]["status"] == "open"


def test_a_maintainer_coming_back_settles_their_point():
    assert status_of(["issue-1"], ["issue-3"]) == "addressed"


def test_a_maintainers_earlier_comment_does_not_settle_it():
    assert status_of(["issue-3"], ["issue-1"]) == "open"


def test_a_maintainer_approving_a_later_commit_settles_their_point():
    assert status_of(["issue-1"], []) == "open"  # issue comments have no commit
    talk = {**TALK, "review": [inline(12, "marcelveldt", "2026-01-01T10:00:00Z", commit=H)]}
    assert status_of(["review-12"], [], talk=talk) == "addressed"


def test_an_approval_of_the_same_commit_does_not_settle_it():
    talk = {**TALK, "review": [inline(12, "kahrendt", "2026-01-01T10:00:00Z", commit=H)]}
    assert status_of(["review-12"], [], talk=talk) == "open"


def test_a_comment_of_another_maintainer_does_not_settle_it():
    assert status_of(["issue-1"], ["issue-5"]) == "open"


def test_the_author_replying_settles_a_strangers_point_unless_they_came_back():
    assert status_of(["issue-4"], ["issue-2"]) == "addressed"
    talk = {**TALK, "issue": [*TALK["issue"], issue(7, "stranger", "2026-01-01T15:00:00Z")]}
    assert status_of(["issue-4"], ["issue-2"], talk=talk) == "open"


def test_a_strangers_point_is_settled_when_its_thread_is_outdated():
    assert status_of(["review-10"], []) == "addressed"
    assert status_of(["review-11"], []) == "open"


def test_a_waiver_of_a_bots_finding_needs_a_maintainers_comment():
    assert status_of(["issue-8"], ["issue-5"], "waived") == "waived"
    assert status_of(["issue-8"], ["issue-2"], "waived") == "open"
    assert status_of(["issue-8"], ["issue-6"], "waived") == "open"


def test_a_bots_finding_the_code_fixes_stays_addressed_whoever_came_back():
    talk = {**TALK, "issue": [*TALK["issue"], issue(9, "Bot-MArley", "2026-01-01T09:00:00Z"), issue(7, "Bot-MArley", "2026-01-01T15:00:00Z")]}
    talk["issue"][-2]["user"]["id"] = talk["issue"][-1]["user"]["id"] = pr.BOT_ID
    assert status_of(["issue-9"], ["issue-2", "issue-7"], talk=talk) == "addressed"  # the author said so, and the bot confirmed it later
    assert status_of(["issue-9"], [], talk=talk) == "addressed"  # fixed without a word
    assert status_of(["issue-9"], ["issue-2"], "open", talk=talk) == "open"


def test_a_waiver_is_not_honoured_on_a_persons_point():
    assert status_of(["issue-4"], ["issue-5"], "waived") == "open"  # a stranger's
    assert status_of(["issue-1"], ["issue-5"], "waived") == "open"  # another maintainer's comment doesn't waive a maintainer's point
    assert status_of(["issue-1"], ["issue-3"], "waived") == "waived"  # the maintainer's own later comment does, by the Team rule


def test_a_team_member_author_replying_does_not_settle_a_maintainers_point():
    assert verify_points([point(["issue-1"], ["issue-5"])], TALK, TEAM, "kahrendt")[0]["status"] == "open"


def test_an_open_point_stays_open_and_an_unknown_comment_leaves_it_open():
    assert status_of(["issue-4"], ["issue-2"], "open") == "open"
    assert status_of(["issue-404"], ["issue-2"]) == "open"


def test_a_point_only_the_author_raised_is_left_out():
    points = [point(["issue-2"], [], "open"), point(["issue-1", "issue-2"], [], "open"), point(["issue-9"], [], "open")]
    assert [p["raised_by"] for p in verify_points(points, TALK, TEAM, "author")] == [["issue-1", "issue-2"], ["issue-9"]]


def test_a_team_member_authors_own_point_is_left_out_too():
    assert verify_points([point(["issue-1"], [], "open")], TALK, TEAM, "marcelveldt") == []


def test_verify_points_does_not_change_the_points_it_is_given():
    points = [point(["issue-1"], ["issue-2"])]
    verify_points(points, TALK, TEAM, "author")
    assert points[0]["status"] == "addressed"


# --- hardware_ok ----------------------------------------------------------------------------------

def test_hardware_not_needed_is_ok():
    assert hardware_ok(JUDGE, TALK, PULL)


def test_hardware_needs_a_comment_of_the_author_found_by_its_id():
    def judge(*ids):
        return {**JUDGE, "hardware": {"needed": True, "evidence": list(ids)}}
    assert hardware_ok(judge("issue-2"), TALK, PULL)
    assert not hardware_ok(judge("issue-1"), TALK, PULL)  # a maintainer's comment
    assert not hardware_ok(judge("issue-404"), TALK, PULL)
    assert not hardware_ok(judge(), TALK, PULL)


def test_hardware_accepts_the_authors_pull_request_text():
    judge = {**JUDGE, "hardware": {"needed": True, "evidence": ["body"]}}
    assert hardware_ok(judge, TALK, {**PULL, "body": "Tested on a Node 2i."})
    assert not hardware_ok(judge, TALK, PULL)


# --- verdict --------------------------------------------------------------------------------------

def decide(findings=(), points=(), legs_ok=3, pull=PULL, read_all=True, hardware=True, judge=JUDGE, changes_requested=False):
    return verdict(judge, list(findings), list(points), legs_ok, pull, read_all, hardware, changes_requested=changes_requested)


def test_nothing_in_the_way_is_ready_to_merge():
    assert decide() == "ready-to-merge"
    assert decide([{**F, "severity": "minor"}]) == "ready-to-merge"


def test_a_problem_or_a_critical_is_never_ready():
    assert decide([F]) == "almost-ready"
    assert decide([CRITICAL]) == "not-ready-yet"


@pytest.mark.parametrize("what", [{"legs_ok": 2}, {"legs_ok": 1}, {"read_all": False}, {"hardware": False}, {"pull": {**PULL, "mergeable": False}},
                                  {"points": [point(["issue-1"], [], "open")]}, {"changes_requested": True}])
def test_each_rule_limits_the_verdict_to_almost_ready(what):
    assert decide(**what) == "almost-ready"


def test_a_merge_github_hasnt_worked_out_yet_leaves_the_verdict_alone():
    assert decide(pull={**PULL, "mergeable": None}) == "ready-to-merge"


def test_a_spec_requirement_not_met_is_not_ready_yet_and_one_in_scope_that_is_unclear_is_almost_ready():
    judge = {**JUDGE, "spec": [{"requirement": "r", "status": "not-met", "evidence": "e"}]}
    assert decide(judge=judge) == "not-ready-yet"
    judge = {**JUDGE, "spec": [{"requirement": "r", "status": "not-applicable", "evidence": "e"}]}
    assert decide(judge=judge) == "ready-to-merge"


def test_a_valid_judge_answer_with_nothing_in_the_way_is_ready_to_merge():
    assert JUDGE["verdict"] in review_answer.VERDICTS
    assert decide(judge={**JUDGE, "verdict": "almost-ready"}) == "ready-to-merge"


def test_only_the_judges_not_ready_yet_lowers_the_verdict():
    assert decide(judge={**JUDGE, "verdict": "not-ready-yet"}) == "not-ready-yet"
    assert decide([F], judge={**JUDGE, "verdict": "not-ready-yet"}) == "not-ready-yet"
    assert decide([F]) == "almost-ready"


def test_a_maintainers_latest_review_decides_whether_changes_are_requested():
    def asked(*reviews, team=TEAM):
        return maintainer_changes_requested({**TALK, "reviews": list(reviews)}, team)
    assert asked(review(30, "marcelveldt", "2026-01-02T10:00:00Z", "CHANGES_REQUESTED"))
    assert not asked(review(30, "marcelveldt", "2026-01-02T10:00:00Z", "CHANGES_REQUESTED"),
                     review(31, "marcelveldt", "2026-01-03T10:00:00Z", "APPROVED"))
    assert asked(review(31, "marcelveldt", "2026-01-03T10:00:00Z", "APPROVED"),
                 review(30, "marcelveldt", "2026-01-04T10:00:00Z", "CHANGES_REQUESTED"))
    assert asked(review(30, "marcelveldt", "2026-01-02T10:00:00Z", "CHANGES_REQUESTED"),
                 review(31, "marcelveldt", "2026-01-03T10:00:00Z", "COMMENTED"),
                 review(32, "marcelveldt", "2026-01-04T10:00:00Z", "DISMISSED"))
    assert asked(review(30, "marcelveldt", "2026-01-02T10:00:00Z", "CHANGES_REQUESTED"), review(31, "kahrendt", "2026-01-03T10:00:00Z", "APPROVED"))
    assert not asked(review(30, "stranger", "2026-01-02T10:00:00Z", "CHANGES_REQUESTED"))
    assert not asked(review(30, "copilot-pull-request-reviewer[bot]", "2026-01-02T10:00:00Z", "CHANGES_REQUESTED"))
    assert not asked()


# --- place_inline ---------------------------------------------------------------------------------

DIFF = """diff --git a/a.py b/a.py
index 1..2 100644
--- a/a.py
+++ b/a.py
@@ -1,3 +1,4 @@
 one
-two
+two!
+three
 four
@@ -20,2 +21,2 @@
 x
+y
diff --git a/gone.py b/gone.py
deleted file mode 100644
--- a/gone.py
+++ /dev/null
@@ -1,1 +0,0 @@
-bye
"""


def test_a_comment_on_a_line_of_the_diffs_new_side_is_placed_and_others_go_to_the_body():
    inline_comments = [{"file": "a.py", "line": 2, "body": "Why?", "suggestion": None},     # added
                       {"file": "a.py", "line": 4, "body": "Fine.", "suggestion": "four!"},  # context
                       {"file": "a.py", "line": 3, "body": "Hm.", "suggestion": None},       # an added line
                       {"file": "a.py", "line": 9, "body": "Far.", "suggestion": None},      # outside every hunk
                       {"file": "gone.py", "line": 1, "body": "Deleted.", "suggestion": None},
                       {"file": "b.py", "line": 1, "body": "Not in it.", "suggestion": None}]
    placed, rest = place_inline(inline_comments, [], DIFF)
    assert [(c["path"], c["line"], c["side"]) for c in placed] == [("a.py", 2, "RIGHT"), ("a.py", 4, "RIGHT"), ("a.py", 3, "RIGHT")]
    assert "```suggestion\nfour!\n```" in placed[1]["body"]
    assert set(placed[0]) == {"path", "line", "side", "body"}
    assert [line.split(":")[0] for line in rest] == ["- `a.py", "- `gone.py", "- `b.py"] and "a.py:9" in rest[0]


def test_an_added_line_that_looks_like_a_file_header_changes_nothing():
    diff = """--- a/a.py
+++ b/a.py
@@ -1,2 +1,3 @@
 one
+++ x
 two
--- a/b.py
+++ b/b.py
@@ -1,1 +1,2 @@
 b
+c
"""
    assert _new_side(diff) == {"a.py": {1, 2, 3}, "b.py": {1, 2}}
    placed, rest = place_inline([{"file": "x", "line": 2, "body": "No such file.", "suggestion": None}], [], diff)
    assert placed == [] and len(rest) == 1


def test_a_suggestion_that_breaks_out_of_its_fence_is_cleaned_or_refused():
    breaking = "x\n```\n@someone [here](https://evil.example/)"
    placed, rest = place_inline([{"file": "a.py", "line": 2, "body": "Try it.", "suggestion": breaking}], [], DIFF)
    posted = "\n".join([c["body"] for c in placed] + rest)
    assert "evil.example" not in posted and not re.search(r"(?<!\\)@someone", posted)


def test_a_token_shaped_inline_comment_refuses_and_other_refusals_drop_the_comment():
    token = sandbox_check.token_samples()["other"].decode()
    with pytest.raises(clean_text.Refused, match="^token$"):
        place_inline([{"file": "a.py", "line": 2, "body": f"Use {token}.", "suggestion": None}], [], DIFF)
    placed, rest = place_inline([{"file": "a.py", "line": 2, "body": "Long. " * 1000, "suggestion": None}], [], DIFF)
    assert placed == [] and rest == []


def test_a_confirmed_critical_in_the_diff_gets_an_inline_comment_once():
    placed, rest = place_inline([], [CRITICAL, F], DIFF)
    assert [(c["path"], c["line"]) for c in placed] == [("a.py", 3)] and "It loses data." in placed[0]["body"]
    assert rest == []
    placed, _ = place_inline([{"file": "a.py", "line": 3, "body": "Same spot.", "suggestion": None}], [CRITICAL], DIFF)
    assert len(placed) == 1


def test_a_critical_outside_the_diff_goes_to_the_body():
    placed, rest = place_inline([], [{**CRITICAL, "line": 99}, {**CRITICAL, "line": None}], DIFF)
    assert placed == [] and len(rest) == 2 and "a.py:99" in rest[0] and "It loses data." in rest[1]


# --- plan -----------------------------------------------------------------------------------------

def decided(legs_ok=3, judge_ok=True, reviewed=False, action="review", new=(), followups=0, approvable=False, muted=False, moved=False):
    return plan(legs_ok, judge_ok, reviewed, action, list(new), followups, approvable, muted, moved)


def test_muted_and_moved_post_nothing():
    assert decided(muted=True) == {"kind": "nothing", "outcome": "done"}
    assert decided(moved=True) == {"kind": "nothing", "outcome": "moved"}
    assert decided(muted=True, moved=True)["outcome"] == "done"


def test_no_leg_ok_or_a_failed_judge_posts_a_line():
    assert decided(legs_ok=0) == {"kind": "line", "outcome": "incomplete"}
    assert decided(judge_ok=False) == {"kind": "line", "outcome": "incomplete"}


def test_not_reviewed():
    assert decided(approvable=True) == {"kind": "approval", "outcome": "done"}
    assert decided() == {"kind": "review", "outcome": "done"}
    for legs in (1, 2):
        assert decided(legs_ok=legs, approvable=True) == {"kind": "review", "outcome": "incomplete"}


def test_reviewed_with_three_legs():
    assert decided(reviewed=True, new=[F]) == {"kind": "followup", "outcome": "done"}
    assert decided(reviewed=True, new=[F], followups=1)["kind"] == "followup"
    assert decided(reviewed=True, approvable=True) == {"kind": "approval", "outcome": "done"}
    assert decided(reviewed=True) == {"kind": "link", "outcome": "done"}


def test_reviewed_with_one_or_two_legs():
    for legs in (1, 2):
        assert decided(legs_ok=legs, reviewed=True, new=[F]) == {"kind": "followup", "outcome": "incomplete"}
        assert decided(legs_ok=legs, reviewed=True, new=[F], followups=2) == {"kind": "nothing", "outcome": "incomplete"}
        assert decided(legs_ok=legs, reviewed=True, approvable=True) == {"kind": "nothing", "outcome": "incomplete"}


def test_review_again_counts_as_not_reviewed_and_approve_follows_the_table():
    assert decided(reviewed=True, action="review_again") == {"kind": "review", "outcome": "done"}
    assert decided(reviewed=True, action="approve", approvable=True) == {"kind": "approval", "outcome": "done"}
    assert decided(action="approve", approvable=True) == {"kind": "approval", "outcome": "done"}


def test_one_leg_out_posts_findings_says_checks_are_running_and_never_approves():
    assert plan(2, True, False, "approve", [F], 0, True, False, False) == {"kind": "review", "outcome": "incomplete"}
    assert "Some checks are still running" in body("review", JUDGE, [F], [], 2, set(), RID, H, "review")


def test_a_third_follow_up_on_a_head_posts_nothing():
    assert plan(3, True, True, "review", [F], 2, False, False, False)["kind"] == "link"


# --- push_plan ------------------------------------------------------------------------------------

def pushed(**more):
    return {"legs_ok": 3, "judge_ok": True, "reviewed_by_other": False, "reviewed_by_us": False, "base_only": False, "new": [], "followups": 0,
            "approvable": False, "muted": False, "moved": False, "draft": False, **more}


PUSH_TABLE = [
    (pushed(muted=True, moved=True, draft=True, new=[F]), "nothing", "done"),
    (pushed(moved=True, draft=True, legs_ok=0), "nothing", "moved"),
    (pushed(draft=True, legs_ok=0, new=[F], approvable=True), "nothing", "done"),
    (pushed(legs_ok=0, new=[F]), "nothing", "incomplete"),
    (pushed(judge_ok=False, reviewed_by_other=True), "nothing", "incomplete"),
    (pushed(reviewed_by_other=True, new=[F], approvable=True), "nothing", "done"),
    (pushed(reviewed_by_other=True, legs_ok=1, new=[F]), "nothing", "done"),
    (pushed(reviewed_by_us=True, new=[F]), "followup", "done"),
    (pushed(reviewed_by_us=True, new=[F], followups=1, legs_ok=2), "followup", "incomplete"),
    (pushed(base_only=True, new=[F]), "followup", "done"),
    (pushed(base_only=True, new=[F], legs_ok=1), "followup", "incomplete"),
    (pushed(reviewed_by_us=True, new=[F], followups=2), "nothing", "done"),
    (pushed(reviewed_by_us=True, approvable=True), "nothing", "done"),
    (pushed(reviewed_by_us=True, legs_ok=2), "nothing", "incomplete"),
    (pushed(base_only=True, approvable=True), "nothing", "done"),
    (pushed(base_only=True, new=[F], followups=2, legs_ok=2), "nothing", "incomplete"),
    (pushed(approvable=True), "approval", "done"),
    (pushed(approvable=True, legs_ok=2), "review", "incomplete"),
    (pushed(new=[F]), "review", "done"),
    (pushed(legs_ok=1, new=[F]), "review", "incomplete"),
]


@pytest.mark.parametrize("args, kind, outcome", PUSH_TABLE, ids=range(len(PUSH_TABLE)))
def test_push_plan(args, kind, outcome):
    assert push_plan(**args) == {"kind": kind, "outcome": outcome}


def test_a_push_never_gets_a_fixed_line():
    for values in itertools.product((0, 1, 3), *[(False, True)] * 9, (0, 2)):
        legs_ok, judge_ok, other, us, base_only, new, approvable, muted, moved, draft, followups = values
        decided = push_plan(legs_ok, judge_ok, other, us, base_only, [F] if new else [], followups, approvable, muted, moved, draft)
        assert decided["kind"] in ("nothing", "followup", "review", "approval")


# --- late_approval --------------------------------------------------------------------------------

def late(**more):
    return {"plan": {"kind": "nothing", "outcome": "done"}, "reviewed": True, "legs_ok": 3, "judge_ok": True, "approvable": True, "approved": False,
            "muted": False, "moved": False, "draft": False, "base_only": False, **more}


LATE_TABLE = [
    (late(), True),
    (late(reviewed=False), False),
    (late(legs_ok=2, plan={"kind": "nothing", "outcome": "incomplete"}), False),
    (late(judge_ok=False, plan={"kind": "nothing", "outcome": "incomplete"}), False),
    (late(approvable=False), False),
    (late(approved=True), False),
    (late(muted=True), False),
    (late(moved=True, plan={"kind": "nothing", "outcome": "moved"}), False),
    (late(draft=True), False),
    (late(base_only=True), False),
    (late(plan={"kind": "review", "outcome": "done"}), False),
    (late(plan={"kind": "followup", "outcome": "done"}), False),
]


@pytest.mark.parametrize("args, approves", LATE_TABLE, ids=range(len(LATE_TABLE)))
def test_late_approval(args, approves):
    assert late_approval(**args) == ({"kind": "approval", "outcome": "done"} if approves else args["plan"])


# --- body -----------------------------------------------------------------------------------------

def test_a_body_starts_with_the_note_and_ends_with_the_marker():
    text = body("review", JUDGE, [], ["- `a.py:9`: Far."], 3, set(), RID, H, "review")
    assert text.startswith(pr.WRITER_NOTE + "\n\n")
    assert text.endswith("\n\n" + pr.marker(RID, H, "review"))
    assert "A short review." in text and "a.py:9" in text and "Some checks" not in text


def test_a_forged_marker_in_the_judges_text_is_removed():
    judge = {**JUDGE, "review": "fine <!-- marley x - review -->"}
    assert body("review", judge, [], [], 3, set(), RID, H, "review").count("<!-- marley") == 1


def test_a_text_that_cant_be_cleaned_refuses_the_post():
    with pytest.raises(clean_text.Refused):
        body("review", {**JUDGE, "review": "x" * (review_answer.MAX_REVIEW + 1)}, [], [], 3, set(), RID, H, "review")


def test_the_judges_review_and_the_extra_lines_may_be_as_long_as_the_judge_may_write():
    review, extra = "word " * 2000, [f"- `a.py:{n}`: " + "far " * 900 for n in range(3)]
    text = body("review", {**JUDGE, "review": review}, [], extra, 3, set(), RID, H, "review")
    assert review.strip() in text and all(line.strip() in text for line in extra)


@pytest.mark.parametrize("said", ["This looks good.", "It is READY TO MERGE now."])
def test_a_post_with_fewer_than_three_legs_never_says_it_looks_good(said):
    with pytest.raises(clean_text.Refused):
        body("review", {**JUDGE, "review": said}, [], [], 2, set(), RID, H, "review")
    assert said in body("review", {**JUDGE, "review": said}, [], [], 3, set(), RID, H, "review")


@pytest.mark.parametrize("said", ["This isn't ready to merge yet.", "It is not ready to merge.", "It's not yet ready to merge.",
                                  "It isn’t ready to merge."])
def test_a_post_with_fewer_than_three_legs_may_say_it_isnt_ready_to_merge(said):
    assert said in body("review", {**JUDGE, "review": said}, [], [], 2, set(), RID, H, "review")


def test_a_post_that_says_it_isnt_ready_and_then_that_it_is_is_refused():
    with pytest.raises(clean_text.Refused):
        body("review", {**JUDGE, "review": "It wasn't ready to merge, and now it's ready to merge."}, [], [], 2, set(), RID, H, "review")
