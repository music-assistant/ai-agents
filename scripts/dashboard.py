#!/usr/bin/env python3
"""Read and update DASHBOARD.md one part at a time, so a run never loads the whole file.

The file is a top part (run summary and matrix, everything before "### Per PR") and one
<details> entry per PR below it. Parts you don't touch are written back byte for byte.

  dashboard.py list                 the PRs that have an entry, with each entry's size
  dashboard.py top get              print the top part
  dashboard.py top set FILE         replace the top part (it must end before "### Per PR")
  dashboard.py entry get KEY        print KEY's entry
  dashboard.py entry set KEY FILE   replace or add KEY's entry; FILE holds the whole <details>...</details> block
  dashboard.py entry remove KEY     drop KEY's entry
  dashboard.py prune                drop entries of PRs that aren't open in state.json
  dashboard.py size                 the file's size, with a warning past 450 KB

KEY is "repo#N". The file is DASHBOARD.md in the current directory, or $DASHBOARD_FILE.
"""

import json
import os
import re
import sys

PATH = os.environ.get("DASHBOARD_FILE", "DASHBOARD.md")
STATE = os.environ.get("STATE_FILE", "state.json")
MARKER = "### Per PR"
ENTRY_START = re.compile(r"^<details><summary>", re.M)
KEY_IN_SUMMARY = re.compile(r"([a-z][a-z0-9-]*)#(\d+)")
LIMIT = 450 * 1024


def parse(text):
    """Split into (top, per_pr_heading_block, [(key, block)]), keeping every byte."""
    at = text.find(MARKER)
    if at < 0:
        return text, "", []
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
    if cmd == "top" and args[:1] == ["get"]:
        print(top, end="")
        return
    if cmd == "top" and args[:1] == ["set"]:
        with open(args[1], encoding="utf-8") as f:
            new_top = f.read()
        if MARKER in new_top:
            sys.exit(f"the top part ends before {MARKER!r}")
        top = new_top.rstrip("\n") + "\n\n"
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
        print(f"removed {len(dropped)}: {' '.join(dropped) or '-'}")
    else:
        sys.exit(__doc__)
    text = join(top, heading, entries)
    write(text)
    if len(text.encode()) > LIMIT:
        print("WARNING: DASHBOARD.md is over 450 KB; say so in the run summary")


if __name__ == "__main__":
    main(sys.argv[1:])
