"""What a live review may post. Pure functions: act's GitHub side calls them with what it has read and posts what they return.

The rules are TRIAGE.md's: step 6 (human reviews) for verify_points, step 8 (verdict) for verdict and "Hardware testing" for
hardware_ok. Nothing here reads the network.
"""
import re
import sys
from pathlib import Path

# With -I a script doesn't find the modules beside it
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True
import clean_text  # noqa: E402
import poll_replies as pr  # noqa: E402
from review_answer import DECISIONS, MAX_REVIEW  # noqa: E402

KINDS = ("review", "approval", "followup", "line", "link")
MAX_FOLLOWUPS = 2
LOOKS_GOOD = re.compile(r"((?:\bnot|n['\u2019]t)\s+(?:yet\s+)?)?(?:looks\s+good|ready\s+to\s+merge)", re.I)  # group 1: it says it isn't
FORGED = re.compile(r"<!--\s*marley.*?(?:-->|\Z)", re.I | re.S)
HUNK = re.compile(r"^@@ -\d+(?:,(\d+))? \+(\d+)(?:,(\d+))? @@")


def confirmed(judge):
    """The findings the judge confirmed or downgraded, one per decision, at their final severity."""
    return [{"file": d["file"], "line": d["line"], "severity": d["severity"], "reason": d["reason"]}
            for d in judge["decisions"] if d["decision"] in DECISIONS and d["decision"] != "rejected"]


# --- the people's points ----------------------------------------------------------------------------

def _items(talk):
    """The conversation by the judge's names for its items: issue-N, review-N and pullreview-N."""
    items = {f"issue-{i['id']}": i for i in talk["issue"]}
    items.update({f"review-{i['id']}": i for i in talk["review"]})
    items.update({f"pullreview-{i['id']}": i for i in talk["reviews"]})
    return items


def _login(item):
    return ((item.get("user") or {}).get("login") or "").lower()


def _when(item):
    return pr.parse_time(item.get("created_at") or item["submitted_at"])


def verify_points(points, talk, team, author):
    """The points, each with the status it keeps only where TRIAGE.md step 6's evidence is in the talk, else "open". A point only the
    author raised is left out: their own plans and notes ask nothing of them."""
    team, author = {name.lower() for name in team}, author.lower()
    items = _items(talk)
    everything = [*talk["issue"], *talk["review"], *(r for r in talk["reviews"] if r.get("submitted_at"))]
    others = [p for p in points if not (p["raised_by"] and all(name in items and _login(items[name]) == author for name in p["raised_by"]))]
    return [{**point, "status": point["status"] if _settled(point, items, everything, team, author, talk) else "open"} for point in others]


def _settled(point, items, everything, team, author, talk):
    if point["status"] == "open":
        return False
    raised = [items.get(name) for name in point["raised_by"]]
    if not raised or None in raised:
        return False
    raised_at = max(_when(item) for item in raised)
    raisers = {_login(item) for item in raised}
    members = raisers & team
    replies = [item for name in point["settled_by"] if (item := items.get(name)) and item not in raised and _when(item) > raised_at]
    if members:
        # A maintainer's point, whatever its status: they came back, or approved a later commit. Nobody else's reply, a waiver included
        if any(_login(reply) in members for reply in replies):
            return True
        commits = {item.get("original_commit_id") or item.get("commit_id") for item in raised} - {None}
        return any(_login(r) in members and r.get("state") == "APPROVED" and r.get("commit_id") not in commits and r.get("submitted_at")
                   and _when(r) > raised_at for r in talk["reviews"]) and bool(commits)
    if all(pr.is_bot(item.get("user")) for item in raised):
        # A bot's finding. Whether the code fixes it is the review's own call, so "addressed" stands: the bot's later comments (its
        # confirmations, reviews and refusals) don't reopen it. Only a maintainer waives one. Whether it is a confirmed critical is
        # verdict's to check: a critical stays in the findings
        return point["status"] == "addressed" or any(_login(reply) in team for reply in replies)
    if point["status"] == "waived":
        return False
    # Anyone else's: the author replied and they didn't come back, or the code it was on changed
    if any("position" in item and item["position"] is None for item in raised if item in talk["review"]):
        return True
    return any(_login(reply) == author and not any(_login(i) in raisers and _when(i) > _when(reply) for i in everything) for reply in replies)


