"""The shape of the writer's answer to a support issue, and of the check's verdict on it. Runs in the sandbox too, so it needs nothing
but Python."""

import json
import re

VERDICTS = ("NEEDS_REPORTER_INFO", "NOT_A_BUG", "FEATURE_REQUEST", "DUPLICATE", "COMMUNITY_PROVIDER", "ALREADY_FIXED", "FIXED_BY_OPEN_PR",
            "CONFIRMED_FROM_CODE", "LIKELY_CAUSE", "NEEDS_DECISION", "NEEDS_HARDWARE_TEST", "FTBC_CONFIRMED", "FTBC_STILL_BROKEN", "NOTHING_TO_SAY")
CONFIDENCES = ("certain", "likely", "unsure")
STATES = ("needs-attention", "waiting-for-user")
WAITING = ("reporter", "team", "marley", "release")
CHECKS = ("post", "revise", "hold")
SLEEP_PLAN = {"steps": "Arm end-of-item sleep with the next item prequeued",
              "evidence": "The next item starts before the stop", "paths": ["music_assistant/controllers/player_queues/sleep_timer.py"]}
MAX_TEXT = 4000
MAX_LINE = 300
MAX_CAUSE = 1000
MAX_REASON = 500
MAX_ALL = 20000
KEYS = {"verdict", "confidence", "reply", "providers", "state", "duplicate_of", "ping_codeowners", "team_took_over", "status", "reproduce", "summary"}
ERRORS = (
    "it must be one object with the keys verdict, confidence, reply, providers, state, duplicate_of, ping_codeowners, team_took_over, status, "
    "reproduce and summary, and no others",
    f"verdict must be one of {', '.join(VERDICTS)}",
    f"confidence must be one of {', '.join(CONFIDENCES)}",
    f"reply must be a text of at most {MAX_TEXT} characters that isn't empty, and null exactly when the verdict is NOTHING_TO_SAY or "
    "team_took_over is true",
    "providers must be a list of the provider labels gathered for the issue, each once",
    f"state must be one of {', '.join(STATES)}",
    "duplicate_of must be the number of another issue when the verdict is DUPLICATE, and null otherwise",
    "ping_codeowners and team_took_over must be true or false",
    f"status must be an object with the keys summary (a text of at most {MAX_LINE} characters), waiting_on (one of {', '.join(WAITING)}) and "
    f"cause (null or a text of at most {MAX_CAUSE} characters), and no others",
    f"reproduce must be null or an object with the keys steps and evidence (texts of at most {MAX_TEXT} characters) and paths (a list of texts "
    f"of at most {MAX_LINE} characters), and no others",
    f"summary must be a text of at most {MAX_LINE} characters that isn't empty",
    f"the whole must have at most {MAX_ALL} characters",
)
CHECK_ERRORS = (
    "it must have verdict, reason and text, plus evidence only for post",
    f"verdict must be one of {', '.join(CHECKS)}",
    f"reason must be a text of at most {MAX_REASON} characters that isn't empty",
    f"text must be null or a text of at most {MAX_TEXT} characters that isn't empty",
    "post needs evidence: a list of objects with use (now or upgrade), tag and quote, or [] for no release claims",
)


