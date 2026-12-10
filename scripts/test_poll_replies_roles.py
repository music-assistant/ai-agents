"""Tests for the Maintainers list and commenter roles in poll_replies.py. Run: python -m pytest scripts/test_poll_replies_roles.py"""

import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from poll_replies import names_in, role_of  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
CLAUDE = """# CLAUDE.md

## Maintainers
The Music Assistant maintainers. Don't rely on `author_association`, this bot sees them as CONTRIBUTOR.

alice, Bob, marcelveldt

## Models and subagents
- Never use x, y.
"""


def test_the_next_section_stays_out_of_the_maintainers():
    assert names_in(CLAUDE, "Maintainers") == {"alice", "bob", "marcelveldt"}
    assert names_in(CLAUDE, "Missing") == set()


def test_the_real_claude_md_parses():
    with open(os.path.join(HERE, "..", "CLAUDE.md"), encoding="utf-8") as f:
        text = f.read()
    team = names_in(text, "Maintainers")
    assert {"marcelveldt", "marvinschenkel"} <= team and len(team) > 10
    assert not any(" " in name or ":" in name for name in team)


def test_roles():
    team = {"alice", "marcelveldt"}
    assert role_of("MarcelVeldt", "someone", team) == "maintainer"
    assert role_of("alice", "alice", team) == "maintainer"
    assert role_of("Carol", "carol", team) == "author"
    assert role_of("dave", "carol", team) == "other"


@pytest.mark.parametrize("line, names", [
    ("alice", {"alice"}), ("Bob-X  ", {"bob-x"}), ("alice, bob", {"alice", "bob"}), ("- alice", set()), ("The alice", set()), ("alice is one", set()),
    ("alice.", set()), ("(alice)", set()), (" alice", set()), ("", set()), ("-alice", set())])
def test_a_list_of_one_counts(line, names):
    text = f"# X\n\n## Maintainers\nThe maintainers.\n\n{line}\n\n## Models\nzoe\n"
    assert names_in(text, "Maintainers") == names
