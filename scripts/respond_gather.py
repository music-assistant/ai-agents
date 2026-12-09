#!/usr/bin/env python3
"""Put what the writer of a reply or recheck reads into one folder, the box. Reads GitHub and changes nothing there.

The text of people goes into files with fixed names, quoted, so that none of it can look like another comment. Only git
touches the PR's code, and it gets no token.

Environment:
  REPO, PR, REQUEST_ID, ATTEMPT, LAST, REQUEST   the dispatch's inputs
  ONLY_DRAFT          "true" for a dry run, which sees the PR as it was when asked; or "false"
  READ_TOKEN          a token that can read the public repos and this one
  GITHUB_REPOSITORY   this repo (music-assistant/pr-triage)
  WRITER_MODEL        the model, for the box's model.txt
  BOT_BOX             the box, an empty folder
  GATHERED            the file for what act needs; not in the box
  GITHUB_OUTPUT       gets write=true, or write=false when no comment is left to answer and the box stays empty
"""
import base64
import http.client
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
from itertools import islice
from pathlib import Path
from urllib.parse import quote as url_quote

# With -I a script doesn't find the modules beside it
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True
import poll_replies as pr  # noqa: E402
import pr_state  # noqa: E402
import responses  # noqa: E402
from requests_state import ACTIONS, pr_of, request_id  # noqa: E402
from respond_answer import comment_id  # noqa: E402
from sandbox_check import TOKENS, RemovalRefused, check_plain, token_shapes  # noqa: E402

FINISHED = ("done", "failed")
WAITS = (2, 8)  # seconds before a read that failed is tried again
MERGE_WAITS = (3, 5, 8)  # seconds before asking again whether a PR merges: GitHub works it out lazily, after a push or a base change
MAX_TALK = 200_000  # bytes of conversation.md, and of bot-feedback.md
MAX_THREADS = 300_000  # bytes of asked.md without what is whole in it
MAX_TALK_PAGES = 10  # pages of 100 of each listing of a PR's comments and reviews that gather reads
MAX_COMMENT = 2000  # characters of one comment that isn't whole
MAX_DIFF = 1_000_000
STANDARDS = ("CLAUDE.md", "AGENTS.md", ".github/copilot-instructions.md")
# The files of text gather writes; the code is left to `sandbox_check.py remove`
TEXTS = ("pr.md", "asked.md", "conversation.md", "bot-feedback.md", "earlier.md", "repo-standards.md", "guidelines.md", "memory-index.md", "memory.md",
         "pr.diff")
MEMORY = "https://music-assistant.github.io/pr-triage/"
CONFLICTS = "The PR has conflicts with its base branch."
LEFT_OUT = "(The older part was left out: it is too long.)\n"
ATTRIBUTES = "* -text -ident !filter !working-tree-encoding\n"
GIT_SECONDS = 90

HOST = "https://github.com"
GIT = ["git", "-c", f"core.hooksPath={os.devnull}", "-c", "core.symlinks=false", "-c", "submodule.recurse=false", "-c", "protocol.allow=never",
       "-c", "protocol.https.allow=always", "-c", "transfer.fsckObjects=true"]
GIT_KEEPS = ("PATH", "SYSTEMROOT", "TMPDIR", "TEMP", "TMP")


