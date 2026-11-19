#!/usr/bin/env python3
"""Read and update state.json one PR at a time, so a run never loads the whole file.

  state.py overview                 one line per PR: what a run needs to pick its work
  state.py get KEY [FIELD ...]      one PR's entry (or some fields of it) as JSON
  state.py field FIELD              FIELD for every open PR that has it, e.g. schema
  state.py set KEY FILE             merge the JSON object in FILE into KEY's entry; a null value removes that field
  state.py remove KEY               drop KEY's entry
  state.py meta last_run_at [VALUE] read or write last_run_at
  state.py board-pending            PRs that closed since the last prune and link a backlog issue, with their spec check
  state.py prune                    apply the "keep state.json to open PRs" rule, using gh to list open PRs

KEY is "repo#N", e.g. server#7410. The file is state.json in the current directory, or $STATE_FILE.
"""

import json
import os
import subprocess
import sys
from datetime import datetime, timedelta, timezone

PATH = os.environ.get("STATE_FILE", "state.json")
REPOS = ["server", "frontend", "models", "client", "home-assistant-addon", "aioslimproto", "aiosonos", "support", "mobile-app", "desktop-app", "local-audio-addon"]
STUB_FIELDS = ("repo", "number", "title", "size", "auto_approved_at")


def load():
    with open(PATH, encoding="utf-8") as f:
        return json.load(f)


def save(state):
    tmp = PATH + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        json.dump(state, f, indent=1, ensure_ascii=False)
    os.replace(tmp, PATH)


def short(value):
    return (value or "")[:7]


def overview(state):
    print(f"last_run_at {state.get('last_run_at')}")
    print("key | draft | head | reviewed | verdict | status | last_activity_seen | attention_since | flags")
    for key, pr in sorted(state["prs"].items(), key=sort_key):
        if pr.get("closed"):
            print(f"{key} | closed | auto_approved_at {pr.get('auto_approved_at')}")
            continue
        flags = [name for name in ("review_incomplete", "merge_conflict", "post_failed", "approval_blocked") if pr.get(name)]
        for model in ("gpt", "sage"):
            status = (pr.get(model) or {}).get("status") if isinstance(pr.get(model), dict) else None
            if status and status != "ok":
                flags.append(f"{model}:{status}")
        if pr.get("auto_approved_at"):
            flags.append("auto_approved")
        print(" | ".join(str(x) for x in (
            key, "draft" if pr.get("draft") else "-", short(pr.get("head_sha")), short(pr.get("reviewed_head_sha")),
            pr.get("verdict"), pr.get("status"), pr.get("last_activity_seen"), pr.get("attention_since"),
            ",".join(flags) or "-")))


def sort_key(item):
    repo, _, number = item[0].partition("#")
    return (repo, int(number) if number.isdigit() else 0)


def open_prs():
    """Open PR keys, through the REST API (the routine's GitHub access refuses GraphQL, which `gh pr list` uses)."""
    keys = set()
    for repo in REPOS:
        out = subprocess.run(["gh", "api", "--paginate", f"repos/music-assistant/{repo}/pulls?state=open&per_page=100",
                              "--jq", ".[].number"], capture_output=True, text=True, check=True)
        keys.update(f"{repo}#{n}" for n in out.stdout.split())
    return keys


def prune(state, open_keys, now):
    removed, stubbed = [], []
    for key in list(state["prs"]):
        if key in open_keys:
            continue
        pr = state["prs"][key]
        approved = pr.get("auto_approved_at")
        recent = approved and datetime.fromisoformat(approved.replace("Z", "+00:00")) > now - timedelta(days=7)
        if recent:
            if not pr.get("closed"):
                state["prs"][key] = {**{f: pr.get(f) for f in STUB_FIELDS}, "closed": True}
                stubbed.append(key)
        else:
            del state["prs"][key]
            removed.append(key)
    return removed, stubbed


def main(argv):
    if not argv:
        sys.exit(__doc__)
    cmd, args = argv[0], argv[1:]
    state = load()
    if cmd == "overview":
        overview(state)
    elif cmd == "get":
        entry = state["prs"].get(args[0])
        if entry is None:
            sys.exit(f"{args[0]} is not in state.json")
        print(json.dumps({f: entry.get(f) for f in args[1:]} if args[1:] else entry, indent=1, ensure_ascii=False))
    elif cmd == "field":
        print(json.dumps({k: v[args[0]] for k, v in sorted(state["prs"].items(), key=sort_key)
                          if v.get(args[0]) is not None and not v.get("closed")}, indent=1, ensure_ascii=False))
    elif cmd == "set":
        with open(args[1], encoding="utf-8") as f:
            update = json.load(f)
        if not isinstance(update, dict):
            sys.exit("FILE must hold a JSON object")
        entry = state["prs"].setdefault(args[0], {})
        for field, value in update.items():
            if value is None:
                entry.pop(field, None)
            else:
                entry[field] = value
        save(state)
    elif cmd == "remove":
        state["prs"].pop(args[0], None)
        save(state)
    elif cmd == "meta":
        if len(args) == 2:
            state[args[0]] = args[1]
            save(state)
        else:
            print(state.get(args[0]))
    elif cmd == "board-pending":
        open_keys = open_prs()
        pending = {k: {f: v.get(f) for f in ("backlog_links", "spec_result")}
                   for k, v in sorted(state["prs"].items(), key=sort_key)
                   if k not in open_keys and not v.get("closed") and v.get("backlog_links")}
        print(json.dumps(pending, indent=1, ensure_ascii=False))
    elif cmd == "prune":
        removed, stubbed = prune(state, open_prs(), datetime.now(timezone.utc))
        save(state)
        print(f"removed {len(removed)}: {' '.join(removed) or '-'}")
        print(f"kept as closed stubs {len(stubbed)}: {' '.join(stubbed) or '-'}")
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
