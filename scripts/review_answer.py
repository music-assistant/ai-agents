"""The shapes of the review legs' and the judge's answers. Runs in the sandbox too, so it needs nothing but Python."""

import json
import re

MAX_FINDINGS = 50
MAX_TEXT = 1000
MAX_ALL = 30000
SEVERITIES = ("critical", "problem", "minor")
STATUSES = ("fixed", "still-open", "no-longer-applies")
FINDING = {"severity", "file", "line", "explanation"}
SAGE = FINDING | {"principle", "citation_url"}
CLAUDE = FINDING | {"fix"}
KEYS = {"findings", "earlier", "blast_radius", "unread", "summary"}
ERRORS = (
    "it must be one JSON array of findings",
    "it must be one object with the keys findings, earlier, blast_radius, unread and summary, and no others",
    "findings, earlier, blast_radius and unread must be lists",
    f"there may be at most {MAX_FINDINGS} findings",
    "each finding must be an object with the keys severity, file, line and explanation, and no others",
    "each finding must be an object with the keys severity, file, line, explanation, principle and citation_url, and no others",
    "each finding must be an object with the keys severity, file, line, explanation and fix, and no others",
    "severity must be critical, problem or minor",
    f"the file of a finding, a fact or an unread file must be a text of at most {MAX_TEXT} characters",
    "line must be a positive whole number or null",
    f"explanation must be a text of at most {MAX_TEXT} characters that isn't empty",
    f"fix must be null or a text of at most {MAX_TEXT} characters that isn't empty",
    f"principle and citation_url must be texts of at most {MAX_TEXT} characters",
    "each of earlier must be an object with the keys point, status, file and line, and no others",
    f"a point must be a text of at most {MAX_TEXT} characters that isn't empty",
    "status must be fixed, still-open or no-longer-applies",
    f"an earlier point's file must be null or a text of at most {MAX_TEXT} characters",
    "each of blast_radius must be an object with the keys fact, file and line, and no others",
    f"a fact must be a text of at most {MAX_TEXT} characters that isn't empty",
    "each of unread must be an object with the keys file and why, and no others",
    f"why must be a text of at most {MAX_TEXT} characters that isn't empty",
    f"summary must be a text of at most {MAX_TEXT} characters",
    f"the whole must have at most {MAX_ALL} characters",
)

