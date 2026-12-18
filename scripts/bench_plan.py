#!/usr/bin/env python3
"""The bench's steps that run no model: its plan, the refresh each row replays, the writer's model in the box, and models.json.

  bench_plan.py plan                 checks the dispatch's inputs; GITHUB_OUTPUT gets the matrix and the writers
  bench_plan.py request              GITHUB_OUTPUT gets request, the row's refresh as review.yml's request input, if its PR's head is the entry's
  bench_plan.py writer MODEL EFFORT  the box's writer-model.txt and writer-effort.txt, for the next writer
  bench_plan.py models               prints models.json: the row's judge and the writers, with their efforts

Environment:
  ENTRIES, JUDGE_MODELS, WRITER_MODELS, LABEL   plan: the dispatch's inputs
  REPO, PR, HEAD12, READ_TOKEN                  request: the row's PR and head, and a token that can read the PR
  BOT_BOX                                       writer: the box
  JUDGE, JUDGE_EFFORT, WRITERS                  models: the row's judge and the plan's writers
  GITHUB_OUTPUT
"""
import base64
import json
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

# With -I a script doesn't find the modules beside it
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True
import poll_replies as pr  # noqa: E402
import respond_gather as rg  # noqa: E402
import review_gather  # noqa: E402
from review_gather import NAME  # noqa: E402
from sandbox_check import check_plain  # noqa: E402

ENTRY = re.compile(r"([a-z-]+)#([1-9][0-9]{0,8})@([\w-]+)@([0-9a-f]{12})", re.A)
LABEL = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,39}", re.A)
MAX_ROWS = 256  # the most rows GitHub runs of one matrix
MAX_WRITERS = 2  # bench.yml has the steps of two writers


class Refused(ValueError):
    """An input the bench doesn't take, in this script's own words."""


def bench_plan(entries, judges, writers, now):
    """The matrix's rows, one per entry and judge, and the writers as [(model, effort)]. The rows of an entry share one refresh, named by
    now, so that its findings get the same letters for every judge. Raises Refused for an input the bench doesn't take."""
    found = [entry_of(text) for text in entries.split()]
    if not found or len({(repo, number) for repo, number, *_ in found}) != len(found):
        raise Refused("there must be entries, each of another PR")
    judges, writers = models_of(judges), models_of(writers)
    if len(writers) > MAX_WRITERS:
        raise Refused(f"at most {MAX_WRITERS} writers")
    rows = [{"repo": repo, "pr": number, "entry": entry, "head12": head12, "request_id": f"{repo}-{number}-refresh-{head12}-{now:%y%m%d%H%M}",
             "judge": model, "judge_effort": effort, "judge_index": index}
            for repo, number, entry, head12 in found for index, (model, effort) in enumerate(judges, 1)]
    if len(rows) > MAX_ROWS:
        raise Refused("more rows than a matrix runs")
    return {"include": rows, "writers": writers}


def entry_of(text):
    """(repo, pr, request_id, head12) of repo#pr@request_id@head12, where the request is a review of that PR. Raises Refused."""
    found = ENTRY.fullmatch(text)
    if not found or found[1] not in pr.REPOS:
        raise Refused("an entry isn't repo#pr@request_id@head12")
    repo, number, entry, head12 = found.groups()
    if not re.fullmatch(rf"{repo}-{number}-((issue|review)-[1-9][0-9]*|push-{head12})", entry):
        raise Refused("an entry's request isn't a review of its PR")
    return repo, int(number), entry, head12


def models_of(text):
    """[(model, effort)] of comma-separated model or model:effort, the effort "" for the model's own. Raises Refused."""
    found = []
    for item in text.split(","):
        model, colon, effort = item.strip().partition(":")
        if not NAME.fullmatch(model) or colon and not NAME.fullmatch(effort):
            raise Refused("a model isn't model or model:effort")
        found.append((model, effort))
    return found


def clock():
    return datetime.now(timezone.utc)


def plan(env):
    if not LABEL.fullmatch(env["LABEL"]):
        raise Refused("the label can't name an artifact")
    planned = bench_plan(env["ENTRIES"], env["JUDGE_MODELS"], env["WRITER_MODELS"], clock())
    writers = planned["writers"]
    # Each writer's step pair reads its own; a second that isn't there is empty, and its steps don't run
    each = "".join(f"writer_{n}_model={model}\nwriter_{n}_effort={effort}\n"
                   for n, (model, effort) in enumerate(writers + [("", "")] * (MAX_WRITERS - len(writers)), 1))
    with open(env["GITHUB_OUTPUT"], "a") as output:
        output.write(f"matrix={json.dumps({'include': planned['include']})}\nwriters={' '.join(f'{m}:{e}' for m, e in writers)}\n"
                     f"writer_count={len(writers)}\n{each}")


def request(env):
    """The row's refresh, which gather checks again: the entry's full head against the log and the PR."""
    repo, number, head12 = env["REPO"], env["PR"], env["HEAD12"]
    if repo not in pr.REPOS or not re.fullmatch(r"[1-9][0-9]{0,8}", number) or not re.fullmatch(r"[0-9a-f]{12}", head12):
        raise Refused("the row isn't one of the plan's")
    pull = rg.api("GET", f"repos/{pr.ORG}/{repo}/pulls/{number}", env["READ_TOKEN"])
    head = ((pull or {}).get("head") or {}).get("sha")
    if not rg.is_sha(head) or head[:12] != head12:
        raise Refused("the PR's head isn't the entry's any more")
    told = {"repo": repo, "pr": int(number), "action": "refresh", "head_sha": head, "requested_by": "", "comments": []}
    with open(env["GITHUB_OUTPUT"], "a") as output:
        output.write(f"request={base64.b64encode(json.dumps(told).encode()).decode()}\n")


def writer(env, model, effort):
    if not NAME.fullmatch(model) or effort and not NAME.fullmatch(effort):
        raise Refused("the writer's model or effort isn't a name")
    box = Path(env["BOT_BOX"])
    # A writer had the box: before anything is written into it, nothing in it may be a link
    check_plain(box)
    review_gather.put(box, "writer-model.txt", model)
    review_gather.put(box, "writer-effort.txt", effort)


def models(env):
    writers = [item.partition(":")[::2] for item in env["WRITERS"].split()]
    print(json.dumps({"judge": {"model": env["JUDGE"], "effort": env["JUDGE_EFFORT"]},
                      "writers": [{"n": n, "model": model, "effort": effort} for n, (model, effort) in enumerate(writers, 1)]}, indent=1))


def main(args):
    commands = {("plan", 0): plan, ("request", 0): request, ("writer", 2): writer, ("models", 0): models}
    command = commands.get((args[0], len(args) - 1)) if args else None
    if not command:
        print("usage: bench_plan.py plan | request | writer MODEL EFFORT | models", file=sys.stderr)
        return 2
    try:
        command(os.environ, *args[1:])
    except Refused as err:
        print(f"bench {args[0]} refused: {err}")
        return 1
    except Exception as err:
        print(f"bench {args[0]} failed: {type(err).__name__}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
