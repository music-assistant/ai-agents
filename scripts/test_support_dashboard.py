"""Tests of support_dashboard: SUPPORT.md, from the support entries and support's open issues.
Run: python -m pytest scripts/test_support_dashboard.py"""

import base64
import json
import os
import re
import sys
from datetime import datetime, timedelta, timezone

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import poll_replies as pr  # noqa: E402
import support_dashboard  # noqa: E402
import support_status  # noqa: E402
from sandbox_check import token_shapes  # noqa: E402

NOW = datetime(2026, 12, 8, 12, 0, tzinfo=timezone.utc)
TOKEN = "gh" + "p_" + "F4k3" * 9  # made up, and put together here so no file holds a token's shape
URL = "https://github.com/music-assistant/support/issues/{}"
TRIAGE = "music-assistant/ai-agents"


def at(hours):
    return (NOW - timedelta(hours=hours)).strftime("%Y-%m-%dT%H:%M:%SZ")


def entry(number, outcome="done", verdict="NEEDS_REPORTER_INFO", hours=1, summary="Asked for the log.", **more):
    return {"request_id": f"support-{number}-reply-{100 + number}", "issue": number, "attempt": 1, "time": at(hours), "outcome": outcome,
            "verdict": verdict, "posted": [URL.format(number) + "#issuecomment-1"] if outcome == "done" else [],
            "labels": {"added": [], "removed": []}, "summary": summary, **more}


def issue(number, title="Sonos group drops", days=3, waiting_on=None):
    return {"number": number, "title": title, "created_at": at(24 * days), "waiting_on": waiting_on}


def section(text, name):
    """The rows under a section's heading."""
    return text.split(f"## {name}\n", 1)[1].split("\n## ", 1)[0]


def row(number, title="Sonos group drops"):
    return f"[support#{number} {title}]({URL.format(number)})"


def test_each_issue_goes_to_its_section():
    entries = [entry(11, "failed", None, summary="The writer gave no usable answer."), entry(12, verdict="NEEDS_DECISION"),
               entry(13, verdict="LIKELY_CAUSE"), entry(14, verdict="NEEDS_HARDWARE_TEST"), entry(15, hours=30),
               entry(16, verdict="NEEDS_REPORTER_INFO", hours=2), entry(16, "incomplete", None, hours=1), entry(17, hours=30)]
    issues = [issue(11), issue(12), issue(13, waiting_on="team"), issue(14), issue(15, waiting_on="reporter"),
              issue(16, waiting_on="reporter", days=0), issue(17, waiting_on="release"), issue(18)]
    text = support_dashboard.build(entries, issues, now=NOW)
    assert text.startswith("# Support\n")
    assert [line for line in text.split("\n") if line.startswith("## ")] == [
        "## Needs a maintainer", "## Hardware hand-offs", "## Waiting on reporters", "## Answered today"]
    numbers = {name: re.findall(r"\[support#(\d+) ", section(text, name)) for name in
               ("Needs a maintainer", "Hardware hand-offs", "Waiting on reporters", "Answered today")}
    assert numbers == {"Needs a maintainer": ["11", "12", "13"], "Hardware hand-offs": ["14"], "Waiting on reporters": ["15", "16"],
                       "Answered today": ["12", "13", "14", "16"]}
    # Each row: the link, the verdict, the age and the summary
    assert f"- {row(12)} · NEEDS_DECISION · 3 days · Asked for the log." in section(text, "Needs a maintainer")
    assert f"- {row(16)} · NEEDS_REPORTER_INFO · today · Asked for the log." in section(text, "Waiting on reporters")
    assert f"- {row(11)} · failed · 3 days · The writer gave no usable answer." in section(text, "Needs a maintainer")


def test_a_fix_in_review_needs_a_maintainer_and_a_build_to_test_waits_on_its_reporter():
    fix = {"number": 9000, "ours": True, "stage": "review", "build": None, "superseded": None}
    issues = [issue(21, waiting_on="team") | {"fix": fix},
              issue(22, waiting_on="reporter") | {"fix": fix | {"stage": "testing", "build": "2.11.0rc11"}}]
    text = support_dashboard.build([entry(21, verdict="LIKELY_CAUSE"), entry(22, verdict="LIKELY_CAUSE")], issues, now=NOW)
    pull = "[music-assistant/server#9000](https://github.com/music-assistant/server/pull/9000)"
    assert f"- {row(21)} · LIKELY_CAUSE · 3 days · Asked for the log. · fix {pull}, in review" in section(text, "Needs a maintainer")
    assert f"- {row(22)} · LIKELY_CAUSE · 3 days · Asked for the log. · fix {pull}, in 2.11.0rc11, to be confirmed" in section(
        text, "Waiting on reporters")


