"""Tests for bench.yml and bench_plan.py: the plan of a bench run, its steps beside review.yml's, and its scripts as bash.
What only Linux can do is skipped elsewhere. Run: python -m pytest scripts/test_bench_workflow.py"""

import json
import os
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bench_plan  # noqa: E402
import respond_gather as rg  # noqa: E402
from test_respond_workflow import CHANNELS, bash, strings  # noqa: E402
from test_review_workflow import CHECKOUT, CLEANING, UPLOAD, WORKFLOWS, WRITER_RUN, key, parsed  # noqa: E402

linux = pytest.mark.skipif(sys.platform != "linux", reason="runs a step as bash")
NOW = datetime(2026, 12, 18, 20, 5, tzinfo=timezone.utc)
HEAD = "a" * 40


def load(name):
    return parsed(f"{name}.yml")


def job_steps(name):
    return load(name)["jobs"]["judge" if name == "bench" else "review"]["steps"]


def step_by_id(name, step_id):
    found, = [s for s in job_steps(name) if key(s) == step_id]
    return found


def places(pattern):
    """Where bench.yml has it: ".../job/step/..." without the words jobs and steps."""
    return {"/".join(part for part in path if part not in ("jobs", "steps")) for path, text in strings(load("bench")) if re.search(pattern, text)}


# ---- bench_plan.py ----

def test_bench_plan_makes_one_row_per_entry_and_judge():
    out = bench_plan.bench_plan(f"server#1@server-1-issue-5@{'a' * 12} frontend#2@frontend-2-push-{'b' * 12}@{'b' * 12}",
                                "claude-opus-5.5,gpt-6.3-astra:medium", "x", NOW)
    assert len(out["include"]) == 4 and {r["judge_effort"] for r in out["include"]} == {"", "medium"}


def test_bench_plan_rows_share_one_refresh_per_entry():
    out = bench_plan.bench_plan(f"server#1@server-1-review-7@{'a' * 12}", "claude-opus-5.5, gpt-6.3-astra:medium", "w1,w2:high", NOW)
    assert out["include"] == [
        {"repo": "server", "pr": 1, "entry": "server-1-review-7", "head12": "a" * 12, "request_id": f"server-1-refresh-{'a' * 12}-2612182005",
         "judge": "claude-opus-5.5", "judge_effort": "", "judge_index": 1},
        {"repo": "server", "pr": 1, "entry": "server-1-review-7", "head12": "a" * 12, "request_id": f"server-1-refresh-{'a' * 12}-2612182005",
         "judge": "gpt-6.3-astra", "judge_effort": "medium", "judge_index": 2}]
    assert out["writers"] == [("w1", ""), ("w2", "high")]


@pytest.mark.parametrize("bad", ["server#1", "server#1@server-1-issue-5", f"nope#1@x@{'a' * 12}", f"server#1@x;rm@{'a' * 12}", "server#1@server-1-issue-5@xyz", ""])
def test_bench_plan_refuses_bad_entries(bad):
    with pytest.raises(ValueError):
        bench_plan.bench_plan(bad, "m", "m", NOW)


@pytest.mark.parametrize("bad", [
    f"server#1@frontend-1-issue-5@{'a' * 12}",  # another repo's entry
    f"server#1@server-2-issue-5@{'a' * 12}",  # another PR's
    f"server#1@server-1-push-{'b' * 12}@{'a' * 12}",  # a push of another head
    f"server#1@server-1-refresh-{'a' * 12}-2612180000@{'a' * 12}",  # not a review
    f"server#0@server-0-issue-5@{'a' * 12}",
    f"server#1@server-1-issue-5@{'a' * 12} server#1@server-1-issue-6@{'a' * 12}",  # one PR twice: its artifacts would clash
])
def test_bench_plan_refuses_an_entry_that_isnt_a_review_of_its_pr(bad):
    with pytest.raises(ValueError):
        bench_plan.bench_plan(bad, "m", "m", NOW)