JUDGE_TEXT = 4000
MAX_REVIEW = 20000
MAX_INLINE = 60
MAX_CANDIDATES = 2
# The shared memory's limits, as propose_memory.py and build_memory.py hold them; those can't be imported in the sandbox
ENTRY_LIMIT = 4000  # bytes
ENTRY_FRAME = 300  # bytes of an entry besides its name, description, body and why, at most
NAME_LIMIT = 80
DESCRIPTION_LIMIT = 120
REASON_LIMIT = 300
RULE_STRENGTHS = ("must", "prefer", "wont-support")
MEMORY_NAME = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")
DECISIONS = ("confirmed", "downgraded", "rejected")
SPEC_STATUSES = ("met", "partly-met", "not-met", "not-applicable")
POINT_STATUSES = ("addressed", "open", "waived")
VERDICTS = ("almost-ready", "not-ready-yet")
JUDGE_KEYS = {"decisions", "spec", "human_points", "hardware", "vendored", "verdict", "review", "inline", "memory_candidates", "triage", "summary"}
DECISION = {"ids", "decision", "severity", "reason", "file", "line"}
SPEC = {"requirement", "status", "evidence"}
POINT = {"point", "raised_by", "settled_by", "status"}
HARDWARE = {"needed", "evidence"}
INLINE = {"file", "line", "body", "suggestion"}
CANDIDATE = {"comment", "name", "description", "strength", "body", "why", "reason"}
TRIAGE = {"author_says_untested", "device", "bugfix", "breaking", "held", "board"}
BOARD = {"covers", "draft"}
DRAFT = {"title", "body", "labels"}
DEVICE_LIMIT = 80
COVERS_LIMIT = 300
PLACEMENT = {"verdict", "signals", "comment"}
PLACEMENT_VERDICTS = ("server", "community", "unsure")
MAX_SIGNALS = 6
SIGNAL_LIMIT = 200
# The legs' names, as words; a repository's CLAUDE.md, and a path with a name as one of its folders, may be named
LEG_NAMES = re.compile(r"(?<![./])\b(?:grok|sage|claude(?!\.md))\b(?!/)", re.I)
JUDGE_ERRORS = (
    "it must be one object with the keys decisions, spec, human_points, hardware, vendored, verdict, review, inline, memory_candidates, triage and summary, "
    "and placement for a new provider, and no others",
    "decisions, spec, human_points, vendored, inline and memory_candidates must be lists",
    "each of decisions must be an object with the keys ids, decision, severity, reason, file and line, and no others",
    "ids must be a list of the findings' IDs in legs.json, with at least one",
    "every finding's ID in legs.json must be in exactly one decision",
    "decision must be confirmed, downgraded or rejected",
    "severity must be critical, problem or minor, or null exactly when the decision is rejected",
    f"a reason, a requirement, a point, an inline comment's body, and a memory candidate's body and why must be texts of at most {JUDGE_TEXT:,} "
    "characters that aren't empty",
    f"a file, evidence, a vendored path and the summary must be texts of at most {JUDGE_TEXT:,} characters",
    "line must be a positive whole number or null",
    "each of spec must be an object with the keys requirement, status and evidence, and no others",
    "a requirement's status must be met, partly-met, not-met or not-applicable",
    "each of human_points must be an object with the keys point, raised_by, settled_by and status, and no others",
    "raised_by must be a list of comment IDs from conversation.md with at least one, and settled_by a list of them",
    "a human point's status must be addressed, open or waived",
    "hardware must be an object with the keys needed and evidence: needed true or false, and evidence a list of comment IDs from conversation.md "
    "or body",
    "verdict must be almost-ready or not-ready-yet",
    f"review must be a text of at most {MAX_REVIEW:,} characters that isn't empty",
    f"there may be at most {MAX_INLINE} inline comments",
    "each of inline must be an object with the keys file, line, body and suggestion, and no others",
    "an inline comment's line must be a positive whole number",
    f"suggestion must be null or a text of at most {JUDGE_TEXT:,} characters",
    f"there may be at most {MAX_CANDIDATES} memory candidates",
    "each memory candidate must be an object with the keys comment, name, description, strength, body, why and reason, and no others",
    "a memory candidate's comment must be the ID of a maintainer's comment in conversation.md",
    f"a memory candidate's name must be lower-case words joined by hyphens, at most {NAME_LIMIT} characters, and not a name in memory-index.md",
    f"a memory candidate's description must be one line of at most {DESCRIPTION_LIMIT} characters that isn't empty",
    "a memory candidate's strength must be must, prefer or wont-support",
    f"a memory candidate's reason must be a text of at most {REASON_LIMIT} characters that isn't empty",
    f"a memory candidate's entry must fit in {ENTRY_LIMIT:,} bytes",
    "no text may name a model, a reviewer or where a finding came from",
    # The triage's, from triage_errors: a wrong triage is dropped and the answer kept (Ruling R18)
    f"triage must be an object with the keys author_says_untested, device, bugfix, breaking, held and board, and no others: author_says_untested, "
    f"bugfix, breaking and held true or false, device a text of at most {DEVICE_LIMIT} characters, and board an object with the keys "
    f"covers (a text of at most {COVERS_LIMIT} characters) and draft (null, or an object with the keys "
    f"title, body and labels: a title and a body that aren't empty and are at most {JUDGE_TEXT:,} characters, and labels, a list of texts that "
    f"aren't empty and are at most {NAME_LIMIT} characters)",
    "triage's device, board covers and draft title must each be one line",
    # The placement's, from placement_errors: a wrong placement is dropped and the answer kept, as a wrong triage is
    f"placement must be an object with the keys verdict, signals and comment, and no others: verdict server, community or unsure, signals a list of "
    f"at most {MAX_SIGNALS} lines of at most {SIGNAL_LIMIT} characters that aren't empty, and comment a text of at most {JUDGE_TEXT:,} characters "
    "that isn't empty when the verdict is community",
)


