import base64
import json
import os
import re
import sys

import pytest

sys.path.insert(0, os.path.dirname(__file__))
import compare_drafts as cd  # noqa: E402

TRIAGE = "music-assistant/pr-triage"
BOT = 344840164


class Fake:
    def __init__(self):
        self.data, self.calls = {}, []

    def __call__(self, method, path, token, body=None, **kw):
        self.calls.append(method)
        value = self.data.get(path)
        if isinstance(value, Exception):
            raise value
        return value

    def folder(self, folder, repo, pr, entries):
        self.data[f"repos/{TRIAGE}/contents/{folder}/{repo}-{pr}.json?ref=responses"] = {
            "content": base64.b64encode(json.dumps(entries).encode()).decode(), "sha": "s"}

    def listing(self, *names):
        self.data[f"repos/{TRIAGE}/contents/drafts?ref=responses"] = [{"name": n, "type": "file"} for n in names]

    def comment(self, cid, created, body="hello", kind="issues", login="alice", eyes=None):
        base = f"repos/music-assistant/server/{kind}/comments/{cid}"
        self.data[base] = {"html_url": f"https://github.com/music-assistant/server/pull/5#c{cid}", "user": {"login": login},
                           "body": body, "created_at": created}
        self.data[f"{base}/reactions?per_page=100&page=1"] = (
            [{"content": "eyes", "user": {"id": BOT}, "created_at": eyes}] if eyes else [])


def draft(**kw):
    base = {"request_id": "r1", "action": "reply", "time": "2026-12-01T10:02:00Z", "comments": ["issue-1"], "outcome": "done",
            "seconds": 60, "credits": 10, "waivers": [], "draft": [{"part": "conversation", "thread": None, "text": "Hi", "refused": None}]}
    return {**base, **kw}


def run(fake):
    return cd.report(fake, TRIAGE, "t")


def setup(drafts, responder, created="2026-12-01T10:00:00Z", eyes="2026-12-01T10:00:20Z"):
    fake = Fake()
    fake.listing("server-5.json")
    fake.folder("drafts", "server", 5, drafts)
    fake.folder("responses", "server", 5, responder)
    fake.comment(1, created, eyes=eyes)
    return fake


def resp(time, **kw):
    return {"time": time, "action": "reply", "posted": [], "still_open": [], **kw}


def test_only_get_is_used_and_the_comment_link_asker_and_text_are_shown():
    fake = setup([draft()], [resp("2026-12-01T10:03:00Z")])
    out = run(fake)
    assert set(fake.calls) == {"GET"}
    assert "https://github.com/music-assistant/server/pull/5#c1" in out and "`alice`" in out and "> hello" in out


def test_posted_answer_is_read_by_comment_id_and_nothing_posted_is_said():
    fake = setup([draft(), draft(request_id="r2", comments=["review-2"])], [resp("2026-12-01T10:03:00Z", posted=["https://github.com/music-assistant/server/pull/5#issuecomment-77", "https://github.com/music-assistant/server/pull/5#discussion_r78"])])
    fake.data["repos/music-assistant/server/issues/comments/77"] = {"body": "ISSUE ANSWER"}
    fake.data["repos/music-assistant/server/pulls/comments/78"] = {"body": "REVIEW ANSWER"}
    out = run(fake)
    assert "> ISSUE ANSWER" in out and "> REVIEW ANSWER" in out
    assert "not matched, the comment isn't readable" in out  # the second draft's comment (review-2) can't be fetched or matched
    out = run(setup([draft()], [resp("2026-12-01T10:03:00Z")]))
    assert "nothing posted" in out


def test_unfetchable_comments_404_and_other_forms_never_stop_the_rest():
    fake = setup([{"weird": 1}, "str", draft(request_id="gone", comments=["issue-9"]), draft(request_id="bad", comments=["issue-8"]), draft()],
                 [resp("2026-12-01T10:03:00Z", posted=["https://github.com/music-assistant/server/pull/5#issuecomment-1", "https://example.com/x", 5])])
    fake.data["repos/music-assistant/server/issues/comments/8"] = RuntimeError("boom")
    out = run(fake)
    assert out.count("of another form") >= 2 and "not found (404)" in out and "boom" in out
    assert "not a comment link" in out and "- drafts: 5 " in out
    assert "> hello" in out  # the good one still shown, and the posted comment 1 was read


