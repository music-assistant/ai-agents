"""Clean a text a model wrote, before it's posted to GitHub. The text can hold anything a comment asked for.

What is code on GitHub stays as it is, or the text is refused; everything else is edited by rules that hold wherever the text
is. Only what is code however GitHub reads it counts as code: the rest is edited as text, also when it looks like code.
"""

import html
import re
import unicodedata

from sandbox_check import token_shapes

MAX_CHARS = 4000
ROUNDS = 20  # an edit can bring two parts together, so they're repeated until nothing changes

# Characters that don't show
UNSEEN = "\u00ad\u034f\u061c\u115f\u1160\u17b4\u17b5\u180b-\u180f\u200b-\u200f\u202a-\u202e\u2060-\u206f\u3164\ufe00-\ufe0f\ufeff\uffa0\U000e0000-\U000e0fff"
CONTROLS = re.compile("[\0-\x08\x0e-\x1f\x7f\ufeff\ud800-\udfff]")
MARKER = re.compile(r"<!--\s*marley", re.I)
# What does things, and never stays in code
BLOCKED = re.compile(r"<!--|(?<![a-z0-9])[@\uff20\ufe6b](?:copilot|dependabot|music-assistant/|[\w-]+\[bot\])", re.I | re.A)
# Blocks GitHub draws, and TeX that makes a link: neither is shown as code
DRAWN = re.compile(r"^[ \t>*+.)0-9-]*(?:`{3}|~{3})[^\w\n]*(?:mermaid|geojson|topojson|stl|math)\b", re.I | re.M)
TEX_LINK = re.compile(r"\\(?:href|csname)")

# A fence for sure, if it isn't too far in, and everything that may be one
FENCE = re.compile(r"(?P<quote>(?: {0,3}>)*)(?P<indent> *(?:(?:[-+*]|\d{1,9}[.)]) {1,4})?)(?P<fence>`{3,}(?=[^`]*$)|~{3,})[^|]*")
MAYBE_FENCE = re.compile(r"[ \t>*+.)0-9-]*(?:`{3,}[^`]*|~{3,}.*)")
INDENTED = re.compile(r"(?: {4}| {0,3}\t)")
ITEM = re.compile(r"(?! *([-*])(?:[ \t]*\1){2,}[ \t]*$) *(?:[-+*]|0*(1)[.)]|\d{1,9}[.)]) {1,4}(?=\S)")
LIST_ITEM = re.compile(r"[ \t>]*(?:[-+*]|\d{1,9}[.)])(?:[ \t]|$)")
TABLE_RULE = re.compile(r"[ \t>|:*+.)0-9-]*")  # with a "-" in it
TICKS = re.compile(r"\\.|`+")
MAX_TICKS = 80  # GitHub takes no more for a code span

# An address of ours. Never with "`" or hidden code in the rest of the word: a link would take them with it
HOST = r"https?://(?:github\.com|(?:[a-z0-9-]+\.)*music-assistant\.(?:github\.)?io)"
OURS = HOST + r"(?:[/?#](?:(?!www\b|:/)[a-z0-9_.~:/?#@!$&'*+,;=%-])*)?"
OURS_BARE = re.compile(OURS.replace("'*+", "'()*+"), re.I | re.A)
WHOLE = r"(?![^ \t\n<]*[`\0])"
WHOLE_WORD = re.compile(WHOLE)
TITLE = r'(?:[ ]"[^"\\\n`\0]*")?'
LINK_END = rf"\]\({WHOLE}{OURS}{TITLE}\)"
DEFINITION = rf"^ {{0,3}}\[[\w .-]+\]: {OURS}{TITLE}[ \t]*$"
AUTOLINK = rf"(?<!\\)<{OURS}>"
BARE = r"(?:[a-z][a-z0-9+.-]{0,30}://|(?<![a-z0-9])(?://(?=[^\s/]+\.[^\s.])|www\.|(?:xmpp|mailto|javascript|vbscript):(?=\S)))[^\s\u00a0\u202f<>\[\]|`\0]*"
HOST_NAME = re.compile(r"(?:www\.)*(\w+(?:[.-]+\w+)*)", re.I)
ENDS = ".,;:!?'\")*_~"  # what ends an address without being part of it

