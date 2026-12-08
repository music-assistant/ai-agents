#!/usr/bin/env python3
"""COMPARE.md: every place the shadow dashboard's state disagrees with the hourly routine's, for maintainers to judge whether Actions can take over."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dashboard  # noqa: E402
import planned  # noqa: E402
from post_checked import BUMP_AUTHORS  # noqa: E402

KNOWN_GAPS = ("unresolved conversations", "waiting for Copilot", "hardware test asked")  # routine-only badges, not disagreements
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


def after(value, since):
    """True when the recorded time is later than the previous run; an unreadable time or no previous run is never after."""
    when = dashboard.when(value)
    return bool(since and when and when > since)


def routine_did(item, since=None):
    """The actions the routine's free-form fields say it took since the previous shadow run, by their recorded times.
    The Actions side only lists what is still to do, so an action from before that run would show as a false difference."""
    if not isinstance(item, dict):
        return set()
    did = set()
    test = item.get("hardware_test")
    status = (test.get("status") or test.get("value")) if isinstance(test, dict) else test
    status = status.strip().lower() if isinstance(status, str) else ""
    at = test.get("at") if isinstance(test, dict) else None
    if after(at or item.get("hardware_test_at"), since):
        if status.startswith("asked"):
            did.add("ask hardware")
        elif status.startswith("drafted"):
            did.add("draft")
    merge = item.get("merge_request")
    if isinstance(merge, dict):
        outcome = merge.get("outcome")
        if isinstance(outcome, str) and outcome.strip() and not outcome.strip().lower().startswith(("blocked", "waiting")) \
                and after(merge.get("time") or merge.get("at"), since):
            did.add("queue merge")
    author = item.get("author")
    if after(item.get("auto_approved_at"), since) and isinstance(author, str) and author.lower() in BUMP_AUTHORS:
        did.add("approve bump")
    return did


def routine_has(item):
    """The board actions the routine's state shows as done. They carry no time, so one the previous run planned counts as agreement."""
    if not isinstance(item, dict):
        return set()
    return {name for name, field in (("board link", "board_linked"), ("board offer", "board_offered")) if item.get(field)}


def would_do(item):
    """The actions the shadow plans for this PR; waiting and question notes are not actions."""
    found = set()
    for planned_item in item.get("planned") or []:
        if (isinstance(planned_item, dict) and isinstance(planned_item.get("action"), str) and isinstance(planned_item.get("detail"), str)
                and not planned.is_note(planned_item)):
            found.add(planned_item["action"])
    return found


def compare(routine, ours, run_at, carried=(), since=None, last=None, actions=True):
    """The text of COMPARE.md. `carried` holds the keys whose entry is the routine's own: counted, not compared.
    `since` is the previous shadow run's time and `last` its state["prs"]: the routine's actions since then are lined up with what that run
    planned, since this run's plan no longer lists what the routine already did. No row without the previous run's entry for the PR.
    actions=False leaves out the Actions section, for when Actions takes the actions and the routine takes none."""
    def open_entry(item):
        return isinstance(item, dict) and not item.get("closed")

    theirs = {key: item for key, item in routine.items() if open_entry(item)}
    both = sorted((key for key in theirs if key in ours and isinstance(ours[key], dict)), key=dashboard.sort_key)
    judged = [key for key in both if key not in carried]
    verdicts = sum(theirs[key].get("verdict") == ours[key].get("verdict") for key in judged)
    statuses = sum(compared(theirs[key], "status") == compared(ours[key], "status") for key in judged)
    table = [f"| {key} | {field} | {shown(a)} | {shown(b)} |" for key in judged for field, a, b in differences(theirs[key], ours[key])]
    action_rows = []
    for key in judged:
        before = (last or {}).get(key)
        if not (isinstance(before, dict) and isinstance(before.get("planned"), list)):
            continue
        did, would = routine_did(theirs[key], dashboard.when(since)), would_do(before)
        # Ruling R17: done before this run planned it, and planned now as if it hadn't been, is agreement
        undone = ours[key].get("if_undone")
        agreed = {name for name in did - would if isinstance(undone, list) and name in undone} | (would & routine_has(theirs[key]))
        action_rows += [f"| {key} | {name} | {'did' if name in did else '-'} | {'would do' if name in would else '-'} |"
                        for name in sorted((did ^ would) - agreed)]
    backports = sum((theirs[key].get("backport") is True) == (ours[key].get("backport") is True) for key in judged)
    only_routine = sorted((key for key in theirs if key not in ours), key=dashboard.sort_key)
    only_here = sorted((key for key in ours if key not in theirs and not (isinstance(routine.get(key), dict) and routine[key].get("closed"))),
                       key=dashboard.sort_key)
    lines = [f"# Compare, {run_at:%Y-%m-%d %H:%M} UTC", "",
             f"- PRs compared: {len(both)}",
             f"- Carried over: {sum(key in carried for key in both)}",
             f"- Verdicts agreeing: {verdicts}, differing: {len(judged) - verdicts}",
             f"- Statuses agreeing: {statuses}, differing: {len(judged) - statuses}", "",
             "| PR | field | routine | Actions |", "| --- | --- | --- | --- |", *table, "",
             *(["## Actions", "", f"Backport agreeing: {backports}, differing: {len(judged) - backports}", "",
                 "| PR | action | routine | Actions |", "| --- | --- | --- | --- |", *action_rows, "",
                 "Routine-only rows need a time; not compared: board link, board offer, board create, and hardware asks, drafts or merge requests "
                 "with no time.", ""] if actions else []),
             "## Only in the routine", "", *(f"- {dashboard.cell_text(key)}" for key in only_routine), "",
             "## Only here", "", *(f"- {dashboard.cell_text(key)}" for key in only_here), ""]
    return "\n".join(lines)
