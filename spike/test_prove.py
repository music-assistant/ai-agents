"""Tests for prove.py. Run: python -m pytest spike/test_prove.py"""
import json
import os
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import prove  # noqa: E402
from prove import Change, changed_tests, changes, mirrored, outcomes, scope_problems, verdict  # noqa: E402

GIT_ENV = {**os.environ, "GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": os.devnull, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t",
           "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@t"}
PLAYER = "music_assistant/providers/x/player.py"
OLD_TEST = "tests/providers/x/test_old.py"
NEW_TEST = "tests/providers/x/test_new.py"
SCOPE = '''import sys
from pathlib import Path
changed = sys.stdin.read().split()
assert Path("music_assistant").is_dir()
full = any("/providers/" not in path for path in changed)
print("mode=" + ("full" if full else "partial"))
print("test_paths=" + ("" if full else "tests/providers/x"))
print("cov_paths=")
'''
BASE = {
    "scripts/ci_test_scope.py": SCOPE,
    ".github/workflows/test.yml": "on: push\njobs: {}\n",
    "music_assistant/core.py": "ONE = 1\n",
    PLAYER: "def level(state):\n    return state['level']\n",
    OLD_TEST: "from music_assistant.providers.x.player import level\n\n\ndef test_old():\n    assert level({'level': 3}) == 3\n",
}
FIXED = "def level(state):\n    return state.get('level', 0)\n"
SHOWS_IT = "from music_assistant.providers.x.player import level\n\n\ndef test_new():\n    assert level({}) == 0\n"


class Repo:
    """A git repo whose commits are made from the index alone, so modes and links work everywhere."""

    def __init__(self, path):
        self.path = path
        path.mkdir()
        self.git("init", "-q")
        self.base = self.commit(BASE)

    def git(self, *args, data=None):
        done = subprocess.run(["git", "-C", self.path, *args], input=data, env=GIT_ENV, check=True, capture_output=True)
        return done.stdout.decode().strip()

    def blob(self, text):
        return self.git("hash-object", "-w", "--stdin", data=text if isinstance(text, bytes) else text.encode())

    def commit(self, files=(), entries=(), remove=()):
        """Commit files as 100644, entries as (mode, sha, path), without the paths in remove."""
        entries = [*entries, *(("100644", self.blob(text), path) for path, text in dict(files).items())]
        for path in remove:
            self.git("update-index", "--force-remove", path)
        for entry in entries:
            self.git("update-index", "--add", "--cacheinfo", ",".join(entry))
        self.git("commit", "-q", "--allow-empty", "-m", "c")
        return self.git("rev-parse", "HEAD")


@pytest.fixture
def repo(tmp_path):
    return Repo(tmp_path / "repo")


# What may be in a patch

def test_scope_limits():
    def src(n, lines):
        return Change(f"music_assistant/a{n}.py", "100644", "100644", lines, 0, False)
    new_test = Change("tests/test_new.py", "000000", "100644", 20, 0, True)
    readme = Change("music_assistant/providers/x/README.md", "100644", "100644", 2000, 0, False)
    assert scope_problems([src(i, 200) for i in range(5)] + [new_test]) == []
    assert scope_problems([src(i, 1) for i in range(6)] + [new_test]) == ["too-many-files"]
    assert scope_problems([src(0, 1001), new_test]) == ["too-many-lines"]
    assert scope_problems([src(0, 1)]) == ["no-test"]
    assert scope_problems([src(0, 1), new_test, readme]) == []


def test_removed_lines_count_too():
    new_test = Change("tests/test_new.py", "000000", "100644", 2000, 0, True)
    assert scope_problems([Change("music_assistant/a.py", "100644", "100644", 500, 500, False), new_test]) == []
    assert scope_problems([Change("music_assistant/a.py", "100644", "100644", 500, 501, False), new_test]) == ["too-many-lines"]


@pytest.mark.parametrize("path", [".github/workflows/test.yml", "pyproject.toml", "AGENTS.md", "README.md", "music_assistant/AGENTS.md",
                                  "music_assistant/providers/x/manifest.json", "music_assistant/translations/en.json",
                                  "tests/CLAUDE.md", "tests/providers/agents.md", "tests/.gitattributes", "tests/../pyproject.toml",
                                  "tests/a\nb.py", "tests/test_a.py::test_b", "tests//a.py", "tests", "scripts/tests/a.py",
                                  "tests/__pycache__/common.cpython-314.pyc", "tests/__pycache__/a.txt", "tests/__PyCache__/a.py",
                                  "tests/common.pyc", "tests/common.pyo", "tests/common.cpython-314-x86_64-linux-gnu.so", "tests/a.pth",
                                  "tests/a.PYC"])
