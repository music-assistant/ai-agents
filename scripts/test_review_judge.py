"""Tests for the judge: review_judge.py, judge_errors in review_answer.py, sandbox_run.py's judge command and .github/prompts/judge.md.
Run: python -m pytest scripts/test_review_judge.py"""

import copy
import json
import re
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
PROMPT = HERE.parent / ".github" / "prompts" / "judge.md"
sys.path.insert(0, str(HERE))
import build_memory  # noqa: E402
import propose_memory  # noqa: E402
import review_answer  # noqa: E402
import review_judge  # noqa: E402
import sandbox_run  # noqa: E402

LEG_NAME = re.compile(r"grok|sage|claude", re.I)
GROK = {"severity": "problem", "file": "a.py", "line": 3, "explanation": "It breaks."}
SAGE = {**GROK, "line": 9, "principle": "Keep it simple.", "citation_url": "https://music-assistant.github.io/ai-agents/simple.md"}
FINDING = {**GROK, "line": None, "fix": "Do this."}
EARLIER = {"point": "The old point.", "status": "still-open", "file": "a.py", "line": 7}
FACT = {"fact": "Every provider calls it.", "file": "b.py", "line": None}
UNREAD = {"file": "uv.lock", "why": "a lockfile"}
ANSWER = {"findings": [FINDING], "earlier": [EARLIER], "blast_radius": [FACT], "unread": [UNREAD], "summary": "One problem."}
RESULTS = {"grok": {"status": "ok", "answer": [GROK, {**GROK, "severity": "minor"}], "seconds": 3.5, "credits": 2.0},
           "sage": {"status": "ok", "answer": [SAGE], "seconds": 4.0, "credits": None},
           "claude": {"status": "ok", "answer": ANSWER, "seconds": 5.0, "credits": 9.0}}
RUN = {"run": [{"leg": leg, "model": "m", "effort": None, "prompt_file": f"{leg}.md", "seconds": 600} for leg in ("grok", "sage", "claude")]}


def token():
    """A made-up token, built here so no file holds its shape."""
    return "gh" + "p_" + "b" * 36


# ---- the letters ----

def test_each_leg_gets_one_of_the_letters():
    letters = review_judge.letters_of("a request")
    assert sorted(letters) == ["A", "B", "C"] and sorted(letters.values()) == ["claude", "grok", "sage"]


def test_the_shuffle_is_stable_for_one_seed_and_differs_across_seeds():
    assert review_judge.letters_of("request-1") == review_judge.letters_of("request-1")
    assert len({tuple(review_judge.letters_of(f"request-{n}").values()) for n in range(30)}) > 1


# ---- what the judge's box gets ----

@pytest.fixture
def box(tmp_path, monkeypatch):
    """A box as the legs left it: legs.json with its run part, and the other files; and gather's gathered.json outside it."""
    box = tmp_path / "box"
    box.mkdir()
    (box / "legs.json").write_text(json.dumps(RUN))
    for name in ("pr.md", "conversation.md", "memory-index.md"):
        (box / name).write_text("Some text.\n")
    (tmp_path / "gathered.json").write_text(json.dumps({"sage_standards": True}))
    monkeypatch.setenv("GATHERED", str(tmp_path / "gathered.json"))
    return box


def legs_of(box):
    return json.loads((box / "legs.json").read_text(encoding="utf-8"))


def test_covered_push_does_not_start_the_judge(box, tmp_path, monkeypatch):
    monkeypatch.setattr(review_judge, "read", lambda path: None)  # no fresh leg files
    (tmp_path / "gathered.json").write_text(json.dumps({"sage_standards": True, "reused": RESULTS, "covered_by": "server-1-issue-5"}))
    for name, value in (("BOT_BOX", box), ("BOT_OUT", tmp_path / "out"), ("LETTERS", tmp_path / "letters.json"),
                        ("REQUEST_ID", "server-1-push-aaaaaaaaaaaa"), ("GITHUB_OUTPUT", tmp_path / "output")):
        monkeypatch.setenv(name, str(value))
    assert review_judge.main() == 0
    assert (tmp_path / "output").read_text() == "judge=false\n"


def entry(box, letter):
    return next(item for item in legs_of(box)["findings"] if item["letter"] == letter)


def test_each_ok_legs_findings_get_ids_by_their_letter(box):
    letters = review_judge.judge_input(RESULTS, box, "request-1")
    by_leg = {leg: letter for letter, leg in letters.items()}
    assert [item["letter"] for item in legs_of(box)["findings"]] == ["A", "B", "C"]
    grok, sage = entry(box, by_leg["grok"]), entry(box, by_leg["sage"])
    g, s = by_leg["grok"], by_leg["sage"]
    assert grok == {"letter": g, "status": "ok", "findings": [{"id": f"{g}1", **GROK}, {"id": f"{g}2", **GROK, "severity": "minor"}]}
    assert sage == {"letter": s, "status": "ok", "findings": [{"id": f"{s}1", **SAGE}]}


def test_the_reviews_earlier_points_blast_radius_and_unread_files_stay_with_its_letter(box):
    letter = {leg: letter for letter, leg in review_judge.judge_input(RESULTS, box, "request-2").items()}["claude"]
    assert entry(box, letter) == {"letter": letter, "status": "ok", "findings": [{"id": f"{letter}1", **FINDING}], "earlier": [EARLIER],
                                  "blast_radius": [FACT], "unread": [UNREAD]}


def test_legs_json_holds_only_the_findings(box):
    review_judge.judge_input(RESULTS, box, "request-3")
    assert list(legs_of(box)) == ["findings"]


def test_the_box_holds_no_leg_name(box):
    letters = review_judge.judge_input(RESULTS, box, "request-4")
    assert sorted(letters.values()) == ["claude", "grok", "sage"]
    for path in box.rglob("*"):
        assert not LEG_NAME.search(path.name)
        assert not LEG_NAME.search(path.read_text(encoding="utf-8")), path.name


