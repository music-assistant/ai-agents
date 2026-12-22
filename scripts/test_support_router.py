"""End-to-end tests of the support router on the fake GitHub. Run: python -m pytest scripts/test_support_router.py"""

import hashlib
import json
import os
import re
import sys
from datetime import timedelta
from pathlib import Path

import pytest
import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import poll_replies as pr  # noqa: E402
import support_router as sr  # noqa: E402
from fake_github import FakeGitHub, comment, issue  # noqa: E402

WORKFLOW = Path(__file__).resolve().parent.parent / ".github/workflows/support-router.yml"
BODY = "The radio stops after a minute."
UNFINISHED = "Bot-MArley couldn't finish answering these support issues:"
APP = {"login": "musicassistant-bot[bot]", "id": 304008617, "type": "Bot"}
CLOSED_LINE = "support#{}: the reporter commented on it while it was closed. Reopen it if it needs an answer."


@pytest.fixture
def fake(monkeypatch):
    monkeypatch.setenv("GITHUB_REPOSITORY", "music-assistant/ai-agents")
    monkeypatch.setenv("BOT_TOKEN", "bot")
    monkeypatch.setenv("STATE_TOKEN", "state")
    monkeypatch.setenv("SUPPORT_ISSUES", "on")
    monkeypatch.setenv("SUPPORT_SINCE", (pr.NOW - timedelta(days=1)).isoformat())
    monkeypatch.delenv("DRY_RUN", raising=False)
    gh = FakeGitHub()
    gh.mp = monkeypatch
    api = gh.api

    def reopening(method, path, token, body=None, **more):
        """A PATCH of a support issue changes it, as GitHub does."""
        result = api(method, path, token, body, **more)
        if method == "PATCH" and (found := re.fullmatch(rf"repos/{pr.ORG}/support/issues/(\d+)", path)):
            changes = {**body, "labels": [{"name": name} for name in body.get("labels", [])]} if "labels" in body else body
            gh.issues[int(found[1])].update(changes, updated_at=gh.now.isoformat())
        return result

    gh.api = reopening
    return gh


def route(fake, minutes=0):
    """One run of the router, some minutes after the one before."""
    fake.later(minutes)
    fake.mp.setattr(sr, "NOW", fake.now)
    fake.mp.setattr(pr, "api", fake.api)
    fake.mp.setattr(pr, "notify", fake.take)
    sr.main()


def opened(fake, number, body=BODY, login="dave", days_ago=0, **more):
    """An issue opened two minutes ago (or days_ago), by the fake's clock: settled, and inside the router's overlap."""
    item = issue(number, body, login, **more)
    item["created_at"] = item["updated_at"] = (fake.now - timedelta(days=days_ago, minutes=2)).isoformat()
    fake.issues[number] = item
    return item


def says(fake, id, number, body="It still stops.", login="dave", bot=None, minutes=2):
    """A comment on an issue written some minutes ago (by default settled, and inside the router's overlap), which moves the issue's updated_at. bot: a user that replaces the commenter."""
    item = comment(id, "support", number, body, login=login, on="issues")
    item["created_at"] = item["updated_at"] = (fake.now - timedelta(minutes=minutes)).isoformat()
    if bot:
        item["user"] = bot
    fake.add(item)
    fake.issues[number]["updated_at"] = item["updated_at"]
    return item


def touch(fake, number, **changes):
    """Change an issue (labels, body) as of two minutes ago."""
    fake.issues[number].update(changes, updated_at=(fake.now - timedelta(minutes=2)).isoformat())


def finish(fake):
    """End the run of every started request with a done entry."""
    for request in fake.support["started"]:
        fake.end_run(request["request_id"], "done")


def sent(fake):
    """The requests dispatched so far, as (request_id, attempt)."""
    return [(d["request_id"], int(d["attempt"])) for d in fake.support_dispatched]


def told(fake):
    return [d["request"] for d in fake.support_dispatched]


def swept(fake, number, labels=("auto-closed",), by=APP):
    """An issue the sweep auto-closed a day ago, or that by closed last."""
    item = opened(fake, number, state="closed", labels=labels, days_ago=1)
    item["closed_by"] = by
    return item


def sha12(text):
    return hashlib.sha256(text.encode()).hexdigest()[:12]


