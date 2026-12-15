"""Tests for review_save.py: the shadow file a review run leaves on gpt-results, and the memory entries in it.
Run: python -m pytest scripts/test_review_save.py"""

import base64
import copy
import json
import re
import sys
import urllib.error
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import propose_memory  # noqa: E402
import review_answer  # noqa: E402
import review_judge  # noqa: E402
import review_save  # noqa: E402
from test_review_judge import CANDIDATE, COMMENTS, JUDGED, RESULTS  # noqa: E402

HEAD = "a" * 40
NEWER = "b" * 40
RID = "server-1234-issue-99"
REQUEST = {"repo": "server", "pr": 1234, "action": "review", "head_sha": HEAD, "requested_by": "alice",
           "comments": [{"kind": "issue", "id": 99, "by": "alice", "thread": None}], "request_id": RID, "attempt": 1}
LETTERS = review_judge.letters_of(RID)
GATHERED = {"head": NEWER, "merged": True, "conflicts": [], "mode": "full", "reason": "there is no earlier full review", "lines": 300,
            "limits": {"leg_seconds": 600, "judge_seconds": 300, "leg_credits": 600, "judge_credits": 150}, "sage_standards": True,
            "comments": [{"id": name, "role": role} for name, role in COMMENTS.items()], "rule_names": ["no-schema-bump-for-frontend-only-commands"]}
TIMES = {"STARTED": "1000000000", "FOLDERS": "1000000060", "REMOVED": "1000000080", "LEGS_DONE": "1000000680", "JUDGE_START": "1000000690",
         "JUDGE_DONE": "1000000990"}
NOW = 1000001000
TODAY = "2026-12-03"


def ids_of(results):
    """The findings' IDs the judge gets, as judge_input numbers them."""
    return review_judge.finding_ids(results, LETTERS)


def judged(results=RESULTS, **more):
    """A judge's answer that decides each finding of these results."""
    decisions = [{"ids": [name], "decision": "confirmed", "severity": "problem", "reason": "Nothing guards it.", "file": "a.py", "line": 3}
                 for name in ids_of(results)]
    return {**copy.deepcopy(JUDGED), "decisions": decisions, **more}


def artifact(judge=None, results=RESULTS, **more):
    """The artifact's files as the review job hands them over."""
    files = {"gathered.json": GATHERED, "letters.json": LETTERS, **{f"{leg}.json": result for leg, result in results.items()},
             "judge.json": {"status": "ok", "answer": judged(results) if judge is None else judge, "seconds": 61.5, "credits": 30.0}}
    files.update(more)
    return {name: value for name, value in files.items() if value is not None}


def saved(files, request=REQUEST):
    return review_save.shadow(request, files, TIMES, 555, TODAY, NOW)


# ---- the shadow file ----

def test_a_whole_run():
    found = saved(artifact())
    assert found == {
        "repo": "server", "pr": 1234, "head": NEWER, "request_id": RID, "attempt": 1, "action": "review", "run_id": 555,
        "mode": "full", "mode_reason": "there is no earlier full review", "lines": 300, "limits": GATHERED["limits"], "started_at": 1000000000,
        "seconds": {"setup": 60, "gather": 20, "legs": 600, "judge": 300, "checks": 10}, "letters": LETTERS,
        "legs": {leg: {"status": "ok", "answer": result["answer"], "seconds": result["seconds"], "credits": result["credits"]} for leg, result in RESULTS.items()},
        "judge": {"status": "ok", "answer": judged(), "seconds": 61.5, "credits": 30.0},
        "memory_candidates": [{"entry": review_save.memory_entry(CANDIDATE, "server", 1234, TODAY), "reason": CANDIDATE["reason"]}]}
    json.dumps(found, allow_nan=False)


