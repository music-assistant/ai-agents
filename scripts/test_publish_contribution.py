"""Tests for the Contribution check's publisher and workflow. Run: python -m pytest scripts/test_publish_contribution.py"""
import copy
import json
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest
import yaml

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bump_check  # noqa: E402
import publish_contribution as pub  # noqa: E402

KEY, HEAD = "server#7", "a" * 40


def record(status="missing", kind="new-feature", reviews=0, head=HEAD):
    return {"head": head, "digest": "d", "status": status, "kind": kind, "reviews": reviews, "at": "2026-12-22T18:00:00+00:00"}


@pytest.fixture
def hub(monkeypatch):
    for key, value in {"STATE_TOKEN": "state", "CHECKS_TOKEN": "app", "CONTRIBUTION_CHECKS": "live", "CONTRIBUTION_CHECK_REPOS": "server"}.items():
        monkeypatch.setenv(key, value)
    h = SimpleNamespace(records={KEY: record()}, ledger=None, checks={}, calls=[], saves=0, lose=False)

    def read(repo, path, branch, token):
        assert (path, branch) in ((pub.LEDGER, "responses"), ("gate.json", "gate-state")) and token == "state"
        return copy.deepcopy(({"contribution": {"prs": h.records}}, "s") if path == "gate.json" else (h.ledger, h.ledger and "s"))

    def write(repo, token, branch, path, text, sha, message):
        assert (token, branch, path) == ("state", "responses", pub.LEDGER)
        h.ledger, h.saves = json.loads(text), h.saves + 1

    def api(method, path, token, body=None):
        assert token == "app" and path.startswith("repos/music-assistant/server/")
        if method == "GET":
            return {"check_runs": [c for c in h.checks.values() if c["head_sha"] in path]}
        ident = len(h.checks) + 1 if method == "POST" else int(path.split("/")[-1])
        h.calls.append(method)
        h.checks[ident] = {**h.checks.get(ident, {}), "id": ident, "app": {"id": pub.checks.APP_ID}, **body}
        if h.lose:
            raise RuntimeError("answer lost")
        return h.checks[ident]

    monkeypatch.setattr(pub.state, "read_json", read)
    monkeypatch.setattr(pub.state, "write_text", write)
    monkeypatch.setattr(pub.pr, "api", api)
    return h


def test_a_check_is_made_once_and_changed_when_the_record_does(hub):
    assert pub.main() == pub.main() == 0
    assert hub.calls == ["POST"] and hub.saves == 1 and hub.checks[1]["conclusion"] == "failure"
    hub.records[KEY] = record("decide")
    assert pub.main() == 0 and hub.calls == ["POST", "PATCH"] and hub.checks[1]["conclusion"] == "neutral"
    hub.records[KEY] = record("passed", head="b" * 40)  # a new push gets a check of its own
    assert pub.main() == 0 and hub.checks[2]["conclusion"] == "success" and hub.checks[2]["head_sha"] == "b" * 40
    hub.records.clear()
    assert pub.main() == 0 and hub.ledger == {}


def test_a_check_whose_answer_was_lost_isnt_made_twice(hub):
    hub.lose = True
    assert pub.main() == 1 and hub.ledger is None
    hub.lose = False
    assert pub.main() == 0 and hub.calls == ["POST", "PATCH"]


def test_nothing_for_someone_known_another_repo_or_while_not_live(hub, monkeypatch):
    hub.records = {KEY: record("known"), "frontend#1": record()}
    assert pub.main() == 0 and not hub.calls
    hub.records = {KEY: record()}
    monkeypatch.setenv("CONTRIBUTION_CHECKS", "dry-run")
    assert pub.main() == 0 and not hub.calls


def test_what_the_check_asks_for():
    ask = {kind: pub.result(record(kind=kind)) for kind in ("bugfix", "new-feature", None)}
    for conclusion, title, text in ask.values():
        assert conclusion == "failure" and title.startswith("Action needed: ") and "### What to do\n\n1. " in text and "### What happens next" in text
    assert "support/issues/123" in ask["bugfix"][2] and "more than 50" not in ask["bugfix"][2] and "While you wait" not in ask["bugfix"][2]
    assert "discussions/123" in ask["new-feature"][2] and "You have reviewed 0 so far" in ask["new-feature"][2]
    assert "Tick exactly one box" in ask[None][2] and "\n4. " in ask[None][2]
    assert "While you wait" not in pub.result(record(reviews=2))[2]


@pytest.mark.parametrize("votes, says", [(1, "with 1 vote."), (14, "with 14 votes."), (0, "with 0 votes."), (None, "isn't marked as a bug fix")])
def test_a_waiting_author_hears_why_and_that_theres_nothing_to_do(votes, says):
    conclusion, title, text = pub.result({**record("decide"), "votes": votes})
    assert conclusion == "neutral" and title.startswith("Nothing to do now") and says in text and "Nothing for now." in text
    assert "Questions? Ask in" in text and "what to link" not in text


def test_the_bots_own_checks_never_count_as_ci():
    ci = {"name": "test", "status": "completed", "conclusion": "success", "app": {"id": 1}}
    ours = {"name": pub.checks.CONTRIBUTION, "status": "completed", "conclusion": "failure", "app": {"id": pub.checks.APP_ID}}
    assert bump_check.ci_green([ci, ours]) and not bump_check.ci_green([ours])


def test_the_workflow():
    flows = HERE.parent / ".github/workflows"
    flow = yaml.safe_load((flows / "contribution-checks.yml").read_text(encoding="utf-8"))
    job = flow["jobs"]["publish"]
    app, publish = job["steps"][1:]
    assert flow[True]["workflow_run"]["workflows"] == ["Triage gate"] and flow["permissions"] == {} and job["permissions"] == {"contents": "write"}
    assert "vars.CONTRIBUTION_CHECKS == 'live'" in job["if"] and "refs/heads/main" in job["if"]
    assert {k: v for k, v in app["with"].items() if k.startswith("permission-")} == {"permission-checks": "write"}
    gate = yaml.safe_load((flows / "triage-gate.yml").read_text(encoding="utf-8"))["jobs"]["gate"]["steps"][-1]["env"]
    for name in ("CONTRIBUTION_CHECKS", "CONTRIBUTION_CHECK_REPOS"):
        assert publish["env"][name] == gate[name] == "${{ vars." + name + " }}"