@pytest.mark.parametrize("bad", ["", "m,", "m:", "m:e:f", "m;rm", "-m", "m e"])
def test_bench_plan_refuses_bad_models(bad):
    entry = f"server#1@server-1-issue-5@{'a' * 12}"
    with pytest.raises(ValueError):
        bench_plan.bench_plan(entry, bad, "m", NOW)
    with pytest.raises(ValueError):
        bench_plan.bench_plan(entry, "m", bad, NOW)


def test_bench_plan_refuses_more_rows_than_a_matrix_holds():
    entries = " ".join(f"server#{n}@server-{n}-issue-5@{'a' * 12}" for n in range(1, 130))
    with pytest.raises(ValueError):
        bench_plan.bench_plan(entries, "m1,m2", "w", NOW)


def test_the_plan_step_writes_the_matrix_and_the_writers(tmp_path, monkeypatch):
    monkeypatch.setattr(bench_plan, "clock", lambda: NOW)
    env = {"ENTRIES": f"server#1@server-1-issue-5@{'a' * 12}", "JUDGE_MODELS": "j", "WRITER_MODELS": "w1:high,w2", "LABEL": "first-run.1",
           "GITHUB_OUTPUT": str(tmp_path / "output")}
    monkeypatch.setattr(os, "environ", env)
    assert bench_plan.main(["plan"]) == 0
    output = dict(line.split("=", 1) for line in (tmp_path / "output").read_text().splitlines())
    assert json.loads(output.pop("matrix")) == {"include": bench_plan.bench_plan(env["ENTRIES"], "j", "w", NOW)["include"]}
    assert output == {"writers": "w1:high w2:", "writer_model": "w1", "writer_effort": "high", "writer_minutes": str(2 * bench_plan.WRITER_MINUTES)}


@pytest.mark.parametrize("label", ["", "a b", "x/y", "-x", "a" * 41, "é"])
def test_the_plan_step_refuses_a_label_that_cant_name_an_artifact(tmp_path, monkeypatch, label):
    monkeypatch.setattr(os, "environ", {"ENTRIES": f"server#1@server-1-issue-5@{'a' * 12}", "JUDGE_MODELS": "j", "WRITER_MODELS": "w",
                                        "LABEL": label, "GITHUB_OUTPUT": str(tmp_path / "output")})
    assert bench_plan.main(["plan"]) == 1 and not (tmp_path / "output").exists()


def test_the_request_is_a_refresh_of_the_prs_head_that_gather_takes(tmp_path, monkeypatch):
    asked = []
    monkeypatch.setattr(rg, "api", lambda method, path, token: asked.append((method, path, token)) or {"head": {"sha": HEAD}})
    env = {"REPO": "server", "PR": "12", "HEAD12": HEAD[:12], "READ_TOKEN": "t", "GITHUB_OUTPUT": str(tmp_path / "output")}
    monkeypatch.setattr(os, "environ", env)
    assert bench_plan.main(["request"]) == 0
    assert asked == [("GET", "repos/music-assistant/server/pulls/12", "t")]
    given = (tmp_path / "output").read_text()
    assert given.startswith("request=") and given.endswith("\n") and given.count("\n") == 1
    rid = f"server-12-refresh-{HEAD[:12]}-2612182005"
    request = rg.load_request({"REQUEST": given[len("request="):].strip(), "REPO": "server", "PR": "12", "REQUEST_ID": rid, "ATTEMPT": "1"},
                              actions=("refresh",), last=False)
    assert request == {"repo": "server", "pr": 12, "action": "refresh", "head_sha": HEAD, "requested_by": "", "comments": [],
                       "request_id": rid, "attempt": 1}


@pytest.mark.parametrize("pull", [{"head": {"sha": "b" * 40}}, {"head": {"sha": "a" * 12}}, {"head": {}}, None])
def test_the_request_refuses_a_pr_whose_head_moved(tmp_path, monkeypatch, pull):
    monkeypatch.setattr(rg, "api", lambda method, path, token: pull)
    monkeypatch.setattr(os, "environ", {"REPO": "server", "PR": "12", "HEAD12": HEAD[:12], "READ_TOKEN": "t", "GITHUB_OUTPUT": str(tmp_path / "output")})
    assert bench_plan.main(["request"]) == 1 and not (tmp_path / "output").exists()


