"""Tests for responses.py. Run: python -m pytest scripts/test_responses.py"""

import base64
import json
import os
import pathlib
import subprocess
import sys

import pytest
import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import responses as rs  # noqa: E402
from fake_github import FakeGitHub  # noqa: E402

TRIAGE = "music-assistant/ai-agents"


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


def test_a_later_save_of_the_request_keeps_its_replay_claim_and_what_was_published():
    log = rs.upsert([], {"request_id": "r1", "outcome": "done", "replay_run": "12"})
    log = rs.upsert(log, {"request_id": "r1", "outcome": "done", "replay_run": "12", "publish": {"state": "published", "pr": 9}})
    log = rs.upsert(log, {"request_id": "r1", "outcome": "done", "replay_run": "13"})
    assert log == [{"request_id": "r1", "outcome": "done", "replay_run": "12", "publish": {"state": "published", "pr": 9}}]
    log = rs.upsert(log, {"request_id": "r1", "outcome": "done", "publish": {"state": "refused", "reason": "stale"}})
    assert log[0]["publish"] == {"state": "refused", "reason": "stale"}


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


def test_conflicts_on_every_try_raise(gh):
    gh.conflicts = rs.TRIES
    with pytest.raises(RuntimeError):
        save(gh, {"request_id": "r1"})
    assert gh.response_puts == rs.TRIES


def test_the_last_try_can_still_win(gh):
    gh.conflicts = rs.TRIES - 1
    save(gh, {"request_id": "r1"})
    assert gh.response_puts == rs.TRIES and gh.responses["server-1"] == [{"request_id": "r1"}]


def test_another_error_of_the_put_is_not_retried(gh):
    gh.broken.add("PUT")
    with pytest.raises(RuntimeError):
        save(gh, {"request_id": "r1"})
    assert gh.calls.count("PUT repos/music-assistant/ai-agents/contents/responses/server-1.json") == 1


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
    assert gh.responses == {} and gh.calls.count("PUT repos/music-assistant/ai-agents/contents/responses/server-1.json") == 1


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


def sized(rid):
    return {"request_id": rid, "summary": "x" * 3000}


def test_an_updated_oldest_entry_is_not_the_one_dropped():
    log = rs.upsert([sized(f"r{i}") for i in range(30)], sized("r0"))
    ids = [e["request_id"] for e in log]
    assert ids[:2] == ["r0", "r5"] and ids[-1] == "r29" and len(ids) == 26 and chars(log) < 80000


def test_an_updated_entry_in_the_middle_is_not_the_one_dropped():
    log = rs.upsert([sized(f"r{i}") for i in range(30)], sized("r2"))
    ids = [e["request_id"] for e in log]
    assert ids[:2] == ["r2", "r5"] and not {"r0", "r1", "r3", "r4"} & set(ids) and len(ids) == 26 and chars(log) < 80000


def record_step():
    """The `run` of the workflow's append step, from the parsed document."""
    document = yaml.safe_load((pathlib.Path(__file__).parent.parent / ".github/workflows/record-response.yml").read_text())
    steps = document["jobs"]["record"]["steps"]
    assert [step["name"] for step in steps] == ["Append the entry"]
    return steps[0]["run"]


def workflow_trim():
    """The Python the step writes to trim.py to append an entry."""
    run = record_step()
    start = run.index("cat > trim.py <<'PY'\n") + len("cat > trim.py <<'PY'\n")
    return run[start:run.index("\nPY\n", start)]


def run_workflow(tmp_path, log, entry):
    (tmp_path / "current.json").write_text(json.dumps(log))
    (tmp_path / "entry.json").write_text(json.dumps(entry))
    subprocess.run([sys.executable, "-c", workflow_trim()], cwd=tmp_path, check=True)
    return json.loads((tmp_path / "new.json").read_text())


def test_the_workflow_file_has_the_job_and_the_step():
    run = record_step()
    assert "trim.py" in run and "-X PUT" in run


linux_only = pytest.mark.skipif(sys.platform != "linux", reason="runs the step as bash with a stand-in gh")


@linux_only
def test_the_step_is_valid_bash(tmp_path):
    (tmp_path / "step.sh").write_text(record_step())
    subprocess.run(["bash", "-n", str(tmp_path / "step.sh")], check=True)


GH = """#!/bin/bash
echo "$*" >> "$FAKE/calls"
case "$*" in
  *"-X PUT"*) for a in "$@"; do case "$a" in content=*) printf %s "${a#content=}" | base64 -d > "$FAKE/put.json";; esac; done; exit 0 ;;
  *"-X POST"*|*branches/responses*) exit 0 ;;
  *"--jq .sha"*) [ -f "$FAKE/current.json" ] && { echo abc; exit 0; } || exit 1 ;;
  *) cat "$FAKE/current.json" ;;
esac
"""


def run_step(tmp_path, monkeypatch, current=None):
    """The whole step as bash in a folder, with a stand-in gh; (exit code, the file it PUT or None, the calls)."""
    fake, work = tmp_path / "fake", tmp_path / "work"
    fake.mkdir(), work.mkdir()
    (fake / "gh").write_text(GH)
    (fake / "gh").chmod(0o755)
    if current is not None:
        (fake / "current.json").write_text(current if isinstance(current, str) else json.dumps(current))
    entry = base64.b64encode(json.dumps({"action": "review", "posted": []}).encode()).decode()
    env = {**os.environ, "PATH": f"{fake}:{os.environ['PATH']}", "FAKE": str(fake), "REPO": "server", "PR": "1",
           "ENTRY_B64": entry, "GH_TOKEN": "t", "GITHUB_REPOSITORY": TRIAGE}
    (work / "step.sh").write_text(record_step())
    done = subprocess.run(["bash", "step.sh"], cwd=work, env=env, capture_output=True, text=True)
    put = json.loads((fake / "put.json").read_text()) if (fake / "put.json").exists() else None
    return done.returncode, put, (fake / "calls").read_text()


