"""Run the prequeued sleep recipe on a clean server checkout. Only Docker runs server code."""
import difflib
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from support_answer import SLEEP_PLAN  # noqa: E402

SOURCE = SLEEP_PLAN["paths"][0]
SUITE = "tests/controllers/player_queues/test_sleep_timer.py"
TEST = "test_prequeued_sleep.py"
EXISTING = ("test_paused_queue_has_no_sleep_timer_estimate",
            "test_dropping_the_sleep_timer_target_lets_the_queue_advance_again",
            "test_queue_stops_once_it_reaches_the_sleep_timer_position")
REGRESSION = '''"""A player already holds the next item when the end-of-item timer is armed."""
import time
from unittest.mock import Mock

from music_assistant_models.enums import SleepTimerMode
from tests.controllers.player_queues.test_sleep_timer import _controller


class MissingStop(AssertionError):
    """The queue left the player free to advance before the next position report."""


def test_prequeued_sleep(monkeypatch):
    monkeypatch.setattr(time, "time", lambda: 1000.0)
    ctrl, queue, mass = _controller()
    ctrl.get_playback_protocol = Mock(return_value=None)
    ctrl._queue_data["q1"].next_item_id_enqueued = "item_2"
    ctrl._stop_for_sleep_timer = Mock()
    expires = ctrl.set_sleep_timer_target("q1", SleepTimerMode.END_OF_ITEM)
    assert expires == 1560.0
    if not mass.call_later.called:
        raise MissingStop("no stop before item_2")
    delay, callback, *args = mass.call_later.call_args.args
    assert 558 <= delay < 560
    monkeypatch.setattr(time, "time", lambda: 1000.0 + delay)
    callback(*args)
    ctrl._stop_for_sleep_timer.assert_called_once_with(queue.queue_id)
'''

# A collection error, skip, teardown error or different assertion must never authorize a patch.
DRIVER = '''
import sys
import pytest

sys.path.insert(0, "/src")
calls = []
errors = []

class Results:
    def pytest_runtest_logreport(self, report):
        if report.skipped or (report.when != "call" and report.failed):
            errors.append(report.when)

    def pytest_runtest_makereport(self, item, call):
        if call.when == "call":
            error = call.excinfo
            symptom = (error is not None and item.name == "test_prequeued_sleep"
                       and error.type is item.module.MissingStop
                       and error.value.args == ("no stop before item_2",))
            calls.append("red" if symptom else "error" if error else "pass")

targets = sys.argv[1:]
code = pytest.main(["-c", "/dev/null", "--noconftest", "-p", "no:cacheprovider", *targets], plugins=[Results()])
if errors:
    sys.exit(1)
if code == 1 and calls == ["red"]:
    sys.exit(42)
if code == 1 and len(calls) == len(targets) and "error" in calls:
    sys.exit(43)
sys.exit(41 if code == 0 and calls == ["pass"] * len(targets) else 1)
'''


def candidate(source):
    anchor = "        self.mass.players.update_sleep_timer(queue.queue_id, mode, expires_at)\n"
    if source.count(anchor) != 1:
        return None
    return source.replace(anchor, anchor + '''        data = self._queue_data[queue.queue_id]
        timer = f"sleep_before_advance_{queue.queue_id}"
        self.mass.cancel_timer(timer)
        if (
            expires_at is not None
            and mode == SleepTimerMode.END_OF_ITEM
            and data.next_item_id_enqueued not in (None, target.queue_item_id)
            and self._hands_over_next_item(queue)
        ):
            def stop_if_current() -> None:
                if (
                    self._queue_data.get(queue.queue_id) is data
                    and data.sleep_timer_target is target
                    and data.announcement_position is None
                    and self._sleep_timer_expires_at(queue) is not None
                ):
                    self._stop_for_sleep_timer(queue.queue_id)

            delay = max(0.0, expires_at - time.time() - 0.5)
            self.mass.call_later(delay, stop_if_current, task_id=timer)
''')


