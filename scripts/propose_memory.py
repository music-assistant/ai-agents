#!/usr/bin/env python3
"""The rules an entry must meet before the triage routine may propose it for the shared memory.

Bot-MArley cannot write under memory/, so it hands a proposed entry to the propose-memory workflow.
No AI here: the proposal is checked against fixed rules, and what a maintainer said is read from
the comment the entry cites, never taken from the routine's word.
"""
import base64
import binascii
import re
from dataclasses import dataclass

import build_memory as bm
from poll_replies import ORG, REPOS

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
    return text.removeprefix("﻿").replace("\r\n", "\n").replace("\r", "\n"), []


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
        return ["couldn't read the Team list from CLAUDE.md"]
    login = (comment.get("user") or {}).get("login") or ""
    if login.lower() not in team:
        return ["the cited comment's author is not on the Team list"]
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