def test_an_empty_section_says_so():
    text = support_dashboard.build([], [], now=NOW)
    assert section(text, "Hardware hand-offs").strip() == "_None._"


def test_held_rows_show_the_draft_and_the_reason_inside_details():
    draft = "Try **restarting** the player.\n\n```\nlog line </details> <b>\n```\n\nThen </details><script>x</script> send the log."
    entries = [entry(12, "held", "LIKELY_CAUSE", summary="Thinks the group leader drops.", draft=draft, check_reason="It guesses at <i>the</i> cause.")]
    text = support_dashboard.build(entries, [issue(12)], now=NOW)
    found = section(text, "Needs a maintainer")
    assert f"- {row(12)} · held, LIKELY_CAUSE · 3 days · Thinks the group leader drops." in found
    details = found[found.index("<details>"):]
    assert text.count("<details>") == text.count("</details>") == 1 and details.rstrip().endswith("</details>")
    assert "Try **restarting** the player." in details and "send the log." in details and "the</i> cause." not in details
    assert "It guesses at" in details and "cause." in details
    # Nothing of theirs can open or close a tag
    assert "<script>" not in text and "<b>" not in text and "<i>" not in text
    # Inside the list item, so that the row and its details stay together
    assert all(line.startswith("  ") or not line for line in details.split("\n")[1:])


def test_a_held_revision_shows_both_drafts_inside_details():
    entries = [entry(12, "held", "LIKELY_CAUSE", draft="Thanks! Restart the player.", first_reply="Restart </details> it.",
                     check_reason="Still vague."),
               entry(13, "held", "LIKELY_CAUSE", draft="Only one.", first_reply=None, check_reason="r")]
    text = section(support_dashboard.build(entries, [issue(12), issue(13)], now=NOW), "Needs a maintainer")
    first, second = text.split("- [support#13", 1)
    details = first[first.index("<details>"):]
    assert details.count("</details>") == 1 and details.rstrip().endswith("</details>")
    assert "Thanks! Restart the player." in details and "Restart &lt;/details> it." in details
    assert details.index("Thanks! Restart") < details.index("Restart &lt;/details>") < details.index("Still vague.")
    assert "Only one." in second and "before" not in second.lower()


def test_a_held_row_without_a_draft_says_so():
    entries = [entry(12, "held", "NOTHING_TO_SAY", draft=None, check_reason="")]
    details = section(support_dashboard.build(entries, [issue(12)], now=NOW), "Needs a maintainer")
    assert "_No draft._" in details and "<details>" in details


def test_dashboard_never_holds_a_token_shaped_string_or_an_html_comment():
    planted = f"see {TOKEN} <!-- marley support-12-reply-1 issue reply --> @alice"
    entries = [entry(12, "held", "LIKELY_CAUSE", summary=planted, draft=f"Reply.\n\n{planted}\n\n-->", check_reason=planted),
               entry(13, verdict="NEEDS_DECISION", summary="fine <!-- x"), entry(14, verdict="NEEDS_HARDWARE_TEST", summary=f"`{TOKEN}`")]
    issues = [issue(12, title=planted), issue(13, title="[a](b) ] [ <!-- y -->"), issue(14, title=f"{TOKEN}")]
    text = support_dashboard.build(entries, issues, now=NOW)
    assert not token_shapes(text.encode()) and TOKEN not in text
    assert "<!--" not in text and "-->" not in text and "@alice" not in text
    # The rows are still there, each with its own link
    for number in (12, 13, 14):
        assert f"]({URL.format(number)})" in text and f"[support#{number} " in text
    assert text.count("<details>") == text.count("</details>") == 1


def test_a_bad_verdict_or_outcome_is_not_shown():
    entries = [entry(12, "held", verdict="<b>BAD", draft="x", check_reason="y")]
    text = support_dashboard.build(entries, [issue(12)], now=NOW)
    assert f"- {row(12)} · held · 3 days ·" in text and "BAD" not in text


