#!/usr/bin/env python3
"""Publish a replayed candidate as Bot-MArley's draft PR against music-assistant/server dev, and link it from the support issue's
status. Runs in support.yml's publish job, after replay. No model runs here, and nothing of the evidence or of server is run: the
evidence is read as data and must match, byte for byte, the test and change this repo's recipe makes of the server source GitHub
serves at the commit replay tested, which must still be dev's head.

The branch is marley/support-{issue} on server, and holds one commit on that head with the recipe's two files. A branch that holds
anything else is never written, a PR ever opened from it is never opened again, and a server PR by someone else that names the
issue is followed instead. Anything missing, stale, altered or not allowed publishes nothing, is saved in the entry and
told to Discord. Nothing merges, closes or marks the PR ready.

Environment:
  ISSUE, REQUEST_ID   the dispatch's inputs
  EVIDENCE            the folder replay's artifact was downloaded to
  GITHUB_RUN_ID       this run, which act's entry must have claimed for replay
  BOT_TOKEN           Bot-MArley's token: writes the branch on server, opens the draft, edits the status and labels
  STATE_TOKEN         reads support.json and the entry, and saves what was published in it
  GITHUB_REPOSITORY   this repo (music-assistant/pr-triage)
  SUPPORT_ISSUES, SUPPORT_REPLAY, SUPPORT_PUBLISH   all on, or nothing happens
  ALARM_WEBHOOK_URL   Discord webhook (optional)
"""
import hashlib
import json
import os
import re
import sys
from pathlib import Path
from urllib.parse import quote

# With -I a script doesn't find the modules beside it
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True
import poll_replies as pr  # noqa: E402
import responses  # noqa: E402
import support_act as act  # noqa: E402
import support_fix as fixes  # noqa: E402
import support_replay as replay  # noqa: E402
import support_router  # noqa: E402
import support_status  # noqa: E402
from respond_act import now  # noqa: E402
from respond_gather import again, api  # noqa: E402

SERVER, BASE = fixes.SERVER, "dev"
TEST_PATH = "tests/controllers/player_queues/test_prequeued_sleep.py"
EVIDENCE = {"result.json", replay.TEST, "candidate.diff"}
MAX_EVIDENCE = 256_000  # bytes in one file of it
TITLE = "Stop end-of-item sleep before a prequeued item starts"
SHA = re.compile(r"[0-9a-f]{40}")


class Unsafe(Exception):
    """Why nothing was published, in one word."""


def main():
    env = os.environ
    if not (env.get("SUPPORT_ISSUES") == env.get("SUPPORT_REPLAY") == env.get("SUPPORT_PUBLISH") == "on"):
        print("SUPPORT_ISSUES, SUPPORT_REPLAY or SUPPORT_PUBLISH isn't on: publishing nothing")
        return 0
    issue, rid, run = env["ISSUE"], env["REQUEST_ID"], env["GITHUB_RUN_ID"]
    if not (re.fullmatch(r"[1-9][0-9]{0,8}", issue) and re.fullmatch(r"[1-9][0-9]{0,19}", run)
            and re.fullmatch(rf"support-{issue}-(new|edited|reply|team)-[0-9a-f]{{1,20}}", rid)):
        print("the dispatch's inputs aren't a request's")
        return 1
    tokens = {"bot": env["BOT_TOKEN"], "state": env["STATE_TOKEN"]}
    try:
        print(publish(int(issue), rid, run, Path(env["EVIDENCE"]), tokens)["state"])
        return 0
    except Unsafe as err:
        word = str(err)
    except Exception as err:  # its words may name what an issue holds: only its kind and code
        word = f"failed: {type(err).__name__} {getattr(err.__cause__, 'code', '')}".rstrip()
    print(f"not published: {word}")
    if not pr.notify(f"Bot-MArley didn't publish a fix ({word}) for support#{issue} ({rid})"):
        print("Discord didn't take it")
    return 1


