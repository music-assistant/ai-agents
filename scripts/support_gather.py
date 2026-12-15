#!/usr/bin/env python3
"""Put what the writer of a support answer reads into one folder, the box. Reads GitHub and changes nothing there.

support's own triage package, ma_triage, reads the issue's form and its attachments and finds the docs and the similar posts;
its model calls are turned off, and the only model call made here is one embedding, for the docs and the similar posts. An
attachment is fetched only through ma_triage.attachments and never run, and of a log the box gets only what
ma_triage.logscan.redact leaves. Every file of the box is written without token shapes. `repo/` is the server's dev branch and
`frontend/` the frontend's main, fetched by git with no token, as respond_gather fetches a PR's code; what of them holds a token is
left to `sandbox_check.py remove`.

Environment:
  REQUEST            the dispatch's request: base64 of its JSON, as support_router.py sends it
  READ_TOKEN         a token that can read the public repos and this one
  GH_MODELS_TOKEN    a token for GitHub Models, for the one embedding; without it, or when the call fails, docs and similar posts are
                     ranked on words
  SUPPORT_SCRIPTS    the folder that holds support's ma_triage
  WRITER_MODEL       the writer's model, for the box's model.txt
  SUPPORT_CHECK_MODEL  the check's model, for the box's check-model.txt
  GITHUB_REPOSITORY  this repo (music-assistant/pr-triage)
  BOT_BOX            the box, an empty folder
  GATHERED           the file for what act needs; not in the box
  GITHUB_OUTPUT      gets write=true, or write=false when the issue is closed, muted, skipped or a translation and the box stays empty
"""
import base64
import contextlib
import difflib
import hashlib
import importlib
import io
import json
import os
import re
import sys
import tempfile
from pathlib import Path
from types import SimpleNamespace
from urllib.parse import quote

# With -I a script doesn't find the modules beside it
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True
import poll_replies as pr  # noqa: E402
import respond_gather as rg  # noqa: E402
import responses  # noqa: E402
import support_router  # noqa: E402
import support_status  # noqa: E402
from sandbox_check import RemovalRefused, check_plain  # noqa: E402

REPO, SERVER, FRONTEND = "support", f"{pr.ORG}/server", f"{pr.ORG}/frontend"
BARE_REF = re.compile(r"(?<![\w/#\[-])#(\d+)\b")
EVENTS = ("new", "edited", "reply", "team")
ROLES = ("maintainer", "reporter", "other")
LOGIN = r"[A-Za-z0-9][A-Za-z0-9-]*"
MODULES = ("config", "template", "attachments", "diagnostics", "logscan", "analyze", "versioncheck", "providers", "embeddings",
           "retrieval", "similar", "models", "gh")
FILES = ("request.json", "issue.md", "edits.md", "thread.md", "facts.md", "log.md", "provider.md", "docs.md", "related.md", "server.md",
         "releases.md", "status.json", "earlier.md", "guidelines.md", "repo-standards.md", "memory-index.md", "memory.md", "model.txt", "check-model.txt")
GUIDELINES = ("How to review", "Posting to GitHub")
DOCS = 6
MAX_ISSUE = 20_000  # characters of issue.md
CUT = "\n(The rest was left out: it is too long.)\n"
MAX_THREAD = 60_000  # bytes of thread.md
UNAVAILABLE = "Not available this run.\n"  # docs.md, related.md, server.md or releases.md when what they come from failed
MAX_LOG = 60_000  # bytes of log.md
AFTER = 40  # lines kept after one worth reading, up to the next line with a time
WORTH = re.compile(r"Traceback \(most recent call last\)|\b(?:CRITICAL|ERROR|WARNING|FATAL)\b|\w+(?:Error|Exception)\b")
STAMP = re.compile(r"^\s*\d{4}-\d{2}-\d{2}[ T]\d{2}:\d{2}")
COMMITS = 30
RELEASE_PAGES = 3  # of 100 of the server's releases, nightly builds among them: about seven months, more than a beta cycle
MAX_RELEASES = 200_000  # bytes of releases.md
RELEASES_CUT = "\n(The older releases were left out: this file is full.)\n"
LEFT_OUT = ("Maintenance and dependency bumps", "Thanks to our contributors")  # sections of a release's notes that fix nothing
CHANNELS = {None: "stable", "a": "alpha", "b": "beta", "rc": "RC"}
MODEL = r"[A-Za-z0-9][\w.-]*"  # a model's name, as respond_gather checks WRITER_MODEL
# Every version of the body, newest first: GitHub keeps each one whole, the first as it was opened
EDITS = ("query($owner: String!, $name: String!, $number: Int!) { repository(owner: $owner, name: $name) "
         "{ issue(number: $number) { userContentEdits(first: 100) { nodes { diff } } } } }")
