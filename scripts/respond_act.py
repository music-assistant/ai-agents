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
from clean_text import FENCE, Refused, clean, plain, with_mentions  # noqa: E402
from requests_state import pr_of  # noqa: E402
from respond_answer import answer_errors, comment_id  # noqa: E402
from respond_gather import FINISHED, again, answered, api, by_bot, load_request, load_talk, login_of, real_comments, root_of  # noqa: E402

NOTE = pr.WRITER_NOTE
STATUSES = ("ok", "timeout", "exit", "no-json", "bad-shape", "crash")
CRITICAL = "[critical]"
# A waiver, and one whose answer isn't known to be on the PR, which is no waiver to any reader
WAIVED, NOT_POSTED_YET = "Waived by ", "Not posted: "
RECORDED = re.compile(rf"(?:{WAIVED}|{NOT_POSTED_YET})(@\S+ \(((?:issue|review)-\d+)\): .*)")
MAX_LINE = 300  # characters of a summary, or of a point
MAX_POINTS = 20
MAX_QUOTE = 200  # characters of the bot's comment in a waiver's record
MAX_FILE = 1_000_000
WRITER_FAILED = "the writer failed twice"
NOT_ANSWERED = "the request couldn't be answered"  # the writer never ran
WAIVER_REFUSED = "a waiver was refused, and its answer not posted"
TEXT_REFUSED = "an answer was refused and not posted ({word})"
NOT_POSTED = "an answer couldn't be posted"


