#!/usr/bin/env python3
"""Find new PR comments aimed at Bot-MArley, handle the simple commands, and start what answers the rest.

Runs every few minutes, and on the event sent when someone writes to the bot, from the reply-poller workflow.
No AI here: commands are matched exactly, and everything else is passed on as comment IDs, never as text. Replies and rechecks go
where COMMANDS_BY says: to the responder (claude), to respond.yml as requests (github), or to the responder with a dry run of
respond.yml beside it (shadow). Reviews and approvals go where REVIEWS_BY says: to the responder (claude), to review.yml as requests (github), or
to the responder with a shadow review of review.yml beside it (shadow).

Environment:
  BOT_TOKEN              Bot-MArley's token: reads comments and repo permissions, adds reactions, posts command replies
  STATE_TOKEN            token with contents:write and actions:write on this repo, for the poller-state branch and respond.yml
  GITHUB_REPOSITORY      this repo (music-assistant/ai-agents)
  RESPONDER_FIRE_URL     the responder routine's API trigger URL (optional: without it nothing is fired)
  RESPONDER_FIRE_TOKEN   its token
  ALARM_WEBHOOK_URL      Discord webhook for alarms (optional: without it nothing is sent)
  COMMANDS_BY            who answers replies and rechecks: claude (the responder; also when unset or anything else), shadow
                         (the responder, and a dry run of respond.yml beside it) or github (respond.yml)
  REVIEWS_BY             who answers reviews and approvals: claude (the responder; also when unset or anything else), shadow (the responder,
                         and a review is also dispatched to review.yml, which saves its review and posts nothing) or github (review.yml, as
                         requests like those of respond.yml)
  PUSHES_BY              github, with REVIEWS_BY github too: the gate reviews new heads on Actions, and their attempts count in the legs'
                         health (read from gate.json); anything else: they don't
  DRY_RUN=1              print what would happen, change nothing
  POLL_SINCE             ISO time to look back to instead of the saved one (for testing)
"""
import base64
import http.client
import json
import os
import re
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone

import responses
import review_checks
from bump_check import GREEN
from requests_state import (ACTIONS, APPROVE_MOVED_LINE, BOUND, REVIEW_ACTIONS, add_comment, current_outcome, due_posted_without,
                            failure_step, hand_over, held, is_last, is_retry, next_step, note_legs, note_posted_without, note_writer, pr_of,
                            request_id, workflow_of)

ORG = "music-assistant"
REPOS = ["server", "frontend", "models", "client", "home-assistant-addon", "aioslimproto", "aiosonos", "support", "mobile-app", "desktop-app", "local-audio-addon"]
DEFAULT_BRANCHES = {"server": "dev", "frontend": "main", "models": "main"}  # the repos whose PRs the bot approves and merges on request
REQUIRED_CHECKS = {"server": ("lint", "test"), "frontend": ("Test and Lint", "Verify")}  # models requires none (Ruling U10)
BOT_ID = 344840164
STATE_BRANCH, STATE_PATH = "poller-state", "poller.json"
MAX_FIRES_PER_HOUR = 20
MAX_REPLY_FIRES_PER_HOUR = 10  # leaves room for maintainers' commands
MAX_FIRES_PER_PR_PER_HOUR = 3
MIN_GAP = timedelta(minutes=10)
OVERLAP = timedelta(minutes=2)
MAX_LOOKBACK = timedelta(hours=24)  # after an outage, don't act on older comments
PENDING_TTL = timedelta(hours=24)
FRESH = timedelta(minutes=30)  # an approve or merge older than this is not bound to the PR's head as it is now
MAX_TRIES = 3  # polls in a row that can't list a repo, or tries at a comment, before the maintainers are told
RETRY_GAP = timedelta(minutes=5)  # between two counted tries at a comment
REQUESTS_TIME = timedelta(seconds=90)  # what following and starting requests may take of a poll, which has four minutes
MAX_REFUSALS = 3  # dispatches in a row GitHub may refuse before a poll stops starting requests
NOTIFY_LIMIT = 1900  # characters in one alarm message
GAVE_UP = f"Bot-MArley couldn't handle these comments (after {MAX_TRIES} tries or 24 hours):"
DROPPED = "Bot-MArley dropped these requests (held for more than 24 hours, or their PR can't be found):"
UNANSWERED = "Bot-MArley couldn't tell these people their PR had closed before their request was handled:"
UNFINISHED = "Bot-MArley couldn't finish answering these comments:"
NOT_YET = ("I can't review this yet: the `Bot-MArley / Contribution` check on this PR says what's missing. "
           "I'll review it once that check passes, or when a maintainer asks me to.")
NOT_CHECKED = "I haven't looked at this new PR yet. That happens within the hour, and no command is needed."
LOST_LINE = "I couldn't finish answering this. A maintainer has been told."
MOVED_LINE = "The PR kept changing while I was checking it. Please ask again when it has settled."
UNREADABLE = (f"Bot-MArley couldn't read the comments of some repos in {MAX_TRIES} polls in a row. "
              "It keeps trying, and catches up on the last 24 hours once it can. The repos:")

# Commands start a line. review/recheck may be followed by words ("review this"); the others must stand alone,
# so "@Bot-MArley start by fixing X" is a reply, not a command.
COMMAND = re.compile(
    r"^[ \t]*@bot-marley[ \t]+(?:(review[ \t]+again|add[ \t]+to[ \t]+board|link[ \t]+(?:to[ \t]+)?backlog[ \t]*#\d+|stop|start|help|approve|merge)[ \t]*(?:[.!][ \t]*)?$|(review|recheck)\b(?![-\w]))",
    re.I | re.M)
LINK = re.compile(r"^[ \t]*@bot-marley[ \t]+link[ \t]+(?:to[ \t]+)?backlog[ \t]*#(\d+)[ \t]*(?:[.!][ \t]*)?$", re.I | re.M)
MENTION = re.compile(r"@bot-marley\b", re.I)
LOGIN = re.compile(r"[A-Za-z0-9][A-Za-z0-9-]*[ \t]*")
FENCED = re.compile(r"^[ \t]*(```|~~~).*?^[ \t]*\1[ \t]*$", re.M | re.S)
AUTHOR_COMMANDS = {"review", "recheck", "help"}
PRIORITY = {"review_again": 5, "review": 4, "approve": 3, "recheck": 2, "reply": 1}

NOTE = "> [!NOTE]\n> This comment was posted by Bot-MArley on behalf of the Music Assistant maintainers."
# The last line of the comment that tells a newcomer what their PR needs (publish_contribution.py)
CONTRIBUTION_MARK = "<!-- marley-contribution -->"
# The one of post-review.sh, above what the writer answers
WRITER_NOTE = "> [!NOTE]\n> This comment was written with AI and posted by Bot-MArley on behalf of the Music Assistant maintainers."
# How a post the writer wrote starts, with the wording of the posts before 2026-12-22 too
WRITER_STARTS = (f"{WRITER_NOTE}\n\n", f"{WRITER_NOTE.replace('with AI', 'by Claude')}\n\n")
HELP = """Commands (on a line of their own):

- `@Bot-MArley review` runs a full review of this PR now.
- `@Bot-MArley review again` forces a fresh review of the current commit (maintainers only).
- `@Bot-MArley recheck` checks the earlier requested changes against the latest commit.
- `@Bot-MArley stop` / `@Bot-MArley start` mutes or unmutes the bot on this PR (maintainers only).
- `@Bot-MArley approve` approves the current commit of your own PR within a few minutes if its review is clean (I review it first if I haven't). Repo admins only, on server PRs into dev, where it also works outside the auto-approval rules except for dependency changes and new providers, and on frontend and models PRs into main. It doesn't merge: use `merge` for that.
- `@Bot-MArley merge` merges the PR once its current commit is approved, by the review or a maintainer, and its checks are green. A repo admin can ask on their own PR. Server PRs into dev go to the merge queue, and the codeowners of the one provider it changes can ask too; a change to a manifest's codeowners, tier or support URL needs a maintainer to merge it. Frontend and models PRs into main are squash-merged, and maintainers can ask too.
- `@Bot-MArley add to board` has me write up a backlog issue for this PR, add it to the board and link it here (maintainers only).
- `@Bot-MArley link backlog#N` links this PR to that backlog item and moves the item to In Progress if it's in Later or Next (maintainers only).
- `@Bot-MArley help` shows this list.

The PR's author can use `review`, `recheck` and `help`; maintainers can use all of them except `approve` and `merge`, which have their own rules above. When the PR's author or a maintainer replies to the bot, they get an answer within a few minutes."""