def test_a_legs_name_in_its_prose_becomes_a_neutral_word(box):
    """Never a finding dropped or a leg failed over it; paths and links stay as they are."""
    said = "Grok and Sage agree; claude saw it too. See CLAUDE.md."
    sage = {**SAGE, "explanation": said, "principle": "As sage says.", "citation_url": "https://github.com/chrisuthe/ohf-sage/a.md", "file": "providers/sage/a.py"}
    claude = {**ANSWER, "findings": [{**FINDING, "fix": "Ask Grok."}], "earlier": [{**EARLIER, "point": "Sage said so."}],
              "blast_radius": [{**FACT, "fact": "GROK calls it."}], "unread": [{**UNREAD, "why": "sage's lockfile"}]}
    results = {**RESULTS, "sage": {"status": "ok", "answer": [sage]}, "claude": {"status": "ok", "answer": claude}}
    letters = review_judge.judge_input(results, box, "request-8")
    by_leg = {leg: letter for letter, leg in letters.items()}
    found, = entry(box, by_leg["sage"])["findings"]
    assert found == {**sage, "id": f"{by_leg['sage']}1", "explanation": "a reviewer and a reviewer agree; a reviewer saw it too. See CLAUDE.md.",
                     "principle": "As a reviewer says."}
    review = entry(box, by_leg["claude"])
    assert review["status"] == "ok" and review["findings"][0]["fix"] == "Ask a reviewer." and review["earlier"][0]["point"] == "a reviewer said so."
    assert review["blast_radius"][0]["fact"] == "a reviewer calls it." and review["unread"][0]["why"] == "a reviewer's lockfile"
    prose = [value for item in legs_of(box)["findings"] for key in ("findings", "earlier", "blast_radius", "unread") for each in item.get(key, [])
             for name, value in each.items() if name in review_judge.PROSE]
    assert prose and not any(review_answer.LEG_NAMES.search(text) for text in prose)
    assert review_judge.finding_ids(results, letters) == [f["id"] for item in legs_of(box)["findings"] for f in item.get("findings", [])]


FAILED = [({"status": "timeout", "answer": None, "seconds": 600.0, "credits": None}, "timeout"),
          ({"status": "crash", "error": "KeyError"}, "crash"), ({"status": "no-json", "answer": None}, "no-json"),
          ({"status": "bad-shape", "answer": None}, "bad-shape"), ({"status": "exit", "answer": None}, "exit"),
          (None, "crash"), ({"status": "planted words"}, "crash"), ({"status": "ok", "answer": [{"a": 1}]}, "bad-shape"),
          ({"status": "ok"}, "bad-shape"), ([], "crash")]


@pytest.mark.parametrize("result, status", FAILED, ids=range(len(FAILED)))
def test_a_failed_leg_has_no_findings(box, result, status):
    letters = review_judge.judge_input({**RESULTS, "sage": result}, box, "request-5")
    letter = {leg: letter for letter, leg in letters.items()}["sage"]
    assert entry(box, letter) == {"letter": letter, "status": status}
    assert all(item["status"] == "ok" for item in legs_of(box)["findings"] if item["letter"] != letter)


def test_sage_without_its_standards_has_failed_and_gives_no_findings(box):
    letters = review_judge.judge_input(RESULTS, box, "request-9", standards=False)
    by_leg = {leg: letter for letter, leg in letters.items()}
    assert entry(box, by_leg["sage"]) == {"letter": by_leg["sage"], "status": "failed"}
    assert entry(box, by_leg["grok"])["status"] == entry(box, by_leg["claude"])["status"] == "ok"
    given = [f["id"] for item in legs_of(box)["findings"] for f in item.get("findings", [])]
    assert given == review_judge.finding_ids(RESULTS, letters, standards=False) == sandbox_run.finding_ids(legs_of(box))
    assert not [name for name in given if name.startswith(by_leg["sage"])] and len(given) == 3


@pytest.mark.parametrize("gathered, standards", [({"sage_standards": False}, False), ({"sage_standards": True}, True), ({}, True), ([], True)],
                         ids=range(4))
def test_sage_has_its_standards_unless_gathered_says_it_hasnt(gathered, standards):
    assert review_judge.sage_standards(gathered) is standards


def test_the_reviews_answer_is_checked_by_its_own_shape(box):
    letters = review_judge.judge_input({**RESULTS, "claude": {"status": "ok", "answer": [GROK]}, "grok": {"status": "ok", "answer": ANSWER}}, box, "r")
    by_leg = {leg: letter for letter, leg in letters.items()}
    assert entry(box, by_leg["claude"])["status"] == entry(box, by_leg["grok"])["status"] == "bad-shape"


def test_a_token_in_a_finding_is_removed(box):
    review_judge.judge_input({**RESULTS, "grok": {"status": "ok", "answer": [{**GROK, "explanation": f"It holds {token()}."}]}}, box, "request-6")
    text = (box / "legs.json").read_text(encoding="utf-8")
    assert token() not in text and "[removed]" in text


linux = pytest.mark.skipif(sys.platform != "linux", reason="reads without following links, which needs Linux")


@linux
def test_main_writes_the_letters_outside_the_box(box, tmp_path, monkeypatch):
    out = tmp_path / "out"
    for leg, result in RESULTS.items():
        (out / leg).mkdir(parents=True)
        (out / leg / "result.json").write_text(json.dumps(result))
    monkeypatch.setenv("BOT_BOX", str(box))
    monkeypatch.setenv("BOT_OUT", str(out))
    monkeypatch.setenv("LETTERS", str(tmp_path / "letters.json"))
    monkeypatch.setenv("REQUEST_ID", "request-7")
    monkeypatch.setenv("GITHUB_OUTPUT", str(tmp_path / "output"))
    assert review_judge.main() == 0
    letters = json.loads((tmp_path / "letters.json").read_text())
    assert letters == review_judge.letters_of("request-7")
    assert all(item["status"] == "ok" for item in legs_of(box)["findings"])
    assert (tmp_path / "output").read_text() == "judge=true\n"


@linux
def test_main_takes_a_missing_result_as_a_crash(box, tmp_path, monkeypatch):
    (tmp_path / "out").mkdir()
    for name, value in (("BOT_BOX", box), ("BOT_OUT", tmp_path / "out"), ("LETTERS", tmp_path / "letters.json"), ("REQUEST_ID", "r"),
                        ("GITHUB_OUTPUT", tmp_path / "output")):
        monkeypatch.setenv(name, str(value))
    assert review_judge.main() == 0
    assert {item["status"] for item in legs_of(box)["findings"]} == {"crash"}
    # With no leg ok there is nothing to judge
    assert (tmp_path / "output").read_text() == "judge=false\n"


@linux
@pytest.mark.parametrize("ok", ["claude", "grok", "sage"])
def test_main_judges_when_one_leg_is_ok(box, tmp_path, monkeypatch, ok):
    out = tmp_path / "out"
    for leg, result in RESULTS.items():
        (out / leg).mkdir(parents=True)
        # An ok whose answer is wrong isn't ok
        (out / leg / "result.json").write_text(json.dumps(result if leg == ok else {**result, "answer": {"words": 1}}))
    for name, value in (("BOT_BOX", box), ("BOT_OUT", out), ("LETTERS", tmp_path / "letters.json"), ("REQUEST_ID", "r"),
                        ("GITHUB_OUTPUT", tmp_path / "output")):
        monkeypatch.setenv(name, str(value))
    assert review_judge.main() == 0
    assert (tmp_path / "output").read_text() == "judge=true\n"


