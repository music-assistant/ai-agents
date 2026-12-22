"""Tests for review_act.py: what the act job of review.yml decides, saves and posts. Run: python -m pytest scripts/test_review_act.py"""

import base64
import copy
import json
import re
import sys
import urllib.error
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import poll_replies as pr  # noqa: E402
import respond_gather  # noqa: E402
import responses  # noqa: E402
import review_act  # noqa: E402
import review_gather  # noqa: E402
import review_judge  # noqa: E402
import propose_memory  # noqa: E402
import review_results  # noqa: E402
import review_save  # noqa: E402
import sandbox_check  # noqa: E402
from fake_github import FakeGitHub, comment  # noqa: E402

TRIAGE = "music-assistant/ai-agents"
KEY = "server#1"
H, NEW, OLD = "a" * 40, "b" * 40, "c" * 40
RID = "server-1-issue-5"
NOTE = pr.WRITER_NOTE
TOKENS = {"bot": "bot", "state": "state"}
BOT = {"login": "Bot-MArley", "id": pr.BOT_ID, "type": "User"}
P = "music_assistant/providers/demo/a.py"
DIFF = f"diff --git a/{P} b/{P}\n--- a/{P}\n+++ b/{P}\n@@ -1,2 +1,4 @@\n one\n+two\n+three\n four\n"
GROK = {"severity": "minor", "file": P, "line": 2, "explanation": "A nit."}
SAGE = {**GROK, "principle": "Keep it simple.", "citation_url": "https://music-assistant.github.io/ai-agents/simple.md"}
CLAUDE = {"findings": [{**GROK, "fix": None}], "earlier": [], "blast_radius": [], "unread": [], "summary": "Fine."}
POLLER = f"POST repos/{TRIAGE}/actions/workflows/reply-poller.yml/dispatches"
CHECKS = f"POST repos/{TRIAGE}/actions/workflows/review-checks.yml/dispatches"


class Fake(FakeGitHub):
    """fake_github with what act also needs: gpt-results, and reviews that can be posted."""

    def __init__(self):
        super().__init__()
        self.results = {}  # "results/...json": its value on gpt-results
        self.result_puts = []
        self.memory_runs = []  # the statuses of propose-memory.yml's runs
        self.proposed = []  # (token, inputs) of each dispatch of propose-memory.yml

    def api(self, method, path, token, body=None, accept=None, raw=False, errors="strict"):
        path = re.sub(r"^https://api.github.com/", "", path)
        route, _, query = path.partition("?")
        if route.startswith(f"repos/{TRIAGE}/contents/results/"):
            self.calls.append(f"{method} {path}")
            name = route.split("/contents/", 1)[1]
            if method == "GET":
                assert query == "ref=gpt-results"
                there = self.results.get(name)
                return None if there is None else {"sha": f"sha-{name}", "content": base64.b64encode(json.dumps(there).encode()).decode()}
            assert method == "PUT" and body["branch"] == "gpt-results"
            if body.get("sha") != (f"sha-{name}" if name in self.results else None):
                raise RuntimeError("PUT") from urllib.error.HTTPError(path, 422, "no", {}, None)
            self.results[name] = json.loads(base64.b64decode(body["content"]))
            self.result_puts.append(name)
            return {"content": {"sha": f"sha-{name}"}}
        if route == f"repos/{TRIAGE}/actions/workflows/propose-memory.yml/runs":
            self.calls.append(f"{method} {path}")
            if any(f"{method} {path}".startswith(prefix) for prefix in self.broken):
                raise RuntimeError(f"{method} {path}: broken in the test")
            return {"workflow_runs": [{"status": status} for status in self.memory_runs]}
        if route == f"repos/{TRIAGE}/actions/workflows/propose-memory.yml/dispatches":
            self.calls.append(f"{method} {path}")
            if any(f"{method} {path}".startswith(prefix) for prefix in self.broken):
                raise RuntimeError(f"{method} {path}: broken in the test")
            assert body["ref"] == "main"
            self.proposed.append((token, body["inputs"]))
            return {}
        if method == "POST" and (match := re.fullmatch(rf"repos/{pr.ORG}/([\w-]+)/pulls/(\d+)/reviews", route)):
            self.calls.append(f"{method} {path}")
            if any(f"{method} {path}".startswith(prefix) for prefix in self.broken):
                raise RuntimeError(f"{method} {path}: broken in the test")
            return self.review_posted(match.group(1), int(match.group(2)), body)
        return super().api(method, path, token, body, accept, raw, errors)

    def review_posted(self, repo, number, body):
        self._next_id += 1
        state = {"APPROVE": "APPROVED", "COMMENT": "COMMENTED"}[body["event"]]
        item = {"id": self._next_id, "body": body["body"], "user": dict(BOT), "state": state, "commit_id": body["commit_id"],
                "submitted_at": self.now.isoformat(), "html_url": f"https://github.com/{pr.ORG}/{repo}/pull/{number}#pullrequestreview-{self._next_id}"}
        self.reviews.setdefault(f"{repo}#{number}", []).append(item)
        for c in body.get("comments", []):
            self._next_id += 1
            inline = comment(self._next_id, repo, number, c["body"], kind="review", minutes_ago=0)
            inline.update(user=dict(BOT), path=c["path"], line=c["line"], commit_id=body["commit_id"], original_commit_id=body["commit_id"],
                          pull_request_review_id=item["id"])
            self.add(inline)
        self.posted.append((f"repos/{pr.ORG}/{repo}/pulls/{number}/reviews", body))
        return {"id": item["id"], "html_url": item["html_url"]}


@pytest.fixture
def gh(monkeypatch):
    """server#1 by carol on head H, one provider's file changed, with her `@Bot-MArley review` (issue-5)."""
    monkeypatch.setenv("GITHUB_REPOSITORY", TRIAGE)
    for name, model in (("GPT_MODEL", "grok-x"), ("SAGE_MODEL", "sage-x"), ("REVIEW_MODEL", "opus-x"), ("WRITER_MODEL", "opus-w")):
        monkeypatch.setenv(name, model)
    monkeypatch.delenv("JUDGE_MODEL", raising=False)
    monkeypatch.setattr(respond_gather, "WAITS", (0, 0))
    gh = Fake()
    gh.prs[KEY].update(number=1, title="A title", body="A fix.", user={"login": "carol", "id": 7, "type": "User"}, draft=False,
                       author_association="CONTRIBUTOR", additions=10, deletions=2, mergeable=True,
                       base={"ref": "dev", "repo": {"name": "server"}}, head={"sha": H})
    gh.files[KEY] = [P]
    gh.diffs[KEY] = DIFF
    gh.add(comment(5, "server", 1, "@Bot-MArley review", login="carol", minutes_ago=30))
    for target in (pr, review_results):
        monkeypatch.setattr(target, "api", gh.api)
    monkeypatch.setattr(pr, "notify", gh.take)
    monkeypatch.setattr(pr, "clock", lambda: gh.now)
    monkeypatch.setattr(responses.time, "sleep", lambda seconds: None)
    monkeypatch.setattr(review_results.time, "sleep", lambda seconds: None)
    return gh


def asked(action="review", head=H, cid=5, by="carol", attempt=1, **more):
    request = {"repo": "server", "pr": 1, "action": action, "head_sha": head, "requested_by": by,
               "comments": [{"kind": "issue", "id": cid, "thread": None, "by": by}]}
    return {**request, "request_id": f"server-1-issue-{cid}", "attempt": attempt, "last": False, **more}


def ok(answer):
    return {"status": "ok", "answer": answer, "seconds": 3.0, "credits": 2.0}


RESULTS = {"grok": ok([GROK]), "sage": ok([SAGE]), "claude": ok(CLAUDE)}


JUDGE_REVIEW = "Thanks @carol! A short review."


def judged(rid, results, *decided, review=JUDGE_REVIEW, inline=(), points=(), hardware=None, verdict="almost-ready"):
    """The judge's answer for these leg results: decided is (severity or None for rejected, line, reason) per decision, which share
    the findings' IDs between them."""
    letters = review_judge.letters_of(rid)
    ids = review_judge.finding_ids(results, letters)
    decided = decided or (("minor", 2, "A nit."),)
    decisions = [{"ids": ids[i::len(decided)], "decision": "rejected" if severity is None else "confirmed", "severity": severity,
                  "reason": reason, "file": P, "line": line} for i, (severity, line, reason) in enumerate(decided)]
    return {"decisions": decisions, "spec": [], "human_points": list(points), "hardware": hardware or {"needed": False, "evidence": []},
            "vendored": [], "verdict": verdict, "review": review, "inline": list(inline), "memory_candidates": [], "summary": "Short.",
            "triage": {"author_says_untested": False, "device": "", "bugfix": False, "breaking": False, "held": False,
                       "board": {"covers": "", "draft": None}}}


def artifact(*decided, rid=RID, results=None, head=H, judge=None, mode="full", review=JUDGE_REVIEW, inline=(), **more):
    """The handed-over files: every leg and the judge ok unless results or judge say otherwise (judge False: no judge.json); more goes into
    gathered.json."""
    judging = {"review": review, "inline": inline}
    results = RESULTS if results is None else results
    gathered = {"head": head, "merged": True, "conflicts": [], "mode": mode, "reason": "no earlier full review", "lines": 12, "limits": {},
                "sage_standards": True, "comments": [{"id": "issue-5", "role": "author"}], "rule_names": [], "reused": {}, "forced_out": []}
    gathered.update(more)
    files = {"gathered.json": gathered, "letters.json": review_judge.letters_of(rid),
             **{f"{leg}.json": result for leg, result in results.items() if result is not None}}
    if judge is not False:
        merged = review_judge.with_handed_over({leg: results.get(leg) for leg in RESULTS}, gathered)
        files["judge.json"] = ok(judge if judge is not None else judged(rid, merged, *decided, **judging))
    return files


def act(gh, files=None, request=None):
    return review_act.act(request or asked(), artifact() if files is None else files, TOKENS)


def entry(gh, rid=RID):
    return responses.find(gh.responses.get("server-1", []), rid)


def bot_reviews(gh):
    return [r for r in gh.reviews.get(KEY, []) if r["user"]["id"] == pr.BOT_ID]


def issue_posts(gh):
    return [c for c in gh.comments["server"] if c["user"]["id"] == pr.BOT_ID]


def routine_review(gh, body, state="COMMENTED", head=H):
    """A review the hourly routine posted on this head: no marker."""
    gh.reviews.setdefault(KEY, []).append({"id": 4000 + len(gh.reviews.get(KEY, [])), "body": f"> [!NOTE]\n> Posted.\n\n{body}", "user": dict(BOT),
                                           "state": state, "commit_id": head, "submitted_at": (gh.now.replace(year=2020)).isoformat(),
                                           "html_url": "https://github.com/music-assistant/server/pull/1#pullrequestreview-4000"})


def approvable(gh):
    """Everything an approval needs on server#1: the review finds only a minor point, and every leg is ok."""
    return artifact(("minor", 2, "A nit."))


@pytest.fixture
def preview(monkeypatch, tmp_path):
    path = tmp_path / "summary.md"
    monkeypatch.setenv("GITHUB_STEP_SUMMARY", str(path))
    monkeypatch.setenv("SERVER_REVIEW_CHECKS", "dry-run")
    return path


def test_preview_uses_the_actual_review_link_but_not_model_text(gh, preview):
    assert act(gh, push_files(), pushed()) == "done"
    text = preview.read_text(encoding="utf-8")
    assert "**Review passed** (Success)" in text and H[:12] in text and bot_reviews(gh)[0]["html_url"] in text
    assert JUDGE_REVIEW not in text and "A nit." not in text
    assert len(gh.posted) == 1 and not any("check-runs" in call for call in gh.calls)


@pytest.mark.parametrize("case", ["problem", "hardware", "moved", "retry", "last"])
def test_preview_distinguishes_feedback_from_incomplete_and_stale_reviews(gh, preview, case):
    files = artifact(("problem", 2, "Outstanding feedback."))
    if case == "hardware":
        files = blocked_by_hardware(gh, artifact())
    if case == "moved":
        gh.prs[KEY]["head"]["sha"] = NEW
    if case in ("retry", "last"):
        files = artifact(judge=False)
    act(gh, files, asked(last=case == "last"))
    text = preview.read_text(encoding="utf-8")
    expected = {"problem": "**Feedback to address** (Neutral)", "hardware": "**Hardware testing required** (Neutral)",
                "moved": "**Review superseded** (Cancelled)", "retry": "**Review retrying** (In progress)",
                "last": "**Review incomplete** (Neutral)"}
    assert expected[case] in text and "Review passed" not in text


@pytest.mark.parametrize("case", ["off", "live", "branch", "draft", "refresh"])
def test_preview_is_opt_in_and_scoped_to_server_dev_reviews(gh, preview, monkeypatch, case):
    if case in ("off", "live"):
        monkeypatch.setenv("SERVER_REVIEW_CHECKS", case)
    if case == "branch":
        gh.prs[KEY]["base"]["ref"] = "main"
    if case == "draft":
        gh.prs[KEY]["draft"] = True
    request = refreshed() if case == "refresh" else asked()
    act(gh, artifact(rid=request["request_id"]), request)
    assert not preview.exists()


def test_unwritable_preview_does_not_retry_a_posted_review(gh, preview):
    preview.mkdir()
    assert act(gh) == "done"
    assert entry(gh)["outcome"] == "done" and len(gh.posted) == 1


@pytest.mark.parametrize("numbers,marked", [("1, 2", True), ("2", False), ("*", False), ("", False)])
def test_live_act_marks_only_pilot_results_and_never_publishes(gh, monkeypatch, numbers, marked):
    monkeypatch.setenv("SERVER_REVIEW_CHECKS", "live")
    monkeypatch.setenv("SERVER_REVIEW_CHECK_PRS", numbers)
    monkeypatch.setenv("GITHUB_RUN_ID", "123")
    assert act(gh) == "done"
    assert entry(gh).get("check") == ({"run": "123", "last": False, "earlier_open": False} if marked else None)
    assert (CHECKS in gh.calls) == marked
    assert not any("check-runs" in call for call in gh.calls)


def test_live_publisher_wakes_on_dispatch_and_after_save_even_if_it_is_unavailable(gh, monkeypatch):
    monkeypatch.setenv("SERVER_REVIEW_CHECKS", "live")
    monkeypatch.setenv("SERVER_REVIEW_CHECK_PRS", "1")
    monkeypatch.setenv("GITHUB_RUN_ID", "123")
    gh.broken.add(CHECKS)
    assert pr.start({**asked(), "tries": 0, "moved": 0, "queued_at": gh.now.isoformat()}, False, "state")
    assert gh.calls.count(CHECKS) == 1
    assert act(gh) == "done"
    assert gh.calls.count(CHECKS) == 2 and gh.calls[-1] == CHECKS
    assert entry(gh)["check"]["run"] == "123" and len(gh.posted) == 1


# ---- the ten of the brief ----

def test_a_run_started_again_after_posting_posts_nothing_twice(gh):
    files = artifact(("problem", 2, "Nothing guards it."), inline=[{"file": P, "line": 2, "body": "[PROBLEM] Nothing guards it.", "suggestion": None}])
    assert act(gh, files) == "done"
    url = bot_reviews(gh)[0]["html_url"]
    # It died after posting: the entry still says posting and nothing recorded the post
    log = gh.responses["server-1"]
    log[-1].update(outcome="posting", posted=[])
    del gh.results[f"results/server-1-{H}-posted.json"]
    calls = len(gh.posted)
    assert act(gh, files, asked(attempt=2)) == "done"
    assert len(gh.posted) == calls and len(bot_reviews(gh)) == 1 and not issue_posts(gh)
    assert entry(gh)["posted"] == [url] and entry(gh)["outcome"] == "done"
    assert gh.results[f"results/server-1-{H}-posted.json"] == {"url": url, "head_sha": H, "request_id": RID}