def test_a_new_issue_after_since_starts_one_new_request(fake):
    opened(fake, 7400)
    route(fake)
    route(fake, minutes=5)
    assert sent(fake) == [(f"support-7400-new-{sha12(BODY)}", 1)]
    assert sr.request_id(7400, "new", sha12(BODY)) == f"support-7400-new-{sha12(BODY)}"
    assert told(fake) == [{"issue": 7400, "event": "new", "request_id": f"support-7400-new-{sha12(BODY)}", "comments": [], "requested_by": None}]
    inputs = fake.support_dispatched[0]
    assert (inputs["issue"], inputs["attempt"], inputs["last"]) == ("7400", "1", "false")
    assert fake.support["issues"]["7400"] == {"body_sha": hashlib.sha256(BODY.encode()).hexdigest(), "handled_comment": 0, "muted": False}


def test_an_issue_before_since_starts_nothing_until_a_comment(fake):
    opened(fake, 7401, days_ago=2)
    touch(fake, 7401, labels=[{"name": "triage"}])
    route(fake)
    assert sent(fake) == []
    says(fake, 31, 7401, login="erin")  # not the reporter
    route(fake, minutes=5)
    assert sent(fake) == []
    says(fake, 32, 7401)
    route(fake, minutes=5)
    assert sent(fake) == [("support-7401-reply-32", 1)]
    assert told(fake)[0]["comments"][-1] == {"id": 32, "by": "dave", "role": "reporter"} and told(fake)[0]["requested_by"] == "dave"


def test_five_reporter_comments_in_one_poll_make_one_reply_request(fake):
    opened(fake, 7402, days_ago=2)
    for id in range(41, 46):
        says(fake, id, 7402)
    route(fake)
    route(fake, minutes=5)
    assert sent(fake) == [("support-7402-reply-45", 1)]
    assert told(fake)[0]["comments"] == [{"id": id, "by": "dave", "role": "reporter"} for id in range(41, 46)]


def test_a_flood_of_60_comments_dispatches_the_newest_50(fake):
    opened(fake, 7460, days_ago=2)
    for id in range(1001, 1061):
        says(fake, id, 7460)
    route(fake)
    assert sent(fake) == [("support-7460-reply-1060", 1)]
    assert [c["id"] for c in told(fake)[0]["comments"]] == list(range(1011, 1061))
    assert fake.support["issues"]["7460"]["handled_comment"] == 1060


def test_bot_marley_comments_labels_and_status_edits_start_nothing(fake):
    opened(fake, 7403)
    says(fake, 50, 7403, "Thanks for the report.", bot={"login": "musicassistant-bot[bot]", "id": 99, "type": "Bot"})
    route(fake)
    assert told(fake)[0]["comments"] == []
    marley = {"login": "Bot-MArley", "id": pr.BOT_ID, "type": "User"}
    says(fake, 51, 7403, "@Bot-MArley status", bot=marley)
    status = says(fake, 52, 7403, "Status: waiting on you", bot=marley)
    says(fake, 53, 7403, "@Bot-MArley hi", bot={"login": "github-actions[bot]", "id": 41898282, "type": "Bot"})
    says(fake, 54, 7403, "Checks passed", bot={"login": "musicassistant-bot", "id": 98, "type": "Bot"})
    route(fake, minutes=5)
    status["updated_at"] = fake.now.isoformat()
    touch(fake, 7403, labels=[{"name": "waiting-for-user"}])
    route(fake, minutes=5)
    assert sent(fake) == [(f"support-7403-new-{sha12(BODY)}", 1)]


def test_a_team_comment_starts_nothing_unless_it_mentions_the_bot(fake):
    opened(fake, 7404)
    route(fake)
    says(fake, 61, 7404, "Same here on my Pi.", login="erin")
    says(fake, 62, 7404, "Can you attach the log?", login="bob")
    route(fake, minutes=10)
    assert len(sent(fake)) == 1
    says(fake, 63, 7404, "@Bot-MArley what does the log say?", login="alice")
    finish(fake)
    route(fake, minutes=10)
    assert sent(fake)[1] == ("support-7404-team-63", 1)
    assert told(fake)[1]["comments"] == [{"id": 61, "by": "erin", "role": "other"}, {"id": 62, "by": "bob", "role": "maintainer"},
                                         {"id": 63, "by": "alice", "role": "maintainer"}]
    assert told(fake)[1]["requested_by"] == "alice"


