"""Tests for compare_reviews.py: the shadow reviews set beside the routine's, as Markdown.
Run: python -m pytest scripts/test_compare_reviews.py"""

import base64
import copy
import json
import os
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import compare_reviews as cr  # noqa: E402
import propose_memory  # noqa: E402
import review_judge  # noqa: E402
from test_review_judge import CANDIDATE, RESULTS  # noqa: E402
from test_review_save import HEAD, LETTERS, NEWER, REQUEST, RID, artifact, ids_of, judged, saved  # noqa: E402

TRIAGE = "music-assistant/pr-triage"
BOT = 344840164
SHADOW = f"repos/{TRIAGE}/contents/shadow?ref=gpt-results"
# test_review_save's run started at epoch 1000000000, 2001-09-09T01:46:40Z
BEFORE, AFTER = "2001-09-09T01:46:39Z", "2026-12-01T10:00:00Z"


class Fake:
    """GitHub as a dict of path -> answer; every call is recorded."""

    def __init__(self):
        self.data, self.calls = {}, []

    def __call__(self, method, path, token, body=None, **kw):
        self.calls.append(method)
        value = self.data.get(path)
        if isinstance(value, Exception):
            raise value
        return value

    def shadow(self, value, name=None):
        name = name or f"{value['repo']}-{value['pr']}-{value['head']}-{value['request_id']}.json"
        self.last = value
        listing = self.data.setdefault(SHADOW, [])
        listing.append({"name": name, "type": "file"})
        self.data[f"repos/{TRIAGE}/contents/shadow/{name}?ref=gpt-results"] = {"content": base64.b64encode(json.dumps(value).encode()).decode()}

    def routine(self, repo="server", pr=1234, head=NEWER, reviews=(), entries=None):
        """The bot's reviews on a PR: each (id, commit, body, [(path, line, body[, start_line])][, submitted_at]); and the routine's
        responses entries. A review is submitted after the shadow run started unless it says otherwise."""
        base = f"repos/music-assistant/{repo}/pulls/{pr}/reviews"
        self.data[f"{base}?per_page=100&page=1"] = [
            {"id": rid, "user": {"id": BOT}, "commit_id": commit, "body": body, "submitted_at": (at or [AFTER])[0],
             "html_url": f"https://github.com/music-assistant/{repo}/pull/{pr}#pullrequestreview-{rid}"}
            for rid, commit, body, _, *at in reviews]
        for rid, _, _, inline, *_ in reviews:
            self.data[f"{base}/{rid}/comments?per_page=100&page=1"] = [
                {"path": path, "line": line, "body": text, **({"start_line": start[0]} if start else {}),
                 "html_url": f"https://github.com/music-assistant/{repo}/pull/{pr}#discussion_r{rid}{line}"}
                for path, line, text, *start in inline]
        if entries is not None:
            self.data[f"repos/{TRIAGE}/contents/responses/{repo}-{pr}.json?ref=responses"] = {
                "content": base64.b64encode(json.dumps(entries).encode()).decode(), "sha": "s"}

    def jobs(self, run_id, *ms):
        """The run's jobs, each lasting ms milliseconds from 10:00; None for a job that didn't run."""
        start = datetime(2026, 12, 1, 10, tzinfo=timezone.utc)
        self.data[f"repos/{TRIAGE}/actions/runs/{run_id}/jobs?per_page=100"] = {"jobs": [
            {"started_at": start.isoformat(), "completed_at": None if m is None else (start + timedelta(milliseconds=m)).isoformat()}
            for m in ms]}


class Github:
    """What decide() asks: the first citation's answer; reads only."""

    def __init__(self, refuse=None):
        self.refuse, self.asked = refuse, []

    def decide(self, entry_b64, reason):
        self.asked.append((base64.b64decode(entry_b64).decode(), reason))
        if self.refuse:
            raise propose_memory.Refused(self.refuse)
        return propose_memory.Proposal("keep-providers-small", "b", "Keep providers small", "body", "entry")


