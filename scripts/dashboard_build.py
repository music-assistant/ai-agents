#!/usr/bin/env python3
"""Rebuild state.json and DASHBOARD.md from the saved review results every hour, and while TRIAGE_BY is github take the hourly actions
each PR's plan lists (triage_act).

It reads the open PRs, each head's responses entry and saved results, poller.json, gate.json and state.json and DASHBOARD.md on main,
and writes state.json, DASHBOARD.md and cache.json to the branch dashboard-shadow.
Until it owns main, main's files are the hourly routine's: it carries the routine's entries and writes COMPARE.md, and never writes main.
While it owns main (TRIAGE_BY and DASHBOARD_BY both github), the routine is no longer woken and main's files are the build's own: it
carries nothing but the routine's review history (HISTORY), writes no COMPARE.md, and writes main's state.json and DASHBOARD.md after
dashboard-shadow's, only in a run that may act.
With TRIAGE_BY=shadow it posts and dispatches nothing. With github it posts as Bot-MArley and dispatches board-update.yml and
queue-merge.yml, unless a routine run told to act may still be acting (may_act), and records each outcome in actions.json on
dashboard-shadow. It reads summaries.json there, which the summarise job writes after it, and lists the reporter replies that have
no summary yet, and have been tried fewer than summary_save.MAX_TRIES times, for that job.
A PR whose fingerprint (updated_at, head, responses file, muted, the heads of its approve and merge requests, its
head's ended pushes, its board and link requests, the Team) is unchanged keeps its cached entry and block, with only merge_conflict and behind read again from the PR,
as a moved base branch leaves updated_at as it was; it is built again when its title, draft state or size changed.

Environment:
  TRIAGE_BY, PUSHES_BY, REVIEWS_BY  `shadow` or `github`, `github` and `github`; with anything else the run does nothing
  DASHBOARD_BY    `github`, with TRIAGE_BY github: the build owns main's state.json and DASHBOARD.md
  BOT_TOKEN       reads the monitored repositories, and posts as Bot-MArley with TRIAGE_BY=github
  STATE_TOKEN     reads pr-triage and writes its dashboard-shadow branch (and main while it owns it), and dispatches its workflows with
                  TRIAGE_BY=github
  GITHUB_REPOSITORY  music-assistant/pr-triage, set by Actions
  GITHUB_OUTPUT, RUNNER_TEMP  set by Actions: summarise=true goes to the first, and replies.json, the replies to summarise, to the second
  DRY_RUN=1       build everything, write nothing
"""

import copy
import hashlib
import json
import os
import sys
from datetime import timedelta
from types import SimpleNamespace

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import action_ledger  # noqa: E402
import bump_check  # noqa: E402
import dashboard  # noqa: E402
import dashboard_compare  # noqa: E402
import dashboard_entry  # noqa: E402
import dashboard_summary  # noqa: E402
import needs_triage  # noqa: E402
import planned  # noqa: E402
import poll_replies as pr  # noqa: E402
import pr_state  # noqa: E402
import responses  # noqa: E402
import review_gather  # noqa: E402
import review_judge  # noqa: E402
import review_results  # noqa: E402
import state as state_file  # noqa: E402
import summary_save  # noqa: E402
import triage_act  # noqa: E402
from respond_gather import without_tokens  # noqa: E402
from sandbox_check import token_shapes  # noqa: E402

BRANCH = "dashboard-shadow"
CARRIED = "_Carried over from the hourly routine._"
NOT_REVIEWED = "not reviewed on this head"
CALLS_FLOOR = 300  # STATE_TOKEN's calls left this hour under which no PR is fetched: the live pushes share them
MAX_SUMMARISED = 20  # replies handed to the summary writer in one run
ASKED, REPLY = 2000, 4000  # characters of each, so that replies.json stays far under the 1 MB the summarise job copies
RUN_GRACE = timedelta(minutes=75)  # how long a routine run told to act may still be acting, unless it saved its state before
# The review history review_gather.last_review reads from main's state.json, kept there while the build owns main
HISTORY = ("full_review", "findings", "last_run_reviewed", "merge_conflict", "review_incomplete", "skipped_files")
# The routine's records of its actions, carried from main's entry where the ledger has none, so that a rollback still finds them
ACTED = ("board_offered", "hardware_test", "board_linked", "merge_request", "board_created")


def log(msg):
    print(msg, flush=True)


