"""Tests for dashboard_build.py: the shadow dashboard rebuilt from saved results. Run: python -m pytest scripts/test_dashboard_build.py"""

import base64
import copy
import hashlib
import json
import re
import sys
import urllib.error
from datetime import timedelta
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import dashboard  # noqa: E402
import dashboard_build as build  # noqa: E402
import needs_triage  # noqa: E402
import poll_replies as pr  # noqa: E402
import review_results  # noqa: E402
from fake_github import comment  # noqa: E402
from test_triage_act import Fake as ActingFake  # noqa: E402

TRIAGE = "music-assistant/pr-triage"
SHADOW = "dashboard-shadow"
H, OLD = "a" * 40, "c" * 40
URL = "https://github.com/music-assistant/server/pull/{}"
ANSWER = {"decisions": [], "spec": [], "human_points": [], "summary": "Close."}
ROUTINE_BLOCK = (f'<details><summary><a href="{URL.format(1)}">server#1</a> PR 1 (S, ready to merge)</summary>\n\n'
                 "The routine's own words.\n\n</details>\n\n")


def b64(text):
    return base64.b64encode(text.encode()).decode()


class Fake(ActingFake):
    """fake_github with the open PRs listed, the responses tree, gpt-results and the files of pr-triage's branches, and test_triage_act's
    timeline, workflow runs and dispatches."""

    def __init__(self):
        super().__init__()
        self.prs = {}
        self.results = {}  # "results/...json": its value on gpt-results
        self.texts = {}  # (branch, path): a file's text on pr-triage
        self.text_shas = {}
        self.branches = {"main"}
        self.puts = []  # the body of every PUT
        self.pulls = []  # the head branch of each pull request opened, by number

    def api(self, method, path, token, body=None, accept=None, raw=False, errors="strict"):
        if method == "PUT":
            self.puts.append((path, body))
        return super().api(method, path, token, body, accept, raw, errors)

    def _get(self, repo, rest):
        if rest == "pulls":
            return [copy.deepcopy(p) for key, p in sorted(self.prs.items()) if key.split("#")[0] == repo and p["state"] == "open"]
        if match := re.fullmatch(r"pulls/(\d+)/commits", rest):
            return [{"sha": c["sha"], "commit": {"message": "", "committer": {"date": c["date"]}}} for c in self.commits.get(f"{repo}#{match.group(1)}", [])]
        return super()._get(repo, rest)

    def _triage(self, method, rest, body, raw, query=""):
        ref = query.removeprefix("ref=")
        if rest == "git/trees/responses:responses":
            return {"tree": [{"path": f"{key}.json", "type": "blob", "sha": self.shas.get(f"responses/{key}.json", "f0")} for key in self.responses],
                    "truncated": False}
        if rest.startswith("contents/results/"):
            assert method == "GET" and ref == "gpt-results"
            there = self.results.get(rest.removeprefix("contents/"))
            return None if there is None else {"content": b64(json.dumps(there)), "sha": "r0"}
        if rest == f"branches/{SHADOW}":
            return {"name": SHADOW} if SHADOW in self.branches else None
        if rest == "git/ref/heads/main":
            return {"object": {"sha": "m" * 40}}
        if rest == "git/refs":  # as GitHub: the new branch starts at main's commit, so it has main's files
            branch = body["ref"].removeprefix("refs/heads/")
            self.branches.add(branch)
            for (on, path), text in list(self.texts.items()):
                if on == "main":
                    self.texts[(branch, path)] = text
                    self.text_shas[(branch, path)] = self.text_shas.get((on, path), "t0")
            return {}
        if match := re.fullmatch(r"contents/(state\.json|DASHBOARD\.md|cache\.json|COMPARE\.md|summaries\.json|actions\.json)", rest):
            path = match.group(1)
            if method == "GET":
                text = self.texts.get((ref, path))
                return text if raw or text is None else {"content": b64(text), "sha": self.text_shas.get((ref, path), "t0")}
            branch = body["branch"]
            assert branch in self.branches
            there = (branch, path) in self.texts
            if there and not body.get("sha"):  # as GitHub: a PUT without a sha for a file that exists
                raise RuntimeError("422 invalid") from urllib.error.HTTPError(path, 422, "Unprocessable", {}, None)
            if body.get("sha") != (self.text_shas.get((branch, path), "t0") if there else None):
                raise RuntimeError("sha conflict") from urllib.error.HTTPError(path, 409, "Conflict", {}, None)
            assert branch != "main", "main takes no direct push"
            self.texts[(branch, path)] = base64.b64decode(body["content"]).decode()
            self.text_shas[(branch, path)] = f"t{len(self.puts)}"
            return {"content": {"sha": self.text_shas[(branch, path)]}, "commit": {"sha": f"c{len(self.puts)}"}}
        if rest == "pulls" and method == "POST":
            assert body["base"] == "main" and body["head"] in self.branches
            self.pulls.append(body["head"])
            return {"number": len(self.pulls)}
        if match := re.fullmatch(r"pulls/(\d+)/merge", rest):  # as GitHub's squash: main takes the branch's files
            branch = self.pulls[int(match.group(1)) - 1]
            for (on, path), text in list(self.texts.items()):
                if on == branch:
                    self.texts[("main", path)], self.text_shas[("main", path)] = text, self.text_shas[(on, path)]
            return {"merged": True}
        if rest.startswith("git/refs/heads/") and method == "DELETE":
            self.branches.discard(rest.removeprefix("git/refs/heads/"))
            return None
        return super()._triage(method, rest, body, raw, query)

    def shadow(self, path):
        text = self.texts.get((SHADOW, path))
        return json.loads(text) if text is not None and path.endswith(".json") else text


def pull(number, head=H, **over):
    return {"number": number, "state": "open", "title": f"PR {number}", "body": "", "user": {"login": "carol", "type": "User"},
            "draft": False, "head": {"sha": head}, "base": {"ref": "dev"}, "additions": 10, "deletions": 2, "mergeable_state": "clean",
            "author_association": "CONTRIBUTOR", "updated_at": "2026-12-05T08:00:00Z", "html_url": URL.format(number), **over}


def push_entry(number, head=H, **over):
    return {"request_id": f"server-{number}-push-{head[:12]}", "attempt": 1, "action": "push", "head_sha": head, "read_all": True,
            "legs": {"claude": "ok", "grok": "ok", "sage": "ok"}, "judge": "ok", "verdict": "almost-ready", "outcome": "done",
            "time": "2026-12-05T07:00:00+00:00", "posted": [], "open_points": [], "hardware": {"needed": False, "ok": False}, **over}


def reviewed(gh, number, head=H):
    """An ok push entry for the head, with its judge and leg files on gpt-results."""
    gh.responses[f"server-{number}"] = [push_entry(number, head)]
    rid = push_entry(number, head)["request_id"]
    gh.results[review_results.result_path("server", number, head, "judge")] = {"status": "ok", "head_sha": head, "answer": ANSWER, "request_id": rid}
    gh.results[review_results.result_path("server", number, head, "claude")] = {
        "status": "ok", "head_sha": head, "findings": [], "earlier": [], "blast_radius": [], "unread": [], "summary": "s", "request_id": rid}
    for leg in ("grok", "sage"):
        gh.results[review_results.result_path("server", number, head, leg)] = {"status": "ok", "head_sha": head, "findings": [], "request_id": rid}


def routine(gh, prs, dashboard_text="Routine summary.\n\n### Per PR\n\n"):
    gh.texts[("main", "state.json")] = json.dumps({"last_run_at": "2026-12-05T06:00:00+00:00", "prs": prs})
    gh.texts[("main", "DASHBOARD.md")] = dashboard_text


def routine_entry(**over):
    return {"repo": "server", "number": 1, "title": "PR 1", "head_sha": H, "reviewed_head_sha": H, "size": "S",
            "verdict": "ready to merge", "status": "needs maintainer attention", "attention_since": "2026-12-05T05:00:00+00:00", **over}


@pytest.fixture
def gh(monkeypatch, tmp_path):
    """server#1 by carol on head H, an empty routine state on main and no dashboard-shadow branch yet."""
    for name, value in (("TRIAGE_BY", "shadow"), ("PUSHES_BY", "github"), ("REVIEWS_BY", "github"), ("GITHUB_REPOSITORY", TRIAGE),
                        ("BOT_TOKEN", "bot"), ("STATE_TOKEN", "state"), ("GITHUB_OUTPUT", str(tmp_path / "output")), ("RUNNER_TEMP", str(tmp_path))):
        monkeypatch.setenv(name, value)
    monkeypatch.delenv("DRY_RUN", raising=False)
    monkeypatch.delenv("DASHBOARD_BY", raising=False)
    gh = Fake()
    gh.prs["server#1"] = pull(1)
    routine(gh, {})
    for target in (pr, needs_triage, review_results):
        monkeypatch.setattr(target, "api", gh.api)
    monkeypatch.setattr(pr, "clock", lambda: gh.now)
    return gh


