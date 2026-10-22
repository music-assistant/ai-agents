#!/bin/bash
# Post a PR review as Bot-MArley in the team's format: the attribution note at the top,
# then the message, and no tool-generated footer.
#
# Usage: scripts/post-review.sh <repo> <pr> <APPROVE|COMMENT> <head-sha> <message-file>
#   repo          a music-assistant repository, e.g. server
#   message-file  the message only, without the note or any footer
# Set DRY_RUN=1 to print the request body instead of posting it.
set -euo pipefail

if [ $# -ne 5 ]; then
  echo "usage: $0 <repo> <pr> <APPROVE|COMMENT> <head-sha> <message-file>" >&2
  exit 2
fi

payload=$(python3 - "$@" <<'PY'
import json, re, sys

repo, pr, event, sha, path = sys.argv[1:]
if event not in ("APPROVE", "COMMENT"):
    sys.exit("event must be APPROVE or COMMENT")
if not pr.isdigit():
    sys.exit("pr must be a number")
if not re.fullmatch(r"[0-9a-f]{40}", sha):
    sys.exit("head-sha must be a full commit SHA")

note = (
    "> [!NOTE]\n"
    "> This comment was written by Claude and posted by Bot-MArley "
    "on behalf of the Music Assistant maintainers."
)

text = open(path, encoding="utf-8").read()
# Drop any note the message already carries; the script adds the one true note itself
text = re.sub(r"(?m)^>\s*\[!NOTE\]\s*\n(?:>.*(?:\n|$))*", "", text)
# Drop trailing attribution footers, separators and blank lines
footer = re.compile(r"generated (by|with)\s.*claude|co-authored-by:|🤖", re.IGNORECASE)
lines = text.rstrip().splitlines()
while lines and (not lines[-1].strip() or footer.search(lines[-1]) or lines[-1].strip() in ("---", "***", "___")):
    lines.pop()
message = "\n".join(lines).strip()
if not message:
    sys.exit("message is empty after cleanup")

print(json.dumps({"event": event, "commit_id": sha, "body": f"{note}\n\n{message}"}))
PY
)

if [ "${DRY_RUN:-}" = 1 ]; then
  echo "$payload"
  exit 0
fi
echo "$payload" | gh api -X POST "repos/music-assistant/$1/pulls/$2/reviews" --input - --jq '.html_url'