def calls_left(token):
    """What GitHub last said is left of the token's hourly calls, or None before it said anything."""
    left = pr.CALLS_LEFT.get(token)
    return int(left) if left is not None else None


def may_act(gate, routine_state, now):
    """Ruling R11: act unless the gate's last fire told the routine to act (a gate that doesn't say told it so), and that run hasn't saved
    its state since, and RUN_GRACE hasn't passed."""
    fired = dashboard.when(gate.get("fired_at"))
    if fired is None or (gate.get("fired_actions") or "routine") != "routine":
        return True
    saved = dashboard.when((routine_state or {}).get("last_run_at"))
    return bool(saved and saved >= fired) or now - fired >= RUN_GRACE


def history(theirs, own):
    """The HISTORY fields of main's entry that the built entry doesn't answer itself: its merge_conflict is read afresh, and its
    review_incomplete counts once Actions has reviewed the head."""
    if not isinstance(theirs, dict):
        return {}
    mine = {"merge_conflict", *(["review_incomplete"] if own.get("reviewed_head_sha") else [])}
    return {name: theirs[name] for name in HISTORY if name in theirs and name not in mine}


def acted(theirs):
    """The ACTED fields of main's entry."""
    return {name: theirs[name] for name in ACTED if name in theirs} if isinstance(theirs, dict) else {}


def workflow_runs(token, workflow):
    """The workflow's runs, or none when they can't be listed: act lists them again before it queues."""
    try:
        return pr.list_runs(token, workflow)
    except Exception as err:
        log(f"warning: couldn't list the runs of {workflow}: {type(err).__name__}")
        return []


def url_of(key):
    repo, _, number = key.partition("#")
    return f"https://github.com/{pr.ORG}/{repo}/pull/{number}"


def open_pulls(token):
    """({key: listed pull} of every open PR, [the repos whose listing failed])."""
    listed, failed = {}, []
    for repo in pr.REPOS:
        try:
            listed.update({f"{repo}#{p['number']}": p for p in pr.paged(f"repos/{pr.ORG}/{repo}/pulls?state=open", token)})
        except RuntimeError as err:
            log(f"warning: couldn't list the open PRs of {repo}, so they keep their cached entries: {type(err).__name__}")
            failed.append(repo)
    return listed, failed


def response_shas(triage, token):
    """{"server-1.json": blob sha} of the responses folder, read from its tree: the contents API lists only 1,000 files."""
    tree = pr.api("GET", f"repos/{triage}/git/trees/{responses.BRANCH}:responses", token) or {}
    if tree.get("truncated"):
        log("warning: the responses tree came back truncated")
    return {item["path"]: item["sha"] for item in tree.get("tree", [])}


def fingerprint_of(key, pull, shas, poller, gate, team_hash):
    """What the PR's entry is built from beyond the PR itself: its responses file, its poller bits, its head's gate outcomes, the Team."""
    head = pull["head"]["sha"]
    requested = [(poller.get(f"{kind}_requests", {}).get(key) or {}).get("head_sha") for kind in ("approve", "merge")]
    requested += [(poller.get(f"{kind}_requests", {}).get(key) or {}).get("time") for kind in ("board", "link")]
    ended = sorted(str(e.get("outcome")) for e in gate["ended"]
                   if f"{e['request']['repo']}#{e['request']['pr']}" == key and e["request"].get("head_sha") == head)
    return [pull["updated_at"], head, shas.get(f"{key.replace('#', '-')}.json"), key in poller.get("muted", []), *requested, ended, team_hash]


def routine_reviewed(theirs, head):
    return isinstance(theirs, dict) and not theirs.get("closed") and theirs.get("reviewed_head_sha") == head


def carried(key, theirs, block):
    """The routine's entry and block, copied as they are but for the line that says so."""
    if block:
        summary, _, rest = block.partition("\n")
        block = f"{summary}\n\n{CARRIED}\n" + rest.rstrip("\n") + "\n\n"
    else:
        title = dashboard.cell_text(theirs.get("title") or "")
        block = f'<details><summary><a href="{url_of(key)}">{key}</a> {title}</summary>\n\n{CARRIED}\n\n</details>\n\n'
    return {"entry": copy.deepcopy(theirs), "block": block, "carried": True}