def matrix_cell(text, row, column):
    line = next(line for line in text.splitlines() if line.startswith(f"| {row} |"))
    return [cell.strip() for cell in line.strip("|").split("|")][1 + dashboard.COLUMNS.index(column)]


def blocks(text):
    return dict(dashboard.parse(text)[2])


def writes(gh):
    return [c for c in gh.calls if c.startswith(("PUT ", "POST ", "PATCH ", "DELETE "))]


def test_off_unless_shadow(gh, monkeypatch):
    monkeypatch.delenv("TRIAGE_BY")
    assert build.main([]) == 0
    assert writes(gh) == []
    monkeypatch.setenv("TRIAGE_BY", "shadow")
    monkeypatch.setenv("PUSHES_BY", "claude")
    assert build.main([]) == 0
    assert writes(gh) == []


def test_builds_actions_reviewed_pr(gh):
    reviewed(gh, 1)
    assert build.main([]) == 0
    entry = gh.shadow("state.json")["prs"]["server#1"]
    assert entry["verdict"] == "almost ready" and entry["status"] == "waiting for author" and entry["reviewed_head_sha"] == H
    text = gh.shadow("DASHBOARD.md")
    assert "server#1" in matrix_cell(text, "waiting for author", "almost ready")
    assert blocks(text)["server#1"].startswith(f'<details><summary><a href="{URL.format(1)}">server#1</a> PR 1 (S, almost ready')
    assert "Close." in blocks(text)["server#1"]
    cached = gh.shadow("cache.json")["server#1"]
    assert cached["carried"] is False and cached["entry"] == entry and cached["block"] == blocks(text)["server#1"]
    team = hashlib.sha256(b"alice,bob").hexdigest()[:12]
    assert cached["fingerprint"] == ["2026-12-05T08:00:00Z", H, "f0", False, None, None, None, None, [], team]


def test_carries_over_routine_entry(gh):
    routine(gh, {"server#1": routine_entry()}, "Routine summary.\n\n### Per PR\n\n" + ROUTINE_BLOCK)
    assert build.main([]) == 0
    summary, _, rest = ROUTINE_BLOCK.partition("\n")
    assert blocks(gh.shadow("DASHBOARD.md"))["server#1"] == summary + "\n\n_Carried over from the hourly routine._\n" + rest
    assert gh.shadow("state.json")["prs"]["server#1"] == routine_entry()
    assert gh.shadow("cache.json")["server#1"]["carried"] is True
    assert "server#1" in matrix_cell(gh.shadow("DASHBOARD.md"), "needs maintainer attention", "ready to merge")


def test_old_head_results_are_not_current(gh):
    reviewed(gh, 1, head=OLD)
    routine(gh, {"server#1": routine_entry(head_sha=OLD, reviewed_head_sha=OLD)}, "Routine summary.\n\n### Per PR\n\n" + ROUTINE_BLOCK)
    assert build.main([]) == 0
    entry = gh.shadow("state.json")["prs"]["server#1"]
    assert entry["verdict"] is None and "not reviewed on this head" in entry["badges"]
    text = gh.shadow("DASHBOARD.md")
    placed = next(line for line in text.splitlines() if line.startswith("**Not placed**"))
    assert "server#1" in placed and "not reviewed on this head" in placed
    assert "The routine's own words." not in text
    assert gh.shadow("cache.json")["server#1"]["carried"] is False


def test_carry_over_keeps_legacy_shapes(gh):
    approved = (gh.now - timedelta(days=2)).isoformat()
    stub = {"repo": "server", "number": 9, "title": "Old", "size": "S", "auto_approved_at": approved, "closed": True}
    legacy = routine_entry(hardware_test="asked", post_failed=None, behind="behind dev by 3")
    routine(gh, {"server#1": legacy, "server#9": stub}, "Routine summary.\n\n### Per PR\n\n" + ROUTINE_BLOCK)
    assert build.main([]) == 0
    prs = gh.shadow("state.json")["prs"]
    assert prs["server#1"] == legacy and prs["server#9"] == stub
    assert "behind dev by 3" in gh.shadow("DASHBOARD.md")


def test_failed_fetch_keeps_previous_entry(gh, capsys):
    gh.prs["server#2"] = pull(2)
    reviewed(gh, 1)
    reviewed(gh, 2)
    assert build.main([]) == 0
    before = gh.shadow("cache.json")["server#2"]
    for number in (1, 2):
        gh.prs[f"server#{number}"].update(title=f"PR {number} renamed", updated_at="2026-12-05T09:00:00Z")
    gh.broken.add("repos/music-assistant/server/pulls/2/reviews")
    assert build.main([]) == 0
    prs, text = gh.shadow("state.json")["prs"], gh.shadow("DASHBOARD.md")
    assert prs["server#1"]["title"] == "PR 1 renamed" and prs["server#2"] == before["entry"]
    assert blocks(text)["server#2"] == before["block"] and "PR 1 renamed" in blocks(text)["server#1"]
    assert gh.shadow("cache.json")["server#2"] == before
    out = capsys.readouterr().out
    assert re.search(r"warning: .*server#2.*RuntimeError", out) and "broken in the test" not in out


def test_failed_listing_keeps_the_repos_cached_prs(gh, capsys):
    reviewed(gh, 1)
    assert build.main([]) == 0
    before = gh.shadow("cache.json")["server#1"]
    gh.broken.add("repos/music-assistant/server/pulls?")
    assert build.main([]) == 0
    assert gh.shadow("state.json")["prs"]["server#1"] == before["entry"]
    assert blocks(gh.shadow("DASHBOARD.md"))["server#1"] == before["block"]
    out = capsys.readouterr().out
    assert re.search(r"warning: .*server.*RuntimeError", out) and "broken in the test" not in out


def test_unchanged_fingerprint_skips_fetch(gh):
    reviewed(gh, 1)
    assert build.main([]) == 0
    first = gh.shadow("cache.json")
    gh.calls.clear()
    assert build.main([]) == 0
    assert not any("pulls/1/" in c or "pulls/1?" in c for c in gh.calls)
    assert gh.calls.count("GET repos/music-assistant/server/pulls/1") == 1  # only the PR itself, for what the base branch changes
    assert gh.shadow("cache.json") == first
    assert "server#1" in blocks(gh.shadow("DASHBOARD.md"))


def test_a_kept_pr_shows_a_merge_conflict_the_base_branch_brought(gh):
    reviewed(gh, 1)
    assert build.main([]) == 0
    assert "merge conflict" not in gh.shadow("DASHBOARD.md")
    gh.prs["server#1"]["mergeable_state"] = "dirty"  # the base moved: GitHub leaves updated_at as it was
    gh.calls.clear()
    assert build.main([]) == 0
    entry = gh.shadow("state.json")["prs"]["server#1"]
    assert entry["merge_conflict"] is True and entry["behind"] is False and gh.shadow("cache.json")["server#1"]["entry"] == entry
    assert "server#1" in matrix_cell(gh.shadow("DASHBOARD.md"), "waiting for author", "almost ready")
    assert re.search(r"server#1[^\n]*merge conflict", gh.shadow("DASHBOARD.md"))
    assert not any("pulls/1/reviews" in c for c in gh.calls)
    gh.prs["server#1"]["mergeable_state"] = "behind"
    assert build.main([]) == 0
    entry = gh.shadow("state.json")["prs"]["server#1"]
    assert entry["merge_conflict"] is False and entry["behind"] is True


def test_a_kept_pr_whose_title_or_draft_state_changed_quietly_is_built_again(gh):
    reviewed(gh, 1)
    assert build.main([]) == 0
    gh.prs["server#1"].update(title="PR 1 renamed", draft=True)
    gh.calls.clear()
    assert build.main([]) == 0
    entry = gh.shadow("state.json")["prs"]["server#1"]
    assert entry["title"] == "PR 1 renamed" and entry["draft"] is True and entry["status"] == "draft"
    assert "PR 1 renamed" in blocks(gh.shadow("DASHBOARD.md"))["server#1"] and any("pulls/1/reviews" in c for c in gh.calls)