def hardware_ok(judge, talk, pull):
    """Whether no real-hardware test is needed, or the author confirmed one: in the PR text, or in a comment of their own that the judge
    names by its ID ("Hardware testing" in TRIAGE.md)."""
    hardware = judge["hardware"]
    if not hardware["needed"]:
        return True
    author, items = _login(pull), _items(talk)
    for name in hardware["evidence"]:
        if name == "body":
            if (pull.get("body") or "").strip():
                return True
        elif name in items and _login(items[name]) == author:
            return True
    return False


# --- the verdict ------------------------------------------------------------------------------------

def maintainer_changes_requested(talk, team):
    """Whether a maintainer's latest approving or requesting review is "changes requested": a later approval clears it, and comments and
    dismissed reviews don't count."""
    team, latest = {name.lower() for name in team}, {}
    for r in sorted((r for r in talk["reviews"] if r.get("submitted_at")), key=_when):
        if _login(r) in team and r.get("state") in ("APPROVED", "CHANGES_REQUESTED"):
            latest[_login(r)] = r["state"]
    return "CHANGES_REQUESTED" in latest.values()


def verdict(judge, findings, points, legs_ok, pull, read_all, hardware, *, changes_requested):
    """TRIAGE.md step 8's verdict. The judge's almost-ready only means "otherwise"; its not-ready-yet lowers the verdict. Only conflicts
    GitHub found ("merge conflict") stand in the way of ready to merge; a merge it hasn't worked out yet holds back only the approval."""
    severities = {finding["severity"] for finding in findings}
    statuses = {requirement["status"] for requirement in judge["spec"]}
    if "critical" in severities or statuses & {"not-met", "partly-met"}:
        best = "not-ready-yet"
    elif ("problem" in severities or legs_ok < 3 or not read_all or not hardware or pull.get("mergeable") is False
          or changes_requested or any(point["status"] == "open" for point in points)):
        best = "almost-ready"
    else:
        best = "ready-to-merge"
    return "not-ready-yet" if judge["verdict"] == "not-ready-yet" else best


# --- where a comment goes ---------------------------------------------------------------------------

def _new_side(diff):
    """{path: the line numbers of its new side that the diff shows}. A "+++ " line is a header only right after a "--- " line and outside
    a hunk; inside one, the hunk's own line counts say where it ends."""
    shown, path, number, old_left, new_left, before = {}, None, 0, 0, 0, ""
    for line in diff.split("\n"):
        if old_left > 0 or new_left > 0:
            if line[:1] in (" ", "+") and path:
                shown[path].add(number)
            if line[:1] in (" ", "-"):
                old_left -= 1
            if line[:1] in (" ", "+"):
                new_left -= 1
                number += 1
        elif hunk := HUNK.match(line):
            number, old_left, new_left = int(hunk[2]), int(hunk[1] or 1), int(hunk[3] or 1)
        elif line.startswith("+++ ") and before.startswith("--- "):
            path = line[4:].removeprefix("b/") if line != "+++ /dev/null" else None
            if path:
                shown.setdefault(path, set())
        before = line
    return shown


def place_inline(inline, findings, diff, people=()):
    """(the review API's comments, the lines for the body). A comment goes inline only on a line of the diff's new side; each confirmed critical
    is added, once, when its line is there. A text that can't be cleaned is left out, but a token's shape raises clean_text.Refused."""
    shown, placed, rest, taken = _new_side(diff), [], [], set()
    wanted = [(c["file"], c["line"], c["body"], c.get("suggestion")) for c in inline]
    wanted += [(f["file"], f["line"], f"[CRITICAL] {f['reason']}", None) for f in findings if f["severity"] == "critical"]
    for path, line, text, suggestion in wanted:
        where = f"`{path}:{line}`" if line else f"`{path}`"
        try:
            if suggestion is not None:
                text += f"\n\n```suggestion\n{suggestion}\n```"
            text = clean_text.clean(text, people)
        except clean_text.Refused as err:
            if str(err) == "token":
                raise
            continue
        if line in shown.get(path, ()):
            if (path, line) not in taken:
                taken.add((path, line))
                placed.append({"path": path, "line": line, "side": "RIGHT", "body": text})
        else:
            rest.append(f"- {where}: {text}")
    return placed, rest


