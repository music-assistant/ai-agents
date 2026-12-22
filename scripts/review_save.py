#!/usr/bin/env python3
"""Save a shadow review: what review.yml's review job handed over, checked again, as one file in shadow/ on gpt-results.
Runs no model and posts nothing. A run always leaves a file: what didn't run is "no-run".

The file is shadow/{repo}-{pr}-{head}-{request_id}.json. It holds each leg's and the judge's result, which letter was which
leg, the mode and the limits gather chose, when the run started, the seconds of each part of the run and the run's ID, and the judge's memory
candidates as entry files, which nothing in stage 3a proposes.

Environment:
  REPO, PR, REQUEST_ID, ATTEMPT, REQUEST   the dispatch's inputs
  ANSWER         the downloaded artifact's folder, or empty when there is none
  STARTED, FOLDERS, REMOVED, LEGS_DONE, JUDGE_START, JUDGE_DONE   when the review job's parts began or ended, in epoch seconds
  STATE_TOKEN    the workflow's token, which can write this repo's contents
  GITHUB_REPOSITORY, GITHUB_RUN_ID
"""
import base64
import json
import os
import re
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

# With -I a script doesn't find the modules beside it
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True
import respond_gather as rg  # noqa: E402
import responses  # noqa: E402
import review_judge  # noqa: E402
from poll_replies import ORG, api  # noqa: E402
from review_answer import judge_errors, without_bad_placement, without_bad_triage  # noqa: E402

REASON = re.compile(r"[a-z]{1,20}(-[a-z]{1,20}){0,2}")
from review_gather import ACTIONS  # noqa: E402
from sandbox_run import roles_of  # noqa: E402

BRANCH = "gpt-results"
MAX_FILE = 1_000_000  # bytes; the review job copies nothing larger
FILES = ("gathered.json", "letters.json", "claude.json", "grok.json", "sage.json", "judge.json", "writer.json")
TIMES = ("STARTED", "FOLDERS", "REMOVED", "LEGS_DONE", "JUDGE_START", "JUDGE_DONE")
HEAD = re.compile(r"[0-9a-f]{40}")
AT = re.compile(r"[1-9][0-9]{0,11}")
COMMENT = re.compile(r"(issue|review|pullreview)-([1-9][0-9]*)")
# Where GitHub links each kind of comment, as propose_memory.KINDS reads it back
ANCHORS = {"issue": "issuecomment-", "review": "discussion_r", "pullreview": "pullrequestreview-"}


def shadow(request, files, times, run_id, today, now):
    """The shadow file's object, from the artifact's files ({name: value}, empty when there was no artifact)."""
    gathered = files.get("gathered.json")
    gathered = gathered if isinstance(gathered, dict) else {}
    head = gathered.get("head")
    raw = {leg: files.get(f"{leg}.json") for leg in review_judge.LEGS}
    # What gather handed over instead of the sandbox: results reused from an earlier run, and legs forced out
    raw = review_judge.with_handed_over(raw, gathered)
    legs = {leg: leg_result(leg, raw[leg]) for leg in review_judge.LEGS}
    # Ruling S12: Sage ran without its standards
    if not review_judge.sage_standards(gathered) and legs["sage"]["status"] not in ("no-run", "forced-out"):
        legs["sage"] = {"status": "failed", "error": "no standards", "seconds": legs["sage"]["seconds"], "credits": legs["sage"]["credits"]}
    letters = review_judge.letters_of(request["request_id"])
    judge = judge_result(files, gathered, raw, letters)
    candidates = [{"entry": memory_entry(candidate, request["repo"], request["pr"], today), "reason": candidate["reason"]}
                  for candidate in judge["answer"]["memory_candidates"]] if judge["status"] == "ok" else []
    return {"repo": request["repo"], "pr": request["pr"], "head": head if isinstance(head, str) and HEAD.fullmatch(head) else request["head_sha"],
            "request_id": request["request_id"], "attempt": request["attempt"], "action": request["action"], "run_id": run_id,
            "mode": gathered.get("mode"), "mode_reason": gathered.get("reason"), "lines": gathered.get("lines"), "limits": gathered.get("limits"),
            "started_at": int(times["STARTED"]) if AT.fullmatch(times["STARTED"] or "") else None,
            "seconds": seconds({name: times[name] for name in TIMES}, now), "letters": letters, "legs": legs, "judge": judge,
            "memory_candidates": candidates}


def leg_result(leg, raw):
    """A leg's result as the shadow keeps it, with an ok answer checked again."""
    if raw is None:
        return {"status": "no-run"}
    raw = raw if isinstance(raw, dict) else {}
    status = review_judge.status_of(leg, raw)
    return {"status": status} if status == "forced-out" else kept(raw, status)


def judge_result(files, gathered, raw_legs, letters):
    """The judge's result as the shadow keeps it, with an ok answer checked again against what gather kept of the conversation
    and the shared memory."""
    raw = files.get("judge.json")
    if raw is None:
        return {"status": "no-run"}
    raw = raw if isinstance(raw, dict) else {}
    status = raw.get("status") if raw.get("status") in review_judge.STATUSES else "crash"
    if status == "ok" and judge_wrong(raw.get("answer"), files.get("letters.json"), gathered, raw_legs, letters):
        status = "bad-shape"
    if status == "ok":
        raw = {**raw, "answer": without_bad_triage(raw["answer"])}  # Ruling R18: a wrong triage is dropped, the review goes on
        # So is a wrong placement, and one of a PR that adds no provider
        answer = without_bad_placement(raw["answer"])
        if not gathered.get("new_provider"):
            answer = {key: value for key, value in answer.items() if key != "placement"}
        raw = {**raw, "answer": answer}
    return kept(raw, status)


