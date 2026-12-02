#!/usr/bin/env python3
"""Compare the responder's drafts (dry run) with what the Claude responder posted, as Markdown.

Run by a maintainer on their own machine: python3 scripts/compare_drafts.py > compare.md
Read-only (GET only), standard library. BOT_TOKEN or GITHUB_TOKEN: any token that can read pr-triage and the
public repos. GITHUB_REPOSITORY defaults to music-assistant/pr-triage.
Text that comes from GitHub is only ever printed in quoted blocks or code spans, without control characters, so it can't
break the structure or the terminal.
"""
import math
import os
import re
import statistics
import sys
from datetime import datetime

import responses
from poll_replies import BOT_ID, ORG, api, parse_time

FILE = re.compile(r"(.+)-(\d+)\.json")
COMMENT = re.compile(r"(issue|review)-(\d+)")
POSTED = re.compile(rf"https://github\.com/{ORG}/([A-Za-z0-9._-]+)/(?:pull|issues)/\d+#(issuecomment-|discussion_r)(\d+)")
MATCH_WINDOW = 3600  # seconds: a responder entry is recorded within an hour of the comment it answers
BAD = (RuntimeError, ValueError, KeyError, TypeError, AttributeError)
CONTROL = re.compile(r"[\x00-\x08\x0b-\x1f\x80-\x9f]")  # C0 and C1, but for tab and newline


def quote(text):
    """A quoted block: every line starts with '> ', and < and & are escaped so no HTML can open or close anything."""
    text = str(text).replace("&", "&amp;").replace("<", "&lt;")
    return "\n".join(f"> {line}" if line else ">" for line in CONTROL.sub("", text.replace("\r\n", "\n").replace("\r", "\n")).splitlines() or [""])


def inline(text, limit=200):
    """A one-line code span that no content can end early."""
    text = " ".join(CONTROL.sub("", str(text)).split())[:limit]
    fence = "`" * (max((len(run) for run in re.findall(r"`+", text)), default=0) + 1)
    pad = " " if text.startswith("`") or text.endswith("`") else ""
    return f"{fence}{pad}{text}{pad}{fence}"


def number(value):
    return float(value) if isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value) else None


