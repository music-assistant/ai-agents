"""A fake GitHub for testing poll_replies.main() end to end, with no network."""
import base64
import copy
import hashlib
import json
import re
import urllib.error
from datetime import timedelta
from urllib.parse import unquote

import poll_replies as pr

CLAUDE = "# CLAUDE.md\n\n## Maintainers\nThe maintainers.\n\nalice, bob\n\n## How to review\n- Be realistic.\n\n## Posting to GitHub\nNo.\n"
METHODS = ("GET ", "POST ", "PUT ", "PATCH ", "DELETE ")


def comment(id, repo, pr_number, body, login="alice", minutes_ago=1, kind="issue", reply_to=None, updated_minutes_ago=None, on="pull"):
    """A comment with the fields the poller reads; updated_at is created_at unless updated_minutes_ago is given. on: pull, or issues
    for a comment on an issue."""
    base = f"https://api.github.com/repos/{pr.ORG}/{repo}"
    anchor = f"discussion_r{id}" if kind == "review" else f"issuecomment-{id}"
    item = {"id": id, "body": body, "user": {"login": login, "id": 1000 + id, "type": "User"},
            "created_at": (pr.NOW - timedelta(minutes=minutes_ago)).isoformat(),
            "html_url": f"https://github.com/{pr.ORG}/{repo}/{on}/{pr_number}#{anchor}",
            "_repo": repo, "_kind": kind}
    if updated_minutes_ago is not None:
        item["updated_at"] = (pr.NOW - timedelta(minutes=updated_minutes_ago)).isoformat()
    if kind == "review":
        item["pull_request_url"] = f"{base}/pulls/{pr_number}"
        item["in_reply_to_id"] = reply_to
    return item


def issue(number, body="The radio stops after a minute.", login="dave", minutes_ago=1, labels=(), state="open", pull_request=False):
    """An issue of support as GitHub lists it; updated_at is created_at."""
    at = (pr.NOW - timedelta(minutes=minutes_ago)).isoformat()
    item = {"number": number, "title": f"Issue {number}", "body": body, "state": state, "labels": [{"name": name} for name in labels],
            "user": {"login": login, "id": 2000 + number, "type": "User"}, "created_at": at, "updated_at": at,
            "html_url": f"https://github.com/{pr.ORG}/support/issues/{number}"}
    if pull_request:
        item["pull_request"] = {"url": f"https://api.github.com/repos/{pr.ORG}/support/pulls/{number}"}
    return item


class Garbled(Exception):
    """An error the poller has no name for."""


class FakeWeb:
    """The web that requests reaches (support's ma_triage uses it), with no network: answers by URL without its query, 404 for
    any other, and keeps every request as (METHOD, url, headers, json body)."""

    def __init__(self):
        self.pages = {}  # url: its body, as bytes, or a value answered as JSON
        self.calls = []

    def install(self, monkeypatch):
        import requests
        monkeypatch.setattr(requests.Session, "request", lambda session, method, url, **more: self.request(session, method, url, **more))

    def request(self, session, method, url, headers=None, json=None, **more):
        self.calls.append((method.upper(), url, {**session.headers, **(headers or {})}, json))
        return Answer(self.pages.get(url.split("?")[0]))


class Answer:
    """What requests returns, as much of it as ma_triage reads."""

    def __init__(self, body):
        self.status_code = 404 if body is None else 200
        self.content = body if isinstance(body, bytes) else json.dumps({"message": "Not Found"} if body is None else body).encode()
        self.headers = {"Content-Type": "application/octet-stream" if isinstance(body, bytes) else "application/json"}
        self.text = self.content.decode(errors="replace")

    def json(self):
        return json.loads(self.content)

    def iter_content(self, chunk_size=1):
        for start in range(0, len(self.content), chunk_size):
            yield self.content[start:start + chunk_size]

    def raise_for_status(self):
        if self.status_code >= 400:
            import requests
            raise requests.HTTPError(f"{self.status_code}", response=self)

    def close(self):
        pass

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False


