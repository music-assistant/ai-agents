"""Tests of code_map.py on made-up graphs in graphify's shape; one runs graphify itself, when it's installed.
Run: python -m pytest scripts/test_code_map.py"""

import json
import os
import re
import shutil
import sys
from pathlib import Path

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import code_map  # noqa: E402

TOKEN = "gh" + "p_" + "F4k3" * 9  # made up, and put together here so no file holds a token's shape
CONTROLLER = '''class Queues:
    """Queues."""

    def play(self, item):
        """Play."""
        return self.load(item)

    def load(self, item):
        """Load."""
        return item


def helper():
    return Queues().play(1)


VALUE = 1
'''
CALLER = '''from x import helper


def start():
    helper()
    helper()
'''
TEST = '''def test_play():
    assert Queues().play(1) == 1
'''


def node(node_id, label, path, line, **more):
    return {"id": node_id, "label": label, "file_type": "code", "source_file": path, "source_location": f"L{line}", **more}


def call(source, target, path, line, also=()):
    return {"source": source, "target": target, "relation": "calls", "source_file": path, "source_location": f"L{line}",
            **({"also_seen": [{"source_file": path, "source_location": f"L{n}"} for n in also]} if also else {})}


def graph_raw():
    """controller.py's Queues with play and load, and helper; caller.py's start; a test; and what graphify adds that's no symbol."""
    c, k, t = "pkg/controller.py", "pkg/caller.py", "tests/test_controller.py"
    return {"nodes": [node("c", "controller.py", c, 1), node("q", "Queues", c, 1), node("q_play", ".play()", c, 4), node("q_load", ".load()", c, 8),
                      node("helper", "helper()", c, 13), node("k", "caller.py", k, 1), node("start", "start()", k, 4),
                      node("t", "test_controller.py", t, 1), node("t_play", "test_play()", t, 1),
                      {"id": "why", "label": "Play.", "file_type": "rationale", "source_file": c, "source_location": "L5"},
                      node("doc", "Queues", "docs/queues.md", 1), node("ext", "helper", "", 0)],
            "links": [{"source": "q", "target": "q_play", "relation": "method"}, {"source": "q", "target": "q_load", "relation": "method"},
                      call("q_play", "q_load", c, 6), call("helper", "q_play", c, 14), call("start", "helper", k, 5, also=[6]),
                      call("t_play", "q_play", t, 2), {"source": "c", "target": "q", "relation": "contains", "source_file": c, "source_location": "L1"}]}


@pytest.fixture
def box(tmp_path):
    box = tmp_path / "box"
    for path, text in {"pkg/controller.py": CONTROLLER, "pkg/caller.py": CALLER, "tests/test_controller.py": TEST}.items():
        (box / "repo" / path).parent.mkdir(parents=True, exist_ok=True)
        (box / "repo" / path).write_text(text, encoding="utf-8")
    return box


def diff_of(path, hunks, deleted=False):
    head = f"diff --git a/{path} b/{path}\n--- a/{path}\n+++ {'/dev/null' if deleted else 'b/' + path}\n"
    return head + "".join(hunks)


# ---- the diff ----

def test_a_hunk_touches_the_lines_it_adds():
    diff = diff_of("pkg/controller.py", ["@@ -4,4 +4,5 @@ class Queues:\n     def play(self, item):\n         \"\"\"Play.\"\"\"\n"
                                         "-        return self.load(item)\n+        item = item or 0\n+        return self.load(item)\n \n"])
    assert code_map.read_diff(diff) == ({"pkg/controller.py": {6, 7}}, {})


@pytest.mark.parametrize("hunk, line", [("@@ -4,3 +4,2 @@\n x\n-y\n z\n", 4), ("@@ -4,2 +4,1 @@\n x\n-y\n-z\n", 4), ("@@ -1,2 +1,1 @@\n-x\n y\n", 1)])
def test_lines_removed_and_not_replaced_touch_the_line_before_them(hunk, line):
    assert code_map.read_diff(diff_of("a.py", [hunk]))[0] == {"a.py": {line}}