COMMENT = re.compile(r"<!--.*?(?:-->|\Z)", re.S)
LINK = re.compile(r'(?<!\\)!?\[([^\[\]]*)\]\((<[^<>\n]*>|[^\s()<>]*(?:\([^\s()<>]*\)[^\s()<>]*)*)(?:\s+"[^"]*")?\)')
KEPT_LINK = re.compile(LINK_END, re.I | re.A)
ADDRESS = re.compile(rf"(?P<ours>{LINK_END}|(?m:{DEFINITION})|{AUTOLINK})|(?P<end>\]\()|<(?P<auto>{BARE})>|(?P<bare>{BARE})", re.I | re.A)
COLON = re.compile(rf"((?m:{DEFINITION})|[A-Za-z0-9_]\[[^\[\]\n]*\]:)|\]:", re.I | re.A)
TAG = re.compile(rf"\\?<(?!{OURS}>)(?=[a-z/!?])", re.I | re.A)
# The edits write these two themselves, so the text's own are escaped before them
WRITTEN = re.compile(r"&(?=(?:amp|lt);)")
ENTITY = re.compile(r"&(?!amp;|lt;)(?=#?[A-Za-z0-9]+;)")
AT = re.compile(rf"\\?[@\uff20\ufe6b{UNSEEN}]+")
NAME = re.compile(r"[a-z0-9_-]+", re.I)
LOGIN = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]*")
# GitHub may make these a link of their own, so an "@" after one starts a word
REFERENCE = re.compile(r"(?:@[\w.-]+|#\d+|GH-\d+|(?<![a-z0-9])[0-9a-f]{7,40})\Z", re.I | re.A)
LINE_OF_TEXT = re.compile(r"(?!\d{1,9}[.)])(?:[(\"']|`{1,2}(?!`)|\*\*?(?=\w)|_?[^\W_])|[^\0-\x7f]")


class Refused(Exception):
    """The text can't be posted. Says why in a fixed word: token, long, marker, empty or code."""


def clean(text, mentions):
    """The text, with no mention of anyone but these logins, no link to another host, no HTML and no comment outside code.

    Raises Refused for a text that can't be cleaned or shouldn't be."""
    _refuse_tokens(text)
    if len(text) > MAX_CHARS:
        raise Refused("long")
    if MARKER.search(_seen(text)):
        raise Refused("marker")
    text = CONTROLS.sub("", re.sub(r"\r\n?", "\n", text).replace("\x0b", " ").replace("\f", " "))
    people = {login.lower() for login in mentions if _is_person(login)}
    masked, code, _ = _hide_code(text)
    text = _show_code(WRITTEN.sub("&amp;", COMMENT.sub("", masked)), code)
    for _ in range(ROUNDS):
        before, text = text, _edit(text, people)
        if text == before:
            break
    else:
        raise Refused("code")
    _, code, closing = _hide_code(text)
    if DRAWN.search(_plain(text)) or TEX_LINK.search(_seen(text)) or any(BLOCKED.search(form) for part in code for form in (_seen(part), _plain(part))):
        raise Refused("code")
    if not _seen(text).strip():
        raise Refused("empty")
    _refuse_tokens(text)
    return text + closing


def with_mentions(text, logins):
    """A cleaned text, with the people it doesn't mention yet in front of it."""
    masked, _, _ = _hide_code(text)
    # A backtick left over may be code after all, where a name mentions nobody; so does one in a link
    prose = "" if "`" in masked else LINK.sub("", masked)
    missing = {}
    for login in logins:
        if _is_person(login) and not re.search(rf"(?<![A-Za-z0-9_])@{login}(?![\w/\[\\-]|\.\w)", prose, re.I):
            missing.setdefault(login.lower(), f"@{login}")
    if not missing:
        return text
    return " ".join(missing.values()) + (" " if LINE_OF_TEXT.match(text) else "\n\n") + text


