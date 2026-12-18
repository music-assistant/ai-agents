#!/usr/bin/env python3
"""Put what the review legs and the judge read into one folder, the box. Reads GitHub and changes nothing there.

It holds what respond_gather.py gathers for a reply, every comment in conversation.md, and for a review also: the backlog
spec, Sage's standards and corpus, whether the review is full or incremental and why, the delta of an incremental one, the
schema numbers (server), and the legs' models and limits. Only git touches the PR's code, and it gets no token.

Environment:
  REPO, PR, REQUEST_ID, ATTEMPT, REQUEST   the dispatch's inputs
  READ_TOKEN          a token that can read the public repos and this one
  GITHUB_REPOSITORY   this repo (music-assistant/pr-triage)
  GPT_MODEL, SAGE_MODEL, REVIEW_MODEL   the legs' models; GPT_EFFORT and SAGE_EFFORT their efforts, empty for the model's own
  JUDGE_MODEL         the judge's model, for the box's model.txt; empty for WRITER_MODEL's
  JUDGE_EFFORT        the judge's effort, for the box's effort.txt; empty for the model's own
  WRITER_MODEL        the judge's model when JUDGE_MODEL is empty, and the writer's
  REVIEW_WRITER       "on" puts the writer's files in the box: writer.txt, writer-model.txt and writer-effort.txt
  WRITER_EFFORT       the writer's effort, for writer-effort.txt; empty for the model's own. Only the bench sets it
  BENCH_ENTRY         the bench only: the request_id of the log entry to replay as of its talk_at
  GITHUB_WORKFLOW_REF the running workflow, which must be bench.yml for BENCH_ENTRY
  BOT_BOX             the box, an empty folder
  GATHERED            the file for what the save job needs; not in the box
  LEG_FORCE_OUT       legs to leave out of a PR, as leg:repo#pr separated by commas or spaces (grok:server#8130); may be empty
  SHADOW              "true" for a shadow review, which reuses no earlier result
  GITHUB_OUTPUT       gets leg_minutes and leg_credits, the legs' limits, and legs, how many legs run
"""
import hashlib
import http.client
import json
import os
import re
import shutil
import sys
import urllib.request
from datetime import datetime, timedelta, timezone
from itertools import islice
from pathlib import Path
from urllib.parse import quote as url_quote

# With -I a script doesn't find the modules beside it
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True
import poll_replies as pr  # noqa: E402
import respond_gather as rg  # noqa: E402
import responses  # noqa: E402
import review_results  # noqa: E402
from board_update import backlog_refs, linking_texts  # noqa: E402
from review_answer import memory_names  # noqa: E402
from sandbox_check import RemovalRefused, check_plain  # noqa: E402

ACTIONS = ("review", "review_again")
# What a request may ask for: an approval gets the same gathering, and counts in no review log
REQUEST_ACTIONS = ACTIONS + ("approve", "push", "refresh")
TEXTS = rg.TEXTS + ("comments.json", "spec.md", "standards.md", "review-corpus.jsonl", "repo.txt", "mode.md", "delta.diff", "schema.json", "legs.json",
                    "model.txt", "effort.txt", "backlog.md", "board-request.md", "placement.md", "writer.txt", "writer-model.txt",
                    "writer-effort.txt", "judged.json")
NAME = re.compile(r"[A-Za-z0-9][\w.-]*", re.A)
# (leg, its model's variable, its effort's variable, its prompt)
LEGS = (("grok", "GPT_MODEL", "GPT_EFFORT", "grok.md"), ("sage", "SAGE_MODEL", "SAGE_EFFORT", "sage.md"), ("claude", "REVIEW_MODEL", None, "review.md"))
BIG = 1000  # lines from which a PR's legs get more credits
MAX_FILES = 300  # files GitHub lists in a comparison at most
REWRITE_FLOOR = 20  # a file's delta lines below which it isn't a rewrite, however few lines the PR had changed in it
# What a PR can make gather read on the shared token: backlog issues, pages of 100 comments of each, and schema files on base
MAX_LINKS = 5
MAX_COMMENT_PAGES = 3
MAX_SCHEMA_FILES = 20
MAX_BACKLOG = 60_000  # bytes of backlog.md
CUT = "(This was cut:"
SCHEMA_CUT = "Too many files the PR changes hold a schema number: these weren't looked up on base, so their base is null."
SAGE = "chrisuthe/ohf-sage"
SAGE_STANDARDS = "agent/music-assistant-review-bot.md"
CORPUS = "ohf-sage-corpus.jsonl"
CORPUS_AT = f"https://github.com/{SAGE}/releases/download/"
HEAD = re.compile(r"[0-9a-f]{7,40}")
HUNK = re.compile(r"^@@ .*$", re.M)
SCHEMA = re.compile(r"^[ \t]*([A-Z][A-Z0-9_]*SCHEMA_VERSION)[ \t]*(?::[ \t]*int[ \t]*)?=[ \t]*(\d+)[ \t]*(?:#.*)?$", re.M)
TALK = re.compile(r"^## ((?:issue|review|pullreview)-\d+), @\S+ \((maintainer|author|other|bot|you)\)", re.M)
BINARY = re.compile(r"^Binary files .* differ$", re.M)
CHECKLIST = re.compile(r"\s*- \[[ xX]\]")
NEW_PROVIDER = re.compile(r"music_assistant/providers/([a-z0-9][a-z0-9_]*)/manifest\.json")
REQUEST_LINK = re.compile(r"https://github\.com/(?:orgs/music-assistant|music-assistant/([\w.-]+))/(discussions|issues)/([1-9][0-9]*)", re.A)
ORG_DISCUSSIONS = "support"  # the repository that holds the organisation's discussions
# The public repositories requests live in. The description is the author's to write, and the token reads private repositories too.
REQUEST_REPOS = ("support", "backlog")
DISCUSSION = """query($o:String!,$r:String!,$n:Int!){repository(owner:$o,name:$r){discussion(number:$n){
  author{login} createdAt upvoteCount reactions{totalCount}
  comments(first:100){totalCount nodes{author{login} replies(first:50){nodes{author{login}}}}}}}}"""
