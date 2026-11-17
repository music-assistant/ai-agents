import base64
import unittest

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
            ("an outsider", CITED, {**COMMENT, "user": {"login": "someone-else"}}, TEAM, "the cited comment's author is not on the Team list"),
            ("a deleted account", CITED, {**COMMENT, "user": None}, TEAM, "the cited comment's author is not on the Team list"),
            ("a short team list", CITED, COMMENT, {"marvinschenkel", "alice"}, "couldn't read the Team list from CLAUDE.md"),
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


if __name__ == "__main__":
    unittest.main()