@pytest.mark.parametrize("gathered", [H, NEW], ids=["review-of-the-old-head", "router-saw-the-old-head"])
def test_a_moved_head_posts_nothing_and_saves_for_the_old_head(gh, gathered):
    gh.prs[KEY]["head"]["sha"] = NEW
    files = artifact(("problem", 2, "Nothing guards it."), head=gathered)
    assert act(gh, files) == "moved"
    assert gh.posted == [] and not bot_reviews(gh)
    assert entry(gh)["outcome"] == "moved" and entry(gh)["head_sha"] == gathered and entry(gh)["posted"] == []
    assert {f"results/server-1-{gathered}{suffix}.json" for suffix in ("", "-sage", "-claude", "-judge")} == set(gh.results)
    assert POLLER in gh.calls


@pytest.mark.parametrize("live, gathered", [(NEW, H), (NEW, NEW)], ids=["pushed-after-the-review", "pushed-before-the-review"])
def test_an_approve_on_a_moved_head_is_not_carried_over(gh, live, gathered):
    request = approve_request(gh)
    gh.prs[KEY]["head"]["sha"] = live
    assert act(gh, artifact(("minor", 2, "A nit."), head=gathered), request) == "moved"
    assert not bot_reviews(gh) and gh.posted == []
    assert entry(gh)["outcome"] == "moved"


def test_a_head_the_routine_reviewed_gets_only_new_findings_as_a_follow_up(gh):
    routine_review(gh, f"[PROBLEM] `{P}:2`: Nothing guards it.")
    files = artifact(("problem", 2, "Nothing guards it."), ("critical", 3, "It crashes on start."), review="Thanks @carol! The whole review again.")
    assert act(gh, files) == "done"
    (followup,) = [r for r in bot_reviews(gh) if "marley" in r["body"]]
    text = followup["body"]
    assert text.startswith(NOTE + "\n\n") and text.endswith(pr.marker(RID, H, "followup-1"))
    assert "It crashes on start." in text and "Nothing guards it." not in text and "The whole review again." not in text
    assert followup["state"] == "COMMENTED" and followup["commit_id"] == H
    (inline,) = [c for c in gh.review_comments["server"] if c.get("pull_request_review_id") == followup["id"]]
    assert (inline["path"], inline["line"]) == (P, 3) and "It crashes on start." in inline["body"]
    assert entry(gh)["posted"] == [followup["html_url"]]


def test_a_third_follow_up_on_a_head_is_not_posted(gh):
    routine_review(gh, "The review.")
    routine_review(gh, "A follow-up.")
    routine_review(gh, "Another.")
    assert review_act.followups_on(H, gh.reviews[KEY], []) == 2
    files = artifact(("critical", 3, "It crashes on start."))
    assert act(gh, files) == "done"
    assert len(bot_reviews(gh)) == 3
    (link,) = issue_posts(gh)
    assert link["body"].endswith(pr.marker(RID, H, "link")) and "pullrequestreview-4000" in link["body"]
    # A new critical is held back: the line never says there is nothing to add
    assert "nothing to add" not in link["body"] and "had all its follow-ups" in link["body"]


def test_a_muted_pr_saves_and_posts_nothing(gh):
    gh.state["muted"] = [KEY]
    assert act(gh, artifact(("problem", 2, "Nothing guards it."))) == "done"
    assert gh.posted == [] and not bot_reviews(gh)
    assert f"results/server-1-{H}-judge.json" in gh.results and f"results/server-1-{H}-posted.json" not in gh.results
    assert entry(gh)["outcome"] == "done" and entry(gh)["posted"] == []
    assert POLLER not in gh.calls


def test_a_pr_muted_while_act_runs_gets_nothing(gh):
    gh.when(f"repos/{pr.ORG}/server/pulls/1/files", lambda: gh.state.update(muted=[KEY]))
    assert act(gh) == "done"
    assert gh.posted == []


def test_a_token_shaped_text_stops_the_post_and_tells_discord(gh):
    token = sandbox_check.token_samples()["other"].decode()
    files = artifact(("problem", 2, "Nothing guards it."), review=f"Thanks @carol! Use {token} here.")
    assert act(gh, files) == "incomplete"
    assert gh.posted == [] and not bot_reviews(gh) and not issue_posts(gh)
    assert gh.discord == ["Bot-MArley: a review was refused and not posted (token): https://github.com/music-assistant/server/pull/1"]
    assert entry(gh)["outcome"] == "incomplete" and entry(gh)["posted"] == []
    assert f"results/server-1-{H}-posted.json" not in gh.results


def test_a_refusal_discord_doesnt_take_leaves_the_entry_posting(gh):
    gh.discord_down = True
    token = sandbox_check.token_samples()["other"].decode()
    with pytest.raises(RuntimeError):
        act(gh, artifact(("problem", 2, "Nothing guards it."), review=f"Use {token}."))
    assert gh.posted == [] and entry(gh)["outcome"] == "posting"


LINE = f"{NOTE}\n\n@carol I couldn't finish the review of this commit yet. It will be tried again.\n\n{pr.marker(RID, H, 'line')}"


def test_no_leg_ok_posts_one_fixed_line_once_per_request_and_head(gh):
    crashed = {leg: {"status": "crash"} for leg in RESULTS}
    files = artifact(results=crashed, judge=False)
    assert act(gh, files) == "incomplete"
    assert [c["body"] for c in issue_posts(gh)] == [LINE]
    assert act(gh, files, asked(attempt=2)) == "incomplete"
    assert [c["body"] for c in issue_posts(gh)] == [LINE] and not bot_reviews(gh)
    assert entry(gh)["legs"] == dict.fromkeys(review_judge.LEGS, "crash") and entry(gh)["judge"] == "no-run"
    assert POLLER in gh.calls


def test_a_judge_that_failed_posts_the_fixed_line_without_its_text(gh, monkeypatch):
    called = []
    monkeypatch.setattr(review_act.review_decide, "body", lambda kind, *rest: called.append(kind))
    files = artifact()
    files["judge.json"] = {"status": "timeout", "answer": {"review": "Secret words."}}
    assert act(gh, files) == "incomplete"
    assert [c["body"] for c in issue_posts(gh)] == [LINE] and called == []
    assert entry(gh)["judge"] == "timeout" and entry(gh)["verdict"] is None


@pytest.mark.parametrize("talk_at, kept", [("2026-12-12T16:09:06Z", True), ("soon", False), (None, False)])
def test_the_entry_keeps_when_gather_read_the_conversation(gh, talk_at, kept):
    act(gh, artifact(talk_at=talk_at))
    assert entry(gh).get("talk_at") == (talk_at if kept else None)


def test_the_entry_names_the_full_head_for_the_next_incremental_review(gh):
    assert act(gh, artifact(("problem", 2, "Nothing guards it."))) == "done"
    log = gh.responses["server-1"]
    assert review_gather.last_review(log, None)["full_head"] == H
    found = entry(gh)
    assert found["review"] == {"full_head": H, "mode": "full"}
    assert found["still_open"] == [f"[problem] {P}:2: Nothing guards it."]
    assert review_gather.last_review(log, None)["open"] == found["still_open"]
    assert set(found) == {"request_id", "attempt", "time", "action", "requested_by", "head_sha", "comments", "legs", "judge", "review", "still_open",
                          "verdict", "posted", "said", "outcome", "memory", "read_all", "hardware", "open_points", "blocked"}
    assert found["said"] == {"review": found["still_open"]}
    assert found["legs"] == {"claude": "ok", "grok": "ok", "sage": "ok"} and found["judge"] == "ok" and found["comments"] == ["issue-5"]
    assert found["verdict"] == "almost-ready" and found["memory"] == []


def test_an_incremental_review_keeps_the_earlier_full_head(gh):
    gh.responses["server-1"] = [{"request_id": "server-1-issue-2", "action": "review", "time": "2026-01-01T00:00:00Z",
                                 "review": {"full_head": OLD, "mode": "full"}, "still_open": [], "outcome": "done"}]
    assert act(gh, artifact(mode="incremental")) == "done"
    assert entry(gh)["review"] == {"full_head": OLD, "mode": "incremental"}
    assert review_gather.last_review(gh.responses["server-1"], None)["full_head"] == OLD


def test_an_incomplete_review_doesnt_count_as_the_full_head(gh):
    files = artifact(results={**RESULTS, "sage": {"status": "timeout"}})
    assert act(gh, files) == "incomplete"
    assert entry(gh)["review"] == {"full_head": None, "mode": "full"}
    text = bot_reviews(gh)[0]["body"]
    assert "Some checks are still running" in text and bot_reviews(gh)[0]["state"] == "COMMENTED"


def test_a_skip_is_never_recorded_as_a_post(gh):
    routine_review(gh, "Looks good.", state="APPROVED")
    assert act(gh, approvable(gh)) == "done"
    assert len(bot_reviews(gh)) == 1 and gh.posted == []
    assert entry(gh)["posted"] == [] and f"results/server-1-{H}-posted.json" not in gh.results


def test_the_posted_file_is_written_once(gh):
    assert act(gh, artifact(("problem", 2, "Nothing guards it."))) == "done"
    first = bot_reviews(gh)[0]["html_url"]
    gh.add(comment(6, "server", 1, "@Bot-MArley review again", login="carol", minutes_ago=1))
    rid = "server-1-issue-6"
    assert act(gh, artifact(("problem", 2, "Nothing guards it."), rid=rid), asked("review_again", cid=6)) == "done"
    assert len(bot_reviews(gh)) == 2 and entry(gh, rid)["posted"] == [bot_reviews(gh)[1]["html_url"]]
    assert gh.results[f"results/server-1-{H}-posted.json"] == {"url": first, "head_sha": H, "request_id": RID}


# ---- the rest of act ----

def test_a_review_posts_the_judges_text_with_its_inline_comments(gh):
    files = artifact(("critical", 3, "It crashes on start."), ("problem", 9, "Not in the diff."),
                     inline=[{"file": P, "line": 2, "body": "[PROBLEM] Here.", "suggestion": None}], review="Thanks @carol! See below.")
    assert act(gh, files) == "done"
    (review,) = bot_reviews(gh)
    assert review["body"].startswith(f"{NOTE}\n\nThanks @carol! See below.") and review["body"].endswith(pr.marker(RID, H, "review"))
    placed = {(c["path"], c["line"]) for c in gh.review_comments["server"] if c.get("pull_request_review_id") == review["id"]}
    assert placed == {(P, 2), (P, 3)}
    assert gh.results[f"results/server-1-{H}-posted.json"] == {"url": review["html_url"], "head_sha": H, "request_id": RID}
    assert entry(gh)["verdict"] == "not-ready-yet" and entry(gh)["posted"] == [review["html_url"]]
    assert POLLER not in gh.calls


def test_the_results_are_saved_with_their_models_and_the_request(gh):
    assert act(gh) == "done"
    saved = gh.results
    assert saved[f"results/server-1-{H}.json"]["model"] == "grok-x" and saved[f"results/server-1-{H}-sage.json"]["model"] == "sage-x"
    assert saved[f"results/server-1-{H}-claude.json"]["model"] == "opus-x" and saved[f"results/server-1-{H}-judge.json"]["model"] == "opus-w"
    assert {value["request_id"] for value in saved.values() if "model" in value} == {RID}


def test_the_judge_result_names_judge_model_when_it_is_set(gh, monkeypatch):
    monkeypatch.setenv("JUDGE_MODEL", "astra-j")
    assert act(gh) == "done"
    assert gh.results[f"results/server-1-{H}-judge.json"]["model"] == "astra-j" and gh.results[f"results/server-1-{H}-claude.json"]["model"] == "opus-x"


def test_the_writer_result_is_saved_with_writer_model(gh, monkeypatch):
    monkeypatch.setenv("JUDGE_MODEL", "astra-j")
    files = artifact()
    files["writer.json"] = {"status": "ok", "answer": {"review": "Words.", "inline": [], "placement_comment": ""}, "seconds": 5.0, "credits": 1.0}
    assert act(gh, files) == "done"
    # Its texts are the judge's answer's now: the writer's file says who wrote them
    assert gh.results[f"results/server-1-{H}-writer.json"] == {"status": "ok", "model": "opus-w", "head_sha": H, "request_id": RID,
                                                                "seconds": 5.0, "credits": 1.0}
    assert gh.results[f"results/server-1-{H}-judge.json"]["model"] == "astra-j"


@pytest.mark.parametrize("raw, error", [({"status": "timeout", "seconds": 240.0}, "timeout"), ({"status": "forced-out"}, "crash"),
                                        ({"status": "nonsense"}, "crash"), ([], "crash")])
def test_a_failed_writer_is_saved_as_failed(gh, raw, error):
    files = artifact()
    files["judge.json"], files["writer.json"] = {"status": "crash"}, raw
    act(gh, files)
    saved = gh.results[f"results/server-1-{H}-writer.json"]
    assert (saved["status"], saved["error"], saved["model"]) == ("failed", error, "opus-w") and "answer" not in saved and "findings" not in saved


def test_without_a_writer_result_no_writer_result_is_saved(gh, tmp_path):
    act(gh)
    assert f"results/server-1-{H}-writer.json" not in gh.result_puts
    (tmp_path / "writer.json").write_text('{"status": "ok"}')
    assert review_save.files_of(tmp_path) == {"writer.json": {"status": "ok"}}


def test_a_reused_or_forced_out_leg_isnt_saved_again(gh):
    reused = {"status": "ok", "seconds": 0, "credits": 0, "answer": [GROK], "reused": True}
    files = artifact(results={"grok": None, "sage": None, "claude": RESULTS["claude"]}, reused={"grok": reused}, forced_out=["sage"])
    act(gh, files)
    assert f"results/server-1-{H}-claude.json" in gh.results
    assert f"results/server-1-{H}.json" not in gh.result_puts and f"results/server-1-{H}-sage.json" not in gh.result_puts
    assert entry(gh)["legs"] == {"claude": "ok", "grok": "ok", "sage": "forced-out"}
    assert entry(gh)["reused"] == ["grok"]


def test_a_forced_out_the_box_wrote_is_a_crash(gh):
    files = artifact(results={**RESULTS, "grok": {"status": "forced-out"}})
    act(gh, files)
    assert entry(gh)["legs"]["grok"] == "crash"
    files = artifact(results={**RESULTS, "grok": {"status": "forced-out"}}, forced_out=["grok"])
    act(gh, files, asked(attempt=2))
    assert entry(gh)["legs"]["grok"] == "forced-out"


def test_a_forced_out_judge_is_a_crash(gh):
    files = artifact()
    files["judge.json"] = {"status": "forced-out"}
    assert act(gh, files) == "incomplete"
    assert entry(gh)["judge"] == "crash" and [c["body"] for c in issue_posts(gh)] == [LINE]


def test_an_approval_needs_everything(gh):
    assert act(gh, approvable(gh)) == "done"
    (approval,) = bot_reviews(gh)
    assert approval["state"] == "APPROVED" and approval["commit_id"] == H and approval["body"].endswith(pr.marker(RID, H, "approval"))
    assert entry(gh)["verdict"] == "ready-to-merge"


