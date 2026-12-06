#!/usr/bin/env python3
"""Read and update DASHBOARD.md one part at a time, so a run never loads the whole file.

The file is a top part (run summary and matrix, everything before "### Per PR") and one
<details> entry per PR below it. Parts you don't touch are written back byte for byte.
The matrix is built from state.json whenever the top is set or the file is pruned; nobody writes it by hand.

  dashboard.py list                 the PRs that have an entry, with each entry's size
  dashboard.py top get              print the top part
  dashboard.py top set FILE         replace the run summary (FILE holds only that) and rebuild the matrix
  dashboard.py entry get KEY        print KEY's entry
  dashboard.py entry set KEY FILE   replace or add KEY's entry; FILE holds the whole <details>...</details> block
  dashboard.py entry remove KEY     drop KEY's entry
  dashboard.py prune                drop entries of PRs that aren't open in state.json, and rebuild the matrix
  dashboard.py matrix               print the matrix as it would be built from state.json now
  dashboard.py size                 the file's size, with a warning past 450 KB

KEY is "repo#N". The file is DASHBOARD.md in the current directory, or $DASHBOARD_FILE.
"""

import html
import json
import os
import re
import sys
from datetime import datetime, timezone

PATH = os.environ.get("DASHBOARD_FILE", "DASHBOARD.md")
STATE = os.environ.get("STATE_FILE", "state.json")
MARKER = "### Per PR"
MARKER_LINE = re.compile(r"^### Per PR", re.M)
ENTRY_START = re.compile(r"^<details><summary>", re.M)
KEY_IN_SUMMARY = re.compile(r"([a-z][a-z0-9-]*)#(\d+)")
LIMIT = 450 * 1024
MATRIX_MARK = "<!-- The matrix below is built by scripts/dashboard.py from state.json: don't edit it. -->"
TABLE_START = re.compile(r"^\| *status *\|", re.M)
ROWS = ("needs maintainer attention", "waiting for author")
COLUMNS = ("ready to merge", "almost ready", "not ready yet", "auto approved")
AUTO_DAYS = 7


def parse(text):
    """Split into (top, per_pr_heading_block, [(key, block)]), keeping every byte."""
    found = MARKER_LINE.search(text)
    if not found:
        return text, "", []
    at = found.start()
    top = text[:at]
    rest = text[at:]
    # A PR's entry starts at a <details> whose summary names a PR; a nested <details> doesn't.
    starts = []
    for m in ENTRY_START.finditer(rest):
        key = KEY_IN_SUMMARY.search(rest[m.start():rest.find("\n", m.start())])
        if key:
            starts.append((m.start(), f"{key.group(1)}#{key.group(2)}"))
    heading = rest[:starts[0][0]] if starts else rest
    entries = []
    for i, (start, key) in enumerate(starts):
        end = starts[i + 1][0] if i + 1 < len(starts) else len(rest)
        entries.append((key, rest[start:end]))
    return top, heading, entries


def join(top, heading, entries):
    return top + heading + "".join(block for _, block in entries)


def sort_key(key):
    repo, _, number = key.partition("#")
    return (repo, int(number) if number.isdigit() else 0)


def normalise_block(block):
    block = block.strip("\n") + "\n\n"
    if not ENTRY_START.match(block) or "</details>" not in block:
        sys.exit("an entry must start with <details><summary> and contain </details>")
    return block


def when(value):
    try:
        found = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    except ValueError:
        return None
    return found if found.tzinfo else None


def cell_text(text):
    """One line that can't end a table cell early or open HTML, such as a comment that hides the rest."""
    return html.escape(" ".join(str(text).split()), quote=False).replace("|", "\\|")


def badges(key, pr, collisions, now):
    """The PR's badges: those that follow from its fields, then its own `badges` list, each once."""
    found = [pr.get("size")]
    since = when(pr.get("attention_since"))
    if pr.get("status") == ROWS[0] and since:
        days = (now - since).total_seconds() / 86400
        found.append(f"🔴 {days:.1f}d" if days > 7 else f"🟡 {days:.1f}d" if days >= 5 else None)
    behind = pr.get("behind")
    failed = pr.get("post_failed")
    found += [
        "draft" if pr.get("draft") is True and pr.get("status") in ROWS else None,
        "backport" if pr.get("backport") is True else None,
        "review incomplete" if pr.get("review_incomplete") is True else None,
        behind if isinstance(behind, str) else f"behind {pr['base']}" if behind is True and pr.get("base") else "behind" if behind is True else None,
        "merge conflict" if pr.get("merge_conflict") is True else None,
        ("approval not posted" if failed.get("event") == "APPROVE" else "post failed")
        if isinstance(failed, dict) and failed.get("head") in (None, pr.get("head_sha")) else None,
        f"needs maintainer approval: {pr['approval_blocked']}" if isinstance(pr.get("approval_blocked"), str) and pr["approval_blocked"] else None,
        *(f"schema collision with #{other.partition('#')[2]}" for other in collisions.get(key, [])),
        *(pr.get("badges") if isinstance(pr.get("badges"), list) else []),
    ]
    return list(dict.fromkeys(cell_text(b) for b in found if isinstance(b, str) and b.strip()))


def schema_collisions(prs):
    """repo#N -> the other open server PRs that set one of its schema constants to the same number."""
    setters = {}
    for key, pr in prs.items():
        if pr.get("repo") == "server" and not pr.get("closed") and isinstance(pr.get("schema"), dict):
            for constant, value in pr["schema"].items():
                setters.setdefault((constant, json.dumps(value)), []).append(key)
    found = {}
    for keys in setters.values():
        for key in keys:
            others = found.setdefault(key, [])
            others += [k for k in keys if k != key and k not in others]
    return found


