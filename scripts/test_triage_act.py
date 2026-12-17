"""Tests for triage_act.py: the hourly actions the plan lists, each posted or dispatched once. Run: python -m pytest scripts/test_triage_act.py"""

import base64
import json
import re
import sys
from datetime import timedelta
from pathlib import Path
from types import SimpleNamespace

import pytest
import yaml

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import action_ledger  # noqa: E402
import dashboard_summary  # noqa: E402
import planned  # noqa: E402
import poll_replies as pr  # noqa: E402
import sandbox_check  # noqa: E402
import triage_act  # noqa: E402
from fake_github import FakeGitHub, comment  # noqa: E402

TRIAGE = "music-assistant/pr-triage"
KEY = "server#1"
H, OLD = "a" * 40, "c" * 40
BOT = {"login": "Bot-MArley", "id": pr.BOT_ID, "type": "User"}
TEAM = ["Alice", "Bob", "Dave", "Erin", "Frank"]  # as the build has it: a list, not lower-cased
UNTESTED = "Not tested on a real Sonos speaker."
FLOWS = {name: yaml.safe_load((HERE.parent / ".github" / "workflows" / name).read_text()) for name in ("board-update.yml", "queue-merge.yml")}


def declared(name):
    """The workflow_dispatch inputs a workflow declares; PyYAML reads the `on` key as True."""
    flow = FLOWS[name]
    return (flow.get("on") or flow[True])["workflow_dispatch"]["inputs"]


class Fake(FakeGitHub):
    """fake_github with what the hourly actions also need: reviews, the timeline, the draft mutation, raw reads of this repo's files,
    and the dispatches and runs of board-update.yml and queue-merge.yml, checked against the workflows' own inputs."""

    def __init__(self):
        super().__init__()
        self.timeline = {}  # "repo#N": its events
        self.drafting = True  # whether the draft mutation works
        self.sent = []  # (workflow, inputs) of each dispatch that landed
        self.flow_runs = {name: [] for name in FLOWS}  # newest first

    def api(self, method, path, token, body=None, accept=None, raw=False, errors="strict"):
        if path == "graphql":
            self.calls.append(f"{method} {path}")
            node = body["variables"]["id"]
            pull = next(p for p in self.prs.values() if p.get("node_id") == node)
            if not self.drafting:
                return {"errors": [{"message": "no"}]}
            pull["draft"] = True
            return {"data": {"convertPullRequestToDraft": {"pullRequest": {"isDraft": True}}}}
        return super().api(method, path, token, body, accept, raw, errors)

    def _triage(self, method, rest, body, raw, query=""):
        if match := re.fullmatch(r"actions/workflows/([\w-]+\.yml)/(dispatches|runs)", rest):
            name, what = match.groups()
            if what == "runs":
                return self._listing(self.flow_runs[name], query)
            return self.dispatch(name, body)
        if rest == "contents/poller.json" and method == "GET":
            return json.dumps(self.state) if raw else {"content": base64.b64encode(json.dumps(self.state).encode()).decode(), "sha": self.sha}
        if rest.startswith("contents/results/") and method == "GET":
            there = self.results.get(rest.removeprefix("contents/"))
            if there is None:
                return None
            return json.dumps(there) if raw else {"content": base64.b64encode(json.dumps(there).encode()).decode(), "sha": "r0"}
        return super()._triage(method, rest, body, raw, query)

    def dispatch(self, name, body):
        inputs, wanted = body["inputs"], declared(name)
        assert body["ref"] == "main" and all(isinstance(value, str) for value in inputs.values())
        assert set(inputs) <= set(wanted) and {k for k, spec in wanted.items() if spec.get("required")} <= set(inputs)
        assert all(inputs[k] in spec["options"] for k, spec in wanted.items() if spec.get("type") == "choice")
        title = re.sub(r"\$\{\{ inputs\.(\w+) \}\}", lambda m: inputs[m[1]], FLOWS[name]["run-name"])
        self.sent.append((name, inputs))
        self.flow_runs[name].insert(0, {"display_title": title, "status": "queued", "created_at": self.now.isoformat()})
        return {}

    def _get(self, repo, rest):
        if match := re.fullmatch(r"issues/(\d+)/timeline", rest):
            return self.timeline.get(f"{repo}#{match.group(1)}", [])
        return super()._get(repo, rest)

    def _post(self, repo, rest, body):
        if match := re.fullmatch(r"pulls/(\d+)/reviews", rest):
            self._next_id += 1
            number = int(match.group(1))
            state = {"APPROVE": "APPROVED", "COMMENT": "COMMENTED"}[body["event"]]
            item = {"id": self._next_id, "body": body["body"], "user": dict(BOT), "state": state, "commit_id": body["commit_id"],
                    "submitted_at": self.now.isoformat(), "html_url": f"https://github.com/{pr.ORG}/{repo}/pull/{number}#pullrequestreview-{self._next_id}"}
            self.reviews.setdefault(f"{repo}#{number}", []).append(item)
            self.posted.append((f"repos/{pr.ORG}/{repo}/{rest}", body))
            return {"id": item["id"], "html_url": item["html_url"]}
        return super()._post(repo, rest, body)