def blocked_by_changes(gh, files):
    gh.reviews[KEY] = [{"id": 1, "user": {"login": "alice", "id": 2, "type": "User"}, "state": "CHANGES_REQUESTED", "commit_id": OLD,
                        "submitted_at": "2026-01-01T00:00:00Z", "body": "No."}]
    return files


def blocked_by_point(gh, files):
    gh.add(comment(8, "server", 1, "Please add a test.", login="dave", minutes_ago=20))
    point = {"point": "Add a test.", "raised_by": ["issue-8"], "settled_by": [], "status": "addressed"}
    files["judge.json"]["answer"]["human_points"] = [point]
    files["gathered.json"]["comments"].append({"id": "issue-8", "role": "other"})
    return files


def blocked_by_hardware(gh, files):
    gh.add(comment(8, "server", 1, "I tried it on my speaker.", login="dave", minutes_ago=20))
    files["judge.json"]["answer"]["hardware"] = {"needed": True, "evidence": ["issue-8"]}
    files["gathered.json"]["comments"].append({"id": "issue-8", "role": "other"})
    return files


def blocked_by_rules(gh, files):
    gh.files[KEY] = [P, "music_assistant/controllers/players.py"]
    return files


def blocked_by_a_leg(gh, files):
    files["claude.json"] = {"status": "timeout"}
    files["judge.json"]["answer"] = judged(RID, {**RESULTS, "claude": None}, ("minor", 2, "A nit."))
    return files


def blocked_by_an_unknown_merge(gh, files):
    gh.prs[KEY]["mergeable"] = None
    return files


def blocked_by_gathers_merge(gh, files):
    files["gathered.json"]["merged"] = False
    return files


def blocked_by_gathers_merge_while_github_has_none(gh, files):
    gh.prs[KEY]["mergeable"] = None
    return blocked_by_gathers_merge(gh, files)


@pytest.mark.parametrize("block", [blocked_by_changes, blocked_by_point, blocked_by_hardware, blocked_by_rules, blocked_by_a_leg,
                                   blocked_by_an_unknown_merge, blocked_by_gathers_merge, blocked_by_gathers_merge_while_github_has_none])
def test_anything_that_blocks_an_approval_gets_a_review_instead(gh, block):
    files = block(gh, copy.deepcopy(approvable(gh)))
    act(gh, files)
    (review,) = bot_reviews(gh)
    assert review["state"] == "COMMENTED" and review["body"].endswith(pr.marker(RID, H, "review"))


def test_an_approval_held_only_for_a_leg_is_noted_for_discord(gh):
    act(gh, blocked_by_a_leg(gh, copy.deepcopy(approvable(gh))))
    assert entry(gh)["approval_held"] is True
    act(gh, blocked_by_changes(gh, blocked_by_a_leg(gh, copy.deepcopy(approvable(gh)))), asked(attempt=2))
    assert entry(gh)["approval_held"] is False
    act(gh, approvable(gh), asked(cid=6))
    assert "approval_held" not in entry(gh, "server-1-issue-6")


def test_the_entry_keeps_the_error_name_of_a_crashed_part(gh):
    files = artifact(results={**RESULTS, "sage": {"status": "crash", "error": "OSError"}, "grok": {"status": "exit", "reason": "rate-limited"}})
    act(gh, files)
    assert entry(gh)["errors"] == {"grok": "rate-limited", "sage": "OSError"}
    act(gh, artifact(), asked(cid=6))
    assert "errors" not in entry(gh, "server-1-issue-6")


def test_a_hardware_test_confirmed_by_someone_else_is_noted_for_a_maintainer(gh):
    act(gh, blocked_by_hardware(gh, copy.deepcopy(approvable(gh))))
    assert entry(gh)["notes"] == [review_act.HARDWARE_NOT_AUTHORS]


def test_a_hardware_test_the_author_confirmed_allows_the_approval(gh):
    files = copy.deepcopy(approvable(gh))
    files["judge.json"]["answer"]["hardware"] = {"needed": True, "evidence": ["issue-5"]}
    assert act(gh, files) == "done"
    assert bot_reviews(gh)[0]["state"] == "APPROVED" and "notes" not in entry(gh)


def test_a_waived_point_never_hides_a_confirmed_critical(gh):
    gh.add(comment(8, "server", 1, "Fine by me.", login="alice", minutes_ago=5))
    files = artifact(("critical", 3, "It crashes on start."))
    files["judge.json"]["answer"]["human_points"] = [{"point": "It crashes.", "raised_by": ["issue-5"], "settled_by": ["issue-8"], "status": "waived"}]
    files["gathered.json"]["comments"].append({"id": "issue-8", "role": "maintainer"})
    act(gh, files)
    assert entry(gh)["verdict"] == "not-ready-yet" and entry(gh)["still_open"] == [f"[critical] {P}:3: It crashes on start."]
    (review,) = bot_reviews(gh)
    assert any(c["line"] == 3 for c in gh.review_comments["server"] if c.get("pull_request_review_id") == review["id"])


def test_act_entry_has_dashboard_fields(gh):
    gh.add(comment(8, "server", 1, "Please add a test.", login="alice", minutes_ago=20))
    gh.add(comment(9, "server", 1, "Please rename it.", login="dave", minutes_ago=20))
    gh.add(comment(10, "server", 1, "Renamed.", login="carol", minutes_ago=10))
    files = artifact(("minor", 2, "A nit."), schema={"API_SCHEMA_VERSION@music_assistant/constants.py": 101})
    files["judge.json"]["answer"]["human_points"] = [
        {"point": "Add a test.", "raised_by": ["issue-8"], "settled_by": [], "status": "open"},
        {"point": "Rename it.", "raised_by": ["issue-9"], "settled_by": ["issue-10"], "status": "addressed"}]
    files["judge.json"]["answer"]["hardware"] = {"needed": True, "evidence": ["issue-5"]}
    files["gathered.json"]["comments"] += [{"id": "issue-8", "role": "maintainer"}, {"id": "issue-9", "role": "other"}, {"id": "issue-10", "role": "author"}]
    act(gh, files)
    saved = entry(gh)
    assert saved["open_points"] == [{"point": "Add a test.", "raised_by": ["alice"], "team": True}]
    assert saved["hardware"] == {"needed": True, "ok": True} and saved["read_all"] is True
    assert saved["schema"] == {"API_SCHEMA_VERSION@music_assistant/constants.py": 101}
    assert review_act.OPEN_POINT in saved["blocked"] and review_act.NO_HARDWARE not in saved["blocked"]


def test_act_entry_without_judge_has_no_points(gh):
    act(gh, artifact(results={leg: {"status": "crash"} for leg in RESULTS}, judge=False))
    saved = entry(gh)
    assert "open_points" not in saved and "hardware" not in saved and "blocked" not in saved and "read_all" in saved and "schema" not in saved


def approve_request(gh):
    """carol, a server admin, asks for the approval of her own PR."""
    gh.admin("carol")
    gh.comments["server"][0].update(body="@Bot-MArley approve", issue_url="https://api.github.com/repos/music-assistant/server/issues/1")
    return asked("approve")


def test_an_approve_request_names_who_asked_and_lifts_the_scope_rules(gh):
    request = approve_request(gh)
    gh.files[KEY] = ["music_assistant/controllers/players.py"]
    assert act(gh, approvable(gh), request) == "done"
    (approval,) = bot_reviews(gh)
    assert approval["state"] == "APPROVED" and "Approved at @carol's request." in approval["body"]


def test_an_approve_the_rules_refuse_gets_one_line_with_the_rule(gh):
    request = approve_request(gh)
    routine_review(gh, "The review.")
    gh.files[KEY] = [{"filename": "requirements_all.txt", "status": "modified"}]
    assert act(gh, approvable(gh), request) == "done"
    (line,) = issue_posts(gh)
    assert line["body"] == (f"{NOTE}\n\n@carol I can't approve this commit: requirements_all.txt changes: a dependency change needs a maintainer's "
                            f"approval.\n\n{pr.marker(RID, H, 'approval-refused')}")
    assert len(bot_reviews(gh)) == 1
    # Started again: the line is there, and it is no review of the head
    assert act(gh, approvable(gh), {**request, "attempt": 2}) == "done"
    assert len(issue_posts(gh)) == 1 and f"results/server-1-{H}-posted.json" not in gh.results


def test_an_approve_waiting_for_a_leg_says_so_once(gh):
    request = approve_request(gh)
    routine_review(gh, "The review.")
    files = blocked_by_a_leg(gh, copy.deepcopy(approvable(gh)))
    assert act(gh, files, request) == "incomplete"
    assert act(gh, files, {**request, "attempt": 2}) == "incomplete"
    (line,) = issue_posts(gh)
    assert line["body"] == (f"{NOTE}\n\n@carol The approval waits for the rest of the review's checks.\n\n"
                            f"{pr.marker(RID, H, 'approval-waits')}")


def test_a_reviewed_head_with_nothing_new_gets_a_line_linking_the_review(gh):
    routine_review(gh, f"[PROBLEM] `{P}:2`: Nothing guards it.")
    assert act(gh, artifact(("problem", 2, "Nothing guards it."))) == "done"
    (line,) = issue_posts(gh)
    assert line["body"] == (f"{NOTE}\n\n@carol I have nothing to add to my review of this commit: "
                            f"https://github.com/music-assistant/server/pull/1#pullrequestreview-4000\n\n{pr.marker(RID, H, 'link')}")
    assert f"results/server-1-{H}-posted.json" not in gh.results


def test_review_again_posts_a_whole_review_on_a_reviewed_head(gh):
    routine_review(gh, "The review.")
    gh.add(comment(6, "server", 1, "@Bot-MArley review again", login="carol", minutes_ago=1))
    files = artifact(("problem", 2, "Nothing guards it."), rid="server-1-issue-6", review="Thanks @carol! All of it.")
    assert act(gh, files, asked("review_again", cid=6)) == "done"
    assert "All of it." in bot_reviews(gh)[1]["body"]


def test_a_closed_pr_is_told_and_posts_no_review(gh):
    gh.prs[KEY].update(state="closed", merged_at="2026-01-01T00:00:00Z")
    assert act(gh) == "done"
    assert not bot_reviews(gh)
    (told,) = issue_posts(gh)
    assert "This PR was merged before I got to your `review`" in told["body"]
    assert f"results/server-1-{H}-judge.json" in gh.results


def test_a_failed_post_tells_discord_and_leaves_the_entry_posting(gh):
    gh.broken.add("POST repos/music-assistant/server/pulls/1/reviews")
    with pytest.raises(RuntimeError):
        act(gh)
    assert entry(gh)["outcome"] == "posting"
    assert gh.discord == ["Bot-MArley: a review couldn't be posted: https://github.com/music-assistant/server/pull/1"]


def test_a_head_that_moves_while_act_runs_posts_nothing(gh):
    gh.when(f"repos/{pr.ORG}/server/pulls/1/files", lambda: gh.prs[KEY]["head"].update(sha=NEW))
    assert act(gh) == "moved"
    assert gh.posted == []


def test_a_mention_of_a_bot_or_a_stranger_is_removed(gh):
    act(gh, artifact(review="Thanks @carol! Ask @copilot or @mallory."))
    text = bot_reviews(gh)[0]["body"]
    assert "@carol" in text and "@copilot" not in text and "@mallory" not in text


# ---- inputs ----

BAD = [{"repo": "nope"}, {"pr": 0}, {"pr": "1"}, {"head_sha": "x" * 40}, {"head_sha": H.upper()}, {"action": "push"}, {"request_id": "server-1-issue-6"},
       {"attempt": 0}, {"attempt": "1"}, {"last": "false"}, {"comments": []}, {"requested_by": "dave"}]


@pytest.mark.parametrize("bad", BAD, ids=range(len(BAD)))
def test_a_bad_input_raises_before_any_token_is_used(gh, bad):
    with pytest.raises(RuntimeError):
        review_act.act({**asked(), **bad}, artifact(), TOKENS)
    assert gh.calls == []


def env_of(**more):
    request = {k: v for k, v in asked().items() if k not in ("request_id", "attempt", "last")}
    return {"REPO": "server", "PR": "1", "REQUEST_ID": RID, "ATTEMPT": "1", "ACTION": "review", "HEAD_SHA": H, "LAST": "false",
            "REQUEST": base64.b64encode(json.dumps(request).encode()).decode(), "ANSWER": "", "BOT_TOKEN": "bot", "STATE_TOKEN": "state",
            "REVIEWS_BY": "github", **more}


@pytest.mark.parametrize("more", [{"ACTION": "approve"}, {"HEAD_SHA": NEW}, {"REVIEWS_BY": "shadow"}, {"REVIEWS_BY": ""}, {"LAST": "maybe"},
                                  {"REQUEST_ID": "server-1-issue-6"}], ids=range(6))
def test_main_refuses_inputs_that_dont_agree_before_any_token_is_used(gh, monkeypatch, capsys, more):
    for name, value in env_of(**more).items():
        monkeypatch.setenv(name, value)
    assert review_act.main() == 1
    assert gh.calls == [] and capsys.readouterr().out == "act failed: RuntimeError\n"


def test_main_runs_act_without_an_artifact(gh, monkeypatch, capsys):
    for name, value in env_of().items():
        monkeypatch.setenv(name, value)
    assert review_act.main() == 0
    assert capsys.readouterr().out == "incomplete\n"
    assert [c["body"] for c in issue_posts(gh)] == [LINE]


# ---- what act reads of GitHub ----

def marked(rid=RID, head=H, part="review"):
    return f"{NOTE}\n\nText.\n\n{pr.marker(rid, head, part)}"


def test_a_post_with_the_earlier_wording_still_counts():
    def old(part):
        body = marked(part=part).replace("written with AI", "written by Claude")
        assert "by Claude" in body
        return {"body": body, "user": dict(BOT), "html_url": "u"}

    assert review_act.marked(old("review"), H) == (RID, "review")
    assert review_act.placement_asked([old("placement")])
    # A run that died after posting recorded nothing it said
    log = [{"request_id": RID, "head_sha": H, "still_open": ["[critical] a.py:1: It leaks."]}]
    assert review_act.said_on(H, log, [old("review")]) == {"a.py:1"}


def test_bot_posts_reads_only_the_bots_markers_of_this_request_and_head():
    def item(body, user=BOT, url="u"):
        return {"body": body, "user": dict(user), "html_url": url}

    reviews = [item(marked(), url="r1"), item(marked(part="approval"), user={"login": "mallory", "id": 9}, url="x")]
    issue = [item(marked(part="line"), url="l1"), item(marked(rid="server-1-issue-6", part="line"), url="x"),
             item(marked(head=NEW, part="link"), url="x"), item(f"Text.\n\n{pr.marker(RID, H, 'link')}", url="x")]
    assert review_act.bot_posts(RID, H, reviews, issue, []) == {"review": "r1", "line": "l1"}


def test_followups_count_the_routines_and_any_requests_on_this_head():
    def review(part=None, state="COMMENTED", head=H, at="2026-01-01T00:00:0{}Z", n=0):
        body = marked(rid=f"server-1-issue-{n + 10}", part=part) if part else "> [!NOTE]\n> Posted.\n\nText."
        return {"body": body, "user": dict(BOT), "state": state, "commit_id": head, "submitted_at": at.format(n), "html_url": "u"}

    reviews = [review("review", n=0), review("followup-1", n=1), review(None, n=2), review("review", n=3), review("approval", "APPROVED", n=4),
               review("followup-2", head=NEW, n=5)]
    assert review_act.followups_on(H, reviews, []) == 2