MAX_EDITS = 20_000  # characters of edits.md


def gather(request, box, token, models_token):
    """Fill the box for a request, and return what act needs. With write false (the issue is closed, muted, skipped or a translation)
    the box stays empty."""
    models = {name: os.environ[env] for name, env in (("model.txt", "WRITER_MODEL"), ("check-model.txt", "SUPPORT_CHECK_MODEL"))}
    if not all(re.fullmatch(MODEL, model, re.A) for model in models.values()):
        raise RuntimeError("WRITER_MODEL or SUPPORT_CHECK_MODEL isn't a model's name")
    ma = load_ma_triage()
    triage, number = os.environ["GITHUB_REPOSITORY"], request["issue"]
    issue = rg.api("GET", f"repos/{pr.ORG}/{REPO}/issues/{number}", token)
    if issue is None:
        raise RuntimeError("the issue can't be found")
    comments = rg.again(lambda: list(pr.paged(f"repos/{pr.ORG}/{REPO}/issues/{number}/comments", token)))
    team = rg.again(pr.team_list, triage, token)
    reporter, labels = rg.login_of(issue.get("user")), [str((label or {}).get("name")) for label in issue.get("labels") or []]
    kind = ma.template.form_kind(labels)
    muted = rg.again(support_router.Store, triage, token).state["issues"].get(str(number), {}).get("muted")
    found = support_status.find(comments)
    status, status_id = (support_status.parse(found["body"]), found["id"]) if found else ({}, None)
    people = list(dict.fromkeys([reporter] + [rg.login_of(c.get("user")) for c in comments if not pr.is_bot(c.get("user"))]))
    record = {"issue": number, "reporter": reporter, "team": sorted(team), "people": people, "codeowners": [],
              "provider_labels": [], "repo_labels": [], "status_comment_id": status_id, "body_sha": body_hash(issue.get("body")),
              "seen_comment": max((c["id"] for c in comments), default=0),
              "write": issue.get("state") == "open" and not muted and not set(labels) & support_router.SKIP_LABELS and kind != "translation"}
    if not record["write"]:
        return record

    title, body = str(issue.get("title") or ""), str(issue.get("body") or "")
    gh = ma.gh.GitHubClient(token, repo=ma.config.SUPPORT_REPO, dry_run=True)
    if ma.providers.load_manifests(gh):
        ma.providers.load_community_providers()
    put(box, "request.json", json.dumps(request, indent=1))
    text = f"# support#{number}, by @{reporter}\n\n## Title\n\n{rg.quoted(title)}\n\n## Body\n\n{rg.quoted(body)}\n"
    put(box, "issue.md", text if len(text) <= MAX_ISSUE else text[:MAX_ISSUE - len(CUT)] + CUT)
    put(box, "edits.md", optional(lambda: edits_text(number, body, status.get("body"), token)))
    put(box, "thread.md", thread_text([f"## comment-{c['id']} by {rg.login_of(c.get('user'))} ({role(c.get('user'), reporter, team)})\n"
                                       f"{rg.quoted(c.get('body'))}\n" for c in comments]))
    said = [c.get("body") or "" for c in comments if rg.login_of(c.get("user")) == reporter]
    texts = [body] + said
    diag, log, attached = attachment(ma, texts)
    version, source = installed_server(ma, body, said, diag, attached)
    put(box, "facts.md", ma.logscan.redact(facts(ma, gh, body, kind, diag, texts, version, source)))
    put(box, "log.md", log_excerpts(ma, diag, log))
    detected = sorted(ma.providers.detect_reported_provider_labels(title, body), key=str.lower)[:ma.config.MAX_REPORTED_PROVIDERS]
    community = [p for label in detected if (p := ma.providers.community_provider(label))]
    builtin = [label for label in detected if label not in {p.domain for p in community}]
    if len(detected) == 1 and builtin:
        record["codeowners"] = ma.providers.resolve_maintainers(gh, builtin[0])
    record["provider_labels"], record["repo_labels"] = builtin, sorted(gh.list_labels())
    put(box, "provider.md", provider_text(ma, gh, detected, builtin, community))
    try:
        vector = ma.embeddings.embed_text(f"{title}\n\n{body}".strip(), token=models_token) if models_token else None
    except Exception:
        vector = None  # ranked on words, as without the models token
    put(box, "docs.md", optional(lambda: docs_text(ma, gh, title, body, vector)))
    put(box, "related.md", optional(lambda: related_text(ma, gh, title, body, number, vector, set(builtin))))
    try:
        releases = server_releases(ma, token)
    except Exception:
        releases = None  # server.md and releases.md say they aren't available
    put(box, "server.md", optional(lambda: server_text(ma, number, version, builtin, releases, token)))
    put(box, "releases.md", optional(lambda: releases_text(ma, version, releases)))
    put(box, "status.json", json.dumps(status, indent=1))
    put(box, "earlier.md", earlier(responses.read(rg.api, triage, REPO, number, token), request["request_id"]))
    put(box, "guidelines.md", guidelines(triage, token))
    put(box, "repo-standards.md", rg.standards("server", "dev", token))
    put(box, "memory-index.md", rg.public("index.md"))
    put(box, "memory.md", rg.public("memory.md"))
    for name, model in models.items():
        put(box, name, model)
    fetch_code(box / "repo", SERVER, "dev")
    fetch_code(box / "frontend", FRONTEND, "main")
    try:
        check_plain(box)
    except RemovalRefused as err:
        raise RuntimeError(f"the code: {err}") from None
    return record