DRY = os.environ.get("DRY_RUN") == "1"
NOW = datetime.now(timezone.utc)
CALLS_LEFT = {}  # per token, what GitHub last said is left of its hourly API calls


def clock():
    return datetime.now(timezone.utc)


def log(msg):
    print(msg, flush=True)


def api(method, path, token, body=None, accept="application/vnd.github+json", raw=False, errors="strict"):
    """Call the GitHub REST API. Returns None on 404; raises RuntimeError on other errors. errors is for the bytes of a raw answer."""
    url = path if path.startswith("http") else f"https://api.github.com/{path}"
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method, headers={
        "Authorization": f"Bearer {token}",
        "Accept": accept,
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "ai-agents-poller",
    })
    def note_calls_left(headers):
        CALLS_LEFT[token] = headers.get("x-ratelimit-remaining") or CALLS_LEFT.get(token)

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            note_calls_left(resp.headers)
            payload = resp.read()
    except urllib.error.HTTPError as err:
        note_calls_left(err.headers)
        if err.code == 404:
            return None
        raise RuntimeError(f"{method} {url}: {err.code} {err.read()[:300]!r}") from err
    except (OSError, http.client.HTTPException) as err:  # URLError, TimeoutError, a reset or cut-off connection
        raise RuntimeError(f"{method} {url}: {err}") from err
    if raw:
        return payload.decode(errors=errors)
    return json.loads(payload) if payload else {}


def paged(path, token):
    page = 1
    while True:
        sep = "&" if "?" in path else "?"
        items = api("GET", f"{path}{sep}per_page=100&page={page}", token) or []
        yield from items
        if len(items) < 100:
            return
        page += 1


def notify(text):
    """Post to the alarm webhook, without pinging anyone. Never raises. True when Discord took it, or there is no webhook."""
    url = os.environ.get("ALARM_WEBHOOK_URL")
    if DRY or not url:
        return True
    try:
        req = urllib.request.Request(url, method="POST", headers={"Content-Type": "application/json", "User-Agent": "ai-agents-poller"},
                                     data=json.dumps({"content": text[:NOTIFY_LIMIT], "allowed_mentions": {"parse": []}}).encode())
        urllib.request.urlopen(req, timeout=15).close()
        return True
    except (OSError, ValueError, http.client.HTTPException) as err:
        log(f"warning: the alarm webhook failed: {type(err).__name__}")  # the message can hold the webhook's path
        return False


def notify_list(intro, items):
    """Send the intro and the items, in as many messages as the limit needs, splitting between items. True when all were taken."""
    taken = True
    message = intro
    for item in items:
        if message != intro and len(message) + len(item) + 2 > NOTIFY_LIMIT:
            taken = notify(message) and taken
            message = intro
        message += f"{', ' if message != intro else ' '}{item}"
    if message != intro:
        taken = notify(message) and taken
    return taken


def parse_time(value):
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def is_bot(user):
    if not user:
        return True  # deleted account
    return user.get("id") == BOT_ID or user.get("type") == "Bot" or user.get("login", "").endswith("[bot]")


def is_contribution_note(comment):
    """Whether this is the bot's comment about the contribution check, not an answer or review of its own."""
    text = (comment.get("body") or "").replace("\r\n", "\n").strip()
    return (comment.get("user") or {}).get("id") == BOT_ID and text.startswith(f"{NOTE}\n\n") and text.endswith(f"\n{CONTRIBUTION_MARK}")


def find_command(body):
    """The first command in a comment, ignoring fenced code blocks, as review/review_again/recheck/stop/start/help/approve/merge/add_to_board/link."""
    match = COMMAND.search(FENCED.sub("", body.replace("\r\n", "\n")))
    if not match:
        return None
    name = re.sub(r"\s+", "_", (match.group(1) or match.group(2)).lower())
    return "link" if name.startswith("link") else name


def link_issue(body):
    """The backlog issue number in a comment's first `@Bot-MArley link backlog#N`."""
    match = LINK.search(FENCED.sub("", body.replace("\r\n", "\n")))
    return int(match.group(1)) if match else None


def position(state, repo):
    """Where to read a repo's comments from: its saved position, else the global one, never older than MAX_LOOKBACK."""
    if os.environ.get("POLL_SINCE"):
        return parse_time(os.environ["POLL_SINCE"])
    saved = state.get("positions", {}).get(repo) or state["last_seen"]
    return max(parse_time(saved), NOW - MAX_LOOKBACK)


def pr_key(repo, kind, comment):
    """repo#number of the PR a comment is on, from its own URLs; None for a comment on an issue."""
    if kind == "review":
        number = (comment.get("pull_request_url") or "").rsplit("/", 1)[-1]
        return f"{repo}#{number}" if number.isdigit() else None
    match = re.search(r"/pull/(\d+)", comment.get("html_url") or "")
    return f"{repo}#{match.group(1)}" if match else None


def sent_at(source):
    """When a (kind, comment) was sent. An inline comment is sent with its review, which is its updated_at."""
    kind, comment = source
    return parse_time(kind == "review" and comment.get("updated_at") or comment["created_at"])


def list_comments(repo, since, token):
    """A repo's issue and review comments since a time, as (kind, comment); raises RuntimeError when it can't list them."""
    since_param = (since - OVERLAP).strftime("%Y-%m-%dT%H:%M:%SZ")
    sources = [("issue", c) for c in paged(f"repos/{ORG}/{repo}/issues/comments?since={since_param}&sort=created&direction=asc", token)]
    sources += [("review", c) for c in paged(f"repos/{ORG}/{repo}/pulls/comments?since={since_param}&sort=created&direction=asc", token)]
    return sources


# --- state on the poller-state branch -------------------------------------------------------------

def load_state(repo, token):
    first_run = {"last_seen": (NOW - timedelta(minutes=10)).isoformat(), "fires": [], "muted": [],
                 "pending": {}, "seen": [], "author_reviews": [], "positions": {}, "list_failures": {}, "failed": {}, "reports": {}}
    if not api("GET", f"repos/{repo}/branches/{STATE_BRANCH}", token):
        return first_run, None
    meta = api("GET", f"repos/{repo}/contents/{STATE_PATH}?ref={STATE_BRANCH}", token)
    if not meta:
        raise RuntimeError(f"{STATE_BRANCH} exists but {STATE_PATH} can't be read; not starting from scratch")
    return json.loads(base64.b64decode(meta["content"])), meta["sha"]


class StateStore:
    def __init__(self, repo, token):
        self.repo, self.token = repo, token
        self.state, self.sha = load_state(repo, token)

    def save(self):
        if DRY:
            return
        if not self.sha and not api("GET", f"repos/{self.repo}/branches/{STATE_BRANCH}", self.token):
            main = api("GET", f"repos/{self.repo}/git/ref/heads/main", self.token)["object"]["sha"]
            api("POST", f"repos/{self.repo}/git/refs", self.token, {"ref": f"refs/heads/{STATE_BRANCH}", "sha": main})
        body = {"message": "Update poller state", "branch": STATE_BRANCH,
                "content": base64.b64encode(json.dumps(self.state, indent=1).encode()).decode()}
        if self.sha:
            body["sha"] = self.sha

        def put():
            self.sha = api("PUT", f"repos/{self.repo}/contents/{STATE_PATH}", self.token, body)["content"]["sha"]

        try:
            put()
        except Exception as err:
            if getattr(err.__cause__, "code", None) == 409:
                raise  # the state on the branch isn't the one this poll started from
            log(f"warning: saving the state failed, trying once more: {err}")
            put()