def judge_wrong(answer, handed, gathered, raw_legs, letters):
    """Whether the judge's answer has errors; also when what it was checked with isn't all there."""
    names = gathered.get("rule_names")
    if handed != letters or not (isinstance(names, list) and all(isinstance(name, str) for name in names)):
        return True
    try:
        # Only IDs a link can be built from
        comments = {name: role for name, role in roles_of(gathered.get("comments")).items() if COMMENT.fullmatch(name)}
    except ValueError:
        return True
    ids = review_judge.finding_ids(raw_legs, letters, review_judge.sage_standards(gathered))
    return bool(judge_errors(answer, ids, comments, set(names)))


def kept(raw, status):
    """What of a result is kept: its status, its numbers, its answer only when ok, of a crash only its error's name, and of an exit
    only the sandbox's word for why."""
    result = {"status": status, "seconds": number(raw.get("seconds")), "credits": number(raw.get("credits"))}
    if status == "ok":
        result["answer"] = raw["answer"]
    if status == "crash":
        error = raw.get("error")
        result["error"] = error if isinstance(error, str) and error.isascii() and error.isidentifier() and len(error) <= 30 else None
    if status == "exit":
        reason = raw.get("reason")
        result["reason"] = reason if isinstance(reason, str) and REASON.fullmatch(reason) else None
    return result


def number(value):
    return value if type(value) in (int, float) and 0 <= value < 1e6 else None


def seconds(times, now):
    """How long each part of the run took; None where a time is missing. The checks run until the save job starts."""
    at = {name: int(value) if AT.fullmatch(value or "") else None for name, value in times.items()}

    def between(start, end):
        return at[end] - at[start] if at[start] and at[end] else None

    return {"setup": between("STARTED", "FOLDERS"), "gather": between("FOLDERS", "REMOVED"), "legs": between("REMOVED", "LEGS_DONE"),
            "judge": between("JUDGE_START", "JUDGE_DONE"), "checks": now - at["JUDGE_DONE"] if at["JUDGE_DONE"] else None}


def memory_entry(candidate, repo, pr, today):
    """A memory candidate as an entry file of memory/skill/SKILL.md's format, citing its comment's link."""
    kind, number = COMMENT.fullmatch(candidate["comment"]).groups()
    citation = f"https://github.com/{ORG}/{repo}/pull/{pr}#{ANCHORS[kind]}{number}"
    return (f"---\nname: {candidate['name']}\ndescription: {candidate['description']}\nscope: [{repo}]\nstrength: {candidate['strength']}\n"
            f"source: captured\ncitation: {citation}\nadded: {today}\n---\n{candidate['body'].strip()}\n\n**Why:** {candidate['why'].strip()}\n")


def files_of(folder):
    """The artifact's files, each as its JSON value; {} for one that can't be read."""
    found = {}
    for name in FILES if folder else ():
        path = Path(folder) / name
        if not path.is_file():
            continue
        try:
            found[name] = json.loads(path.read_bytes() if path.stat().st_size <= MAX_FILE else b"")
        except (OSError, ValueError, RecursionError):
            found[name] = {}
    return found


def save(triage, path, value, token):
    """PUT the file on gpt-results, replacing one that is there; after a conflict read again, responses.TRIES tries in all."""
    content = base64.b64encode(json.dumps(value, indent=1, allow_nan=False).encode()).decode()
    for attempt in range(1, responses.TRIES + 1):
        there = api("GET", f"repos/{triage}/contents/{path}?ref={BRANCH}", token)
        body = {"message": f"Shadow review {path.removeprefix('shadow/').removesuffix('.json')}", "branch": BRANCH, "content": content,
                **({"sha": there["sha"]} if there else {})}
        try:
            if api("PUT", f"repos/{triage}/contents/{path}", token, body) is None:
                raise RuntimeError(f"saving {path}: GitHub answered 404")
            return
        except RuntimeError as err:
            if getattr(err.__cause__, "code", None) not in (409, 422) or attempt == responses.TRIES:
                raise
            responses.wait()


def main():
    try:
        env = os.environ
        request = rg.load_request(env, actions=ACTIONS, last=False)
        run_id = int(env["GITHUB_RUN_ID"])
        value = shadow(request, files_of(env["ANSWER"]), env, run_id, datetime.now(timezone.utc).date().isoformat(), int(time.time()))
        path = f"shadow/{request['repo']}-{request['pr']}-{value['head']}-{request['request_id']}.json"
        save(env["GITHUB_REPOSITORY"], path, value, env["STATE_TOKEN"])
    except Exception as err:
        # Its own words may hold what the models wrote
        print(f"saving failed: {type(err).__name__} {getattr(err.__cause__, 'code', '')}".rstrip())
        return 1
    # Fixed words: the path is of checked names, and the statuses are the known ones
    print(f"saved {path}")
    for name, result in (*value["legs"].items(), ("judge", value["judge"])):
        print(f"{name}: {result['status']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