def fetch_code(folder, repo, branch):
    """A repository's branch into a folder, as respond_gather fetches a PR: shallow, by git with no token and no configuration,
    its store outside the box, and nothing of it run."""
    env = rg.git_env()
    with tempfile.TemporaryDirectory() as store:
        at = ["--git-dir", store]
        rg.run_git(env, "init", "-q", "--bare", "--template=", store)
        Path(store, "info").mkdir(exist_ok=True)
        Path(store, "info", "attributes").write_bytes(rg.ATTRIBUTES.encode())  # before any .gitattributes of the code
        rg.run_git(env, *at, "fetch", "-q", "--depth=1", "--no-tags", "--no-recurse-submodules", "--no-auto-gc", f"{rg.HOST}/{repo}.git",
                   f"refs/heads/{branch}")
        folder.mkdir()
        rg.run_git(env, *at, "--work-tree", str(folder), "checkout", "-q", "-f", "--detach", "FETCH_HEAD")


def load_ma_triage():
    """ma_triage's modules, from the folder SUPPORT_SCRIPTS names, with its own model calls turned off."""
    os.environ.update(TRIAGE_AI_ENABLED="false", TRIAGE_RAG_ENABLED="false")
    if os.environ["SUPPORT_SCRIPTS"] not in sys.path:
        sys.path.append(os.environ["SUPPORT_SCRIPTS"])
    ma = SimpleNamespace(**{name: importlib.import_module(f"ma_triage.{name}") for name in MODULES})
    if ma.config.AI_ENABLED or ma.config.RAG_ENABLED:
        raise RuntimeError("ma_triage's model calls are on")
    return ma