# ---- fix round 1 ----

def test_vendored_code_is_never_approved(gh):
    files = copy.deepcopy(approvable(gh))
    files["judge.json"]["answer"]["vendored"] = [P]
    act(gh, files)
    (review,) = bot_reviews(gh)
    assert review["state"] == "COMMENTED" and entry(gh)["verdict"] == "ready-to-merge"


def test_vendored_code_claude_didnt_read_isnt_read(gh):
    unread = {"file": "web/vendor.min.js", "why": "vendored"}
    files = artifact(("minor", 2, "A nit."), results={**RESULTS, "claude": ok({**CLAUDE, "unread": [unread]})})
    files["judge.json"]["answer"]["vendored"] = ["web/vendor.min.js"]
    act(gh, files)
    assert entry(gh)["verdict"] == "almost-ready" and bot_reviews(gh)[0]["state"] == "COMMENTED"


@pytest.mark.parametrize("name", [f"{P[:-4]}x.lock.py", f"{P[:-4]}foo.lock/bar.py", f"{P[:-4]}package-lock.json.py"], ids=range(3))
def test_an_unread_file_named_like_a_lockfile_is_unread(gh, name):
    files = artifact(("minor", 2, "A nit."), results={**RESULTS, "claude": ok({**CLAUDE, "unread": [{"file": name, "why": "a lockfile"}]})})
    act(gh, files)
    assert entry(gh)["verdict"] == "almost-ready" and bot_reviews(gh)[0]["state"] == "COMMENTED"


@pytest.mark.parametrize("name", ["uv.lock", "frontend/package-lock.json", "yarn.lock", "rust/Cargo.lock", "pnpm-lock.yaml"], ids=range(5))
def test_an_unread_lockfile_still_lets_the_review_read_everything(gh, name):
    files = artifact(("minor", 2, "A nit."), results={**RESULTS, "claude": ok({**CLAUDE, "unread": [{"file": name, "why": "a lockfile"}]})})
    act(gh, files)
    assert entry(gh)["verdict"] == "ready-to-merge" and bot_reviews(gh)[0]["state"] == "APPROVED"


def test_review_again_on_an_approved_head_posts_a_review_not_a_second_approval(gh):
    assert act(gh, approvable(gh)) == "done"
    gh.add(comment(6, "server", 1, "@Bot-MArley review again", login="carol", minutes_ago=1))
    rid = "server-1-issue-6"
    assert act(gh, artifact(("minor", 2, "A nit."), rid=rid), asked("review_again", cid=6)) == "done"
    assert [r["state"] for r in bot_reviews(gh)] == ["APPROVED", "COMMENTED"]
    assert bot_reviews(gh)[1]["body"].endswith(pr.marker(rid, H, "review"))


def test_a_crash_after_posting_doesnt_post_the_findings_again(gh):
    files = artifact(("problem", 2, "Nothing guards it."))
    assert act(gh, files) == "done"
    # It died after posting: the entry is as step 5 saved it
    gh.responses["server-1"][-1].update(outcome="posting", posted=[], said={})
    del gh.results[f"results/server-1-{H}-posted.json"]
    assert act(gh, files, asked(attempt=2)) == "done"
    assert len(bot_reviews(gh)) == 1 and not issue_posts(gh)


def test_a_retry_with_every_leg_posts_only_what_is_new(gh):
    assert act(gh, artifact(("problem", 2, "Nothing guards it."), results={**RESULTS, "sage": {"status": "timeout"}})) == "incomplete"
    files = artifact(("problem", 2, "Nothing guards it, still."), ("critical", 3, "It crashes on start."))
    assert act(gh, files, asked(attempt=2)) == "done"
    first, followup = bot_reviews(gh)
    assert followup["body"].endswith(pr.marker(RID, H, "followup-1"))
    assert "It crashes on start." in followup["body"] and "Nothing guards it" not in followup["body"]


def other_pr(gh, repo, user):
    """repo#1 by user, like server#1, with alice's `@Bot-MArley review` (issue-9); the request for it."""
    key = f"{repo}#1"
    gh.prs[key] = copy.deepcopy(gh.prs[KEY])
    gh.prs[key].update(user=user, base={"ref": "dev", "repo": {"name": repo}})
    gh.files[key], gh.diffs[key] = [P], DIFF
    gh.add(comment(9, repo, 1, "@Bot-MArley review", login="alice", minutes_ago=10))
    return {**asked(cid=9, by="alice"), "repo": repo, "request_id": f"{repo}-1-issue-9"}


@pytest.mark.parametrize("repo, user", [("server", {"login": "renovate[bot]", "id": 99, "type": "Bot"}),
                                        ("frontend", {"login": "renovate[bot]", "id": 99, "type": "Bot"}),
                                        ("frontend", {"login": "carol", "id": 7, "type": "User"})], ids=["server-bump", "frontend-bump", "frontend"])
def test_act_approves_only_server_prs_by_people(gh, repo, user):
    request = other_pr(gh, repo, user)
    assert act(gh, artifact(("minor", 2, "A nit."), rid=request["request_id"]), request) == "done"
    (review,) = [r for r in gh.reviews[f"{repo}#1"] if r["user"]["id"] == pr.BOT_ID]
    assert review["state"] == "COMMENTED"


def test_a_long_review_is_posted(gh):
    review = "Thanks @carol! " + "word " * 2000
    assert act(gh, artifact(review=review)) == "done"
    assert review.strip() in bot_reviews(gh)[0]["body"]


def test_a_follow_up_holds_what_fits_and_says_how_many_more(gh):
    routine_review(gh, "The review.")
    results = {**RESULTS, "grok": ok([{**GROK, "line": n} for n in range(1, 13)])}
    files = artifact(*(("problem", n, f"Problem {n}: " + "long " * 700) for n in range(1, 13)), results=results)
    assert act(gh, files) == "done"
    text = next(r for r in bot_reviews(gh) if "marley" in r["body"])["body"]
    listed = len(re.findall(r"Problem \d+:", text))
    assert 0 < listed < 12 and f"{12 - listed} more weren't listed here for length." in text


def test_a_follow_up_lists_the_criticals_first_and_the_next_lists_what_it_left_out(gh):
    routine_review(gh, "The review.")
    results = {**RESULTS, "grok": ok([{**GROK, "line": n} for n in range(1, 13)])}
    decided = [("problem", n, f"Problem {n}.") for n in range(1, 12)] + [("critical", 12, "It crashes on start.")]
    assert act(gh, artifact(*decided, results=results)) == "done"
    first = bot_reviews(gh)[-1]["body"]
    assert "It crashes on start." in first and "Problem 10." not in first and "Problem 11." not in first
    assert "2 more weren't listed here for length." in first
    gh.add(comment(6, "server", 1, "@Bot-MArley review", login="carol", minutes_ago=1))
    rid = "server-1-issue-6"
    assert act(gh, artifact(*decided, results=results, rid=rid), asked(cid=6)) == "done"
    second = bot_reviews(gh)[-1]["body"]
    assert second.endswith(pr.marker(rid, H, "followup-2"))
    assert "Problem 10." in second and "Problem 11." in second and "crashes" not in second and "Problem 9." not in second
    assert "more weren't listed" not in second


def test_a_follow_up_that_couldnt_be_posted_is_posted_by_the_next_attempt(gh):
    assert act(gh, artifact(("problem", 2, "Nothing guards it."), results={**RESULTS, "sage": {"status": "timeout"}})) == "incomplete"
    files = artifact(("problem", 2, "Nothing guards it, still."), ("critical", 3, "It crashes on start."))
    gh.broken.add("POST repos/music-assistant/server/pulls/1/reviews")
    with pytest.raises(RuntimeError):
        act(gh, files, asked(attempt=2))
    gh.broken.clear()
    assert act(gh, files, asked(attempt=3)) == "done"
    first, followup = bot_reviews(gh)
    assert "It crashes on start." in followup["body"] and "Nothing guards it" not in followup["body"]


def test_a_refused_follow_up_leaves_its_findings_unsaid(gh):
    assert act(gh, artifact(("problem", 2, "Nothing guards it."), results={**RESULTS, "sage": {"status": "timeout"}})) == "incomplete"
    token = sandbox_check.token_samples()["other"].decode()
    files = artifact(("critical", 3, "It crashes on start."), ("problem", 4, f"It leaks {token}."))
    assert act(gh, files, asked(attempt=2)) == "incomplete"
    assert len(bot_reviews(gh)) == 1 and "[critical] " + P + ":3: It crashes on start." in entry(gh)["still_open"]
    assert act(gh, artifact(("critical", 3, "It crashes on start.")), asked(attempt=3)) == "done"
    assert "It crashes on start." in bot_reviews(gh)[1]["body"]


def test_what_was_said_on_the_old_head_isnt_said_on_the_new_one(gh):
    assert act(gh, artifact(("problem", 2, "Nothing guards it."), results={**RESULTS, "sage": {"status": "timeout"}})) == "incomplete"
    # Pushed: the router retries the same request on the new head, and its judge fails
    gh.prs[KEY]["head"]["sha"] = NEW
    act(gh, artifact(head=NEW, judge=False), asked(head=NEW, attempt=2))
    assert entry(gh)["head_sha"] == NEW and entry(gh)["said"] == {}
    routine_review(gh, "The review.", head=NEW)
    gh.add(comment(6, "server", 1, "@Bot-MArley review", login="carol", minutes_ago=1))
    act(gh, artifact(("problem", 2, "Nothing guards it."), rid="server-1-issue-6", head=NEW), asked(head=NEW, cid=6))
    assert any("Nothing guards it" in r["body"] for r in bot_reviews(gh) if r["commit_id"] == NEW)


def test_a_review_that_died_after_posting_on_a_new_head_counts_what_it_said(gh, monkeypatch):
    assert act(gh, artifact(("problem", 2, "Nothing guards it."), results={**RESULTS, "sage": {"status": "timeout"}})) == "incomplete"
    gh.prs[KEY]["head"]["sha"] = NEW
    results = {**RESULTS, "grok": ok([{**GROK, "line": n} for n in (2, 3)])}
    decided = (("problem", 2, "Nothing guards it."), ("problem", 3, "Nothing tests it."))
    save = review_results.save

    def dies_after_posting(triage, path, *args, **kwargs):
        if path.endswith("-posted.json"):
            raise RuntimeError("the run died")
        return save(triage, path, *args, **kwargs)
    monkeypatch.setattr(review_results, "save", dies_after_posting)
    with pytest.raises(RuntimeError):
        act(gh, artifact(*decided, head=NEW, results={**results, "sage": {"status": "timeout"}}), asked(head=NEW, attempt=2))
    monkeypatch.setattr(review_results, "save", save)
    assert entry(gh)["outcome"] == "posting" and entry(gh)["said"] == {}
    gh.add(comment(6, "server", 1, "@Bot-MArley review", login="carol", minutes_ago=1))
    act(gh, artifact(*decided, head=NEW, rid="server-1-issue-6", results=results), asked(head=NEW, cid=6))
    assert len([r for r in bot_reviews(gh) if r["commit_id"] == NEW]) == 1


def test_a_crash_after_a_follow_up_counts_only_what_it_listed(gh):
    routine_review(gh, "The review.")
    results = {**RESULTS, "grok": ok([{**GROK, "line": n} for n in range(1, 13)])}
    files = artifact(*(("problem", n, f"Problem {n}.") for n in range(1, 13)), results=results)
    assert act(gh, files) == "done"
    # It died after posting: the entry is as step 5 saved it
    gh.responses["server-1"][-1].update(outcome="posting", posted=[], said={})
    del gh.results[f"results/server-1-{H}-posted.json"]
    assert act(gh, files, asked(attempt=2)) == "done"
    bodies = [r["body"] for r in bot_reviews(gh) if "marley" in r["body"]]
    assert [len(re.findall(r"Problem \d+\.", body)) for body in bodies] == [10, 2]
    assert all(bodies[0].count(f"Problem {n}.") + bodies[1].count(f"Problem {n}.") == 1 for n in range(1, 13))


def test_an_approve_refusal_lists_a_few_reasons_and_counts_the_rest():
    assert review_act.reasons_of(["a", "b"]) == "a; b"
    assert review_act.reasons_of([str(n) for n in range(8)]) == "0; 1; 2; 3; 4; and 3 more"


# ---- memory proposals ----

CANDIDATES = [{"comment": "issue-5", "name": "keep-providers-small", "description": "Keep each provider to one module.", "strength": "prefer",
               "body": "A provider lives in one module.", "why": "Small ones are easier to review.", "reason": "A maintainer said it."},
              {"comment": "review-6", "name": "no-print-calls", "description": "Log, never print.", "strength": "must",
               "body": "Use the logger.", "why": "Prints are lost.", "reason": "Said twice."}]


class FakeDecide:
    """What propose_memory.GitHub is to decide(): it knows the comment, refuses the names in `taken`, and only reads."""

    taken = ()

    def __init__(self, repo, bot_token, state_token, memory_dir="memory"):
        self.calls = []

    def comment(self, citation):
        return {"user": {"login": "marvinschenkel"}, "body": "A rule."}

    def team(self):
        return {"marvinschenkel"}

    def prs_for(self, branch):
        return [{"number": 3}] if any(name in branch for name in self.taken) else []

    def branch_exists(self, branch):
        return False

    def entry_exists(self, name):
        return False

    def open_proposals(self):
        return 0


@pytest.fixture
def mem(gh, monkeypatch):
    """gh, with decide() reading from FakeDecide, and a files() that hands over the candidates as the judge's."""
    FakeDecide.taken = ()
    monkeypatch.setattr(propose_memory, "GitHub", FakeDecide)
    monkeypatch.setattr(propose_memory, "comment_problems", lambda citation, comment, team: [])
    gh.candidates = CANDIDATES

    def files(candidates=None):
        files = artifact(comments=[{"id": "issue-5", "role": "maintainer"}, {"id": "review-6", "role": "maintainer"}])
        files["judge.json"]["answer"]["memory_candidates"] = CANDIDATES if candidates is None else candidates
        return files
    gh.files_with = files
    return gh


def test_one_candidate_is_proposed_per_run(mem):
    assert act(mem, mem.files_with()) == "done"
    assert len(mem.proposed) == 1
    token, inputs = mem.proposed[0]
    assert token == "bot"
    assert base64.b64decode(inputs["entry"]).decode() == review_save.memory_entry(CANDIDATES[0], "server", 1, now_of(mem))
    assert inputs["reason"] == "A maintainer said it."
    assert entry(mem)["memory"] == ["keep-providers-small"]


def now_of(gh):
    return gh.now.strftime("%Y-%m-%d")


def test_a_candidate_decide_refuses_is_skipped(mem):
    FakeDecide.taken = ("comment-5",)
    assert act(mem, mem.files_with()) == "done"
    assert [base64.b64decode(i["entry"]).decode().splitlines()[1] for _, i in mem.proposed] == ["name: no-print-calls"]
    assert entry(mem)["memory"] == ["no-print-calls"]


def test_every_candidate_refused_proposes_nothing(mem):
    FakeDecide.taken = ("comment-5", "comment-6")
    assert act(mem, mem.files_with()) == "done"
    assert mem.proposed == [] and entry(mem)["memory"] == []