def test_a_body_edit_by_the_reporter_starts_edited_and_by_others_nothing(fake):
    opened(fake, 7405)
    route(fake)
    touch(fake, 7405, body="It stops after a minute on Sonos.")
    touch(fake, 7405, body="It stops after a minute on Sonos, since 2.5.")
    fake.editors[7405] = "dave"
    finish(fake)
    route(fake, minutes=5)
    assert sent(fake)[1:] == [(f"support-7405-edited-{sha12('It stops after a minute on Sonos, since 2.5.')}", 1)]
    assert told(fake)[1]["requested_by"] is None
    touch(fake, 7405, body="It stops after a minute on Sonos, since 2.5. (formatted)")
    fake.editors[7405] = "bob"
    route(fake, minutes=5)
    route(fake, minutes=5)
    assert len(sent(fake)) == 2
    assert fake.support["issues"]["7405"]["body_sha"] == hashlib.sha256(b"It stops after a minute on Sonos, since 2.5. (formatted)").hexdigest()


def test_stop_and_start_by_team_mute_and_unmute_and_get_a_reaction(fake):
    opened(fake, 7406)
    route(fake)
    says(fake, 71, 7406, "@Bot-MArley stop", login="erin")  # not the Team: no command
    says(fake, 72, 7406, "@Bot-MArley stop", login="bob")
    says(fake, 73, 7406)
    route(fake, minutes=5)
    assert fake.support["issues"]["7406"]["muted"] is True and "issue:72" in fake.reactions and "issue:71" not in fake.reactions
    assert len(sent(fake)) == 1
    says(fake, 74, 7406, "@Bot-MArley start", login="bob")
    route(fake, minutes=5)
    assert fake.support["issues"]["7406"]["muted"] is False and "issue:74" in fake.reactions
    assert len(sent(fake)) == 1
    says(fake, 75, 7406)
    finish(fake)
    route(fake, minutes=5)
    assert sent(fake)[1] == ("support-7406-reply-75", 1)
    assert [c["id"] for c in told(fake)[1]["comments"]] == [75]  # what came while muted, and the commands, are not asked about


def test_pull_requests_closed_issues_and_hold_or_skip_labels_are_ignored(fake):
    opened(fake, 7407, pull_request=True)
    opened(fake, 7408, state="closed")
    opened(fake, 7409, labels=["triage/hold"])
    opened(fake, 7410, labels=["triage/skip"])
    route(fake)
    for number in (7407, 7408, 7409, 7410):
        says(fake, number, number)
    route(fake, minutes=5)
    assert sent(fake) == [] and fake.support["issues"] == {}


def test_a_reporter_comment_on_an_issue_the_sweep_closed_reopens_it_and_is_answered(fake):
    swept(fake, 7470, labels=["auto-closed", "stale", "triage/reminded-1", "triage/reminded-2", "sonos", "waiting-for-user"])
    opened(fake, 7471, state="closed", labels=["wontfix"])
    for number in (7470, 7471):
        fake.support["issues"][str(number)] = {"body_sha": "x", "handled_comment": 500, "muted": False}
    says(fake, 499, 7470)  # handled before it was closed
    says(fake, 501, 7470, login="erin")
    says(fake, 502, 7470, "Closing.", bot={"login": "Bot-MArley", "id": pr.BOT_ID, "type": "User"})
    route(fake)
    assert fake.issues[7470]["state"] == "closed" and sent(fake) == []
    says(fake, 503, 7470, "It's back.")
    says(fake, 504, 7470, "Still broken on 2.9.")
    says(fake, 505, 7471, "Me too.")
    route(fake, minutes=5)
    assert fake.issues[7470]["state"] == "open" and fake.issues[7470]["state_reason"] == "reopened"
    assert [label["name"] for label in fake.issues[7470]["labels"]] == ["sonos", "waiting-for-user"]
    assert fake.issues[7471]["state"] == "closed" and fake.discord == [] and fake.posted == []
    # Answered in the same run as a reply, with what came since the last request
    assert sent(fake) == [("support-7470-reply-504", 1)] and [c["id"] for c in told(fake)[0]["comments"]] == [501, 503, 504]