def load_request(text):
    """The request of a dispatch. Raises RuntimeError unless it is as support_router.py sends it."""
    try:
        request = json.loads(base64.b64decode(text, validate=True))
        number, event = request["issue"], request["event"]
        right = (set(request) == set(support_router.TOLD) and rg.is_id(number) and event in EVENTS
                 and re.fullmatch(rf"support-{number}-{event}-(?:[0-9a-f]{{12}}|[1-9][0-9]*)", request["request_id"])
                 and all(set(c) == {"id", "by", "role"} and rg.is_id(c["id"]) and re.fullmatch(LOGIN, c["by"]) and c["role"] in ROLES
                         for c in request["comments"])
                 and (request["requested_by"] is None or re.fullmatch(LOGIN, request["requested_by"])))
    except (ValueError, KeyError, TypeError, AttributeError, RecursionError):
        right = False
    if not right:
        raise RuntimeError("the request isn't valid")
    return request


def role(user, reporter, team):
    found = rg.role(user, reporter, team)
    return "reporter" if found == "author" else found


def put(box, name, text):
    rg.put(box, name, text, FILES)


def optional(make):
    """What make returns, or UNAVAILABLE when it fails: the docs, the similar posts and the server's searches are optional."""
    try:
        return make()
    except Exception:
        return UNAVAILABLE


def body_hash(body):
    """What the status comment keeps of the body an answer read."""
    return hashlib.sha256(str(body or "").replace("\r\n", "\n").encode()).hexdigest()[:16]


def edits_text(number, body, seen, token):
    """edits.md: how the issue's body changed since the version an answer last read, whose body_hash is seen."""
    head = "# What changed in the issue since you last answered it\n\n"
    if not isinstance(seen, str):
        return head + "(Not known: no earlier answer says which version it read.)\n"
    if seen == body_hash(body):
        return head + "(Nothing: the body is as you last read it.)\n"
    found = rg.again(pr.api, "POST", "graphql", token, {"query": EDITS, "variables": {"owner": pr.ORG, "name": REPO, "number": number}})
    if (found or {}).get("errors"):
        raise RuntimeError("the issue's edits can't be read")
    nodes = (((((found or {}).get("data") or {}).get("repository") or {}).get("issue") or {}).get("userContentEdits") or {}).get("nodes") or []
    old = next((n["diff"] for n in nodes if isinstance((n or {}).get("diff"), str) and body_hash(n["diff"]) == seen), None)
    if old is None:
        return head + "(Not known: the version you last read isn't in the issue's edit history.)\n"
    lines = difflib.unified_diff(old.replace("\r\n", "\n").splitlines(), str(body).replace("\r\n", "\n").splitlines(), "before", "now", n=1,
                                 lineterm="")
    text = "\n".join(lines)
    return head + rg.quoted(text if len(text) <= MAX_EDITS else text[:MAX_EDITS] + CUT) + "\n"


def thread_text(blocks):
    """The comments' blocks, the newest whole ones that fit MAX_THREAD, after a line that says how many older ones were left out.
    A newest one that doesn't fit alone is cut."""
    room, kept = MAX_THREAD - 100, []  # 100 for that line
    for block in reversed(blocks):
        room -= len(block.encode(errors="replace")) + 1
        if room < 0:
            break
        kept.insert(0, block)
    if blocks and not kept:
        kept = [blocks[-1].encode(errors="replace")[:MAX_THREAD - 200].decode(errors="ignore") + "\n(cut)\n"]
    out = len(blocks) - len(kept)
    return "\n".join(([f"({out} older comments were left out: the thread is too long.)\n"] if out else []) + kept)


# --- the attachment -------------------------------------------------------------------------------

