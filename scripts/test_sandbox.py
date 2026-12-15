"""Tests for the sandbox: sandbox_run.py, sandbox_check.py, sandbox_after.sh, wipe.sh and .github/actions/sandbox.
What only Linux can do is skipped elsewhere. Run: python -m pytest scripts/test_sandbox.py"""

import contextlib
import hashlib
import http.server
import json
import os
import re
import shutil
import subprocess
import sys
import textwrap
import threading
import time
import uuid
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import sandbox_check  # noqa: E402
import sandbox_run  # noqa: E402

linux = pytest.mark.skipif(sys.platform != "linux", reason="needs Linux")
KINDS = {"pat", "other", "copilot", "jwt", "hex", "reversed", "base640", "base641", "base642"}
SAMPLES = sandbox_check.token_samples()
PAT = SAMPLES["pat"].decode()
ACTION = HERE.parent / ".github/actions/sandbox/action.yml"


# ---- token shapes ----

def test_there_is_a_sample_of_every_kind():
    assert set(SAMPLES) == set(sandbox_check.TOKENS) == KINDS


@pytest.mark.parametrize("kind", sorted(KINDS))
def test_every_kind_of_token_is_seen(kind):
    for _ in range(20):
        assert kind in sandbox_check.token_shapes(b"text " + sandbox_check.token_samples()[kind] + b" text")


@pytest.mark.parametrize("text", [
    b"", b"a text without one", b"github_pat_" + b"a" * 20, b"ghu_" + b"a" * 36, b"tid=x", b"eyJ" + b"a" * 40,
    b"def gh_login(gho_name):", b"x" + SAMPLES["other"]], ids=range(8))
def test_what_is_no_token_isnt_seen(text):
    assert sandbox_check.token_shapes(text) == set()


# ---- removing them before there is a token ----

@pytest.fixture
def box(tmp_path):
    (tmp_path / "repo/tests").mkdir(parents=True)
    (tmp_path / "repo/a.py").write_text("clean")
    (tmp_path / "conversation.md").write_text("clean")
    return tmp_path


@linux
@pytest.mark.parametrize("code", ["repo", "frontend"])
def test_a_token_shaped_file_is_removed_before_the_model_reads(box, code):
    (box / code).mkdir(exist_ok=True)
    (box / code / "b.py").write_text(PAT)
    assert [p.name for p in sandbox_check.remove_token_shaped(box)] == ["b.py"]
    assert (box / "repo/a.py").exists() and not (box / code / "b.py").exists()


@linux
def test_nothing_is_removed_when_there_is_none(box):
    assert sandbox_check.remove_token_shaped(box) == []


@linux
def test_three_may_be_removed(box):
    for n in range(3):
        (box / f"repo/tests/{n}.py").write_text(PAT)
    assert len(sandbox_check.remove_token_shaped(box)) == 3


@linux
def test_four_are_refused(box):
    for n in range(4):
        (box / f"repo/tests/{n}.py").write_text(PAT)
    with pytest.raises(sandbox_check.RemovalRefused, match="^token-shapes$"):
        sandbox_check.remove_token_shaped(box)


@linux
@pytest.mark.parametrize("name", ["conversation.md", "pr.diff", "repository/a.py", "repo-standards.md"])
def test_one_outside_the_repository_is_refused(box, name):
    (box / name).parent.mkdir(exist_ok=True)
    (box / name).write_text(PAT)
    with pytest.raises(sandbox_check.RemovalRefused, match="^token-shapes$"):
        sandbox_check.remove_token_shaped(box)


@linux
def test_a_file_that_cant_be_read_is_refused(box):
    if os.geteuid() == 0:
        pytest.skip("root reads everything")
    (box / "repo/a.py").chmod(0)
    with pytest.raises(sandbox_check.RemovalRefused, match="^unreadable$"):
        sandbox_check.remove_token_shaped(box)


@linux
def test_a_folder_that_isnt_there_is_refused(box):
    with pytest.raises(sandbox_check.RemovalRefused, match="^unreadable$"):
        sandbox_check.remove_token_shaped(box / "nowhere")


@linux
@pytest.mark.parametrize("make", [
    lambda box, away: (box / "repo/link").symlink_to(away / "file"),
    lambda box, away: (box / "repo/link").symlink_to(box / "repo/a.py"),
    lambda box, away: (box / "repo/tests/link").symlink_to(away),
    lambda box, away: (box / "repo/link").symlink_to(away / "nowhere"),
    lambda box, away: (box / "link").symlink_to(away),
    lambda box, away: (box / "link.md").symlink_to(away / "file"),
    lambda box, away: os.mkfifo(box / "repo/pipe"),
    lambda box, away: os.mkfifo(box / "pipe")],
    ids=["file", "file inside", "folder", "dangling", "folder beside repo", "file beside repo", "pipe", "pipe beside repo"])
def test_what_isnt_a_plain_file_or_folder_is_refused(box, tmp_path_factory, make):
    away = tmp_path_factory.mktemp("away")
    (away / "file").write_text(PAT)
    make(box, away)
    (box / "repo/b.py").write_text(PAT)
    with pytest.raises(sandbox_check.RemovalRefused, match="^not-plain$"):
        sandbox_check.remove_token_shaped(box)
    assert (box / "repo/b.py").exists()


@linux
@pytest.mark.parametrize("code", ["repo", "frontend"])
@pytest.mark.parametrize("what", ["folder", "file", "link"])
def test_gits_folder_is_refused(box, what, code):
    (box / code).mkdir(exist_ok=True)
    if what == "folder":
        (box / code / ".git").mkdir()
    elif what == "file":
        (box / code / ".git").write_text("gitdir: elsewhere")
    else:
        (box / code / ".git").symlink_to(box / "repo/a.py")
    (box / "repo/b.py").write_text(PAT)
    with pytest.raises(sandbox_check.RemovalRefused, match="^not-plain$"):
        sandbox_check.remove_token_shaped(box)
    assert (box / "repo/b.py").exists()


@linux
def test_a_git_folder_deeper_in_the_repository_is_allowed(box):
    (box / "repo/tests/.git").mkdir()
    (box / "repo/tests/.git/config").write_text("clean")
    (box / "repo/.github").mkdir()
    assert sandbox_check.remove_token_shaped(box) == []


@linux
def test_a_repository_that_is_a_link_is_refused(tmp_path, tmp_path_factory):
    away = tmp_path_factory.mktemp("away")
    (away / "file").write_text(PAT)
    (tmp_path / "repo").symlink_to(away)
    with pytest.raises(sandbox_check.RemovalRefused, match="^not-plain$"):
        sandbox_check.remove_token_shaped(tmp_path)


@linux
def test_a_folder_that_is_a_link_is_refused(box):
    (box / "link").symlink_to(box / "repo")
    with pytest.raises(sandbox_check.RemovalRefused, match="^not-plain$"):
        sandbox_check.remove_token_shaped(box / "link")


@linux
def test_a_folder_whose_files_cant_be_looked_at_is_refused(box):
    if os.geteuid() == 0:
        pytest.skip("root reads everything")
    (box / "repo").chmod(0o444)
    try:
        with pytest.raises(sandbox_check.RemovalRefused, match="^unreadable$"):
            sandbox_check.remove_token_shaped(box)
    finally:
        (box / "repo").chmod(0o755)


# ---- searching what was left ----

@linux
@pytest.mark.parametrize("kind", sorted(KINDS))
def test_a_search_finds_every_kind_in_any_folder(tmp_path, kind):
    (tmp_path / "one").mkdir()
    (tmp_path / "two/deep").mkdir(parents=True)
    (tmp_path / "two/deep/file").write_bytes(b"\0 " * 9000 + sandbox_check.token_samples()[kind])
    assert kind in sandbox_check.search([tmp_path / "one", tmp_path / "two"])


@linux
def test_a_search_of_clean_folders_finds_nothing(tmp_path):
    (tmp_path / "file").write_text("clean")
    (tmp_path / "empty").write_text("")
    (tmp_path / "link").symlink_to("/etc")
    assert sandbox_check.search([tmp_path]) == set()


@linux
def test_a_search_says_what_it_couldnt_search(tmp_path):
    (tmp_path / "file").write_text(PAT)
    (tmp_path / "folder").mkdir()
    (tmp_path / "link").symlink_to(tmp_path / "folder")
    assert sandbox_check.search([tmp_path / "nowhere"]) == {"broken"}
    assert sandbox_check.search([tmp_path / "link"]) == {"broken"}
    assert sandbox_check.search([tmp_path / "file"]) == {"broken"}
    assert sandbox_check.search([tmp_path, tmp_path / "nowhere"]) == {"broken", "pat"}


def test_only_two_places_may_be_missing():
    assert sandbox_check.OPTIONAL == ("/tmp", "/var/lib/docker/containers")


PLACES = ("tmp", "containers", "home", "out", "logs", "box")


@pytest.fixture
def places(tmp_path, monkeypatch):
    """The places of the last search, after the wipe, of which the first two may be missing."""
    folders = [tmp_path / name for name in PLACES]
    for folder in folders:
        folder.mkdir()
    monkeypatch.setattr(sandbox_check, "OPTIONAL", tuple(map(str, folders[:2])))
    return folders


@linux
@pytest.mark.parametrize("name", PLACES)
def test_the_last_search_finds_a_token_in_every_place(places, capsys, name):
    assert sandbox_check.main(["search", *map(str, places)]) == 0
    folder = places[PLACES.index(name)] / "deep"
    folder.mkdir()
    (folder / "file").write_text(PAT)
    assert sandbox_check.main(["search", *map(str, places)]) == 1
    assert capsys.readouterr().out == "token-shape: not found\ntoken-shape: found (pat)\n"


@linux
@pytest.mark.parametrize("name, code, said", [
    ("tmp", 0, "not found"), ("containers", 0, "not found"), ("home", 1, "broken"), ("out", 1, "broken"), ("logs", 1, "broken"), ("box", 1, "broken")])
def test_the_last_search_knows_which_place_may_be_missing(places, capsys, name, code, said):
    places[PLACES.index(name)].rmdir()
    assert sandbox_check.main(["search", *map(str, places)]) == code
    assert capsys.readouterr().out == f"token-shape: {said}\n"


@linux
@pytest.mark.parametrize("target", ["home", "nowhere"])
def test_a_place_that_may_be_missing_may_not_be_a_link(places, tmp_path, target):
    places[0].rmdir()
    places[0].symlink_to(tmp_path / target)
    assert sandbox_check.search(places) == {"broken"}


@pytest.fixture
def locked(tmp_path):
    """A folder that can't be looked at, as its parent is locked, with a token in it."""
    if os.geteuid() == 0:
        pytest.skip("root reads everything")
    folder = tmp_path / "parent/folder"
    folder.mkdir(parents=True)
    (folder / "file").write_text(PAT)
    (tmp_path / "parent").chmod(0)
    yield folder
    (tmp_path / "parent").chmod(0o700)


@linux
def test_an_optional_place_that_cant_be_looked_at_isnt_missing(locked, monkeypatch, capsys):
    monkeypatch.setattr(sandbox_check, "OPTIONAL", (str(locked),))
    assert sandbox_check.search([locked]) == {"broken"}
    assert sandbox_check.main(["search", str(locked)]) == 1
    assert capsys.readouterr().out == "token-shape: broken\n"


@linux
def test_a_place_after_the_wipe_that_cant_be_looked_at_isnt_missing(locked):
    assert sandbox_check.deep_after([locked]) == {"broken"}


