"""Tests for bench_report.py: which logged reviews the bench may replay, and the page that compares its answers.
Run: python -m pytest scripts/test_bench_report.py"""

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bench_report  # noqa: E402

HEAD = "ab" * 20
ENTRY = {"request_id": "server-12-issue-77", "action": "review", "time": "2026-12-17T10:05:00Z", "talk_at": "2026-12-17T10:01:00Z",
         "head_sha": HEAD, "legs": {"claude": "ok", "grok": "ok", "sage": "ok"}, "judge": "ok", "review": {"full_head": HEAD, "mode": "full"},
         "verdict": "almost-ready", "posted": ["https://github.com/music-assistant/server/pull/12#pullrequestreview-9"],
         "still_open": ["[critical] a.py:3: boom", "[problem] b.py:4: meh", "[problem] c.py:5: meh"]}
PR = {"repo": "server", "pr": 12, "title": "Add a thing", "author": "someone", "bot": False, "head": HEAD, "size": "M", "state": "open"}
NOW = datetime(2026, 12, 18, 12, tzinfo=timezone.utc)


def test_eligible_needs_ok_parts_a_post_full_mode_the_same_head_and_another_author():
    assert bench_report.eligible(ENTRY, PR)
    assert bench_report.eligible({**ENTRY, "action": "push", "request_id": f"server-12-push-{HEAD[:12]}"}, PR)
    assert bench_report.eligible({**ENTRY, "action": "review_again"}, PR)
    for change in ({"action": "refresh"}, {"action": "respond"}, {"legs": {"claude": "ok", "grok": "timeout", "sage": "ok"}},
                   {"legs": {"claude": "ok", "grok": "ok"}}, {"legs": None}, {"judge": "crash"}, {"posted": []}, {"posted": None},
                   {"review": {"full_head": HEAD, "mode": "incremental"}}, {"review": None}, {"head_sha": "cd" * 20}, {"talk_at": None},
                   {"talk_at": "soon"}, {"request_id": "server-12-refresh-abababababab-2612171005"}, {"request_id": "frontend-12-issue-77"}):
        assert not bench_report.eligible({**ENTRY, **change}, PR), change
    for change in ({"author": "marcelveldt"}, {"author": "MarcelVeldt"}, {"bot": True}, {"author": "Bot-MArley"}, {"author": "renovate[bot]"}):
        assert not bench_report.eligible(ENTRY, {**PR, **change}), change
    assert not bench_report.eligible(ENTRY, {**PR, "author": "Someone"}, exclude=("someone",))
    # Marcel's PRs are never picked, whoever else is left out
    assert not bench_report.eligible(ENTRY, {**PR, "author": "marcelveldt"}, exclude=("someone",))


def test_pick_rows_takes_each_prs_newest_eligible_review_newest_first():
    other = {**PR, "repo": "frontend", "pr": 30, "head": "cd" * 20, "size": "XL", "state": "merged", "title": "Other"}
    older = {**ENTRY, "request_id": "frontend-30-issue-1", "head_sha": "cd" * 20, "time": "2026-12-16T09:00:00Z", "still_open": []}
    newer = {**older, "request_id": "frontend-30-review-2", "action": "review_again", "time": "2026-12-18T09:00:00Z"}
    failed = {**older, "request_id": "frontend-30-issue-3", "time": "2026-12-18T11:00:00Z", "judge": "timeout"}
    stale = {**ENTRY, "request_id": "server-12-issue-1", "time": "2026-12-01T09:00:00Z"}
    rows = bench_report.pick_rows([PR, other], {("server", 12): [stale, ENTRY], ("frontend", 30): [older, newer, failed, "junk"]},
                                  {"frontend#30": {"spec": [{"requirement": "r", "status": "met", "evidence": ""}]}}, NOW, 7)
    assert [r["entry"] for r in rows] == [f"frontend#30@frontend-30-review-2@{'cd' * 6}", f"server#12@server-12-issue-77@{'ab' * 6}"]
    assert rows[1] == {"repo": "server", "pr": 12, "title": "Add a thing", "request_id": "server-12-issue-77", "head12": "ab" * 6,
                       "time": "2026-12-17T10:05:00Z", "author": "someone", "size": "M", "state": "open", "verdict": "almost-ready",
                       "criticals": 1, "problems": 2, "has_spec": False, "entry": f"server#12@server-12-issue-77@{'ab' * 6}"}
    assert rows[0]["has_spec"] is True and rows[0]["criticals"] == rows[0]["problems"] == 0
    # Only reviews of the last days count
    assert bench_report.pick_rows([PR], {("server", 12): [stale]}, {}, NOW, 7) == []


