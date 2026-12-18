#!/usr/bin/env python3
"""The bench's two ends that people run: which logged reviews to replay, and the page that compares the replays.

  bench_report.py pick [--days 7] [--exclude LOGIN]...   the eligible reviews of server and frontend, newest first and one per PR, for people
                                                         to choose from, then their entries as bench.yml takes them
  bench_report.py page FOLDER --out FILE.html            one page from the bench's artifacts in FOLDER and its posted.json

pick reads through gh: the PRs updated in the last days, each one's log on the responses branch and state.json. A review is eligible
when it is a review, review_again or push of the PR's current head, in full mode with a talk_at, whose three legs and judge were ok
and that posted. PRs by marcelveldt, by any login given with --exclude, and by bots never are.

page fetches nothing. FOLDER holds the artifacts of one or more bench runs, as `gh run download RUN_ID -D FOLDER` leaves them (a folder
bench-{label}-{repo}-{pr}-{judge_index} each), and posted.json, which whoever runs it fetches beside them:

  {"server#123": {"title": "...", "author": "login",
                  "diff": "the PR's diff (gh api repos/music-assistant/server/pulls/123 -H 'Accept: application/vnd.github.diff')",
                  "posted": [{"url": "a URL of the entry's posted (gathered.json's bench.posted)",
                              "body": "the review's or comment's body (gh api .../pulls/123/reviews/ID, or .../issues/comments/ID)",
                              "inline": [{"path": "...", "line": 12, "body": "..."}]}]}}   (a review's .../reviews/ID/comments)

A PR missing from posted.json, or a key missing from its object, is shown as not fetched. Every text on the page is escaped, and its
one script is the fixed "hide models" toggle.
"""
import argparse
import html
import json
import re
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

# With -I a script doesn't find the modules beside it
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True
import bench_plan  # noqa: E402
import poll_replies as pr  # noqa: E402
import review_decide  # noqa: E402
from pr_state import BOT, size_of  # noqa: E402
from review_judge import LEGS  # noqa: E402

TRIAGE = f"{pr.ORG}/pr-triage"
REPOS = ("server", "frontend")
ACTIONS = ("review", "review_again", "push")
MARCEL = "marcelveldt"  # the first run compares reviews of other people's PRs
POSTED = "posted.json"
ARTIFACT = re.compile(rf"bench-(.+)-({'|'.join(sorted(pr.REPOS, key=len, reverse=True))})-([1-9][0-9]*)-([1-9][0-9]*)")
LOGS_PER_QUERY = 50

SEARCH = """query($q: String!, $after: String) {
  search(query: $q, type: ISSUE, first: 100, after: $after) {
    pageInfo { hasNextPage endCursor }
    nodes { ... on PullRequest { number title state headRefOid additions deletions repository { name } author { login __typename } } }
  }
}"""


# ---- pick ----

def eligible(entry, pull, exclude=()):
    """Whether the bench may replay this log entry of the PR: see the module's docstring."""
    author = (pull.get("author") or "").lower()
    if pull.get("bot") or author == BOT.lower() or author.endswith("[bot]") or author in {MARCEL, *(login.lower() for login in exclude)}:
        return False
    legs = entry.get("legs") if isinstance(entry.get("legs"), dict) else {}
    try:
        bench_plan.entry_of(f"{pull['repo']}#{pull['pr']}@{entry.get('request_id')}@{str(entry.get('head_sha'))[:12]}")
    except bench_plan.Refused:
        return False
    return (entry.get("action") in ACTIONS and all(legs.get(leg) == "ok" for leg in LEGS) and entry.get("judge") == "ok"
            and bool(entry.get("posted")) and (entry.get("review") or {}).get("mode") == "full"
            and entry.get("head_sha") == pull["head"] and when(entry.get("talk_at")) is not None)


def when(value):
    try:
        return pr.parse_time(value)
    except (AttributeError, TypeError, ValueError):
        return None