def unchanged(old, fingerprint, theirs, head):
    """For a PR fetched last run: "keep" its cached entry, "carry" the routine's afresh, or None to fetch it again."""
    if not old or old["fingerprint"] != fingerprint:
        return None
    if old["carried"]:
        return "carry" if routine_reviewed(theirs, head) else None
    if old["entry"].get("support_issues"):
        return None  # a Team PR with support links: its reporter replies and reminders are looked at every run
    if old["entry"].get("planned"):
        return None  # what it would do depends on comments and checks that don't move updated_at
    return "carry" if old["entry"].get("reviewed_head_sha") != head and routine_reviewed(theirs, head) else "keep"


def kept(key, old, run):
    """The cached item with its base fields read again, or None when its title, draft state or size changed, so that it is fetched again."""
    repo, _, number = key.partition("#")
    pull = pr.api("GET", f"repos/{pr.ORG}/{repo}/pulls/{number}", run.bot)
    if not pull:
        raise RuntimeError("GitHub didn't find the PR")
    entry = old["entry"]
    if (pull["title"], bool(pull.get("draft")), pr_state.size_of(pull)) != (entry["title"], entry["draft"], entry["size"]):
        return None
    return {**old, "entry": {**entry, **pr_state.base_fields(pull)}}


def support_threads(key, author, links, run):
    """(the earliest reporter reply, [(key, issue, reply, the author's comment it answers or None)], [(key, issue)] reminders) of a Team
    PR's support issues."""
    first, replies, reminders = None, [], []
    for issue in links:
        thread = list(pr.paged(f"repos/{pr.ORG}/support/issues/{issue}/comments", run.bot))
        if reply := dashboard_summary.reporter_reply(thread, author):
            replies.append((key, issue, reply, dashboard_summary.asked(thread, author)))
            first = min(first or reply, reply, key=lambda c: pr_state.when(c["created_at"]))
        if dashboard_summary.reminder_due(thread, author, run.now):
            reminders.append((key, issue))
    return first, replies, reminders


def plan_fields(key, pull, run, comments, reviews, commits, current, answer):
    """The entry's backlog, planned, if_undone (for COMPARE, see planned.if_undone) and backport. GitHub is read more only for a rule that needs it: the timeline when hardware is
    asked for, the linked issues' comments when there is a judge's board verdict, the check runs for a merge request on this head, and
    the review comments and timeline when an action that rests on the judge's entry is planned (planned.after_talk)."""
    base = f"repos/{pr.ORG}/{key.partition('#')[0]}"
    head, team, poller = pull["head"]["sha"], {name.lower() for name in run.team}, run.poller
    backlog = review_gather.backlog_links(pull, [*comments, *reviews], commits, team)
    triage = (answer or {}).get("triage")
    hardware = (current or {}).get("hardware") or {}
    timeline_read = hardware.get("needed") and not hardware.get("ok")
    timeline = list(pr.paged(f"{base}/issues/{pull['number']}/timeline", run.bot)) if timeline_read else []
    linked, titles = {}, {}
    if triage:
        asked = poller.get("link_requests", {}).get(key) or {}
        for issue in dict.fromkeys([*backlog, *([asked["issue"]] if asked.get("by", "").lower() in team else [])]):
            thread = pr.paged(f"repos/{pr.ORG}/backlog/issues/{issue}/comments", run.bot)
            linked[issue] = any((c.get("user") or {}).get("id") == pr.BOT_ID and pull["html_url"] in (c.get("body") or "") for c in thread)
        board = triage["board"]
        if not backlog and board["fit"] == "existing" and len(board["items"]) == 1:
            issue = board["items"][0]
            titles[issue] = planned.clean_title((pr.api("GET", f"repos/{pr.ORG}/backlog/issues/{issue}", run.bot) or {}).get("title"))
    merge = (poller.get("merge_requests", {}).get(key) or {}).get("head_sha") == head
    bump = (current or {}).get("bump") or {}
    waits = not bump.get("approve") and bool(bump.get("why")) and set(bump["why"]) <= set(bump_check.CI)  # Ruling R7: CI is read again
    checks, bump_green = {}, None
    if merge or waits:
        runs = (pr.api("GET", f"{base}/commits/{head}/check-runs?per_page=100", run.bot) or {}).get("check_runs", [])
        checks = pr.checks_of(runs) if merge else {}
        bump_green = bump_check.ci_green(runs) if waits else None
    facts = {"pull": pull, "comments": comments, "reviews": reviews, "timeline": timeline, "entry": current, "answer": answer, "poller": poller,
             "team": team, "backlog": backlog, "linked_on_issue": linked, "checks": checks, "titles": titles,
             "done": action_ledger.of_key(run.ledger, key), "queue_runs": run.queue_runs, "board_runs": run.board_runs, "bump_green": bump_green}
    items = planned.plan(key, facts)
    if planned.judged(items):
        try:
            facts["review_comments"] = list(pr.paged(f"{base}/pulls/{pull['number']}/comments", run.bot))
            if not timeline_read:
                facts["timeline"] = list(pr.paged(f"{base}/issues/{pull['number']}/timeline", run.bot))
        except Exception as err:  # unread talk may be newer: what rests on the judgement waits
            log(f"warning: couldn't read {key}'s talk since its judgement: {type(err).__name__}")
            facts["review_comments"] = None
        items = planned.after_talk(items, facts)
    return {"backlog": backlog, "planned": items, "if_undone": planned.if_undone(key, facts), "backport": planned.backport(current or {}, answer)}


