"""Decide whether a patch for server proves its fix. Run: prove.py <repo> <base> <head> <issue-dir> <out.json>

Exit 0: proven, 1: refused, 2: the proof itself broke, and there is no out.json. The patch is hostile: its git data is only
read, its code runs only in the container, and only fixed words are printed.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
import time
import uuid
import xml.etree.ElementTree as ET
from pathlib import Path, PurePosixPath
from typing import NamedTuple

DOCKERFILE = Path(__file__).resolve().parent / "server.Dockerfile"
MAX_FILES = 5
MAX_LINES = 1000
RUNS = 3
RUN_SECONDS = 600
BUILD_SECONDS = 1800
MAX_JUNIT = 20_000_000
MAX_FILE = 100_000_000
ABSENT = "000000"
# No hidden files (a .gitattributes changes what git archive writes), no "..", nothing pytest reads as more than a path
PATH_PART = re.compile(r"[A-Za-z0-9_][A-Za-z0-9_ .+@-]*")
TEST_NAME = re.compile(r"[A-Za-z0-9_]+(?:(?:\.|::)[A-Za-z0-9_]+)*")
EXCEPTION_NAME = re.compile(r"[A-Za-z0-9_]+")
MAX_NAME = 200
MAX_NAMES = 50
# Python runs compiled files in place of the source that a reviewer reads
BLOCKED_PARTS = {"agents.md", "claude.md", "__pycache__"}
COMPILED = (".pyc", ".pyo", ".so", ".pth")
# What outcomes() names the exception of a test whose xdist worker died: the worker's other tests are then missing
CRASHED = "WorkerCrashed"
# From worst to best: a test that fails and then breaks in its teardown is an error
STATES = {"error": "error", "failure": "failed", "skipped": "skipped"}


class Broken(Exception):
    """The proof couldn't be done; its message is fixed text."""


class Change(NamedTuple):
    """One file of the patch. A binary file has -1 added and removed lines."""
    path: str
    old_mode: str
    new_mode: str
    added: int
    removed: int
    is_new: bool


def git(repo, *args, **kwargs):
    env = {**os.environ, "GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": os.devnull, "GIT_NO_REPLACE_OBJECTS": "1"}
    return subprocess.run(["git", "-C", str(repo), *args], env=env, check=True, stdout=kwargs.pop("stdout", subprocess.PIPE),
                          stderr=subprocess.DEVNULL, timeout=120).stdout


def text_of(output):
    return output.decode("utf-8", "surrogateescape")


# What is in the patch

def changes(repo, base, head):
    """Every file that differs between two commits, a rename as two files."""
    output = git(repo, "diff", "--raw", "--numstat", "--no-renames", "--no-ext-diff", "--no-textconv", "--ignore-submodules=none", "-z",
                 base, head, "--")
    fields = iter(text_of(output).split("\0"))
    modes, lines = {}, {}
    for field in fields:
        if field.startswith(":"):
            modes[next(fields)] = field[1:].split()[:2]
        elif field:
            added, removed, path = field.split("\t", 2)
            lines[path] = (-1, -1) if added == "-" else (int(added), int(removed))
    return [Change(path, old, new, *lines[path], old == ABSENT) for path, (old, new) in modes.items()]


def blobs(repo, head, paths):
    """The blob SHA of each of these paths that is in the commit."""
    entries = (entry.split("\t", 1) for entry in text_of(git(repo, "ls-tree", "-r", "-z", head)).split("\0") if entry)
    found = {path: info.split()[2] for info, path in entries}
    return {path: found[path] for path in paths if path in found}


def is_source(path):
    return path.startswith("music_assistant/") and path.endswith(".py")


def is_test(path):
    """Whether server's CI collects tests from this file."""
    name = path.rsplit("/", 1)[-1]
    return path.startswith("tests/") and name.startswith("test_") and name.endswith(".py")


def is_allowed(change):
    """Whether the patch may touch this path, and out.json may hold it. A new path may have no spaces."""
    path = change.path
    parts = path.split("/")
    if len(path) > MAX_NAME or not all(PATH_PART.fullmatch(part) and part.lower() not in BLOCKED_PARTS for part in parts):
        return False
    if (change.is_new and " " in path) or path.lower().endswith(COMPILED) or change.added < 0:
        return False
    return path.startswith("tests/") or is_source(path) or (path.startswith("music_assistant/") and path.endswith(".md"))


