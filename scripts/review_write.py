#!/usr/bin/env python3
"""Give the writer the judge's answer, and put the writer's texts in it. Runs between the sandboxes, with no token.

  review_write.py input   an ok judge's answer goes into the box as judged.json; GITHUB_OUTPUT gets write=true, or else write=false
  review_write.py merge   MERGED gets the judge's result to hand over: with the writer's texts in its answer, or failed as the writer did

Environment:
  BOT_BOX         the box
  BOT_JUDGE_OUT   the judge's result, in judge/result.json
  BOT_WRITER_OUT  the writer's result, in writer/result.json
  MERGED          the file for the merged result; not in the box
  GITHUB_OUTPUT   gets write=true or write=false
"""
import json
import os
import sys
from pathlib import Path

# With -I a script doesn't find the modules beside it
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True
import review_gather  # noqa: E402
from review_answer import merged, writer_errors  # noqa: E402
from review_judge import STATUSES  # noqa: E402
from sandbox_check import check_plain  # noqa: E402
from sandbox_run import json_of, read  # noqa: E402


def merged_result(judge, writer):
    """The judge's result with the writer's texts in its answer. A writer that failed fails the judge, without its answer: an ok
    judge's own texts are facts for the writer, never posted. A judge that failed is handed over as it is."""
    if not (isinstance(judge, dict) and judge.get("status") == "ok"):
        return judge
    writer = writer if isinstance(writer, dict) else {}
    # Only gather forces a part out
    status = writer.get("status") if writer.get("status") in STATUSES and writer.get("status") != "forced-out" else "crash"
    if status == "ok" and writer_errors(writer.get("answer"), judge["answer"]):
        status = "bad-shape"
    if status != "ok":
        return {**{key: value for key, value in judge.items() if key != "answer"}, "status": status}
    return {**judge, "answer": merged(judge["answer"], writer["answer"])}


def judge_of(env):
    return json_of(read(Path(env["BOT_JUDGE_OUT"]) / "judge" / "result.json"))


def give(env):
    """Put an ok judge's answer in the box. Returns whether there is something to write."""
    box, judge = Path(env["BOT_BOX"]), judge_of(env)
    # The judge had the box: before anything is written into it, nothing in it may be a link
    check_plain(box)
    write = isinstance(judge, dict) and judge.get("status") == "ok"
    if write:
        review_gather.put(box, "judged.json", json.dumps(judge["answer"], ensure_ascii=False, indent=1))
    with open(env["GITHUB_OUTPUT"], "a") as output:
        output.write(f"write={'true' if write else 'false'}\n")
    return write


def merge(env):
    writer = json_of(read(Path(env["BOT_WRITER_OUT"]) / "writer" / "result.json"))
    Path(env["MERGED"]).write_text(json.dumps(merged_result(judge_of(env), writer)))


def main(args):
    if args not in (["input"], ["merge"]):
        print("usage: review_write.py input|merge", file=sys.stderr)
        return 2
    try:
        give(os.environ) if args == ["input"] else merge(os.environ)
    except Exception as err:
        # Its own words may hold text of the models
        print(f"writer {args[0]} failed: {type(err).__name__}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