def attachment(ma, texts):
    """Diagnostics, redacted log and index of the newest reporter attachment."""
    for index in reversed(range(len(texts))):
        text = texts[index]
        if url := ma.attachments.find_diagnostics_url(text):
            raw = ma.attachments.download_capped(url)
            return (raw is not None and ma.diagnostics.try_parse(raw)) or False, None, index
        if ma.config.SCAN_LOGS and (urls := ma.attachments.find_log_urls(text)):
            raw = ma.attachments.download_log_windowed(urls[0])
            return (ma.logscan.scan_log(raw), ma.logscan.redact(raw), index) if raw else (False, None, index)
    return None, None, -1


CURRENT_SERVER = re.compile(
    r"^(?:(?:I(?:'ve| have)? )?(?:upgraded|updated|switched) (?:the server |MA )?to|"
    r"I(?:'m| am) (?:now )?(?:on|running)|now (?:on|running)) "
    r"(?:(?:Music Assistant|MA)(?: server)? |server )?(?:version )?(v?\d[\w.]{0,40}\d)(?=$|[.!,](?:\s|$)| and )", re.I)


def installed_server(ma, body, said, diag, attached):
    """Resolve a server build without treating other people's versions or proposed upgrades as installed."""
    parse = ma.versioncheck.parse_version
    form = ma.template.extract_version(body)
    current, source = (form, "form") if parse(form) else (None, "unknown")
    for index, text in reversed(list(enumerate(said, 1))):
        updates = [m[1] for line in text.splitlines() if (m := CURRENT_SERVER.match(line.strip()))]
        if not updates:
            continue
        if len(set(updates)) != 1 or not parse(updates[0]):
            return None, "unclear reporter update"
        current, source = updates[0], "reporter follow-up"
        if index > attached:
            return current, source + " (any attachment predates this update)"
        break
    observed = diag.system.version if diag else None
    if parse(observed):
        if current and parse(current) != parse(observed):
            return None, f"conflict: {source} {current} vs attachment {observed}"
        return observed, "attachment"
    return current, source


def facts(ma, gh, body, kind, diag, texts, version, source):
    """facts.md: what the form and the attachment say, and what ma_triage's checks make of them."""
    reported, install = ma.template.extract_version(body), ma.template.extract_install_method(body)
    verdict = ma.versioncheck.evaluate(version, gh)
    found = [f for f in [ma.analyze.install_method_finding(install)] if f]
    if diag:
        found += ma.analyze.analyze(diag, gh)[0]
    if version and not (diag and diag.system.version == version):
        found += ma.analyze.version_findings(version, gh)[0]
    kind_of_file = ("a log file" if diag.from_log else "a diagnostics report") if diag else "one that couldn't be read" if diag is False else "none"
    lines = [
        f"- Form: {kind}", f"- Missing sections: {', '.join(ma.template.missing_sections(body, kind)) or 'none'}",
        f"- Screenshot or recording attached: {yes(any(ma.attachments.has_media_attachment(t) for t in texts))}",
        f"- Form replaced by the reporter's own text: {yes(ma.template.form_replaced(body, kind))}",
        f"- Reported version: {rg.line_of(reported or 'not given')}", f"- Install method: {rg.line_of(install or 'not given')}",
        f"- Attachment: {kind_of_file}",
        f"- Installed server: {rg.line_of(version or 'unknown')} ({rg.line_of(source)}). Attachment findings describe that snapshot only.",
        f"- Version: {rg.line_of(version or 'unknown')}; latest stable {verdict.latest_stable or 'unknown'}; outdated: {yes(verdict.outdated)};"
        f" pre-release: {yes(verdict.prerelease)}",
        f"- Safe mode: {'unknown' if not diag or diag.system.safe_mode is None else yes(diag.system.safe_mode)}"]
    errored = diag.providers_in_error if diag else []
    lines += ["", "## Providers in error", ""] + ([f"- {rg.line_of(p.domain)}: {rg.line_of(p.last_error or 'unavailable')}" for p in errored]
                                                  or ["none"])
    lines += ["", "## Top exceptions", ""] + ([
        f"- {rg.line_of(e.exc_type)} x{e.count}, fingerprint {rg.line_of(e.fingerprint)}: {rg.line_of(e.message or '')}"
        for e in (diag.exceptions if diag else [])[:ma.config.MAX_EXCEPTIONS_SHOWN]] or ["none"])
    lines += ["", "## Findings", ""] + ([f"### {f.severity.value}: {f.title}\n\n{f.detail}\n" for f in found] or ["none"])
    return "\n".join(["# Facts", "", *lines, ""])


