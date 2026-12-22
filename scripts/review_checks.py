"""Fixed copy and eligibility shared by the Actions preview and the advisory server check."""
import os
import re

APP_ID = 6216649  # music-assistant's bot-marley-checks
NAME = "Bot-MArley / Review"
CONTRIBUTION = "Bot-MArley / Contribution"
NOT_MERGED = "it doesn't merge cleanly onto the base branch yet"
CHANGES = "a maintainer asked for changes"
PLACEMENT_HELD = "a maintainer decides whether this new provider belongs in the server or the community catalog"
PLACEMENT = ("Neutral", "Maintainer decision needed",
             "A maintainer decides whether this new provider belongs in the server or the community catalog. Check the PR conversation.")
SUPERSEDED = ("Cancelled", "Review superseded", "This review is no longer current. Check the PR for the latest review.")
INCOMPLETE = ("Neutral", "Review incomplete", "Bot-MArley couldn't complete the review. Ask a maintainer to retry it.")


def pilot(numbers):
    """A missing or invalid allowlist never authorizes publication."""
    if not re.fullmatch(r"[1-9][0-9]{0,9}(?:\s*,\s*[1-9][0-9]{0,9}){0,9}", numbers.strip()):
        return set()
    return {int(n) for n in numbers.split(",")}


def is_review_check(run):
    return run.get("name") == NAME and (run.get("app") or {}).get("id") == APP_ID


def is_ours(run):
    """Whether it is one of the bot's own checks, which are no part of CI."""
    return run.get("name") in (NAME, CONTRIBUTION) and (run.get("app") or {}).get("id") == APP_ID


def result(request, entry, cancelled, earlier_open):
    """Return GitHub status, author-facing title and fixed copy, never raw review text."""
    if cancelled or entry["outcome"] == "moved":
        return SUPERSEDED
    if entry["outcome"] == "incomplete":
        if not request["last"]:
            return "In progress", "Review retrying", "Bot-MArley will retry automatically. No action needed."
        return INCOMPLETE
    # The review is held, so its findings were never posted and nothing else applies yet
    if PLACEMENT_HELD in entry.get("blocked", []):
        return PLACEMENT

    # The first reason sets the title; the summary keeps every applicable action.
    reasons = []
    findings = entry.get("still_open", [])
    blocked = entry.get("blocked", [])
    critical = any(line.startswith("[critical]") for line in findings)
    problem = any(line.startswith("[problem]") for line in findings)
    if critical:
        reasons.append(("Changes required", "Fix the critical findings in the review."))
    if entry.get("requirements_unmet"):
        reasons.append(("Changes required", "Address the unmet requirements identified in the review."))
    elif entry["verdict"] == "not-ready-yet" and not (critical or problem or earlier_open or CHANGES in blocked):
        reasons.append(("Changes required", "Check the review for blocking feedback."))
    if CHANGES in blocked:
        reasons.append(("Changes required", "Address the changes requested by a maintainer."))
    if problem:
        reasons.append(("Feedback to address", "Address the problems flagged in the review."))
    if earlier_open and not (critical or problem):
        reasons.append(("Feedback to address", "Resolve the outstanding feedback from the earlier review."))
    if NOT_MERGED in blocked:
        reasons.append(("Merge conflicts", "Resolve the conflicts with the base branch."))
    if not entry["hardware"]["ok"]:
        reasons.append(("Hardware testing required", "Test on real hardware and confirm the result in the PR description or a comment."))
    if entry.get("open_points"):
        reasons.append(("Discussion unresolved", "Reply to the open questions in the PR conversation."))
    if not entry["read_all"] or any(status != "ok" for status in entry.get("legs", {}).values()):
        reasons.append(("Maintainer review needed", "Bot-MArley couldn't cover all changes. Ask a maintainer to review the rest."))
    if not reasons and entry["verdict"] != "ready-to-merge":
        reasons.append(("Feedback to address", "Check the PR conversation for outstanding feedback."))
    if reasons:
        return "Neutral", reasons[0][0], "\n".join(f"- {action}" for _, action in reasons)
    return "Success", "Review passed", "No blocking review findings. Approval and CI are separate."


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
    status, title, message = result(request, entry, cancelled, earlier_open)
    url = f"https://github.com/music-assistant/server/pull/{request['pr']}"
    review = review_url(request["pr"], entry)
    link = f"[View review]({review})" if review else f"[View PR]({url})"
    with open(path, "a", encoding="utf-8") as summary:
        summary.write(f"### {NAME} (dry run)\n\n**{title}** ({status}) on `{request['head_sha'][:12]}`\n\n{message}\n\n{link}\n\n")