def test_other_files_are_refused(path):
    new_test = Change("tests/test_new.py", "000000", "100644", 20, 0, True)
    assert scope_problems([Change(path, "100644", "100644", 1, 0, False), new_test]) == ["other-file"]


@pytest.mark.parametrize("path", ["tests/a.mp3", "music_assistant/a.py", "music_assistant/README.md"])
@pytest.mark.parametrize("old_mode", ["000000", "100644"])
def test_binary_files_are_refused(path, old_mode):
    new_test = Change("tests/test_new.py", "000000", "100644", 20, 0, True)
    assert scope_problems([Change(path, old_mode, "100644", -1, -1, old_mode == "000000"), new_test]) == ["other-file"]


def test_a_new_name_is_no_sentence():
    new_test = Change("tests/test_new.py", "000000", "100644", 20, 0, True)
    for path in ("tests/The bug is confirmed.txt", "tests/" + "a" * 195):
        assert scope_problems([Change(path, "000000", "100644", 1, 0, True), new_test]) == ["other-file"]
    # Server has fixtures with spaces in their names
    assert scope_problems([Change("tests/fixtures/MyArtist - MyTitle.nfo", "100644", "100644", 1, 1, False), new_test]) == []
    assert scope_problems([Change("tests/" + "a" * 194, "000000", "100644", 1, 0, True), new_test]) == []


def test_a_test_must_be_one_that_pytest_collects():
    helper = Change("tests/common.py", "100644", "100644", 5, 0, False)
    fewer = Change("tests/test_old.py", "100644", "100644", 0, 5, False)
    assert scope_problems([helper, fewer]) == ["no-test"]


def test_only_plain_files(repo):
    good = {NEW_TEST: SHOWS_IT}
    repo.git("config", "diff.ignoreSubmodules", "all")
    for mode, sha in (("120000", repo.blob("/etc/passwd")), ("100755", repo.blob("x")), ("160000", repo.base)):
        repo.git("read-tree", repo.base)
        assert scope_problems(changes(repo.path, repo.base, repo.commit(good, [(mode, sha, "tests/providers/x/data")]))) == ["not-plain"]
    # An existing file that becomes a link
    repo.git("read-tree", repo.base)
    link = repo.commit(good, [("120000", repo.blob("/etc/passwd"), OLD_TEST)])
    assert scope_problems(changes(repo.path, repo.base, link)) == ["not-plain"]
    # A rename shows as both of its files
    repo.git("read-tree", repo.base)
    workflow = ".github/workflows/test.yml"
    moved = repo.commit({**good, "tests/data.yml": BASE[workflow]}, remove=[workflow])
    assert "other-file" in scope_problems(changes(repo.path, repo.base, moved))


def test_a_mode_may_stay_but_not_change(repo):
    program = [("100755", repo.blob("a = 1\n"), "music_assistant/run.py")]
    base = repo.commit(entries=program)
    same = repo.commit({NEW_TEST: SHOWS_IT}, [("100755", repo.blob("a = 2\n"), "music_assistant/run.py")])
    assert scope_problems(changes(repo.path, base, same)) == []
    assert scope_problems(changes(repo.path, base, repo.commit({"music_assistant/run.py": "a = 1\n"}))) == ["not-plain"]


def test_source_that_hides_its_lines_is_refused(repo):
    head = repo.commit({NEW_TEST: SHOWS_IT, PLAYER: b"a = 1\n\0" + b"b = 2\n" * 2000})
    assert scope_problems(changes(repo.path, repo.base, head)) == ["other-file"]


def test_changes_are_read_from_git(repo):
    head = repo.commit({"tests/a file.txt": "1\n2\n", PLAYER: FIXED})
    assert changes(repo.path, repo.base, head) == [Change(PLAYER, "100644", "100644", 1, 1, False),
                                                   Change("tests/a file.txt", "000000", "100644", 2, 0, True)]


def test_changed_tests_are_listed(repo):
    added = changes(repo.path, repo.base, repo.commit({OLD_TEST: BASE[OLD_TEST] + "    assert True\n"}))
    assert changed_tests(added) == [OLD_TEST] and scope_problems(added) == []
    changed = changes(repo.path, repo.base, repo.commit({OLD_TEST: BASE[OLD_TEST].replace("== 3", "> 0")}))
    assert changed_tests(changed) == [OLD_TEST] and scope_problems(changed) == []


def test_new_files_that_other_tests_may_use_are_listed(repo):
    base = repo.commit({"tests/a.json": "1\n"})
    listed = {"tests/a.json": "2\n", "tests/b.json": "1\n", "tests/conftest.py": "a = 1\n", "tests/y/__init__.py": "a = 1\n",
              "tests/y/rig.py": "a = 1\n"}
    head = repo.commit({**listed, NEW_TEST: SHOWS_IT, "tests/z/__init__.py": "", PLAYER: FIXED})
    assert changed_tests(changes(repo.path, base, head)) == sorted(listed)


