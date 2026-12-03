#!/usr/bin/env python3
"""Give the judge the legs' findings, under letters instead of the legs' names. Runs between the two sandboxes, with no token.

legs.json in the box becomes the findings alone, each finding with an ID such as A1; which letter is which leg goes to
LETTERS, outside the box.

Environment:
  BOT_BOX      the box
  BOT_OUT      the legs' results, each in <leg>/result.json
  LETTERS      the file for which letter is which leg; not in the box
  REQUEST_ID   the request, which seeds the letters' order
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
from review_answer import claude_errors, leg_errors  # noqa: E402
from sandbox_run import json_of, read  # noqa: E402

LEGS = ("claude", "grok", "sage")
STATUSES = ("ok", "timeout", "exit", "no-json", "bad-shape", "crash")


def letters_of(seed):
    """{letter: leg}, A, B and C in an order the seed shuffles."""
    legs = list(LEGS)
    random.Random(seed).shuffle(legs)
    return dict(zip("ABC", legs))


def judge_input(results, box, seed):
    """Write legs.json's findings part from the legs' results ({leg: result.json's object or None}). Returns {letter: leg}."""
    letters, entries = letters_of(seed), []
    for letter, leg in letters.items():
        status = status_of(leg, results.get(leg))
        if status != "ok":
            entries.append({"letter": letter, "status": status})
            continue
        answer = results[leg]["answer"]
        findings = answer["findings"] if leg == "claude" else answer
        entry = {"letter": letter, "status": status, "findings": [{"id": f"{letter}{number}", **finding} for number, finding in enumerate(findings, 1)]}
        if leg == "claude":
            entry |= {key: answer[key] for key in ("earlier", "blast_radius", "unread")}
        entries.append(entry)
    review_gather.put(box, "legs.json", json.dumps({"findings": entries}, ensure_ascii=False, indent=1))
    return letters


def status_of(leg, result):
    """A leg's status, with an ok answer checked again: the sandbox wrote it."""
    status = result.get("status") if isinstance(result, dict) else None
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
        results = {leg: json_of(read(out / leg / "result.json")) for leg in LEGS}
        letters = judge_input(results, box, env["REQUEST_ID"])
        Path(env["LETTERS"]).write_text(json.dumps(letters))
        judged = any(status_of(leg, result) == "ok" for leg, result in results.items())
        with open(env["GITHUB_OUTPUT"], "a") as output:
            output.write(f"judge={'true' if judged else 'false'}\n")
    except Exception as err:
        # Its own words may hold text of the legs
        print(f"judge input failed: {type(err).__name__}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
