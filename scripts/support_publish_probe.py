#!/usr/bin/env python3
"""A one-off live probe of support_publish's writes on music-assistant/server as Bot-MArley, for pr-triage#1161; removed before it
merges. It touches no support issue, entry or status: it makes marley/support-probe-{run} with the recipe's commit on dev's parent,
checks a rerun writes nothing, moves the commit onto dev, checks a commit of someone else's is never overwritten, opens a draft PR and
reads it as the publish and follow jobs would, then closes the PR and deletes the branch whatever happened.

Environment: BOT_TOKEN (Bot-MArley's token), GITHUB_RUN_ID.
"""
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True
import poll_replies as pr  # noqa: E402
import support_fix as fixes  # noqa: E402
import support_publish as publish  # noqa: E402
import support_replay as replay  # noqa: E402
from respond_gather import api  # noqa: E402

SERVER = publish.SERVER
failed = []


def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}: {name}{f' ({detail})' if detail else ''}", flush=True)
    if not ok:
        failed.append(name)


def head_of(branch, bot):
    return ((api("GET", f"repos/{SERVER}/git/ref/heads/{branch}", bot) or {}).get("object") or {}).get("sha")


def parents_of(sha, bot):
    return [p["sha"] for p in (api("GET", f"repos/{SERVER}/git/commits/{sha}", bot) or {}).get("parents") or []]


def changed_at(sha, bot):
    source = api("GET", f"repos/{SERVER}/contents/{replay.SOURCE}?ref={sha}", bot, accept="application/vnd.github.raw", raw=True)
    return replay.candidate(source) if isinstance(source, str) else None


def probe(branch, bot, opened):
    check("Bot-MArley has push on server", ((api("GET", f"repos/{SERVER}", bot) or {}).get("permissions") or {}).get("push") is True)
    dev = api("GET", f"repos/{SERVER}/branches/{publish.BASE}", bot)["commit"]["sha"]
    older = parents_of(dev, bot)[0]
    changed, changed_older = changed_at(dev, bot), changed_at(older, bot)
    check("the recipe applies on dev and its parent", changed is not None and changed_older is not None, f"dev {dev[:9]}, parent {older[:9]}")
    if changed is None or changed_older is None:
        return

    publish.commit_on(0, branch, older, changed_older, bot)
    first = head_of(branch, bot)
    made = api("GET", f"repos/{SERVER}/git/commits/{first}", bot)
    check("one commit on dev's parent", parents_of(first, bot) == [older], first[:9])
    print(f"  author {made['author']['name']} <{made['author']['email']}>, verified {made.get('verification', {}).get('verified')}")
    files = {f["filename"] for f in api("GET", f"repos/{SERVER}/compare/{older}...{first}", bot)["files"]}
    check("it holds exactly the recipe's two files", files == {replay.SOURCE, publish.TEST_PATH}, ", ".join(sorted(files)))

    publish.commit_on(0, branch, older, changed_older, bot)
    check("a rerun on the same dev writes nothing", head_of(branch, bot) == first)

    publish.commit_on(0, branch, dev, changed, bot)
    moved = head_of(branch, bot)
    check("the stranded commit is moved onto dev", moved != first and parents_of(moved, bot) == [dev], moved[:9])

    tree = api("GET", f"repos/{SERVER}/git/commits/{moved}", bot)["tree"]["sha"]
    theirs = pr.api("POST", f"repos/{SERVER}/git/commits", bot, {"message": "Probe: stands for someone else's commit", "tree": tree,
                                                                    "parents": [moved]})["sha"]
    pr.api("PATCH", f"repos/{SERVER}/git/refs/heads/{branch}", bot, {"sha": theirs, "force": False})
    try:
        publish.commit_on(0, branch, dev, changed, bot)
        check("someone else's commit is refused", False, "commit_on went ahead")
    except publish.Unsafe as err:
        check("someone else's commit is refused", str(err) == "branch", str(err))
    check("and left where it was", head_of(branch, bot) == theirs)
    pr.api("PATCH", f"repos/{SERVER}/git/refs/heads/{branch}", bot, {"sha": moved, "force": True})

    pull = pr.api("POST", f"repos/{SERVER}/pulls", bot, {
        "title": "[probe] Bot-MArley publishing test, closing right away", "head": branch, "base": publish.BASE, "draft": True,
        "body": f"{pr.WRITER_NOTE}\n\nA live test of music-assistant/pr-triage#1161's publishing. It closes itself and deletes its "
                "branch within a minute; nothing to review."})
    opened.append(pull["number"])
    check("a draft PR by Bot-MArley", pull["draft"] is True and pull["user"]["login"] == "Bot-MArley", f"#{pull['number']}")
    listed = api("GET", f"repos/{SERVER}/pulls?head={pr.ORG}:{branch}&state=all", bot) or []
    check("the branch's PR listing finds it, and only it", [p["number"] for p in listed] == [pull["number"]],
          f"head label {listed[0]['head']['label'] if listed else None}")
    fix = publish.ours_at(listed[0]) if listed else None
    check("publish records it in review", fix is not None and fix["stage"] == "review")
    if fix:
        check("the follow reads it as still in review", fixes.advance(fix, 0, bot)["stage"] == "review")


def main():
    bot, branch, opened = os.environ["BOT_TOKEN"], f"marley/support-probe-{os.environ['GITHUB_RUN_ID']}", []
    try:
        probe(branch, bot, opened)
    except Exception as err:  # noqa: BLE001
        check("the probe ran to the end", False, f"{type(err).__name__}: {err}")
    finally:
        for number in opened:
            try:
                pr.api("PATCH", f"repos/{SERVER}/pulls/{number}", bot, {"state": "closed"})
                check(f"PR #{number} closed", api("GET", f"repos/{SERVER}/pulls/{number}", bot)["state"] == "closed")
            except RuntimeError as err:
                check(f"PR #{number} closed", False, str(err))
        try:
            if head_of(branch, bot):
                pr.api("DELETE", f"repos/{SERVER}/git/refs/heads/{branch}", bot)
            check("the branch is deleted", head_of(branch, bot) is None)
        except RuntimeError as err:
            check("the branch is deleted", False, str(err))
    print(f"{len(failed)} failed: {', '.join(failed)}" if failed else "all passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