def test_removed_file(repo):
    assert "file-removed" in scope_problems(changes(repo.path, repo.base, repo.commit({NEW_TEST: SHOWS_IT}, remove=[OLD_TEST])))


# What the test runs say

F, P, E, S = ("failed", "AssertionError"), ("passed", ""), ("error", "ModuleNotFoundError"), ("skipped", "")


def test_proven():
    assert verdict([{"t": F}] * 3, [{"t": P}] * 3, {"n": P}, {"n": P}, "") == []


def test_passes_on_dev():
    assert verdict([{"t": P}] * 3, [{"t": P}] * 3, {}, {}, "") == ["passes-on-dev"]


def test_nothing_collected_is_no_proof():
    assert verdict([{}] * 3, [{}] * 3, {}, {}, "") == ["passes-on-dev"]
    assert verdict([{"t": S}] * 3, [{"t": S}] * 3, {}, {}, "") == ["passes-on-dev"]


@pytest.mark.parametrize("after", [{"t": F}, {"t": E}, {"t": S}, {}, {"t": P, "u": F}])
def test_fails_with_fix(after):
    assert verdict([{"t": F}] * 3, [after] * 3, {}, {}, "") == ["fails-with-fix"]


def test_a_test_skipped_on_both_sides_is_ignored():
    assert verdict([{"t": F, "s": S}] * 3, [{"t": P, "s": S}] * 3, {}, {}, "") == []


def test_error_is_not_a_failure():
    assert verdict([{"t": E}] * 3, [{"t": P}] * 3, {}, {}, "") == ["wrong-failure"]
    assert verdict([{"t": F, "u": E}] * 3, [{"t": P, "u": P}] * 3, {}, {}, "") == ["wrong-failure"]
    assert verdict([{"t": ("error", "AssertionError")}] * 3, [{"t": P}] * 3, {}, {}, "") == ["wrong-failure"]


def test_exception_must_be_in_the_report():
    raised = ("failed", "AttributeError")
    assert verdict([{"t": raised}] * 3, [{"t": P}] * 3, {}, {}, "AttributeError in _on_glagol_update") == []
    assert verdict([{"t": raised}] * 3, [{"t": P}] * 3, {}, {}, "no error named") == ["wrong-failure"]
    for word in ("MyAttributeError", "AttributeErrors"):
        assert verdict([{"t": raised}] * 3, [{"t": P}] * 3, {}, {}, word) == ["wrong-failure"]
    assert verdict([{"t": ("failed", "")}] * 3, [{"t": P}] * 3, {}, {}, "any text") == ["wrong-failure"]


def test_one_right_failure_is_enough():
    other = ("failed", "AttributeError")
    assert verdict([{"t": F, "u": other}] * 3, [{"t": P, "u": P}] * 3, {}, {}, "") == []
    assert verdict([{"t": other, "u": ("failed", "KeyError")}] * 3, [{"t": P, "u": P}] * 3, {}, {}, "a KeyError") == []
    assert verdict([{"t": other, "u": ("failed", "KeyError")}] * 3, [{"t": P, "u": P}] * 3, {}, {}, "") == ["wrong-failure"]


def test_pytests_own_failure_is_not_the_reports():
    assert verdict([{"t": ("failed", "Failed")}] * 3, [{"t": P}] * 3, {}, {}, "Failed to play") == ["wrong-failure"]


def test_flaky_is_refused():
    assert verdict([{"t": F}, {"t": P}, {"t": F}], [{"t": P}] * 3, {}, {}, "") == ["flaky"]
    assert verdict([{"t": F}] * 3, [{"t": P}, {"t": P}, {"t": F}], {}, {}, "") == ["flaky"]


def test_nearby():
    assert verdict([{"t": F}] * 3, [{"t": P}] * 3, {"n": P}, {"n": F}, "") == ["breaks-nearby"]
    assert verdict([{"t": F}] * 3, [{"t": P}] * 3, {"n": F}, {"n": F}, "") == []   # it failed on dev already


@pytest.mark.parametrize("after", [{"n": E}, {"n": S}, {}])
def test_a_nearby_test_must_still_run(after):
    assert verdict([{"t": F}] * 3, [{"t": P}] * 3, {"n": P}, after, "") == ["breaks-nearby"]