def gather(request, box, token, dry_run=False):
    """Fill the box. Returns what act needs; with no comment left to answer, the box stays empty."""
    repo, number = request["repo"], request["pr"]
    triage = os.environ["GITHUB_REPOSITORY"]
    log = responses.read(api, triage, repo, number, token)
    comments = [c for c in real_comments(request, token) if not c["gone"] and comment_id(c) not in answered(log)]
    talk = load_talk(request, token)
    pull = talk["pull"]
    head, conflicts = pull["head"]["sha"], [CONFLICTS] if pull.get("mergeable") is False else []
    if not comments:
        return {"head": head, "merged": False, "conflicts": []}
    if dry_run:
        talk, log = as_asked(talk, comments, log)
    team, leads = again(pr.team_list, triage, token), again(pr.leads_list, triage, token)
    write_talk(box, talk, comments, team, leads)
    author = login_of(pull["user"])
    put(box, "request.json", json.dumps({
        "action": request["action"], "repo": repo, "pr": number, "head_sha": head, "requested_by": request["requested_by"],
        "comments": [{"comment": comment_id(c), "kind": c["kind"], "id": c["id"], "thread": c["thread"], "by": c["by"],
                      "role": pr.role_of(c["by"], author, team, leads)} for c in comments]}, indent=1))
    put(box, "earlier.md", earlier(log, request["request_id"]))
    put(box, "repo-standards.md", standards(repo, pull["base"]["ref"], token))
    put(box, "guidelines.md", guidelines(triage, token))
    put(box, "memory-index.md", public("index.md"))
    put(box, "memory.md", public("memory.md"))
    merged = fetch_code(repo, number, head, box / "repo", conflicted=pull.get("mergeable") is False)
    try:
        check_plain(box)
    except RemovalRefused as err:
        raise RuntimeError(f"the code: {err}") from None
    conflicts = [] if merged else conflicts
    diff, about = fetch_diff(repo, number, token)
    put(box, "pr.diff", diff)
    put(box, "pr.md", describe(repo, number, pull, merged, conflicts, about, team, leads))
    return {"head": head, "merged": merged, "conflicts": conflicts}


def describe(repo, number, pull, merged, conflicts, about, team, leads):
    """pr.md: who wrote the PR, where `repo/` comes from, its size, and its title, labels and description, quoted."""
    author = login_of(pull["user"])
    code = ("`repo/` is this PR merged onto its base branch." if merged else
            " ".join(["`repo/` is this PR's head commit, without the base branch's newer commits.", *conflicts]))
    labels = "\n".join(str((label or {}).get("name") or "") for label in pull.get("labels") or [])
    return "\n".join([
        f"# PR {number} of music-assistant/{repo}", "", f"- Author: @{author} ({role(pull['user'], author, team, leads)})", f"- Head commit: {pull['head']['sha']}",
        f"- Base branch: {json.dumps(pull['base']['ref'])}", f"- {code}", *[f"- {line}" for line in about],
        f"- Size: {pr_state.size_of(pull)} ({pull.get('additions', 0) + pull.get('deletions', 0)} lines changed)",
        "", "## Title", "", quoted(pull.get("title")), "", "## Labels", "", quoted(labels), "", "## Description", "", quoted(pull.get("body")), ""])


# --- the request ----------------------------------------------------------------------------------

def load_request(env, actions=ACTIONS, last=True):
    """The request of a dispatch, with its ID, attempt and last (a review's dispatch has no last). Raises RuntimeError unless
    all of it is as the router sends it."""
    try:
        request = json.loads(base64.b64decode(env["REQUEST"], validate=True))
        comments = request["comments"]
        right = (request["repo"] in pr.REPOS and request["repo"] == env["REPO"] and is_id(request["pr"]) and str(request["pr"]) == env["PR"]
                 and request["action"] in actions and is_sha(request["head_sha"])
                 and all(c["kind"] in ("issue", "review") and is_id(c["id"]) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]*", c["by"]) for c in comments)
                 and len({comment_id(c) for c in comments}) == len(comments)
                 and (request["requested_by"] == "" and comments == [] if request["action"] in ("push", "refresh")
                      else request["requested_by"] in [c["by"] for c in comments])
                 and request_id({**request, "request_id": env["REQUEST_ID"]}) == env["REQUEST_ID"] and re.fullmatch(r"[1-9][0-9]{0,8}", env["ATTEMPT"])
                 and (not last or env["LAST"] in ("true", "false")))
    except (ValueError, KeyError, TypeError, AttributeError, RecursionError):
        right = False
    if not right:
        raise RuntimeError("the request isn't valid")
    return {**request, "request_id": env["REQUEST_ID"], "attempt": int(env["ATTEMPT"]), **({"last": env["LAST"] == "true"} if last else {})}


