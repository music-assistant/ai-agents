"""Tests for planned.py: TRIAGE.md's hourly rules as a pure function, with no network.
Run: python -m pytest scripts/test_planned.py"""

import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import action_ledger  # noqa: E402
import planned  # noqa: E402
import poll_replies as pr  # noqa: E402

KEY = "server#7"
HEAD = "a" * 40
BOT = {"id": 344840164, "login": "Bot-MArley"}
TEAM = {"alice", "bob", "carol", "dave", "erin"}
SILENT = "Fixes the player."
BOARD = {"fit": "no", "items": [], "covers": "", "draft": None}


def triage(**over):
    return {"author_says_untested": False, "device": "BluOS player", "bugfix": False, "breaking": False, "held": False, "board": {**BOARD, **over.pop("board", {})},
            **over}


def facts(repo="server", author="zed", body=SILENT, hardware=None, answer=None, **over):
    base = {
        "pull": {"number": 7, "state": "open", "draft": False, "user": {"login": author}, "title": "Fix the player", "body": body, "head": {"sha": HEAD},
                 "base": {"ref": "dev", "repo": {"name": repo}}},
        "comments": [], "reviews": [], "timeline": [],
        "entry": {"hardware": hardware} if hardware is not None else {},
        "answer": {"triage": triage(), "spec": []} if answer is None else answer,
        "poller": {}, "team": TEAM, "backlog": [], "linked_on_issue": {}, "checks": {"lint": "success", "test": "success"},
    }
    return {**base, **over}


NEEDED = {"needed": True, "ok": False}


def actions(f, key=KEY):
    return [item["action"] for item in planned.plan(key, f)]


def say(login, body, uid=1000):
    return {"user": {"login": login, "id": uid}, "body": body}


def test_hardware_needed_and_silent_plans_an_ask():
    items = planned.plan(KEY, facts(hardware=NEEDED))
    assert [i["action"] for i in items] == ["ask hardware"]
    assert items[0]["text"] == planned.ask_text(facts()["pull"], "BluOS player")
    assert items[0]["text"].startswith("@zed Changes in this area must be tested on real hardware before they can be merged. Have you tested this on a real BluOS player?")
    assert "server_repo option to pr-7" in items[0]["text"]
    assert "DEV SERVER" not in planned.ask_text(facts(repo="aiosonos")["pull"], "BluOS player")


def test_untested_non_team_pr_plans_a_draft():
    body = "Not tested on a real BluOS device."
    items = planned.plan(KEY, facts(body=body, hardware=NEEDED, answer={"triage": triage(author_says_untested=True), "spec": []}))
    assert [i["action"] for i in items] == ["draft"]
    assert items[0]["text"].startswith("@zed Changes in this area must be tested on real hardware before they can be merged, so I'm marking this as a draft until someone can test it. If you have a BluOS player, the Music Assistant DEV SERVER app")
    assert items[0]["text"].endswith("Once it's been tested on a real BluOS player, please say what you tested and mark it ready for review.")
    assert "DEV SERVER" not in planned.draft_text(facts(repo="frontend")["pull"], "player")


def test_team_pr_is_never_drafted():
    f = facts(author="alice", body="Not tested on a real BluOS device.", hardware=NEEDED, answer={"triage": triage(author_says_untested=True), "spec": []})
    assert actions(f) == ["ask hardware"]


def test_asked_before_is_not_asked_again():
    f = facts(hardware=NEEDED, comments=[{**say("Bot-MArley", planned.ASK_START + " before they can be merged.", 344840164)}])
    assert actions(f) == []
    assert actions(facts(hardware=NEEDED, comments=[say("zed", planned.ASK_START)])) == ["ask hardware"]


def refusal(login):
    return ("> [!NOTE]\n> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.\n\n"
            f"@{login} I can't approve this commit: the review doesn't find it ready to merge; {planned.REFUSED_HARDWARE}.")


def test_approval_refused_for_hardware_to_the_author_counts_as_asked():
    # server#8732: the author asked for an approval, and the refusal told them the hardware test was missing
    f = facts(hardware=NEEDED, comments=[say("Bot-MArley", refusal("Zed"), 344840164)])
    assert actions(f) == []
    assert planned.if_undone(KEY, f) == ["ask hardware"]
    assert actions(facts(hardware=NEEDED, comments=[say("Bot-MArley", refusal("alice"), 344840164)])) == ["ask hardware"]
    assert actions(facts(hardware=NEEDED, comments=[say("zed", refusal("zed"))])) == ["ask hardware"]


def test_refusal_text_is_acts():
    import review_act
    assert planned.REFUSED_HARDWARE == review_act.NO_HARDWARE


def test_drafted_before_only_asks():
    f = facts(body="Not tested on a real BluOS device.", hardware=NEEDED, answer={"triage": triage(author_says_untested=True), "spec": []},
              timeline=[{"event": "convert_to_draft", "actor": {"id": 344840164}}])
    assert actions(f) == ["ask hardware"]
    f["comments"] = [say("Bot-MArley", planned.ask_text(f["pull"], "x"), 344840164)]
    assert actions(f) == []


def test_drafted_before_with_its_own_draft_comment_asks_once():
    f = facts(body="Not tested on a real BluOS device.", hardware=NEEDED, answer={"triage": triage(author_says_untested=True), "spec": []},
              timeline=[{"event": "convert_to_draft", "actor": {"id": 344840164}}])
    f["comments"] = [say("Bot-MArley", planned.draft_text(f["pull"], "BluOS player"), 344840164)]
    items = planned.plan(KEY, f)
    assert [i["action"] for i in items] == ["ask hardware"]
    assert "Bot-MArley moved this PR to draft before" in items[0]["detail"]


def test_refused_draft_says_why():
    f = facts(author="alice", body="Not tested on a real BluOS device.", hardware=NEEDED, answer={"triage": triage(author_says_untested=True), "spec": []})
    [item] = planned.plan(KEY, f)
    assert "never moved to draft" in item["detail"]


