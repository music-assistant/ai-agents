"""Tests for dashboard.yml: its triggers, permissions, switch and what the build is told. Run: python -m pytest scripts/test_dashboard_workflow.py"""

import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from test_respond_workflow import Loader  # noqa: E402

import yaml  # noqa: E402

WORKFLOWS = HERE.parent / ".github/workflows"
FLOW = yaml.load((WORKFLOWS / "dashboard.yml").read_text(encoding="utf-8"), Loader)
GATE = yaml.load((WORKFLOWS / "triage-gate.yml").read_text(encoding="utf-8"), Loader)
JOB = FLOW["jobs"]["dashboard"]
BUILD = JOB["steps"][-1]


def test_triggers():
    on = FLOW[True]
    assert on == {"schedule": [{"cron": "15 * * * *"}], "workflow_dispatch": None}


def test_permissions_minimal():
    assert FLOW["permissions"] == {}
    assert JOB["permissions"] == {"contents": "write"}


def test_concurrency_group():
    assert FLOW["concurrency"] == {"group": "dashboard", "cancel-in-progress": False}


def test_runs_only_in_shadow():
    assert JOB["if"] == "vars.TRIAGE_BY == 'shadow'"
    assert JOB["timeout-minutes"] == 10


def test_checkout_pinned_without_credentials():
    checkout = JOB["steps"][0]
    assert checkout["uses"] == "actions/checkout@9c091bb21b7c1c1d1991bb908d89e4e9dddfe3e0"
    assert checkout["with"]["persist-credentials"] is False
    assert BUILD["run"] == "python3 -I scripts/dashboard_build.py"


def test_env_names_match_gate():
    gate_env = GATE["jobs"]["gate"]["steps"][-1]["env"]
    env = BUILD["env"]
    assert set(env) == {"TRIAGE_BY", "PUSHES_BY", "REVIEWS_BY", "BOT_TOKEN", "STATE_TOKEN"}
    for name, value in env.items():
        assert gate_env[name] == value


def test_every_required_env_var_is_provided():
    source = (HERE / "dashboard_build.py").read_text(encoding="utf-8")
    required = set(re.findall(r'os\.environ\[\s*"(\w+)"\s*\]', source))
    assert required
    provided = set(BUILD["env"]) | {"GITHUB_REPOSITORY"}  # Actions sets GITHUB_REPOSITORY itself
    assert required <= provided, required - provided