def leg_errors(findings, leg):
    """What's wrong with Grok's or Sage's findings, in ERRORS' words; empty when they're right. Never raises."""
    if not isinstance(findings, list):
        return [ERRORS[0]]
    wrong = set()
    if leg == "sage":
        _findings(findings, SAGE, 5, wrong)
    else:
        _findings(findings, FINDING, 4, wrong)
    return [ERRORS[number] for number in sorted(wrong)]


def claude_errors(answer):
    """What's wrong with Claude's answer, in ERRORS' words; empty when it's right. Never raises."""
    if not (isinstance(answer, dict) and set(answer) == KEYS):
        return [ERRORS[1]]
    if not all(isinstance(answer[key], list) for key in ("findings", "earlier", "blast_radius", "unread")):
        return [ERRORS[2]]
    wrong = set()
    _findings(answer["findings"], CLAUDE, 6, wrong)
    for point in answer["earlier"]:
        if not (isinstance(point, dict) and set(point) == {"point", "status", "file", "line"}):
            wrong.add(13)
            continue
        if not _is_text(point["point"]):
            wrong.add(14)
        if not (isinstance(point["status"], str) and point["status"] in STATUSES):
            wrong.add(15)
        if not (point["file"] is None or _is_short(point["file"])):
            wrong.add(16)
        if not _is_line(point["line"]):
            wrong.add(9)
    for fact in answer["blast_radius"]:
        if not (isinstance(fact, dict) and set(fact) == {"fact", "file", "line"}):
            wrong.add(17)
            continue
        if not _is_text(fact["fact"]):
            wrong.add(18)
        if not _is_short(fact["file"]):
            wrong.add(8)
        if not _is_line(fact["line"]):
            wrong.add(9)
    for unread in answer["unread"]:
        if not (isinstance(unread, dict) and set(unread) == {"file", "why"}):
            wrong.add(19)
            continue
        if not _is_short(unread["file"]):
            wrong.add(8)
        if not _is_text(unread["why"]):
            wrong.add(20)
    if not _is_short(answer["summary"]):
        wrong.add(21)
    if not wrong and len(json.dumps(answer, ensure_ascii=False, separators=(",", ":"))) > MAX_ALL:
        wrong.add(22)
    return [ERRORS[number] for number in sorted(wrong)]