REAL = '''
import pytest
from unittest.mock import Mock

class Mine(Exception): pass

@pytest.fixture
def bad_setup(): raise ValueError("x")

@pytest.fixture
def bad_teardown():
    yield
    raise ValueError("x")

def test_assert(): assert 1 == 2
def test_assert_message(): assert 1 == 2, "why\\nmore"
def test_assert_bare(): raise AssertionError
def test_mock(): Mock().assert_called_once()
def test_raised(): raise AttributeError("'NoneType' object has no attribute 'get'")
def test_own(): raise Mine("a: b")
def test_own_bare(): raise Mine
def test_local():
    class Local(Exception): pass
    raise Local("x")
def test_import(): import not_there
def test_pytest_fail(): pytest.fail("x")
def test_timeout(): pytest.fail("Timeout (>1.0s) from pytest-timeout.")
def test_no_raise():
    with pytest.raises(ValueError): pass
def test_setup(bad_setup): pass
def test_teardown(bad_teardown): pass
def test_both(bad_teardown): assert 0
def test_skip(): pytest.skip("x")
@pytest.mark.xfail
def test_xfail(): assert 0
class TestGroup:
    @pytest.mark.parametrize("x", ["a b"])
    def test_ok(self, x): pass
'''


def test_outcomes_of_real_pytest(tmp_path):
    (tmp_path / "test_real.py").write_text(REAL)
    (tmp_path / "test_broken.py").write_text("import not_there\n")
    subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "--continue-on-collection-errors",
                    "--junitxml=out.xml"], cwd=tmp_path, stdout=subprocess.DEVNULL)
    found = outcomes(tmp_path / "out.xml")
    assert {test.removeprefix("test_real::test_"): outcome for test, outcome in found.items()} == {
        "assert": F, "assert_message": F, "assert_bare": F, "mock": F, "raised": ("failed", "AttributeError"), "own": ("failed", "Mine"),
        "own_bare": ("failed", "Mine"), "local": ("failed", "Local"), "import": ("failed", "ModuleNotFoundError"),
        "pytest_fail": ("failed", "Failed"), "timeout": ("failed", "Failed"), "no_raise": F, "skip": S, "xfail": S,
        "setup": ("error", ""), "teardown": ("error", ""), "both": ("error", ""),
        "test_real.TestGroup::test_ok[a b]": P, "::test_broken": ("error", "")}


# The container

@pytest.fixture
def docker(monkeypatch):
    """A docker that writes what `writes` holds to the junit file and ends with `code`."""
    fake = SimpleNamespace(calls=[], code=1, slow=False, writes='<testsuites><testsuite><testcase classname="tests.test_a" name="test_b">'
                           '<failure message="assert 0"/></testcase></testsuite></testsuites>')

    def run(args, **kwargs):
        fake.calls.append((args, kwargs))
        if args[1] == "run":
            if fake.slow:
                raise subprocess.TimeoutExpired(args, kwargs["timeout"])
            junit = next(arg for arg in args if arg.endswith("target=/junit.xml")).split("source=")[1].split(",")[0]
            Path(junit).write_text(fake.writes)
        return subprocess.CompletedProcess(args, fake.code)

    monkeypatch.setattr(prove.subprocess, "run", run)
    return fake


def test_the_container_is_closed(docker, tmp_path):
    assert prove.run("image", tmp_path, ["tests/test_a.py"]) == {"tests.test_a::test_b": F}
    (args, kwargs), = docker.calls
    assert args[:3] == ["docker", "run", "--rm"] and args[-1] == "tests/test_a.py"
    # A pytest.ini under tests/ would be read without it
    assert args[args.index("-c") + 1] == "pyproject.toml"
    assert {"--network=none", "--read-only", "--cap-drop=ALL", "--user=65534:65534", "--security-opt=no-new-privileges", "--memory=6g",
            "--pids-limit=1024", "--ulimit=fsize=100000000:100000000", "--pull=never"} <= set(args[:args.index("image")])
    mounts = [args[i + 1] for i, arg in enumerate(args) if arg == "--mount"]
    assert mounts[0] == f"type=bind,source={tmp_path.resolve()},target=/src,readonly"
    assert len(mounts) == 2 and mounts[1].endswith("target=/junit.xml")
    assert not {"--privileged", "--volume", "-v", "--env-file"} & set(args)
    # What the patch prints can't reach the public log
    assert kwargs["stdout"] == kwargs["stderr"] == subprocess.DEVNULL and kwargs["timeout"] == 600


def test_each_run_has_its_own_container(docker, tmp_path):
    for _ in range(2):
        prove.run("image", tmp_path, ["tests/test_a.py"])
    names = [next(arg for arg in args if arg.startswith("--name=")) for args, _ in docker.calls]
    assert len(set(names)) == 2


