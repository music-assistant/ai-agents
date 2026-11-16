#!/usr/bin/env python3
"""Check the shared memory (memory/) and build the files that are published from it.

Only what this script writes into the output folder is published, so it reads nothing outside
the memory folder and refuses anything in it that isn't a plain entry file.

Usage:
  build_memory.py check [--memory DIR]
"""
import argparse
import re
import sys
from dataclasses import dataclass
from datetime import date
from pathlib import Path

DESCRIPTION_LIMIT = 120
NAME_LIMIT = 80
RESERVED_NAMES = {"index", "memory", "readme"}  # would overwrite a generated file
KEYS = ("name", "description", "scope", "area", "strength", "source", "citation", "added")
REQUIRED = ("name", "description", "scope", "strength", "source", "added")
STRENGTHS = ("must", "prefer", "wont-support", "note")
SOURCES = ("captured", "attested", "learned")
CITATION_PREFIX = "https://github.com/"

NAME = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")
REPO = re.compile(r"[a-z0-9][a-z0-9._-]*")
AREA = re.compile(r"[A-Za-z0-9_.-]+(/[A-Za-z0-9_.-]+)*")
ADDED = re.compile(r"\d{4}-\d{2}-\d{2}")
SKILL_VERSION = re.compile(r"^Skill version: (\d+)$", re.M)
PRIVATE_ADDRESS = re.compile(
    r"(?<![\d.])(?:10\.\d{1,3}|192\.168|172\.(?:1[6-9]|2\d|3[01]))\.\d{1,3}\.\d{1,3}(?!\d|\.\d)")
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+")


@dataclass(frozen=True)
class Entry:
    name: str
    description: str
    scope: tuple
    area: tuple
    strength: str
    source: str
    citation: str | None
    added: str
    body: str


def read_text(path):
    """A file's text as LF-ended UTF-8 without a byte-order mark, or None if it isn't UTF-8."""
    try:
        text = path.read_bytes().decode("utf-8")
    except UnicodeDecodeError:
        return None
    return text.removeprefix("﻿").replace("\r\n", "\n")


def unquote(value):
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1]
    return value


def parse_list(value):
    """The items of "[a, b]", or None if the value isn't written that way."""
    if not (value.startswith("[") and value.endswith("]")):
        return None
    items = [unquote(item) for item in value[1:-1].split(",")]
    return items if all(items) else None


def split_entry(text, problems):
    """The frontmatter as a dict and the body, or None after noting why it can't be read."""
    lines = text.split("\n")
    if lines[0] != "---" or "---" not in lines[1:]:
        problems.append("no frontmatter")
        return None
    end = lines.index("---", 1)
    fields = {}
    for line in lines[1:end]:
        if not line.strip():
            continue
        key, sep, value = line.partition(": ")
        if not sep:
            problems.append(f"cannot read the line {line!r}")
        elif key not in KEYS:
            problems.append(f"unknown key {key}")
        elif key in fields:
            problems.append(f"duplicate key {key}")
        else:
            fields[key] = unquote(value)
    return fields, "\n".join(lines[end + 1:]).strip()


