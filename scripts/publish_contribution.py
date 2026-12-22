"""Show the gate's contribution records (contribution.py) as the optional `Bot-MArley / Contribution` check, and what a
waiting author has to do as one comment on the PR. Decides nothing itself."""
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
REQUESTS = "https://github.com/orgs/music-assistant/discussions/categories/feature-requests-and-ideas"
ISSUES = "https://github.com/music-assistant/support/issues"
BOARD = "https://github.com/music-assistant/backlog/issues"
WHY = ("Thanks for your contribution! We support every change for years after it is merged, so before we review a first contribution "
       "we ask to see that people need it.")
ISSUE = (f"**Find the issue this fixes** in our [issue tracker]({ISSUES}). None there? Open one that describes the bug.",
         "https://github.com/music-assistant/support/issues/123")
REQUEST = (f"**Find the feature request this is for** in our [feature requests]({REQUESTS}), or its item in our [backlog]({BOARD}). "
           "None there? Start a feature request, so others can vote for it.", "https://github.com/orgs/music-assistant/discussions/123")
TYPE = "**Tick exactly one box** under \"Types of changes\" in the PR description."


def result(record):
    """(conclusion, title, summary) of a record; None for someone who isn't new. Fixed copy, never the PR's text."""
    status, kind = record["status"], record["kind"]
    if status == "known":
        return None
    if status == "accepted":
        return "success", "Accepted for review", "This PR has been taken on for review. You don't need to do anything for this check."
    if status == "passed":
        return ("success", "Nothing to do: this PR shows why it's needed",
                "You don't need to do anything for this check. The review follows separately, as a comment on this PR.")
    if status == "decide":
        return "neutral", "Nothing to do now: a maintainer decides if we take this on", undecided(record)
    if kind is None:
        title, example = "Action needed: tick one type of change and add a link", ISSUE[1]
        steps = [TYPE, f"**Find what this PR is for.**\n   - Bug fix: {ISSUE[0]}\n   - New feature, enhancement or refactor: {REQUEST[0]}\n"
                       "   - Documentation, maintenance, CI or dependencies: no link needed, you're done."]
    else:
        what, title = (ISSUE, "Action needed: link the issue this fixes") if kind == "bugfix" else (
            REQUEST, "Action needed: link the feature request this is for")
        steps, example = [what[0]], what[1]
    steps.append(f"**Edit the PR description** (the first post on this PR) and paste the full link under \"Related issue\", like this:\n"
                 f"   `{example}`\n   A link in a comment or commit message doesn't count.")
    steps.append("**That's it.** This check looks again within the hour, so you don't need to push or open a new PR. "
                 "A draft is reviewed once you mark it as ready.")
    numbered = "\n".join(f"{i}. {step}" for i, step in enumerate(steps, 1))
    then = {"bugfix": "Once the issue is linked, this check passes and the review starts by itself.",
            None: "Once both are there, the review starts by itself, or a maintainer decides first if we take the change on."}.get(
        kind, f"With a backlog item, or a request with more than {contribution.MIN_VOTES} votes, this check passes and the review starts by "
              "itself. With fewer votes, a maintainer decides if we take the change on.")
    return "failure", title, (f"{WHY}\n\n### What to do\n\n{numbered}\n\n### What happens next\n\n{then}\n\nUntil then this PR stays open, "
                              f"but isn't reviewed.{reviews(record)}\n\nNot sure what to link? {HELP}")


HELP = "Ask in a comment on this PR, or in the developers section of our [Discord](https://discord.gg/kaVm8hGpne)."


def undecided(record):
    votes = record.get("votes")
    why = (f"This PR links a feature request with {votes} vote{'' if votes == 1 else 's'}. With more than {contribution.MIN_VOTES} this check "
           "passes by itself; below that, a maintainer decides." if votes is not None else
           "This PR links an issue but isn't marked as a bug fix, so a maintainer decides.")
    return (f"Thanks for your contribution, and for linking what it's for!\n\n### What to do\n\nNothing for now. {why}\n\n### What happens next\n\n"
            "A maintainer looks at whether we can take this change on. If so, the review starts and this check passes. Until then this PR "
            f"stays open, but isn't reviewed.{reviews(record)}\n\nQuestions? {HELP}")


def reviews(record):
    if record["kind"] == "bugfix" or record["reviews"] >= contribution.MIN_REVIEWS:
        return ""
    return (f"\n\n### While you wait\n\nWe ask new contributors to review at least {contribution.MIN_REVIEWS} other PRs in this repository. "
            f"You have reviewed {record['reviews']} so far. That helps everyone's PR along, but this check passes without it.")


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


def tell(key, record, outcome, saved, token):
    """Put what the check says in the bot's one comment on the PR, and return what the ledger keeps of it. Only a PR that waits gets a
    comment; an existing one is brought up to date whatever the status. One that somebody deleted isn't posted again."""
    repo, number = key.split("#")
    base, (_, title, summary) = f"repos/{pr.ORG}/{repo}/issues", outcome
    text = f"{pr.NOTE}\n\n**{title}** (`{checks.CONTRIBUTION}` check)\n\n{summary}\n\n{pr.CONTRIBUTION_MARK}"
    ident, said = saved and saved["comment"], None
    if not ident:  # a comment whose answer was lost, or from before the PR was closed and reopened
        found = next((c for c in pr.paged(f"{base}/{number}/comments", token) if pr.is_contribution_note(c)), None)
        ident, said = (found["id"], found["body"].replace("\r\n", "\n").strip()) if found else (None, None)
    if ident:
        if said != text:
            pr.api("PATCH", f"{base}/comments/{ident}", token, {"body": text})
    elif record["status"] in contribution.HELD:
        made = pr.api("POST", f"{base}/{number}/comments", token, {"body": text})
        if not made:
            raise RuntimeError("the PR is gone")
        ident = made["id"]
    return {"comment": ident, "said": [title, summary]}


def main():
    if contribution.mode() != "live":
        return 0
    token, app, bot = os.environ["STATE_TOKEN"], os.environ["CHECKS_TOKEN"], os.environ["BOT_TOKEN"]
    gate = state.read_json(TRIAGE, state.GATE_PATH, state.GATE_BRANCH, token)[0] or {}
    records = {key: record for key, record in (gate.get("contribution") or {}).get("prs", {}).items()
               if key.split("#")[0] in contribution.repos()}
    before, sha = state.read_json(TRIAGE, LEDGER, responses.BRANCH, token)
    ledger, failed = {key: item for key, item in (before or {}).items() if key in records}, False
    for key, record in sorted(records.items()):
        outcome, saved = result(record), ledger.get(key, {})
        if outcome is None:
            continue
        check, note = saved.get("check"), saved.get("note")
        try:
            if not check or check["head"] != record["head"] or check["said"] != list(outcome):
                ledger[key] = {**ledger.get(key, {}), "check": publish(key, record, outcome, check, app)}
        except Exception as err:
            print(f"::warning::Could not publish the contribution check of {key}: {type(err).__name__}")
            failed = True
        try:
            if not note or note["said"] != list(outcome[1:]):
                ledger[key] = {**ledger.get(key, {}), "note": tell(key, record, outcome, note, bot)}
        except Exception as err:
            print(f"::warning::Could not comment on {key}: {type(err).__name__}")
            failed = True
    if ledger != (before or {}):
        state.write_text(TRIAGE, token, responses.BRANCH, LEDGER, json.dumps(ledger, sort_keys=True), sha, "Track contribution checks")
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