def test_without_an_artifact_nothing_ran():
    found = saved({})
    assert found["legs"] == dict.fromkeys(review_judge.LEGS, {"status": "no-run"}) and found["judge"] == {"status": "no-run"}
    assert found["head"] == HEAD and found["memory_candidates"] == [] and found["mode"] is found["limits"] is None
    assert found["seconds"] == {"setup": 60, "gather": 20, "legs": 600, "judge": 300, "checks": 10}


def test_a_leg_without_its_file_never_ran():
    files = artifact()
    del files["grok.json"]
    assert saved(files)["legs"]["grok"] == {"status": "no-run"}


@pytest.mark.parametrize("result", [{}, [], "words", None, {"status": "done"}, {"status": ["ok"]}], ids=range(6))
def test_a_leg_file_that_isnt_a_result_is_a_crash(result):
    found = saved({**artifact(), "grok.json": result if result is not None else {}})["legs"]["grok"]
    assert found == {"status": "crash", "seconds": None, "credits": None, "error": None}


def test_an_ok_leg_is_checked_again():
    files = artifact(results={**RESULTS, "claude": {**RESULTS["claude"], "answer": {"findings": "words"}}})
    leg = saved(files)["legs"]["claude"]
    assert leg == {"status": "bad-shape", "seconds": 5.0, "credits": 9.0}


@pytest.mark.parametrize("status", ["timeout", "exit", "no-json", "bad-shape"])
def test_a_failed_leg_keeps_no_answer(status):
    files = artifact(results={**RESULTS, "sage": {"status": status, "answer": ["words"], "seconds": 3, "credits": 1}})
    assert saved(files)["legs"]["sage"] == {"status": status, "seconds": 3, "credits": 1, **({"reason": None} if status == "exit" else {})}


@pytest.mark.parametrize("reason, kept", [("rate-limited", "rate-limited"), ("unknown", "unknown"), (None, None), ("Rate limited", None),
                                          ("a" * 21, None), (["refused"], None), ("a-b-c-d", None)], ids=range(7))
def test_an_exit_keeps_only_the_sandboxs_word_for_why(reason, kept):
    files = artifact(results={**RESULTS, "grok": {"status": "exit", "reason": reason, "seconds": 3, "credits": 1}})
    assert saved(files)["legs"]["grok"] == {"status": "exit", "seconds": 3, "credits": 1, "reason": kept}


@pytest.mark.parametrize("error, kept", [("JSONDecodeError", "JSONDecodeError"), (None, None), ("words words", None), ("wörds", None), (["KeyError"], None),
                                         ("E" * 31, None)], ids=range(6))
def test_a_crash_keeps_only_an_errors_name(error, kept):
    files = artifact(results={**RESULTS, "grok": {"status": "crash", "error": error}})
    assert saved(files)["legs"]["grok"] == {"status": "crash", "seconds": None, "credits": None, "error": kept}


@pytest.mark.parametrize("tools, kept", [({"view": 2, "grep": 1, "glob": 0, "other": 0}, True), ({"view": 2, "grep": 1}, False),
                                         ({"view": 2, "grep": 1, "glob": 0, "other": 0, "x": 1}, False), ({"view": -1, "grep": 1, "glob": 0, "other": 0}, False),
                                         ({"view": 1.5, "grep": 1, "glob": 0, "other": 0}, False), ({"view": True, "grep": 1, "glob": 0, "other": 0}, False),
                                         (["view"], False), (None, False)], ids=range(8))
def test_a_legs_tool_calls_are_kept_only_as_counts(tools, kept):
    files = artifact(results={**RESULTS, "grok": {**RESULTS["grok"], "tools": tools}})
    found = saved(files)["legs"]["grok"]
    assert found.get("tools") == (tools if kept else None) and ("tools" in found) == kept


