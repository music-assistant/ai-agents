#!/usr/bin/env python3
"""Write what was known about a bug of cases.json before its fix PR was opened. Run: gather.py <issue> <folder>

<folder>/issue/ gets only what the reporter and the maintainers wrote, since prove.py takes an exception that is named there as
reported: issue.md, comments.md, and as support_gather.py writes them, redacted, facts.md (what the form and the newest attachment say)
and log.md. <folder>/diagnosis.md has Bot-MArley's answers, if there are any. Stops when the title or the body changed since the fix PR
was opened. Reads GitHub and changes nothing there.

Environment: READ_TOKEN (can read the public repos), SUPPORT_SCRIPTS (the folder that holds support's ma_triage), GITHUB_REPOSITORY
"""
import contextlib
import io
import json
import os
import sys
from pathlib import Path
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
# With -I a script doesn't find the modules beside it
sys.path.insert(0, str(HERE.parent / "scripts"))
sys.dont_write_bytecode = True
import poll_replies as pr  # noqa: E402
import respond_gather as rg  # noqa: E402
import support_gather as sg  # noqa: E402

FILES = ("issue.md", "comments.md", "facts.md", "log.md", "diagnosis.md")
CHANGES = """query($owner: String!, $name: String!, $number: Int!) { repository(owner: $owner, name: $name) { issue(number: $number) {
  lastEditedAt timelineItems(itemTypes: [RENAMED_TITLE_EVENT], last: 1) { nodes { ... on RenamedTitleEvent { createdAt } } } } } }"""
# The newest release is today's, not the one of the time before the fix
NO_RELEASES = SimpleNamespace(get_latest_release=lambda repo: None)


class ChangedSinceTheFix(Exception):
    """The issue's title or body may say something about the fix."""


def before_fix(comments, cutoff):
    """The comments that were as they are now before the cutoff: a later edit may be about the fix."""
    return [c for c in comments if pr.parse_time(c.get("updated_at") or c["created_at"]) < pr.parse_time(cutoff)]


def last_change(number, token):
    """When the issue's title or body last changed, or None."""
    found = rg.again(pr.api, "POST", "graphql", token, {"query": CHANGES, "variables": {"owner": pr.ORG, "name": sg.REPO, "number": number}})
    if found.get("errors"):
        raise RuntimeError("the issue's edits can't be read")
    issue = found["data"]["repository"]["issue"]
    times = [issue["lastEditedAt"], *(node["createdAt"] for node in issue["timelineItems"]["nodes"])]
    return max((pr.parse_time(at) for at in times if at), default=None)


def gather(number, folder, token):
    fix, = [case["fix"] for case in json.loads((HERE / "cases.json").read_text()) if case["issue"] == number]
    ma = sg.load_ma_triage()
    cutoff = rg.api("GET", f"repos/{sg.SERVER}/pulls/{fix}", token)["created_at"]
    path = f"repos/{pr.ORG}/{sg.REPO}/issues/{number}"
    issue = rg.api("GET", path, token)
    if (changed := last_change(number, token)) and changed >= pr.parse_time(cutoff):
        raise ChangedSinceTheFix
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
    said = [c["body"] or "" for role, c in written if role == "reporter"]
    texts = [body, *said]
    diag, log, at = sg.attachment(ma, texts)
    if diag is False:
        raise RuntimeError("the attachment can't be read")
    kind = ma.template.form_kind([label["name"] for label in issue["labels"]])
    version, source = sg.installed_server(ma, body, said, diag, at)
    put(report, "facts.md", ma.logscan.redact(sg.facts(ma, NO_RELEASES, body, kind, diag, texts, version, source)))
    if diag:
        put(report, "log.md", sg.log_excerpts(ma, diag, log))
    if answers := [f"## {c['created_at']}\n\n{c['body']}\n" for role, c in written if role == "you"]:
        put(folder, "diagnosis.md", "\n".join(answers))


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
