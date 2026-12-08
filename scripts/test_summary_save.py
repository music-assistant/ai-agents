"""Tests for summary_save.py: the summary writer's lines, judged one by one and saved to summaries.json. Run: python -m pytest scripts/test_summary_save.py"""

import json
import sys
from datetime import timedelta
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import needs_triage  # noqa: E402
import poll_replies as pr  # noqa: E402
import summary_save  # noqa: E402
from test_dashboard_build import SHADOW, TRIAGE, Fake, writes  # noqa: E402

REQUEST = [{"id": n, "key": "server#1", "issue": 5, "asked": "Could you test?", "reply": "Works."} for n in (1, 2, 3, 4)]


def says(*items, status="ok"):
    return {"status": status, "answer": {"summaries": [{"id": i, "line": line} for i, line in items]}, "seconds": 3.0, "credits": 1.0}


@pytest.fixture
def gh(monkeypatch, tmp_path):
    """dashboard-shadow without summaries.json, the build's request in the replies folder, and the summaries artifact's folder."""
    monkeypatch.setenv("GITHUB_REPOSITORY", TRIAGE)
    monkeypatch.setenv("STATE_TOKEN", "state")
    monkeypatch.setenv("ANSWER", str(tmp_path / "answer"))
    monkeypatch.setenv("REPLIES", str(tmp_path / "replies"))
    gh = Fake()
    gh.branches.add(SHADOW)
    monkeypatch.setattr(needs_triage, "api", gh.api)
    monkeypatch.setattr(pr, "clock", lambda: gh.now)
    (tmp_path / "replies").mkdir()
    (tmp_path / "replies" / "replies.json").write_text(json.dumps(REQUEST))
    return gh


def answered(tmp_path, result):
    (tmp_path / "answer").mkdir(exist_ok=True)
    (tmp_path / "answer" / "result.json").write_text(json.dumps(result))


def tried(gh, *ids, tries=1):
    return {str(n): {"tries": tries, "at": gh.now.isoformat()} for n in ids}


def saved(gh):
    text = gh.texts.get((SHADOW, "summaries.json"))
    return None if text is None else json.loads(text)


def test_save_keeps_only_valid_summaries(gh, tmp_path):
    answered(tmp_path, says((9, "reporter confirmed the fix"), (1, "x" * 300), (2, "github_pat_" + "a" * 40), (3, "reporter confirmed the fix"),
                            (3, "reporter says it still fails"), (4, "$" * 120)))
    assert summary_save.main() == 0
    # Not 9, which wasn't asked for; nor 1, too long; nor 2, a token; nor 3's second line; nor 4, which cleaning makes too long
    assert saved(gh) == {"3": {"line": "reporter confirmed the fix", "at": gh.now.isoformat()}, **tried(gh, 1, 2, 4)}
    assert writes(gh) == [f"PUT repos/{TRIAGE}/contents/summaries.json"]
    assert all(body["branch"] == SHADOW for _, body in gh.puts)


def test_a_bad_first_line_leaves_the_place_to_a_good_one(gh, tmp_path):
    answered(tmp_path, says((3, "x" * 121), (3, "reporter asks how to test")))
    assert summary_save.main() == 0
    assert saved(gh) == {"3": {"line": "reporter asks how to test", "at": gh.now.isoformat()}, **tried(gh, 1, 2, 4)}


def test_the_line_is_saved_as_cleaning_left_it(gh, tmp_path):
    answered(tmp_path, says((1, "reporter says it costs $5 and pings @alice")))
    assert summary_save.main() == 0
    assert saved(gh)["1"]["line"] == "reporter says it costs \\$5 and pings alice"


@pytest.mark.parametrize("result", [
    says((9, "reporter confirmed the fix"), (1, "x" * 300)),
    says((1, "reporter confirmed the fix"), status="bad-shape"),
    {"status": "crash", "error": None},
    {"status": "ok", "answer": [{"id": 1, "line": "reporter confirmed the fix"}]},
    {"status": "ok", "answer": {"summaries": [{"id": 1, "line": "ok"}], "more": 1}},
    "not an object",
])
def test_a_try_is_counted_for_each_reply_when_no_line_survives(gh, tmp_path, result):
    answered(tmp_path, result)
    assert summary_save.main() == 0
    assert saved(gh) == tried(gh, 1, 2, 3, 4)


