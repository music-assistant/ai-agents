#!/usr/bin/env python3
"""Decide whether an entry the triage routine proposes for the shared memory may become a PR.

Bot-MArley cannot write under memory/, so it hands a proposed entry to the propose-memory workflow,
which runs this before it pushes anything. No AI here: the proposal is checked against fixed rules,
and what a maintainer said is read from the comment the entry cites, never taken from the routine's word.

Usage:
  propose_memory.py check --out DIR

On a yes it writes entry.md, pr-body.md and proposal.json (name, branch, title) into DIR.
On a no it prints the reason as an ::error:: line, writes nothing and exits 1.

Environment:
  ENTRY_B64          base64 of the proposed entry file
  REASON             one line saying why it is worth keeping
  GH_TOKEN           Bot-MArley's token: reads the cited comment
  STATE_TOKEN        the workflow's token: reads this repo's Maintainers list, PRs and branches
  GITHUB_REPOSITORY  this repo (music-assistant/pr-triage)
"""
import argparse
import base64
import binascii
import json
import os
import re
import sys
import unicodedata
from dataclasses import dataclass
from pathlib import Path

import build_memory as bm
from poll_replies import ORG, REPOS, api, paged, team_list

BOM = chr(0xFEFF)
ENTRY_LIMIT = 4000  # bytes
REASON_LIMIT = 300
QUOTE_LIMIT = 1500
OPEN_LIMIT = 5
BRANCH_PREFIX = "memory-proposal/"
SOURCES = ("captured", "learned")  # an attested rule is something a person heard, so only people add those
PROPOSED = "Proposed by the triage run. It cannot merge until a code owner approves it. To decline, close it and delete the branch."

# The link GitHub gives a review comment, a conversation comment or a review. [0-9], because \d also
# matches digits from other scripts.
CITATION = re.compile(
    rf"https://github\.com/{re.escape(ORG)}/(?P<repo>{'|'.join(map(re.escape, REPOS))})"
    r"/(?P<where>pull|issues)/(?P<number>[0-9]+)"
    r"#(?P<anchor>discussion_r|issuecomment-|pullrequestreview-)(?P<id>[0-9]+)"
)
KINDS = {"discussion_r": "review-comment", "issuecomment-": "comment", "pullrequestreview-": "review"}


@dataclass(frozen=True)
class Citation:
    repo: str
    number: int
    kind: str  # review-comment, comment or review
    id: int


def parse_citation(url):
    """The comment a link points at, or None if it isn't a link to one in a monitored repository."""
    match = CITATION.fullmatch(url)
    if not match:
        return None
    kind = KINDS[match["anchor"]]
    # Only a conversation comment can sit on an issue
    if match["where"] == "issues" and kind != "comment":
        return None
    return Citation(match["repo"], int(match["number"]), kind, int(match["id"]))


def branch_name(citation):
    """One branch per cited comment, so a comment can be proposed once and never again."""
    return f"{BRANCH_PREFIX}{citation.repo}-{citation.kind}-{citation.id}"


def comment_path(citation):
    """Where the REST API serves the cited comment."""
    repo = f"repos/{ORG}/{citation.repo}"
    if citation.kind == "review-comment":
        return f"{repo}/pulls/comments/{citation.id}"
    if citation.kind == "comment":
        return f"{repo}/issues/comments/{citation.id}"
    return f"{repo}/pulls/{citation.number}/reviews/{citation.id}"


def unseen(text):
    """The first character a diff would not show, or None. Line ends and tabs are fine.

    A code owner approves what they can see, so a proposal may hold nothing else: no control or
    format characters (zero-width, direction marks, tag characters), nothing unassigned or private,
    and no variation selectors.
    """
    for char in text:
        code = ord(char)
        hidden = unicodedata.category(char).startswith("C") or 0xFE00 <= code <= 0xFE0F or 0xE0100 <= code <= 0xE01EF
        if hidden and char not in "\n\t":
            return char
    return None


def decode_entry(entry_b64):
    """The proposed entry as LF-ended text without a byte-order mark, or None, and what is wrong with it."""
    try:
        raw = base64.b64decode(entry_b64, validate=True)
    except (binascii.Error, ValueError):
        return None, ["entry is not valid base64"]
    if len(raw) > ENTRY_LIMIT:
        return None, [f"entry is {len(raw)} bytes; the limit is {ENTRY_LIMIT}"]
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        return None, ["entry is not UTF-8 text"]
    text = text.removeprefix(BOM).replace("\r\n", "\n").replace("\r", "\n")
    hidden = unseen(text)
    if hidden is not None:
        return None, [f"entry contains a character that cannot be seen (U+{ord(hidden):04X})"]
    return text, []


def proposal_fields(text):
    """What the workflow needs from a proposed entry, or None, and what is wrong with it as a proposal.

    The entry's format is left to build_memory.py, which the workflow runs next. The name is checked
    here as well, because it becomes a file name before that check sees it.
    """
    problems = []
    parts = bm.split_entry(text, problems)
    if parts is None:
        return None, problems
    fields, _ = parts
    problems += [f"missing {key}" for key in ("name", "description") if not fields.get(key)]
    name = fields.get("name", "")
    if name and (not bm.NAME.fullmatch(name) or len(name) > bm.NAME_LIMIT):
        problems.append(f"name must be lower-case words joined by hyphens, at most {bm.NAME_LIMIT} characters")
    if fields.get("source") not in SOURCES:
        problems.append("a proposal's source must be captured or learned")
    url, citation = fields.get("citation"), None
    if not url:
        problems.append("a proposal needs a citation")
    else:
        citation = parse_citation(url)
        if citation is None:
            problems.append("citation must link to a comment or review in a monitored repository")
    if problems:
        return None, problems
    return {"name": name, "description": fields["description"], "citation_url": url, "citation": citation}, []


