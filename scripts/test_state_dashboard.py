"""Tests for state.py and dashboard.py. Run: python -m pytest scripts/test_state_dashboard.py"""

import json
import re
import os
import subprocess
import sys
from datetime import datetime, timezone

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import dashboard  # noqa: E402
import state  # noqa: E402

DASH = """## Run summary
- time: 10:45

### Matrix
| a | b |

### Per PR

<details><summary><a href="https://github.com/music-assistant/server/pull/7">server#7</a> Seven (S)</summary>

text
<details><summary>Earlier second opinions (abc)</summary>
nested
</details>
</details>

<details><summary>[frontend#3](https://x) Three</summary>

three
</details>
"""


def run(script, *args, cwd):
    return subprocess.run([sys.executable, os.path.join(HERE, script), *args], cwd=cwd,
                          capture_output=True, text=True, encoding="utf-8")


@pytest.fixture
def work(tmp_path):
    (tmp_path / "DASHBOARD.md").write_text(DASH, encoding="utf-8", newline="")
    prs = {"server#7": {"repo": "server", "number": 7, "verdict": "ready to merge", "head_sha": "a" * 40},
           "frontend#3": {"repo": "frontend", "number": 3, "draft": True}}
    (tmp_path / "state.json").write_text(json.dumps({"last_run_at": "x", "prs": prs}, indent=1, ensure_ascii=False),
                                         encoding="utf-8", newline="")
    return tmp_path


def test_dashboard_round_trips_and_keeps_nested_details():
    top, heading, entries = dashboard.parse(DASH)
    assert dashboard.join(top, heading, entries) == DASH
    assert [k for k, _ in entries] == ["server#7", "frontend#3"]
    assert "Earlier second opinions" in entries[0][1]


def test_entry_set_replaces_only_that_entry(work):
    (work / "e.md").write_text("<details><summary>server#7 new</summary>\nnew\n</details>\n", encoding="utf-8")
    assert run("dashboard.py", "entry", "set", "server#7", "e.md", cwd=work).returncode == 0
    text = (work / "DASHBOARD.md").read_text(encoding="utf-8")
    assert "new\n</details>" in text and "nested" not in text
    assert "<details><summary>[frontend#3](https://x) Three</summary>\n\nthree\n</details>\n" in text
    assert text.startswith("## Run summary")


def test_entry_set_inserts_new_entry_without_moving_others(work):
    (work / "e.md").write_text("<details><summary>models#1 x</summary>\n</details>", encoding="utf-8")
    run("dashboard.py", "entry", "set", "models#1", "e.md", cwd=work)
    keys = run("dashboard.py", "list", cwd=work).stdout.split()[::2]
    assert keys == ["models#1", "server#7", "frontend#3"]


def test_top_set_keeps_entries(work):
    (work / "top.md").write_text("## Run summary\n- time: 11:45\n", encoding="utf-8")
    run("dashboard.py", "top", "set", "top.md", cwd=work)
    text = (work / "DASHBOARD.md").read_text(encoding="utf-8")
    assert text.startswith("## Run summary\n- time: 11:45\n\n" + dashboard.MATRIX_MARK + "\n\n| status | ready to merge |")
    assert "nested" in text and "three" in text and text.index("| status |") < text.index("### Per PR")


def test_top_set_refuses_entries(work):
    (work / "top.md").write_text("x\n### Per PR\n", encoding="utf-8")
    assert run("dashboard.py", "top", "set", "top.md", cwd=work).returncode != 0


def test_dashboard_prune_follows_state(work):
    data = json.loads((work / "state.json").read_text(encoding="utf-8"))
    data["prs"]["frontend#3"]["closed"] = True
    (work / "state.json").write_text(json.dumps(data), encoding="utf-8")
    run("dashboard.py", "prune", cwd=work)
    assert "three" not in (work / "DASHBOARD.md").read_text(encoding="utf-8")


def test_state_set_merges_and_null_removes(work):
    (work / "u.json").write_text(json.dumps({"verdict": "almost ready", "head_sha": None, "new": [1]}), encoding="utf-8")
    run("state.py", "set", "server#7", "u.json", cwd=work)
    entry = json.loads((work / "state.json").read_text(encoding="utf-8"))["prs"]["server#7"]
    assert entry == {"repo": "server", "number": 7, "verdict": "almost ready", "new": [1]}


def test_state_save_keeps_format(work):
    before = (work / "state.json").read_bytes()
    (work / "u.json").write_text("{}", encoding="utf-8")
    run("state.py", "set", "server#7", "u.json", cwd=work)
    assert (work / "state.json").read_bytes() == before


def test_state_get_fields_and_overview(work):
    out = run("state.py", "get", "server#7", "verdict", cwd=work).stdout
    assert json.loads(out) == {"verdict": "ready to merge"}
    lines = run("state.py", "overview", cwd=work).stdout.splitlines()
    assert lines[2].startswith("frontend#3 | draft") and lines[3].startswith("server#7 | - | aaaaaaa")


