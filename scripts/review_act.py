#!/usr/bin/env python3
"""Decide what a live review may post, save its results and the request's entry, and post it as Bot-MArley. No model runs here.

Everything in the artifact can be what the PR asked a model for: it is checked again, and only cleaned text is posted. The PR,
its people and reviews and the bot's own posts are read from GitHub. A post ends with a marker of the request, the head and the
part, so a run started again after posting posts nothing twice.

Environment:
  REPO, PR, REQUEST_ID, ATTEMPT, ACTION, HEAD_SHA, LAST, REQUEST   the dispatch's inputs
  ANSWER              the downloaded artifact's folder, or empty when there is none
  BOT_TOKEN           Bot-MArley's token, to read and post
  STATE_TOKEN         token with contents:write and actions:write on this repo
  GITHUB_REPOSITORY   this repo (music-assistant/ai-agents)
  REVIEWS_BY          "github"; anything else posts nothing
  SERVER_REVIEW_CHECKS  "dry-run" previews in the Actions summary; "live" marks eligible results for the separate publisher
  TRIAGE_BY           "shadow" adds what the hourly routine would decide on bumps and backports to the entry; it posts nothing more.
                      "github" adds them too, and lets a push or a refresh approve a head reviewed elsewhere or before every leg was ok
  GPT_MODEL, SAGE_MODEL, REVIEW_MODEL, WRITER_MODEL   the models the saved results name; JUDGE_MODEL the judge's, when set
  ALARM_WEBHOOK_URL   Discord webhook (optional)
"""
import base64
import os
import re
import sys
from pathlib import Path, PurePosixPath

# With -I a script doesn't find the modules beside it
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True
import bump_check  # noqa: E402
import poll_replies as pr  # noqa: E402
import post_checked  # noqa: E402
import propose_memory  # noqa: E402
import respond_gather as rg  # noqa: E402
import responses  # noqa: E402
import review_checks  # noqa: E402
import review_decide  # noqa: E402
import review_gather  # noqa: E402
import review_judge  # noqa: E402
import review_results  # noqa: E402
import review_save  # noqa: E402
from clean_text import Refused, clean  # noqa: E402
from requests_state import pr_of, request_id  # noqa: E402
from respond_act import is_muted, short, start_poller  # noqa: E402
from respond_answer import comment_id  # noqa: E402
from review_answer import MAX_REVIEW  # noqa: E402

NOTE = pr.WRITER_NOTE
MODELS = {"grok": "GPT_MODEL", "sage": "SAGE_MODEL", "claude": "REVIEW_MODEL", "judge": "WRITER_MODEL", "writer": "WRITER_MODEL"}
LOGIN = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]*")
MARKED = re.compile(r"<!-- marley (\S+) ([0-9a-f]{40}) (\S+) -->")
LOCKFILES = {"package-lock.json", "npm-shrinkwrap.json", "pnpm-lock.yaml", "yarn.lock", "bun.lock", "poetry.lock", "uv.lock", "pdm.lock",
             "Pipfile.lock", "Cargo.lock", "Gemfile.lock", "composer.lock", "flake.lock"}
OPEN_LINE = re.compile(r"\[(critical|problem)\] (.+?:(?:\d+|None)): ")
# A finding line of a post: its severity tag first, after at most a list marker and a `place`: ("- [CRITICAL] `a.py:3`: ...", "1. [PROBLEM] ...")
FINDING_LINE = re.compile(r"[ \t]*(?:(?:[-*+]|\d+[.)])[ \t]+)?(?:`[^`\n]+`:[ \t]*)?\[(CRITICAL|PROBLEM)\]")
# The files a finding line names: `path`, `path:line`, or a bare path:line
NAMED = re.compile(r"`([^`\s]+?)(?::(?:\d+|None))?`|(?<![\w./-])([\w-][\w./-]*):\d+")
RANK = {"problem": 1, "critical": 2}
MAX_LISTED = 10  # findings in one follow-up
MAX_REASONS = 5  # in an approve request's refusal
# The fixed lines, which hold no word of a model
LINE = "I couldn't finish the review of this commit yet. It will be tried again."
LAST_LINE = "I couldn't finish the review of this commit."
LINK = "I have nothing to add to my review of this commit: {url}"
FOLLOWUPS_USED = "My review of this commit has had all its follow-ups, so I'm not adding to it here: {url}"
NOTHING_FRESH = "The review's checks weren't run again for this commit, so I'm not adding to my review of it here: {url}"
WAITS = "The approval waits for the rest of the review's checks."
REFUSED_APPROVAL = "I can't approve this commit: {why}."
ADDS = "This adds to the earlier review of this commit."
BASE_ADDS = "This adds to my earlier review of this PR, now that the base branch is merged in."
MORE = "{count} more weren't listed here for length."
ON_REQUEST = "Approved at @{login}'s request."
NOT_READY = "the review doesn't find it ready to merge"
NOT_MERGED = review_checks.NOT_MERGED
NOT_CHECKED = "GitHub hasn't finished checking its merge onto the base branch"
OPEN_POINT = "a point in the conversation is still open"
NO_HARDWARE = "it needs a test on real hardware that the author hasn't confirmed"
CHANGES = review_checks.CHANGES
SAID_OPEN = "my review of this commit raised a critical or a problem that no maintainer waived"
PLACEMENT_HELD = review_checks.PLACEMENT_HELD
VENDORED = "it adds vendored or minified code"
BUMP_UNREAD = "the review can't be checked for this head yet"
NOT_HERE = "dependency bumps and PRs outside server, frontend and models are approved by the hourly review"
HARDWARE_NOT_AUTHORS = "The hardware test was confirmed only by someone other than the author: a maintainer decides whether it counts."
# Discord's reasons
TEXT_REFUSED = "a review was refused and not posted ({word})"
NOT_POSTED = "a review couldn't be posted"
WAITING = ("queued", "waiting", "pending", "requested")  # a run of propose-memory.yml that a new dispatch would displace