def _is_person(login):
    """Whether a login may be mentioned: not a bot, an app or a team."""
    return bool(LOGIN.fullmatch(login)) and not login.lower().startswith(("copilot", "dependabot"))


def _seen(text):
    """The text without the characters that don't show."""
    return re.sub(f"[{UNSEEN}]", "", CONTROLS.sub("", text))


def _plain(text):
    """The text as it may read once rendered."""
    return unicodedata.normalize("NFKC", html.unescape(_seen(text).replace("\\", "")))


def _refuse_tokens(text):
    """Raises Refused if the text holds a token, as it is or as it reads."""
    if any(token_shapes(form.encode(errors="replace")) for form in (text, _seen(text), _plain(text))):
        raise Refused("token")


def _edit(text, people):
    """The text after one round of every rule, outside code."""
    text, code, _ = _hide_code(text)
    text = COMMENT.sub("", text)
    for _ in range(ROUNDS):  # a link may hold an image
        text = LINK.sub(lambda link: link[0] if KEPT_LINK.match(link.string, link.end(1)) else link[1], text)
    text = ADDRESS.sub(_address, text)
    text = COLON.sub(lambda found: found[1] or "]\\:", text)
    text = AT.sub(lambda at: _at(at, people), text)
    text = TAG.sub("&lt;", text)
    return _show_code(ENTITY.sub("&amp;", text), code)


def _address(found):
    """What a link's address, or the start of one, becomes."""
    if found["ours"]:
        return found[0].replace("@", "%40")
    if found["end"]:
        return "]\\("
    address = found["auto"] or found["bare"]
    core = address.rstrip(ENDS)
    before, after = found.string[:found.start()][-1:], found.string[found.end():][:1]
    ours = found["bare"] and OURS_BARE.fullmatch(re.sub(r"\Awww\.", r"http://\g<0>", core, flags=re.I))
    # What comes right after a host without a path would be part of it
    if ours and WHOLE_WORD.match(found.string, found.start()) and (after in ("", " ", "\t", "\n") or re.search("[/?#]", core.partition("//")[2])):
        return address.replace("@", "%40")
    rest = re.split("[/?#]", re.sub(r"\A(?:[^/]*:)?//", "", core))[0].rpartition("@")[2]
    host = HOST_NAME.search(rest) or HOST_NAME.search(core)
    host = host[1] if host else "link"
    tail = "" if found["auto"] else address[len(core):]
    return " " * (before in ("`", "\0")) + f"`{host}`" + (tail or " " * (after in ("`", "\0")))


def _at(at, people):
    """An "@" as it is, if it mentions nobody or one of these people, or else nothing."""
    before, after = at.string[max(0, at.start() - 60):at.start()], at.string[at.end():]
    sign = at[0].lstrip("\\")
    name = NAME.match(after)
    if not re.search("[@\uff20\ufe6b]", sign) or not re.match(r"\w", after):
        return at[0]
    if at[0] == "@" and re.search(r"[A-Za-z0-9]\Z", before) and not REFERENCE.search(before):
        return at[0]
    if sign == "@" and name and name[0].lower() in people and after[name.end():][:1] not in ("\\", "/", "["):
        return at[0]
    return re.sub("[@\uff20\ufe6b]", "", sign)


def _show_code(masked, code):
    return re.sub("\0(\\d+)\0", lambda hidden: code[int(hidden[1])], masked)


def _hide_code(text):
    """The text with a number between two NULs for each part that surely is code, those parts, and what closes an open fence."""
    masked, code, closing = _hide_blocks(text.split("\n"))
    spans = list(code)
    chunks = re.split(r"(\n(?:[ \t]*\n)+)", masked)
    chunks[::2] = [_hide_spans(chunk, spans) for chunk in chunks[::2]]
    with_spans = "".join(chunks)
    # Maths may start outside code and end in it
    if "$" in with_spans and ("$" in "".join(spans[len(code):]) or "$\0" in with_spans):
        return masked, code, closing
    return with_spans, spans, closing


