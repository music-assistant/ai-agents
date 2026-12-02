"""Tests for the Team and Leads lists and commenter roles in poll_replies.py. Run: python -m pytest scripts/test_poll_replies_roles.py"""

import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from poll_replies import names_in, role_of  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
CLAUDE = """# CLAUDE.md

## Team
The Music Assistant maintainers. Don't rely on `author_association`, this bot sees them as CONTRIBUTOR.

alice, Bob, marcelveldt

## Leads
The project leads. They set the standards, so when one of them waives a point, that is final.

marcelveldt, MarvinSchenkel

## Models and subagents
- Never use x, y.
"""


def test_leads_section_stays_out_of_the_team():
    assert names_in(CLAUDE, "Team") == {"alice", "bob", "marcelveldt"}
    assert names_in(CLAUDE, "Leads") == {"marcelveldt", "marvinschenkel"}
    assert names_in(CLAUDE, "Missing") == set()


def test_the_real_claude_md_parses():
    with open(os.path.join(HERE, "..", "CLAUDE.md"), encoding="utf-8") as f:
        text = f.read()
    team, leads = names_in(text, "Team"), names_in(text, "Leads")
    assert leads == {"marcelveldt", "marvinschenkel"}
    assert leads <= team and len(team) > 10
    assert not any(" " in name or ":" in name for name in team | leads)


def test_roles():
    team, leads = {"alice", "marcelveldt"}, {"marcelveldt"}
    assert role_of("MarcelVeldt", "someone", team, leads) == "lead"
    assert role_of("alice", "alice", team, leads) == "maintainer"
    assert role_of("Carol", "carol", team, leads) == "author"
    assert role_of("dave", "carol", team, leads) == "other"


@pytest.mark.parametrize("line, names", [
    ("alice", {"alice"}), ("Bob-X  ", {"bob-x"}), ("alice, bob", {"alice", "bob"}), ("- alice", set()), ("The alice", set()), ("alice is one", set()),
    ("alice.", set()), ("(alice)", set()), (" alice", set()), ("", set()), ("-alice", set())])
def test_a_list_of_one_counts(line, names):
    text = f"# X\n\n## Team\nThe maintainers.\n\n{line}\n\n## Leads\nThe leads.\n\nzoe\n"
    assert names_in(text, "Team") == names and names_in(text, "Leads") == {"zoe"}