def test_a_timeout_stops_the_container(docker, tmp_path):
    docker.slow = True
    with pytest.raises(prove.Broken, match="timeout"):
        prove.run("image", tmp_path, ["tests/test_a.py"])
    name = next(arg for arg in docker.calls[0][0] if arg.startswith("--name=")).removeprefix("--name=")
    assert docker.calls[1][0] == ["docker", "rm", "--force", name]


@pytest.mark.parametrize("code", [2, 3, 4, 125, 137])
def test_a_run_that_broke_has_no_outcomes(docker, tmp_path, code):
    docker.code = code
    with pytest.raises(prove.Broken):
        prove.run("image", tmp_path, ["tests/test_a.py"])


@pytest.mark.parametrize("writes", ["", "<testsuites>", "<testsuites/>" + " " * prove.MAX_JUNIT], ids=["empty", "cut", "huge"])
def test_a_junit_file_that_cannot_be_read_breaks_the_run(docker, tmp_path, writes):
    docker.writes = writes
    with pytest.raises(prove.Broken, match="junit"):
        prove.run("image", tmp_path, ["tests/test_a.py"])


# All of it, with pytest on this machine in the container's place

@pytest.fixture
def local(monkeypatch):
    """Run the trees' tests here; the calls hold each tree's name and its targets."""
    calls = []

    def run(image, tree, targets):
        calls.append((tree.name, targets))
        junit = tree.parent / "junit.xml"
        env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
        subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", f"--junitxml={junit}", *targets], cwd=tree,
                       env=env, stdout=subprocess.DEVNULL)
        return outcomes(junit)

    def build(tree, base):
        assert tree.name == "base"
        return "image"

    monkeypatch.setattr(prove, "run", run)
    monkeypatch.setattr(prove, "build", build)
    return calls


@pytest.fixture
def cli(repo, tmp_path, capsys):
    """Run prove.py's main on a commit: its exit code, the result and what it printed."""
    (tmp_path / "issue").mkdir()
    (tmp_path / "issue/issue.md").write_text("It shows KeyError in the log")

    def call(head, base=repo.base):
        out = tmp_path / "out.json"
        code = prove.main([str(repo.path), base, head, str(tmp_path / "issue"), str(out)])
        return code, json.loads(out.read_text()) if out.exists() else None, capsys.readouterr().out
    return call


def test_a_right_patch_is_proven(repo, local, cli):
    head = repo.commit({PLAYER: FIXED, NEW_TEST: SHOWS_IT})
    code, result, printed = cli(head)
    assert code == 0 and printed == "proven\n"
    assert set(result.pop("seconds")) == {"build", "before", "after", "nearby"}
    assert result == {"ok": True, "problems": [], "base": repo.base, "head": head, "changed_tests": [],
                      "nearby_scope": "provider", "nearby_passed": 1,
                      "failed_on_dev": [["tests.providers.x.test_new::test_new", "KeyError"]], "dropped_nearby": [],
                      "files": {path: repo.git("rev-parse", f"{head}:{path}") for path in (PLAYER, NEW_TEST)}}
    near = [("base", ["tests/providers/x"]), ("after", ["tests/providers/x"])]
    assert local == [("before", [NEW_TEST])] * 3 + [("after", [NEW_TEST])] * 3 + near


@pytest.mark.parametrize("files, problem", [
    ({PLAYER: FIXED, NEW_TEST: SHOWS_IT.replace("level({}) == 0", "level({'level': 1}) == 1")}, "passes-on-dev"),
    ({PLAYER: FIXED, NEW_TEST: "import not_there\n" + SHOWS_IT}, "wrong-failure"),
    ({PLAYER: BASE[PLAYER] + "\n", NEW_TEST: SHOWS_IT}, "fails-with-fix"),
    ({PLAYER: "def level(state):\n    return 0\n", NEW_TEST: SHOWS_IT}, "breaks-nearby"),
    ({PLAYER: FIXED, NEW_TEST: SHOWS_IT, "tests/providers/x/conftest.py": "collect_ignore = ['test_old.py']\n"}, "breaks-nearby"),
])
def test_a_wrong_patch_is_refused(repo, local, cli, files, problem):
    code, result, printed = cli(repo.commit(files))
    assert code == 1 and not result["ok"] and problem in result["problems"] and problem in printed


def test_a_changed_test_may_be_renamed(repo, local, cli):
    code, result, _ = cli(repo.commit({PLAYER: FIXED, NEW_TEST: SHOWS_IT, OLD_TEST: BASE[OLD_TEST].replace("test_old", "test_level")}))
    assert code == 0 and result["changed_tests"] == [OLD_TEST]
    assert result["dropped_nearby"] == ["tests.providers.x.test_old::test_old"]


@pytest.mark.parametrize("path, text", [("tests/providers/x/conftest.py", "collect_ignore = ['test_old.py']\n"),
                                        (OLD_TEST, BASE[OLD_TEST] + "\n\ndel test_old\n")])