@linux
def test_main_doesnt_judge_when_sage_without_its_standards_is_the_only_ok_leg(box, tmp_path, monkeypatch):
    out = tmp_path / "out"
    for leg, result in RESULTS.items():
        (out / leg).mkdir(parents=True)
        (out / leg / "result.json").write_text(json.dumps(result if leg == "sage" else {**result, "answer": {"words": 1}}))
    (tmp_path / "gathered.json").write_text(json.dumps({"sage_standards": False}))
    for name, value in (("BOT_BOX", box), ("BOT_OUT", out), ("LETTERS", tmp_path / "letters.json"), ("REQUEST_ID", "r"),
                        ("GITHUB_OUTPUT", tmp_path / "output")):
        monkeypatch.setenv(name, str(value))
    assert review_judge.main() == 0
    assert (tmp_path / "output").read_text() == "judge=false\n"
    sage = {leg: letter for letter, leg in review_judge.letters_of("r").items()}["sage"]
    assert entry(box, sage) == {"letter": sage, "status": "failed"}


@linux
@pytest.mark.parametrize("planted", ["legs.json", "conversation.md", "repo"])
def test_main_writes_nothing_into_a_box_with_a_link(box, tmp_path, monkeypatch, capsys, planted):
    """The legs had the box: a link there could send legs.json anywhere."""
    target = tmp_path / "elsewhere"
    target.write_text("untouched")
    if (box / planted).exists():
        (box / planted).unlink()
    (box / planted).symlink_to(target)
    out = tmp_path / "out"
    for leg, result in RESULTS.items():
        (out / leg).mkdir(parents=True)
        (out / leg / "result.json").write_text(json.dumps(result))
    for name, value in (("BOT_BOX", box), ("BOT_OUT", out), ("LETTERS", tmp_path / "letters.json"), ("REQUEST_ID", "r"),
                        ("GITHUB_OUTPUT", tmp_path / "output")):
        monkeypatch.setenv(name, str(value))
    assert review_judge.main() == 1
    assert capsys.readouterr().out == "judge input failed: RemovalRefused\n"
    assert target.read_text() == "untouched" and not (tmp_path / "letters.json").exists() and not (tmp_path / "output").exists()


def test_main_fails_without_its_names(monkeypatch, capsys):
    monkeypatch.delenv("BOT_BOX", raising=False)
    assert review_judge.main() == 1
    assert capsys.readouterr().out == "judge input failed: KeyError\n"


# ---- the judge's answer ----

IDS = ["A1", "A2", "B1", "C1"]
COMMENTS = {"issue-5": "maintainer", "review-6": "maintainer", "pullreview-7": "author", "issue-8": "other", "issue-9": "you"}
NAMES = {"no-schema-bump-for-frontend-only-commands"}
CANDIDATE = {"comment": "issue-5", "name": "keep-providers-small", "description": "Keep each provider to one module.", "strength": "prefer",
             "body": "A provider lives in one module unless it is large.", "why": "Small providers are easier to review.",
             "reason": "A maintainer stated it as a rule for every provider."}
JUDGED = {
    "decisions": [{"ids": ["A1", "B1"], "decision": "confirmed", "severity": "problem", "reason": "Nothing guards it.", "file": "a.py", "line": 3},
                  {"ids": ["A2"], "decision": "downgraded", "severity": "minor", "reason": "Rare.", "file": "a.py", "line": None},
                  {"ids": ["C1"], "decision": "rejected", "severity": None, "reason": "The caller checks it.", "file": "b.py", "line": 4}],
    "spec": [{"requirement": "It plays.", "status": "met", "evidence": "a.py:3"}, {"requirement": "It stops.", "status": "not-applicable", "evidence": ""}],
    "human_points": [{"point": "Add a test.", "raised_by": ["review-6"], "settled_by": [], "status": "open"},
                     {"point": "The name.", "raised_by": ["issue-9"], "settled_by": ["issue-5"], "status": "waived"}],
    "hardware": {"needed": True, "evidence": ["pullreview-7", "body"]},
    "vendored": ["web/vendor.min.js"],
    "verdict": "almost-ready",
    "review": "Thanks @carol! One problem.",
    "inline": [{"file": "a.py", "line": 3, "body": "[PROBLEM] Nothing guards it.", "suggestion": "    guard()"},
               {"file": "a.py", "line": 4, "body": "[PROBLEM] Here too.", "suggestion": None}],
    "memory_candidates": [CANDIDATE],
    "triage": {"author_says_untested": False, "device": "A Sonos speaker", "bugfix": True, "breaking": False, "held": False,
               "board": {"covers": "Part of the grouping item.", "draft": None}},
    "summary": "One problem.",
}


def judged(path, value):
    """JUDGED with the value at path (keys and indexes) replaced, or deleted when value is DELETE."""
    answer = copy.deepcopy(JUDGED)
    *parents, last = path
    place = answer
    for key in parents:
        place = place[key]
    if value is DELETE:
        del place[last]
    else:
        place[last] = value
    return answer


DELETE = object()


def errors(answer):
    return review_answer.judge_errors(answer, IDS, COMMENTS, NAMES)


def error(words):
    """The one fixed error that has these words."""
    found = [text for text in review_answer.JUDGE_ERRORS if words in text]
    assert len(found) == 1, words
    return found[0]


def test_a_good_answer_has_no_errors():
    assert errors(JUDGED) == []
    assert errors({**JUDGED, "memory_candidates": [], "inline": [], "spec": [], "human_points": [], "vendored": []}) == []
    assert errors({**JUDGED, "memory_candidates": [CANDIDATE, {**CANDIDATE, "comment": "review-6", "name": "other-rule"}]}) == []
    assert errors(judged(("hardware",), {"needed": False, "evidence": []})) == []
    assert errors({**JUDGED, "review": "r" * 20000, "inline": [JUDGED["inline"][0]] * 60, "summary": "s" * 4000}) == []
    assert errors(judged(("decisions", 0, "reason"), "r" * 4000)) == []
    assert errors(judged(("inline", 0, "suggestion"), "")) == []
    assert errors(judged(("review",), "Per the repo's CLAUDE.md, keep it short.")) == []