@linux
def test_an_optional_place_below_a_file_isnt_missing(tmp_path, monkeypatch):
    (tmp_path / "file").write_text("x")
    monkeypatch.setattr(sandbox_check, "OPTIONAL", (str(tmp_path / "file/folder"),))
    assert sandbox_check.search([tmp_path / "file/folder"]) == {"broken"}
    assert sandbox_check.deep_after([tmp_path / "file/folder"]) == {"broken"}


@linux
@pytest.mark.parametrize("name", ["folder", "folder/file"])
def test_a_search_is_broken_by_what_it_cant_read(tmp_path, name):
    if os.geteuid() == 0:
        pytest.skip("root reads everything")
    (tmp_path / "folder").mkdir()
    (tmp_path / "folder/file").write_text("clean")
    (tmp_path / name).chmod(0)
    found = sandbox_check.search([tmp_path])
    (tmp_path / name).chmod(0o700)
    assert found == {"broken"}


# ---- Docker's folders after the wipe ----

def test_the_four_folders_are_searched_after_the_wipe():
    assert sandbox_check.DEEP == ("/var/lib/containerd", "/run/containerd", "/var/lib/docker", "/run/docker")
    assert sandbox_check.deep_after.__defaults__ == (sandbox_check.DEEP,)


@linux
def test_empty_and_missing_folders_are_clean_after_the_wipe(tmp_path):
    (tmp_path / "empty").mkdir()
    assert sandbox_check.deep_after([tmp_path / "empty", tmp_path / "nowhere"]) == set()
    assert list((tmp_path / "empty").iterdir()) == []


@linux
def test_anything_left_after_the_wipe_is_found(tmp_path):
    (tmp_path / "one").mkdir()
    (tmp_path / "two/deep").mkdir(parents=True)
    (tmp_path / "two/deep/meta.db").write_bytes(b"\0" * 9000 + SAMPLES["pat"])
    assert sandbox_check.deep_after([tmp_path / "one", tmp_path / "two"]) == {"pat"}


@linux
def test_a_folder_that_cant_be_searched_after_the_wipe_is_broken(tmp_path):
    (tmp_path / "link").symlink_to(tmp_path / "nowhere")
    (tmp_path / "file").write_text("x")
    assert sandbox_check.deep_after([tmp_path / "link"]) == {"broken"}
    assert sandbox_check.deep_after([tmp_path / "file"]) == {"broken"}


@linux
def test_an_unreadable_folder_after_the_wipe_is_broken(tmp_path):
    if os.geteuid() == 0:
        pytest.skip("root reads everything")
    (tmp_path / "in").mkdir()
    (tmp_path / "in").chmod(0)
    found = sandbox_check.deep_after([tmp_path])
    (tmp_path / "in").chmod(0o700)
    assert found == {"broken"}


@linux
def test_a_planted_token_that_isnt_found_is_broken(tmp_path, monkeypatch):
    samples = sandbox_check.token_samples
    monkeypatch.setattr(sandbox_check, "token_samples", lambda: {**samples(), "none": b"no token"})
    assert sandbox_check.deep_after([tmp_path]) == {"broken"}
    assert list(tmp_path.iterdir()) == []


# ---- the commands of the workflow ----

def command(*args):
    done = subprocess.run([sys.executable, "-I", str(HERE / "sandbox_check.py"), *map(str, args)], capture_output=True, text=True)
    return done.returncode, done.stdout, done.stderr


@linux
@pytest.mark.parametrize("text, code, said", [("clean", 0, "token-shape: not found\n"), (PAT, 1, "token-shape: found (pat)\n")], ids=["clean", "pat"])
def test_the_search_prints_only_fixed_words(tmp_path, text, code, said):
    (tmp_path / "EVIL.txt").write_text(text + " EVIL")
    assert command("search", tmp_path) == (code, said, "")


@linux
def test_a_broken_search_fails(tmp_path):
    assert command("search", tmp_path / "EVIL") == (1, "token-shape: broken\n", "")
    (tmp_path / "file").write_text(PAT)
    assert command("search", tmp_path, tmp_path / "EVIL") == (1, "token-shape: found (pat), broken\n", "")


@linux
def test_the_removal_prints_a_number_or_why_it_refused(box):
    (box / "repo/EVIL.py").write_text(PAT)
    assert command("remove", box) == (0, "token-shaped files removed: 1\n", "")
    (box / "EVIL.md").write_text(PAT)
    assert command("remove", box) == (1, "token-shaped files: refused (token-shapes)\n", "")


@linux
def test_an_error_prints_no_name(box):
    if os.geteuid() == 0:
        pytest.skip("root deletes everything")
    (box / "repo/tests/EVIL.py").write_text(PAT)
    (box / "repo/tests").chmod(0o555)
    done = command("remove", box)
    (box / "repo/tests").chmod(0o755)
    assert done == (1, "remove: broken\n", "")


@linux
@pytest.mark.parametrize("found, code, said", [(set(), 0, "not found"), ({"pat"}, 1, "found (pat)"), ({"broken"}, 1, "broken")], ids=["clean", "pat", "broken"])
def test_the_search_after_the_wipe_prints_what_it_found(monkeypatch, capsys, found, code, said):
    monkeypatch.setattr(sandbox_check, "deep_after", lambda: found)
    assert sandbox_check.main(["deep-after"]) == code
    assert capsys.readouterr().out == f"deep-after: {said}\n"


@pytest.mark.parametrize("args", [[], ["search"], ["remove"], ["remove", "a", "b"], ["deep-after", "x"], ["EVIL"]], ids=str)
def test_a_wrong_call_fails(args):
    code, said, usage = command(*args)
    assert code == 2 and said == "" and usage.startswith("usage: sandbox_check.py ")


# ---- the CLI ----

FAKE = """
import json, os, subprocess, sys, time
from pathlib import Path
here = Path(__file__).resolve().parent
calls = json.loads((here / "calls.json").read_text())
args = sys.argv[1:]
calls.append({"args": args, "env": dict(os.environ), "cwd": os.getcwd(), "stdin": os.readlink("/proc/self/fd/0"),
              "settings": Path(os.environ["COPILOT_HOME"], "settings.json").read_text()})
(here / "calls.json").write_text(json.dumps(calls))
answer = json.loads((here / "answers.json").read_text())[len(calls) - 1]
answer = {"text": answer} if isinstance(answer, str) else answer
if "child" in answer:
    child = subprocess.Popen(["sleep", "60"], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    (here / "child").write_text(str(child.pid))
time.sleep(answer.get("sleep", 0))
for arg in args:
    if arg.startswith("--usage-output-file=") and "nano" in answer:
        Path(arg.split("=", 1)[1]).write_text(json.dumps({"totalNanoAiu": answer["nano"]}))
if "saved" in answer:
    folder = Path(os.environ["COPILOT_HOME"], "session-state/x")
    folder.mkdir(parents=True)
    (folder / "events.jsonl").write_text(json.dumps({"type": "assistant.message", "data": {"content": answer["saved"]}}) + "\\n")
for text in [answer["text"]] if isinstance(answer.get("text"), str) else answer.get("text", []):
    print(json.dumps({"type": "assistant.message", "data": {"content": text}}))
for event in answer.get("events", []):
    print(json.dumps(event))
print(json.dumps({"type": "result"}))
print("EVIL", file=sys.stderr)
print(answer.get("stderr", ""), file=sys.stderr)
sys.exit(answer.get("exit", 0))
"""


class FakeCli:
    """A stand-in for the CLI that gives the answers it's told to and keeps how it was called."""

    def __init__(self, folder):
        self.folder, self.box, self.out = folder / "cli", folder / "box", folder / "out"
        for path in (self.folder, self.box, self.out):
            path.mkdir()
        self.bin = self.folder / "copilot"
        self.bin.write_text(f"#!{sys.executable}{FAKE}")
        self.bin.chmod(0o755)
        (self.folder / "calls.json").write_text("[]")

    @property
    def answers(self):
        return json.loads((self.folder / "answers.json").read_text())

    @answers.setter
    def answers(self, values):
        (self.folder / "answers.json").write_text(json.dumps(values))

    @property
    def calls(self):
        return json.loads((self.folder / "calls.json").read_text())

    @property
    def prompts(self):
        return [call["args"][1] for call in self.calls]

    def run(self, check=lambda answer: [], seconds=20, model="m"):
        return sandbox_run.run("p", self.box, self.out, model, seconds, check)


@pytest.fixture
def fake_cli(tmp_path, monkeypatch):
    fake = FakeCli(tmp_path)
    monkeypatch.setattr(sandbox_run, "BIN", fake.bin)
    monkeypatch.setattr(sandbox_run, "HOMES", tmp_path / "homes")
    (tmp_path / "homes").mkdir()
    # A closed port: the sidecar's list of models can't be had
    monkeypatch.setenv("COPILOT_PROVIDER_BASE_URL", "http://127.0.0.1:9")
    monkeypatch.setenv("COPILOT_API_URL", "http://127.0.0.1:9")
    return fake


def no_shape(answer):
    return [] if answer.get("answers") == [] else ["answers must be a list"]


@linux
def test_a_bad_answer_is_asked_for_once_more_with_the_error(fake_cli):
    fake_cli.answers = ['{"answers": 1}', '{"answers": []}']
    result = sandbox_run.run("p", fake_cli.box, fake_cli.out, "m", 5, lambda a: [] if a["answers"] == [] else ["answers must be a list"])
    assert result["status"] == "ok" and "answers must be a list" in fake_cli.prompts[1]
    assert fake_cli.prompts[0] == "p" and fake_cli.prompts[1].startswith("p\n")
    assert result["answer"] == {"answers": []}


@linux
def test_two_bad_answers_are_not_ok(fake_cli):
    fake_cli.answers = ["no json", "no json", '{"answers": []}']
    assert sandbox_run.run("p", fake_cli.box, fake_cli.out, "m", 5, lambda a: [])["status"] == "no-json"
    assert len(fake_cli.prompts) == 2


@linux
def test_a_good_answer_isnt_asked_for_again(fake_cli):
    fake_cli.answers = ['{"answers": []}']
    assert fake_cli.run(no_shape)["status"] == "ok"
    assert len(fake_cli.prompts) == 1


@linux
def test_no_answer_is_asked_for_once_more(fake_cli):
    fake_cli.answers = ["no json", '{"answers": []}']
    result = fake_cli.run(no_shape)
    assert result["status"] == "ok" and "no JSON object" in fake_cli.prompts[1]


@linux
def test_two_answers_of_the_wrong_shape_are_bad_shape_without_an_answer(fake_cli):
    fake_cli.answers = ['{"answers": 1}', '{"answers": 2}']
    result = fake_cli.run(no_shape)
    assert (result["status"], result["answer"]) == ("bad-shape", None)


@linux
def test_a_cli_that_fails_isnt_run_again(fake_cli):
    fake_cli.answers = [{"text": '{"answers": []}', "exit": 1}]
    result = fake_cli.run(no_shape)
    assert (result["status"], result["answer"], len(fake_cli.prompts)) == ("exit", None, 1)
    assert result["reason"] == "unknown"


@linux
@pytest.mark.parametrize("answer, reason", [
    ({"text": "This throttler handles a 429 rate limit.", "stderr": "Error: 503 Service Unavailable"}, "server-error"),
    ({"events": [{"type": "session.error", "data": {"message": "Model grok-9 is not available"}}]}, "model-unavailable"),
    ({"text": "A 429 Too Many Requests is handled here."}, "unknown")], ids=range(3))