@pytest.fixture
def gh(monkeypatch):
    """server#1 by carol on head H, open, not a draft."""
    monkeypatch.setenv("GITHUB_REPOSITORY", TRIAGE)
    gh = Fake()
    gh.prs[KEY].update(number=1, node_id="PR_1", title="Add Sonos grouping", body="Adds grouping.", user={"login": "carol", "id": 7, "type": "User"},
                       draft=False, author_association="CONTRIBUTOR", additions=10, deletions=2, html_url=f"https://github.com/{pr.ORG}/server/pull/1",
                       base={"ref": "dev", "repo": {"name": "server"}}, head={"sha": H})
    monkeypatch.setattr(pr, "api", gh.api)
    monkeypatch.setattr(pr, "clock", lambda: gh.now)
    return gh


def run_of(gh, **over):
    return SimpleNamespace(**{"triage": TRIAGE, "bot": "bot", "token": "token", "team": TEAM, "ledger": {}, "now": gh.now, "dry": False, **over})


def pull_of(gh, key=KEY):
    return json.loads(json.dumps(gh.prs[key]))


def ask(gh):
    return {"action": "ask hardware", "detail": "the author hasn't said whether it was tested on real hardware",
            "text": planned.ask_text(pull_of(gh), "Sonos speaker")}


def draft(gh):
    return {"action": "draft", "detail": "the author says it wasn't tested on real hardware", "text": planned.draft_text(pull_of(gh), "Sonos speaker")}


def offer(gh):
    # the bot no longer plans offers, but act still refuses to repeat one it made before
    text = (f"@{pull_of(gh)['user']['login']} This looks like part of [backlog#7](https://github.com/music-assistant/backlog/issues/7) "
            "(Group players). A maintainer can comment @Bot-MArley link backlog#7 and I'll link it here.")
    return {"action": "board offer", "detail": "adds functionality and links no backlog item", "text": text}


def bump(gh):
    return {"action": "approve bump", "detail": "a bot's dependency bump meets the rules",
            "text": planned.bump_text(pull_of(gh), {"kinds": {"@vitejs/plugin-vue": "patch"}})}


def link(body="Covers grouping."):
    return {"action": "board link", "detail": "backlog#7", "issue": 7, "data": {"body": body}}


def create(title="Group players", body="Players can be grouped."):
    return {"action": "board create", "detail": "requested by Alice", "data": {"title": title, "body": body, "labels": ["feature"]}}


def queue():
    return {"action": "queue merge", "detail": "approved, and lint and test are green", "data": {"repo": "server", "pr": 1, "head_sha": H}}


def tick(items=("Players can be grouped",)):
    return {"key": KEY, "action": "board tick", "issue": 7, "items": list(items)}


def untested(gh):
    gh.prs[KEY]["body"] = UNTESTED


def a_bump(gh):
    gh.prs[KEY]["user"] = {"login": "dependabot[bot]", "id": 49699333, "type": "Bot"}
    for suffix in ("", "-sage", "-claude"):
        gh.results[f"results/server-1-{H}{suffix}.json"] = {"status": "ok"}


