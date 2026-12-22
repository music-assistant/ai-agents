"""Tests for triage-gate.yml: its triggers, the job's permissions and what the gate is told. Run: python -m pytest scripts/test_triage_gate_workflow.py"""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from test_respond_workflow import Loader  # noqa: E402

import yaml  # noqa: E402

FLOW = yaml.load((HERE.parent / ".github/workflows/triage-gate.yml").read_text(encoding="utf-8"), Loader)
JOB = FLOW["jobs"]["gate"]


def test_the_triggers_are_the_schedule_a_person_and_the_push_event():
    on = FLOW[True]
    assert set(on) == {"schedule", "workflow_dispatch", "repository_dispatch"}
    assert on["repository_dispatch"] == {"types": ["bot-push"]}


def test_the_permissions_are_exactly_these():
    assert FLOW["permissions"] == {}
    assert JOB["permissions"] == {"contents": "write", "issues": "write", "actions": "write"}


def test_one_gate_runs_at_a_time_and_none_is_cancelled():
    assert JOB["concurrency"] == {"group": "triage-gate", "cancel-in-progress": False, "queue": "max"}
    # Push events share a group that keeps only the newest waiting; any other run has its own, so none of them cancels it
    assert FLOW["concurrency"] == {"group": "triage-gate-${{ github.event_name == 'repository_dispatch' && 'push' || github.run_id }}",
                                   "cancel-in-progress": False}


def test_the_gate_is_told_the_event_and_both_switches():
    env = JOB["steps"][-1]["env"]
    assert env["EVENT"] == "${{ github.event_name }}"
    assert env["PUSHES_BY"] == "${{ vars.PUSHES_BY }}"
    assert env["REVIEWS_BY"] == "${{ vars.REVIEWS_BY }}"
    assert env["STATE_TOKEN"] == "${{ github.token }}"  # starts review.yml as github-actions[bot], which it accepts
    assert JOB["steps"][-1]["run"] == "python3 scripts/needs_triage.py"


def test_the_gate_is_told_whether_the_dashboard_shadow_is_on():
    assert JOB["steps"][-1]["env"]["TRIAGE_BY"] == "${{ vars.TRIAGE_BY }}"