def test_confirmed_plans_nothing():
    assert actions(facts(hardware={"needed": True, "ok": True})) == []
    assert actions(facts(hardware={"needed": False, "ok": False})) == []


def test_bot_pr_is_never_asked_or_drafted():
    untested = {"triage": triage(author_says_untested=True), "spec": []}
    assert actions(facts(author="musicassistant-bot[bot]", hardware=NEEDED)) == []
    assert actions(facts(author="renovate[bot]", hardware=NEEDED, answer=untested)) == []
    assert actions(facts(hardware=NEEDED, pull={**facts()["pull"], "user": {"login": "some-app", "type": "Bot"}})) == []


def test_draft_pr_plans_no_hardware_action():
    f = facts(hardware=NEEDED)
    f["pull"]["draft"] = True
    assert actions(f) == []


def test_link_once_per_linked_issue():
    board = {"covers": "Adds the player part.", "fit": "existing", "items": [5]}
    f = facts(backlog=[5, 6], linked_on_issue={5: False, 6: True}, answer={"triage": triage(board=board), "spec": []})
    items = planned.plan(KEY, f)
    assert items == [{"action": "board link", "detail": "backlog#5", "issue": 5, "data": {"body": "Adds the player part."}}]


def test_link_request_plans_a_link():
    board = {"covers": "Covers the sync.", "fit": "no"}
    answer = {"triage": triage(board=board), "spec": []}
    request = {"issue": 9, "by": "Alice", "kind": "issue", "id": 1, "time": "t"}
    items = planned.plan(KEY, facts(answer=answer, poller={"link_requests": {KEY: request}}))
    assert items == [{"action": "board link", "detail": "backlog#9, requested by Alice", "issue": 9, "data": {"body": "Covers the sync."}}]
    assert actions(facts(answer=answer, poller={"link_requests": {KEY: {**request, "by": "zed"}}})) == []


def test_offer_existing_and_new_texts():
    existing = {"fit": "existing", "items": [12], "covers": "x"}
    answer = {"triage": triage(board=existing), "spec": []}
    [item] = planned.plan(KEY, facts(answer=answer, titles={12: "Group volume"}))
    assert item["action"] == "board offer"
    assert item["text"] == ("@zed This looks like part of [backlog#12](https://github.com/music-assistant/backlog/issues/12) (Group volume). "
                            "A maintainer can comment @Bot-MArley link backlog#12 and I'll link it here.")
    [item] = planned.plan(KEY, facts(answer={"triage": triage(board={"fit": "new"}), "spec": []}))
    assert item["text"] == ("@zed This looks like it belongs on the board. A maintainer can comment @Bot-MArley add to board "
                            "and I'll write up the backlog item and link it here.")


def test_unsure_plans_no_offer_but_says_so():
    f = facts(answer={"triage": triage(board={"fit": "unsure", "items": [3, 4], "covers": "overlaps"}), "spec": []})
    [item] = planned.plan(KEY, f)
    assert item["action"] == "board offer" and item["detail"].startswith("question:") and "text" not in item


def test_existing_offer_needs_a_title_and_unsure_is_gated_like_offers():
    existing = {"triage": triage(board={"fit": "existing", "items": [12], "covers": "x"}), "spec": []}
    [item] = planned.plan(KEY, facts(answer=existing))
    assert item["detail"] == "question: backlog#12 has no title to quote" and "text" not in item and planned.is_note(item)
    assert "(Group volume)" in planned.plan(KEY, facts(answer=existing, titles={"12": "Group volume"}))[0]["text"]
    unsure = {"triage": triage(board={"fit": "unsure", "items": [3, 4], "covers": "x"}), "spec": []}
    assert actions(facts(answer=unsure, backlog=[3])) == []
    assert actions(facts(answer=unsure, comments=[say("Bot-MArley", "It belongs on the board.", 344840164)])) == []


def test_notes_carry_the_field():
    older = merging("b" * 40, reviews=[approval(BOT)])
    unapproved = merging()
    failed = merging(reviews=[approval(BOT)], checks={"lint": "success", "test": "failure"})
    running = merging(reviews=[approval(BOT)], checks={"lint": "success", "test": None})
    unsure = facts(answer={"triage": triage(board={"fit": "unsure", "items": [3, 4], "covers": "x"}), "spec": []})
    untitled = facts(answer={"triage": triage(board={"fit": "existing", "items": [12], "covers": "x"}), "spec": []})
    for f in (older, unapproved, failed, running, unsure, untitled):
        [item] = planned.plan(KEY, f)
        assert item["note"] is True and planned.is_note(item), item
    [ready] = planned.plan(KEY, merging(reviews=[approval(BOT)]))
    assert "note" not in ready and not planned.is_note(ready)
    assert planned.note("queue merge", "waiting: x") == {"action": "queue merge", "detail": "waiting: x", "note": True}


def test_a_detail_prefix_alone_is_no_note():
    assert not planned.is_note({"action": "queue merge", "detail": "waiting: x"})
    assert not planned.is_note({"action": "board offer", "detail": "question: x"})


EXISTING = {"triage": triage(board={"fit": "existing", "items": [12], "covers": "x"}), "spec": []}


def test_offer_title_is_cleaned():
    title = planned.clean_title("Fix @someone <!-- x --> [y](https://evil.example)")
    [item] = planned.plan(KEY, facts(answer=EXISTING, titles={12: title}))
    assert "@someone" not in item["text"] and "<!--" not in item["text"] and "evil.example" not in item["text"]
    assert "(Fix someone" in item["text"]
    assert planned.clean_title("Group volume") == "Group volume"


def test_unusable_title_is_a_question():
    for title in ("Group\nvolume", "Group\rvolume", "x" * 200, "", None, "Fix <!-- marley -->"):
        assert planned.clean_title(title) is None, title
        [item] = planned.plan(KEY, facts(answer=EXISTING, titles={12: planned.clean_title(title)}))
        assert item["detail"] == "question: backlog#12 has no title to quote" and "text" not in item and planned.is_note(item)
    assert planned.clean_title("x" * planned.TITLE_LIMIT) == "x" * planned.TITLE_LIMIT


