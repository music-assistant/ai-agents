"""Clean a text a model wrote, before it's posted to GitHub. The text can hold anything a comment asked for.

The text is written so that GitHub can't see code anywhere but where this does: code is a fence at the left edge (or right
after one "> "), and a span that begins and ends on one line. Every other backtick is escaped. Code stays as it is, or the
text is refused; everything else is edited, by rules that hold wherever in the text it is.
"""

import html
import re
import unicodedata
from urllib.parse import urlsplit

from sandbox_check import token_shapes

MAX_CHARS = 4000
ROUNDS = 20  # an edit can bring two parts together, so they're repeated until nothing changes

# Characters that don't show, and what may stand for an "@"
UNSEEN = "\u00ad\u034f\u061c\u115f\u1160\u17b4\u17b5\u180b-\u180f\u200b-\u200f\u202a-\u202e\u2060-\u206f\u3164\ufe00-\ufe0f\ufeff\uffa0\U000e0000-\U000e0fff"
SIGNS = "@\uff20\ufe6b"
CONTROLS = re.compile("[\0-\x08\x0e-\x1f\x7f\ufeff\ud800-\udfff]")
MARKER = re.compile(r"<!--\s*marley", re.I)
# Names that do things, whoever asked for them to be mentioned
ACTS = r"(?:copilot|dependabot|music-assistant\\?/|[\w-]+\\?\[bot)"
BLOCKED = re.compile(rf"<!--|@{ACTS}", re.I)
# A block that GitHub draws instead of showing its code
DRAWN = re.compile(r"(?:> )?(?:`{3}|~{3})[^\w\n]*(?:mermaid|geojson|topojson|stl|math)\b[^\n]*\n", re.I)
# From an account with write access it closes the PR or issue as a duplicate
DUPLICATE = re.compile(r"^(?:[^\w\n]|\d|x(?=\]))*duplicate\s+of\W{0,20}?(?:[\w./-]*#\d|gh-\d|https?:|github\.com)", re.I | re.M)

FENCE = re.compile(r"(?P<quote>(?:> ?)?)(?P<indent> *(?:(?:[-+*]|\d{1,9}[.)]) +)?)(?P<fence>`{3,}(?=[^`]*$)|~{3,})[^|]*")
TABLE_RULE = re.compile(r"[ \t>|:*+.)0-9-]*")  # with a "-" in it
MAX_TICKS = 80  # GitHub takes no more for a code span
# "$" starts maths, and "[^" a footnote, which shows the code in it as text
TICKS = re.compile(r"\\.|`+|\$|\[(?=\\?\^)")
# A definition begins before GitHub looks for code, so its "]:" may be in what looks like a span
DEFINES = re.compile(r"(?:\\.|[^\\\[\]])*\]:")

OUR_HOST = re.compile(r"github\.com|(?:[a-z0-9-]+\.)*music-assistant\.(?:github\.)?io")
ADDRESS = re.compile(r"https?://[a-z0-9.-]+(?:[/?#](?:(?!www\b|:/)[a-z0-9_.~:/?#!@&'()*+,;=%-])*)?", re.I | re.A)
WORD = re.compile(r"[^ \t\n<]*")  # GitHub makes a bare address's whole word a link
ENDS = ".,;:!?'\")*_~"  # except these at its end
BARE = re.compile(
    r"(?P<end>\]\()|(?P<bare>(?:[a-z][a-z0-9+.-]{0,30}://|(?<![a-z0-9])(?://(?=[^\s/]+\.[^\s.])|www\.|(?:xmpp|mailto|javascript|vbscript):(?=\S)))"
    r"[^\s\u00a0\u202f<>\[\]|`\0\1\\]*)", re.I | re.A)
HOST = re.compile(r"(?:www\.)*(\w+(?:[.-]+\w+)*)", re.I)
ENTITY = re.compile(r"&(?!amp;|lt;)(?=#?[A-Za-z0-9]+;)")
COMMENT = re.compile(r"<!--.*?(?:-->|\Z)", re.S)
LINK = re.compile(r'(?<!\\)(!?)\[((?:\\.|[^\\\[\]])*)\]\((<[^<>\n]*>|[^\s()<>]*(?:\([^\s()<>]*\)[^\s()<>]*)*)(?:\s+"[^"\n\0]*")?\)', re.S)
AUTOLINK = re.compile(r"\\?<(https?://[^\s<>\\]*)>(?=[\s.,;:!?)]|\Z)", re.I)
AT = re.compile(rf"\\?[{SIGNS}{UNSEEN}]+")
NAME = re.compile(r"[a-z0-9_-]+", re.I | re.A)
LOGIN = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]*")
# Read backwards from an "@": GitHub may make these a link of their own, so that the "@" starts a word
REFERENCE = re.compile(r"\d+#|\d+-HG|[a-z0-9-]{1,30}-(?:ASHG|EVC)|[0-9a-f]{7,}(?![a-z0-9])|[\w.+/:~%-]*@", re.I | re.A)
FAR_IN = re.compile(r"[ \t>*+.)0-9x\[\]-]*?(?: {4}|\t)", re.I)
LINE_OF_TEXT = re.compile(r"(?!\d{1,9}[.)])(?:[(\"']|`{1,2}(?!`)|\*\*?(?=\w)|_?[^\W_])|[^\0-\x7f]")


