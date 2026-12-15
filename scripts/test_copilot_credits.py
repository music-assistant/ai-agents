"""Offline checks for the retained Copilot usage report."""
import sys
from datetime import timedelta
from decimal import Decimal
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import copilot_credits as report  # noqa: E402

START = report.instant("2026-11-15T15:14:00Z")
END = START + timedelta(days=30)


def collect(*rows):
    totals = {name: report.Total() for name in report.WORKFLOWS}
    report.collect(rows, START, END, totals)
    return totals


def test_parts_overwritten_retried_and_reused():
    path = "results/head.json"
    raw = {"usage": {"totalNanoAiu": 1234567890}}
    failed = {"status": "failed", "request_id": "r", "credits": 2, **raw}
    totals = collect(
        (START, path, "a", raw),
        (START, path, "b", failed),
        (START, path, "b", failed),
        (START, path, "c", {**failed, "credits": 3}),
        (START, path, "d", {**failed, "reused": True}),
        (START, "results/head-posted.json", "e", {}),
        (END, path, "f", raw),
    )
    assert totals["gpt-review"] == report.Total(Decimal("1.23456789"), 1)
    assert totals["review"] == report.Total(5, 2)


def test_shadow_timestamp_and_missing_usage():
    shadow = {"started_at": int(START.timestamp()), "run_id": 1, "limits": {"leg_credits": 600},
              "legs": {"a": {"status": "timeout", "credits": 4}, "b": {"status": "forced-out"},
                       "c": {"status": "ok", "seconds": 0, "credits": 0}}, "judge": {"credits": None}}
    totals = collect((END, "shadow/a.json", "a", shadow),
                     (END, "shadow/a.json", "b", shadow),
                     (START, "summaries.json", "c", {}),
                     (START, "results/x.json", "d", None))
    assert totals["review"] == report.Total(4, 1, 1)
    assert totals["dashboard"] == totals["gpt-review"] == report.Total(0, 0, 1)


def test_log_upserts_and_distinct_attempts():
    path = "responses/server-1.json"
    first = {"time": START.isoformat(), "request_id": "r", "attempt": 1, "credits": 3, "writer": "ok"}
    retry = {**first, "attempt": 2, "time": (START + timedelta(seconds=5)).isoformat()}
    totals = collect(
        (START, path, "a", [first, {"review": {}, "request_id": "review"}]),
        (START, path, "b", [{**first, "outcome": "done", "time": retry["time"]}]),
        (START, path, "c", [retry]),
        (START, path, "d", [{**retry, "attempt": 3, "writer": None}]),
        (START, "drafts/server-1.json", "e", [{**first, "time": END.isoformat()}]),
        (START, "responses/support-2.json", "f", [{"request_id": "s", "issue": 2, "credits": 9}]),
    )
    assert totals["respond"] == report.Total(6, 2)
    assert totals["support"] == report.Total(9, 1)


@pytest.mark.parametrize("value", [None, True, -1, "2", float("nan"), float("inf"), 10**15])
def test_invalid_measurements(value):
    assert report.credits({"credits": value, "usage": {"totalNanoAiu": 100}}) is None
    assert report.credits({"usage": {"totalNanoAiu": value}}) is None


@pytest.mark.parametrize(("response", "reason"), [
    (None, "access denied"),
    ({"usageItems": []}, "no organization AI credit rows"),
    ({"usageItems": [{"quantity": 999}]}, "not comparable"),
])
def test_billing_is_not_org_spend(monkeypatch, response, reason):
    monkeypatch.setattr(report, "api", lambda path: response)
    assert reason in report.billing(START, END)