def judge_errors(answer, ids, comments, names):
    """What's wrong with the judge's answer, in JUDGE_ERRORS' words; empty when it's right. Never raises.

    ids are the findings' IDs in legs.json, comments maps each comment ID of conversation.md to its writer's role, and
    names are the shared memory's names in memory-index.md. The triage, which may be left out, is triage_errors' to check."""
    if not (isinstance(answer, dict) and set(answer) - {"placement"} in (JUDGE_KEYS, JUDGE_KEYS - {"triage"})):
        return [JUDGE_ERRORS[0]]
    if not all(isinstance(answer[key], list) for key in ("decisions", "spec", "human_points", "vendored", "inline", "memory_candidates")):
        return [JUDGE_ERRORS[1]]
    wrong, decided = set(), []
    for decision in answer["decisions"]:
        if not (isinstance(decision, dict) and set(decision) == DECISION):
            wrong.add(2)
            continue
        named = decision["ids"]
        if isinstance(named, list) and named and all(isinstance(name, str) and name in ids for name in named):
            decided += named
        else:
            wrong.add(3)
        if not (isinstance(decision["decision"], str) and decision["decision"] in DECISIONS):
            wrong.add(5)
        rejected, severity = decision["decision"] == "rejected", decision["severity"]
        if not (severity is None if rejected else isinstance(severity, str) and severity in SEVERITIES):
            wrong.add(6)
        if not _said(decision["reason"], JUDGE_TEXT):
            wrong.add(7)
        if not _within(decision["file"], JUDGE_TEXT):
            wrong.add(8)
        if not _is_line(decision["line"]):
            wrong.add(9)
    if len(decided) != len(set(decided)) or set(decided) != set(ids):
        wrong.add(4)
    for requirement in answer["spec"]:
        if not (isinstance(requirement, dict) and set(requirement) == SPEC):
            wrong.add(10)
            continue
        if not _said(requirement["requirement"], JUDGE_TEXT):
            wrong.add(7)
        if not (isinstance(requirement["status"], str) and requirement["status"] in SPEC_STATUSES):
            wrong.add(11)
        if not _within(requirement["evidence"], JUDGE_TEXT):
            wrong.add(8)
    for point in answer["human_points"]:
        if not (isinstance(point, dict) and set(point) == POINT):
            wrong.add(12)
            continue
        if not _said(point["point"], JUDGE_TEXT):
            wrong.add(7)
        if not (_comments(point["raised_by"], comments) and point["raised_by"] and _comments(point["settled_by"], comments)):
            wrong.add(13)
        if not (isinstance(point["status"], str) and point["status"] in POINT_STATUSES):
            wrong.add(14)
    hardware = answer["hardware"]
    if not (isinstance(hardware, dict) and set(hardware) == HARDWARE and isinstance(hardware["needed"], bool)
            and _comments(hardware["evidence"], {**comments, "body": None})):
        wrong.add(15)
    if not all(_within(path, JUDGE_TEXT) for path in answer["vendored"]):
        wrong.add(8)
    if not (isinstance(answer["verdict"], str) and answer["verdict"] in VERDICTS):
        wrong.add(16)
    if not _said(answer["review"], MAX_REVIEW):
        wrong.add(17)
    if len(answer["inline"]) > MAX_INLINE:
        wrong.add(18)
    for comment in answer["inline"]:
        if not (isinstance(comment, dict) and set(comment) == INLINE):
            wrong.add(19)
            continue
        if not _within(comment["file"], JUDGE_TEXT):
            wrong.add(8)
        if comment["line"] is None or not _is_line(comment["line"]):
            wrong.add(20)
        if not _said(comment["body"], JUDGE_TEXT):
            wrong.add(7)
        if not (comment["suggestion"] is None or _within(comment["suggestion"], JUDGE_TEXT)):
            wrong.add(21)
    if len(answer["memory_candidates"]) > MAX_CANDIDATES:
        wrong.add(22)
    for candidate in answer["memory_candidates"]:
        if not (isinstance(candidate, dict) and set(candidate) == CANDIDATE):
            wrong.add(23)
            continue
        _candidate(candidate, comments, names, wrong)
    if not _within(answer["summary"], JUDGE_TEXT):
        wrong.add(8)
    # Only once the shape is right, which bounds how deep the walk goes
    if not wrong and any(LEG_NAMES.search(text) for text in _texts({key: value for key, value in answer.items() if key not in ("triage", "placement")})):
        wrong.add(30)
    return [JUDGE_ERRORS[number] for number in sorted(wrong)]


def triage_errors(triage):
    """What's wrong with the judge's triage, in JUDGE_ERRORS' words; empty when it's right. Never raises."""
    if not _triage(triage):
        return [JUDGE_ERRORS[31]]
    board = triage["board"]
    if any("\n" in text or "\r" in text for text in (triage["device"], board["covers"], (board["draft"] or {}).get("title", ""))):
        return [JUDGE_ERRORS[32]]
    if any(LEG_NAMES.search(text) for text in _texts(triage)):
        return [JUDGE_ERRORS[30]]
    return []


