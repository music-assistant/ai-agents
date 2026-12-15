#!/usr/bin/env python3
"""The review results on gpt-results: their file names, their shape, which of an earlier head's are reused, and how they are read and saved.

results/{repo}-{pr}-{head}{suffix}.json, one file per part. Grok's and Sage's keep the names and shape gpt-review.yml leaves
(status ok or failed, model, head_sha, findings), so post_checked.py reads both the same way.
"""
import base64
import json
import sys
import time
from pathlib import Path

# With -I a script doesn't find the modules beside it
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True
from poll_replies import api  # noqa: E402
from review_answer import claude_errors, leg_errors  # noqa: E402

BRANCH = "gpt-results"
TRIES = 5
LEGS_SUFFIX = {"grok": "", "sage": "-sage", "claude": "-claude", "judge": "-judge", "posted": "-posted"}
CLAUDE_KEYS = ("findings", "earlier", "blast_radius", "unread", "summary")


def result_path(repo, pr, head, part):
    return f"results/{repo}-{pr}-{head}{LEGS_SUFFIX[part]}.json"


def to_saved(part, result, head, model, request_id, gathered=None):
    """A review job's result for a part as its file: a part that isn't ok is "failed" with the job's status as its error. With
    gathered, it also keeps the review's mode, the lines it read and what code_map.py recorded, to compare runs by."""
    ok = result.get("status") == "ok"
    answer = result.get("answer") if ok else None
    saved = {"status": "ok" if ok else "failed", "model": model, "head_sha": head}
    if not ok:
        saved["error"] = result.get("status")
    if part == "judge":
        saved["answer"] = answer
    elif part == "claude":
        saved.update({key: answer[key] for key in CLAUDE_KEYS if key in answer} if ok else {"findings": []})
    else:
        saved["findings"] = answer if ok else []
    saved.update(request_id=request_id, seconds=result.get("seconds"), credits=result.get("credits"))
    if "tools" in result:
        saved["tools"] = result["tools"]
    if gathered is not None:
        saved.update(mode=gathered.get("mode"), lines=gathered.get("lines"), code_map=gathered.get("code_map"))
    return saved


def reusable(saved, part, head, request):
    """An earlier ok result of this head as a leg result, its answer in the shape a fresh one has, or None. A review_again reuses only its own request's results."""
    if not (isinstance(saved, dict) and saved.get("status") == "ok" and saved.get("head_sha") == head and part in ("grok", "sage", "claude")):
        return None
    if request.get("action") == "review_again" and saved.get("request_id") != request.get("request_id"):
        return None
    if part == "claude":
        answer = {key: saved.get(key) for key in CLAUDE_KEYS}
        wrong = claude_errors(answer)
    else:
        answer = saved.get("findings")
        wrong = leg_errors(answer, part)
    if wrong:
        return None
    return {"status": "ok", "seconds": 0, "credits": 0, "answer": answer, "reused": True}


def read(triage, path, token):
    """The file's JSON value, or None when there is no such file."""
    there = api("GET", f"repos/{triage}/contents/{path}?ref={BRANCH}", token)
    return json.loads(base64.b64decode(there["content"])) if there else None


def save(triage, path, value, token, *, once=False):
    """PUT the file on gpt-results; after a conflict read again, five tries in all. With once, an existing file is left as it is: False."""
    content = base64.b64encode(json.dumps(value, indent=1, allow_nan=False).encode()).decode()
    for attempt in range(1, TRIES + 1):
        there = api("GET", f"repos/{triage}/contents/{path}?ref={BRANCH}", token)
        if there and once:
            return False
        body = {"message": f"Review result {path.removeprefix('results/').removesuffix('.json')}", "branch": BRANCH, "content": content,
                **({"sha": there["sha"]} if there else {})}
        try:
            if api("PUT", f"repos/{triage}/contents/{path}", token, body) is None:
                raise RuntimeError(f"saving {path}: GitHub answered 404")
            return True
        except RuntimeError as err:
            if getattr(err.__cause__, "code", None) not in (409, 422) or attempt == TRIES:
                raise
            time.sleep(attempt * 2)