@pytest.mark.parametrize("seconds", [-1, float("nan"), float("inf"), 1e6, True, "5", None])
def test_only_numbers_that_can_be_are_kept(seconds):
    files = artifact(results={**RESULTS, "grok": {**RESULTS["grok"], "seconds": seconds, "credits": seconds}})
    found = saved(files)
    assert found["legs"]["grok"]["seconds"] is found["legs"]["grok"]["credits"] is None
    json.dumps(found, allow_nan=False)


def test_sage_without_its_standards_failed():
    found = saved(artifact(**{"gathered.json": {**GATHERED, "sage_standards": False}}))["legs"]["sage"]
    assert found == {"status": "failed", "error": "no standards", "seconds": 4.0, "credits": None}


def test_sage_without_its_standards_that_never_ran_stays_so():
    files = artifact(**{"gathered.json": {**GATHERED, "sage_standards": False}})
    del files["sage.json"]
    assert saved(files)["legs"]["sage"] == {"status": "no-run"}


@pytest.mark.parametrize("head", [None, "x", "A" * 40, "a" * 39, ["a" * 40]])
def test_a_head_that_isnt_one_is_the_requests(head):
    assert saved(artifact(**{"gathered.json": {**GATHERED, "head": head}}))["head"] == HEAD


def test_a_gathered_that_isnt_an_object_counts_as_none():
    found = saved(artifact(**{"gathered.json": []}))
    assert found["head"] == HEAD and found["mode"] is None and found["legs"]["grok"]["status"] == "ok"


@pytest.mark.parametrize("name", list(TIMES))
@pytest.mark.parametrize("value", ["", "x", "0", "-5", "1e9", "1000000000\n"])
def test_a_time_that_is_missing_leaves_its_steps_seconds_out(name, value):
    found = review_save.seconds({**TIMES, name: value}, NOW)
    assert [step for step, took in found.items() if took is None] == {
        "STARTED": ["setup"], "FOLDERS": ["setup", "gather"], "REMOVED": ["gather", "legs"], "LEGS_DONE": ["legs"], "JUDGE_START": ["judge"],
        "JUDGE_DONE": ["judge", "checks"]}[name]


@pytest.mark.parametrize("value", ["", "x", "0", "-5", "1e9", "1000000000\n"])
def test_a_start_that_isnt_a_time_is_none(value):
    assert review_save.shadow(REQUEST, artifact(), {**TIMES, "STARTED": value}, 555, TODAY, NOW)["started_at"] is None


# ---- the judge, checked again ----

def test_the_judge_is_checked_against_the_legs_that_were_ok():
    results = {**RESULTS, "grok": {"status": "timeout", "answer": None, "seconds": 600, "credits": 5}}
    assert saved(artifact(results=results))["judge"]["status"] == "ok"
    # Deciding a finding of a leg that wasn't ok
    assert saved(artifact(judge=judged(), results=results))["judge"]["status"] == "bad-shape"


@pytest.mark.parametrize("judge", [
    judged(memory_candidates=[{**CANDIDATE, "comment": "pullreview-7"}]),
    judged(memory_candidates=[{**CANDIDATE, "name": "no-schema-bump-for-frontend-only-commands"}]),
    judged(review="Grok found it."),
    judged(decisions=[]),
    {**judged(), "more": 1},
    None], ids=range(6))
def test_a_judge_that_isnt_right_is_a_bad_shape_without_its_answer_or_candidates(judge):
    files = artifact(judge=judge if judge is not None else [])
    found = saved(files)
    assert found["judge"] == {"status": "bad-shape", "seconds": 61.5, "credits": 30.0} and found["memory_candidates"] == []


def test_a_wrong_triage_is_dropped_and_the_judge_kept():
    # Ruling R18: a bad triage plans nothing that hour, and the review goes on
    without = {key: value for key, value in judged().items() if key != "triage"}
    found = saved(artifact(judge=judged(triage={**JUDGED["triage"], "device": "x\n```"})))
    assert found["judge"]["status"] == "ok" and found["judge"]["answer"] == without
    assert saved(artifact(judge=judged(triage=None)))["judge"]["answer"] == without
    assert saved(artifact())["judge"]["answer"]["triage"] == JUDGED["triage"]