def test_reporter_reply_on_team_pr(gh):
    gh.prs["server#1"].update(user={"login": "alice", "type": "User"}, body="Fixes music-assistant/support#5")
    reviewed(gh, 1)
    gh.add(comment(1, "support", 5, "Could you test the beta?", login="alice", minutes_ago=600))
    gh.add(comment(2, "support", 5, "Works for me now.", login="dave", minutes_ago=30))
    assert build.main([]) == 0
    entry = gh.shadow("state.json")["prs"]["server#1"]
    assert entry["status"] == "needs maintainer attention" and entry["support_issues"] == [5]
    assert "Reporter replied: [server#1]" in gh.shadow("DASHBOARD.md")
    gh.calls.clear()
    assert build.main([]) == 0
    assert any("support/issues/5/comments" in c for c in gh.calls)  # a Team PR with support links is looked at every run


def test_creates_branch_when_missing(gh):
    assert build.main([]) == 0
    assert f"POST repos/{TRIAGE}/git/refs" in gh.calls
    assert SHADOW in gh.branches
    gh.calls.clear()
    assert build.main([]) == 0
    assert f"POST repos/{TRIAGE}/git/refs" not in gh.calls


@pytest.mark.parametrize("left_over", [False, True])
def test_main_files_on_a_new_branch_are_not_a_previous_run(gh, left_over):
    """A branch made from main holds main's state.json and DASHBOARD.md: on the first run (or after a first run that died before
    writing) they are overwritten, never read as the shadow's last run."""
    recent = (gh.now - timedelta(days=2)).isoformat()
    routine(gh, {"server#8": {"repo": "server", "number": 8, "title": "Gone", "size": "S", "auto_approved_at": recent}})
    if left_over:  # made by a run that died before its writes, and main's state.json has changed since
        gh.branches.add(SHADOW)
        gh.texts[(SHADOW, "state.json")], gh.text_shas[(SHADOW, "state.json")] = gh.texts[("main", "state.json")], "old"
        gh.texts[(SHADOW, "DASHBOARD.md")] = gh.texts[("main", "DASHBOARD.md")]
    assert build.main([]) == 0
    state = gh.shadow("state.json")
    assert state["last_run_at"] == gh.now.isoformat() and "server#8" not in state["prs"]
    assert not gh.shadow("DASHBOARD.md").startswith("Routine summary.")


def test_compare_md_is_written_with_the_routines_differences(gh):
    reviewed(gh, 1)
    routine(gh, {"server#1": routine_entry(size="XL")})
    assert build.main([]) == 0
    text = gh.shadow("COMPARE.md")
    assert text.startswith("# Compare, ") and "| server#1 | size | XL |" in text
    assert [path for path, _ in gh.puts].index(f"repos/{TRIAGE}/contents/COMPARE.md") < len(gh.puts) - 1


def test_state_json_is_written_last(gh):
    reviewed(gh, 1)
    assert build.main([]) == 0
    assert gh.puts[-1][0].endswith("contents/state.json")
    before = gh.shadow("state.json")
    gh.later(60)
    gh.broken.add(f"PUT repos/{TRIAGE}/contents/cache.json")
    with pytest.raises(RuntimeError):
        build.main([])
    assert gh.shadow("state.json") == before


def test_unchanged_pr_is_rebuilt_when_an_approve_is_requested(gh):
    reviewed(gh, 1)
    assert build.main([]) == 0
    gh.state["approve_requests"] = {"server#1": {"head_sha": H, "time": gh.now.isoformat()}}
    gh.calls.clear()
    assert build.main([]) == 0
    assert any("pulls/1/reviews" in c for c in gh.calls)
    assert "approve requested" in gh.shadow("state.json")["prs"]["server#1"]["badges"]


def test_new_pr_that_fails_waits_for_the_next_run(gh, capsys):
    reviewed(gh, 1)
    assert build.main([]) == 0
    gh.prs["server#2"] = pull(2)
    reviewed(gh, 2)
    gh.broken.add("repos/music-assistant/server/pulls/2/reviews")
    assert build.main([]) == 0
    assert "server#2" not in gh.shadow("state.json")["prs"] and "server#2" not in blocks(gh.shadow("DASHBOARD.md"))
    assert "server#1" in gh.shadow("state.json")["prs"]
    assert re.search(r"warning: .*server#2", capsys.readouterr().out)


def test_failure_on_a_cold_cache_writes_nothing(gh):
    reviewed(gh, 1)
    gh.broken.add("repos/music-assistant/server/pulls/1/reviews")
    with pytest.raises(RuntimeError):
        build.main([])
    assert writes(gh) == [] and SHADOW not in gh.branches


def test_a_cold_run_where_one_pr_fails_writes_the_others(gh, capsys):
    gh.prs["server#2"] = pull(2)
    reviewed(gh, 1)
    reviewed(gh, 2)
    gh.broken.add("repos/music-assistant/server/pulls/2/reviews")
    assert build.main([]) == 0
    prs = gh.shadow("state.json")["prs"]
    assert "server#1" in prs and "server#2" not in prs and set(gh.shadow("cache.json")) == {"server#1"}
    assert re.search(r"warning: .*server#2", capsys.readouterr().out)


def test_fetching_stops_under_the_floor_of_state_token_calls_and_keeps_the_cached_entries(gh, monkeypatch, capsys):
    monkeypatch.setattr(pr, "CALLS_LEFT", {})
    for number in (1, 2, 3):
        gh.prs[f"server#{number}"] = pull(number)
        reviewed(gh, number)
    assert build.main([]) == 0
    before = gh.shadow("cache.json")
    for number in (1, 2, 3):
        gh.prs[f"server#{number}"].update(title=f"PR {number} renamed", updated_at="2026-12-05T09:00:00Z")
    gh.prs["server#4"] = pull(4)
    reviewed(gh, 4)
    gh.hooks.append(("repos/music-assistant/server/pulls/1/reviews", lambda: pr.CALLS_LEFT.update(state="299")))
    capsys.readouterr()
    gh.calls.clear()
    assert build.main([]) == 0
    prs, out =gh.shadow("state.json")["prs"], capsys.readouterr().out
    assert prs["server#1"]["title"] == "PR 1 renamed"
    assert prs["server#2"] == before["server#2"]["entry"] and prs["server#3"] == before["server#3"]["entry"] and "server#4" not in prs
    assert gh.shadow("cache.json")["server#2"] == before["server#2"]
    assert not any("pulls/2/reviews" in c or "pulls/3/reviews" in c or "pulls/4/reviews" in c for c in gh.calls)
    assert len(re.findall(r"warning: .*299", out)) == 1


def test_a_cold_run_under_the_floor_before_any_pr_is_built_writes_nothing(gh, monkeypatch, capsys):
    monkeypatch.setattr(pr, "CALLS_LEFT", {"state": "120"})  # the live pushes used github.token up already
    gh.prs["server#2"] = pull(2)
    reviewed(gh, 1)
    reviewed(gh, 2)
    with pytest.raises(RuntimeError):
        build.main([])
    assert writes(gh) == [] and SHADOW not in gh.branches
    assert not any("pulls/1/reviews" in c or "pulls/2/reviews" in c for c in gh.calls)


def test_the_run_logs_the_calls_left_of_both_tokens(gh, monkeypatch, capsys):
    monkeypatch.setattr(pr, "CALLS_LEFT", {"state": "812", "bot": "4321"})
    assert build.main([]) == 0
    assert "API calls left this hour: STATE_TOKEN 812, BOT_TOKEN 4321" in capsys.readouterr().out.splitlines()[-1]


def test_never_writes_main(gh):
    reviewed(gh, 1)
    routine(gh, {"server#1": routine_entry()})
    main_state = gh.texts[("main", "state.json")]
    assert build.main([]) == 0
    assert build.main([]) == 0
    assert gh.puts and all(body.get("branch") == SHADOW for _, body in gh.puts)
    assert {path.rsplit("/", 1)[-1] for path, _ in gh.puts} == {"state.json", "DASHBOARD.md", "cache.json", "COMPARE.md"}
    assert gh.texts[("main", "state.json")] == main_state
    assert not [c for c in writes(gh) if not c.startswith(f"PUT repos/{TRIAGE}/contents/") and c != f"POST repos/{TRIAGE}/git/refs"]


def test_dry_run_writes_nothing(gh, monkeypatch):
    monkeypatch.setenv("DRY_RUN", "1")
    reviewed(gh, 1)
    assert build.main([]) == 0
    assert writes(gh) == []


def judged_with(gh, number=1, head=H, **answer):
    """The saved judge of the head with these keys added to its answer."""
    gh.results[review_results.result_path("server", number, head, "judge")]["answer"] = {**ANSWER, **answer}


def board(**over):
    return {"fit": "no", "items": [], "covers": "", "draft": None, **over}


