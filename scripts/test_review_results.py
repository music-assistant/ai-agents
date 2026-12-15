"""Tests for review_results.py: the files a review run leaves on gpt-results, and which of them a later run reuses.
Run: python -m pytest scripts/test_review_results.py"""

import base64
import json
import sys
import urllib.error
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import review_judge  # noqa: E402
import review_results  # noqa: E402
from review_results import read, reusable, result_path, save, to_saved  # noqa: E402

H = "a" * 40
OTHER = "b" * 40
RID = "server-8507-issue-1"
REQ = {"action": "review", "request_id": RID}
TRIAGE = "music-assistant/pr-triage"
F = {"severity": "problem", "file": "a.py", "line": 3, "explanation": "It breaks."}
CLAUDE = {"findings": [{**F, "line": None, "fix": "Do this."}], "earlier": [], "blast_radius": [], "unread": [], "summary": "One problem."}


class Branch:
    """gpt-results as the contents API serves it."""

    def __init__(self, there=None, conflicts=0):
        self.files, self.conflicts, self.puts = {k: (f"sha-{k}", v) for k, v in (there or {}).items()}, conflicts, 0

    def api(self, method, path, token, body=None, **more):
        name = path.split("/contents/", 1)[1].split("?", 1)[0]
        assert path.startswith(f"repos/{TRIAGE}/contents/results/") and token == "t"
        if method == "GET":
            assert path.endswith("?ref=gpt-results")
            if name not in self.files:
                return None
            sha, value = self.files[name]
            return {"sha": sha, "content": base64.b64encode(json.dumps(value).encode()).decode()}
        assert method == "PUT" and body["branch"] == "gpt-results"
        self.puts += 1
        if self.conflicts:
            self.conflicts -= 1
            raise RuntimeError("PUT") from urllib.error.HTTPError(path, 409, "no", {}, None)
        if body.get("sha") != (self.files[name][0] if name in self.files else None):
            raise RuntimeError("PUT") from urllib.error.HTTPError(path, 422, "no", {}, None)
        self.files[name] = (f"sha{self.puts}", json.loads(base64.b64decode(body["content"])))
        return {"content": {"sha": self.files[name][0]}}


@pytest.fixture
def branch(monkeypatch):
    def make(**more):
        fake = Branch(**more)
        monkeypatch.setattr(review_results, "api", fake.api)
        return fake
    monkeypatch.setattr(review_results.time, "sleep", lambda seconds: None)
    return make


def test_grok_and_sage_keep_the_routines_names():
    assert result_path("server", 8507, H, "grok") == f"results/server-8507-{H}.json"
    assert result_path("server", 8507, H, "sage") == f"results/server-8507-{H}-sage.json"
    assert result_path("server", 8507, H, "posted") == f"results/server-8507-{H}-posted.json"


def test_a_timeout_is_saved_as_failed_with_its_reason():
    assert to_saved("grok", {"status": "timeout", "seconds": 600}, H, "grok-4.7", RID) == {
        "status": "failed", "error": "timeout", "model": "grok-4.7", "head_sha": H, "findings": [], "request_id": RID, "seconds": 600, "credits": None}


def test_an_ok_grok_result_is_saved_with_its_findings():
    saved = to_saved("grok", {"status": "ok", "seconds": 3, "credits": 2.0, "answer": [F]}, H, "grok-4.7", RID)
    assert saved == {"status": "ok", "model": "grok-4.7", "head_sha": H, "findings": [F], "request_id": RID, "seconds": 3, "credits": 2.0}


def test_the_tool_calls_and_what_gather_and_the_map_recorded_are_kept():
    tools = {"view": 9, "grep": 4, "glob": 1, "other": 0}
    gathered = {"mode": "full", "lines": 120, "code_map": {"symbols": 3, "bytes": 900, "seconds": 41}, "head": H}
    saved = to_saved("sage", {"status": "ok", "seconds": 3, "credits": 2.0, "answer": [F], "tools": tools}, H, "m", RID, gathered)
    assert (saved["tools"], saved["mode"], saved["lines"], saved["code_map"]) == (tools, "full", 120, {"symbols": 3, "bytes": 900, "seconds": 41})
    assert "head" not in saved
    unmapped = to_saved("judge", {"status": "timeout", "seconds": 300}, H, "m", RID, {"mode": "incremental", "lines": 8})
    assert (unmapped["mode"], unmapped["lines"], unmapped["code_map"]) == ("incremental", 8, None) and "tools" not in unmapped


