#!/usr/bin/env python3
"""Compare the shadow reviews (review.yml, shadow mode) with the Claude routine's own review of the same head, as Markdown.

Run by a maintainer on their own machine, from a pr-triage checkout: python3 scripts/compare_reviews.py > compare-reviews.md
Read-only (GET only), standard library. BOT_TOKEN or GITHUB_TOKEN: any token that can read pr-triage and the public repos.
GITHUB_REPOSITORY defaults to music-assistant/pr-triage. The checkout's memory/ folder names the shared-memory rules.
Text that comes from GitHub or a model is only ever printed in quoted blocks or code spans, so it can't break the structure.
"""
import base64
import json
import os
import re
import statistics
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import propose_memory  # noqa: E402
import responses  # noqa: E402
import review_judge  # noqa: E402
from compare_drafts import fetch, inline, number, paged, percentile, quote, seconds  # noqa: E402
from poll_replies import BOT_ID, ORG, api  # noqa: E402
from review_gather import BIG  # noqa: E402

BRANCH = "gpt-results"
HEAD = re.compile(r"[0-9a-f]{40}")
REPO = re.compile(r"[A-Za-z0-9._-]+")
TAG = re.compile(r"\[(CRITICAL|PROBLEM)\]")
# Where a body line points: the link the routine writes, [name#L12-L15](https://github.com/org/repo/blob/<sha>/path#L12-L15), or `path:12`
LINK = re.compile(r"\]\(https://github\.com/[^/\s)]+/[^/\s)]+/blob/[^/\s)]+/([^\s)#]+)#L(\d+)(?:-L(\d+))?")
PLACE = re.compile(r"`([^`\s]+?):(\d+)(?:-(\d+))?`")
CITATION = re.compile(r"^citation: (\S+)$", re.M)
RULE = re.compile(r"---\n(?:(?!---\n).*\n)*?strength: (?:must|prefer|wont-support)\n")
NEAR = 5  # lines: findings this close in one file are put side by side


def credits_text(value):
    return "-" if value is None else f"{value:g}"


def load(get, triage, name):
    """(the shadow file's object, None), or (None, why)."""
    found, why = fetch(get, f"repos/{triage}/contents/shadow/{name}?ref={BRANCH}")
    if found is None:
        return None, why
    try:
        value = json.loads(base64.b64decode(found["content"]))
    except (KeyError, TypeError, ValueError, RecursionError):
        return None, "can't be read: not JSON"
    ok = (isinstance(value, dict) and isinstance(value.get("repo"), str) and REPO.fullmatch(value["repo"])
          and isinstance(value.get("pr"), int) and not isinstance(value["pr"], bool)
          and isinstance(value.get("head"), str) and HEAD.fullmatch(value["head"])
          and isinstance(value.get("legs"), dict) and isinstance(value.get("judge"), dict) and isinstance(value.get("letters"), dict))
    return (value, None) if ok else (None, "can't be read: not a shadow file's shape")


# ---- the routine's side ----

def routine_reviews(get, repo, pr, head):
    """The bot's reviews on the head: [(review, [inline comments])]."""
    out = []
    for review in paged(get, f"repos/{ORG}/{repo}/pulls/{pr}/reviews"):
        if isinstance(review, dict) and (review.get("user") or {}).get("id") == BOT_ID and review.get("commit_id") == head:
            comments = [c for c in paged(get, f"repos/{ORG}/{repo}/pulls/{pr}/reviews/{review.get('id')}/comments") if isinstance(c, dict)]
            out.append((review, comments))
    return out