@pytest.mark.parametrize("change", [{"letters.json": dict(zip("ABC", reversed(list(LETTERS.values()))))}, {"letters.json": {}}, {"letters.json": None},
                                    {"gathered.json": {**GATHERED, "comments": {}}}, {"gathered.json": {**GATHERED, "comments": [{"id": "issue-5"}]}},
                                    {"gathered.json": {**GATHERED, "comments": None}}, {"gathered.json": {**GATHERED, "rule_names": None}},
                                    {"gathered.json": {**GATHERED, "rule_names": "no-schema-bump-for-frontend-only-commands"}},
                                    {"gathered.json": {**GATHERED, "rule_names": [1]}}, {"gathered.json": None}], ids=range(10))
def test_without_what_the_judge_was_checked_with_it_is_a_bad_shape(change):
    files = artifact()
    for name, value in change.items():
        if value is None:
            del files[name]
        else:
            files[name] = value
    assert saved(files)["judge"]["status"] == "bad-shape"


def test_the_rule_names_are_gathers():
    """A candidate named as a rule gather saw is refused."""
    files = artifact(judge=judged(memory_candidates=[{**CANDIDATE, "name": "a-rule-of-gathers"}]))
    assert saved(files)["judge"]["status"] == "ok"
    files["gathered.json"] = {**GATHERED, "rule_names": ["a-rule-of-gathers"]}
    assert saved(files)["judge"]["status"] == "bad-shape"


def test_the_findings_ids_are_those_judge_input_gave(tmp_path):
    """review_save takes the IDs from the same helper as judge_input, so the judge is checked against legs.json's IDs."""
    results = {**RESULTS, "sage": {"status": "exit", "answer": None, "seconds": 1, "credits": 1}}
    assert review_judge.judge_input(results, tmp_path, RID) == LETTERS
    given = [finding["id"] for entry in json.loads((tmp_path / "legs.json").read_text(encoding="utf-8"))["findings"] for finding in entry.get("findings", [])]
    assert given == review_judge.finding_ids(results, LETTERS) and len(given) == 3
    decisions = [{"ids": [name], "decision": "rejected", "severity": None, "reason": "No.", "file": "a.py", "line": None} for name in given]
    assert saved(artifact(judge={**judged(results), "decisions": decisions}, results=results))["judge"]["status"] == "ok"


def test_without_sages_standards_the_judge_decides_only_the_other_legs_ids(tmp_path):
    """judge_input, the judge's flag and the save job's check agree that Sage without its standards isn't ok."""
    gathered = {**GATHERED, "sage_standards": False}
    review_judge.judge_input(RESULTS, tmp_path, RID, standards=review_judge.sage_standards(gathered))
    given = [finding["id"] for entry in json.loads((tmp_path / "legs.json").read_text(encoding="utf-8"))["findings"] for finding in entry.get("findings", [])]
    sage = {leg: letter for letter, leg in LETTERS.items()}["sage"]
    assert given and not [name for name in given if name.startswith(sage)]
    decisions = [{"ids": [name], "decision": "confirmed", "severity": "problem", "reason": "Nothing guards it.", "file": "a.py", "line": 3} for name in given]
    found = saved(artifact(judge={**judged(), "decisions": decisions}, **{"gathered.json": gathered}))
    assert found["judge"]["status"] == "ok" and found["legs"]["sage"]["status"] == "failed"
    # A judge that decided Sage's findings too was handed IDs it never got
    assert saved(artifact(judge=judged(), **{"gathered.json": gathered}))["judge"]["status"] == "bad-shape"