def test_a_reporter_comment_on_an_auto_closed_issue_a_person_closed_last_tells_discord_once(fake):
    swept(fake, 7476, by={"login": "marcelveldt", "id": 1, "type": "User"})
    says(fake, 503, 7476, "It's back.")
    says(fake, 504, 7476, "Still broken on 2.9.")
    route(fake)
    route(fake, minutes=5)
    assert fake.discord == [CLOSED_LINE.format(7476)] and fake.support["closed_told"] == {"7476": 504}
    assert fake.issues[7476]["state"] == "closed" and sent(fake) == [] and fake.reactions == []


def test_a_reopen_that_fails_tells_discord_instead(fake):
    swept(fake, 7477)
    says(fake, 503, 7477, "It's back.")
    fake.broken.add("PATCH repos/music-assistant/support/issues/7477")
    route(fake)
    assert fake.discord == [CLOSED_LINE.format(7477)] and fake.issues[7477]["state"] == "closed" and sent(fake) == []


def test_the_watch_skips_muted_and_hold_or_skip_issues_and_makes_no_record(fake):
    swept(fake, 7472)
    swept(fake, 7473, labels=["auto-closed", "triage/hold"])
    swept(fake, 7474, labels=["auto-closed", "triage/skip"])
    swept(fake, 7475)
    fake.support["issues"]["7472"] = {"body_sha": "x", "handled_comment": 0, "muted": True}
    for number in (7472, 7473, 7474, 7475):
        says(fake, number * 10, number)
    assert "closed_told" not in fake.support  # a support.json from before the watch
    route(fake)
    assert [n for n in (7472, 7473, 7474, 7475) if fake.issues[n]["state"] == "open"] == [7475] and fake.discord == []
    assert fake.support["closed_told"] == {} and sent(fake) == [("support-7475-reply-74750", 1)]


@pytest.mark.parametrize("value", ["off", "", "ON "])
def test_off_unless_support_issues_is_on(fake, value):
    fake.mp.setenv("SUPPORT_ISSUES", value)
    opened(fake, 7411)
    route(fake)
    assert sent(fake) == [] and fake.calls == []


@pytest.mark.parametrize("value", [None, "", "yesterday", "2026-12-01T00:00:00"])
def test_a_support_since_that_isnt_a_time_with_its_zone_is_logged_once_and_takes_over_no_issue(fake, value, capsys):
    if value is None:
        fake.mp.delenv("SUPPORT_SINCE")
    else:
        fake.mp.setenv("SUPPORT_SINCE", value)
    opened(fake, 7461)
    opened(fake, 7462, body="Another one.")
    route(fake)
    assert sent(fake) == []
    out = capsys.readouterr().out
    assert out.count(sr.NO_SINCE) == 1 and not (value and value in out)


def test_limits_hold_requests_past_30_an_hour_3_per_issue_3_per_outsider(fake):
    fake.support["starts"] = [{"time": fake.now.isoformat(), "issue": 1, "by": "zed"}] * 30
    opened(fake, 7412)
    route(fake)
    assert sent(fake) == [] and len(fake.support["pending"]) == 1
    route(fake, minutes=61)
    assert len(sent(fake)) == 1

    # 3 per issue, also when the Team asks
    for id in (81, 82, 83):
        says(fake, id, 7412, "@Bot-MArley and now?", login="bob")
        finish(fake)
        route(fake, minutes=1)
    assert [rid for rid, _ in sent(fake)] == [f"support-7412-new-{sha12(BODY)}", "support-7412-team-81", "support-7412-team-82"]

    # 3 per requester outside the Team; the Team isn't held
    for number in (7413, 7414, 7415, 7416):
        opened(fake, number, body=f"Issue {number}", login="frank")
    route(fake, minutes=1)
    assert sorted(rid.split("-")[1] for rid, _ in sent(fake)[3:]) == ["7413", "7414", "7415"]
    for number in (7417, 7418, 7419, 7420):
        opened(fake, number, login="gina", days_ago=2)
        says(fake, number * 10, number, "@Bot-MArley please look", login="bob")
    route(fake, minutes=1)
    assert [rid for rid, _ in sent(fake)[6:]] == [f"support-{n}-team-{n * 10}" for n in (7417, 7418, 7419, 7420)]
    finish(fake)
    route(fake, minutes=61)
    assert sent(fake)[-2:] == [("support-7412-team-83", 1), ("support-7416-new-" + sha12("Issue 7416"), 1)]