def routine_points(reviews):
    """The routine's criticals and problems: [(severity, file, line)].

    Each requested change that points at diff lines is both a body line and an inline comment, so the inline comments give the
    located points and a body line only counts when no inline comment of its file comes within NEAR lines of its lines. A body
    line with no place it can be read from is kept as a point without one."""
    points, spans = [], []
    for _, comments in reviews:
        for comment in comments:
            tag = TAG.match(str(comment.get("body") or "").lstrip())
            line = comment.get("line") or comment.get("original_line")
            line = line if isinstance(line, int) else None
            if tag:
                points.append((tag.group(1).lower(), comment.get("path"), line))
                start = comment.get("start_line") or comment.get("original_start_line")
                spans.append((comment.get("path"), start if isinstance(start, int) and line is not None else line, line))
    for review, _ in reviews:
        for text in str(review.get("body") or "").splitlines():
            tag = TAG.search(text)
            if not tag:
                continue
            found = LINK.search(text) or PLACE.search(text)
            file, line = (found.group(1), int(found.group(2))) if found else (None, None)
            end = int(found.group(3)) if found and found.group(3) else line
            if file is not None and any(f == file and (b is None or (a <= end + NEAR and b >= line - NEAR)) for f, a, b in spans):
                continue
            points.append((tag.group(1).lower(), file, line))
    return points


def posted_before(reviews, at):
    """Whether one of the reviews was submitted before this time (epoch seconds)."""
    if not whole(at):
        return False
    for review, _ in reviews:
        try:
            if datetime.fromisoformat(str(review.get("submitted_at")).replace("Z", "+00:00")).timestamp() < at:
                return True
        except ValueError:
            continue
    return False


def whole(value):
    return isinstance(value, int) and not isinstance(value, bool)


def gathered_at(value):
    """When the shadow run had read the conversation (epoch seconds): the end of gather, or its start when a step's time is missing."""
    started, took = value.get("started_at"), value.get("seconds")
    steps = [took.get(name) for name in ("setup", "gather")] if isinstance(took, dict) else [None]
    return started + sum(steps) if whole(started) and all(whole(step) for step in steps) else started


def routine_entry(entries, head):
    """The routine's own entry (no request_id) of the head with a review part; the last one."""
    found = [e for e in entries if isinstance(e, dict) and not e.get("request_id") and e.get("head_sha") == head and isinstance(e.get("review"), dict)]
    return found[-1] if found else None


# ---- the shadow's side ----

def shadow_points(value):
    """The judge's confirmed and downgraded criticals and problems: [(severity, file, line, decision, ids, reason)]."""
    judge = value["judge"]
    if judge.get("status") != "ok":
        return []
    return [(d["severity"], d.get("file"), d.get("line"), d["decision"], d["ids"], d.get("reason")) for d in judge["answer"]["decisions"]
            if d.get("decision") in ("confirmed", "downgraded") and d.get("severity") in ("critical", "problem")]


def normal(path):
    """A path without a leading ./ and then repo/, the folder the models read the code in."""
    return path.removeprefix("./").removeprefix("repo/") if isinstance(path, str) else path


def pair(routine, shadow):
    """(pairs, only in the routine, only in the shadow): the same file and lines within NEAR (a whole-file point fits any line), each used once."""
    used, pairs, only = set(), [], []
    for point in routine:
        best = None
        for i, other in enumerate(shadow):
            if i in used or point[1] is None or normal(point[1]) != normal(other[1]):
                continue
            gap = 0 if point[2] is None or other[2] is None else abs(point[2] - other[2])
            if gap <= NEAR and (best is None or gap < best[0]):
                best = (gap, i)
        if best:
            used.add(best[1])
            pairs.append((point, shadow[best[1]]))
        else:
            only.append(point)
    return pairs, only, [other for i, other in enumerate(shadow) if i not in used]


def place(file, line):
    return inline(f"{file}:{line}" if line else file)


def named(value, ids):
    """Finding IDs with the leg each came from; a leg that isn't ok is said so."""
    out = []
    for name in ids:
        leg = value["letters"].get(name[:1], "?")
        status = (value["legs"].get(leg) or {}).get("status")
        out.append(f"{name} ({leg}{'' if status == 'ok' else f', saved as {status}'})")
    return ", ".join(out)