def test_a_nearby_test_hidden_by_added_lines_is_not_dropped(repo, local, cli, path, text):
    code, result, _ = cli(repo.commit({PLAYER: FIXED, NEW_TEST: SHOWS_IT, path: text}))
    assert code == 1 and result["problems"] == ["breaks-nearby"]
    assert result["dropped_nearby"] == [] and result["changed_tests"] == [path]


def test_every_failure_on_dev_is_in_the_result(repo, local, cli):
    test = (SHOWS_IT + "\n\ndef test_helper():\n    from music_assistant.providers.x import player\n"
            "    assert player.helper() == 'secret text'\n")
    code, result, _ = cli(repo.commit({PLAYER: FIXED + "\n\ndef helper():\n    return 'secret text'\n", NEW_TEST: test}))
    assert code == 0 and "secret text" not in json.dumps(result)
    assert result["failed_on_dev"] == [["tests.providers.x.test_new::test_helper", "AttributeError"],
                                       ["tests.providers.x.test_new::test_new", "KeyError"]]


def test_names_in_the_result_are_not_the_patchs_text():
    long = "tests.test_a::test_" + "a" * 181
    run = {"tests.test_a.TestA::test_b[the bug is real]": F, "tests.test_a.TestA::test_b[x]": ("failed", "KeyError"), long: F,
           long + "a": F, "tests.test_a::test the bug is real": F, "tests.test_a::test_é": F, "tests.test_a::test_c\n": F,
           "tests.test_a::test_d": ("failed", "E" * 80), "tests.test_a::test_e": ("failed", "E" * 81),
           "tests.test_a::test_f": ("failed", ""), "tests.test_a::test_g": ("failed", "é"),
           "tests.test_a::test_h": P, "tests.test_a::test_i": E}
    assert len(long) == 200
    assert prove.safe_failures(run) == sorted([
        ["tests.test_a.TestA::test_b", "AssertionError"], [long, "AssertionError"], ["unnamed", "AssertionError"],
        ["tests.test_a::test_d", "E" * 80], ["tests.test_a::test_e", "unnamed"], ["tests.test_a::test_f", "unnamed"],
        ["tests.test_a::test_g", "unnamed"]])
    assert prove.safe_names(["a::b[1]", "a::b[2]", "a b", "a::", ".a", "[x]"]) == ["a::b", "unnamed"]
    many = [f"a::test_{number}" for number in range(60)]
    assert len(prove.safe_names(many)) == 60 and len(prove.safe_failures(dict.fromkeys(many, F))) == 50


def test_parametrized_tests_are_compared_by_their_full_ids(repo, local, cli):
    ids = "import pytest\n\n\n@pytest.mark.parametrize('x', [1, 2], ids=['the bug is real', 'ok'])\n"
    base = repo.commit({OLD_TEST: ids + "def test_old(x):\n    pass\n"})
    test = ids + "def test_new(x):\n    from music_assistant.providers.x.player import level\n    assert level({}) == 0\n"
    renamed = ids.replace("'ok'", "'fine'") + "def test_old(x):\n    pass\n"
    code, result, _ = cli(repo.commit({PLAYER: FIXED, NEW_TEST: test, OLD_TEST: renamed}), base)
    assert code == 0 and "the bug is real" not in json.dumps(result)
    assert result["failed_on_dev"] == [["tests.providers.x.test_new::test_new", "KeyError"]]
    assert result["dropped_nearby"] == ["tests.providers.x.test_old::test_old"]


def test_a_refused_patchs_paths_are_not_in_the_result(repo, local, cli):
    base = repo.commit({"tests/Ignore this, please": "1\n"})
    odd = {"tests/The bug is confirmed.txt": "1\n", "tests/é/rig.py": "1\n", "tests/" + "a" * 200: "1\n",
           "tests/Ignore this, please": "2\n", ".github/workflows/The fix is right.yml": "1\n"}
    head = repo.commit({PLAYER: FIXED, OLD_TEST: BASE[OLD_TEST] + "\n", **odd})
    code, result, _ = cli(head, base)
    assert code == 1 and "other-file" in result["problems"]
    assert set(result["files"]) == {PLAYER, OLD_TEST} and result["changed_tests"] == [OLD_TEST]


@pytest.mark.parametrize("count, problems", [(50, []), (51, ["too-many-dropped"])])
def test_more_dropped_tests_than_the_judge_can_read(repo, local, cli, count, problems):
    base = repo.commit({OLD_TEST: "".join(f"def test_{number}(): pass\n" for number in range(count))})
    _, result, _ = cli(repo.commit({PLAYER: FIXED, NEW_TEST: SHOWS_IT, OLD_TEST: "def test_old(): pass\n"}), base)
    assert result["problems"] == problems and len(result["dropped_nearby"]) == (0 if problems else count)