def test_a_request_ends_by_its_entry_and_a_lost_run_is_started_once_more(fake):
    opened(fake, 7421)
    opened(fake, 7422, body="Another one.")
    route(fake)
    first, second = (rid for rid, _ in sent(fake))
    route(fake, minutes=5)
    assert len(fake.support["started"]) == 2  # running: waits

    fake.end_run(first, "held")
    fake.end_run(second)  # no entry: lost
    route(fake, minutes=5)
    assert sent(fake)[2:] == [(second, 2)] and fake.support_dispatched[2]["last"] == "true"
    assert [r["request_id"] for r in fake.support["started"]] == [second]

    fake.end_run(second)
    route(fake, minutes=5)
    route(fake, minutes=5)
    assert len(sent(fake)) == 3 and fake.support["started"] == [] and fake.support["pending"] == []
    assert fake.discord == [f"{UNFINISHED} https://github.com/music-assistant/support/issues/7422"]


def test_a_reply_written_during_a_run_starts_once_that_run_is_superseded(fake):
    opened(fake, 7424)
    route(fake)
    [(first, _)] = sent(fake)
    says(fake, 95, 7424, "Here is the log.")
    route(fake, minutes=5)
    assert sent(fake) == [(first, 1)] and [r["request_id"] for r in fake.support["pending"]] == ["support-7424-reply-95"]
    fake.end_run(first, "superseded")
    route(fake, minutes=5)
    assert sent(fake)[1:] == [("support-7424-reply-95", 1)] and fake.discord == []


def test_a_dispatch_carries_no_comment_text(fake):
    secret = "my token is ghp_x and see https://evil.example"
    opened(fake, 7423, days_ago=2, body=secret)
    says(fake, 91, 7423, f"@Bot-MArley {secret}", login="bob")
    says(fake, 92, 7423, secret)
    route(fake)
    (inputs,) = fake.support_dispatched
    assert set(inputs) == {"issue", "request_id", "attempt", "last", "request"}
    assert inputs["issue"].isdigit() and inputs["attempt"].isdigit() and inputs["last"] in ("true", "false")
    assert re.fullmatch(r"support-[1-9][0-9]*-(new|edited|reply|team)-[0-9a-f]{1,20}", inputs["request_id"])
    request = inputs["request"]  # the fake checked every input is a string, then read the base64
    assert list(request) ==["issue", "event", "request_id", "comments", "requested_by"]
    assert type(request["issue"]) is int and request["event"] in ("new", "edited", "reply", "team")
    assert all(set(c) == {"id", "by", "role"} and type(c["id"]) is int and c["role"] in ("maintainer", "reporter", "other")
               for c in request["comments"])
    assert request["requested_by"] is None or isinstance(request["requested_by"], str)
    assert "ghp_x" not in json.dumps(inputs) + json.dumps(request) and "evil" not in json.dumps(request)


def test_the_router_workflow_passes_no_event_text_and_starts_only_the_router():
    flow = yaml.safe_load(WORKFLOW.read_text())
    on = flow.get("on") or flow[True]
    assert on["schedule"] == [{"cron": "*/5 * * * *"}] and on["repository_dispatch"] == {"types": ["support-wake"]}
    assert on["workflow_dispatch"]["inputs"]["dry_run"]["type"] == "boolean"
    assert flow["permissions"] == {} and flow["concurrency"]["group"] == "support-router"
    (job,) = flow["jobs"].values()
    assert job["permissions"] == {"contents": "write", "actions": "write"}
    step = job["steps"][-1]
    assert set(step["env"]) == {"BOT_TOKEN", "STATE_TOKEN", "ALARM_WEBHOOK_URL", "SUPPORT_ISSUES", "SUPPORT_SINCE", "DRY_RUN"}
    assert step["run"] == "python3 scripts/support_router.py"
    assert "github.event" not in WORKFLOW.read_text() and "run-name" not in flow


