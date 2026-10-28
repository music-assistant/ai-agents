#!/bin/bash
# Post a PR review as Bot-MArley in the team's format: the attribution note at the top,
# then the message, optional inline comments, and no tool-generated footer anywhere.
#
# Usage: scripts/post-review.sh <repo> <pr> <APPROVE|COMMENT|REPLY> <head-sha> <message-file> [comments-file]
#   REPLY          a reply in a thread or the PR conversation (no comments-file); the Post review
#                  workflow decides where it goes from its reply_to input
#   repo           a music-assistant repository, e.g. server
#   message-file   the review body only, without the note or any footer
#   comments-file  optional JSON array of inline comments on the PR's diff:
#                  [{"path": "...", "line": 12, "start_line": 10, "body": "..."}]
#                  line (and start_line for a range) are line numbers in the new version of the file.
# Set DRY_RUN=1 to print the request body instead of posting it.
set -euo pipefail

if [ $# -lt 5 ] || [ $# -gt 6 ]; then
  echo "usage: $0 <repo> <pr> <APPROVE|COMMENT|REPLY> <head-sha> <message-file> [comments-file]" >&2
  exit 2
fi

payload=$(python3 - "$@" <<'PY'
import json, re, sys

repo, pr, event, sha, path = sys.argv[1:6]
comments_path = sys.argv[6] if len(sys.argv) > 6 else None
if event not in ("APPROVE", "COMMENT", "REPLY"):
    sys.exit("event must be APPROVE, COMMENT or REPLY")
if event == "REPLY" and comments_path:
    sys.exit("a REPLY can't have inline comments")
if not pr.isdigit():
    sys.exit("pr must be a number")
if not re.fullmatch(r"[0-9a-f]{40}", sha):
    sys.exit("head-sha must be a full commit SHA")

note = (
    "> [!NOTE]\n"
    "> This comment was written by Claude and posted by Bot-MArley "
    "on behalf of the Music Assistant maintainers."
)
footer = re.compile(r"generated (by|with)\s.*claude|co-authored-by:|🤖", re.IGNORECASE)


def clean(text):
    """Remove any attribution note and trailing footer, separators and blank lines."""
    # only a note at the very top is ours; a [!NOTE] callout further down is content
    text = re.sub(r"\A\s*>\s*\[!NOTE\]\s*\n(?:>.*(?:\n|$))*", "", text)
    lines = text.rstrip().splitlines()
    while lines and (not lines[-1].strip() or footer.search(lines[-1]) or lines[-1].strip() in ("---", "***", "___")):
        lines.pop()
    return "\n".join(lines).strip()


message = clean(open(path, encoding="utf-8").read())
if not message:
    sys.exit("message is empty after cleanup")
review = {"event": event, "commit_id": sha, "body": f"{note}\n\n{message}"}

if comments_path:
    raw = json.load(open(comments_path, encoding="utf-8"))
    if not isinstance(raw, list):
        sys.exit("comments-file must hold a JSON array")
    comments = []
    for i, c in enumerate(raw):
        if not isinstance(c.get("path"), str) or not isinstance(c.get("line"), int) or not isinstance(c.get("body"), str):
            sys.exit(f"comment {i} needs a string path, an integer line and a string body")
        body = clean(c["body"])
        if not body:
            sys.exit(f"comment {i} is empty after cleanup")
        comment = {"path": c["path"], "line": c["line"], "side": "RIGHT", "body": body}
        if c.get("start_line") is not None:
            if not isinstance(c["start_line"], int) or c["start_line"] >= c["line"]:
                sys.exit(f"comment {i}: start_line must be an integer below line")
            comment.update(start_line=c["start_line"], start_side="RIGHT")
        comments.append(comment)
    if comments:
        review["comments"] = comments

print(json.dumps(review))
PY
)

if [ "${DRY_RUN:-}" = 1 ]; then
  echo "$payload"
  exit 0
fi
echo "$payload" | gh api -X POST "repos/music-assistant/$1/pulls/$2/reviews" --input - --jq '.html_url'