INCREMENTAL = "the delta is small and in the same places"
BENCH_WORKFLOW = "/.github/workflows/bench.yml@"


def gather(request, box, token, shadow=False, forced=frozenset(), bench=None):
    """Fill the box. Returns what the save job needs. A live review reuses the ok results of this head that gpt-results holds, except of the
    legs in forced, which are left out whatever they hold. bench, the bench workflow's refresh only, names the log entry whose full
    review is gathered again as of its talk_at."""
    repo, number = request["repo"], request["pr"]
    triage = os.environ["GITHUB_REPOSITORY"]
    if bench and (BENCH_WORKFLOW not in os.environ.get("GITHUB_WORKFLOW_REF", "") or request["action"] != "refresh"):
        raise RuntimeError("a bench entry is replayed only by the bench workflow's refresh")
    # Talk after this the review didn't read
    talk_at = pr.clock().strftime("%Y-%m-%dT%H:%M:%SZ")
    talk = rg.load_talk(request, token)
    pull = talk["pull"]
    head, base = pull["head"]["sha"], pull["base"]["ref"]
    log = responses.read(rg.api, triage, repo, number, token)
    if bench:
        entry = bench_entry(log, bench, head)
        talk = talk_as_of(talk, entry["talk_at"])
    team = rg.again(pr.team_list, triage, token)
    rg.write_talk(box, talk, [], team, with_asked=False)
    comments = [{"id": name, "role": role} for name, role in TALK.findall(read(box, "conversation.md"))]
    put(box, "comments.json", json.dumps(comments, indent=1))
    put(box, "repo-standards.md", rg.standards(repo, base, token))
    put(box, "guidelines.md", rg.guidelines(triage, token))
    put(box, "memory-index.md", rg.public("index.md"))
    rule_names = sorted(memory_names(read(box, "memory-index.md")))
    put(box, "memory.md", rg.public("memory.md"))
    commits = rg.again(lambda: list(pr.paged(f"repos/{pr.ORG}/{repo}/pulls/{number}/commits", token)))
    put(box, "spec.md", spec(backlog_links(pull, talk["issue"] + talk["review"] + talk["reviews"], commits, team), team, token))
    if request_text := board_request(triage, repo, number, token):
        put(box, "board-request.md", request_text)
        # The draft of the requested item is written the way the open ones are
        if text := backlog(token):
            put(box, "backlog.md", text)
    standards, corpus = sage(token)
    put(box, "standards.md", standards)
    put(box, "review-corpus.jsonl", corpus)
    put(box, "repo.txt", repo)
    merged = rg.fetch_code(repo, number, head, box / "repo", conflicted=pull.get("mergeable") is False)
    try:
        check_plain(box)
    except RemovalRefused as err:
        raise RuntimeError(f"the code: {err}") from None
    conflicts = [] if merged or pull.get("mergeable") is not False else [rg.CONFLICTS]
    diff, about = rg.fetch_diff(repo, number, token)
    put(box, "pr.diff", diff)
    # A diff that is empty, cut or has a binary change can't be checked against the other branch
    try:
        backport = None if about or not diff.strip() or BINARY.search(diff) else rg.applies_to(repo, "stable", diff, box / "stable")
    except RuntimeError:
        backport = None
    finally:
        shutil.rmtree(box / "stable", ignore_errors=True)
    put(box, "pr.md", rg.describe(repo, number, pull, merged, conflicts, about, team))
    schema, new_provider = {}, []
    if repo == "server":
        paths = sorted({key.split("@", 1)[1] for key in schema_numbers(box / "repo", {})})
        files = rg.again(lambda: list(pr.paged(f"repos/{pr.ORG}/{repo}/pulls/{number}/files", token)))
        status = {f.get("filename"): f.get("status") for f in files}
        # One the PR doesn't touch is on base as it is here; one it adds isn't on base
        on_base = {path: (box / "repo" / path).read_text(encoding="utf-8", errors="replace") for path in paths if path not in status}
        changed = [path for path in paths if path in status and status[path] != "added"]
        on_base |= {path: text_at(repo, path, base, token) for path in changed[:MAX_SCHEMA_FILES]}
        cut = {"cut": {"why": SCHEMA_CUT, "paths": changed[MAX_SCHEMA_FILES:]}} if len(changed) > MAX_SCHEMA_FILES else {}
        numbers = schema_numbers(box / "repo", on_base)
        put(box, "schema.json", json.dumps({**cut, **numbers}, indent=1))
        schema = {key: found["merged"] for key, found in numbers.items() if found["merged"] is not None and found["merged"] != found["base"]}
        # Whether a new provider belongs in the server is the maintainers' call, and a maintainer's own provider is theirs to place
        if (domains := new_providers(files)) and rg.login_of(pull.get("user")).lower() not in team:
            put(box, "placement.md", placement(pull, domains, token))
            new_provider = domains
    earlier = None if bench else last_review(log, state_entry(triage, repo, number, token))
    change = None
    if earlier and earlier["full_head"] and request["action"] != "review_again":
        change = delta(repo, base, earlier["full_head"], head, token)
    mode, reason = ("full", "a bench replay of a full review") if bench else decide_mode(request, earlier, pull, change)
    put(box, "mode.md", mode_text(mode, reason, earlier, change))
    if mode == "incremental":
        put(box, "delta.diff", change["diff"])
    lines = pull["additions"] + pull["deletions"]
    reused = {} if shadow else reusable_legs(triage, repo, number, head, request, token, forced)
    coverage = {}
    if (not shadow and repo == "server" and request["action"] in ACTIONS + ("approve", "push")
            and not talk["cut"] and not pull.get("draft") and head == request["head_sha"]):
        context = review_context(box, talk, team)
        coverage["context"] = context
        if request["action"] == "push" and len(reused) == len(LEGS) and standards.strip():
            source = covered_by(log, talk, context, when(talk_at))
            if source:
                coverage["covered_by"] = source
                coverage["discussion"] = discussion_digest(talk)
    return {"head": head, "merged": merged, "conflicts": conflicts, "mode": mode, "reason": reason, "lines": lines,
            "limits": limits_of(lines, request["attempt"]), "sage_standards": bool(standards.strip()),
            # What the judge's answer is checked against, kept where no sandbox can change it
            "comments": comments, "rule_names": rule_names, "reused": reused, "forced_out": sorted(forced),
            **({"schema": schema} if repo == "server" else {}), **({"new_provider": new_provider} if new_provider else {}),
            # A push whose own patches are those of the last full review: only the base was merged in
            "base_only": request["action"] == "push" and change is not None and not change["own"],
            "backport_applies": backport, "talk_at": talk_at, **coverage,
            **({"bench": {"request_id": bench, "talk_at": entry["talk_at"], "posted": entry.get("posted", [])}} if bench else {})}