@pytest.fixture(autouse=True)
def decider(monkeypatch):
    """propose_memory.decide, replaced by the stub's answer; the stub is what github is."""
    monkeypatch.setattr(cr.propose_memory, "decide", lambda entry, reason, github: github.decide(entry, reason))


def decisions(*specs):
    """Decisions for RESULTS' findings: spec i (decision, severity, file, line, reason) is finding i's; the rest are rejected."""
    out = []
    for i, name in enumerate(ids_of(RESULTS)):
        decision, severity, file, line, reason = specs[i] if i < len(specs) else ("rejected", None, "z.py", 1, "It can't happen.")
        out.append({"ids": [name], "decision": decision, "severity": severity, "reason": reason, "file": file, "line": line})
    return out


def world(*specs, results=RESULTS, review=(), entries=None, run=555, ms=125000, request=REQUEST, memory=True, judge=None):
    fake = Fake()
    answer = judged(results, decisions=decisions(*specs)) if judge is None else judge
    if not memory:
        answer["memory_candidates"] = []
    fake.shadow(saved(artifact(judge=answer, results=results), request))
    fake.routine(reviews=review, entries=[{"time": "2026-12-01T10:00:00Z", "action": "review", "head_sha": NEWER, "posted": [],
                                           "review": {"mode": "incremental", "full_head": "c" * 40, "reason": None}}] if entries is None else entries)
    if ms is not None:
        fake.jobs(run, ms)
    return fake


def run(fake, github=None):
    return cr.report(fake, TRIAGE, "t", github or Github())


def bot_review(*inline, body="Thanks @carol!\n\n1. [PROBLEM] It is slow (`a.py:3`).", commit=NEWER, rid=11, at=AFTER):
    return (rid, commit, body, list(inline), at)


# ---- the routine's side ----

def test_only_get_is_used_and_the_routines_review_at_the_head_is_shown():
    fake = world(review=[bot_review(("a.py", 3, "[PROBLEM] It is slow."))])
    out = run(fake)
    assert set(fake.calls) == {"GET"}
    assert "> Thanks @carol!" in out and "> [PROBLEM] It is slow." in out and "`a.py:3`" in out
    assert "#pullrequestreview-11" in out


def test_a_review_of_another_commit_or_by_someone_else_is_not_the_routines_at_this_head():
    fake = world(review=[bot_review(commit=HEAD, body="OLD REVIEW", rid=12), bot_review(body="BOT NEW", rid=13)])
    fake.data[f"repos/music-assistant/server/pulls/1234/reviews?per_page=100&page=1"].append(
        {"id": 14, "user": {"id": 1}, "commit_id": NEWER, "body": "A PERSON'S REVIEW", "html_url": "u"})
    out = run(fake)
    assert "BOT NEW" in out and "OLD REVIEW" not in out and "A PERSON'S REVIEW" not in out


def test_the_routines_mode_is_shown_against_the_shadows():
    out = run(world(review=[bot_review()]))
    assert "shadow: `full`" in out and "there is no earlier full review" in out and "routine: `incremental`" in out


def test_no_routine_review_or_entry_is_said_so():
    out = run(world(entries=[]))
    assert "The routine's review at this head: none" in out and "routine: none recorded" in out


POSTED_FIRST = "The routine had already posted on this head when the shadow gathered: its review was in the shadow's input."


def test_a_head_the_routine_had_posted_on_before_the_shadow_started_is_marked():
    out = run(world(review=[bot_review(at=AFTER, rid=12), bot_review(at=BEFORE)]))
    assert POSTED_FIRST in out and "heads where the routine had already posted when the shadow gathered: 1 of 1" in out


def test_a_head_the_routine_posted_on_after_the_shadow_started_is_not_marked():
    out = run(world(review=[bot_review(at=AFTER)]))
    assert POSTED_FIRST not in out and "heads where the routine had already posted when the shadow gathered: 0 of 1" in out