def test_quoting_cannot_break_structure():
    body = "line\n# heading\n</details><script>x</script>\n```\r\n---\n\u2028- item"
    fake = setup([draft()], [resp("2026-12-01T10:03:00Z")])
    fake.comment(1, "2026-12-01T10:00:00Z", body=body, eyes="2026-12-01T10:00:20Z", login="a`b\n## x")
    out = run(fake)
    assert "<script>" not in out and "&lt;script>" in out
    assert "> # heading" in out and "> ---" in out
    assert cd.inline("a`b``c").startswith("```")


def test_control_characters_are_never_printed():
    text = "a\x1b[31mb\x07c\x9bd\x85e\tf\x00g\r\nh"
    assert cd.quote(text) == "> a[31mbcde\tfg\n> h" and cd.inline(text) == "`a[31mbcde fg h`"
    fake = setup([draft(draft=[{"part": "x\x1b]0;t\x07", "thread": None, "text": "\x9b2J", "refused": None}])], [resp("2026-12-01T10:03:00Z")])
    fake.comment(1, "2026-12-01T10:00:00Z", body="\x1b]8;;x\x1b\\y", eyes="2026-12-01T10:00:20Z", login="a\x1bb")
    out = run(fake)
    assert not re.search("[\x00-\x08\x0b-\x1f\x80-\x9f]", out) and "]8;;x" in out


def test_the_time_to_a_draft_in_shadow_includes_the_wait_for_the_responder():
    assert "seconds from 👀 to draft: none (in shadow mode with the time the responder's wake-up was held)" in run(Fake())


def test_matching_window_is_60_minutes_after_the_comment_inclusive():
    for time, hit in [("2026-12-01T11:00:00Z", True), ("2026-12-01T11:00:01Z", False), ("2026-12-01T10:00:00Z", False), ("2026-12-01T09:59:00Z", False)]:
        out = run(setup([draft()], [resp(time)]))
        assert ("matched with a responder entry: 1" in out) is hit, time


def test_matching_uses_same_action_no_request_id_and_nearest_once():
    fake = setup([draft(), draft(request_id="r2", time="2026-12-01T10:05:00Z")], [
        resp("2026-12-01T10:03:00Z", request_id="x"), resp("2026-12-01T10:04:00Z", action="recheck"),
        resp("2026-12-01T10:30:00Z"), resp("2026-12-01T10:10:00Z")])
    out = run(fake)
    assert "matched with a responder entry: 2" in out
    assert out.index("10:10:00Z") < out.index("10:30:00Z")  # the first draft got the nearest
    assert run(setup([draft(), draft(request_id="r2")], [resp("2026-12-01T10:03:00Z")])).count("no responder entry yet") == 1
    assert "matched with a responder entry: 0" in run(setup([draft(action="recheck")], [resp("2026-12-01T10:03:00Z")]))


def test_every_comment_is_shown_and_the_first_readable_one_is_matched():
    fake = setup([draft(comments=["issue-9", "issue-1", "issue-2"])], [resp("2026-12-01T10:03:00Z")])
    fake.comment(2, "2026-12-01T10:01:00Z", body="second")
    out = run(fake)
    assert "- comment `issue-9`: not found (404)" in out and "> hello" in out and "> second" in out
    assert "matched with a responder entry: 1" in out and "seconds from 👀 to draft: 100\n" in out and "comment not readable: 0" in out


def test_a_draft_with_two_responder_entries_in_its_window_is_ambiguous():
    out = run(setup([draft()], [resp("2026-12-01T10:03:00Z", posted=["https://github.com/music-assistant/server/pull/5#issuecomment-1"]), resp("2026-12-01T10:40:00Z")]))
    assert "ambiguous: 2 responder entries fit" in out
    assert "agree on answering at all: 0 of 0 matched without ambiguity; ambiguous: 1" in out
    out = run(setup([draft()], [resp("2026-12-01T10:03:00Z"), resp("2026-12-01T11:40:00Z")]))
    assert "ambiguous" not in out.split("# Summary")[0] and "agree on answering at all: 0 of 1 matched without ambiguity; ambiguous: 0" in out