def fetch(key, run, previous):
    """(the PR's {"entry", "block", "carried"}, its reporter replies, its reminders), fetched afresh."""
    repo, _, number = key.partition("#")
    base = f"repos/{pr.ORG}/{repo}"
    pull = pr.api("GET", f"{base}/pulls/{number}", run.bot)
    if not pull:
        raise RuntimeError("GitHub didn't find the PR")
    head = pull["head"]["sha"]
    log_ = responses.read(pr.api, run.triage, repo, number, run.token)
    current = pr_state.current(log_, head)
    if current is None and routine_reviewed(run.routine.get(key), head):
        return carried(key, run.routine[key], run.routine_blocks.get(key)), [], []
    reviews = list(pr.paged(f"{base}/pulls/{number}/reviews", run.bot))
    comments = list(pr.paged(f"{base}/issues/{number}/comments", run.bot))
    commits = list(pr.paged(f"{base}/pulls/{number}/commits", run.bot))
    author = pull["user"]["login"]
    links = dashboard_summary.support_links(pull, comments) if author.lower() in {name.lower() for name in run.team} else []
    reply, replies, reminders = support_threads(key, author, links, run)
    judge = posted = None
    legs = {}
    if current:
        def read(part):
            return review_results.read(run.triage, review_results.result_path(repo, number, head, part), run.token)
        judge, posted, legs = read("judge"), read("posted"), {leg: read(leg) for leg in review_judge.LEGS}
    entry = pr_state.entry_of(key, pull, reviews, log_, judge, posted, run.poller, run.gate, run.team, run.now, comments, reply,
                              previous, commits)
    entry["support_issues"] = links
    answer = judge.get("answer") if isinstance(judge, dict) and judge.get("status") == "ok" else None
    entry.update(plan_fields(key, pull, run, comments, reviews, commits, current, answer))
    if run.acting:
        entry["planned"] = triage_act.act(key, entry["planned"], pull, run)
    if current is None:
        entry["badges"].insert(0, NOT_REVIEWED)
        parts = [f"_Not reviewed on this head ({head[:7]}) yet._", dashboard_entry.planned_part(entry, run.live)]
        block = "\n\n".join([dashboard_entry.summary_line(key, url_of(key), entry), *(part for part in parts if part), "</details>"]) + "\n\n"
        return {"entry": entry, "block": block, "carried": False}, replies, reminders
    if answer is None:
        log(f"warning: {key}'s judge file for {head[:7]} isn't ok, so its block leaves out the findings")
        answer = {"decisions": []}
    return {"entry": entry, "block": dashboard_entry.block(key, url_of(key), entry, answer, legs, run.now, run.live), "carried": False}, replies, reminders


def merged_ticks(run, last, listed, failed):
    """The requirement ticks of the PRs that were open in the last run, are no longer listed and have been merged since."""
    found = []
    for key, entry in ((last or {}).get("prs") or {}).items():
        repo, _, number = key.partition("#")
        if entry.get("closed") or key in listed or repo in failed or not entry.get("backlog"):
            continue
        try:
            pull = pr.api("GET", f"repos/{pr.ORG}/{repo}/pulls/{number}", run.bot)
            path = review_results.result_path(repo, number, pull["head"]["sha"], "judge")
            judge = review_results.read(run.triage, path, run.token)
            answer = judge.get("answer") if isinstance(judge, dict) and judge.get("status") == "ok" else None
            merged = bool(pull.get("merged_at"))
            bodies = {n: (pr.api("GET", f"repos/{pr.ORG}/backlog/issues/{n}", run.bot) or {}).get("body") for n in entry["backlog"] if merged}
            found += planned.ticks(key, pull, answer, entry["backlog"], bodies)
        except Exception as err:
            log(f"warning: couldn't tell whether {key} was merged, so its ticks wait: {type(err).__name__}")
    return found