def act(request, gathered, result, dry_run, tokens):
    """Post what may be posted and save the entry. Returns the outcome: done, failed, incomplete or moved.

    Raises RuntimeError when something can't be read, saved or posted. The entry then says `posting` or wasn't saved, and a
    second run posts only what isn't there."""
    bot, state, triage = tokens["bot"], tokens["state"], os.environ["GITHUB_REPOSITORY"]
    repo, number, rid = request["repo"], request["pr"], request["request_id"]
    told = {}

    def save(entry):
        responses.save(api, triage, repo, number, entry, state, folder="drafts" if dry_run else "responses")

    def end(outcome, **more):
        entry.update(outcome=outcome, **more, time=now())
        save(entry)
        if outcome not in FINISHED and not dry_run:
            start_poller(triage, state)
        return outcome

    def tell(reason):
        """Discord hears of a reason once a run, with the PR's address and nothing else. False if it didn't take it."""
        if reason not in told:
            told[reason] = pr.notify(f"Bot-MArley: {reason}: https://github.com/{pr.ORG}/{repo}/pull/{number}")
        return told[reason]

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
    talk = load_talk(request, bot, whole=True)
    # What an earlier run posted is answered, and what it recorded of that stays
    own = {} if dry_run else responses.find(log, rid) or {}
    there = {} if dry_run else pr.posts_of(rid, talk["issue"], talk["review"])
    kept = entry["still_open"] = kept_waivers(own, request, comments, there)
    live = [c for c in comments if not c["gone"]]
    if not live:
        if own.get("outcome") in FINISHED:
            save({**own, "attempt": request["attempt"], "writer": None})
            return own["outcome"]
        return end("done")

    # What stops it, whatever the writer said
    pull, author = talk["pull"], login_of(talk["pull"]["user"])
    head = gathered_head(gathered, request, pull, bot)
    entry["head_sha"] = head or request["head_sha"]
    if pull["state"] != "open":
        if not dry_run and not muted():
            pr.tell_closed(bot, request, pull, lambda intro, url: pr.notify_list(intro, [url]))
        return end("done")
    if muted():
        return end("done")
    if request["action"] == "recheck" and entry["head_sha"] != pull["head"]["sha"]:
        return end("moved")

    # Without a result the writer never ran: gather or a check failed, which says nothing of the writer
    writer, answer = (None, None) if result is None else read_result(result, {**request, "comments": comments}) if head else ("exit", None)
    entry["writer"] = writer
    if writer != "ok":
        if dry_run:
            return end("failed")
        if not request["last"]:
            return end("incomplete")
        save(entry)
        if muted():
            return end("done", writer=None)
        # Saying it couldn't below the last comment's own answer would be wrong
        last = last_comment(request, comments, talk) or live[-1]
        if not {part_of(last), *(("recheck",) if last["kind"] == "issue" else ())} & set(there):
            post(pr.answer, bot, repo, number, pr.asked_in(request, last), last["kind"], pr.LOST_LINE, "failed")
        if not tell(WRITER_FAILED if writer else NOT_ANSWERED):
            # The line says a maintainer was told: the router's give-up tells them, and finds the line by its marker
            entry.update(posted=list(there.values()))
            save(entry)
            raise RuntimeError("Discord didn't take that the request failed")
        return end("failed", posted=list(there.values()))

    # What may be posted
    team, leads = again(pr.team_list, triage, state), again(pr.leads_list, triage, state)
    people = mentions(talk, live, request["requested_by"])
    parts, waived, refused_waivers = [], {}, []

    def add(part, thread, to, text, logins, waivers=()):
        refused, lines = None, []
        if part in there:
            text = None
        else:
            # A waiver stands only with the answer that tells of it
            lines = [waiver_line(w, comments, talk, author, team, leads) for w in waivers] if text is not None else []
            if None in lines:
                refused = "waiver"
            elif text is not None:
                try:
                    # The answer says what is recorded, so a waiver is never recorded silently
                    told = [clean(line, people) for line in dict.fromkeys(said for _, said in lines)]
                    text = "\n".join([with_mentions(clean(text, people), logins) + ("\n" if told else ""), *told])
                except Refused as err:
                    refused = str(err)
        parts.append({"part": part, "thread": thread, "to": to, "text": None if refused else text, "refused": refused})
        if refused:
            refused_waivers.extend(w["comment"] for w in waivers)
        else:
            waived[part] = [record for record, _ in lines]

    authors = [] if pr.is_bot(pull["user"]) else [author]
    for item in answer["answers"]:
        to = [c for c in live if comment_id(c) in item["to"]]
        if to:
            add(part_of(to[0]), to[0]["thread"], [comment_id(c) for c in to], item["text"],
                [c["by"] for c in to if not c["bot"]] + authors, [w for w in answer["waivers"] if w["comment"] in item["to"]])
    if request["action"] == "recheck":
        mine = [c for c in live if c["by"].lower() == request["requested_by"].lower()]
        add("recheck", None, [comment_id(c) for c in mine], answer["recheck"], [c["by"] for c in mine if not c["bot"]] + authors)
    every = list(dict.fromkeys(line for lines in waived.values() for line in lines))
    said = record(answer, parts, kept + every, refused_waivers)
    if dry_run:
        return end("done", draft=parts, waivers=every, **said)

    def so_far(done):
        """The waivers as they stand with only these parts on the PR: a run that dies must lose none, and claim none."""
        sure = list(dict.fromkeys(line for part in done for line in waived.get(part, [])))
        return kept + sure + [NOT_POSTED_YET + line.removeprefix(WAIVED) for line in every if line not in sure]

    entry["still_open"] = so_far([])
    save(entry)
    taken = [tell(WAIVER_REFUSED if word == "waiver" else TEXT_REFUSED.format(word=word)) for word in (part["refused"] for part in parts) if word]
    posted, done, error, off = [], [], None, False
    for part in parts:
        if part["part"] in there:
            posted.append(there[part["part"]])
        elif part["text"] is not None:
            body = f"{NOTE}\n\n{part['text']}\n\n{pr.marker(rid, head, part['part'])}"
            try:
                off = muted()
                if not off:
                    posted.append(post(write, repo, number, part["thread"], body, bot))
                    done.append(part["part"])
            except Exception as err:
                error = error or err  # the others can still be answered
            if off:
                landed = so_far(done)
                return end("done", writer=None, posted=posted, **{**said, "still_open": [line for line in said["still_open"] if not line.startswith(WAIVED) or line in landed]})
    if error or not all(taken):
        # Left `posting`: another run, or the router's give-up, tells what Discord didn't take
        entry.update(posted=posted, still_open=so_far(done))
        save(entry)
        raise error or RuntimeError("Discord didn't take what was refused")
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


def mentions(talk, live, requester):
    """The logins a text may mention: the author, the requester and who wrote on the PR; never a bot."""
    users = [talk["pull"]["user"], *[item.get("user") for kind in ("issue", "review", "reviews") for item in talk[kind]]]
    return {user["login"] for user in users if not pr.is_bot(user)} | {c["by"] for c in live if not c["bot"]} | {requester}


