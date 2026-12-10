import base64
import contextlib
import io
import json
import os
import re
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import propose_memory as pm

BASE = "https://github.com/music-assistant"
URL = f"{BASE}/server/pull/6523#discussion_r2143561234"
RULE = f"""---
name: example-rule-from-a-review-comment
description: An example rule, used only by the tests.
scope: [server]
strength: prefer
source: captured
citation: {URL}
added: 2026-11-17
---
An example rule.

**Why:** the tests need one.
"""
TEAM = {"alice", "bob", "carol", "dave", "erin", "marvinschenkel"}
CITED = pm.Citation("server", 6523, "review-comment", 2143561234)
COMMENT = {
    "user": {"login": "MarvinSchenkel"},
    "body": "We never do it this way.",
    "pull_request_url": "https://api.github.com/repos/music-assistant/server/pulls/6523",
}


def b64(text):
    return base64.b64encode(text.encode("utf-8")).decode("ascii")


class Citations(unittest.TestCase):
    def test_the_three_forms(self):
        cases = [
            (URL, CITED, "memory-proposal/server-review-comment-2143561234",
             "repos/music-assistant/server/pulls/comments/2143561234"),
            (f"{BASE}/frontend/pull/88#issuecomment-99", pm.Citation("frontend", 88, "comment", 99),
             "memory-proposal/frontend-comment-99", "repos/music-assistant/frontend/issues/comments/99"),
            (f"{BASE}/frontend/issues/88#issuecomment-99", pm.Citation("frontend", 88, "comment", 99),
             "memory-proposal/frontend-comment-99", "repos/music-assistant/frontend/issues/comments/99"),
            (f"{BASE}/models/pull/7#pullrequestreview-555", pm.Citation("models", 7, "review", 555),
             "memory-proposal/models-review-555", "repos/music-assistant/models/pulls/7/reviews/555"),
        ]
        for url, citation, branch, path in cases:
            with self.subTest(url):
                self.assertEqual(pm.parse_citation(url), citation)
                self.assertEqual(pm.branch_name(citation), branch)
                self.assertEqual(pm.comment_path(citation), path)

    def test_anything_else_is_refused(self):
        for url in [
            f"{BASE}/server/pull/6523",                              # no comment
            "https://github.com/someone/server/pull/1#discussion_r1",  # another owner
            f"{BASE}/pr-triage/pull/1#discussion_r1",                # not a monitored repository
            f"{BASE}/server/issues/1#discussion_r1",                 # a review comment is never on an issue
            f"{BASE}/server/issues/1#pullrequestreview-1",
            f"{BASE}/server/pull/1?x=1#issuecomment-5",
            f"{BASE}/server/pull/1#issuecomment-5 ",
            f" {BASE}/server/pull/1#issuecomment-5",
            f"{BASE}/server/pull/1#issuecomment-5abc",
            f"{BASE}/server/pull/1#issuecomment-٥",                  # a digit, but not an ASCII one
            f"{BASE}/server/pull/١#issuecomment-5",
            f"{BASE}/server/pull/1/files#discussion_r1",
            "http://github.com/music-assistant/server/pull/1#issuecomment-5",
            "",
        ]:
            with self.subTest(url):
                self.assertIsNone(pm.parse_citation(url))