@pytest.mark.parametrize("repo, number, head12", [("nope", "12", HEAD[:12]), ("server", "1/x", HEAD[:12]), ("server", "12", "A" * 12)])
def test_the_request_reads_nothing_for_a_row_that_isnt_one(tmp_path, monkeypatch, repo, number, head12):
    monkeypatch.setattr(rg, "api", lambda *a: pytest.fail("read"))
    monkeypatch.setattr(os, "environ", {"REPO": repo, "PR": number, "HEAD12": head12, "READ_TOKEN": "t", "GITHUB_OUTPUT": str(tmp_path / "output")})
    assert bench_plan.main(["request"]) == 1


def test_the_writers_model_goes_in_the_box(tmp_path, monkeypatch):
    (tmp_path / "writer-model.txt").write_text("first")
    monkeypatch.setattr(os, "environ", {"BOT_BOX": str(tmp_path)})
    assert bench_plan.main(["writer", "gpt-6.3-astra", "medium"]) == 0
    assert (tmp_path / "writer-model.txt").read_text() == "gpt-6.3-astra" and (tmp_path / "writer-effort.txt").read_text() == "medium"
    assert bench_plan.main(["writer", "claude-opus-5.5", ""]) == 0
    assert (tmp_path / "writer-model.txt").read_text() == "claude-opus-5.5" and (tmp_path / "writer-effort.txt").read_text() == ""


@linux
def test_the_writers_model_isnt_written_through_a_link_a_writer_left(tmp_path, monkeypatch):
    (tmp_path / "box").mkdir()
    (tmp_path / "outside").write_text("mine")
    (tmp_path / "box" / "writer-model.txt").symlink_to(tmp_path / "outside")
    monkeypatch.setattr(os, "environ", {"BOT_BOX": str(tmp_path / "box")})
    assert bench_plan.main(["writer", "m", ""]) == 1 and (tmp_path / "outside").read_text() == "mine"


@pytest.mark.parametrize("model, effort", [("", ""), ("m;x", ""), ("m", "e f"), ("../m", "")])
def test_the_writers_model_must_be_a_name(tmp_path, monkeypatch, model, effort):
    monkeypatch.setattr(os, "environ", {"BOT_BOX": str(tmp_path)})
    assert bench_plan.main(["writer", model, effort]) == 1 and not list(tmp_path.iterdir())


def test_models_json_names_the_judge_and_the_writers(monkeypatch, capsys):
    monkeypatch.setattr(os, "environ", {"JUDGE": "gpt-6.3-astra", "JUDGE_EFFORT": "medium", "WRITERS": "claude-opus-5.5: gpt-6.3-astra:high"})
    assert bench_plan.main(["models"]) == 0
    assert json.loads(capsys.readouterr().out) == {
        "judge": {"model": "gpt-6.3-astra", "effort": "medium"},
        "writers": [{"n": 1, "model": "claude-opus-5.5", "effort": ""}, {"n": 2, "model": "gpt-6.3-astra", "effort": "high"}]}


@pytest.mark.parametrize("args", [[], ["nope"], ["writer", "m"], ["plan", "x"]])
def test_the_usage(args):
    assert bench_plan.main(args) == 2


# ---- bench.yml ----

def test_the_bench_never_gets_a_writing_token_and_never_acts():
    text = (WORKFLOWS / "bench.yml").read_text()
    assert "BOT_GITHUB_TOKEN" not in text and "STATE_TOKEN" not in text and "review_act.py" not in text and "review_save.py" not in text
    assert set(load("bench")["jobs"]) == {"plan", "judge"}
    assert load("bench")["jobs"]["judge"]["permissions"] == {"contents": "read", "actions": "read"}


def test_the_bench_is_dispatched_by_hand_and_holds_no_token_of_its_own():
    flow = load("bench")
    assert set(flow[True]) == {"workflow_dispatch"} and flow["permissions"] == {}
    given = flow[True]["workflow_dispatch"]["inputs"]
    assert {name: value["type"] for name, value in given.items()} == dict.fromkeys(("entries", "judge_models", "writer_models", "label"), "string")
    assert all(value["required"] is True for value in given.values())
    assert flow["jobs"]["plan"]["permissions"] == {"contents": "read"}
    assert "--max-ai-credits" not in str(flow["jobs"]["plan"]) and "secrets" not in str(flow["jobs"]["plan"])