def test_pick_prints_a_list_for_people_and_the_entries_for_the_bench():
    rows = bench_report.pick_rows([PR], {("server", 12): [ENTRY]}, {}, NOW, 7)
    text = bench_report.pick_text(rows)
    assert text.splitlines()[0].startswith("server#12  2026-12-17 10:05  @someone  M  open  almost-ready  1 critical, 2 problems")
    assert text.splitlines()[0].endswith("Add a thing") and text.splitlines()[-1] == f"entries: server#12@server-12-issue-77@{'ab' * 6}"
    assert bench_report.pick_text([]) == "No eligible reviews.\n"


def test_pr_of_reads_a_graphql_pull_request():
    node = {"number": 12, "title": "T", "state": "MERGED", "headRefOid": HEAD, "additions": 40, "deletions": 20,
            "repository": {"name": "server"}, "author": {"login": "someone", "__typename": "User"}}
    assert bench_report.pr_of(node) == {**PR, "title": "T", "state": "merged"}
    assert bench_report.pr_of({**node, "author": {"login": "renovate", "__typename": "Bot"}})["bot"] is True
    assert bench_report.pr_of({**node, "author": None})["bot"] is True


def decision(ids, made, severity, file="a.py", line=3, reason="why"):
    return {"ids": ids, "decision": made, "severity": severity, "reason": reason, "file": file, "line": line}


def test_judges_table_flags_differences():
    rows = bench_report.judges_table({"opus": {"decisions": [{"ids": ["A1"], "decision": "confirmed", "severity": "problem"}], "verdict": "almost-ready"},
                                      "astra": {"decisions": [{"ids": ["A1"], "decision": "rejected", "severity": None}], "verdict": "almost-ready"}})
    assert {r["item"]: r["differs"] for r in rows}["A1"] is True and {r["item"]: r["differs"] for r in rows}["verdict"] is False


def test_judges_table_has_a_row_per_finding_then_the_decisions_beside_them():
    opus = {"decisions": [decision(["A2", "B1"], "confirmed", "critical"), decision(["A10"], "downgraded", "minor")], "verdict": "needs-work",
            "hardware": {"needed": True, "evidence": []}, "spec": [{"requirement": "r1", "status": "met", "evidence": ""}],
            "placement": {"verdict": "community", "signals": [], "comment": "x"}}
    astra = {**opus, "decisions": [decision(["A2"], "confirmed", "critical"), decision(["B1", "A10"], "rejected", None)],
             "hardware": {"needed": False, "evidence": []}, "spec": [{"requirement": "r1", "status": "partly-met", "evidence": ""}]}
    rows = bench_report.judges_table({"opus": opus, "astra": astra})
    assert [r["item"] for r in rows] == ["A2", "A10", "B1", "verdict", "hardware.needed", "spec: r1", "placement.verdict"]
    assert rows[0] == {"item": "A2", "values": {"opus": "confirmed critical", "astra": "confirmed critical"}, "differs": False}
    assert rows[1]["values"] == {"opus": "downgraded minor", "astra": "rejected"} and rows[1]["differs"]
    assert rows[4]["values"] == {"opus": "yes", "astra": "no"} and rows[5]["differs"] and not rows[6]["differs"]
    # A judge that left a finding or a requirement out differs from one that didn't
    rows = bench_report.judges_table({"opus": opus, "astra": {"decisions": [], "verdict": "needs-work"}})
    assert {r["item"]: (r["values"]["astra"], r["differs"]) for r in rows}["spec: r1"] == ("", True)
    assert "placement.verdict" in {r["item"] for r in rows}
    assert "placement.verdict" not in {r["item"] for r in bench_report.judges_table({"astra": astra | {"placement": None}})}


DIFF = """diff --git a/a.py b/a.py
--- a/a.py
+++ b/a.py
@@ -1,2 +1,3 @@
 one
+two
 three
"""


def test_off_diff_criticals_lists_only_criticals_off_the_diff():
    answer = {"decisions": [decision(["A1"], "confirmed", "critical", "a.py", 2, "on the diff"),
                            decision(["A2"], "confirmed", "critical", "a.py", 40, "off the diff"),
                            decision(["B1"], "downgraded", "critical", "c.py", None, "a file not in it"),
                            decision(["B2"], "confirmed", "problem", "a.py", 41, "a problem"),
                            decision(["C1"], "rejected", None, "a.py", 42, "rejected")],
              "inline": [{"file": "a.py", "line": 50, "body": "[PROBLEM] an inline comment off the diff", "suggestion": None}]}
    assert bench_report.off_diff_criticals(answer, DIFF) == ["- `a.py:40`: [CRITICAL] off the diff", "- `c.py`: [CRITICAL] a file not in it"]
    assert bench_report.off_diff_criticals({**answer, "decisions": answer["decisions"][:1]}, DIFF) == []