class FakeGitHub:
    def __init__(self, triage_repo="music-assistant/ai-agents"):
        self.triage_repo = triage_repo
        self.comments = {repo: [] for repo in pr.REPOS}
        self.review_comments = {repo: [] for repo in pr.REPOS}
        self.prs = {"server#1": {"number": 1, "state": "open", "created_at": "2026-01-01T00:00:00Z", "user": {"login": "carol"}, "merged_at": None,
                                 "head": {"sha": "a" * 40}, "base": {"ref": "dev"}}}
        self.state = {"last_seen": (pr.NOW - timedelta(minutes=10)).isoformat(), "fires": [], "muted": [],
                      "pending": {}, "seen": [], "author_reviews": []}
        self.broken = set()
        self.fail_first = set()  # like broken, but each prefix fails only the first time it matches
        self.missing = set()  # "POST path" prefixes that answer 404
        self.garbled = set()  # path prefixes that raise Garbled, like a response nobody expected
        self.now = pr.NOW
        self.posted, self.discord, self.fired, self.reactions = [], [], [], []
        self.admins = set()
        self.lost_reply = set()  # "POST path" prefixes whose post lands but then raises, like a timeout
        self.failing_puts = set()  # the numbers of the state saves that raise
        self.lost_puts = set()  # the numbers of the state saves that land but then raise, like a timeout
        self.puts, self.sha = 0, "s0"
        self.responses, self.drafts = {}, {}  # the files of the responses branch, by "server-1": a list, or raw text to serve as is
        self.shas = {}  # "responses/server-1.json": its sha; a seeded file starts at "f0"
        self.response_puts = 0  # the saves of those files, as puts is for the poller's state
        self.invalid = False  # answer 422 to the next saves of those files
        self.conflicts = 0  # how many of the next saves of those files answer 409
        self.dispatched = []  # the dispatches of respond.yml that landed, with their inputs read
        self.review_dispatched = []  # the dispatches of review.yml that landed: their inputs, with the request read
        self.runs = []  # respond.yml's runs, newest first; a dispatch adds one
        self.review_runs = []  # review.yml's runs, the same; only a live review adds one
        self.unlisted = False  # a new run isn't listed yet
        self.seconds = 0  # what each request takes
        self.refused = {}  # "POST path" prefix: the error code GitHub answers with
        self.refused_late = {}  # the same, but the request landed, like a 502 from a gateway
        self.reviews = {}  # "repo#number": the PR's reviews, oldest first
        self.commits = {}  # "repo#number": the PR's commits, each a SHA or {"sha", "message"}
        self.compares = {}  # (repo, "base...head"): the files of that comparison; one not there answers 404
        self.backlog = {}  # number: {"issue": the backlog issue, "comments": its comments}
        self.state_json = {}  # the branch: the text of state.json on it
        self.issues = {}  # support's issues (and PRs, as GitHub lists them with the issues), by number
        self.editors = {}  # a support issue's number: the login GraphQL names as the last to edit its body
        self.versions = {}  # a support issue's number: every version of its body, newest first, as GraphQL lists its edits
        self.support = {"last_seen": (pr.NOW - timedelta(minutes=10)).isoformat(), "issues": {}, "pending": [], "started": [], "starts": []}
        self.support_sha, self.support_saves = "u0", 0  # support.json on support-state, as the router saved it
        self.support_dispatched = []  # the dispatches of support.yml that landed: their inputs, with the request read
        self.support_runs = []  # support.yml's runs, newest first; a dispatch adds one
        self.gate, self.gate_sha, self.gate_saves = None, None, 0  # gate.json on gate-state, as the gate saved it
        self.results = {}  # "results/...json": its value on gpt-results, which the gate reads
        self.dashboard_runs = []  # dashboard.yml's runs, newest first, each {"id", "status"}
        self.dashboard_jobs = {}  # a dashboard.yml run's ID: its jobs, each {"name", "status"}
        self.elsewhere = {}  # a path outside the org, such as chrisuthe/ohf-sage's: its answer
        self.diffs = {}  # "repo#number": the PR's diff
        self.contents = {}  # (repo, path, branch): a file's text
        self.files = {}  # "repo#number": the PR's changed files, each a path or {"filename", "status"}
        self.manifests = {}  # (provider, branch or commit): its manifest.json
        self.calls = []  # every request, as "METHOD path"
        self.check_runs = {}  # "repo@sha": the check runs of that commit
        self.hooks = []  # (path prefix, function): the function runs once, the next time a request starts with the prefix
        self.discord_down = False
        self.fire_works = True
        self.fire_tries = 0
        self._next_id = 900000

    def add(self, item):
        target = self.review_comments if item["_kind"] == "review" else self.comments
        target[item["_repo"]].append(item)

    def admin(self, login, repo=None):
        """login is an admin of repo, or of every repo."""
        self.admins.add(f"{repo}:{login}" if repo else login)

    def hold(self, key, action, comment_id, by, hours_ago=0):
        """A pending wake-up for a PR, as if its comment had been queued hours_ago."""
        repo, number = key.split("#")
        self.state["pending"][key] = {
            "repo": repo, "pr": int(number), "action": action, "head_sha": self.prs[key]["head"]["sha"], "requested_by": by,
            "comments": [{"kind": "issue", "id": comment_id, "thread": None, "by": by, "role": "maintainer"}],
            "author_review": False, "queued_at": (self.now - timedelta(hours=hours_ago)).isoformat()}

    def when(self, prefix, function):
        self.hooks.append((prefix, function))

    def later(self, minutes):
        self.now += timedelta(minutes=minutes)

    def run(self, monkeypatch):
        monkeypatch.setattr(pr, "NOW", self.now)
        monkeypatch.setattr(pr, "clock", lambda: self.now)
        monkeypatch.setattr(pr, "api", self.api)
        monkeypatch.setattr(pr, "notify", self.take)
        monkeypatch.setattr(pr, "fire", self.wake)
        pr.main()

    def wake(self, payload):
        self.fire_tries += 1
        if self.fire_works:
            self.fired.append(payload)
        return self.fire_works

    def take(self, text):
        """What the alarm webhook does: keeps the message, or refuses it while discord_down."""
        if self.discord_down:
            return False
        self.discord.append(text)
        return True

    def api(self, method, path, token, body=None, accept=None, raw=False, errors="strict"):
        path = re.sub(r"^https://api.github.com/", "", path)
        self.calls.append(f"{method} {path}")
        self.now += timedelta(seconds=self.seconds)
        for prefix in self.broken | self.fail_first:
            word = prefix.split(" ", 1)[0] + " "
            if (word in METHODS and f"{method} {path}".startswith(prefix)) or (word not in METHODS and path.startswith(prefix)):
                self.fail_first.discard(prefix)
                raise RuntimeError(f"{method} {path}: broken in the test")
        if any(path.startswith(prefix) for prefix in self.garbled):
            raise Garbled(f"{method} {path}: garbled in the test")
        for prefix, code in self.refused.items():
            if f"{method} {path}".startswith(prefix):
                raise RuntimeError(f"{method} {path}: {code}") from urllib.error.HTTPError(path, code, "refused", {}, None)
        if any(f"{method} {path}".startswith(prefix) for prefix in self.missing):
            return None
        route, _, query = path.partition("?")
        for hook in [h for h in self.hooks if path.startswith(h[0])]:
            self.hooks.remove(hook)
            hook[1]()
        page = int(m.group(1)) if (m := re.search(r"(?:^|&)page=(\d+)", query)) else 1
        if route.startswith(f"repos/{self.triage_repo}/"):
            result = self._triage(method, route[len(self.triage_repo) + 7:], body, raw, query)
            if any(f"{method} {path}".startswith(prefix) for prefix in self.lost_reply):
                raise RuntimeError(f"{method} {path}: timed out after the request landed")
            for prefix, code in self.refused_late.items():
                if f"{method} {path}".startswith(prefix):
                    raise RuntimeError(f"{method} {path}: {code}") from urllib.error.HTTPError(path, code, "refused", {}, None)
            return result
        if path in self.elsewhere:
            return copy.deepcopy(self.elsewhere[path])
        if route == "graphql" and "userContentEdits" in body["query"]:
            versions = self.versions.get(body["variables"]["number"], [])
            return {"data": {"repository": {"issue": {"userContentEdits": {"nodes": [{"diff": text} for text in versions]}}}}}
        if route == "graphql":
            editor = self.editors.get(body["variables"]["number"])
            return {"data": {"repository": {"issue": {"editor": editor and {"login": editor}}}}}
        match = re.match(rf"repos/{pr.ORG}/([\w-]+)/(.*)", route)
        if not match:
            return None
        repo, rest = match.groups()
        if method == "GET":
            if match := re.fullmatch(r"contents/music_assistant/providers/(\w+)/manifest.json", rest):
                manifest = self.manifests.get((match.group(1), query.removeprefix("ref=")))
                return None if manifest is None else json.dumps(manifest)
            if match := re.fullmatch(r"contents/(.+)", rest):
                return self.contents.get((repo, match.group(1), query.removeprefix("ref=")))
            if accept == "application/vnd.github.diff":
                return self.diffs.get(f"{repo}#{rest.removeprefix('pulls/')}", "")
            result = self._get(repo, rest)
            if repo == "support" and rest == "issues":
                state, label = (re.search(rf"(?:^|&){key}=([^&]+)", query) for key in ("state", "labels"))
                result = sorted((i for i in result if (not state or i["state"] == state[1])
                                 and (not label or label[1] in {name["name"] for name in i["labels"]})), key=lambda i: i["updated_at"])
            listing = rest in ("issues/comments", "pulls/comments") or (repo == "support" and re.fullmatch(r"issues(/\d+/comments)?", rest))
            if listing and (since := re.search(r"(?:^|&)since=([^&]+)", query)):
                cutoff = pr.parse_time(since.group(1))
                result = [c for c in result if pr.parse_time(c.get("updated_at") or c["created_at"]) >= cutoff]
            if isinstance(result, list) and "direction=desc" in query:
                result = result[::-1]
            return (result if page == 1 else []) if isinstance(result, list) else result
        result = self._post(repo, rest, body)
        if any(f"{method} {path}".startswith(prefix) for prefix in self.lost_reply):
            raise RuntimeError(f"{method} {path}: timed out after the post landed")
        return result

    def _triage(self, method, rest, body, raw, query=""):
        if rest.startswith("branches/"):
            return {"name": rest}
        if rest == "contents/CLAUDE.md":
            return CLAUDE if raw else {"content": base64.b64encode(CLAUDE.encode()).decode()}
        if rest == "contents/state.json" and method == "GET":
            text = self.state_json.get(query.removeprefix("ref="))
            return text if raw or text is None else {"content": base64.b64encode(text.encode()).decode(), "sha": "m0"}
        if rest == "contents/gate.json":
            return self._gate(method, body)
        if rest == "contents/support.json":
            return self._support_state(method, body, query)
        if rest == "actions/workflows/support.yml/dispatches":
            inputs = body["inputs"]
            assert body["ref"] == "main" and all(isinstance(value, str) for value in inputs.values())
            self.support_dispatched.append(dict(inputs, request=json.loads(base64.b64decode(inputs["request"]))))
            self.support_runs.insert(0, {"display_title": f"Support {inputs['request_id']} attempt {inputs['attempt']}", "status": "queued",
                                         "created_at": self.now.isoformat()})
            return {}
        if rest.startswith("actions/workflows/support.yml/runs"):
            return self._listing(self.support_runs, query)
        if rest.startswith("contents/results/") and method == "GET":
            there = self.results.get(rest.removeprefix("contents/")) if query == "ref=gpt-results" else None
            return None if there is None else {"content": base64.b64encode(json.dumps(there).encode()).decode(), "sha": "r0"}
        if match := re.fullmatch(r"contents/(responses|drafts)/([\w-]+)\.json", rest):
            return self._entries(method, match.group(1), match.group(2), body, query)
        if rest == "actions/workflows/review-checks.yml/dispatches":
            assert method == "POST" and body == {"ref": "main"}
            return {}
        if rest == "actions/workflows/review.yml/dispatches":
            inputs = body["inputs"]
            assert body["ref"] == "main" and all(isinstance(value, str) for value in inputs.values())
            self.review_dispatched.append(dict(inputs, request=json.loads(base64.b64decode(inputs["request"]))))
            if inputs["shadow"] == "false":
                self.review_runs.insert(0, {"display_title": f"Review {inputs['request_id']} attempt {inputs['attempt']}", "status": "queued",
                                            "created_at": self.now.isoformat()})
            return {}
        if rest.startswith("actions/workflows/review.yml/runs"):
            return self._listing(self.review_runs, query)
        if rest == "actions/workflows/dashboard.yml/runs":
            status = re.search(r"(?:^|&)status=(\w+)", query)
            runs = [r for r in self.dashboard_runs if not status or r["status"] == status.group(1)]
            return {"total_count": len(runs), "workflow_runs": copy.deepcopy(runs[:1])}
        if match := re.fullmatch(r"actions/runs/(\d+)/jobs", rest):
            return {"jobs": copy.deepcopy(self.dashboard_jobs.get(int(match.group(1)), []))}
        if rest.startswith("actions/workflows/respond.yml/"):
            return self._respond(rest.rsplit("/", 1)[-1], body, query)
        if method == "PUT":
            self.puts += 1
            if self.puts in self.failing_puts:
                raise RuntimeError("the state save failed in the test")
            if body.get("sha") != self.sha:
                raise RuntimeError("sha conflict") from urllib.error.HTTPError(rest, 409, "Conflict", {}, None)
            self.state = json.loads(base64.b64decode(body["content"]))
            self.sha = f"s{self.puts}"
            if self.puts in self.lost_puts:
                raise RuntimeError("timed out after the state was saved")
            return {"content": {"sha": self.sha}}
        return {"content": base64.b64encode(json.dumps(self.state).encode()).decode(), "sha": self.sha}

    def _gate(self, method, body):
        """GET or PUT of gate.json on gate-state: its own content and sha, None until it is first saved."""
        if method == "GET":
            return None if self.gate is None else {"content": base64.b64encode(json.dumps(self.gate).encode()).decode(), "sha": self.gate_sha}
        if body.get("sha") != (None if self.gate is None else self.gate_sha):
            raise RuntimeError("sha conflict") from urllib.error.HTTPError("gate.json", 409, "Conflict", {}, None)
        self.gate = json.loads(base64.b64decode(body["content"]))
        self.gate_saves += 1
        self.gate_sha = f"g{self.gate_saves}"
        return {"content": {"sha": self.gate_sha}}

    def _support_state(self, method, body, query):
        """GET or PUT of support.json on support-state."""
        if method == "GET":
            return {"content": base64.b64encode(json.dumps(self.support).encode()).decode(), "sha": self.support_sha} if query == "ref=support-state" else None
        if body.get("branch") != "support-state" or body.get("sha") != self.support_sha:
            raise RuntimeError("sha conflict") from urllib.error.HTTPError("support.json", 409, "Conflict", {}, None)
        self.support = json.loads(base64.b64decode(body["content"]))
        self.support_saves += 1
        self.support_sha = f"u{self.support_saves}"
        return {"content": {"sha": self.support_sha}}

    def _respond(self, what, body, query):
        """POST a dispatch of respond.yml, or GET its runs."""
        if what == "runs":
            return self._listing(self.runs, query)
        inputs = body["inputs"]
        assert body["ref"] == "main" and all(isinstance(value, str) for value in inputs.values())
        request = json.loads(base64.b64decode(inputs["request"]))
        self.dispatched.append({"repo": inputs["repo"], "pr": int(inputs["pr"]), "request_id": inputs["request_id"],
                                "attempt": int(inputs["attempt"]), "last": inputs["last"] == "true", "dry_run": inputs["dry_run"] == "true",
                                "action": request["action"], "comments": [f"{c['kind']}-{c['id']}" for c in request["comments"]],
                                "request": request})
        if inputs["dry_run"] != "true":
            self.runs.insert(0, {"display_title": f"Respond {inputs['request_id']} attempt {inputs['attempt']}", "status": "queued",
                                 "created_at": self.now.isoformat()})
        return {}

    def _listing(self, runs, query):
        size, page = (int(n) for n in re.search(r"per_page=(\d+)&page=(\d+)", query).groups())
        return {"workflow_runs": [] if self.unlisted else copy.deepcopy(runs[(page - 1) * size:page * size])}

    def _entries(self, method, folder, key, body, query):
        """GET or PUT of responses/{repo}-{pr}.json (or drafts/): its own store, sha and counters; they live on the responses branch only."""
        if (query if method == "GET" else "ref=" + body.get("branch", "")) != "ref=responses":
            return None
        files, path = (self.responses if folder == "responses" else self.drafts), f"{folder}/{key}.json"
        sha = self.shas.get(path, "f0") if key in files else None
        if method == "GET":
            if sha is None:
                return None
            text = files[key] if isinstance(files[key], str) else json.dumps(files[key])
            return {"content": base64.b64encode(text.encode()).decode(), "sha": sha}
        self.response_puts += 1
        if self.invalid or (sha is not None and not body.get("sha")):  # as GitHub: a PUT without a sha for a file that exists
            raise RuntimeError("422 invalid") from urllib.error.HTTPError(path, 422, "Unprocessable", {}, None)
        if self.conflicts > 0 or body.get("sha") != sha:
            self.conflicts = max(0, self.conflicts - 1)
            raise RuntimeError("sha conflict") from urllib.error.HTTPError(path, 409, "Conflict", {}, None)
        files[key] = json.loads(base64.b64decode(body["content"]))
        self.shas[path] = f"{folder[0]}{self.response_puts}"
        return {"content": {"sha": self.shas[path]}}

    def end_run(self, request_id, outcome=None, writer="ok", attempt=None):
        """End a request's latest run, or the given attempt's, with this outcome in its entry, or without one, as when it died."""
        found = [(d, "Respond", self.runs) for d in self.dispatched if d["request_id"] == request_id and attempt in (None, d["attempt"])]
        found += [({**d, "attempt": int(d["attempt"]), "pr": int(d["pr"])}, "Review", self.review_runs) for d in self.review_dispatched
                  if d["request_id"] == request_id and d["shadow"] == "false" and attempt in (None, int(d["attempt"]))]
        found += [({"repo": "support", "pr": int(d["issue"]), "attempt": int(d["attempt"])}, "Support", self.support_runs)
                  for d in self.support_dispatched if d["request_id"] == request_id and attempt in (None, int(d["attempt"]))]
        sent, workflow, runs = found[-1]
        title = f"{workflow} {request_id} attempt {sent['attempt']}"
        next(r for r in runs if r["display_title"] == title)["status"] = "completed"
        if outcome:
            entry = {"request_id": request_id, "attempt": sent["attempt"], "outcome": outcome, "writer": writer}
            log = self.responses.setdefault(f"{sent['repo']}-{sent['pr']}", [])
            log[:] = [e for e in log if e["request_id"] != request_id] + [entry]

    def _on_pr(self, items, repo, number):
        return [c for c in items[repo] if c["html_url"].split("#")[0].endswith((f"/pull/{number}", f"/issues/{number}"))]

    def _get(self, repo, rest):
        if match := re.fullmatch(r"compare/(.+)", rest):
            files = self.compares.get((repo, match.group(1)))
            return None if files is None else {"files": copy.deepcopy(files)}
        if repo == "backlog":
            if rest == "issues":  # the open ones, as the code asks for them
                return [copy.deepcopy(item["issue"]) for item in self.backlog.values() if item["issue"].get("state", "open") == "open"]
            match = re.fullmatch(r"issues/(\d+)(/comments)?", rest)
            item = self.backlog.get(int(match.group(1))) if match else None
            return None if item is None else copy.deepcopy(item["comments"] if match.group(2) else item["issue"])
        if repo == "support" and rest == "issues":
            return [copy.deepcopy(item) for item in self.issues.values()]
        if repo == "support" and (match := re.fullmatch(r"issues/(\d+)", rest)):
            return copy.deepcopy(self.issues.get(int(match.group(1))))
        if rest == "issues/comments":
            return self.comments[repo]
        if rest == "pulls/comments":
            return self.review_comments[repo]
        if match := re.fullmatch(r"issues/(\d+)/comments", rest):
            return self._on_pr(self.comments, repo, match.group(1))
        if match := re.fullmatch(r"pulls/(\d+)/comments", rest):
            return self._on_pr(self.review_comments, repo, match.group(1))
        if match := re.fullmatch(r"issues/comments/(\d+)", rest):
            return next((c for c in self.comments[repo] if c["id"] == int(match.group(1))), None)
        if match := re.fullmatch(r"pulls/comments/(\d+)", rest):
            return next((c for c in self.review_comments[repo] if c["id"] == int(match.group(1))), None)
        if match := re.fullmatch(r"pulls/(\d+)", rest):
            found = copy.deepcopy(self.prs.get(f"{repo}#{match.group(1)}"))
            if found:
                found["base"].setdefault("repo", {"name": repo})  # GitHub names the PR's repo
            return found
        if match := re.fullmatch(r"pulls/(\d+)/files", rest):
            return [{"filename": path} if isinstance(path, str) else path for path in self.files.get(f"{repo}#{match.group(1)}", [])]
        if match := re.fullmatch(r"pulls/(\d+)/reviews", rest):
            return self.reviews.get(f"{repo}#{match.group(1)}", [])
        if match := re.fullmatch(r"commits/(\w+)/check-runs", rest):
            return {"check_runs": copy.deepcopy(self.check_runs.get(f"{repo}@{match.group(1)}", []))}
        if match := re.fullmatch(r"pulls/(\d+)/commits", rest):
            return [{"sha": c, "commit": {"message": ""}} if isinstance(c, str) else {"sha": c["sha"], "commit": {"message": c["message"]}}
                    for c in self.commits.get(f"{repo}#{match.group(1)}", [])]
        if match := re.fullmatch(r"collaborators/([\w-]+)/permission", rest):
            return {"permission": "admin" if {match.group(1), f"{repo}:{match.group(1)}"} & self.admins else "read"}
        return None

    def _post(self, repo, rest, body):
        if match := re.fullmatch(r"(issues|pulls)/comments/(\d+)/reactions", rest):
            self.reactions.append(f"{'review' if match.group(1) == 'pulls' else 'issue'}:{match.group(2)}")
            return {}
        if match := re.fullmatch(r"issues/(\d+)/comments", rest):
            self._next_id += 1
            item = comment(self._next_id, repo, int(match.group(1)), body["body"], minutes_ago=0)
            item["user"] = {"login": "Bot-MArley", "id": pr.BOT_ID, "type": "User"}
            self.add(item)
            self.posted.append((f"repos/{pr.ORG}/{repo}/{rest}", body))
            return {"id": item["id"], "html_url": item["html_url"]}
        elif match := re.fullmatch(r"pulls/(\d+)/comments/(\d+)/replies", rest):
            target = next((c for c in self.review_comments[repo] if c["id"] == int(match.group(2))), None)
            if not target or target.get("in_reply_to_id"):
                return None  # GitHub only takes a reply to the first comment of a thread
            self._next_id += 1
            item = comment(self._next_id, repo, int(match.group(1)), body["body"], minutes_ago=0, kind="review",
                           reply_to=int(match.group(2)))
            item["user"] = {"login": "Bot-MArley", "id": pr.BOT_ID, "type": "User"}
            self.add(item)
            self.posted.append((f"repos/{pr.ORG}/{repo}/{rest}", body))
            return {"id": item["id"], "html_url": item["html_url"]}
        return {}


