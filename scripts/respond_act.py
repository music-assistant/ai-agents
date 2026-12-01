#!/usr/bin/env python3
"""Check what the writer answered to a reply or recheck, post it and save the request's entry. No model runs here.

Everything in result.json and gathered.json can be what a comment asked a model for. People, roles, threads and the bot's
own comments are read from GitHub.

Environment:
  REPO, PR, REQUEST_ID, ATTEMPT, LAST, REQUEST   the dispatch's inputs
  ONLY_DRAFT          "true" for a dry run: save a draft, and post, react and start nothing; or "false"
  GATHERED, RESULT    the two files of the write job, which may be missing
  BOT_TOKEN           Bot-MArley's token, to read and post
  STATE_TOKEN         token with contents:write and actions:write on this repo
  GITHUB_REPOSITORY   this repo (music-assistant/pr-triage)
  ALARM_WEBHOOK_URL   Discord webhook (optional)
"""
import base64
import json
import math
import os
import re
import sys
from pathlib import Path

# With -I a script doesn't find the modules beside it
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True
import poll_replies as pr  # noqa: E402
import responses  # noqa: E402
from clean_text import Refused, _plain, clean, with_mentions  # noqa: E402
from requests_state import pr_of  # noqa: E402
from respond_answer import answer_errors, comment_id  # noqa: E402
from respond_gather import FINISHED, again, answered, api, by_bot, lists, load_request, load_talk, login_of, real_comments  # noqa: E402

# The one of post-review.sh
NOTE = "> [!NOTE]\n> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers."
STATUSES = ("ok", "timeout", "exit", "no-json", "bad-shape")
CRITICAL = "[CRITICAL]"
REMOVED = "(removed)"
MAX_LINE = 300  # characters of a summary, or of a point
MAX_POINTS = 20
MAX_FILE = 1_000_000
WRITER_FAILED = "the writer failed twice"
WAIVER_REFUSED = "a waiver was refused, and its answer not posted"
TEXT_REFUSED = "an answer was refused and not posted ({word})"
NOT_POSTED = "an answer couldn't be posted"


