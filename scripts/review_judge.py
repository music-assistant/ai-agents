#!/usr/bin/env python3
"""Give the judge the legs' findings, under letters instead of the legs' names. Runs between the two sandboxes, with no token.

legs.json in the box becomes the findings alone, each finding with an ID such as A1; which letter is which leg goes to
LETTERS, outside the box.

Environment:
  BOT_BOX      the box
  BOT_OUT      the legs' results, each in <leg>/result.json
  LETTERS      the file for which letter is which leg; not in the box
  REQUEST_ID   the request, which seeds the letters' order
  GATHERED     gather's gathered.json, which says whether Sage had its standards
  GITHUB_OUTPUT  gets judge=true when a leg is ok and there is something to judge, or else judge=false
"""
import json
import os
import random
import sys
from pathlib import Path

# With -I a script doesn't find the modules beside it
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True
import review_gather  # noqa: E402
from review_answer import LEG_NAMES, claude_errors, leg_errors  # noqa: E402
from sandbox_check import check_plain  # noqa: E402
from sandbox_run import json_of, read  # noqa: E402

LEGS = ("claude", "grok", "sage")
STATUSES = ("ok", "timeout", "exit", "no-json", "bad-shape", "crash", "forced-out")
NEUTRAL = "a reviewer"
# What the legs wrote as prose, where a leg's name gives away which leg wrote it; never a file's path or a link
PROSE = ("explanation", "fix", "principle", "point", "fact", "why")


def letters_of(seed):
    """{letter: leg}, A, B and C in an order the seed shuffles."""
    legs = list(LEGS)
    random.Random(seed).shuffle(legs)
    return dict(zip("ABC", legs))


def judge_input(results, box, seed, standards=True):
    """Write legs.json's findings part from the legs' results ({leg: result.json's object or None}). Returns {letter: leg}."""
    letters, entries = letters_of(seed), []
    ids = iter(finding_ids(results, letters, standards))
    for letter, leg in letters.items():
        status = status_of(leg, results.get(leg), standards)
        if status != "ok":
            entries.append({"letter": letter, "status": status})
            continue
        answer = results[leg]["answer"]
        entry = {"letter": letter, "status": status, "findings": [{"id": next(ids), **unnamed(finding)} for finding in findings_of(leg, answer)]}
        if leg == "claude":
            entry |= {key: [unnamed(item) for item in answer[key]] for key in ("earlier", "blast_radius", "unread")}
        entries.append(entry)
    review_gather.put(box, "legs.json", json.dumps({"findings": entries}, ensure_ascii=False, indent=1))
    return letters


def finding_ids(results, letters, standards=True):
    """The findings' IDs the judge gets, in legs.json's order: each ok leg's findings numbered after its letter, as A1, A2."""
    return [f"{letter}{number}" for letter, leg in letters.items() if status_of(leg, results.get(leg), standards) == "ok"
            for number in range(1, len(findings_of(leg, results[leg]["answer"])) + 1)]


def findings_of(leg, answer):
    return answer["findings"] if leg == "claude" else answer


def unnamed(item):
    """A finding or fact of a leg with each leg's name in its prose replaced by a neutral word."""
    return {key: LEG_NAMES.sub(NEUTRAL, value) if key in PROSE and isinstance(value, str) else value for key, value in item.items()}


def sage_standards(gathered):
    """Whether Sage had its standards, by gathered.json; without them its findings don't count (ruling S12)."""
    return not (isinstance(gathered, dict) and gathered.get("sage_standards") is False)


def handed_over(gathered):
    """The legs gather didn't leave to the sandbox, as results: those reused from an earlier run, and those forced out. Read from gathered.json,
    never from the box, where a leg could have written them."""
    gathered = gathered if isinstance(gathered, dict) else {}
    reused, forced = gathered.get("reused"), gathered.get("forced_out")
    found = {leg: result for leg, result in (reused if isinstance(reused, dict) else {}).items() if leg in LEGS}
    return found | {leg: {"status": "forced-out"} for leg in (forced if isinstance(forced, list) else []) if leg in LEGS}


def with_handed_over(results, gathered):
    """The legs' results with what gather handed over laid over them. Only gather decides a leg is forced out: a sandbox's own "forced-out"
    is a crash, and a leg gather forced out is so whatever the sandbox wrote."""
    box = {leg: {"status": "crash"} if isinstance(result, dict) and result.get("status") == "forced-out" else result for leg, result in results.items()}
    return box | handed_over(gathered)


def status_of(leg, result, standards=True):
    """A leg's status, with an ok answer checked again: the sandbox wrote it. Sage without its standards failed. A leg forced out is not ok."""
    status = result.get("status") if isinstance(result, dict) else None
    if status == "forced-out":
        return status
    if leg == "sage" and not standards:
        return "failed"
    if status not in STATUSES:
        return "crash"
    if status == "ok":
        answer = result.get("answer")
        if claude_errors(answer) if leg == "claude" else leg_errors(answer, leg):
            return "bad-shape"
    return status


def main():
    try:
        env = os.environ
        box, out = Path(env["BOT_BOX"]), Path(env["BOT_OUT"])
        # The legs had the box: before anything is written into it, nothing in it may be a link
        check_plain(box)
        results = {leg: json_of(read(out / leg / "result.json")) for leg in LEGS}
        gathered = json.loads(Path(env["GATHERED"]).read_text())
        standards = sage_standards(gathered)
        results = with_handed_over(results, gathered)
        letters = judge_input(results, box, env["REQUEST_ID"], standards)
        Path(env["LETTERS"]).write_text(json.dumps(letters))
        judged = not gathered.get("covered_by") and any(status_of(leg, result, standards) == "ok" for leg, result in results.items())
        with open(env["GITHUB_OUTPUT"], "a") as output:
            output.write(f"judge={'true' if judged else 'false'}\n")
    except Exception as err:
        # Its own words may hold text of the legs
        print(f"judge input failed: {type(err).__name__}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