def test_the_bench_runs_the_same_safety_steps_as_review():
    for step in ("remove", "wipe", "deep", "answer"):
        assert step_by_id("bench", step)["run"] == step_by_id("review", step)["run"]


@pytest.mark.parametrize("step", ["judge-input", "judge", "after-judge", "writer-input", "wipe", "deep"])
def test_the_judges_steps_are_reviews(step):
    bench, review = step_by_id("bench", step), step_by_id("review", step)
    assert bench["run"] == review["run"] and bench.get("continue-on-error") == review.get("continue-on-error")
    assert bench["timeout-minutes"] == review["timeout-minutes"]
    if step in ("judge", "after-judge", "wipe", "deep"):
        assert bench.get("if") == review.get("if") and bench.get("env") == review.get("env")


def test_the_bench_gathers_a_replay_with_the_writer_on():
    env = step_by_id("bench", "gather")["env"]
    assert env["REVIEW_WRITER"] == "on" and "BENCH_ENTRY" in env and "BOT_TOKEN" not in env


def test_the_gather_is_a_refresh_of_the_row_with_its_judge_and_the_first_writer():
    s = step_by_id("bench", "gather")
    assert s["run"].strip() == step_by_id("review", "gather")["run"].strip() and s["timeout-minutes"] == 8
    review = step_by_id("review", "gather")["env"]
    assert s["env"] == {
        "REPO": "${{ matrix.repo }}", "PR": "${{ matrix.pr }}", "REQUEST_ID": "${{ matrix.request_id }}", "ATTEMPT": "1",
        "REQUEST": "${{ steps.request.outputs.request }}", "READ_TOKEN": "${{ github.token }}",
        **{name: review[name] for name in ("GPT_MODEL", "GPT_EFFORT", "SAGE_MODEL", "SAGE_EFFORT", "REVIEW_MODEL", "LEG_FORCE_OUT")},
        "WRITER_MODEL": "${{ needs.plan.outputs.writer_model }}", "WRITER_EFFORT": "${{ needs.plan.outputs.writer_effort }}",
        "JUDGE_MODEL": "${{ matrix.judge }}", "JUDGE_EFFORT": "${{ matrix.judge_effort }}", "REVIEW_WRITER": "on",
        "BENCH_ENTRY": "${{ matrix.entry }}"}


ORDER = [("check", None), ("checkout", CHECKOUT), ("request", None), ("sandbox", "./.github/actions/sandbox"), ("folders", None), ("gather", None),
         ("remove", None), ("judge-input", None), ("judge", None), ("after-judge", None), ("writer-input", None), ("writers", None), ("wipe", None),
         ("deep", None), ("search", None), ("copy", None), ("answer", None), ("upload", UPLOAD), ("Remove what the sandbox wrote", None)]


def test_the_steps_and_their_order():
    """No legs and nothing that posts or saves: a refresh judges the saved legs again."""
    assert [(key(s), s.get("uses")) for s in job_steps("bench")] == ORDER
    for s in job_steps("bench"):
        assert set(s) <= {"name", "id", "if", "uses", "with", "env", "run", "timeout-minutes", "continue-on-error"} and ("run" in s) != ("uses" in s)


def test_the_judge_job_runs_the_matrix_the_plan_made():
    job = load("bench")["jobs"]["judge"]
    assert job["needs"] == "plan" and job["timeout-minutes"] == 45 and job["runs-on"] == "ubuntu-latest"
    assert job["strategy"] == {"fail-fast": False, "max-parallel": 6, "matrix": "${{ fromJSON(needs.plan.outputs.matrix) }}"}
    assert load("bench")["jobs"]["plan"]["outputs"] == {name: f"${{{{ steps.plan.outputs.{name} }}}}"
                                                       for name in ("matrix", "writers", "writer_model", "writer_effort", "writer_minutes")}
    assert step_by_id("bench", "writers")["timeout-minutes"] == "${{ fromJSON(needs.plan.outputs.writer_minutes) }}"


