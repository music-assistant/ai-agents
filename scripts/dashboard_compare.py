#!/usr/bin/env python3
"""COMPARE.md: every place the shadow dashboard's state disagrees with the hourly routine's, for maintainers to judge whether Actions can take over."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dashboard  # noqa: E402

KNOWN_GAPS = ("unresolved conversations", "waiting for Copilot", "hardware test asked", "backport")  # routine-only badges, not disagreements
TOLERANCE = 3600  # seconds: attention_since differs only by more than this
FIELDS = ("verdict", "status", "size", "reviewed_head_sha")


def badge_set(item):
    badges = item.get("badges")
    return {str(b) for b in badges if isinstance(b, str)} - set(KNOWN_GAPS) if isinstance(badges, list) else set()


def shown(value):
    return dashboard.cell_text(value) if value not in (None, "") else "-"


def same_time(theirs, ours):
    a, b = dashboard.when(theirs), dashboard.when(ours)
    if a and b:
        return abs((a - b).total_seconds()) <= TOLERANCE
    return theirs == ours


def compared(item, field):
    """The field's value as compared: every status starting with "draft" is "draft", as the routine words it in more than one way."""
    value = item.get(field)
    return "draft" if field == "status" and isinstance(value, str) and value.startswith("draft") else value


def differences(theirs, ours):
    """[(field, routine cell, Actions cell)] for one PR."""
    found = [(field, theirs.get(field), ours.get(field)) for field in FIELDS if compared(theirs, field) != compared(ours, field)]
    if not same_time(theirs.get("attention_since"), ours.get("attention_since")):
        found.append(("attention_since", theirs.get("attention_since"), ours.get("attention_since")))
    only_theirs, only_ours = badge_set(theirs) - badge_set(ours), badge_set(ours) - badge_set(theirs)
    if only_theirs or only_ours:
        found.append(("badges", ", ".join(sorted(only_theirs)), ", ".join(sorted(only_ours))))
    return found


def compare(routine, ours, run_at, carried=()):
    """The text of COMPARE.md. `carried` holds the keys whose entry is the routine's own: counted, not compared."""
    def open_entry(item):
        return isinstance(item, dict) and not item.get("closed")

    theirs = {key: item for key, item in routine.items() if open_entry(item)}
    both = sorted((key for key in theirs if key in ours and isinstance(ours[key], dict)), key=dashboard.sort_key)
    judged = [key for key in both if key not in carried]
    verdicts = sum(theirs[key].get("verdict") == ours[key].get("verdict") for key in judged)
    statuses = sum(compared(theirs[key], "status") == compared(ours[key], "status") for key in judged)
    table = [f"| {key} | {field} | {shown(a)} | {shown(b)} |" for key in judged for field, a, b in differences(theirs[key], ours[key])]
    only_routine = sorted((key for key in theirs if key not in ours), key=dashboard.sort_key)
    only_here = sorted((key for key in ours if key not in theirs and not (isinstance(routine.get(key), dict) and routine[key].get("closed"))),
                       key=dashboard.sort_key)
    lines = [f"# Compare, {run_at:%Y-%m-%d %H:%M} UTC", "",
             f"- PRs compared: {len(both)}",
             f"- Carried over: {sum(key in carried for key in both)}",
             f"- Verdicts agreeing: {verdicts}, differing: {len(judged) - verdicts}",
             f"- Statuses agreeing: {statuses}, differing: {len(judged) - statuses}", "",
             "| PR | field | routine | Actions |", "| --- | --- | --- | --- |", *table, "",
             "## Only in the routine", "", *(f"- {dashboard.cell_text(key)}" for key in only_routine), "",
             "## Only here", "", *(f"- {dashboard.cell_text(key)}" for key in only_here), ""]
    return "\n".join(lines)