def test_a_cli_that_fails_says_why_from_its_stderr_and_error_events_only(fake_cli, answer, reason):
    fake_cli.answers = [{**answer, "exit": 1}]
    assert fake_cli.run(no_shape)["reason"] == reason


@linux
def test_only_an_exit_says_why(fake_cli):
    fake_cli.answers = [{"text": '{"answers": []}', "stderr": "429 Too Many Requests"}]
    assert "reason" not in fake_cli.run(no_shape)


@pytest.mark.parametrize("said, reason", [
    ("Error: Request failed with status 429 Too Many Requests", "rate-limited"),
    ("You have exceeded your rate limit; quota resets soon", "rate-limited"),
    ("HTTP 401 Unauthorized", "refused"),
    ("403 Forbidden: Copilot isn't enabled", "refused"),
    ("The requested model is not supported", "model-unavailable"),
    ("404 page not found", "model-unavailable"),
    ("502 Bad Gateway", "server-error"),
    ("upstream overloaded, try again", "server-error"),
    ("Error: read ECONNRESET", "connection"),
    ("TypeError: fetch failed", "connection"),
    ("Error: request timed out after 60 seconds", "request-timeout"),
    ("Error: something else went wrong", "unknown"),
    ("", "unknown")])
@linux
def test_why_the_cli_exited_is_one_fixed_word(tmp_path, said, reason):
    (tmp_path / "stderr").write_text(said)
    (tmp_path / "stdout.jsonl").write_text(json.dumps({"type": "assistant.message", "data": {"content": "rate limit 429 503 timed out"}}) + "\n")
    assert sandbox_run.exit_reason(tmp_path) == reason
    assert reason in [word for word, _ in sandbox_run.EXIT_REASONS] + ["unknown"]


def test_the_log_knows_every_word_for_why_a_cli_exited():
    run = (Path(__file__).resolve().parent.parent / ".github/workflows/review.yml").read_text(encoding="utf-8")
    listed = re.search(r'reasons = \(([^)]*)\)', run)[1]
    assert re.findall(r'"([a-z-]+)"', listed) == [word for word, _ in sandbox_run.EXIT_REASONS] + ["unknown"]


@linux
def test_a_slow_cli_is_ended(fake_cli):
    fake_cli.answers = [{"text": '{"answers": []}', "sleep": 60}]
    began = time.monotonic()
    result = fake_cli.run(no_shape, seconds=1)
    assert (result["status"], result["answer"], len(fake_cli.prompts)) == ("timeout", None, 1)
    assert time.monotonic() - began < 10 and 0.9 < result["seconds"] < 10


@linux
def test_the_seconds_cover_both_runs(fake_cli):
    fake_cli.answers = [{"text": "no json", "sleep": 2}, {"text": '{"answers": []}', "sleep": 60}]
    began = time.monotonic()
    assert fake_cli.run(seconds=4)["status"] == "timeout"
    # Two seconds of the first run leave two for the second
    assert len(fake_cli.prompts) == 2 and time.monotonic() - began < 5.5


@linux
def test_what_the_cli_left_running_is_ended(fake_cli):
    fake_cli.answers = [{"text": '{"answers": []}', "child": True}]
    assert fake_cli.run()["status"] == "ok"
    pid = int((fake_cli.folder / "child").read_text())
    for _ in range(50):
        state = ""
        with contextlib.suppress(OSError):
            state = Path(f"/proc/{pid}/stat").read_text().rsplit(") ", 1)[1][0]
        if state in ("", "Z"):
            return
        time.sleep(0.1)
    pytest.fail("the child is still running")


@linux
def test_a_result_is_kept_whole(fake_cli):
    fake_cli.answers = [{"text": '{"answers": []}', "nano": 12500000000}]
    result = fake_cli.run(no_shape)
    assert set(result) == {"status", "answer", "seconds", "credits", "tools"}
    assert json.loads((fake_cli.out / "result.json").read_text()) == result
    assert result["credits"] == 12.5 and result["seconds"] > 0 and result["tools"] == {"view": 0, "grep": 0, "glob": 0, "other": 0}
    assert sorted(path.name for path in fake_cli.out.iterdir()) == ["result.json", "run1"]


def call(tool, number):
    return {"type": "tool.execution_start", "data": {"toolCallId": f"c{number}", "toolName": tool}}


@linux
def test_the_tool_calls_of_both_runs_are_counted_each_once(fake_cli):
    first = [call("grep", 1), call("grep", 1), call("view", 2), call("task", 3), {"type": "tool.execution_complete", "data": {"toolCallId": "c1"}}]
    fake_cli.answers = [{"text": "no json", "events": first}, {"text": '{"answers": []}', "events": [call("grep", 4), call("glob", 5)]}]
    assert fake_cli.run(no_shape)["tools"] == {"view": 1, "grep": 2, "glob": 1, "other": 1}


def test_a_call_in_the_output_and_in_the_session_log_counts_once(tmp_path):
    (tmp_path / "stdout.jsonl").write_text("\n".join(json.dumps(e) for e in [call("view", 1), call("grep", 2)]) + "\nnot json\n")
    (tmp_path / "events-x.jsonl").write_text(json.dumps(call("grep", 2)) + "\n" + json.dumps(call("glob", 3)) + "\n")
    assert sandbox_run.tools_of(tmp_path) == {"view": 1, "grep": 1, "glob": 1, "other": 0}
    assert sandbox_run.tools_of(tmp_path / "none") == {"view": 0, "grep": 0, "glob": 0, "other": 0}


@linux
def test_the_credits_are_those_of_both_runs(fake_cli):
    fake_cli.answers = [{"text": "no json", "nano": 1500000000}, {"text": '{"answers": []}', "nano": 2000000000}]
    assert fake_cli.run()["credits"] == 3.5


@linux
@pytest.mark.parametrize("second", [{}, {"nano": "EVIL"}, {"nano": 0}, {"nano": True}, {"nano": -1}], ids=str)
def test_credits_that_arent_known_are_none(fake_cli, second):
    fake_cli.answers = [{"text": "no json", "nano": 1500000000}, {"text": '{"answers": []}', **second}]
    result = fake_cli.run()
    assert (result["status"], result["credits"]) == ("ok", None)


@linux
def test_nothing_of_the_cli_is_printed(fake_cli, capfd):
    fake_cli.answers = ["EVIL", '{"answers": "EVIL"}']
    fake_cli.run(no_shape)
    assert capfd.readouterr() == ("", "")


@linux
@pytest.mark.parametrize("text, want", [
    ('Here: ```json\n{"a": 1}\n``` done', {"a": 1}),
    ('{"a": 1} {"b": [1, 2, 3]} {"c": 1}', {"b": [1, 2, 3]}),
    ('{"a": {"b": {"c": 1}}}', {"a": {"b": {"c": 1}}}),
    ('[{"a": 1}]', {"a": 1}),
    ('{"cut": [1, {"a": 1}', {"a": 1}),
    ("no json", None), ("[1, 2]", None), ("", None), ('{"a": ', None), ('{"a":' * 50000, None)], ids=range(10))
def test_the_largest_object_is_the_answer(fake_cli, text, want):
    fake_cli.answers = [text, text]
    assert fake_cli.run()["answer"] == want


@linux
def test_the_answer_may_be_in_the_session_log_only(fake_cli):
    fake_cli.answers = [{"saved": '{"a": 1}'}]
    assert fake_cli.run()["answer"] == {"a": 1}


@linux
def test_the_answer_may_come_in_more_than_one_message(fake_cli):
    fake_cli.answers = [{"text": ["let me look", '{"a": 1}', "done"]}]
    assert fake_cli.run()["answer"] == {"a": 1}


@linux
def test_the_cli_gets_the_reviewed_flags_and_nothing_else(fake_cli):
    fake_cli.answers = ["no json", '{"answers": []}']
    fake_cli.run(model="claude-opus-5.5")
    for turn, call in enumerate(fake_cli.calls, 1):
        prompt, out = call["args"][1], fake_cli.out / f"run{turn}"
        assert call["args"] == [
            "-p", prompt, "--model", "claude-opus-5.5",
            "--disable-builtin-mcps", "--no-ask-user", "--no-auto-update", "--no-color", "--disallow-temp-dir",
            "--disable-client-telemetry", "--no-experimental",
            "--secret-env-vars=COPILOT_GITHUB_TOKEN,COPILOT_PROVIDER_API_KEY,COPILOT_TOKEN",
            "--output-format=json", "--stream=off", "--log-level=info",
            "--no-custom-instructions", "--available-tools=view,grep,glob", "--deny-tool=shell,write,url,memory,spike",
            f"--usage-output-file={out}/usage.json", f"--log-dir={out}/log"]


@contextlib.contextmanager
def input_from_a_pipe():
    """Gives this process a standard input that isn't /dev/null, so that one which is, is the CLI's own."""
    reading, writing = os.pipe()
    before = os.dup(0)
    os.dup2(reading, 0)
    try:
        yield
    finally:
        os.dup2(before, 0)
        for handle in (reading, writing, before):
            os.close(handle)


@linux
def test_each_run_gets_a_new_home_and_talks_to_the_sidecar(fake_cli, monkeypatch):
    monkeypatch.setenv("COPILOT_API_URL", "http://127.0.0.1:9/api")
    monkeypatch.setenv("COPILOT_PROVIDER_BASE_URL", "http://127.0.0.1:9/base")
    monkeypatch.setenv("COPILOT_PROVIDER_API_KEY", "a placeholder")
    monkeypatch.setenv("NO_PROXY", "api-proxy")
    fake_cli.answers = ["no json", '{"answers": []}']
    with input_from_a_pipe():
        fake_cli.run(model="claude-opus-5.5")
    homes = set()
    for call in fake_cli.calls:
        env = call["env"]
        home = Path(env["HOME"])
        homes.add(home)
        assert home.parent == sandbox_run.HOMES and not home.exists()
        assert (env["COPILOT_HOME"], env["COPILOT_CACHE_HOME"]) == (f"{home}/copilot", f"{home}/cache")
        assert env["COPILOT_PROVIDER_BASE_URL"] == env["COPILOT_API_URL"] == "http://127.0.0.1:9/base"
        assert (env["COPILOT_PROVIDER_API_KEY"], env["NO_PROXY"]) == ("a placeholder", "api-proxy")
        assert (env["COPILOT_AUTO_UPDATE"], env["COPILOT_MODEL"], env["COPILOT_PROVIDER_WIRE_API"]) == ("false", "claude-opus-5.5", "completions")
        assert env["COPILOT_TASK_WAIT_TIMEOUT_SECONDS"] == "60"
        assert call["cwd"] == str(fake_cli.box) and call["stdin"] == "/dev/null"
        assert json.loads(call["settings"]) == {"builtInAgents": {"rubberDuck": False}, "enabledFeatureFlags": {"EXTENSIONS": False}}
    assert len(homes) == 2


@linux
@pytest.mark.parametrize("ends, wire", [(["/responses"], "responses"), (["/responses", "/chat/completions"], "completions"), ([], "completions")], ids=range(3))
def test_the_wire_api_is_the_one_the_sidecar_names(fake_cli, monkeypatch, ends, wire):
    class Sidecar(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200 if self.path == "/models" else 404)
            self.end_headers()
            self.wfile.write(json.dumps({"data": [{"id": "m", "supported_endpoints": ends}, {"id": "other"}]}).encode())

        def log_message(self, *args):
            pass

    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Sidecar)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    monkeypatch.setenv("COPILOT_PROVIDER_BASE_URL", f"http://127.0.0.1:{server.server_port}")
    monkeypatch.setenv("COPILOT_API_URL", f"http://127.0.0.1:{server.server_port}/")
    fake_cli.answers = ['{"answers": []}']
    fake_cli.run()
    server.shutdown()
    server.server_close()
    assert fake_cli.calls[0]["env"]["COPILOT_PROVIDER_WIRE_API"] == wire