def names_in(text, heading):
    """The logins listed (comma-separated, or one alone on its line) under a "## {heading}" section of CLAUDE.md."""
    marker = f"## {heading}\n"
    section = text.split(marker, 1)[1].split("\n## ", 1)[0] if marker in text else ""
    lines = [line for line in section.splitlines() if ("," in line or LOGIN.fullmatch(line)) and not line.lstrip().startswith(("The ", "-"))]
    return {name.strip().lower() for line in lines for name in line.split(",") if name.strip()}


def team_list(repo, token):
    text = api("GET", f"repos/{repo}/contents/CLAUDE.md", token, accept="application/vnd.github.raw", raw=True) or ""
    return names_in(text, "Maintainers")


def role_of(login, author, team):
    """maintainer, author or other: lets the responder answer a maintainer as one."""
    login = login.lower()
    if login in team:
        return "maintainer"
    return "author" if login == (author or "").lower() else "other"


def permission_on(login, repo, token):
    """login's permission on a repo (admin, maintain, write, triage, read), or None."""
    permission = api("GET", f"repos/{ORG}/{repo}/collaborators/{login}/permission", token)
    return (permission or {}).get("permission")


def is_repo_admin(login, repo, token):
    return permission_on(login, repo, token) == "admin"


# --- merge on request (queue-merge.yml uses these too) -------------------------------------------

AUTHORITY_KEYS = ("codeowners", "tier", "support_url")  # who speaks for a provider; a maintainer merges changes to them
PROVIDER_PATH = re.compile(r"(?:music_assistant|tests)/providers/([a-z0-9_]+)/")


def provider_of(files):
    """The one provider folder every changed file of a server PR is in (old names of renames included), else None."""
    paths = [p for f in files for p in (f["filename"], f.get("previous_filename")) if p]
    names = {m.group(1) if (m := PROVIDER_PATH.match(p)) else None for p in paths}
    return names.pop() if len(names) == 1 else None


def owned_provider(files):
    """The one provider a PR's provider files are in, ignoring shared files: the one whose codeowners may ask."""
    return provider_of([f for f in files if PROVIDER_PATH.match(f["filename"])])


def is_codeowner(login, manifest, team):
    """Whether login is a codeowner in this manifest; where @music-assistant is one, every maintainer is."""
    owners = {o.lstrip("@").lower() for o in (manifest or {}).get("codeowners", [])}
    return login.lower() in owners or ("music-assistant" in owners and login.lower() in team)


def merge_refusals(login, pr, files, base_manifest, head_manifest, team, admin):
    """Why login may not ask for this server, frontend or models PR to be merged; empty when they may. Approval and CI are checked
    separately."""
    repo = pr["base"]["repo"]["name"]
    if pr["base"]["ref"] != DEFAULT_BRANCHES[repo]:
        return [f"it isn't a PR into {DEFAULT_BRANCHES[repo]}"]
    if admin and login.lower() == pr["user"]["login"].lower():
        return []  # a repo admin's own PR
    if repo != "server":
        return [] if login.lower() in team else ["only a maintainer, or a repo admin on their own PR, can ask"]
    if not is_codeowner(login, base_manifest, team):
        return ["only the codeowners of the one provider it changes (from its manifest on the base branch), "
                "or a repo admin on their own PR, can ask"]
    if not provider_of(files):
        return ["it changes files outside that provider's folders"]
    if not head_manifest:
        return ["it removes the provider's manifest"]
    changed = [k for k in AUTHORITY_KEYS if base_manifest.get(k) != head_manifest.get(k)]
    return [f"it changes the manifest's {', '.join(changed)}"] if changed else []


def checks_of(runs):
    """The head's check runs as {name: conclusion, or None while running}. A name run more than once takes its worst run's,
    and success when all of them are green and one succeeded."""
    def rank(conclusion):
        return 0 if conclusion in GREEN - {"success"} else 1 if conclusion == "success" else 2 if conclusion is None else 3
    found = {}
    for run in runs:
        if run["name"] not in found or rank(run.get("conclusion")) > rank(found[run["name"]]):
            found[run["name"]] = run.get("conclusion")
    return found


def changes_requested(reviews, team):
    """Whether a maintainer's latest review asks for changes, which holds, as on GitHub, until they approve or it's dismissed."""
    latest = {}
    for review in sorted(reviews, key=lambda r: r.get("submitted_at") or ""):
        login = ((review.get("user") or {}).get("login") or "").lower()
        if login in team and review.get("state") in ("APPROVED", "CHANGES_REQUESTED", "DISMISSED"):
            latest[login] = review["state"]
    return "CHANGES_REQUESTED" in latest.values()


def checks_off(repo, checks):
    """What keeps a merge on request waiting for CI, from the head's check runs as {name: conclusion, or None while running}:
    {label: conclusion, None while running, or "" when not reported}, empty when green. A repo's required checks must succeed; without
    any (models), every check run must be green, and one at least (Ruling U10), labelled CI, since a PR can name its own checks."""
    if repo in REQUIRED_CHECKS:
        return {name: checks.get(name, "") for name in REQUIRED_CHECKS[repo] if checks.get(name) != "success"}
    if not checks:
        return {"CI": ""}
    off = [conclusion for conclusion in checks.values() if conclusion not in GREEN]
    return {"CI": next((c for c in off if c is not None), None)} if off else {}


def manifest_at(name, ref, token):
    """A server provider's manifest.json at a branch or commit, or None if it doesn't exist there."""
    text = api("GET", f"repos/{ORG}/server/contents/music_assistant/providers/{name}/manifest.json?ref={ref}", token,
               accept="application/vnd.github.raw", raw=True)
    return json.loads(text) if text else None


# --- GitHub writes (skipped in dry runs) ---------------------------------------------------------

def react(token, repo, comment, kind):
    path = (f"repos/{ORG}/{repo}/pulls/comments/{comment['id']}/reactions" if kind == "review"
            else f"repos/{ORG}/{repo}/issues/comments/{comment['id']}/reactions")
    if DRY:
        log(f"[dry run] would react 👀 to {comment['html_url']}")
        return
    try:
        api("POST", path, token, {"content": "eyes"})
    except RuntimeError as err:
        log(f"warning: reaction failed: {err}")


def marker(request_id, head, part):
    """The hidden last line of an answer, so a repeated attempt can see it was already posted."""
    return f"<!-- marley {request_id} {head or '-'} {part} -->"


def answered_head(token, repo, pr, kind, comment, part):
    """The head the bot's answer to this comment for this part names ("-" for none), or None if it hasn't posted that answer."""
    path = f"repos/{ORG}/{repo}/pulls/{pr}/comments" if kind == "review" else f"repos/{ORG}/{repo}/issues/{pr}/comments"
    # The responder writes under the same account, so only the exact form of answer() counts
    start = f"{NOTE}\n\n@{comment['user']['login']} "
    last = re.compile(rf"<!-- marley {kind}-{comment['id']} ([0-9a-f]{{40}}|-) {re.escape(part)} -->")
    for c in paged(path, token):
        text = (c.get("body") or "").replace("\r\n", "\n").strip()
        if (c.get("user") or {}).get("id") == BOT_ID and text.startswith(start) and (found := last.fullmatch(text.rsplit("\n", 1)[-1])):
            return found.group(1)
    return None


def posts_of(rid, issue_comments, review_comments):
    """The bot's answers to a request among a PR's comments, as {part: link}, whatever head their markers name."""
    last = re.compile(rf"<!-- marley {re.escape(rid)} (?:[0-9a-f]{{40}}|-) (\S+) -->")
    found = {}
    for c in [*issue_comments, *review_comments]:
        text = (c.get("body") or "").replace("\r\n", "\n").strip()
        match = last.fullmatch(text.rsplit("\n", 1)[-1])
        if not match or (c.get("user") or {}).get("id") != BOT_ID or not text.startswith(WRITER_STARTS):
            continue
        # A part counts only in its own place
        root = c.get("in_reply_to_id")
        if match[1] in ((f"thread-{root}",) if root else () if c.get("pull_request_url") else ("conversation", "recheck")):
            found.setdefault(match[1], c["html_url"])
    return found


