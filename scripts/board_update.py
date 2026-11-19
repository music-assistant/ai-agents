#!/usr/bin/env python3
"""Make Bot-MArley's changes to the backlog board, after checking the rules again.

Run by the `Board update` workflow, which the triage run dispatches. Three actions:
  tick    tick the requirements a merged PR met in the backlog issue it links (no confirmation needed)
  link    comment once on the backlog issue it links, naming the PR (no confirmation needed)
  create  create a backlog issue for a PR, add it to the board and link it on the PR: only when a
          maintainer asked with `@Bot-MArley add to board` (a record in poller.json)

Environment: BOT_TOKEN (writes as Bot-MArley), STATE_TOKEN (reads pr-triage), GITHUB_REPOSITORY,
ACTION, PR ("repo#N"), ISSUE (backlog issue number, tick and link), DATA (base64 JSON:
tick {"items": [requirement text, ...]}, link {"body": text}, create {"title", "body", "labels"}).
"""

import base64
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from poll_replies import BOT_ID, ORG, REPOS, api, paged, team_list  # noqa: E402

BOARD = 2  # https://github.com/orgs/music-assistant/projects/2
LABELS = {"feature", "enhancement", "chore", "server", "frontend"}
NOTE = "> [!NOTE]\n> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.\n\n"
TASK = re.compile(r"^(\s*[-*] )\[( |x|X)\] (.+?)\s*$")


def fail(msg):
    print(f"::error::{msg}")
    sys.exit(1)


def backlog_refs(text):
    """Backlog issue numbers a text links: music-assistant/backlog#N or .../backlog/issues/N."""
    found = re.findall(r"music-assistant/backlog(?:#|/issues/)(\d+)", text or "")
    return {int(n) for n in found}


def tick(body, items):
    """Tick exactly the unticked task lines whose text is in items. Returns (new body, ticked, missing)."""
    wanted = {i.strip() for i in items}
    lines, ticked = body.split("\n"), set()
    for i, line in enumerate(lines):
        m = TASK.match(line.rstrip("\r"))
        if m and m.group(2) == " " and m.group(3) in wanted:
            lines[i] = line.replace("[ ]", "[x]", 1)
            ticked.add(m.group(3))
    return "\n".join(lines), sorted(ticked), sorted(wanted - ticked)


def marker(key):
    return f"<!-- created-from: {key} -->"


def pr_texts(repo, number, token):
    pr = api("GET", f"repos/{ORG}/{repo}/pulls/{number}", token)
    if not pr:
        fail(f"{repo}#{number} not found")
    texts = [pr.get("body") or ""] + [c.get("body") or "" for c in paged(f"repos/{ORG}/{repo}/issues/{number}/comments", token)]
    return pr, "\n".join(texts)


def read_poller(triage_repo, token):
    meta = api("GET", f"repos/{triage_repo}/contents/poller.json?ref=poller-state", token)
    return json.loads(base64.b64decode(meta["content"])) if meta else {}


def main():
    action, key = os.environ["ACTION"], os.environ["PR"]
    bot, state_token, triage_repo = os.environ["BOT_TOKEN"], os.environ["STATE_TOKEN"], os.environ["GITHUB_REPOSITORY"]
    data = json.loads(base64.b64decode(os.environ.get("DATA") or "e30="))
    repo, _, number = key.partition("#")
    if repo not in REPOS or not number.isdigit():
        fail(f"unknown PR {key}")
    pr, texts = pr_texts(repo, number, bot)
    poller = read_poller(triage_repo, state_token)
    if key in poller.get("muted", []):
        fail(f"{key} is muted")

    if action in ("tick", "link"):
        issue_no = int(os.environ["ISSUE"])
        if issue_no not in backlog_refs(texts):
            fail(f"{key} doesn't link backlog#{issue_no}")
        issue = api("GET", f"repos/{ORG}/backlog/issues/{issue_no}", bot) or fail(f"backlog#{issue_no} not found")
        if action == "tick":
            if not pr.get("merged_at"):
                fail(f"{key} isn't merged: requirements are ticked only on merge")
            body, ticked, missing = tick(issue.get("body") or "", data.get("items", []))
            if missing:
                print(f"::warning::not ticked (not an unticked requirement): {missing}")
            if ticked:
                api("PATCH", f"repos/{ORG}/backlog/issues/{issue_no}", bot, {"body": body})
            print(f"ticked {len(ticked)} on backlog#{issue_no}: {ticked}")
        else:
            url = pr["html_url"]
            if any((c.get("user") or {}).get("id") == BOT_ID and url in (c.get("body") or "")
                   for c in paged(f"repos/{ORG}/backlog/issues/{issue_no}/comments", bot)):
                print(f"backlog#{issue_no} already links {key}")
                return
            text = (data.get("body") or "").strip()
            if url not in text:
                text = f"{url}\n\n{text}".strip()
            api("POST", f"repos/{ORG}/backlog/issues/{issue_no}/comments", bot, {"body": NOTE + text})
            print(f"linked {key} on backlog#{issue_no}")
        return

    if action != "create":
        fail(f"unknown action {action}")
    request = poller.get("board_requests", {}).get(key)
    team = team_list(triage_repo, state_token)
    if not request or request.get("by", "").lower() not in team:
        fail(f"no `@Bot-MArley add to board` from a maintainer on {key}")
    if backlog_refs(texts):
        fail(f"{key} already links a backlog issue")
    existing = api("GET", "search/issues?q=" + f'repo:{ORG}/backlog "created-from: {key}" in:body', bot) or {}
    if existing.get("total_count"):
        fail(f"a backlog issue was already created for {key}: {existing['items'][0]['html_url']}")
    title, body = (data.get("title") or "").strip(), (data.get("body") or "").strip()
    if not title or not body:
        fail("create needs a title and a body")
    labels = sorted(set(data.get("labels") or []) & LABELS)
    issue = api("POST", f"repos/{ORG}/backlog/issues", bot, {
        "title": title, "labels": labels,
        "body": f"{body}\n\nFrom {pr['html_url']}, added at @{request['by']}'s request.\n\n{marker(key)}"})
    project = api("POST", "graphql", bot, {"query": "query($o:String!,$n:Int!){organization(login:$o){projectV2(number:$n){id}}}",
                                           "variables": {"o": ORG, "n": BOARD}})
    project_id = (((project or {}).get("data") or {}).get("organization") or {}).get("projectV2", {}) or {}
    added = None
    if project_id.get("id"):
        added = api("POST", "graphql", bot, {"query": "mutation($p:ID!,$c:ID!){addProjectV2ItemById(input:{projectId:$p,contentId:$c}){item{id}}}",
                                             "variables": {"p": project_id["id"], "c": issue["node_id"]}})
    on_board = bool(added and not added.get("errors"))
    api("POST", f"repos/{ORG}/{repo}/issues/{number}/comments", bot, {"body": NOTE + (
        f"Added to the board as {issue['html_url']}, at @{request['by']}'s request." if on_board else
        f"Created {issue['html_url']} at @{request['by']}'s request. It isn't on the board yet: a maintainer needs to add it.")})
    print(f"created {issue['html_url']}; on board: {on_board}")
    if not on_board:
        fail(f"created {issue['html_url']} but couldn't add it to the board: {json.dumps((added or project or {}).get('errors'))[:300]}")


if __name__ == "__main__":
    main()
