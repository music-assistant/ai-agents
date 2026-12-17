"""Exercise the publisher against fake state and Checks API calls, including restart and retry paths."""
import copy
import json
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest
import yaml

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import publish_checks as pub  # noqa: E402

HEAD = "a" * 40
RID = "server-7-issue-51"
AT = "2026-12-14T20:00:00Z"
URL = "https://github.com/music-assistant/server/pull/7#pullrequestreview-12"


def run(number=11, rid=RID, attempt=1):
    return {"id": number, "display_title": f"Review {rid} attempt {attempt}", "created_at": AT,
            "head_branch": "main", "actor": {"login": "github-actions[bot]"}, "run_attempt": 1, "status": "in_progress"}


def answer(number=11, rid=RID, **more):
    return {"request_id": rid, "head_sha": HEAD, "outcome": "done", "verdict": "ready-to-merge", "posted": [URL],
            "hardware": {"ok": True}, "read_all": True, "check": {"run": str(number), "last": False, "earlier_open": False}, **more}


@pytest.fixture
def server(monkeypatch):
    for key, value in {"STATE_TOKEN": "state", "CHECKS_TOKEN": "app", "REVIEWS_BY": "github",
                       "SERVER_REVIEW_CHECKS": "live", "SERVER_REVIEW_CHECK_PRS": "7"}.items():
        monkeypatch.setenv(key, value)
    s = SimpleNamespace(pull={"state": "open", "draft": False, "base": {"ref": "dev"}, "head": {"sha": HEAD}},
                        requests={RID: {"head_sha": HEAD, "attempt": 1}}, muted=[], runs=[run()], entries=[],
                        checks={}, writes=[], ledger={}, lose_post=False)

    def read(repo, path, branch, token):
        return copy.deepcopy({pub.LEDGER: s.ledger, "poller.json": {"requests": s.requests, "muted": s.muted},
                              "gate.json": {"pushes": {}}}[path]), "sha"

    def save(repo, token, branch, path, text, sha, message):
        assert (repo, token, branch, path) == (pub.TRIAGE, "state", "responses", pub.LEDGER)
        s.ledger = json.loads(text)
        return "sha"

    def api(method, path, token, body=None):
        if path == f"{pub.SERVER}/pulls/7":
            assert method == "GET" and token == "state"
            return s.pull
        assert token == "app" and path.startswith(pub.SERVER + "/")
        if method == "GET":
            return {"check_runs": list(s.checks.values())}
        ident = len(s.checks) + 1 if method == "POST" else int(path.split("/")[-1])
        s.writes.append((method, ident, body))
        s.checks[ident] = {"id": ident, "app": {"id": 6216649}, **body}
        if method == "POST" and s.lose_post:
            raise RuntimeError("response lost")
        return s.checks[ident]

    monkeypatch.setattr(pub.state, "read_json", read)
    monkeypatch.setattr(pub.state, "write_text", save)
    monkeypatch.setattr(pub.pr, "api", api)
    monkeypatch.setattr(pub.pr, "clock", lambda: pub.pr.parse_time(AT))
    monkeypatch.setattr(pub.pr, "list_runs", lambda *_: s.runs)
    monkeypatch.setattr(pub.responses, "read", lambda *_: s.entries)
    return s


def test_repeated_events_and_retry_update_one_check(server):
    assert pub.main() == pub.main() == 0
    assert len(server.writes) == 1
    assert server.checks[1]["head_sha"] == HEAD and server.checks[1]["status"] == "in_progress"
    assert server.checks[1]["output"]["title"] == "Review in progress"
    server.entries = [answer(outcome="incomplete")]
    assert pub.main() == 0 and server.checks[1]["status"] == "in_progress"
    assert server.checks[1]["output"]["title"] == "Review retrying"
    server.runs.append(run(12, attempt=2))
    server.requests[RID]["attempt"] = 2
    assert pub.main() == 0
    server.entries = [answer(12)]
    server.requests.clear()
    assert pub.main() == pub.main() == 0
    assert [method for method, _, _ in server.writes] == ["POST", "PATCH", "PATCH", "PATCH"]
    assert server.checks[1]["conclusion"] == "success" and server.checks[1]["details_url"] == URL
    assert server.checks[1]["output"]["title"] == "Review passed"


def test_feedback_takes_priority_without_hiding_testing_or_discussion(server):
    server.entries = [answer(verdict="not-ready-yet", still_open=["[problem] untrusted finding"],
                             check={"run": "11", "last": False, "earlier_open": True},
                             open_points=[{"point": "untrusted question"}], hardware={"ok": False})]
    assert pub.main() == 0
    check = server.checks[1]
    assert check["conclusion"] == "neutral" and check["output"]["title"] == "Feedback to address"
    summary = check["output"]["summary"]
    assert all(text in summary for text in ("problems flagged", "real hardware", "open questions", URL))
    assert "untrusted" not in summary and summary.count("- ") == 3


@pytest.mark.parametrize("fields,title", [
    ({"still_open": ["[critical] a.py:1", "[problem] b.py:2"]}, "Changes required"),
    ({"blocked": [pub.checks.CHANGES]}, "Changes required"),
    ({"requirements_unmet": True, "hardware": {"ok": False}}, "Changes required"),
    ({"blocked": [pub.checks.NOT_MERGED]}, "Merge conflicts"),
    ({"open_points": [{"point": "question"}]}, "Discussion unresolved"),
    ({"read_all": False}, "Maintainer review needed"),
    ({"legs": {"grok": "crash", "claude": "ok", "sage": "ok"}}, "Maintainer review needed"),
    ({"check": {"run": "11", "last": False, "earlier_open": True}}, "Feedback to address"),
])
def test_actionable_neutral_titles(server, fields, title):
    server.entries = [answer(verdict="almost-ready", **fields)]
    assert pub.main() == 0
    check = server.checks[1]
    assert check["conclusion"] == "neutral" and check["output"]["title"] == title