def act(request, gathered, result, dry_run, tokens):
    """Post what may be posted and save the entry. Returns the outcome: done, failed, incomplete or moved.

    Raises RuntimeError when something can't be read, saved or posted. The entry then says `posting` or wasn't saved, and a
    second run posts only what isn't there."""
    bot, state, triage = tokens["bot"], tokens["state"], os.environ["GITHUB_REPOSITORY"]
    repo, number, rid = request["repo"], request["pr"], request["request_id"]
    told = set()

    def save(entry):
        responses.save(api, triage, repo, number, entry, state, folder="drafts" if dry_run else "responses")

    def end(outcome, **more):
        entry.update(outcome=outcome, **more, time=now())
        save(entry)
        if outcome not in FINISHED and not dry_run:
            start_poller(triage, state)
        return outcome

    def tell(reason):
        """Discord hears of a reason once a run, with the PR's address and nothing else."""
        if reason not in told:
            told.add(reason)
            pr.notify(f"Bot-MArley: {reason}: https://github.com/{pr.ORG}/{repo}/pull/{number}")

    def post(write, *args):
        """Post something, once: whether it landed can't be told from here."""
        try:
            return write(*args)
        except Exception:
            tell(NOT_POSTED)
            raise

    def muted():
        return is_muted(pr_of(request), triage, state)

    # What the request is about, as GitHub has it
    log = responses.read(api, triage, repo, number, state)
    comments = real_comments(request, bot)
    for comment in comments:
        comment["gone"] = comment["gone"] or comment_id(comment) in answered(log)
    entry = {"request_id": rid, "attempt": request["attempt"], "time": now(), "action": request["action"], "requested_by": request["requested_by"],
             "head_sha": request["head_sha"], "comments": [comment_id(c) for c in comments], "writer": None,
             "credits": number_of(result, "credits"), "outcome": "posting", "summary": "", "still_open": [], "posted": []}
    if dry_run:
        entry.update(seconds=number_of(result, "seconds"), draft=[], waivers=[])
    live = [c for c in comments if not c["gone"]]
    if not live:
        own = responses.find(log, rid)
        if own and own.get("outcome") in FINISHED and not dry_run:
            save({**own, "attempt": request["attempt"], "writer": None})
            return own["outcome"]
        return end("done")

    # What stops it, whatever the writer said
    talk = load_talk(request, bot)
    pull, author = talk["pull"], login_of(talk["pull"]["user"])
    head = gathered_head(gathered, request, pull, bot)
    entry["head_sha"] = head or request["head_sha"]
    if pull["state"] != "open" or muted():
        return end("done")
    if request["action"] == "recheck" and entry["head_sha"] != pull["head"]["sha"]:
        return end("moved")

    writer, answer = read_result(result, {**request, "comments": comments}) if head else ("exit", None)
    entry["writer"] = writer
    if writer != "ok":
        if dry_run:
            return end("failed")
        if not request["last"]:
            return end("incomplete")
        save(entry)
        if muted():
            return end("done", writer=None)
        # An earlier run may have answered, and saying it couldn't below that would be wrong
        there = all_posted(rid, talk)
        if not there:
            last = last_comment(request, comments, talk) or live[-1]
            post(pr.answer, bot, repo, number, pr.asked_in(request, last), last["kind"], pr.LOST_LINE, "failed")
        tell(WRITER_FAILED)
        return end("failed", posted=there)

    # What may be posted
    team, leads = lists(triage, state)
    people = mentions(talk, live, team)
    parts, waived = [], []

    def add(part, thread, to, text, logins, waivers=()):
        refused = None
        if not all(may_waive(w, comments, talk, author, team, leads) for w in waivers):
            refused = "waiver"
        elif text is not None:
            try:
                text = with_mentions(clean(text, people), logins)
            except Refused as err:
                refused = str(err)
        parts.append({"part": part, "thread": thread, "to": to, "text": None if refused else text, "refused": refused})
        for w in () if refused else waivers:
            by = next(c["by"] for c in comments if comment_id(c) == w["comment"])
            waived.append(f"Waived by @{by} ({w['comment']}): {short(w['point'])}")

    authors = [] if pr.is_bot(pull["user"]) else [author]
    for item in answer["answers"]:
        to = [c for c in live if comment_id(c) in item["to"]]
        if to:
            add(f"thread-{to[0]['thread']}" if to[0]["thread"] else "conversation", to[0]["thread"], [comment_id(c) for c in to], item["text"],
                [c["by"] for c in to if not c["bot"]] + authors, [w for w in answer["waivers"] if w["comment"] in item["to"]])
    if request["action"] == "recheck":
        mine = [c for c in live if c["by"].lower() == request["requested_by"].lower()]
        add("recheck", None, [comment_id(c) for c in mine], answer["recheck"], [c["by"] for c in mine if not c["bot"]] + authors)
    said = {"summary": short(answer["summary"]), "still_open": waived + [short(p) for p in answer["still_open"] if p.strip()][:MAX_POINTS]}
    if dry_run:
        return end("done", draft=parts, waivers=waived, **said)

    save(entry)
    for part in parts:
        if part["refused"]:
            tell(WAIVER_REFUSED if part["refused"] == "waiver" else TEXT_REFUSED.format(word=part["refused"]))
    posted = []
    for part in parts:
        if part["text"] is None:
            continue
        if link := posted_before(part, rid, talk):
            posted.append(link)
            continue
        if muted():
            return end("done", writer=None, posted=posted, **said)
        body = f"{NOTE}\n\n{part['text']}\n\n{pr.marker(rid, head, part['part'])}"
        posted.append(post(write, repo, number, part["thread"], body, bot))
    return end("done", posted=posted, **said)


def now():
    return pr.clock().strftime("%Y-%m-%dT%H:%M:%SZ")


def number_of(result, key):
    """A number of the result, or None for anything that can't be one."""
    value = result.get(key) if isinstance(result, dict) else None
    return float(value) if type(value) in (int, float) and 0 <= value < 1e15 and math.isfinite(value) else None


def is_muted(key, triage, token):
    meta = api("GET", f"repos/{triage}/contents/{pr.STATE_PATH}?ref={pr.STATE_BRANCH}", token)
    if meta is None:
        raise RuntimeError("the list of muted PRs can't be found")
    return key in json.loads(base64.b64decode(meta["content"]))["muted"]


def start_poller(triage, token):
    try:
        if pr.api("POST", f"repos/{triage}/actions/workflows/reply-poller.yml/dispatches", token, {"ref": "main"}) is None:
            pr.log("warning: the poller wasn't found")
    except RuntimeError:
        pr.log("warning: the poller couldn't be started; its schedule follows")


def gathered_head(gathered, request, pull, token):
    """The head the answer was written for, if it's one of the PR's, or else None."""
    head = gathered.get("head") if isinstance(gathered, dict) else None
    if head in (pull["head"]["sha"], request["head_sha"]):
        return head
    path = f"repos/{pr.ORG}/{request['repo']}/pulls/{request['pr']}/commits"
    return head if head in [c["sha"] for c in again(lambda: list(pr.paged(path, token)))] else None


def read_result(result, request):
    """The writer's status, and its answer when that is ok."""
    status = result.get("status") if isinstance(result, dict) else None
    if status not in STATUSES:
        return "exit", None
    if status != "ok":
        return status, None
    answer = result.get("answer")
    return ("bad-shape", None) if answer_errors(answer, request) else ("ok", answer)