def publish(issue, rid, run, folder, tokens):
    """Publish the run's candidate, or find what was published or is there. Returns what the entry saves of it; raises Unsafe."""
    triage = os.environ["GITHUB_REPOSITORY"]
    entry = responses.find(responses.read(pr.api, triage, act.REPO, issue, tokens["state"]), rid)
    if not (entry and entry.get("outcome") == "done" and entry.get("replay_run") == run):
        raise Unsafe("unclaimed")  # no entry of this run's to save to
    done = entry.get("publish")
    if isinstance(done, dict) and done.get("state") in ("published", "existing"):
        return done

    def save(state, **more):
        record = {"state": state, "time": now(), **more}
        again(responses.save, api, triage, act.REPO, issue, {**entry, "publish": record}, tokens["state"])
        return record

    try:
        fix = published(issue, rid, run, folder, tokens, triage)
    except Unsafe as err:
        save("refused", reason=str(err))
        raise
    record = save("published" if fix["ours"] else "existing", pr=fix["number"])
    comments = act.issue_comments(issue, tokens["bot"])
    found = support_status.find(comments)
    old = support_status.parse(found["body"]) if found else {}
    if act.is_muted(issue, triage, tokens["state"]):
        return record  # the follow links it once the issue is unmuted
    fixes.save_status(issue, fix, tokens["bot"], old, found)
    return record


def published(issue, rid, run, folder, tokens, triage):
    """The fix to follow: Bot-MArley's draft, made now or before, or someone else's PR. Raises Unsafe before writing anything when
    the issue, the evidence, the bot's permission or the branch doesn't allow it."""
    bot = tokens["bot"]
    found = api("GET", f"repos/{pr.ORG}/{act.REPO}/issues/{issue}", bot)
    if not found or found.get("state") != "open":
        raise Unsafe("closed")
    if {label["name"] for label in found.get("labels") or []} & support_router.SKIP_LABELS:
        raise Unsafe("held")
    if act.is_muted(issue, triage, tokens["state"]):
        raise Unsafe("muted")
    status = support_status.find(act.issue_comments(issue, bot))
    old = support_status.parse(status["body"]) if status else {}
    if old.get("took_over") is True:
        raise Unsafe("taken-over")
    if fix := support_status.fix_of(old):
        return fix
    revision = ((api("GET", f"repos/{SERVER}/branches/{BASE}", bot) or {}).get("commit") or {}).get("sha") or ""
    source = api("GET", f"repos/{SERVER}/contents/{replay.SOURCE}?ref={revision}", bot, accept="application/vnd.github.raw", raw=True)
    if not SHA.fullmatch(revision) or not isinstance(source, str):
        raise Unsafe("server")
    changed = checked(folder, issue, rid, run, revision, source)
    # A merged PR that dev already had when the replay still showed the bug only mentioned the issue
    others = [item for item in fixes.others(issue, bot, team=pr.team_list(triage, tokens["state"]))
              if not (item["pull_request"].get("merged_at") and merged_into(item["number"], revision, bot))]
    if others:
        return fixes.found(others[0])
    if ((api("GET", f"repos/{SERVER}", bot) or {}).get("permissions") or {}).get("push") is not True:
        raise Unsafe("permission")
    branch = f"marley/support-{issue}"
    listed = f"repos/{SERVER}/pulls?head={quote(f'{pr.ORG}:{branch}', safe='')}&state=all"
    if ours := api("GET", listed, bot):
        return ours_at(ours[0])  # also a closed one, which is never opened again
    commit_on(issue, branch, revision, changed, bot)
    pull = act.made(lambda: pr.api("POST", f"repos/{SERVER}/pulls", bot, {
        "title": TITLE, "head": branch, "base": BASE, "body": description(issue, run, revision, triage),
        "draft": True}), lambda: (api("GET", listed, bot) or [None])[0])
    if not pull:
        raise RuntimeError("the PR can't be found")
    return ours_at(pull)