@linux_only
def test_the_step_writes_a_first_entry(tmp_path, monkeypatch):
    code, put, calls = run_step(tmp_path, monkeypatch)
    assert code == 0 and [e["action"] for e in put] == ["review"] and "sha=" not in calls


@linux_only
def test_the_step_appends(tmp_path, monkeypatch):
    code, put, calls = run_step(tmp_path, monkeypatch, [{"request_id": "r1"}])
    assert code == 0 and [e.get("request_id") or e["action"] for e in put] == ["r1", "review"] and "sha=abc" in calls


@linux_only
def test_the_step_keeps_fifty(tmp_path, monkeypatch):
    code, put, _ = run_step(tmp_path, monkeypatch, [{"request_id": f"r{i}"} for i in range(51)])
    assert code == 0 and len(put) == 50 and put[-1]["action"] == "review" and put[0]["request_id"] == "r2"


@linux_only
def test_the_step_bounds_the_size(tmp_path, monkeypatch):
    code, put, _ = run_step(tmp_path, monkeypatch, [{"request_id": f"r{i}", "summary": "x" * 3000} for i in range(40)])
    assert code == 0 and chars(put) < 80000 and put[-1]["action"] == "review" and len(put) > 10


@linux_only
def test_the_step_stops_on_a_file_that_is_not_json(tmp_path, monkeypatch):
    code, put, calls = run_step(tmp_path, monkeypatch, "not json")
    assert code != 0 and put is None and "-X PUT" not in calls


def test_the_workflow_keeps_fifty_and_under_the_size(tmp_path):
    log = run_workflow(tmp_path, [{"request_id": f"r{i}"} for i in range(60)], {"request_id": "new"})
    assert len(log) == 50 and log[-1]["request_id"] == "new" and log[0]["request_id"] == "r11"
    log = run_workflow(tmp_path, [{"request_id": f"r{i}", "summary": "x" * 3000} for i in range(60)], {"request_id": "new", "summary": "x" * 3000})
    assert chars(log) < 80000 and log[-1]["request_id"] == "new" and len(log) > 10


def test_the_workflow_keeps_one_huge_entry(tmp_path):
    log = run_workflow(tmp_path, [{"request_id": "old"}], {"request_id": "big", "summary": "x" * 90000})
    assert [e["request_id"] for e in log] == ["big"]


# ---- the waivers an entry records ----

LINE = 'Waived by @alice (issue-6): comment 50, "x"'
THREAD_LINE = 'Waived by @alice (review-60): comment 50, "x"'
ISSUE_LINK = "https://github.com/music-assistant/server/pull/1#issuecomment-7"
THREAD_LINK = "https://github.com/music-assistant/server/pull/1#discussion_r7"


@pytest.mark.parametrize("outcome, posted, line, counts", [
    ("done", [], LINE, True), ("failed", [], LINE, True), ("done", None, THREAD_LINE, True), ("moved", [ISSUE_LINK], LINE, False), ("incomplete", [ISSUE_LINK], LINE, False), (None, [ISSUE_LINK], LINE, False),
    ("posting", [], LINE, False), ("posting", None, LINE, False), ("posting", [ISSUE_LINK], LINE, False), ("posting", [THREAD_LINK], LINE, False), ("posting", [THREAD_LINK], THREAD_LINE, False),
    ("posting", [ISSUE_LINK], THREAD_LINE, False), ("posting", "x#issuecomment-", LINE, False), ("posting", [5, None], LINE, False)])
def test_a_waiver_counts_only_in_a_finished_entry(outcome, posted, line, counts):
    assert rs.waivers({"outcome": outcome, "posted": posted, "still_open": [line]}) == ([line] if counts else [])


@pytest.mark.parametrize("line", ["Open: Waived by @alice (issue-6): x", " " + LINE, "waived by @alice (issue-6): x", "Waived by alice (issue-6): x", "`" + LINE + "`", "Not posted: @alice (issue-6): x", None, 5, ["x"]])
def test_only_a_line_that_begins_so_is_a_waiver(line):
    assert rs.waivers({"outcome": "done", "still_open": [line, LINE]}) == [LINE]


@pytest.mark.parametrize("lines", [None, "Waived by @alice (issue-6): x", {}, 5])
def test_an_entry_without_lines_records_no_waiver(lines):
    assert rs.waivers({"outcome": "done", "still_open": lines}) == [] == rs.waivers({})


def test_conflicts_leave_a_posting_step_time_for_two_saves(gh, monkeypatch):
    waits = []
    monkeypatch.setattr(rs.time, "sleep", waits.append)
    monkeypatch.setattr(rs.random, "uniform", lambda low, high: high)
    gh.conflicts = rs.TRIES - 1
    save(gh, {"request_id": "r1"})
    assert len(waits) == rs.TRIES - 1 and 2 * sum(waits) < 150  # the step has 3 minutes