def test_the_cli_is_the_one_the_action_installs_beside_the_script():
    assert sandbox_run.BIN == HERE / "cli/copilot"
    assert "/opt/bot/cli/copilot" in ACTION.read_text(encoding="utf-8")


def test_it_finds_the_modules_beside_it_when_isolated():
    code = ("import importlib.util, sys; spec = importlib.util.spec_from_file_location('sandbox_run', sys.argv[1]);"
            "module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module); import sandbox_check")
    done = subprocess.run([sys.executable, "-I", "-c", code, str(HERE / "sandbox_run.py")], cwd=HERE.parent, capture_output=True, text=True)
    assert (done.returncode, done.stderr) == (0, "")


def test_it_finds_the_review_shapes_beside_it_when_isolated():
    code = ("import importlib.util, sys; spec = importlib.util.spec_from_file_location('sandbox_run', sys.argv[1]);"
            "module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module); import review_answer")
    done = subprocess.run([sys.executable, "-I", "-c", code, str(HERE / "sandbox_run.py")], cwd=HERE.parent, capture_output=True, text=True)
    assert (done.returncode, done.stderr) == (0, "")


# ---- several CLIs ----

@linux
def test_respond_keeps_its_folders_and_homes(fake_cli):
    fake_cli.answers = ["no json", '{"answers": []}']
    fake_cli.run()
    assert sorted(path.name for path in fake_cli.out.iterdir()) == ["result.json", "run1", "run2"]
    assert [Path(call["env"]["HOME"]).name for call in fake_cli.calls] == ["bot-run1", "bot-run2"]


@linux
def test_runs_with_other_names_keep_their_own_folders_and_homes(fake_cli):
    fake_cli.answers = ['{"a": 1}', "no json", '[{"a": 1}]']
    for name in ("grok", "sage"):
        (fake_cli.out / name).mkdir()
    sandbox_run.run("p", fake_cli.box, fake_cli.out / "grok", "m", 20, lambda answer: [], name="grok")
    sandbox_run.run("p", fake_cli.box, fake_cli.out / "sage", "m", 20, lambda answer: [], parse=sandbox_run.array_of, name="sage")
    assert sorted(path.name for path in (fake_cli.out / "grok").iterdir()) == ["grok1", "result.json"]
    assert sorted(path.name for path in (fake_cli.out / "sage").iterdir()) == ["result.json", "sage1", "sage2"]
    assert [Path(call["env"]["HOME"]).name for call in fake_cli.calls] == ["bot-grok1", "bot-sage1", "bot-sage2"]
    assert json.loads((fake_cli.out / "sage/result.json").read_text())["answer"] == [{"a": 1}]
    assert "no JSON array" in fake_cli.prompts[2]


@linux
def test_an_effort_is_a_flag_of_its_own(fake_cli):
    fake_cli.answers = ['{"a": 1}']
    sandbox_run.run("p", fake_cli.box, fake_cli.out, "grok-code-fast-1", 20, lambda answer: [], effort="low")
    args = fake_cli.calls[0]["args"]
    assert args[:5] == ["-p", "p", "--model", "grok-code-fast-1", "--reasoning-effort=low"]
    assert [arg for arg in args if arg.startswith("--reasoning-effort")] == ["--reasoning-effort=low"]


@pytest.mark.parametrize("text, want", [
    ('Here: ```json\n[{"a": 1}]\n``` done', [{"a": 1}]),
    ("[]", []), ("Nothing found: []", []),
    ('[{"explanation": "returns [] when empty"}]', [{"explanation": "returns [] when empty"}]),
    ('[{"a": 1}, {"b": 2}]\nOutput [] if you find nothing.', [{"a": 1}, {"b": 2}]),
    ('[{"a": 1}] [{"b": 2}, {"c": 3}] [{"d": 4}]', [{"b": 2}, {"c": 3}]),
    ('[[{"a": 1}]]', [{"a": 1}]), ('{"findings": [{"a": 1}]}', [{"a": 1}]), ('[1, [{"a": 1}, {"b": 2}]]', [{"a": 1}, {"b": 2}]),
    ("no json", None), ("[1, 2]", None), ('{"a": 1}', None), ("", None), ('[{"a": ', None), ("[" * 100000, None), ('[{"a":' * 50000, None)], ids=range(16))
def test_the_largest_array_of_objects_is_the_answer(text, want):
    assert sandbox_run.array_of(text) == want


FINDING = {"severity": "minor", "file": "a.py", "line": 1, "explanation": "x"}
SAGE_FINDING = {**FINDING, "principle": "p", "citation_url": "https://example.invalid/p"}
CLAUDE_ANSWER = {"findings": [{**FINDING, "fix": None}], "earlier": [], "blast_radius": [], "unread": [], "summary": "s"}
LEG_ENTRIES = [{"leg": "grok", "model": "grok-code-fast-1", "effort": "low", "prompt_file": "grok.md", "seconds": 20},
               {"leg": "sage", "model": "gpt-5.5", "effort": None, "prompt_file": "sage.md", "seconds": 20},
               {"leg": "claude", "model": "claude-opus-5.5", "effort": None, "prompt_file": "review.md", "seconds": 20}]


@pytest.fixture
def legs_box(tmp_path, monkeypatch):
    """/opt/bot with the three prompts, a box with legs.json, and BOT_OUT. Returns the folder."""
    for name in ("opt", "box", "out"):
        (tmp_path / name).mkdir()
    for name in ("grok.md", "sage.md", "review.md"):
        (tmp_path / "opt" / name).write_text(f"THE PROMPT {name} é", encoding="utf-8")
    (tmp_path / "box/legs.json").write_text(json.dumps({"run": LEG_ENTRIES}))
    monkeypatch.setattr(sandbox_run, "__file__", str(tmp_path / "opt/sandbox_run.py"))
    monkeypatch.setenv("BOT_OUT", str(tmp_path / "out"))
    monkeypatch.chdir(tmp_path / "box")
    return tmp_path


def result_of(folder, leg):
    return json.loads((folder / "out" / leg / "result.json").read_text())


def test_each_leg_is_run_with_its_own_prompt_name_parser_and_check(legs_box, monkeypatch):
    calls = {}

    def run(prompt, box, out, model, seconds, check, parse, name, effort):
        # Only what stands until run writes the result
        there = [path.name for path in out.iterdir()], json.loads((out / "result.json").read_text())
        calls[name] = (prompt, box.resolve(), out, model, seconds, check, parse, effort, there)
        return {"status": "ok"}

    monkeypatch.setattr(sandbox_run, "run", run)
    assert sandbox_run.main(["legs"]) == 0
    assert sorted(calls) == ["claude", "grok", "sage"]
    for entry in LEG_ENTRIES:
        prompt, box, out, model, seconds, check, parse, effort, there = calls[entry["leg"]]
        assert (prompt, box, out, model, seconds) == (f"THE PROMPT {entry['prompt_file']} é", (legs_box / "box").resolve(), legs_box / "out" / entry["leg"], entry["model"], 20)
        assert effort == entry["effort"] and there == (["result.json"], {"status": "crash", "error": None})
    grok, sage, claude = (calls[leg][5:7] for leg in ("grok", "sage", "claude"))
    assert grok[1] is sage[1] is sandbox_run.array_of and claude[1] is sandbox_run.object_of
    assert grok[0]([FINDING]) == sage[0]([SAGE_FINDING]) == claude[0](CLAUDE_ANSWER) == []
    assert grok[0]([SAGE_FINDING]) and sage[0]([FINDING]) and claude[0]([FINDING]) and grok[0](CLAUDE_ANSWER)


@pytest.mark.parametrize("error", [KeyError("secret words"), OSError("secret words")])
def test_a_leg_that_raises_crashes_alone(legs_box, monkeypatch, error):
    def run(prompt, box, out, model, seconds, check, parse, name, effort):
        if name == "sage":
            raise error
        sandbox_run.save(out / "result.json", {"status": "ok"})

    monkeypatch.setattr(sandbox_run, "run", run)
    assert sandbox_run.main(["legs"]) == 0
    assert [result_of(legs_box, leg) for leg in ("grok", "sage", "claude")] == [{"status": "ok"}, {"status": "crash", "error": type(error).__name__}, {"status": "ok"}]


def test_a_leg_without_its_prompt_crashes_alone(legs_box, monkeypatch):
    (legs_box / "opt/review.md").unlink()
    monkeypatch.setattr(sandbox_run, "run", lambda *args, name, **more: sandbox_run.save(args[2] / "result.json", {"status": "ok"}))
    assert sandbox_run.main(["legs"]) == 0
    assert [result_of(legs_box, leg)["status"] for leg in ("grok", "sage", "claude")] == ["ok", "ok", "crash"]
    assert result_of(legs_box, "claude")["error"] == "FileNotFoundError"


@pytest.mark.parametrize("status", ["timeout", "exit", "no-json", "bad-shape"])
def test_the_command_ends_well_whatever_the_legs_did(legs_box, monkeypatch, status):
    monkeypatch.setattr(sandbox_run, "run", lambda *args, **more: {"status": status})
    assert sandbox_run.main(["legs"]) == 0


def test_only_the_legs_in_legs_json_are_run(legs_box, monkeypatch):
    calls = []
    monkeypatch.setattr(sandbox_run, "run", lambda *args, name, **more: calls.append(name) or {"status": "ok"})
    (legs_box / "box/legs.json").write_text(json.dumps({"run": [LEG_ENTRIES[1]]}))
    assert sandbox_run.main(["legs"]) == 0 and calls == ["sage"]


def changed_entry(at, **more):
    entries = json.loads(json.dumps(LEG_ENTRIES))
    entries[at].update(more)
    return {"run": entries}


def without(at, key):
    entries = json.loads(json.dumps(LEG_ENTRIES))
    del entries[at][key]
    return {"run": entries}


BAD_LEGS = [
    None, [], LEG_ENTRIES, {}, {"run": None}, {"run": []}, {"run": LEG_ENTRIES + LEG_ENTRIES[:1]}, {"run": [LEG_ENTRIES[0]] * 3},
    {"run": [LEG_ENTRIES[0], LEG_ENTRIES[1], None]}, changed_entry(2, leg="gpt"), changed_entry(0, more=1), without(1, "effort"), without(2, "seconds"),
    *[changed_entry(1, model=model) for model in ("", "-gpt", "gpt 5", "gpt;x", "gpt\n", ".gpt", None, 5, ["gpt"])],
    *[changed_entry(0, effort=effort) for effort in ("", "--x", "low high", 1, ["low"])], changed_entry(2, effort="low"),
    *[changed_entry(0, prompt_file=name) for name in ("../grok.md", "/opt/bot/grok.md", "respond.md", "grok", None)],
    *[changed_entry(1, seconds=seconds) for seconds in (0, -1, True, 1.5, "20", None)]]


