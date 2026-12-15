#!/usr/bin/env python3
"""Post what the writer answered to a support issue, set its labels and its status comment, and save the request's entry. No model
runs here.

Everything in result.json can be what the issue asked a model for. Its text is cleaned before it's posted, its labels are only those
gather listed, and the bot's own comments are found by Bot-MArley's ID.

Environment:
  ISSUE, REQUEST_ID, ATTEMPT, LAST, REQUEST   the dispatch's inputs
  GATHERED, RESULT    the two files of the answer job, which may be missing
  BOT_TOKEN           Bot-MArley's token, to read and post
  STATE_TOKEN         token with contents:write on this repo, for support.json and the entry
  GITHUB_REPOSITORY   this repo (music-assistant/pr-triage)
  SUPPORT_ISSUES      on: post; anything else: post nothing
  SUPPORT_REPLAY      on: claim an eligible request and emit its fixed recipe after saving
  ALARM_WEBHOOK_URL   Discord webhook (optional)
"""
import base64
import json
import os
import re
import sys
from pathlib import Path
from urllib.parse import quote

# With -I a script doesn't find the modules beside it
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True
import poll_replies as pr  # noqa: E402
import responses  # noqa: E402
import support_router  # noqa: E402
import support_status  # noqa: E402
from clean_text import Refused, clean  # noqa: E402
from respond_act import load, now, number_of, short, write  # noqa: E402
from respond_gather import again, api  # noqa: E402
from sandbox_run import CHECK_FAILED, EXIT_REASONS  # noqa: E402
from support_answer import SLEEP_PLAN, STATES, answer_errors  # noqa: E402
from support_gather import load_request  # noqa: E402

REPO = support_router.REPO
ANSWERED = "triage"  # removed once MArley has answered
DUPLICATE = "duplicate"
REMINDED = ("triage/reminded-1", "triage/reminded-2", "stale")  # ma_triage's lifecycle labels, gone once the reporter writes
NEEDS_TEAM, WAITING_USER = STATES
WRITER_FAILED = "The writer gave no usable answer."
REFUSED = "The answer was refused ({word})."
# The words a failed check's status and exit reason may add to CHECK_FAILED: result.json comes out of the sandbox
CHECK_WORDS = {"timeout", "exit", "no-json", "bad-shape", "unknown", *(word for word, _ in EXIT_REASONS)}
# What a held answer's status comment shows: nothing of the answer the check didn't pass
HELD_STATUS = {"summary": "A maintainer will look at this.", "waiting_on": "team", "cause": None}
# A run that couldn't answer says so here, not in a comment of its own
FAILED_STATUS = {"summary": "I couldn't finish looking at this. A maintainer will look at it.", "waiting_on": "team", "cause": None}
DIVIDER = "\n\n---\n\n"  # between a reply and the status it carries