def log_excerpts(ma, diag, log):
    """log.md: the lines of a redacted log worth reading, or a report's tracebacks, redacted; the newest MAX_LOG bytes."""
    if log:
        lines, keep = log.splitlines(), set()
        for at, line in enumerate(lines):
            if WORTH.search(line):
                keep.add(at)
                for after in range(at + 1, min(at + 1 + AFTER, len(lines))):
                    if STAMP.match(lines[after]):
                        break
                    keep.add(after)
        text, last = [], None
        for at in sorted(keep):
            text += (["..."] if last is not None and at != last + 1 else []) + [lines[at]]
            last = at
        if not text:
            return "(No lines worth reading in the attached log.)\n"
        text = "\n".join(text)
    elif diag:
        text = "\n".join(f"## {e.exc_type} x{e.count}\n{ma.logscan.redact(e.traceback or e.message or '')}\n"
                         for e in diag.exceptions[:ma.config.MAX_EXCEPTIONS_SHOWN])
    else:
        return "(No log or diagnostics report is attached.)\n"
    data = text.encode(errors="replace")
    return text + "\n" if len(data) <= MAX_LOG else rg.LEFT_OUT + data[-MAX_LOG:].split(b"\n", 1)[-1].decode(errors="replace") + "\n"


def yes(value):
    return "yes" if value else "no"


# --- providers, docs, similar posts and the server ------------------------------------------------

def provider_text(ma, gh, detected, builtin, community):
    """provider.md: the providers the report names, their docs and codeowners, and a community provider's own tracker."""
    lines = ["# Providers", "", f"Named in the report: {', '.join(detected) or 'none'}", ""]
    for label in builtin:
        doc = ma.providers.resolve_provider_doc(gh, label)
        owners = ma.providers.resolve_maintainers(gh, label)
        lines += [f"## {label}", "", f"- Documentation: {doc.url if doc else 'none'}",
                  f"- Codeowners outside the core team: {', '.join('@' + o for o in owners) or 'none'}", ""]
    if len(detected) == 1 and community:
        p = community[0]
        lines += ["## Community provider", "", f"- {rg.line_of(p.name)} ({p.domain}) is a community provider, maintained outside the team.",
                  f"- Catalog status: {rg.line_of(p.status)}", f"- Its maintainer takes reports at: {p.report_url}",
                  f"- Documentation: {p.documentation or 'none'}", ""]
    return "\n".join(lines)


def docs_text(ma, gh, title, body, vector):
    """docs.md: the top doc sections, ranked by meaning and words when there is a vector, else by words."""
    index = ma.embeddings.load_index(gh, ma.config.DOCS_INDEX_PATH) or {}
    dense = vector is not None and ma.embeddings.index_is_current(index)
    chunks = [ma.models.DocChunk(id=str(c.get("id", "")), path=str(c.get("path", "")), url=str(c.get("url", "")), title=str(c.get("title", "")),
                                 heading=str(c.get("heading", "")), text=str(c.get("text", "")), breadcrumbs=list(c.get("breadcrumbs") or []),
                                 embedding=ma.retrieval.decode_vec(c.get("embedding")) if dense else [])
              for c in index.get("chunks") or [] if isinstance(c, dict)]
    hits = ma.retrieval.retrieve_docs(vector if dense else None, f"{title}\n\n{ma.template.strip_boilerplate(body)}".strip(), chunks, k=DOCS)
    lines = [f"# Doc sections ({'dense and lexical' if dense else 'lexical'} retrieval)", ""]
    for n, hit in enumerate(hits, 1):
        lines += [f"## {n}. {rg.line_of(hit.chunk.label)}", "", hit.chunk.url, "", rg.quoted(hit.chunk.text), ""]
    return "\n".join(lines if hits else lines + ["(None found.)", ""])