def board_requested(gh, cid=55):
    gh.state["board_requests"] = {KEY: {"by": "Alice", "kind": "issue", "id": cid, "time": gh.now.isoformat()}}


def merged(gh):
    gh.prs[KEY].update(state="closed", merged_at=gh.now.isoformat())


def bot_comment(gh, cid, body):
    item = comment(cid, "server", 1, body, minutes_ago=60)
    item["user"] = dict(BOT)
    gh.add(item)


def bot_review(gh, body, head=H):
    gh.reviews.setdefault(KEY, []).append({"id": 77, "body": body, "user": dict(BOT), "state": "APPROVED", "commit_id": head,
                                           "submitted_at": gh.now.isoformat(), "html_url": f"https://github.com/{pr.ORG}/server/pull/1#pullrequestreview-77"})


def done(run, action, target):
    return run.ledger["done"][action_ledger.ident(KEY, action, target)]


def act(gh, item, run=None, pull=None):
    """Act on one item planned for pull (the PR as GitHub has it now, by default)."""
    run = run or run_of(gh)
    [result] = triage_act.act(KEY, [item], pull or pull_of(gh), run)
    return result, run


POSTS = {"ask hardware": (ask, None, "hardware-ask"), "draft": (draft, untested, "hardware-draft"), "board offer": (offer, None, "board-offer"),
         "approve bump": (bump, a_bump, "approve-bump")}


@pytest.mark.parametrize("action", POSTS)
def test_each_action_posts_or_dispatches_once(gh, action):
    make, setup, part = POSTS[action]
    if setup:
        setup(gh)
    item = make(gh)
    result, run = act(gh, item)
    [(path, body)] = gh.posted
    assert body["body"] == f"{pr.WRITER_NOTE}\n\n{item['text']}\n\n{pr.marker('server-1-triage', H, part)}"
    assert path.endswith("/pulls/1/reviews" if action == "approve bump" else "/issues/1/comments")
    url = gh.reviews[KEY][-1]["html_url"] if action == "approve bump" else gh.comments["server"][-1]["html_url"]
    assert result == {**item, "outcome": f"posted {url}"}
    target = H if action == "approve bump" else ""
    assert done(run, action, target) == {"key": KEY, "action": action, "target": target, "head": H, "time": gh.now.isoformat(),
                                         "outcome": "posted", "tries": 0, "url": url}
    assert gh.prs[KEY]["draft"] is (action == "draft")
    act(gh, item, run)
    assert len(gh.posted) == 1


@pytest.mark.parametrize("item, setup, inputs, target", [
    (link("Covers grouping."), None, {"action": "link", "pr": KEY, "issue": "7", "data": {"body": "Covers grouping."}}, "7"),
    (create(), board_requested, {"action": "create", "pr": KEY, "issue": "", "data": create()["data"]}, "55"),
    (queue(), None, {"repo": "server", "pr": "1", "head_sha": H}, H),
])
def test_each_dispatch_is_sent_once(gh, item, setup, inputs, target):
    if setup:
        setup(gh)
    result, run = act(gh, item)
    [(name, sent)] = gh.sent
    assert name == ("queue-merge.yml" if item["action"] == "queue merge" else "board-update.yml")
    if "data" in sent:
        sent = {**sent, "data": json.loads(base64.b64decode(sent["data"]))}
    assert sent == inputs
    assert result["outcome"] == "dispatched"
    assert done(run, item["action"], target) == {"key": KEY, "action": item["action"], "target": target, "head": H, "time": gh.now.isoformat(),
                                                 "outcome": "dispatched", "tries": 0}
    act(gh, item, run)
    assert len(gh.sent) == 1


def test_a_tick_is_sent_once_with_its_data(gh):
    merged(gh)
    run = run_of(gh)
    [result] = triage_act.act_ticks([tick()], run)
    [(name, sent)] = gh.sent
    assert (name, sent["action"], sent["pr"], sent["issue"]) == ("board-update.yml", "tick", KEY, "7")
    assert json.loads(base64.b64decode(sent["data"])) == {"items": ["Players can be grouped"]}
    assert result == {**tick(), "outcome": "dispatched"}
    record = done(run, "board tick", "7")
    assert (record["outcome"], record["data"]) == ("dispatched", {"items": ["Players can be grouped"]})
    triage_act.act_ticks([tick()], run)
    assert len(gh.sent) == 1