def rule_names(memory):
    """The names of the memory folder's rules: the entries whose front matter has a rule's strength."""
    memory = Path(memory)
    if not memory.is_dir():
        return None
    return {p.stem for p in memory.glob("*.md") if RULE.match(p.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n"))}


def naming(reason, names):
    """The rules a rejection's reason names."""
    text = str(reason or "")
    return sorted(n for n in names if n in text)


# ---- the report ----

def billed(get, triage, run_id):
    """The run's billed minutes, or None."""
    try:
        timing = get(f"repos/{triage}/actions/runs/{run_id}/timing")
    except RuntimeError:
        return None
    total = (timing or {}).get("billable") if isinstance(timing, dict) else None
    if not isinstance(total, dict):
        return None
    ms = [v.get("total_ms") for v in total.values() if isinstance(v, dict) and number(v.get("total_ms")) is not None]
    return sum(ms) / 60000 if ms else None


def section(get, entries_of, triage, value, stats, names, candidates, newer):
    repo, pr, head = value["repo"], value["pr"], value["head"]
    stats["heads"].add((repo, pr, head))
    if value.get("mode") == "incremental":
        stats["incremental"].add((repo, pr, head))
    if number(value.get("lines")) is not None and value["lines"] >= BIG:
        stats["big"].add((repo, pr, head))
    lines = [f"## {repo}#{pr} at {inline(head[:12])}: {inline(value.get('request_id'))}\n"]
    first = False
    try:
        reviews = routine_reviews(get, repo, pr, head)
        entries = entries_of(repo, pr)
    except (RuntimeError, ValueError, KeyError) as err:
        reviews, entries = None, []
        lines.append(f"The routine's side can't be read: {inline(err, 300)}\n")
    if reviews is not None:
        if reviews:
            stats["reviewed"].add((repo, pr, head))
            lines.append("The routine's review at this head:\n")
            for review, comments in reviews:
                lines.append(f"- {inline(review.get('html_url'))}\n\n{quote(review.get('body') or '')}\n")
                lines += [f"- inline {place(c.get('path'), c.get('line') or c.get('original_line'))}: {inline(c.get('html_url'))}\n\n{quote(c.get('body') or '')}\n"
                          for c in comments]
        else:
            lines.append("The routine's review at this head: none\n")
        if posted_before(reviews, gathered_at(value)):
            stats["posted_first"].add((repo, pr, head))
            first = True
            lines.append("The routine had already posted on this head when the shadow gathered: its review was in the shadow's input.\n")
    entry = routine_entry(entries, head)
    mine = f"shadow: {inline(value.get('mode'))} ({inline(value.get('mode_reason'))})"
    theirs = ("routine: none recorded" if not entry else
              f"routine: {inline(entry['review'].get('mode'))} ({inline(entry['review'].get('reason'))})")
    lines.append(f"- mode, {mine}; {theirs}\n")

    routine, shadow = routine_points(reviews or []), shadow_points(value)
    pairs, only_routine, only_shadow = pair(routine, shadow)
    left_out = [why for why, wrong in (("the judge wasn't ok", value["judge"].get("status") != "ok"),
                                       ("the routine's side can't be read", reviews is None),
                                       ("the routine has no review at this head", reviews == []),
                                       ("the routine had already posted when the shadow gathered", first),
                                       ("a newer shadow file of this head is counted", newer)) if wrong]
    if not left_out:
        stats["comparable"] += 1
        stats["paired"] += len(pairs)
        stats["only_routine"] += len(only_routine)
        stats["only_shadow"] += len(only_shadow)
    lines.append("Criticals and problems, the routine's beside the judge's confirmed and downgraded ones (paired by file and nearby lines only;"
                 " whether they are the same finding is for the maintainer):\n")
    if value["judge"].get("status") != "ok":
        lines.append(f"The judge's answer: {inline(value['judge'].get('status'))}, so it has none.\n")
    lines.append(f"- paired: {len(pairs)}, only in the routine: {len(only_routine)}, only in the shadow: {len(only_shadow)}\n")
    if left_out:
        lines.append(f"Not in the totals: {'; '.join(left_out)}.\n")
    if pairs:
        lines.append("Side by side:\n")
        lines += [f"- routine `{r[0]}` {place(r[1], r[2])}; shadow `{s[0]}` {place(s[1], s[2])} ({s[3]}; {named(value, s[4])})\n\n{quote(s[5] or '')}\n"
                  for r, s in pairs]
    lines += [f"- only in the routine: `{r[0]}` {place(r[1], r[2])}\n" for r in only_routine]
    lines += [f"- only in the shadow: `{s[0]}` {place(s[1], s[2])} ({s[3]}; {named(value, s[4])})\n\n{quote(s[5] or '')}\n" for s in only_shadow]

    rejected = [d for d in value["judge"]["answer"]["decisions"] if d.get("decision") == "rejected"] if value["judge"].get("status") == "ok" else []
    found = [(d, naming(d.get("reason"), names or ())) for d in rejected]
    stats["rejected"] += len(rejected)
    stats["rejected_rule"] += sum(bool(n) for _, n in found)
    count = f"{sum(bool(n) for _, n in found)} of {len(rejected)}" if names is not None else "unknown (no memory/ folder)"
    lines.append(f"The judge's rejections: {len(rejected)}; rejected naming a shared-memory rule: {count}\n")
    for d, rules in found:
        lines.append(f"- {named(value, d.get('ids') or [])} {place(d.get('file'), d.get('line'))}" + (f", rule {', '.join(inline(n) for n in rules)}" if rules else "")
                     + f":\n\n{quote(d.get('reason') or '')}\n")

    lines.append("Legs:\n")
    worse = False
    total = []
    for name, result in (*((leg, value["legs"].get(leg) or {}) for leg in review_judge.LEGS), ("judge", value["judge"])):
        lines.append(f"- {name}: {inline(result.get('status'))}, {seconds(number(result.get('seconds')))} s, credits {credits_text(number(result.get('credits')))}"
                     + (f" ({inline(result['error'])})" if result.get("error") else ""))
        worse = worse or (name != "judge" and result.get("status") != "ok")
        total += [] if number(result.get("credits")) is None else [number(result["credits"])]
    stats["not_ok"] += worse
    stats["judge_not_ok"] += value["judge"].get("status") != "ok"
    stats["credits"] += [sum(total)] if total else []
    minutes = billed(get, triage, value.get("run_id"))
    stats["minutes"] += [] if minutes is None else [minutes]
    lines.append(f"\n- billed minutes: {'-' if minutes is None else f'{minutes:.1f}'} (run {inline(value.get('run_id'))})\n")

    for item in value.get("memory_candidates") or []:
        text = item.get("entry") if isinstance(item, dict) else None
        found = CITATION.search(text) if isinstance(text, str) else None
        if not found:
            lines.append("- a memory candidate without a citation\n")
            continue
        if found.group(1) in candidates:
            candidates[found.group(1)]["runs"] += 1
            continue
        candidates[found.group(1)] = {"runs": 1, "text": text, "reason": item.get("reason"), "heading": f"{repo}#{pr}"}
    return "\n".join(lines)


def candidates_text(candidates, github):
    if not candidates:
        return "No memory candidates.\n"
    out = []
    for url, item in candidates.items():
        try:
            proposal = propose_memory.decide(base64.b64encode(item["text"].encode()).decode(), str(item["reason"] or ""), github)
            answer = f"would open: {inline(proposal.name)}, {inline(proposal.title)}"
        except propose_memory.Refused as err:
            answer = f"refused: {inline(err, 300)}"
        except RuntimeError as err:
            answer = f"can't be decided: {inline(err, 300)}"
        out.append(f"- {inline(url)} ({item['heading']}, named in {item['runs']} runs)\n- decide: {answer}\n- reason: {inline(item['reason'], 300)}\n\n{quote(item['text'])}\n")
    return "\n".join(out)


def report(api_fn, triage_repo, token, github, memory=None):
    """The Markdown of the comparison."""
    def get(path):
        return api_fn("GET", path, token)

    def entries_of(repo, pr):
        return responses.read(api_fn, triage_repo, repo, pr, token)

    names = rule_names(memory) if memory is not None else None
    files = get(f"repos/{triage_repo}/contents/shadow?ref={BRANCH}") or []
    if not isinstance(files, list):
        raise RuntimeError("the shadow folder isn't a folder")
    stats = {"files": 0, "comparable": 0, "modes": Counter(), "paired": 0, "only_routine": 0, "only_shadow": 0, "rejected": 0, "rejected_rule": 0, "not_ok": 0, "judge_not_ok": 0, "rules_known": names is not None, "minutes": [], "credits": [],
             "heads": set(), "posted_first": set(), "reviewed": set(), "incremental": set(), "big": set()}
    loaded, candidates = [], {}  # each a section's text, or a shadow file's object
    for item in sorted((f for f in files if isinstance(f, dict) and f.get("type") == "file"), key=lambda f: str(f.get("name"))):
        name = item.get("name")
        if not (isinstance(name, str) and name.endswith(".json")):
            loaded.append(f"## {inline(name)}\n\nNot a shadow file.\n")
            continue
        value, why = load(get, triage_repo, name)
        loaded.append(f"## {inline(name)}\n\nThe file {why}\n" if value is None else value)
    # Each head counts once, by its shadow file that started last
    latest = {}
    for value in (v for v in loaded if isinstance(v, dict)):
        key = (value["repo"], value["pr"], value["head"])
        started = value.get("started_at") if whole(value.get("started_at")) else -1
        if key not in latest or started >= latest[key][0]:
            latest[key] = (started, value)
    stats["modes"].update((value.get("mode"), value.get("mode_reason")) for _, value in latest.values())
    sections = []
    for value in loaded:
        if isinstance(value, str):
            sections.append(value)
            continue
        stats["files"] += 1
        newer = latest[(value["repo"], value["pr"], value["head"])][1] is not value
        sections.append(section(get, entries_of, triage_repo, value, stats, names, candidates, newer))
    folder = f"memory folder: {inline(memory)}" if names is not None else "memory folder: none, so rule names are unknown"
    return (f"# Shadow reviews compared with the routine's\n\n{folder}\n\n" + "\n".join(sections) + "\n# Memory candidates\n\n"
            + candidates_text(candidates, github) + "\n" + summary(stats, len(candidates)))


def summary(stats, candidates):
    def spread(values, unit):
        return ("none" if not values else f"median {statistics.median(values):.0f}{unit}, p90 {percentile(values, 90):.0f}{unit} (of {len(values)})")

    heads = len(stats["heads"])
    return "\n".join([
        "# Summary\n",
        f"- shadow files: {stats['files']}",
        f"- heads (repo, PR and head): {heads}",
        f"- heads with both a shadow file and a routine review: {len(stats['reviewed'])} of {heads}",
        f"- incremental heads: {len(stats['incremental'])} of {heads}",
        "- heads by mode and reason:",
        *(f"  - {inline(mode)} ({inline(reason)}): {count}"
          for (mode, reason), count in sorted(stats["modes"].items(), key=lambda item: (-item[1], str(item[0][0]), str(item[0][1])))),
        f"- heads of 1,000 or more changed lines: {len(stats['big'])} of {heads}",
        f"- shadow files with a leg that wasn't ok: {stats['not_ok']} of {stats['files']}",
        f"- billed minutes: {spread(stats['minutes'], ' min')}",
        f"- credits per shadow file: {spread(stats['credits'], '')}",
        f"- comparable heads: {stats['comparable']} of {heads} (the judge ok, a routine review at the head and the routine not first; each head by its"
        " latest shadow file)",
        f"- criticals and problems on comparable heads, paired: {stats['paired']}, only in the routine: {stats['only_routine']},"
        f" only in the shadow: {stats['only_shadow']}",
        f"- shadow files where the judge wasn't ok: {stats['judge_not_ok']} of {stats['files']}",
        f"- the judge's rejections: {stats['rejected']}, naming a shared-memory rule: "
        + (str(stats["rejected_rule"]) if stats["rules_known"] else "unknown (no memory/ folder)"),
        f"- heads where the routine had already posted when the shadow gathered: {len(stats['posted_first'])} of {heads}",
        f"- memory candidates, one per comment: {candidates}",
        "",
    ])


def main():
    token = os.environ.get("BOT_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if not token:
        print("Set BOT_TOKEN or GITHUB_TOKEN.", file=sys.stderr)
        return 2
    sys.stdout.reconfigure(encoding="utf-8")
    triage = os.environ.get("GITHUB_REPOSITORY") or "music-assistant/pr-triage"
    memory = Path(__file__).resolve().parent.parent / "memory"
    try:
        print(report(api, triage, token, propose_memory.GitHub(triage, token, token, memory), memory))
    except RuntimeError as err:
        print(f"Can't read the shadow files: {err}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