def waiver_line(waiver, comments, talk, author, team, leads):
    """What is recorded of a waiver and what its answer says of it, or None if it's by someone who may not waive, or may be of
    a critical. No word of it is the model's."""
    comment = next(c for c in comments if comment_id(c) == waiver["comment"])
    if comment["gone"] or comment["bot"] or pr.role_of(comment["by"], author, team, leads) not in ("lead", "maintainer") or only_command(comment, talk):
        return None
    name, inline = waiver["comment"], {item["id"]: item for item in talk["review"] if by_bot(item)}
    if waiver["point_comment"] is None:
        # Only from the conversation: a reply in a thread speaks of that thread's point
        if comment["kind"] != "issue":
            return None
        reviews = [r for r in talk["reviews"] if by_bot(r) and r.get("submitted_at")]
        if any(is_critical(item) for item in [*reviews, *inline.values()]):
            return None
        return (f"Waived by @{comment['by']} ({name}): a point without an inline comment; read {name}.",
                f"Recorded as waived by @{comment['by']}: a point without an inline comment.")
    point = inline.get(waiver["point_comment"])
    first = point and inline.get(root_of(point))
    # Only from a reply in the point's own thread
    if not first or comment["thread"] != first["id"] or is_critical(point) or is_critical(first):
        return None
    # The bot's own point, and not what someone made it say in a reply
    lines = (first.get("body") or "").strip().splitlines() or [""]
    quote = (short(lines[0], MAX_QUOTE) or "(removed)").replace('"', "'")
    return (f'Waived by @{comment["by"]} ({name}): comment {first["id"]}, "{quote}"',
            f'Recorded as waived by @{comment["by"]}: comment {first["id"]} ("{quote}")')


def only_command(comment, talk):
    """Whether a comment says nothing but commands to the bot, which waive nothing."""
    item = next((i for i in talk["review" if comment["kind"] == "review" else "issue"] if i["id"] == comment["id"]), None)
    return not re.search(r"\w", pr.COMMAND.sub("", ((item or {}).get("body") or "").replace("\r\n", "\n")))


def is_critical(item):
    return CRITICAL in plain(item.get("body") or "").casefold()


def kept_waivers(own, request, comments, there):
    """The waivers an earlier run recorded, of the answers that are on the PR."""
    lines = own["still_open"] if isinstance(own.get("still_open"), list) else []
    # The thread of a deleted inline comment can't be read; the marker in the one the request names proves it
    parts = {comment_id(c): part_of(c) if c["thread"] or c["kind"] == "issue" else f"thread-{asked['thread']}" for c, asked in zip(comments, request["comments"])}
    found = [RECORDED.fullmatch(line) for line in lines if isinstance(line, str)]
    return list(dict.fromkeys(WAIVED + match[1] for match in found if match and parts.get(match[2]) in there))


def part_of(comment):
    return f"thread-{comment['thread']}" if comment["thread"] else "conversation"


def record(answer, parts, waived, refused_waivers):
    """The entry's summary and points. Only act's own lines begin with "Waived by"; the model's are marked as its own."""
    words = dict.fromkeys(part["refused"] for part in parts if part["refused"])
    if words:
        return {"summary": f"Part of the answer was refused: {', '.join(words)}.",
                "still_open": waived + [f"Open: the waiver in {name} was refused." for name in dict.fromkeys(refused_waivers)]}
    summary, points = short(answer["summary"]), [short(point) for point in answer["still_open"]]
    return {"summary": f"Writer: {summary}" if summary else "", "still_open": waived + [f"Open: {point}" for point in points if point][:MAX_POINTS]}


def short(text, limit=MAX_LINE):
    """A text as one short clean line; empty if it can't be cleaned, says nothing or had a fence."""
    try:
        if any(FENCE.fullmatch(line) for line in text.splitlines()):
            return ""
        line = one_line(text)
        line = one_line(line[:limit]) if len(line) > limit else line
    except Refused:
        return ""
    return line if re.search(r"\w", line) else ""


def one_line(text):
    """A text as one clean line. Raises Refused also for a fence: what is code in it wouldn't be on one line."""
    line = clean(" ".join(text.split()), set())
    if "\n" in line:
        raise Refused("code")
    return " ".join(line.split())


def last_comment(request, comments, talk):
    """The request's last comment, also when it's gone: the router looks for the fixed line there. None if it's in a thread that can't be found."""
    asked, last = request["comments"][-1], comments[-1]
    firsts = [item["id"] for item in talk["review"] if not item.get("in_reply_to_id")]
    thread = last["thread"] or (asked["thread"] if asked["thread"] in firsts and type(asked["thread"]) is int else None)
    return {**last, "by": asked["by"], "thread": thread} if thread or last["kind"] == "issue" else None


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
        result = load(env["RESULT"])
        if result is None and env["RESULT"] and Path(env["RESULT"]).is_file():
            result = {}  # there but unreadable: the writer's
        print(act(request, load(env["GATHERED"]), result, env["ONLY_DRAFT"] == "true",
                  {"bot": env["BOT_TOKEN"], "state": env["STATE_TOKEN"]}))
    except Exception as err:
        # Its own words may hold what the model wrote
        print(f"act failed: {type(err).__name__} {getattr(err.__cause__, 'code', '')}".rstrip())
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
