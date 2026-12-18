"""Tests for review_write.py: the writer's input and the merge of its texts into the judge's result.
Run: python -m pytest scripts/test_review_write.py"""

import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import review_write  # noqa: E402

OK_JUDGE = {"status": "ok", "seconds": 9, "credits": 3, "answer": {"review": "1. [PROBLEM] x", "inline": [], "placement": None, "verdict": "almost-ready"}}
OK_WRITER = {"status": "ok", "answer": {"review": "Thanks @c!\n\n1. [PROBLEM] x", "inline": [], "placement_comment": ""}}


def test_merged_result_puts_the_writing_in():
    out = review_write.merged_result(OK_JUDGE, OK_WRITER)
    assert out["status"] == "ok" and out["answer"]["review"].startswith("Thanks @c!") and out["answer"]["verdict"] == "almost-ready"
    assert (out["seconds"], out["credits"]) == (9, 3) and OK_JUDGE["answer"]["review"] == "1. [PROBLEM] x"


@pytest.mark.parametrize("writer, status", [(None, "crash"), ({"status": "timeout"}, "timeout"),
    ({"status": "ok", "answer": {"review": "no tags", "inline": [], "placement_comment": ""}}, "bad-shape"),
    ({"status": "ok"}, "bad-shape"), ({"status": "forced-out"}, "crash"), ({"status": "whatever"}, "crash"), ([], "crash")])
def test_a_failed_writer_fails_the_judge(writer, status):
    out = review_write.merged_result(OK_JUDGE, writer)
    assert out["status"] == status and "answer" not in out and (out["seconds"], out["credits"]) == (9, 3)


@pytest.mark.parametrize("judge", [{"status": "timeout", "seconds": 300}, {"status": "bad-shape"}, None])
def test_a_failed_judge_is_handed_over_as_it_is(judge):
    assert review_write.merged_result(judge, OK_WRITER) == judge


@pytest.fixture
def env(tmp_path, monkeypatch):
    folders = {"BOT_BOX": tmp_path / "box", "BOT_JUDGE_OUT": tmp_path / "judge-out", "BOT_WRITER_OUT": tmp_path / "writer-out"}
    for name, folder in folders.items():
        folder.mkdir()
        monkeypatch.setenv(name, str(folder))
    (folders["BOT_JUDGE_OUT"] / "judge").mkdir()
    (folders["BOT_WRITER_OUT"] / "writer").mkdir()
    monkeypatch.setenv("MERGED", str(tmp_path / "merged.json"))
    monkeypatch.setenv("GITHUB_OUTPUT", str(tmp_path / "output"))
    return {**folders, "MERGED": tmp_path / "merged.json", "GITHUB_OUTPUT": tmp_path / "output"}


def test_input_puts_judged_json_only_for_an_ok_judge(env):
    (env["BOT_JUDGE_OUT"] / "judge" / "result.json").write_text(json.dumps(OK_JUDGE))
    assert review_write.main(["input"]) == 0
    assert json.loads((env["BOT_BOX"] / "judged.json").read_text()) == OK_JUDGE["answer"]
    assert env["GITHUB_OUTPUT"].read_text() == "write=true\n"


@pytest.mark.parametrize("result", [json.dumps({"status": "timeout"}), "not json", None])
def test_input_writes_nothing_for_a_judge_that_isnt_ok(env, result):
    if result is not None:
        (env["BOT_JUDGE_OUT"] / "judge" / "result.json").write_text(result)
    assert review_write.main(["input"]) == 0
    assert not (env["BOT_BOX"] / "judged.json").exists() and env["GITHUB_OUTPUT"].read_text() == "write=false\n"


def test_input_removes_token_shapes_from_what_it_puts_in_the_box(env):
    token = "github_pat_" + "a" * 40
    judge = {**OK_JUDGE, "answer": {**OK_JUDGE["answer"], "review": f"1. [PROBLEM] x {token}"}}
    (env["BOT_JUDGE_OUT"] / "judge" / "result.json").write_text(json.dumps(judge))
    assert review_write.main(["input"]) == 0
    assert token not in (env["BOT_BOX"] / "judged.json").read_text() and "[removed]" in (env["BOT_BOX"] / "judged.json").read_text()


def test_input_writes_nothing_into_a_box_with_a_link(env, capsys):
    (env["BOT_JUDGE_OUT"] / "judge" / "result.json").write_text(json.dumps(OK_JUDGE))
    (env["BOT_BOX"] / "judged.json").symlink_to(env["MERGED"])
    assert review_write.main(["input"]) == 1
    assert not env["MERGED"].exists() and not env["GITHUB_OUTPUT"].exists()
    assert capsys.readouterr().out == "writer input failed: RemovalRefused\n"


def test_merge_writes_the_merged_result(env):
    (env["BOT_JUDGE_OUT"] / "judge" / "result.json").write_text(json.dumps(OK_JUDGE))
    (env["BOT_WRITER_OUT"] / "writer" / "result.json").write_text(json.dumps(OK_WRITER))
    assert review_write.main(["merge"]) == 0
    assert json.loads(env["MERGED"].read_text()) == review_write.merged_result(OK_JUDGE, OK_WRITER)


def test_merge_without_a_writer_result_is_a_crash(env):
    (env["BOT_JUDGE_OUT"] / "judge" / "result.json").write_text(json.dumps(OK_JUDGE))
    assert review_write.main(["merge"]) == 0
    assert json.loads(env["MERGED"].read_text()) == {"status": "crash", "seconds": 9, "credits": 3}


def test_merge_with_a_judge_answer_it_cant_read_fails_and_writes_nothing(env, capsys):
    (env["BOT_JUDGE_OUT"] / "judge" / "result.json").write_text(json.dumps({"status": "ok", "answer": "text"}))
    (env["BOT_WRITER_OUT"] / "writer" / "result.json").write_text(json.dumps(OK_WRITER))
    assert review_write.main(["merge"]) == 1
    assert not env["MERGED"].exists() and capsys.readouterr().out == "writer merge failed: TypeError\n"


def test_anything_else_is_refused(capsys):
    assert review_write.main([]) == 2 and review_write.main(["write"]) == 2