def without_bad_triage(answer):
    """The judge's answer without its triage when that is wrong: the triage only plans the shadow's actions, so it never fails a review."""
    if isinstance(answer, dict) and "triage" in answer and triage_errors(answer["triage"]):
        return {key: value for key, value in answer.items() if key != "triage"}
    return answer


def placement_errors(placement):
    """What's wrong with the judge's placement of a new provider, in JUDGE_ERRORS' words; empty when it's right. Never raises."""
    if not (isinstance(placement, dict) and set(placement) == PLACEMENT and placement["verdict"] in PLACEMENT_VERDICTS
            and isinstance(placement["signals"], list) and len(placement["signals"]) <= MAX_SIGNALS
            and all(_said(signal, SIGNAL_LIMIT) and "\n" not in signal and "\r" not in signal for signal in placement["signals"])
            and (_said(placement["comment"], JUDGE_TEXT) if placement["verdict"] == "community" else _within(placement["comment"], JUDGE_TEXT))):
        return [JUDGE_ERRORS[33]]
    if any(LEG_NAMES.search(text) for text in _texts(placement)):
        return [JUDGE_ERRORS[30]]
    return []


def without_bad_placement(answer):
    """The judge's answer without its placement when that is wrong: without one, a new provider is reviewed as any PR is."""
    if isinstance(answer, dict) and "placement" in answer and placement_errors(answer["placement"]):
        return {key: value for key, value in answer.items() if key != "placement"}
    return answer


def memory_names(index):
    """The names of the rules memory-index.md lists."""
    return set(re.findall(r"^- ([a-z0-9]+(?:-[a-z0-9]+)*) \u00b7 ", index, re.M))


def _candidate(candidate, comments, names, wrong):
    comment, name, description = candidate["comment"], candidate["name"], candidate["description"]
    if not (isinstance(comment, str) and comments.get(comment) == "maintainer"):
        wrong.add(24)
    if not (isinstance(name, str) and MEMORY_NAME.fullmatch(name) and len(name) <= NAME_LIMIT and name not in names):
        wrong.add(25)
    if not (_said(description, DESCRIPTION_LIMIT) and "\n" not in description and "\r" not in description):
        wrong.add(26)
    if not (isinstance(candidate["strength"], str) and candidate["strength"] in RULE_STRENGTHS):
        wrong.add(27)
    if not _said(candidate["reason"], REASON_LIMIT):
        wrong.add(28)
    texts = (name, description, candidate["body"], candidate["why"])
    if not (_said(candidate["body"], JUDGE_TEXT) and _said(candidate["why"], JUDGE_TEXT)):
        wrong.add(7)
    elif all(isinstance(text, str) for text in texts) and ENTRY_FRAME + sum(len(text.encode(errors="replace")) for text in texts) > ENTRY_LIMIT:
        wrong.add(29)


def _triage(triage):
    if not (isinstance(triage, dict) and set(triage) == TRIAGE
            and all(isinstance(triage[key], bool) for key in ("author_says_untested", "bugfix", "breaking", "held")) and _within(triage["device"], DEVICE_LIMIT)):
        return False
    board = triage["board"]
    if not (isinstance(board, dict) and set(board) == BOARD and _within(board["covers"], COVERS_LIMIT)):
        return False
    draft = board["draft"]
    return draft is None or (isinstance(draft, dict) and set(draft) == DRAFT and _said(draft["title"], JUDGE_TEXT) and _said(draft["body"], JUDGE_TEXT)
                             and isinstance(draft["labels"], list) and all(_said(label, NAME_LIMIT) for label in draft["labels"]))


def _comments(value, comments):
    return isinstance(value, list) and all(isinstance(name, str) and name in comments for name in value)


def _texts(value, key=None):
    """Every text in the judge's answer that people may read, which leaves out the files' paths."""
    if isinstance(value, str) and key not in ("file", "vendored"):
        yield value
    elif isinstance(value, list):
        for item in value:
            yield from _texts(item, key)
    elif isinstance(value, dict):
        for name, item in value.items():
            yield from _texts(item, name)