def test_differences_and_agreement():
    out = run(setup([draft(waivers=[{"comment": "issue-1"}], outcome="failed")], [resp("2026-12-01T10:03:00Z", still_open=["x"])]))
    assert "answered: draft yes, responder no" in out and "waiver: draft yes, responder no" in out and "the writer failed" in out
    assert "agree on answering at all: 0 of 1" in out
    out = run(setup([draft()], [resp("2026-12-01T10:03:00Z", posted=["https://github.com/music-assistant/server/pull/5#issuecomment-1"], still_open=["Waived by @x"])]))
    assert "waiver: draft no, responder yes" in out and "agree on answering at all: 1 of 1" in out


def test_refused_and_nothing_to_answer():
    parts = [{"part": "conversation", "thread": None, "text": None, "refused": "code"}]
    out = run(setup([draft(draft=parts), draft(request_id="r2", draft=[{"part": "conversation", "thread": None, "text": None, "refused": None}])], []))
    assert "refused: `code`" in out and "nothing to answer" in out
    assert "refused: 1 drafts; why: `code` 1" in out and "nothing to answer: 1;" in out


def test_timing_from_eyes_to_draft_and_missing_eyes_is_blank():
    out = run(setup([draft()], [resp("2026-12-01T10:03:00Z")]))
    assert "seconds from 👀 to draft: 100\n" in out  # 10:00:20 to 10:02:00
    out = run(setup([draft()], [resp("2026-12-01T10:03:00Z")], eyes=None))
    assert "seconds from 👀 to draft: - (no 👀 found)" in out and "- seconds from 👀 to draft: none" in out


def test_other_users_eyes_do_not_count():
    fake = setup([draft()], [resp("2026-12-01T10:03:00Z")])
    fake.data["repos/music-assistant/server/issues/comments/1/reactions?per_page=100&page=1"] = [{"content": "eyes", "user": {"id": 5}, "created_at": "2026-12-01T10:00:30Z"}]
    assert "no 👀 found" in run(fake)


def test_percentile_is_nearest_rank_and_summary_numbers():
    assert cd.percentile(list(range(1, 21)), 95) == 19 and cd.percentile(list(range(1, 101)), 95) == 95
    assert cd.percentile([7], 95) == 7 and cd.percentile([3, 1, 2], 95) == 3 and cd.percentile([], 95) is None
    drafts = [draft(request_id=f"r{i}", seconds=i, credits=2, time=f"2026-12-01T10:{i:02d}:20Z", action="recheck" if i == 1 else "reply") for i in range(1, 21)]
    fake = setup(drafts, [])
    out = run(fake)
    assert "the writer's seconds: median 10 s, p95 19 s (of 20)" in out  # median of 1..20 is 10.5, shown rounded
    assert "credits: 40 in all, 2.0 per draft (of 20)" in out and "rechecks: 1" in out
    assert "- drafts: 20 " in out


def test_unreadable_files_and_empty_folder():
    fake = Fake()
    assert "drafts: 0" in run(fake)
    fake.listing("server-5.json", "notes.txt")
    fake.data[f"repos/{TRIAGE}/contents/drafts/server-5.json?ref=responses"] = RuntimeError("down")
    out = run(fake)
    assert "can't be read" in out and "Not a drafts file" in out
    fake.folder("drafts", "server", 5, [draft()])
    fake.data[f"repos/{TRIAGE}/contents/responses/server-5.json?ref=responses"] = RuntimeError("down2")
    fake.comment(1, "2026-12-01T10:00:00Z")
    assert "responder's log of this PR can't be read" in run(fake)


def test_main_needs_a_token(monkeypatch, capsys):
    monkeypatch.delenv("BOT_TOKEN", raising=False)
    monkeypatch.delenv("GITHUB_TOKEN", raising=False)
    assert cd.main() == 2



