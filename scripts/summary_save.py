#!/usr/bin/env python3
"""Save the summary writer's lines on reporters' replies to summaries.json on dashboard-shadow. Runs no model and posts nothing.

Each line is judged on its own: it must be for a reply of the request and the first good one for it, and still a right line
after clean_text has cleaned it. The others are dropped. Entries older than 30 days go whenever the file is written, and
nothing is written when no line is kept. The file is {comment ID: {"line", "at"}}; dashboard_build reads it.

Environment:
  ANSWER             the summarise job's artifact folder: replies.json, the request, and result.json, which may be missing
  STATE_TOKEN        the workflow's token, which can write this repo's contents
  GITHUB_REPOSITORY  this repo (music-assistant/pr-triage)
"""
import json
import os
import sys
from datetime import timedelta
from pathlib import Path

# With -I a script doesn't find the modules beside it
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True
import dashboard  # noqa: E402
import needs_triage  # noqa: E402
import poll_replies as pr  # noqa: E402
from clean_text import Refused, clean  # noqa: E402
from summary_answer import ERRORS, LINE, answer_errors, item_errors  # noqa: E402

BRANCH = "dashboard-shadow"
PATH = "summaries.json"
DAYS = 30
MAX_FILE = 1_000_000  # bytes; the summarise job copies nothing larger
STATUSES = ("ok", "timeout", "exit", "no-json", "bad-shape", "crash")


def log(msg):
    print(msg, flush=True)


def read(triage, token):
    """(summaries.json's entries, its sha). A missing file is ({}, None); one that can't be read, or an entry that isn't one, counts as none."""
    text, sha = needs_triage.read_text(triage, PATH, BRANCH, token)
    try:
        found = json.loads(text) if text else {}
    except (ValueError, RecursionError):
        found = {}
    if not isinstance(found, dict):
        return {}, sha
    return {key: entry for key, entry in found.items()
            if isinstance(entry, dict) and isinstance(entry.get("line"), str) and isinstance(entry.get("at"), str)}, sha


def kept(result, request):
    """{str(reply id): line} of the lines that may be saved, the first good one of each reply."""
    if not (isinstance(request, list) and all(isinstance(reply, dict) and type(reply.get("id")) is int for reply in request)):
        return {}
    answer = result.get("answer") if isinstance(result, dict) and result.get("status") == "ok" else None
    if set(answer_errors(answer, request)) & {ERRORS[0], ERRORS[1]}:
        return {}
    ids, lines = {reply["id"] for reply in request}, {}
    for item in answer["summaries"]:
        if item_errors(item, ids) or str(item["id"]) in lines:
            continue
        try:
            line = clean(item["line"], set(), limit=LINE)
        except Refused:
            continue
        # Cleaning may escape a sign and so lengthen the line
        if not item_errors({"id": item["id"], "line": line}, ids):
            lines[str(item["id"])] = line
    return lines


def merged(saved, lines, now):
    """The saved entries with these lines added, without those older than DAYS or with a time that can't be read."""
    entries = {**saved, **{key: {"line": line, "at": now.isoformat()} for key, line in lines.items()}}
    return {key: entry for key, entry in entries.items() if (at := dashboard.when(entry["at"])) and now - at <= timedelta(days=DAYS)}


def load(path):
    """A JSON file's value, or None when it's missing, broken or too large."""
    try:
        return json.loads(path.read_bytes()) if path.stat().st_size <= MAX_FILE else None
    except (OSError, ValueError, RecursionError):
        return None


def main():
    triage, token, folder = os.environ["GITHUB_REPOSITORY"], os.environ["STATE_TOKEN"], Path(os.environ["ANSWER"])
    result, request = load(folder / "result.json"), load(folder / "replies.json")
    status = result.get("status") if isinstance(result, dict) else None
    log(f"writer: {status if status in STATUSES else 'no result'}")
    lines = kept(result, request)
    log(f"kept {len(lines)} of {len(request) if isinstance(request, list) else 0} summaries")
    if not lines:
        return 0
    saved, sha = read(triage, token)
    now = pr.clock()
    text = json.dumps(merged(saved, lines, now), indent=1, ensure_ascii=False)
    needs_triage.write_text(triage, token, BRANCH, PATH, text, sha, f"Reply summaries {now:%Y-%m-%d %H:%M} UTC")
    return 0


if __name__ == "__main__":
    sys.exit(main())