def test_two_files_and_two_hunks_each_count_their_own_lines():
    diff = (diff_of("a.py", ["@@ -1,2 +1,3 @@\n x\n+y\n z\n", "@@ -10 +11 @@\n-old\n+new\n"])
            + diff_of("b.py", ["@@ -0,0 +1,2 @@\n+one\n+two\n"]))
    assert code_map.read_diff(diff)[0] == {"a.py": {2, 11}, "b.py": {1, 2}}


def test_a_line_that_looks_like_a_header_inside_a_hunk_is_a_line():
    diff = diff_of("a.py", ["@@ -1,2 +1,2 @@\n--- a/b.py\n+++ b/c.py\n x\n"])
    assert code_map.read_diff(diff)[0] == {"a.py": {1}}


def test_no_newline_at_the_end_counts_no_line():
    diff = diff_of("a.py", ["@@ -1 +1,2 @@\n-x\n\\ No newline at end of file\n+x\n+y\n"])
    assert code_map.read_diff(diff)[0] == {"a.py": {1, 2}}


def test_a_removed_definition_is_one_the_diff_adds_nowhere_in_its_file():
    diff = diff_of("a.py", ["@@ -1,6 +1,3 @@\n-def gone(x):\n-    return x\n-async def moved():\n+async def moved():\n"
                            "-class Old:\n+class New:\n     pass\n"])
    assert code_map.read_diff(diff)[1] == {"a.py": {"gone", "Old"}}


def test_a_deleted_files_definitions_are_removed():
    diff = diff_of("web/util.ts", ["@@ -1,3 +0,0 @@\n-export function pick(a) {\n-  return a\n-}\n"], deleted=True)
    assert code_map.read_diff(diff)[1] == {"web/util.ts": {"pick"}}


def test_a_binary_or_quoted_file_gives_nothing():
    diff = 'diff --git "a/\\303\\251.py" "b/\\303\\251.py"\n--- "a/\\303\\251.py"\n+++ "b/\\303\\251.py"\n@@ -1 +1 @@\n-x\n+y\n'
    diff += "diff --git a/i.png b/i.png\nBinary files a/i.png and b/i.png differ\n"
    assert code_map.read_diff(diff) == ({}, {})


# ---- the traceback ----

def test_the_frames_in_music_assistant_in_order_once_each():
    log = ('Traceback (most recent call last):\n'
           '  File "/usr/lib/python3.13/asyncio/tasks.py", line 10, in run\n'
           '  File "/app/venv/lib/python3.13/site-packages/music_assistant/controllers/player_queues/controller.py", line 393, in play\n'
           '  File "/app/music_assistant/providers/sonos/player.py", line 12, in <module>\n'
           '  File "/app/music_assistant/providers/sonos/player.py", line 50, in poll\n'
           '  File "/app/venv/lib/python3.13/site-packages/music_assistant/controllers/player_queues/controller.py", line 393, in play\n')
    assert code_map.frames(log) == [("music_assistant/controllers/player_queues/controller.py", 393, "play"),
                                    ("music_assistant/providers/sonos/player.py", 50, "poll")]


# ---- the graph ----

def test_only_symbols_of_code_count():
    graph = code_map.Graph(graph_raw())
    assert graph.files == {"pkg/controller.py": [(1, "q"), (4, "q_play"), (8, "q_load"), (13, "helper")], "pkg/caller.py": [(4, "start")],
                           "tests/test_controller.py": [(1, "t_play")]}


def test_a_method_is_named_by_its_class():
    graph = code_map.Graph(graph_raw())
    assert [graph.name(n) for n in ("q", "q_play", "helper")] == ["Queues", "Queues.play", "helper"]