@pytest.mark.parametrize("legs", BAD_LEGS, ids=range(len(BAD_LEGS)))
def test_a_bad_legs_file_crashes_every_leg_and_runs_none(legs_box, monkeypatch, legs):
    calls = []
    monkeypatch.setattr(sandbox_run, "run", lambda *args, **more: calls.append(args))
    (legs_box / "box/legs.json").write_text(json.dumps(legs))
    assert sandbox_run.main(["legs"]) == 1 and not calls
    for leg in ("grok", "sage", "claude"):
        assert result_of(legs_box, leg) == {"status": "crash", "error": "ValueError"}


@pytest.mark.parametrize("text", [None, "not json"])
def test_a_legs_file_that_cant_be_read_crashes_every_leg(legs_box, monkeypatch, text):
    calls = []
    monkeypatch.setattr(sandbox_run, "run", lambda *args, **more: calls.append(args))
    if text is None:
        (legs_box / "box/legs.json").unlink()
    else:
        (legs_box / "box/legs.json").write_text(text)
    assert sandbox_run.main(["legs"]) == 1 and not calls
    assert {result_of(legs_box, leg)["status"] for leg in ("grok", "sage", "claude")} == {"crash"}


@pytest.mark.parametrize("args", [["legs", "x"], ["Legs"]])
def test_another_legs_command_is_refused(legs_box, monkeypatch, args, capsys):
    monkeypatch.setattr(sandbox_run, "run", lambda *args, **more: pytest.fail("ran"))
    assert sandbox_run.main(args) == 2 and not list((legs_box / "out").iterdir())
    assert capsys.readouterr().err == "usage: sandbox_run.py respond|legs|judge|summarise|support\n"


LEGS_FAKE = """
import json, os, sys, time, uuid
from pathlib import Path
here = Path(__file__).resolve().parent
args = sys.argv[1:]
model = args[args.index("--model") + 1]
turn = 1 if "couldn't be used" in args[1] else 0
(here / "calls" / uuid.uuid4().hex).write_text(json.dumps({"args": args, "home": os.environ["HOME"], "cwd": os.getcwd(), "time": time.time()}))
answer = json.loads((here / "answers.json").read_text())[model][turn]
time.sleep(answer.get("sleep", 0))
print(json.dumps({"type": "assistant.message", "data": {"content": answer.get("text", "")}}))
sys.exit(answer.get("exit", 0))
"""


@pytest.fixture
def legs_cli(legs_box, monkeypatch):
    """A stand-in CLI that answers by its model, and keeps how it was called."""
    cli = legs_box / "cli"
    (cli / "calls").mkdir(parents=True)
    (cli / "copilot").write_text(f"#!{sys.executable}{LEGS_FAKE}")
    (cli / "copilot").chmod(0o755)
    (legs_box / "homes").mkdir()
    monkeypatch.setattr(sandbox_run, "BIN", cli / "copilot")
    monkeypatch.setattr(sandbox_run, "HOMES", legs_box / "homes")
    monkeypatch.setenv("COPILOT_PROVIDER_BASE_URL", "http://127.0.0.1:9")
    monkeypatch.setenv("COPILOT_API_URL", "http://127.0.0.1:9")

    def answer(**answers):
        (cli / "answers.json").write_text(json.dumps({entry["model"]: answers[entry["leg"]] for entry in LEG_ENTRIES}))
        return sorted((json.loads(path.read_text()) for path in (cli / "calls").iterdir()), key=lambda call: call["time"])

    return answer


@linux
def test_three_legs_run_side_by_side_and_each_has_its_own_status(legs_box, legs_cli):
    (legs_box / "box/legs.json").write_text(json.dumps(changed_entry(0, seconds=3)))
    legs_cli(grok=[{"text": "[]", "sleep": 60}], sage=[{"text": json.dumps([SAGE_FINDING]), "sleep": 2}], claude=[{"text": json.dumps(CLAUDE_ANSWER), "sleep": 2, "exit": 1}])
    began = time.monotonic()
    assert sandbox_run.main(["legs"]) == 0
    # Side by side: the three together take about as long as the slowest
    assert time.monotonic() - began < 6
    grok, sage, claude = (result_of(legs_box, leg) for leg in ("grok", "sage", "claude"))
    assert (grok["status"], grok["answer"], 2.9 < grok["seconds"] < 6) == ("timeout", None, True)
    assert (sage["status"], sage["answer"]) == ("ok", [SAGE_FINDING])
    assert (claude["status"], claude["answer"]) == ("exit", None)
    for leg in ("grok", "sage", "claude"):
        assert sorted(path.name for path in (legs_box / "out" / leg).iterdir()) == sorted([f"{leg}1", "result.json"])
    calls = legs_cli(grok=[], sage=[], claude=[])
    assert sorted(Path(call["home"]).name for call in calls) == ["bot-claude1", "bot-grok1", "bot-sage1"]
    assert {call["cwd"] for call in calls} == {str(legs_box / "box")}
    flags = {call["args"][3]: [arg for arg in call["args"] if arg.startswith("--reasoning-effort")] for call in calls}
    assert flags == {"grok-code-fast-1": ["--reasoning-effort=low"], "gpt-5.5": [], "claude-opus-5.5": []}
    assert not list((legs_box / "homes").iterdir())


@linux
def test_each_legs_answer_is_checked_by_its_own_shape(legs_box, legs_cli):
    legs_cli(grok=[{"text": json.dumps([SAGE_FINDING])}, {"text": json.dumps([FINDING])}],
             sage=[{"text": '{"a": 1}'}, {"text": json.dumps([{**SAGE_FINDING, "severity": "high"}])}],
             claude=[{"text": json.dumps([FINDING])}, {"text": "Done: " + json.dumps(CLAUDE_ANSWER)}])
    assert sandbox_run.main(["legs"]) == 0
    assert [result_of(legs_box, leg)["status"] for leg in ("grok", "sage", "claude")] == ["ok", "bad-shape", "ok"]
    assert (result_of(legs_box, "grok")["answer"], result_of(legs_box, "claude")["answer"]) == ([FINDING], CLAUDE_ANSWER)
    prompts = {call["args"][3]: call["args"][1] for call in legs_cli(grok=[], sage=[], claude=[]) if "couldn't be used" in call["args"][1]}
    assert prompts["grok-code-fast-1"].startswith("THE PROMPT grok.md é\n") and "keys severity, file, line and explanation, and no" in prompts["grok-code-fast-1"]
    assert "no JSON array" in prompts["gpt-5.5"] and "keys findings, earlier, blast_radius, unread and summary" in prompts["claude-opus-5.5"]


# ---- support ----

SUPPORT_ANSWER = {
    "verdict": "NEEDS_REPORTER_INFO", "confidence": "likely", "reply": "Could you attach the diagnostics file?", "providers": ["sonos"],
    "state": "waiting-for-user", "duplicate_of": None, "ping_codeowners": False, "team_took_over": False,
    "status": {"summary": "Waiting for the diagnostics", "waiting_on": "reporter", "cause": None}, "reproduce": None, "summary": "Asked for diagnostics"}
REVISED = {**SUPPORT_ANSWER, "reply": "Thanks! Could you attach the diagnostics file?"}
PROVIDERS = "# Providers\n\nNamed in the report: sonos, foo\n\n## sonos\n\n- Documentation: none\n\n## Community provider\n\n- Foo (foo) is a community provider.\n"


def checked(verdict, reason="r", text=None):
    return json.dumps({"verdict": verdict, "reason": reason, "text": text})


@pytest.fixture
def support_box(tmp_path, monkeypatch):
    """/opt/bot with the two prompts, a box as support_gather.py fills it, and BOT_OUT. Returns the folder."""
    for name in ("opt", "box", "out"):
        (tmp_path / name).mkdir(exist_ok=True)
    for name in ("support.md", "support-check.md"):
        (tmp_path / "opt" / name).write_text(f"THE PROMPT {name} é", encoding="utf-8")
    (tmp_path / "box/request.json").write_text(json.dumps({"issue": 42, "event": "new", "request_id": "support-42-new-0123456789ab", "comments": [],
                                                            "requested_by": None}))
    (tmp_path / "box/provider.md").write_text(PROVIDERS)
    (tmp_path / "box/releases.md").write_text("Not available this run.\n")
    (tmp_path / "box/model.txt").write_text("claude-opus-5.5")
    (tmp_path / "box/check-model.txt").write_text("gpt-sol-6.1")
    monkeypatch.setattr(sandbox_run, "__file__", str(tmp_path / "opt/sandbox_run.py"))
    monkeypatch.setenv("BOT_OUT", str(tmp_path / "out"))
    monkeypatch.chdir(tmp_path / "box")
    return tmp_path


@pytest.fixture
def support_runs(support_box, monkeypatch):
    """A run that gives the results it's told to, in turn, and keeps how it was called and the draft the check saw."""
    calls, results = [], []

    def run(prompt, box, out, model, seconds, check, name):
        draft, first = box / "draft.json", box / "first-check.json"
        calls.append({"prompt": prompt, "box": box.resolve(), "out": out, "model": model, "seconds": seconds, "check": check, "name": name,
                      "draft": json.loads(draft.read_text()) if draft.exists() else None,
                      "first_check": json.loads(first.read_text()) if first.exists() else None,
                      "there": [path.name for path in out.iterdir()], "result": json.loads((out.parent / "result.json").read_text())})
        return {"seconds": 1.0, "credits": 2.0, **results.pop(0)}

    monkeypatch.setattr(sandbox_run, "run", run)

    def answer(*given):
        # A run's own result has a status word; anything else is an answer
        results.extend(one if isinstance(one.get("status"), str) else {"status": "ok", "answer": one} for one in given)
        code = sandbox_run.main(["support"])
        return code, json.loads((support_box / "out/result.json").read_text()), calls

    return answer


def test_support_posts_what_the_check_lets_through(support_runs, support_box):
    code, result, calls = support_runs(SUPPORT_ANSWER, {"verdict": "post", "reason": "Fine.", "text": None, "evidence": []})
    assert code == 0 and result["status"] == "ok" and result["answer"] == SUPPORT_ANSWER
    assert result["check"] == {"verdict": "post", "reason": "Fine.", "status": "ok"} and result["credits"] == 4.0 and result["seconds"] >= 0
    assert set(result) == {"status", "answer", "first_reply", "check", "seconds", "credits"} and result["first_reply"] is None
    writer, check = calls
    out = support_box / "out"
    assert (writer["prompt"], writer["model"], writer["seconds"], writer["out"], writer["name"]) == ("THE PROMPT support.md é", "claude-opus-5.5", 480, out / "writer", "writer")
    assert (check["prompt"], check["model"], check["seconds"], check["out"], check["name"]) == ("THE PROMPT support-check.md é", "gpt-sol-6.1", 600, out / "check", "check")
    assert writer["box"] == check["box"] == (support_box / "box").resolve()
    # The check reads the box and the writer's answer; and until the end, a sandbox killed meanwhile has crashed
    assert (writer["draft"], check["draft"]) == (None, SUPPORT_ANSWER)
    assert writer["there"] == check["there"] == [] and writer["result"] == check["result"] == {"status": "crash", "error": None}


def test_the_writers_answer_is_checked_against_the_providers_of_the_box(support_runs):
    post = {"verdict": "post", "reason": "r", "text": None, "evidence": []}
    _, _, calls = support_runs(SUPPORT_ANSWER, post)
    writer, check = calls
    assert writer["check"](SUPPORT_ANSWER) == [] and writer["check"]({**SUPPORT_ANSWER, "providers": ["foo"]})
    assert writer["check"]({**SUPPORT_ANSWER, "verdict": "DUPLICATE", "duplicate_of": 42}) and not writer["check"]({**SUPPORT_ANSWER, "verdict": "DUPLICATE", "duplicate_of": 7})
    assert check["check"](post) == [] and check["check"]({"verdict": "maybe", "reason": "r", "text": None})