def act(request, files, tokens):
    """Decide, save and post. Returns the outcome: done, incomplete or moved.

    Raises RuntimeError when something can't be read, saved or posted. The entry then says `posting` or wasn't saved, and a
    second run posts only what isn't there."""
    check(request)
    bot, state, triage = tokens["bot"], tokens["state"], os.environ["GITHUB_REPOSITORY"]
    repo, number, rid, action = request["repo"], request["pr"], request["request_id"], request["action"]
    base, told, push = f"repos/{pr.ORG}/{repo}", {}, action == "push"
    refreshed = action == "refresh"

    def save():
        responses.save(rg.api, triage, repo, number, entry, state)

    def end(outcome, quiet=False, **more):
        """quiet: the PR is closed or muted, so nothing is proposed either. A refresh never proposes."""
        complete = outcome == "done" and legs_ok == 3 and judge_ok and mode == "full"
        if outcome == "done" and judge_ok and not quiet and not refreshed:
            more["memory"] = propose(judge["answer"]["memory_candidates"], request, now()[:10], tokens)
        entry.update(outcome=outcome, time=now(), review={"full_head": head if complete else earlier, "mode": mode}, **more)
        if complete and not quiet and not moved and not push and re.fullmatch("[0-9a-f]{64}", str(gathered.get("context"))):
            entry["context"] = gathered["context"]
        earlier_open = SAID_OPEN in entry.get("blocked", [])
        if (os.environ.get("SERVER_REVIEW_CHECKS") == "live" and os.environ.get("GITHUB_RUN_ID")
                and not quiet and not moved and outcome != "moved"
                and number in review_checks.pilot(os.environ.get("SERVER_REVIEW_CHECK_PRS", ""))
                and review_checks.eligible(request, pull)):
            entry["check"] = {"run": os.environ["GITHUB_RUN_ID"], "last": request["last"], "earlier_open": earlier_open}
        save()
        pr.wake_checks(request, state)
        if push:
            start_gate(triage, state)
        elif outcome != "done" and not refreshed:
            start_poller(triage, state)
        try:
            review_checks.preview(request, entry, pull, cancelled=quiet, earlier_open=earlier_open)
        except Exception as err:
            pr.log(f"warning: couldn't preview the review check: {type(err).__name__}")
        return outcome

    def tell(reason):
        """Discord hears of a reason once a run, with the PR's address and nothing else. False if it didn't take it."""
        if reason not in told:
            told[reason] = pr.notify(f"Bot-MArley: {reason}: https://github.com/{pr.ORG}/{repo}/pull/{number}")
        return told[reason]

    def refused(word):
        """Nothing of a refused text is posted or recorded, and Discord gets only the word. Unless it held a token's shape, a request
        with no answer on this head gets the fixed line; a push never does."""
        if not tell(TEXT_REFUSED.format(word=word)):
            raise RuntimeError("Discord didn't take what was refused")
        if word == "token" or mine or push or refreshed:
            return end("incomplete", posted=list(mine.values()))
        return end("incomplete", posted=[send(reply("line", unfinished))["posted"]])

    def reply(part, line):
        """A fixed line in the PR's conversation, to the author and whoever asked."""
        text = " ".join([*(f"@{login}" for login in who), line])
        return {"event": "REPLY", "commit_id": head, "body": f"{NOTE}\n\n{text}\n\n{pr.marker(rid, head, part)}"}

    def send(review, again=False):
        try:
            return post_checked.post(review, repo, number, head, "", False, again, bot)
        except Exception:
            tell(NOT_POSTED)
            raise

    # 1. What GitHub and the state hold
    talk = rg.load_talk(request, bot, whole=True)
    pull, author = talk["pull"], rg.login_of(talk["pull"]["user"])
    log = responses.read(rg.api, triage, repo, number, state)
    muted = is_muted(pr_of(request), triage, state)
    gathered = files.get("gathered.json") if isinstance(files.get("gathered.json"), dict) else {}
    mode = gathered.get("mode") if gathered.get("mode") in ("full", "incremental") else None
    last = review_gather.last_review([e for e in log if isinstance(e, dict) and e.get("request_id") != rid],
                                     review_gather.state_entry(triage, repo, number, state))
    earlier = last["full_head"] if last else None

    # 2. The head: the router's, the one reviewed and the PR's must be one
    head = gathered.get("head") if rg.is_sha(gathered.get("head")) else request["head_sha"]
    moved = not pull["head"]["sha"] == request["head_sha"] == head

    # A queued push may have been covered while it waited. Never replace the real judge or post from a skipped run.
    if push and gathered.get("covered_by"):
        covered = (not moved and gathered.get("discussion") == review_gather.discussion_digest(talk)
                   and gathered["covered_by"] == review_gather.covered_by(log, talk, gathered.get("context"), pr.clock()))
        outcome = "moved" if moved else "done" if covered or muted or pull["state"] != "open" else "incomplete"
        entry = {"request_id": rid, "attempt": request["attempt"], "time": now(), "head_sha": head, "action": action,
                 "outcome": outcome, "posted": [], "judge": "ok" if covered else "no-run", "covered_by": gathered["covered_by"]}
        save()
        pr.wake_checks(request, state)
        start_gate(triage, state)
        return outcome

    # 3. Every file checked again; a leg forced out only where gather says so, and the judge never
    raw = review_judge.with_handed_over({leg: files.get(f"{leg}.json") for leg in review_judge.LEGS}, gathered)
    legs = {leg: review_save.leg_result(leg, raw[leg]) for leg in review_judge.LEGS}
    if not review_judge.sage_standards(gathered) and legs["sage"]["status"] not in ("no-run", "forced-out"):
        legs["sage"] = {"status": "failed", "error": "no standards", "seconds": legs["sage"]["seconds"], "credits": legs["sage"]["credits"]}
    judge = review_save.judge_result(files, gathered, raw, review_judge.letters_of(rid))
    if judge["status"] == "forced-out":
        judge = {**judge, "status": "crash", "error": None}
    statuses = {leg: result["status"] for leg, result in legs.items()}
    legs_ok, judge_ok = sum(status == "ok" for status in statuses.values()), judge["status"] == "ok"

    # 4. The results of what ran in this run's sandbox, for the head reviewed
    handed = review_judge.handed_over(gathered)
    written = [("writer", writer_result(files["writer.json"]))] if "writer.json" in files else []
    for part, result in [*legs.items(), ("judge", judge), *written]:
        if part not in handed and result["status"] != "no-run":
            path = review_results.result_path(repo, number, head, part)
            if refreshed and part in ("judge", "writer") and not judge_ok and (review_results.read(triage, path, state) or {}).get("status") == "ok":
                continue  # a refresh whose judge failed leaves the head's saved ok judge result, and its writer's, as they are
            model = (part == "judge" and os.environ.get("JUDGE_MODEL")) or os.environ.get(MODELS[part], "")
            saved = review_results.to_saved(part, result, head, model, rid)
            review_results.save(triage, path, saved, state)

    # 5. What the judge's answer comes to, by the rules, in the entry
    answer = judge["answer"] if judge_ok else None
    findings, points, hardware, changes, verdict, notes = [], [], False, False, None, []
    merges = False if pull.get("mergeable") is False else True if pull.get("mergeable") is True and gathered.get("merged") is True else None
    if answer:
        team = rg.again(pr.team_list, triage, state)
        findings = review_decide.confirmed(answer)
        points = review_decide.verify_points(answer["human_points"], talk, team, author)
        hardware = review_decide.hardware_ok(answer, talk, pull)
        changes = review_decide.maintainer_changes_requested(talk, team)
        verdict = review_decide.verdict(answer, findings, points, legs_ok, pull, read_all(legs["claude"]), hardware,
                                        changes_requested=changes)
        if not hardware and others_hardware(answer, talk, author):
            notes.append(HARDWARE_NOT_AUTHORS)
    items = [*talk["reviews"], *talk["issue"], *talk["review"]]
    before = responses.find(log, rid)
    reused = [leg for leg in review_judge.LEGS if leg in handed and statuses[leg] != "forced-out"]  # from an earlier run: no sign of the leg's health
    errors = {part: result.get("error") or result.get("reason") for part, result in [*legs.items(), ("judge", judge)]
              if result["status"] in ("crash", "exit") and (result.get("error") or result.get("reason"))}
    talk_at = {"talk_at": gathered["talk_at"]} if is_stamp(gathered.get("talk_at")) else {}
    entry = {"request_id": rid, "attempt": request["attempt"], "time": now(), **talk_at, "action": action, "requested_by": request["requested_by"],
             "head_sha": head, "comments": [comment_id(c) for c in request["comments"]], "legs": statuses, "judge": judge["status"],
             "review": {"full_head": earlier, "mode": mode}, "still_open": open_lines(findings), "verdict": verdict, "posted": [],
             "said": said_of(before, head, items) if before and before.get("head_sha") == head else {}, "outcome": "posting", "memory": [], **({"notes": notes} if notes else {}),
             "read_all": read_all(legs["claude"]), **({"schema": schema_of(gathered)} if "schema" in gathered else {}),
             **({"hardware": {"needed": answer["hardware"]["needed"], "ok": hardware}, "open_points": open_points_of(points, talk, team)} if answer else {}),
             **({"reused": reused} if reused else {}), **({"errors": errors} if errors else {})}
    if answer and review_checks.eligible(request, pull) and any(item["status"] in ("not-met", "partly-met") for item in answer["spec"]):
        entry["requirements_unmet"] = True
    # A new provider that may belong in the community catalog gets one comment instead of its review, until a maintainer decides
    placement = answer.get("placement") if answer and gathered.get("new_provider") else None
    asked_before = placement_asked(talk["issue"])
    lifted = bool(placement) and (any((e.get("placement") or {}).get("lifted") for e in log if isinstance(e, dict))
                                  or (asked_before and action in review_gather.ACTIONS + ("approve",) and request["requested_by"].lower() in team))
    hold = bool(placement) and placement["verdict"] == "community" and not lifted
    if placement:
        entry["placement"] = {"verdict": placement["verdict"], "signals": placement["signals"], "held": hold, **({"lifted": True} if lifted else {})}
    save()
    if pull["state"] != "open":
        if not muted and not refreshed:
            pr.tell_closed(bot, request, pull, lambda intro, url: pr.notify_list(intro, [url]))
        return end("done", quiet=True)

    # 6. What to post, by what the bot has on this head, from any request or the routine
    reviews, issue, inline = talk["reviews"], talk["issue"], talk["review"]
    mine = bot_posts(rid, head, reviews, issue, inline)
    on_head = sorted((r for r in reviews if reviewed_on(r, head)), key=lambda r: pr.parse_time(r["submitted_at"]))
    followups = followups_on(head, reviews, issue)
    said = said_on(head, log, items)
    # Only a leg that ran in this run brings something new: with none, the judge has only looked at the same findings again
    fresh = any(status == "ok" and leg not in handed for leg, status in statuses.items())
    held = [f for f in findings if f["severity"] in ("critical", "problem") and not on_pr(f, on_head, inline, head) and key_of(f) not in said]
    base_only = push and gathered.get("base_only") is True
    if base_only:
        # Only the base was merged in, which can move the PR's lines: a file an earlier head's findings listed at this severity or higher has nothing new
        listed_before = listed_files(log, items, reviews, inline)
        held = [f for f in held if listed_before.get(f["file"], 0) < RANK[f["severity"]]]
    new = held if fresh else []
    # A push has nobody who asked, and mentions nobody, as the hourly routine doesn't
    who = [] if push else [login for login in dict.fromkeys((author, request["requested_by"])) if person(login, pull)]
    unfinished = LAST_LINE if request["last"] else LINE
    people = {author} | ({request["requested_by"]} if action == "approve" else set())
    asked_line = ON_REQUEST.format(login=request["requested_by"]) if action == "approve" else ""
    why, approval, flags = [], None, {}
    if answer and not (muted or moved):
        approval = approval_inputs(request, pull, statuses, bot)
        posted = review_results.read(triage, review_results.result_path(repo, number, head, "posted"), state) is not None
        flags = {"live": True, "by_act": True, "posted": posted, "claude": {"status": statuses["claude"]}}
        # Ruling R14: bumps and other repos keep the routine's approval, with its CI, version and registry checks
        ours = repo in pr.DEFAULT_BRANCHES and pull["user"]["login"] not in post_checked.BUMP_AUTHORS
        why = blockers(verdict, merges, points, hardware, changes, bool(answer["vendored"]), ours,
                       post_checked.approval_problems(*approval, asked_line, **flags))
        # TRIAGE.md step 6: what act posted on this head stays until a maintainer waives it, whatever this run's judge kept
        why += [SAID_OPEN] if said_on(head, log, items, waived_on(points, inline, head)) else []
        entry["blocked"] = why
        if legs_ok < 3:
            # For Discord: whether the missing legs alone keep the approval back, with everything else as it is
            whole = review_decide.verdict(answer, findings, points, 3, pull, statuses["claude"] != "ok" or read_all(legs["claude"]), hardware,
                                          changes_requested=changes)
            inputs = (*approval[:2], {leg: {"status": "ok"} for leg in ("grok", "sage")}, *approval[3:])
            entry["approval_held"] = SAID_OPEN not in why and not blockers(
                whole, merges, points, hardware, changes, bool(answer["vendored"]), ours,
                post_checked.approval_problems(*inputs, asked_line, **{**flags, "claude": {"status": "ok"}}))
    by = pr.triage_by()
    if by in ("shadow", "github"):
        # What the hourly routine would decide, recorded for Actions' plan or the shadow's comparison; a fault in it never stops the review
        try:
            shadow = {"backport_applies": gathered.get("backport_applies")}
            if pull["user"]["login"] in post_checked.BUMP_AUTHORS:
                shadow["bump"] = bump_of(entry, approval, answer, pull, repo, head, bot)
            entry.update(shadow)
        except Exception as err:
            pr.log(f"warning: the shadow's bump and backport fields were left out: {type(err).__name__}")
    approvable = bool(answer) and not why
    if refreshed:
        outcome = "moved" if moved else "done" if judge_ok else "incomplete"
        if by != "github":
            return end(outcome, quiet=True)
        plan = {"kind": "nothing", "outcome": outcome}
    elif push:
        reviewed_by_us = any(is_review(part) for part in mine)
        plan = review_decide.push_plan(legs_ok, judge_ok, bool(on_head) and not reviewed_by_us, reviewed_by_us, base_only, new, followups, approvable,
                                       muted, moved, bool(pull.get("draft")))
    else:
        # A `review again` treats the head as unreviewed once per request and head: its retries add to its own review
        planned = "review" if action == "review_again" and any(is_review(part) for part in mine) else action
        plan = review_decide.plan(legs_ok, judge_ok, bool(on_head), planned, new, followups, approvable, muted, moved)
    if by == "github" and (push or refreshed):
        # The routine's findings on this head hold a late approval back as act's own do; a bot approval a maintainer dismissed stays dismissed
        unwaived = open_on(head, on_head, inline, waived_on(points, inline, head))
        approved = any((r.get("user") or {}).get("id") == pr.BOT_ID and r.get("commit_id") == head and r.get("state") in ("APPROVED", "DISMISSED")
                       for r in reviews)
        plan = review_decide.late_approval(plan, bool(on_head), legs_ok, judge_ok, approvable and not unwaived, approved, muted, moved,
                                           bool(pull.get("draft")), base_only)
    kind, outcome = plan["kind"], plan["outcome"]
    if action == "approve" and on_head and kind in ("link", "nothing") and not (muted or moved):
        kind = "approval-refused" if legs_ok == 3 else "approval-waits"
    if kind == "approval" and action == "review_again" and any(r["state"] == "APPROVED" for r in on_head):
        kind = "review"  # the head has the bot's approval: never a second one
    if kind == "link" and any(is_review(part) for part in mine):
        kind = "nothing"  # this request's own review is its answer
    if hold:
        kind, outcome = "nothing" if asked_before or refreshed or muted or moved else "placement", "moved" if moved else "done"
        entry["blocked"] = [*entry.get("blocked", []), PLACEMENT_HELD]
    part = f"followup-{followups + 1}" if kind == "followup" else kind

    # 7. A part this request posted before is there
    if kind == "nothing" or part in mine:
        ours = [url for name, url in mine.items() if is_review(name)]
        if ours:
            review_results.save(triage, review_results.result_path(repo, number, head, "posted"), {"url": ours[0], "head_sha": head, "request_id": rid},
                                state, once=True)
        return end(outcome, quiet=muted, posted=list(mine.values()))

    # 8. Posted only on the PR as it is now
    pull = rg.api("GET", f"{base}/pulls/{number}", bot)
    if pull is None or pull["state"] != "open" or is_muted(pr_of(request), triage, state):
        return end("done", quiet=True, posted=list(mine.values()))
    if pull["head"]["sha"] != head:
        return end("moved", posted=list(mine.values()))
    try:
        review = {"event": "COMMENT", "commit_id": head, "comments": []}
        if kind in ("review", "approval"):
            placed, rest = review_decide.place_inline(answer["inline"], findings, diff_of(repo, number, bot), people)
            extra = [*rest, *([""] if rest else []), asked_line] if kind == "approval" and asked_line else rest
            review.update(event="APPROVE" if kind == "approval" else "COMMENT", comments=placed,
                          body=review_decide.body(kind, answer, findings, extra, legs_ok, people, rid, head, part))
        elif kind == "followup":
            text, listed = followup_text([f"@{login}" for login in who if login == author], new, BASE_ADDS if base_only else ADDS)
            placed, _ = review_decide.place_inline([], listed, diff_of(repo, number, bot), people)
            review.update(comments=placed, body=review_decide.body("followup", {**answer, "review": text}, listed, [], legs_ok, people, rid, head, part))
        elif kind == "line":
            review = reply(part, unfinished)
        elif kind == "link":
            # With findings held back, the head's follow-ups are used up or no leg ran fresh: there is more, which isn't posted here
            line = (FOLLOWUPS_USED if new else NOTHING_FRESH) if held else LINK
            review = reply(part, line.format(url=on_head[0]["html_url"] if on_head else ""))
        elif kind == "placement":
            text = clean(review_decide.FORGED.sub("", placement["comment"]), people, limit=MAX_REVIEW)
            review = {"event": "REPLY", "commit_id": head, "body": f"{NOTE}\n\n{text}\n\n{pr.marker(rid, head, part)}"}
        elif kind == "approval-waits":
            review = reply(part, WAITS)
        else:
            review = reply(part, REFUSED_APPROVAL.format(why=clean(reasons_of(named(why, findings, answer)), people) if why else NOT_READY))
    except Refused as err:
        return refused(str(err))
    problems = post_checked.request_problems(review, head, "", False)
    if kind == "approval":
        problems += post_checked.approval_problems(pull, *approval[1:], review["body"], **flags)
    if problems:
        return refused("rules")

    # 9. The post, its record, and the outcome
    result = send(review, kind == "followup" or (kind == "review" and action == "review_again"))
    if result["skipped"]:
        # GitHub has this head's review or approval from elsewhere: a review has to be looked at again, an approval is there
        return end("done" if kind == "approval" else "incomplete", posted=list(mine.values()))
    url = result["posted"]
    if is_review(part):
        entry["said"][part] = open_lines(listed if kind == "followup" else findings)
        review_results.save(triage, review_results.result_path(repo, number, head, "posted"), {"url": url, "head_sha": head, "request_id": rid},
                            state, once=True)
    return end(outcome, posted=[*mine.values(), url])