def bench_entry(log, request_id, head):
    """The log entry the bench replays: a full review of this head, with the time its gathering began."""
    entry = next((e for e in log if isinstance(e, dict) and e.get("request_id") == request_id), None)
    if (not entry or entry.get("head_sha") != head or (entry.get("review") or {}).get("mode") != "full"
            or when(entry.get("talk_at")) == datetime.min.replace(tzinfo=timezone.utc)):
        raise RuntimeError("the bench entry isn't there, moved on, or isn't a full review")
    return entry


def talk_as_of(talk, at):
    """The talk with only the comments and reviews made by at. The bot posted the entry's own review after it, so that is left out too."""
    until = pr.parse_time(at)

    def made(item, key):
        return bool(item.get(key)) and pr.parse_time(item[key]) <= until

    return {**talk, **{kind: [item for item in talk[kind] if made(item, key)]
                       for kind, key in (("issue", "created_at"), ("review", "created_at"), ("reviews", "submitted_at"))}}


def new_providers(files):
    """The domains of the providers the PR adds: a manifest.json it adds in a provider's own folder. The demo templates don't count."""
    return sorted({found[1] for f in files if f.get("status") == "added" and (found := NEW_PROVIDER.fullmatch(f.get("filename") or ""))
                   and not found[1].startswith("_")})