def test_mismatched_release_forces_revision_then_hold(support_runs, support_box):
    (support_box / "box/releases.md").write_text("\n## 2.11.0 (stable, 2026-12-16) [later]\n\n> Add Sendspin over Chromecast\n")
    answer = {**SUPPORT_ANSWER, "reply": "Enable Sendspin over Chromecast."}
    post = {"verdict": "post", "reason": "OK", "text": None,
            "evidence": [{"use": "now", "tag": "2.11.0", "quote": "Add Sendspin over Chromecast"}]}
    _, result, calls = support_runs(answer, post, answer, post)
    assert len(calls) == 4 and result["check"]["verdict"] == "hold"
    assert "release evidence" in calls[2]["prompt"]


def test_a_check_that_holds_holds_at_once(support_runs):
    code, result, calls = support_runs(SUPPORT_ANSWER, {"verdict": "hold", "reason": "The thread is heated.", "text": None})
    assert code == 0 and result["check"] == {"verdict": "hold", "reason": "The thread is heated.", "status": "ok"} and result["answer"] == SUPPORT_ANSWER
    assert len(calls) == 2 and result["first_reply"] is None


def test_a_revision_is_written_once_and_checked_again(support_runs, support_box):
    code, result, calls = support_runs(SUPPORT_ANSWER, {"verdict": "revise", "reason": "Say thanks.", "text": "Thanks! Could you ..."}, REVISED,
                                       {"verdict": "post", "reason": "Fine now.", "text": None, "evidence": []})
    assert code == 0 and result["answer"] == REVISED and result["check"] == {"verdict": "post", "reason": "Fine now.", "status": "ok"} and result["credits"] == 8.0
    assert result["first_reply"] == SUPPORT_ANSWER["reply"]
    rewrite, recheck = calls[2:]
    assert rewrite["prompt"].startswith("THE PROMPT support.md é\n") and "Say thanks." in rewrite["prompt"] and "Thanks! Could you ..." in rewrite["prompt"]
    assert (rewrite["model"], rewrite["seconds"], rewrite["out"], rewrite["name"]) == ("claude-opus-5.5", 480, support_box / "out/rewrite", "rewrite")
    assert (recheck["prompt"], recheck["model"], recheck["seconds"], recheck["out"]) == ("THE PROMPT support-check.md é", "gpt-sol-6.1", 600, support_box / "out/recheck")
    assert rewrite["draft"] == SUPPORT_ANSWER and recheck["draft"] == REVISED
    # Only the recheck reads what the first check asked for
    assert [call["first_check"] for call in calls] == [None, None, None, {"reason": "Say thanks."}]


@pytest.mark.parametrize("second", ["revise", "hold"])
def test_after_a_revision_only_post_posts(support_runs, second):
    _, result, calls = support_runs(SUPPORT_ANSWER, {"verdict": "revise", "reason": "a", "text": None}, REVISED, {"verdict": second, "reason": "b", "text": None})
    assert result["check"] == {"verdict": "hold", "reason": "b", "status": "ok"} and result["answer"] == REVISED and len(calls) == 4
    assert result["first_reply"] == SUPPORT_ANSWER["reply"]


@pytest.mark.parametrize("status", ["timeout", "exit", "no-json", "bad-shape"])
def test_a_revision_that_fails_holds_the_first_answer(support_runs, status):
    code, result, calls = support_runs(SUPPORT_ANSWER, {"verdict": "revise", "reason": "a", "text": None}, {"status": status, "answer": None})
    assert code == 0 and result["answer"] == SUPPORT_ANSWER and result["check"] == {"verdict": "hold", "reason": "a", "status": "ok"} and len(calls) == 3
    assert result["first_reply"] is None


def failed_check(status):
    """A check's own result for status, and the check the support result then has: an exit says why."""
    why = {"reason": "rate-limited"} if status == "exit" else {}
    return ({"status": status, "answer": None, **why},
            {"verdict": "hold", "reason": "The check gave no usable answer.", "status": status, **({"exit_reason": "rate-limited"} if why else {})})


@pytest.mark.parametrize("status", ["timeout", "exit", "no-json", "bad-shape"])
def test_a_check_that_fails_holds(support_runs, status):
    failed, check = failed_check(status)
    code, result, calls = support_runs(SUPPORT_ANSWER, failed)
    assert code == 0 and result["answer"] == SUPPORT_ANSWER and len(calls) == 2
    assert result["check"] == check


@pytest.mark.parametrize("status", ["timeout", "exit", "no-json", "bad-shape"])
def test_a_recheck_that_fails_says_so(support_runs, status):
    failed, check = failed_check(status)
    _, result, calls = support_runs(SUPPORT_ANSWER, {"verdict": "revise", "reason": "a", "text": None}, REVISED, failed)
    assert result["check"] == check and len(calls) == 4


@pytest.mark.parametrize("status", ["timeout", "exit", "no-json", "bad-shape"])
def test_a_writer_that_fails_has_no_answer_and_no_check(support_runs, status):
    code, result, calls = support_runs({"status": status, "answer": None, **({"reason": "rate-limited"} if status == "exit" else {})})
    assert code == 1 and (result["status"], result["answer"], result["check"], result["first_reply"], len(calls)) == (status, None, None, None, 1)
    assert result.get("reason") == ("rate-limited" if status == "exit" else None)


def test_support_credits_that_arent_known_are_none(support_runs):
    _, result, _ = support_runs(SUPPORT_ANSWER, {"status": "ok", "answer": {"verdict": "post", "reason": "r", "text": None, "evidence": []}, "credits": None})
    assert result["credits"] is None


@pytest.mark.parametrize("missing", ["request.json", "provider.md", "model.txt", "check-model.txt"])
def test_a_support_box_without_its_files_crashes(support_box, monkeypatch, missing):
    monkeypatch.setattr(sandbox_run, "run", lambda *args, **more: pytest.fail("ran"))
    (support_box / "box" / missing).unlink()
    assert sandbox_run.main(["support"]) == 1
    assert json.loads((support_box / "out/result.json").read_text()) == {"status": "crash", "error": "FileNotFoundError"}


@pytest.fixture
def sandbox_fake_cli(fake_cli, support_box):
    """The stand-in CLI, run by the support command in its box."""
    return fake_cli


@linux
def test_check_revise_then_hold_means_hold(sandbox_fake_cli, support_box):
    sandbox_fake_cli.answers = [json.dumps(SUPPORT_ANSWER), checked("revise", "Say thanks."), "Here: " + json.dumps(REVISED), checked("revise", "Still not.")]
    assert sandbox_run.main(["support"]) == 0
    result = json.loads((support_box / "out/result.json").read_text())
    assert result["check"] == {"verdict": "hold", "reason": "Still not.", "status": "ok"} and result["answer"] == REVISED
    assert result["first_reply"] == SUPPORT_ANSWER["reply"]
    assert len(sandbox_fake_cli.prompts) == 4 and "Say thanks." in sandbox_fake_cli.prompts[2]
    assert [call["args"][3] for call in sandbox_fake_cli.calls] == ["claude-opus-5.5", "gpt-sol-6.1"] * 2
    assert [Path(call["env"]["HOME"]).name for call in sandbox_fake_cli.calls] == ["bot-writer1", "bot-check1", "bot-rewrite1", "bot-recheck1"]
    assert json.loads((support_box / "box/draft.json").read_text()) == REVISED


@linux
def test_writer_bad_shape_twice_is_bad_shape_and_no_check_runs(sandbox_fake_cli, support_box):
    sandbox_fake_cli.answers = [json.dumps({**SUPPORT_ANSWER, "providers": ["foo"]}), json.dumps({**SUPPORT_ANSWER, "verdict": "REPRODUCED"}),
                                checked("post")]
    assert sandbox_run.main(["support"]) == 1
    result = json.loads((support_box / "out/result.json").read_text())
    assert (result["status"], result["answer"], result["check"]) == ("bad-shape", None, None)
    assert len(sandbox_fake_cli.prompts) == 2 and "providers must be" in sandbox_fake_cli.prompts[1]
    assert not (support_box / "box/draft.json").exists()


# ---- the scripts ----

def unix(path):
    """A file's bytes as they're in git, whatever line endings the checkout has."""
    return path.read_bytes().replace(b"\r\n", b"\n")


def test_wipe_is_the_reviewed_file():
    assert hashlib.sha256(unix(HERE / "wipe.sh")).hexdigest() == "b039e9610c5383de61ba86e6080a8e67e7f6c0a126f0c380736cc35233835c1c"


@linux
@pytest.mark.parametrize("given", [{}, {"GITHUB_ACTIONS": "true", "RUNNER_ENVIRONMENT": "self-hosted"}], ids=["nowhere", "self-hosted"])
def test_wipe_refuses_to_run_anywhere_else(tmp_path, given):
    (tmp_path / "wipe.sh").write_bytes(unix(HERE / "wipe.sh"))
    done = subprocess.run(["bash", tmp_path / "wipe.sh"], env={"PATH": os.environ["PATH"], **given}, capture_output=True, text=True)
    assert (done.returncode, done.stdout) == (2, "wipe: refused\n")


# Stand-ins that say what they were asked. FAILS: the command that fails, with a word on stderr that mustn't be printed.
# MOVES: only what has this in its name is really moved. A container is there until docker rm, or, with STAYS, for good;
# with NONE, never. PS_FAILS: which of the calls of docker ps fails.
STAND_IN = r"""#!/bin/bash
name=${0##*/}
printf '%s %s\n' "$name" "$*" >> "$SAID"
if [ "$name $1" = "docker ps" ]; then
  if [ -z "${NONE:-}" ] && [ ! -e "$SAID.gone" ]; then echo 0123abcd; fi
  if [ "$(grep -c '^docker ps ' "$SAID")" = "${PS_FAILS:-}" ]; then echo EVIL >&2; exit 1; fi
fi
if [ "$name $1" = "docker rm" ] && [ -z "${STAYS:-}" ]; then touch "$SAID.gone"; fi
if [ "$name $1" = "${FAILS:-}" ]; then echo "EVIL $*" >&2; exit 1; fi
if [ "$name $1" = "sudo mv" ] && [ -n "${MOVES:-}" ] && [[ $2 == *$MOVES* ]]; then exec /bin/mv "$2" "$3"; fi
exit 0
"""


class After:
    """sandbox_after.sh with a docker and a sudo that do nothing, and what AWF may have kept in /tmp."""

    def __init__(self, folder):
        self.folder, self.mark = folder, uuid.uuid4().hex
        (folder / "tools").mkdir()
        for name in ("docker", "sudo"):
            (folder / "tools" / name).write_text(STAND_IN)
            (folder / "tools" / name).chmod(0o755)
        (folder / "bot").mkdir()
        for name in ("sandbox_after.sh", "sandbox_check.py"):
            (folder / "bot" / name).write_bytes(unix(HERE / name))
        (folder / "said").write_text("")
        self.env = {"PATH": f"{folder / 'tools'}:{os.environ['PATH']}", "SAID": str(folder / "said")}
        for name in ("OUT", "LOGS", "HOME", "BOX"):
            self.env[f"BOT_{name}"] = str(folder / name)
            (folder / name).mkdir()
        self.kept = [Path("/tmp") / pattern.replace("*", self.mark) for pattern in (
            "awf-agent-*", "awf-audit-*", "awf-*-chroot-home", "squid-logs-*", "api-proxy-logs-*")]
        for path in self.kept:
            path.mkdir()

    def run(self, **env):
        done = subprocess.run(["bash", self.folder / "bot/sandbox_after.sh"], env={**self.env, **env}, capture_output=True, text=True)
        return done.returncode, done.stdout, done.stderr

    @property
    def said(self):
        return (self.folder / "said").read_text().splitlines()

    def clean(self):
        for path in Path("/tmp").glob(f"*{self.mark}*"):
            if path.is_dir() and not path.is_symlink():
                shutil.rmtree(path)
            else:
                path.unlink()