def propose(candidates, request, today, tokens):
    """The names of the memory candidates dispatched to propose-memory.yml: the first that decide() takes, so at most one. Never raises.

    GitHub keeps one waiting run per concurrency group, so a dispatch would displace a run already waiting: then nothing is sent.
    Only the bot's token dispatches, so that the actor is Bot-MArley. What goes wrong is logged without any model's words."""
    if not candidates:
        return []
    triage = os.environ["GITHUB_REPOSITORY"]
    try:
        if any(run["status"] in WAITING for run in pr.list_runs(tokens["state"], "propose-memory.yml")):
            pr.log("no memory proposal: another is waiting to run")
            return []
        github = propose_memory.GitHub(triage, tokens["bot"], tokens["state"])
        for number, candidate in enumerate(candidates, 1):
            try:
                reason = clean(candidate["reason"], set())
                # Ruling R18: the description is the proposal's title and commit subject, the body and why its file
                cleaned = {**candidate, **{key: clean(candidate[key], set()) for key in ("description", "body", "why")}}
                if "\n" in cleaned["description"]:
                    raise Refused("lines")
                text = review_save.memory_entry(cleaned, request["repo"], request["pr"], today)
                propose_memory.decide(base64.b64encode(text.encode()).decode(), reason, github)
            except (Refused, propose_memory.Refused):
                pr.log(f"memory candidate {number} wasn't proposed: refused")
                continue
            inputs = {"entry": base64.b64encode(text.encode()).decode(), "reason": reason}
            if pr.api("POST", f"repos/{triage}/actions/workflows/propose-memory.yml/dispatches", tokens["bot"], {"ref": "main", "inputs": inputs}) is None:
                pr.log("no memory proposal: the dispatch wasn't found")
                return []
            return [candidate["name"]]
    except Exception as err:
        pr.log(f"no memory proposal: {type(err).__name__} {getattr(err.__cause__, 'code', '')}".rstrip())
    return []