def test_bugfix_never_offers():
    for board in ({"fit": "new"}, {"fit": "unsure", "items": [3, 4], "covers": "x"}, {"fit": "existing", "items": [12], "covers": "x"}):
        answer = {"triage": triage(bugfix=True, board=board), "spec": []}
        assert planned.plan(KEY, facts(answer=answer, titles={12: "Group volume"})) == [], board
    linked = {"triage": triage(bugfix=True, board={"fit": "existing", "items": [5], "covers": "Fixes it."}), "spec": []}
    assert actions(facts(answer=linked, backlog=[5], linked_on_issue={5: False})) == ["board link"]


def test_unsure_without_candidates_is_silent():
    assert planned.plan(KEY, facts(answer={"triage": triage(board={"fit": "unsure", "items": [], "covers": ""}), "spec": []})) == []


def test_held_pr_is_not_asked_or_offered():
    # mobile-app#1459: a maintainer put it on hold, and the routine stayed quiet
    assert actions(facts(hardware=NEEDED, answer={"triage": triage(held=True), "spec": []})) == []
    untested = {"triage": triage(held=True, author_says_untested=True), "spec": []}
    assert actions(facts(body="Not tested on a real BluOS device.", hardware=NEEDED, answer=untested)) == []
    for board in ({"fit": "new"}, {"fit": "unsure", "items": [3, 4], "covers": "x"}, {"fit": "existing", "items": [12], "covers": "x"}):
        assert actions(facts(answer={"triage": triage(held=True, board=board), "spec": []}, titles={12: "Group volume"})) == [], board
    assert actions(facts(hardware=NEEDED, answer={"triage": triage(held=False), "spec": []})) == ["ask hardware"]


def test_held_pr_still_links_on_request():
    held = {"triage": triage(held=True, board={"fit": "new", "covers": "Covers the sync.", "draft": {"title": "T", "body": "B", "labels": ["feature"]}}),
            "spec": []}
    link = {"issue": 9, "by": "alice", "kind": "issue", "id": 1, "time": "t"}
    assert actions(facts(answer=held, poller={"link_requests": {KEY: link}})) == ["board link"]
    assert actions(facts(answer=held, poller={"board_requests": {KEY: {"by": "bob", "kind": "issue", "id": 2, "time": "t"}}})) == ["board create"]
    assert actions(facts(answer=held, backlog=[5], linked_on_issue={5: False})) == ["board link"]
    assert actions(merging(reviews=[approval(BOT)], answer=held)) == ["queue merge"]
    assert actions(facts(author="dependabot[bot]", entry={"bump": {"approve": True, "why": []}}, answer=held)) == ["approve bump"]



def old(**over):
    """A judgement from before the judge was asked about holds: its triage has no held key."""
    t = triage(**over)
    del t["held"]
    return {"triage": t, "spec": []}


def test_a_judgement_without_held_waits_for_the_next_one():
    # mobile-app#1459: judged before the hold check, so a maintainer's hold was unknown and the shadow planned an ask and an offer
    untested = facts(body="Not tested on a real BluOS device.", hardware=NEEDED, answer=old(author_says_untested=True))
    for f in (facts(hardware=NEEDED, answer=old()), untested, facts(answer=old(board={"fit": "new"}))):
        items = planned.plan(KEY, f)
        assert items and all(planned.is_note(i) and i["detail"] == planned.OLD_JUDGEMENT for i in items), items
    assert not planned.judged(planned.plan(KEY, untested))


def test_a_judgement_without_held_still_links_on_request():
    def acts(f):
        return [i["action"] for i in planned.plan(KEY, f) if not planned.is_note(i)]
    new = {"fit": "new", "covers": "Covers the sync.", "draft": {"title": "T", "body": "B", "labels": ["feature"]}}
    link = {"issue": 9, "by": "alice", "kind": "issue", "id": 1, "time": "t"}
    assert acts(facts(answer=old(board=new), poller={"link_requests": {KEY: link}})) == ["board link"]
    assert acts(facts(answer=old(board=new), poller={"board_requests": {KEY: {"by": "bob", "kind": "issue", "id": 2, "time": "t"}}})) == ["board create"]
    assert acts(facts(answer=old(board=new), backlog=[5], linked_on_issue={5: False})) == ["board link"]

def test_offer_once():
    answer = {"triage": triage(board={"fit": "new"}), "spec": []}
    for marker in ("This looks like part of [backlog#3](x).", "It belongs on the board."):
        assert actions(facts(answer=answer, comments=[say("Bot-MArley", marker, 344840164)])) == []
        assert actions(facts(answer=answer, reviews=[say("Bot-MArley", marker, 344840164)])) == []
    assert actions(facts(answer=answer, comments=[say("zed", "belongs on the board")])) == ["board offer"]


def test_create_needs_request_and_draft():
    draft = {"title": "T", "body": "B", "labels": ["feature", "server"]}
    request = {"by": "bob", "kind": "issue", "id": 2, "time": "t"}
    with_draft = {"triage": triage(board={"fit": "new", "draft": draft}), "spec": []}
    items = planned.plan(KEY, facts(answer=with_draft, comments=[say("Bot-MArley", "belongs on the board", 344840164)], poller={"board_requests": {KEY: request}}))
    assert items == [{"action": "board create", "detail": "requested by bob", "data": draft}]
    assert actions(facts(answer=with_draft, comments=[say("Bot-MArley", "belongs on the board", 344840164)])) == []
    assert actions(facts(answer={"triage": triage(board={"fit": "new"}), "spec": []}, comments=[say("Bot-MArley", "belongs on the board", 344840164)],
                         poller={"board_requests": {KEY: request}})) == []


def approval(user, head=HEAD, state="APPROVED", at="2026-12-01T10:00:00Z"):
    return {"user": user, "state": state, "commit_id": head, "submitted_at": at}