@pytest.fixture
def after(tmp_path):
    stand_in = After(tmp_path)
    yield stand_in
    stand_in.clean()


CLEAN = "token-shape: not found\n"


def broken(*words):
    return "".join(f"sandbox-after: broken ({word})\n" for word in words)


@linux
def test_after_the_token_step_awfs_containers_go_and_what_it_kept_is_searched(after):
    assert after.run() == (0, CLEAN, "")
    assert after.said[:3] == ["docker ps -aq --filter name=awf-", "docker rm -f 0123abcd", "docker ps -aq --filter name=awf-"]
    for path in after.kept:
        assert f"sudo mv {path} {after.env['BOT_LOGS']}/" in after.said
    removed = [line for line in after.said if line.startswith("sudo rm -rf /tmp/awf-")]
    assert len(removed) == 1 and after.said.index(removed[0]) > max(n for n, line in enumerate(after.said) if line.startswith("sudo mv"))
    folders = " ".join(after.env[f"BOT_{name}"] for name in ("OUT", "LOGS", "HOME", "BOX"))
    assert after.said[-1] == f"sudo chown -hR {os.getuid()}:{os.getgid()} {folders}"


@linux
@pytest.mark.parametrize("name", ["OUT", "LOGS", "HOME", "BOX"])
def test_after_the_token_step_a_token_anywhere_fails(after, name):
    (Path(after.env[f"BOT_{name}"]) / "file").write_text(PAT)
    assert after.run() == (1, "token-shape: found (pat)\n", "")


@linux
@pytest.mark.parametrize("at", range(5))
def test_a_token_in_what_awf_kept_fails(after, at):
    (after.kept[at] / "file").write_text(PAT)
    assert after.run(MOVES=after.mark) == (1, "token-shape: found (pat)\n", "")


@linux
@pytest.mark.parametrize("command", ["sudo mv", "sudo rm", "sudo chown"])
def test_a_command_that_fails_fails_the_step_and_the_rest_is_still_done(after, command):
    assert after.run(FAILS=command) == (1, CLEAN + broken(command.split()[1]), "")
    for other in ("docker ps", "docker rm", "sudo mv", "sudo rm", "sudo chown"):
        assert any(line.startswith(other + " ") for line in after.said)


@linux
def test_every_word_is_said_once(after):
    (Path("/tmp") / f"squid-logs-x{after.mark}").write_text("x")
    (after.folder / "tools/sudo").write_text("#!/bin/bash\nexit 1\n")
    assert after.run(STAYS="1") == (1, CLEAN + broken("docker", "mv", "rm", "chown", "kept"), "")


@linux
def test_no_containers_is_fine(after):
    assert after.run(NONE="1") == (0, CLEAN, "")
    assert not any(line.startswith("docker rm") for line in after.said)


@linux
def test_only_whether_the_containers_are_gone_counts(after):
    assert after.run(FAILS="docker rm") == (0, CLEAN, "")


@linux
@pytest.mark.parametrize("fails", ["", "docker rm"])
def test_a_container_that_is_still_there_fails_the_step(after, fails):
    assert after.run(STAYS="1", FAILS=fails) == (1, CLEAN + broken("docker"), "")


@linux
@pytest.mark.parametrize("which", ["1", "2"])
@pytest.mark.parametrize("none", ["", "1"])
def test_containers_that_cant_be_listed_fail_the_step(after, which, none):
    assert after.run(PS_FAILS=which, NONE=none) == (1, CLEAN + broken("docker"), "")
    assert any(line.startswith("sudo chown ") for line in after.said)


@linux
def test_a_kept_folder_that_cant_be_moved_fails_the_step(after):
    (after.kept[3] / "file").write_text(PAT)
    assert after.run(FAILS="sudo mv") == (1, CLEAN + broken("mv"), "")


@linux
@pytest.mark.parametrize("at", range(5))
def test_one_kept_folder_that_cant_be_moved_is_enough(after, at):
    # The name is taken in the folder it's to be moved to
    taken = Path(after.env["BOT_LOGS"]) / after.kept[at].name
    taken.mkdir()
    (taken / "file").write_text("x")
    (after.kept[at] / "file").write_text(PAT)
    assert after.run(MOVES=after.mark) == (1, CLEAN + broken("mv"), "")


@linux
@pytest.mark.parametrize("pattern", ["awf-agent-*", "awf-audit-*", "awf-*-chroot-home", "squid-logs-*", "api-proxy-logs-*"])
@pytest.mark.parametrize("what", ["file", "link", "dangling link", "pipe"])
def test_what_awf_kept_that_isnt_a_folder_fails_the_step(after, pattern, what):
    path = Path("/tmp") / pattern.replace("*", "x" + after.mark)
    if what == "file":
        path.write_text(PAT)
    elif what == "pipe":
        os.mkfifo(path)
    else:
        path.symlink_to(after.env["BOT_OUT"] if what == "link" else after.folder / "nowhere")
    assert after.run() == (1, CLEAN + broken("kept"), "")
    assert not any(line.startswith(f"sudo mv {path} ") for line in after.said)


@linux
def test_a_step_that_failed_still_says_what_the_search_found(after):
    (Path(after.env["BOT_OUT"]) / "file").write_text(PAT)
    assert after.run(FAILS="sudo mv") == (1, "token-shape: found (pat)\n" + broken("mv"), "")


# ---- the action ----

def part(name):
    return ACTION.read_text(encoding="utf-8").split(f"- name: {name}\n", 1)[1].split("\n    - name: ", 1)[0]


def step(name):
    """The shell of one of the action's steps."""
    return textwrap.dedent(part(name).split("run: |\n", 1)[1])


def shell(tmp_path, name, env=None, tools=None):
    """Runs a step of the action as the runner would, with stand-ins for these programs. What the step gets from the pins is there."""
    (tmp_path / "tools").mkdir(exist_ok=True)
    (tmp_path / "temp").mkdir(exist_ok=True)
    for tool, body in (tools or {}).items():
        # Never written twice: what an earlier step left running may be using it
        if not (tmp_path / "tools" / tool).exists():
            (tmp_path / "tools" / tool).write_text("#!/bin/bash\n" + body)
            (tmp_path / "tools" / tool).chmod(0o755)
    pins = dict(re.findall(r"^\s+([a-z-]+)=(\S+)$", part("The reviewed versions"), re.M))
    given = {key: pins[value] for key, value in re.findall(r"^\s+([A-Z_]+): \$\{\{ steps\.pins\.outputs\.([a-z-]+) \}\}$", part(name), re.M)}
    given.update(re.findall(r"^\s+([A-Z0-9_]+): ([^$\s]\S*)$", part(name).split("run: |")[0], re.M))
    environment = {"PATH": f"{tmp_path / 'tools'}:{os.environ['PATH']}", "RUNNER_TEMP": str(tmp_path / "temp"), **given, **(env or {})}
    return subprocess.run(["bash", "--noprofile", "--norc", "-e", "-o", "pipefail", "-c", step(name)], env=environment, capture_output=True, text=True, timeout=60)


DIGESTS = {"squid": "sha256:3732a96808bb4060940e60116375f0ac1e73abfb4dbb406721f7686295a7fee1",
           "agent": "sha256:3eaf880ea9153e69b9aa6adb18a0dfd797c0bcaa3c98d7e2b4a344eeb4841c36",
           "api-proxy": "sha256:7747f24af54266e724af4efb6bef5bf76ca9fbb4eeae845c9099dbf6e22b0e68"}


def test_the_action_has_the_reviewed_pins():
    text = ACTION.read_text(encoding="utf-8")
    pins = dict(re.findall(r"^\s+([a-z-]+)=(sha256:\S+)$", part("The reviewed versions"), re.M))
    assert pins == DIGESTS
    assert "AWF_SHA256: 9c2bc3fc1f4a74b675bd085332d1aa1221406b216091f727bb382e4a1b723d91" in text
    assert "COPILOT_URL: https://registry.npmjs.org/@github/copilot-linux-x64/-/copilot-linux-x64-1.0.116.tgz\n" in text
    assert "COPILOT_SHA512: 879760f25fb5f27b6887f0faedbd92e381b3692b7a8738547749938ab7b4e614e65c1a92f10b6c8cc7b08012f4d414dd4875e21b3361524493f4ab11f7030312\n" in text
    assert re.findall(r"uses: (\S+)", text) == ["github/gh-aw-firewall@07ed7602c638560001bed1aa78ca8604554a1cec"] * 3
    assert "secrets." not in text and "\ninputs:" not in text and "cache" not in text.lower()


def test_awf_is_tried_three_times_and_only_the_last_failure_counts():
    tries = [part(name) for name in ("Install AWF", "Install AWF, second try", "Install AWF, third try")]
    assert ["continue-on-error: true" in one for one in tries] == [True, True, False]
    assert ["if: steps.awf1.outcome == 'failure'" in tries[1], "if: steps.awf2.outcome == 'failure'" in tries[2], "if:" in tries[0]] == [True, True, False]
    assert ["id: awf1" in tries[0], "id: awf2" in tries[1], "id: awf3" in tries[2]] == [True] * 3
    assert all("version: v0.29.19" in one for one in tries)


def test_the_tag_comes_from_the_try_that_worked_and_only_once_checked():
    text = ACTION.read_text(encoding="utf-8")
    assert ("IMAGE_TAG: ${{ steps.awf1.outcome == 'success' && steps.awf1.outputs.image-tag || "
            "steps.awf2.outcome == 'success' && steps.awf2.outputs.image-tag || steps.awf3.outputs.image-tag }}") in part(CHECK_STEP)
    assert "value: ${{ steps.check.outputs.image-tag }}" in text and "id: check" in part(CHECK_STEP)


def test_the_images_are_started_before_the_rest_is_installed_and_checked_last():
    names = re.findall(r"^    - name: (.+)$", ACTION.read_text(encoding="utf-8"), re.M)
    assert names == ["The reviewed versions", SCRIPTS_STEP, PULL_STEP, "Install AWF", "Install AWF, second try", "Install AWF, third try", CHECK_STEP, CLI_STEP, WAIT_STEP]


CHECK_STEP = "Check that AWF and its images are the reviewed ones"
PULL_STEP = "Remove the AWF images that aren't ours and start pulling ours"
WAIT_STEP = "Wait for the images and check that they are ours"
SCRIPTS_STEP = "Install the scripts where only root can write"
CLI_STEP = "Install the Copilot CLI"


def awf_check(tmp_path, tag, binary=b"reviewed", first=None):
    awf = tmp_path / "temp/awf-bin/awf"
    awf.parent.mkdir(parents=True)
    awf.write_bytes(binary)
    awf.chmod(0o755)
    (tmp_path / "output").write_text("")
    env = {"IMAGE_TAG": tag, "AWF_SHA256": hashlib.sha256(b"reviewed").hexdigest(), "GITHUB_OUTPUT": str(tmp_path / "output"),
           "PATH": f"{first or awf.parent}:{awf.parent}:{os.environ['PATH']}"}
    return shell(tmp_path, CHECK_STEP, env).returncode, (tmp_path / "output").read_text()