def is_id(value):
    return type(value) is int and 0 < value < 2 ** 63


def is_sha(value):
    return isinstance(value, str) and bool(re.fullmatch(r"[0-9a-f]{40}", value))


def real_comments(request, token):
    """The request's comments as they are on GitHub, where a deleted one is "gone". Raises RuntimeError for one on another PR or by another writer."""
    found = []
    for c in request["comments"]:
        route = "pulls" if c["kind"] == "review" else "issues"
        item = api("GET", f"repos/{pr.ORG}/{request['repo']}/{route}/comments/{c['id']}", token)
        if item is None:
            found.append({"kind": c["kind"], "id": c["id"], "by": c["by"], "thread": None, "gone": True})
            continue
        by = login_of(item.get("user"))
        if pr.pr_key(request["repo"], c["kind"], item) != pr_of(request) or by.lower() != c["by"].lower():
            raise RuntimeError("a comment of the request isn't the one on GitHub")
        thread = (item.get("in_reply_to_id") or item["id"]) if c["kind"] == "review" else None
        found.append({"kind": c["kind"], "id": c["id"], "by": by, "thread": thread, "gone": False, "bot": pr.is_bot(item.get("user"))})
    return found


def as_asked(talk, comments, log):
    """The conversation and the log without what the bot wrote after the newest asked comment: beside a dry run the
    responder may have answered already, and the writer must see what it would see alone."""
    names = {comment_id(c) for c in comments}
    until = max(pr.parse_time(i["created_at"]) for kind in ("issue", "review") for i in talk[kind] if f"{kind}-{i['id']}" in names)

    def later(value):
        try:
            return pr.parse_time(value) > until
        except (AttributeError, TypeError, ValueError):
            return False

    talk = {**talk, **{kind: [i for i in talk[kind] if not (by_bot(i) and later(i.get(at)))]
                       for kind, at in (("issue", "created_at"), ("review", "created_at"), ("reviews", "submitted_at"))}}
    return talk, [entry for entry in log if not later(entry.get("time"))]


def answered(log):
    """The comments that finished entries list."""
    return {name for entry in log if entry.get("outcome") in FINISHED and isinstance(entry.get("comments"), list)
            for name in entry["comments"] if isinstance(name, str)}


# --- reading GitHub -------------------------------------------------------------------------------

def again(read, *args, **more):
    """Call a function that only reads, or writes what may be written twice, and again when GitHub didn't answer or failed."""
    for wait in (*WAITS, None):
        try:
            return read(*args, **more)
        except RuntimeError as err:
            code = getattr(err.__cause__, "code", None)
            if wait is None or (code and code < 500):
                raise
            time.sleep(wait)


def api(method, path, token, body=None, **more):
    """poll_replies.api, which tries a read again and a write never."""
    return again(pr.api, method, path, token, **more) if method == "GET" else pr.api(method, path, token, body, **more)


def settled(pull, read):
    """The PR once GitHub has worked out whether it merges, which it says as null until then; still null after MERGE_WAITS."""
    for wait in MERGE_WAITS:
        if pull.get("mergeable") is not None:
            break
        time.sleep(wait)
        pull = read() or pull
    return pull