def acted(rid, head, items):
    """Whether review.yml's act answered a request on this head: a comment or review of the bot's whose marker names the request, the
    head and one of act's parts."""
    last = re.compile(rf"<!-- marley {re.escape(rid)} {re.escape(head)} (?:review|approval|followup-\d+|line|link|approval-waits|approval-refused) -->")
    for c in items:
        text = (c.get("body") or "").replace("\r\n", "\n").strip()
        if (c.get("user") or {}).get("id") == BOT_ID and text.startswith(WRITER_STARTS) and last.fullmatch(text.rsplit("\n", 1)[-1]):
            return True
    return False


def answer(token, repo, pr, comment, kind, text, part="answer", head=None, once=True):
    """Reply to a comment, once unless once is False; raises RuntimeError when the reply can't be posted."""
    mark = marker(f"{kind}-{comment['id']}", head, part)
    # Mention whoever asked, so GitHub notifies them
    body = {"body": f"{NOTE}\n\n@{comment['user']['login']} {text}\n\n{mark}"}
    path = (f"repos/{ORG}/{repo}/pulls/{pr}/comments/{comment.get('in_reply_to_id') or comment['id']}/replies"
            if kind == "review" else f"repos/{ORG}/{repo}/issues/{pr}/comments")
    if DRY:
        log(f"[dry run] would answer {comment['html_url']}: {text.splitlines()[0]}")
        return
    if once and answered_head(token, repo, pr, kind, comment, part) is not None:
        return
    if api("POST", path, token, body) is None:
        raise RuntimeError(f"answering {comment['html_url']}: {path} not found")


def closed_line(pr, name):
    how = "merged" if pr.get("merged_at") else "closed"
    return f"This PR was {how} before I got to your `{name.replace('_', ' ')}`, so there's nothing left to do."


def fire(payload):
    url, token = os.environ.get("RESPONDER_FIRE_URL"), os.environ.get("RESPONDER_FIRE_TOKEN")
    if DRY:
        log(f"[dry run] would wake the responder: {json.dumps(payload)}")
        return True
    if not url or not token:
        log("RESPONDER_FIRE_URL / RESPONDER_FIRE_TOKEN not set; keeping the event pending")
        return False
    req = urllib.request.Request(url, method="POST", data=json.dumps({"text": json.dumps(payload)}).encode(), headers={
        "Authorization": f"Bearer {token}",
        "anthropic-beta": "experimental-cc-routine-2026-04-01",
        "anthropic-version": "2023-06-01",
        "Content-Type": "application/json",
    })
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            log(f"woke the responder for {payload['repo']}#{payload['pr']} ({payload['action']}): {resp.read()[:200]!r}")
        return True
    except urllib.error.HTTPError as err:
        log(f"warning: firing the responder failed: {err.code} {err.read()[:300]!r}")
    except (OSError, http.client.HTTPException) as err:  # URLError, TimeoutError, a reset or cut-off connection
        log(f"warning: firing the responder failed: {err}")
    return False


def asked_in(event, entry):
    """A comment of a wake-up or request, as answer() takes it."""
    anchor = f"discussion_r{entry['id']}" if entry["kind"] == "review" else f"issuecomment-{entry['id']}"
    return {"id": entry["id"], "user": {"login": entry["by"]}, "in_reply_to_id": entry["thread"],
            "html_url": f"https://github.com/{ORG}/{event['repo']}/pull/{event['pr']}#{anchor}"}


def tell_closed(token, event, pr, report):
    """Tell whoever asked that the PR closed before their command was handled; a reply gets nothing."""
    asked = [c for c in event["comments"] if c["by"] == event["requested_by"]]
    if event["action"] == "reply" or not asked:
        return
    last = asked[-1]
    comment = asked_in(event, last)
    try:
        answer(token, event["repo"], event["pr"], comment, last["kind"], closed_line(pr, event["action"]), part="closed")
    except Exception as err:
        log(f"warning: couldn't tell {last['by']} that {event['repo']}#{event['pr']} closed: {err}")
        report(UNANSWERED, comment["html_url"])


# --- requests: replies and rechecks answered by respond.yml ---------------------------------------

def commands_by():
    value = os.environ.get("COMMANDS_BY")
    return value if value in ("shadow", "github") else "claude"


def reviews_by():
    value = os.environ.get("REVIEWS_BY")
    return value if value in ("shadow", "github") else "claude"


def pushes_by():
    value = os.environ.get("PUSHES_BY")
    return value if value in ("shadow", "github") else "claude"


def triage_by():
    """Who takes the hourly actions: `github` (Actions), `shadow` (the routine, with Actions showing what it would do) or `off`."""
    value = os.environ.get("TRIAGE_BY")
    return value if value in ("shadow", "github") else "off"


def dashboard_by():
    """Whether Actions writes main's dashboard: only the exact value `github` says so, and it counts only with TRIAGE_BY=github."""
    return "github" if os.environ.get("DASHBOARD_BY") == "github" else "off"


TITLES = {"respond.yml": "Respond", "review.yml": "Review"}  # what a run of each is called until its request ID


def dispatch(workflow, request, rid, inputs, token):
    """Dispatch a workflow of this repo for a request. False when GitHub answered with an error; True also when the call was cut off and may have landed."""
    told = {k: request[k] for k in ("repo", "pr", "action", "head_sha", "requested_by", "comments")}
    inputs = {"repo": request["repo"], "pr": str(request["pr"]), "request_id": rid, **inputs,
              "request": base64.b64encode(json.dumps(told).encode()).decode()}
    path = f"repos/{os.environ['GITHUB_REPOSITORY']}/actions/workflows/{workflow}/dispatches"
    try:
        found = api("POST", path, token, {"ref": "main", "inputs": inputs}) is not None
    except Exception as err:
        log(f"warning: starting {rid} failed: {err}")
        return not isinstance(err.__cause__, urllib.error.HTTPError)
    if not found:
        log(f"warning: starting {rid} failed: {path} not found")
    return found


def wake_checks(request, token):
    """Wake the independent publisher. A missed dispatch leaves reconciliation to its schedule."""
    if (os.environ.get("SERVER_REVIEW_CHECKS") != "live" or request["repo"] != "server"
            or request["action"] not in REVIEW_ACTIONS + BOUND + ("push",)
            or request["pr"] not in review_checks.pilot(os.environ.get("SERVER_REVIEW_CHECK_PRS", ""))):
        return
    try:
        path = f"repos/{os.environ['GITHUB_REPOSITORY']}/actions/workflows/review-checks.yml/dispatches"
        if api("POST", path, token, {"ref": "main"}) is not None:
            return
    except RuntimeError:
        pass
    log("warning: review checks will reconcile on schedule")


def start(request, dry_run, token):
    """Dispatch the request's workflow: respond.yml, or review.yml for a review or an approve, which is never a dry run. False when GitHub
    answered with an error; True also when the call was cut off and may have landed."""
    rid, workflow = request_id(request), workflow_of(request)
    if DRY:
        log(f"[dry run] would start {rid}")
        return True
    inputs = {"attempt": str(request["attempt"]), "last": "true" if is_last(request, clock()) else "false"}
    if workflow == "review.yml":
        inputs.update(action=request["action"], shadow="false", head_sha=request["head_sha"])
    else:
        inputs["dry_run"] = "true" if dry_run else "false"
    found = dispatch(workflow, request, rid, inputs, token)
    if found:
        log(f"started {rid} attempt {request['attempt']}{' (dry run)' if dry_run else ''}")
        if not dry_run:
            wake_checks(request, token)
    return found


def start_review(payload, token):
    """Dispatch review.yml in shadow beside a wake-up. A shadow review is never retried, so it is always the last. A failure is logged and dropped."""
    rid = request_id(payload)
    if DRY:
        log(f"[dry run] would start {rid}")
        return True
    found = dispatch("review.yml", payload, rid, {"action": payload["action"], "attempt": "1", "last": "true", "head_sha": payload["head_sha"],
                                                  "shadow": "true"}, token)
    if found:
        log(f"started the shadow review {rid}")
    return found


def beyond_listing(request, runs):
    """Whether a started request's run can't be in a full listing of runs: it started before the oldest one listed."""
    return len(runs) >= 200 and parse_time(request["started_at"]) < min(parse_time(r["created_at"]) for r in runs)


