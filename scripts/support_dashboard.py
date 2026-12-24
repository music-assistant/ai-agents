#!/usr/bin/env python3
"""SUPPORT.md on main: what waits on whom among support's open issues that Bot-MArley has answered, and what it answered today. Built
every hour by support-daily.yml from the entries in responses/support-{n}.json and each issue's status comment. No model runs here.

What an issue or a model wrote (titles, summaries, a held draft and the check's reason) is cleaned as a post is, so that SUPPORT.md
holds no token, no HTML comment and no mention, and nothing of it can open or close a tag.

Environment:
  STATE_TOKEN        the workflow's token: reads support's issues and comments and the entries, and writes SUPPORT.md on main through a
                     pull request it merges
  GITHUB_REPOSITORY  this repo (music-assistant/ai-agents)
  SUPPORT_ISSUES     on: build; anything else: do nothing at all
"""
import os
import re
import sys
import textwrap
from pathlib import Path

# With -I a script doesn't find the modules beside it
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True
import needs_triage  # noqa: E402
import poll_replies as pr  # noqa: E402
import responses  # noqa: E402
import support_router  # noqa: E402
import support_status  # noqa: E402
from clean_text import Refused, clean  # noqa: E402
from respond_act import short  # noqa: E402
from support_answer import VERDICTS  # noqa: E402

PATH = "SUPPORT.md"
REPO = support_router.REPO
URL = f"https://github.com/{pr.ORG}/{REPO}/issues"
ENDED = ("done", "held", "failed")  # the outcomes an issue is shown by; the others end or retry nothing that was answered
NEEDS, HARDWARE, REPORTERS, TODAY = "Needs a maintainer", "Hardware hand-offs", "Waiting on reporters", "Answered today"
NO_TITLE = "(title not shown)"
NO_DRAFT = "_No draft._"
HIDDEN_DRAFT = "_The draft can't be shown here._"


def main():
    if os.environ.get("SUPPORT_ISSUES") != "on":
        print("SUPPORT_ISSUES isn't on: building nothing")
        return 0
    triage, token = os.environ["GITHUB_REPOSITORY"], os.environ["STATE_TOKEN"]
    now = pr.clock()
    # From the folder's tree: the contents API lists only 1,000 files
    tree = pr.api("GET", f"repos/{triage}/git/trees/{responses.BRANCH}:responses", token) or {}
    filed = {int(found[1]) for item in tree.get("tree", []) if (found := re.fullmatch(r"support-(\d+)\.json", item["path"]))}
    # A token that may not read issues gets a list without them, not an error
    listed = [i for i in pr.paged(f"repos/{pr.ORG}/{REPO}/issues?state=open", token) if "pull_request" not in i]
    if filed and not listed:
        raise RuntimeError(f"GitHub listed no open issues on {REPO}: can the token read issues?")
    entries, issues = [], []
    for issue in listed:
        number = issue["number"]
        if number not in filed:
            continue
        entries += responses.read(pr.api, triage, REPO, number, token)
        found = support_status.find(list(pr.paged(f"repos/{pr.ORG}/{REPO}/issues/{number}/comments", token)))
        state = support_status.parse(found["body"]) if found else {}
        issues.append({**issue, "waiting_on": state.get("waiting_on"), "fix": support_status.fix_of(state)})
    text = build(entries, issues, now=now)
    old, sha = needs_triage.read_text(triage, PATH, "main", token)
    if text == old:
        print(f"{PATH} is unchanged")
        return 0
    needs_triage.write_main(triage, token, {PATH: (text, sha)}, f"Support dashboard {now:%Y-%m-%d %H:%M} UTC")
    print(f"wrote {PATH}: {len(issues)} issues")
    return 0


def build(entries, issues, *, now):
    """SUPPORT.md's text. entries: those of the issues, in any order. issues: support's open issues, each with the waiting_on and the
    fix of its status comment (None without one). An issue is shown by its newest done, held or failed entry."""
    by_issue = {}
    for entry in entries:
        by_issue.setdefault(entry.get("issue"), []).append(entry)
    sections, today = {NEEDS: [], HARDWARE: [], REPORTERS: []}, []
    for issue in sorted(issues, key=lambda i: i["number"]):
        ended = sorted((e for e in by_issue.get(issue["number"], []) if e.get("outcome") in ENDED), key=lambda e: str(e.get("time")))
        if not ended:
            continue
        last, waiting = ended[-1], issue.get("waiting_on")
        if last["outcome"] in ("held", "failed") or last.get("verdict") == "NEEDS_DECISION" or waiting == "team":
            sections[NEEDS].append(row(issue, last, now))
        elif last.get("verdict") == "NEEDS_HARDWARE_TEST":
            sections[HARDWARE].append(row(issue, last, now))
        elif waiting == "reporter":
            sections[REPORTERS].append(row(issue, last, now))
        today += [(e, issue) for e in ended if e["outcome"] == "done" and e.get("posted") and str(e.get("time"))[:10] == f"{now:%Y-%m-%d}"]
    today.sort(key=lambda pair: str(pair[0]["time"]), reverse=True)
    sections[TODAY] = [row(issue, entry, now) for entry, issue in today]
    text = f"# Support\n\n_Bot-MArley's answers on [{pr.ORG}/{REPO}]({URL}): what waits on whom. Ages count from when an issue was opened._\n"
    for name, rows in sections.items():
        text += f"\n## {name}\n\n" + ("\n".join(rows) if rows else "_None._") + "\n"
    return text


def row(issue, entry, now):
    """One issue's line: its link, the verdict, its age, the entry's summary and the fix it follows; a held one with the draft and the
    check's reason."""
    number = issue["number"]
    title = re.sub(r"\[", "(", re.sub(r"\]", ")", line(issue.get("title")))) or NO_TITLE
    word = ", ".join(filter(None, (entry["outcome"] if entry["outcome"] in ("held", "failed") else None,
                                   entry.get("verdict") if entry.get("verdict") in VERDICTS else None))) or "-"
    text = f"- [support#{number} {title}]({URL}/{number}) · {word} · {age(issue, now)} · {line(entry.get('summary')) or '-'}"
    if fix := issue.get("fix"):
        text += f" · fix {support_status.fix_line(fix)}"
    return text + "\n\n" + textwrap.indent(details(entry), "  ") if entry["outcome"] == "held" else text


def details(entry):
    first = entry.get("first_reply")
    before = f"**Before the revision:**\n\n{shown(first)}\n\n" if isinstance(first, str) and first.strip() else ""
    return (f"<details><summary>The held draft</summary>\n\n{shown(entry.get('draft'))}\n\n{before}"
            f"**Why it was held:** {line(entry.get('check_reason')) or '-'}\n\n</details>\n")


def shown(draft):
    """A draft as it can be shown inside details."""
    if not isinstance(draft, str) or not draft.strip():
        return NO_DRAFT
    try:
        return clean(draft, ()).replace("<", "&lt;")
    except Refused:
        return HIDDEN_DRAFT


def line(value):
    """A text an issue or a model wrote, as one clean line that can open no tag; empty when it can't be shown."""
    return short(value).replace("<", "&lt;") if isinstance(value, str) else ""


def age(issue, now):
    days = (now - pr.parse_time(issue["created_at"])).days
    return "today" if days < 1 else "1 day" if days == 1 else f"{days} days"


if __name__ == "__main__":
    sys.exit(main())