# --- what is posted ---------------------------------------------------------------------------------

def plan(legs_ok, judge_ok, reviewed, action, new, followups, approvable, muted, moved):
    """The design's posting table: what to post and how the request ends."""
    if muted:
        return {"kind": "nothing", "outcome": "done"}
    if moved:
        return {"kind": "nothing", "outcome": "moved"}
    if legs_ok < 1 or not judge_ok:
        return {"kind": "line", "outcome": "incomplete"}
    full = legs_ok >= 3
    outcome = "done" if full else "incomplete"
    if reviewed and action != "review_again":
        if new and followups < MAX_FOLLOWUPS:
            return {"kind": "followup", "outcome": outcome}
        if not full:
            return {"kind": "nothing", "outcome": outcome}
        return {"kind": "approval" if approvable else "link", "outcome": "done"}
    return {"kind": "approval" if full and approvable else "review", "outcome": outcome}


def push_plan(legs_ok, judge_ok, reviewed_by_other, reviewed_by_us, base_only, new, followups, approvable, muted, moved, draft):
    """The hourly rules for a push: no fixed lines, nothing on a draft or on a head another request or the routine reviewed, and on a head
    that only merged the base in, only what's new and never an approval."""
    if muted:
        return {"kind": "nothing", "outcome": "done"}
    if moved:
        return {"kind": "nothing", "outcome": "moved"}
    if draft:
        return {"kind": "nothing", "outcome": "done"}
    if legs_ok < 1 or not judge_ok:
        return {"kind": "nothing", "outcome": "incomplete"}
    if reviewed_by_other:
        return {"kind": "nothing", "outcome": "done"}
    full = legs_ok >= 3
    outcome = "done" if full else "incomplete"
    if reviewed_by_us or base_only:
        return {"kind": "followup" if new and followups < MAX_FOLLOWUPS else "nothing", "outcome": outcome}
    return {"kind": "approval" if full and approvable else "review", "outcome": outcome}


def late_approval(plan, reviewed, legs_ok, judge_ok, approvable, approved, muted, moved, draft, base_only):
    """A push's or a refresh's plan, but an approval for a head that posts nothing and qualifies now: one someone else reviewed, or one
    reviewed before every leg was ok. Never on a head without the bot's review, one that only merged the base in, or one the bot has
    approved, even if a maintainer dismissed it."""
    if (plan["kind"] == "nothing" and reviewed and legs_ok == 3 and judge_ok and approvable
            and not (approved or muted or moved or draft or base_only)):
        return {"kind": "approval", "outcome": "done"}
    return plan


def body(kind, judge, findings, extra, legs_ok, people, rid, head, part):
    """The text of a post: the note, the judge's text and the lines that didn't fit inline, cleaned, and the marker. Raises clean_text.Refused
    for a text that can't be posted, or one that says it looks good when a check is still running."""
    if kind not in KINDS:
        raise ValueError(kind)
    parts = [clean_text.clean(FORGED.sub("", judge["review"]), people, limit=MAX_REVIEW)]
    if extra:
        parts.append(clean_text.clean("\n".join(extra), people, limit=MAX_REVIEW))
    if legs_ok < 3:
        if kind == "approval" or any(not said[1] for text in parts for said in LOOKS_GOOD.finditer(text)):
            raise clean_text.Refused("approval")
        parts.append("Some checks are still running, so this isn't the whole review yet.")
    return "\n\n".join([pr.WRITER_NOTE, *parts, pr.marker(rid, head, part)])
