"""Tests for gpt-review.yml: the review gets no shell, and the PR's code holds only plain files and folders.
What only Linux can do is skipped elsewhere. Run: python -m pytest scripts/test_gpt_review_workflow.py"""

import os
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import sandbox_run  # noqa: E402
from test_respond_workflow import parsed  # noqa: E402

linux = pytest.mark.skipif(sys.platform != "linux", reason="runs a step as bash")
SHA = "0123456789abcdef0123456789abcdef01234567"


def steps():
    return parsed("gpt-review.yml")["jobs"]["review"]["steps"]


def step(name):
    (found,) = [s for s in steps() if s.get("name") == name]
    return found


def test_the_review_has_only_the_read_only_tools():
    run = step("Review via Copilot CLI")["run"]
    assert "shell(" not in run
    assert "--allow-tool" not in run
    assert "--allow-all" not in (HERE.parent / ".github/workflows/gpt-review.yml").read_text(encoding="utf-8")
    assert f"tools=({sandbox_run.READ_ONLY} {sandbox_run.DENY} --disallow-temp-dir)\n" in run
    assert '"${tools[@]}" --no-ask-user' in run
    assert "grep -rn" not in run


def test_the_cli_is_the_sandbox_version():
    assert step("Install Copilot CLI")["run"] == "npm install -g @github/copilot@1.0.116"
    action = (HERE.parent / ".github/actions/sandbox/action.yml").read_text(encoding="utf-8")
    assert "copilot-linux-x64-1.0.116.tgz" in action


def test_links_are_removed_before_the_review():
    names = [s.get("name") for s in steps()]
    assert names.index("Fetch the PR's code") < names.index("Review via Copilot CLI")
    run = step("Fetch the PR's code")["run"]
    assert "find repo ! -type f ! -type d -delete" in run
    assert run.index("rm -rf repo/.git") < run.index("-delete")


FAKE_GIT = """#!/bin/bash
case "$*" in
  "init -q repo") mkdir -p repo/.git ;;
  *" fetch "*) ;;
  *" rev-parse FETCH_HEAD") echo "$HEAD_SHA" ;;
  *" checkout -q FETCH_HEAD") cp -a "$TREE/." repo/ ;;
  *) exit 2 ;;
esac
"""


@linux
def test_the_fetch_keeps_only_plain_files_and_folders(tmp_path):
    tree, away, review, bin_dir = (tmp_path / n for n in ("tree", "away", "review", "bin"))
    for folder in (tree / "pkg", away, review, bin_dir):
        folder.mkdir(parents=True)
    (away / "secret").write_text("x")
    (tree / "pkg/a.py").write_text("print(1)\n")
    (tree / "pkg/secret-link").symlink_to(away / "secret")
    (tree / "outside").symlink_to(away)
    (tree / "dangling").symlink_to(tmp_path / "nowhere")
    os.mkfifo(tree / "pkg/fifo")
    (bin_dir / "git").write_text(FAKE_GIT)
    (bin_dir / "git").chmod(0o755)
    done = subprocess.run(["bash", "--noprofile", "--norc", "-e", "-c", step("Fetch the PR's code")["run"]], capture_output=True, text=True, timeout=30,
                          stdin=subprocess.DEVNULL, cwd=review,
                          env={"PATH": f"{bin_dir}:{os.environ['PATH']}", "REPO": "server", "PR": "1", "HEAD_SHA": SHA, "TREE": str(tree)})
    assert done.returncode == 0, done.stderr
    left = sorted(str(p.relative_to(review / "repo")) for p in (review / "repo").rglob("*"))
    assert left == ["pkg", "pkg/a.py"]
    assert "Removed 4 entries" in done.stdout
    for name in ("secret", "outside", "dangling", "fifo"):
        assert name not in done.stdout + done.stderr
    assert (away / "secret").read_text() == "x"