def start_gate(triage, token):
    """Wakes the gate, which owns a push's retries and the next head. Never raises."""
    try:
        if pr.api("POST", f"repos/{triage}/dispatches", token, {"event_type": "bot-push"}) is None:
            pr.log("warning: the gate wasn't found")
    except RuntimeError:
        pr.log("warning: the gate couldn't be woken; its schedule follows")


def check(request):
    """Raises RuntimeError unless the request is as the router sends it, whatever ran before act: act holds the bot's token."""
    try:
        comments = request["comments"]
        right = (request["repo"] in pr.REPOS and rg.is_id(request["pr"]) and rg.is_sha(request["head_sha"])
                 and request["action"] in review_gather.REQUEST_ACTIONS
                 and all(c["kind"] in ("issue", "review") and rg.is_id(c["id"]) and LOGIN.fullmatch(c["by"]) for c in comments)
                 and (request["requested_by"] == "" and comments == [] if request["action"] in ("push", "refresh")
                      else comments and request["requested_by"] in [c["by"] for c in comments]) and request["request_id"] == request_id(request)
                 and type(request["attempt"]) is int and 0 < request["attempt"] < 10 ** 9 and type(request["last"]) is bool)
    except (KeyError, TypeError, AttributeError):
        right = False
    if not right:
        raise RuntimeError("the request isn't valid")