def test_notes_are_left_as_they_are(gh):
    note = planned.note("queue merge", "waiting: lint is still running")
    assert triage_act.act(KEY, [note], pull_of(gh), run_of(gh)) == [note]
    assert gh.calls == []


def moved(gh):
    gh.prs[KEY]["head"] = {"sha": "b" * 40}


def closed(gh):
    gh.prs[KEY]["state"] = "closed"


def muted(gh):
    gh.state["muted"] = [KEY]


def drafted(gh):
    gh.prs[KEY]["draft"] = True


@pytest.mark.parametrize("change", [moved, closed, muted, drafted])
@pytest.mark.parametrize("make", [ask, draft, offer, bump, lambda gh: link(), lambda gh: create(), lambda gh: queue()])
def test_moved_closed_muted_or_drafted_gets_nothing(gh, change, make):
    untested(gh)
    board_requested(gh)
    if make is bump:
        a_bump(gh)
    item, planned_on = make(gh), pull_of(gh)
    change(gh)
    result, run = act(gh, item, pull=planned_on)
    if change is drafted and item["action"] in ("board link", "board create"):
        assert result["outcome"] == "dispatched"  # TRIAGE.md 280: a link goes ahead on a draft
        return
    why = {moved: "the head moved", closed: "closed", muted: "muted", drafted: "a draft"}[change]
    assert result["outcome"] == f"skipped: {why}"
    assert gh.posted == [] and gh.sent == [] and run.ledger == {}


def test_a_tick_needs_the_pr_merged_and_not_muted(gh):
    assert triage_act.act_ticks([tick()], run_of(gh))[0]["outcome"] == "skipped: not merged"
    merged(gh)
    muted(gh)
    assert triage_act.act_ticks([tick()], run_of(gh))[0]["outcome"] == "skipped: muted"
    assert gh.sent == []


def test_github_stops_a_repeat_without_the_ledger(gh):
    bot_comment(gh, 40, f"{pr.WRITER_NOTE}\n\nAn offer.\n\n{pr.marker('server-1-triage', OLD, 'board-offer')}")
    gh.flow_runs["queue-merge.yml"].append({"display_title": f"Queue {KEY} {H}", "status": "completed", "conclusion": "success",
                                            "created_at": gh.now.isoformat()})
    bot_comment(gh, 41, f"{pr.NOTE}\n\n@carol {planned.ASK_START} before they can be merged. Have you tested this on a real Sonos speaker?")
    run = run_of(gh)
    results = triage_act.act(KEY, [offer(gh), queue(), ask(gh)], pull_of(gh), run)
    assert [r["outcome"] for r in results] == ["skipped: already posted", "skipped: a Queue run for this head exists", "skipped: already asked"]
    assert gh.posted == [] and gh.sent == [] and run.ledger == {}


def test_a_marked_ask_on_another_head_stops_a_repeat(gh):
    bot_comment(gh, 40, f"{pr.WRITER_NOTE}\n\nAsked.\n\n{pr.marker('server-1-triage', OLD, 'hardware-ask')}")
    assert act(gh, ask(gh))[0]["outcome"] == "skipped: already posted"
    assert gh.posted == []


def test_draft_reply_without_the_draft_is_not_repeated(gh, capsys):
    untested(gh)
    gh.drafting = False
    result, run = act(gh, draft(gh))
    url = gh.comments["server"][-1]["html_url"]
    assert result["outcome"] == f"posted {url} (draft failed)"
    record = done(run, "draft", "")
    assert (record["outcome"], record["url"], record["why"]) == ("posted", url, "draft failed")
    assert "couldn't be moved" not in capsys.readouterr().out
    act(gh, draft(gh), run)
    act(gh, draft(gh))  # without the ledger, the marker stops it
    assert len(gh.posted) == 1


