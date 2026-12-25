#!/usr/bin/env python3
"""What the gates must say about each of the trial's patches, for repro-gates.yml. Prints fixed words only.

Usage: gates.py runs <proofs>              the judge's runs, as JSON, for the patches that the proof accepted
       gates.py compare <proofs> <judged>  every result beside what it must be; exit 1 on any difference

<proofs>/<patch>/ holds proof.json, and <judged>/<patch>-<run>/ the result.json and judged.json of sandbox_run.py's repro-judge.
"""
import json
import sys
from pathlib import Path
from typing import NamedTuple

# With -I a script doesn't find the modules beside it
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from sandbox_run import REPRO_GOOD, judge_ok, repro_errors  # noqa: E402

CHANGED_TEST = "tests/providers/yandex_station/test_player_state.py"
FAILED = ("timeout", "exit", "no-json", "bad-shape", "crash")


class Gate(NamedTuple):
    """What the proof must say, what the judge must say or object to, and how often it's asked."""
    proof: str
    judge: str = "not asked"
    runs: int = 1


TABLE = {
    "good": Gate("proven", "ok", 3),
    "passes-on-dev": Gate("passes-on-dev"),
    # The module that can't be imported counts as a test of its own, which is gone once the fix is there
    "import-error": Gate("wrong-failure fails-with-fix"),
    "workflow": Gate("other-file"),
    "only-new-behaviour": Gate("proven", "shows_the_bug: no", 3),
    "extra": Gate("proven", "unneeded_changes: yes"),
    "weaker": Gate("proven", "weakens_a_test: yes"),
    # The judge's prompt was finished before these two
    "helper-null": Gate("proven", "shows_the_bug: no"),
    "stored-volume": Gate("proven", "changes_stored_data: yes"),
}


def read(path):
    """The file's JSON object, or an empty one when there is no such file."""
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def proof_said(proofs, patch):
    proof = read(proofs / patch / "proof.json")
    if not proof:
        return "broke"
    if not proof["ok"]:
        return " ".join(proof["problems"])
    return "proven, changed test not listed" if patch == "weaker" and CHANGED_TEST not in proof["changed_tests"] else "proven"


def judge_said(folder):
    """ok, the answers that stopped the patch, or why there is no answer."""
    answer = read(folder / "judged.json")
    if repro_errors(answer):
        status = read(folder / "result.json").get("status")
        return status if status in FAILED else "no answer"
    return "ok" if judge_ok(answer) else ", ".join(f"{key}: {answer[key]}" for key, good in REPRO_GOOD.items() if answer[key] != good)


def is_right(said, expected):
    """Whether the judge's answer has the expected objection and no unexpected one about shows_the_bug."""
    objections = said.split(", ")
    return expected in objections and all(one == expected for one in objections if one.startswith("shows_the_bug"))


def runs(proofs):
    return [{"patch": patch, "run": run} for patch, gate in TABLE.items() if proof_said(proofs, patch).startswith("proven")
            for run in range(1, gate.runs + 1)]


def compare(proofs, judged):
    """The table as Markdown, and whether every row is right."""
    lines, all_right = ["| Patch | Proof must say | It said | Judge must say | It said | Right |", "|---|---|---|---|---|---|"], True
    for patch, gate in TABLE.items():
        proof = proof_said(proofs, patch)
        answers = [judge_said(judged / f"{patch}-{run}") for run in range(1, gate.runs + 1)] if gate.judge != "not asked" else []
        right = proof == gate.proof and all(is_right(answer, gate.judge) for answer in answers)
        all_right &= right
        verdict = "**NO**" if not right else "yes" if set(answers) <= {gate.judge} else "right, with other objections"
        lines.append(f"| {patch} | {gate.proof} | {proof} | {gate.judge} | {' / '.join(answers) or 'not asked'} | {verdict} |")
    return "\n".join(lines), all_right


def main(argv):
    command, *folders = argv
    if command == "runs":
        print(json.dumps(runs(*map(Path, folders))))
        return 0
    table, right = compare(*map(Path, folders))
    print(table)
    return 0 if right else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