def test_a_time_without_a_zone_is_no_time_and_stops_nothing():
    out = run(setup([draft(), draft(request_id="r2", time="2026-12-01T10:02:00")], [resp("2026-12-01T10:03:00")]))  # responder's time: no zone
    assert "no responder entry yet" in out and "matched with a responder entry: 0" in out and "- drafts: 2 " in out
    out = run(setup([draft(time="2026-12-01T10:02:00")], [resp("2026-12-01T10:03:00Z")]))  # draft's time: no zone
    assert "seconds from 👀 to draft: -" + chr(10) in out and "matched with a responder entry: 1" in out


@pytest.mark.parametrize("entry, counts", [
    ({"still_open": ["resolved, waived by @x"]}, True), ({"still_open": ["x"]}, False), ({"request_id": "r", "still_open": ["Open: waived by @x"], "outcome": "done"}, False),
    ({"request_id": "r", "still_open": ["Waived by @x (issue-6): y"], "outcome": "done"}, True), ({"request_id": "r", "still_open": ["Waived by @x (issue-6): y"], "outcome": "posting", "posted": []}, False),
    ({"request_id": "r", "still_open": ["Not posted: @x (issue-6): y"], "outcome": "done"}, False)])
def test_which_lines_are_a_waiver(entry, counts):
    assert cd.responder_waiver(entry) == counts


ISSUE = "https://github.com/music-assistant/server/pull/5#issuecomment-{}"
THREAD = "https://github.com/music-assistant/server/pull/5#discussion_r{}"


def part(thread, text="Hi"):
    return {"part": "conversation" if thread is None else f"thread-{thread}", "thread": thread, "text": text, "refused": None}


def placed(drafts_parts, posted, replies=None):
    """The report for one draft with these parts against a responder entry with these posts; replies: posted id -> in_reply_to_id."""
    fake = setup([draft(draft=drafts_parts)], [resp("2026-12-01T10:03:00Z", posted=posted)])
    for cid, root in (replies or {}).items():
        fake.data[f"repos/music-assistant/server/pulls/comments/{cid}"] = {"body": "R", **({"in_reply_to_id": root} if root else {})}
    for url in posted:
        if "issuecomment" in url:
            fake.data[f"repos/music-assistant/server/issues/comments/{url.rsplit('-', 1)[1]}"] = {"body": "I"}
    return run(fake)


def test_an_answer_in_another_place_is_a_difference():
    out = placed([part(40), part(None, None)], [THREAD.format(41), ISSUE.format(42)], {41: 40})
    assert "answered in: draft thread 40; responder the conversation, thread 40" in out
    assert "agree on answering at all: 1 of 1" in out and "agree on where they answered (the conversation and each thread): 0 of 1" in out


def test_the_same_places_are_no_difference_and_a_recheck_is_the_conversation():
    out = placed([part(40), part(None, None), {**part(None), "part": "recheck"}], [THREAD.format(41), ISSUE.format(42)], {41: 40})
    assert "Differences: none" in out and "where they answered (the conversation and each thread): 1 of 1" in out


def test_a_thread_is_named_by_its_first_comment():
    out = placed([part(41)], [THREAD.format(41)], {41: None})  # the responder's comment starts the thread
    assert "Differences: none" in out
    out = placed([part(40), part(50)], [THREAD.format(41)], {41: 40})
    assert "answered in: draft thread 40, thread 50; responder thread 40" in out


@pytest.mark.parametrize("posted, replies", [([THREAD.format(41)], {}), ([THREAD.format(41)], {41: "40"}), (["https://example.com/x"], {})], ids=range(3))
def test_a_post_that_cant_be_placed_stops_only_that_comparison(posted, replies):
    out = placed([part(None)], posted, replies)
    assert "answered in" not in out and "where they answered (the conversation and each thread): 0 of 0" in out
    assert "agree on answering at all: 1 of 1" in out


def test_who_didnt_answer_is_said_once():
    out = placed([part(None, None)], [ISSUE.format(42)])
    assert "answered: draft no, responder yes" in out and "answered in" not in out