def test_state_field_lists_open_prs_only(work):
    data = json.loads((work / "state.json").read_text(encoding="utf-8"))
    data["prs"]["server#7"]["schema"] = {"API": 105}
    data["prs"]["server#9"] = {"schema": {"API": 106}, "closed": True}
    (work / "state.json").write_text(json.dumps(data), encoding="utf-8")
    assert json.loads(run("state.py", "field", "schema", cwd=work).stdout) == {"server#7": {"API": 105}}


def test_prune_drops_closed_and_stubs_recent_approvals():
    now = datetime(2026, 11, 19, tzinfo=timezone.utc)
    data = {"prs": {
        "server#1": {"repo": "server", "number": 1},
        "server#2": {"repo": "server", "number": 2},
        "server#3": {"repo": "server", "number": 3, "title": "t", "size": "S", "auto_approved_at": "2026-11-17T00:00:00Z", "findings": [1]},
        "server#4": {"repo": "server", "number": 4, "auto_approved_at": "2026-11-01T00:00:00Z"},
    }}
    removed, stubbed = state.prune(data, {"server#1"}, now)
    assert sorted(removed) == ["server#2", "server#4"] and stubbed == ["server#3"]
    assert data["prs"]["server#3"] == {"repo": "server", "number": 3, "title": "t", "size": "S",
                                       "auto_approved_at": "2026-11-17T00:00:00Z", "closed": True}


# ---- the matrix, built from state.json ----

NOW = datetime(2026, 12, 2, 12, 0, tzinfo=timezone.utc)


def pr(repo="server", number=1, status="needs maintainer attention", verdict="ready to merge", **kw):
    return {f"{repo}#{number}": {"repo": repo, "number": number, "title": f"Title {number}", "size": "S", "status": status, "verdict": verdict, **kw}}


def table(prs):
    """The matrix's rows as lists of cells, and the lines below it."""
    lines = dashboard.matrix(prs, NOW).rstrip("\n").split("\n")
    rows = [[c.strip() for c in re.split(r"(?<!\\)\|", line)[1:-1]] for line in lines if line.startswith("|")]
    return rows, [line for line in lines if line and not line.startswith("|")]


def test_every_row_has_a_cell_for_every_column_and_a_separator():
    rows, below = table({**pr(number=1), **pr(number=2, status="waiting for author", verdict="not ready yet")})
    assert rows[0] == ["status", "ready to merge", "almost ready", "not ready yet", "auto approved"]
    assert rows[1] == ["---"] * 5 and all(len(row) == 5 for row in rows) and below == []
    assert rows[2][1] == "[server#1](https://github.com/music-assistant/server/pull/1) Title 1 (S)"
    assert rows[3][3].startswith("[server#2](") and rows[2][2:] == ["", "", ""]


def test_a_cell_lists_prs_in_order_and_a_title_cant_break_the_table():
    rows, _ = table({**pr(number=10, title="a | b\nc"), **pr(number=9), **pr("frontend", 3)})
    assert [k for k in re.findall(r"\[([a-z]+#\d+)\]", rows[2][1])] == ["frontend#3", "server#9", "server#10"]
    assert "a \\| b c" in rows[2][1] and len(rows[2]) == 5


def test_a_title_or_badge_cant_open_html():
    rows, _ = table(pr(title="x <!-- hide & <details>", badges=["<b>"]))
    assert "x &lt;!-- hide &amp; &lt;details&gt;" in rows[2][1] and "(S, &lt;b&gt;)" in rows[2][1] and "<" not in rows[2][1]


def test_a_title_naming_the_per_pr_heading_cant_split_the_file(work):
    data = json.loads((work / "state.json").read_text(encoding="utf-8"))
    data["prs"]["server#7"].update(status="waiting for author", title="see ### Per PR here")
    (work / "state.json").write_text(json.dumps(data), encoding="utf-8")
    run("dashboard.py", "prune", cwd=work)
    text = (work / "DASHBOARD.md").read_text(encoding="utf-8")
    assert run("dashboard.py", "prune", cwd=work).returncode == 0
    assert (work / "DASHBOARD.md").read_text(encoding="utf-8") == text and text.count("\n### Per PR") == 1


def test_auto_approved_prs_stay_seven_days_open_or_closed():
    prs = {**pr(number=1, auto_approved_at="2026-11-26T12:00:00Z"), **pr(number=2, status="waiting for author", auto_approved_at="2026-11-30T00:00:00Z"),
           **pr(number=3, closed=True, status=None, verdict=None, auto_approved_at="2026-12-01T00:00:00Z"),
           **pr(number=4, closed=True, auto_approved_at="2026-11-25T11:59:00Z"), **pr(number=5, closed=True)}
    rows, below = table(prs)
    assert re.findall(r"\[server#(\d+)\]", rows[2][4]) == ["1", "3"] and re.findall(r"\[server#(\d+)\]", rows[3][4]) == ["2"]
    assert "server#4" not in "".join(map(str, rows)) + "".join(below) and "server#5" not in "".join(map(str, rows))
    assert rows[2][1] == ""