@pytest.mark.parametrize("name", ["issue-٣", "issue-05", "note-5", "issue-5 "])
def test_a_candidate_citing_a_comment_no_link_can_be_built_for_is_a_bad_shape(name):
    files = artifact(judge=judged(memory_candidates=[{**CANDIDATE, "comment": name}]),
                     **{"gathered.json": {**GATHERED, "comments": [{"id": n, "role": role} for n, role in {**COMMENTS, name: "maintainer"}.items()]}})
    assert saved(files)["judge"]["status"] == "bad-shape"


@pytest.mark.parametrize("status", ["timeout", "exit", "no-json", "bad-shape", "crash"])
def test_a_judge_that_failed_keeps_its_status(status):
    files = artifact(**{"judge.json": {"status": status, "answer": judged(), "seconds": 300, "credits": 20}})
    found = saved(files)
    assert found["judge"]["status"] == status and "answer" not in found["judge"] and found["memory_candidates"] == []


def test_a_judge_that_never_ran():
    files = artifact()
    del files["judge.json"]
    assert saved(files)["judge"] == {"status": "no-run"}


# ---- memory entries ----

KINDS = {"issue": ("issuecomment-", "comment"), "review": ("discussion_r", "review-comment"), "pullreview": ("pullrequestreview-", "review")}


def test_an_entry_is_in_the_shared_memorys_format():
    assert review_save.memory_entry({**CANDIDATE, "comment": "review-6", "body": " A rule.\n", "why": "Because.\n"}, "frontend", 77, TODAY) == (
        "---\nname: keep-providers-small\ndescription: Keep each provider to one module.\nscope: [frontend]\nstrength: prefer\nsource: captured\n"
        "citation: https://github.com/music-assistant/frontend/pull/77#discussion_r6\nadded: 2026-12-03\n---\nA rule.\n\n**Why:** Because.\n")


@pytest.mark.parametrize("repo", propose_memory.REPOS)
@pytest.mark.parametrize("kind", KINDS)
def test_every_entry_is_one_the_proposal_takes_with_its_comment(repo, kind):
    candidate = {**CANDIDATE, "comment": f"{kind}-{2 ** 63 - 1}", "strength": "wont-support", "description": "A: rule, with 'quotes' and # in it."}
    entry = review_save.memory_entry(candidate, repo, 2 ** 63 - 1, TODAY)
    fields, problems = propose_memory.proposal_fields(entry)
    assert problems == [] and fields["name"] == candidate["name"] and fields["description"] == candidate["description"]
    anchor, cited = KINDS[kind]
    assert fields["citation_url"].endswith(f"#{anchor}{2 ** 63 - 1}")
    assert fields["citation"] == propose_memory.Citation(repo, 2 ** 63 - 1, cited, 2 ** 63 - 1)
    assert propose_memory.decode_entry(base64.b64encode(entry.encode()).decode()) == (entry, [])


def test_the_entrys_frame_fits_the_judges_allowance():
    """The frame is what the judge's check adds to the four texts, at the longest repository, PR number and comment ID."""
    repo = max(propose_memory.REPOS, key=len)
    for kind in KINDS:
        candidate = {**CANDIDATE, "comment": f"{kind}-{2 ** 63 - 1}", "strength": "wont-support"}
        entry = review_save.memory_entry(candidate, repo, 2 ** 63 - 1, TODAY)
        texts = sum(len(candidate[key].encode()) for key in ("name", "description", "body", "why"))
        assert len(entry.encode()) - texts <= review_answer.ENTRY_FRAME


def test_an_entry_the_judge_lets_through_fits_the_proposals_limit():
    """At the judge's limit: the longest texts its check takes."""
    room = review_answer.ENTRY_LIMIT - review_answer.ENTRY_FRAME
    candidate = {**CANDIDATE, "comment": f"pullreview-{2 ** 63 - 1}", "name": "n" * 80, "description": "d" * 120}
    candidate |= {"body": "b" * (room - 200 - 1000), "why": "w" * 1000}
    assert review_answer.judge_errors(judged(memory_candidates=[candidate]), ids_of(RESULTS), {**COMMENTS, candidate["comment"]: "maintainer"}, set()) == []
    entry = review_save.memory_entry(candidate, max(propose_memory.REPOS, key=len), 2 ** 63 - 1, TODAY)
    assert len(entry.encode()) <= propose_memory.ENTRY_LIMIT and propose_memory.proposal_fields(entry)[1] == []