class Refused(Exception):
    """The text can't be posted. Says why in a fixed word: token, long, marker, command, empty or code."""


def clean(text, mentions, *, limit=MAX_CHARS):
    """The text, with no mention of anyone but these logins, no link to another host, no HTML and no comment outside code.

    Raises Refused for a text that can't be cleaned or shouldn't be, or is longer than limit."""
    if len(text) > limit:
        raise Refused("long")
    _refuse_tokens(text)
    if MARKER.search(_seen(text)):
        raise Refused("marker")
    text = CONTROLS.sub("", re.sub(r"\r\n?", "\n", text).replace("\x0b", " ").replace("\f", " "))
    people = {login.lower() for login in mentions}
    for _ in range(ROUNDS):
        masked, code = _hide_code(text)
        before, text = text, _show(_edit(masked, people), code, "\0")
        if text == before:
            break
    else:
        raise Refused("code")
    if any(DRAWN.match(plain(part)) or BLOCKED.search(form) for part in code for form in (part, _seen(part), plain(part))):
        raise Refused("code")
    if DUPLICATE.search(re.sub("[*_~`]", "", plain(text))):
        raise Refused("command")
    if not _seen(text).strip():
        raise Refused("empty")
    _refuse_tokens(text)
    return text


def with_mentions(text, logins):
    """A cleaned text, with the people it doesn't mention yet in front of it."""
    prose, _ = _hide_code(text)
    for _ in range(2):  # a link may hold an image
        prose = LINK.sub(lambda link: re.sub(r"\S", "x", link[0]), prose)
    # In a link, so far in that it may be code, or in a table's cell too many, a name mentions nobody
    prose = "\n".join(line for line in prose.split("\n") if "|" not in line and not FAR_IN.match(line))
    missing = {}
    for login in logins:
        if _is_person(login) and not re.search(rf"(?:^|[ \t])[(*]{{0,3}}@(?a:{login})(?![\w/\[\\@+-]|\.+\w)", prose, re.I | re.M):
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


def plain(text):
    """The text as it may read once rendered."""
    return unicodedata.normalize("NFKC", _seen(html.unescape(_seen(text).replace("\\", ""))))


def _refuse_tokens(text):
    """Raises Refused if the text holds a token, as it is or as it reads."""
    if any(token_shapes(form.encode(errors="replace")) for form in (text, _seen(text), plain(text))):
        raise Refused("token")


def _hide_code(text):
    """The text, its code at the left edge and nothing else like it, with a number between NULs for each code; and the codes."""
    out, code, lines = [], [], text.split("\n")[::-1]
    table = any("-" in line and TABLE_RULE.fullmatch(line) for line in lines)
    while lines:
        line = lines.pop()
        fence = FENCE.fullmatch(line)
        if not fence:
            out.append("|".join(_hide_spans(part, code) for part in (line.split("|") if table else [line])))
            continue
        # At the left edge it's a fence, and ends whatever GitHub takes the lines before it for
        quote, block, shut = fence["quote"] and "> ", [line[fence.start("fence"):]], False
        while lines and not shut and lines[-1].startswith(quote[:1]):
            inside = lines.pop()
            inside = re.sub("^> ?", "", inside) if quote else inside
            sign = inside.strip(" \t")
            shut = len(sign) >= len(fence["fence"]) and set(sign) == {fence["fence"][0]}
            block.append(sign if shut else re.sub(f"^ {{0,{len(fence['indent'])}}}", "", inside))
        block += [] if shut else [fence["fence"]]
        out.append(_hide("\n".join((quote + line) if line else quote.strip() for line in block), code, "\0"))
    return "\n".join(out), code