def is_plain(change):
    """A regular file. An executable one may only stay as it is."""
    same_program = change.old_mode == change.new_mode == "100755"
    return same_program or (change.new_mode in ("100644", ABSENT) and change.old_mode in ("100644", ABSENT))


def scope_problems(changes):
    """What the patch may not have, as fixed words."""
    sources = [change for change in changes if is_source(change.path)]
    problems = {
        "other-file": any(not is_allowed(change) for change in changes),
        "not-plain": any(not is_plain(change) for change in changes),
        "file-removed": any(change.new_mode == ABSENT for change in changes),
        "too-many-files": len(sources) > MAX_FILES,
        "too-many-lines": sum(change.added + change.removed for change in sources) > MAX_LINES,
        "no-test": not any(is_test(change.path) and change.added > 0 for change in changes),
    }
    return [problem for problem, found in problems.items() if found]


def changed_tests(changes):
    """The files under tests/ that can weaken a test: every existing one, and a new one that is no test module or empty __init__.py."""
    def is_harmless(change):
        return change.is_new and (is_test(change.path) or (change.path.endswith("/__init__.py") and change.added == 0))
    return [change.path for change in changes if change.path.startswith("tests/") and not is_harmless(change)]


# What the tests say

def exception_of(message):
    """The exception's name in a junit message: junit has no field for it. A pytest.raises that saw nothing is an assertion."""
    if message.startswith(("assert ", "Failed: DID NOT RAISE")):
        return "AssertionError"
    if re.search(r"worker '\w+' crashed while running", message):
        return CRASHED
    name = re.match(r"([\w.<>]+)(?::|$)", message, re.MULTILINE)
    return name[1].rsplit(".", 1)[-1] if name else ""


def outcomes(junit):
    """Each test's (state, exception name) in a junit file; the exception is empty when there is none."""
    found = {}
    order = [*STATES.values(), "passed"]
    for case in ET.parse(junit).iter("testcase"):
        test = f"{case.get('classname')}::{case.get('name')}"
        outcome = ("passed", "")
        for tag, state in STATES.items():
            if (node := case.find(tag)) is not None:
                outcome = (state, "" if state == "skipped" else exception_of(node.get("message", "")))
                break
        found[test] = min(found.get(test, outcome), outcome, key=lambda one: order.index(one[0]))
    return found


def is_reported(exception, report_text):
    """An assertion, or an exception that the report names. "Failed" is pytest's own, for pytest.fail and a timeout."""
    if exception == "AssertionError":
        return True
    return exception not in ("", "Failed") and re.search(rf"(?<!\w){re.escape(exception)}(?!\w)", report_text) is not None


def verdict(before, after, nearby_before, nearby_after, report_text):
    """Why these runs prove nothing, as fixed words; empty when the patch is proven."""
    problems = []
    if any(run != runs[0] for runs in (before, after) for run in runs):
        problems.append("flaky")
    else:
        old, new = before[0], after[0]
        failures = [exception for state, exception in old.values() if state == "failed"]
        if any(state == "error" for state, _ in old.values()):
            problems.append("wrong-failure")
        elif not failures:
            problems.append("passes-on-dev")
        elif not any(is_reported(exception, report_text) for exception in failures):
            problems.append("wrong-failure")
        skipped = {test for test in old if old[test][0] == "skipped" and new.get(test) == old[test]}
        if any(new.get(test, ("absent", ""))[0] != "passed" for test in (old.keys() | new.keys()) - skipped):
            problems.append("fails-with-fix")
    # A nearby test that is skipped or gone was hidden by the patch
    if any(nearby_after.get(test, ("absent", ""))[0] != "passed" for test, (state, _) in nearby_before.items() if state == "passed"):
        problems.append("breaks-nearby")
    return problems


# What out.json may hold: a parametrize id or a made-up name can be any text of the patch

def safe_name(test):
    name = test.split("[", 1)[0]
    return name if len(name) <= MAX_NAME and TEST_NAME.fullmatch(name) else "unnamed"


def safe_names(tests):
    """These tests without their parametrize ids, each once."""
    return sorted({safe_name(test) for test in tests})


def safe_failures(before):
    """Each failed test and its exception. A test with several gets the first one."""
    found = {}
    for test, (state, exception) in before.items():
        if state == "failed":
            known = len(exception) <= 80 and EXCEPTION_NAME.fullmatch(exception)
            found.setdefault(safe_name(test), exception if known else "unnamed")
    return sorted([test, exception] for test, exception in found.items())[:MAX_NAMES]