def merging(head=HEAD, **over):
    return facts(poller={"merge_requests": {KEY: {"head_sha": head, "by": "alice", "provider": "p"}}}, **over)


def test_merge_request_needs_head_approval_and_green_checks():
    old = merging("b" * 40, reviews=[approval(BOT)])
    [item] = planned.plan(KEY, old)
    assert "data" not in item and "older head" in item["detail"]
    [item] = planned.plan(KEY, merging(reviews=[approval(BOT, head="b" * 40), approval({"id": 5, "login": "zed"})]))
    assert "data" not in item and "isn't approved" in item["detail"]
    undone = [approval(BOT), approval(BOT, state="CHANGES_REQUESTED", at="2026-12-01T11:00:00Z")]
    assert "isn't approved" in planned.plan(KEY, merging(reviews=undone))[0]["detail"]
    [item] = planned.plan(KEY, merging(reviews=[approval(BOT)], checks={"lint": "success", "test": "failure"}))
    assert "data" not in item and item["detail"] == "waiting: test is failure"
    [item] = planned.plan(KEY, merging(reviews=[approval(BOT)], checks={"lint": "success"}))
    assert "test is not reported" in item["detail"]


def test_running_check_queues_when_green():
    [item] = planned.plan(KEY, merging(reviews=[approval(BOT)], checks={"lint": "success", "test": None}))
    assert item["detail"] == "waiting: queues when green; test is still running" and planned.is_note(item) and "data" not in item


def test_a_failed_check_is_not_queues_when_green():
    [item] = planned.plan(KEY, merging(reviews=[approval(BOT)], checks={"lint": None, "test": "failure"}))
    assert item["detail"] == "waiting: lint is still running, test is failure"


def test_string_keys_from_json_still_work():
    board = {"covers": "c", "fit": "existing", "items": [5]}
    f = facts(backlog=[5], linked_on_issue={"5": False}, answer={"triage": triage(board=board), "spec": []})
    assert actions(f) == ["board link"]
    assert actions({**f, "linked_on_issue": {"5": True}}) == []


def test_ready_merge_request_plans_queue():
    for who in (BOT, {"id": 9, "login": "Bob"}):
        [item] = planned.plan(KEY, merging(reviews=[approval(who)]))
        assert item["action"] == "queue merge" and item["data"] == {"repo": "server", "pr": 7, "head_sha": HEAD}


def test_bump_entry_plans_an_approval_only_when_approvable():
    ready = facts(author="dependabot[bot]", entry={"bump": {"approve": True, "why": []}})
    assert actions(ready) == ["approve bump"]
    assert planned.plan(KEY, ready)[0]["text"] == planned.bump_text(ready["pull"], ready["entry"]["bump"])
    assert actions(facts(entry={"bump": {"approve": False, "why": ["CI red"]}})) == []
    assert actions({**ready, "reviews": [approval(BOT)]}) == []


def test_no_triage_plans_nothing():
    for answer in ({"spec": []}, None):
        f = merging(reviews=[approval(BOT)], hardware=NEEDED, answer=answer, backlog=[3], linked_on_issue={3: False})
        f["answer"] = answer
        assert actions(f) == ["queue merge"]


def test_muted_plans_nothing():
    f = merging(reviews=[approval(BOT)])
    f["poller"]["muted"] = [KEY]
    assert planned.plan(KEY, f) == []


def test_backport_rules():
    answer = {"triage": triage(bugfix=True)}
    ready = {"verdict": "ready-to-merge", "backport_applies": True}
    assert planned.backport(ready, answer)
    assert planned.backport({"verdict": "ready to merge", "backport_applies": True}, answer)
    assert planned.backport({"verdict": "needs-work", "backport_applies": True, "bump": {"approve": True}}, answer)
    assert not planned.backport({**ready, "backport_applies": None}, answer)
    assert not planned.backport({**ready, "backport_applies": False}, answer)
    assert not planned.backport({**ready, "verdict": "needs-work"}, answer)
    assert not planned.backport(ready, {"triage": triage(bugfix=False)})
    assert not planned.backport(ready, {})


def test_backport_needs_an_approvable_head():
    # server#8750: ready to merge and a bugfix, but its approval is blocked, so the routine left it unmarked
    answer = {"triage": triage(bugfix=True)}
    ready = {"verdict": "ready-to-merge", "backport_applies": True}
    assert not planned.backport({**ready, "blocked": ["it changes files outside providers"]}, answer)
    assert not planned.backport({**ready, "blocked": [planned.NOT_HERE, "it changes files outside providers"]}, answer)
    assert planned.backport({**ready, "blocked": [planned.NOT_HERE]}, answer)
    assert planned.backport({**ready, "blocked": []}, answer)
    assert planned.backport({"verdict": "needs-work", "backport_applies": True, "blocked": [planned.NOT_HERE, "CI red"], "bump": {"approve": True}}, answer)


def test_not_here_is_acts():
    import review_act
    assert planned.NOT_HERE == review_act.NOT_HERE


def test_ticks_only_met_rows_on_merged():
    spec = [{"requirement": "A", "status": "met", "evidence": ""}, {"requirement": "B", "status": "partly-met", "evidence": ""}]
    merged, open_pr = {"merged_at": "2026-12-01T00:00:00Z"}, {"merged_at": None}
    bodies = {5: "- [ ] A\n- [ ] B", 6: "* [ ] A"}
    assert planned.ticks(KEY, merged, {"spec": spec}, [5, 6], bodies) == [{"key": KEY, "action": "board tick", "issue": 5, "items": ["A"]},
                                                                          {"key": KEY, "action": "board tick", "issue": 6, "items": ["A"]}]
    assert planned.ticks(KEY, open_pr, {"spec": spec}, [5], bodies) == []
    assert planned.ticks(KEY, merged, {"spec": spec[1:]}, [5], bodies) == []
    assert planned.ticks(KEY, merged, None, [5], bodies) == []