def _findings(findings, keys, shape_error, wrong):
    if len(findings) > MAX_FINDINGS:
        wrong.add(3)
    for finding in findings:
        if not (isinstance(finding, dict) and set(finding) == keys):
            wrong.add(shape_error)
            continue
        if not (isinstance(finding["severity"], str) and finding["severity"] in SEVERITIES):
            wrong.add(7)
        if not _is_short(finding["file"]):
            wrong.add(8)
        if not _is_line(finding["line"]):
            wrong.add(9)
        if not _is_text(finding["explanation"]):
            wrong.add(10)
        if "fix" in keys and not (finding["fix"] is None or _is_text(finding["fix"])):
            wrong.add(11)
        if "principle" in keys and not (_is_short(finding["principle"]) and _is_short(finding["citation_url"])):
            wrong.add(12)


def _is_text(value):
    return isinstance(value, str) and bool(value.strip()) and len(value) <= MAX_TEXT


def _is_short(value):
    return isinstance(value, str) and len(value) <= MAX_TEXT


WRITER_KEYS = {"review", "inline", "placement_comment"}
TAGS = ("[CRITICAL]", "[PROBLEM]")
WRITER_ERRORS = (
    "it must be one object with the keys review, inline and placement_comment, and no others",
    f"review must be a text of at most {MAX_REVIEW:,} characters that isn't empty, with as many [CRITICAL] and as many [PROBLEM] "
    "as the judge's review",
    f"inline must be a list with one text for each of the judge's inline comments, in order, each of at most {JUDGE_TEXT:,} characters "
    "that isn't empty and starts with its comment's tag, [CRITICAL] or [PROBLEM], when the judge's comment has one",
    f"placement_comment must be a text of at most {JUDGE_TEXT:,} characters that isn't empty exactly when the judge's placement is community, "
    "else an empty text",
    "no text may name one of the review legs",
)


def writer_errors(answer, judged):
    """What's wrong with the writer's answer, in WRITER_ERRORS' words; empty when it's right. Never raises."""
    if not (isinstance(answer, dict) and set(answer) == WRITER_KEYS):
        return [WRITER_ERRORS[0]]
    wrong = set()
    review = answer["review"]
    if not (_said(review, MAX_REVIEW) and all(review.count(tag) == judged["review"].count(tag) for tag in TAGS)):
        wrong.add(1)
    texts, comments = answer["inline"], judged["inline"]
    if not (isinstance(texts, list) and len(texts) == len(comments) and all(
            _said(text, JUDGE_TEXT) and all(text.startswith(tag) for tag in TAGS if comment["body"].startswith(tag))
            for text, comment in zip(texts, comments))):
        wrong.add(2)
    placement = judged.get("placement")
    community = isinstance(placement, dict) and placement.get("verdict") == "community"
    comment = answer["placement_comment"]
    if not (_said(comment, JUDGE_TEXT) if community else comment == ""):
        wrong.add(3)
    if not wrong and any(LEG_NAMES.search(text) for text in (review, comment, *texts)):
        wrong.add(4)
    return [WRITER_ERRORS[number] for number in sorted(wrong)]


def merged(judged, written):
    """The judge's answer with the writer's review, inline texts and placement comment in place of its own; judged is left as it was."""
    out = {**judged, "review": written["review"],
           "inline": [{**comment, "body": text} for comment, text in zip(judged["inline"], written["inline"])]}
    if isinstance(judged.get("placement"), dict):
        out["placement"] = {**judged["placement"], "comment": written["placement_comment"]}
    return out


def _within(value, limit):
    return isinstance(value, str) and len(value) <= limit


def _said(value, limit):
    return _within(value, limit) and bool(value.strip())


def _is_line(value):
    return value is None or type(value) is int and 0 < value < 2 ** 63