def test_the_plan_checks_the_inputs_with_the_script():
    plan, = [s for s in load("bench")["jobs"]["plan"]["steps"] if key(s) == "plan"]
    assert plan["run"].strip() == "python3 -I scripts/bench_plan.py plan"
    assert plan["env"] == {"ENTRIES": "${{ inputs.entries }}", "JUDGE_MODELS": "${{ inputs.judge_models }}",
                           "WRITER_MODELS": "${{ inputs.writer_models }}", "LABEL": "${{ inputs.label }}"}


def test_inputs_reach_only_the_plan_and_the_names():
    found = {("/".join(part for part in path if part not in ("jobs", "steps")), name)
             for path, text in strings(load("bench")) for name in re.findall(r"inputs\s*\.\s*(\w+)", text) if path[:1] != ("True",)}
    assert found == {("run-name", "label"), ("judge/Hand over the results/with/name", "label"), ("judge/Check the row/env/LABEL", "label"),
                     *{("plan/Check the inputs/env/" + name, value) for name, value in
                       (("ENTRIES", "entries"), ("JUDGE_MODELS", "judge_models"), ("WRITER_MODELS", "writer_models"), ("LABEL", "label"))}}


def test_the_secrets_are_where_they_belong_and_nowhere_else():
    assert places(r"(?i)secrets") == {"judge/Run the judge/env/COPILOT_GITHUB_TOKEN", "judge/Run the writers/env/COPILOT_GITHUB_TOKEN"}
    assert places(r"(?i)github\s*\.\s*token|github\s*\[|toJSON") == {"judge/Read the entry's head/env/READ_TOKEN",
                                                                         "judge/Gather what the reviewers read/env/READ_TOKEN"}


def test_no_run_has_an_expression():
    assert not [path for path, text in strings(load("bench")) if path and path[-1] == "run" and "${{" in text]


def test_the_last_search_covers_every_folder_a_sandbox_or_a_script_had():
    env = load("bench")["jobs"]["judge"]["env"]
    folders = [name for name in env if name.startswith(("BOT_", "BENCH_")) and name != "BOT_ANSWER"]
    assert set(folders) == {"BOT_BOX", "BOT_OUT", "BOT_LOGS", "BOT_JUDGE_HOME", "BOT_JUDGE_OUT", "BOT_WRITERS", "BENCH_OUT"}
    assert step_by_id("bench", "search")["run"].strip() == (
        "sudo python3 -I /opt/bot/sandbox_check.py search /tmp /var/lib/docker/containers " + " ".join(f'"${name}"' for name in folders))
    assert step_by_id("bench", "search")["if"] == CLEANING
    assert step_by_id("bench", "folders")["run"].split("\n")[0] == "mkdir -m 700 " + " ".join(f'"${name}"' for name in folders)


def test_the_writers_run_with_the_reviewed_writers_awf_line():
    run = step_by_id("bench", "writers")["run"]
    awf = re.search(r"^ *COPILOT_GITHUB_TOKEN=\$token (awf .*?) \|\| true$", run, re.M | re.S)[1]
    review = re.search(r"^exec (awf .*)$", WRITER_RUN, re.M | re.S)[1].strip()
    assert re.sub(r'"\$BOT_LOGS/writer-\$n-', '"$BOT_LOGS/writer-', re.sub(r"\n +", "\n  ", awf)) == review
    assert step_by_id("bench", "writers")["if"] == "steps.writer-input.outputs.write == 'true'" and "continue-on-error" not in step_by_id("bench", "writers")


def test_the_copy_waits_for_every_check():
    condition = step_by_id("bench", "copy")["if"]
    for name in ("gather", "remove", "judge-input", "after-judge", "writer-input", "wipe", "deep", "search"):
        assert f"steps.{name}.outcome == 'success'" in condition
    assert "(steps.writer-input.outputs.write == 'false' || steps.writers.outcome == 'success')" in condition
    assert "always()" not in condition


