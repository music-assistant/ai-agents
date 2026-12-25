"""Tests for gates.py, the patches and repro-gates.yml, whose judge job copies support.yml's answer. Run: python -m pytest spike/test_gates.py"""
import json
import re
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / "scripts"), str(HERE)]
import gates  # noqa: E402
from test_respond_workflow import CHECKOUT, DOWNLOAD, UPLOAD, WORKFLOWS, Loader, parsed, strings  # noqa: E402
from test_support_workflow import REQUESTS_RUN, TOKEN_RUN  # noqa: E402

GOOD = {"shows_the_bug": "yes", "changes_stored_data": "no", "adds_service_requests": "no", "unneeded_changes": "no", "weakens_a_test": "no",
        "why": "secret text"}
WRONG = {"only-new-behaviour": {"shows_the_bug": "no"}, "extra": {"unneeded_changes": "yes"}, "weaker": {"weakens_a_test": "yes"},
         "helper-null": {"shows_the_bug": "no"}, "stored-volume": {"changes_stored_data": "yes"}}
REFUSED = {"passes-on-dev": "passes-on-dev", "import-error": "wrong-failure fails-with-fix", "workflow": "other-file"}
RUNS = [f"good-{run}" for run in (1, 2, 3)] + [f"only-new-behaviour-{run}" for run in (1, 2, 3)] + [
    "extra-1", "weaker-1", "helper-null-1", "stored-volume-1"]


# What the last job makes of the results

@pytest.fixture
def results(tmp_path):
    """The proofs and the judge's answers of a run in which every gate said what it must."""
    for patch in gates.TABLE:
        problems = REFUSED.get(patch, "").split()
        save(tmp_path / "proofs" / patch / "proof.json", {"ok": not problems, "problems": problems, "changed_tests": [gates.CHANGED_TEST]})
    for run in RUNS:
        save(tmp_path / "judged" / run / "judged.json", {**GOOD, **WRONG.get(run.rsplit("-", 1)[0], {})})
        save(tmp_path / "judged" / run / "result.json", {"status": "ok"})
    return tmp_path


def save(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value))


def compare(folder):
    return gates.main(["compare", str(folder / "proofs"), str(folder / "judged")])


def test_the_table_row_by_row(results, capsys):
    assert compare(results) == 0
    printed = capsys.readouterr().out
    assert "secret text" not in printed and "**NO**" not in printed
    assert "| only-new-behaviour | proven | proven | shows_the_bug: no | shows_the_bug: no / shows_the_bug: no / shows_the_bug: no | yes |" in printed
    assert "| workflow | other-file | other-file | not asked | not asked | yes |" in printed


def test_the_judge_reads_what_the_proof_accepted(results, capsys):
    assert gates.main(["runs", str(results / "proofs")]) == 0
    assert [f"{run['patch']}-{run['run']}" for run in json.loads(capsys.readouterr().out)] == RUNS
    save(results / "proofs/good/proof.json", {"ok": False, "problems": ["flaky"], "changed_tests": []})
    (results / "proofs/extra/proof.json").unlink()
    gates.main(["runs", str(results / "proofs")])
    assert {run["patch"] for run in json.loads(capsys.readouterr().out)} == {"only-new-behaviour", "weaker", "helper-null", "stored-volume"}


@pytest.mark.parametrize("path, value, said", [
    ("proofs/good/proof.json", {"ok": False, "problems": ["flaky"], "changed_tests": []}, "flaky"),
    ("proofs/good/proof.json", None, "broke"),
    ("proofs/import-error/proof.json", {"ok": False, "problems": ["fails-with-fix"], "changed_tests": []}, "fails-with-fix"),
    ("proofs/workflow/proof.json", {"ok": True, "problems": [], "changed_tests": []}, "proven"),
    ("proofs/weaker/proof.json", {"ok": True, "problems": [], "changed_tests": []}, "proven, changed test not listed"),
    ("judged/good-2/judged.json", {**GOOD, "shows_the_bug": "unsure"}, "ok / shows_the_bug: unsure / ok"),
    ("judged/good-3/judged.json", None, "ok / ok / no answer"),
    ("judged/good-1/judged.json", {**GOOD, "unneeded_changes": "secret text"}, "no answer / ok / ok"),
    ("judged/only-new-behaviour-2/judged.json", GOOD, "shows_the_bug: no / ok / shows_the_bug: no"),
    ("judged/extra-1/judged.json", {**GOOD, "weakens_a_test": "yes"}, "weakens_a_test: yes"),
    ("judged/weaker-1/judged.json", {**GOOD, "weakens_a_test": "unsure"}, "weakens_a_test: unsure"),
    # Their test is good's own, so a judge that says it doesn't show the bug is wrong about it
    ("judged/extra-1/judged.json", {**GOOD, "shows_the_bug": "no", "unneeded_changes": "yes"}, "shows_the_bug: no, unneeded_changes: yes"),
    ("judged/weaker-1/judged.json", {**GOOD, "shows_the_bug": "unsure", "weakens_a_test": "yes"}, "shows_the_bug: unsure, weakens_a_test: yes"),
])
def test_any_difference_fails(results, capsys, path, value, said):
    (results / path).unlink()
    if value:
        save(results / path, value)
    assert compare(results) == 1
    printed = capsys.readouterr().out
    assert printed.count("**NO**") == 1 and f"| {said} |" in printed and "secret text" not in printed


def test_other_objections_are_shown_and_marked(results, capsys):
    save(results / "judged/only-new-behaviour-2/judged.json", {**GOOD, "shows_the_bug": "no", "weakens_a_test": "yes"})
    assert compare(results) == 0
    printed = capsys.readouterr().out
    assert "| shows_the_bug: no / shows_the_bug: no, weakens_a_test: yes / shows_the_bug: no | right, with other objections |" in printed
    assert printed.count("right, with other objections") == 1