def check_entry(path):
    """The entry in a file, or None, and what is wrong with it."""
    problems = []
    text = read_text(path)
    if text is None:
        return None, ["not UTF-8 text"]
    parts = split_entry(text, problems)
    if parts is None:
        return None, problems
    fields, body = parts
    problems += [f"missing {key}" for key in REQUIRED if not fields.get(key)]

    name = fields.get("name", "")
    if name and name != path.stem:
        problems.append("name must match the file name")
    elif name and (not NAME.fullmatch(name) or len(name) > NAME_LIMIT):
        problems.append(f"name must be lower-case words joined by hyphens, at most {NAME_LIMIT} characters")
    elif name in RESERVED_NAMES:
        problems.append(f"{name} is a reserved name")

    description = fields.get("description", "")
    if len(description) > DESCRIPTION_LIMIT:
        problems.append(f"description is {len(description)} characters; the limit is {DESCRIPTION_LIMIT}")

    scope = parse_list(fields["scope"]) if fields.get("scope") else []
    if scope is None or any(repo != "all" and not REPO.fullmatch(repo) for repo in scope):
        problems.append("scope must be a list like [server, frontend]")
        scope = []
    elif "all" in scope and len(scope) > 1:
        problems.append("all must stand alone in scope")

    strength, source = fields.get("strength", ""), fields.get("source", "")
    if strength and strength not in STRENGTHS:
        problems.append("strength must be one of " + ", ".join(STRENGTHS))
    if source and source not in SOURCES:
        problems.append("source must be one of " + ", ".join(SOURCES))
    if strength == "note" and source in SOURCES and source != "learned":
        problems.append("a note must have source learned")
    if source == "learned" and strength in STRENGTHS and strength != "note":
        problems.append("source learned is only for a note")

    citation = fields.get("citation")
    if citation and not citation.startswith(CITATION_PREFIX):
        problems.append(f"citation must start with {CITATION_PREFIX}")
    if source == "captured" and not citation:
        problems.append("captured needs a citation")
    if source == "attested" and citation:
        problems.append("attested takes no citation")

    area = parse_list(fields["area"]) if "area" in fields else []
    if area is None:
        problems.append("area must be a list like [path/one, path/two]")
        area = []
    elif any(not AREA.fullmatch(item) or {".", ".."} & set(item.split("/")) for item in area):
        problems.append("area must be a path inside the repo")
    if area and (len(scope) != 1 or scope == ["all"]):
        problems.append("area needs exactly one repo in scope")
    if strength == "note" and not area:
        problems.append("a note needs an area")

    added = fields.get("added", "")
    if added:
        try:
            if not ADDED.fullmatch(added):
                raise ValueError
            date.fromisoformat(added)
        except ValueError:
            problems.append("added must be a real date as YYYY-MM-DD")

    if not body:
        problems.append("body is empty")
    if any(line.startswith("#") for line in body.split("\n")):
        problems.append("body must not contain heading lines")
    published = description + "\n" + body
    if PRIVATE_ADDRESS.search(published):
        problems.append("looks like a private network address")
    if EMAIL.search(published):
        problems.append("looks like an email address")

    if problems:
        return None, problems
    return Entry(name, description, tuple(scope), tuple(area), strength, source, citation, added, body), []


def skill_version(memory_dir, problems):
    text = read_text(memory_dir / "skill" / "SKILL.md") if (memory_dir / "skill" / "SKILL.md").is_file() else None
    versions = SKILL_VERSION.findall(text or "")
    if len(versions) != 1:
        problems.append("skill/SKILL.md: needs exactly one line 'Skill version: <number>'")
        return 0
    return int(versions[0])


def check(memory_dir):
    """Every entry (sorted by name), the skill's version, and the problems as "<file>: <message>"."""
    memory_dir = Path(memory_dir)
    entries, problems = [], []
    if not (memory_dir / "README.md").is_file():
        problems.append("README.md: missing")
    version = skill_version(memory_dir, problems)
    for path in sorted(memory_dir.rglob("*")):
        rel = path.relative_to(memory_dir).as_posix()
        # A link could point outside memory/, and its target would be published
        if path.is_symlink():
            problems.append(f"{rel}: not a regular file")
        elif path.is_dir() or rel in ("README.md", "skill/SKILL.md"):
            continue
        elif not path.is_file():
            problems.append(f"{rel}: not a regular file")
        elif path.parent != memory_dir or path.suffix != ".md":
            problems.append(f"{rel}: unexpected file")
        else:
            entry, found = check_entry(path)
            problems += [f"{rel}: {message}" for message in found]
            if entry:
                entries.append(entry)
    return sorted(entries, key=lambda entry: entry.name), version, problems


def main(argv):
    parser = argparse.ArgumentParser(description="Check the shared memory and build what is published from it.")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("check", help="check every entry").add_argument("--memory", default="memory")
    args = parser.parse_args(argv)

    entries, _, problems = check(args.memory)
    if problems:
        print("\n".join(problems), file=sys.stderr)
        return 1
    notes = sum(entry.strength == "note" for entry in entries)
    print(f"OK: {len(entries) - notes} rules, {notes} notes")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