def triaged(**over):
    return {"author_says_untested": False, "device": "BluOS player", "bugfix": False, "breaking": False, "held": False, "board": board(), **over}


def server_pull(gh, number=1, **over):
    gh.prs[f"server#{number}"].update(base={"ref": "dev", "repo": {"name": "server"}}, **over)


def planned_of(gh, key="server#1"):
    return gh.shadow("state.json")["prs"][key].get("planned")


def hardware_ask(gh):
    reviewed(gh, 1)
    gh.responses["server-1"] = [push_entry(1, hardware={"needed": True, "ok": False})]
    judged_with(gh, triage=triaged())
    server_pull(gh)


def test_planned_hardware_ask_on_reviewed_pr(gh):
    hardware_ask(gh)
    assert build.main([]) == 0
    items = planned_of(gh)
    assert [i["action"] for i in items] == ["ask hardware"] and items[0]["text"].startswith("@carol Changes in this area must be tested")
    assert any("issues/1/timeline" in c for c in gh.calls)
    assert "- Would do (shadow): ask hardware on [server#1](https://github.com/music-assistant/server/pull/1): " in gh.shadow("DASHBOARD.md")
    assert "**Would do (shadow):**" in blocks(gh.shadow("DASHBOARD.md"))["server#1"]


def test_link_already_on_the_issue_plans_nothing(gh):
    reviewed(gh, 1)
    judged_with(gh, triage=triaged(board=board(covers="Adds the thing.")))
    server_pull(gh, body="Fixes music-assistant/backlog#5")
    gh.backlog[5] = {"issue": {"number": 5, "title": "The thing", "state": "open"}, "comments": []}
    assert build.main([]) == 0
    assert [i["action"] for i in planned_of(gh)] == ["board link"] and gh.shadow("state.json")["prs"]["server#1"]["backlog"] == [5]
    link = comment(9, "backlog", 5, f"{URL.format(1)}\n\nAdds the thing.")
    link["user"] = {"login": "Bot-MArley", "id": pr.BOT_ID, "type": "User"}
    gh.backlog[5]["comments"].append(link)
    gh.later(60)
    assert build.main([]) == 0
    assert planned_of(gh) == []


def test_offer_quotes_the_cleaned_title(gh):
    reviewed(gh, 1)
    judged_with(gh, triage=triaged(board=board(fit="existing", items=[12], covers="x")))
    server_pull(gh)
    gh.backlog[12] = {"issue": {"number": 12, "title": "Fix @someone <!-- x --> [y](https://evil.example)", "state": "open"}, "comments": []}
    assert build.main([]) == 0
    [item] = planned_of(gh)
    assert "(Fix someone  y)" in item["text"] and "evil.example" not in item["text"]
    gh.backlog[12]["issue"]["title"] = "x" * 200
    gh.later(60)
    gh.prs["server#1"]["updated_at"] = "2026-12-05T09:00:00Z"
    assert build.main([]) == 0
    assert planned_of(gh) == [build.planned.note("board offer", "question: backlog#12 has no title to quote")]


def test_planned_queue_merge(gh):
    reviewed(gh, 1)
    server_pull(gh)
    gh.state["merge_requests"] = {"server#1": {"head_sha": H, "by": "alice", "time": gh.now.isoformat()}}
    gh.reviews["server#1"] = [{"id": 1, "state": "APPROVED", "user": {"login": "alice", "id": 1001}, "commit_id": H, "submitted_at": "2026-12-05T07:30:00Z", "body": ""}]
    gh.check_runs[f"server@{H}"] = [{"name": "lint", "status": "completed", "conclusion": "success"}, {"name": "test", "status": "completed", "conclusion": "success"}]
    assert build.main([]) == 0
    items = planned_of(gh)
    assert [i["action"] for i in items] == ["queue merge"] and items[0]["data"] == {"repo": "server", "pr": 1, "head_sha": H}
    gh.check_runs[f"server@{H}"][1].update(status="in_progress", conclusion=None)
    gh.later(60)
    assert build.main([]) == 0
    items = planned_of(gh)
    assert "data" not in items[0] and items[0]["detail"].startswith("waiting: queues when green")
    assert "- Would do (shadow): queue merge" not in gh.shadow("DASHBOARD.md")
    assert "**Waiting (shadow):**" in blocks(gh.shadow("DASHBOARD.md"))["server#1"]


def test_a_failed_run_isnt_hidden_by_a_green_run_of_the_same_name(gh):
    reviewed(gh, 1)
    server_pull(gh)
    gh.state["merge_requests"] = {"server#1": {"head_sha": H, "by": "alice", "time": gh.now.isoformat()}}
    gh.reviews["server#1"] = [{"id": 1, "state": "APPROVED", "user": {"login": "alice", "id": 1001}, "commit_id": H, "submitted_at": "2026-12-05T07:30:00Z", "body": ""}]
    gh.check_runs[f"server@{H}"] = [{"name": "lint", "status": "completed", "conclusion": "success"},
                                    {"name": "test", "status": "completed", "conclusion": "failure"},
                                    {"name": "test", "status": "completed", "conclusion": "success"}]
    assert build.main([]) == 0
    [item] = planned_of(gh)
    assert item["detail"] == "waiting: test is failure"


def test_backport_field(gh):
    reviewed(gh, 1)
    gh.responses["server-1"] = [push_entry(1, verdict="ready-to-merge", backport_applies=True)]
    judged_with(gh, triage=triaged(bugfix=True))
    server_pull(gh)
    assert build.main([]) == 0
    assert gh.shadow("state.json")["prs"]["server#1"]["backport"] is True
    judged_with(gh, triage=triaged(bugfix=False))
    gh.later(60)
    gh.prs["server#1"]["updated_at"] = "2026-12-05T09:00:00Z"
    assert build.main([]) == 0
    assert gh.shadow("state.json")["prs"]["server#1"]["backport"] is False


def test_ticks_for_a_pr_merged_since_last_run(gh):
    reviewed(gh, 1)
    judged_with(gh, spec=[{"requirement": "Plays", "status": "met", "evidence": "e"}, {"requirement": "Stops", "status": "unmet", "evidence": "e"}])
    server_pull(gh, body="Fixes music-assistant/backlog#5")
    gh.backlog[5] = {"issue": {"number": 5, "title": "T", "state": "open", "body": "- [ ] Plays\n- [ ] Stops"}, "comments": []}
    assert build.main([]) == 0
    assert "tick" not in gh.shadow("DASHBOARD.md")
    gh.prs["server#1"].update(state="closed", merged_at="2026-12-05T09:00:00Z")
    gh.later(60)
    assert build.main([]) == 0
    assert "- Would do (shadow): tick 1 requirement on backlog#5 for [server#1](https://github.com/music-assistant/server/pull/1)" in gh.shadow("DASHBOARD.md")
    gh.later(60)
    assert build.main([]) == 0
    assert "tick" not in gh.shadow("DASHBOARD.md")


@pytest.mark.parametrize("kind", ["board", "link"])
def test_board_request_changes_the_fingerprint(gh, kind):
    reviewed(gh, 1)
    assert build.main([]) == 0
    gh.state[f"{kind}_requests"] = {"server#1": {"by": "alice", "issue": 5, "time": gh.now.isoformat()}}
    gh.calls.clear()
    assert build.main([]) == 0
    assert any("pulls/1/reviews" in c for c in gh.calls)


def test_pr_with_planned_is_rebuilt(gh):
    hardware_ask(gh)
    assert build.main([]) == 0
    gh.calls.clear()
    assert build.main([]) == 0
    assert any("pulls/1/reviews" in c for c in gh.calls)


def test_carried_entry_has_no_planned(gh):
    routine(gh, {"server#1": routine_entry()})
    assert build.main([]) == 0
    entry = gh.shadow("state.json")["prs"]["server#1"]
    assert "planned" not in entry and "backlog" not in entry


def test_extra_reads_only_when_needed(gh):
    def made(*words):
        return [c for c in gh.calls if any(word in c for word in words)]

    reviewed(gh, 1)
    judged_with(gh, triage=triaged())
    server_pull(gh)
    assert build.main([]) == 0
    assert not made("timeline", "check-runs", "backlog")  # nothing asked for, linked or requested
    gh.state["merge_requests"] = {"server#1": {"head_sha": "b" * 40, "by": "alice", "time": gh.now.isoformat()}}
    gh.later(60)
    assert build.main([]) == 0
    assert not made("check-runs")  # a request for an older head
    gh.state["merge_requests"]["server#1"]["head_sha"] = H
    gh.later(60)
    assert build.main([]) == 0
    assert len(made(f"commits/{H}/check-runs")) == 1 and not made("timeline", "backlog")
    gh.prs["server#1"]["body"] = "Fixes music-assistant/backlog#5"
    gh.prs["server#1"]["updated_at"] = "2026-12-05T09:00:00Z"
    gh.backlog[5] = {"issue": {"number": 5, "title": "T", "state": "open"}, "comments": []}
    gh.calls.clear()
    assert build.main([]) == 0
    assert len(made("backlog/issues/5/comments")) == 1 and not made("timeline")