def placement(pull, domains, token):
    """placement.md: what tells whether a new provider belongs in the server: who opened it, and the requests it links with who
    asked and how many others joined in. Only links into REQUEST_REPOS are read. Whatever can't be read is said so; nothing here fails the review."""
    author, opened = rg.login_of(pull.get("user")), pull["created_at"]
    lines = ["# A new provider", "", f"The PR adds {', '.join(f'`{d}`' for d in domains)}. @{author} opened it at {opened}.", ""]
    try:
        query = f"repo:{pr.ORG}/server is:pr is:merged author:{author}"
        merged = (rg.api("GET", f"search/issues?q={url_quote(query, safe='')}&per_page=1", token) or {}).get("total_count")
        lines.append(f"@{author} has {merged} merged PRs in the server, this one not counted." if isinstance(merged, int) else
                     f"How many PRs of @{author} the server merged couldn't be read.")
    except RuntimeError:
        lines.append(f"How many PRs of @{author} the server merged couldn't be read.")
    links = list(dict.fromkeys((m[1] or ORG_DISCUSSIONS, m[2], int(m[3])) for m in REQUEST_LINK.finditer(pull.get("body") or "")
                               if (m[1] or ORG_DISCUSSIONS) in REQUEST_REPOS))
    lines += ["", "## The requests its description links", ""]
    if not links:
        lines.append("Its description links no feature request or discussion.")
    for repo, kind, number in links[:MAX_LINKS]:
        lines.append(f"- {repo}#{number} ({kind[:-1]}): {request_facts(repo, kind, number, author, opened, token)}")
    if len(links) > MAX_LINKS:
        lines.append(f"- {len(links) - MAX_LINKS} more weren't read.")
    return "\n".join(lines) + "\n"


def request_facts(repo, kind, number, author, opened, token):
    """One line on a linked request: who opened it and when, against the PR, and the people besides the PR's author who joined in."""
    try:
        if kind == "discussions":
            found = ((rg.api("POST", "graphql", token, {"query": DISCUSSION, "variables": {"o": pr.ORG, "r": repo, "n": number}}) or {})
                     .get("data") or {}).get("repository") or {}
            item = found.get("discussion")
            if not item:
                return "couldn't be read."
            people = [c.get("author") for c in item["comments"]["nodes"]]
            people += [r.get("author") for c in item["comments"]["nodes"] for r in c["replies"]["nodes"]]
            asker, at = rg.login_of(item.get("author")), item["createdAt"]
            counts = f"{item['upvoteCount']} upvotes, {item['reactions']['totalCount']} reactions, {item['comments']['totalCount']} comments"
        else:
            item = rg.api("GET", f"repos/{pr.ORG}/{repo}/issues/{number}", token)
            if not item:
                return "couldn't be read."
            comments = rg.api("GET", f"repos/{pr.ORG}/{repo}/issues/{number}/comments?per_page=100", token) or []
            people = [c.get("user") for c in comments]
            asker, at = rg.login_of(item.get("user")), item["created_at"]
            counts = f"{(item.get('reactions') or {}).get('total_count', 0)} reactions, {item.get('comments', 0)} comments"
    except (RuntimeError, KeyError, TypeError):
        return "couldn't be read."
    others = {rg.login_of(p).lower() for p in people} - {author.lower(), asker.lower(), "ghost"}
    days = (pr.parse_time(opened) - pr.parse_time(at)).total_seconds() / 86400
    by = f"@{asker}" + (" (the PR's author)" if asker.lower() == author.lower() else "")
    before = f"{days:.1f} days before the PR" if days >= 0 else f"{-days:.1f} days after the PR"
    return (f"opened by {by} at {at}, {before}. {counts}; {len(others)} people besides its opener and the PR's author commented"
            f"{': ' + ', '.join('@' + o for o in sorted(others)[:10]) if others else ''}.")


def discussion_digest(talk):
    """Ignore the bot's own new review but include edits, inline replies and changed review states."""
    discussion = {kind: [{key: item.get(key) for key in ("id", "body", "state", "commit_id", "updated_at", "path", "line")}
                         for item in talk[kind] if not rg.by_bot(item)]
                  for kind in ("issue", "review", "reviews")}
    pull = talk["pull"]
    fields = {key: pull.get(key) for key in ("title", "body", "labels", "mergeable", "draft")}
    return hashlib.sha256(json.dumps([discussion, fields, pull["base"].get("sha")], sort_keys=True).encode()).hexdigest()


def review_context(box, talk, team):
    """Match the actual review inputs apart from per-request bookkeeping."""
    digest = hashlib.sha256(json.dumps([discussion_digest(talk), sorted(team)]).encode())
    for name in ("pr.md", "pr.diff", "spec.md", "board-request.md", "backlog.md", "schema.json", "repo-standards.md",
                 "guidelines.md", "memory-index.md", "memory.md", "standards.md", "review-corpus.jsonl"):
        if (box / name).is_file():
            digest.update(name.encode() + hashlib.sha256((box / name).read_bytes()).digest())
    return digest.hexdigest()