def test_heads_the_routine_had_posted_on_are_counted_once_each():
    fake = world(review=[bot_review(at=BEFORE)])
    fake.shadow({**fake.last, "request_id": RID + "-b"})
    fake.shadow({**fake.last, "pr": 99, "request_id": "server-99-issue-1"})
    fake.routine(pr=99, entries=[])
    out = run(fake)
    assert out.count(POSTED_FIRST) == 2 and "heads where the routine had already posted when the shadow gathered: 1 of 2" in out


# ---- pairing ----

def test_a_critical_or_problem_in_the_same_file_within_five_lines_is_paired():
    fake = world(("confirmed", "problem", "a.py", 8, "Nothing guards it."), review=[bot_review(("a.py", 3, "[PROBLEM] It is slow."))])
    out = run(fake)
    assert "Side by side" in out and "routine `problem` `a.py:3`" in out and "shadow `problem` `a.py:8`" in out
    assert "only in the routine: 0" in out and "only in the shadow: 0" in out


def test_six_lines_away_or_another_file_is_not_paired():
    out = run(world(("confirmed", "critical", "a.py", 9, "Bad."), ("confirmed", "problem", "b.py", 3, "Worse."),
                    review=[bot_review(("a.py", 3, "[PROBLEM] It is slow."))]))
    assert "only in the routine: 1" in out and "only in the shadow: 2" in out
    assert "paired: 0" in out


def test_a_downgraded_minor_and_a_reject_are_not_the_shadows_criticals_or_problems():
    out = run(world(("downgraded", "minor", "a.py", 3, "Rare."), review=[bot_review(("a.py", 3, "[MINOR] nit"), body="Thanks!")]))
    assert "only in the shadow: 0" in out and "only in the routine: 0" in out


def test_a_downgraded_problem_counts_and_says_so():
    out = run(world(("downgraded", "problem", "a.py", 3, "Rare."), review=[bot_review(("a.py", 3, "[CRITICAL] It is slow."))]))
    assert "paired: 1" in out and "downgraded" in out


def test_a_point_in_the_body_only_is_the_routines_too():
    out = run(world(("confirmed", "problem", "a.py", 3, "Nothing guards it."), review=[bot_review()]))
    assert "paired: 1" in out


SHA = "d" * 40
FIRST = f"1. [PROBLEM] The default applies to every caller ([`a.py:3-8`](https://github.com/music-assistant/server/blob/{SHA}/a.py#L3-L8))."
SECOND = f"2. [CRITICAL] It leaks ([b.py#L40](https://github.com/music-assistant/server/blob/{SHA}/music_assistant/b.py#L40))."
INTRO = "Thanks @carol!\n\n**Requested changes**\n\n"  # the shape of a real Bot-MArley review body


def test_a_finding_with_a_body_line_and_an_inline_comment_counts_once():
    out = run(world(("confirmed", "problem", "a.py", 3, "Nothing guards it."),
                    review=[bot_review(("a.py", 3, "[PROBLEM] The default applies to every caller."), body=INTRO + FIRST)]))
    assert "paired: 1, only in the routine: 0, only in the shadow: 0" in out


def test_a_body_line_linked_as_the_routine_writes_it_is_paired_when_no_inline_comment_covers_it():
    out = run(world(("confirmed", "critical", "music_assistant/b.py", 42, "It leaks."),
                    review=[bot_review(("a.py", 3, "[PROBLEM] The default applies to every caller."), body=f"{INTRO}{FIRST}\n{SECOND}")]))
    assert "routine `critical` `music_assistant/b.py:40`" in out
    assert "paired: 1, only in the routine: 1, only in the shadow: 0" in out  # the inline point has no shadow match