def test_nothing_is_proposed_unless_done_with_the_judge_ok(mem):
    files = mem.files_with()
    del files["judge.json"]
    assert act(mem, files) == "incomplete"
    assert mem.proposed == [] and entry(mem)["memory"] == []
    mem.prs["server#1"]["head"] = {"sha": NEW}
    assert act(mem, mem.files_with(), asked(attempt=2)) == "moved"
    assert mem.proposed == []
    assert not any("propose-memory" in call for call in mem.calls)


def test_a_failed_dispatch_doesnt_change_the_outcome(mem, capsys):
    mem.broken.add(f"POST repos/{TRIAGE}/actions/workflows/propose-memory.yml/dispatches")
    assert act(mem, mem.files_with()) == "done"
    assert mem.proposed == [] and entry(mem)["memory"] == []
    assert "A maintainer said it." not in capsys.readouterr().out


def test_a_failed_listing_doesnt_change_the_outcome(mem):
    mem.broken.add(f"GET repos/{TRIAGE}/actions/workflows/propose-memory.yml/runs")
    assert act(mem, mem.files_with()) == "done"
    assert mem.proposed == [] and entry(mem)["memory"] == []


@pytest.mark.parametrize("status", ["queued", "waiting", "pending", "requested"])
def test_a_waiting_proposal_is_never_displaced(mem, status):
    mem.memory_runs = ["completed", status]
    assert act(mem, mem.files_with()) == "done"
    assert mem.proposed == [] and entry(mem)["memory"] == []


def test_a_proposal_in_progress_doesnt_stop_another(mem):
    mem.memory_runs = ["in_progress", "completed"]
    assert act(mem, mem.files_with()) == "done"
    assert len(mem.proposed) == 1


def test_a_reason_that_cant_be_cleaned_skips_its_candidate(mem):
    first = {**CANDIDATES[0], "reason": "Said so. <!-- marley:x -->"}
    assert act(mem, mem.files_with([first, CANDIDATES[1]])) == "done"
    assert entry(mem)["memory"] == ["no-print-calls"]


def test_a_reason_goes_out_without_mentions(mem):
    first = {**CANDIDATES[0], "reason": "As @bob and @carol said."}
    assert act(mem, mem.files_with([first])) == "done"
    assert "@bob" not in mem.proposed[0][1]["reason"]


def test_without_candidates_nothing_is_asked_of_github(mem):
    assert act(mem, mem.files_with([])) == "done"
    assert not any("propose-memory" in call for call in mem.calls)


# ---- final review fixes ----

def review_again_retry(gh, *decided):
    """A `review again` (issue-6) whose first attempt had Sage time out, then its second attempt with every leg and these decisions."""
    gh.add(comment(6, "server", 1, "@Bot-MArley review again", login="carol", minutes_ago=1))
    rid = "server-1-issue-6"
    first = artifact(("problem", 2, "Nothing guards it."), rid=rid, results={**RESULTS, "sage": {"status": "timeout"}})
    assert act(gh, first, asked("review_again", cid=6)) == "incomplete"
    assert len(bot_reviews(gh)) == 1 and "Some checks are still running" in bot_reviews(gh)[0]["body"]
    return act(gh, artifact(*decided, rid=rid), asked("review_again", cid=6, attempt=2)), rid


def test_a_review_again_retry_posts_only_what_is_new(gh):
    outcome, rid = review_again_retry(gh, ("problem", 2, "Nothing guards it."), ("critical", 3, "It crashes on start."))
    assert outcome == "done"
    first, followup = bot_reviews(gh)
    assert followup["body"].endswith(pr.marker(rid, H, "followup-1"))
    assert "It crashes on start." in followup["body"] and "Nothing guards it" not in followup["body"]


def test_a_review_again_retry_with_nothing_new_posts_nothing(gh):
    outcome, rid = review_again_retry(gh, ("problem", 2, "Nothing guards it."))
    assert outcome == "done"
    assert len(bot_reviews(gh)) == 1 and not issue_posts(gh)


def test_a_finding_on_another_line_of_a_file_the_review_named_is_new(gh):
    routine_review(gh, f"[PROBLEM] `{P}:25`: Nothing guards it.")
    assert act(gh, artifact(("critical", 2, "It crashes on start."))) == "done"
    followup = bot_reviews(gh)[-1]
    assert followup["body"].endswith(pr.marker(RID, H, "followup-1")) and "It crashes on start." in followup["body"]


def test_a_finding_at_the_place_the_review_named_isnt_posted_again(gh):
    routine_review(gh, f"[CRITICAL] `{P}:25`: It crashes on start.")
    assert act(gh, artifact(("critical", 25, "It crashes on start."))) == "done"
    assert len(bot_reviews(gh)) == 1
    (line,) = issue_posts(gh)
    assert line["body"].endswith(pr.marker(RID, H, "link"))


def test_a_file_level_finding_is_new_when_the_review_named_only_a_line(gh):
    routine_review(gh, f"[PROBLEM] `{P}:25`: Nothing guards it.")
    assert act(gh, artifact(("critical", None, "The module never closes its session."))) == "done"
    followup = bot_reviews(gh)[-1]
    assert followup["body"].endswith(pr.marker(RID, H, "followup-1")) and "never closes its session" in followup["body"]


def test_an_approve_on_a_merge_github_hasnt_worked_out_says_so(gh):
    request = approve_request(gh)
    routine_review(gh, "The review.")
    gh.prs[KEY]["mergeable"] = None
    assert act(gh, approvable(gh), request) == "done"
    (line,) = issue_posts(gh)
    assert f"I can't approve this commit: {review_act.NOT_CHECKED}." in line["body"]
    assert entry(gh)["verdict"] == "ready-to-merge"
    assert len(bot_reviews(gh)) == 1


def test_an_approve_on_a_head_with_conflicts_says_it_doesnt_merge(gh):
    request = approve_request(gh)
    routine_review(gh, "The review.")
    gh.prs[KEY]["mergeable"] = False
    assert act(gh, approvable(gh), request) == "done"
    (line,) = issue_posts(gh)
    assert f"I can't approve this commit: the review doesn't find it ready to merge; {review_act.NOT_MERGED}." in line["body"]
    assert entry(gh)["verdict"] == "almost-ready"


def test_an_approve_the_review_holds_back_names_its_findings_criticals_first(gh):
    request = approve_request(gh)
    routine_review(gh, "The review.")
    # As on server#8773: every leg was reused, so the judge's findings can't go out in a follow-up
    reused = {leg: {**result, "seconds": 0, "credits": 0, "reused": True} for leg, result in RESULTS.items()}
    files = artifact(("problem", 2, "Nothing guards it."), ("critical", 3, "It drops the queue."), ("minor", 2, "A nit."),
                     results={leg: None for leg in RESULTS}, reused=reused)
    assert act(gh, files, request) == "done"
    (line,) = issue_posts(gh)
    assert (f"I can't approve this commit: the review finds a critical at {P}:3: It drops the queue; "
            f"the review finds a problem at {P}:2: Nothing guards it.") in line["body"]
    assert entry(gh)["blocked"] == [review_act.NOT_READY]  # the record keeps its fixed words


def test_an_approve_on_an_unmet_requirement_names_it(gh):
    request = approve_request(gh)
    routine_review(gh, "The review.")
    judge = judged(RID, review_judge.with_handed_over(RESULTS, artifact()["gathered.json"]), ("minor", 2, "A nit."))
    judge["spec"] = [{"requirement": "Show the intro first.", "status": "partly-met", "evidence": "queue_loader.py:9"},
                     {"requirement": "Keep the outro.", "status": "met", "evidence": "queue_loader.py:12"}]
    assert act(gh, artifact(judge=judge), request) == "done"
    (line,) = issue_posts(gh)
    assert "I can't approve this commit: the review finds a requirement partly met: Show the intro first." in line["body"]


def test_an_approve_the_judge_calls_not_ready_without_a_finding_keeps_the_fixed_reason(gh):
    request = approve_request(gh)
    routine_review(gh, "The review.")
    judge = judged(RID, review_judge.with_handed_over(RESULTS, artifact()["gathered.json"]), ("minor", 2, "A nit."), verdict="not-ready-yet")
    assert act(gh, artifact(judge=judge), request) == "done"
    (line,) = issue_posts(gh)
    assert f"I can't approve this commit: {review_act.NOT_READY}." in line["body"]


def test_act_reads_the_pr_again_until_github_has_worked_out_the_merge(gh, monkeypatch):
    gh.prs[KEY]["mergeable"] = None
    waits = []

    def wait(seconds):
        waits.append(seconds)
        gh.prs[KEY]["mergeable"] = True

    monkeypatch.setattr(respond_gather.time, "sleep", wait)
    act(gh, approvable(gh))
    assert waits and entry(gh)["verdict"] == "ready-to-merge" and entry(gh)["blocked"] == []
    (review,) = bot_reviews(gh)
    assert review["state"] == "APPROVED"


def inline_reply_wrapper(gh, n):
    """The review GitHub wraps around an inline reply of Bot-MArley's: COMMENTED, with no body, on the thread's commit."""
    gh.reviews.setdefault(KEY, []).append({"id": 5000 + n, "body": "", "user": dict(BOT), "state": "COMMENTED", "commit_id": H,
                                           "submitted_at": gh.now.replace(year=2021, minute=n).isoformat(),
                                           "html_url": f"https://github.com/music-assistant/server/pull/1#pullrequestreview-{5000 + n}"})


def test_the_bots_inline_replies_arent_reviews_or_follow_ups(gh):
    routine_review(gh, f"[PROBLEM] `{P}:2`: Nothing guards it.")
    inline_reply_wrapper(gh, 1)
    inline_reply_wrapper(gh, 2)
    assert act(gh, artifact(("problem", 2, "Nothing guards it."), ("critical", 3, "It crashes on start."))) == "done"
    followup = bot_reviews(gh)[-1]
    assert followup["body"].endswith(pr.marker(RID, H, "followup-1")) and "It crashes on start." in followup["body"]


def test_a_head_with_only_the_bots_inline_replies_gets_a_whole_review(gh):
    inline_reply_wrapper(gh, 1)
    assert act(gh, artifact(("problem", 2, "Nothing guards it."))) == "done"
    review = bot_reviews(gh)[-1]
    assert review["body"].endswith(pr.marker(RID, H, "review")) and review_act.ADDS not in review["body"]
    assert JUDGE_REVIEW in review["body"]


def muted_pr(gh):
    gh.state["muted"] = [KEY]


def closed_pr(gh):
    gh.prs[KEY].update(state="closed", merged_at="2026-01-01T00:00:00Z")


def muted_while_act_runs(gh):
    gh.when(f"repos/{pr.ORG}/server/pulls/1/files", lambda: gh.state.update(muted=[KEY]))


@pytest.mark.parametrize("how", [muted_pr, closed_pr, muted_while_act_runs])
def test_nothing_is_proposed_for_a_muted_or_closed_pr(mem, how):
    how(mem)
    assert act(mem, mem.files_with()) == "done"
    assert mem.proposed == [] and entry(mem)["memory"] == []


def test_a_memory_entry_goes_out_cleaned(mem):
    dirty = " Ask @copilot, see [this](https://evil.example/x) <b>now</b>."
    first = {**CANDIDATES[0], **{key: CANDIDATES[0][key].removesuffix(".") + dirty for key in ("description", "body", "why")}}
    assert act(mem, mem.files_with([first])) == "done"
    text = base64.b64decode(mem.proposed[0][1]["entry"]).decode()
    assert not re.search(r"(?<!\\)@copilot", text) and "evil.example" not in text and "<b>" not in text
    assert "Keep each provider to one module" in text and entry(mem)["memory"] == ["keep-providers-small"]


def test_a_memory_text_that_cant_be_cleaned_skips_its_candidate(mem):
    token = sandbox_check.token_samples()["other"].decode()
    first = {**CANDIDATES[0], "body": f"Use {token} here."}
    assert act(mem, mem.files_with([first, CANDIDATES[1]])) == "done"
    assert [base64.b64decode(i["entry"]).decode().splitlines()[1] for _, i in mem.proposed] == ["name: no-print-calls"]
    assert entry(mem)["memory"] == ["no-print-calls"]


def test_a_token_shaped_inline_comment_stops_the_post_and_tells_discord(gh):
    token = sandbox_check.token_samples()["other"].decode()
    files = artifact(("problem", 2, "Nothing guards it."), inline=[{"file": P, "line": 2, "body": f"[PROBLEM] Use {token} here.", "suggestion": None}])
    assert act(gh, files) == "incomplete"
    assert gh.posted == [] and not bot_reviews(gh) and not issue_posts(gh)
    assert gh.discord == ["Bot-MArley: a review was refused and not posted (token): https://github.com/music-assistant/server/pull/1"]


def test_a_critical_the_judge_gave_no_inline_gets_a_tagged_one(gh):
    assert act(gh, artifact(("critical", 3, "It crashes on start."))) == "done"
    (review,) = bot_reviews(gh)
    (inline,) = [c for c in gh.review_comments["server"] if c.get("pull_request_review_id") == review["id"]]
    assert (inline["line"], inline["body"]) == (3, "[CRITICAL] It crashes on start.")


# ---- independent review fixes ----

def test_a_retry_doesnt_approve_a_head_its_own_partial_review_listed_a_problem_on(gh):
    assert act(gh, artifact(("problem", 2, "Nothing guards it."), results={**RESULTS, "sage": {"status": "timeout"}})) == "incomplete"
    # Every leg ok now, and the judge rejects the problem it confirmed before: the code is the same
    assert act(gh, artifact(("minor", 2, "A nit.")), asked(attempt=2)) == "done"
    assert [r["state"] for r in bot_reviews(gh)] == ["COMMENTED"]


def second_request(gh, *decided, points=(), names=()):
    """alice's `@Bot-MArley review` (issue-9) on the same head, which reuses every leg and runs only the judge again."""
    gh.add(comment(9, "server", 1, "@Bot-MArley review", login="alice", minutes_ago=1))
    request = asked(cid=9, by="alice")
    reused = {leg: {**result, "reused": True} for leg, result in RESULTS.items()}
    files = artifact(*decided, rid=request["request_id"], results=dict.fromkeys(RESULTS), reused=reused)
    files["judge.json"]["answer"]["human_points"] = list(points)
    files["gathered.json"]["comments"] += [{"id": "issue-9", "role": "maintainer"}, *({"id": name, "role": "other"} for name in names)]
    return act(gh, files, request)


def test_a_second_request_with_reused_legs_doesnt_approve_after_a_posted_problem(gh):
    assert act(gh, artifact(("problem", 2, "Nothing guards it."))) == "done"
    assert second_request(gh, ("minor", 2, "A nit.")) == "done"
    assert [r["state"] for r in bot_reviews(gh)] == ["COMMENTED"]


def waived_inline(gh, severity):
    """act's review with an inline comment on P:2 at this severity, and alice's reply that it doesn't apply; (the judge's point, its names)."""
    tag = f"[{severity.upper()}] Nothing guards it."
    files = artifact((severity, 2, "Nothing guards it."), inline=[{"file": P, "line": 2, "body": tag, "suggestion": None}] if severity == "problem" else ())
    assert act(gh, files) == "done"
    (raised,) = [c for c in gh.review_comments["server"] if c["user"]["id"] == pr.BOT_ID]
    gh.add(comment(20, "server", 1, "That can't happen here, fine as it is.", login="alice", minutes_ago=-1, kind="review", reply_to=raised["id"]))
    names = [f"review-{raised['id']}", "review-20"]
    return {"point": "Nothing guards it.", "raised_by": names[:1], "settled_by": names[1:], "status": "waived"}, names