def covered_by(log, talk, context, now):
    """Only a complete, recent, still visible requested review can stand in for an automatic push."""
    head = talk["pull"]["head"]["sha"]
    prior = next((e for e in reversed(log) if e.get("action") in REQUEST_ACTIONS and not e.get("covered_by")), None)
    if (not prior or prior.get("action") not in ACTIONS + ("approve",) or prior.get("head_sha") != head
            or not context or prior.get("context") != context or prior.get("outcome") != "done"
            or prior.get("judge") != "ok" or not prior.get("read_all")
            or not all(prior.get("legs", {}).get(leg) == "ok" for leg, *_ in LEGS)
            or not timedelta(0) <= now - when(prior.get("time")) < timedelta(hours=1)):
        return None
    if any(rg.by_bot(r) and r.get("commit_id") == head and r.get("state") in ("COMMENTED", "APPROVED")
           and r.get("html_url") in prior.get("posted", []) for r in talk["reviews"]):
        return prior["request_id"]
    return None


def reusable_legs(triage, repo, number, head, request, token, forced):
    """{leg: result} of the legs outside forced that have an ok result of this head on gpt-results."""
    reused = {}
    for leg, *_ in LEGS:
        if leg not in forced:
            saved = review_results.read(triage, review_results.result_path(repo, number, head, leg), token)
            if found := review_results.reusable(saved, leg, head, request):
                reused[leg] = found
    return reused


def put(box, name, text):
    """respond_gather.put, with every file of a review's box as text whose token shapes become [removed]."""
    rg.put(box, name, text, TEXTS)


def read(box, name):
    return (box / name).read_text(encoding="utf-8")


# --- what the PR links ----------------------------------------------------------------------------

def backlog_links(pull, comments, commits, team):
    """The backlog issues the PR links in its description, comments or commit messages (TRIAGE.md step 5), those that can be
    trusted first: Bot-MArley's (only with the mark of its "Linked to" and "Added to the board" comments) and maintainers',
    then the description's and the commits', then the rest; each part by number."""
    trusted, others = [], []
    for c in comments:
        user = c.get("user") or {}
        (trusted if user.get("id") == pr.BOT_ID or rg.login_of(user).lower() in team else others).append(c)
    messages = [(c.get("commit") or {}).get("message") or "" for c in commits]
    links = []
    for text in (linking_texts({}, trusted), "\n".join([pull.get("body") or "", *messages]), linking_texts({}, others)):
        links += sorted(backlog_refs(text) - set(links))
    return links


def spec(links, team, token):
    """spec.md: the first MAX_LINKS linked backlog issues and their maintainers' comments, as gpt-review.yml builds it, each
    text quoted; first a line of what was cut, when anything was."""
    parts, cut = [], []
    if len(links) > MAX_LINKS:
        dropped = links[MAX_LINKS:]
        more = f" and {len(dropped) - 20} more" if len(dropped) > 20 else ""
        cut.append(f"only the first {MAX_LINKS} linked backlog issues were read, not {', '.join(f'backlog#{n}' for n in dropped[:20])}{more}")
    for number in links[:MAX_LINKS]:
        issue = rg.api("GET", f"repos/{pr.ORG}/backlog/issues/{number}", token)
        if issue is None:
            continue
        parts.append(f"# backlog#{number}: {rg.line_of(issue.get('title'))}\n\n{rg.quoted(issue.get('body'))}\n")
        path = f"repos/{pr.ORG}/backlog/issues/{number}/comments"
        comments = rg.again(lambda path=path: list(islice(pr.paged(path, token), MAX_COMMENT_PAGES * 100)))
        if len(comments) == MAX_COMMENT_PAGES * 100:
            cut.append(f"backlog#{number}'s comments after the first {MAX_COMMENT_PAGES * 100} weren't read")
        for c in comments:
            login = rg.login_of(c.get("user"))
            if login.lower() in team:
                parts.append(f"## Comment by maintainer @{login}, {c.get('created_at')}\n\n{rg.quoted(c.get('body'))}\n")
    data = "\n".join(parts).encode(errors="replace")
    if len(data) > rg.MAX_TALK:
        data = data[:rg.MAX_TALK].rsplit(b"\n", 1)[0] + b"\n"
        cut.append(f"what came after the first {rg.MAX_TALK:,} bytes was left out")
    text = data.decode(errors="replace")
    return f"{CUT} {'; '.join(cut)}.)\n{text}" if cut else text


def backlog(token):
    """backlog.md: each open backlog issue as `## #N`, then its title and the checklist lines of its body quoted, read page by page until
    MAX_BACKLOG bytes are held, with a closing line when more were left out. "" when there are none or the list can't be read."""
    def read():
        items, size = [], 0
        for issue in pr.paged(f"repos/{pr.ORG}/backlog/issues?state=open", token):
            if "pull_request" in issue:
                continue
            lines = [rg.line_of(issue.get("title")), *(rg.line_of(line) for line in (issue.get("body") or "").splitlines() if CHECKLIST.match(line))]
            item = f"## #{issue.get('number')}\n{rg.quoted(chr(10).join(lines))}\n"
            size += len(item.encode(errors="replace"))
            if size > MAX_BACKLOG:
                return items, True
            items.append(item)
        return items, False

    try:
        items, cut = rg.again(read)
    except RuntimeError:
        return ""
    return "".join(items) + ("(The rest was left out: the backlog is too long.)\n" if cut else "")