def test_ticks_are_found_on_a_floored_run(gh, monkeypatch):
    reviewed(gh, 1)
    judged_with(gh, spec=[{"requirement": "Plays", "status": "met", "evidence": "e"}])
    server_pull(gh, body="Fixes music-assistant/backlog#5")
    gh.backlog[5] = {"issue": {"number": 5, "title": "T", "state": "open", "body": "- [ ] Plays"}, "comments": []}
    assert build.main([]) == 0
    gh.prs["server#1"].update(state="closed", merged_at="2026-12-05T09:00:00Z")
    gh.prs["server#2"] = pull(2)  # to build: with the calls left under the floor, this run is floored
    monkeypatch.setattr(pr, "CALLS_LEFT", {"state": "120"})
    gh.later(60)
    assert build.main([]) == 0
    assert "server#2" not in gh.shadow("state.json")["prs"]
    assert "tick 1 requirement on backlog#5 for [server#1]" in gh.shadow("DASHBOARD.md")


def test_an_unchanged_planned_action_is_in_the_summary_only_once(gh):
    hardware_ask(gh)
    assert build.main([]) == 0
    assert "- Would do (shadow): ask hardware" in gh.shadow("DASHBOARD.md")
    gh.later(60)
    assert build.main([]) == 0
    assert [i["action"] for i in planned_of(gh)] == ["ask hardware"]
    assert "- Would do (shadow): ask hardware" not in gh.shadow("DASHBOARD.md")


@pytest.fixture
def job(gh, tmp_path):
    """The folder of the build job's GITHUB_OUTPUT and RUNNER_TEMP."""
    return tmp_path


def team_pr(gh, number, *issues):
    """A reviewed PR by alice, of the Team, that links these support issues."""
    gh.prs[f"server#{number}"] = pull(number, user={"login": "alice", "type": "User"},
                                      body=" ".join(f"Fixes music-assistant/support#{n}" for n in issues))
    reviewed(gh, number)


def asked_and_replied(gh, issue, asked_id, reply_id, reply="Works for me now.", minutes_ago=30, asked="Could you test the beta?"):
    gh.add(comment(asked_id, "support", issue, asked, login="alice", minutes_ago=600))
    gh.add(comment(reply_id, "support", issue, reply, login="dave", minutes_ago=minutes_ago))


def summaries(gh, **lines):
    gh.texts[(SHADOW, "summaries.json")] = json.dumps({key.lstrip("_"): {"line": line, "at": gh.now.isoformat()} for key, line in lines.items()})


def handed(job):
    """(the job's outputs, replies.json's items or None)."""
    output = (job / "output").read_text() if (job / "output").exists() else ""
    replies = json.loads((job / "replies.json").read_text()) if (job / "replies.json").exists() else None
    return output, replies


def test_build_lists_unsummarised_replies(gh, job):
    team_pr(gh, 1, 5, 6)
    team_pr(gh, 2, 6)  # the same reply on another PR goes once
    asked_and_replied(gh, 5, 1, 2)
    asked_and_replied(gh, 6, 3, 4, reply="Still fails on my Sonos.", minutes_ago=20, asked="Try 2.1?")
    gh.branches.add(SHADOW)
    summaries(gh, _2="reporter confirmed the fix")
    assert build.main([]) == 0
    assert handed(job) == ("summarise=true\n", [{"id": 4, "key": "server#1", "issue": 6, "asked": "Try 2.1?", "reply": "Still fails on my Sonos."}])


@pytest.mark.parametrize("there", ["not json", "[1]", None])
def test_without_a_readable_summaries_file_every_reply_is_listed(gh, job, there):
    team_pr(gh, 1, 5)
    asked_and_replied(gh, 5, 1, 2)
    if there is not None:
        gh.branches.add(SHADOW)
        gh.texts[(SHADOW, "summaries.json")] = there
    assert build.main([]) == 0
    assert [item["id"] for item in handed(job)[1]] == [2]


def test_at_most_20_replies_are_listed_the_oldest_first(gh, job):
    team_pr(gh, 1, *range(1, 23))
    for issue in range(1, 23):
        asked_and_replied(gh, issue, 100 + issue, 200 + issue, minutes_ago=issue)
    assert build.main([]) == 0
    assert [item["id"] for item in handed(job)[1]] == [200 + issue for issue in range(22, 2, -1)]


def tries(gh, **counts):
    gh.texts[(SHADOW, "summaries.json")] = json.dumps({key.lstrip("_"): {"tries": n, "at": gh.now.isoformat()} for key, n in counts.items()})


def test_oldest_untried_first(gh, job):
    team_pr(gh, 1, 5, 6, 7, 8)
    asked_and_replied(gh, 5, 1, 2, minutes_ago=40)
    asked_and_replied(gh, 6, 3, 4, minutes_ago=30)
    asked_and_replied(gh, 7, 5, 6, minutes_ago=20)
    asked_and_replied(gh, 8, 7, 8, minutes_ago=10)
    gh.branches.add(SHADOW)
    tries(gh, _2=2, _4=1)
    assert build.main([]) == 0
    assert [item["id"] for item in handed(job)[1]] == [6, 8, 4, 2]


def test_three_tries_stop_sending(gh, job):
    team_pr(gh, 1, 5, 6)
    asked_and_replied(gh, 5, 1, 2)
    asked_and_replied(gh, 6, 3, 4)
    gh.branches.add(SHADOW)
    tries(gh, _2=3, _4=2)
    assert build.main([]) == 0
    assert [item["id"] for item in handed(job)[1]] == [4]


def test_a_failed_try_makes_no_bullet(gh, job):
    team_pr(gh, 1, 5)
    asked_and_replied(gh, 5, 1, 2)
    assert build.main([]) == 0
    assert "- Reporter replied: [server#1]" in gh.shadow("DASHBOARD.md")
    gh.later(5)
    tries(gh, _2=1)  # as the job after the build saves a try the writer couldn't summarise
    gh.later(55)
    assert build.main([]) == 0
    assert "Reporter replied" not in gh.shadow("DASHBOARD.md")


def test_the_listed_texts_are_cut_and_hold_no_token(gh, job):
    team_pr(gh, 1, 5, 6)
    asked_and_replied(gh, 5, 1, 2, asked="a" * 2500, reply="b" * 5000)
    asked_and_replied(gh, 6, 3, 4, reply="my token github_pat_" + "c" * 40 + " leaked")
    assert build.main([]) == 0
    items = {item["id"]: item for item in handed(job)[1]}
    assert items[2]["asked"] == "a" * 2000 and items[2]["reply"] == "b" * 4000
    assert items[4]["reply"] == "my token [removed] leaked"


def test_nothing_is_listed_when_every_reply_has_its_summary(gh, job):
    team_pr(gh, 1, 5)
    asked_and_replied(gh, 5, 1, 2)
    gh.branches.add(SHADOW)
    summaries(gh, _2="reporter confirmed the fix")
    assert build.main([]) == 0
    assert handed(job) == ("", None)


def test_a_dry_run_lists_nothing(gh, job, monkeypatch):
    monkeypatch.setenv("DRY_RUN", "1")
    team_pr(gh, 1, 5)
    asked_and_replied(gh, 5, 1, 2)
    assert build.main([]) == 0
    assert handed(job) == ("", None)


def test_build_uses_saved_summary(gh, job):
    team_pr(gh, 1, 5)
    asked_and_replied(gh, 5, 1, 2)
    assert build.main([]) == 0
    bullet = next(line for line in gh.shadow("DASHBOARD.md").splitlines() if line.startswith("- Reporter replied: [server#1]"))
    assert bullet.endswith("#issuecomment-2)")  # no line yet: the writer runs after this build
    gh.later(5)
    summaries(gh, _2="reporter confirmed the fix")  # as the job after the build saves it
    gh.later(55)
    assert build.main([]) == 0
    # The reply is older than the last run, but its line is new
    assert f"{bullet}: reporter confirmed the fix" in gh.shadow("DASHBOARD.md").splitlines()
    gh.later(60)
    assert build.main([]) == 0
    assert "Reporter replied" not in gh.shadow("DASHBOARD.md")