def test_a_draft_reply_that_failed_is_a_failure(gh):
    untested(gh)
    gh.broken.add("POST repos/music-assistant/server/issues/1/comments")
    result, run = act(gh, draft(gh))
    assert result["outcome"] == "failed: RuntimeError"
    assert (done(run, "draft", "")["outcome"], done(run, "draft", "")["tries"]) == ("failed", 1)


def test_a_draft_the_rules_refuse_is_skipped(gh):
    result, run = act(gh, draft(gh))  # the PR doesn't say it wasn't tested
    assert result["outcome"] == "skipped: the PR doesn't say it wasn't tested on real hardware"
    assert gh.posted == [] and run.ledger == {}


def test_board_texts_are_cleaned_and_a_token_stops_the_dispatch(gh, capsys):
    body = "Covers grouping for @carol and @alice, not @mallory. <!-- hidden --> See https://evil.example/x."
    result, run = act(gh, link(body))
    sent = json.loads(base64.b64decode(gh.sent[0][1]["data"]))["body"]
    assert "@carol" in sent and "@alice" in sent and "@mallory" not in sent and "mallory" in sent
    assert "<!--" not in sent and "https://evil.example" not in sent
    token = sandbox_check.token_samples()["other"].decode()
    board_requested(gh)
    for item in (link(f"Covers {token}."), create(title=f"Group {token}"), create(body=f"Grouping {token}")):
        result, run = act(gh, item)
        assert result["outcome"] == "failed: refused text"
        target = "7" if item["action"] == "board link" else "55"
        assert (done(run, item["action"], target)["outcome"], done(run, item["action"], target)["why"]) == ("failed", "refused text")
    assert len(gh.sent) == 1
    assert token not in capsys.readouterr().out


def test_bump_approval_skipped_when_approved(gh):
    a_bump(gh)
    bot_review(gh, f"{pr.WRITER_NOTE}\n\nApproved.\n\n{pr.marker('server-1-triage', H, 'approve-bump')}")
    result, run = act(gh, bump(gh))
    assert result["outcome"] == "skipped: already posted" and run.ledger == {}
    gh.reviews[KEY] = []
    bot_review(gh, "Looks good to me :raised_hands: Approved by the routine.")  # no marker: post_checked sees the approval
    result, run = act(gh, bump(gh))
    assert result["outcome"] == "posted: already approved"
    assert (done(run, "approve bump", H)["outcome"], done(run, "approve bump", H)["why"]) == ("posted", "already posted")
    assert gh.posted == []


def test_a_bump_marker_on_another_head_does_not_stop_the_approval(gh):
    a_bump(gh)
    bot_review(gh, f"{pr.WRITER_NOTE}\n\nApproved.\n\n{pr.marker('server-1-triage', OLD, 'approve-bump')}", head=OLD)
    assert act(gh, bump(gh))[0]["outcome"].startswith("posted https://")


def test_bump_approval_refused_without_three_legs(gh):
    a_bump(gh)
    del gh.results[f"results/server-1-{H}-claude.json"]
    result, run = act(gh, bump(gh))
    assert result["outcome"] == "skipped: Claude's review of this head is missing, not ok"
    assert gh.posted == [] and run.ledger == {}


def mentions(text):
    """The author's and [bot] logins' mentions outside code spans (C16: @Bot-MArley isn't a [bot] login)."""
    prose = re.sub(r"`[^`]*`", "", text)
    return re.findall(r"@[\w-]+(?:\[bot\])?", prose)


def test_one_mention_of_the_author(gh):
    for make in (ask, offer):
        act(gh, make(gh))
    bodies = [body["body"] for _, body in gh.posted]
    for body in bodies:
        assert [m for m in mentions(body) if m.lower() in ("@carol",) or m.endswith("[bot]")] == ["@carol"]
    a_bump(gh)
    act(gh, bump(gh))
    approval = gh.posted[-1][1]["body"]
    assert "`@vitejs/plugin-vue`" in approval and "@" not in re.sub(r"`[^`]*`", "", approval)