def board_request(triage, repo, number, token):
    """board-request.md: who asked for a board item for this PR and what they wrote; "" when nobody recorded a request or the record can't be read."""
    try:
        record = (rg.again(pr.load_state, triage, token)[0].get("board_requests") or {}).get(f"{repo}#{number}")
        if not record:
            return ""
        where = {"issue": "issues", "review": "pulls"}.get(record.get("kind"))
        found = rg.api("GET", f"repos/{pr.ORG}/{repo}/{where}/comments/{record.get('id')}", token) if where else None
    except RuntimeError:
        return ""
    return f"Asked for by @{rg.line_of(record.get('by'))}, in this comment:\n\n{rg.quoted((found or {}).get('body'))}\n"


def sage(token):
    """Sage's standards and the newest release's review corpus, from chrisuthe/ohf-sage; each "" when it can't be fetched."""
    def fetched(path, **more):
        try:
            return rg.api("GET", f"repos/{SAGE}/{path}", token, **more)
        except RuntimeError:
            return None

    standards = fetched(f"contents/{SAGE_STANDARDS}", accept="application/vnd.github.raw", raw=True, errors="replace") or ""
    # The newest release (weekly); GitHub's "latest" marker can lag behind it
    releases = fetched("releases?per_page=1") or []
    assets = (releases[0].get("assets") or []) if releases else []
    url = next((a.get("browser_download_url") for a in assets if a.get("name") == CORPUS), None)
    # The asset is public: fetched without the token, which a redirect to another host would carry along
    return standards, download(url) if isinstance(url, str) and url.startswith(CORPUS_AT) else ""


def download(url):
    """A public file, or "" when it can't be fetched."""
    try:
        with urllib.request.urlopen(url, timeout=60) as answer:
            return answer.read().decode(errors="replace")
    except (OSError, http.client.HTTPException, ValueError):
        return ""


# --- full or incremental --------------------------------------------------------------------------

def state_entry(triage, repo, number, token):
    """The PR's entry in state.json on main, or None."""
    text = rg.api("GET", f"repos/{triage}/contents/state.json?ref=main", token, accept="application/vnd.github.raw", raw=True, errors="replace")
    found = json.loads(text)["prs"].get(f"{repo}#{number}") if text else None
    return found if isinstance(found, dict) else None


def last_review(log, entry):
    """The PR's last review, the newer of its state.json entry and its latest review or review_again entry in responses/
    (TRIAGE.md step 3): {"full_head" of its last full review, "conflicts" then (None when the record doesn't say), "open"
    criticals and problems as lines, and whether that full review was "incomplete"}. None without either."""
    records, full, incomplete = [], {}, False
    if isinstance(entry, dict):
        full = entry.get("full_review") if isinstance(entry.get("full_review"), dict) else {}
        conflicts = entry.get("merge_conflict") if isinstance(entry.get("merge_conflict"), bool) else None
        incomplete = entry.get("review_incomplete") is True or bool(entry.get("skipped_files"))
        records.append((entry.get("last_run_reviewed"), {"full_head": full.get("head"), "conflicts": conflicts, "open": open_findings(entry.get("findings")),
                                                         "incomplete": incomplete}))
    reviews = [e for e in log if isinstance(e, dict) and e.get("action") in ACTIONS + ("push", "refresh") and not e.get("covered_by")]
    if reviews:
        latest = reviews[-1]
        review = latest.get("review") if isinstance(latest.get("review"), dict) else {}
        points = latest.get("still_open") if isinstance(latest.get("still_open"), list) else []
        # An entry can't say its review was incomplete; state.json can, of the same full review
        records.append((latest.get("time"), {"full_head": review.get("full_head"), "conflicts": None,
                                             "open": [rg.line_of(p) for p in points if isinstance(p, str) and p.strip()],
                                             "incomplete": incomplete and full.get("head") == review.get("full_head")}))
    if not records:
        return None
    found = max(records, key=lambda record: when(record[0]))[1]  # the first of two as new
    return {**found, "full_head": found["full_head"] if isinstance(found["full_head"], str) and HEAD.fullmatch(found["full_head"]) else None}


def when(value):
    try:
        return pr.parse_time(value)
    except (AttributeError, TypeError, ValueError):
        return datetime.min.replace(tzinfo=timezone.utc)


def open_findings(findings):
    """The criticals and problems a state.json entry's findings list, as lines."""
    lines = []
    for part in findings.values() if isinstance(findings, dict) else []:
        lists = [part] if isinstance(part, list) else [v for v in part.values() if isinstance(v, list)] if isinstance(part, dict) else []
        for item in (item for items in lists for item in items if isinstance(item, dict)):
            severity = str(item.get("severity")).lower()
            if severity in ("critical", "problem"):
                text = item.get("summary") or item.get("explanation") or item.get("title") or ""
                lines.append(rg.line_of(f"[{severity}] {item.get('file')}:{item.get('line')}: {text}"))
    return lines