def pairs(prs):
    """The schema collisions as (key, other key) pairs, each once."""
    return {tuple(sorted((key, other), key=dashboard.sort_key)) for key, others in dashboard.schema_collisions(prs).items() for other in others}


def to_summarise(replies, summaries):
    """replies.json's items: the replies without a saved summary and tried fewer than MAX_TRIES times, the least tried and then the
    oldest first, each once, at most MAX_SUMMARISED. A token in a text is removed, and a reply that still looks like one is left
    out: the summarise job refuses a box with a token in it."""
    def text(value, limit):
        return without_tokens((value or "").encode(errors="replace")).decode(errors="replace")[:limit]

    def tries(reply):
        return (summaries.get(str(reply["id"])) or {}).get("tries", 0)

    items = {}
    for key, issue, reply, asked in sorted(replies, key=lambda item: (tries(item[2]), pr_state.when(item[2]["created_at"]))):
        item = {"id": reply["id"], "key": key, "issue": issue, "asked": text((asked or {}).get("body"), ASKED), "reply": text(reply.get("body"), REPLY)}
        if ((summaries.get(str(reply["id"])) or {}).get("line") or tries(reply) >= summary_save.MAX_TRIES or reply["id"] in items
                or token_shapes(json.dumps(item, ensure_ascii=False).encode())):
            continue
        items[reply["id"]] = item
    return list(items.values())[:MAX_SUMMARISED]


def hand_over(items):
    """Tell the summarise job to run on these replies."""
    with open(os.path.join(os.environ["RUNNER_TEMP"], "replies.json"), "w", encoding="utf-8") as file:
        json.dump(items, file, ensure_ascii=False)
    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as output:
        output.write("summarise=true\n")


def run_summary(run, last_run_at, previous, built, gate):
    """The run summary: what changed since the last run, or everything on the first. A reply is in it when it is new, or when its
    summary is: the writer runs after the build, so its line comes a run later. A try that got no line is no news."""
    since = dashboard.when(last_run_at)

    def new(value):
        found = dashboard.when(value)
        return since is None or bool(found and found > since)

    current = {key: item["entry"] for key, item in built.items()}
    posted = [key for key, entry in current.items()
              if not built[key]["carried"] and entry.get("posted") and entry["posted"] != (previous.get(key) or {}).get("posted")]
    approvals = [key for key, entry in current.items() if entry.get("auto_approved_at") and new(entry["auto_approved_at"])]
    lines = {key: entry["line"] for key, entry in run.summaries.items() if entry.get("line")}
    replies = [(key, issue, reply) for key, issue, reply, _ in run.replies
               if new(reply["created_at"]) or (str(reply["id"]) in lines and new(run.summaries[str(reply["id"])]["at"]))]
    collisions = sorted(pairs(current) - pairs(previous), key=lambda pair: [dashboard.sort_key(key) for key in pair])
    gave_up = sorted({f"{e['request']['repo']}#{e['request']['pr']}" for e in gate["ended"]
                      if e.get("outcome") == "gave-up" and new(e.get("time"))}, key=dashboard.sort_key)
    new_plans = {key: [item for item in entry.get("planned") or [] if item not in (previous.get(key) or {}).get("planned", [])]
                 for key, entry in current.items()}
    return dashboard_summary.summary(run.now, previous, current, posted, approvals, replies, run.reminders, collisions, gave_up,
                                     planned=new_plans, ticks=run.ticks, lines=lines, live=run.live, shadow=not run.owns_main,
                                     held=dashboard.when(gate.get("fired_at")) if run.live and not run.acting else None)