def test_an_ask_the_routine_made_before_the_shadow_planned_it_is_agreement(gh):
    # Ruling R17: the PR changes after a shadow run, the routine asks before the next one, and the shadow would have asked too
    reviewed(gh, 1)
    server_pull(gh)
    routine(gh, {"server#1": routine_entry()})
    assert build.main([]) == 0
    assert planned_of(gh) == []
    gh.later(60)
    gh.responses["server-1"] = [push_entry(1, hardware={"needed": True, "ok": False})]
    judged_with(gh, triage=triaged())
    ask = comment(77, "server", 1, "@carol Changes in this area must be tested on real hardware before they can be merged.")
    ask["user"] = {"login": "Bot-MArley", "id": pr.BOT_ID, "type": "User"}
    gh.comments["server"].append(ask)
    gh.prs["server#1"]["updated_at"] = (gh.now - timedelta(minutes=10)).isoformat()
    routine(gh, {"server#1": routine_entry(hardware_test={"status": "asked", "at": (gh.now - timedelta(minutes=20)).isoformat()})})
    assert build.main([]) == 0
    entry = gh.shadow("state.json")["prs"]["server#1"]
    assert entry["planned"] == [] and entry["if_undone"] == ["ask hardware"]
    assert "ask hardware" not in gh.shadow("COMPARE.md")


def github(gh, monkeypatch):
    monkeypatch.setenv("TRIAGE_BY", "github")


def put_files(gh):
    return [path.rsplit("/", 1)[-1] for path, _ in gh.puts]


def test_github_mode_acts_and_records(gh, monkeypatch):
    github(gh, monkeypatch)
    hardware_ask(gh)
    assert build.main([]) == 0
    [(path, body)] = gh.posted
    url = gh.comments["server"][-1]["html_url"]
    assert path.endswith("server/issues/1/comments") and body["body"].endswith(pr.marker("server-1-triage", H, "hardware-ask"))
    [item] = planned_of(gh)
    assert item["action"] == "ask hardware" and item["outcome"] == f"posted {url}"
    assert gh.shadow("actions.json")["done"]["server#1|ask hardware|"]["outcome"] == "posted"
    files = put_files(gh)
    assert files[0] == "actions.json" and files[-1] == "state.json"
    assert f"(posted {url})" in blocks(gh.shadow("DASHBOARD.md"))["server#1"]
    for workflow in ("queue-merge.yml", "board-update.yml"):
        assert len([c for c in gh.calls if f"actions/workflows/{workflow}/runs" in c]) == 1
    gh.puts.clear()
    gh.later(60)
    assert build.main([]) == 0
    assert planned_of(gh) == [] and len(gh.posted) == 1
    assert "actions.json" not in put_files(gh)  # written only when it changed


def test_talk_newer_than_the_judgement_holds_the_ask_until_the_refresh(gh, monkeypatch):
    github(gh, monkeypatch)
    hardware_ask(gh)
    gh.add(comment(5, "server", 1, "Please hold this.", kind="review"))  # on the diff, after the judge's entry
    assert build.main([]) == 0
    assert planned_of(gh) == [build.planned.note("ask hardware", build.planned.AFTER_TALK)] and gh.posted == []
    refreshed = push_entry(1, hardware={"needed": True, "ok": False}, request_id="server-1-refresh-x", action="refresh", time=gh.now.isoformat())
    gh.responses["server-1"].append(refreshed)
    gh.later(60)
    assert build.main([]) == 0
    assert [i["action"] for i in planned_of(gh)] == ["ask hardware"] and len(gh.posted) == 1


def test_talk_is_read_again_only_for_what_rests_on_the_judgement_and_unread_talk_holds_it(gh, monkeypatch):
    github(gh, monkeypatch)
    reviewed(gh, 1)
    server_pull(gh)
    assert build.main([]) == 0
    assert planned_of(gh) == [] and not any("pulls/1/comments" in c for c in gh.calls)
    hardware_ask(gh)
    gh.broken.add("repos/music-assistant/server/pulls/1/comments")
    gh.later(60)
    gh.prs["server#1"]["updated_at"] = "2026-12-05T09:00:00Z"
    assert build.main([]) == 0
    assert planned_of(gh) == [build.planned.note("ask hardware", build.planned.TALK_UNREAD)] and gh.posted == []


def test_shadow_mode_dispatches_and_posts_nothing(gh):
    hardware_ask(gh)
    gh.state["merge_requests"] = {"server#1": {"head_sha": H, "by": "alice", "time": gh.now.isoformat()}}
    gh.reviews["server#1"] = [{"id": 1, "state": "APPROVED", "user": {"login": "alice", "id": 1001}, "commit_id": H, "submitted_at": "2026-12-05T06:30:00Z", "body": ""}]
    gh.check_runs[f"server@{H}"] = [{"name": "lint", "status": "completed", "conclusion": "success"}, {"name": "test", "status": "completed", "conclusion": "success"}]
    assert build.main([]) == 0
    assert [i["action"] for i in planned_of(gh)] == ["ask hardware", "queue merge"]
    assert not any("outcome" in i or build.planned.is_note(i) for i in planned_of(gh))
    assert gh.posted == [] and gh.sent == [] and not any("actions/workflows" in c for c in gh.calls)
    assert "actions.json" not in put_files(gh) and "**Would do (shadow):**" in blocks(gh.shadow("DASHBOARD.md"))["server#1"]


def test_acting_waits_for_a_routine_run_told_to_act(gh, monkeypatch, capsys):
    github(gh, monkeypatch)
    hardware_ask(gh)
    gh.gate = {"fired_at": (gh.now - timedelta(minutes=20)).isoformat(), "fired_actions": "routine"}
    assert build.main([]) == 0
    assert gh.posted == [] and [i["action"] for i in planned_of(gh)] == ["ask hardware"] and "outcome" not in planned_of(gh)[0]
    assert "**Hourly actions:**" in blocks(gh.shadow("DASHBOARD.md"))["server#1"]
    assert "acts on nothing" in capsys.readouterr().out
    del gh.gate["fired_actions"]  # a gate from before 4d: its fire told the routine to act
    gh.later(5)
    assert build.main([]) == 0
    assert gh.posted == []
    gh.later(5)
    gh.texts[("main", "state.json")] = json.dumps({"last_run_at": (gh.now - timedelta(minutes=1)).isoformat(), "prs": {}})
    assert build.main([]) == 0
    assert len(gh.posted) == 1 and planned_of(gh)[0]["outcome"].startswith("posted ")


def test_may_act():
    now = pr.NOW
    fired = (now - timedelta(minutes=20)).isoformat()
    older, newer = {"last_run_at": (now - timedelta(minutes=30)).isoformat()}, {"last_run_at": (now - timedelta(minutes=10)).isoformat()}
    assert build.may_act({}, None, now)
    assert build.may_act({"fired_at": fired, "fired_actions": "github"}, older, now)
    assert not build.may_act({"fired_at": fired, "fired_actions": "routine"}, older, now)
    assert not build.may_act({"fired_at": fired}, older, now) and not build.may_act({"fired_at": fired}, None, now)
    assert build.may_act({"fired_at": fired, "fired_actions": "routine"}, newer, now)
    assert build.may_act({"fired_at": (now - build.RUN_GRACE).isoformat()}, older, now)


def bump_pr(gh, why):
    reviewed(gh, 1)
    gh.responses["server-1"] = [push_entry(1, verdict="ready-to-merge", bump={"approve": False, "why": why, "kinds": {"aiohttp": "patch"}})]
    server_pull(gh, title="Bump aiohttp from 3.9.0 to 3.9.1", user={"login": "dependabot[bot]", "type": "Bot"})


def test_bump_ci_is_read_again_only_when_it_is_the_only_reason(gh):
    bump_pr(gh, ["CI isn't green"])
    gh.check_runs[f"server@{H}"] = [{"name": "lint", "status": "in_progress", "conclusion": None}]
    assert build.main([]) == 0
    assert planned_of(gh) == [build.planned.note("approve bump", "waiting: CI isn't green yet")]
    assert gh.calls.count(f"GET repos/music-assistant/server/commits/{H}/check-runs?per_page=100") == 1
    gh.check_runs[f"server@{H}"] = [{"name": "lint", "status": "completed", "conclusion": "success"}]
    gh.later(60)
    assert build.main([]) == 0
    [item] = planned_of(gh)
    assert item["action"] == "approve bump" and "`aiohttp`" in item["text"]
    bump_pr(gh, ["CI isn't green", "a file outside the lockfiles changed"])
    gh.prs["server#1"]["updated_at"] = "2026-12-05T09:00:00Z"
    gh.calls.clear()
    gh.later(60)
    assert build.main([]) == 0
    assert planned_of(gh) == [] and not any("check-runs" in c for c in gh.calls)