def pick_rows(pulls, logs, specs, now, days, exclude=()):
    """One row per PR with an eligible review of the last days, its newest, newest first. logs maps (repo, pr) to the PR's log, and
    specs is state.json's prs."""
    since, rows = now - timedelta(days=days), []
    for pull in pulls:
        log = [e for e in logs.get((pull["repo"], pull["pr"]), []) if isinstance(e, dict) and eligible(e, pull, exclude)]
        log = [e for e in log if (when(e.get("time")) or when(e["talk_at"])) >= since]
        if log:
            rows.append(row_of(pull, max(log, key=lambda e: when(e.get("time")) or when(e["talk_at"])), specs))
    return sorted(rows, key=lambda row: when(row["time"]), reverse=True)


def row_of(pull, entry, specs):
    repo, number, head12 = pull["repo"], pull["pr"], entry["head_sha"][:12]
    still = [line for line in entry.get("still_open") or [] if isinstance(line, str)]
    return {"repo": repo, "pr": number, "title": pull["title"], "request_id": entry["request_id"], "head12": head12,
            "time": entry.get("time") or entry["talk_at"], "author": pull["author"], "size": pull["size"], "state": pull["state"],
            "verdict": entry.get("verdict"), "criticals": sum(line.startswith("[critical]") for line in still),
            "problems": sum(line.startswith("[problem]") for line in still),
            "has_spec": bool((specs.get(f"{repo}#{number}") or {}).get("spec")), "entry": f"{repo}#{number}@{entry['request_id']}@{head12}"}


def pick_text(rows):
    """The rows for people, one line each, then the entries for bench.yml."""
    if not rows:
        return "No eligible reviews.\n"
    lines = [f"{r['repo']}#{r['pr']}  {r['time'][:16].replace('T', ' ')}  @{r['author']}  {r['size']}  {r['state']}  {r['verdict']}  "
             f"{plural(r['criticals'], 'critical')}, {plural(r['problems'], 'problem')}{'  spec' if r['has_spec'] else ''}  {r['title']}"
             for r in rows]
    return "\n".join(lines) + "\n\nentries: " + " ".join(r["entry"] for r in rows) + "\n"


def plural(count, word):
    return f"{count} {word}{'' if count == 1 else 's'}"


def pr_of(node):
    """A PR of the search, as eligible and pick_rows take it."""
    author = node.get("author") or {}
    return {"repo": node["repository"]["name"], "pr": node["number"], "title": node["title"], "author": author.get("login") or "",
            "bot": not author or author.get("__typename") == "Bot", "head": node["headRefOid"], "size": size_of(node), "state": node["state"].lower()}


def gh(*args):
    return subprocess.run(["gh", *args], capture_output=True, text=True, encoding="utf-8", check=True).stdout


def graphql(query, *fields):
    out = json.loads(gh("api", "graphql", "-f", f"query={query}", *fields))
    if out.get("errors"):
        raise RuntimeError(f"GraphQL: {json.dumps(out['errors'])[:300]}")
    return out["data"]


def recent_pulls(since):
    query = " ".join(f"repo:{pr.ORG}/{repo}" for repo in REPOS) + f" is:pr updated:>={since:%Y-%m-%d}"
    pulls, after = [], None
    while True:
        found = graphql(SEARCH, "-f", f"q={query}", *(["-f", f"after={after}"] if after else []))["search"]
        pulls += [pr_of(node) for node in found["nodes"] if node and node["repository"]["name"] in REPOS]
        if not found["pageInfo"]["hasNextPage"]:
            return pulls
        after = found["pageInfo"]["endCursor"]


def logs_of(pulls):
    """{(repo, pr): its log on the responses branch}, many files to a query."""
    owner, name = TRIAGE.split("/")
    logs = {}
    for start in range(0, len(pulls), LOGS_PER_QUERY):
        chunk = pulls[start:start + LOGS_PER_QUERY]
        fields = " ".join(f'l{i}: object(expression: "responses:responses/{p["repo"]}-{p["pr"]}.json") {{ ... on Blob {{ text }} }}'
                          for i, p in enumerate(chunk))
        found = graphql(f'query {{ repository(owner: "{owner}", name: "{name}") {{ {fields} }} }}')["repository"]
        for i, p in enumerate(chunk):
            text = (found.get(f"l{i}") or {}).get("text")
            log = json.loads(text) if text else []
            logs[(p["repo"], p["pr"])] = log if isinstance(log, list) else []
    return logs