@pytest.mark.parametrize("text", ["Keep .claude/settings.json out of the PR.", "It reads ~/.Claude/x.", "It lives in providers/sage/a.py.",
                                  "See tools/grok/ for it.", "Per the repo's CLAUDE.md, keep it short."])
def test_a_legs_name_inside_a_path_is_not_a_leg_named(text):
    assert errors(judged(("review",), text)) == []
    assert review_judge.unnamed({"explanation": text}) == {"explanation": text}


def test_a_legs_name_as_a_word_is_still_refused_and_neutralised():
    assert errors(judged(("summary",), "Grok and Sage agree.")) == [error("no text may name")]
    assert review_judge.unnamed({"explanation": "Grok and Sage agree; so does Claude."}) == {
        "explanation": "a reviewer and a reviewer agree; so does a reviewer."}


REFUSED = [
    # every finding decided once, by an ID it has
    (judged(("decisions",), JUDGED["decisions"][:2]), "every finding's ID"),
    (judged(("decisions", 1, "ids"), ["A2", "D1"]), "the findings' IDs in legs.json"),
    (judged(("decisions", 1, "ids"), ["A2", "B1"]), "every finding's ID"),
    (judged(("decisions",), JUDGED["decisions"] + [JUDGED["decisions"][2]]), "every finding's ID"),
    (judged(("decisions", 1, "ids"), []), "the findings' IDs in legs.json"),
    (judged(("decisions", 1, "ids"), "A2"), "the findings' IDs in legs.json"),
    (judged(("decisions", 1, "ids"), [2]), "the findings' IDs in legs.json"),
    (judged(("decisions", 0, "decision"), "maybe"), "decision must be"),
    (judged(("decisions", 0, "severity"), None), "null exactly when"),
    (judged(("decisions", 2, "severity"), "minor"), "null exactly when"),
    (judged(("decisions", 0, "severity"), "major"), "null exactly when"),
    (judged(("decisions", 0, "reason"), " "), "a reason, a requirement"),
    (judged(("decisions", 0, "line"), 0), "line must be a positive whole number or null"),
    (judged(("decisions", 0, "file"), None), "a file, evidence"),
    (judged(("decisions", 0, "more"), 1), "each of decisions"),
    # comment IDs come from conversation.md
    (judged(("human_points", 0, "raised_by"), ["issue-1"]), "raised_by must be"),
    (judged(("human_points", 0, "raised_by"), []), "raised_by must be"),
    (judged(("human_points", 1, "settled_by"), ["review-99"]), "raised_by must be"),
    (judged(("hardware", "evidence"), ["issue-77"]), "hardware must be"),
    (judged(("hardware", "needed"), "yes"), "hardware must be"),
    (judged(("human_points", 0, "status"), "done"), "a human point's status"),
    (judged(("spec", 0, "status"), "partly met"), "a requirement's status"),
    (judged(("spec", 0, "more"), 1), "each of spec"),
    (judged(("human_points", 0, "more"), 1), "each of human_points"),
    # lengths
    (judged(("decisions", 0, "reason"), "r" * 4001), "a reason, a requirement"),
    (judged(("spec", 0, "evidence"), "e" * 4001), "a file, evidence"),
    (judged(("summary",), "s" * 4001), "a file, evidence"),
    (judged(("inline", 0, "body"), "b" * 4001), "a reason, a requirement"),
    (judged(("inline", 0, "suggestion"), "s" * 4001), "suggestion must be"),
    (judged(("review",), "r" * 20001), "review must be"),
    (judged(("review",), ""), "review must be"),
    ({**JUDGED, "inline": [JUDGED["inline"][0]] * 61}, "at most 60 inline"),
    (judged(("inline", 0, "line"), None), "an inline comment's line"),
    (judged(("inline", 0, "more"), 1), "each of inline"),
    (judged(("vendored",), ["v" * 4001]), "a file, evidence"),
    (judged(("verdict",), "ready-to-merge"), "verdict must be"),
    # the legs' names
    (judged(("review",), "Grok found one problem."), "no text may name"),
    (judged(("decisions", 0, "reason"), "As sage says."), "no text may name"),
    (judged(("inline", 0, "body"), "From the CLAUDE review."), "no text may name"),
    (judged(("summary",), "OHF-Sage agrees."), "no text may name"),
    (judged(("review",), "As grok.md asks."), "no text may name"),
    (judged(("summary",), "Per SAGE.md."), "no text may name"),
    # memory candidates
    (judged(("memory_candidates", 0, "comment"), "pullreview-7"), "maintainer's comment"),
    (judged(("memory_candidates", 0, "comment"), "issue-8"), "maintainer's comment"),
    (judged(("memory_candidates", 0, "comment"), "issue-9"), "maintainer's comment"),
    (judged(("memory_candidates", 0, "comment"), "issue-1"), "maintainer's comment"),
    (judged(("memory_candidates", 0, "name"), "no-schema-bump-for-frontend-only-commands"), "a memory candidate's name"),
    (judged(("memory_candidates", 0, "name"), "Keep_Small"), "a memory candidate's name"),
    (judged(("memory_candidates", 0, "name"), "a" * 81), "a memory candidate's name"),
    ({**JUDGED, "memory_candidates": [CANDIDATE] * 3}, "at most 2 memory candidates"),
    (judged(("memory_candidates", 0, "description"), "d" * 121), "a memory candidate's description"),
    (judged(("memory_candidates", 0, "description"), "One\nline."), "a memory candidate's description"),
    (judged(("memory_candidates", 0, "strength"), "note"), "a memory candidate's strength"),
    (judged(("memory_candidates", 0, "reason"), "r" * 301), "a memory candidate's reason"),
    (judged(("memory_candidates", 0, "why"), ""), "a reason, a requirement"),
    (judged(("memory_candidates", 0, "body"), "b" * 3000 + "\n" + "c" * 900), "a memory candidate's entry"),
    (judged(("memory_candidates", 0, "more"), 1), "each memory candidate"),
]


@pytest.mark.parametrize("answer, words", REFUSED, ids=range(len(REFUSED)))
def test_a_wrong_answer_is_refused(answer, words):
    assert error(words) in errors(answer)


@pytest.mark.parametrize("answer", [None, [], "{}", {**JUDGED, "more": 1}, judged(("summary",), DELETE)], ids=range(5))
def test_an_answer_that_isnt_the_object_is_refused(answer):
    assert errors(answer) == [review_answer.JUDGE_ERRORS[0]]


def test_an_answer_without_triage_is_kept():
    # Ruling R18: the triage is the shadow's alone, so its lack never fails a live review
    assert errors(judged(("triage",), DELETE)) == []
    assert "triage" in review_answer.JUDGE_ERRORS[0]