def delta(repo, base, old_head, head, token):
    """What changed in the PR's own change since old_head, by GitHub's compare (TRIAGE.md step 3): the PR's files whose
    patch against the base differs ("own"), or that the base changed since old_head (merged in or not); delta.diff, which is
    old_head...head for those files; its lines, in all and per file ("changed"); the files the PR touched at old_head with
    their lines then ("before"); and whether a comparison listed so many files that some may be missing ("cut"). None when
    old_head is gone."""
    at = f"repos/{pr.ORG}/{repo}/compare/"
    base = url_quote(base, safe="")
    then, since, ahead = (rg.api("GET", f"{at}{a}...{b}", token) for a, b in ((base, old_head), (old_head, head), (old_head, base)))
    if None in (then, since, ahead):
        return None
    now = rg.api("GET", f"{at}{base}...{head}", token)
    if now is None:
        raise RuntimeError("the PR's head can't be compared")
    before, after = patches(then), patches(now)
    own = {path for path in before.keys() | after.keys() if before.get(path) != after.get(path)}
    files = own | (after.keys() & {f["filename"] for f in ahead["files"]})
    changes = [f for f in since["files"] if f["filename"] in files]
    diff = "".join(f"diff --git a/{f.get('previous_filename') or f['filename']} b/{f['filename']}\n{f.get('patch') or '(no patch: binary or too large)'}\n"
                   for f in changes)
    changed = {f["filename"]: size(f) for f in changes}
    return {"files": sorted(files), "own": sorted(own), "diff": diff, "lines": sum(changed.values()), "changed": changed,
            "before": {f["filename"]: size(f) for f in then["files"]}, "cut": any(len(c["files"]) >= MAX_FILES for c in (then, since, now, ahead))}


def size(file):
    return file.get("additions", 0) + file.get("deletions", 0)


def patches(comparison):
    """Each file's patch without its hunks' places, which move when the base changes above them; the blob for one without a patch."""
    return {f["filename"]: HUNK.sub("@@", f["patch"]) if f.get("patch") is not None else f"blob {f.get('sha')}" for f in comparison["files"]}


def decide_mode(request, earlier, pull, delta):
    """("full" or "incremental", why), by call 5 and TRIAGE.md step 3: incremental only when every condition holds, and
    full whenever a state can't be known."""
    if not earlier or not earlier.get("full_head"):
        return "full", "no earlier full review"
    if earlier.get("incomplete"):
        return "full", "the last full review was incomplete"
    if request["action"] == "review_again":
        return "full", "review again"
    if delta is None:
        return "full", "old head gone"
    if delta["cut"]:
        return "full", "too many files to compare"
    if 3 * delta["lines"] >= pull["additions"] + pull["deletions"]:
        return "full", "the delta is a third or more of the PR"
    if areas(delta["files"]) - areas(delta["before"]):
        return "full", "the delta reaches a new folder or provider"
    if any(lines >= REWRITE_FLOOR and delta["before"].get(path) and 2 * lines >= delta["before"][path]
           for path, lines in delta["changed"].items()):
        return "full", "the delta rewrites most of a file the last full review covered"
    if earlier.get("conflicts") is None:
        return "full", "the merge-conflict state before is unknown"
    if pull.get("mergeable") is None:
        return "full", "the merge-conflict state is unknown"
    if earlier["conflicts"] != (pull.get("mergeable") is False):
        return "full", "the merge-conflict state changed"
    return "incremental", INCREMENTAL


def areas(files):
    """The top-level folders and server providers of these files."""
    found = {path.split("/", 1)[0] for path in files if "/" in path}
    return found | {f"provider {m.group(1)}" for path in files if (m := pr.PROVIDER_PATH.match(path))}


def mode_text(mode, reason, earlier, change):
    """mode.md: full or incremental, why, and for an incremental review what to read and the earlier points to check."""
    if mode == "full":
        return f"# Full review\n\n{reason}.\n"
    points = "\n".join(f"- {point}" for point in earlier["open"]) or "(none)"
    return "\n".join([
        "# Incremental review", "", f"{reason}.", "",
        f"The last full review was of commit {earlier['full_head']}. `delta.diff` holds what changed in the PR's own change since then, "
        "in these files (each is read whole in `repo/`):", "", *[f"- {json.dumps(path)}" for path in change["files"]], "",
        "## Earlier open criticals and problems", "",
        "Each was open at the last review. Mark it fixed, still open or no longer applies.", "", rg.quoted(points), ""])


def limits_of(lines, attempt):
    """The legs' and the judge's limits, by the PR's changed lines and the attempt."""
    big = lines >= BIG
    minutes = 30 if attempt > 1 else 20
    return {"leg_seconds": minutes * 60, "judge_seconds": 300, "leg_credits": 2000 if big else 600, "judge_credits": 150}


# --- the schema numbers ---------------------------------------------------------------------------