def list_runs(token, workflow="respond.yml"):
    """The newest runs of a workflow, newest first; raises when they can't be listed."""
    path = f"repos/{os.environ['GITHUB_REPOSITORY']}/actions/workflows/{workflow}/runs?event=workflow_dispatch&per_page=100&page="
    runs = api("GET", f"{path}1", token)["workflow_runs"]
    return runs if len(runs) < 100 else runs + api("GET", f"{path}2", token)["workflow_runs"]


def run_of(rid, attempt, runs, title="Respond"):
    """The status of an attempt's run: queued, in_progress, completed, or None when it isn't listed. title: what the workflow calls its runs."""
    for run in runs:
        if run["display_title"] == f"{title} {rid} attempt {attempt}":
            # A run held by its concurrency group is pending, one held by GitHub waiting or requested
            return run["status"] if run["status"] in ("in_progress", "completed") else "queued"
    return None


def follow_requests(store, muted, pr_info, bot_token, deadline, report):
    """End the started requests that are finished, and make pending again those to start once more."""
    requests = store.state["requests"]
    started, runs = [(i, r) for i, r in requests.items() if r["status"] == "started"], None
    try:
        # Before any entry is read, so the entry of a run listed as ended is final
        runs = {w: list_runs(store.token, w) for w in sorted({workflow_of(r) for _, r in started})}
    except Exception as err:
        log(f"warning: couldn't list the runs of {', '.join(sorted({workflow_of(r) for _, r in started}))}: {err}")
        runs = None
    for text, key in due_posted_without(store.state["health"], NOW):
        report(f"{text}:", f"https://github.com/{ORG}/{key.replace('#', '/pull/')}")
    for rid, request in started:
        if clock() >= deadline:
            log("no time left for requests; the next poll looks at the rest")
            return
        if pr_of(request) in muted:
            log(f"dropping {rid} (muted)")
            del requests[rid]
            continue
        entry, step = None, "wait"
        too_old = parse_time(request["started_at"]) < NOW - PENDING_TTL
        if runs is not None or too_old:
            requests[rid] = requests.pop(rid)  # what was read longest ago comes first in the next poll
            try:
                entry = responses.find(responses.read(api, store.repo, request["repo"], request["pr"], store.token), rid)
                listed = None if runs is None else runs[workflow_of(request)]
                run = "queued" if listed is None else run_of(rid, request["attempt"], listed, TITLES[workflow_of(request)])
                if run is None and beyond_listing(request, listed):
                    run = "queued"  # not known to be gone; the 24-hour rule ends it
                step = next_step(request, entry, run, NOW)
            except Exception as err:
                log(f"warning: couldn't look at {rid}: {err}")
                runs = None  # the rest waits for the next poll
        if step == "wait":
            if not too_old:
                continue
            step = "give-up"
        if message := note_writer(store.state["health"], request, entry, NOW):
            report(*message)
        if workflow_of(request) == "review.yml":
            for message in note_legs(store.state["health"], request, entry, NOW):
                report(*message)
            note_posted_without(store.state["health"], request, entry)
        outcome = current_outcome(request, entry)
        if step == "again":
            if outcome == "moved":
                request["moved"] += 1
            else:
                if outcome == "incomplete" and (retry_at := failure_step(request, NOW)[1]):
                    request["retry_at"] = retry_at.isoformat()
                request["tries"] += 1
            request["status"] = "pending"
            continue
        if step == "give-up":
            give_up_request(bot_token, request, outcome, pr_info, report)
        elif outcome == "done" and request.get("author_review"):
            # Only a review that was posted counts as the author's one for this commit
            store.state["author_reviews"].append({"key": pr_of(request), "head_sha": request["head_sha"], "time": NOW.isoformat()})
        log(f"{rid} ended: {outcome or 'no answer'}")
        del requests[rid]


def follow_pushes(health, attempts, now):
    """Count the push attempts the gate has followed since the last poll in the legs' health, as follow_requests does for review requests.
    attempts: gate.json's list of {"request", "entry", "time"}: the request as it ran, and the fields of its entry. Returns what Discord
    has to be told, as (intro, item). The first time, nothing old is counted: it starts from the newest attempt."""
    seen = health.get("pushes_seen")
    if not seen:
        health["pushes_seen"] = max([parse_time(a["time"]) for a in attempts] + [now]).isoformat()
        return []
    messages, times = [], sorted({a["time"] for a in attempts if parse_time(a["time"]) > parse_time(seen)}, key=parse_time)
    for time in times:
        # The gate stamps the attempts of one run alike, so pushes_seen moves past a time only when every attempt with it is counted;
        # a group cut short is counted again whole, which counts a key twice to no effect
        for item in (a for a in attempts if a["time"] == time):
            messages += note_legs(health, item["request"], item["entry"], now)
            note_posted_without(health, item["request"], item["entry"])
        health["pushes_seen"] = time
    return messages


def gate_state(repo, token):
    """gate.json on gate-state, or None when it isn't there yet."""
    meta = api("GET", f"repos/{repo}/contents/gate.json?ref=gate-state", token)
    if not meta:
        return None
    raw = meta["content"] and base64.b64decode(meta["content"])
    if not raw:  # a file over 1 MB comes back without its content
        raw = api("GET", f"repos/{repo}/contents/gate.json?ref=gate-state", token, accept="application/vnd.github.raw", raw=True).encode()
    return json.loads(raw)


def contribution_wait(repo, token, key, opened):
    """What to answer an author whose PR's review waits for its contribution check (contribution.py), or None. A PR the check covers
    waits until the gate has looked at it. Nothing waits when the gate's state can't be read."""
    try:
        store = (gate_state(repo, token) or {}).get("contribution") or {}
        since = store.get("since", {}).get(key.split("#")[0])
        record = store.get("prs", {}).get(key)
        if record is None:
            return NOT_CHECKED if since and parse_time(opened) >= parse_time(since) else None
        return NOT_YET if record["status"] in ("missing", "decide") else None
    except Exception as err:
        log(f"warning: couldn't read the contribution check of {key}: {type(err).__name__}")
        return None


def gate_attempts(repo, token):
    """The push attempts the gate has followed, from gate.json on gate-state; None when it isn't there yet or can't be read."""
    try:
        gate = gate_state(repo, token)
        if gate is None:
            log("no gate.json on gate-state yet; no pushes to count")
            return None
        attempts = gate.get("attempts", [])
        return attempts if isinstance(attempts, list) else None
    except Exception as err:
        log(f"warning: couldn't read the push attempts the gate followed: {err}")
        return None


def give_up_request(token, request, outcome, pr_info, report):
    """Tell the PR, unless act has answered there or it's a reply on a PR that closed, and the maintainers, unless it's an approve the author
    pushed past, that a request won't be answered."""
    last = request["comments"][-1]
    comment = asked_in(request, last)
    if outcome != "incomplete":
        moved = APPROVE_MOVED_LINE if request["action"] in BOUND else MOVED_LINE
        text, part = (moved, "moved") if outcome == "moved" else (LOST_LINE, "failed")
        try:
            pr = pr_info(request["repo"], request["pr"], fresh=True) if request["action"] == "reply" else None
            talk = [list(paged(f"repos/{ORG}/{request['repo']}/{route}/{request['pr']}/comments", token)) for route in ("issues", "pulls")]
            answered = posts_of(request_id(request), *talk)
            if workflow_of(request) == "review.yml" and outcome != "moved" and not answered:
                # A move is told whatever act said on the head it moved from
                reviews = paged(f"repos/{ORG}/{request['repo']}/pulls/{request['pr']}/reviews", token)
                answered = acted(request_id(request), request["head_sha"], [*talk[0], *reviews])
            if (not pr or pr["state"] == "open") and not answered:
                answer(token, request["repo"], request["pr"], comment, last["kind"], text, part=part)
        except Exception as err:
            log(f"warning: couldn't tell {last['by']} that their request failed: {err}")
    if not (outcome == "moved" and request["action"] in BOUND):  # an approve dropped for a push is no failure
        report(UNFINISHED, comment["html_url"])


