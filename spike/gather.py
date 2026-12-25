#!/usr/bin/env python3
"""Write what was known about a bug of cases.json before its fix PR was opened. Run: gather.py <issue> <folder>

<folder>/issue/ gets only what the reporter and the maintainers wrote, since prove.py takes an exception that is named there as
reported: issue.md, comments.md, and of the newest attachment log.md and diagnostics.json, both redacted. <folder>/diagnosis.md is
Bot-MArley's last answer, if there is one. Reads GitHub and changes nothing there.

Environment: READ_TOKEN (can read the public repos), SUPPORT_SCRIPTS (the folder that holds support's ma_triage), GITHUB_REPOSITORY
"""
import contextlib
import io
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
# With -I a script doesn't find the modules beside it
sys.path.insert(0, str(HERE.parent / "scripts"))
sys.dont_write_bytecode = True
import poll_replies as pr  # noqa: E402
import respond_gather as rg  # noqa: E402
import support_gather as sg  # noqa: E402

FILES = ("issue.md", "comments.md", "log.md", "diagnostics.json", "diagnosis.md")


def before_fix(comments, cutoff):
    """The comments that were as they are now before the cutoff: a later edit may be about the fix."""
    return [c for c in comments if pr.parse_time(c.get("updated_at") or c["created_at"]) < pr.parse_time(cutoff)]


def gather(number, folder, token):
    fix, = [case["fix"] for case in json.loads((HERE / "cases.json").read_text()) if case["issue"] == number]
    ma = sg.load_ma_triage()
    cutoff = rg.api("GET", f"repos/{sg.SERVER}/pulls/{fix}", token)["created_at"]
    path = f"repos/{pr.ORG}/{sg.REPO}/issues/{number}"
    issue = rg.api("GET", path, token)
    comments = before_fix(rg.again(lambda: list(pr.paged(f"{path}/comments", token))), cutoff)
    team = rg.again(pr.team_list, os.environ["GITHUB_REPOSITORY"], token)
    reporter, body = rg.login_of(issue["user"]), issue["body"] or ""
    written = [(sg.role(c["user"], reporter, team), c) for c in comments]

    def put(place, name, text):
        rg.put(place, name, text, FILES)

    report = folder / "issue"
    report.mkdir(parents=True)
    put(report, "issue.md", f"# support#{number}, by {reporter}\n\n## Title\n\n{rg.quoted(issue['title'])}\n\n## Body\n\n{rg.quoted(body)}\n")
    put(report, "comments.md", "\n".join(f"## {rg.login_of(c['user'])} ({role})\n\n{rg.quoted(c['body'])}\n" for role, c in written
                                         if role in ("reporter", "maintainer")))
    texts = [body] + [c["body"] or "" for role, c in written if role == "reporter"]
    diag, log, at = sg.attachment(ma, texts)
    if diag is False:
        raise RuntimeError("the attachment can't be read")
    if diag:
        put(report, "log.md", sg.log_excerpts(ma, diag, log))
        if url := ma.attachments.find_diagnostics_url(texts[at]):
            put(report, "diagnostics.json", ma.logscan.redact(ma.attachments.download_capped(url).decode(errors="replace")))
    if answers := [c["body"] for role, c in written if role == "you"]:
        put(folder, "diagnosis.md", answers[-1])


def main(argv):
    try:
        number, folder = argv
        with contextlib.redirect_stderr(io.StringIO()):  # ma_triage writes there what it reads of the issue
            gather(int(number), Path(folder), os.environ["READ_TOKEN"])
    except Exception as err:
        # Its own words may hold text of the issue
        print(f"gathering failed: {type(err).__name__}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