def test_a_problem_a_team_member_waived_doesnt_hold_the_approval_back(gh):
    point, names = waived_inline(gh, "problem")
    assert second_request(gh, ("minor", 2, "A nit."), points=[point], names=names) == "done"
    assert [r["state"] for r in bot_reviews(gh)] == ["COMMENTED", "APPROVED"]


def test_a_critical_is_never_waived_for_an_approval(gh):
    point, names = waived_inline(gh, "critical")
    assert second_request(gh, ("minor", 2, "A nit."), points=[point], names=names) == "done"
    assert [r["state"] for r in bot_reviews(gh)] == ["COMMENTED"]


def test_a_retry_with_no_leg_run_fresh_posts_no_follow_up(gh):
    forced = {"forced_out": ["sage"]}
    assert act(gh, artifact(("problem", 2, "Nothing guards it."), results={**RESULTS, "sage": None}, **forced)) == "incomplete"
    # The retry reuses Grok and Claude, and the judge places the same problem a line away
    reused = {"reused": {leg: {**RESULTS[leg], "reused": True} for leg in ("grok", "claude")}}
    files = artifact(("problem", 3, "Nothing guards it."), results=dict.fromkeys(RESULTS), **forced, **reused)
    assert act(gh, files, asked(attempt=2)) == "incomplete"
    assert len(bot_reviews(gh)) == 1 and not issue_posts(gh)


def test_a_partial_review_that_says_it_isnt_ready_to_merge_is_posted(gh):
    files = artifact(("problem", 2, "Nothing guards it."), results={**RESULTS, "sage": {"status": "timeout"}},
                     review="Thanks @carol! This isn't ready to merge yet: see below.")
    assert act(gh, files) == "incomplete"
    (review,) = bot_reviews(gh)
    assert "This isn't ready to merge yet" in review["body"] and not issue_posts(gh)


def test_a_refusal_other_than_a_token_posts_the_fixed_line_once(gh):
    files = artifact(("problem", 2, "Nothing guards it."), results={**RESULTS, "sage": {"status": "timeout"}}, review="Thanks @carol! Looks good.")
    assert act(gh, files) == "incomplete"
    assert not bot_reviews(gh) and [c["body"] for c in issue_posts(gh)] == [LINE]
    assert gh.discord == ["Bot-MArley: a review was refused and not posted (approval): https://github.com/music-assistant/server/pull/1"]
    assert entry(gh)["outcome"] == "incomplete" and entry(gh)["posted"] == [issue_posts(gh)[0]["html_url"]]
    assert f"results/server-1-{H}-posted.json" not in gh.results
    assert act(gh, files, asked(attempt=2)) == "incomplete"
    assert [c["body"] for c in issue_posts(gh)] == [LINE] and not bot_reviews(gh)


def test_the_last_attempts_line_doesnt_say_it_will_be_tried_again(gh):
    crashed = {leg: {"status": "crash"} for leg in RESULTS}
    assert act(gh, artifact(results=crashed, judge=False), asked(last=True)) == "incomplete"
    assert [c["body"] for c in issue_posts(gh)] == [f"{NOTE}\n\n@carol I couldn't finish the review of this commit.\n\n{pr.marker(RID, H, 'line')}"]


def test_a_link_line_is_posted_when_the_approvals_reasons_cant_be_cleaned(gh, monkeypatch):
    def refuses(text, people):
        raise review_act.Refused("code")
    monkeypatch.setattr(review_act, "clean", refuses)
    routine_review(gh, f"[PROBLEM] `{P}:2`: Nothing guards it.")
    assert act(gh, artifact(("problem", 2, "Nothing guards it."))) == "done"
    (line,) = issue_posts(gh)
    assert "I have nothing to add to my review of this commit" in line["body"] and line["body"].endswith(pr.marker(RID, H, "link"))


def test_a_login_with_an_underscore_is_a_valid_request():
    review_act.check(asked(by="carol_corp"))


def test_a_push_is_a_valid_request_only_without_comments_or_requester():
    push = {**asked(action="push", by="", comments=[]), "request_id": f"server-1-push-{H[:12]}"}
    review_act.check(push)
    for bad in ({"comments": asked()["comments"]}, {"requested_by": "carol"}, {"request_id": "server-1-push-bbbbbbbbbbbb"}):
        with pytest.raises(RuntimeError, match="^the request isn't valid$"):
            review_act.check({**push, **bad})
    with pytest.raises(RuntimeError, match="^the request isn't valid$"):
        review_act.check({**asked(by="", comments=[]), "requested_by": ""})


# ---- independent re-review fixes ----

def test_a_waived_minor_inline_doesnt_waive_a_problem_at_its_place(gh):
    files = artifact(("problem", 2, "Nothing guards it."), ("minor", 2, "Rename it."),
                     inline=[{"file": P, "line": 2, "body": "[MINOR] Rename it.", "suggestion": None}])
    assert act(gh, files) == "done"
    (raised,) = [c for c in gh.review_comments["server"] if c["user"]["id"] == pr.BOT_ID]
    gh.add(comment(20, "server", 1, "Naming is fine as it is.", login="alice", minutes_ago=-1, kind="review", reply_to=raised["id"]))
    names = [f"review-{raised['id']}", "review-20"]
    point = {"point": "Rename it.", "raised_by": names[:1], "settled_by": names[1:], "status": "waived"}
    assert second_request(gh, ("minor", 2, "A nit."), points=[point], names=names) == "done"
    assert [r["state"] for r in bot_reviews(gh)] == ["COMMENTED"]



def test_a_new_critical_with_no_fresh_leg_isnt_called_nothing_to_add(gh):
    assert act(gh, artifact(("problem", 2, "Nothing guards it."))) == "done"
    assert second_request(gh, ("problem", 2, "Nothing guards it."), ("critical", 5, "It crashes.")) == "done"
    assert [r["state"] for r in bot_reviews(gh)] == ["COMMENTED"]
    (line,) = issue_posts(gh)
    assert "nothing to add" not in line["body"] and line["body"].endswith(pr.marker("server-1-issue-9", H, "link"))
    assert "checks weren't run again" in line["body"]


# ---- pushes: the hourly rules ----

PUSH_RID = f"server-1-push-{H[:12]}"
GATE = f"POST repos/{TRIAGE}/dispatches"


def pushed(head=H, attempt=1):
    """The gate's push request for this head: nobody asked."""
    return {"repo": "server", "pr": 1, "action": "push", "head_sha": head, "requested_by": "", "comments": [],
            "request_id": f"server-1-push-{head[:12]}", "attempt": attempt, "last": False}


def push_files(*decided, head=H, **more):
    return artifact(*decided, rid=f"server-1-push-{head[:12]}", head=head, **more)


@pytest.mark.parametrize("changed", [False, True])
def test_covered_push_preserves_the_posted_judge_and_retries_if_talk_changed(gh, changed):
    context = "b" * 64
    assert act(gh, artifact(context=context)) == "done"
    saved = copy.deepcopy(gh.results)
    discussion = review_gather.discussion_digest(respond_gather.load_talk(pushed(), "bot"))
    if changed:
        gh.add(comment(99, "server", 1, "I tested on a device.", login="carol"))
    files = push_files(context=context, discussion=discussion, covered_by=RID, judge=False, reused=RESULTS)
    assert act(gh, files, pushed()) == ("incomplete" if changed else "done")
    assert gh.results == saved and len(gh.posted) == 1
    assert entry(gh, PUSH_RID)["covered_by"] == RID and GATE in gh.calls


def reviewed_before(gh, *decided):
    """carol's review request on the earlier head OLD, which the PR has moved on from to H by merging the base in."""
    gh.prs[KEY]["head"]["sha"] = OLD
    assert act(gh, artifact(*decided, head=OLD), asked(head=OLD)) == "done"
    gh.prs[KEY]["head"]["sha"] = H
    return len(gh.posted)


def test_a_push_whose_judge_failed_posts_nothing_at_all(gh):
    files = push_files()
    files["judge.json"] = {"status": "timeout"}
    assert act(gh, files, pushed()) == "incomplete"
    assert gh.posted == [] and not bot_reviews(gh) and not issue_posts(gh)
    assert entry(gh, PUSH_RID)["outcome"] == "incomplete" and entry(gh, PUSH_RID)["posted"] == []
    assert GATE in gh.calls and POLLER not in gh.calls


def test_a_push_with_no_leg_ok_posts_nothing_at_all(gh):
    files = push_files(results={leg: {"status": "crash"} for leg in RESULTS}, judge=False)
    assert act(gh, files, pushed()) == "incomplete"
    assert gh.posted == [] and not issue_posts(gh)


def test_a_push_whose_text_is_refused_posts_no_fixed_line(gh):
    files = push_files(("problem", 2, "Nothing guards it."), results={**RESULTS, "sage": {"status": "timeout"}}, review="Thanks @carol! Looks good.")
    assert act(gh, files, pushed()) == "incomplete"
    assert gh.posted == [] and not bot_reviews(gh) and not issue_posts(gh)
    assert gh.discord == ["Bot-MArley: a review was refused and not posted (approval): https://github.com/music-assistant/server/pull/1"]


def another_requests_review(gh):
    assert act(gh, artifact(("problem", 2, "Nothing guards it."))) == "done"


def the_routines_approval(gh):
    routine_review(gh, "Looks good.", state="APPROVED")


@pytest.mark.parametrize("earlier", [another_requests_review, the_routines_approval])
def test_a_push_on_a_head_reviewed_elsewhere_posts_nothing(gh, earlier):
    earlier(gh)
    posted, reviews = len(gh.posted), len(bot_reviews(gh))
    assert act(gh, push_files(("critical", 3, "It crashes on start.")), pushed()) == "done"
    assert len(gh.posted) == posted and len(bot_reviews(gh)) == reviews and not issue_posts(gh)
    assert entry(gh, PUSH_RID)["outcome"] == "done" and entry(gh, PUSH_RID)["posted"] == []
    assert GATE in gh.calls and POLLER not in gh.calls


def test_a_push_retry_adds_at_most_one_follow_up_of_new_findings_to_its_own_review(gh):
    files = push_files(("problem", 2, "Nothing guards it."), results={**RESULTS, "sage": {"status": "timeout"}})
    assert act(gh, files, pushed()) == "incomplete"
    files = push_files(("problem", 2, "Nothing guards it, still."), ("critical", 3, "It crashes on start."))
    assert act(gh, files, pushed(attempt=2)) == "done"
    first, followup = bot_reviews(gh)
    assert first["body"].endswith(pr.marker(PUSH_RID, H, "review")) and followup["body"].endswith(pr.marker(PUSH_RID, H, "followup-1"))
    assert followup["body"].startswith(f"{NOTE}\n\n{review_act.ADDS}\n")
    assert "It crashes on start." in followup["body"] and "Nothing guards it" not in followup["body"]
    assert act(gh, files, pushed(attempt=3)) == "done"
    assert len(bot_reviews(gh)) == 2 and not issue_posts(gh)


def test_a_base_only_push_whose_findings_were_all_listed_on_an_earlier_head_posts_nothing(gh):
    # The request's review on OLD listed P:2 in its text; the routine's inline [CRITICAL] on another head is at P:3
    posted = reviewed_before(gh, ("problem", 2, "Nothing guards it."))
    raised = comment(70, "server", 1, "[CRITICAL] It crashes on start.", kind="review")
    raised.update(user=dict(BOT), path=P, line=3, original_line=3, commit_id="d" * 40, original_commit_id="d" * 40)
    gh.add(raised)
    files = push_files(("problem", 2, "Nothing guards it."), ("critical", 3, "It crashes on start."), base_only=True)
    assert act(gh, files, pushed()) == "done"
    assert len(gh.posted) == posted and not [r for r in bot_reviews(gh) if r["commit_id"] == H] and not issue_posts(gh)
    assert entry(gh, PUSH_RID)["outcome"] == "done"


def test_a_base_only_push_whose_finding_the_routine_listed_in_a_review_on_an_earlier_head_posts_nothing(gh):
    routine_review(gh, f"[PROBLEM] `{P}:2`: Nothing guards it.", head=OLD)
    files = push_files(("problem", 2, "Nothing guards it."), base_only=True)
    assert act(gh, files, pushed()) == "done"
    assert gh.posted == [] and not [r for r in bot_reviews(gh) if r["commit_id"] == H] and not issue_posts(gh)
    assert entry(gh, PUSH_RID)["outcome"] == "done"


def listed_in_acts_log(gh):
    reviewed_before(gh, ("problem", 25, "Nothing guards it."))


def listed_inline(gh):
    raised = comment(70, "server", 1, "[PROBLEM] Nothing guards it.", kind="review")
    raised.update(user=dict(BOT), path=P, line=25, original_line=25, commit_id=OLD, original_commit_id=OLD)
    gh.add(raised)


def listed_in_a_routine_review(gh):
    routine_review(gh, f"Requested changes:\n\n1. [PROBLEM] Nothing guards it ([`{P}:25`](https://github.com/music-assistant/server/pull/1)).",
                   head=OLD)


def base_only_followups(gh, *decided):
    """The base-only push's posts on H, after it ran with these findings."""
    assert act(gh, push_files(*decided, base_only=True), pushed()) == "done"
    return [r for r in bot_reviews(gh) if r["commit_id"] == H]


@pytest.mark.parametrize("listed", [listed_in_acts_log, listed_inline, listed_in_a_routine_review])
def test_a_base_only_push_whose_finding_moved_lines_in_a_file_listed_before_posts_nothing(gh, listed):
    listed(gh)
    assert base_only_followups(gh, ("problem", 2, "Nothing guards it.")) == [] and not issue_posts(gh)


def test_a_base_only_push_with_a_finding_in_a_file_no_earlier_head_listed_posts_its_follow_up(gh):
    listed_in_a_routine_review(gh)
    other = "music_assistant/providers/demo/b.py"
    files = push_files(("problem", 2, "Nothing guards it."), ("problem", 7, "It never closes."), base_only=True)
    files["judge.json"]["answer"]["decisions"][1]["file"] = other
    assert act(gh, files, pushed()) == "done"
    (followup,) = [r for r in bot_reviews(gh) if r["commit_id"] == H]
    assert followup["body"].startswith(f"{NOTE}\n\n{review_act.BASE_ADDS}\n")
    assert f"`{other}:7`" in followup["body"] and "Nothing guards it" not in followup["body"]


def test_a_place_a_bot_review_mentions_only_in_prose_isnt_listed(gh):
    routine_review(gh, f"Thanks! I read `{P}:2` and {P}:2 closely: it looks fine.", head=OLD)
    (followup,) = base_only_followups(gh, ("problem", 2, "Nothing guards it."))
    assert "Nothing guards it." in followup["body"]


def test_a_bot_review_that_was_never_submitted_lists_nothing(gh):
    routine_review(gh, f"[PROBLEM] `{P}:2`: Nothing guards it.", head=OLD)
    gh.reviews[KEY][-1].update(state="PENDING", submitted_at=None)
    (followup,) = base_only_followups(gh, ("problem", 2, "Nothing guards it."))
    assert "Nothing guards it." in followup["body"]


@pytest.mark.parametrize("listed", [listed_in_acts_log, listed_inline, listed_in_a_routine_review])
def test_an_earlier_problem_in_the_file_doesnt_hide_a_new_critical(gh, listed):
    listed(gh)
    (followup,) = base_only_followups(gh, ("critical", 3, "It crashes on start."))
    assert "It crashes on start." in followup["body"]