# Where the tests run

def build(tree, base):
    """Build the image from the base's tree, and return its name."""
    image = f"server-proof:{base}"
    subprocess.run(["docker", "build", f"--tag={image}", f"--file={DOCKERFILE}", str(tree)], check=True, timeout=BUILD_SECONDS)
    return image


def run(image, tree, targets):
    """The outcomes of these tests on this tree, in a new container."""
    name = f"proof-{uuid.uuid4().hex}"
    with tempfile.TemporaryDirectory() as folder:
        # A file as the mount, so the container can't put a link or a folder in its place
        junit = Path(folder).resolve() / "junit.xml"
        junit.touch()
        junit.chmod(0o666)
        args = ["docker", "run", "--rm", f"--name={name}", "--pull=never", "--network=none", "--read-only", "--cap-drop=ALL",
                "--user=65534:65534", "--security-opt=no-new-privileges", "--memory=6g", "--pids-limit=1024",
                # The junit file is on the host's disk
                f"--ulimit=fsize={MAX_FILE}:{MAX_FILE}", "--log-driver=none",
                "--tmpfs=/tmp:rw,noexec,nosuid,nodev,size=2g", "--workdir=/src", "--env=HOME=/tmp", "--env=PYTHONDONTWRITEBYTECODE=1",
                "--mount", f"type=bind,source={Path(tree).resolve()},target=/src,readonly",
                "--mount", f"type=bind,source={junit},target=/junit.xml",
                # The config is named, so an ini file under tests/ isn't read. xdist's options are those of server's CI
                image, "python", "-m", "pytest", "-c", "pyproject.toml", "-p", "no:cacheprovider", "--junitxml=/junit.xml",
                "--continue-on-collection-errors", "-n", "logical", "--dist", "loadfile", "--max-worker-restart=0", *targets]
        try:
            code = subprocess.run(args, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                                  timeout=RUN_SECONDS).returncode
        except subprocess.TimeoutExpired:
            subprocess.run(["docker", "rm", "--force", name], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60)
            raise Broken("timeout") from None
        # Passed, failed, nothing collected. 2 is an interrupted run, not a collection error, which --continue-on-collection-errors
        # makes a 1. Any other code is pytest's or docker's own trouble
        if code not in (0, 1, 5):
            raise Broken(f"container exit {code}")
        if junit.stat().st_size > MAX_JUNIT:
            raise Broken("junit file too large")
        try:
            return outcomes(junit)
        except ET.ParseError:
            raise Broken("unreadable junit file") from None


def extract(repo, commit, tree):
    """Write a commit's files to a new folder, without .git."""
    with tempfile.TemporaryFile() as archive:
        git(repo, "archive", "--format=tar", commit, stdout=archive)
        archive.seek(0)
        with tarfile.open(fileobj=archive) as tar:
            tar.extractall(tree, filter="data")
    return tree


def mirrored(tree, paths):
    """The tests/ folders, or the file for a module at the top, that mirror these source files."""
    found = set()
    for path in map(PurePosixPath, paths):
        parent = path.parent.relative_to("music_assistant")
        # One controller without tests doesn't stand for all controllers
        folders = [folder for folder in (parent, *parent.parents) if folder.parts and (folder == parent or len(folder.parts) > 1)]
        places = [f"tests/{folder}" for folder in folders] or [f"tests/test_{path.name}"]
        found.update(next(([place] for place in places if (tree / place).exists()), []))
    return sorted(found)


def nearby(tree, paths):
    """The scope and targets of the existing tests for these files, by the base's own scripts/ci_test_scope.py."""
    env = {key: value for key, value in os.environ.items() if key != "GITHUB_OUTPUT"}
    script = tree.resolve() / "scripts/ci_test_scope.py"
    output = subprocess.run([sys.executable, "-I", str(script)], input="\n".join(paths), cwd=tree, env=env, check=True,
                            capture_output=True, text=True, timeout=60).stdout
    answer = dict(line.split("=", 1) for line in output.splitlines())
    if answer["mode"] == "partial":
        return "provider", answer["test_paths"].split()
    targets = mirrored(tree, filter(is_source, paths)) if answer["mode"] == "full" else []
    return ("mirrored" if targets else "none"), targets