def _hide_spans(part, code):
    """A line or a table's cell with its code spans hidden, and every other sign that may start code or maths escaped."""
    ends, out, at = {}, "", 0
    for run in reversed(list(re.finditer("`+", part))):
        ends.setdefault(len(run[0]), []).append(run.end())
    while found := TICKS.search(part, at):
        out += part[at:found.start()]
        sign, at = found[0], found.end()
        later = ends.get(len(sign), []) if sign[0] == "`" else []
        while later and later[-1] <= at:
            later.pop()
        if later and len(sign) <= MAX_TICKS and not DEFINES.match(part[at:later[-1]]):
            at = later.pop()
            out += _hide(part[found.start():at], code, "\0")
        else:
            out += sign if sign[0] == "\\" else "".join("\\" + one for one in sign)
    return out + part[at:]


def _hide(part, parts, mark):
    parts.append(part)
    return f"{mark}{len(parts) - 1}{mark}"


def _show(text, parts, mark):
    return re.sub(f"{mark}(\\d+){mark}", lambda hidden: parts[int(hidden[1])], text)


def _edit(text, people):
    """The text after one round of every rule, without its code."""
    links = []
    while "<!--" in text:
        text = COMMENT.sub("", text)
    for _ in range(2):  # a link may hold an image
        text = LINK.sub(lambda link: _link(link, links), text)
    text = AUTOLINK.sub(r"\1", text)
    text = BARE.sub(_bare, text)
    text = text.replace("]:", "]\\:")
    text = re.sub(r"\\+(?=href|csname)", "", text)  # TeX, should an escaped "$" start maths after all
    text = re.sub("~{3,}", lambda fence: "\\~" * len(fence[0]), text)
    text = AT.sub(lambda at: _at(at, people), text)
    text = re.sub(r"\\?<(?=[A-Za-z/!?]|[^\s<>]*[@\0])", "&lt;", text)  # a tag or an email address, which may have a backtick in it
    return _show(ENTITY.sub("&amp;", text), links, "\1").replace("\2", "[")


def _link(link, links):
    """A link without its title and with its brackets hidden, if it leads to us; or else its text."""
    bang, text, address = link.groups()
    if not _is_ours(address, link.string, link.start(3)):
        return text
    if re.search("(?<!!)\2", text):  # one that holds a link isn't one
        return link[0]
    # GitHub may see no link here after all: then the address is text, and read as such
    return f"{bang}\2{text}" + _hide(f"]({ENTITY.sub('&amp;', address).replace('@', '%40')})", links, "\1")


def _bare(found):
    """What a bare address, or the start of a link, becomes."""
    if found["end"]:
        return "]\\("
    address = found["bare"]
    core = address.rstrip(ENDS)
    if _is_ours(re.sub(r"\Awww\.", r"http://\g<0>", core, flags=re.I), found.string, found.start(), address):
        return address.replace("@", "%40")
    host = HOST.search(re.split("[/?#]", re.sub(r"\A(?:[^/]*:)?//", "", core))[0].rpartition("@")[2]) or HOST.search(core)
    before, after, tail = found.string[:found.start()][-1:], found.string[found.end():][:1], address[len(core):]
    return " " * (before in ("`", "\0")) + f"`{host[1] if host else 'link'}`" + (tail or " " * (after in ("`", "\0")))


def _is_ours(address, text, start, shown=None):
    """Whether this address, and what GitHub would make of the word that starts there, leads to one of our hosts."""
    word = WORD.match(text, start)[0]
    if not ADDRESS.fullmatch(address) or re.search(r"[`\0\\]", word):
        return False
    # Without a path, what follows in the word would be part of the host
    parts = urlsplit(address)
    return bool(OUR_HOST.fullmatch(parts.netloc.lower())) and (word == shown or bool(parts.path or parts.query or parts.fragment))


def _at(at, people):
    """An "@" as it is, if it mentions nobody or one of these people, or else nothing."""
    before, after = at.string[:at.start()], at.string[at.end():]
    sign, name = at[0].lstrip("\\"), NAME.match(after)
    if not re.search(f"[{SIGNS}]", sign) or not re.match(r"\w", after):
        return at[0]
    if not re.match(ACTS, after, re.I):
        if at[0] == "@" and re.search(r"[A-Za-z0-9]\Z", before[-1:]) and not REFERENCE.match(before[::-1]):
            return at[0]
        if sign == "@" and name and name[0].lower() in people and after[name.end():][:1] not in ("\\", "/", "[", "\u017f", "\u212a"):
            return at[0]
    return re.sub(f"[{SIGNS}]", "", sign)
