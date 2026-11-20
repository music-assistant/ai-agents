#!/usr/bin/env python3
"""Make Bot-MArley's changes to the backlog board, after checking the rules again.

Run by the `Board update` workflow, which the triage run dispatches. Three actions:
  tick    tick the requirements a merged PR met in the backlog issue it links; once every requirement is
          ticked and no other open PR links the issue, move it to Done and close it (not in Epics)
  link    comment once on the backlog issue, naming the PR, and move the item from Later or Next to
          In Progress. The PR must link the issue itself, or a maintainer asked with
          `@Bot-MArley link backlog#N` (a record in poller.json); then the PR gets a "Linked to" comment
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
# Bot-MArley's own PR comments count as linking a backlog issue only with this marker, so an offer or a
# reply that names an issue doesn't link it
LINKED = "<!-- backlog-link -->"
START_FROM, IN_PROGRESS, DONE, EPICS = {"later", "next"}, "In Progress", "Done", "Epics"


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


def complete(body):
    """True when the body has requirements and every one of them is ticked."""
    tasks = [m for m in (TASK.match(line.rstrip("\r")) for line in (body or "").split("\n")) if m]
    return bool(tasks) and all(m.group(2) in "xX" for m in tasks)


def start_status(current):
    """Where a newly linked item goes: In Progress from Later or Next, otherwise it stays (None)."""
    return IN_PROGRESS if (current or "").strip().lower() in START_FROM else None


def marker(key):
    return f"<!-- created-from: {key} -->"


def linking_texts(pr, comments):
    """The PR's description and comments that can link a backlog issue: Bot-MArley's only with LINKED."""
    return "\n".join([pr.get("body") or ""] + [
        c.get("body") or "" for c in comments
        if (c.get("user") or {}).get("id") != BOT_ID or LINKED in (c.get("body") or "")])


def pr_texts(repo, number, token):
    pr = api("GET", f"repos/{ORG}/{repo}/pulls/{number}", token)
    if not pr:
        fail(f"{repo}#{number} not found")
    return pr, linking_texts(pr, paged(f"repos/{ORG}/{repo}/issues/{number}/comments", token))


def read_poller(triage_repo, token):
    meta = api("GET", f"repos/{triage_repo}/contents/poller.json?ref=poller-state", token)
    return json.loads(base64.b64decode(meta["content"])) if meta else {}


def graphql(query, variables, token):
    out = api("POST", "graphql", token, {"query": query, "variables": variables}) or {}
    if out.get("errors"):
        raise RuntimeError(json.dumps(out["errors"])[:300])
    return out["data"]


def board_item(issue_no, token):
    """The issue on the board: (project id, Status field id, {option name: id}, item id, current status).

    The item id and status are None when the issue isn't on the board."""
    data = graphql("""query($o:String!,$n:Int!,$i:Int!){
      organization(login:$o){projectV2(number:$n){id field(name:"Status"){
        ... on ProjectV2SingleSelectField{id options{id name}}}}}
      repository(owner:$o,name:"backlog"){issue(number:$i){projectItems(first:20){nodes{id project{number}
        fieldValueByName(name:"Status"){... on ProjectV2ItemFieldSingleSelectValue{name}}}}}}}""",
                   {"o": ORG, "n": BOARD, "i": issue_no}, token)
    project = data["organization"]["projectV2"]
    field = project.get("field") or {}
    if not field.get("id"):
        raise RuntimeError("the board has no single-select Status field")
    options = {o["name"]: o["id"] for o in field["options"]}
    items = [n for n in data["repository"]["issue"]["projectItems"]["nodes"] if n["project"]["number"] == BOARD]
    if not items:
        return project["id"], field["id"], options, None, None
    return project["id"], field["id"], options, items[0]["id"], (items[0].get("fieldValueByName") or {}).get("name")


def set_status(board, name, token):
    project_id, field_id, options, item_id, _ = board
    option = next((i for n, i in options.items() if n.lower() == name.lower()), None)
    if not option:
        raise RuntimeError(f"the board has no {name!r} column (it has {sorted(options)})")
    graphql("""mutation($p:ID!,$i:ID!,$f:ID!,$o:String!){updateProjectV2ItemFieldValue(input:{
      projectId:$p,itemId:$i,fieldId:$f,value:{singleSelectOptionId:$o}}){projectV2Item{id}}}""",
            {"p": project_id, "i": item_id, "f": field_id, "o": option}, token)