LONG = f"1. [PROBLEM] The loop is unbounded ([`a.py:3-10`](https://github.com/music-assistant/server/blob/{SHA}/a.py#L3-L10))."


@pytest.mark.parametrize("line", [10, 15])
def test_a_body_range_counts_once_when_an_inline_comment_is_within_five_lines_of_any_of_it(line):
    out = run(world(review=[bot_review(("a.py", line, "[PROBLEM] The loop is unbounded."), body=INTRO + LONG)]))
    assert "only in the routine: 1" in out


def test_a_body_range_counts_apart_when_the_inline_comment_is_six_lines_past_it():
    out = run(world(review=[bot_review(("a.py", 16, "[PROBLEM] Elsewhere."), body=INTRO + LONG)]))
    assert "only in the routine: 2" in out


def test_an_inline_comments_own_range_covers_the_body_line():
    out = run(world(review=[bot_review(("a.py", 30, "[PROBLEM] The default applies to every caller.", 8), body=INTRO + FIRST)]))
    assert "only in the routine: 1" in out


def test_a_tagged_body_line_far_from_the_inline_comment_still_counts():
    out = run(world(review=[bot_review(("a.py", 100, "[PROBLEM] Elsewhere."), body=INTRO + FIRST)]))
    assert "only in the routine: 2" in out


def test_the_ids_are_named_by_their_legs():
    out = run(world(("confirmed", "problem", "a.py", 3, "Nothing guards it.")))
    first = ids_of(RESULTS)[0]
    assert f"{first} ({LETTERS[first[0]]})" in out


# ---- the judge's rejections ----

def rule(folder, name, strength):
    (folder / f"{name}.md").write_text(f"---\nname: {name}\ndescription: d\nscope: [server]\nstrength: {strength}\n---\nBody.\n", encoding="utf-8")


def test_only_rule_files_name_rules(tmp_path):
    for name, strength in (("keep-providers-small", "must"), ("prefer-x", "prefer"), ("no-y", "wont-support"), ("how-z-works", "note")):
        rule(tmp_path, name, strength)
    (tmp_path / "README.md").write_text("# The shared memory\n\nstrength: must\n", encoding="utf-8")
    (tmp_path / "skill").mkdir()
    assert cr.rule_names(tmp_path) == {"keep-providers-small", "prefer-x", "no-y"}


def test_a_rejection_naming_the_readme_names_no_rule(tmp_path):
    (tmp_path / "README.md").write_text("# The shared memory\n", encoding="utf-8")
    out = cr.report(world(("rejected", None, "a.py", 1, "As the README says.")), TRIAGE, "t", Github(), memory=tmp_path)
    assert "rejected naming a shared-memory rule: 0 of" in out


def test_rejections_show_their_reasons_and_count_those_naming_a_rule(tmp_path):
    rule(tmp_path, "keep-providers-small", "must")
    out = cr.report(world(("rejected", None, "a.py", 1, "The rule keep-providers-small says it is fine."),
                          ("rejected", None, "a.py", 2, "The caller checks it.")), TRIAGE, "t", Github(), memory=tmp_path)
    assert "> The rule keep-providers-small says it is fine." in out and "> The caller checks it." in out
    assert "rejected naming a shared-memory rule: 1 of" in out and "`keep-providers-small`" in out


def test_without_a_memory_folder_the_count_is_unknown_not_a_guess():
    out = run(world(("rejected", None, "a.py", 1, "Fine under no-schema-bump-for-frontend-only-commands."),
                    ("rejected", None, "a.py", 2, "The caller checks it.")))
    assert "naming a shared-memory rule: unknown (no memory/ folder)" in out and "memory folder: none" in out
    assert out.count("naming a shared-memory rule: unknown (no memory/ folder)") == 2  # the section and the summary


def test_the_header_names_the_memory_folder_used(tmp_path):
    out = cr.report(world(), TRIAGE, "t", Github(), memory=tmp_path)
    assert f"memory folder: `{tmp_path}`" in out and "naming a shared-memory rule: 0" in out