class Entries(unittest.TestCase):
    def test_decodes_to_lf_text_without_a_byte_order_mark(self):
        windows = "\ufeff" + RULE.replace("\n", "\r\n")
        self.assertEqual(pm.decode_entry(b64(windows)), (RULE, []))

    def test_what_cannot_be_decoded(self):
        self.assertEqual(pm.decode_entry("not base64!"), (None, ["entry is not valid base64"]))
        self.assertEqual(pm.decode_entry(base64.b64encode(b"\xff\xfe").decode()), (None, ["entry is not UTF-8 text"]))
        big = base64.b64encode(b"x" * 4001).decode()
        self.assertEqual(pm.decode_entry(big), (None, ["entry is 4001 bytes; the limit is 4000"]))
        self.assertEqual(pm.decode_entry(base64.b64encode(b"x" * 4000).decode()), ("x" * 4000, []))

    def test_a_good_rule(self):
        fields, problems = pm.proposal_fields(RULE)
        self.assertEqual(problems, [])
        self.assertEqual(
            fields,
            {"name": "example-rule-from-a-review-comment", "description": "An example rule, used only by the tests.",
             "citation_url": URL, "citation": CITED},
        )

    def test_each_problem_is_reported(self):
        note = RULE.replace("strength: prefer", "area: [src]\nstrength: note").replace("source: captured", "source: learned")
        for label, text, message in [
            ("no frontmatter", "just text\n", "no frontmatter"),
            ("attested", RULE.replace("source: captured", "source: attested"), "a proposal's source must be captured or learned"),
            ("no citation", note.replace(f"citation: {URL}\n", ""), "a proposal needs a citation"),
            ("a PR link", RULE.replace(URL, f"{BASE}/server/pull/6523"), "citation must link to a comment or review in a monitored repository"),
            ("name is a path", RULE.replace("name: example-rule-from-a-review-comment", "name: ../../.github/workflows/x"),
             "name must be lower-case words joined by hyphens, at most 80 characters"),
            ("no name", RULE.replace("name: example-rule-from-a-review-comment\n", ""), "missing name"),
            ("no description", RULE.replace("description: An example rule, used only by the tests.\n", ""), "missing description"),
        ]:
            with self.subTest(label):
                fields, problems = pm.proposal_fields(text)
                self.assertIsNone(fields)
                self.assertIn(message, problems)

    def test_a_cited_note_is_allowed(self):
        note = RULE.replace("strength: prefer", "area: [src]\nstrength: note").replace("source: captured", "source: learned")
        self.assertEqual(pm.proposal_fields(note)[1], [])

    def test_characters_nobody_can_see_are_refused(self):
        # A code owner approves what the diff shows, so the entry may hold nothing the diff hides
        for label, code in [
            ("a zero-width space", 0x200B), ("a tag character", 0xE0041), ("NUL", 0x00), ("escape", 0x1B),
            ("a right-to-left override", 0x202E), ("a byte-order mark inside the text", 0xFEFF),
            ("a variation selector", 0xFE0F), ("a supplementary variation selector", 0xE0100),
            ("a private-use character", 0xE000),
        ]:
            with self.subTest(label):
                text = RULE.replace("An example rule.", "An exam" + chr(code) + "ple rule.")
                self.assertEqual(
                    pm.decode_entry(b64(text)),
                    (None, [f"entry contains a character that cannot be seen (U+{code:04X})"]),
                )

    def test_tabs_and_other_alphabets_are_kept(self):
        text = RULE.replace("An example rule.", "Ein Beispiel:" + chr(9) + "für 日本語.")
        self.assertEqual(pm.decode_entry(b64(text)), (text, []))


class CitedComments(unittest.TestCase):
    def test_a_team_members_comment_passes(self):
        self.assertEqual(pm.comment_problems(CITED, COMMENT, TEAM), [])

    def test_each_problem_is_reported(self):
        review = pm.Citation("models", 7, "review", 555)
        conversation = pm.Citation("frontend", 88, "comment", 99)
        for label, citation, comment, team, message in [
            ("missing", CITED, None, TEAM, "the cited comment does not exist"),
            ("another PR", CITED, {**COMMENT, "pull_request_url": "https://api.github.com/repos/music-assistant/server/pulls/65230"},
             TEAM, "the cited comment is not on that pull request or issue"),
            ("another issue", conversation, {**COMMENT, "issue_url": "https://api.github.com/repos/music-assistant/frontend/issues/8"},
             TEAM, "the cited comment is not on that pull request or issue"),
            ("empty review", review, {**COMMENT, "body": "", "pull_request_url": "https://api.github.com/repos/music-assistant/models/pulls/7"},
             TEAM, "the cited comment has no text"),
            ("blank body", CITED, {**COMMENT, "body": " \n"}, TEAM, "the cited comment has no text"),
            ("null body", CITED, {**COMMENT, "body": None}, TEAM, "the cited comment has no text"),
            ("an outsider", CITED, {**COMMENT, "user": {"login": "someone-else"}}, TEAM, "the cited comment's author is not on the Maintainers list"),
            ("a deleted account", CITED, {**COMMENT, "user": None}, TEAM, "the cited comment's author is not on the Maintainers list"),
            ("a short team list", CITED, COMMENT, {"marvinschenkel", "alice"}, "couldn't read the Maintainers list from CLAUDE.md"),
        ]:
            with self.subTest(label):
                self.assertEqual(pm.comment_problems(citation, comment, team), [message])

    def test_a_conversation_comment_is_matched_by_its_issue(self):
        conversation = pm.Citation("frontend", 88, "comment", 99)
        comment = {"user": {"login": "alice"}, "body": "x", "issue_url": "https://api.github.com/repos/music-assistant/frontend/issues/88"}
        self.assertEqual(pm.comment_problems(conversation, comment, TEAM), [])


