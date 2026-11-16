import os
import tempfile
import unittest
from pathlib import Path

import build_memory as bm

RULE_FILE = "frontend-never-gates-on-schema-version.md"
NOTE_FILE = "example-provider-resyncs-all-players-on-reconnect.md"
RULE_DESC = "The frontend ships with the server, so it never checks schema_version."
RULE = f"""---
name: frontend-never-gates-on-schema-version
description: {RULE_DESC}
scope: [server, frontend]
strength: must
source: captured
citation: https://github.com/music-assistant/server/pull/6523
added: 2026-11-16
---
The frontend is bundled with every server release.

**Why:** the bump exists for clients that ship separately.
"""
NOTE = """---
name: example-provider-resyncs-all-players-on-reconnect
description: After a reconnect the example provider must resync every player, not only the one that dropped.
scope: [server]
area: [music_assistant/providers/example]
strength: note
source: learned
added: 2026-11-16
---
The device list is rebuilt from scratch on reconnect.
"""
SKILL = "---\nname: ma-shared-memory\ndescription: x\n---\n\nSkill version: 3\n"


def tree(files):
    """A fresh memory dir. README.md and skill/SKILL.md are added unless given; None leaves a file out."""
    root = Path(tempfile.mkdtemp()) / "memory"
    for rel, text in {"README.md": "readme\n", "skill/SKILL.md": SKILL, **files}.items():
        if text is None:
            continue
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text.encode("utf-8"))
    return root


R, N = RULE, NOTE
FRONT_ONLY = R[: R.index("---\n", 4) + 4]
BAD = [
    ("no frontmatter", {RULE_FILE: "just text\n"}, "no frontmatter"),
    ("unknown key", {RULE_FILE: R.replace("added:", "owner: someone\nadded:")}, "unknown key owner"),
    ("duplicate key", {RULE_FILE: R.replace("added:", "strength: must\nadded:")}, "duplicate key strength"),
    ("missing key", {RULE_FILE: R.replace("added: 2026-11-16\n", "")}, "missing added"),
    ("name differs from file", {"other-name.md": R}, "name must match the file name"),
    ("name not a slug", {"Bad_Name.md": R.replace("name: frontend-never-gates-on-schema-version", "name: Bad_Name")}, "lower-case words joined by hyphens"),
    ("reserved name", {"index.md": R.replace("name: frontend-never-gates-on-schema-version", "name: index")}, "index.md: index is a reserved name"),
    ("long description", {RULE_FILE: R.replace(RULE_DESC, "x" * 121)}, "description is 121 characters; the limit is 120"),
    ("all with a repo", {RULE_FILE: R.replace("[server, frontend]", "[all, server]")}, "all must stand alone in scope"),
    ("scope not a list", {RULE_FILE: R.replace("[server, frontend]", "server")}, "scope must be a list like [server, frontend]"),
    ("bad strength", {RULE_FILE: R.replace("strength: must", "strength: should")}, "strength must be one of must, prefer, wont-support, note"),
    ("bad source", {RULE_FILE: R.replace("source: captured", "source: guessed")}, "source must be one of captured, attested, learned"),
    ("note not learned", {NOTE_FILE: N.replace("source: learned", "source: attested")}, "a note must have source learned"),
    ("rule learned", {RULE_FILE: R.replace("source: captured", "source: learned")}, "source learned is only for a note"),
    ("captured without citation", {RULE_FILE: R.replace("citation: https://github.com/music-assistant/server/pull/6523\n", "")}, "captured needs a citation"),
    ("attested with citation", {RULE_FILE: R.replace("source: captured", "source: attested")}, "attested takes no citation"),
    ("citation elsewhere", {RULE_FILE: R.replace("https://github.com/music-assistant/server/pull/6523", "https://example.com/x")}, "citation must start with https://github.com/"),
    ("note without area", {NOTE_FILE: N.replace("area: [music_assistant/providers/example]\n", "")}, "a note needs an area"),
    ("area with two repos", {RULE_FILE: R.replace("strength: must", "area: [src]\nstrength: must")}, "area needs exactly one repo in scope"),
    ("area escapes repo", {NOTE_FILE: N.replace("[music_assistant/providers/example]", "[../secrets]")}, "area must be a path inside the repo"),
    ("impossible date", {RULE_FILE: R.replace("2026-11-16", "2026-13-01")}, "added must be a real date as YYYY-MM-DD"),
    ("empty body", {RULE_FILE: FRONT_ONLY}, "body is empty"),
    ("heading in body", {RULE_FILE: R + "\n## More\n"}, "body must not contain heading lines"),
    ("private address", {NOTE_FILE: N + "\nSeen on 192.168.1.20.\n"}, "looks like a private network address"),
    ("email", {NOTE_FILE: N + "\nAsk someone@example.com.\n"}, "looks like an email address"),
    ("stray file", {RULE_FILE: R, "notes.txt": "x"}, "notes.txt: unexpected file"),
    ("stray folder", {RULE_FILE: R, "drafts/x.md": R}, "drafts/x.md: unexpected file"),
    ("no skill version", {"skill/SKILL.md": "no version here\n"}, "skill/SKILL.md: needs exactly one line 'Skill version: <number>'"),
    ("no readme", {"README.md": None}, "README.md: missing"),
]


class Check(unittest.TestCase):
    def test_rule_and_note_parse(self):
        entries, skill, problems = bm.check(tree({RULE_FILE: RULE, NOTE_FILE: NOTE}))
        self.assertEqual(problems, [])
        self.assertEqual(skill, 3)
        note, rule = entries
        self.assertEqual(
            (rule.name, rule.description, rule.scope, rule.area, rule.strength, rule.source, rule.citation, rule.added),
            ("frontend-never-gates-on-schema-version", RULE_DESC, ("server", "frontend"), (), "must", "captured",
             "https://github.com/music-assistant/server/pull/6523", "2026-11-16"),
        )
        self.assertEqual(rule.body, "The frontend is bundled with every server release.\n\n**Why:** the bump exists for clients that ship separately.")
        self.assertEqual((note.strength, note.source, note.area, note.citation), ("note", "learned", ("music_assistant/providers/example",), None))

    def test_crlf_and_bom_parse_the_same(self):
        plain = bm.check(tree({RULE_FILE: RULE}))[0]
        windows = bm.check(tree({RULE_FILE: "\ufeff" + RULE.replace("\n", "\r\n")}))[0]
        self.assertEqual(plain, windows)

    def test_quoted_description_with_a_colon(self):
        text = RULE.replace(RULE_DESC, '"Frontend: never gate on schema_version."')
        entries, _, problems = bm.check(tree({RULE_FILE: text}))
        self.assertEqual(problems, [])
        self.assertEqual(entries[0].description, "Frontend: never gate on schema_version.")

    def test_each_problem_is_reported(self):
        for label, files, message in BAD:
            with self.subTest(label):
                problems = bm.check(tree(files))[2]
                self.assertTrue(any(message in p for p in problems), problems)

    def test_symlink_is_refused(self):
        root = tree({RULE_FILE: RULE})
        secret = root.parent / "state.json"
        secret.write_text("{}")
        try:
            os.symlink(secret, root / "leak.md")
        except OSError:
            self.skipTest("symlinks are not available here")
        self.assertTrue(any("leak.md: not a regular file" in p for p in bm.check(root)[2]))

    def test_check_command(self):
        self.assertEqual(bm.main(["check", "--memory", str(tree({RULE_FILE: RULE}))]), 0)
        self.assertEqual(bm.main(["check", "--memory", str(tree({"notes.txt": "x"}))]), 1)