def percentile(values, pct):
    """Nearest rank: the value at rank ceil(pct/100 * n) of the sorted list."""
    values = sorted(values)
    return values[-(-pct * len(values) // 100) - 1] if values else None


def when(value):
    try:
        parsed = parse_time(value)
    except BAD:
        return None
    return parsed if parsed.tzinfo else None  # a time without Z or offset can't be compared


def seconds(value):
    return "-" if value is None else f"{value:.0f}"


def paged(get, path):
    page = 1
    while True:
        items = get(f"{path}{'&' if '?' in path else '?'}per_page=100&page={page}") or []
        if not isinstance(items, list):
            raise RuntimeError("GitHub answered with something other than a list")
        yield from items
        if len(items) < 100:
            return
        page += 1


def comment_path(repo, kind, cid):
    return f"repos/{ORG}/{repo}/{'pulls' if kind == 'review' else 'issues'}/comments/{cid}"


def fetch(get, path):
    """(object, None), or (None, why) for a 404, an error or a reply that isn't an object."""
    try:
        found = get(path)
    except RuntimeError as err:
        return None, f"can't be fetched: {inline(err, 120)}"
    if not isinstance(found, dict):
        return None, "not found (404)" if found is None else "can't be read: unexpected reply"
    return found, None


def eyes_time(get, repo, kind, cid):
    """When Bot-MArley first put a 👀 on the comment, or None."""
    times = [parse_time(r["created_at"]) for r in paged(get, comment_path(repo, kind, cid) + "/reactions")
             if isinstance(r, dict) and r.get("content") == "eyes" and (r.get("user") or {}).get("id") == BOT_ID]
    return min(times, default=None)


def well_formed(entry):
    return (isinstance(entry, dict) and isinstance(entry.get("comments"), list) and entry["comments"]
            and all(isinstance(c, str) and COMMENT.fullmatch(c) for c in entry["comments"])
            and isinstance(entry.get("draft"), list) and all(isinstance(p, dict) for p in entry["draft"]))


def draft_answers(entry):
    return any(isinstance(p.get("text"), str) and not p.get("refused") for p in entry["draft"])


def responder_waiver(entry):
    if entry.get("request_id"):
        return bool(responses.waivers(entry))
    still = entry.get("still_open")
    return isinstance(still, list) and any(isinstance(s, str) and "waived by" in s.lower() for s in still)


def match(draft, comment_time, candidates, used):
    """The responder entry of this draft: same action (reply or recheck), no request_id, recorded after the comment
    and at most 60 minutes later, the nearest; each is used once."""
    best = None
    for index in fitting(draft, comment_time, candidates):
        if index in used:
            continue
        gap = (when(candidates[index].get("time")) - comment_time).total_seconds()
        if best is None or gap < best[0]:
            best = (gap, index)
    return best[1] if best else None


def fitting(draft, comment_time, candidates):
    """The indexes of the responder entries in a draft's window, whether used or not: more than one makes a match ambiguous."""
    found = []
    for index, entry in enumerate(candidates):
        if not isinstance(entry, dict) or entry.get("request_id") or entry.get("action") != draft.get("action"):
            continue
        at = when(entry.get("time"))
        if at and 0 < (at - comment_time).total_seconds() <= MATCH_WINDOW:
            found.append(index)
    return found


def posted_text(get, urls):
    """The responder's posted answers, as Markdown; (text, where they were posted, or None when that isn't known for all).

    A place is "conversation" or a thread's id, the id of its first comment, as the drafts name them.
    """
    if not urls:
        return "nothing posted", set()
    out, places = [], set()
    for url in urls:
        found = POSTED.fullmatch(url) if isinstance(url, str) else None
        if not found:
            out.append(f"- {inline(url)}: not fetched, not a comment link\n")
            places = None
            continue
        repo, form, cid = found.groups()
        body, why = fetch(get, comment_path(repo, "review" if form == "discussion_r" else "issue", cid))
        out.append(f"- {inline(url)}\n\n{quote(body.get('body') or '') if body else why}\n")
        if form != "discussion_r":
            places = places if places is None else places | {"conversation"}
            continue
        root = body.get("in_reply_to_id") if body else None
        root = int(cid) if body and root is None else root
        known = isinstance(root, int) and not isinstance(root, bool)
        places = places | {root} if places is not None and known else None
    return "\n".join(out), places


def draft_places(entry):
    """Where the draft answers: "conversation" or a thread's id."""
    return {p["thread"] if isinstance(p.get("thread"), int) and not isinstance(p.get("thread"), bool) else "conversation"
            for p in entry["draft"] if isinstance(p.get("text"), str) and not p.get("refused")}


def place_names(places):
    return ", ".join(f"thread {p}" if p != "conversation" else "the conversation"
                     for p in sorted(places, key=lambda p: (p != "conversation", p if p != "conversation" else 0))) or "nowhere"


def draft_text(entry):
    lines = []
    for part in entry["draft"]:
        thread = part.get("thread")
        label = f"{inline(part.get('part'))}, " + (f"thread {thread}" if isinstance(thread, int) and not isinstance(thread, bool) else "no thread")
        if part.get("refused"):
            lines.append(f"- {label}: refused: {inline(part['refused'])}")
        elif isinstance(part.get("text"), str):
            lines.append(f"- {label}:\n\n{quote(part['text'])}\n")
        else:
            lines.append(f"- {label}: nothing to answer")
    return "\n".join(lines) or "no parts"


def differences(entry, posted, responder, places):
    out = []
    mine, theirs = draft_answers(entry), bool(posted)
    if mine != theirs:
        out.append(f"answered: draft {'yes' if mine else 'no'}, responder {'yes' if theirs else 'no'}")
    elif mine and places is not None and draft_places(entry) != places:
        out.append(f"answered in: draft {place_names(draft_places(entry))}; responder {place_names(places)}")
    mine, theirs = bool(entry.get("waivers")), responder_waiver(responder)
    if mine != theirs:
        out.append(f"waiver: draft {'yes' if mine else 'no'}, responder {'yes' if theirs else 'no'}")
    if entry.get("outcome") != "done":
        out.append(f"outcome: draft {inline(entry.get('outcome'))}" + (", the writer failed" if entry.get("outcome") == "failed" else ""))
    return out


def report(api_fn, triage_repo, token):
    """The Markdown of the comparison."""
    def get(path):
        return api_fn("GET", path, token)

    files = get(f"repos/{triage_repo}/contents/drafts?ref={responses.BRANCH}") or []
    if not isinstance(files, list):
        raise RuntimeError("the drafts folder isn't a folder")
    sections, stats = [], {"drafts": 0, "other": 0, "unreadable": 0, "matched": 0, "agree": 0, "ambiguous": 0, "placed": 0, "same_places": 0, "rechecks": 0, "nothing": 0, "waivers": 0,
                           "eyes": [], "writer": [], "credits": [], "refused": {}, "refused_drafts": 0}
    for item in sorted((f for f in files if isinstance(f, dict) and f.get("type") == "file"), key=lambda f: str(f.get("name"))):
        name = item.get("name")
        found = FILE.fullmatch(name) if isinstance(name, str) else None
        if not found:
            sections.append(f"## {inline(name)}\n\nNot a drafts file of a PR.\n")
            continue
        repo, pr = found.group(1), int(found.group(2))
        heading = f"{repo}#{pr}"
        try:
            drafts = responses.read(api_fn, triage_repo, repo, pr, token, folder="drafts")
        except RuntimeError as err:
            sections.append(f"## {heading}\n\nThe drafts can't be read: {inline(err, 300)}\n")
            continue
        try:
            theirs = responses.read(api_fn, triage_repo, repo, pr, token)
        except RuntimeError as err:
            theirs = None
            theirs_why = f"The responder's log of this PR can't be read: {inline(err, 300)}"
        comments = []  # per draft: ([(name, comment, why)], the first readable comment's time, its eyes)
        for entry in drafts:
            shown, first, eyes = [], None, None
            for name in entry["comments"] if well_formed(entry) else []:
                kind, cid = COMMENT.fullmatch(name).groups()
                comment, why = fetch(get, comment_path(repo, kind, cid))
                shown.append((name, comment, why))
                if comment and first is None:
                    first = comment
                    try:
                        eyes = eyes_time(get, repo, kind, cid)
                    except BAD:
                        eyes = "unreadable"
            comments.append((shown, when(first.get("created_at")) if first else None, eyes))
        order = sorted((i for i, e in enumerate(drafts) if comments[i][1]), key=lambda i: comments[i][1])
        used, matched = set(), {}
        for i in order:
            if theirs is not None:
                at = match(drafts[i], comments[i][1], theirs, used)
                if at is not None:
                    used.add(at)
                    matched[i] = theirs[at]
        for i, entry in enumerate(drafts):
            stats["drafts"] += 1
            if not well_formed(entry):
                stats["other"] += 1
                sections.append(f"## {heading}\n\nA draft entry of another form: {inline(entry.get('request_id') if isinstance(entry, dict) else type(entry).__name__)}\n")
                continue
            shown, created, eyes = comments[i]
            lines = [f"## {heading}: draft {inline(entry.get('request_id'))} ({inline(entry.get('action'))})\n"]
            for name, comment, why in shown:
                if comment:
                    lines.append(f"- comment: {inline(comment.get('html_url'))}\n- asked by: {inline((comment.get('user') or {}).get('login'))}\n\nThey wrote:\n\n{quote(comment.get('body') or '')}\n")
                else:
                    lines.append(f"- comment {inline(name)}: {why}\n")
            stats["unreadable"] += not any(comment for _, comment, _ in shown)
            responder = matched.get(i)
            fits = len(fitting(entry, created, theirs)) if responder is not None else 0
            if responder is None:
                lines.append("The responder's answer: " + (f"not matched, the comment isn't readable.\n" if not created else
                             "no responder entry yet.\n" if theirs is not None else f"{theirs_why}\n"))
                posted, places = [], set()
            else:
                stats["matched"] += 1
                posted = responder.get("posted") if isinstance(responder.get("posted"), list) else []
                text, places = posted_text(get, posted)
                lines.append(f"The responder's answer (recorded {inline(responder.get('time'))}):\n\n{text}\n")
                if fits > 1:
                    stats["ambiguous"] += 1
                    lines.append(f"This match is ambiguous: {fits} responder entries fit its window, and the nearest was taken.\n")
            lines.append(f"The draft:\n\n{draft_text(entry)}\n")
            if responder is not None:
                diff = differences(entry, posted, responder, places)
                stats["agree"] += fits == 1 and draft_answers(entry) == bool(posted)
                if fits == 1 and places is not None:
                    stats["placed"] += 1
                    stats["same_places"] += draft_places(entry) == places
                lines.append("Differences: " + ("none" if not diff else "\n\n- " + "\n- ".join(diff)) + "\n")
            took = (when(entry.get("time")) - eyes).total_seconds() if isinstance(eyes, datetime) and when(entry.get("time")) else None
            writer, credits = number(entry.get("seconds")), number(entry.get("credits"))
            lines.append(f"- seconds from 👀 to draft: {seconds(took)}" + (" (no 👀 found)" if eyes is None else " (reactions can't be read)" if eyes == "unreadable" else "")
                         + f"\n- the writer's seconds: {seconds(writer)}\n- credits: {'-' if credits is None else f'{credits:g}'}\n")
            sections.append("\n".join(lines))
            stats["rechecks"] += entry.get("action") == "recheck"
            stats["waivers"] += bool(entry.get("waivers"))
            stats["nothing"] += not draft_answers(entry) and not any(p.get("refused") for p in entry["draft"])
            stats["eyes"] += [] if took is None else [took]
            stats["writer"] += [] if writer is None else [writer]
            stats["credits"] += [] if credits is None else [credits]
            words = [str(p["refused"]) for p in entry["draft"] if p.get("refused")]
            stats["refused_drafts"] += bool(words)
            for word in words:
                stats["refused"][word] = stats["refused"].get(word, 0) + 1
    return "# Drafts compared with what was posted\n\n" + "\n".join(sections) + "\n" + summary(stats)


def summary(stats):
    def spread(values):
        return "none" if not values else f"median {statistics.median(values):.0f} s, p95 {percentile(values, 95):.0f} s (of {len(values)})"

    refused = ", ".join(f"{inline(word)} {count}" for word, count in sorted(stats["refused"].items())) or "none"
    credits = stats["credits"]
    return "\n".join([
        "# Summary\n",
        f"- drafts: {stats['drafts']} (of another form: {stats['other']}, comment not readable: {stats['unreadable']})",
        f"- matched with a responder entry: {stats['matched']}",
        f"- agree on answering at all: {stats['agree']} of {stats['matched'] - stats['ambiguous']} matched without ambiguity; ambiguous: {stats['ambiguous']}",
        f"- agree on where they answered (the conversation and each thread): {stats['same_places']} of {stats['placed']} matched without ambiguity"
        " whose posts could all be placed",
        f"- refused: {stats['refused_drafts']} drafts; why: {refused}",
        f"- nothing to answer: {stats['nothing']}; with a waiver: {stats['waivers']}; rechecks: {stats['rechecks']}",
        f"- seconds from 👀 to draft: {spread(stats['eyes'])} (in shadow mode with the time the responder's wake-up was held)",
        f"- the writer's seconds: {spread(stats['writer'])}",
        f"- credits: {sum(credits):g} in all, " + (f"{sum(credits) / len(credits):.1f} per draft (of {len(credits)})" if credits else "none recorded"),
        "",
    ])


def main():
    token = os.environ.get("BOT_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if not token:
        print("Set BOT_TOKEN or GITHUB_TOKEN.", file=sys.stderr)
        return 2
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        print(report(api, os.environ.get("GITHUB_REPOSITORY") or "music-assistant/pr-triage", token))
    except RuntimeError as err:
        print(f"Can't read the drafts: {err}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
