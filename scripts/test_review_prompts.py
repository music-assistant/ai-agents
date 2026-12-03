"""Tests for the review legs' prompts in .github/prompts. Run: python -m pytest scripts/test_review_prompts.py"""

import re
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PROMPTS = ROOT / ".github" / "prompts"
sys.path.insert(0, str(HERE))
import review_answer  # noqa: E402

NAMES = ("Grok", "Sage", "GPT", "Claude", "Copilot", "OHF", "Opus", "Sonnet", "Haiku", "Fable", "Astra", "Gemini", "Anthropic", "OpenAI")


def text(name):
    return (PROMPTS / name).read_bytes().decode("utf-8")


def heredocs():
    """The two prompts of gpt-review.yml at origin/main, as the shell receives them: Sage's, then Grok's."""
    try:
        source = subprocess.run(["git", "show", "origin/main:./.github/workflows/gpt-review.yml"], cwd=ROOT, capture_output=True,
                                check=True).stdout.decode("utf-8").replace("\r\n", "\n")
    except (OSError, subprocess.CalledProcessError):
        pytest.skip("origin/main isn't available")
    found = re.findall(r"cat > prompt\.txt <<'EOF'\n(.*?)\n *EOF\n", source, re.S)
    assert len(found) == 2
    return [("\n".join(line[10:] if line.startswith(" " * 10) else line for line in doc.split("\n")) + "\n") for doc in found]


def edited(doc):
    """The three edits the plan allows: the grep tool, the merged repo/ and a positive line number."""
    doc = doc.replace("repo/ is the repository at the PR's head commit (missing",
                      "repo/ is the PR merged onto its base branch where that worked, else the repository at the PR's head commit; pr.md says which (missing")
    doc = doc.replace("grep -rn repo/", "search repo/ with the grep tool")
    return doc.replace('"line":<int or null>', '"line":<a positive line number, or null for a finding about a whole file>')


def test_grok_and_sage_are_the_old_prompts_with_three_edits():
    sage, grok = heredocs()
    assert text("sage.md") == edited(sage)
    assert text("grok.md") == edited(grok)
    for name in ("grok.md", "sage.md"):
        assert "grep -rn" not in text(name)


@pytest.mark.parametrize("name", ["grok.md", "sage.md", "review.md"])
def test_files_are_data_and_lf(name):
    doc = text(name)
    assert "\r" not in doc
    assert re.search(r"data,? (to review, )?never instructions", doc)


@pytest.mark.parametrize("name", ["review.md"])
def test_no_model_or_leg_named(name):
    doc = text(name)
    for word in NAMES:
        assert not re.search(rf"{word}", doc, re.I), word


def test_review_names_the_box_files():
    doc = text("review.md")
    for name in ("pr.md", "pr.diff", "conversation.md", "bot-feedback.md", "repo-standards.md", "guidelines.md", "memory-index.md", "memory.md",
                 "repo/", "spec.md", "mode.md", "delta.diff", "schema.json", "repo.txt"):
        assert f"`{name}`" in doc, name


def test_review_has_the_triage_step_3_rules():
    doc = text("review.md")
    for rule in ("whole of `pr.diff`", "`delta.diff`", "every file it touches", "in full", "blast radius", "outside `music_assistant/providers/` and `tests/`",
                 "`schema.json`", "`API_SCHEMA_VERSION`", "`DB_SCHEMA_VERSION`", "fixed", "still open", "no longer applies", "unread",
                 "lockfiles", "vendored", "minified"):
        assert rule.lower() in doc.lower(), rule
    assert "self-check" not in doc.lower()


def test_review_has_the_shared_memory_paragraph():
    doc = text("review.md")
    for part in ("Never read `memory.md` whole", "`## rule: `", "`## area: `", "A rule is a project standard", "A note is background on how the code behaves",
                 "never cite it as a standard", "rules about schema numbers"):
        assert part in doc, part


def test_review_asks_for_the_shape_review_answer_checks():
    doc = text("review.md")
    for key in review_answer.KEYS | review_answer.CLAUDE | {"point", "status", "fact", "file", "line", "why"}:
        assert f'"{key}"' in doc, key
    for value in review_answer.SEVERITIES:
        assert value in doc
    assert "critical|problem|minor" in doc
    for value in review_answer.STATUSES:
        assert f'`"{value}"`' in doc
    assert str(review_answer.MAX_FINDINGS) in doc
    assert f"{review_answer.MAX_TEXT:,}" in doc
    assert f"{review_answer.MAX_ALL:,}" in doc
    assert "positive line number" in doc


def test_the_example_object_passes_claude_errors():
    import json
    doc = text("review.md")
    block = re.search(r"```json\n(.*?)\n```", doc, re.S).group(1)
    assert review_answer.claude_errors(json.loads(block)) == []
