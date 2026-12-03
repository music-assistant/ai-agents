"""The shapes of the review legs' answers. Runs in the sandbox too, so it needs nothing but Python."""

import json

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


def _is_line(value):
    return value is None or type(value) is int and 0 < value < 2 ** 63