def spy_on_act(monkeypatch):
    acted = []
    real = build.triage_act.act
    monkeypatch.setattr(build.triage_act, "act", lambda key, items, pull, run: acted.append(key) or real(key, items, pull, run))
    return acted


def test_kept_entry_is_never_acted_on(gh, monkeypatch):
    github(gh, monkeypatch)
    reviewed(gh, 1)
    acted = spy_on_act(monkeypatch)
    assert build.main([]) == 0
    assert acted == ["server#1"]
    acted.clear()
    gh.later(60)
    assert build.main([]) == 0
    assert acted == [] and gh.calls.count("GET repos/music-assistant/server/pulls/1") == 2  # kept: read again, not built


def test_carried_entry_is_never_acted_on(gh, monkeypatch):
    github(gh, monkeypatch)
    routine(gh, {"server#1": routine_entry()}, "Routine summary.\n\n### Per PR\n\n" + ROUTINE_BLOCK)
    acted = spy_on_act(monkeypatch)
    assert build.main([]) == 0
    assert gh.shadow("cache.json")["server#1"]["carried"] is True
    assert acted == [] and gh.posted == [] and gh.sent == []


def test_failed_tick_from_an_earlier_run_is_replayed(gh, monkeypatch):
    github(gh, monkeypatch)
    gh.prs["server#1"].update(state="closed", merged_at="2026-12-05T09:00:00Z")
    record = {"key": "server#1", "action": "board tick", "target": "5", "head": None, "time": (gh.now - timedelta(hours=1)).isoformat(),
              "outcome": "failed", "tries": 1, "why": "RuntimeError", "data": {"items": ["Plays"]}}
    gh.branches.add(SHADOW)
    gh.texts[(SHADOW, "actions.json")] = json.dumps({"done": {"server#1|board tick|5": record}})
    assert build.main([]) == 0
    [(name, sent)] = gh.sent
    assert (name, sent["action"], sent["pr"], sent["issue"]) == ("board-update.yml", "tick", "server#1", "5")
    assert json.loads(base64.b64decode(sent["data"])) == {"items": ["Plays"]}
    assert gh.shadow("actions.json")["done"]["server#1|board tick|5"]["outcome"] == "dispatched"
    assert "- Done: tick 1 requirement on backlog#5 for [server#1](https://github.com/music-assistant/server/pull/1)" in gh.shadow("DASHBOARD.md")


def test_github_labels(gh, monkeypatch):
    github(gh, monkeypatch)
    hardware_ask(gh)
    gh.state["merge_requests"] = {"server#1": {"head_sha": H, "by": "alice", "time": gh.now.isoformat()}}
    assert build.main([]) == 0
    block = blocks(gh.shadow("DASHBOARD.md"))["server#1"]
    assert "**Hourly actions:**" in block and "**Waiting:**" in block and "shadow)" not in block
    assert "- Done: ask hardware on [server#1](https://github.com/music-assistant/server/pull/1): posted https://" in gh.shadow("DASHBOARD.md")
    assert "Would do" not in gh.shadow("DASHBOARD.md")


def test_compare_without_actions_in_github_mode(gh, monkeypatch):
    github(gh, monkeypatch)
    reviewed(gh, 1)
    routine(gh, {"server#1": routine_entry(size="XL")})
    assert build.main([]) == 0
    text = gh.shadow("COMPARE.md")
    assert "| server#1 | size | XL |" in text and "## Actions" not in text


def test_the_ticks_wait_log_names_the_exception_by_type(gh, capsys):
    reviewed(gh, 1)
    server_pull(gh, body="Fixes music-assistant/backlog#5")
    gh.backlog[5] = {"issue": {"number": 5, "title": "T", "state": "open", "body": "- [ ] Plays"}, "comments": []}
    assert build.main([]) == 0
    gh.prs["server#1"]["state"] = "closed"
    gh.broken.add("repos/music-assistant/server/pulls/1")
    gh.later(60)
    capsys.readouterr()
    assert build.main([]) == 0
    out = capsys.readouterr().out
    assert re.search(r"warning: couldn't tell whether server#1 was merged.*RuntimeError", out) and "broken in the test" not in out


def test_ticks_held_while_acting_waits_are_replayed_later(gh, monkeypatch):
    github(gh, monkeypatch)
    reviewed(gh, 1)
    judged_with(gh, spec=[{"requirement": "Plays", "status": "met", "evidence": "e"}])
    server_pull(gh, body="Fixes music-assistant/backlog#5")
    gh.backlog[5] = {"issue": {"number": 5, "title": "T", "state": "open", "body": "- [ ] Plays"}, "comments": []}
    assert build.main([]) == 0
    gh.prs["server#1"].update(state="closed", merged_at="2026-12-05T09:00:00Z")
    gh.later(60)
    fired = gh.now - timedelta(minutes=20)
    gh.gate = {"fired_at": fired.isoformat(), "fired_actions": "routine"}
    assert build.main([]) == 0
    assert gh.sent == []
    record = gh.shadow("actions.json")["done"]["server#1|board tick|5"]
    assert (record["outcome"], record["why"], record["tries"], record["data"]) == ("failed", "acting held", 1, {"items": ["Plays"]})
    assert f"- Acting held: the routine run fired at {fired:%H:%M} UTC hasn't saved its state yet." in gh.shadow("DASHBOARD.md").splitlines()
    gh.texts[("main", "state.json")] = json.dumps({"last_run_at": (gh.now - timedelta(minutes=1)).isoformat(), "prs": {}})
    gh.later(60)
    assert build.main([]) == 0
    [(name, sent)] = gh.sent
    assert (name, sent["action"], sent["pr"], sent["issue"]) == ("board-update.yml", "tick", "server#1", "5")
    assert gh.shadow("actions.json")["done"]["server#1|board tick|5"]["outcome"] == "dispatched"
    text = gh.shadow("DASHBOARD.md")
    assert "- Done: tick 1 requirement on backlog#5 for [server#1]" in text and "Acting held" not in text


def test_a_kept_pr_that_cant_be_read_again_logs_the_type_only(gh, capsys):
    reviewed(gh, 1)
    assert build.main([]) == 0
    before = gh.shadow("cache.json")["server#1"]
    gh.broken.add("GET repos/music-assistant/server/pulls/1")
    capsys.readouterr()
    assert build.main([]) == 0
    out = capsys.readouterr().out
    assert gh.shadow("cache.json")["server#1"] == before
    assert re.search(r"warning: couldn't read server#1 again.*RuntimeError", out) and "broken in the test" not in out


def owning(gh, monkeypatch):
    """TRIAGE_BY and DASHBOARD_BY both github: the build owns main's files."""
    monkeypatch.setenv("TRIAGE_BY", "github")
    monkeypatch.setenv("DASHBOARD_BY", "github")


def on_main(gh, path):
    text = gh.texts.get(("main", path))
    return json.loads(text) if text is not None and path.endswith(".json") else text


def branches_put(gh):
    """The branch and file of each file PUT; one on a branch of write_main's, merged through a pull request, counts as main's."""
    return [("main" if body["branch"].startswith(needs_triage.WRITE_PREFIX) else body["branch"], path.rsplit("/", 1)[-1])
            for path, body in gh.puts if "branch" in body]


def test_owning_main_writes_both_branches(gh, monkeypatch):
    owning(gh, monkeypatch)
    hardware_ask(gh)
    gh.state["merge_requests"] = {"server#1": {"head_sha": H, "by": "alice", "time": gh.now.isoformat()}}
    gh.reviews["server#1"] = [{"id": 1, "state": "APPROVED", "user": {"login": "alice", "id": 1001}, "commit_id": H, "submitted_at": "2026-12-05T06:30:00Z", "body": ""}]
    gh.check_runs[f"server@{H}"] = [{"name": "lint", "status": "completed", "conclusion": "success"}, {"name": "test", "status": "completed", "conclusion": "success"}]
    assert build.main([]) == 0
    assert branches_put(gh) == [(SHADOW, "actions.json"), (SHADOW, "DASHBOARD.md"), (SHADOW, "cache.json"), (SHADOW, "state.json"),
                                ("main", "DASHBOARD.md"), ("main", "state.json")]
    state = on_main(gh, "state.json")
    assert state == gh.shadow("state.json") and on_main(gh, "DASHBOARD.md") == gh.shadow("DASHBOARD.md")
    entry = state["prs"]["server#1"]
    assert entry["hardware_test"] == {"value": "asked", "at": state["last_run_at"]}
    assert entry["merge_request"] == {"head": H, "by": "alice", "outcome": "dispatched"}
    assert gh.shadow("cache.json")["server#1"]["entry"].get("hardware_test") is None  # the routine's fields go only into state.json
    assert f"- Run at {gh.now:%H:%M} UTC." in gh.shadow("DASHBOARD.md").splitlines()
    gh.puts.clear()
    gh.later(60)
    assert build.main([]) == 0  # main's shas read again
    assert branches_put(gh)[-2:] == [("main", "DASHBOARD.md"), ("main", "state.json")]
    assert on_main(gh, "state.json")["last_run_at"] == gh.shadow("state.json")["last_run_at"]