def test_ticks_only_unticked_lines_of_each_issue():
    spec = [{"requirement": r, "status": "met", "evidence": ""} for r in ("Plays", "Stops", "Pauses")]
    merged = {"merged_at": "2026-12-01T00:00:00Z"}
    bodies = {5: "**Problem.** x\n\n- [ ] Plays\r\n- [x] Stops\n- [ ] Seeks", 6: "- [ ] Pauses  \n- [ ] Other", 7: "- [X] Plays"}
    assert planned.ticks(KEY, merged, {"spec": spec}, [5, 6, 7, 8], bodies) == [{"key": KEY, "action": "board tick", "issue": 5, "items": ["Plays"]},
                                                                                {"key": KEY, "action": "board tick", "issue": 6, "items": ["Pauses"]}]


def test_if_undone_lists_what_plan_would_do_were_its_own_sign_of_being_done_not_there():
    asked = facts(hardware=NEEDED, comments=[say("Bot-MArley", planned.ask_text(facts()["pull"], "x"), 344840164)])
    assert actions(asked) == [] and planned.if_undone(KEY, asked) == ["ask hardware"]
    drafted = facts(body="Not tested on a real BluOS device.", hardware=NEEDED, answer={"triage": triage(author_says_untested=True), "spec": []},
                    timeline=[{"event": "convert_to_draft", "actor": {"id": 344840164}}])
    drafted["pull"]["draft"] = True
    assert actions(drafted) == [] and planned.if_undone(KEY, drafted) == ["draft"]
    linked = facts(answer={"triage": triage(board={"covers": "Adds it."}), "spec": []}, backlog=[5], linked_on_issue={5: True})
    assert actions(linked) == [] and planned.if_undone(KEY, linked) == ["board link"]
    approved = facts(author="dependabot[bot]", entry={"bump": {"approve": True, "why": []}},
                     reviews=[{"user": BOT, "state": "APPROVED", "commit_id": HEAD, "submitted_at": "2026-12-05T09:00:00Z"}])
    assert actions(approved) == [] and planned.if_undone(KEY, approved) == ["approve bump"]


def test_if_undone_is_no_wider_than_each_actions_own_sign():
    assert planned.if_undone(KEY, facts(hardware={"needed": True, "ok": True})) == []
    # asked before, and the author has since said it wasn't tested: undone, the shadow would draft rather than ask, so a routine ask isn't agreement
    asked = facts(body="Not tested on a real BluOS device.", hardware=NEEDED, answer={"triage": triage(author_says_untested=True), "spec": []},
                  comments=[say("Bot-MArley", planned.ask_text(facts()["pull"], "x"), 344840164)])
    assert actions(asked) == ["draft"] and planned.if_undone(KEY, asked) == ["draft"]
    assert planned.if_undone(KEY, facts(poller={"muted": [KEY]}, hardware=NEEDED)) == []


NOW = datetime(2026, 12, 7, 10, 0, tzinfo=timezone.utc)
UNTESTED = {"triage": triage(author_says_untested=True), "spec": []}
DRAFT = {"title": "T", "body": "B", "labels": ["feature"]}
OFFERED = [say("Bot-MArley", "belongs on the board", 344840164)]


def ledger_of(*records):
    """facts["done"] holding these (action, target, outcome) records, each made `tries` times."""
    ledger = {}
    for action, target, outcome, *tries in records:
        for _ in range(tries[0] if tries else 1):
            action_ledger.record(ledger, KEY, {"action": action}, target, HEAD, outcome, NOW, why="RuntimeError")
    return action_ledger.of_key(ledger, KEY)


SETTLED_CASES = [
    ("ask hardware", "", "posted", facts(hardware=NEEDED)),
    ("draft", "", "posted", facts(body="Not tested on a real BluOS device.", hardware=NEEDED, answer=UNTESTED)),
    ("board link", "5", "dispatched", facts(backlog=[5], linked_on_issue={5: False}, answer={"triage": triage(board={"covers": "c"}), "spec": []})),
    ("board offer", "", "posted", facts(answer={"triage": triage(board={"fit": "new"}), "spec": []})),
    ("board create", "2", "dispatched", facts(answer={"triage": triage(board={"fit": "new", "draft": DRAFT}), "spec": []}, comments=OFFERED,
                                              poller={"board_requests": {KEY: {"by": "bob", "kind": "issue", "id": 2, "time": "t"}}})),
    ("approve bump", HEAD, "posted", facts(author="dependabot[bot]", entry={"bump": {"approve": True, "why": []}})),
    ("queue merge", HEAD, "dispatched", merging(reviews=[approval(BOT)])),
]


def test_settled_actions_are_not_planned():
    for action, target, outcome, f in SETTLED_CASES:
        assert actions(f) == [action], action
        assert actions({**f, "done": ledger_of((action, target, outcome))}) == [], action
        assert actions({**f, "done": ledger_of((action, "other", outcome))}) == [action], action
        assert actions({**f, "done": ledger_of((action, target, "failed"))}) == [action], action


def test_spent_tries_become_a_note():
    for action, target, _, f in SETTLED_CASES:
        [item] = planned.plan(KEY, {**f, "done": ledger_of((action, target, "failed", action_ledger.MAX_TRIES))})
        assert planned.is_note(item) and item["action"] == action, action
        assert item["detail"] == f"question: gave up after {action_ledger.MAX_TRIES} failed tries (RuntimeError)"


def run(title, conclusion, status="completed", at=NOW + timedelta(minutes=1)):
    return {"display_title": title, "status": status, "conclusion": conclusion, "created_at": at.isoformat().replace("+00:00", "Z"),
            "html_url": "https://github.com/music-assistant/pr-triage/actions/runs/9"}