def act(request, gathered, result, tokens):
    """Post what may be posted and save the entry, which it returns. Its outcome: done, held, failed, muted, off, superseded or
    incomplete.

    Raises RuntimeError when something can't be read, saved or posted, or Discord didn't take a failure. The entry then says
    `posting` or wasn't saved, and another attempt posts only what isn't there."""
    bot, state, triage = tokens["bot"], tokens["state"], os.environ["GITHUB_REPOSITORY"]
    number, rid = request["issue"], request["request_id"]
    entry = {"request_id": rid, "issue": number, "attempt": request["attempt"], "time": now(), "outcome": "posting", "verdict": None,
             "posted": [], "labels": {"added": [], "removed": []}, "summary": "", "credits": number_of(result, "credits")}

    def save():
        return again(responses.save, api, triage, REPO, number, entry, state)

    def end(outcome, **more):
        entry.update(outcome=outcome, time=now(), **more)
        return save()

    def labelled(changed):
        for key, names in changed.items():
            entry["labels"][key] += names

    def halted():
        """off or muted, as they are now; None when it may post."""
        if os.environ.get("SUPPORT_ISSUES") != "on":
            return "off"
        return "muted" if is_muted(number, triage, state) else None

    def tell(line):
        """One Discord line, naming only the issue and the request. Raises if Discord didn't take it: the router's give-up tells."""
        if not pr.notify(f"Bot-MArley {line} support#{number} ({rid})"):
            save()
            raise RuntimeError("Discord didn't take what went wrong")

    def hand_over(visible):
        """A fixed status and needs-attention, so the sweep never reminds a reporter nobody answered. off or muted instead when it
        may not post."""
        comments = issue_comments(number, bot)
        if stop := halted():
            return stop
        found = support_status.find(comments)
        old = support_status.parse(found["body"]) if found else {}
        state = status_state(old, None, visible, request, comments, False, old.get("body"), support_status.fix_of(old))
        write_status(number, found, support_status.section(state, visible), bot)
        labelled(relabel(number, [NEEDS_TEAM], [WAITING_USER], bot))
        return None

    if stop := halted():
        return end(stop)
    if not (isinstance(gathered, dict) and gathered.get("issue") == number):
        gathered = None
    elif not gathered["write"]:
        return end("done")
    if request["event"] in ("reply", "edited"):
        labelled(relabel(number, [], REMINDED, bot))
    answer = usable(result, gathered)
    check = result.get("check") if answer else None
    # A hold is a verdict; a check that ran into a limit or gave no usable answer is not
    failure = WRITER_FAILED if answer is None else None if isinstance(check, dict) and check.get("status") == "ok" else check_failed(check)
    if failure:
        if not request["last"]:
            return end("incomplete", summary=failure)
        entry["summary"] = failure
        save()
        if stop := hand_over(FAILED_STATUS):
            return end(stop)
        tell("couldn't finish answering")
        return end("failed")

    entry.update(verdict=answer["verdict"], summary=short(answer["summary"]))
    held = not (isinstance(check, dict) and check.get("verdict") == "post")
    people = {gathered["reporter"], *gathered["people"], *gathered["team"], *(gathered["codeowners"] if answer["ping_codeowners"] else ())}
    comments = issue_comments(number, bot)
    there = posted(comments, rid, "reply")
    try:
        text = None if answer["reply"] is None else clean(answer["reply"], people)
        found = support_status.find(comments)
        old = support_status.parse(found["body"]) if found else {}
        fix = support_status.fix_of(old)
        tested = not held and fix and fix["stage"] == "testing" and answer["verdict"] in support_status.TESTED
        if not held:
            fix = {**fix, "stage": support_status.TESTED[answer["verdict"]]} if tested else fix
            if support_status.waits_on_team(fix):
                # Until a release has the fix the reporter has nothing to test
                answer = {**answer, "state": NEEDS_TEAM, "status": {**answer["status"], "waiting_on": "team"}}
        asks = not held and text is not None and not there and answer["verdict"] == "NEEDS_REPORTER_INFO"
        visible = HELD_STATUS if held else answer["status"]
        # A held answer read the body for no one: the next answer still sees what changed since the last
        seen = old.get("body") if held else gathered.get("body_sha")
        status = support_status.section(status_state(old, answer, visible, request, comments, asks, seen, fix), visible)
    except Refused as err:
        entry["summary"] = REFUSED.format(word=err)
        save()
        if stop := hand_over(HELD_STATUS):
            return end(stop)
        tell(f"refused an answer ({err}) on")
        return end("failed")

    if text is not None and not held and not there and unread_request(comments, gathered):
        # The router started a request for that comment, and its answer reads this one's question too
        return end("superseded")
    save()
    if text is not None and not held:
        if not there:
            if stop := halted():
                return end(stop)
            # The first comment of a run carries the status when the issue has none, so a run makes one comment
            said = text + DIVIDER + status if found is None else text
            there = made(lambda: write(REPO, number, None, body(said, rid, "reply"), bot),
                         lambda: posted(issue_comments(number, bot), rid, "reply"))
        entry["posted"] = [there]
    # Read again right before writing, so that two runs never make two
    comments = issue_comments(number, bot)
    if stop := halted():
        return end(stop)
    found = support_status.find(comments)
    if held and found is None:
        # No comment that would show nothing; needs-attention keeps the sweep, which reminds waiting-for-user issues, off it
        labelled(relabel(number, [NEEDS_TEAM], [WAITING_USER], bot))
    else:
        write_status(number, found, status, bot)
    if held:
        reason = check.get("reason") if isinstance(check, dict) else None
        return end("held", draft=text, first_reply=first_reply(result.get("first_reply"), people),
                   check_reason=short(reason) if isinstance(reason, str) else "")
    labelled(set_labels(number, answer, gathered, bot))
    if tested:  # the reporter has said how the build went
        labelled(relabel(number, [], [support_status.TESTING], bot))
    # An issue that already follows a fix replays nothing: the PR it follows is the one fix per issue
    if (os.environ.get("SUPPORT_REPLAY") == "on" and answer["verdict"] in ("CONFIRMED_FROM_CODE", "LIKELY_CAUSE") and fix is None
            and answer["confidence"] != "unsure" and not answer["team_took_over"] and answer["reproduce"] == SLEEP_PLAN):
        return end("done", replay_run=os.environ["GITHUB_RUN_ID"])
    return end("done")