def test_the_innermost_definition_of_python_holds_a_line(box):
    graph, text = code_map.Graph(graph_raw()), CONTROLLER
    at = {line: graph.symbol_at("pkg/controller.py", line, text) for line in (1, 2, 4, 6, 7, 9, 13, 14, 15, 17)}
    # The blank line after play is still Queues'; VALUE is nobody's
    assert at == {1: "q", 2: "q", 4: "q_play", 6: "q_play", 7: "q", 9: "q_load", 13: "helper", 14: "helper", 15: None, 17: None}


def test_without_pythons_ends_a_definition_ends_where_the_next_begins():
    raw = {"nodes": [node("a", "a()", "web/x.ts", 3), node("b", "b()", "web/x.ts", 10)], "links": []}
    graph = code_map.Graph(raw)
    assert [graph.symbol_at("web/x.ts", line, "") for line in (2, 3, 9, 10, 500)] == [None, "a", "a", "b", "b"]


def test_python_that_doesnt_parse_falls_back_to_the_next_definition():
    graph = code_map.Graph(graph_raw())
    assert graph.symbol_at("pkg/controller.py", 15, "def (:\n") == "helper"


def test_the_callers_with_every_site_sorted():
    graph = code_map.Graph(graph_raw())
    assert graph.callers("helper") == [("pkg/caller.py", 5, "start()"), ("pkg/caller.py", 6, "start()")]
    assert graph.callers("q_play") == [("pkg/controller.py", 14, "helper()"), ("tests/test_controller.py", 2, "test_play()")]


def test_a_call_graphify_kept_the_other_way_round_is_one_too():
    raw = graph_raw()
    raw["links"].append({"source": "q_load", "target": "start", "relation": "calls", "reverse_call": {"source_file": "pkg/caller.py", "source_location": "L7"}})
    assert ("pkg/caller.py", 7, "start()") in code_map.Graph(raw).callers("q_load")


@pytest.mark.parametrize("path, test", [("tests/x.py", True), ("a/test/b.ts", True), ("src/__tests__/a.js", True), ("test_a.py", True),
                                        ("a_test.go", True), ("a.spec.ts", True), ("a.test.js", True), ("latest.py", False),
                                        ("src/contest.py", False), ("tests.py", False)])
def test_what_is_a_test(path, test):
    assert code_map.is_test(path) is test


# ---- the map ----

def test_a_review_maps_the_symbols_it_changes_and_not_its_tests(box):
    (box / "pr.diff").write_text(diff_of("pkg/controller.py", ["@@ -9,2 +9,2 @@\n         \"\"\"Load.\"\"\"\n-        return item\n+        return item or 0\n"])
                                 + diff_of("tests/test_controller.py", ["@@ -2 +2 @@\n-    x\n+    assert Queues().play(1) == 1\n"]))
    sections, cut = code_map.review_sections(code_map.Graph(graph_raw()), box, code_map.Lines(box / "repo"))
    assert cut == set() and sections == ["## Queues.load, changed by the PR\n\nDefined at pkg/controller.py:8.\n\nCallers (1):\n"
                                         "- pkg/controller.py:6 in .play(): return self.load(item)\n\nNo tests found.\n"]


def test_a_review_names_where_a_removed_definition_is_still_named(box):
    (box / "repo/pkg/other.py").write_text("from pkg.gone import vanish\n\nvanish()\nvanished()\n", encoding="utf-8")
    (box / "pr.diff").write_text(diff_of("pkg/gone.py", ["@@ -1,2 +0,0 @@\n-def vanish():\n-    pass\n"], deleted=True)
                                 + diff_of("tests/test_gone.py", ["@@ -1,2 +0,0 @@\n-def test_vanish():\n-    vanish()\n"], deleted=True))
    sections, _ = code_map.review_sections(code_map.Graph(graph_raw()), box, code_map.Lines(box / "repo"))
    assert sections == ["## vanish, removed by the PR\n\nLines in repo/ that still name it (2):\n- pkg/other.py:1: from pkg.gone import vanish\n"
                        "- pkg/other.py:3: vanish()\n"]


