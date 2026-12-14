"""Preview the server review check in the Act job's summary, without writing to the Checks API."""
import os
import re

APP_ID = 6216649  # music-assistant's bot-marley-checks
NAME = "Bot-MArley / Review"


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


def preview(request, entry, pull, cancelled, earlier_open):
    path = os.environ.get("GITHUB_STEP_SUMMARY")
    if not path or os.environ.get("SERVER_REVIEW_CHECKS") != "dry-run":
        return
    if (request["repo"] != "server" or request["action"] == "refresh" or not pull
            or pull["base"]["ref"] != "dev" or pull.get("draft")):
        return
    status, message = result(request, entry, cancelled, earlier_open)
    url = f"https://github.com/music-assistant/server/pull/{request['pr']}"
    review = next((link for link in reversed(entry["posted"])
                   if re.fullmatch(re.escape(url) + r"#pullrequestreview-[0-9]+", link)), None)
    link = f"[View review]({review})" if review else f"[View PR]({url})"
    with open(path, "a", encoding="utf-8") as summary:
        summary.write(f"### {NAME} (dry run)\n\n**{status}** on `{request['head_sha'][:12]}` — {message}\n\n{link}\n\n")