def test_claude_keeps_its_whole_answer_and_the_judge_its_answer():
    saved = to_saved("claude", {"status": "ok", "seconds": 5, "credits": 9, "answer": CLAUDE}, H, "opus", RID)
    assert saved["status"] == "ok" and saved["summary"] == "One problem." and saved["findings"] == CLAUDE["findings"]
    assert {"earlier", "blast_radius", "unread"} <= set(saved)
    judged = to_saved("judge", {"status": "ok", "seconds": 5, "credits": 1, "answer": {"verdict": "almost-ready"}}, H, "m", RID)
    assert judged["answer"] == {"verdict": "almost-ready"}


def test_an_ok_result_for_this_head_is_reused():
    found = reusable({"status": "ok", "head_sha": H, "findings": [F]}, "grok", H, REQ)
    assert found == {"status": "ok", "seconds": 0, "credits": 0, "answer": [F], "reused": True}


def test_a_reused_result_reads_as_ok_to_the_judge():
    for leg, saved in (("grok", {"findings": [F]}), ("sage", {"findings": []}), ("claude", CLAUDE)):
        found = reusable({"status": "ok", "head_sha": H, **saved}, leg, H, REQ)
        assert review_judge.status_of(leg, found) == "ok"
    assert reusable({"status": "ok", "head_sha": H, **CLAUDE}, "claude", H, REQ)["answer"] == CLAUDE


def test_review_again_reuses_only_its_own_requests_results():
    saved = {"status": "ok", "head_sha": H, "findings": [], "request_id": "other"}
    assert reusable(saved, "sage", H, {"action": "review_again", "request_id": RID}) is None
    assert reusable({**saved, "request_id": RID}, "sage", H, {"action": "review_again", "request_id": RID}) is not None


def test_another_heads_result_or_a_failed_one_is_never_reused():
    assert reusable({"status": "ok", "head_sha": OTHER, "findings": []}, "grok", H, REQ) is None
    assert reusable({"status": "failed", "head_sha": H}, "grok", H, REQ) is None
    assert reusable(None, "grok", H, REQ) is None


def test_a_malformed_old_result_is_never_reused():
    assert reusable({"status": "ok", "head_sha": H, "findings": [{"severity": "huge"}]}, "grok", H, REQ) is None
    assert reusable({"status": "ok", "head_sha": H, "findings": "x"}, "sage", H, REQ) is None


def test_read_returns_the_value_or_none(branch):
    branch(there={f"results/server-1-{H}.json": {"status": "ok"}})
    assert read(TRIAGE, f"results/server-1-{H}.json", "t") == {"status": "ok"}
    assert read(TRIAGE, f"results/server-2-{H}.json", "t") is None


def test_save_replaces_a_file_and_retries_a_conflict(branch):
    fake = branch(there={f"results/server-1-{H}.json": {"old": 1}}, conflicts=2)
    assert save(TRIAGE, f"results/server-1-{H}.json", {"new": 1}, "t") is True
    assert fake.files[f"results/server-1-{H}.json"][1] == {"new": 1} and fake.puts == 3


def test_a_posted_file_is_never_overwritten(branch):
    path = f"results/server-1-{H}-posted.json"
    fake = branch(there={path: {"url": "first"}})
    assert save(TRIAGE, path, {"url": "x"}, "t", once=True) is False
    assert fake.files[path][1] == {"url": "first"} and fake.puts == 0


def test_once_creates_a_new_file(branch):
    path = f"results/server-1-{H}-posted.json"
    fake = branch()
    assert save(TRIAGE, path, {"url": "x"}, "t", once=True) is True
    assert fake.files[path][1] == {"url": "x"}


def test_once_that_loses_a_race_returns_false(branch, monkeypatch):
    path = f"results/server-1-{H}-posted.json"
    fake = branch()
    real = fake.api
    gets = []

    def racing(method, p, token, body=None, **more):
        if method == "GET":
            gets.append(1)
            if len(gets) == 1:
                return None
            return real(method, p, token)
        fake.files[path] = ("other", {"url": "theirs"})
        return real(method, p, token, body)

    monkeypatch.setattr(review_results, "api", racing)
    assert save(TRIAGE, path, {"url": "x"}, "t", once=True) is False
    assert fake.files[path][1] == {"url": "theirs"}