def now():
    return pr.clock().strftime("%Y-%m-%dT%H:%M:%SZ")


def is_stamp(value):
    """Whether value is a time as now() writes it."""
    return isinstance(value, str) and re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", value) is not None


def marked(item, head):
    """(request ID, part) of a post by Bot-MArley whose last line is the marker for this head, or None."""
    text = (item.get("body") or "").replace("\r\n", "\n").strip()
    found = MARKED.fullmatch(text.rsplit("\n", 1)[-1])
    if (item.get("user") or {}).get("id") != pr.BOT_ID or not text.startswith(pr.WRITER_STARTS) or not found or found[2] != head:
        return None
    return found[1], found[3]


def placement_asked(issue_comments):
    """Whether Bot-MArley asked on the PR, on any head, where its new provider belongs."""
    for item in issue_comments:
        text = (item.get("body") or "").replace("\r\n", "\n").strip()
        found = MARKED.fullmatch(text.rsplit("\n", 1)[-1])
        if (item.get("user") or {}).get("id") == pr.BOT_ID and text.startswith(pr.WRITER_STARTS) and found and found[3] == "placement":
            return True
    return False


def is_review(part):
    """Whether a part of a request is a review of the head, which gives it its -posted file, and not a line."""
    return part in ("review", "approval") or part.startswith("followup-")