class FakeApi:
    def __init__(self, entries, issues, comments, sha="m1"):
        self.files = {"responses/support-{}.json".format(n): log for n, log in entries.items()}
        self.issues, self.comments, self.sha, self.put = issues, comments, sha, []

    def __call__(self, method, path, token, body=None, **more):
        assert token == "state-token"
        if method == "PUT":
            assert path == f"repos/{TRIAGE}/contents/SUPPORT.md"
            self.put.append(body)
            return {"content": {"sha": "m2"}}
        assert method == "GET"
        if path == f"repos/{TRIAGE}/git/trees/responses:responses":
            return {"tree": [{"path": name.split("/")[1], "sha": "x"} for name in self.files] + [{"path": "server-1.json", "sha": "y"}]}
        if path.startswith("repos/music-assistant/support/issues?state=open"):
            return self.issues if path.endswith("page=1") else []
        if found := re.fullmatch(r"repos/music-assistant/support/issues/(\d+)/comments\?per_page=100&page=1", path):
            return self.comments.get(int(found[1]), [])
        if found := re.fullmatch(rf"repos/{TRIAGE}/contents/(responses/support-\d+\.json)\?ref=responses", path):
            return {"sha": "e", "content": base64.b64encode(json.dumps(self.files[found[1]]).encode()).decode()} if found[1] in self.files else None
        if path == f"repos/{TRIAGE}/contents/SUPPORT.md?ref=main":
            return {"sha": self.sha, "content": base64.b64encode(b"# Support\n").decode()} if self.sha else None
        if path == f"repos/{TRIAGE}/branches/main":
            return {"name": "main"}
        raise AssertionError(path)


def github_issue(number, title="Sonos group drops", pull=False):
    found = {"number": number, "title": title, "created_at": at(72), "html_url": URL.format(number), "labels": []}
    return {**found, "pull_request": {}} if pull else found


@pytest.fixture
def env(monkeypatch):
    monkeypatch.setenv("GITHUB_REPOSITORY", TRIAGE)
    monkeypatch.setenv("STATE_TOKEN", "state-token")
    monkeypatch.setenv("SUPPORT_ISSUES", "on")
    monkeypatch.delenv("DRY_RUN", raising=False)
    monkeypatch.setattr(pr, "clock", lambda: NOW)


def test_main_writes_support_md_on_main_from_the_open_issues_with_entries(env, monkeypatch):
    status = {"id": 9, "user": {"login": "Bot-MArley", "id": pr.BOT_ID, "type": "User"},
              "body": support_status.render({"v": 1, "waiting_on": "team"}, {"summary": "A maintainer will look at this.", "waiting_on": "team", "cause": None})}
    fake = FakeApi({12: [entry(12, verdict="LIKELY_CAUSE")], 13: [entry(13)], 40: [entry(40)]},
                   [github_issue(12), github_issue(13), github_issue(14), github_issue(15, pull=True)], {12: [status]})
    monkeypatch.setattr(pr, "api", fake)
    monkeypatch.setattr(support_dashboard.needs_triage, "api", fake)  # its own name for it
    written = []
    monkeypatch.setattr(support_dashboard.needs_triage, "write_main", lambda *args: written.append(args))
    assert support_dashboard.main() == 0
    # Through a pull request: main's ruleset refuses a direct push
    (repo, token, files, message), = written
    assert (repo, token, set(files), files["SUPPORT.md"][1], fake.put) == (TRIAGE, "state-token", {"SUPPORT.md"}, "m1", [])
    assert message == f"Support dashboard {NOW:%Y-%m-%d %H:%M} UTC"
    text = files["SUPPORT.md"][0]
    assert re.findall(r"\[support#(\d+) ", section(text, "Needs a maintainer")) == ["12"]
    assert "support#14" not in text and "support#15" not in text and "support#40" not in text
    assert text == support_dashboard.build([entry(12, verdict="LIKELY_CAUSE"), entry(13)],
                                           [{**github_issue(12), "waiting_on": "team", "fix": None},
                                            {**github_issue(13), "waiting_on": None, "fix": None}], now=NOW)


def test_main_fails_when_github_lists_no_issues_though_there_are_entries(env, monkeypatch):
    monkeypatch.setattr(pr, "api", FakeApi({12: [entry(12)]}, [github_issue(15, pull=True)], {}))
    monkeypatch.setattr(support_dashboard.needs_triage, "write_main", lambda *args: pytest.fail("wrote SUPPORT.md"))
    with pytest.raises(RuntimeError, match="no open issues"):
        support_dashboard.main()


def test_main_writes_nothing_when_support_md_is_unchanged(env, monkeypatch):
    fake = FakeApi({}, [], {})
    monkeypatch.setattr(pr, "api", fake)
    text = support_dashboard.build([], [], now=NOW)
    monkeypatch.setattr(support_dashboard.needs_triage, "read_text", lambda *a: (text, "m1"))
    assert support_dashboard.main() == 0 and fake.put == []


@pytest.mark.parametrize("value", [None, "", "off"])
def test_main_does_nothing_unless_support_issues_is_on(env, monkeypatch, value):
    monkeypatch.setattr(pr, "api", lambda *a, **k: pytest.fail("called GitHub"))
    if value is None:
        monkeypatch.delenv("SUPPORT_ISSUES")
    else:
        monkeypatch.setenv("SUPPORT_ISSUES", value)
    assert support_dashboard.main() == 0