def test_failure_is_recorded_and_raises_nothing(gh, capsys):
    gh.broken.add("POST repos/music-assistant/server/issues/1/comments")
    result, run = act(gh, ask(gh))
    assert result["outcome"] == "failed: RuntimeError"
    record = done(run, "ask hardware", "")
    assert (record["outcome"], record["tries"], record["why"]) == ("failed", 1, "RuntimeError")
    act(gh, ask(gh), run)
    assert done(run, "ask hardware", "")["tries"] == 2
    gh.garbled.add(f"repos/{TRIAGE}/actions/workflows/queue-merge.yml/runs")
    assert act(gh, queue(), run)[0]["outcome"] == "failed: Garbled"
    out = capsys.readouterr().out
    assert "RuntimeError" in out and "Garbled" in out and "broken in the test" not in out and "garbled in the test" not in out


def test_a_failed_read_again_is_no_try_of_the_action(gh, capsys):
    gh.broken.add("repos/music-assistant/server/pulls/1")
    result, run = act(gh, ask(gh))
    assert result["outcome"] == "failed: RuntimeError" and gh.posted == []
    assert (done(run, "ask hardware", "")["tries"], done(run, "ask hardware", "")["reads"]) == (0, 1)
    merged(gh)
    [result] = triage_act.act_ticks([tick()], run)  # a tick is kept to send again, with no try spent
    assert result["outcome"] == "failed: RuntimeError" and gh.sent == []
    assert [done(run, "board tick", "7")[field] for field in ("outcome", "tries", "reads")] == ["failed", 0, 1]
    gh.broken.clear()
    [result] = triage_act.act_ticks([], run)
    assert result == {**tick(), "outcome": "dispatched"}
    assert "couldn't read server#1 again before ask hardware: RuntimeError" in capsys.readouterr().out


def test_reads_that_keep_failing_give_the_action_up_as_tries_would(gh):
    gh.broken.add("repos/music-assistant/server/pulls/1")
    run = run_of(gh)
    outcomes = [act(gh, ask(gh), run)[0]["outcome"] for _ in range(action_ledger.MAX_TRIES)]
    assert outcomes == ["failed: RuntimeError"] * (action_ledger.MAX_TRIES - 1) + [f"failed: gave up after {action_ledger.MAX_TRIES} tries"]
    gh.broken.clear()
    assert act(gh, ask(gh), run)[0]["outcome"] == f"failed: gave up after {action_ledger.MAX_TRIES} tries" and gh.posted == []
    merged(gh)
    gh.broken.add("repos/music-assistant/server/pulls/1")
    for _ in range(action_ledger.MAX_TRIES):
        triage_act.act_ticks([tick()], run)
    assert action_ledger.replays(run.ledger) == []
    gh.broken.clear()
    assert triage_act.act_ticks([], run) == [] and gh.sent == []


def test_a_done_tick_whose_read_fails_stays_done_and_is_not_sent_again(gh):
    merged(gh)
    run = run_of(gh)
    assert triage_act.act_ticks([tick()], run) == [{**tick(), "outcome": "dispatched"}]
    gh.broken.add("repos/music-assistant/server/pulls/1")
    assert triage_act.act_ticks([tick()], run) == [{**tick(), "outcome": "skipped: already done"}]
    action_ledger.record(run.ledger, KEY, tick(), "7", None, "failed", gh.now, why="RuntimeError", tried=False)
    assert done(run, "board tick", "7")["outcome"] == "dispatched" and action_ledger.replays(run.ledger) == []
    gh.broken.clear()
    assert triage_act.act_ticks([], run) == [] and len(gh.sent) == 1


def test_dry_run_sends_nothing(gh, capsys):
    run = run_of(gh, dry=True)
    items = [ask(gh), queue(), link()]
    assert triage_act.act(KEY, items, pull_of(gh), run) == items
    merged(gh)
    assert triage_act.act_ticks([tick()], run) == [tick()]
    assert gh.calls == [] and run.ledger == {}
    assert "would ask hardware on server#1" in capsys.readouterr().out