def test_a_base_only_push_is_never_approved(gh):
    posted = reviewed_before(gh, ("problem", 2, "Nothing guards it."))
    assert act(gh, push_files(("minor", 2, "A nit."), base_only=True), pushed()) == "done"
    assert len(gh.posted) == posted and not [r for r in bot_reviews(gh) if r["commit_id"] == H]


def test_a_base_only_push_with_a_new_critical_posts_one_follow_up(gh):
    reviewed_before(gh, ("problem", 2, "Nothing guards it."))
    files = push_files(("problem", 2, "Nothing guards it."), ("critical", 3, "It crashes on start."), base_only=True)
    assert act(gh, files, pushed()) == "done"
    (followup,) = [r for r in bot_reviews(gh) if r["commit_id"] == H]
    assert followup["state"] == "COMMENTED" and followup["body"].endswith(pr.marker(PUSH_RID, H, "followup-1"))
    assert followup["body"].startswith(f"{NOTE}\n\n{review_act.BASE_ADDS}\n")
    assert "It crashes on start." in followup["body"] and "Nothing guards it" not in followup["body"] and JUDGE_REVIEW not in followup["body"]
    assert act(gh, files, pushed(attempt=2)) == "done"
    assert len([r for r in bot_reviews(gh) if r["commit_id"] == H]) == 1 and not issue_posts(gh)


def test_a_push_that_isnt_base_only_reviews_the_new_head_whole(gh):
    reviewed_before(gh, ("problem", 2, "Nothing guards it."))
    assert act(gh, push_files(("problem", 2, "Nothing guards it.")), pushed()) == "done"
    (review,) = [r for r in bot_reviews(gh) if r["commit_id"] == H]
    assert review["body"].endswith(pr.marker(PUSH_RID, H, "review")) and JUDGE_REVIEW in review["body"]


def test_a_push_whose_head_moved_posts_nothing_and_wakes_the_gate(gh):
    gh.prs[KEY]["head"]["sha"] = NEW
    assert act(gh, push_files(("critical", 3, "It crashes on start.")), pushed()) == "moved"
    assert gh.posted == [] and not bot_reviews(gh) and not issue_posts(gh)
    assert GATE in gh.calls and POLLER not in gh.calls


def test_a_push_on_a_draft_posts_nothing(gh):
    gh.prs[KEY]["draft"] = True
    assert act(gh, push_files(("critical", 3, "It crashes on start.")), pushed()) == "done"
    assert gh.posted == [] and not bot_reviews(gh) and not issue_posts(gh)
    assert entry(gh, PUSH_RID)["outcome"] == "done"
    assert GATE in gh.calls and POLLER not in gh.calls


def test_a_push_that_posts_wakes_the_gate_and_a_request_never_does(gh):
    assert act(gh, push_files(("problem", 2, "Nothing guards it.")), pushed()) == "done"
    assert bot_reviews(gh)[0]["body"].endswith(pr.marker(PUSH_RID, H, "review"))
    assert gh.calls.count(GATE) == 1 and POLLER not in gh.calls
    assert act(gh, artifact(results={leg: {"status": "crash"} for leg in RESULTS}, judge=False)) == "incomplete"
    assert gh.calls.count(GATE) == 1 and POLLER in gh.calls


def test_start_gate_sends_the_push_event_and_never_raises(monkeypatch, capsys):
    sent = []
    monkeypatch.setattr(pr, "api", lambda method, path, token, body=None, **kw: sent.append((method, path, token, body)) or {})
    review_act.start_gate(TRIAGE, "state")
    assert sent == [("POST", f"repos/{TRIAGE}/dispatches", "state", {"event_type": "bot-push"})]

    def fails(*args, **kwargs):
        raise RuntimeError("no")
    monkeypatch.setattr(pr, "api", fails)
    review_act.start_gate(TRIAGE, "state")
    monkeypatch.setattr(pr, "api", lambda *args, **kwargs: None)
    review_act.start_gate(TRIAGE, "state")
    assert "gate" in capsys.readouterr().out


# ---- refreshes: judged again with the saved legs, nothing posted ----

REFRESH_RID = f"server-1-refresh-{H[:12]}-2612051815"


def refreshed(head=H, attempt=1):
    """The gate's refresh request for this head: nobody asked."""
    return {"repo": "server", "pr": 1, "action": "refresh", "head_sha": head, "requested_by": "", "comments": [],
            "request_id": f"server-1-refresh-{head[:12]}-2612051815", "attempt": attempt, "last": False}


def refresh_files(mem, *decided, **more):
    files = artifact(*decided, rid=REFRESH_RID, comments=[{"id": "issue-5", "role": "maintainer"}, {"id": "review-6", "role": "maintainer"}], **more)
    files["judge.json"]["answer"]["memory_candidates"] = CANDIDATES
    return files


def test_a_refresh_is_a_valid_request_only_without_comments_or_requester():
    refresh = refreshed()
    review_act.check(refresh)
    for bad in ({"comments": asked()["comments"]}, {"requested_by": "carol"}):
        with pytest.raises(RuntimeError, match="^the request isn't valid$"):
            review_act.check({**refresh, **bad})


def test_refresh_posts_nothing(mem):
    files = refresh_files(mem, ("problem", 2, "Nothing guards it."), ("critical", 3, "It crashes on start."))
    assert act(mem, files, refreshed()) == "done"
    assert mem.posted == [] and not bot_reviews(mem) and not issue_posts(mem)
    found = entry(mem, REFRESH_RID)
    assert found["action"] == "refresh" and found["outcome"] == "done" and found["posted"] == [] and found["blocked"]
    assert found["memory"] == [] and mem.proposed == []
    assert GATE not in mem.calls and POLLER not in mem.calls and mem.discord == []
    assert f"results/server-1-{H}-judge.json" in mem.results


def test_refresh_on_moved_head_ends_moved(gh):
    gh.prs[KEY]["head"]["sha"] = NEW
    assert act(gh, artifact(("problem", 2, "Nothing guards it."), rid=REFRESH_RID), refreshed()) == "moved"
    assert gh.posted == [] and not bot_reviews(gh) and not issue_posts(gh)
    assert entry(gh, REFRESH_RID)["outcome"] == "moved" and GATE not in gh.calls and POLLER not in gh.calls


def test_refresh_with_failed_judge_is_incomplete(gh):
    files = artifact(rid=REFRESH_RID)
    files["judge.json"] = {"status": "timeout"}
    assert act(gh, files, refreshed()) == "incomplete"
    assert gh.posted == [] and not issue_posts(gh) and gh.discord == []
    assert entry(gh, REFRESH_RID)["outcome"] == "incomplete"
    assert GATE not in gh.calls and POLLER not in gh.calls


def test_refresh_on_closed_pr_is_quiet(gh):
    gh.prs[KEY].update(state="closed", merged_at="2026-01-01T00:00:00Z")
    assert act(gh, artifact(rid=REFRESH_RID), refreshed()) == "done"
    assert gh.posted == [] and not issue_posts(gh) and gh.discord == []
    assert GATE not in gh.calls and POLLER not in gh.calls


JUDGE_PATH = f"results/server-1-{H}-judge.json"
SAVED_JUDGE = {"status": "ok", "model": "m", "head_sha": H, "answer": {"saved": True}}


def failed_judge(rid):
    files = artifact(rid=rid)
    files["judge.json"] = {"status": "timeout"}
    return files


def test_a_refresh_with_a_failed_judge_keeps_the_saved_ok_judge(gh):
    gh.results[JUDGE_PATH] = dict(SAVED_JUDGE)
    assert act(gh, failed_judge(REFRESH_RID), refreshed()) == "incomplete"
    assert gh.results[JUDGE_PATH] == SAVED_JUDGE


def test_a_refresh_with_a_failed_judge_keeps_the_saved_ok_writer_with_it(gh):
    writer_path = f"results/server-1-{H}-writer.json"
    saved = {"status": "ok", "model": "w", "head_sha": H}
    gh.results[JUDGE_PATH], gh.results[writer_path] = dict(SAVED_JUDGE), dict(saved)
    files = failed_judge(REFRESH_RID)
    files["writer.json"] = {"status": "timeout"}
    assert act(gh, files, refreshed()) == "incomplete"
    assert gh.results[JUDGE_PATH] == SAVED_JUDGE and gh.results[writer_path] == saved


def test_a_refresh_without_a_legs_result_saves_nothing_of_it(gh):
    claude_path = f"results/server-1-{H}-claude.json"
    gh.results[claude_path] = saved = {"status": "failed", "model": "m", "head_sha": H, "error": "timeout", "findings": []}
    reused = {leg: {**RESULTS[leg], "reused": True} for leg in ("grok", "sage")}
    files = artifact(("problem", 2, "Nothing guards it."), rid=REFRESH_RID, results={"grok": None, "sage": None, "claude": None}, reused=reused)
    assert act(gh, files, refreshed()) == "done"
    assert gh.results[claude_path] == saved and claude_path not in gh.result_puts
    assert entry(gh, REFRESH_RID)["legs"] == {"claude": "no-run", "grok": "ok", "sage": "ok"} and gh.discord == []


def test_a_refresh_with_a_failed_judge_and_none_saved_saves_the_failed_one(gh):
    assert act(gh, failed_judge(REFRESH_RID), refreshed()) == "incomplete"
    assert gh.results[JUDGE_PATH]["status"] == "failed" and gh.results[JUDGE_PATH]["error"] == "timeout"


def test_a_push_with_a_failed_judge_replaces_the_saved_ok_judge(gh):
    gh.results[JUDGE_PATH] = dict(SAVED_JUDGE)
    assert act(gh, failed_judge(PUSH_RID), pushed()) == "incomplete"
    assert gh.results[JUDGE_PATH]["status"] == "failed"


DEPENDABOT = {"login": "dependabot[bot]", "id": 99, "type": "Bot"}
UV_HUNK = {"filename": "uv.lock", "status": "modified", "patch": '@@ -1,3 +1,3 @@\n name = "aiohttp"\n-version = "3.9.1"\n+version = "3.9.2"\n'}


def a_bump(gh, shadow, title="Bump aiohttp from 3.9.1 to 3.9.2", runs=("success",), monkeypatch=None):
    """server#1 as a dependabot bump with a clean lockfile hunk, its check runs, and TRIAGE_BY set or not."""
    request = other_pr(gh, "server", DEPENDABOT)
    gh.prs[KEY]["title"] = title
    gh.files[KEY] = [UV_HUNK]
    gh.check_runs[f"server@{H}"] = [{"status": "completed", "conclusion": conclusion} for conclusion in runs]
    if shadow:
        monkeypatch.setenv("TRIAGE_BY", "shadow")
    return request


def test_shadow_bump_entry_says_whether_it_would_approve(gh, monkeypatch):
    request = a_bump(gh, True, monkeypatch=monkeypatch)
    act(gh, artifact(("minor", 2, "A nit."), rid=request["request_id"], backport_applies=True), request)
    saved = entry(gh, request["request_id"])
    assert saved["bump"] == {"approve": True, "why": [], "kinds": {"aiohttp": "patch"}} and saved["backport_applies"] is True
    assert saved["blocked"] == [review_act.NOT_HERE]
    (review,) = [r for r in gh.reviews[KEY] if r["user"]["id"] == pr.BOT_ID]
    assert review["state"] == "COMMENTED"


def test_shadow_bump_entry_gives_the_reasons_it_would_not(gh, monkeypatch):
    request = a_bump(gh, True, title="Bump aiohttp from 3.9.1 to 4.0.0", runs=("failure",), monkeypatch=monkeypatch)
    gh.files[KEY] = [{**UV_HUNK, "patch": UV_HUNK["patch"].replace("3.9.2", "4.0.0")}]
    act(gh, artifact(("minor", 2, "A nit."), rid=request["request_id"]), request)
    saved = entry(gh, request["request_id"])
    assert saved["bump"] == {"approve": False, "why": ["aiohttp is a major bump: a human decides", "CI isn't green"], "kinds": {"aiohttp": "major"}}
    assert saved["backport_applies"] is None


def test_shadow_bump_that_the_review_blocks_would_not_be_approved(gh, monkeypatch):
    request = a_bump(gh, True, monkeypatch=monkeypatch)
    files = artifact(("critical", 2, "It crashes."), rid=request["request_id"])
    act(gh, files, request)
    saved = entry(gh, request["request_id"])
    assert saved["bump"]["approve"] is False and saved["bump"]["why"] == [review_act.NOT_READY]


def test_a_person_s_pr_has_no_bump_field_in_shadow(gh, monkeypatch):
    monkeypatch.setenv("TRIAGE_BY", "shadow")
    act(gh, artifact(("minor", 2, "A nit."), backport_applies=False))
    saved = entry(gh)
    assert "bump" not in saved and saved["backport_applies"] is False


def test_no_4c_fields_outside_shadow(gh, monkeypatch):
    monkeypatch.delenv("TRIAGE_BY", raising=False)
    request = a_bump(gh, False)
    act(gh, artifact(("minor", 2, "A nit."), rid=request["request_id"], backport_applies=True), request)
    saved = entry(gh, request["request_id"])
    assert "bump" not in saved and "backport_applies" not in saved
    assert not any("check-runs" in call for call in gh.calls)


def test_shadow_bump_whose_ci_cant_be_read_still_posts_the_review(gh, monkeypatch):
    request = a_bump(gh, True, monkeypatch=monkeypatch)
    gh.broken.add(f"GET repos/music-assistant/server/commits/{H}/check-runs")
    assert act(gh, artifact(("minor", 2, "A nit."), rid=request["request_id"]), request) == "done"
    assert entry(gh, request["request_id"])["bump"] == {"approve": False, "why": ["CI can't be read"], "kinds": {"aiohttp": "patch"}}
    assert len([r for r in gh.reviews[KEY] if r["user"]["id"] == pr.BOT_ID]) == 1


def test_a_shadow_bump_check_that_raises_never_stops_the_review(gh, monkeypatch, capsys):
    request = a_bump(gh, True, monkeypatch=monkeypatch)

    def broken(*args):
        raise ValueError("text from the PR")

    monkeypatch.setattr(review_act, "bump_of", broken)
    assert act(gh, artifact(("minor", 2, "A nit."), rid=request["request_id"], backport_applies=True), request) == "done"
    saved = entry(gh, request["request_id"])
    assert "bump" not in saved and "backport_applies" not in saved
    assert len([r for r in gh.reviews[KEY] if r["user"]["id"] == pr.BOT_ID]) == 1
    out = capsys.readouterr()
    assert "ValueError" in out.out + out.err and "text from the PR" not in out.out + out.err


def test_a_wrong_triage_never_stops_a_live_review(gh, monkeypatch):
    monkeypatch.delenv("TRIAGE_BY", raising=False)
    files = artifact()
    files["judge.json"]["answer"]["triage"]["device"] = "Sonos\n```\n<img src=x>"
    assert act(gh, files) == "done"
    assert len(bot_reviews(gh)) == 1 and entry(gh)["judge"] == "ok"
    assert gh.results[JUDGE_PATH]["status"] == "ok" and "triage" not in gh.results[JUDGE_PATH]["answer"]


# ---- a late approval, while TRIAGE_BY is github ----

@pytest.fixture
def by_github(mem, monkeypatch):
    """mem, with Actions taking the hourly actions."""
    monkeypatch.setenv("TRIAGE_BY", "github")
    return mem


def approvals(gh):
    return [r for r in bot_reviews(gh) if r["state"] == "APPROVED"]


def hourly(gh, kind, *decided):
    """A push's or a refresh's request on H and its files."""
    if kind == "push":
        return pushed(), push_files(*decided)
    return refreshed(), refresh_files(gh, *decided)