def test_the_artifact_is_named_per_pr_and_judge_and_kept_two_weeks():
    assert step_by_id("bench", "upload")["with"] == {
        "name": "bench-${{ inputs.label }}-${{ matrix.repo }}-${{ matrix.pr }}-${{ matrix.judge_index }}", "path": "/home/runner/bot-answer",
        "retention-days": 14, "if-no-files-found": "error"}


@linux
@pytest.mark.parametrize("name", ["check", "request", "folders", "writers", "copy", "Remove what the sandbox wrote"])
def test_every_script_is_valid_bash(tmp_path, name):
    (tmp_path / "step.sh").write_text(step_by_id("bench", name)["run"])
    subprocess.run(["bash", "-n", tmp_path / "step.sh"], check=True, timeout=30)


ROW = {"REPO": "server", "PR": "12", "HEAD12": HEAD[:12], "REQUEST_ID": f"server-12-refresh-{HEAD[:12]}-2612182005", "ENTRY": "server-12-issue-5",
       "JUDGE": "gpt-6.3-astra", "JUDGE_EFFORT": "", "LABEL": "first"}


@linux
@pytest.mark.parametrize("change, refusal", [
    ({}, None), ({"JUDGE_EFFORT": "medium"}, None), ({"ENTRY": f"server-12-push-{HEAD[:12]}"}, None),
    ({"REPO": "nope"}, "unknown repo"), ({"PR": "0"}, "pr must be a number"), ({"HEAD12": "A" * 12}, "head12 must be 12 hex digits"),
    ({"REQUEST_ID": f"server-12-refresh-{'b' * 12}-2612182005"}, "request_id must be a refresh of the entry's head"),
    ({"ENTRY": "server-13-issue-5"}, "the entry must be a review of this PR"), ({"ENTRY": f"server-12-refresh-{HEAD[:12]}-2612182005"}, "the entry must be a review of this PR"),
    ({"JUDGE": "a;b"}, "the judge must be a name"), ({"JUDGE_EFFORT": "-x"}, "the judge's effort must be a name"),
    ({"LABEL": "a b"}, "the label must be a name")])
def test_the_check_refuses_a_row_the_plan_wouldnt_make(tmp_path, change, refusal):
    done = bash(step_by_id("bench", "check")["run"], tmp_path, **{**ROW, **change})
    assert (done.returncode, done.stdout.strip()) == ((0, "") if refusal is None else (1, f"::error::{refusal}"))


def test_the_check_gets_the_row():
    assert step_by_id("bench", "check")["env"] == {
        **{name: f"${{{{ matrix.{name.lower()} }}}}" for name in ROW if name not in ("REQUEST_ID", "LABEL")},
        "REQUEST_ID": "${{ matrix.request_id }}", "LABEL": "${{ inputs.label }}"}


