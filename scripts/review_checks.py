"""Fixed copy and eligibility shared by the Actions preview and the advisory server check."""
import os
import re

APP_ID = 6216649  # music-assistant's bot-marley-checks
NAME = "Bot-MArley / Review"


def pilot(numbers):
    """A missing or invalid allowlist never authorizes publication."""
    if not re.fullmatch(r"[1-9][0-9]{0,9}(?:\s*,\s*[1-9][0-9]{0,9}){0,9}", numbers.strip()):
        return set()
    return {int(n) for n in numbers.split(",")}


def is_review_check(run):
    return run.get("name") == NAME and (run.get("app") or {}).get("id") == APP_ID


def result(request, entry, cancelled, earlier_open):
    """Use fixed text only: neither the review nor its findings belong in the Actions summary."""
    if cancelled or entry["outcome"] == "moved":
        return "Cancelled", "The PR closed, was muted or moved to another commit."
    if entry["outcome"] == "incomplete":
        if not request["last"]:
            return "In progress", "This attempt was incomplete. Waiting for a retry."
        return "Neutral", "Review incomplete. Ask a maintainer to retry."
    if not entry["read_all"]:
        return "Neutral", "Review coverage was incomplete. Ask a maintainer to check the remaining changes."
    if not entry["hardware"]["ok"]:
        return "Neutral", "Confirm testing on real hardware in the PR conversation."
    if entry["verdict"] != "ready-to-merge" or earlier_open:
        return "Neutral", "Check the PR for outstanding feedback or merge conflicts."
    return "Success", "Review complete with no blocking findings. Approval and CI are separate."


def eligible(request, pull):
    return (request["repo"] == "server" and request["action"] != "refresh" and pull
            and pull["base"]["ref"] == "dev" and not pull.get("draft"))


def review_url(number, entry):
    url = f"https://github.com/music-assistant/server/pull/{number}"
    return next((link for link in reversed(entry["posted"])
                 if re.fullmatch(re.escape(url) + r"#pullrequestreview-[0-9]+", link)), None)


def preview(request, entry, pull, cancelled, earlier_open):
    path = os.environ.get("GITHUB_STEP_SUMMARY")
    if not path or os.environ.get("SERVER_REVIEW_CHECKS") != "dry-run" or not eligible(request, pull):
        return
    status, message = result(request, entry, cancelled, earlier_open)
    url = f"https://github.com/music-assistant/server/pull/{request['pr']}"
    review = review_url(request["pr"], entry)
    link = f"[View review]({review})" if review else f"[View PR]({url})"
    with open(path, "a", encoding="utf-8") as summary:
        summary.write(f"### {NAME} (dry run)\n\n**{status}** on `{request['head_sha'][:12]}` — {message}\n\n{link}\n\n")