def test_refresh_approves_a_confirmed_head(by_github):
    gh = by_github
    routine_review(gh, "The review.")
    assert act(gh, refresh_files(gh, ("minor", 2, "A nit.")), refreshed()) == "done"
    assert [body["event"] for _, body in gh.posted] == ["APPROVE"]
    (approval,) = approvals(gh)
    assert approval["body"].endswith(pr.marker(REFRESH_RID, H, "approval"))
    found = entry(gh, REFRESH_RID)
    assert found["outcome"] == "done" and found["posted"] == [approval["html_url"]]
    assert found["memory"] == [] and gh.proposed == []
    assert GATE not in gh.calls and POLLER not in gh.calls
    # The head has the bot's approval now: a push on it adds nothing
    assert act(gh, push_files(("minor", 2, "A nit.")), pushed()) == "done"
    assert len(gh.posted) == 1


def test_push_on_a_routine_reviewed_head_approves(by_github):
    gh = by_github
    routine_review(gh, "The review.")
    assert act(gh, push_files(("minor", 2, "A nit.")), pushed()) == "done"
    (approval,) = approvals(gh)
    assert approval["body"].endswith(pr.marker(PUSH_RID, H, "approval")) and entry(gh, PUSH_RID)["posted"] == [approval["html_url"]]


def test_a_push_retry_approves_once_every_leg_is_ok(by_github):
    gh = by_github
    assert act(gh, push_files(("minor", 2, "A nit."), results={**RESULTS, "sage": {"status": "timeout"}}), pushed()) == "incomplete"
    assert act(gh, push_files(("minor", 2, "A nit.")), pushed(attempt=2)) == "done"
    review, approval = bot_reviews(gh)
    assert review["state"] == "COMMENTED" and approval["state"] == "APPROVED"
    assert approval["body"].endswith(pr.marker(PUSH_RID, H, "approval"))


@pytest.mark.parametrize("kind", ["push", "refresh"])
def test_late_approval_only_once(by_github, kind):
    gh = by_github
    routine_review(gh, "Looks good.", state="APPROVED")
    request, files = hourly(gh, kind, ("minor", 2, "A nit."))
    assert act(gh, files, request) == "done"
    assert gh.posted == [] and len(bot_reviews(gh)) == 1 and not issue_posts(gh)


@pytest.mark.parametrize("kind", ["push", "refresh"])
def test_bump_never_late_approved(by_github, kind):
    gh = by_github
    a_bump(gh, False)
    routine_review(gh, "The review.")
    request, files = hourly(gh, kind, ("minor", 2, "A nit."))
    assert act(gh, files, request) == "done"
    assert gh.posted == [] and not approvals(gh)
    found = entry(gh, request["request_id"])
    assert found["blocked"] == [review_act.NOT_HERE] and found["bump"] == {"approve": True, "why": [], "kinds": {"aiohttp": "patch"}}


def test_a_base_only_push_is_never_late_approved(by_github):
    gh = by_github
    routine_review(gh, "The review.")
    assert act(gh, push_files(("minor", 2, "A nit."), base_only=True), pushed()) == "done"
    assert gh.posted == [] and not approvals(gh)
    # A refresh of the head may approve it
    assert act(gh, refresh_files(gh, ("minor", 2, "A nit.")), refreshed()) == "done"
    assert len(approvals(gh)) == 1


def a_draft(gh):
    gh.prs[KEY]["draft"] = True


def a_moved_head(gh):
    gh.prs[KEY]["head"]["sha"] = NEW


@pytest.mark.parametrize("how", [muted_pr, a_draft, a_moved_head])
@pytest.mark.parametrize("kind", ["push", "refresh"])
def test_a_muted_draft_or_moved_head_gets_no_late_approval(by_github, kind, how):
    gh = by_github
    routine_review(gh, "The review.")
    how(gh)
    request, files = hourly(gh, kind, ("minor", 2, "A nit."))
    act(gh, files, request)
    assert gh.posted == [] and not approvals(gh) and not issue_posts(gh)


ROUTINE_PROBLEM = f"Requested changes:\n\n1. [PROBLEM] Nothing guards it ([`{P}:2`](https://github.com/music-assistant/server/pull/1))."


@pytest.mark.parametrize("kind", ["push", "refresh"])
def test_routine_open_finding_blocks_late_approval(by_github, kind):
    gh = by_github
    routine_review(gh, ROUTINE_PROBLEM)
    request, files = hourly(gh, kind, ("minor", 2, "A nit."))
    assert act(gh, files, request) == "done"
    assert gh.posted == [] and not approvals(gh) and not issue_posts(gh)


@pytest.mark.parametrize("severity, approves", [("PROBLEM", True), ("CRITICAL", False)])
def test_a_routine_finding_a_team_member_waived_doesnt_block_late_approval(by_github, severity, approves):
    gh = by_github
    routine_review(gh, ROUTINE_PROBLEM.replace("[PROBLEM]", f"[{severity}]"))
    raised = comment(70, "server", 1, f"[{severity}] Nothing guards it.", kind="review")
    raised.update(user=dict(BOT), path=P, line=2, original_line=2, commit_id=H, original_commit_id=H)
    gh.add(raised)
    gh.add(comment(20, "server", 1, "That can't happen here, fine as it is.", login="alice", minutes_ago=-1, kind="review", reply_to=70))
    files = refresh_files(gh, ("minor", 2, "A nit."))
    files["judge.json"]["answer"]["human_points"] = [{"point": "Nothing guards it.", "raised_by": ["review-70"], "settled_by": ["review-20"],
                                                      "status": "waived"}]
    files["gathered.json"]["comments"] += [{"id": "review-70", "role": "other"}, {"id": "review-20", "role": "maintainer"}]
    assert act(gh, files, refreshed()) == "done"
    assert len(approvals(gh)) == (1 if approves else 0)


def test_refresh_without_a_bot_review_doesnt_approve(by_github):
    gh = by_github
    assert act(gh, refresh_files(gh, ("minor", 2, "A nit.")), refreshed()) == "done"
    assert gh.posted == [] and not bot_reviews(gh) and not issue_posts(gh)


@pytest.mark.parametrize("kind", ["push", "refresh"])
def test_dismissed_bot_approval_is_not_renewed(by_github, kind):
    gh = by_github
    routine_review(gh, "The review.")
    routine_review(gh, "Looks good.", state="APPROVED")
    gh.reviews[KEY][-1]["state"] = "DISMISSED"
    request, files = hourly(gh, kind, ("minor", 2, "A nit."))
    assert act(gh, files, request) == "done"
    assert gh.posted == [] and not approvals(gh) and not issue_posts(gh)


@pytest.mark.parametrize("by", ["shadow", None])
def test_without_github_a_refresh_posts_nothing(mem, monkeypatch, by):
    if by:
        monkeypatch.setenv("TRIAGE_BY", by)
    else:
        monkeypatch.delenv("TRIAGE_BY", raising=False)
    routine_review(mem, "The review.")
    assert act(mem, refresh_files(mem, ("minor", 2, "A nit.")), refreshed()) == "done"
    assert mem.posted == [] and len(bot_reviews(mem)) == 1 and not issue_posts(mem)
    found = entry(mem, REFRESH_RID)
    assert found["outcome"] == "done" and found["posted"] == [] and found["blocked"] == [] and found["memory"] == [] and mem.proposed == []
    assert GATE not in mem.calls and POLLER not in mem.calls


# ---- frontend and models (rulings U1, U2, U3; pre-flight E1) ----

def into_main(gh, repo, files=None):
    """repo#1 by carol into main, like server#1, changing only what an approval there may touch."""
    key = f"{repo}#1"
    gh.prs[key] = copy.deepcopy(gh.prs[KEY])
    gh.prs[key]["base"] = {"ref": "main", "repo": {"name": repo}}
    gh.files[key] = files or (["src/a.ts"] if repo == "frontend" else ["music_assistant_models/a.py"])
    gh.diffs[key] = DIFF
    return key


def pushed_on(repo):
    return {**pushed(), "repo": repo, "request_id": f"{repo}-1-push-{H[:12]}"}


def reviews_on(gh, key):
    return [r for r in gh.reviews.get(key, []) if r["user"]["id"] == pr.BOT_ID]


def entry_on(gh, repo, rid):
    return responses.find(gh.responses.get(f"{repo}-1", []), rid)


def test_a_frontend_push_approves(gh):
    key = into_main(gh, "frontend")
    request = pushed_on("frontend")
    assert act(gh, artifact(("minor", 2, "A nit."), rid=request["request_id"]), request) == "done"
    [review] = reviews_on(gh, key)
    assert review["state"] == "APPROVED" and entry_on(gh, "frontend", request["request_id"])["blocked"] == []


def test_a_frontend_push_touching_package_json_isnt_approved(gh):
    key = into_main(gh, "frontend", ["src/a.ts", "package.json"])
    request = pushed_on("frontend")
    assert act(gh, artifact(("minor", 2, "A nit."), rid=request["request_id"]), request) == "done"
    [review] = reviews_on(gh, key)
    assert review["state"] == "COMMENTED"
    assert entry_on(gh, "frontend", request["request_id"])["blocked"] == ["package.json is outside src, tests, public, docs and README.md"]


def test_a_models_push_is_refused_without_a_request(gh):
    key = into_main(gh, "models")
    request = pushed_on("models")
    assert act(gh, artifact(("minor", 2, "A nit."), rid=request["request_id"]), request) == "done"
    [review] = reviews_on(gh, key)
    assert review["state"] == "COMMENTED"
    assert entry_on(gh, "models", request["request_id"])["blocked"] == ["models PRs are approved only on their author's request"]


@pytest.mark.parametrize("admin_on, approves", [("models", True), ("server", False)], ids=["models-admin", "server-admin"])
def test_a_models_approve_request_reads_the_prs_own_repo(gh, admin_on, approves):
    key = into_main(gh, "models")
    gh.admin("carol", admin_on)
    asking = comment(9, "models", 1, "@Bot-MArley approve", login="carol", minutes_ago=10)
    asking["issue_url"] = "https://api.github.com/repos/music-assistant/models/issues/1"
    gh.add(asking)
    request = {**asked("approve", cid=9), "repo": "models", "request_id": "models-1-issue-9"}
    assert act(gh, artifact(("minor", 2, "A nit."), rid=request["request_id"]), request) == "done"
    assert "GET repos/music-assistant/models/collaborators/carol/permission" in gh.calls
    [review] = reviews_on(gh, key)
    assert review["state"] == ("APPROVED" if approves else "COMMENTED")
    if approves:
        assert "Approved at @carol's request." in review["body"]


@pytest.mark.parametrize("repo, approves", [("frontend", True), ("models", False)])
@pytest.mark.parametrize("kind", ["push", "refresh"])
def test_a_late_approval_follows_the_repos_rules(by_github, repo, approves, kind):
    gh = by_github
    key = into_main(gh, repo)
    gh.reviews[key] = [{"id": 4000, "body": "> [!NOTE]\n> Posted.\n\nThe review.", "user": dict(BOT), "state": "COMMENTED", "commit_id": H,
                        "submitted_at": gh.now.replace(year=2020).isoformat(), "html_url": f"https://github.com/music-assistant/{repo}/pull/1#pullrequestreview-4000"}]
    if kind == "push":
        request = pushed_on(repo)
    else:
        request = {**refreshed(), "repo": repo, "request_id": f"{repo}-1-refresh-{H[:12]}-2612051815"}
    assert act(gh, artifact(("minor", 2, "A nit."), rid=request["request_id"]), request) == "done"
    assert [r["state"] for r in reviews_on(gh, key)] == ["COMMENTED", *(["APPROVED"] if approves else [])]
    assert entry_on(gh, repo, request["request_id"])["blocked"] == ([] if approves else ["models PRs are approved only on their author's request"])


PLACEMENT_TEXT = "Thanks @carol! Nobody but you has asked for this yet, so it may fit the community catalog better."


def placed(verdict="community", rid=RID, **more):
    """The files for a review of a provider the PR adds, whose judge placed it."""
    files = artifact(rid=rid, new_provider=["demo"], **more)
    files["judge.json"]["answer"]["placement"] = {"verdict": verdict, "signals": ["No demand from others."],
                                                  "comment": PLACEMENT_TEXT if verdict == "community" else ""}
    return files


def test_a_new_provider_for_the_community_catalog_gets_one_comment_instead_of_its_review(gh):
    assert act(gh, placed()) == "done"
    assert not bot_reviews(gh)
    assert [c["body"] for c in issue_posts(gh)] == [f"{NOTE}\n\n{PLACEMENT_TEXT}\n\n{pr.marker(RID, H, 'placement')}"]
    saved = entry(gh)
    assert saved["placement"] == {"verdict": "community", "signals": ["No demand from others."], "held": True}
    assert review_act.PLACEMENT_HELD in saved["blocked"] and saved["outcome"] == "done"


def test_the_placement_question_is_asked_once_while_the_review_is_held(gh):
    act(gh, placed())
    gh.add(comment(6, "server", 1, "@Bot-MArley review", login="carol", minutes_ago=0))
    assert act(gh, placed(rid="server-1-issue-6"), asked(cid=6)) == "done"
    assert not bot_reviews(gh) and len(issue_posts(gh)) == 1
    assert entry(gh, "server-1-issue-6")["placement"]["held"] is True


def test_a_maintainer_asking_for_a_review_after_the_question_lifts_the_hold_for_good(gh):
    act(gh, placed())
    gh.add(comment(7, "server", 1, "@Bot-MArley review", login="alice", minutes_ago=0))
    assert act(gh, placed(rid="server-1-issue-7"), asked(cid=7, by="alice")) == "done"
    assert len(bot_reviews(gh)) == 1 and len(issue_posts(gh)) == 1
    assert entry(gh, "server-1-issue-7")["placement"] == {"verdict": "community", "signals": ["No demand from others."], "held": False, "lifted": True}
    # Later reviews remember it
    gh.add(comment(8, "server", 1, "@Bot-MArley review again", login="carol", minutes_ago=0))
    act(gh, placed(rid="server-1-issue-8"), asked(action="review_again", cid=8))
    assert entry(gh, "server-1-issue-8")["placement"]["held"] is False


def test_a_maintainer_asking_before_the_question_doesnt_lift_the_hold(gh):
    assert act(gh, placed(), asked(by="alice")) == "done"
    assert not bot_reviews(gh) and len(issue_posts(gh)) == 1 and entry(gh)["placement"]["held"] is True


@pytest.mark.parametrize("verdict", ["server", "unsure"])
def test_a_provider_placed_in_the_server_or_unsure_is_reviewed_as_any_pr(gh, verdict):
    assert act(gh, placed(verdict)) == "done"
    assert len(bot_reviews(gh)) == 1 and not issue_posts(gh)
    assert entry(gh)["placement"]["held"] is False and review_act.PLACEMENT_HELD not in entry(gh)["blocked"]


def test_a_placement_on_a_pr_that_adds_no_provider_is_ignored(gh):
    files = placed()
    del files["gathered.json"]["new_provider"]
    assert act(gh, files) == "done"
    assert len(bot_reviews(gh)) == 1 and "placement" not in entry(gh)


def test_a_wrong_placement_is_dropped_and_the_review_goes_on(gh):
    files = placed()
    files["judge.json"]["answer"]["placement"]["verdict"] = "catalog"
    assert act(gh, files) == "done"
    assert len(bot_reviews(gh)) == 1 and "placement" not in entry(gh)