@linux
def test_the_writers_loop_gives_the_token_to_awf_alone(tmp_path):
    """Each writer gets its model, fresh folders, the sandbox's search and a merge; only awf ever sees the token."""
    opt, scripts, bin_ = tmp_path / "opt", tmp_path / "scripts", tmp_path / "bin"
    for folder in (opt, scripts, bin_, tmp_path / "logs", tmp_path / "writers", tmp_path / "bench"):
        folder.mkdir()
    log = tmp_path / "log.jsonl"
    stub = ("import json, os, sys\nwith open(os.environ['STUB_LOG'], 'a') as f:\n"
            "    f.write(json.dumps({'argv': sys.argv, 'token': 'COPILOT_GITHUB_TOKEN' in os.environ,"
            " 'env': {k: os.environ.get(k) for k in ('BOT_WRITER_OUT', 'MERGED')}}) + '\\n')\n")
    for name in ("bench_plan.py", "review_write.py"):
        (scripts / name).write_text(stub)
    (opt / "sandbox_check.py").write_text(stub)
    (opt / "sandbox_after.sh").write_text('held=false; [ -z "${COPILOT_GITHUB_TOKEN:-}" ] || held=true\n'
                                          'printf \'{"argv": ["after", "%s", "%s"], "token": %s, "env": {}}\\n\' "$BOT_OUT" "$BOT_HOME" "$held" >> "$STUB_LOG"\n')
    (bin_ / "awf").write_text('#!/bin/bash\nenv\necho "ARGS=$*"\nexit 1\n')
    (bin_ / "awf").chmod(0o755)
    run = step_by_id("bench", "writers")["run"].replace("/opt/bot/", f"{opt}/")
    token = "github_pat_" + "a" * 40
    done = bash(run, tmp_path, PATH=f"{bin_}:{os.environ['PATH']}", COPILOT_GITHUB_TOKEN=token, STUB_LOG=str(log), WRITERS="w1: w2:high",
                BOT_BOX=str(tmp_path), BOT_LOGS=str(tmp_path / "logs"), BOT_WRITERS=str(tmp_path / "writers"), BENCH_OUT=str(tmp_path / "bench"), IMAGE_TAG="t")
    assert done.returncode == 0, done.stdout + done.stderr
    calls = [json.loads(line) for line in log.read_text().splitlines()]
    assert not [c for c in calls if c["token"]]
    writers, outs = tmp_path / "writers", [str(tmp_path / "writers" / n / "out") for n in "12"]
    assert [c["argv"][1:] for c in calls] == [
        ["writer", "w1", ""], [outs[0], str(writers / "1" / "home")], ["search", outs[0]], ["merge"],
        ["writer", "w2", "high"], [outs[1], str(writers / "2" / "home")], ["search", outs[1]], ["merge"]]
    merges = [c["env"] for c in calls if c["argv"][1:] == ["merge"]]
    assert merges == [{"BOT_WRITER_OUT": out, "MERGED": str(tmp_path / "bench" / f"merged-{n}.json")} for n, out in zip("12", outs)]
    for n in "12":
        assert oct((writers / n / "out").stat().st_mode & 0o777) == "0o700" and (writers / n / "home").is_dir()
        seen = dict(line.split("=", 1) for line in (tmp_path / "logs" / f"writer-{n}-stdout").read_text().splitlines() if "=" in line)
        assert seen["COPILOT_GITHUB_TOKEN"] == token and {c: seen[c] for c in CHANNELS} == dict.fromkeys(CHANNELS, "/dev/null")
        assert f"--home {writers / n / 'home'} " in seen["ARGS"] and f"--mount {outs[int(n) - 1]}:{outs[int(n) - 1]}:rw " in seen["ARGS"]


@linux
def test_the_writers_loop_stops_when_a_search_fails(tmp_path):
    opt, scripts = tmp_path / "opt", tmp_path / "scripts"
    for folder in (opt, scripts, tmp_path / "bin", tmp_path / "logs", tmp_path / "writers", tmp_path / "bench"):
        folder.mkdir()
    for name in ("bench_plan.py", "review_write.py"):
        (scripts / name).write_text("")
    (opt / "sandbox_check.py").write_text("")
    (opt / "sandbox_after.sh").write_text('echo after >> "$STUB_LOG"; exit 1\n')
    (tmp_path / "bin" / "awf").write_text("#!/bin/bash\n")
    (tmp_path / "bin" / "awf").chmod(0o755)
    done = bash(step_by_id("bench", "writers")["run"].replace("/opt/bot/", f"{opt}/"), tmp_path, PATH=f"{tmp_path / 'bin'}:{os.environ['PATH']}",
                COPILOT_GITHUB_TOKEN="github_pat_" + "a" * 40, STUB_LOG=str(tmp_path / "log"), WRITERS="w1: w2:", BOT_BOX=str(tmp_path),
                BOT_LOGS=str(tmp_path / "logs"), BOT_WRITERS=str(tmp_path / "writers"), BENCH_OUT=str(tmp_path / "bench"), IMAGE_TAG="t")
    assert done.returncode == 1 and (tmp_path / "log").read_text() == "after\n" and not (tmp_path / "writers" / "2").exists()