def test_failed_tick_is_replayed(gh):
    merged(gh)
    gh.broken.add(f"POST repos/{TRIAGE}/actions/workflows/board-update.yml/dispatches")
    run = run_of(gh)
    [result] = triage_act.act_ticks([tick()], run)
    assert result == {**tick(), "outcome": "failed: RuntimeError"}
    assert done(run, "board tick", "7")["data"] == {"items": ["Players can be grouped"]}
    gh.broken.clear()
    gh.later(60)
    run.now = gh.now
    [result] = triage_act.act_ticks([], run)
    assert result == {**tick(), "outcome": "dispatched"}
    assert json.loads(base64.b64decode(gh.sent[0][1]["data"])) == {"items": ["Players can be grouped"]}
    assert (done(run, "board tick", "7")["outcome"], done(run, "board tick", "7")["tries"]) == ("dispatched", 1)


def test_a_tick_out_of_tries_is_reported(gh):
    merged(gh)
    run = run_of(gh)
    for _ in range(action_ledger.MAX_TRIES):
        action_ledger.record(run.ledger, KEY, tick(), "7", None, "failed", gh.now - timedelta(hours=1), why="RuntimeError", data={"items": tick()["items"]})
    assert triage_act.act_ticks([tick()], run) == [{**tick(), "outcome": f"failed: gave up after {action_ledger.MAX_TRIES} tries"}]
    assert gh.sent == []


def test_the_last_try_reads_as_giving_up(gh, capsys):
    merged(gh)
    gh.broken.add(f"POST repos/{TRIAGE}/actions/workflows/board-update.yml/dispatches")
    run = run_of(gh)
    for tries in range(1, action_ledger.MAX_TRIES + 1):
        [result] = triage_act.act_ticks([tick()], run)
        assert done(run, "board tick", "7")["tries"] == tries
    assert result["outcome"] == f"failed: gave up after {action_ledger.MAX_TRIES} tries"
    gh.prs[KEY].update(state="open", merged_at=None)
    run = run_of(gh)
    for _ in range(action_ledger.MAX_TRIES - 1):
        action_ledger.record(run.ledger, KEY, queue(), H, H, "failed", gh.now, why="RuntimeError")
    gh.garbled.add(f"repos/{TRIAGE}/actions/workflows/queue-merge.yml/runs")
    assert act(gh, queue(), run)[0]["outcome"] == f"failed: gave up after {action_ledger.MAX_TRIES} tries"


def test_a_draft_that_failed_is_a_question_in_the_run_summary(gh):
    untested(gh)
    gh.drafting = False
    result, _ = act(gh, draft(gh))
    url = gh.comments["server"][-1]["html_url"]
    text = dashboard_summary.summary(gh.now, {}, {}, [], [], [], [], [], [], planned={KEY: [result]}, live=True)
    assert (f"- Question for a maintainer: the reply was posted ({url}) but the PR couldn't be moved to draft on "
            f"[server#1](https://github.com/{pr.ORG}/server/pull/1)") in text.splitlines()
    assert "Done:" not in text


def test_a_frontend_merge_is_dispatched_with_its_repo(gh):
    key = "frontend#1"
    gh.prs[key] = {**pull_of(gh), "base": {"ref": "main", "repo": {"name": "frontend"}}}
    item = {"action": "queue merge", "detail": "approved, and its checks are green", "data": {"repo": "frontend", "pr": 1, "head_sha": H}}
    # server#1's run for the same number and head is another PR's
    gh.flow_runs["queue-merge.yml"].append({"display_title": f"Queue server#1 {H}", "status": "completed", "conclusion": "success",
                                            "created_at": gh.now.isoformat()})
    run = run_of(gh)
    [result] = triage_act.act(key, [item], pull_of(gh, key), run)
    assert result["outcome"] == "dispatched" and gh.sent == [("queue-merge.yml", {"repo": "frontend", "pr": "1", "head_sha": H})]
    assert gh.flow_runs["queue-merge.yml"][0]["display_title"] == f"Queue frontend#1 {H}"
    [result] = triage_act.act(key, [item], pull_of(gh, key), run_of(gh))
    assert result["outcome"] == "skipped: a Queue run for this head exists" and len(gh.sent) == 1