def answer(review, inline=(), verdict="almost-ready", criticals=()):
    return {"decisions": [decision(["A1"], "confirmed", "problem"), *criticals], "spec": [], "human_points": [], "vendored": [],
            "hardware": {"needed": False, "evidence": []}, "verdict": verdict, "review": review,
            "inline": [{"file": "a.py", "line": 2, "body": body, "suggestion": None} for body in inline],
            "memory_candidates": [], "triage": {}, "summary": "s"}


EVIL = "<script>alert(1)</script>"
PR_WITH_FOUR_COMBOS = {
    "repo": "server", "pr": 12, "title": f"Title {EVIL}", "author": "someone", "size": "M", "head": HEAD,
    "posted": [{"url": "https://github.com/music-assistant/server/pull/12#pullrequestreview-9", "body": f"posted body {EVIL}",
                "inline": [{"path": "a.py", "line": 2, "body": f"posted inline {EVIL}"}]}],
    "diff": DIFF,
    "judges": [
        {"label": "claude-opus-5.5", "status": "ok",
         "answer": answer("1. [PROBLEM] facts", criticals=[decision(["B1"], "confirmed", "critical", "a.py", 40, "off the diff")]),
         "combos": [{"writer": "claude-opus-5.5", "status": "ok", "answer": answer(f"opus writes {EVIL}", [f"[PROBLEM] inline {EVIL}"])},
                    {"writer": "gpt-6.3-astra:high", "status": "ok", "answer": answer("astra writes")}]},
        {"label": "gpt-6.3-astra", "status": "ok", "answer": answer("1. [PROBLEM] facts", verdict="needs-work"),
         "combos": [{"writer": "claude-opus-5.5", "status": "bad-shape", "answer": None},
                    {"writer": "gpt-6.3-astra:high", "status": "not run", "answer": None}]}]}


def test_page_has_every_column_a_blind_toggle_and_escapes_text():
    html = bench_report.page([PR_WITH_FOUR_COMBOS])
    assert html.count('class="combo"') == 4 and "posted" in html and "hide models" in html.lower() and "<script>alert" not in html


def test_page_shows_the_posted_review_each_combination_the_judges_and_their_off_diff_criticals():
    html = bench_report.page([PR_WITH_FOUR_COMBOS])
    assert html.startswith("<!DOCTYPE html>") and html.count("<script>") == 1 and "http" not in html.split("<script>")[1].split("</script>")[0]
    assert "&lt;script&gt;alert(1)&lt;/script&gt;" in html and 'href="https://github.com/music-assistant/server/pull/12"' in html
    for text in ("posted body", "posted inline", "opus writes", "astra writes", "[PROBLEM] inline", "a.py:2", "claude-opus-5.5 / gpt-6.3-astra:high",
                 "gpt-6.3-astra / claude-opus-5.5", "bad-shape", "not run", "@someone", HEAD[:12], "[CRITICAL] off the diff"):
        assert text in html, text
    # The verdicts differ, and the table says so
    assert html.count('class="differs"') >= 1 and "needs-work" in html
    # An off-diff critical is the judge's, under the judge, not under a writer
    judge_part = html.split('class="judges"')[1]
    assert "[CRITICAL] off" in judge_part and "[CRITICAL] off" not in html.split('class="judges"')[0]


def test_page_says_what_it_does_not_have():
    bare = {**PR_WITH_FOUR_COMBOS, "posted": None, "diff": None, "title": None, "author": None,
            "judges": [{"label": "j", "status": "timeout", "answer": None, "combos": [{"writer": "w", "status": "not run", "answer": None}]}]}
    html = bench_report.page([bare])
    assert "posted.json" in html and "timeout" in html and html.count('class="combo"') == 1


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value))


def artifact(folder, name, judge, writers, judge_result, merged, talk_at="2026-12-17T10:01:00Z", repo="server", number=12):
    part = folder / name
    write(part / "gathered.json", {"head": HEAD, "lines": 120, "bench": {"request_id": f"{repo}-{number}-issue-77", "talk_at": talk_at, "posted": []}})
    write(part / "models.json", {"judge": {"model": judge, "effort": ""},
                                 "writers": [{"n": n, "model": model, "effort": effort} for n, (model, effort) in enumerate(writers, 1)]})
    if judge_result is not None:
        write(part / "judge.json", judge_result)
    for n, result in enumerate(merged, 1):
        if result is not None:
            write(part / f"merged-{n}.json", result)