def pick(days, exclude):
    now = datetime.now(timezone.utc)
    pulls = recent_pulls(now - timedelta(days=days))
    specs = json.loads(gh("api", f"repos/{TRIAGE}/contents/state.json?ref=main", "-H", "Accept: application/vnd.github.raw"))["prs"]
    print(pick_text(pick_rows(pulls, logs_of(pulls), specs, now, days, exclude)), end="")


# ---- the judges ----

def judges_table(answers):
    """Rows of what each judge decided, {"item", "values": {judge: text}, "differs"}: one per finding ID, then the verdict, whether
    hardware is needed, each spec requirement's status and the placement's verdict."""
    rows = {}

    def put(item, judge, value):
        rows.setdefault(item, {})[judge] = value

    for judge, answer in answers.items():
        for decision in answer.get("decisions") or []:
            made = decision["decision"] if decision["decision"] == "rejected" else f"{decision['decision']} {decision['severity']}"
            for found in decision["ids"]:
                put(found, judge, made)
    ids = sorted(rows, key=lambda found: (found[:1], int(found[1:]) if found[1:].isdigit() else 0, found))
    for judge, answer in answers.items():
        put("verdict", judge, answer.get("verdict") or "")
        if isinstance(answer.get("hardware"), dict):
            put("hardware.needed", judge, "yes" if answer["hardware"].get("needed") else "no")
        for requirement in answer.get("spec") or []:
            put(f"spec: {requirement['requirement']}", judge, requirement["status"])
    if any(isinstance(answer.get("placement"), dict) for answer in answers.values()):
        for judge, answer in answers.items():
            put("placement.verdict", judge, (answer.get("placement") or {}).get("verdict") or "")
    order = ids + [item for item in rows if item not in ids]
    table = []
    for item in order:
        values = {judge: rows[item].get(judge, "") for judge in answers}
        table.append({"item": item, "values": values, "differs": len(set(values.values())) > 1})
    return table


def off_diff_criticals(answer, diff_text):
    """The lines act adds to the review body for the judge's confirmed criticals whose line isn't on the diff. They are the judge's
    words whoever writes the review."""
    return review_decide.place_inline([], review_decide.confirmed(answer), diff_text)[1]


# ---- the page ----

def load(folder):
    """The PRs of the artifacts in folder, as page takes them, the newest review first."""
    folder = Path(folder)
    posted = read_json(folder / POSTED)
    posted = posted if isinstance(posted, dict) else {}
    found, parts = {}, [(models, ARTIFACT.fullmatch(models.parent.name)) for models in sorted(folder.rglob("models.json"))]
    parts = [(models, named) for models, named in parts if named]
    # Runs with the same models need telling apart: with more than one run, each judge's label starts with its run's
    runs = len({named[1] for _, named in parts}) > 1
    for models, named in parts:
        run, repo, number, index = named[1], named[2], int(named[3]), int(named[4])
        part, gathered = models.parent, read_json(models.parent / "gathered.json") or {}
        if (repo, number) not in found:
            facts = posted.get(f"{repo}#{number}") if isinstance(posted.get(f"{repo}#{number}"), dict) else {}
            found[(repo, number)] = {"repo": repo, "pr": number, "title": facts.get("title"), "author": facts.get("author"),
                                     "size": size_of({"additions": gathered.get("lines") or 0}), "head": gathered.get("head") or "",
                                     "posted": facts.get("posted"), "diff": facts.get("diff"),
                                     "talk_at": (gathered.get("bench") or {}).get("talk_at") or "", "judges": []}
        judge = judge_of(part, read_json(models) or {})
        if runs:
            judge["label"] = f"{run}: {judge['label']}"
        found[(repo, number)]["judges"].append(((run, index), judge))
    pulls = list(found.values())
    for pull in pulls:
        pull["judges"] = [judge for _, judge in sorted(pull["judges"], key=lambda item: item[0])]
    return sorted(pulls, key=lambda pull: pull.pop("talk_at"), reverse=True)