def diff_of(source, changed):
    """The unified diff of the candidate, as the evidence holds it."""
    return "".join(difflib.unified_diff(source.splitlines(True), changed.splitlines(True), "a/" + SOURCE, "b/" + SOURCE)).encode()


def isolated(server, test, targets, patch=None):
    mounts = [(server / name, name) for name in ("music_assistant", "tests")] + [(test, TEST)]
    if patch:
        mounts.append((patch, SOURCE))
    args = ["docker", "run", "--rm", "--pull=never", "--network=none", "--read-only", "--user=65534:65534",
            "--cap-drop=ALL", "--security-opt=no-new-privileges", "--memory=1g", "--cpus=2", "--pids-limit=96",
            "--tmpfs=/tmp:rw,noexec,nosuid,nodev,size=64m", "--log-driver=none", "--workdir=/src",
            "--env=PYTEST_DISABLE_PLUGIN_AUTOLOAD=1"]
    for path, name in mounts:
        args.extend(["--mount", f"type=bind,source={path.resolve(strict=True)},target=/src/{name},readonly"])
    args.extend(["support-replay", "timeout", "-k", "2", "60", "python", "-IB", "-c", DRIVER, *targets])
    code = subprocess.run(args, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=75).returncode
    return {41: "passed", 42: "missing-stop", 43: "test-failed"}.get(code, "failed")


def replay(server, out, issue, run, request_id=None):
    out.mkdir()
    report = {"issue": issue, "run": run, "request_id": request_id, "recipe": "prequeued-sleep", "state": "failed", "stage": "checkout"}
    try:
        def git(*args):
            return subprocess.check_output(["git", "-C", server, *args], stderr=subprocess.DEVNULL, timeout=20).strip()

        report["revision"] = git("rev-parse", "HEAD").decode("ascii")
        if (git("status", "--porcelain", "--ignored", "--", "music_assistant", "tests")
                or any((server / name).resolve() != server.resolve() / name for name in (SOURCE, SUITE))):
            return report
        test = out / TEST
        test.write_bytes(REGRESSION.encode())
        report.update(stage="baseline", test_sha256=hashlib.sha256(test.read_bytes()).hexdigest())
        result = isolated(server, test, [TEST])
        report["baseline"] = result
        if result == "passed":
            report["state"] = "skipped"
        if result != "missing-stop":
            return report
        report.update(state="reproduced", stage="candidate")
        source = (server / SOURCE).read_text(encoding="utf-8")
        changed = candidate(source)
        if not changed:
            return report
        (out / "candidate.diff").write_bytes(diff_of(source, changed))
        with tempfile.TemporaryDirectory() as folder:
            patch = Path(folder) / "sleep_timer.py"
            patch.write_bytes(changed.encode())
            report["regression"] = isolated(server, test, [TEST], patch)
            report["existing"] = isolated(server, test, [f"{SUITE}::{name}" for name in EXISTING], patch)
            if "failed" in (report["regression"], report["existing"]):
                report["state"] = "failed"
            elif report["regression"] == report["existing"] == "passed":
                report["state"] = "candidate-passed"
        return report
    except (OSError, subprocess.SubprocessError, UnicodeError):
        report["state"] = "failed"
        return report
    finally:
        (out / "result.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    issue, run, rid = os.environ["ISSUE"], os.environ["GITHUB_RUN_ID"], os.environ["REQUEST_ID"]
    if not (all(re.fullmatch("[1-9][0-9]*", value) for value in (issue, run))
            and re.fullmatch(rf"support-{issue}-(new|edited|reply|team)-[0-9a-f]{{1,20}}", rid)):
        sys.exit(1)
    result = replay(Path("server"), Path("evidence"), int(issue), int(run), rid)
    print(result["state"])
    with open(os.environ["GITHUB_OUTPUT"], "a") as output:
        print(f"state={result['state']}", file=output)
    sys.exit(int(result["state"] == "failed"))