def start_requests(store, muted, pr_info, bot_token, deadline, report, team):
    """Start the pending requests, oldest first and those GitHub refused last, within the limits; each is saved as started before its dispatch."""
    requests, starts = store.state["requests"], store.state["starts"]
    pending = [(i, r) for i, r in requests.items() if r["status"] == "pending"]
    refused = 0  # in a row
    pending.sort(key=lambda item: (item[1]["attempt"] > 0 and not is_retry(item[1]), parse_time(item[1]["queued_at"])))
    for rid, request in pending:
        key, url = pr_of(request), f"https://github.com/{ORG}/{request['repo']}/pull/{request['pr']}"
        is_muted = key in muted
        if is_muted or parse_time(request["queued_at"]) < NOW - PENDING_TTL:
            log(f"dropping {rid} ({'muted' if is_muted else 'too old'})")
            del requests[rid]
            if not is_muted:
                report(DROPPED, url)
            continue
        if refused == MAX_REFUSALS or clock() >= deadline:
            continue  # the next poll tries the rest
        if held(request, starts, NOW, team):
            log(f"rate limit: keeping {rid} pending")
            continue
        try:
            pr = pr_info(request["repo"], request["pr"], fresh=True)
        except Exception as err:
            log(f"warning: couldn't check {key}: {err}")
            continue
        if not pr or pr["state"] != "open":
            log(f"dropping {rid} (PR {'closed' if pr else 'not found'})")
            del requests[rid]
            if pr:
                tell_closed(bot_token, request, pr, report)
            else:
                report(DROPPED, url)
            continue
        if request["action"] in BOUND and pr["head"]["sha"] != request["head_sha"]:
            # An approve is for the commit it was noted for, and never carried to another
            log(f"ending {rid} (the PR moved)")
            give_up_request(bot_token, request, "moved", pr_info, report)
            del requests[rid]
            continue
        # A poll that dies from here on leaves a started request without a run, which the next polls see
        request.update(status="started", attempt=request["attempt"] + 1, head_sha=pr["head"]["sha"], started_at=clock().isoformat())
        request.pop("retry_at", None)
        starts.append({"key": key, "time": NOW.isoformat(), "retry": is_retry(request), "by": request["requested_by"].lower()})
        store.save()
        if start(request, False, store.token):
            refused = 0
        else:
            refused += 1
            request["status"] = "pending"
            store.save()


# --- main ----------------------------------------------------------------------------------------