def test_queue_run_for_head_ends_queueing():
    ready = merging(reviews=[approval(BOT)])
    title = f"Queue {KEY} {HEAD}"
    assert actions({**ready, "queue_runs": [run(title, "success")]}) == []
    assert actions({**ready, "queue_runs": [run(title, None, status="in_progress")]}) == []
    [item] = planned.plan(KEY, {**ready, "queue_runs": [run(title, "failure")]})
    assert planned.is_note(item) and item["action"] == "queue merge"
    assert "needs a maintainer to queue" in item["detail"] and "actions/runs/9" in item["detail"]
    assert actions({**ready, "queue_runs": [run(f"Queue {KEY} {'b' * 40}", "failure")]}) == ["queue merge"]
    assert actions({**ready, "queue_runs": [run(title, "success"), run(title, "failure")]}) == []  # the newest run counts


def test_failed_board_run_is_a_note():
    linked = {**SETTLED_CASES[2][3], "done": ledger_of(("board link", "5", "dispatched"))}
    [item] = planned.plan(KEY, {**linked, "board_runs": [run(f"Board link {KEY}", "failure")]})
    assert planned.is_note(item) and item["action"] == "board link"
    assert item["detail"] == "question: the Board link run for backlog#5 failed (https://github.com/music-assistant/pr-triage/actions/runs/9)"
    assert planned.plan(KEY, {**linked, "board_runs": [run(f"Board link {KEY}", "success")]}) == []
    assert planned.plan(KEY, {**linked, "board_runs": [run(f"Board link {KEY}", "failure", at=NOW - timedelta(minutes=1))]}) == []
    assert planned.plan(KEY, {**linked, "board_runs": [run("Board link server#8", "failure")]}) == []
    assert planned.plan(KEY, {**linked, "board_runs": [run(f"Board create {KEY}", "failure")]}) == []


BUMP_PULL = {"user": {"login": "dependabot[bot]"}, "title": "Bump aiohttp from 3.9.1 to 3.9.2"}


def test_bump_waits_for_ci_then_plans():
    for why in (["CI isn't green"], ["CI can't be read"]):
        f = facts(author="dependabot[bot]", entry={"bump": {"approve": False, "why": why}})
        for green in (None, False):
            [item] = planned.plan(KEY, {**f, "bump_green": green})
            assert planned.is_note(item) and item["action"] == "approve bump" and item["detail"].startswith("waiting:")
        [item] = planned.plan(KEY, {**f, "bump_green": True})
        assert item["action"] == "approve bump" and not planned.is_note(item) and item["text"] == planned.bump_text(f["pull"], f["entry"]["bump"])
        assert actions({**f, "bump_green": True, "reviews": [approval(BOT)]}) == []


def test_bump_with_other_reasons_plans_nothing():
    for why in (["CI isn't green", "aiohttp is a major bump: a human decides"], ["the judge said nothing about release notes"]):
        f = facts(author="dependabot[bot]", entry={"bump": {"approve": False, "why": why}})
        assert planned.plan(KEY, {**f, "bump_green": True}) == []
        assert planned.plan(KEY, f) == []


def test_bump_text_names_in_code_spans():
    text = planned.bump_text({**BUMP_PULL, "title": "Bump @vitejs/plugin-vue from 5.0.1 to 5.0.2"}, {"kinds": {"@vitejs/plugin-vue": "patch"}})
    assert "`@vitejs/plugin-vue`" in text and text.count("@") == 1
    assert text == planned.BUMP_APPROVED.format(what="a patch update of `@vitejs/plugin-vue`")
    assert planned.BUMP_APPROVED == ("Looks good to me :raised_hands: Approved: {what}, CI is green, and the lockfile changes only what the bump brings in, "
                                     "from the official registries or, for our own packages, our own releases.")
    assert planned.bump_text({**BUMP_PULL, "title": "Update dependency foo to v1.2.4"}, {"kinds": {"foo": "patch"}}) == planned.BUMP_APPROVED.format(
        what="a patch update of `foo`")
    assert planned.bump_text(BUMP_PULL, {"kinds": {"a": "patch", "b": "minor", "c": "patch"}}) == planned.BUMP_APPROVED.format(
        what="a patch update of `a` and `c` and a minor update of `b`")


def test_bump_text_without_kinds_reads_the_title():
    # an entry saved before bump_of stored the kinds
    assert planned.bump_text({**BUMP_PULL, "title": "Bump a from 1.0.0 to 1.1.0 and b from 2.0.0 to 2.0.1"}, {}) == planned.BUMP_APPROVED.format(
        what="a minor update of `a` and a patch update of `b`")
    assert planned.bump_text({**BUMP_PULL, "title": "⬆️ Update music-assistant-models to 1.1.260"}, {"approve": True}) == planned.BUMP_APPROVED.format(
        what="an update of our own package `music-assistant-models`")
    assert planned.bump_text({**BUMP_PULL, "title": "Update dependency foo to v1.2.4"}, {}) == planned.BUMP_APPROVED.format(what="an update of `foo`")


def test_board_create_settled_by_request_id():
    action, target, outcome, f = SETTLED_CASES[4]
    done = ledger_of((action, target, outcome))
    assert actions({**f, "done": done}) == []
    again = {**f, "done": done, "poller": {"board_requests": {KEY: {"by": "bob", "kind": "issue", "id": 3, "time": "t"}}}}
    assert actions(again) == ["board create"]


# ---- merge on request in frontend and models (rulings U4, U10, U12) ----

def merging_on(repo, head=HEAD, **over):
    key = f"{repo}#7"
    f = facts(repo=repo, poller={"merge_requests": {key: {"head_sha": head, "by": "alice", "provider": None}}}, **over)
    f["pull"]["base"]["ref"] = "main"
    return key, f


FRONTEND_GREEN = {"Lint": "success", "Test and Lint": "success", "Verify": "success", "Build": None}


def test_team_merge_request_on_approved_frontend_pr_is_merged():
    key, f = merging_on("frontend", reviews=[approval({"id": 9, "login": "Bob"})], checks=FRONTEND_GREEN)
    [item] = planned.plan(key, f)
    assert item["action"] == "queue merge" and not planned.is_note(item)
    assert item["data"] == {"repo": "frontend", "pr": 7, "head_sha": HEAD} and item["detail"] == "approved, and its checks are green"


