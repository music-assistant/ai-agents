"""Tests for todo.yml: its triggers, permissions, switch and what the build is told. Run: python -m pytest scripts/test_todo_workflow.py"""

import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_respond_workflow import CHECKOUT, Loader  # noqa: E402

WORKFLOWS = Path(__file__).resolve().parent.parent / ".github/workflows"


def test_the_workflow():
    flow = yaml.load((WORKFLOWS / "todo.yml").read_text(encoding="utf-8"), Loader)
    after = ["Triage gate", "Reply poller", "Dashboard"]
    assert flow[True] == {"workflow_run": {"workflows": after, "branches": ["main"], "types": ["completed"]}, "workflow_dispatch": None}
    assert set(after) <= {yaml.load(path.read_text(encoding="utf-8"), Loader)["name"] for path in WORKFLOWS.glob("*.yml")}
    assert flow["permissions"] == {} and flow["concurrency"] == {"group": "todo", "cancel-in-progress": False}
    (job,) = flow["jobs"].values()
    assert job["permissions"] == {"contents": "write"} and job["timeout-minutes"] == 10
    assert " ".join(job["if"].split()) == ("github.repository == 'music-assistant/ai-agents' && github.ref == 'refs/heads/main' "
                                           "&& vars.TODO_FILE == 'on' && github.event.workflow_run.conclusion != 'cancelled'")
    checkout, build = job["steps"]
    assert checkout["uses"] == CHECKOUT and checkout["with"]["persist-credentials"] is False and checkout["with"]["ref"] == "main"
    assert build["run"] == "python3 -I scripts/todo_build.py"
    assert build["env"] == {"STATE_TOKEN": "${{ github.token }}", "BOT_TOKEN": "${{ secrets.BOT_GITHUB_TOKEN }}", "TODO_FILE": "${{ vars.TODO_FILE }}"}