def judge_of(part, models):
    judge = read_json(part / "judge.json") or {}
    status, answer = judge.get("status") or "not run", judge.get("answer") if judge.get("status") == "ok" else None
    writers = models.get("writers") or []
    combos = [combo_of(part, writer) for writer in writers] or [{"writer": "no writer", "status": status, "answer": answer}]
    return {"label": model_label(models.get("judge") or {}), "status": status, "answer": answer, "combos": combos}


def combo_of(part, writer):
    merged = read_json(part / f"merged-{writer['n']}.json") or {}
    status = merged.get("status") or "not run"
    return {"writer": model_label(writer), "status": status, "answer": merged.get("answer") if status == "ok" else None}


def model_label(model):
    return f"{model.get('model') or '?'}{':' + model['effort'] if model.get('effort') else ''}"


def read_json(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def e(value):
    return html.escape(str(value))


STYLE = """body{font:14px/1.45 system-ui,sans-serif;margin:1.5em;color:#222}
section.pr{border-top:3px solid #888;margin-top:2em;padding-top:.5em}
.columns{display:flex;gap:1em;overflow-x:auto;align-items:flex-start}.combos{display:flex;gap:1em}
.posted,.combo{flex:0 0 26em;border:1px solid #ccc;border-radius:6px;padding:.5em;background:#fafafa}.posted{background:#eef4ff}
pre{white-space:pre-wrap;word-wrap:break-word;font:13px/1.4 ui-monospace,monospace;margin:.3em 0}
.inline{border-left:3px solid #aaa;padding-left:.5em;margin:.5em 0}.where{color:#555;font-family:ui-monospace,monospace}
.status{color:#a00}table{border-collapse:collapse;margin:.5em 0}td,th{border:1px solid #ccc;padding:.2em .5em;text-align:left}
tr.differs{background:#fff1c2}.facts{color:#555}"""

# Fixed: it reads only the labels the page itself wrote, and writes them back as text
SCRIPT = """document.getElementById("blind").addEventListener("change", function () {
  var blind = this.checked, key = document.getElementById("key");
  key.textContent = "";
  document.querySelectorAll("section.pr").forEach(function (section) {
    var box = section.querySelector(".combos"), combos = Array.prototype.slice.call(box.querySelectorAll(".combo")), line = [];
    if (blind) {
      for (var i = combos.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = combos[i]; combos[i] = combos[j]; combos[j] = t; }
    } else {
      combos.sort(function (a, b) { return a.dataset.order - b.dataset.order; });
    }
    combos.forEach(function (combo, i) {
      var letter = String.fromCharCode(65 + i);
      box.appendChild(combo);
      combo.querySelector(".name").textContent = blind ? "Column " + letter : combo.dataset.label;
      line.push(letter + " = " + combo.dataset.label);
    });
    if (blind) { var item = document.createElement("li"); item.textContent = section.dataset.name + ": " + line.join("; "); key.appendChild(item); }
  });
  document.getElementById("keys").hidden = !blind;
});"""


def page(pulls):
    """The whole page, one section per PR."""
    parts = ["<!DOCTYPE html>", '<html lang="en"><head><meta charset="utf-8"><title>Bench: judges and writers</title>',
             f"<style>{STYLE}</style></head><body>", "<h1>Bench: judges and writers</h1>",
             '<p><label><input type="checkbox" id="blind"> Hide models</label> (shuffles each PR\'s columns and names them by letter; '
             "the key is at the bottom)</p>"]
    parts += [section(pull) for pull in pulls]
    parts += ['<div id="keys" hidden><h2>Key</h2><ol id="key"></ol></div>', f"<script>{SCRIPT}</script>", "</body></html>"]
    return "\n".join(parts) + "\n"


def section(pull):
    name = f"{pull['repo']}#{pull['pr']}"
    url = f"https://github.com/{pr.ORG}/{pull['repo']}/pull/{pull['pr']}"
    out = [f'<section class="pr" data-name="{e(name)}">', f'<h2><a href="{e(url)}">{e(name)}</a> {e(pull.get("title") or "(no title in posted.json)")}</h2>',
           f'<p class="facts">@{e(pull.get("author") or "?")} · size {e(pull.get("size") or "?")} · head {e((pull.get("head") or "")[:12])}</p>',
           '<div class="columns">', posted_column(pull.get("posted")), '<div class="combos">']
    order = 0
    for judge in pull["judges"]:
        for combo in judge["combos"]:
            label = f"{judge['label']} / {combo['writer']}"
            out.append(f'<div class="combo" data-label="{e(label)}" data-order="{order}"><h3 class="name">{e(label)}</h3>'
                       f"{answer_html(combo['answer'], combo['status'])}</div>")
            order += 1
    out += ["</div></div>", judges_html(pull), "</section>"]
    return "\n".join(out)


def posted_column(posted):
    out = ['<div class="posted"><h3>Posted</h3>']
    if not isinstance(posted, list):
        out.append(f'<p class="status">Not in {POSTED}.</p>')
    for item in posted or []:
        url = str(item.get("url") or "")
        link = f'<a href="{e(url)}">{e(url)}</a>' if url.startswith(f"https://github.com/{pr.ORG}/") else e(url)
        out.append(f'<p class="where">{link}</p><pre>{e(item.get("body") or "")}</pre>')
        out += [inline_html(c.get("path"), c.get("line"), c.get("body")) for c in item.get("inline") or []]
    out.append("</div>")
    return "".join(out)


def answer_html(answer, status):
    if not answer:
        return f'<p class="status">{e(status)}</p>'
    out = [f"<pre>{e(answer.get('review') or '')}</pre>"]
    for comment in answer.get("inline") or []:
        body = comment.get("body") or ""
        if comment.get("suggestion") is not None:
            body += f"\n\n```suggestion\n{comment['suggestion']}\n```"
        out.append(inline_html(comment.get("file"), comment.get("line"), body))
    placement = answer.get("placement")
    if isinstance(placement, dict) and placement.get("verdict") == "community":
        out.append(f"<p><b>Placement comment</b></p><pre>{e(placement.get('comment') or '')}</pre>")
    return "".join(out)


def inline_html(path, line, body):
    where = f"{path}:{line}" if line else f"{path}"
    return f'<div class="inline"><div class="where">{e(where)}</div><pre>{e(body or "")}</pre></div>'


def judges_html(pull):
    answers = {judge["label"]: judge["answer"] for judge in pull["judges"] if judge["answer"]}
    out = ['<div class="judges"><h3>The judges</h3>']
    rows = judges_table(answers)
    if rows:
        out.append("<table><tr><th></th>" + "".join(f"<th>{e(label)}</th>" for label in answers) + "</tr>")
        for row in rows:
            cells = "".join(f"<td>{e(value)}</td>" for value in row["values"].values())
            marked = ' class="differs"' if row["differs"] else ""
            out.append(f"<tr{marked}><td>{e(row['item'])}</td>{cells}</tr>")
        out.append("</table>")
    for judge in pull["judges"]:
        out.append(f"<h4>{e(judge['label'])}</h4>")
        if not judge["answer"]:
            out.append(f'<p class="status">{e(judge["status"])}</p>')
            continue
        if pull.get("diff") is None:
            out.append(f'<p class="status">The diff isn\'t in {POSTED}, so its criticals off the diff aren\'t known.</p>')
            continue
        lines = "\n".join(off_diff_criticals(judge["answer"], pull["diff"]))
        out.append("<p>Criticals off the diff, which act adds to the body in the judge's words whoever writes it: "
                   + (f"</p><pre>{e(lines)}</pre>" if lines else "none.</p>"))
    out.append("</div>")
    return "\n".join(out)


def main(args):
    parser = argparse.ArgumentParser(prog="bench_report.py")
    commands = parser.add_subparsers(dest="command", required=True)
    picking = commands.add_parser("pick")
    picking.add_argument("--days", type=int, default=7)
    picking.add_argument("--exclude", action="append", default=[])
    paging = commands.add_parser("page")
    paging.add_argument("folder")
    paging.add_argument("--out", required=True)
    told = parser.parse_args(args)
    if told.command == "pick":
        pick(told.days, told.exclude)
    else:
        Path(told.out).write_text(page(load(told.folder)), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