def test_frontend_merge_waits_for_its_required_checks():
    key, f = merging_on("frontend", reviews=[approval(BOT)], checks={"Test and Lint": None, "Lint": "failure"})
    [item] = planned.plan(key, f)
    assert planned.is_note(item) and item["detail"] == "waiting: merges when green; Test and Lint is still running, Verify is not reported"
    key, f = merging_on("frontend", reviews=[approval(BOT)], checks={"Test and Lint": "failure", "Verify": "success"})
    assert planned.plan(key, f)[0]["detail"] == "waiting: Test and Lint is failure"


def test_merge_request_on_unapproved_frontend_head_refused():
    key, f = merging_on("frontend", reviews=[approval(BOT, head="b" * 40)], checks=FRONTEND_GREEN)
    [item] = planned.plan(key, f)
    assert planned.is_note(item) and item["detail"] == "waiting: the head isn't approved by Bot-MArley or a maintainer yet"


def test_models_merge_waits_for_every_check():
    running = {"lint": "success", "test (3.13)": "success", "test (3.14)": None, "Verify": "skipped"}
    key, f = merging_on("models", reviews=[approval(BOT)], checks=running)
    [item] = planned.plan(key, f)
    assert planned.is_note(item) and item["detail"] == "waiting: merges when green; CI is still running"
    key, f = merging_on("models", reviews=[approval(BOT)], checks={})
    [item] = planned.plan(key, f)
    assert planned.is_note(item) and item["detail"] == "waiting: CI is not reported"
    # A check's name is the PR's to choose there: the note never quotes it
    key, f = merging_on("models", reviews=[approval(BOT)], checks={"[x](y)": "timed_out", "test (3.13)": None})
    assert planned.plan(key, f)[0]["detail"] == "waiting: CI is timed_out"
    key, f = merging_on("models", reviews=[approval(BOT)], checks={**running, "test (3.14)": "neutral"})
    [item] = planned.plan(key, f)
    assert item["action"] == "queue merge" and item["data"] == {"repo": "models", "pr": 7, "head_sha": HEAD}


def test_a_failed_frontend_merge_run_needs_a_maintainer_to_merge():
    key, f = merging_on("frontend", reviews=[approval(BOT)], checks=FRONTEND_GREEN)
    [item] = planned.plan(key, {**f, "queue_runs": [run(f"Queue {key} {HEAD}", "failure")]})
    assert planned.is_note(item) and item["detail"].startswith("question: needs a maintainer to merge, since its Queue run failed (")
    assert actions({**f, "queue_runs": [run(f"Queue server#7 {HEAD}", "failure")]}, key) == ["queue merge"]


def test_the_required_checks():
    assert planned.checks_off is pr.checks_off
    assert pr.REQUIRED_CHECKS == {"server": ("lint", "test"), "frontend": ("Test and Lint", "Verify")}


def test_a_team_members_open_change_request_stops_a_merge_on_request():
    approved = approval({"id": 9, "login": "Bob"})
    asked = approval({"id": 10, "login": "Dave"}, state="CHANGES_REQUESTED", at="2026-12-01T11:00:00Z")
    key, f = merging_on("models", reviews=[approved, asked], checks={"lint": "success"})
    [item] = planned.plan(key, f)
    assert planned.is_note(item) and item["detail"] == "waiting: a maintainer's change request is still open"
    then = approval({"id": 10, "login": "Dave"}, at="2026-12-01T12:00:00Z")
    key, f = merging_on("models", reviews=[approved, asked, then], checks={"lint": "success"})
    assert actions(f, key) == ["queue merge"]
    # Someone outside the Team requesting changes doesn't stop it
    stranger = approval({"id": 11, "login": "zed"}, state="CHANGES_REQUESTED", at="2026-12-01T13:00:00Z")
    key, f = merging_on("models", reviews=[approved, stranger], checks={"lint": "success"})
    assert actions(f, key) == ["queue merge"]


def test_a_change_request_leaves_a_server_merge_request_as_it_was():
    # Ruling U4: server is unchanged, and GitHub's branch protection holds its merge
    asked = approval({"id": 10, "login": "Dave"}, state="CHANGES_REQUESTED", at="2026-12-01T11:00:00Z")
    [item] = planned.plan(KEY, merging(reviews=[approval({"id": 9, "login": "Bob"}), asked]))
    assert item["action"] == "queue merge" and item["data"] == {"repo": "server", "pr": 7, "head_sha": HEAD}


def test_a_check_name_with_any_run_that_isnt_green_isnt_green():
    runs = [{"name": "test", "conclusion": "failure"}, {"name": "test", "conclusion": "success"}, {"name": "lint", "conclusion": "success"},
            {"name": "lint", "conclusion": None}, {"name": "Verify", "conclusion": "skipped"}, {"name": "Verify", "conclusion": "success"}]
    assert pr.checks_of(runs) == {"test": "failure", "lint": None, "Verify": "success"}
    assert pr.checks_of(list(reversed(runs)))["test"] == "failure" and pr.checks_of(list(reversed(runs)))["lint"] is None


# --- what rests on the judge's entry waits for the refresh after newer talk ----------

JUDGED_AT = "2026-12-05T10:00:00+00:00"
BEFORE, AFTER = "2026-12-05T09:00:00+00:00", "2026-12-05T11:00:00+00:00"


def at(item, when, field="created_at"):
    return {**item, field: when}


def talk(f, review_comments=()):
    """The facts with the judge's entry timed JUDGED_AT, and the review comments read."""
    return {**f, "entry": {**f["entry"], "time": JUDGED_AT}, "review_comments": list(review_comments)}


def held_for(f):
    return [(i["action"], i["detail"]) for i in planned.after_talk(planned.plan(KEY, f), f)]