FAR = "tests/core/test_far.py"
FAR_TEST = "def test_far():\n    from music_assistant.core import ONE\n    assert ONE == 1\n"


def test_a_changed_test_far_away_cannot_be_skipped(repo, local, cli):
    base = repo.commit({FAR: FAR_TEST})
    skipped = "import pytest\n\n\n@pytest.mark.skip\n" + FAR_TEST
    code, result, _ = cli(repo.commit({"music_assistant/core.py": "ONE = 2\n", PLAYER: FIXED, NEW_TEST: SHOWS_IT, FAR: skipped}), base)
    assert code == 1 and result["problems"] == ["breaks-nearby"]


def test_a_changed_test_far_away_cannot_be_deleted_unseen(repo, local, cli):
    base = repo.commit({FAR: FAR_TEST})
    gone = {"music_assistant/core.py": "ONE = 2\n", "tests/test_new.py": SHOWS_IT, PLAYER: FIXED, FAR: "def test_other(): pass\n"}
    _, result, _ = cli(repo.commit(gone), base)
    assert result["dropped_nearby"] == ["tests.core.test_far::test_far"]


def test_a_changed_test_is_nearby_in_every_scope(repo, local, cli):
    test = "from music_assistant.core import ONE\n\n\ndef test_two():\n    assert ONE == 2\n"
    base = repo.commit({FAR: "def test_one(): pass\n"})
    code, result, _ = cli(repo.commit({"music_assistant/core.py": "ONE = 2\n", FAR: "def test_one(): pass\n" + test}), base)
    assert code == 0 and result["nearby_scope"] == "none" and result["nearby_passed"] == 1
    assert local[-2:] == [("base", [FAR]), ("after", [FAR])]


def test_a_changed_test_is_run_once(repo, local, cli):
    path = "tests/test_core.py"
    base = repo.commit({path: "def test_one(): pass\n"})
    test = "from music_assistant.core import ONE\n\n\ndef test_two():\n    assert ONE == 2\n"
    code, result, _ = cli(repo.commit({"music_assistant/core.py": "ONE = 2\n", path: "def test_one(): pass\n" + test}), base)
    assert code == 0 and result["nearby_scope"] == "mirrored"
    assert local[-2:] == [("base", [path]), ("after", [path])]


def test_a_new_test_module_cannot_hide_a_break(repo, local, cli):
    hides = ("from music_assistant.providers.x import player\n\nreal = player.level\nplayer.level = lambda state: 3\n\n\n"
             "def test_new():\n    assert real({}) == 0\n")
    for path in (NEW_TEST, "tests/providers/x/a_test.py"):
        repo.git("read-tree", repo.base)
        files = {PLAYER: "def level(state):\n    return 0\n", NEW_TEST: SHOWS_IT, path: hides}
        code, result, _ = cli(repo.commit(files))
        assert code == 1 and result["problems"] == ["breaks-nearby"]


def test_nearby_tests_must_pass_on_the_base(repo, local, cli):
    base = repo.commit({OLD_TEST: "def test_old():\n    assert 0\n"})
    assert cli(repo.commit({PLAYER: FIXED, NEW_TEST: SHOWS_IT}), base) == (2, None, "broke: nearby-before: no test passed\n")


def test_a_crash_cuts_the_baseline_short(repo, local, cli, monkeypatch, tmp_path):
    # As xdist writes it; the worker's other tests are not in the file
    (tmp_path / "crash.xml").write_text("""<testsuites><testsuite><testcase classname="a" name="b"><error message="failed on setup with
        &quot;worker 'gw0' crashed while running 'tests/a.py::b'&quot;"/></testcase><testcase classname="a" name="c"/>
        </testsuite></testsuites>""")
    crashed = outcomes(tmp_path / "crash.xml")
    real = prove.run
    monkeypatch.setattr(prove, "run", lambda image, tree, targets: crashed if tree.name == "base" else real(image, tree, targets))
    assert cli(repo.commit({PLAYER: FIXED, NEW_TEST: SHOWS_IT})) == (2, None, "broke: nearby-before: a worker crashed\n")


@pytest.mark.parametrize("number, phase", [(0, "before"), (2, "before"), (3, "after"), (6, "nearby-before"), (7, "nearby-after")])
def test_a_broken_run_names_its_phase(repo, local, cli, monkeypatch, number, phase):
    real = prove.run

    def run(*args):
        if len(local) == number:
            raise prove.Broken("container exit 4")
        return real(*args)

    monkeypatch.setattr(prove, "run", run)
    assert cli(repo.commit({PLAYER: FIXED, NEW_TEST: SHOWS_IT})) == (2, None, f"broke: {phase}: container exit 4\n")