# ---- the legs, mode, minutes ----

def test_each_leg_shows_its_status_seconds_and_credits():
    out = run(world())
    for leg, result in RESULTS.items():
        assert f"- {leg}: `ok`" in out
    assert "5 s" in out and "credits 9" in out


def test_a_leg_saved_as_failed_is_shown_and_is_not_ok():
    """Sage without its standards: the judge decided only the other legs' findings."""
    given = review_judge.finding_ids(RESULTS, LETTERS, standards=False)
    decisions = [{"ids": [name], "decision": "confirmed", "severity": "problem", "reason": "Nothing guards it.", "file": "a.py", "line": 3} for name in given]
    files = artifact(judge=judged(decisions=decisions))
    files["gathered.json"] = {**files["gathered.json"], "sage_standards": False}
    fake = Fake()
    fake.shadow(saved(files))
    fake.routine(entries=[])
    fake.jobs(555, 1000)
    out = run(fake)
    assert "- sage: `failed`" in out and "no standards" in out and "- judge: `ok`" in out
    assert "(sage" not in out
    assert "shadow files with a leg that wasn't ok: 1 of 1" in out


def test_a_judge_that_wasnt_ok_is_counted_apart_from_the_legs():
    out = run(world(judge={"status": "x"}))  # not a shape the save job would keep ok
    assert "shadow files where the judge wasn't ok: 1 of 1" in out and "shadow files with a leg that wasn't ok: 0 of 1" in out


@pytest.mark.parametrize("status", ["timeout", "exit", "no-json", "bad-shape", "crash", "no-run"])
def test_any_status_but_ok_counts_as_not_ok(status):
    files = artifact(results={**RESULTS, "grok": {"status": status, "seconds": 3, "credits": 1}})
    fake = Fake()
    fake.shadow(saved(files))
    fake.routine(entries=[])
    fake.jobs(555, 1000)
    out = run(fake)
    assert "shadow files with a leg that wasn't ok: 1 of 1" in out


def test_a_run_with_no_artifact_is_listed_and_counted():
    fake = Fake()
    fake.shadow(saved({}))
    fake.routine(entries=[])
    fake.jobs(555)
    out = run(fake)
    assert "- claude: `no-run`" in out and "- judge: `no-run`" in out and "shadow files with a leg that wasn't ok: 1 of 1" in out
    assert "billed minutes: -" in out


def test_billed_minutes_come_from_the_runs_jobs_each_rounded_up_to_a_minute():
    out = run(world(ms=125000))
    assert "billed minutes: 3.0" in out


def test_each_job_is_rounded_up_on_its_own_and_one_that_didnt_run_costs_nothing():
    fake = world(ms=None)
    fake.jobs(555, 61000, 5000, 0, None)
    assert "billed minutes: 3.0" in run(fake)


# ---- memory candidates ----

def test_a_candidate_shows_its_entry_its_comment_and_what_decide_says():
    github = Github()
    out = run(world(), github)
    assert "https://github.com/music-assistant/server/pull/1234#issuecomment-5" in out
    assert "would open" in out and "keep-providers-small" in out and "> name: keep-providers-small" in out
    assert github.asked and github.asked[0][1] == CANDIDATE["reason"]


def test_a_refusal_is_shown_as_the_answer():
    out = run(world(), Github(refuse="this comment was already proposed in #7"))
    assert "refused: `this comment was already proposed in #7`" in out


def test_candidates_naming_the_same_comment_in_several_runs_are_shown_once():
    fake = world()
    second = copy.deepcopy(fake.last)
    second["request_id"] = RID + "-b"
    fake.shadow(second)
    fake.jobs(555, 1000)
    github = Github()
    out = run(fake, github)
    assert len(github.asked) == 1 and "named in 2 runs" in out