def answer_errors(answer, gathered):
    """What's wrong with a writer's answer, in ERRORS' words; empty when it's right. gathered needs only issue and provider_labels.
    Never raises, whatever the answer is."""
    if not (isinstance(answer, dict) and set(answer) == KEYS):
        return [ERRORS[0]]
    wrong = set()
    verdict, providers, duplicate = answer["verdict"], answer["providers"], answer["duplicate_of"]
    if not (isinstance(verdict, str) and verdict in VERDICTS):
        wrong.add(1)
    if not (isinstance(answer["confidence"], str) and answer["confidence"] in CONFIDENCES):
        wrong.add(2)
    silent = verdict == "NOTHING_TO_SAY" or answer["team_took_over"] is True
    if not (answer["reply"] is None if silent else _is_text(answer["reply"], MAX_TEXT)):
        wrong.add(3)
    if not (isinstance(providers, list) and all(isinstance(p, str) and p in gathered["provider_labels"] for p in providers)
            and len(set(providers)) == len(providers)):
        wrong.add(4)
    if not (isinstance(answer["state"], str) and answer["state"] in STATES):
        wrong.add(5)
    # Not by ==, for which True is 1 and 7.0 is 7
    another = type(duplicate) is int and 0 < duplicate < 2 ** 63 and duplicate != gathered["issue"]
    if not (another if verdict == "DUPLICATE" else duplicate is None):
        wrong.add(6)
    if not all(isinstance(answer[key], bool) for key in ("ping_codeowners", "team_took_over")):
        wrong.add(7)
    if not _is_status(answer["status"]):
        wrong.add(8)
    if not (answer["reproduce"] is None or _is_reproduce(answer["reproduce"])):
        wrong.add(9)
    if not _is_text(answer["summary"], MAX_LINE):
        wrong.add(10)
    if not wrong and len(json.dumps(answer, ensure_ascii=False)) > MAX_ALL:
        wrong.add(11)
    return [ERRORS[number] for number in sorted(wrong)]


def check_errors(check):
    """What's wrong with the check's verdict, in CHECK_ERRORS' words; empty when it's right. Never raises."""
    if not isinstance(check, dict):
        return [CHECK_ERRORS[0]]
    post = check.get("verdict") == "post"
    if set(check) != ({"verdict", "reason", "text", "evidence"} if post else {"verdict", "reason", "text"}):
        return [CHECK_ERRORS[0]]
    wrong = []
    if not (isinstance(check["verdict"], str) and check["verdict"] in CHECKS):
        wrong.append(CHECK_ERRORS[1])
    if not _is_text(check["reason"], MAX_REASON):
        wrong.append(CHECK_ERRORS[2])
    if not (check["text"] is None or _is_text(check["text"], MAX_TEXT)):
        wrong.append(CHECK_ERRORS[3])
    if post and not (isinstance(check["evidence"], list) and all(
            isinstance(item, dict) and set(item) == {"use", "tag", "quote"} and item["use"] in ("now", "upgrade")
            and _is_text(item["tag"], 64) and _is_text(item["quote"], MAX_REASON) for item in check["evidence"])):
        wrong.append(CHECK_ERRORS[4])
    return wrong


def version_verdict(check, reply, releases):
    """Route a mismatched citation through the same single revision as any other factual correction."""
    if check["verdict"] != "post" or not reply:
        return check
    sections = {}
    for section in releases.split("\n## ")[1:]:
        heading, _, body = section.partition("\n")
        sections[heading.split()[0]] = (heading, body)
    for item in check["evidence"]:
        tag, quote = item["tag"], item["quote"]
        heading, body = sections.get(tag, ("", ""))
        if item["use"] == "upgrade":
            matches = heading.endswith("[later]") and re.search(rf"(?<![\w.]){re.escape(tag)}(?!\w|\.\w)", reply)
        else:
            matches = heading.endswith("[installed]") or ("(stable," in heading and heading.endswith("[earlier]"))
        if not matches or not any(line.startswith("> ") and quote in line[2:] for line in body.splitlines()):
            return {"verdict": "revise", "reason": "The release evidence doesn't match the installed build or named upgrade. "
                    "Remove the unsupported step or qualify it with a verified release.", "text": None}
    return check


def _is_text(value, most):
    return isinstance(value, str) and bool(value.strip()) and len(value) <= most


def _is_status(status):
    return (isinstance(status, dict) and set(status) == {"summary", "waiting_on", "cause"} and _is_text(status["summary"], MAX_LINE)
            and isinstance(status["waiting_on"], str) and status["waiting_on"] in WAITING
            and (status["cause"] is None or _is_text(status["cause"], MAX_CAUSE)))


def _is_reproduce(reproduce):
    return (isinstance(reproduce, dict) and set(reproduce) == {"steps", "evidence", "paths"} and _is_text(reproduce["steps"], MAX_TEXT)
            and _is_text(reproduce["evidence"], MAX_TEXT) and isinstance(reproduce["paths"], list)
            and all(_is_text(path, MAX_LINE) for path in reproduce["paths"]))