def tag_of(**other):
    pins = {**DIGESTS, **{name.replace("_", "-"): digest for name, digest in other.items()}}
    return "0.29.19," + ",".join(f"{name}={digest}" for name, digest in pins.items())


NOUGHT = "sha256:" + "0" * 64


@linux
def test_the_reviewed_awf_gives_its_tag(tmp_path):
    tag = tag_of(agent_act=NOUGHT)
    assert awf_check(tmp_path, tag) == (0, f"image-tag={tag}\n")


@linux
@pytest.mark.parametrize("tag, binary", [
    (tag_of(), b"other"), (tag_of(squid=NOUGHT), b"reviewed"), (tag_of(agent=NOUGHT), b"reviewed"), (tag_of(api_proxy=NOUGHT), b"reviewed"),
    (f"{tag_of()},squid={NOUGHT}", b"reviewed"), (tag_of().replace("0.29.19", "0.29.20"), b"reviewed"), ("", b"reviewed"), ("0.29.19", b"reviewed")], ids=range(8))
def test_another_awf_is_refused_and_gives_no_tag(tmp_path, tag, binary):
    code, output = awf_check(tmp_path, tag, binary)
    assert code != 0 and output == ""


@linux
def test_another_awf_that_comes_first_is_refused(tmp_path):
    (tmp_path / "before").mkdir()
    (tmp_path / "before/awf").write_text("#!/bin/bash\n")
    (tmp_path / "before/awf").chmod(0o755)
    assert awf_check(tmp_path, tag_of(), first=tmp_path / "before")[0] != 0


DOCKER = r"""printf '%s\n' "$*" >> "$SAID"
case "$1 $2" in
  "image ls") if [ "$*" = "image ls -aq --no-trunc" ]; then echo sha256:2; [ -z "${LIST_FAILS:-}" ]; exit; fi
    if [ -n "${FOREIGN:-}" ] && [ ! -e "$SAID.gone" ]; then echo sha256:1; fi ;;
  "image rm") [ -n "${STAYS:-}" ] || touch "$SAID.gone" ;;
  "pull -q") [ -z "${SLOW:-}" ] || /bin/sleep 0.5
    if [[ $3 == */${BAD:-nothing}@* ]] && [ "$(grep -cxF -- "$*" "$SAID")" -le "${FAILS:-9}" ]; then exit 1; fi ;;
  "image inspect") if [ "$3" = --format ]; then if [[ $4 == *RepoTags* ]]; then printf '%s\n' "${TAGS:-}"; fi; if [[ $4 == *RepoDigests* ]]; then printf '%s\n' "$THERE"; fi; [ -z "${INSPECT_FAILS:-}" ]; exit; fi
    if [[ $3 == *@* ]]; then [[ $3 != */${MISSING:-nothing}@* ]]; else [ -n "${REPAIR:-}" ]; fi ;;
esac
"""


OURS = [f"ghcr.io/github/gh-aw-firewall/{name}@{digest}" for name, digest in DIGESTS.items()]


class Images:
    """Runs the two steps of the action that have to do with the images, with a docker that only says what it was asked."""

    def __init__(self, folder):
        self.folder = folder
        (folder / "said").write_text("")

    def run(self, name, **env):
        # Short waits, so that a step's clock runs fast
        return shell(self.folder, name, {"SAID": str(self.folder / "said"), "THERE": "\n".join(OURS), **env}, {"docker": DOCKER, "sleep": "exec /bin/sleep 0.02\n"}).returncode == 0

    def both(self, **env):
        return self.run(PULL_STEP, **env) and self.run(WAIT_STEP, **env)

    @property
    def said(self):
        return (self.folder / "said").read_text().splitlines()

    @property
    def pulls(self):
        return [line for line in self.said if line.startswith("pull")]


@pytest.fixture
def images(tmp_path):
    return Images(tmp_path)


@linux
def test_foreign_images_go_first_and_ours_are_pulled_by_digest(images):
    assert images.both(FOREIGN="1")
    assert sorted(images.pulls) == [f"pull -q ghcr.io/github/gh-aw-firewall/{name}@{digest}" for name, digest in sorted(DIGESTS.items())]
    assert images.said.index("image rm -f sha256:1") < images.said.index(images.pulls[0])


@linux
def test_every_image_is_looked_for_by_its_digest(images):
    assert images.both()
    for name, digest in DIGESTS.items():
        assert f"image inspect ghcr.io/github/gh-aw-firewall/{name}@{digest}" in images.said


@linux
def test_foreign_images_that_stay_are_refused(images):
    assert not images.run(PULL_STEP, FOREIGN="1", STAYS="1")
    assert images.pulls == []


@linux
def test_the_pulls_run_in_the_background_and_are_waited_for(images):
    began = time.monotonic()
    assert images.run(PULL_STEP, SLOW="1") and time.monotonic() - began < 0.4
    assert images.run(WAIT_STEP) and time.monotonic() - began > 0.5


@linux
@pytest.mark.parametrize("name", sorted(DIGESTS))
def test_a_pull_is_tried_three_times_and_then_fails_the_job(images, name):
    assert not images.both(BAD=name)
    assert sum(f"/{name}@" in line for line in images.pulls) == 3


@linux
def test_a_pull_that_works_on_the_third_try_is_enough(images):
    assert images.both(BAD="agent", FAILS="2")


@linux
@pytest.mark.parametrize("name", sorted(DIGESTS))
def test_an_image_that_isnt_there_fails_the_job(images, name):
    assert not images.both(MISSING=name)


@linux
def test_the_repair_image_by_its_tag_fails_the_job(images):
    assert not images.both(REPAIR="1")
    assert "image inspect ghcr.io/github/gh-aw-firewall/agent:0.29.19" in images.said


@linux
@pytest.mark.parametrize("extra", [f"ghcr.io/github/gh-aw-firewall/agent@{NOUGHT}", f"ghcr.io/github/gh-aw-firewall/cli-proxy@{NOUGHT}"], ids=range(2))
def test_an_awf_image_more_fails_the_job(images, extra):
    assert not images.both(THERE="\n".join([*OURS, extra]))


@linux
@pytest.mark.parametrize("tag", ["agent:0.29.19", "agent-act:0.29.19", "squid:latest"])
def test_an_awf_image_with_a_tag_fails_the_job(images, tag):
    assert not images.both(TAGS=f"docker.io/library/alpine:3\nghcr.io/github/gh-aw-firewall/{tag}")


@linux
def test_images_of_others_dont_matter(images):
    assert images.both(THERE="\n".join([*reversed(OURS), f"ubuntu@{NOUGHT}", ""]), TAGS="docker.io/library/alpine:3\nubuntu:24.04")


@linux
@pytest.mark.parametrize("there", ["", *("\n".join(OURS[:at] + OURS[at + 1:]) for at in range(3))], ids=range(4))
def test_an_awf_image_less_fails_the_job(images, there):
    assert not images.both(THERE=there)


@linux
@pytest.mark.parametrize("what", ["LIST_FAILS", "INSPECT_FAILS"])
def test_images_that_cant_be_listed_fail_the_job(images, what):
    assert not images.both(**{what: "1"})


@linux
def test_pulls_that_never_end_fail_the_job(images):
    (images.folder / "temp/awf-pulls").mkdir(parents=True)
    assert not images.run(WAIT_STEP)


@linux
def test_the_scripts_go_where_only_root_can_write(tmp_path):
    (tmp_path / "said").write_text("")
    done = shell(tmp_path, SCRIPTS_STEP, {"SAID": str(tmp_path / "said"), "GITHUB_ACTION_PATH": str(ACTION.parent)}, {"sudo": 'printf "%s\\n" "$*" >> "$SAID"\n'})
    assert done.returncode == 0
    said = (tmp_path / "said").read_text().splitlines()
    assert said[0] == "install -d -o root -g root -m 755 /opt/bot"
    words = said[1].split()
    assert words[:7] == ["install", "-o", "root", "-g", "root", "-m", "444"] and words[-1] == "/opt/bot/" and len(said) == 2
    scripts = ("sandbox_run.py", "sandbox_check.py", "sandbox_after.sh", "wipe.sh", "respond_answer.py", "review_answer.py", "summary_answer.py",
               "support_answer.py")
    prompts = ("respond.md", "grok.md", "sage.md", "review.md", "judge.md", "summarise.md", "support.md", "support-check.md")
    assert [os.path.realpath(path) for path in words[7:-1]] == [str(HERE / name) for name in scripts] + [str(HERE.parent / ".github/prompts" / name) for name in prompts]


def test_the_sandbox_gets_every_module_and_prompt_its_commands_read():
    """What sandbox_run.py imports beside itself, and the prompts it reads beside itself, are what the action installs."""
    source = (HERE / "sandbox_run.py").read_text(encoding="utf-8")
    imported = set(re.findall(r"^\s+from (\w+) import", source, re.M))
    named = set(re.findall(r'"([\w-]+\.md)"', source))
    read = {name for name in named if (HERE.parent / ".github/prompts" / name).exists()}
    installed = ACTION.read_text(encoding="utf-8")
    assert imported == {"respond_answer", "review_answer", "summary_answer", "support_answer"}
    assert read == {"respond.md", "judge.md", "grok.md", "sage.md", "review.md", "summarise.md", "support.md", "support-check.md"}
    # The rest are the box's
    assert named - read == {"memory-index.md", "provider.md", "releases.md"}
    assert all(f'"$scripts/{name}.py"' in installed for name in imported)
    assert all(f'prompts/{name}"' in installed for name in read)


def install_cli(tmp_path, good=True, fails=0):
    """Runs the step with a curl that fails so often before it gives the archive. Returns whether it passed, and what was called."""
    (tmp_path / "said").write_text("")
    tools = {"curl": f'echo curl >> "$SAID"\n[ "$(grep -c curl "$SAID")" -gt {fails} ] || exit 22\nwhile [ $# -gt 1 ]; do [ "$1" != -o ] || printf archive > "$2"; shift; done\n',
             "sudo": 'printf "sudo %s\\n" "$*" >> "$SAID"\n', "sleep": "exit 0\n"}
    env = {"SAID": str(tmp_path / "said"), "COPILOT_SHA512": hashlib.sha512(b"archive" if good else b"other").hexdigest()}
    return shell(tmp_path, CLI_STEP, env, tools).returncode == 0, (tmp_path / "said").read_text().splitlines()


@linux
@pytest.mark.parametrize("fails, works, tries", [(0, True, 1), (2, True, 3), (3, False, 3)])
def test_the_cli_is_downloaded_up_to_three_times(tmp_path, fails, works, tries):
    passed, said = install_cli(tmp_path, fails=fails)
    assert (passed, said.count("curl")) == (works, tries)


@linux
def test_a_cli_with_another_hash_isnt_unpacked(tmp_path):
    assert install_cli(tmp_path, good=False) == (False, ["curl"])


@linux
def test_the_cli_goes_where_only_root_can_write(tmp_path):
    passed, said = install_cli(tmp_path)
    assert passed and said[1:] == [
        "sudo install -d -o root -g root -m 755 /opt/bot/cli",
        f"sudo tar -xzf {tmp_path}/temp/copilot.tgz -C /opt/bot/cli --strip-components=1 --no-same-owner",
        "sudo chmod -R a+rX,go-w /opt/bot/cli", "sudo chmod 555 /opt/bot/cli/copilot"]