def test_last_seen_stops_before_an_issue_that_failed_and_the_rest_are_still_routed(fake):
    for number, minutes in ((7430, 5), (7431, 4), (7432, 3)):
        opened(fake, number, body=f"Issue {number}")
        touch(fake, number)
        fake.issues[number]["updated_at"] = (fake.now - timedelta(minutes=minutes)).isoformat()
    fake.broken.add("repos/music-assistant/support/issues/7431/comments")
    route(fake)
    assert fake.support["last_seen"] == fake.issues[7430]["updated_at"]
    assert sorted(rid.split("-")[1] for rid, _ in sent(fake)) == ["7430", "7432"]
    fake.broken.clear()
    route(fake, minutes=5)
    assert sorted(rid.split("-")[1] for rid, _ in sent(fake)) == ["7430", "7431", "7432"]
    assert fake.support["last_seen"] == fake.now.isoformat()


def test_an_incomplete_first_attempt_is_started_once_more_with_last(fake):
    opened(fake, 7440)
    route(fake)
    (rid, _), = sent(fake)
    fake.end_run(rid, "incomplete")
    route(fake, minutes=5)
    assert sent(fake)[1:] == [(rid, 2)] and fake.support_dispatched[1]["last"] == "true"

    # Act ends the last attempt failed; an incomplete there anyway is given up, and the maintainers are told
    fake.end_run(rid, "incomplete")
    route(fake, minutes=5)
    route(fake, minutes=5)
    assert len(sent(fake)) == 2 and fake.support["started"] == [] and fake.support["pending"] == []
    assert fake.discord == [f"{UNFINISHED} https://github.com/music-assistant/support/issues/7440"]


def test_an_incomplete_entry_a_day_after_its_start_is_given_up_not_started_again(fake):
    opened(fake, 7441)
    route(fake)
    (rid, _), = sent(fake)
    fake.end_run(rid, "incomplete")
    route(fake, minutes=25 * 60)
    assert len(sent(fake)) == 1 and fake.support["started"] == fake.support["pending"] == []
    assert fake.discord == [f"{UNFINISHED} https://github.com/music-assistant/support/issues/7441"]


def test_comments_while_a_run_goes_wait_for_it_and_start_as_one_request(fake):
    opened(fake, 7450, days_ago=2)
    says(fake, 101, 7450)
    route(fake)
    assert sent(fake) == [("support-7450-reply-101", 1)]
    for id in range(102, 106):
        says(fake, id, 7450)
        route(fake, minutes=1)
    route(fake, minutes=5)
    assert len(sent(fake)) == 1 and [r["request_id"] for r in fake.support["pending"]] == ["support-7450-reply-105"]
    finish(fake)
    route(fake, minutes=5)
    route(fake, minutes=5)
    assert sent(fake)[1:] == [("support-7450-reply-105", 1)]
    assert [c["id"] for c in told(fake)[1]["comments"]] == [102, 103, 104, 105]


def test_two_edits_while_a_run_goes_make_one_edited_request(fake):
    opened(fake, 7451)
    route(fake)
    fake.editors[7451] = "dave"
    touch(fake, 7451, body="Edited once.")
    route(fake, minutes=5)
    touch(fake, 7451, body="Edited twice.")
    route(fake, minutes=5)
    assert len(sent(fake)) == 1 and [r["request_id"] for r in fake.support["pending"]] == [f"support-7451-edited-{sha12('Edited twice.')}"]
    finish(fake)
    route(fake, minutes=5)
    assert sent(fake)[1:] == [(f"support-7451-edited-{sha12('Edited twice.')}", 1)]


def test_a_request_whose_newest_event_is_under_two_minutes_old_starts_on_a_later_poll(fake):
    opened(fake, 7452, days_ago=2)
    says(fake, 111, 7452, minutes=1)
    route(fake)
    assert sent(fake) == [] and [r["request_id"] for r in fake.support["pending"]] == ["support-7452-reply-111"]
    says(fake, 112, 7452, minutes=0)
    route(fake, minutes=1)
    assert sent(fake) == []  # the newer comment holds it again
    route(fake, minutes=2)
    assert sent(fake) == [("support-7452-reply-112", 1)] and [c["id"] for c in told(fake)[0]["comments"]] == [111, 112]