def test_a_runtime_error_from_decide_is_shown_not_raised(monkeypatch):
    def boom(entry, reason, github):
        raise RuntimeError("GET x: 500")

    monkeypatch.setattr(cr.propose_memory, "decide", boom)
    assert "can't be decided: `GET x: 500`" in run(world())


# ---- the summary ----

def test_the_summary_gives_counts_medians_and_p90():
    base = saved(artifact(judge=judged(RESULTS, decisions=decisions())))
    fake = Fake()
    for i, ms in enumerate((60000, 120000, 180000, 240000, 600000)):
        value = {**base, "request_id": f"{RID}-{i}", "run_id": 100 + i, "memory_candidates": []}
        fake.shadow(value)
        fake.jobs(100 + i, ms)
    fake.routine(entries=[])
    out = run(fake)
    assert "shadow files: 5" in out
    assert "billed minutes: median 3 min, p90 10 min (of 5)" in out
    assert "credits per shadow file: median 41, p90 41 (of 5)" in out


def test_the_summary_counts_distinct_heads_with_a_routine_review_incremental_and_big():
    fake = world(review=[bot_review()])
    fake.shadow({**fake.last, "request_id": RID + "-b"})  # the same head again
    fake.shadow({**fake.last, "pr": 99, "request_id": "server-99-issue-1", "mode": "incremental", "lines": 1000})
    fake.shadow({**fake.last, "pr": 98, "request_id": "server-98-issue-1", "mode": "full", "lines": 999})
    fake.routine(pr=99, entries=[])
    fake.routine(pr=98, entries=[])
    out = run(fake)
    assert "- shadow files: 4\n- heads (repo, PR and head): 3\n" in out
    assert "- heads with both a shadow file and a routine review: 1 of 3" in out
    assert "- incremental heads: 1 of 3" in out and "- heads of 1,000 or more changed lines: 1 of 3" in out


def test_counts_of_shadow_files_say_so():
    out = run(world())
    assert "- shadow files with a leg that wasn't ok: 0 of 1" in out and "- shadow files where the judge wasn't ok: 0 of 1" in out
    assert "- credits per shadow file: " in out and "heads with a leg" not in out


def test_a_file_that_is_not_a_shadow_file_is_said_so():
    fake = Fake()
    fake.data[SHADOW] = [{"name": "README.md", "type": "file"}]
    out = run(fake)
    assert "Not a shadow file" in out and "shadow files: 0" in out


def test_a_shadow_file_that_cant_be_read_is_said_so():
    fake = Fake()
    fake.data[SHADOW] = [{"name": f"server-1-{HEAD}-r.json", "type": "file"}]
    fake.data[f"repos/{TRIAGE}/contents/shadow/server-1-{HEAD}-r.json?ref=gpt-results"] = {"content": base64.b64encode(b"not json").decode()}
    assert "can't be read" in run(fake)


# ---- what comes from GitHub or the models is only ever quoted ----

def test_hostile_text_cant_break_the_structure():
    evil = "<script>alert(1)</script> & \x1b[31m red\n# Heading"
    out = run(world(("rejected", None, "a.py", 1, evil), review=[bot_review(("a.py", 3, evil), body=evil)]))
    assert "<script>" not in out and "\x1b" not in out
    assert "\n# Heading" not in out and "> # Heading" in out


def test_a_fence_in_a_file_name_cant_end_a_code_span():
    out = run(world(("confirmed", "problem", "a`b.py", 3, "Nothing guards it.")))
    assert "``a`b.py:3``" in out or "`` a`b.py:3 ``" in out


def test_main_needs_a_token(monkeypatch, capsys):
    monkeypatch.delenv("BOT_TOKEN", raising=False)
    monkeypatch.delenv("GITHUB_TOKEN", raising=False)
    assert cr.main() == 2 and "Set BOT_TOKEN" in capsys.readouterr().err


# ---- what the totals count ----

