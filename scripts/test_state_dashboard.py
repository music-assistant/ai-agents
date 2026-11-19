"""Tests for state.py and dashboard.py. Run: python -m pytest scripts/test_state_dashboard.py"""

import json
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
    assert text.startswith("## Run summary\n- time: 11:45\n\n### Per PR")
    assert "nested" in text and "three" in text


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
