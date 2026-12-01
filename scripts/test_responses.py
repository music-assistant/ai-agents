"""Tests for responses.py. Run: python -m pytest scripts/test_responses.py"""

import json
import os
import pathlib
import subprocess
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import responses as rs  # noqa: E402
from fake_github import FakeGitHub  # noqa: E402

TRIAGE = "music-assistant/pr-triage"


@pytest.fixture
def gh(monkeypatch):
    monkeypatch.setattr(rs.time, "sleep", lambda seconds: None)
    return FakeGitHub()


def save(gh, entry, folder="responses"):
    rs.save(gh.api, TRIAGE, "server", 1, entry, "t", folder)


def test_an_entry_is_updated_in_place_and_keeps_its_links():
    log = rs.upsert([], {"request_id": "r1", "outcome": "posting", "posted": ["u1"]})
    log = rs.upsert(log, {"request_id": "r1", "outcome": "done", "posted": ["u2", "u1"]})
    assert len(log) == 1 and log[0]["posted"] == ["u1", "u2"] and log[0]["outcome"] == "done"


def test_an_update_keeps_the_place_of_the_entry():
    log = [{"request_id": "r1"}, {"request_id": "r2"}]
    assert [e["request_id"] for e in rs.upsert(log, {"request_id": "r1", "outcome": "done"})] == ["r1", "r2"]


def test_entries_without_an_id_are_never_merged():
    assert len(rs.upsert([{"action": "review"}], {"request_id": "r1"})) == 2
    assert len(rs.upsert([{"action": "review"}], {"action": "review"})) == 2


def test_the_last_fifty_stay():
    log = [{"request_id": f"r{i}"} for i in range(50)]
    assert [e["request_id"] for e in rs.upsert(log, {"request_id": "new"})][0::49] == ["r1", "new"]
    assert len(rs.upsert(log[:49], {"request_id": "new"})) == 50


def test_find_returns_the_entry_or_none():
    log = [{"request_id": "r1", "outcome": "done"}, {"action": "review"}]
    assert rs.find(log, "r1")["outcome"] == "done" and rs.find(log, "r2") is None


def test_a_save_creates_the_file_and_reads_it_back(gh):
    assert rs.read(gh.api, TRIAGE, "server", 1, "t") == []
    save(gh, {"request_id": "r1"})
    assert rs.read(gh.api, TRIAGE, "server", 1, "t") == [{"request_id": "r1"}]
    save(gh, {"request_id": "r1", "outcome": "done"})
    assert gh.responses["server-1"] == [{"request_id": "r1", "outcome": "done"}] and gh.response_puts == 2


def test_the_poller_state_is_untouched(gh):
    save(gh, {"request_id": "r1"})
    assert gh.puts == 0 and gh.state["pending"] == {}


def test_drafts_have_their_own_files(gh):
    save(gh, {"request_id": "r1"}, folder="drafts")
    assert gh.drafts["server-1"] == [{"request_id": "r1"}] and "server-1" not in gh.responses


def test_a_save_reads_again_after_a_conflict(gh):
    gh.conflicts = 2
    save(gh, {"request_id": "r1"})
    assert [e["request_id"] for e in gh.responses["server-1"]] == ["r1"] and gh.response_puts == 3


def test_a_save_keeps_what_another_writer_added_meanwhile(gh):
    gh.responses["server-1"] = [{"action": "review"}]
    late = []

    def api(method, path, *args, **kwargs):
        if method == "PUT" and not late:  # someone else saves between our read and our write
            late.append(1)
            gh.responses["server-1"].append({"action": "recheck"})
            gh.shas["responses/server-1.json"] = "other"
        return gh.api(method, path, *args, **kwargs)

    rs.save(api, TRIAGE, "server", 1, {"request_id": "r1"}, "t")
    assert [e.get("action") or e["request_id"] for e in gh.responses["server-1"]] == ["review", "recheck", "r1"]


def test_five_conflicts_in_a_row_raise(gh):
    gh.conflicts = 5
    with pytest.raises(RuntimeError):
        save(gh, {"request_id": "r1"})
    assert gh.response_puts == 5


def test_the_fifth_try_can_still_win(gh):
    gh.conflicts = 4
    save(gh, {"request_id": "r1"})
    assert gh.response_puts == 5 and gh.responses["server-1"] == [{"request_id": "r1"}]


def test_another_error_of_the_put_is_not_retried(gh):
    gh.broken.add("PUT")
    with pytest.raises(RuntimeError):
        save(gh, {"request_id": "r1"})
    assert gh.calls.count("PUT repos/music-assistant/pr-triage/contents/responses/server-1.json") == 1


def test_a_failed_read_is_not_an_empty_log(gh):
    gh.broken.add("GET")          # only a 404 means there is no file yet
    with pytest.raises(RuntimeError):
        save(gh, {"request_id": "r1"})
    assert gh.response_puts == 0


@pytest.mark.parametrize("content", ["{oops", '{"a": 1}', '"text"', ""])
def test_a_file_that_is_not_a_list_is_an_error(gh, content):
    gh.responses["server-1"] = content
    with pytest.raises(RuntimeError):
        rs.read(gh.api, TRIAGE, "server", 1, "t")
    with pytest.raises(RuntimeError):
        save(gh, {"request_id": "r1"})
    assert gh.response_puts == 0


