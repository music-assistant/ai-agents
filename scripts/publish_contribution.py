"""Show the gate's contribution records (contribution.py) as the optional `Bot-MArley / Contribution` check. Decides nothing itself."""
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import contribution  # noqa: E402
import needs_triage as state  # noqa: E402
import poll_replies as pr  # noqa: E402
import responses  # noqa: E402
import review_checks as checks  # noqa: E402

TRIAGE = "music-assistant/ai-agents"
LEDGER = "contribution-checks.json"
WAITS = "Bot-MArley reviews this PR once this check passes, or when a maintainer asks for it."
AGAIN = "Edit the PR description to add it. The check looks again within the hour, or right after your next push."
REQUESTS = "https://github.com/orgs/music-assistant/discussions/categories/feature-requests-and-ideas"
ISSUES = "https://github.com/music-assistant/support/issues"
BOARD = "https://github.com/orgs/music-assistant/projects/2"
INTRO = ("Thanks for your contribution! Every change has to be reviewed and then supported for years, so for a first contribution "
         "we ask to see that people need it.")


def result(record):
    """(conclusion, title, summary) of a record; None for someone who isn't new. Fixed copy, never the PR's text."""
    status, kind = record["status"], record["kind"]
    if status == "known":
        return None
    if status == "accepted":
        return "success", "Accepted for review", "This PR has been taken on for review."
    if status == "passed":
        return "success", "Contribution check passed", "This PR shows why it's needed. Review and approval are separate."
    if status == "decide":
        return ("neutral", "Maintainer decision needed",
                f"A maintainer decides whether to take this change on, as its request doesn't have more than {contribution.MIN_VOTES} "
                f"votes yet or it links only an issue. No action needed.\n\n{WAITS}{reviews(record)}")
    if kind is None:
        what, title = ("Tick exactly one box under \"Types of changes\", and link the issue, project board item or feature request "
                       "this PR is for."), "Type of change and link needed"
    elif kind == "bugfix":
        what, title = f"Link the [issue]({ISSUES}) this fixes. If there is none yet, please open one first.", "Issue link needed"
    else:
        what, title = (f"Link the [project board item]({BOARD}) or the [feature request]({REQUESTS}) this is for. If there is none yet, "
                       "please start a feature request first, so others can say whether they need it too."), "Feature request link needed"
    return "failure", title, f"{INTRO}\n\n- {what}\n\n{AGAIN}\n\n{WAITS}{reviews(record)}"


def reviews(record):
    if record["kind"] == "bugfix" or record["reviews"] >= contribution.MIN_REVIEWS:
        return ""
    return (f"\n\nWe also ask new contributors to review at least {contribution.MIN_REVIEWS} other PRs in this repository. "
            f"Reviewed so far: {record['reviews']}. This doesn't fail the check.")


def publish(key, record, outcome, saved, token):
    """Create the check of the PR's head, or change the one it has; a create whose answer was lost is found again by its external ID."""
    repo, number = key.split("#")
    base, head = f"repos/{pr.ORG}/{repo}", record["head"]
    conclusion, title, summary = outcome
    external = f"marley-contribution:{key}:{head}"
    body = {"name": checks.CONTRIBUTION, "external_id": external, "details_url": f"https://github.com/{pr.ORG}/{repo}/pull/{number}",
            "status": "completed", "conclusion": conclusion, "output": {"title": title, "summary": summary}}
    ident = saved["id"] if saved and saved["head"] == head else None
    if not ident:
        runs = pr.api("GET", f"{base}/commits/{head}/check-runs?app_id={checks.APP_ID}&filter=all&per_page=100", token)["check_runs"]
        ident = next((run["id"] for run in runs if checks.is_ours(run) and run.get("external_id") == external), None)
    made = (pr.api("PATCH", f"{base}/check-runs/{ident}", token, body) if ident else
            pr.api("POST", f"{base}/check-runs", token, {**body, "head_sha": head}))
    if not made or not checks.is_ours(made):
        raise RuntimeError("GitHub did not return the expected check")
    return {"head": head, "id": made["id"], "said": list(outcome)}


def main():
    if contribution.mode() != "live":
        return 0
    token, app = os.environ["STATE_TOKEN"], os.environ["CHECKS_TOKEN"]
    gate = state.read_json(TRIAGE, state.GATE_PATH, state.GATE_BRANCH, token)[0] or {}
    records = {key: record for key, record in (gate.get("contribution") or {}).get("prs", {}).items()
               if key.split("#")[0] in contribution.repos()}
    before, sha = state.read_json(TRIAGE, LEDGER, responses.BRANCH, token)
    ledger, failed = {key: item for key, item in (before or {}).items() if key in records}, False
    for key, record in sorted(records.items()):
        outcome, saved = result(record), ledger.get(key)
        if outcome is None or saved and saved["head"] == record["head"] and saved["said"] == list(outcome):
            continue
        try:
            ledger[key] = publish(key, record, outcome, saved, app)
        except Exception as err:
            print(f"::warning::Could not publish the contribution check of {key}: {type(err).__name__}")
            failed = True
    if ledger != (before or {}):
        state.write_text(TRIAGE, token, responses.BRANCH, LEDGER, json.dumps(ledger, sort_keys=True), sha, "Track contribution checks")
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
