"""Reconcile advisory server checks from live review requests and saved Act outcomes. No PR code or artifacts."""
import json
import os
import re
import sys
from datetime import timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import needs_triage as state  # noqa: E402
import poll_replies as pr  # noqa: E402
import requests_state as rules  # noqa: E402
import responses  # noqa: E402
import review_checks as checks  # noqa: E402

TRIAGE = "music-assistant/pr-triage"
SERVER = "repos/music-assistant/server"
LEDGER = "review-checks.json"
START = ("In progress", "Review in progress", "Bot-MArley is reviewing this commit. No action needed.")
CANCEL = checks.SUPERSEDED
LOST = checks.INCOMPLETE


def latest(number, head, requests, entries, runs, now, current):
    """Join actual runs to either a live dispatch or its saved result. Never infer a head from the run title."""
    found, posted = [], []
    for run in runs:
        match = re.fullmatch(rf"Review (server-{number}-(?:push-[0-9a-f]{{12}}|(?:issue|review)-[0-9]+)) attempt ([1-9][0-9]*)",
                             run["display_title"])
        if (not match or run["head_branch"] != "main" or run["run_attempt"] != 1
                or run["actor"]["login"] not in ("github-actions[bot]", "Bot-MArley")
                or now - pr.parse_time(run["created_at"]) > rules.REVIEW_TIME):
            continue
        rid, attempt = match[1], int(match[2])
        if current and current["head"] == head and rid != current["rid"] and attempt > 1:
            continue  # a retry must not supersede a different request on this commit
        request = requests.get(rid)
        entry = responses.find(entries, rid)
        saved = entry and entry.get("check", {}).get("run") == str(run["id"]) and entry["head_sha"] == head
        active = request and request["head_sha"] == head and request["attempt"] == attempt
        if saved or (active and run["status"] == "in_progress"):
            found.append({"rid": rid, "run": run["id"], "attempt": attempt, "head": head, "started": run["created_at"]})
            if saved and entry.get("outcome") == "done" and checks.review_url(number, entry):
                posted.append(found[-1])
    # The gate can queue a push behind a requested review of the same commit. Finish the posted
    # review's check first; the push only gets another check if Act actually produces a new result.
    newest = max(found, key=lambda item: item["run"], default=None)
    if posted and "-push-" in newest["rid"]:
        entry = responses.find(entries, newest["rid"])
        if not entry or entry.get("check", {}).get("run") != str(newest["run"]):
            return max(posted, key=lambda item: item["run"])
    return newest


def desired(current, requests, entry, now):
    if entry and entry.get("check", {}).get("run") == str(current["run"]) and entry["head_sha"] == current["head"]:
        info = entry["check"]
        result = checks.result(info, entry, False, info["earlier_open"])
        if result[0] != "In progress":
            return result
    else:
        result = START
    if current["rid"] not in requests or now - pr.parse_time(current["started"]) > rules.REVIEW_TIME:
        return LOST
    return result


def publish(number, current, result, entry, token):
    """Recover a create whose response or ledger write was lost using the App's stable external ID."""
    status, title, message = result
    url = f"https://github.com/music-assistant/server/pull/{number}"
    link = checks.review_url(number, entry) if entry and entry.get("head_sha") == current["head"] else None
    external = f"marley:{current['rid']}:{current['head']}"
    body = {"name": checks.NAME, "external_id": external, "details_url": link or url,
            "output": {"title": title, "summary": message + (f"\n\n[View review]({link})" if link else f"\n\n[View PR]({url})")},
            "status": "in_progress"}
    if status != "In progress":
        body.update(status="completed", conclusion=status.lower())
    if not current.get("id"):
        path = f"{SERVER}/commits/{current['head']}/check-runs?app_id={checks.APP_ID}&filter=all&per_page=100"
        runs = pr.api("GET", path, token)["check_runs"]
        existing = next((r for r in runs if checks.is_review_check(r) and r.get("external_id") == external), None)
        if existing:
            current["id"] = existing["id"]
        elif result == CANCEL:
            return
    if current.get("id"):
        saved = pr.api("PATCH", f"{SERVER}/check-runs/{current['id']}", token, body)
    else:
        saved = pr.api("POST", f"{SERVER}/check-runs", token, {**body, "head_sha": current["head"]})
    if not saved or not checks.is_review_check(saved):
        raise RuntimeError("GitHub did not return the expected review check")
    current.update(id=saved["id"], done=status != "In progress", message=message)


def reconcile(number, current, candidate, requests, entries, now, token, save):
    """Only a newer review can take over. A retry of the same request keeps its check."""
    if current and candidate and candidate["run"] <= current["run"]:
        candidate = None
    if current and not current["done"] and candidate and (candidate["rid"], candidate["head"]) != (current["rid"], current["head"]):
        publish(number, current, CANCEL, None, token)
    if candidate:
        if current and candidate["rid"] == current["rid"] and candidate["head"] == current["head"]:
            candidate["id"] = current.get("id")
        current = {**candidate, "done": False}
        save(current)  # record the head before POST so even an interrupted create can be found and closed
    if not current or current["done"]:
        return
    entry = responses.find(entries, current["rid"])
    target = desired(current, requests, entry, now)
    if target[2] != current.get("message"):
        publish(number, current, target, entry, token)
        save(current)


def main():
    mode = os.environ["SERVER_REVIEW_CHECKS"]
    if mode not in ("live", "drain"):
        return 0
    allowed = checks.pilot(os.environ.get("SERVER_REVIEW_CHECK_PRS", "")) if mode == "live" else set()
    if mode == "live" and not allowed:
        raise ValueError("Set SERVER_REVIEW_CHECK_PRS to 1-10 comma-separated server PR numbers")
    token, app = os.environ["STATE_TOKEN"], os.environ["CHECKS_TOKEN"]
    ledger, sha = state.read_json(TRIAGE, LEDGER, responses.BRANCH, token)
    ledger = ledger or {}
    now = pr.clock()
    if allowed:
        poller = state.read_json(TRIAGE, "poller.json", "poller-state", token)[0]
        gate = state.read_json(TRIAGE, "gate.json", "gate-state", token)[0]
        requests = {**poller["requests"], **gate["pushes"]}
        runs = pr.list_runs(token, "review.yml")
    failed = False
    for number in sorted(allowed | {int(n) for n, item in ledger.items() if not item["done"]}):
        key = str(number)
        current = ledger.get(key)

        def save(item):
            nonlocal sha
            ledger[key] = item
            sha = state.write_text(TRIAGE, token, responses.BRANCH, LEDGER, json.dumps(ledger, sort_keys=True), sha,
                                   f"Track server review check {number}")
            if not sha:
                raise RuntimeError("Could not save review check ledger")

        try:
            enabled = number in allowed and pr.reviews_by() == "github" and f"server#{number}" not in poller["muted"]
            pull = pr.api("GET", f"{SERVER}/pulls/{number}", token) if enabled else None
            head = (pull["head"]["sha"] if pull and pull["state"] == "open" and not pull["draft"]
                    and pull["base"]["ref"] == "dev" else None)
            if current and not current["done"] and current["head"] != head:
                publish(number, current, CANCEL, None, app)
                save({**current, "done": True})
                current = ledger[key]
            if head:
                entries = responses.read(pr.api, TRIAGE, "server", number, token)
                candidate = latest(number, head, requests, entries, runs, now, current)
                reconcile(number, current, candidate, requests, entries, now, app, save)
        except Exception as err:
            print(f"::warning::Could not sync server PR {number}: {type(err).__name__}")
            failed = True
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