def related_text(ma, gh, title, body, number, vector, provider_labels):
    """related.md: similar posts, as ma_triage's similar finds them."""
    posts = ma.embeddings.load_posts(gh) if vector else []
    found = ma.similar.find_related(gh, query_vec=vector, title=title, body=body, posts=posts, exclude_number=number,
                                    text_posts=None if posts else ma.embeddings.load_posts_text(gh), provider_labels=provider_labels)
    lines = ["# Similar posts", ""]
    for post in found:
        lines += [f"- #{post.number} ({post.kind}, {rg.line_of(post.state or 'unknown')}, score {post.score}, {post.source}): {post.url}",
                  rg.quoted(post.title)]
    return "\n".join(lines + ([] if found else ["(None found.)"]) + [""])


def server_releases(ma, token):
    """The server's releases of its newest RELEASE_PAGES pages as (version, release), newest version first, without drafts and
    nightly builds."""
    found = []
    for page in range(1, RELEASE_PAGES + 1):
        batch = rg.api("GET", f"repos/{SERVER}/releases?per_page=100&page={page}", token) or []
        found += batch
        if len(batch) < 100:
            break
    pairs = [(v, r) for r in found if not r.get("draft") and (v := ma.versioncheck.parse_version(r.get("tag_name"))) and v.dev is None]
    return sorted(pairs, key=lambda pair: pair[0], reverse=True)


def server_text(ma, number, version, builtin, releases, token):
    """server.md: the newest stable tag and the newest beta or RC after it, the commits to the named providers on dev since the
    reporter's version, and the server PRs that mention the issue."""
    if releases is None:
        raise RuntimeError("the server's releases couldn't be read")
    newest = next((v for v, _ in releases if not v.is_prerelease), None)
    stable = next((r["tag_name"] for v, r in releases if v == newest), "unknown")
    beta = next((r["tag_name"] for v, r in releases if v.is_prerelease and (newest is None or newest < v)), "none")
    lines = ["# music-assistant/server", "", f"- Latest stable: {stable}", f"- Latest beta: {beta}", ""]
    tagged = rg.api("GET", f"repos/{SERVER}/commits/{version}", token) if ma.versioncheck.parse_version(version) and builtin else None
    since = ((((tagged or {}).get("commit") or {}).get("committer")) or {}).get("date")
    for label in builtin if since else []:
        path = f"{ma.config.PROVIDERS_DIR}/{ma.providers.provider_manifest_domain(label)}"
        commits = rg.api("GET", f"repos/{SERVER}/commits?sha=dev&path={quote(path, safe='')}&since={quote(since, safe='')}&per_page={COMMITS}",
                         token) or []
        subjects = "\n".join(f"{c['sha'][:12]} {server_refs((c['commit']['message'] or '').splitlines()[0])}" for c in commits)
        lines += [f"## Commits on dev since {version} in {path}", "", rg.quoted(subjects) or "(None.)", ""]
    query = f'repo:{SERVER} is:pr "{pr.ORG}/{REPO}/issues/{number}" OR "{pr.ORG}/{REPO}#{number}"'
    items = (rg.api("GET", f"search/issues?q={quote(query, safe='')}&per_page=20", token) or {}).get("items") or []
    named = [(i, "merged" if (i.get("pull_request") or {}).get("merged_at") else i.get("state")) for i in items]
    pulls = "\n".join(f"{SERVER}#{i['number']} ({state}) {server_refs(rg.line_of(i.get('title')))}" for i, state in named
                      if state in ("open", "merged"))
    return "\n".join(lines + [f"## Server PRs that mention support#{number}", "", rg.quoted(pulls) or "(None.)", ""])