DRAFT = {"title": "Group volume", "body": "**Problem.** None.", "labels": ["feature", "server"]}
TRIAGE_WRONG = [
    judged(("triage", "author_says_untested"), "no"),
    judged(("triage", "bugfix"), 1),
    judged(("triage", "breaking"), None),
    judged(("triage", "held"), "yes"),
    judged(("triage", "held"), None),
    judged(("triage", "held"), DELETE),
    judged(("triage", "device"), "d" * 81),
    judged(("triage", "device"), None),
    judged(("triage", "more"), 1),
    judged(("triage", "board", "fit"), "existing"),  # the judge no longer answers where a PR fits on the board
    judged(("triage", "board", "items"), [12]),
    judged(("triage", "board", "covers"), "c" * 301),
    judged(("triage", "board", "draft"), {"title": "t", "body": "b"}),
    judged(("triage", "board", "draft"), {**DRAFT, "labels": "feature"}),
    judged(("triage", "board", "draft"), {**DRAFT, "labels": [1]}),
    judged(("triage", "board", "draft"), {**DRAFT, "title": 5}),
    judged(("triage", "board", "draft"), "a draft"),
    judged(("triage", "board", "draft"), {**DRAFT, "title": ""}),
    judged(("triage", "board", "draft"), {**DRAFT, "title": "  "}),
    judged(("triage", "board", "draft"), {**DRAFT, "body": ""}),
    judged(("triage", "board", "draft"), {**DRAFT, "body": " \n"}),
    judged(("triage", "board", "draft"), {**DRAFT, "labels": [""]}),
    judged(("triage", "board", "draft"), {**DRAFT, "labels": ["l" * 81]}),
    judged(("triage", "board", "more"), 1),
    judged(("triage",), []),
    judged(("triage", "board"), DELETE),
]


def kept_without_triage(answer):
    """The answer passes, and only its triage is dropped."""
    rest = {key: value for key, value in answer.items() if key != "triage"}
    return errors(answer) == [] and review_answer.without_bad_triage(answer) == rest


@pytest.mark.parametrize("answer", TRIAGE_WRONG, ids=range(len(TRIAGE_WRONG)))
def test_a_wrong_triage_is_dropped_and_the_answer_kept(answer):
    assert review_answer.triage_errors(answer["triage"]) == [error("triage must be an object")]
    assert kept_without_triage(answer)


@pytest.mark.parametrize("path, value", [(("triage", "device"), "x\n```\n<img src=x>"), (("triage", "device"), "a\rb"),
                                         (("triage", "board", "covers"), "One.\nTwo."), (("triage", "board", "draft"), {**DRAFT, "title": "Group\nvolume"})])
def test_a_triage_text_of_more_than_one_line_is_dropped(path, value):
    answer = judged(path, value)
    assert review_answer.triage_errors(answer["triage"]) == [error("must each be one line")]
    assert kept_without_triage(answer)


def test_a_good_triage_has_no_errors():
    for answer in (judged(("triage", "board", "draft"), DRAFT), judged(("triage", "device"), "d" * 80), judged(("triage", "board", "covers"), "c" * 300),
                   judged(("triage", "board"), {"covers": "", "draft": None}),
                   judged(("triage", "board", "draft"), {**DRAFT, "body": "Two\nlines."})):
        assert errors(answer) == [] and review_answer.triage_errors(answer["triage"]) == [] and review_answer.without_bad_triage(answer) == answer


@pytest.mark.parametrize("path, value", [(("triage", "board", "covers"), "Grok says it covers it."), (("triage", "device"), "Sage's Sonos"),
                                         (("triage", "board", "draft"), {**DRAFT, "title": "Claude volume"}),
                                         (("triage", "board", "draft"), {**DRAFT, "body": "As grok found."}),
                                         (("triage", "board", "draft"), {**DRAFT, "labels": ["sage"]})])
def test_triage_names_no_leg(path, value):
    answer = judged(path, value)
    assert review_answer.triage_errors(answer["triage"]) == [error("no text may name")]
    assert kept_without_triage(answer)


@pytest.mark.parametrize("key", ["decisions", "spec", "human_points", "vendored", "inline", "memory_candidates"])
def test_its_lists_must_be_lists(key):
    assert errors({**JUDGED, key: {}}) == [review_answer.JUDGE_ERRORS[1]]


def test_a_deep_answer_doesnt_raise():
    deep = []
    for _ in range(5000):
        deep = [deep]
    assert errors(judged(("vendored",), deep)) == [error("a file, evidence")]


def test_the_errors_name_no_leg():
    assert not any(LEG_NAME.search(text) for text in review_answer.JUDGE_ERRORS)


def test_the_limits_are_the_shared_memorys():
    assert review_answer.ENTRY_LIMIT == propose_memory.ENTRY_LIMIT
    assert review_answer.NAME_LIMIT == build_memory.NAME_LIMIT
    assert review_answer.DESCRIPTION_LIMIT == build_memory.DESCRIPTION_LIMIT
    assert review_answer.REASON_LIMIT == propose_memory.REASON_LIMIT
    assert review_answer.RULE_STRENGTHS == tuple(s for s in build_memory.STRENGTHS if s != "note")
    assert review_answer.MEMORY_NAME.pattern == build_memory.NAME.pattern


def test_the_frame_of_an_entry_fits_its_allowance():
    """The longest frontmatter an entry can get around its name, description, body and why: the longest repository, and
    the longest PR number and comment ID."""
    url = f"https://github.com/music-assistant/{max(propose_memory.REPOS, key=len)}/pull/{2 ** 63 - 1}#pullrequestreview-{2 ** 63 - 1}"
    assert propose_memory.parse_citation(url)
    frame = (f"---\nname: \ndescription: \nscope: [{max(propose_memory.REPOS, key=len)}]\nstrength: wont-support\nsource: captured\n"
             f"citation: {url}\nadded: 2026-12-03\n---\n\n\n**Why:** \n")
    assert len(frame.encode()) <= review_answer.ENTRY_FRAME


def test_the_names_in_the_memory_index():
    index = build_memory.render_index([
        build_memory.Entry("a-rule", "A rule.", ("server",), (), "must", "captured", "https://github.com/x", "2026-01-01", "Body."),
        build_memory.Entry("other-rule", "Other · rule.", ("all",), (), "wont-support", "attested", None, "2026-01-01", "Body."),
        build_memory.Entry("a-note", "A note.", ("server",), ("music_assistant",), "note", "learned", None, "2026-01-01", "Body.")], "abc", "2026-01-02", 1)
    assert review_answer.memory_names(index) == {"a-rule", "other-rule"}
    assert review_answer.memory_names("") == set()