def test_a_name_still_defined_in_its_file_isnt_removed(box):
    (box / "pr.diff").write_text(diff_of("pkg/controller.py", ["@@ -13,2 +13,1 @@\n-def helper():\n-    return 2\n+    pass\n"]))
    sections, _ = code_map.review_sections(code_map.Graph(graph_raw()), box, code_map.Lines(box / "repo"))
    assert [s.split("\n")[0] for s in sections] == ["## helper, changed by the PR"]


def test_support_maps_the_frames_functions(box):
    (box / "log.md").write_text('  File "/app/pkg/controller.py", line 6, in play\n'
                                '  File "/app/music_assistant/missing.py", line 6, in play\n', encoding="utf-8")
    raw = json.loads(json.dumps(graph_raw()).replace("pkg/", "music_assistant/"))
    sections, _ = code_map.support_sections(code_map.Graph(raw), box, code_map.Lines(box / "repo"))
    assert sections == []
    (box / "repo/music_assistant").mkdir()
    shutil.copy(box / "repo/pkg/controller.py", box / "repo/music_assistant/controller.py")
    (box / "log.md").write_text('  File "/app/music_assistant/controller.py", line 14, in helper\n'
                                '  File "/app/music_assistant/controller.py", line 6, in play\n', encoding="utf-8")
    sections, _ = code_map.support_sections(code_map.Graph(raw), box, code_map.Lines(box / "repo"))
    assert [s.split("\n")[0] for s in sections] == ["## Queues.play, in a traceback of log.md", "## helper, in a traceback of log.md"]
    assert "- music_assistant/controller.py:14 in helper(): return Queues().play(1)" in sections[0]
    assert "Tests (1):\n- tests/test_controller.py:2 in test_play(): assert Queues().play(1) == 1" in sections[0]


def test_a_line_with_a_tokens_shape_is_named_but_not_quoted(box):
    (box / "repo/pkg/caller.py").write_text(f"x\n\n\n\ndef start():\n    helper('{TOKEN}')\n", encoding="utf-8")
    lines = code_map.Lines(box / "repo")
    assert lines.at("pkg/caller.py", 6) == "" and lines.at("pkg/caller.py", 5) == "def start():"
    assert code_map.listed("Callers", [("pkg/caller.py", 6, "start()")], lines, set()) == ["Callers (1):", "- pkg/caller.py:6 in start()"]


def test_a_long_line_is_cut_short(box):
    (box / "repo/pkg/long.py").write_text("x = '" + "a" * 500 + "'\n", encoding="utf-8")
    assert len(code_map.Lines(box / "repo").at("pkg/long.py", 1)) == code_map.MAX_LINE + 1


def test_the_callers_of_a_symbol_are_capped(box):
    cut = set()
    rows = [("pkg/caller.py", n, "start()") for n in range(1, 41)]
    listed = code_map.listed("Callers", rows, code_map.Lines(box / "repo"), cut)
    assert len(listed) == 1 + code_map.MAX_CALLERS + 1 and listed[-1] == "- and 10 more" and cut == {"the callers past 30 of a symbol"}


def test_the_symbols_are_capped_and_the_cut_is_named():
    text, kept = code_map.render([f"## s{n}\n" for n in range(45)], {"the callers past 30 of a symbol"})
    assert kept == code_map.MAX_SYMBOLS and "## s39\n" in text and "## s40\n" not in text
    assert text.endswith("(This was cut: the callers past 30 of a symbol; 5 more symbols.)\n") and text.startswith(code_map.HEAD)


def test_the_size_is_capped():
    text, kept = code_map.render(["## s\n" + "x" * 9000 + "\n"] * 6, set())
    assert kept == 4 and len(text.encode()) <= code_map.MAX_BYTES and text.endswith("(This was cut: 2 more symbols.)\n")


def test_nothing_cut_says_nothing_of_a_cut():
    text, kept = code_map.render(["## a\n", "## b\n"], set())
    assert (text, kept) == (code_map.HEAD + "\n## a\n\n## b\n", 2)