def bot_posts(rid, head, reviews, issue_comments, review_comments):
    """{part: link} of this request's posts on this head, by their markers, by Bot-MArley (user 344840164) alone."""
    found = {}
    for item in [*reviews, *issue_comments, *review_comments]:
        mark = marked(item, head)
        if mark and mark[0] == rid:
            found.setdefault(mark[1], item["html_url"])
    return found


def reviewed_on(review, head):
    """Whether a review is Bot-MArley's of this head: a comment or an approval, from any request or the routine. One without a body
    is the wrapper GitHub puts around an inline reply."""
    return ((review.get("user") or {}).get("id") == pr.BOT_ID and review.get("commit_id") == head and bool(review.get("submitted_at"))
            and review.get("state") in ("COMMENTED", "APPROVED") and bool((review.get("body") or "").strip()))


def followups_on(head, reviews, issue_comments):
    """The follow-ups on this head, from any request: Bot-MArley's comment reviews after its first review of the head, but for a
    whole review that a `review again` posted."""
    ours = sorted((r for r in reviews if reviewed_on(r, head)), key=lambda r: pr.parse_time(r["submitted_at"]))
    count = 0
    for review in ours[1:]:
        mark = marked(review, head)
        if review["state"] == "COMMENTED" and (mark is None or mark[1].startswith("followup-")):
            count += 1
    return count + sum(1 for c in issue_comments if (mark := marked(c, head)) and mark[1].startswith("followup-"))


def on_pr(finding, on_head, review_comments, head):
    """Whether Bot-MArley already raised a finding on this head: an inline comment on its line, or its place in a review's text."""
    path, line = finding["file"], finding["line"]
    for c in review_comments:
        if ((c.get("user") or {}).get("id") == pr.BOT_ID and head in (c.get("commit_id"), c.get("original_commit_id")) and c.get("path") == path
                and line is not None and line in (c.get("line"), c.get("original_line"))):
            return True
    # The place on its own: a.py:2 isn't a.py:25, and a.py isn't a.py:25 or a.py.orig
    after = r"(?!\d)" if finding["line"] else r"(?![\w/-]|:\d|\.\w)"
    place = re.compile(rf"(?<![\w./-]){re.escape(place_of(finding))}{after}")
    return any(place.search(r.get("body") or "") for r in on_head)


def listed_files(log, items, reviews, review_comments):
    """{file: the RANK of the highest severity} of the criticals and problems Bot-MArley listed on any head, from finding records only: act's
    said lines, its tagged inline comments, and the finding lines of its submitted reviews (the routine's too)."""
    records = []
    for e in log:
        if isinstance(e, dict):
            records += [(m[1], m[2].rsplit(":", 1)[0]) for lines in said_of(e, e.get("head_sha"), items).values() for line in lines
                        if (m := OPEN_LINE.match(line))]
    for c in review_comments:
        if (c.get("user") or {}).get("id") == pr.BOT_ID and (tag := FINDING_LINE.match(c.get("body") or "")):
            records.append((tag[1], c.get("path")))
    for r in reviews:
        if reviewed_on(r, r.get("commit_id")):
            records += [(tag[1], named[1] or named[2]) for line in (r.get("body") or "").splitlines() if (tag := FINDING_LINE.match(line))
                        for named in NAMED.finditer(line)]
    found = {}
    for severity, path in records:
        if isinstance(path, str):
            found[path] = max(found.get(path, 0), RANK[severity.lower()])
    return found