def test_a_file_that_appears_between_read_and_put_is_merged(gh):
    made = []

    def api(method, path, *args, **kwargs):
        if method == "PUT" and not made:  # a routine's record creates the file after our read found none
            made.append(1)
            gh.responses["server-1"] = [{"action": "review"}]
        return gh.api(method, path, *args, **kwargs)

    rs.save(api, TRIAGE, "server", 1, {"request_id": "r1"}, "t")
    assert gh.responses["server-1"] == [{"action": "review"}, {"request_id": "r1"}] and gh.response_puts == 2


def test_a_422_to_a_put_with_a_sha_raises_at_once(gh):
    gh.responses["server-1"] = [{"action": "review"}]
    gh.invalid = True
    with pytest.raises(RuntimeError):
        save(gh, {"request_id": "r1"})
    assert gh.response_puts == 1


def test_a_put_answered_404_is_not_saved(gh):
    gh.missing.add("PUT ")
    with pytest.raises(RuntimeError):
        save(gh, {"request_id": "r1"})
    assert gh.responses == {} and gh.calls.count("PUT repos/music-assistant/pr-triage/contents/responses/server-1.json") == 1


def test_the_files_live_on_the_responses_branch_only(gh):
    save(gh, {"request_id": "r1"})
    assert all(call.endswith("?ref=responses") for call in gh.calls if call.startswith("GET") and "/contents/" in call)
    assert gh.api("GET", f"repos/{TRIAGE}/contents/responses/server-1.json", "t") is None
    assert gh.api("GET", f"repos/{TRIAGE}/contents/responses/server-1.json?ref=main", "t") is None
    assert gh.api("PUT", f"repos/{TRIAGE}/contents/responses/server-1.json", "t", {"branch": "main", "content": "W10=", "sha": "f0"}) is None
    assert gh.response_puts == 1


def test_posted_may_be_null():
    old, new = {"request_id": "r1", "posted": None}, {"request_id": "r1", "posted": None}
    assert rs.upsert([old], new)[0]["posted"] is None
    assert rs.upsert([old], {"request_id": "r1", "posted": ["u"]})[0]["posted"] == ["u"]
    assert rs.upsert([{"request_id": "r1", "posted": ["u"]}], new)[0]["posted"] == ["u"]
    assert rs.upsert([{"request_id": "r1", "posted": ["u"]}], {"request_id": "r1"})[0]["posted"] == ["u"]


def test_find_without_an_id_gives_none():
    assert rs.find([{"action": "review"}, {"request_id": None}], None) is None


def chars(log):
    return len(json.dumps(log, indent=1))


def test_the_log_is_bounded_by_size():
    log = []
    for i in range(60):
        log = rs.upsert(log, {"request_id": f"r{i}", "summary": "x" * 3000})
    assert chars(log) < 80000 and log[-1]["request_id"] == "r59" and 10 < len(log) < 50


def test_one_huge_entry_is_kept_alone():
    log = rs.upsert([{"request_id": "old"}], {"request_id": "big", "summary": "x" * 90000})
    assert [e["request_id"] for e in log] == ["big"]


def test_an_updated_oldest_entry_is_not_the_one_dropped():
    log = [{"request_id": "r0", "summary": "x" * 3000}] + [{"request_id": f"r{i}", "summary": "x" * 3000} for i in range(1, 26)]
    log = rs.upsert(log, {"request_id": "r0", "summary": "x" * 3000})
    assert log[0]["request_id"] == "r0" and chars(log) < 80000


def workflow_trim():
    """The Python the workflow runs to append an entry, as written in record-response.yml."""
    text = (pathlib.Path(__file__).parent.parent / ".github/workflows/record-response.yml").read_text()
    start = text.index("<<'PY'\nimport json\nlog = json.load(open(\"current.json\"))") + len("<<'PY'\n")
    return text[start:text.index("\nPY\n", start)]


def run_workflow(tmp_path, log, entry):
    (tmp_path / "current.json").write_text(json.dumps(log))
    (tmp_path / "entry.json").write_text(json.dumps(entry))
    subprocess.run([sys.executable, "-c", workflow_trim()], cwd=tmp_path, check=True)
    return json.loads((tmp_path / "new.json").read_text())


def test_the_workflow_keeps_fifty_and_under_the_size(tmp_path):
    log = run_workflow(tmp_path, [{"request_id": f"r{i}"} for i in range(60)], {"request_id": "new"})
    assert len(log) == 50 and log[-1]["request_id"] == "new" and log[0]["request_id"] == "r11"
    log = run_workflow(tmp_path, [{"request_id": f"r{i}", "summary": "x" * 3000} for i in range(60)], {"request_id": "new", "summary": "x" * 3000})
    assert chars(log) < 80000 and log[-1]["request_id"] == "new" and len(log) > 10


def test_the_workflow_keeps_one_huge_entry(tmp_path):
    log = run_workflow(tmp_path, [{"request_id": "old"}], {"request_id": "big", "summary": "x" * 90000})
    assert [e["request_id"] for e in log] == ["big"]