def mentions(talk, live, team):
    """The logins a text may mention: the author, who wrote on the PR, and the Team; never a bot."""
    users = [talk["pull"]["user"], *[item.get("user") for kind in ("issue", "review", "reviews") for item in talk[kind]]]
    return {user["login"] for user in users if not pr.is_bot(user)} | {c["by"] for c in live if not c["bot"]} | team


def may_waive(waiver, comments, talk, author, team, leads):
    """Whether the comment is by someone who may waive a point, and the point isn't a critical."""
    comment = next(c for c in comments if comment_id(c) == waiver["comment"])
    if comment["gone"] or pr.role_of(comment["by"], author, team, leads) not in ("lead", "maintainer"):
        return False
    inline = {item["id"]: item for item in talk["review"] if by_bot(item)}
    if waiver["point_comment"] is None:
        reviews = [r for r in talk["reviews"] if by_bot(r) and r.get("submitted_at")]
        return not any(CRITICAL in (item.get("body") or "") for item in [*reviews, *inline.values()])
    point = inline.get(waiver["point_comment"])
    first = point and inline.get(point.get("in_reply_to_id") or point["id"])
    return bool(first) and not any(CRITICAL in (item.get("body") or "").strip().split("\n", 1)[0] for item in (point, first))


def short(text):
    """A text of the model as one short clean line. What can't be cleaned, and what may read as a waiver, is removed."""
    line = " ".join(text.split())
    if not line:
        return ""
    try:
        whole = clean(line, set())
        line = clean(whole[:MAX_LINE], set()) if len(whole) > MAX_LINE else whole
    except Refused:
        return REMOVED
    # Waivers are told by act alone, after its checks: the hourly run goes by what it reads here
    if any("waiv" in re.sub(r"[\W_]", "", _plain(form)).lower() for form in (text, whole, line)):
        return REMOVED
    return line


def last_comment(request, comments, talk):
    """The request's last comment, also when it's gone: the router looks for the fixed line there. None if it's in a thread that can't be found."""
    asked, last = request["comments"][-1], comments[-1]
    firsts = [item["id"] for item in talk["review"] if not item.get("in_reply_to_id")]
    thread = last["thread"] or (asked["thread"] if asked["thread"] in firsts and type(asked["thread"]) is int else None)
    return {**last, "by": asked["by"], "thread": thread} if thread or last["kind"] == "issue" else None


def all_posted(rid, talk):
    """The links of the bot's posts for a request: of every part, in that part's place."""
    threads = dict.fromkeys(item["in_reply_to_id"] for item in talk["review"] if item.get("in_reply_to_id"))
    parts = [("conversation", None), ("recheck", None), *[(f"thread-{thread}", thread) for thread in threads]]
    links = [posted_before({"part": part, "thread": thread}, rid, talk) for part, thread in parts]
    return [link for link in links if link]


def posted_before(part, rid, talk):
    """The link of the bot's earlier post of this part, for whatever head. Only where it would go now, and only by its last line."""
    last = re.compile(rf"<!-- marley {re.escape(rid)} (?:[0-9a-f]{{40}}|-) {re.escape(part['part'])} -->")
    there = [item for item in talk["review"] if item.get("in_reply_to_id") == part["thread"]] if part["thread"] else talk["issue"]
    for item in there:
        text = (item.get("body") or "").replace("\r\n", "\n").strip()
        if by_bot(item) and text.startswith(NOTE + "\n") and last.fullmatch(text.rsplit("\n", 1)[-1]):
            return item["html_url"]
    return None


def write(repo, number, thread, body, token):
    """Post one answer, and return its link."""
    base = f"repos/{pr.ORG}/{repo}"
    path = f"{base}/pulls/{number}/comments/{thread}/replies" if thread else f"{base}/issues/{number}/comments"
    made = pr.api("POST", path, token, {"body": body})
    if made is None:
        raise RuntimeError("there is nothing to answer there")
    return made["html_url"]


def load(path):
    """A JSON file's value, or None when it's missing, broken or too large."""
    try:
        path = Path(path)
        return json.loads(path.read_bytes()) if path.stat().st_size <= MAX_FILE else None
    except (OSError, ValueError, RecursionError):
        return None


def main():
    try:
        env = os.environ
        request = load_request(env)
        if env["ONLY_DRAFT"] not in ("true", "false"):
            raise RuntimeError("ONLY_DRAFT is neither true nor false")
        print(act(request, load(env["GATHERED"]), load(env["RESULT"]), env["ONLY_DRAFT"] == "true",
                  {"bot": env["BOT_TOKEN"], "state": env["STATE_TOKEN"]}))
    except Exception as err:
        # Its own words may hold what the model wrote
        print(f"act failed: {type(err).__name__} {getattr(err.__cause__, 'code', '')}".rstrip())
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
