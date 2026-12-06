"""Tests for bump_check.py: the routine's rules for approving a dependency bump. Run: python -m pytest scripts/test_bump_check.py"""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bump_check as bc  # noqa: E402

GREEN = [{"status": "completed", "conclusion": "success"}, {"status": "completed", "conclusion": "skipped"}]
NOTES = {"breaking": False}


def pull(title="Bump aiohttp from 3.9.1 to 3.9.2"):
    return {"title": title}


def lock(path, *lines, **more):
    return {"filename": path, "patch": "@@ -1,3 +1,3 @@\n" + "\n".join(lines), **more}


NPM = lock("package-lock.json", '   "node_modules/left-pad": {', '-      "version": "1.0.0",', '+      "version": "1.0.1",',
           '+      "resolved": "https://registry.npmjs.org/left-pad/-/left-pad-1.0.1.tgz",')
UV = lock("uv.lock", ' name = "aiohttp"', '-version = "3.9.1"', '+version = "3.9.2"',
          '+sdist = { url = "https://files.pythonhosted.org/packages/aa/aiohttp-3.9.2.tar.gz", hash = "sha256:00" }')


@pytest.mark.parametrize("title, expected", [
    ("Bump aiohttp from 3.9.1 to 3.9.2", [("aiohttp", "3.9.1", "3.9.2")]),
    ("chore(deps): bump @types/node from 20.1.0 to 22.0.0 in /frontend", [("@types/node", "20.1.0", "22.0.0")]),
    ("Bump aiohttp and orjson", [("aiohttp", None, None), ("orjson", None, None)]),
    ("Bump a from 1.0.0 to 1.0.1 and b from 2.0.0 to 2.1.0", [("a", "1.0.0", "1.0.1"), ("b", "2.0.0", "2.1.0")]),
    ("Update dependency vite to v5.0.1", [("vite", None, "v5.0.1")]),
    ("chore(deps): update vite to 5.0.1", [("vite", None, "5.0.1")]),
    ("Fix the player", []),
    ("", []),
])
def test_bumped(title, expected):
    assert bc.bumped(title) == expected


@pytest.mark.parametrize("old, new, expected", [
    ("1.2.3", "1.2.4", "patch"), ("1.2", "1.3", "minor"), ("1.9", "2.0", "major"), ("v1.2.3", "v1.2.4", "patch"),
    ("1.0.0", "1.0.0", None), ("3.9.1", "3.10.0rc1", None), ("3.9.1", "3.10.0-beta.1", None), ("3.9.1", "3.10.0.dev1", None), ("1.2.4", "1.2.3", None), ("abc", "1.2.3", None), (None, "1.2.3", None), ("1.2.3", None, None),
])
def test_change(old, new, expected):
    assert bc.change(old, new) == expected


@pytest.mark.parametrize("files, names, expected", [
    ([NPM], ["left-pad"], []),
    ([UV], ["aiohttp"], []),
    ([lock("uv.lock", ' name = "aiohttp"', '+sdist = { url = "https://evil.example/x.tar.gz" }')], ["aiohttp"], ["uv.lock points at evil.example, not an official registry"]),
    ([lock("uv.lock", ' name = "y"', '+source = { git = "git+https://github.com/x/y" }')], ["y"], ["uv.lock points at github.com, not an official registry", "uv.lock has a source that isn't a registry URL"]),
    ([lock("package-lock.json", '   "node_modules/x": {', '+      "resolved": "file:../x"')], ["x"], ["package-lock.json has a source that isn't a registry URL"]),
    ([lock("package-lock.json", '+  "node_modules/a/node_modules/other": {')], ["left-pad"],
     ["package-lock.json changes packages that aren't bumped: other"]),
    ([lock("uv.lock", '+name = "other_pkg"')], ["Other.Pkg"], []),
    ([{"filename": "uv.lock"}], ["aiohttp"], ["uv.lock changes can't be read"]),
    ([lock("requirements.txt", "-orjson==3.9.0", "+orjson==3.9.1")], ["orjson"], []),
    ([lock("src/app.py", '+x = "https://evil.example"')], ["orjson"], []),
    ([NPM], ["something-else"], ["package-lock.json changes packages that aren't bumped: left-pad"]),
    ([UV], ["something-else"], ["uv.lock changes packages that aren't bumped: aiohttp"]),
    ([lock("uv.lock", ' name = "multidict"', '-version = "6.0.4"', '+version = "6.0.5"')], ["aiohttp"],
     ["uv.lock changes packages that aren't bumped: multidict"]),
    ([lock("package-lock.json", '     "node_modules/other": {', '-      "version": "1.0.0",', '+      "version": "1.0.1",')], ["left-pad"],
     ["package-lock.json changes packages that aren't bumped: other"]),
    ([lock("poetry.lock", ' name = "other"', '-version = "1.0.0"', '+version = "1.0.1"')], ["aiohttp"],
     ["poetry.lock changes packages that aren't bumped: other"]),
    ([lock("uv.lock", '-version = "3.9.1"', '+version = "3.9.2"')], ["aiohttp"], ["uv.lock has a changed line the package of which can't be told"]),
    ([lock("requirements.txt", "+--extra-index-url https://evil.example/simple")], ["orjson"],
     ["requirements.txt points at evil.example, not an official registry",
      "requirements.txt has a changed line the package of which can't be told"]),
    ([lock("package-lock.json", '   "node_modules/left-pad": {', '+      "funding": {', '+        "url": "https://github.com/sponsors/x"')], ["left-pad"], []),
])
def test_lockfile_problems(files, names, expected):
    assert bc.lockfile_problems(files, names) == expected


def test_a_clean_minor_bump_is_ok():
    assert bc.problems(pull(), [UV], GREEN, NOTES) == []


def test_owned_major_is_allowed():
    assert bc.problems(pull("Bump music-assistant-models from 1.0.0 to 2.0.0"), [], GREEN, {}) == []
    assert bc.problems(pull("Bump aiosonos from 1.0.0 to 3.0.0"), [], GREEN, {}) == []


def test_breaking_notes_refuse():
    assert bc.problems(pull(), [UV], GREEN, {"breaking": True}) == ["the release notes of aiohttp show a breaking change"]


def test_no_word_on_the_release_notes_refuses():
    assert bc.problems(pull(), [UV], GREEN, {}) == ["the judge said nothing about release notes"]


def test_a_major_bump_of_another_package_goes_to_a_human():
    assert bc.problems(pull("Bump aiohttp from 3.9.1 to 4.0.0"), [UV], GREEN, NOTES) == ["aiohttp is a major bump: a human decides"]


def test_a_title_that_names_no_version_goes_to_a_human():
    assert bc.problems(pull("Update dependency vite to v5.0.1"), [], GREEN, NOTES) == ["vite: the version change can't be read from the title"]


def test_an_unparseable_title_is_a_problem():
    assert bc.problems(pull("Fix the player"), [], GREEN, NOTES) == ["the title doesn't say which package is bumped"]


def test_ci_that_cant_be_read_is_a_problem():
    assert bc.problems(pull(), [UV], None, NOTES) == ["CI can't be read"]


@pytest.mark.parametrize("runs, green", [
    (GREEN, True), ([], False), ([{"status": "in_progress", "conclusion": None}], False),
    ([*GREEN, {"status": "completed", "conclusion": "failure"}], False)])
def test_ci_green(runs, green):
    assert bc.ci_green(runs) is green
    assert (bc.problems(pull(), [UV], runs, NOTES) == []) is green