def test_the_order_is_where_they_are_defined_whatever_the_diff_says(box):
    hunks = ["@@ -13,2 +13,2 @@\n def helper():\n-    return 1\n+    return Queues().play(1)\n",
             "@@ -8,1 +8,1 @@\n-    def load(self, item):\n+    def load(self, item):\n"]
    (box / "pr.diff").write_text(diff_of("pkg/caller.py", ["@@ -5,1 +5,1 @@\n-    x\n+    helper()\n"]) + diff_of("pkg/controller.py", hunks))
    sections, _ = code_map.review_sections(code_map.Graph(graph_raw()), box, code_map.Lines(box / "repo"))
    assert [s.split("\n")[0] for s in sections] == ["## start, changed by the PR", "## Queues.load, changed by the PR", "## helper, changed by the PR"]


# ---- the build ----

@pytest.fixture
def review_box(box):
    (box / "pr.diff").write_text(diff_of("pkg/controller.py", ["@@ -9,1 +9,1 @@\n-        return item\n+        return item or 0\n"]))
    return box


def test_the_build_writes_the_map_into_the_box_only(review_box, tmp_path, monkeypatch):
    monkeypatch.setattr(code_map, "make_graph", lambda repo, work, graphify: graph_raw())
    work = tmp_path / "work"
    work.mkdir()
    done = code_map.build("review", review_box, work, "graphify")
    text = (review_box / "code-map.md").read_text(encoding="utf-8")
    assert done == (1, len(text.encode())) and text.startswith(code_map.HEAD) and "## Queues.load" in text
    assert sorted(p.name for p in review_box.iterdir()) == ["code-map.md", "pr.diff", "repo"] and list(work.iterdir()) == []


@pytest.mark.parametrize("raw, why", [(None, "graphify-failed"), ({"nodes": [], "links": []}, "empty-graph"),
                                      ({"nodes": [node("d", "Doc", "README.md", 1)], "links": []}, "empty-graph")])
def test_no_graph_is_no_map(review_box, tmp_path, monkeypatch, raw, why):
    monkeypatch.setattr(code_map, "make_graph", lambda repo, work, graphify: raw)
    assert code_map.build("review", review_box, tmp_path, "graphify") == why and not (review_box / "code-map.md").exists()


def test_nothing_to_map_is_no_map(box, tmp_path, monkeypatch):
    monkeypatch.setattr(code_map, "make_graph", lambda repo, work, graphify: graph_raw())
    (box / "pr.diff").write_text(diff_of("pkg/controller.py", ["@@ -17 +17 @@\n-VALUE = 1\n+VALUE = 2\n"]))
    (box / "log.md").write_text("ERROR something without a traceback\n")
    assert code_map.build("review", box, tmp_path, "graphify") == code_map.build("support", box, tmp_path, "graphify") == "nothing-to-map"
    assert not (box / "code-map.md").exists()


@pytest.mark.parametrize("mode, missing", [("review", "pr.diff"), ("support", "log.md"), ("review", "repo")])
def test_no_input_is_no_map_and_no_graphify(box, tmp_path, monkeypatch, mode, missing):
    monkeypatch.setattr(code_map, "make_graph", lambda *args: pytest.fail("graphify ran"))
    (box / "pr.diff").write_text("x")
    (box / "log.md").write_text("x")
    shutil.rmtree(box / missing) if missing == "repo" else (box / missing).unlink()
    assert code_map.build(mode, box, tmp_path, "graphify") == "no-input"