def open_linking_prs(issue_no, token, exclude):
    """Open PRs, other than exclude, that link the backlog issue (checked the same way as this PR)."""
    found = set()
    for event in paged(f"repos/{ORG}/backlog/issues/{issue_no}/timeline", token):
        source = (event.get("source") or {}).get("issue") or {}
        url = source.get("html_url") or ""
        m = re.match(rf"https://github.com/{ORG}/([^/]+)/pull/(\d+)$", url)
        if event.get("event") != "cross-referenced" or not m or source.get("state") != "open" or url == exclude:
            continue
        if m.group(1) in REPOS and issue_no in backlog_refs(pr_texts(m.group(1), m.group(2), token)[1]):
            found.add(url)
    return sorted(found)


def finish(issue_no, body, pr_url, token):
    """Move a completed item to Done and close it, unless it's an epic or another open PR still links it."""
    if not complete(body):
        return
    others = open_linking_prs(issue_no, token, pr_url)
    if others:
        print(f"backlog#{issue_no} has every requirement ticked, but {', '.join(others)} still link it: left as is")
        return
    board = board_item(issue_no, token)
    if board[3] is None:
        fail(f"backlog#{issue_no} has every requirement ticked but isn't on the board: a maintainer decides")
    if (board[4] or "").lower() == EPICS.lower():
        print(f"backlog#{issue_no} has every requirement ticked; it's in {EPICS}, so it stays open")
        return
    set_status(board, DONE, token)
    api("PATCH", f"repos/{ORG}/backlog/issues/{issue_no}", token, {"state": "closed", "state_reason": "completed"})
    print(f"backlog#{issue_no}: every requirement ticked, moved from {board[4]} to {DONE} and closed")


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
    team = team_list(triage_repo, state_token)

    if action in ("tick", "link"):
        issue_no = int(os.environ["ISSUE"])
        request = poller.get("link_requests", {}).get(key) or {}
        requested = (action == "link" and request.get("issue") == issue_no
                     and request.get("by", "").lower() in team)
        if issue_no not in backlog_refs(texts) and not requested:
            fail(f"{key} doesn't link backlog#{issue_no}, and no maintainer asked for that link")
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
            if issue.get("state") == "open":
                finish(issue_no, body, pr["html_url"], bot)
            return
        url = pr["html_url"]
        if any((c.get("user") or {}).get("id") == BOT_ID and url in (c.get("body") or "")
               for c in paged(f"repos/{ORG}/backlog/issues/{issue_no}/comments", bot)):
            print(f"backlog#{issue_no} already links {key}")
            return
        text = (data.get("body") or "").strip()
        if url not in text:
            text = f"{url}\n\n{text}".strip()
        api("POST", f"repos/{ORG}/backlog/issues/{issue_no}/comments", bot, {"body": NOTE + text})
        if issue_no not in backlog_refs(texts):
            api("POST", f"repos/{ORG}/{repo}/issues/{number}/comments", bot, {"body": NOTE + (
                f"Linked to {issue['html_url']}, at @{request['by']}'s request.\n\n{LINKED}")})
        print(f"linked {key} on backlog#{issue_no}")
        board = board_item(issue_no, bot)
        to = start_status(board[4]) if board[3] else None
        if to:
            set_status(board, to, bot)
        print(f"backlog#{issue_no}: " + (f"moved from {board[4]} to {to}" if to else
                                         f"left in {board[4]}" if board[3] else "not on the board"))
        return

    if action != "create":
        fail(f"unknown action {action}")
    request = poller.get("board_requests", {}).get(key)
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
        f"Created {issue['html_url']} at @{request['by']}'s request. It isn't on the board yet: a maintainer needs to add it.")
        + f"\n\n{LINKED}"})
    print(f"created {issue['html_url']}; on board: {on_board}")
    if not on_board:
        fail(f"created {issue['html_url']} but couldn't add it to the board: {json.dumps((added or project or {}).get('errors'))[:300]}")


if __name__ == "__main__":
    main()