def _hide_blocks(lines):
    """_hide_code for fences and indented code alone. Raises Refused if it isn't sure what a fence is, or where it ends."""
    out, code, closing = [], [], ""
    items = []  # how far in the text of each list item is that surely is open
    after_blank, in_list, at = True, False, 0  # in_list: whether one may be open
    while at < len(lines):
        line, start = lines[at], at
        at += 1
        if not line.strip(" \t"):
            out.append(line)
            after_blank = True
            continue
        deep = len(line) - len(line.lstrip(" "))
        closed = bool(items) and items[-1] > deep
        items = [item for item in items if item <= deep]
        room = items[-1] + 3 if items else 3
        item = ITEM.match(line)
        # A number other than 1 doesn't end a paragraph
        item = item and deep <= room and (item[2] or line[deep] in "-+*" or closed or after_blank) and item
        if INDENTED.match(line) and after_blank and not in_list:
            while at < len(lines) and INDENTED.match(lines[at]) and lines[at].strip(" \t"):
                at += 1
        elif MAYBE_FENCE.fullmatch(line):
            fence = FENCE.fullmatch(line)
            # Further in it may go on a paragraph, unless a blank line is before it; then it's code either way
            if not fence or not (item or not fence["indent"].strip() and (len(fence["indent"]) <= (3 if fence["quote"] else room) or after_blank)):
                raise Refused("code")
            indent = len(fence["indent"]) if in_list or item or fence["quote"] else 0
            at = _fence_end(lines, at, fence, indent) + 1
            if at > len(lines):
                closing = "\n" + fence["quote"] + " " * indent + fence["fence"]
            after_blank = False
            in_list = bool(in_list and (indent or fence["quote"]) or item)
            items += [item.end()] if item else []
        else:
            in_list = bool(LIST_ITEM.match(line)) or in_list and not (after_blank and line[0] not in " \t")
            items += [item.end()] if item else []
            after_blank = False
            out.append(line)
            continue
        out.append(f"\0{len(code)}\0")
        code.append("\n".join(lines[start:at]))
    return "\n".join(out), code, closing


def _fence_end(lines, at, fence, indent):
    """The line that closes a fence, or one past the last if none does. Raises Refused if it isn't sure."""
    for number in range(at, len(lines)):
        line = lines[number][len(fence["quote"]):]
        inside = line.strip(" \t")
        start = line[:len(line) - len(line.lstrip(" \t"))]
        if not lines[number].startswith(fence["quote"]) or inside and len(start) < indent:
            raise Refused("code")
        if len(inside) >= len(fence["fence"]) and set(inside) == {fence["fence"][0]}:
            if "\t" in start or 3 < len(start) < indent + 4 + len(fence["quote"]) and len(start) != indent:
                raise Refused("code")
            if len(start) < indent + 4:
                return number
    return len(lines)


def _hide_spans(chunk, code):
    """A chunk of lines with its code spans hidden, if each line's (in a table, each cell's) backticks pair off by themselves."""
    table = any("-" in line and TABLE_RULE.fullmatch(line) for line in chunk.split("\n"))
    parts = re.split(r"([|\n])" if table else r"(\n)", chunk)
    found = [_spans(part) for part in parts[::2]]
    if None in found:
        return chunk
    for number, spans in enumerate(found):
        for start, end in reversed(spans):
            code.append(parts[2 * number][start:end])
            parts[2 * number] = f"{parts[2 * number][:start]}\0{len(code) - 1}\0{parts[2 * number][end:]}"
    return "".join(parts)


def _spans(line):
    """Where a line's code spans are, or None if a backtick is left over."""
    spans, at = [], 0
    ends = {}
    for run in re.finditer("`+", line):
        ends.setdefault(len(run[0]), []).append(run)
    while found := TICKS.search(line, at):
        at = found.end()
        if found[0][0] == "\\":
            continue
        runs = ends.get(len(found[0]), [])
        while runs and runs[0].start() < at:
            runs.pop(0)
        if not runs or len(found[0]) > MAX_TICKS:
            return None
        at = runs.pop(0).end()
        spans.append((found.start(), at))
    return spans
