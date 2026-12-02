"""The shape of the writer's answer. Runs in the sandbox too, so it needs nothing but Python."""

import json

MAX_TEXT = 4000
MAX_ALL = 30000
MAX_WAIVERS = 10
KEYS = {"answers", "recheck", "waivers", "still_open", "summary"}
ERRORS = (
    "it must be one object with the keys answers, recheck, waivers, still_open and summary, and no others",
    "answers, waivers and still_open must be lists",
    "each of answers must be an object with the keys to, thread and text, and no others",
    "to must be a list of the request's comments, each a string like issue-123, with at least one",
    "every comment of the request must be in exactly one to",
    "thread must be the thread of every comment in to, a number, or null for the conversation",
    "there must be one answer for each thread and one for the conversation, not several",
    f"text must be null or a text of at most {MAX_TEXT} characters that isn't empty",
    f"recheck must be a text of at most {MAX_TEXT} characters when the action is recheck, or else null",
    "each of waivers must be an object with the keys comment, point_comment and point, and no others",
    "a waiver's comment must be one of the request's comments",
    "a waiver's point_comment must be a comment's number or null",
    f"a waiver's point must be a text of at most {MAX_TEXT} characters that isn't empty",
    f"still_open must be a list of texts of at most {MAX_TEXT} characters",
    f"summary must be a text of at most {MAX_TEXT} characters",
    f"there may be at most {MAX_WAIVERS} different waivers",
    f"the whole must have at most {MAX_ALL} characters",
)


def comment_id(comment):
    return f"{comment['kind']}-{comment['id']}"


def answer_errors(answer, request):
    """What's wrong with an answer's shape, in ERRORS' words; empty when it's right.

    A comment of the request that is "gone" may be answered, and needn't be. Never raises, whatever the answer is."""
    wrong = set()
    if not (isinstance(answer, dict) and set(answer) == KEYS):
        return [ERRORS[0]]
    if not all(isinstance(answer[key], list) for key in ("answers", "waivers", "still_open")):
        return [ERRORS[1]]
    comments = {comment_id(c): c for c in request["comments"]}
    named, threads = [], []
    for part in answer["answers"]:
        if not (isinstance(part, dict) and set(part) == {"to", "thread", "text"}):
            wrong.add(2)
            continue
        to, thread = part["to"], part["thread"]
        if not (isinstance(to, list) and to and all(isinstance(name, str) and name in comments for name in to)):
            wrong.add(3)
            continue
        named += to
        there = [comments[name]["thread"] for name in to if not comments[name].get("gone")]
        # Not by ==, for which True is 1 and 50.0 is 50
        if not (thread is None or type(thread) is int) or any(thread != other for other in there):
            wrong.add(5)
        elif thread in threads:
            wrong.add(6)
        threads.append(thread)
        if not (part["text"] is None or _is_text(part["text"])):
            wrong.add(7)
    if len(named) != len(set(named)) or any(name not in named for name, comment in comments.items() if not comment.get("gone")):
        wrong.add(4)
    if not (_is_text(answer["recheck"]) if request["action"] == "recheck" else answer["recheck"] is None):
        wrong.add(8)
    distinct = set()
    for waiver in answer["waivers"]:
        if not (isinstance(waiver, dict) and set(waiver) == {"comment", "point_comment", "point"}):
            wrong.add(9)
            continue
        point = waiver["point_comment"]
        if not (isinstance(waiver["comment"], str) and waiver["comment"] in comments):
            wrong.add(10)
        if not (point is None or type(point) is int and 0 < point < 2 ** 63):
            wrong.add(11)
        if not _is_text(waiver["point"]):
            wrong.add(12)
        if isinstance(waiver["comment"], str) and (point is None or type(point) is int):
            distinct.add((waiver["comment"], point))
    if not all(isinstance(point, str) and len(point) <= MAX_TEXT for point in answer["still_open"]):
        wrong.add(13)
    if not (isinstance(answer["summary"], str) and len(answer["summary"]) <= MAX_TEXT):
        wrong.add(14)
    if len(distinct) > MAX_WAIVERS:
        wrong.add(15)
    if not wrong and len(json.dumps(answer, ensure_ascii=False)) > MAX_ALL:
        wrong.add(16)
    return [ERRORS[number] for number in sorted(wrong)]


def _is_text(value):
    return isinstance(value, str) and bool(value.strip()) and len(value) <= MAX_TEXT
