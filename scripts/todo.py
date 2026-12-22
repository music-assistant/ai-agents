"""What one open PR needs from a maintainer, as an item of todo.json. Pure functions: no API calls, nothing is written.

docs/todo-file.md explains the file to its readers.
"""

import re
import unicodedata
from datetime import timezone

import clean_text
import poll_replies as poll
import pr_state

TITLE_LIMIT = 120
NO_TITLE = "(title left out)"
MAINTAINERS, ADMINS = ["maintainers"], ["admins"]

# Every need with its text, the most important first: a PR's item is the first that applies
WHY = {
    "decide-newcomer": "A new contributor's change needs a maintainer's go-ahead before it is reviewed.",
    "decide-placement": "A maintainer has to decide whether this new provider belongs here or in the community catalog.",
    "answer-reporter": "Someone replied on a support issue this PR is about.",
    "answer-author": "The author wrote something that nobody has answered yet.",
    "check-review": "The bot couldn't finish its review of the latest commit.",
    "merge": "Approved: it can be merged once its checks are green.",
    "approve": "The bot found nothing left to fix: it needs an approval.",
    "address-feedback": "A maintainer's own PR has feedback to work on.",
}


def item(key, facts):
    """The PR's item, or None when it needs no maintainer. facts: pull, log (its responses entries), reviews, comments, reporter_reply (a
    comment, or None), poller, gate, team (lower-case set) and mergers (who may merge it, from mergers())."""
    found = _need(key, facts)
    if not found:
        return None
    needs, who, since = found
    pull, entry = facts.pull, pr_state.current(facts.log, facts.pull["head"]["sha"]) or {}
    return {"pr": key, "url": pull["html_url"], "untrusted_title": _title(pull.get("title")), "author": _author(pull), "needs": needs, "why": WHY[needs],
            "who": who, "since": pr_state.when(since).astimezone(timezone.utc).isoformat(timespec="seconds"), "verdict": entry.get("verdict"),
            "size": pr_state.size_of(pull), "flags": _flags(key, facts, entry), "head_sha": pull["head"]["sha"]}


def mergers(pull, files, base_manifest, head_manifest, team):
    """Who may merge the PR, by the rules of the bot's merge command: ["maintainers"], with any codeowners from outside the team,
    some logins, or ["admins"]. The manifests are those of the one provider it changes, or None."""
    if pull["base"]["repo"]["name"] not in poll.DEFAULT_BRANCHES:
        return ADMINS
    owners = {name.lstrip("@").lower() for name in (base_manifest or {}).get("codeowners", [])}
    people = team | {name for name in owners if "/" not in name and name != "music-assistant"}
    allowed = {name for name in people if not poll.merge_refusals(name, pull, files, base_manifest, head_manifest, team, admin=False)}
    if team <= allowed:
        return MAINTAINERS + sorted(allowed - team)
    return sorted(allowed) or ADMINS


def approvals(reviews, head, team):
    """The approvals of the head that stand, the bot's or a maintainer's: the bot's merge command takes either, whatever its verdict."""
    return pr_state.team_approvals(reviews, head, team | {pr_state.BOT.lower()})


def gave_up(gate, key, head):
    """Whether the gate starts no more reviews of this head. It remembers this for as long as it holds, unlike its list of ended runs."""
    return gate.get("given_up", {}).get(key) == head


def _need(key, facts):
    """(need, who, since) of the first need that applies, or None."""
    pull, team, reply = facts.pull, facts.team, facts.reporter_reply
    author, head = _author(pull), pull["head"]["sha"]
    own, entry = author.lower() in team, pr_state.current(facts.log, head) or {}
    if pull.get("draft"):
        return ("answer-reporter", [author], reply["created_at"]) if reply else None
    newcomer = pr_state.newcomer(facts.gate, key)
    if newcomer.get("status") == "decide":
        return "decide-newcomer", MAINTAINERS, newcomer["at"]
    if (entry.get("placement") or {}).get("held"):
        return "decide-placement", MAINTAINERS, entry["time"]
    if reply:
        return "answer-reporter", [author], reply["created_at"]
    us = team | {pr_state.BOT.lower()}
    ours, theirs = _last_word(facts, us - {author.lower()}), _last_word(facts, {author.lower()})
    if not own and ours and theirs and pr_state.when(theirs) > pr_state.when(ours):
        return "answer-author", MAINTAINERS, theirs
    if pr_state.review_failed(facts.log, head, facts.gate, key) or not entry and gave_up(facts.gate, key, head):
        return "check-review", MAINTAINERS, next((e["time"] for e in reversed(facts.log) if e.get("head_sha") == head), pull["updated_at"])
    asked = poll.changes_requested(facts.reviews, team)
    given = approvals(facts.reviews, head, team)
    if given and not asked:
        return "merge", facts.mergers, min((r["submitted_at"] for r in given), key=pr_state.when)
    if entry.get("verdict") == "ready-to-merge" and not asked:
        return "approve", MAINTAINERS, entry["time"]
    if own and (asked or entry):
        return "address-feedback", [author], ours or entry["time"]
    return None


def _last_word(facts, people):
    """When one of these logins last commented or reviewed, or None."""
    times = [c["created_at"] for c in facts.comments if pr_state.login_of(c) in people]
    times += [r["submitted_at"] for r in facts.reviews if pr_state.login_of(r) in people and r.get("submitted_at")]
    return max(times, key=pr_state.when, default=None)


def _flags(key, facts, entry):
    base = pr_state.base_fields(facts.pull)
    found = (("merge-conflict", base["merge_conflict"]), ("behind", base["behind"]), ("muted", key in facts.poller.get("muted", [])),
             ("review-incomplete", bool(entry) and (not entry.get("read_all") or entry.get("legs", {}).get("claude") != "ok")),
             ("first-time-contributor", facts.pull.get("author_association") in pr_state.FIRST_TIME_CONTRIBUTOR),
             ("open-maintainer-point", any(point.get("team") for point in entry.get("open_points", []))))
    return [name for name, on in found if on]


def _author(pull):
    return (pull.get("user") or {}).get("login") or "ghost"  # GitHub's name for a deleted account


def _title(title):
    """The title as one cleaned line of at most TITLE_LIMIT characters, without any that a person can't see but an AI can read."""
    line = " ".join((title or "").split())
    line = "".join(c for c in re.sub(f"[{clean_text.UNSEEN}]", "", line) if unicodedata.category(c) not in ("Cc", "Cf", "Cs", "Co"))
    try:
        text = clean_text.clean(line, set()).strip()
    except clean_text.Refused:
        return NO_TITLE
    return (text if len(text) <= TITLE_LIMIT else text[:TITLE_LIMIT - 1] + "…") or NO_TITLE