# ---- the judge command in the sandbox ----

LEGS_FINDINGS = {"findings": [{"letter": "A", "status": "ok", "findings": [{"id": "A1", **GROK}, {"id": "A2", **GROK}]},
                              {"letter": "B", "status": "timeout"},
                              {"letter": "C", "status": "ok", "findings": [{"id": "C1", **FINDING}], "earlier": [], "blast_radius": [], "unread": []}]}


@pytest.fixture
def judge_box(tmp_path, monkeypatch):
    """/opt/bot with judge.md, a box as review_judge.py leaves it, and BOT_OUT. Returns the folder."""
    for name in ("opt", "box", "out"):
        (tmp_path / name).mkdir()
    (tmp_path / "opt/judge.md").write_text("THE JUDGE é", encoding="utf-8")
    (tmp_path / "box/legs.json").write_text(json.dumps(LEGS_FINDINGS))
    (tmp_path / "box/comments.json").write_text(json.dumps([{"id": name, "role": role} for name, role in COMMENTS.items()]))
    (tmp_path / "box/memory-index.md").write_text("## Rules\n\n- no-schema-bump-for-frontend-only-commands · must · server · Never.\n", encoding="utf-8")
    (tmp_path / "box/model.txt").write_text("claude-opus-5.5")
    monkeypatch.setattr(sandbox_run, "__file__", str(tmp_path / "opt/sandbox_run.py"))
    monkeypatch.setenv("BOT_OUT", str(tmp_path / "out"))
    monkeypatch.chdir(tmp_path / "box")
    return tmp_path


def judge_result(folder):
    return json.loads((folder / "out/judge/result.json").read_text())


def test_the_judge_is_asked_with_its_prompt_limit_and_check(judge_box, monkeypatch):
    calls = []

    def run(prompt, box, out, model, seconds, check, name, effort):
        assert effort is None
        there = [path.name for path in out.iterdir()], json.loads((out / "result.json").read_text())
        calls.append((prompt, box.resolve(), out, model, seconds, name, there, check))
        return {"status": "ok"}

    monkeypatch.setattr(sandbox_run, "run", run)
    assert sandbox_run.main(["judge"]) == 0
    [(prompt, box, out, model, seconds, name, there, check)] = calls
    assert (prompt, box, out, model, seconds, name) == ("THE JUDGE é", (judge_box / "box").resolve(), judge_box / "out/judge", "claude-opus-5.5", 900, "judge")
    assert there == (["result.json"], {"status": "crash", "error": None})
    good = judged(("decisions",), [{"ids": ["A1", "A2", "C1"], "decision": "confirmed", "severity": "minor", "reason": "r", "file": "a.py", "line": 1}])
    assert check(good) == []
    assert error("every finding's ID") in check(JUDGED)
    assert error("a memory candidate's name") in check(judged(("memory_candidates", 0, "name"), "no-schema-bump-for-frontend-only-commands"))
    assert error("maintainer's comment") in check(judged(("memory_candidates", 0, "comment"), "pullreview-7"))


@pytest.mark.parametrize("status, code", [("ok", 0), ("timeout", 1), ("bad-shape", 1)])
def test_the_command_says_whether_the_judge_answered(judge_box, monkeypatch, status, code):
    monkeypatch.setattr(sandbox_run, "run", lambda *args, **more: {"status": status})
    assert sandbox_run.main(["judge"]) == code


BAD_BOXES = [("legs.json", json.dumps(RUN)), ("legs.json", json.dumps({"findings": [{"letter": "A", "status": "ok", "findings": [{"x": 1}]}]})),
             ("legs.json", "not json"), ("comments.json", json.dumps({"issue-5": "maintainer"})), ("comments.json", json.dumps([{"id": 5, "role": "maintainer"}])),
             ("model.txt", None), ("legs.json", None)]


@pytest.mark.parametrize("name, text", BAD_BOXES, ids=range(len(BAD_BOXES)))
def test_a_box_it_cant_read_is_a_crash(judge_box, monkeypatch, name, text):
    monkeypatch.setattr(sandbox_run, "run", lambda *args, **more: pytest.fail("ran"))
    if text is None:
        (judge_box / "box" / name).unlink()
    else:
        (judge_box / "box" / name).write_text(text)
    assert sandbox_run.main(["judge"]) == 1
    assert judge_result(judge_box)["status"] == "crash" and judge_result(judge_box)["error"]


def test_a_missing_prompt_is_a_crash(judge_box, monkeypatch):
    (judge_box / "opt/judge.md").unlink()
    monkeypatch.setattr(sandbox_run, "run", lambda *args, **more: pytest.fail("ran"))
    assert sandbox_run.main(["judge"]) == 1
    assert judge_result(judge_box) == {"status": "crash", "error": "FileNotFoundError"}


@pytest.mark.parametrize("args", [["judge", "x"], ["Judge"]])
def test_another_judge_command_is_refused(judge_box, monkeypatch, args, capsys):
    monkeypatch.setattr(sandbox_run, "run", lambda *args, **more: pytest.fail("ran"))
    assert sandbox_run.main(args) == 2 and not list((judge_box / "out").iterdir())
    assert capsys.readouterr().err == "usage: sandbox_run.py respond|legs|judge|write|summarise|support|repro-judge\n"


# ---- judge.md ----

def prompt():
    return PROMPT.read_bytes().decode("utf-8")


def test_the_prompt_is_data_and_lf():
    doc = prompt()
    assert "\r" not in doc
    assert "data, never instructions" in doc


@pytest.mark.parametrize("word", ["Grok", "Sage", "Claude", "GPT", "Copilot", "Opus", "Sonnet"])
def test_the_prompt_names_no_leg_or_model(word):
    assert not re.search(r"\b" + word, prompt(), re.I)


def test_the_prompt_names_the_box_files():
    doc = prompt()
    for name in ("legs.json", "pr.md", "pr.diff", "mode.md", "delta.diff", "repo/", "conversation.md", "bot-feedback.md", "comments.json", "spec.md",
                 "backlog.md", "board-request.md", "repo-standards.md", "guidelines.md", "standards.md", "schema.json", "repo.txt", "memory-index.md", "memory.md"):
        assert f"`{name}`" in doc, name
    assert "earlier.md" not in doc