def load_talk(request, token, whole=False):
    """The PR with its conversation, inline comments and reviews. With whole it reads every page of each listing, not
    the MAX_TALK_PAGES that gather reads."""
    base, number = f"repos/{pr.ORG}/{request['repo']}", request["pr"]
    pull = api("GET", f"{base}/pulls/{number}", token)
    if pull is None:
        raise RuntimeError("the PR can't be found")
    pull = settled(pull, lambda: api("GET", f"{base}/pulls/{number}", token))

    cut = []

    def listed(path, label, total=None, tail=False, newest_first=False):
        """At most MAX_TALK_PAGES pages of a listing. GitHub lists oldest first, so a longer one would lose the newest comments, which
        the request is among: inline comments are asked newest first, and with tail the last page is read in place of the 10th."""
        if whole:
            return again(lambda: list(pr.paged(f"{base}/{path}", token)))
        url = f"{base}/{path}" + ("?sort=created&direction=desc" if newest_first else "")
        size = (MAX_TALK_PAGES - tail) * 100
        items = again(lambda: list(islice(pr.paged(url, token), size)))
        if newest_first:
            items.reverse()  # back to oldest first, as write_talk and the others expect
        full, last = len(items) == size, -(-(total or 0) // 100)
        if tail and full and last >= MAX_TALK_PAGES:
            items += again(api, "GET", f"{url}?per_page=100&page={last}", token) or []
        if full and (total is None or total > len(items)):
            cut.append(label)
        return items

    talk = {"pull": pull, "issue": listed(f"issues/{number}/comments", "issue comments", pull.get("comments"), tail=True),
            "review": listed(f"pulls/{number}/comments", "inline comments", pull.get("review_comments"), newest_first=True)}
    talk["reviews"] = listed(f"pulls/{number}/reviews", "reviews")
    return {**talk, "cut": cut}


def by_bot(item):
    return (item.get("user") or {}).get("id") == pr.BOT_ID


def login_of(user):
    return (user or {}).get("login") or "ghost"


def role(user, author, team, leads):
    if user and user.get("id") == pr.BOT_ID:
        return "you"
    return "bot" if pr.is_bot(user) else pr.role_of(user["login"], author, team, leads)


# --- the files ------------------------------------------------------------------------------------

def put(box, name, text, texts=TEXTS):
    data = text.encode(errors="replace")
    (box / name).write_bytes(without_tokens(data) if name in texts else data)


def without_tokens(data):
    """The bytes with each token shape in them as [removed]: one in a comment mustn't stop every answer on the PR."""
    while kinds := token_shapes(data):
        for kind in kinds:
            data = TOKENS[kind][1].sub(b"[removed]", data)
    return data


def quoted(text):
    """A text with every line of it behind "> ", so that none can look like one of ours."""
    return "\n".join(f"> {line}" for line in str(text or "").splitlines())


def write_talk(box, talk, comments, team, leads, with_asked=True):
    """Write asked.md (the request's comments, whole, and their threads), conversation.md (the rest) and bot-feedback.md.
    Without with_asked there is no asked.md, and conversation.md holds every comment."""
    author = login_of(talk["pull"]["user"])
    threads = {}
    for item in talk["review"]:
        threads.setdefault(root_of(item), []).append(item)

    def head(name, item, when):
        return f"## {name}, @{login_of(item.get('user'))} ({role(item.get('user'), author, team, leads)}), {when}"

    def block(kind, item, mark=""):
        return head(f"{kind}-{item['id']}", item, item["created_at"]) + mark + (f", {place(item)}" if kind == "review" else "")

    def ours(item):
        return role(item.get("user"), author, team, leads) in ("lead", "maintainer")

    def asked():
        texts, others, wanted = [], [], {comment_id(c) for c in comments}
        for c in comments:
            item = next((i for i in talk["review" if c["kind"] == "review" else "issue"] if i["id"] == c["id"]), None)
            if item is None:
                raise RuntimeError("a comment that is asked about can't be found in the PR's conversation")
            texts.append(whole(block(c["kind"], item, ", to answer"), item.get("body")))
        roots = dict.fromkeys(c["thread"] for c in comments if c["kind"] == "review")
        for item in [item for root in roots for item in threads[root] if f"review-{item['id']}" not in wanted]:
            first = by_bot(item) and root_of(item) == item["id"]
            others.append((None if first else item["created_at"], ours(item), (whole if first else cut)(block("review", item), item.get("body"))))
        kept = newest(others, MAX_THREADS)
        out = len(others) - len(kept)
        note = [f"({out} older comments of these threads were left out: there are too many.)\n"] if out else []
        return wanted | {f"review-{item['id']}" for root in roots for item in threads[root]}, note + texts + kept

    shown, texts = asked()
    if with_asked:
        put(box, "asked.md", "\n".join(texts))

    submitted = [r for r in talk["reviews"] if r.get("submitted_at") and (r.get("body") or "").strip()]
    # A thread stands where its newest comment does: (where, when, whether it's the team's, text)
    rest = [(i["created_at"], i["created_at"], ours(i), cut(block("issue", i), i.get("body"))) for i in talk["issue"] if f"issue-{i['id']}" not in shown]
    rest += [(r["submitted_at"], r["submitted_at"], ours(r), cut(head(f"pullreview-{r['id']}", r, r["submitted_at"]), r["body"])) for r in submitted]
    for items in threads.values():
        at = max((i["created_at"] for i in items), key=pr.parse_time)
        rest += [(at, i["created_at"], ours(i), cut(block("review", i), i.get("body"))) for i in items if f"review-{i['id']}" not in shown]
    rest.sort(key=lambda item: pr.parse_time(item[0]))
    kept = newest([item[1:] for item in rest], MAX_TALK - 200)  # less the first line
    out = len(rest) - len(kept)
    note = f" {out} others were left out, people outside the team and older ones first: there are too many." if out else ""
    intro = f"(What is in asked.md isn't repeated here.{note})" if with_asked else f"({note.strip()})" if note else ""
    if talk.get("cut"):
        intro = f"(Not all of the PR's {' and '.join(talk['cut'])} were read: there are too many.)\n{intro}".rstrip("\n")
    put(box, "conversation.md", "\n".join([intro, "", *kept] if intro else kept))

    mine = [(r["submitted_at"], r["id"], f"pullreview-{r['id']}, a review ({r.get('state')}), {r['submitted_at']}, on commit {r.get('commit_id')}", r["body"])
            for r in submitted if by_bot(r)]
    mine += [(i["created_at"], i["id"], f"point_comment {i['id']}, an inline comment of pullreview-{i.get('pull_request_review_id')}, {i['created_at']}, {place(i)}", i.get("body"))
             for i in talk["review"] if by_bot(i)]
    mine.sort(key=lambda item: (pr.parse_time(item[0]), item[1]), reverse=True)
    data = "".join(f"## {name}\n{quoted(body)}\n\n" for _, _, name, body in mine).encode(errors="replace")
    put(box, "bot-feedback.md", data.decode() if len(data) <= MAX_TALK else data[:MAX_TALK].rsplit(b"\n", 1)[0].decode() + "\n" + LEFT_OUT)


def root_of(item):
    return item.get("in_reply_to_id") or item["id"]


def place(item):
    return f"thread {root_of(item)}, file {json.dumps(item.get('path'))}, line {json.dumps(item.get('line'))}"


def whole(head, body):
    return f"{head}\n{quoted(body)}\n"


def cut(head, body):
    body = str(body or "")
    return f"{head}\n{quoted(body[:MAX_COMMENT])}\n{'(cut)' if len(body) > MAX_COMMENT else ''}\n"


def newest(items, limit):
    """The texts of these (when, whether it's the team's, text) that fit, in their order: the team's first, and the newest of
    them. None is taken in the place of a newer one that is too long. One without a time is always taken, and doesn't count."""
    size, kept = 0, {index for index, (when, _, _) in enumerate(items) if when is None}
    ranked = [index for index in range(len(items)) if index not in kept]
    for index in sorted(ranked, key=lambda index: (items[index][1], pr.parse_time(items[index][0])), reverse=True):
        size += len(items[index][2].encode(errors="replace")) + 1
        if size > limit:
            break
        kept.add(index)
    return [text for index, (_, _, text) in enumerate(items) if index in kept]


def earlier(log, rid):
    """The entries of the PR's log, but for this request's."""
    blocks = []
    for entry in log:
        if entry.get("request_id") == rid:
            continue
        points = [line_of(p) for p in entry["still_open"] if p] if isinstance(entry.get("still_open"), list) else []
        if entry.get("request_id"):
            # Act's own lines. One of a waiver that doesn't count isn't shown
            points = responses.waivers(entry) + [point for point in points if point.startswith("Open: ")]
        else:
            points = [f"Still open: {point}" for point in points]
        lines = [f"Request: {line_of(entry.get('action'))}, {line_of(entry.get('time'))}", f"Summary: {line_of(entry.get('summary') or '-')}", *points]
        blocks += ["## An earlier request", quoted("\n".join(lines)), ""]
    return "\n".join(blocks)


def line_of(value):
    return " ".join(str(value).split())


def standards(repo, ref, token):
    """The repository's own instructions, from the base branch: the PR can't change what it's judged by."""
    found = {}
    for name in STANDARDS:
        text = api("GET", f"repos/{pr.ORG}/{repo}/contents/{name}?ref={url_quote(ref, safe='')}", token, accept="application/vnd.github.raw", raw=True, errors="replace")
        # One that is a link to another may come as that one's name, and a copy says nothing new
        if text and text.strip() not in STANDARDS and text not in found.values():
            found[name] = text
    return "".join(f"# {name}\n\n{text}\n" for name, text in found.items())


def guidelines(triage, token):
    text = api("GET", f"repos/{triage}/contents/CLAUDE.md", token, accept="application/vnd.github.raw", raw=True, errors="replace") or ""
    part = re.search(r"^## How to review\n.*?(?=^## |\Z)", text, re.M | re.S)
    if not part:
        raise RuntimeError("CLAUDE.md has no review rules")
    return part[0]


def public(name):
    """A file of the published shared memory, or nothing. Fetched without a token: it's another host."""
    try:
        with urllib.request.urlopen(MEMORY + name, timeout=30) as answer:
            return answer.read().decode(errors="replace")
    except (OSError, http.client.HTTPException, ValueError):
        return ""


def fetch_diff(repo, number, token):
    """The PR's diff, and what pr.md has to say about it."""
    try:
        diff = api("GET", f"repos/{pr.ORG}/{repo}/pulls/{number}", token, accept="application/vnd.github.diff", raw=True, errors="replace") or ""
    except RuntimeError as err:
        if getattr(err.__cause__, "code", None) != 406:
            raise
        return "", ["`pr.diff` is empty: the diff is too large to be read."]
    data = diff.encode(errors="replace")
    if len(data) <= MAX_DIFF:
        return diff, []
    return data[:MAX_DIFF].rsplit(b"\n", 1)[0].decode() + "\n", ["`pr.diff` was cut: it holds only the first part of the diff."]


def git_env():
    """The environment every git call here runs in: no config, no prompts, no token."""
    return {**{name: os.environ[name] for name in GIT_KEEPS if name in os.environ},
            "GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": os.devnull, "GIT_TERMINAL_PROMPT": "0"}


def run_git(env, *args, check=True, stdin=None):
    """git with the hardened options; the completed process. Its own words may hold text of the PR, so a failure says only that git failed."""
    try:
        return subprocess.run([*GIT, *args], env=env, input=stdin, stdin=subprocess.DEVNULL if stdin is None else None, capture_output=True, check=check, timeout=GIT_SECONDS)
    except (OSError, subprocess.SubprocessError):
        raise RuntimeError("git failed") from None


def fetch_code(repo, number, head, folder, conflicted=False):
    """Put the PR merged onto its base into a folder, or its head when GitHub's merge isn't of this head. True when merged.
    Unless GitHub found conflicts, a merge that isn't of this head yet is waited for over MERGE_WAITS."""
    env = git_env()
    url = f"{HOST}/{pr.ORG}/{repo}.git"

    def git(*args):
        return run_git(env, *args).stdout.decode(errors="replace")

    def twice(*args):
        try:
            return git(*args)
        except RuntimeError:
            time.sleep(WAITS[0])
            return git(*args)

    with tempfile.TemporaryDirectory() as store:  # beside the box, so nothing of git is ever in it
        at = ["--git-dir", store]
        git("init", "-q", "--bare", "--template=", store)
        # Before any .gitattributes: the PR's own must not decide how its files look
        Path(store, "info").mkdir(exist_ok=True)
        Path(store, "info", "attributes").write_bytes(ATTRIBUTES.encode())

        def fetch(what):
            twice(*at, "fetch", "-q", "--depth=1", "--no-tags", "--no-recurse-submodules", "--no-auto-gc", url, what)
            return git(*at, "cat-file", "commit", "FETCH_HEAD")

        merge = f"refs/pull/{number}/merge"
        merged = False
        for wait in (0, *(() if conflicted else MERGE_WAITS)):
            if wait:
                time.sleep(wait)
            if merge in twice(*at, "ls-remote", url, merge).split():
                parents = re.findall(r"^parent ([0-9a-f]{40})$", fetch(merge).split("\n\n", 1)[0], re.M)
                merged = len(parents) == 2 and parents[1] == head
            if merged:
                break
        if not merged:
            fetch(head)
        folder.mkdir()
        git(*at, "--work-tree", str(folder), "checkout", "-q", "-f", "--detach", "FETCH_HEAD")
    return merged


def applies_to(repo, branch, diff_text, folder):
    """Whether the diff applies to the branch: None when the repository has no such branch. The branch is put into a folder (a depth-1
    checkout, fetched as fetch_code does) and `git apply --check` tries the diff on it; nothing is applied, and nothing of the PR is run."""
    env = git_env()
    url = f"{HOST}/{pr.ORG}/{repo}.git"
    with tempfile.TemporaryDirectory() as store:
        at = ["--git-dir", store]
        run_git(env, "init", "-q", "--bare", "--template=", store)
        Path(store, "info").mkdir(exist_ok=True)
        Path(store, "info", "attributes").write_bytes(ATTRIBUTES.encode())
        ref = f"refs/heads/{branch}"
        if ref not in run_git(env, *at, "ls-remote", url, ref).stdout.decode(errors="replace").split():
            return None
        run_git(env, *at, "fetch", "-q", "--depth=1", "--no-tags", "--no-recurse-submodules", "--no-auto-gc", url, ref)
        folder.mkdir()
        run_git(env, *at, "--work-tree", str(folder), "checkout", "-q", "-f", "--detach", "FETCH_HEAD")
        done = run_git(env, "-C", str(folder), *at, "--work-tree", ".", "apply", "--check", "-", check=False, stdin=diff_text.encode())
        return done.returncode == 0


def main():
    try:
        env, box = os.environ, Path(os.environ["BOT_BOX"])
        request = load_request(env)
        if not re.fullmatch(r"[A-Za-z0-9][\w.-]*", env["WRITER_MODEL"], re.A):
            raise RuntimeError("WRITER_MODEL isn't a model's name")
        if env["ONLY_DRAFT"] not in ("true", "false"):
            raise RuntimeError("ONLY_DRAFT is neither true nor false")
        gathered = gather(request, box, env["READ_TOKEN"], env["ONLY_DRAFT"] == "true")
        left = (box / "request.json").exists()
        if left:
            put(box, "model.txt", env["WRITER_MODEL"])
        Path(env["GATHERED"]).write_text(json.dumps(gathered))
        with open(env["GITHUB_OUTPUT"], "a") as output:
            output.write(f"write={'true' if left else 'false'}\n")
    except Exception as err:
        # Its own words may hold text of the PR
        print(f"gathering failed: {type(err).__name__} {getattr(err.__cause__, 'code', '')}".rstrip())
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