class FakeServer:
    """music-assistant/server as support_publish and support_fix reach it: dev's head, its files and commits, trees, branches, PRs,
    releases and search. install() puts it in front of another fake's api; every write is kept in writes as "METHOD path"."""

    SERVER = f"repos/{pr.ORG}/server/"

    def __init__(self, source, path):
        self.head = "1" * 40
        self.commits = {self.head: {"tree": "a" * 40, "parents": []}}
        self.files = {(self.head, path): source}
        self.trees = {}  # sha: the base tree and the files put on it
        self.repo = {"full_name": f"{pr.ORG}/server", "permissions": {"push": True}}
        self.refs = {}  # branches besides dev: their head
        self.pulls = {}  # number: the PR
        self.search = []  # what a search of issues and PRs finds, as items
        self.releases = []  # newest first, as GitHub lists them
        self.tags = {}  # a release's tag: its commit
        self.refused = {}  # "METHOD path" prefix: the code GitHub answers with
        self.lost = set()  # "METHOD path" prefixes whose write lands, then raises like a timeout
        self.writes = []
        self._made = 0

    def install(self, monkeypatch, behind):
        def api(method, path, token, body=None, **more):
            route = re.sub(r"^https://api.github.com/", "", path)
            if not (route.startswith((self.SERVER, "search/")) or route == self.SERVER.rstrip("/")):
                return behind(method, path, token, body, **more)
            said = f"{method} {route}"
            for prefix, code in self.refused.items():
                if said.startswith(prefix):
                    raise RuntimeError(f"{said}: {code}") from urllib.error.HTTPError(route, code, "refused", {}, None)
            if method != "GET":
                self.writes.append(said)
            result = self.answer(method, route, body or {})
            if any(said.startswith(prefix) for prefix in self.lost):
                self.lost = {p for p in self.lost if not said.startswith(p)}
                raise RuntimeError(f"{said}: timed out after it landed")
            return copy.deepcopy(result)

        monkeypatch.setattr(pr, "api", api)

    def commit(self, tree, parents, message=""):
        self._made += 1
        sha = f"{self._made:040x}"
        self.commits[sha] = {"tree": tree, "parents": list(parents), "message": message}
        return sha

    def descends(self, sha, ancestor):
        seen = [sha]
        while seen:
            now = seen.pop()
            if now == ancestor:
                return True
            seen += (self.commits.get(now) or {}).get("parents", [])
        return False

    def answer(self, method, route, body):
        route, _, query = route.partition("?")
        if route.startswith("search/"):
            return {"items": self.search}
        if route == self.SERVER.rstrip("/"):
            return self.repo
        rest = route[len(self.SERVER):]
        if rest.startswith("git/") and not (method == "GET" and rest.startswith("git/commits/")):
            return self.on_git(method, rest, body)
        if rest == "branches/dev":
            return {"commit": {"sha": self.head}}
        if match := re.fullmatch(r"contents/(.+)", rest):
            return self.files.get((query.removeprefix("ref="), match[1]))
        if match := re.fullmatch(r"git/commits/(\w+)", rest):
            return self.shown(match[1])
        if match := re.fullmatch(r"compare/(\w+)\.\.\.([\w.]+)", rest):
            base, head = match[1], self.tags.get(match[2], match[2])
            if base not in self.commits or head not in self.commits:
                return None
            return {"status": "identical" if base == head else "ahead" if self.descends(head, base) else "diverged"}
        if rest == "releases":
            return self.releases
        if rest == "pulls" and method == "GET":
            head = unquote(re.search(r"head=([^&]+)", query)[1])
            return [p for p in self.pulls.values() if p["head"]["label"] == head]
        if rest == "pulls":
            branch = body["head"]
            assert ":" not in branch and branch in self.refs and body["base"] == "dev" and body["draft"] is True
            number = 9000 + len(self.pulls)
            self.pulls[number] = {"number": number, "state": "open", "draft": True, "merged_at": None, "merge_commit_sha": None,
                                  "created_at": "2026-12-14T00:00:00Z",
                                  "title": body["title"], "body": body["body"], "head": {"label": f"{pr.ORG}:{branch}", "sha": self.refs[branch]}}
            return self.pulls[number]
        if match := re.fullmatch(r"pulls/(\d+)", rest):
            return self.pulls.get(int(match[1]))
        raise AssertionError(f"not faked: {method} {route}")

    def on_git(self, method, rest, body):
        if rest == "git/trees":
            files = {item["path"]: item["content"] for item in body["tree"]}
            sha = hashlib.sha1(json.dumps([body["base_tree"], files], sort_keys=True).encode()).hexdigest()
            self.trees[sha] = {"base": body["base_tree"], "files": files}
            return {"sha": sha}
        if match := re.fullmatch(r"git/ref/heads/(.+)", rest):
            return {"object": {"sha": self.refs[match[1]]}} if match[1] in self.refs else None
        if rest == "git/refs":
            branch = body["ref"].removeprefix("refs/heads/")
            if branch in self.refs or body["sha"] not in self.commits:
                raise RuntimeError("422") from urllib.error.HTTPError(rest, 422, "Unprocessable", {}, None)
            self.refs[branch] = body["sha"]
            return {"ref": body["ref"]}
        if rest == "git/commits":
            return {"sha": self.commit(body["tree"], body["parents"], body["message"])}
        if match := re.fullmatch(r"git/refs/heads/(.+)", rest):
            if match[1] not in self.refs:
                return None
            if not (body.get("force") or self.descends(body["sha"], self.refs[match[1]])):
                raise RuntimeError("422 not a fast forward") from urllib.error.HTTPError(rest, 422, "Unprocessable", {}, None)
            self.refs[match[1]] = body["sha"]
            return {"object": {"sha": body["sha"]}}
        raise AssertionError(f"not faked: {method} git {rest}")

    def shown(self, sha):
        found = self.commits.get(sha)
        return found and {"sha": sha, "tree": {"sha": found["tree"]}, "parents": [{"sha": p} for p in found["parents"]],
                          "message": found.get("message", "")}