def listing(keys, prs, collisions, now):
    out = []
    for key in sorted(keys, key=sort_key):
        pr = prs[key]
        repo, _, number = key.partition("#")
        title = cell_text(pr.get("title") or "")
        marks = badges(key, pr, collisions, now)
        out.append(f"[{key}](https://github.com/music-assistant/{repo}/pull/{number})" + (f" {title}" if title else "")
                   + (f" ({', '.join(marks)})" if marks else ""))
    return "; ".join(out)


def matrix(prs, now):
    """The matrix, the drafts and the PRs it can't place, as Markdown, from state.json's `prs`."""
    prs = {k: v for k, v in prs.items() if isinstance(v, dict) and KEY_IN_SUMMARY.fullmatch(k)}
    collisions = schema_collisions(prs)
    cells, drafts, unplaced = {}, [], []
    for key, pr in prs.items():
        approved = when(pr.get("auto_approved_at"))
        status = pr.get("status") if isinstance(pr.get("status"), str) else ""
        if approved and (now - approved).total_seconds() <= AUTO_DAYS * 86400:
            cells.setdefault((status if status in ROWS else ROWS[0], COLUMNS[3]), []).append(key)
        elif pr.get("closed"):
            continue
        elif status.startswith("draft") or pr.get("draft") is True and status not in ROWS:
            drafts.append(key)
        elif status in ROWS and pr.get("verdict") in COLUMNS[:3]:
            cells.setdefault((status, pr["verdict"]), []).append(key)
        else:
            unplaced.append(key)
    lines = ["| status | " + " | ".join(COLUMNS) + " |", "|---" * (len(COLUMNS) + 1) + "|"]
    lines += [f"| {row} | " + " | ".join(listing(cells.get((row, column), []), prs, collisions, now) for column in COLUMNS) + " |"
              for row in ROWS]
    if drafts:
        lines += ["", "**Drafts:** " + listing(drafts, prs, collisions, now)]
    if unplaced:
        lines += ["", "**Not placed** (no status or verdict in state.json): " + listing(unplaced, prs, collisions, now)]
    return "\n".join(lines) + "\n"


def summary_of(top):
    """The run summary: the top part without the matrix, or without the hand-written table of older files."""
    if MATRIX_MARK in top:
        return top.split(MATRIX_MARK)[0]
    found = TABLE_START.search(top)
    return top[:found.start()] if found else top


def with_matrix(summary, prs=None, now=None):
    """The top part: the summary, then the matrix built from `prs`, or from state.json's without them."""
    if prs is None:
        with open(STATE, encoding="utf-8") as f:
            prs = json.load(f)["prs"]
    return summary.rstrip("\n") + "\n\n" + MATRIX_MARK + "\n\n" + matrix(prs, now or datetime.now(timezone.utc)) + "\n"


def read():
    with open(PATH, encoding="utf-8", newline="") as f:
        return f.read()


def write(text):
    tmp = PATH + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.replace(tmp, PATH)


def main(argv):
    if not argv:
        sys.exit(__doc__)
    top, heading, entries = parse(read())
    keys = [k for k, _ in entries]
    cmd, args = argv[0], argv[1:]
    if cmd == "list":
        for key, block in entries:
            print(f"{key} {len(block.encode())}")
        return
    if cmd == "size":
        size = len(join(top, heading, entries).encode())
        print(size, "WARNING: over 450 KB" if size > LIMIT else "")
        return
    if cmd == "matrix":
        with open(STATE, encoding="utf-8") as f:
            print(matrix(json.load(f)["prs"], datetime.now(timezone.utc)), end="")
        return
    if cmd == "top" and args[:1] == ["get"]:
        print(top, end="")
        return
    if cmd == "top" and args[:1] == ["set"]:
        with open(args[1], encoding="utf-8") as f:
            new_top = f.read()
        if MARKER in new_top:
            sys.exit(f"the top part ends before {MARKER!r}")
        if MATRIX_MARK in new_top or TABLE_START.search(new_top):
            sys.exit("the file holds only the run summary: the matrix is built from state.json")
        top = with_matrix(new_top)
        if not heading:
            heading = MARKER + "\n\n"
    elif cmd == "entry" and args[:1] == ["get"]:
        found = [b for k, b in entries if k == args[1]]
        if not found:
            sys.exit(f"no entry for {args[1]}")
        print(found[0], end="")
        return
    elif cmd == "entry" and args[:1] == ["set"]:
        with open(args[2], encoding="utf-8") as f:
            block = normalise_block(f.read())
        if args[1] in keys:
            entries = [(k, block if k == args[1] else b) for k, b in entries]
        else:
            at = next((i for i, (k, _) in enumerate(entries) if sort_key(k) > sort_key(args[1])), len(entries))
            entries.insert(at, (args[1], block))
        if not heading:
            heading = MARKER + "\n\n"
    elif cmd == "entry" and args[:1] == ["remove"]:
        entries = [(k, b) for k, b in entries if k != args[1]]
    elif cmd == "prune":
        with open(STATE, encoding="utf-8") as f:
            prs = json.load(f)["prs"]
        keep = {k for k, v in prs.items() if not v.get("closed")}
        dropped = [k for k in keys if k not in keep]
        entries = [(k, b) for k, b in entries if k in keep]
        top = with_matrix(summary_of(top))
        print(f"removed {len(dropped)}: {' '.join(dropped) or '-'}")
    else:
        sys.exit(__doc__)
    text = join(top, heading, entries)
    write(text)
    if len(text.encode()) > LIMIT:
        print("WARNING: DASHBOARD.md is over 450 KB; say so in the run summary")


if __name__ == "__main__":
    main(sys.argv[1:])