def test_owning_main_keeps_last_when_shas_match(gh, monkeypatch):
    owning(gh, monkeypatch)
    reviewed(gh, 1)
    assert build.main([]) == 0
    recent = (gh.now - timedelta(days=2)).isoformat()
    state = gh.shadow("state.json")
    # Open in the last run and closed since: only the last run's state.json has it, and it becomes a closed stub
    state["prs"]["server#8"] = {"repo": "server", "number": 8, "title": "Gone", "size": "S", "auto_approved_at": recent}
    for branch in (SHADOW, "main"):  # the build wrote both, so both hold the same state.json
        gh.texts[(branch, "state.json")], gh.text_shas[(branch, "state.json")] = json.dumps(state), "same"
    gh.later(60)
    assert build.main([]) == 0
    assert gh.shadow("state.json")["prs"]["server#8"]["closed"] is True and on_main(gh, "state.json")["prs"]["server#8"]["closed"] is True


def test_owning_main_carries_nothing_and_skips_compare(gh, monkeypatch):
    owning(gh, monkeypatch)
    recent = (gh.now - timedelta(days=2)).isoformat()
    gone = {"repo": "server", "number": 9, "title": "Gone", "size": "S", "auto_approved_at": recent, "closed": True}
    routine(gh, {"server#1": routine_entry(), "server#9": gone}, "Routine summary.\n\n### Per PR\n\n" + ROUTINE_BLOCK)
    assert build.main([]) == 0
    assert gh.shadow("cache.json")["server#1"]["carried"] is False
    assert build.NOT_REVIEWED in gh.shadow("state.json")["prs"]["server#1"]["badges"]
    assert build.CARRIED not in gh.shadow("DASHBOARD.md") and "The routine's own words." not in gh.shadow("DASHBOARD.md")
    assert set(on_main(gh, "state.json")["prs"]) == {"server#1"}  # closed stubs come from the build's last run, not the routine's
    assert "COMPARE.md" not in put_files(gh) and gh.shadow("COMPARE.md") is None


def test_main_waits_for_a_routine_in_grace(gh, monkeypatch, capsys):
    owning(gh, monkeypatch)
    reviewed(gh, 1)
    main_state, main_dashboard = gh.texts[("main", "state.json")], gh.texts[("main", "DASHBOARD.md")]
    fired = gh.now - timedelta(minutes=20)
    gh.gate = {"fired_at": fired.isoformat(), "fired_actions": "routine"}
    assert build.main([]) == 0
    assert "leaves main's files to it" in capsys.readouterr().out
    assert gh.shadow("state.json") and all(branch == SHADOW for branch, _ in branches_put(gh))
    # A held run leaves main as it was, so the next run is held too: a write of its own can never pass for the routine's save
    gh.later(30)
    assert build.main([]) == 0
    assert (gh.texts[("main", "state.json")], gh.texts[("main", "DASHBOARD.md")]) == (main_state, main_dashboard)
    assert all(branch == SHADOW for branch, _ in branches_put(gh))
    gh.later(30)  # the routine run's grace is over
    assert build.main([]) == 0
    assert on_main(gh, "state.json") == gh.shadow("state.json") and on_main(gh, "DASHBOARD.md") == gh.shadow("DASHBOARD.md")


def test_failed_main_write_fails_the_run(gh, monkeypatch, capsys):
    owning(gh, monkeypatch)
    hardware_ask(gh)
    real = gh.api

    def api(method, path, token, body=None, *args, **kwargs):
        if method == "PUT" and path.endswith("/merge"):
            raise RuntimeError("refused in the test")
        return real(method, path, token, body, *args, **kwargs)
    for target in (pr, needs_triage, review_results):
        monkeypatch.setattr(target, "api", api)
    main_state = gh.texts[("main", "state.json")]
    assert build.main([]) == 1
    assert branches_put(gh)[:4] == [(SHADOW, "actions.json"), (SHADOW, "DASHBOARD.md"), (SHADOW, "cache.json"), (SHADOW, "state.json")]
    assert not [b for b in gh.branches if b.startswith(needs_triage.WRITE_PREFIX)]  # the refused pull request's branch is gone
    assert gh.shadow("actions.json")["done"]["server#1|ask hardware|"]["outcome"] == "posted"
    assert gh.texts[("main", "state.json")] == main_state
    out = capsys.readouterr().out
    assert "error: couldn't write main's dashboard files: RuntimeError" in out and "refused in the test" not in out


def test_without_triage_by_github_dashboard_by_does_nothing(gh, monkeypatch):
    monkeypatch.setenv("DASHBOARD_BY", "github")
    reviewed(gh, 1)
    routine(gh, {"server#1": routine_entry(size="XL")})
    main_state = gh.texts[("main", "state.json")]
    assert build.main([]) == 0
    assert all(branch == SHADOW for branch, _ in branches_put(gh)) and gh.texts[("main", "state.json")] == main_state
    assert "COMPARE.md" in put_files(gh) and f"- Run at {gh.now:%H:%M} UTC (shadow)." in gh.shadow("DASHBOARD.md").splitlines()


HISTORY = {"full_review": {"head": OLD, "at": "2026-12-04T10:00:00+00:00"}, "findings": [{"severity": "problem", "title": "T", "status": "open"}],
           "last_run_reviewed": "2026-12-04T10:00:00+00:00", "merge_conflict": True, "review_incomplete": True, "skipped_files": ["a.py"]}


def test_owning_main_keeps_the_routines_review_history(gh, monkeypatch):
    gh.prs["server#2"] = pull(2)
    reviewed(gh, 2)
    routine(gh, {"server#1": routine_entry(**HISTORY), "server#2": routine_entry(number=2, **HISTORY)})
    assert build.main([]) == 0  # shadow: a built entry gets none of it
    assert not (set(HISTORY) - {"merge_conflict", "review_incomplete"}) & set(gh.shadow("state.json")["prs"]["server#2"])
    owning(gh, monkeypatch)
    for _ in range(2):  # the second run reads them back from the build's own main
        gh.later(60)
        assert build.main([]) == 0
        prs = on_main(gh, "state.json")["prs"]
        # Only the routine reviewed server#1's head: all of it but merge_conflict, which is read afresh
        assert {name: prs["server#1"][name] for name in HISTORY} == {**HISTORY, "merge_conflict": False}
        # Actions reviewed server#2's head: its own review_incomplete too
        assert {name: prs["server#2"][name] for name in HISTORY} == {**HISTORY, "merge_conflict": False, "review_incomplete": False}
    assert "full_review" not in gh.shadow("cache.json")["server#1"]["entry"]


ACTED = {"board_offered": True, "hardware_test": {"value": "drafted", "at": "2026-12-04T10:00:00+00:00"}, "board_linked": [3],
         "merge_request": {"head": OLD, "by": "alice", "outcome": "success"}, "board_created": "https://github.com/music-assistant/backlog/issues/3"}


def test_owning_main_keeps_the_routines_records_of_its_actions_unless_the_ledger_has_newer(gh, monkeypatch):
    owning(gh, monkeypatch)
    reviewed(gh, 1)
    routine(gh, {"server#1": routine_entry(**ACTED)})
    for _ in range(2):  # the second run reads them back from the build's own main
        assert build.main([]) == 0
        assert {name: on_main(gh, "state.json")["prs"]["server#1"].get(name) for name in ACTED} == ACTED
        gh.later(60)
    hardware_ask(gh)
    gh.prs["server#1"]["updated_at"] = "2026-12-05T09:00:00Z"
    assert build.main([]) == 0
    entry = on_main(gh, "state.json")["prs"]["server#1"]
    assert entry["hardware_test"] == {"value": "asked", "at": on_main(gh, "state.json")["last_run_at"]}  # the ledger's
    assert {name: entry[name] for name in ACTED if name != "hardware_test"} == {k: v for k, v in ACTED.items() if k != "hardware_test"}