def test_graphify_that_isnt_there_is_no_map(review_box, tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("BOT_BOX", str(review_box))
    assert code_map.main(["review", str(tmp_path / "no-graphify"), str(tmp_path / "work")]) == 0
    assert capsys.readouterr().out == "code map: none (broken)\n" and not (review_box / "code-map.md").exists()


def test_main_prints_fixed_words_only(review_box, tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("BOT_BOX", str(review_box))
    monkeypatch.setattr(code_map, "make_graph", lambda repo, work, graphify: graph_raw())
    work = tmp_path / "work"
    work.mkdir()
    assert code_map.main(["review", "graphify", str(work)]) == 0
    size = (review_box / "code-map.md").stat().st_size
    assert capsys.readouterr() == (f"code map: 1 symbols, {size} bytes\n", "")
    monkeypatch.setattr(code_map, "make_graph", lambda repo, work, graphify: 1 / 0)
    assert code_map.main(["support", "graphify", str(work)]) == 0 and capsys.readouterr() == ("code map: none (no-input)\n", "")
    (review_box / "log.md").write_text('File "/x/music_assistant/a.py", line 1, in f\n')
    assert code_map.main(["support", "graphify", str(work)]) == 0 and capsys.readouterr() == ("code map: none (broken)\n", "")
    assert code_map.main(["map"]) == 2
    assert code_map.main(["review", "graphify", str(work), "counts", "more"]) == 2


@pytest.mark.parametrize("done, recorded", [((3, 900), {"symbols": 3, "bytes": 900, "seconds": 41}), ("graphify-failed", {"none": "graphify-failed", "seconds": 41})],
                         ids=["map", "none"])
def test_the_counts_go_into_the_given_record(tmp_path, monkeypatch, capsys, done, recorded):
    record = tmp_path / "gathered.json"
    record.write_text(json.dumps({"mode": "full", "lines": 12}))
    monkeypatch.setenv("BOT_BOX", str(tmp_path / "box"))
    monkeypatch.setattr(code_map, "build", lambda *args: done)
    clock = iter([100.0, 141.2])
    monkeypatch.setattr(code_map.time, "monotonic", lambda: next(clock))
    assert code_map.main(["review", "graphify", str(tmp_path / "work"), str(record)]) == 0
    assert json.loads(record.read_text()) == {"mode": "full", "lines": 12, "code_map": recorded}
    assert sorted(path.name for path in tmp_path.iterdir()) == ["gathered.json"]  # replaced whole, nothing left beside it
    capsys.readouterr()


@pytest.mark.parametrize("text", [None, "not json", "[1]"], ids=["missing", "not-json", "not-object"])
def test_a_record_that_isnt_an_object_is_left_alone(tmp_path, monkeypatch, capsys, text):
    record = tmp_path / "gathered.json"
    if text is not None:
        record.write_text(text)
    monkeypatch.setenv("BOT_BOX", str(tmp_path / "box"))
    assert code_map.main(["review", "graphify", str(tmp_path / "work"), str(record)]) == 0
    assert capsys.readouterr().out == "code map: none (no-input)\n"
    assert (record.read_text() if record.exists() else None) == text


def test_the_copy_leaves_a_graph_the_pr_brought_behind(review_box, tmp_path, monkeypatch):
    (review_box / "repo/graphify-out").mkdir()
    (review_box / "repo/graphify-out/graph.json").write_text(json.dumps(graph_raw()))
    (review_box / "repo/pkg/graphify-out").mkdir()
    seen = {}

    class Ran:
        pid = 0

        def __init__(self, args, cwd, env, **_):
            seen.update(args=args, env=env, copied=sorted(p.relative_to(cwd).as_posix() for p in Path(cwd).rglob("*")))

        def wait(self, seconds=None):
            return 1

        def kill(self):
            pass

    monkeypatch.setattr(code_map.subprocess, "Popen", Ran)
    monkeypatch.setattr(code_map.os, "killpg", lambda pid, sig: None, raising=False)
    monkeypatch.setattr(code_map.signal, "SIGKILL", 9, raising=False)
    assert code_map.make_graph(review_box / "repo", tmp_path / "work", "graphify") is None
    assert "graphify-out" not in seen["copied"] and "pkg/graphify-out" in seen["copied"]
    assert seen["args"][1:] == ["update", str(tmp_path / "work/repo"), "--no-cluster", "--force"]
    # Nothing of the job's environment
    assert set(seen["env"]) <= {"PATH", "HOME", "USERPROFILE", "XDG_CONFIG_HOME", "XDG_CACHE_HOME", "TMPDIR", "TEMP", "TMP", "LANG", "SYSTEMROOT"}


def test_graphify_out_of_time_is_ended_with_its_workers(review_box, tmp_path, monkeypatch):
    ended = []

    class Slow:
        pid = 4321

        def __init__(self, args, **_):
            pass

        def wait(self, seconds=None):
            if seconds is not None:
                raise code_map.subprocess.TimeoutExpired("graphify", seconds)
            return -9

    monkeypatch.setattr(code_map.subprocess, "Popen", Slow)
    monkeypatch.setattr(code_map.os, "killpg", lambda pid, sig: ended.append(pid), raising=False)
    monkeypatch.setattr(code_map.signal, "SIGKILL", 9, raising=False)
    assert code_map.make_graph(review_box / "repo", tmp_path / "work", "graphify") is None and ended == [4321]


@pytest.mark.skipif(not shutil.which("graphify"), reason="graphify isn't installed")
def test_graphify_itself_on_a_small_tree(review_box, tmp_path):
    work = tmp_path / "work"
    raw = code_map.make_graph(review_box / "repo", work, shutil.which("graphify"))
    graph = code_map.Graph(raw)
    load, = [i for _, i in graph.files["pkg/controller.py"] if graph.name(i) == "Queues.load"]
    assert graph.callers(load) == [("pkg/controller.py", 6, ".play()")]
    assert code_map.build("review", review_box, tmp_path / "work2", shutil.which("graphify"))[0] == 1
    assert not (review_box / "repo/graphify-out").exists()


# ---- what the workflows hold of it ----

INSTALL = """python3 -m venv "$RUNNER_TEMP/code-map-venv"
"$RUNNER_TEMP/code-map-venv/bin/python" -m pip install --quiet --require-hashes --only-binary :all: --no-deps -r scripts/code-map-requirements.txt
"""


def code_map_steps(mode, condition="vars.CODE_MAP == 'on'", counts=""):
    """The two steps of a workflow with a box, as its tests expect them: no env, so no token, and neither can fail the job."""
    return [{"name": "Install graphify", "id": "graphify", "if": condition, "continue-on-error": True, "timeout-minutes": 2, "run": INSTALL},
            {"name": "Map the code", "id": "code-map", "if": "steps.graphify.outcome == 'success'", "continue-on-error": True, "timeout-minutes": 3,
             "run": f'python3 -I scripts/code_map.py {mode} "$RUNNER_TEMP/code-map-venv/bin/graphify" "$RUNNER_TEMP/code-map"{counts}'}]


def test_graphify_ends_well_inside_its_step():
    assert code_map.GRAPHIFY_SECONDS + 30 <= code_map_steps("review")[1]["timeout-minutes"] * 60


def test_graphify_and_everything_it_needs_are_pinned_by_hash():
    text = (Path(code_map.__file__).parent / "code-map-requirements.txt").read_text(encoding="utf-8")
    pins = [line for line in text.split("\n") if line and not line.startswith((" ", "#"))]
    assert "graphifyy==0.9.130 \\" in pins and all(re.fullmatch(r"[a-z0-9-]+==[\w.]+ \\", pin) for pin in pins)
    assert len(re.findall(r"--hash=sha256:[0-9a-f]{64}", text)) >= len(pins) and "--only-binary :all:" in text.split("\n")[1]


def test_the_sandbox_has_its_tools_and_no_more():
    import sandbox_run
    assert sandbox_run.READ_ONLY == "--available-tools=view,grep,glob" and "--disable-builtin-mcps" in sandbox_run.COMMON
    assert not [arg for arg in sandbox_run.COMMON + sandbox_run.LIMITS if "mcp-config" in arg]