def gone_from(files, nearby_before, nearby_after):
    """The nearby tests on dev that are gone from these test files."""
    modules = tuple(path.removesuffix(".py").replace("/", ".") + end for path in files for end in (".", "::"))
    return [test for test in nearby_before if test not in nearby_after and test.startswith(modules)]


# The proof

def run_tests(repo, base, head, found, report_text, result):
    """Run the tests of a patch that is in scope, add what they show to the result, and return the problems."""
    def timed(phase, work):
        start = time.monotonic()
        done = work()
        result["seconds"][phase] = round(time.monotonic() - start)
        return done

    def tested(phase, tree, targets):
        try:
            return run(image, tree, targets)
        except Broken as error:
            raise Broken(f"{phase}: {error}") from None

    paths = [change.path for change in found]
    existing = [change for change in found if is_test(change.path) and not change.is_new]
    targets = [path for path in paths if is_test(path)]
    with tempfile.TemporaryDirectory() as folder:
        trees = {name: extract(repo, commit, Path(folder) / name) for name, commit in (("base", base), ("before", base), ("after", head))}
        for path in paths:
            if path.startswith("tests/"):
                (trees["before"] / path).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy(trees["after"] / path, trees["before"] / path)
        result["nearby_scope"], near = nearby(trees["base"], paths)
        # A test that the patch changes counts as nearby wherever it is, so it can't be skipped or deleted unseen
        near += [change.path for change in existing
                 if change.path not in near and not any(change.path.startswith(f"{target}/") for target in near)]
        image = timed("build", lambda: build(trees["base"], base))
        before = timed("before", lambda: [tested("before", trees["before"], targets) for _ in range(RUNS)])
        after = timed("after", lambda: [tested("after", trees["after"], targets) for _ in range(RUNS)])
        # A new module runs in the same process as the nearby tests and could change what they check
        for change in found:
            if change.is_new and (is_test(change.path) or change.path.endswith("_test.py")):
                (trees["after"] / change.path).unlink()
        near_before, near_after = timed("nearby", lambda: [tested(f"nearby-{name}", trees[tree], near) if near else {}
                                                           for name, tree in (("before", "base"), ("after", "after"))])
    result["nearby_passed"] = sum(state == "passed" for state, _ in near_before.values())
    if ("error", CRASHED) in near_before.values():
        raise Broken("nearby-before: a worker crashed")
    if near and not result["nearby_passed"]:
        raise Broken("nearby-before: no test passed")
    result["failed_on_dev"] = safe_failures(before[0])
    # Added lines alone don't rename or replace a test, so one that is gone then was hidden
    dropped = gone_from([change.path for change in existing if change.removed], near_before, near_after)
    names = safe_names(dropped)
    result["dropped_nearby"] = names if len(names) <= MAX_NAMES else []
    for test in dropped:
        del near_before[test]
    return verdict(before, after, near_before, near_after, report_text) + ["too-many-dropped"] * (len(names) > MAX_NAMES)


def report_of(folder):
    """The text of the issue's files, without binary ones."""
    files = (path.read_bytes() for path in sorted(folder.rglob("*")) if path.is_file())
    return "\n".join(data.decode("utf-8", "replace") for data in files if b"\0" not in data)


def prove(repo, base, head, issue, out):
    """Write out.json and return its problems."""
    out.unlink(missing_ok=True)
    base, head = (git(repo, "rev-parse", "--verify", "--end-of-options", f"{name}^{{commit}}").decode().strip() for name in (base, head))
    found = changes(repo, base, head)
    listed = [change for change in found if is_allowed(change)]
    result = {"ok": False, "problems": scope_problems(found), "base": base, "head": head,
              "files": blobs(repo, head, [change.path for change in listed]), "changed_tests": changed_tests(listed),
              "nearby_scope": "none", "nearby_passed": 0, "failed_on_dev": [], "dropped_nearby": [], "seconds": {}}
    if not result["problems"]:
        result["problems"] = run_tests(repo, base, head, found, report_of(issue), result)
    result["ok"] = not result["problems"]
    out.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    return result["problems"]


def main(argv):
    try:
        repo, base, head, issue, out = argv
        problems = prove(Path(repo), base, head, Path(issue), Path(out))
    except Exception as error:  # an uncaught one would exit 1, which means refused, and print the patch's text
        print(f"broke: {error if isinstance(error, Broken) else type(error).__name__}")
        return 2
    print("refused: " + " ".join(problems) if problems else "proven")
    return int(bool(problems))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