def usable(result, gathered):
    """The writer's answer when it is right for the issue as gather found it, or None."""
    if gathered is None or not (isinstance(result, dict) and result.get("status") == "ok"):
        return None
    answer = result.get("answer")
    return None if answer_errors(answer, gathered) else answer


def unread_request(comments, gathered):
    """Whether a comment newer than the thread the writer read makes the router start a request: the reporter's, or a maintainer's
    that mentions Bot-MArley and isn't a command."""
    team, reporter = set(gathered["team"]), gathered["reporter"].lower()
    return any(c["id"] > gathered["seen_comment"] and not pr.is_bot(c.get("user")) and not support_router.command_of(c, team)
               and (support_router.login_of(c) == reporter or support_router.login_of(c) in team and pr.MENTION.search(c.get("body") or ""))
               for c in comments)


def check_failed(check):
    """CHECK_FAILED, with the check's status and why it exited where the result says so in known words."""
    said = [check.get(key) for key in ("status", "exit_reason")] if isinstance(check, dict) else []
    said = [word for word in said if isinstance(word, str) and word in CHECK_WORDS]
    return f"{CHECK_FAILED[:-1]} ({', '.join(said)})." if said else CHECK_FAILED


def first_reply(text, people):
    """The reply a revision replaced, cleaned as the draft is; None when there is none or it is refused."""
    if not isinstance(text, str) or not text.strip():
        return None
    try:
        return clean(text, people)
    except Refused:
        return None


def is_muted(number, triage, token):
    """Whether a maintainer muted the issue; not before the router first made the support-state branch. Raises when support.json
    can't be read, also when it is missing from that branch."""
    if api("GET", f"repos/{triage}/branches/{support_router.STATE_BRANCH}", token) is None:
        return False
    meta = api("GET", f"repos/{triage}/contents/{support_router.STATE_PATH}?ref={support_router.STATE_BRANCH}", token)
    if meta is None:
        raise RuntimeError("support.json can't be found")
    return bool(json.loads(base64.b64decode(meta["content"]))["issues"].get(str(number), {}).get("muted"))


def issue_comments(number, token):
    return again(lambda: list(pr.paged(f"repos/{pr.ORG}/{REPO}/issues/{number}/comments", token)))


def made(post, find):
    """Post a comment; when GitHub failed without saying no, look with find whether it was made before posting again. Returns
    what post returned, or what find found."""
    tried = []

    def once():
        if tried and (there := find()):
            return there
        tried.append(1)
        return post()

    return again(once)


def body(text, rid, part):
    return f"{pr.WRITER_NOTE}\n\n{text}\n\n{pr.marker(rid, 'issue', part)}"


def posted(comments, rid, part):
    """The link of the bot's comment for this part of the request, or None."""
    for c in comments:
        text = (c.get("body") or "").replace("\r\n", "\n").strip()
        if (c.get("user") or {}).get("id") == pr.BOT_ID and text.startswith(f"{pr.WRITER_NOTE}\n\n") and text.endswith(f"\n\n{pr.marker(rid, 'issue', part)}"):
            return c["html_url"]
    return None