TOTALS = "criticals and problems on comparable heads, paired: {}, only in the routine: {}, only in the shadow: {}"


def test_a_comparable_head_is_counted_in_the_totals():
    out = run(world(("confirmed", "problem", "a.py", 3, "Nothing guards it."), review=[bot_review()]))
    assert "- comparable heads: 1 of 1" in out and TOTALS.format(1, 0, 0) in out and "Not in the totals" not in out


@pytest.mark.parametrize("more, reason", [
    ({"judge": {"status": "x"}, "review": [bot_review()]}, "the judge wasn't ok"),
    ({"review": []}, "the routine has no review at this head"),
    ({"review": [bot_review(at=BEFORE)]}, "the routine had already posted when the shadow gathered"),
], ids=["judge", "no-review", "posted-first"])
def test_a_head_that_cant_be_compared_is_left_out_of_the_totals_and_says_why(more, reason):
    out = run(world(("confirmed", "problem", "a.py", 9, "Nothing guards it."), **more))
    assert f"Not in the totals: {reason}." in out
    assert "- comparable heads: 0 of 1" in out and TOTALS.format(0, 0, 0) in out


def test_two_shadow_files_of_one_head_are_counted_once_by_the_newer():
    fake = world(("confirmed", "problem", "a.py", 3, "Nothing guards it."), review=[bot_review()])
    # Its name sorts first, but it started later
    fake.shadow({**fake.last, "request_id": RID + "-b", "started_at": fake.last["started_at"] + 1})
    out = run(fake)
    assert out.count("- paired: 1, only in the routine: 0, only in the shadow: 0") == 2
    assert "- comparable heads: 1 of 1" in out and TOTALS.format(1, 0, 0) in out
    assert out.count("Not in the totals: a newer shadow file of this head is counted.") == 1
    assert out.index("Not in the totals") > out.index(f"`{RID}`")


# ---- posted first, from the end of gather ----

DURING = "2001-09-09T01:47:30Z"  # 50 s after the run started; gather ended at 80 s


def test_a_routine_review_posted_before_gather_ended_is_marked():
    out = run(world(review=[bot_review(at=DURING)]))
    assert POSTED_FIRST in out


def test_without_the_steps_seconds_the_start_decides():
    value = saved(artifact())
    value["seconds"] = {**value["seconds"], "gather": None}
    fake = Fake()
    fake.shadow(value)
    fake.routine(reviews=[bot_review(at=DURING)], entries=[])
    fake.jobs(555, 1000)
    assert POSTED_FIRST not in run(fake)


# ---- paths as the models read them ----

@pytest.mark.parametrize("file", ["repo/a.py", "./a.py", "./repo/a.py"])
def test_a_path_under_repo_or_dot_pairs_with_the_routines(file):
    out = run(world(("confirmed", "problem", file, 3, "Nothing guards it."), review=[bot_review(("a.py", 3, "[PROBLEM] It is slow."))]))
    assert "- paired: 1, only in the routine: 0, only in the shadow: 0" in out


# ---- modes ----

def test_the_summary_counts_heads_by_mode_and_reason():
    fake = world()
    fake.shadow({**fake.last, "request_id": RID + "-b"})  # the same head: counted once
    fake.shadow({**fake.last, "pr": 99, "request_id": "server-99-issue-1", "mode_reason": "too many files to compare"})
    fake.shadow({**fake.last, "pr": 98, "request_id": "server-98-issue-1"})
    fake.shadow({**fake.last, "pr": 97, "request_id": "server-97-issue-1", "mode": "incremental", "mode_reason": "the delta is small and in the same places"})
    for pr in (99, 98, 97):
        fake.routine(pr=pr, entries=[])
    out = run(fake)
    assert ("- heads by mode and reason:\n  - `full` (`too many files to compare`): 2\n  - `full` (`there is no earlier full review`): 1\n"
            "  - `incremental` (`the delta is small and in the same places`): 1\n") in out