def test_failed_lines_count_tries(gh, tmp_path):
    earlier = (gh.now - timedelta(hours=1)).isoformat()
    gh.texts[(SHADOW, "summaries.json")] = json.dumps({"2": {"tries": 1, "at": earlier}, "4": {"line": "reporter confirmed the fix", "at": earlier},
                                                       "70": {"tries": 2, "at": earlier}})
    answered(tmp_path, says((3, "reporter asks how to test"), (1, "x" * 300)))
    assert summary_save.main() == 0
    # 4's saved line stays: a try never takes a line's place
    assert saved(gh) == {"3": {"line": "reporter asks how to test", "at": gh.now.isoformat()}, **tried(gh, 1), **tried(gh, 2, tries=2),
                         "4": {"line": "reporter confirmed the fix", "at": earlier}, "70": {"tries": 2, "at": earlier}}


@pytest.mark.parametrize("folder", [True, False])
def test_missing_result_counts_every_reply(gh, tmp_path, folder):
    # Without the folder the summaries artifact wasn't there to download
    if folder:
        (tmp_path / "answer").mkdir()
    gh.texts[(SHADOW, "summaries.json")] = json.dumps({"1": {"tries": 2, "at": (gh.now - timedelta(hours=1)).isoformat()}})
    assert summary_save.main() == 0
    assert saved(gh) == {**tried(gh, 1, tries=3), **tried(gh, 2, 3, 4)}


@pytest.mark.parametrize("request_", [None, "broken", [{"key": "server#1"}], [{"id": "1"}], [{"id": True}]])
def test_writes_nothing_for_a_request_that_isnt_the_builds(gh, tmp_path, request_):
    if request_ is None:
        (tmp_path / "replies" / "replies.json").unlink()
    else:
        (tmp_path / "replies" / "replies.json").write_text(request_ if isinstance(request_, str) else json.dumps(request_))
    answered(tmp_path, says((1, "reporter confirmed the fix")))
    assert summary_save.main() == 0
    assert writes(gh) == []


def test_keeps_the_saved_ones_and_prunes_those_over_30_days(gh, tmp_path):
    recent, old = (gh.now - timedelta(days=29)).isoformat(), (gh.now - timedelta(days=31)).isoformat()
    gh.texts[(SHADOW, "summaries.json")] = json.dumps({"70": {"line": "reporter confirmed the fix", "at": recent},
                                                       "71": {"line": "reporter reports a new problem", "at": old},
                                                       "72": {"line": "no time"}, "73": "not an entry", "74": {"tries": 3, "at": recent},
                                                       "75": {"tries": 3, "at": old}, "76": {"tries": "3", "at": recent},
                                                       "77": {"tries": True, "at": recent}})
    answered(tmp_path, says((1, "reporter asks how to test"), (2, "reporter confirmed the fix"), (3, "reporter confirmed the fix"),
                            (4, "reporter confirmed the fix")))
    assert summary_save.main() == 0
    assert saved(gh) == {"70": {"line": "reporter confirmed the fix", "at": recent}, "74": {"tries": 3, "at": recent},
                         "1": {"line": "reporter asks how to test", "at": gh.now.isoformat()},
                         **{str(n): {"line": "reporter confirmed the fix", "at": gh.now.isoformat()} for n in (2, 3, 4)}}


@pytest.mark.parametrize("there", ["not json", "[1, 2]", ""])
def test_an_unreadable_file_is_taken_for_an_empty_one(gh, tmp_path, there):
    gh.texts[(SHADOW, "summaries.json")] = there
    answered(tmp_path, says((1, "reporter asks how to test")))
    assert summary_save.main() == 0
    assert saved(gh) == {"1": {"line": "reporter asks how to test", "at": gh.now.isoformat()}, **tried(gh, 2, 3, 4)}


def test_the_log_has_nothing_of_the_model(gh, tmp_path, capsys):
    answered(tmp_path, says((1, "reporter confirmed the fix"), (2, "secret words of the model " + "y" * 200)))
    assert summary_save.main() == 0
    out = capsys.readouterr().out
    assert "confirmed" not in out and "secret" not in out and "Works" not in out
    assert "writer: ok" in out and "kept 1 of 4" in out and "counted a try for 3 replies" in out


def test_read_gives_the_entries_and_the_sha(gh):
    assert summary_save.read(TRIAGE, "state") == ({}, None)
    gh.texts[(SHADOW, "summaries.json")] = json.dumps({"5": {"line": "l", "at": gh.now.isoformat()}, "6": {"tries": 1, "at": gh.now.isoformat()}})
    assert summary_save.read(TRIAGE, "state") == ({"5": {"line": "l", "at": gh.now.isoformat()}, "6": {"tries": 1, "at": gh.now.isoformat()}}, "t0")