class PullRequestText(unittest.TestCase):
    def test_title(self):
        self.assertEqual(pm.pr_title("An example rule."), "Memory: An example rule.")

    def test_body(self):
        body = pm.pr_body(URL, "MarvinSchenkel", "We never do it this way.", "Said twice this month.")
        self.assertEqual(body, (
            "Proposed by the triage run. It cannot merge until a code owner approves it. "
            "To decline, close it and delete the branch.\n\n"
            f"**Source:** {URL}, by MarvinSchenkel:\n\n"
            "> We never do it this way.\n\n"
            "**Why it is worth keeping:** Said twice this month.\n"
        ))

    def test_every_line_of_the_comment_is_quoted(self):
        body = pm.pr_body(URL, "alice", "first\n---\n# heading\n```\ncode\n\nlast", "r")
        self.assertIn("> first\n> ---\n> # heading\n> ```\n> code\n>\n> last\n", body)

    def test_a_long_comment_is_cut(self):
        body = pm.pr_body(URL, "alice", "x" * 1501, "r")
        self.assertIn("> " + "x" * 1500 + " […]\n", body)
        self.assertNotIn("x" * 1501, body)

    def test_the_reason_is_one_line_of_at_most_300_characters(self):
        body = pm.pr_body(URL, "alice", "c", "one\ntwo\r\nthree " + "y" * 400)
        reason = body.rsplit("**Why it is worth keeping:** ", 1)[1]
        self.assertEqual(reason, ("one two three " + "y" * 400)[:300] + "\n")


class Fake:
    """Stands in for GitHub. Keyword arguments replace the answers; calls are recorded."""

    def __init__(self, **answers):
        self.answers = {"comment": COMMENT, "team": TEAM, "prs_for": [], "branch_exists": False,
                        "entry_exists": False, "open_proposals": 0, **answers}
        self.calls = []

    def __getattr__(self, name):
        if name not in self.answers:
            raise AttributeError(name)

        def call(*args):
            self.calls.append(name)
            return self.answers[name]
        return call


