"""The log of answers per PR: responses/{repo}-{pr}.json on the responses branch of the triage repo.

Each request has a request_id and one entry; saving an entry again updates it. Entries without an ID
(the hosted routines' own, appended by record-response.yml) are never merged. The functions take the
GitHub API function (poll_replies.api, or the fake in tests) so this module imports nothing from the poller.
"""
import base64
import json
import random
import re
import time

BRANCH = "responses"
KEEP = 50  # entries kept per PR; record-response.yml keeps the same number
MAX_CHARS = 80000  # the file as written; the oldest entries go first, never the one being saved
TRIES = 10


def wait():
    """Wait after a save that conflicted, before the next try. Any two saves made on a branch at the same moment conflict, whatever their files."""
    time.sleep(random.uniform(2, 8))


def upsert(log, entry):
    """The log with the entry added, or replacing the one with the same request_id (keeping posted links, the first replay claim and
    what was published).

    Keeps the last 50 and under 80,000 characters, dropping the oldest; the entry itself always stays."""
    log = list(log)
    rid = entry.get("request_id")
    at = next((i for i, old in enumerate(log) if rid and old.get("request_id") == rid), None)
    if at is None:
        log.append(entry)
    else:
        posted = list(dict.fromkeys((log[at].get("posted") or []) + (entry.get("posted") or [])))
        entry = {**entry, "posted": posted} if posted else entry
        if "replay_run" in log[at]:
            entry = {**entry, "replay_run": log[at]["replay_run"]}
        if "publish" in log[at] and "publish" not in entry:
            entry = {**entry, "publish": log[at]["publish"]}
        log[at] = entry
    log = log[-KEEP:]
    while len(log) > 1 and len(json.dumps(log, indent=1)) > MAX_CHARS:
        del log[1 if log[0] is entry else 0]
    return log


def find(log, request_id):
    """The entry of a request, or None (also when there is no ID)."""
    return next((e for e in log if request_id and e.get("request_id") == request_id), None)


def waivers(entry):
    """The waivers an entry records: lines that begin with "Waived by @", in an entry whose outcome is done or failed."""
    lines = entry.get("still_open")
    if entry.get("outcome") not in ("done", "failed") or not isinstance(lines, list):
        return []
    return [line for line in lines if isinstance(line, str) and re.match(r"Waived by @\S+ \((issue|review)-\d+\): ", line)]


def _load(api, triage_repo, repo, pr, token, folder):
    """(log, sha) of the file; ([], None) only when GitHub says there is no such file. Anything unreadable raises RuntimeError."""
    path = f"repos/{triage_repo}/contents/{folder}/{repo}-{pr}.json"
    meta = api("GET", f"{path}?ref={BRANCH}", token)
    if meta is None:
        return [], None
    try:
        log = json.loads(base64.b64decode(meta["content"]))
    except (KeyError, TypeError, ValueError) as err:
        raise RuntimeError(f"{folder}/{repo}-{pr}.json can't be parsed: {err}") from err
    if not isinstance(log, list):
        raise RuntimeError(f"{folder}/{repo}-{pr}.json is not a list")
    return log, meta.get("sha")


def read(api, triage_repo, repo, pr, token, folder="responses"):
    """The entries of a PR, oldest first; [] when there is no file yet."""
    return _load(api, triage_repo, repo, pr, token, folder)[0]


def save(api, triage_repo, repo, pr, entry, token, folder="responses"):
    """Upsert and return the saved entry for this request ID. Retry a conflict, up to TRIES tries in all; anything else raises."""
    path = f"repos/{triage_repo}/contents/{folder}/{repo}-{pr}.json"
    for attempt in range(1, TRIES + 1):
        log, sha = _load(api, triage_repo, repo, pr, token, folder)
        updated = upsert(log, entry)
        body = {"message": f"Record response {repo}#{pr}", "branch": BRANCH,
                "content": base64.b64encode(json.dumps(updated, indent=1).encode()).decode()}
        if sha:
            body["sha"] = sha
        try:
            if api("PUT", path, token, body) is None:  # a 404: no such branch
                raise RuntimeError(f"saving {folder}/{repo}-{pr}.json: GitHub answered 404")
            return find(updated, entry.get("request_id"))
        except RuntimeError as err:
            code = getattr(err.__cause__, "code", None)
            # 409: the file changed under us. 422 without a sha: it was made after we read "not there".
            if not (code == 409 or (code == 422 and not sha)) or attempt == TRIES:
                raise
            wait()