def test_an_author_who_confirms_and_marks_ready_after_the_bots_draft_isnt_asked_that_hour():
    bot = {"login": "Bot-MArley", "id": 344840164}
    f = talk(facts(body="Not tested on a real BluOS device.", hardware=NEEDED, answer={"triage": triage(author_says_untested=True), "spec": []},
                   timeline=[at({"event": "convert_to_draft", "actor": bot}, BEFORE), at({"event": "ready_for_review", "actor": {"login": "zed"}}, AFTER)],
                   comments=[at(say("Bot-MArley", planned.draft_text(facts()["pull"], "BluOS player"), 344840164), BEFORE),
                             at(say("zed", "Tested it on my BluOS player now."), AFTER)]))
    assert actions(f) == ["ask hardware"]  # the judge's entry still says untested
    assert held_for(f) == [("ask hardware", planned.AFTER_TALK)]
    assert all(planned.is_note(i) for i in planned.after_talk(planned.plan(KEY, f), f))


def test_talk_after_the_review_read_the_conversation_holds_the_ask_though_the_entry_was_saved_later():
    f = talk(facts(hardware=NEEDED, answer={"triage": triage(), "spec": []}, comments=[at(say("zed", "Tested on my Nest Mini."), BEFORE)]))
    assert not any(planned.is_note(i) for i in planned.after_talk(planned.plan(KEY, f), f))
    read_earlier = {**f, "entry": {**f["entry"], "talk_at": "2026-12-05T08:00:00Z"}}
    assert held_for(read_earlier) == [("ask hardware", planned.AFTER_TALK)]


def test_a_maintainers_hold_after_the_entry_stops_the_ask_and_the_offer():
    f = talk(facts(hardware=NEEDED, answer={"triage": triage(board={"fit": "new"}), "spec": []},
                   comments=[at(say("alice", "Please hold this until the release."), AFTER)]))
    assert actions(f) == ["ask hardware", "board offer"]
    assert held_for(f) == [("ask hardware", planned.AFTER_TALK), ("board offer", planned.AFTER_TALK)]


def test_with_no_person_talking_since_the_entry_it_acts_as_before():
    bot = {"login": "Bot-MArley", "id": 344840164}
    f = talk(facts(hardware=NEEDED, answer={"triage": triage(board={"fit": "new"}), "spec": []},
                   comments=[at(say("alice", "Looks fine."), BEFORE), at(say("Bot-MArley", "Thanks!", 344840164), AFTER),
                             at(say("github-actions[bot]", "Deployed."), AFTER)],
                   reviews=[at(say("copilot-pull-request-reviewer[bot]", "Review."), AFTER, "submitted_at")],
                   timeline=[at({"event": "convert_to_draft", "actor": bot}, AFTER), at({"event": "labeled", "actor": {"login": "alice"}}, AFTER)]),
             review_comments=[at(say("zed", "Done."), BEFORE)])
    items = planned.plan(KEY, f)
    assert planned.after_talk(items, f) == items and [i["action"] for i in items] == ["ask hardware", "board offer"]


def test_a_bot_user_without_the_bot_suffix_is_no_talk():
    copilot = {"login": "Copilot", "id": 175728472, "type": "Bot"}
    f = talk(facts(hardware=NEEDED, answer={"triage": triage(), "spec": []},
                   reviews=[at({"user": copilot, "body": "Review."}, AFTER, "submitted_at")]),
             review_comments=[at({"user": copilot, "body": "Nit."}, AFTER)])
    items = planned.plan(KEY, f)
    assert planned.after_talk(items, f) == items and [i["action"] for i in items] == ["ask hardware"]


def test_a_review_a_diff_comment_or_a_move_to_draft_after_the_entry_is_newer_talk():
    bump = facts(author="dependabot[bot]", entry={"bump": {"approve": True, "why": []}})
    assert held_for(talk({**bump, "reviews": [at(say("alice", "Wait for 2.0."), AFTER, "submitted_at")]})) == [("approve bump", planned.AFTER_TALK)]
    assert held_for(talk(bump, [at(say("alice", "Why this pin?"), AFTER)])) == [("approve bump", planned.AFTER_TALK)]
    moved = talk({**bump, "timeline": [at({"event": "convert_to_draft", "actor": {"login": "alice"}}, AFTER)]})
    assert held_for(moved) == [("approve bump", planned.AFTER_TALK)]


def test_talk_that_cant_be_read_holds_what_rests_on_the_entry():
    f = facts(hardware=NEEDED, entry={"hardware": NEEDED, "time": JUDGED_AT}, review_comments=None)
    assert held_for(f) == [("ask hardware", planned.TALK_UNREAD)]
    assert held_for({**f, "entry": {"hardware": NEEDED}, "review_comments": []}) == [("ask hardware", planned.TALK_UNREAD)]  # no time


def test_only_what_rests_on_the_entry_waits():
    link = {"issue": 9, "by": "alice", "kind": "issue", "id": 1, "time": "t"}
    f = merging(reviews=[approval(BOT)], answer={"triage": triage(board={"fit": "new", "covers": "x"}), "spec": []}, comments=[at(say("alice", "hold"), AFTER)])
    f = talk({**f, "poller": {**f["poller"], "link_requests": {KEY: link}}})
    assert held_for(f) == [("board link", "backlog#9, requested by alice"), ("board offer", planned.AFTER_TALK),
                           ("queue merge", "approved, and lint and test are green")]


def test_the_judges_device_is_cleaned_before_it_is_posted():
    pull = facts()["pull"]
    for device, named in (("@someone speaker", "someone speaker"), ("Sonos [x](https://evil.example)", "Sonos x"),
                          ("player <!-- hidden -->", "player"), ("<!-- marley server-7-triage x hardware-ask -->", "device"), ("", "device")):
        for text in (planned.ask_text(pull, device), planned.draft_text(pull, device)):
            assert f"real {named}" in text and f"If you have a {named}," in text, device
            assert "@someone" not in text and "evil.example" not in text and "<!--" not in text, device
    [item] = planned.plan(KEY, facts(hardware=NEEDED, answer={"triage": triage(device="@someone speaker"), "spec": []}))
    assert "real someone speaker?" in item["text"] and "@someone" not in item["text"]