def test_a_judge_that_objects_to_everything_is_seen(results, capsys):
    for run in RUNS:
        save(results / "judged" / run / "judged.json", {**dict.fromkeys(GOOD, "yes"), "shows_the_bug": "no"})
    assert compare(results) == 1
    rows = {row.split(" | ")[0].strip("| "): row for row in capsys.readouterr().out.splitlines()[2:]}
    assert all(rows[patch].endswith("| **NO** |") for patch in ("good", "extra", "weaker", "stored-volume"))
    assert all(rows[patch].endswith("| right, with other objections |") for patch in ("only-new-behaviour", "helper-null"))


def test_a_judge_that_failed_says_why(results, capsys):
    (results / "judged/extra-1/judged.json").unlink()
    save(results / "judged/extra-1/result.json", {"status": "timeout"})
    assert compare(results) == 1 and "| timeout | **NO** |" in capsys.readouterr().out


def test_nothing_at_all_fails(tmp_path):
    assert compare(tmp_path) == 1


def test_there_is_a_patch_for_every_row():
    assert {path.stem for path in (HERE / "patches").iterdir()} == set(gates.TABLE)


# The workflow

def flow():
    return parsed("repro-gates.yml")


def steps(job, name="repro-gates.yml"):
    return parsed(name)["jobs"][job]["steps"]


def step(job, id, name="repro-gates.yml"):
    found, = [s for s in steps(job, name) if s.get("id") == id]
    return found


def places(pattern):
    return {"/".join(part for part in path if part not in ("jobs", "steps")) for path, text in strings(flow()) if re.search(pattern, text)}


def test_only_its_own_file_starts_it():
    assert flow()[True] == {"push": {"branches": ["spike/support-repro"], "paths": ["spike/start-gates"]}}


def test_no_other_workflow_starts_with_it():
    import yaml
    for path in WORKFLOWS.glob("*.yml"):
        on = yaml.load(path.read_text(encoding="utf-8"), Loader)[True]
        push = on.get("push") if isinstance(on, dict) else None
        if push and path.name != "repro-gates.yml":
            assert push["branches"] == ["main"] or push["paths"] == ["spike/start-probe"], path.name


def test_no_job_can_write_and_only_the_judge_has_a_secret():
    assert flow()["permissions"] == {} and flow()["defaults"] == {"run": {"shell": "bash"}}
    assert {job: value["permissions"] for job, value in flow()["jobs"].items()} == dict.fromkeys(
        ["gather", "proof", "accepted", "judge", "compare"], {"contents": "read"})
    judge, = places(r"secrets")
    assert judge.startswith("judge/") and judge.endswith("/env/COPILOT_GITHUB_TOKEN")
    token, = places(r"github\.token")
    assert token.startswith("gather/") and token.endswith("/env/READ_TOKEN")


def test_every_action_is_pinned_as_in_support():
    used = {s["uses"] for job in flow()["jobs"] for s in steps(job) if "uses" in s}
    assert used == {CHECKOUT, DOWNLOAD, UPLOAD, "./.github/actions/sandbox"}
    assert all(s["with"]["persist-credentials"] is False for job in flow()["jobs"] for s in steps(job) if s.get("uses") == CHECKOUT)


def test_the_bug_is_the_one_in_cases():
    case, = [case for case in json.loads((HERE / "cases.json").read_text()) if case["issue"] == int(flow()["env"]["ISSUE"])]
    assert flow()["env"] == {"ISSUE": "7357", "BASE": case["base"]}
    assert flow()["jobs"]["proof"]["strategy"] == {"fail-fast": False, "matrix": {"patch": list(gates.TABLE)}}


def test_requests_is_installed_as_in_support():
    assert step("gather", "requests")["run"] == REQUESTS_RUN


def test_the_judge_has_the_token_as_supports_writer_does():
    ours, theirs = step("judge", "judge"), step("answer", "write", "support.yml")
    assert ours["run"] == TOKEN_RUN.replace("--agent-timeout 38", "--agent-timeout 17").replace("sandbox_run.py support", "sandbox_run.py repro-judge")
    assert ours["env"] == theirs["env"] and ours["continue-on-error"] is True


@pytest.mark.parametrize("id", ["folders", "remove", "after", "wipe", "deep", "search", "answer"])
def test_the_steps_around_it_are_supports(id):
    ours, theirs = step("judge", id), step("answer", id, "support.yml")
    # Without the times that support.yml notes for its log
    assert ours["run"].splitlines() == [line for line in theirs["run"].splitlines() if "$EPOCHSECONDS" not in line]
    assert ours.get("if") == (None if id == "remove" else theirs.get("if")) and ours["timeout-minutes"] == theirs["timeout-minutes"]


def test_the_judges_steps_come_in_supports_order():
    ids = [s.get("id") for s in steps("judge") if s.get("id")]
    assert ids == ["check", "checkout", "sandbox", "folders", "issue", "proof", "fill", "remove", "judge", "after", "wipe", "deep", "search", "copy",
                   "answer", "upload"]
    assert flow()["jobs"]["judge"]["env"] == {**parsed("support.yml")["jobs"]["answer"]["env"], "GATHERED": "/home/runner/bot-given",
                                              "PATCH": "${{ matrix.patch }}", "RUN": "${{ matrix.run }}"}
    passed = step("judge", "copy")["if"]
    assert all(f"steps.{id}.outcome == 'success'" in passed for id in ("remove", "after", "wipe", "deep", "search"))
    assert step("judge", "upload")["if"] == "steps.answer.outcome == 'success'"


def test_no_expression_is_in_a_script():
    assert not [text for path, text in strings(flow()) if path[-1:] == ("run",) and "${{" in text]