def status_state(old, answer, visible, request, comments, asks, seen, fix):
    """The status comment's hidden state after this answer, waiting on whom the visible status says. seen: the hash of the issue's
    body as MArley last answered it, or None. fix: the server PR it follows, from support_status.fix_of, or None."""
    count = old.get("asks")
    newest = [c["id"] for c in request["comments"]] or [c["id"] for c in comments if not pr.is_bot(c.get("user"))]
    return {"v": 1, "verdict": answer and answer["verdict"], "confidence": answer and answer["confidence"], "waiting_on": visible["waiting_on"],
            "asks": (count if type(count) is int and count >= 0 else 0) + asks, "last_comment": max(newest, default=None), "fix_pr": fix,
            "repro": None, "body": seen if isinstance(seen, str) else None, "updated": now(),
            "took_over": answer["team_took_over"] if answer else old.get("took_over") is True}


def write_status(number, found, status, token):
    """Put a status from support_status.section in the comment that holds it, or make a comment of it when there is none."""
    if not found:
        made(lambda: write(REPO, number, None, support_status.alone(status), token), lambda: support_status.find(issue_comments(number, token)))
        return
    text = support_status.replaced(found["body"], status)
    if text != (found.get("body") or "").replace("\r\n", "\n").strip():
        if again(pr.api, "PATCH", f"repos/{pr.ORG}/{REPO}/issues/comments/{found['id']}", token, {"body": text}) is None:
            raise RuntimeError("the status comment is gone")


def set_labels(number, answer, gathered, token):
    """Add the answer's providers and state label, and duplicate, when support has them; remove the other state label and triage.
    Touches no other label. Returns what it added and removed."""
    wanted = [p for p in answer["providers"] if p in gathered["provider_labels"]] + [answer["state"]]
    wanted += [DUPLICATE] if answer["verdict"] == "DUPLICATE" else []
    return relabel(number, [name for name in wanted if name in gathered["repo_labels"]],
                   [name for name in (*STATES, ANSWERED) if name != answer["state"]], token)


def relabel(number, add, remove, token):
    """Add the labels of add the issue lacks and remove those of remove it has. Returns what it added and removed."""
    path = f"repos/{pr.ORG}/{REPO}/issues/{number}"
    issue = api("GET", path, token)
    if issue is None:
        raise RuntimeError("the issue can't be found")
    have = {(label or {}).get("name") for label in issue.get("labels") or []}
    added = [name for name in dict.fromkeys(add) if name not in have]
    removed = [name for name in remove if name in have]
    if added:
        again(pr.api, "POST", f"{path}/labels", token, {"labels": added})  # adding and removing labels may be done twice
    for name in removed:
        again(pr.api, "DELETE", f"{path}/labels/{quote(name, safe='')}", token)
    return {"added": added, "removed": removed}


def main():
    try:
        env = os.environ
        request = load_request(env["REQUEST"])
        if not (str(request["issue"]) == env["ISSUE"] and request["request_id"] == env["REQUEST_ID"]
                and re.fullmatch(r"[1-9][0-9]{0,8}", env["ATTEMPT"]) and env["LAST"] in ("true", "false")):
            raise RuntimeError("the dispatch's inputs don't match its request")
        result = load(env["RESULT"])
        if result is None and env["RESULT"] and Path(env["RESULT"]).is_file():
            result = {}  # there but unreadable: the writer's
        entry = act({**request, "attempt": int(env["ATTEMPT"]), "last": env["LAST"] == "true"}, load(env["GATHERED"]), result,
                    {"bot": env["BOT_TOKEN"], "state": env["STATE_TOKEN"]})
        print(entry["outcome"])
        if (entry["outcome"] == "done" and os.environ.get("SUPPORT_REPLAY") == "on"
                and entry.get("replay_run") == env["GITHUB_RUN_ID"]):
            with open(env["GITHUB_OUTPUT"], "a") as output:
                print("recipe=prequeued-sleep", file=output)
    except Exception as err:
        # Its own words may hold what the model wrote
        print(f"act failed: {type(err).__name__} {getattr(err.__cause__, 'code', '')}".rstrip())
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