def open_on(head, on_head, review_comments, waived):
    """Whether Bot-MArley's reviews or inline comments on this head, the routine's included, list a critical, or a problem whose place
    isn't in waived. A finding line that names no place is open."""
    found = [(tag[1], [f"{c.get('path')}:{c.get('line') or c.get('original_line')}"]) for c in review_comments
             if (c.get("user") or {}).get("id") == pr.BOT_ID and head in (c.get("commit_id"), c.get("original_commit_id"))
             and (tag := FINDING_LINE.match(c.get("body") or ""))]
    found += [(tag[1], [named[0].strip("`") for named in NAMED.finditer(line)]) for r in on_head for line in (r.get("body") or "").splitlines()
              if (tag := FINDING_LINE.match(line))]
    return any(severity == "CRITICAL" or not places or any(place not in waived for place in places) for severity, places in found)


def place_of(finding):
    return f"{finding['file']}:{finding['line']}" if finding["line"] else finding["file"]


def key_of(finding):
    """A finding's place as the entry's still_open lines hold it."""
    return f"{finding['file']}:{finding['line']}"


def said_on(head, log, items, waived=None):
    """The places of the criticals and problems that act's posts on this head listed, by every request. With waived, the places of the
    problems a maintainer waived are left out: a critical never is."""
    return {found[2] for e in log if isinstance(e, dict) and e.get("head_sha") == head
            for lines in said_of(e, head, items).values() for line in lines
            if (found := OPEN_LINE.match(line)) and (waived is None or found[1] == "critical" or found[2] not in waived)}


def waived_on(points, review_comments, head):
    """The places of Bot-MArley's [PROBLEM] inline comments on this head that a point verify_points kept as waived was raised by. Another
    comment at the place is another finding."""
    comments = {f"review-{c['id']}": c for c in review_comments if (c.get("user") or {}).get("id") == pr.BOT_ID
                and head in (c.get("commit_id"), c.get("original_commit_id")) and (c.get("body") or "").startswith("[PROBLEM]")}
    return {f"{c.get('path')}:{c.get('line') or c.get('original_line')}" for point in points if point["status"] == "waived"
            for name in point["raised_by"] if (c := comments.get(name))}


def said_of(entry, head, items):
    """{part: the lines it listed} of an entry's posts on this head: what it recorded after posting, and for a review part whose marker
    is on the PR but wasn't recorded (a run that died after posting), the lines the entry held when it posted: all of them for a whole
    review, those whose place the text shows for a follow-up."""
    said = entry.get("said") if isinstance(entry.get("said"), dict) else {}
    said = {part: [line for line in lines if isinstance(line, str)] for part, lines in said.items() if isinstance(lines, list)}
    still = entry.get("still_open")
    still = [line for line in still if isinstance(line, str)] if isinstance(still, list) else []
    for item in items:
        mark = marked(item, head)
        if mark and mark[0] == entry.get("request_id") and is_review(mark[1]) and mark[1] not in said:
            text = item.get("body") or ""
            said[mark[1]] = [line for line in still if not mark[1].startswith("followup-")
                             or any(f"`{key.removesuffix(':None')}`" in text for key in keys_of([line]))]
    return said


def keys_of(lines):
    return {found[2] for line in lines if (found := OPEN_LINE.match(line))}


def followup_text(mentions, new, intro=ADDS):
    """(a follow-up's text, the findings it lists): criticals first, as many as fit in the judge's length, at most MAX_LISTED, and how
    many more there are."""
    lines, listed = [" ".join([*mentions, intro]), ""], []
    new = sorted(new, key=lambda f: f["severity"] != "critical")
    for f in new[:MAX_LISTED]:
        line = f"- [{f['severity'].upper()}] `{place_of(f)}`: {f['reason']}"
        if len("\n".join([*lines, line])) > MAX_REVIEW - 100:
            break
        lines.append(line)
        listed.append(f)
    if len(listed) < len(new):
        lines += ["", MORE.format(count=len(new) - len(listed))]
    return "\n".join(lines), listed


def reasons_of(why):
    """The first reasons an approval is refused for, and how many more there are."""
    more = len(why) - MAX_REASONS
    return "; ".join([*why[:MAX_REASONS], *([f"and {more} more"] if more > 0 else [])])


def named(why, findings, answer):
    """The reasons, with NOT_READY told as the review's criticals, problems and unmet requirements when it has any."""
    if NOT_READY not in why:
        return why
    found = sorted((f for f in findings if f["severity"] in ("critical", "problem")), key=lambda f: f["severity"] != "critical")
    own = [f"the review finds a {f['severity']} at {f['file']}" + (f":{f['line']}" if f["line"] else "") + f": {f['reason'].strip().rstrip('.')}"
           for f in found]
    own += [f"the review finds a requirement {s['status'].replace('-', ' ')}: {s['requirement'].strip().rstrip('.')}"
            for s in answer["spec"] if s["status"] in ("not-met", "partly-met")]
    own = [line for line in map(short, own) if line]
    at = why.index(NOT_READY)
    return [*why[:at], *(own or [NOT_READY]), *why[at + 1:]]


def writer_result(raw):
    """The writer's result as it is saved: its status and numbers. Its texts, and whether they passed, are in the judge's result."""
    raw = raw if isinstance(raw, dict) else {}
    status = raw.get("status") if raw.get("status") in review_judge.STATUSES and raw.get("status") != "forced-out" else "crash"
    return {"status": status, "seconds": review_save.number(raw.get("seconds")), "credits": review_save.number(raw.get("credits"))}