def schema_numbers(repo_dir, base_files):
    """Every *SCHEMA_VERSION = N in the merged tree's Python files and in base_files ({path: text on base}), keyed by
    name@path: {"base": N or None, "merged": N or None}."""
    merged = {}
    for path in sorted(Path(repo_dir).rglob("*.py")):
        if path.is_file():
            merged |= numbers_in(path.read_text(encoding="utf-8", errors="replace"), path.relative_to(repo_dir).as_posix())
    base = {}
    for path, text in base_files.items():
        base |= numbers_in(text or "", path)
    return {key: {"base": base.get(key), "merged": merged.get(key)} for key in sorted(merged.keys() | base.keys())}


def numbers_in(text, path):
    return {f"{name}@{path}": int(number) for name, number in SCHEMA.findall(text)}


def text_at(repo, path, ref, token):
    return rg.api("GET", f"repos/{pr.ORG}/{repo}/contents/{url_quote(path)}?ref={url_quote(ref, safe='')}", token,
                  accept="application/vnd.github.raw", raw=True, errors="replace")


# --- the legs -------------------------------------------------------------------------------------

FORCE = re.compile(r"(grok|sage|claude):([\w.-]+)#([1-9][0-9]*)", re.A)


def forced_out(value, repo, pr):
    """The legs LEG_FORCE_OUT leaves out of this PR. An entry that isn't leg:repo#pr of a known leg is ignored."""
    found = (FORCE.fullmatch(entry) for entry in re.split(r"[,\s]+", value or ""))
    return {m.group(1) for m in found if m and m.group(2) == repo and int(m.group(3)) == pr}


def legs_run(env, seconds, skip=frozenset()):
    """legs.json's run part, without the legs in skip. Raises RuntimeError when a model or an effort isn't a name."""
    run = []
    for leg, model, effort, prompt in LEGS:
        name, level = env[model], (env.get(effort) or None) if effort else None
        if not NAME.fullmatch(name) or (level is not None and not NAME.fullmatch(level)):
            raise RuntimeError(f"{model} or its effort isn't a name")
        if leg not in skip:
            run.append({"leg": leg, "model": name, "effort": level, "prompt_file": prompt, "seconds": seconds})
    return run


def judge_settings(env):
    """The judge's model, JUDGE_MODEL or else WRITER_MODEL, and its effort, "" for the model's own. Raises RuntimeError when one isn't a name."""
    model, effort = env.get("JUDGE_MODEL") or env["WRITER_MODEL"], env.get("JUDGE_EFFORT") or ""
    if not NAME.fullmatch(model) or effort and not NAME.fullmatch(effort):
        raise RuntimeError("JUDGE_MODEL, WRITER_MODEL or JUDGE_EFFORT isn't a name")
    return model, effort


def writer_settings(env):
    """The writer's model, WRITER_MODEL, and its effort, "" for the model's own; None unless REVIEW_WRITER is on. Raises RuntimeError when one isn't a name."""
    if (env.get("REVIEW_WRITER") or "").lower() != "on":  # as review.yml's ==, which ignores case
        return None
    model, effort = env["WRITER_MODEL"], env.get("WRITER_EFFORT") or ""
    if not NAME.fullmatch(model) or effort and not NAME.fullmatch(effort):
        raise RuntimeError("WRITER_MODEL or WRITER_EFFORT isn't a name")
    return model, effort


def main():
    try:
        env, box = os.environ, Path(os.environ["BOT_BOX"])
        request = rg.load_request(env, actions=REQUEST_ACTIONS, last=False)
        legs_run(env, 1)  # before anything is read
        judge_model, judge_effort = judge_settings(env)
        writer = writer_settings(env)
        forced = forced_out(env.get("LEG_FORCE_OUT"), request["repo"], request["pr"])
        gathered = gather(request, box, env["READ_TOKEN"], env.get("SHADOW") == "true", forced, env.get("BENCH_ENTRY") or None)
        limits = gathered["limits"]
        # A refresh judges the saved ok legs again and runs none: a leg without one is left out, and nothing of it is saved
        skip = {leg for leg, *_ in LEGS} if request["action"] == "refresh" else forced | gathered["reused"].keys()
        run = legs_run(env, limits["leg_seconds"], skip)
        put(box, "legs.json", json.dumps({"run": run}, indent=1))
        put(box, "model.txt", judge_model)
        put(box, "effort.txt", judge_effort)
        if writer:
            put(box, "writer.txt", "on")
            put(box, "writer-model.txt", writer[0])
            put(box, "writer-effort.txt", writer[1])
        Path(env["GATHERED"]).write_text(json.dumps(gathered))
        with open(env["GITHUB_OUTPUT"], "a") as output:
            output.write(f"leg_minutes={limits['leg_seconds'] // 60}\nleg_credits={limits['leg_credits']}\nlegs={len(run)}\n")
    except Exception as err:
        # Its own words may hold text of the PR
        print(f"gathering failed: {type(err).__name__} {getattr(err.__cause__, 'code', '')}".rstrip())
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