def checked(folder, issue, rid, run, revision, source):
    """The changed source, when the evidence is exactly what replay writes for a passing candidate of this request and run, tested on
    revision. Raises Unsafe otherwise: stale when only the commit differs."""
    files = {path.name: path for path in folder.iterdir()} if folder.is_dir() and not folder.is_symlink() else {}
    if set(files) != EVIDENCE or any(p.is_symlink() or not p.is_file() or p.stat().st_size > MAX_EVIDENCE for p in files.values()):
        raise Unsafe("evidence")
    try:
        result = json.loads(files["result.json"].read_bytes())
    except (ValueError, RecursionError):
        raise Unsafe("evidence") from None
    expected = {"issue": issue, "run": int(run), "request_id": rid, "recipe": "prequeued-sleep", "state": "candidate-passed",
                "stage": "candidate", "revision": revision, "test_sha256": hashlib.sha256(replay.REGRESSION.encode()).hexdigest(),
                "baseline": "missing-stop", "regression": "passed", "existing": "passed"}
    same = isinstance(result, dict) and set(result) == set(expected) and all(type(result[k]) is type(v) for k, v in expected.items())
    if not (same and result == expected):
        raise Unsafe("stale" if same and {**result, "revision": revision} == expected else "evidence")
    changed = replay.candidate(source)
    if changed is None:
        raise Unsafe("server")
    if files[replay.TEST].read_bytes() != replay.REGRESSION.encode() or files["candidate.diff"].read_bytes() != replay.diff_of(source, changed):
        raise Unsafe("evidence")
    return changed


def commit_on(issue, branch, revision, changed, token):
    """Make the branch one commit on revision with the change and the test, or find it made. An earlier attempt's commit on an older
    dev, exactly what the recipe makes on its parent, is moved on. Raises Unsafe when the branch holds anything else: a maintainer
    may push to it."""
    tree = recipe_tree(revision, token, changed)
    if tree is None:
        raise Unsafe("server")
    ref = api("GET", f"repos/{SERVER}/git/ref/heads/{branch}", token)
    head, force = ((ref or {}).get("object") or {}).get("sha"), False
    if head and head != revision:
        commit = api("GET", f"repos/{SERVER}/git/commits/{head}", token) or {}
        parents, made_tree = [p["sha"] for p in commit.get("parents") or []], (commit.get("tree") or {}).get("sha")
        if made_tree == tree and parents == [revision]:
            return  # made by an earlier attempt
        # A branch left at a commit of dev's, or the recipe's own commit on an older dev; anything else is never overwritten
        force = len(parents) == 1 and on_dev(parents[0], revision, token) and made_tree == recipe_tree(parents[0], token)
        if not (force or on_dev(head, revision, token)):
            raise Unsafe("branch")
    elif not head:
        pr.api("POST", f"repos/{SERVER}/git/refs", token, {"ref": f"refs/heads/{branch}", "sha": revision})
    made = pr.api("POST", f"repos/{SERVER}/git/commits", token, {
        "message": f"{TITLE}\n\nRelated to music-assistant/support#{issue}.", "tree": tree, "parents": [revision]})
    # A forced move can't name the head it replaces: read it again just before, to leave a push since alone
    if force and ((api("GET", f"repos/{SERVER}/git/ref/heads/{branch}", token) or {}).get("object") or {}).get("sha") != head:
        raise Unsafe("branch")
    try:
        moved = pr.api("PATCH", f"repos/{SERVER}/git/refs/heads/{branch}", token, {"sha": made["sha"], "force": force})
    except RuntimeError as err:
        if getattr(err.__cause__, "code", None) != 422:
            raise
        moved = None  # not a fast forward: someone moved the branch since it was read
    if moved is None:
        raise Unsafe("branch")


def recipe_tree(parent, token, changed=None):
    """The tree of the recipe's commit on parent: its change and the test on parent's files; None when the recipe can't change
    parent's source. Trees are named by what they hold, so making one again finds the same."""
    base = api("GET", f"repos/{SERVER}/git/commits/{parent}", token)
    if changed is None:
        source = api("GET", f"repos/{SERVER}/contents/{replay.SOURCE}?ref={parent}", token, accept="application/vnd.github.raw", raw=True)
        changed = replay.candidate(source) if isinstance(source, str) else None
    if not base or changed is None:
        return None
    return again(pr.api, "POST", f"repos/{SERVER}/git/trees", token, {"base_tree": base["tree"]["sha"], "tree": [
        {"path": replay.SOURCE, "mode": "100644", "type": "blob", "content": changed},
        {"path": TEST_PATH, "mode": "100644", "type": "blob", "content": replay.REGRESSION}]})["sha"]


