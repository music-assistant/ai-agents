"""The shape of the summary writer's answer. Runs in the sandbox too, so it needs nothing but Python."""

KEYS = {"summaries"}
LINE = 120
ERRORS = (
    "it must be one object with the key summaries and no others",
    "summaries must be a list",
    "each of summaries must be an object with the keys id and line, and no others",
    "id must be the number of one of the request's replies",
    f"line must be a text of at most {LINE} characters that isn't empty and has no line break",
    "there must be exactly one summary for each reply of the request",
)


def item_errors(item, ids):
    """What's wrong with one summary, in ERRORS' words; empty when it's right. ids are the replies' ids. Never raises."""
    if not (isinstance(item, dict) and set(item) == {"id", "line"}):
        return [ERRORS[2]]
    wrong = []
    # Not isinstance(.., int), for which True is an int
    if not (type(item["id"]) is int and item["id"] in ids):
        wrong.append(ERRORS[3])
    line = item["line"]
    if not (isinstance(line, str) and line.strip() and len(line) <= LINE and "\n" not in line and "\r" not in line):
        wrong.append(ERRORS[4])
    return wrong


def usable_errors(answer, request):
    """The errors that make an answer worth nothing: a wrong top level, or no summary that item_errors accepts. Otherwise empty,
    so that the good lines of an answer with a bad one are kept and the saver filters them with item_errors."""
    errors = answer_errors(answer, request)
    if set(errors) & {ERRORS[0], ERRORS[1]}:
        return errors
    ids = {reply["id"] for reply in request}
    return [] if any(not item_errors(item, ids) for item in answer["summaries"]) else errors


def answer_errors(answer, request):
    """What's wrong with an answer's shape, in ERRORS' words; empty when it's right. request is replies.json's list.
    Never raises, whatever the answer is."""
    if not (isinstance(answer, dict) and set(answer) == KEYS):
        return [ERRORS[0]]
    if not isinstance(answer["summaries"], list):
        return [ERRORS[1]]
    ids = {reply["id"] for reply in request}
    wrong = {error for item in answer["summaries"] for error in item_errors(item, ids)}
    named = [item["id"] for item in answer["summaries"] if isinstance(item, dict) and type(item.get("id")) is int]
    if sorted(named) != sorted(ids) and ERRORS[3] not in wrong and ERRORS[2] not in wrong:
        wrong.add(ERRORS[5])
    return [error for error in ERRORS if error in wrong]