def main():
    triage_repo = os.environ["GITHUB_REPOSITORY"]
    bot_token, state_token = os.environ["BOT_TOKEN"], os.environ["STATE_TOKEN"]
    store = StateStore(triage_repo, state_token)
    state = store.state
    old_positions, old_last_seen = dict(state.get("positions", {})), state["last_seen"]
    positions, failures = {}, state.setdefault("list_failures", {})
    seen_order = list(state["seen"])
    seen = set(seen_order)
    muted = set(state["muted"])
    approvals = state.setdefault("approve_requests", {})
    merges = state.setdefault("merge_requests", {})
    boards = state.setdefault("board_requests", {})
    links = state.setdefault("link_requests", {})
    reports = state.setdefault("reports", {})
    requests = state.setdefault("requests", {})
    state.setdefault("starts", [])
    state.setdefault("health", {})
    mode = commands_by()
    team = team_list(triage_repo, state_token)
    if not team:
        log("warning: no Maintainers list found in CLAUDE.md; only PR authors can use commands")
    prs, bot_post_times, merge_targets = {}, {}, {}

    def pr_info(repo, number, fresh=False):
        key = (repo, number)
        if fresh or key not in prs:
            prs[key] = api("GET", f"repos/{ORG}/{repo}/pulls/{number}", bot_token)
        return prs[key]

    def merge_target(repo, number, pr):
        """A server PR's changed files, its one provider and that provider's manifest on the base branch."""
        key = (repo, number)
        if key not in merge_targets:
            files = list(paged(f"repos/{ORG}/{repo}/pulls/{number}/files", bot_token)) if repo == "server" else []
            provider = owned_provider(files)
            merge_targets[key] = (files, provider, manifest_at(provider, pr["base"]["ref"], bot_token) if provider else None)
        return merge_targets[key]

    def first_bot_post(repo, number):
        """When the bot first reviewed or commented in the PR conversation (a draft-for-testing ask is only a comment). What it says
        about the contribution check doesn't count: a question after that is for a maintainer."""
        key = (repo, number)
        if key not in bot_post_times:
            times = [parse_time(r["submitted_at"]) for r in paged(f"repos/{ORG}/{repo}/pulls/{number}/reviews", bot_token)
                     if (r.get("user") or {}).get("id") == BOT_ID and r.get("submitted_at")]
            times += [parse_time(c["created_at"]) for c in paged(f"repos/{ORG}/{repo}/issues/{number}/comments", bot_token)
                      if (c.get("user") or {}).get("id") == BOT_ID and not is_contribution_note(c)]
            bot_post_times[key] = min(times) if times else None
        return bot_post_times[key]

    def queue(repo, number, action, comment, login, kind, thread, head, author_review=False):
        """Add a comment to the PR's pending wake-up, keeping the most important action."""
        key = f"{repo}#{number}"
        entry = {"kind": kind, "id": comment["id"], "thread": thread, "by": login,
                 "role": role_of(login, pr_info(repo, number)["user"]["login"], team)}
        if (mode == "github" and action in ACTIONS) or (reviews_by() == "github" and action in REVIEW_ACTIONS + BOUND):
            add_comment(requests, repo, number, action, entry, login, head, NOW, author_review)
            return
        current = state["pending"].get(key)
        if current:
            current["comments"].append(entry)
            current["head_sha"] = head
            if PRIORITY[action] > PRIORITY[current["action"]]:
                current.update(action=action, requested_by=login, author_review=author_review)
            return
        state["pending"][key] = {"repo": repo, "pr": number, "action": action, "head_sha": head,
                                 "requested_by": login, "comments": [entry], "author_review": author_review,
                                 "queued_at": NOW.isoformat()}

    def handle(kind, comment, key, name, retry):
        repo, number = key.split("#")
        number = int(number)
        # An approve or merge is judged on one fresh read of the PR: its state, base, files and head
        pr = pr_info(repo, number, fresh=name in ("approve", "merge"))
        if not pr:
            raise RuntimeError(f"{key} not found")
        is_open = pr["state"] == "open"
        login, body = comment["user"]["login"], comment.get("body") or ""
        is_maintainer = login.lower() in team
        is_author = login.lower() == pr["user"]["login"].lower()
        thread_root = comment.get("in_reply_to_id") if kind == "review" else None
        head = pr["head"]["sha"]

        if name:
            if name == "approve":
                permission = permission_on(login, repo, bot_token)
                if permission is None:
                    raise RuntimeError(f"{login}'s permission on {repo} not found")
                allowed = permission == "admin"
            elif name == "merge":
                # Codeowners get an answer either way; the author and maintainers get told why not
                allowed = is_maintainer or is_author or is_codeowner(login, merge_target(repo, number, pr)[2], team)
            elif name in ("add_to_board", "link"):
                allowed = is_maintainer
            else:
                allowed = is_maintainer or (is_author and name in AUTHOR_COMMANDS)
            if not allowed:
                log(f"ignoring {name} from {login} on {key} (not allowed)")
                return

            def noted(part, text, commit=None):
                """Tell the writer. True when the request may be recorded, for this commit if one is given."""
                told = answered_head(bot_token, repo, number, kind, comment, part)
                if told is not None:
                    return commit is None or told == commit
                if commit and (retry or parse_time(comment["created_at"]) < NOW - FRESH):
                    answer(bot_token, repo, number, comment, kind,
                           f"I only saw your `{name}` now, and the PR may have changed since. Please ask again.", part="late")
                    return False
                answer(bot_token, repo, number, comment, kind, text.replace("{head}", (commit or "")[:7]), part=part,
                       head=commit, once=False)
                return True

            react(bot_token, repo, comment, kind)
            if not is_open:
                # Always acknowledge, even when the PR closed before this poll came round
                if name == "help":
                    answer(bot_token, repo, number, comment, kind, HELP)
                else:
                    answer(bot_token, repo, number, comment, kind, closed_line(pr, name))
                return
            if name == "stop":
                stop_pr(key, comment)
                answer(bot_token, repo, number, comment, kind, "Muted on this PR. `@Bot-MArley start` turns me back on.")
            elif name == "start":
                muted.discard(key)
                answer(bot_token, repo, number, comment, kind, "Unmuted on this PR.")
            elif name == "help":
                answer(bot_token, repo, number, comment, kind, HELP)
            elif key in muted:
                answer(bot_token, repo, number, comment, kind,
                       "I'm muted on this PR. A maintainer can turn me back on with `@Bot-MArley start`.")
            elif name == "approve" and repo not in DEFAULT_BRANCHES:
                answer(bot_token, repo, number, comment, kind, "`approve` only works on server, frontend and models PRs.")
            elif name == "approve" and not (is_author and pr["base"]["ref"] == DEFAULT_BRANCHES[repo]):
                answer(bot_token, repo, number, comment, kind,
                       f"`approve` only works on your own {repo} PRs into {DEFAULT_BRANCHES[repo]}. On someone else's PR, approve it yourself.")
            elif name == "approve":
                # Bound to the head named in the answer; only that commit is approved, by the responder or else the hourly run
                rules = ("Dependency changes and new providers still need a maintainer's approval." if repo == "server"
                         else "The approval rules still apply.")
                if noted("approve", commit=head,
                         text="Noted for {head}: I'll approve it in a few minutes if my review of this commit is clean, "
                              f"and review it first if I haven't. {rules} To have it merged, say `@Bot-MArley merge`. "
                              "After a new push, ask again."):
                    approvals[key] = {"head_sha": head, "by": login, "kind": kind, "id": comment["id"], "time": NOW.isoformat()}
                    queue(repo, number, "approve", comment, login, kind,
                          thread_root or (comment["id"] if kind == "review" else None), head)
            elif name == "add_to_board":
                if noted("board", "Noted: in the next triage run I'll write up a backlog issue for this PR, add it to the board "
                         "and link it here."):
                    boards[key] = {"by": login, "kind": kind, "id": comment["id"], "time": NOW.isoformat()}
            elif name == "link":
                issue = link_issue(body)
                if noted(f"link-{issue}", f"Noted: in the next triage run I'll link this PR to backlog#{issue} and move the item "
                         "to In Progress if it's in Later or Next."):
                    links[key] = {"issue": issue, "by": login, "kind": kind, "id": comment["id"], "time": NOW.isoformat()}
            elif name == "merge":
                files, provider, base_manifest = merge_target(repo, number, pr)
                verb = "queue" if repo == "server" else "merge"
                if repo not in DEFAULT_BRANCHES:
                    reasons = ["`merge` only works on server, frontend and models PRs"]
                else:
                    admin = is_author and is_repo_admin(login, repo, bot_token)
                    head_manifest = manifest_at(provider, head, bot_token) if provider else None
                    reasons = merge_refusals(login, pr, files, base_manifest, head_manifest, team, admin)
                if reasons:
                    # A maintainer asking shouldn't be told to find a maintainer
                    if not is_maintainer:
                        who = "A maintainer can merge it."
                    elif permission_on(login, repo, bot_token) in ("admin", "maintain", "write"):
                        who = "You can merge it yourself."
                    else:
                        who = "Another maintainer can merge it."
                    answer(bot_token, repo, number, comment, kind, f"I can't {verb} this one: {'; '.join(reasons)}. {who}")
                else:
                    if admin:
                        by = "by my review, or comment `@Bot-MArley approve` if it doesn't qualify on its own"
                    elif is_maintainer:
                        by = "by my review or another maintainer"
                    else:
                        by = "by my review or a maintainer"
                    # Bound to the head named in the answer; the hourly run merges only that commit, once it's approved
                    how = "add it to the merge queue" if repo == "server" else "merge it"
                    if noted("merge", commit=head,
                             text=f"Noted for {{head}}: I'll {how} once this commit is approved, {by}, "
                                  "and its checks are green. After a new push, ask again."):
                        merges[key] = {"head_sha": head, "by": login, "kind": kind, "id": comment["id"],
                                       "provider": provider, "time": NOW.isoformat()}
            elif name == "review" and not is_maintainer and any(
                    r["key"] == key and r["head_sha"] == head for r in state["author_reviews"]):
                answer(bot_token, repo, number, comment, kind,
                       "This commit has already been reviewed on request. Push a new commit, or ask a maintainer.")
            elif name in ("review", "recheck") and not is_maintainer and (
                    wait := contribution_wait(triage_repo, state_token, key, pr["created_at"])):
                answer(bot_token, repo, number, comment, kind, wait)
            else:
                queue(repo, number, name, comment, login, kind,
                      thread_root or (comment["id"] if kind == "review" else None), head,
                      author_review=(name == "review" and not is_maintainer))
            return

        # Only the PR's author and maintainers get answers on open PRs; anything else wakes nothing
        if not is_open or key in muted or not (is_maintainer or is_author):
            return
        aimed_at_bot = bool(MENTION.search(body))
        if kind == "review" and thread_root and not aimed_at_bot:
            root = api("GET", f"repos/{ORG}/{repo}/pulls/comments/{thread_root}", bot_token)
            aimed_at_bot = bool(root) and (root.get("user") or {}).get("id") == BOT_ID
        if not aimed_at_bot and kind == "issue" and is_author:
            first = first_bot_post(repo, number)
            aimed_at_bot = first is not None and parse_time(comment["created_at"]) > first
        if aimed_at_bot:
            react(bot_token, repo, comment, kind)
            queue(repo, number, "reply", comment, login, kind,
                  thread_root or (comment["id"] if kind == "review" else None), head)

    # 1. Retry failed comments, then read new ones; one bad comment or API error never stops the rest
    failed = state.setdefault("failed", {})

    def report(intro, item):
        """Something Discord must be told; kept in the state so a poll that dies still tells it later."""
        reports.setdefault(intro, []).append(item)

    def stop_pr(key, stop):
        """What a maintainer's `stop` does at once: mute the PR, drop its requests and its comments in `failed` from before the stop."""
        muted.add(key)
        for records in (state["pending"], approvals, merges, boards, links):
            records.pop(key, None)
        for rid in [i for i, r in requests.items() if pr_of(r) == key]:
            del requests[rid]
        for uid in [u for u, e in failed.items() if e["pr"] == key and parse_time(e["created_at"]) < parse_time(stop["created_at"])]:
            log(f"dropping {failed[uid]['url']}: stopped on {key}")
            del failed[uid]
            mark_seen(uid)

    def mark_seen(uid):
        if uid not in seen:
            seen.add(uid)
            seen_order.append(uid)

    def give_up(uid):
        report(GAVE_UP, failed.pop(uid)["url"])
        mark_seen(uid)

    def new_entry(comment, key):
        return {"url": comment.get("html_url"), "pr": key, "created_at": comment["created_at"],
                "tries": 0, "last_try": None}

    def count_try(uid):
        """Count a failed try, at most one per RETRY_GAP. True when that gave the comment up."""
        entry = failed[uid]
        if not entry["last_try"] or NOW - parse_time(entry["last_try"]) >= RETRY_GAP:
            entry["tries"] += 1
            entry["last_try"] = NOW.isoformat()
        if entry["tries"] >= MAX_TRIES:
            give_up(uid)
            return True
        return False

    def attempt(kind, comment, key, name, retry=False):
        """Handle a comment. True when it's settled (handled or given up), False when it stays in `failed`."""
        uid = f"{kind}:{comment['id']}"
        try:
            handle(kind, comment, key, name, retry)
        except Exception as err:
            log(f"warning: couldn't handle {comment.get('html_url')}: {err}")
            failed.setdefault(uid, new_entry(comment, key))
            return count_try(uid)
        failed.pop(uid, None)
        mark_seen(uid)
        return True

    def retry(uid):
        """Fetch a failed comment again and handle it. True when it's settled, False when it failed again."""
        entry = failed[uid]
        kind, _, comment_id = uid.partition(":")
        if parse_time(entry["created_at"]) < NOW - MAX_LOOKBACK:
            give_up(uid)
            return True
        repo, route = entry["pr"].split("#")[0], "pulls" if kind == "review" else "issues"
        try:
            comment = api("GET", f"repos/{ORG}/{repo}/{route}/comments/{comment_id}", bot_token)
        except Exception as err:
            log(f"warning: couldn't fetch {entry['url']}: {err}")
            return count_try(uid)
        if not comment or is_bot(comment.get("user")):
            del failed[uid]  # deleted, or not a person's comment
            return True
        return attempt(kind, comment, entry["pr"], find_command(comment.get("body") or ""), retry=True)

    def retry_failed():
        """Retry each PR's failed comments in the order they were written; a PR waits at the first one that fails again."""
        for uid in [u for u in failed if u in seen]:
            del failed[uid]  # already handled, by a poller that doesn't know `failed`
        by_pr = {}
        for uid, entry in failed.items():
            by_pr.setdefault(entry["pr"], []).append(uid)
        for uids in by_pr.values():
            for uid in sorted(uids, key=lambda u: parse_time(failed[u]["created_at"])):
                if not retry(uid):
                    break

    retry_failed()
    for repo in REPOS:
        since = position(state, repo)
        try:
            sources = list_comments(repo, since, bot_token)
        except Exception as err:
            log(f"warning: couldn't list comments in {repo}: {err}")
            positions[repo] = old_positions.get(repo) or old_last_seen  # read again from where it was
            failures[repo] = failures.get(repo, 0) + 1
            if failures[repo] == MAX_TRIES:
                report(UNREADABLE, repo)
            continue
        positions[repo] = NOW.isoformat()
        failures.pop(repo, None)
        for kind, comment in sorted(sources, key=sent_at):
            uid = f"{kind}:{comment['id']}"
            # An inline comment keeps the time it was drafted as created_at, so only the listing's updated_at tells it is new
            oldest = NOW - MAX_LOOKBACK if kind == "review" else since - OVERLAP
            if uid in seen or uid in failed or parse_time(comment["created_at"]) <= oldest or is_bot(comment.get("user")):
                continue
            key = pr_key(repo, kind, comment)
            if not key:
                mark_seen(uid)  # a comment on an issue, not a PR
                continue
            name = find_command(comment.get("body") or "")
            if name == "stop" and comment["user"].get("login", "").lower() in team:
                stop_pr(key, comment)  # takes effect even when the PR's other comments keep failing
            if any(entry["pr"] == key for entry in failed.values()):
                failed[uid] = new_entry(comment, key)  # waits for the PR's earlier comments
            else:
                attempt(kind, comment, key, name)

    state["last_seen"] = NOW.isoformat()
    state["positions"] = positions
    state["seen"] = seen_order[-2000:]
    state["muted"] = sorted(muted)
    store.save()

    # 2. Follow and start requests; what GitHub doesn't answer (any more) goes to the responder
    state["starts"] = [s for s in state["starts"] if parse_time(s["time"]) > NOW - timedelta(hours=2)]
    had_requests, deadline = bool(requests), clock() + REQUESTS_TIME
    follow_requests(store, muted, pr_info, bot_token, deadline, report)
    pushes_live = pushes_by() == "github" and reviews_by() == "github"
    if pushes_live and (attempts := gate_attempts(triage_repo, state_token)) is not None:
        try:
            for message in follow_pushes(state["health"], attempts, NOW):
                report(*message)
        except Exception as err:  # a malformed gate.json must not stop the poll
            log(f"warning: couldn't count the push attempts the gate followed: {err}")
    live = {workflow for workflow, by in (("respond.yml", mode), ("review.yml", reviews_by())) if by == "github"}
    hand_over(requests, state["pending"], live)
    if live:
        start_requests(store, muted, pr_info, bot_token, deadline, report, team)
    if had_requests:
        store.save()

    # 3. Wake the responder, within the limits; record each wake-up straight away
    state["fires"] = [f for f in state["fires"] if parse_time(f["time"]) > NOW - timedelta(hours=2)]
    recent = [f for f in state["fires"] if parse_time(f["time"]) > NOW - timedelta(hours=1)]
    fire_failed = False
    for key in sorted(state["pending"], key=lambda k: -PRIORITY[state["pending"][k]["action"]]):
        event = state["pending"][key]
        is_muted = key in muted
        if is_muted or parse_time(event.get("queued_at", NOW.isoformat())) < NOW - PENDING_TTL:
            log(f"dropping {key} ({'muted' if is_muted else 'too old'})")
            del state["pending"][key]
            if not is_muted:
                report(DROPPED, f"https://github.com/{ORG}/{event['repo']}/pull/{event['pr']}")
            continue
        if fire_failed:
            continue  # the next poll tries the rest
        mine = [f for f in recent if f["key"] == key]
        replies = [f for f in recent if f["action"] == "reply"]
        if (len(recent) >= MAX_FIRES_PER_HOUR or len(mine) >= MAX_FIRES_PER_PR_PER_HOUR
                or (event["action"] == "reply" and len(replies) >= MAX_REPLY_FIRES_PER_HOUR)):
            log(f"rate limit: keeping {key} pending")
            continue
        if mine and NOW - max(parse_time(f["time"]) for f in mine) < MIN_GAP:
            log(f"{key} was woken less than {MIN_GAP} ago; keeping it pending")
            continue
        try:
            pr = pr_info(event["repo"], event["pr"], fresh=True)
        except Exception as err:
            log(f"warning: couldn't check {key}: {err}")
            continue
        if not pr:
            log(f"dropping {key} (PR not found)")
            del state["pending"][key]
            report(DROPPED, f"https://github.com/{ORG}/{event['repo']}/pull/{event['pr']}")
            continue
        if pr["state"] != "open":
            log(f"dropping {key} (PR closed)")
            del state["pending"][key]
            tell_closed(bot_token, event, pr, report)
            continue
        event["head_sha"] = pr["head"]["sha"]
        payload = {k: event[k] for k in ("repo", "pr", "action", "head_sha", "requested_by", "comments")}
        # The responder's session can't read repo permissions, so tell it whether the author is an admin of the PR's repo
        try:
            payload["author_is_admin"] = event["repo"] in DEFAULT_BRANCHES and is_repo_admin(pr["user"]["login"], event["repo"], bot_token)
        except Exception as err:
            log(f"warning: couldn't check whether the author of {key} is an admin: {err}")
            payload["author_is_admin"] = None
        if fire(payload):
            entry = {"key": key, "time": NOW.isoformat(), "action": event["action"], "head_sha": event["head_sha"]}
            state["fires"].append(entry)
            recent.append(entry)
            if event.get("author_review"):
                state["author_reviews"].append({"key": key, "head_sha": event["head_sha"], "time": NOW.isoformat()})
            del state["pending"][key]
            store.save()
            if mode == "shadow" and event["action"] in ACTIONS:
                start({**payload, "attempt": 1, "tries": 0}, True, state_token)
            if event["action"] in ("review", "review_again") and reviews_by() == "shadow":
                start_review(payload, state_token)
        else:
            fire_failed = True

    state["author_reviews"] = [r for r in state["author_reviews"] if parse_time(r["time"]) > NOW - timedelta(days=30)]
    state["approve_requests"] = {k: r for k, r in approvals.items() if parse_time(r["time"]) > NOW - timedelta(days=30)}
    state["merge_requests"] = {k: r for k, r in merges.items() if parse_time(r["time"]) > NOW - timedelta(days=30)}
    state["board_requests"] = {k: r for k, r in boards.items() if parse_time(r["time"]) > NOW - timedelta(days=30)}
    state["link_requests"] = {k: r for k, r in links.items() if parse_time(r["time"]) > NOW - timedelta(days=30)}
    store.save()
    if reports:
        for intro in [intro for intro, items in reports.items() if notify_list(intro, items)]:
            del reports[intro]
        store.save()
    log(f"API calls left this hour: {CALLS_LEFT.get(bot_token)}")
    if DRY:
        log(f"[dry run] state after this poll: {json.dumps(state)[:400]}")


if __name__ == "__main__":
    main()