# ---- main ----

class Branch:
    """gpt-results as the contents API serves it."""

    def __init__(self, there=None, conflicts=0, fails=None):
        self.files, self.calls, self.conflicts, self.fails = dict(there or {}), [], conflicts, fails

    def api(self, method, path, token, body=None, **more):
        self.calls.append((method, path, token, body))
        assert path.startswith("repos/music-assistant/pr-triage/contents/shadow/") and token == "state-token"
        name = path.split("/contents/", 1)[1].split("?", 1)[0]
        if method == "GET":
            assert path.endswith("?ref=gpt-results")
            return {"sha": self.files[name][0]} if name in self.files else None
        assert method == "PUT" and body["branch"] == "gpt-results"
        if self.fails or self.conflicts:
            code = self.fails or 409
            self.conflicts -= 1
            raise RuntimeError("PUT") from urllib.error.HTTPError(path, code, "no", {}, None)
        if body.get("sha") != (self.files[name][0] if name in self.files else None):
            raise RuntimeError("PUT") from urllib.error.HTTPError(path, 409, "no", {}, None)
        self.files[name] = (f"sha{len(self.calls)}", json.loads(base64.b64decode(body["content"])))
        return {"content": {"sha": self.files[name][0]}}


@pytest.fixture
def env(tmp_path, monkeypatch):
    folder = tmp_path / "answer"
    folder.mkdir()
    for name, value in artifact().items():
        (folder / name).write_text(value if isinstance(value, str) else json.dumps(value), encoding="utf-8")
    told = {k: REQUEST[k] for k in ("repo", "pr", "action", "head_sha", "requested_by", "comments")}
    values = {"REPO": "server", "PR": "1234", "REQUEST_ID": RID, "ATTEMPT": "1", "REQUEST": base64.b64encode(json.dumps(told).encode()).decode(),
              "ANSWER": str(folder), "STATE_TOKEN": "state-token", "GITHUB_REPOSITORY": "music-assistant/pr-triage", "GITHUB_RUN_ID": "555", **TIMES}
    for name, value in values.items():
        monkeypatch.setenv(name, value)
    monkeypatch.setattr(review_save.time, "sleep", lambda seconds: None)
    return folder


def run(monkeypatch, branch):
    monkeypatch.setattr(review_save, "api", branch.api)
    return review_save.main()


PATH = f"shadow/server-1234-{NEWER}-{RID}.json"


def test_main_saves_one_file_in_shadow(env, monkeypatch, capsys):
    branch = Branch()
    assert run(monkeypatch, branch) == 0
    (sha, found), = branch.files.values()
    assert list(branch.files) == [PATH]
    assert found["legs"]["claude"]["status"] == found["judge"]["status"] == "ok" and found["run_id"] == 555 and len(found["memory_candidates"]) == 1
    assert re.search(r"\nadded: [0-9]{4}-[0-9]{2}-[0-9]{2}\n---\n", found["memory_candidates"][0]["entry"])
    assert capsys.readouterr().out == f"saved {PATH}\nclaude: ok\ngrok: ok\nsage: ok\njudge: ok\n"


def test_main_without_an_artifact_still_saves(env, monkeypatch):
    monkeypatch.setenv("ANSWER", "")
    branch = Branch()
    assert run(monkeypatch, branch) == 0
    assert branch.files[f"shadow/server-1234-{HEAD}-{RID}.json"][1]["legs"] == dict.fromkeys(review_judge.LEGS, {"status": "no-run"})


