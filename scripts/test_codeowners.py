"""CODEOWNERS covers the bot's code and instructions, and none of the files the workflows save on main."""
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
RULES = [line.split() for line in (ROOT / ".github" / "CODEOWNERS").read_text(encoding="utf-8").splitlines()
         if line.strip() and not line.startswith("#")]


def owners(path):
    """The owners of a path: the last rule that matches wins. The rules are only root folders and root files."""
    found = [rule[1:] for rule in RULES if (path.startswith(rule[0][1:]) if rule[0].endswith("/") else path == rule[0][1:])]
    return found[-1] if found else []


def test_the_rules_are_root_folders_and_files_that_exist():
    assert all(pattern.startswith("/") and "*" not in pattern and (ROOT / pattern[1:]).exists() for pattern, *_ in RULES)


@pytest.mark.parametrize("path", ["scripts/post_checked.py", ".github/workflows/review.yml", ".github/prompts/judge.md", ".github/CODEOWNERS",
                                  ".claude/agents/pr-reviewer.md", "CLAUDE.md", "TRIAGE.md", "RESPONDER.md"])
def test_the_bots_code_and_instructions_need_an_admin(path):
    assert owners(path) == ["@music-assistant/admins"]


def test_the_memory_needs_core_or_an_admin():
    assert owners("memory/README.md") == ["@music-assistant/core", "@music-assistant/admins"]


@pytest.mark.parametrize("path", ["DASHBOARD.md", "SUPPORT.md", "state.json"])
def test_what_the_workflows_save_on_main_has_no_owner(path):
    assert owners(path) == []