def test_drafts_go_below_and_what_cant_be_placed_is_still_shown():
    rows, below = table({**pr(number=1, status="draft (not reviewed)", verdict=None), **pr(number=2, status=None, verdict=None, draft=True),
                         **pr(number=3, status=None, verdict=None), **pr(number=4, verdict=None), **pr(number=5, draft=True)})
    assert below[0].startswith("**Drafts:** [server#1](") and "[server#2](" in below[0] and "draft" not in below[0].split("Title")[1]
    assert below[1].startswith("**Not placed** (no status or verdict in state.json): [server#3](") and "[server#4](" in below[1]
    assert "Title 5 (S, draft)" in rows[2][1]


@pytest.mark.parametrize("since, mark", [("2026-11-24T12:00:00Z", "🔴 8.0d"), ("2026-11-26T12:00:00Z", "🟡 6.0d"), ("2026-11-27T12:00:00Z", "🟡 5.0d"),
                                         ("2026-11-28T12:00:00Z", None), (None, None), ("soon", None)])
def test_the_sla_mark_follows_attention_since(since, mark):
    rows, _ = table({**pr(attention_since=since), **pr(number=2, status="waiting for author", attention_since="2026-11-01T00:00:00Z")})
    assert rows[2][1].endswith(f"(S, {mark})" if mark else "(S)") and rows[3][1].endswith("(S)")


def test_badges_from_fields_then_the_prs_own_once():
    rows, _ = table({**pr(draft=True, backport=True, review_incomplete=True, behind=True, base="dev", merge_conflict=True,
                          approval_blocked="first-time contributor", badges=["behind dev", "open maintainer point", 5, " "]),
                     **pr(number=2, behind="3 behind dev"), **pr(number=3, behind=True), **pr(number=4, size=None, badges="x")})
    first, second, third, fourth = rows[2][1].split("; ")
    assert first.endswith("(S, draft, backport, review incomplete, behind dev, merge conflict, needs maintainer approval: first-time contributor, open maintainer point)")
    assert second.endswith("(S, 3 behind dev)") and third.endswith("(S, behind)") and fourth.endswith("Title 4")


def test_a_post_that_didnt_land_on_the_current_head_is_a_badge():
    failed = {"head": "h2", "event": "APPROVE", "attempts": 3, "error": "dispatch denied"}
    rows, _ = table({**pr(number=1, head_sha="h2", post_failed=failed), **pr(number=2, head_sha="h2", post_failed={**failed, "event": "COMMENT"}),
                     **pr(number=3, head_sha="h3", post_failed=failed), **pr(number=4, head_sha="h2", post_failed=None)})
    first, second, third, fourth = rows[2][1].split("; ")
    assert first.endswith("(S, approval not posted)") and second.endswith("(S, post failed)") and third.endswith("(S)") and fourth.endswith("(S)")


def test_schema_collisions_are_marked_on_both_open_server_prs():
    rows, _ = table({**pr(number=1, schema={"DB_SCHEMA_VERSION": 7}), **pr(number=2, schema={"DB_SCHEMA_VERSION": 7, "API": 1}),
                     **pr(number=3, schema={"DB_SCHEMA_VERSION": 8}), **pr(number=4, closed=True, schema={"API": 1}),
                     **pr("frontend", 5, schema={"DB_SCHEMA_VERSION": 7})})
    cell = rows[2][1]
    assert "Title 1 (S, schema collision with #2)" in cell and "Title 2 (S, schema collision with #1)" in cell
    assert "Title 3 (S)" in cell and "Title 5 (S)" in cell


def test_top_set_refuses_a_table_or_the_matrix(work):
    for text in ("## Run summary\n\n| status | ready to merge |\n", f"x\n{dashboard.MATRIX_MARK}\n"):
        (work / "top.md").write_text(text, encoding="utf-8")
        assert run("dashboard.py", "top", "set", "top.md", cwd=work).returncode != 0


def test_prune_replaces_a_hand_written_table_and_keeps_the_summary(work):
    broken = "## Run summary\n- run\n\n| status | ready to merge |\n|---| ---; [server#9](x) gone |\n\n**Drafts:** old\n\n"
    (work / "DASHBOARD.md").write_text(broken + DASH[DASH.index("### Per PR"):], encoding="utf-8", newline="")
    assert run("dashboard.py", "prune", cwd=work).returncode == 0
    text = (work / "DASHBOARD.md").read_text(encoding="utf-8")
    assert text.startswith("## Run summary\n- run\n\n" + dashboard.MATRIX_MARK) and "server#9" not in text and "**Drafts:** old" not in text
    assert "|---|---|---|---|---|" in text and "nested" in text
    assert run("dashboard.py", "prune", cwd=work).returncode == 0
    assert (work / "DASHBOARD.md").read_text(encoding="utf-8") == text  # the second build is the same


def test_the_matrix_command_prints_it(work):
    out = run("dashboard.py", "matrix", cwd=work)
    assert out.returncode == 0 and out.stdout.startswith("| status |") and "[server#7](" in out.stdout