def test_main_reads_broken_files_as_broken(env, monkeypatch):
    (env / "grok.json").write_text("{")
    (env / "judge.json").write_bytes(b"x" * 1_000_001)
    branch = Branch()
    assert run(monkeypatch, branch) == 0
    found = branch.files[PATH][1]
    assert found["legs"]["grok"]["status"] == found["judge"]["status"] == "crash"


def test_main_replaces_a_file_that_is_there(env, monkeypatch):
    branch = Branch({PATH: ("old", {})})
    assert run(monkeypatch, branch) == 0
    assert branch.calls[-1][3]["sha"] == "old" and branch.files[PATH][1]["run_id"] == 555


def test_main_tries_again_after_a_conflict(env, monkeypatch):
    branch = Branch(conflicts=2)
    assert run(monkeypatch, branch) == 0 and [call[0] for call in branch.calls] == ["GET", "PUT"] * 3


@pytest.mark.parametrize("code", [403, 500])
def test_main_fails_on_anything_else(env, monkeypatch, capsys, code):
    assert run(monkeypatch, Branch(fails=code)) == 1
    assert capsys.readouterr().out == f"saving failed: RuntimeError {code}\n"


def test_main_gives_up_after_five_conflicts(env, monkeypatch):
    branch = Branch(conflicts=9)
    assert run(monkeypatch, branch) == 1 and len(branch.calls) == 10


@pytest.mark.parametrize("name, value", [("REQUEST_ID", "server-1234-issue-98"), ("REPO", "frontend"), ("PR", "1235"), ("ATTEMPT", "0"),
                                         ("REQUEST", "e30="), ("GITHUB_RUN_ID", "x")])
def test_main_saves_nothing_for_a_request_that_isnt_right(env, monkeypatch, capsys, name, value):
    monkeypatch.setenv(name, value)
    branch = Branch()
    assert run(monkeypatch, branch) == 1 and branch.calls == []
    assert capsys.readouterr().out.startswith("saving failed: ")


def test_main_says_nothing_of_the_models(env, monkeypatch, capsys):
    (env / "judge.json").write_text(json.dumps({"status": "ok::warning::words", "answer": "words"}))
    assert run(monkeypatch, Branch()) == 0
    assert "words" not in capsys.readouterr().out


def test_a_forced_out_leg_reaches_the_shadow_file_as_forced_out():
    files = artifact(results={leg: result for leg, result in RESULTS.items() if leg != "claude"}, **{"gathered.json": {**GATHERED, "forced_out": ["claude"]}})
    legs = saved(files)["legs"]
    assert legs["claude"] == {"status": "forced-out"} and legs["grok"]["status"] == "ok"


def test_a_forced_out_sage_stays_forced_out_without_its_standards():
    files = artifact(results={leg: result for leg, result in RESULTS.items() if leg != "sage"},
                     **{"gathered.json": {**GATHERED, "forced_out": ["sage"], "sage_standards": False}})
    assert saved(files)["legs"]["sage"] == {"status": "forced-out"}


def test_a_reused_leg_is_kept_as_the_judge_saw_it():
    reused = {**RESULTS["grok"], "seconds": 0, "credits": 0, "reused": True}
    files = artifact(results={leg: result for leg, result in RESULTS.items() if leg != "grok"}, **{"gathered.json": {**GATHERED, "reused": {"grok": reused}}})
    assert saved(files)["legs"]["grok"] == {"status": "ok", "answer": RESULTS["grok"]["answer"], "seconds": 0, "credits": 0}


def test_a_sandbox_forced_out_for_a_leg_gather_didnt_force_is_a_crash():
    files = artifact(results={**RESULTS, "claude": {"status": "forced-out"}})
    legs = saved(files)["legs"]
    assert legs["claude"] == {"status": "crash", "seconds": None, "credits": None, "error": None} and legs["grok"]["status"] == "ok"