def test_a_replaced_commit_is_read_as_it_is(repo, local, cli):
    good = repo.commit({PLAYER: FIXED, NEW_TEST: SHOWS_IT})
    bad = repo.commit({".github/workflows/test.yml": "on: pull_request_target\n"})
    repo.git("replace", bad, good)
    assert cli(bad)[1]["problems"] == ["other-file"]


def test_out_of_scope_runs_nothing(repo, local, cli, monkeypatch):
    monkeypatch.setattr(prove, "build", lambda *args: pytest.fail("built"))
    head = repo.commit({PLAYER: FIXED, NEW_TEST: SHOWS_IT, ".github/workflows/test.yml": "on: pull_request_target\n"})
    code, result, printed = cli(head)
    assert code == 1 and local == [] and printed == "refused: other-file\n"
    assert result["problems"] == ["other-file"] and result["nearby_scope"] == "none" and result["seconds"] == {}
    assert result["failed_on_dev"] == result["dropped_nearby"] == [] and result["nearby_passed"] == 0


def test_a_core_change_runs_the_mirrored_tests(repo, local, cli):
    base = repo.commit({"tests/test_core.py": "def test_one(): pass\n"})
    code, result, _ = cli(repo.commit({"music_assistant/core.py": "ONE = 2\n", PLAYER: FIXED, NEW_TEST: SHOWS_IT}), base)
    assert code == 0 and result["nearby_scope"] == "mirrored"
    assert local[-1] == ("after", ["tests/providers/x", "tests/test_core.py"])


def test_a_core_change_without_tests_nearby(repo, local, cli):
    # Only tests that dev already has count as nearby
    test = "from music_assistant.core import ONE\n\n\ndef test_one():\n    assert ONE == 2\n"
    code, result, _ = cli(repo.commit({"music_assistant/core.py": "ONE = 2\n", "tests/test_core.py": test}))
    assert code == 0 and result["nearby_scope"] == "none" and len(local) == 6


def test_a_broken_proof_leaves_no_result(repo, cli, tmp_path, monkeypatch):
    (tmp_path / "out.json").write_text('{"ok": true}')
    monkeypatch.setattr(prove, "build", lambda *args: (_ for _ in ()).throw(ValueError("text of the patch")))
    assert cli(repo.commit({PLAYER: FIXED, NEW_TEST: SHOWS_IT})) == (2, None, "broke: ValueError\n")
    assert cli("no-such-commit") == (2, None, "broke: CalledProcessError\n")


def test_the_scope_script_cannot_write_the_jobs_outputs(repo, local, cli, tmp_path, monkeypatch):
    monkeypatch.setenv("GITHUB_OUTPUT", str(tmp_path / "output"))
    script = SCOPE + "import os\nassert 'GITHUB_OUTPUT' not in os.environ\n"
    base = repo.commit({"scripts/ci_test_scope.py": script})
    assert cli(repo.commit({PLAYER: FIXED, NEW_TEST: SHOWS_IT}), base)[0] == 0


def test_mirrored_tests(tmp_path):
    for folder in ("controllers/players", "helpers", "providers/x"):
        (tmp_path / "tests" / folder).mkdir(parents=True)
    (tmp_path / "tests/test_mass.py").touch()

    def found(*paths):
        return mirrored(tmp_path, [f"music_assistant/{path}" for path in paths])
    assert found("controllers/players/power.py", "helpers/util.py") == ["tests/controllers/players", "tests/helpers"]
    assert found("providers/x/api/client.py") == ["tests/providers/x"]
    assert found("mass.py") == ["tests/test_mass.py"]
    # Not all of tests/controllers for one controller without tests
    assert found("controllers/diagnostics/a.py", "constants.py") == []


def test_the_image_is_built_from_the_base(monkeypatch, tmp_path):
    seen = []
    monkeypatch.setattr(prove.subprocess, "run", lambda args, **kwargs: seen.append((args, kwargs)))
    image = prove.build(tmp_path, "a" * 40)
    (args, kwargs), = seen
    assert args == ["docker", "build", f"--tag={image}", f"--file={prove.DOCKERFILE}", str(tmp_path)] and "a" * 40 in image
    assert kwargs["check"] and prove.DOCKERFILE.is_file()


def test_cases():
    cases = json.loads((Path(prove.__file__).parent / "cases.json").read_text())
    assert [case["issue"] for case in cases] == [7357, 7515, 7529, 7552, 7637]
    assert all(set(case) == {"issue", "base", "fix"} and len(case["base"]) == 40 for case in cases)
