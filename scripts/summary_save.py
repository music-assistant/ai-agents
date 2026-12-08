#!/usr/bin/env python3
"""Save the summary writer's lines on reporters' replies to summaries.json on dashboard-shadow. Runs no model and posts nothing.

Each line is judged on its own: it must be for a reply of the request and the first good one for it, and still a right line
after clean_text has cleaned it. The others are dropped, and each reply of the request left without a line has one more try counted,
all of them when there is no result; dashboard_build sends a reply MAX_TRIES times at most. Entries older than 30 days go whenever
the file is written. The file is {comment ID: {"line", "at"} or {"tries", "at"}}; dashboard_build reads it.

Environment:
  REPLIES            the build's replies artifact folder: replies.json, the request
  ANSWER             the summarise job's artifact folder: result.json, which may be missing, as may the folder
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
MAX_TRIES = 3  # times a reply is sent to the writer without getting a line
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
    return {key: entry for key, entry in found.items() if isinstance(entry, dict) and isinstance(entry.get("at"), str)
            and (isinstance(entry.get("line"), str) or type(entry.get("tries")) is int)}, sha


def requested(request):
    """The reply IDs of the request, or none when it isn't the build's."""
    if isinstance(request, list) and all(isinstance(reply, dict) and type(reply.get("id")) is int for reply in request):
        return [reply["id"] for reply in request]
    return []


def kept(result, request):
    """{str(reply id): line} of the lines that may be saved, the first good one of each reply."""
    if not requested(request):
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


def merged(saved, lines, missed, now):
    """The saved entries with these lines added and a try more for the missed replies that have no line, without those older than
    DAYS or with a time that can't be read."""
    tries = {key: {"tries": saved.get(key, {}).get("tries", 0) + 1, "at": now.isoformat()} for key in missed if not saved.get(key, {}).get("line")}
    entries = {**saved, **tries, **{key: {"line": line, "at": now.isoformat()} for key, line in lines.items()}}
    return {key: entry for key, entry in entries.items() if (at := dashboard.when(entry["at"])) and now - at <= timedelta(days=DAYS)}


def load(path):
    """A JSON file's value, or None when it's missing, broken or too large."""
    try:
        return json.loads(path.read_bytes()) if path.stat().st_size <= MAX_FILE else None
    except (OSError, ValueError, RecursionError):
        return None


def main():
    triage, token = os.environ["GITHUB_REPOSITORY"], os.environ["STATE_TOKEN"]
    result, request = load(Path(os.environ["ANSWER"]) / "result.json"), load(Path(os.environ["REPLIES"]) / "replies.json")
    status = result.get("status") if isinstance(result, dict) else None
    log(f"writer: {status if status in STATUSES else 'no result'}")
    lines = kept(result, request)
    missed = {str(n) for n in requested(request)} - set(lines)
    log(f"kept {len(lines)} of {len(request) if isinstance(request, list) else 0} summaries, counted a try for {len(missed)} replies")
    if not lines and not missed:
        return 0
    saved, sha = read(triage, token)
    now = pr.clock()
    text = json.dumps(merged(saved, lines, missed, now), indent=1, ensure_ascii=False)
    needs_triage.write_text(triage, token, BRANCH, PATH, text, sha, f"Reply summaries {now:%Y-%m-%d %H:%M} UTC")
    return 0


if __name__ == "__main__":
    sys.exit(main())