def releases_text(ma, version, releases):
    """Keep the installed notes first, then newer releases and the history of this release line."""
    if releases is None:
        raise RuntimeError("the server's releases couldn't be read")
    reported = ma.versioncheck.parse_version(version)
    stables = [(v, r["tag_name"]) for v, r in releases if not v.is_prerelease]
    if reported is None:
        floor = stables[0][0] if stables else None
        kept = [(v, r) for v, r in releases if floor is None or not v < floor]
        intro = "The reporter's version isn't known: the latest stable and every beta and RC after it."
    else:
        exact = [(v, r) for v, r in releases if v == reported]
        kept = exact + [(v, r) for v, r in releases if reported < v or
                        (v < reported and (v.major, v.minor) == (reported.major, reported.minor))]
        intro = f"Installed server: {version}. " + ("Exact tag first." if exact else "No exact tag found.")
    text = f"# Release notes of music-assistant/server\n\n{intro} Limited history; nightly builds and dependency bumps are left out.\n"
    for v, r in kept:
        relation = "unknown" if not reported or reported.dev is not None else (
            "installed" if v == reported else "later" if reported < v else "earlier")
        part = (f"\n## {r['tag_name']} ({CHANNELS.get(v.pre_kind, v.pre_kind)}, {str(r.get('published_at') or '')[:10]}) [{relation}]\n\n"
                f"{rg.quoted(notes(r.get('body')))}\n")
        if len((text + part + RELEASES_CUT).encode()) > MAX_RELEASES:
            return text + RELEASES_CUT
        text += part
    return text if kept else text + "\n(No matching releases found.)\n"


def notes(body):
    """A release's notes without its own heading and the sections that bump dependencies or thank people."""
    kept, skip = [], False
    for line in str(body or "").splitlines():
        if line.startswith("#"):
            skip = any(name in line for name in LEFT_OUT)
            if skip or line.startswith("## "):
                continue
        if not skip and line.strip():
            kept.append(line)
    return server_refs("\n".join(kept))


def server_refs(text):
    """The text with a bare #N, which in the support repo would name a support issue, written as music-assistant/server#N. A
    link's own text, such as [#3602](.../frontend/pull/3602), stays."""
    return BARE_REF.sub(rf"{SERVER}#\1", text)


# --- the rest of the box --------------------------------------------------------------------------

def earlier(log, rid):
    """The entries of the issue's log, but for this request's."""
    blocks = []
    for entry in log:
        if entry.get("request_id") != rid:
            lines = [f"Request: {rg.line_of(entry.get('request_id') or '-')}, {rg.line_of(entry.get('time') or '-')}",
                     f"Outcome: {rg.line_of(entry.get('outcome') or '-')}", f"Summary: {rg.line_of(entry.get('summary') or '-')}"]
            blocks += ["## An earlier request", rg.quoted("\n".join(lines)), ""]
    return "\n".join(blocks)


def guidelines(triage, token):
    text = rg.api("GET", f"repos/{triage}/contents/CLAUDE.md", token, accept="application/vnd.github.raw", raw=True, errors="replace") or ""
    parts = [re.search(rf"^## {name}\n.*?(?=^## |\Z)", text, re.M | re.S) for name in GUIDELINES]
    if not all(parts):
        raise RuntimeError("CLAUDE.md lacks its review or posting rules")
    return "".join(part[0] for part in parts)


def main():
    try:
        env, box = os.environ, Path(os.environ["BOT_BOX"])
        request = load_request(env["REQUEST"])
        env.pop("GITHUB_STEP_SUMMARY", None)  # ma_triage writes there, and to stderr, what it reads of the issue
        with contextlib.redirect_stderr(io.StringIO()):
            gathered = gather(request, box, env["READ_TOKEN"], env.get("GH_MODELS_TOKEN") or None)
        Path(env["GATHERED"]).write_text(json.dumps(gathered))
        with open(env["GITHUB_OUTPUT"], "a") as output:
            output.write(f"write={'true' if gathered['write'] else 'false'}\n")
    except Exception as err:
        # Its own words may hold text of the issue
        print(f"gathering failed: {type(err).__name__} {getattr(err.__cause__, 'code', '')}".rstrip())
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
