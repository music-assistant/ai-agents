"""Whether a newcomer's PR shows that its change is needed: the rule behind the `Bot-MArley / Contribution` check.

The gate runs it over the open PRs and keeps the outcome in gate.json under `contribution`: {"since": {repo: iso}, "prs": {key: record}}.
While a record's status is in HELD, the gate starts no review of the PR. publish_contribution.py shows the outcome on the PR.
"""
import hashlib
import json
import os
import re

import poll_replies as poll

REPOS = ("server", "frontend")
FREE = {"documentation", "maintenance", "ci", "dependencies"}  # types that need no link
KINDS = FREE | {"bugfix", "new-feature", "enhancement", "new-provider", "breaking-change", "refactor"}
MIN_VOTES = 50  # a feature request needs more than this
MIN_REVIEWS = 2  # asked for in the PR form; only shown, never required
MAX_LINKS = 10
HELD = ("missing", "decide")
ISSUE_REPOS = ("support", "server", "frontend")
TICKED = re.compile(r"[-*][ \t]*\[[xX]\].*`([a-z-]+)`")
LINK = re.compile(r"(?<![\w/.-])(?:https://github\.com/)?(?:orgs/)?music-assistant(?:/(support|server|frontend|backlog))?"
                  r"(?:/(issues|discussions)/|(#))([1-9][0-9]{0,8})\b", re.ASCII)


def mode():
    """live, dry-run, or off for anything else."""
    value = os.environ.get("CONTRIBUTION_CHECKS", "")
    return value if value in ("live", "dry-run") else "off"


def repos():
    """The repositories the check covers; one it doesn't know is left out."""
    named = {name.strip() for name in os.environ.get("CONTRIBUTION_CHECK_REPOS", "").split(",")}
    return [name for name in REPOS if name in named]


def visible(body):
    """The description without its HTML comments. A plain scan: the text is anyone's, and a pattern can be made to take minutes on it."""
    body, kept, at = body or "", [], 0
    while (start := body.find("<!--", at)) >= 0 and (end := body.find("-->", start + 4)) >= 0:
        kept.append(body[at:start])
        at = end + 3
    return "".join(kept) + body[at:]


def kind_of(node):
    """The PR's type: its one type label, which a maintainer can correct, or else the one ticked box; None when that isn't clear."""
    ticked = (TICKED.fullmatch(line.strip()) for line in visible(node.get("body")).splitlines())
    for found in ({label["name"] for label in node["labels"]["nodes"]}, {match[1] for match in ticked if match}):
        if len(found & KINDS) == 1:
            return next(iter(found & KINDS))
    return None


def links_of(body):
    """What the description links, as (repo, "issue" or "discussion", number), in its order and at most MAX_LINKS."""
    found = []
    for repo, route, _, number in LINK.findall(visible(body)):
        what = "discussion" if route == "discussions" else "issue"
        repo = repo or ("support" if what == "discussion" else "")  # the organisation's discussions live in support
        if repo and (what == "issue" or repo == "support"):
            found.append((repo, what, int(number)))
    return list(dict.fromkeys(found))[:MAX_LINKS]


def look_up(login, repo, links, token):
    """{"merged", "reviews", "issues", "board", "votes"} for the author and those links that exist. Raises when GitHub can't be read."""
    parts = [f'merged: search(type: ISSUE, first: 0, query: "org:{poll.ORG} is:pr is:merged author:{login}") {{ issueCount }}',
             f'reviews: search(type: ISSUE, first: 0, query: "repo:{poll.ORG}/{repo} is:pr reviewed-by:{login} -author:{login}") {{ issueCount }}']
    for i, (where, what, number) in enumerate(links):
        fields = "upvoteCount" if what == "discussion" else "number"
        parts.append(f'l{i}: repository(owner: "{poll.ORG}", name: "{where}") {{ {what}(number: {number}) {{ {fields} }} }}')
    out = poll.api("POST", "graphql", token, {"query": "query Contribution { " + " ".join(parts) + " }"}) or {}
    if any(error.get("type") != "NOT_FOUND" for error in out.get("errors") or []):  # a link to nothing is an answer
        raise RuntimeError("GitHub couldn't answer")
    data, found = out["data"], {"issues": 0, "board": 0, "votes": []}
    for i, (where, what, _) in enumerate(links):
        item = (data.get(f"l{i}") or {}).get(what)
        if item and what == "discussion":
            found["votes"].append(item["upvoteCount"])
        elif item:
            found["board" if where == "backlog" else "issues"] += 1
    return {"merged": data["merged"]["issueCount"], "reviews": data["reviews"]["issueCount"], **found}


def decide(kind, facts):
    """known (not a newcomer), passed, decide (a maintainer does) or missing."""
    if facts["merged"]:
        return "known"
    if kind in FREE or facts["board"] or any(votes > MIN_VOTES for votes in facts["votes"]) or kind == "bugfix" and facts["issues"]:
        return "passed"
    return "decide" if facts["votes"] or facts["issues"] else "missing"


def digest(node):
    return hashlib.sha256(json.dumps([node.get("body"), kind_of(node)]).encode()).hexdigest()[:16]


def update(store, nodes, team, released, reviewed, now, recheck, token):
    """Bring the records up to date with the open PRs, {key: GraphQL node}. released: the PRs a maintainer asked to review or that
    have a review. reviewed(key): the same from the saved answers, asked only of held PRs. recheck: look at the held ones again though
    nothing on them changed, since votes and reviews elsewhere count too."""
    records = store.setdefault("prs", {})
    for key in [key for key in records if key not in nodes]:
        del records[key]
    for key, node in sorted(nodes.items()):
        author, old = node.get("author") or {}, records.get(key)
        login, since = author.get("login") or "", store.get("since", {}).get(key.split("#")[0])
        if (author.get("__typename") != "User" or login.lower() in team or login.lower() == "bot-marley"
                or since and poll.parse_time(node["createdAt"]) < poll.parse_time(since)):
            continue
        if old and old["status"] in ("known", "accepted"):
            old["head"] = node["headRefOid"]
            continue
        mark, moved = digest(node), old and old["head"] != node["headRefOid"]
        if old and old["digest"] == mark and not moved and not (recheck and old["status"] in HELD):
            continue
        try:
            if old and old["status"] in HELD and (key in released or reviewed(key)):
                old.update(status="accepted", head=node["headRefOid"])
                continue
            facts = look_up(login, key.split("#")[0], links_of(node.get("body")), token)
        except Exception as err:  # what can't be read holds nothing
            poll.log(f"warning: couldn't check the contribution {key}: {type(err).__name__}")
            if old:
                old["head"] = node["headRefOid"]
            continue
        kind = kind_of(node)
        status = decide(kind, facts)
        if status in HELD and key in released:
            status = "accepted"
        records[key] = {"head": node["headRefOid"], "digest": mark, "status": status, "kind": kind, "reviews": facts["reviews"],
                        "votes": max(facts["votes"], default=None),
                        "at": old["at"] if old and old["status"] == status else now.isoformat()}


def held(gate):
    """The PRs whose review waits."""
    return {key for key, record in (gate.get("contribution") or {}).get("prs", {}).items() if record["status"] in HELD}