@pytest.mark.parametrize("verdict, fields", [("ready-to-merge", {}), ("not-ready-yet", {"still_open": ["[critical] a.py:1"], "hardware": {"ok": False}})])
def test_a_held_new_provider_waits_for_a_maintainer_whatever_its_unposted_review_found(server, verdict, fields):
    server.entries = [answer(verdict=verdict, blocked=[pub.checks.PLACEMENT_HELD], **fields)]
    assert pub.main() == 0
    check = server.checks[1]
    assert check["conclusion"] == "neutral" and check["output"]["title"] == "Maintainer decision needed"
    assert "community catalog" in check["output"]["summary"] and "critical" not in check["output"]["summary"]


def test_fast_completion_without_start_and_without_arbitrary_markdown(server):
    server.requests.clear()
    server.runs[0]["status"] = "completed"
    server.entries = [answer(verdict="almost-ready", posted=["https://example.org/"], still_open=["untrusted"])]
    assert pub.main() == 0
    check = server.checks[1]
    assert check["conclusion"] == "neutral" and check["details_url"] == URL.split("#")[0]
    assert "untrusted" not in str(check)


def test_lost_create_recovered_and_abandoned_request_closed(server):
    server.lose_post = True
    assert pub.main() == 1
    server.requests.clear()
    assert pub.main() == 0
    assert list(server.checks) == [1] and server.checks[1]["conclusion"] == "neutral"
    assert "Bot-MArley couldn't complete" in server.checks[1]["output"]["summary"]


@pytest.mark.parametrize("why", ["moved", "closed", "draft", "base", "muted", "drain"])
def test_stale_checks_cancel_once(server, monkeypatch, why):
    assert pub.main() == 0
    if why == "moved":
        server.pull["head"]["sha"] = "b" * 40
    elif why == "closed":
        server.pull["state"] = "closed"
    elif why == "draft":
        server.pull["draft"] = True
    elif why == "base":
        server.pull["base"]["ref"] = "main"
    elif why == "muted":
        server.muted.append("server#7")
    else:
        monkeypatch.setenv("SERVER_REVIEW_CHECKS", "drain")
    assert pub.main() == pub.main() == 0
    assert len(server.writes) == 2 and server.checks[1]["conclusion"] == "cancelled"


def test_old_attempt_cannot_overwrite_newer_request(server):
    assert pub.main() == 0
    other = "server-7-push-aaaaaaaaaaaa"
    server.runs.append(run(12, other))
    server.entries = [answer(12, other)]
    assert pub.main() == 0
    assert server.checks[1]["conclusion"] == "cancelled" and server.checks[2]["conclusion"] == "success"
    server.runs.append(run(13, attempt=2))
    server.entries.append(answer(13, verdict="almost-ready"))
    assert pub.main() == 0 and len(server.writes) == 3


def test_a_queued_push_does_not_cancel_the_just_posted_reviews_check(server):
    assert pub.main() == 0
    push = "server-7-push-aaaaaaaaaaaa"
    server.runs.append(run(12, push))
    server.requests = {push: {"head_sha": HEAD, "attempt": 1}}
    server.entries = [answer(verdict="not-ready-yet")]
    assert pub.main() == 0
    assert server.checks[1]["conclusion"] == "neutral" and server.checks[1]["details_url"] == URL
    server.entries.append({"request_id": push, "outcome": "done", "covered_by": RID})
    assert pub.main() == 0 and len(server.writes) == 2


def test_no_unmatched_or_shadow_run_can_create_a_check(server):
    server.requests.clear()
    server.entries = [answer(check={})]
    assert pub.main() == 0 and not server.writes


def test_publisher_is_scoped_and_separate_from_review():
    workflow = (HERE.parent / ".github" / "workflows")
    flow = yaml.safe_load((workflow / "review-checks.yml").read_text())
    assert flow["concurrency"]["cancel-in-progress"] is False
    job = flow["jobs"]["publish"]
    assert "github.ref == 'refs/heads/main'" in job["if"]
    assert "vars.SERVER_REVIEW_CHECKS == 'live'" in job["if"] and "vars.SERVER_REVIEW_CHECKS == 'dry-run'" not in job["if"]
    token = next(step for step in job["steps"] if step.get("id") == "app")
    assert token["with"] == {"client-id": "Iv23liiClwbdYraQPAfv", "owner": "music-assistant", "repositories": "server",
                             "permission-checks": "write", "private-key": "${{ secrets.MARLEY_CHECKS_PRIVATE_KEY }}"}


@pytest.mark.parametrize("flow,script", [("reply-poller", "poll_replies"), ("triage-gate", "needs_triage"), ("review", "review_act")])
def test_publisher_callers_can_dispatch_without_the_app_key(flow, script):
    text = (HERE.parent / ".github" / "workflows" / f"{flow}.yml").read_text()
    assert "MARLEY_CHECKS_PRIVATE_KEY" not in text
    job, env = next((job, step["env"]) for job in yaml.safe_load(text)["jobs"].values()
                    for step in job["steps"] if step.get("run", "").endswith(f"scripts/{script}.py"))
    assert job["permissions"]["actions"] == "write"
    assert env["STATE_TOKEN"] == "${{ github.token }}"
    for name in ("SERVER_REVIEW_CHECKS", "SERVER_REVIEW_CHECK_PRS"):
        assert env[name] == "${{ vars." + name + " }}"