class Decide(unittest.TestCase):
    def test_a_good_proposal(self):
        proposal = pm.decide(b64(RULE), "Said twice this month.", Fake())
        self.assertEqual(proposal.name, "example-rule-from-a-review-comment")
        self.assertEqual(proposal.branch, "memory-proposal/server-review-comment-2143561234")
        self.assertEqual(proposal.title, "Memory: An example rule, used only by the tests.")
        self.assertEqual(proposal.entry, RULE)
        self.assertEqual(proposal.body, pm.pr_body(URL, "MarvinSchenkel", "We never do it this way.", "Said twice this month."))

    def test_each_refusal(self):
        for label, entry, fake, message in [
            ("cannot decode", "not base64!", Fake(), "entry is not valid base64"),
            ("attested", b64(RULE.replace("source: captured", "source: attested")), Fake(), "a proposal's source must be captured or learned"),
            ("no such comment", b64(RULE), Fake(comment=None), "the cited comment does not exist"),
            ("outsider", b64(RULE), Fake(comment={**COMMENT, "user": {"login": "someone-else"}}), "the cited comment's author is not on the Maintainers list"),
            ("proposed before, still open", b64(RULE), Fake(prs_for=[{"number": 640, "state": "open"}]), "this comment was already proposed in #640"),
            ("proposed before, closed", b64(RULE), Fake(prs_for=[{"number": 641, "state": "closed"}]), "this comment was already proposed in #641"),
            ("a leftover branch", b64(RULE), Fake(branch_exists=True),
             "branch memory-proposal/server-review-comment-2143561234 exists with no PR; a maintainer has to delete it"),
            ("the entry exists", b64(RULE), Fake(entry_exists=True), "memory/example-rule-from-a-review-comment.md already exists"),
            ("the cap", b64(RULE), Fake(open_proposals=5), "5 proposals are already open"),
        ]:
            with self.subTest(label):
                with self.assertRaises(pm.Refused) as refused:
                    pm.decide(entry, "r", fake)
                self.assertEqual(str(refused.exception), message)

    def test_four_open_proposals_is_still_under_the_cap(self):
        self.assertEqual(pm.decide(b64(RULE), "r", Fake(open_proposals=4)).name, "example-rule-from-a-review-comment")

    def test_a_proposal_refused_on_its_form_asks_github_nothing(self):
        for entry in ["not base64!", b64("just text\n"), b64(RULE.replace(URL, f"{BASE}/server/pull/6523")),
                      b64(RULE.replace("name: example-rule-from-a-review-comment", "name: ../x"))]:
            fake = Fake()
            with self.subTest(entry[:12]), self.assertRaises(pm.Refused):
                pm.decide(entry, "r", fake)
            self.assertEqual(fake.calls, [])


class Command(unittest.TestCase):
    def run_check(self, entry, fake):
        """The exit code, the output folder and what was printed. Printing is captured: an ::error:: line
        in the test output would show up as an annotation on every memory PR."""
        out = Path(tempfile.mkdtemp()) / "proposal"
        env = {"ENTRY_B64": entry, "REASON": "Said twice this month."}
        printed = io.StringIO()
        with mock.patch.dict(os.environ, env), contextlib.redirect_stdout(printed):
            code = pm.main(["check", "--out", str(out)], github=fake)
        return code, out, printed.getvalue()

    def test_writes_the_three_files(self):
        code, out, printed = self.run_check(b64(RULE), Fake())
        self.assertEqual(code, 0)
        self.assertEqual(printed, "")
        self.assertEqual((out / "entry.md").read_bytes(), RULE.encode("utf-8"))
        self.assertEqual(json.loads((out / "proposal.json").read_text(encoding="utf-8")), {
            "name": "example-rule-from-a-review-comment",
            "branch": "memory-proposal/server-review-comment-2143561234",
            "title": "Memory: An example rule, used only by the tests.",
        })
        body = (out / "pr-body.md").read_bytes()
        self.assertTrue(body.startswith(b"Proposed by the triage run."))
        self.assertNotIn(b"\r", body)

    def test_a_refusal_writes_nothing(self):
        code, out, printed = self.run_check(b64(RULE), Fake(open_proposals=5))
        self.assertEqual(code, 1)
        self.assertEqual(printed, "::error::5 proposals are already open\n")
        self.assertFalse(out.exists())


class Workflow(unittest.TestCase):
    def test_the_commit_prints_nothing(self):
        # git prints a commit's subject, and the subject is the bot's text. The runner acts on
        # "##[...]" anywhere in a log line, so that text must never reach the log.
        workflow = Path(__file__).resolve().parents[1] / ".github" / "workflows" / "propose-memory.yml"
        commits = [line for line in workflow.read_text(encoding="utf-8").splitlines() if re.search(r"\bgit\b.*\bcommit\b", line)]
        self.assertEqual(len(commits), 1)
        self.assertIn(" commit --quiet ", commits[0])


if __name__ == "__main__":
    unittest.main()