@linux
def test_the_writers_loop_refuses_a_token_that_isnt_one(tmp_path):
    done = bash(step_by_id("bench", "writers")["run"], tmp_path, COPILOT_GITHUB_TOKEN="ghp_x", WRITERS="w:")
    assert done.returncode == 1 and done.stdout.strip() == "::error::the token is missing or not a fine-grained one"


@linux
def test_the_copy_hands_over_each_writers_answers_and_the_models(tmp_path):
    (tmp_path / "scripts").symlink_to(HERE)
    writers, bench, judge = tmp_path / "writers", tmp_path / "bench", tmp_path / "judge-out" / "judge"
    for folder in (writers / "1" / "out" / "writer", writers / "2" / "out", bench, judge):
        folder.mkdir(parents=True)
    (tmp_path / "gathered.json").write_text("{}")
    (tmp_path / "letters.json").write_text('{"A": "grok"}')
    (judge / "result.json").write_text('{"status": "ok"}')
    (writers / "1" / "out" / "writer" / "result.json").write_text('{"status": "ok"}')
    (bench / "merged-1.json").write_text('{"status": "ok", "answer": {}}')
    (bench / "merged-2.json").write_text('{"status": "crash"}')
    answer = tmp_path / "answer"
    done = bash(step_by_id("bench", "copy")["run"], tmp_path, GATHERED=str(tmp_path / "gathered.json"), LETTERS=str(tmp_path / "letters.json"),
                BOT_JUDGE_OUT=str(tmp_path / "judge-out"), BOT_WRITERS=str(writers), BENCH_OUT=str(bench), BOT_ANSWER=str(answer),
                WRITERS="claude-opus-5.5: gpt-6.3-astra:high", JUDGE="gpt-6.3-astra", JUDGE_EFFORT="")
    assert done.returncode == 0, done.stdout + done.stderr
    assert sorted(p.name for p in answer.iterdir()) == ["gathered.json", "judge.json", "letters.json", "merged-1.json", "merged-2.json", "models.json", "writer-1.json"]
    assert json.loads((answer / "models.json").read_text())["writers"][1] == {"n": 2, "model": "gpt-6.3-astra", "effort": "high"}


@linux
def test_the_copy_refuses_a_link_a_writer_left(tmp_path):
    (tmp_path / "scripts").symlink_to(HERE)
    (tmp_path / "writers" / "1" / "out" / "writer").mkdir(parents=True)
    (tmp_path / "bench").mkdir()
    (tmp_path / "gathered.json").write_text("{}")
    (tmp_path / "writers" / "1" / "out" / "writer" / "result.json").symlink_to(tmp_path / "gathered.json")
    done = bash(step_by_id("bench", "copy")["run"], tmp_path, GATHERED=str(tmp_path / "gathered.json"), LETTERS=str(tmp_path / "none"),
                BOT_JUDGE_OUT=str(tmp_path / "none"), BOT_WRITERS=str(tmp_path / "writers"), BENCH_OUT=str(tmp_path / "bench"),
                BOT_ANSWER=str(tmp_path / "answer"), WRITERS="w:", JUDGE="j", JUDGE_EFFORT="")
    assert done.returncode == 1 and done.stdout.strip() == "::error::not a plain file under 1 MB: writer-1.json"


def test_the_request_is_read_with_the_jobs_own_token_before_the_sandbox():
    s = step_by_id("bench", "request")
    assert s["run"].strip() == "python3 -I scripts/bench_plan.py request" and "if" not in s
    assert s["env"] == {"REPO": "${{ matrix.repo }}", "PR": "${{ matrix.pr }}", "HEAD12": "${{ matrix.head12 }}", "READ_TOKEN": "${{ github.token }}"}


def test_the_checkout_is_reviews():
    assert step_by_id("bench", "checkout")["with"] == step_by_id("review", "checkout")["with"]
    plan_checkout, = [s for s in load("bench")["jobs"]["plan"]["steps"] if s.get("uses") == CHECKOUT]
    assert plan_checkout["with"]["persist-credentials"] is False


def test_the_plans_writer_minutes_cover_the_writers_awf_limit():
    assert bench_plan.WRITER_MINUTES > 5 and "--agent-timeout 5 " in step_by_id("bench", "writers")["run"]

