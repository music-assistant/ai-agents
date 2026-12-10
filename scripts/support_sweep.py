#!/usr/bin/env python3
"""Support's daily reminders and auto-closes, as Bot-MArley: ma_triage's own sweep over the open issues labelled waiting-for-user,
run from support-daily.yml. No model runs here.

ma_triage is support's, read-only here, so the sweep is adapted while it runs: its posts start with poll_replies.WRITER_NOTE and drop
the App's footer, keeping its reminder marker; Bot-MArley's comments don't count as the reporter's activity; and it skips the issues
muted in support.json and those whose status waits on the maintainers or on Bot-MArley.

Environment:
  BOT_TOKEN          Bot-MArley's token: reads support's issues, posts, labels and closes
  STATE_TOKEN        reads support.json on this repo's support-state branch
  GITHUB_REPOSITORY  this repo (music-assistant/pr-triage)
  SUPPORT_SCRIPTS    the folder that holds support's ma_triage
  SUPPORT_ISSUES     on: sweep; anything else: do nothing at all
  DRY_RUN=1          ma_triage's dry run: say what would happen, change nothing
"""
import importlib
import os
import sys
from pathlib import Path

# With -I a script doesn't find the modules beside it
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True
import poll_replies as pr  # noqa: E402
import support_router  # noqa: E402
import support_status  # noqa: E402
from support_gather import load_ma_triage  # noqa: E402

SKIPPED = {"team": "waiting on the maintainers", "marley": "waiting on Bot-MArley"}


def main():
    if os.environ.get("SUPPORT_ISSUES") != "on":
        print("SUPPORT_ISSUES isn't on: sweeping nothing")
        return 0
    config, gh, _ = load()
    state = support_router.Store(os.environ["GITHUB_REPOSITORY"], os.environ["STATE_TOKEN"]).state
    muted = {int(number) for number, record in state["issues"].items() if record.get("muted")}
    run(gh.GitHubClient(os.environ["BOT_TOKEN"], repo=config.SUPPORT_REPO, dry_run=os.environ.get("DRY_RUN") == "1"), muted)
    return 0


def load():
    """ma_triage's config, gh and lifecycle, from the folder SUPPORT_SCRIPTS names."""
    ma = load_ma_triage()
    return ma.config, ma.gh, importlib.import_module("ma_triage.lifecycle")


def run(gh, muted):
    """Adapt ma_triage's sweep as the module says and run it through gh. muted: the issue numbers to leave alone. Returns its lines."""
    config, _, lifecycle = load()
    is_bot, sweep_issue, post = lifecycle._is_bot_comment, lifecycle.sweep_issue, gh.create_comment

    def skipping(gh, issue):
        number = issue["number"]
        if number in muted:
            return f"#{number}: muted, skipped"
        found = support_status.find(gh.list_comments(number))
        waiting = support_status.parse(found["body"]).get("waiting_on") if found else None
        if waiting in SKIPPED:
            return f"#{number}: {SKIPPED[waiting]}, skipped"
        return sweep_issue(gh, issue)

    config.DISCLOSURE_FOOTER = ""
    lifecycle._is_bot_comment = lambda comment: is_bot(comment) or (comment.get("user") or {}).get("id") == pr.BOT_ID
    lifecycle.sweep_issue = skipping
    gh.create_comment = lambda number, body: post(number, f"{pr.WRITER_NOTE}\n\n{body}")
    return lifecycle.sweep(gh)


if __name__ == "__main__":
    sys.exit(main())