def comment_problems(citation, comment, team):
    """Why the cited comment can't carry a proposal: at most one reason. `team` holds lower-case logins."""
    if comment is None:
        return ["the cited comment does not exist"]
    if citation.kind == "comment":
        on_it = (comment.get("issue_url") or "").endswith(f"/issues/{citation.number}")
    else:
        on_it = (comment.get("pull_request_url") or "").endswith(f"/pulls/{citation.number}")
    if not on_it:
        return ["the cited comment is not on that pull request or issue"]
    # An approval with no words leaves nothing to compare the entry with
    if not (comment.get("body") or "").strip():
        return ["the cited comment has no text"]
    if len(team) < 5:
        return ["couldn't read the Maintainers list from CLAUDE.md"]
    login = (comment.get("user") or {}).get("login") or ""
    if login.lower() not in team:
        return ["the cited comment's author is not on the Maintainers list"]
    return []


def pr_title(description):
    return f"Memory: {description}"


def pr_body(citation_url, author, comment_text, reason):
    """The PR description: the maintainer's own words, quoted line by line so they can't break out, then the reason."""
    text = comment_text.replace("\r\n", "\n").replace("\r", "\n").strip()
    if len(text) > QUOTE_LIMIT:
        text = text[:QUOTE_LIMIT] + " […]"
    quote = "\n".join(f"> {line}" if line else ">" for line in text.split("\n"))
    reason = " ".join(reason.split())[:REASON_LIMIT]
    return f"{PROPOSED}\n\n**Source:** {citation_url}, by {author}:\n\n{quote}\n\n**Why it is worth keeping:** {reason}\n"


class Refused(Exception):
    """The proposal may not become a PR; the message says why."""


@dataclass(frozen=True)
class Proposal:
    name: str
    branch: str
    title: str
    body: str
    entry: str


def decide(entry_b64, reason, github):
    """The proposal to open, or Refused. Nothing is asked of GitHub until the entry itself is in order."""
    text, problems = decode_entry(entry_b64)
    fields = None
    if not problems:
        fields, problems = proposal_fields(text)
    if problems:
        raise Refused(problems[0])

    citation = fields["citation"]
    comment = github.comment(citation)
    problems = comment_problems(citation, comment, github.team() if comment is not None else set())
    if problems:
        raise Refused(problems[0])

    branch = branch_name(citation)
    earlier = github.prs_for(branch)
    if earlier:
        # Open or closed: a closed one is a maintainer's no to this comment
        raise Refused(f"this comment was already proposed in #{earlier[0]['number']}")
    if github.branch_exists(branch):
        raise Refused(f"branch {branch} exists with no PR; a maintainer has to delete it")
    if github.entry_exists(fields["name"]):
        raise Refused(f"memory/{fields['name']}.md already exists")
    if github.open_proposals() >= OPEN_LIMIT:
        raise Refused(f"{OPEN_LIMIT} proposals are already open")

    # The author and the words come from the comment as GitHub served it
    body = pr_body(fields["citation_url"], comment["user"]["login"], comment["body"], reason)
    return Proposal(fields["name"], branch, pr_title(fields["description"]), body, text)


class GitHub:
    """What decide() needs to know from GitHub and from the checkout of main."""

    def __init__(self, repo, bot_token, state_token, memory_dir="memory"):
        self.repo, self.bot_token, self.state_token, self.memory_dir = repo, bot_token, state_token, Path(memory_dir)

    def comment(self, citation):
        return api("GET", comment_path(citation), self.bot_token)

    def team(self):
        return team_list(self.repo, self.state_token)

    def prs_for(self, branch):
        owner = self.repo.split("/")[0]
        return api("GET", f"repos/{self.repo}/pulls?state=all&per_page=100&head={owner}:{branch}", self.state_token) or []

    def branch_exists(self, branch):
        return api("GET", f"repos/{self.repo}/git/ref/heads/{branch}", self.state_token) is not None

    def entry_exists(self, name):
        return (self.memory_dir / f"{name}.md").exists()

    def open_proposals(self):
        prs = paged(f"repos/{self.repo}/pulls?state=open", self.state_token)
        return sum(pr["head"]["ref"].startswith(BRANCH_PREFIX) for pr in prs)


def main(argv, github=None):
    parser = argparse.ArgumentParser(description="Decide whether a proposed shared-memory entry may become a PR.")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("check", help="check the proposal and write what the workflow pushes and posts").add_argument("--out", required=True)
    args = parser.parse_args(argv)

    try:
        if github is None:
            github = GitHub(os.environ["GITHUB_REPOSITORY"], os.environ["GH_TOKEN"], os.environ["STATE_TOKEN"])
        proposal = decide(os.environ.get("ENTRY_B64", ""), os.environ.get("REASON", ""), github)
    except (Refused, RuntimeError) as err:
        print(f"::error::{err}")
        return 1

    out = Path(args.out)
    out.mkdir(parents=True)
    meta = {"name": proposal.name, "branch": proposal.branch, "title": proposal.title}
    for file, text in (("entry.md", proposal.entry), ("pr-body.md", proposal.body), ("proposal.json", json.dumps(meta) + "\n")):
        (out / file).write_bytes(text.encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