def merged_into(number, revision, token):
    """Whether a merged server PR's merge commit is revision or one of its ancestors."""
    pull = api("GET", f"repos/{SERVER}/pulls/{number}", token) or {}
    return bool(SHA.fullmatch(pull.get("merge_commit_sha") or "")) and on_dev(pull["merge_commit_sha"], revision, token)


def on_dev(sha, revision, token):
    """Whether a commit is revision or one of its ancestors on server."""
    return (api("GET", f"repos/{SERVER}/compare/{sha}...{revision}", token) or {}).get("status") in ("ahead", "identical")


def ours_at(pull):
    """The fix to follow for Bot-MArley's PR, at the stage it is in; the follow finds the build of a merged one."""
    stage = "merged" if pull.get("merged_at") else "review" if pull.get("state") == "open" else "closed"
    return {"number": pull["number"], "ours": True, "stage": stage, "build": None, "superseded": None}


def description(issue, run, revision, triage):
    """The PR's body, from the template server asks for. Fixed words and numbers only: nothing an issue or a model wrote."""
    digest = hashlib.sha256(replay.REGRESSION.encode()).hexdigest()
    return f"""{pr.WRITER_NOTE}

# What does this implement/fix?

A draft by Bot-MArley for a maintainer to review and take over. No maintainer has reviewed it yet; it isn't ready to merge.

When the sleep timer is set to stop at the end of the current item and the player already holds the next queue item, the player can \
start that item before the queue stops. This schedules a stop just before the current item ends when the next item was already \
handed to the player, and stops only if that timer is still the one set.

Offline evidence from [this run](https://github.com/{triage}/actions/runs/{run}), on `{BASE}` at {revision}:

- `{TEST_PATH}` (sha256 `{digest}`) fails with the missing stop before the change and passes after it.
- The existing pause, cancellation and position tests in `{replay.SUITE}` pass with the change.
- It tests scheduling with a simulated clock, not playback on a device. The reporter is asked to test a release that has it.

**Related issue (if applicable):**

- related issue https://github.com/music-assistant/support/issues/{issue}

## Types of changes

- [x] Bugfix (non-breaking change which fixes an issue) — `bugfix`
- [ ] New feature (non-breaking change which adds functionality) — `new-feature`
- [ ] Enhancement to an existing feature — `enhancement`
- [ ] New music/player/metadata/plugin provider — `new-provider`
- [ ] Breaking change (fix or feature that would cause existing functionality to not work as expected) — `breaking-change`
- [ ] Refactor (no behaviour change) — `refactor`
- [ ] Documentation only — `documentation`
- [ ] Maintenance / chore — `maintenance`
- [ ] CI / workflow change — `ci`
- [ ] Dependencies bump — `dependencies`

- [ ] Worth a mention in the release blog post — `noteworthy-change`

## Checklist

A maintainer who takes this over checks these before marking it ready.

- [ ] The code change is tested and works locally.
- [ ] `pre-commit run --all-files` passes.
- [ ] `pytest` passes, and tests have been added/updated under `tests/` where applicable.
- [ ] For changes to shared models, the companion PR in `music-assistant/models` is linked.
- [ ] For changes affecting the UI, the companion PR in `music-assistant/frontend` is linked.
- [ ] I have read and complied with the project's [AI Policy](https://github.com/music-assistant/.github/blob/main/AI_POLICY.md) for any AI-assisted contributions.
- [ ] I have [raised a PR against the documentation repository](https://github.com/music-assistant/music-assistant.io/blob/main/CONTRIBUTING.md) targeting the main or beta branch as appropriate.
"""


if __name__ == "__main__":
    sys.exit(main())