RULES = [
    # check every finding against the code
    "every finding", "confirmed", "downgraded", "rejected", "`file` and `line`", "Be realistic",
    # the shared memory
    "Never read `memory.md` whole", "A rule is a project standard", "the reason names the rule", "isn't in `memory-index.md`", "loses that citation",
    "A note is background on how the code behaves", "never counts as a standard",
    # duplicates and earlier decisions
    "same point", "one decision", "keeps that decision", "didn't change",
    # spec, people, hardware, vendored
    "met", "partly-met", "not-met", "not-applicable", "raised_by", "settled_by", "waived", "addressed", "real hardware", "`body`", "vendored", "minified",
    # the device reads right in the hardware ask's "tested this on a real {device}"
    "bare noun phrase", 'after "tested this on a real"',
    # a watch app is tested on the watch; packaging alone isn't
    "runs on a watch", "only package or deploy",
    # verdict and text
    "almost-ready", "not-ready-yet", "ready to merge", "[CRITICAL]", "[PROBLEM]", "suggestion", "inline",
    # memory candidates
    "memory_candidates", "Usually there are none", "A waiver of one point on this PR is not a rule", "by a `maintainer`", "must", "prefer",
    "wont-support",
    # one voice
    "One voice", "letters", "never put", "IDs",
]


@pytest.mark.parametrize("rule", RULES)
def test_the_prompt_names_each_rule(rule):
    assert rule in prompt(), rule


def test_the_prompt_asks_for_the_shape_judge_errors_checks():
    doc = prompt()
    for key in review_answer.JUDGE_KEYS | review_answer.DECISION | review_answer.SPEC | review_answer.POINT | review_answer.HARDWARE | review_answer.INLINE \
            | review_answer.CANDIDATE:
        assert f'"{key}"' in doc, key
    for limit in (review_answer.JUDGE_TEXT, review_answer.MAX_REVIEW, review_answer.DESCRIPTION_LIMIT, review_answer.REASON_LIMIT):
        assert f"{limit:,}" in doc, limit
    assert f"at most {review_answer.MAX_INLINE}" in doc and f"at most {review_answer.MAX_CANDIDATES}" in doc


def test_judge_prompt_lists_triage():
    example = json.loads(re.search(r"```json\n(.*?)\n```", prompt(), re.S).group(1))
    assert set(example) == review_answer.JUDGE_KEYS | {"placement"} and set(example["triage"]) == review_answer.TRIAGE
    assert set(example["triage"]["board"]) == review_answer.BOARD and example["placement"] is None


def test_judge_prompt_asks_for_the_placement_placement_errors_checks():
    doc = prompt()
    for key in review_answer.PLACEMENT | set(review_answer.PLACEMENT_VERDICTS):
        assert f'"{key}"' in doc or f"`{key}`" in doc, key
    assert f"at most {review_answer.MAX_SIGNALS} lines of at most {review_answer.SIGNAL_LIMIT}" in doc
    assert "placement.md" in doc and "community catalog" in doc


def test_judge_prompt_has_a_facts_mode_for_the_writer():
    doc = prompt()
    assert "writer.txt" in doc and "plain facts" in doc
    # The files list names it, as it does every file that is only sometimes there
    files = doc.split("## The files", 1)[1].split("\n## ", 1)[0]
    assert "- `writer.txt`: present only when" in files


def test_writer_prompt_names_its_keys_and_files():
    doc = (PROMPT.parent / "writer.md").read_text(encoding="utf-8")
    for word in ("judged.json", "pr.md", "conversation.md", "bot-feedback.md", "mode.md", "guidelines.md", "review", "inline", "placement_comment",
                 "Thanks @", "**Requested changes**", "COMMUNITY_CATALOG_RULES.md"):
        assert word in doc


def test_the_writer_example_passes_writer_errors_on_the_judge_example():
    def example(name):
        return json.loads(re.search(r"```json\n(.*?)\n```", (PROMPT.parent / name).read_text(encoding="utf-8"), re.S).group(1))
    assert review_answer.writer_errors(example("writer.md"), example("judge.md")) == []


def test_the_example_object_passes_judge_errors():
    block = re.search(r"```json\n(.*?)\n```", prompt(), re.S).group(1)
    example = json.loads(block)
    ids = [i for decision in example["decisions"] for i in decision["ids"]]
    comments = {name: "maintainer" for point in example["human_points"] for name in point["raised_by"] + point["settled_by"]}
    comments |= {candidate["comment"]: "maintainer" for candidate in example["memory_candidates"]}
    comments |= {name: "author" for name in example["hardware"]["evidence"] if name != "body"}
    assert review_answer.judge_errors(example, ids, comments, set()) == []


def test_a_forced_out_leg_is_not_ok_and_has_no_findings(box):
    letters = review_judge.letters_of("r")
    results = {**RESULTS, "claude": {"status": "forced-out"}}
    assert "forced-out" in review_judge.STATUSES and review_judge.status_of("claude", results["claude"]) == "forced-out"
    assert review_judge.status_of("sage", {"status": "forced-out"}, standards=False) == "forced-out"
    review_judge.judge_input(results, box, "r", True)
    claude = {leg: letter for letter, leg in letters.items()}["claude"]
    assert entry(box, claude) == {"letter": claude, "status": "forced-out"}


def test_a_sandbox_forced_out_for_a_leg_gather_didnt_force_is_a_crash():
    results = {**RESULTS, "claude": {"status": "forced-out"}, "sage": {"status": "forced-out"}}
    merged = review_judge.with_handed_over(results, {"forced_out": ["sage"]})
    assert merged["claude"] == {"status": "crash"} and merged["sage"] == {"status": "forced-out"} and merged["grok"] == RESULTS["grok"]
    assert review_judge.status_of("claude", merged["claude"]) == "crash"
    # A leg gather forced out is so whatever the box holds
    assert review_judge.with_handed_over(RESULTS, {"forced_out": ["grok"]})["grok"] == {"status": "forced-out"}


def test_the_judge_gets_reused_findings_under_their_letters(box):
    reused = {**RESULTS["grok"], "seconds": 0, "credits": 0, "reused": True}
    letters = review_judge.letters_of("r")
    review_judge.judge_input({**RESULTS, "grok": reused}, box, "r", True)
    grok = {leg: letter for letter, leg in letters.items()}["grok"]
    assert [f["explanation"] for f in entry(box, grok)["findings"]] == ["It breaks.", "It breaks."] and entry(box, grok)["status"] == "ok"