def read_all(claude):
    """Whether Claude's leg read every changed part but lockfiles. Vendored code it didn't read is unread."""
    return claude["status"] == "ok" and all(PurePosixPath(item["file"]).name in LOCKFILES for item in claude["answer"]["unread"])


def others_hardware(answer, talk, author):
    """Whether the judge named a comment as the hardware test's confirmation that isn't the author's."""
    names = named_items(talk)
    return any(name in names and rg.login_of(names[name].get("user")).lower() != author.lower() for name in answer["hardware"]["evidence"])


def schema_of(gathered):
    """gather's changed schema numbers, as far as they are {name: int}."""
    found = gathered["schema"]
    return {key: value for key, value in found.items() if isinstance(key, str) and type(value) is int} if isinstance(found, dict) else {}


def named_items(talk):
    """The conversation by the judge's names for its items: issue-N, review-N and pullreview-N."""
    return {f"{kind}-{item['id']}": item for kind, key in (("issue", "issue"), ("review", "review"), ("pullreview", "reviews")) for item in talk[key]}


def open_points_of(points, talk, team):
    """The points still open after verify_points, with who raised each and whether one of them is Team."""
    names, team = named_items(talk), {name.lower() for name in team}
    found = []
    for point in points:
        if point["status"] == "open":
            logins = [rg.login_of(names[name].get("user")) for name in point["raised_by"] if name in names]
            found.append({"point": point["point"], "raised_by": logins, "team": any(login.lower() in team for login in logins)})
    return found


def blockers(verdict, merges, points, hardware, changes, vendored, ours, problems):
    """What keeps the head from an approval, in fixed words and approval_problems' own."""
    why = [] if verdict == "ready-to-merge" else [NOT_READY]
    why += [] if merges else [NOT_MERGED] if merges is False else [NOT_CHECKED]
    why += [OPEN_POINT] if any(point["status"] == "open" for point in points) else []
    why += [] if hardware else [NO_HARDWARE]
    why += [CHANGES] if changes else []
    why += [VENDORED] if vendored else []
    why += [] if ours else [NOT_HERE]
    return why + problems


def bump_of(entry, approval, answer, pull, repo, head, token):
    """Whether the routine would approve this bump, what stops it (the review's own blockers but NOT_HERE, and the bump rules') and each package's kind."""
    if approval is None:
        return {"approve": False, "why": [BUMP_UNREAD]}
    try:
        runs = (rg.api("GET", f"repos/{pr.ORG}/{repo}/commits/{head}/check-runs?per_page=100", token) or {}).get("check_runs", [])
    except RuntimeError:
        runs = None  # a shadow-only read never stops a review
    rules = bump_check.problems(pull, approval[1], runs, answer.get("triage") or {})
    return {"approve": entry["verdict"] == "ready-to-merge" and entry["blocked"] == [NOT_HERE] and not rules,
            "why": [*(item for item in entry["blocked"] if item != NOT_HERE), *rules], "kinds": bump_check.kinds(pull, approval[1])}


def approval_inputs(request, pull, statuses, token):
    """approval_problems' arguments up to the body, read from GitHub: an approve request is the requester's own comment."""
    repo, number = request["repo"], request["pr"]
    files = rg.again(lambda: list(pr.paged(f"repos/{pr.ORG}/{repo}/pulls/{number}/files", token)))
    asked, comment, permission = {}, {}, {}
    if request["action"] == "approve":
        mine = [c for c in request["comments"] if c["by"] == request["requested_by"]][-1]
        asked = {"by": request["requested_by"]}
        where = "pulls" if mine["kind"] == "review" else "issues"
        comment = rg.api("GET", f"repos/{pr.ORG}/{repo}/{where}/comments/{mine['id']}", token) or {}
        permission = rg.api("GET", f"repos/{pr.ORG}/{repo}/collaborators/{asked['by']}/permission", token) or {}
    legs = {leg: {"status": statuses[leg]} for leg in ("grok", "sage")}
    return pull, files, legs, asked, comment, permission


def open_lines(findings):
    """The confirmed criticals and problems, as review_gather.open_findings writes them, each one short clean line."""
    lines = []
    for f in findings:
        if f["severity"] in ("critical", "problem"):
            lines.append(short(f"[{f['severity']}] {f['file']}:{f['line']}: {f['reason']}") or f"[{f['severity']}] (a finding that can't be recorded)")
    return lines


def person(login, pull):
    """Whether a login may be mentioned in a fixed line: a person's, never a bot's."""
    is_author = login == rg.login_of(pull["user"])
    return bool(LOGIN.fullmatch(login)) and not (is_author and pr.is_bot(pull["user"])) and not login.lower().startswith(("copilot", "dependabot"))


def diff_of(repo, number, token):
    return rg.fetch_diff(repo, number, token)[0]


def main():
    try:
        env = os.environ
        if env.get("REVIEWS_BY") != "github":
            raise RuntimeError("REVIEWS_BY isn't github")
        request = rg.load_request(env, actions=review_gather.REQUEST_ACTIONS)
        if env["ACTION"] != request["action"] or env["HEAD_SHA"] != request["head_sha"]:
            raise RuntimeError("the dispatch's inputs aren't its request's")
        print(act(request, review_save.files_of(env["ANSWER"]), {"bot": env["BOT_TOKEN"], "state": env["STATE_TOKEN"]}))
    except Exception as err:
        # Its own words may hold what the models wrote
        print(f"act failed: {type(err).__name__} {getattr(err.__cause__, 'code', '')}".rstrip())
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