def test_load_reads_the_runs_artifacts_and_posted_json(tmp_path):
    writers = [("claude-opus-5.5", ""), ("gpt-6.3-astra", "high")]
    ok = {"status": "ok", "answer": answer("facts")}
    artifact(tmp_path, "bench-first.run-server-12-2", "gpt-6.3-astra", writers, ok, [{"status": "bad-shape"}])
    artifact(tmp_path, "bench-first.run-server-12-1", "claude-opus-5.5", writers, ok,
             [{"status": "ok", "answer": answer("opus")}, {"status": "ok", "answer": answer("astra")}])
    artifact(tmp_path, "bench-first.run-home-assistant-addon-4-1", "claude-opus-5.5", writers[:1], {"status": "timeout"}, [],
             talk_at="2026-12-18T10:01:00Z", repo="home-assistant-addon", number=4)
    write(tmp_path / "posted.json", {"server#12": {"title": "T", "author": "someone", "diff": DIFF,
                                                   "posted": [{"url": "u", "body": "b", "inline": []}]}})
    first, second = bench_report.load(tmp_path)
    assert (first["repo"], first["pr"], first["title"], first["posted"], first["diff"]) == ("home-assistant-addon", 4, None, None, None)
    assert first["judges"] == [{"label": "claude-opus-5.5", "status": "timeout", "answer": None,
                                "combos": [{"writer": "claude-opus-5.5", "status": "not run", "answer": None}]}]
    assert (second["repo"], second["pr"], second["title"], second["author"], second["size"], second["head"]) == ("server", 12, "T", "someone", "M", HEAD)
    assert second["diff"] == DIFF and second["posted"] == [{"url": "u", "body": "b", "inline": []}]
    opus, astra = second["judges"]
    assert (opus["label"], opus["status"], astra["label"]) == ("claude-opus-5.5", "ok", "gpt-6.3-astra")
    assert [(c["writer"], c["status"], (c["answer"] or {}).get("review")) for c in opus["combos"]] == [
        ("claude-opus-5.5", "ok", "opus"), ("gpt-6.3-astra:high", "ok", "astra")]
    assert [(c["writer"], c["status"], c["answer"]) for c in astra["combos"]] == [
        ("claude-opus-5.5", "bad-shape", None), ("gpt-6.3-astra:high", "not run", None)]


def test_load_shows_the_judges_own_answer_when_there_was_no_writer(tmp_path):
    artifact(tmp_path, "bench-x-server-12-1", "claude-opus-5.5", [], {"status": "ok", "answer": answer("judge's own")}, [])
    (found,) = bench_report.load(tmp_path)
    assert found["judges"][0]["combos"] == [{"writer": "no writer", "status": "ok", "answer": answer("judge's own")}]


def test_load_names_each_judge_by_its_run_when_runs_share_models(tmp_path):
    ok = {"status": "ok", "answer": answer("facts")}
    writers = [("gpt-6.3-astra", "")]
    artifact(tmp_path, "bench-old-server-12-1", "claude-opus-5.5", writers, ok, [{"status": "ok", "answer": answer("old words")}])
    artifact(tmp_path, "bench-new-server-12-1", "claude-opus-5.5", writers, ok, [{"status": "ok", "answer": answer("new words")}])
    (found,) = bench_report.load(tmp_path)
    assert [(j["label"], j["combos"][0]["answer"]["review"]) for j in found["judges"]] == [
        ("new: claude-opus-5.5", "new words"), ("old: claude-opus-5.5", "old words")]


@pytest.mark.parametrize("args", [[], ["pick", "--days", "x"], ["page"], ["other"]])
def test_main_refuses_bad_arguments(args):
    with pytest.raises(SystemExit) as raised:
        bench_report.main(args)
    assert raised.value.code == 2


def test_main_page_writes_the_file(tmp_path):
    artifact(tmp_path / "runs", "bench-x-server-12-1", "claude-opus-5.5", [("w", "")], {"status": "ok", "answer": answer("f")},
             [{"status": "ok", "answer": answer("w")}])
    out = tmp_path / "page.html"
    assert bench_report.main(["page", str(tmp_path / "runs"), "--out", str(out)]) == 0
    assert out.read_text(encoding="utf-8").count('class="combo"') == 1