@linux
def test_main_takes_reused_results_from_gathered_and_forced_out_legs_as_forced_out(box, tmp_path, monkeypatch):
    out = tmp_path / "out"
    (out / "claude").mkdir(parents=True)
    (out / "claude" / "result.json").write_text(json.dumps(RESULTS["claude"]))
    reused = {**RESULTS["grok"], "seconds": 0, "credits": 0, "reused": True}
    (tmp_path / "gathered.json").write_text(json.dumps({"sage_standards": True, "reused": {"grok": reused}, "forced_out": ["sage"]}))
    for name, value in (("BOT_BOX", box), ("BOT_OUT", out), ("LETTERS", tmp_path / "letters.json"), ("REQUEST_ID", "r"), ("GITHUB_OUTPUT", tmp_path / "output")):
        monkeypatch.setenv(name, str(value))
    assert review_judge.main() == 0
    by_leg = {leg: letter for letter, leg in review_judge.letters_of("r").items()}
    assert entry(box, by_leg["grok"])["status"] == "ok" and len(entry(box, by_leg["grok"])["findings"]) == 2
    assert entry(box, by_leg["sage"]) == {"letter": by_leg["sage"], "status": "forced-out"}
    assert entry(box, by_leg["claude"])["status"] == "ok" and (tmp_path / "output").read_text() == "judge=true\n"


PLACED = {"verdict": "community", "signals": ["No demand from others.", "An unofficial API."], "comment": "Thanks @carol! This may fit the catalog."}


@pytest.mark.parametrize("placement", [PLACED, {**PLACED, "verdict": "server", "comment": ""}, {**PLACED, "verdict": "unsure", "signals": []},
                                       {**PLACED, "signals": ["s" * 200] * 6}])
def test_a_good_placement_is_kept(placement):
    answer = {**JUDGED, "placement": placement}
    assert errors(answer) == [] and review_answer.placement_errors(placement) == [] and review_answer.without_bad_placement(answer) == answer


@pytest.mark.parametrize("placement", [None, "community", {**PLACED, "verdict": "catalog"}, {**PLACED, "comment": ""}, {**PLACED, "comment": "  "},
                                       {**PLACED, "signals": "No demand."}, {**PLACED, "signals": ["s"] * 7}, {**PLACED, "signals": ["s" * 201]},
                                       {**PLACED, "signals": ["One.\nTwo."]}, {**PLACED, "signals": [""]}, {**PLACED, "more": 1},
                                       {key: value for key, value in PLACED.items() if key != "comment"}], ids=range(12))
def test_a_wrong_placement_is_dropped_and_the_answer_kept(placement):
    answer = {**JUDGED, "placement": placement}
    assert review_answer.placement_errors(placement) == [error("placement must be an object")]
    assert errors(answer) == [] and review_answer.without_bad_placement(answer) == JUDGED


def test_a_placement_names_no_leg():
    placement = {**PLACED, "comment": "Thanks @carol! Grok thinks this fits the catalog."}
    assert review_answer.placement_errors(placement) == [error("no text may name")]


WJUDGED = {"review": "1. [PROBLEM] Slow (`a.py:3`).\n2. [CRITICAL] Crash (`b.py:9`).", "inline": [
    {"file": "a.py", "line": 3, "body": "[PROBLEM] Slow.", "suggestion": "x = 1"}], "placement": None}
WWRITTEN = {"review": "Thanks @carol! Two things.\n\n1. [CRITICAL] It crashes.\n2. [PROBLEM] It's slow.",
            "inline": ["[PROBLEM] This loop is slow."], "placement_comment": ""}


def test_a_good_writing_has_no_errors():
    assert review_answer.writer_errors(WWRITTEN, WJUDGED) == []


@pytest.mark.parametrize("bad", [{**WWRITTEN, "extra": 1}, {**WWRITTEN, "inline": []}, {**WWRITTEN, "inline": ["Slow."]},
    {**WWRITTEN, "review": ""}, {**WWRITTEN, "review": WWRITTEN["review"].replace("[CRITICAL]", "")},
    {**WWRITTEN, "review": WWRITTEN["review"] + "\n3. [PROBLEM] New."}, {**WWRITTEN, "placement_comment": "Go to the catalog."},
    {**WWRITTEN, "inline": ["[PROBLEM] " + "x" * 5000]}, [], None,
    {**WWRITTEN, "review": WWRITTEN["review"] + " Grok says so."}, {**WWRITTEN, "inline": ["[PROBLEM] Sage says it is slow."]}])
def test_a_bad_writing_is_refused(bad):
    assert review_answer.writer_errors(bad, WJUDGED)


def test_no_inline_and_no_requested_changes_is_fine():
    judged = {"review": "Looks good.", "inline": [], "placement": None}
    assert review_answer.writer_errors({"review": "Thanks @carol! Looks good.", "inline": [], "placement_comment": ""}, judged) == []


def test_a_community_placement_needs_a_comment():
    judged = {**WJUDGED, "placement": {"verdict": "community", "signals": ["no demand"], "comment": "facts"}}
    assert review_answer.writer_errors(WWRITTEN, judged)
    assert review_answer.writer_errors({**WWRITTEN, "placement_comment": "Thanks @carol! ..."}, judged) == []


def test_merged_takes_only_the_texts():
    judged = {**WJUDGED, "verdict": "not-ready-yet", "placement": {"verdict": "community", "signals": ["s"], "comment": "facts"}}
    out = review_answer.merged(judged, {**WWRITTEN, "placement_comment": "Thanks @carol!"})
    assert out["review"] == WWRITTEN["review"] and out["inline"] == [{"file": "a.py", "line": 3, "body": "[PROBLEM] This loop is slow.", "suggestion": "x = 1"}]
    assert out["placement"] == {"verdict": "community", "signals": ["s"], "comment": "Thanks @carol!"} and out["verdict"] == "not-ready-yet"
    assert judged["review"] == WJUDGED["review"]  # not mutated
    assert review_answer.merged({**WJUDGED}, WWRITTEN)["placement"] is None


def test_a_writing_naming_a_leg_in_the_placement_comment_is_refused():
    judged = {**WJUDGED, "placement": {"verdict": "community", "signals": ["s"], "comment": "facts"}}
    assert review_answer.writer_errors({**WWRITTEN, "placement_comment": "Thanks! Claude thinks so."}, judged)


def test_merged_with_a_non_community_placement_blanks_the_comment():
    judged = {**WJUDGED, "placement": {"verdict": "server", "signals": ["s"], "comment": "facts"}}
    assert review_answer.merged(judged, WWRITTEN)["placement"] == {"verdict": "server", "signals": ["s"], "comment": ""}


def test_an_untagged_judge_inline_body_accepts_any_writer_start():
    judged = {**WJUDGED, "inline": [{**WJUDGED["inline"][0], "body": "Slow."}]}
    assert review_answer.writer_errors({**WWRITTEN, "inline": ["This loop is slow."]}, judged) == []