def main(argv):
    mode = pr.triage_by()
    if mode == "off" or pr.pushes_by() != "github" or pr.reviews_by() != "github":
        log("the dashboard is off: it runs only with TRIAGE_BY shadow or github, and PUSHES_BY and REVIEWS_BY both github")
        return 0
    live = mode == "github"
    owns_main = live and pr.dashboard_by() == "github"
    triage, token, bot = os.environ["GITHUB_REPOSITORY"], os.environ["STATE_TOKEN"], os.environ["BOT_TOKEN"]
    now = pr.clock()
    listed, failed = open_pulls(bot)
    shas = response_shas(triage, token)
    routine_state, main_sha = needs_triage.read_json(triage, "state.json", "main", token)
    main_text, main_text_sha = needs_triage.read_text(triage, "DASHBOARD.md", "main", token)
    routine = {} if owns_main else (routine_state or {}).get("prs") or {}
    routine_blocks = [] if owns_main else dashboard.parse(main_text or "")[2]
    poller = needs_triage.read_json(triage, "poller.json", "poller-state", token)[0] or {}
    gate = {"ended": [], **(needs_triage.read_json(triage, needs_triage.GATE_PATH, needs_triage.GATE_BRANCH, token)[0] or {})}
    last, state_sha = needs_triage.read_json(triage, "state.json", BRANCH, token)
    cache, cache_sha = needs_triage.read_json(triage, "cache.json", BRANCH, token)
    summaries = summary_save.read(triage, token)[0]
    ledger, ledger_sha = needs_triage.read_json(triage, action_ledger.PATH, BRANCH, token) if live else (None, None)
    ledger = ledger or {}
    before = copy.deepcopy(ledger)
    acting = live and may_act(gate, routine_state, now)
    if live and not acting:
        log("a routine run told to act may still be acting, so this run acts on nothing" + (" and leaves main's files to it" if owns_main else ""))
    cold = cache is None
    # A branch made from main holds main's state.json until a shadow run has written its own; while the build owns main, both are its own
    if cold or not owns_main and state_sha == main_sha:
        last = None
    if cold and failed:
        raise RuntimeError(f"couldn't list the open PRs of {', '.join(failed)}, and there is no cache to keep them from")
    cache = cache or {}
    run = SimpleNamespace(triage=triage, token=token, bot=bot, now=now, routine=routine, routine_blocks=dict(routine_blocks),
                          poller=poller, gate=gate, team=pr.team_list(triage, token), replies=[], reminders=[], ticks=[], summaries=summaries,
                          live=live, acting=acting, owns_main=owns_main, ledger=ledger, dry=os.environ.get("DRY_RUN") == "1",
                          queue_runs=workflow_runs(token, "queue-merge.yml") if live else [],
                          board_runs=workflow_runs(token, "board-update.yml") if live else [])
    team_hash = hashlib.sha256(",".join(sorted(name.lower() for name in run.team)).encode()).hexdigest()[:12]

    built = {key: item for key, item in cache.items() if key.partition("#")[0] in failed}
    floored = False
    for key, pull in sorted(listed.items(), key=lambda item: dashboard.sort_key(item[0])):
        head, old = pull["head"]["sha"], cache.get(key)
        fingerprint = fingerprint_of(key, pull, shas, poller, gate, team_hash)
        step = unchanged(old, fingerprint, routine.get(key), head)
        if step == "keep":
            try:
                item = kept(key, old, run)
            except Exception as err:
                log(f"warning: couldn't read {key} again, so it keeps its entry from the last run as it is: {type(err).__name__}")
                item = old
            if item:
                built[key] = item
                continue
        if step == "carry":
            built[key] = {"fingerprint": fingerprint, **carried(key, routine[key], run.routine_blocks.get(key))}
            continue
        left = calls_left(token)
        if floored or left is not None and left < CALLS_FLOOR:
            if not floored:
                log(f"warning: STATE_TOKEN has {left} API calls left this hour, under {CALLS_FLOOR}: the PRs still to build keep their entries "
                    "from the last run, and those without one wait for the next run")
            floored = True
            if old:
                built[key] = old
            continue
        try:
            item, replies, reminders = fetch(key, run, (old or {}).get("entry"))
        except Exception as err:  # one PR's failure never takes it, or the others, off the dashboard
            if old:
                log(f"warning: couldn't rebuild {key}, so it keeps its entry and block from the last run: {type(err).__name__}")
                built[key] = old
            else:
                log(f"warning: couldn't build {key}, new since the last run, so it waits for the next run: {type(err).__name__}")
            continue
        built[key] = {"fingerprint": fingerprint, **item}
        run.replies += replies
        run.reminders += reminders
    run.ticks = merged_ticks(run, last, listed, failed)  # even when floored: one GET each, and a vanished PR is not looked at again
    if acting:
        run.ticks = triage_act.act_ticks(run.ticks, run)
    elif live:  # recorded as a failed try, so that the next acting run replays them: a merged PR is looked at only once
        for tick in run.ticks:
            action_ledger.record(ledger, tick["key"], tick, str(tick["issue"]), None, "failed", now, why=action_ledger.HELD, data={"items": tick["items"]})
    if cold and listed and not built:  # every PR failed or waited under the floor: an empty dashboard serves nobody
        raise RuntimeError("no PR could be built, and there is no cache to keep them from")
    log(f"{len(built)} open PRs, {sum(item['carried'] for item in built.values())} of them carried over from the routine")

    prs = {key: entry for key, entry in routine.items() if isinstance(entry, dict) and entry.get("closed")}
    prs.update((last or {}).get("prs") or {})
    prs.update({key: item["entry"] for key, item in built.items()})
    if owns_main:  # the routine's review history and its own records of the actions, so that review_gather and a rollback find them
        merges, main_prs = poller.get("merge_requests") or {}, (routine_state or {}).get("prs") or {}
        prs.update({key: {**prs[key], **history(main_prs.get(key), prs[key]), **acted(main_prs.get(key)),
                          **action_ledger.routine_fields(ledger, key, merges.get(key))} for key in built})
    state = {"last_run_at": now.isoformat(), "prs": prs}
    state_file.prune(state, set(built), now)
    previous = {key: item["entry"] for key, item in cache.items()}
    top = dashboard.with_matrix(run_summary(run, (last or {}).get("last_run_at"), previous, built, gate), state["prs"], now)
    keys = sorted(built, key=dashboard.sort_key)
    text = dashboard.join(top, dashboard.MARKER + "\n\n", [(key, built[key]["block"]) for key in keys])
    if len(text.encode()) > dashboard.LIMIT:
        log("warning: DASHBOARD.md is over 450 KB")
    files = {}
    if live:
        action_ledger.prune(ledger, set(listed) | set(built), now)
        if ledger != before:  # first: an action taken is recorded before anything else is written
            files[action_ledger.PATH] = json.dumps(ledger, indent=1, ensure_ascii=False)
    files.update({"DASHBOARD.md": text, "cache.json": json.dumps({key: built[key] for key in keys}, indent=1, ensure_ascii=False)})
    if not owns_main:
        files["COMPARE.md"] = dashboard_compare.compare(routine, state["prs"], now, {key for key, item in built.items() if item["carried"]},
                                                         (last or {}).get("last_run_at"), (last or {}).get("prs"), actions=not live)
    files["state.json"] = json.dumps(state, indent=1, ensure_ascii=False)  # last: a failed write before it keeps last_run_at
    # Only in a run that may act: while the build owns main the gate fires nothing, so a held run can never make itself look saved
    main_files = {"DASHBOARD.md": (text, main_text_sha), "state.json": (files["state.json"], main_sha)} if owns_main and acting else {}
    summarise = to_summarise(run.replies, summaries)
    exit_code = 0
    if run.dry:
        log(f"[dry run] would write {', '.join(files)} to {BRANCH}{' and ' + ', '.join(main_files) + ' to main' if main_files else ''}, "
            f"and hand {len(summarise)} replies to the summary writer")
    else:
        created = needs_triage.ensure_branch(triage, token, BRANCH)  # with main's files in it, so their shas are read again
        known = {} if created else {"state.json": state_sha, "cache.json": cache_sha, action_ledger.PATH: ledger_sha}
        for path, content in files.items():
            sha = known[path] if path in known else needs_triage.read_text(triage, path, BRANCH, token)[1]
            needs_triage.write_text(triage, token, BRANCH, path, content, sha, f"Dashboard shadow run {now:%Y-%m-%d %H:%M} UTC")
        if summarise:
            log(f"{len(summarise)} replies to summarise")
            hand_over(summarise)
        try:
            for path, (content, sha) in main_files.items():  # state.json last, as on dashboard-shadow
                needs_triage.write_text(triage, token, "main", path, content, sha, f"Dashboard run {now:%Y-%m-%d %H:%M} UTC")
        except Exception as err:
            log(f"error: couldn't write main's dashboard files: {type(err).__name__}")
            exit_code = 1
    log(f"API calls left this hour: STATE_TOKEN {calls_left(token)}, BOT_TOKEN {calls_left(bot)}")
    return exit_code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
