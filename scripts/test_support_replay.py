"""Offline replay checks. Set REPLAY_SERVER to a clean pre-fix checkout for the Docker test."""
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import support_replay as replay  # noqa: E402


@pytest.fixture
def server(tmp_path, monkeypatch):
    root = tmp_path / "server"
    (root / "tests").mkdir(parents=True)
    source = root / replay.SOURCE
    source.parent.mkdir(parents=True)
    source.write_text("        self.mass.players.update_sleep_timer(queue.queue_id, mode, expires_at)\n")
    monkeypatch.setattr(subprocess, "check_output", lambda args, **kw: b"a" * 40 if "HEAD" in args else b"")
    return root


@pytest.mark.parametrize("code,state", [(41, "skipped"), (43, "failed"), (0, "failed"), (125, "failed"), (None, "failed")])
def test_only_the_symptom_allows_a_candidate(server, tmp_path, monkeypatch, code, state):
    def run(args, **kwargs):
        assert args[:3] == ["docker", "run", "--rm"]
        assert {"--network=none", "--read-only", "--cap-drop=ALL", "--user=65534:65534", "--security-opt=no-new-privileges"} <= set(args)
        assert all(args[i + 1].endswith(",readonly") for i, arg in enumerate(args) if arg == "--mount")
        if code is None:
            raise FileNotFoundError("no docker")
        return subprocess.CompletedProcess(args, code)

    monkeypatch.setattr(subprocess, "run", run)
    monkeypatch.setattr(replay, "candidate", lambda source: pytest.fail("no symptom"))
    out = tmp_path / "out"
    assert replay.replay(server, out, 7, 12)["state"] == state
    assert not (out / "candidate.diff").exists()


def test_a_broken_existing_test_blocks_green(server, tmp_path, monkeypatch):
    outcomes = iter(["missing-stop", "passed", "test-failed"])
    monkeypatch.setattr(replay, "isolated", lambda *args: next(outcomes))
    report = replay.replay(server, tmp_path / "out", 7, 12)
    assert report["state"] == "reproduced" and report["existing"] == "test-failed"


@pytest.mark.skipif(not os.environ.get("REPLAY_SERVER"), reason="needs pre-fix server and local support-replay image")
def test_real_prequeued_sleep(tmp_path):
    server = Path(os.environ["REPLAY_SERVER"])
    out = tmp_path / "out"
    result = replay.replay(server, out, 7451, 1)
    assert result == json.loads((out / "result.json").read_text())
    assert result["revision"] == "fe3dab3abf2da09c43159f35c101ddeadc156868"
    assert result["baseline"] == "missing-stop" and result["state"] == "candidate-passed"
    assert result["regression"] == result["existing"] == "passed"
    assert (out / replay.TEST).read_bytes() == replay.REGRESSION.encode()
    subprocess.run(["git", "-C", server, "apply", "--check", out / "candidate.diff"], check=True)


def test_the_request_is_in_the_result_and_the_state_is_the_jobs_output(server, tmp_path, monkeypatch):
    monkeypatch.setattr(replay, "isolated", lambda *args: "passed")
    report = replay.replay(server, tmp_path / "out", 7, 12, "support-7-reply-501")
    assert report["request_id"] == "support-7-reply-501" and report["state"] == "skipped"
    assert json.loads((tmp_path / "out" / "result.json").read_text())["request_id"] == "support-7-reply-501"


def test_the_diff_is_what_publish_rebuilds(server, tmp_path, monkeypatch):
    outcomes = iter(["missing-stop", "passed", "passed"])
    monkeypatch.setattr(replay, "isolated", lambda *args: next(outcomes))
    assert replay.replay(server, tmp_path / "out", 7, 12, "support-7-reply-501")["state"] == "candidate-passed"
    source = (server / replay.SOURCE).read_text()
    assert (tmp_path / "out" / "candidate.diff").read_bytes() == replay.diff_of(source, replay.candidate(source))

