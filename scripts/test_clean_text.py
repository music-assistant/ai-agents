"""Tests for clean_text.py. Run: python -m pytest scripts/test_clean_text.py"""

import random
import re
import sys
import time
from contextlib import nullcontext
from pathlib import Path
from urllib.parse import urlsplit

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import clean_text  # noqa: E402
import sandbox_check  # noqa: E402
from clean_text import Refused, clean, with_mentions  # noqa: E402

PEOPLE = {"carol", "Dave-X", "jozefKruszynski", "sasskia"}
SAMPLES = {kind: token.decode() for kind, token in sandbox_check.token_samples().items()}
PAT = SAMPLES["pat"]


def refused(text, mentions=frozenset()):
    """The reason a text is refused for, or None."""
    try:
        clean(text, set(mentions))
    except Refused as error:
        return str(error)
    return None


ENDS = ".,;:!?'\")*_~"  # what GitHub leaves out at the end of an address


def prose(result):
    """A result without its code. It's written so that code is as easily found as this, and nothing else may look like it."""
    def span(found):
        assert found[1] or not re.match(r"(?:\\.|[^\\\[\]])*\]:", found[3]), result
        return found[1] or "\0"

    out, shut = [], None
    table = any("-" in line and not line.strip("> \t|:-*+.)0123456789") for line in result.split("\n"))
    for line in result.split("\n"):
        fence = re.fullmatch(r"((?:> )?)(`{3,}(?=[^`]*$)|~{3,})[^|]*", line)
        if shut:
            assert line.startswith(shut[0].strip()), result
            shut = None if re.fullmatch(re.escape(shut[0] + shut[1]) + re.escape(shut[1][0]) + "*", line) else shut
        elif fence:
            shut = fence.groups()
            out.append("\0")
        else:
            cells = line.split("|") if table else [line]
            out.append("|".join(re.sub(r"(\\.)|(`{1,80})(?!`)(.*?)(?<!`)\2(?!`)", span, cell) for cell in cells))
    assert not shut, result
    rest = "\n".join(out)
    assert not re.search(r"[`$]|\[\^|~{3}", re.sub(r"\\.", "\0", rest)), result
    return rest


def ours(address):
    """Whether a browser goes to one of our hosts for an address in a text, with nothing but the host before its path."""
    address = re.sub(r"\A(?=//)", "https:", re.sub(r"(?i)\A(?=www\.)", "http://", address.replace("\\", "/")))
    try:
        parts = urlsplit(address)
        host = parts.hostname or ""
    except ValueError:
        return False
    plain = parts.scheme in ("http", "https") and parts.netloc.lower() == host
    return plain and (host == "github.com" or any(("." + host).endswith("." + name) for name in ("music-assistant.io", "music-assistant.github.io")))


def foreign(rest):
    """The addresses in a text without its code that may lead somewhere else, whatever GitHub takes for their end."""
    found = []
    for word in re.split("[ \t\n<]", rest):
        bare = re.search(r"(?ia)[a-z][a-z0-9+.-]*://.*|(?<![a-z0-9])(?://(?=[^/]+\.\w)|www\.|(?:xmpp|mailto|javascript):.).*", word)
        if bare:
            found += [end for end in (bare[0], re.split(r"[\])]", bare[0])[0]) if not ours(end.rstrip(ENDS))]
        found += [link[0] for link in re.finditer(r"(?<!\\)\]\(([^)]*)", word) if not re.match("(?i)https?://", link[1]) or not ours(link[1]) or not any(urlsplit(link[1])[2:])]
    return found


def unsafe(result):
    """What a result holds that it must not hold, as GitHub may read it."""
    rest, people = prose(result), "|".join(PEOPLE)
    found = re.findall(r"(?i)<!--|<(?a:[a-z/!?])|&(?!amp;|lt;)#?[a-z0-9]+;|(?:(?<![A-Za-z0-9])@|[\uff20\ufe6b])[\u200b\u00ad]*(?!(?a:%s)(?![a-z0-9_\u017f\u212a/\\-]|\[bot))\w\S*" % people, rest)
    found += re.findall(r"<[^\s<>]*[@\0]", rest)
    found += re.findall(r"(?i)[@\uff20\ufe6b][\u200b\u00ad]*(?:copilot|dependabot|music-assistant\\?/|[\w-]+\[bot)\S*|<!--", result)
    return found + re.findall(r"\]:.?", rest) + foreign(rest)


# ---- what is refused as a whole ----

@pytest.mark.parametrize("kind", sorted(SAMPLES))
@pytest.mark.parametrize("form", ["a {} b", "`{}`", "```\n{}\n```", "<!-- {} -->"])
def test_a_token_is_refused_wherever_it_is(kind, form):
    assert refused(form.format(SAMPLES[kind])) == "token"


@pytest.mark.parametrize("between", ["<!-- x -->", "\u200b", "\0", "\\", "[](//x.example)"])
def test_a_token_in_two_parts_is_refused(between):
    assert refused(PAT[:20] + between + PAT[20:]) == "token"


@pytest.mark.parametrize("before", ["x\u200b{}", "x\\\u200b{}", "x\\g\u200bh{}"])
def test_a_token_is_refused_as_it_is_and_as_it_reads(before):
    text = before.format(SAMPLES["other"].removeprefix("gh" if "h{" in before else ""))
    assert refused(text) == "token"


@pytest.mark.parametrize("between", ["&#8203;", "&#x200b;", "&ZeroWidthSpace;", "&shy;", "&#173;", "&zwj;", "&#xfeff;"])
def test_a_token_with_an_unseen_entity_in_it_is_refused(between):
    assert refused(PAT[:20] + between + PAT[20:]) == "token"
    assert clean_text.plain(f"[CRI{between}TICAL]") == "[CRITICAL]"


def test_what_a_text_reads_as_has_nothing_unseen_in_it():
    assert clean_text.plain("&#6​4;copi​lot") == "@copilot" and clean_text.plain("[CRI\\&shy;TICAL]") == "[CRITICAL]"


def test_an_escaped_token_is_refused():
    assert refused(PAT.replace("_", "\\_")) == refused(PAT.replace("_", "&#95;")) == "token"


@pytest.mark.parametrize("text", ["", " \n\t ", "\u200b", "\0", "<!-- x -->", " <!-- x", "[](https://evil.example)"])
def test_an_empty_text_is_refused(text):
    assert refused(text) == "empty"


def test_a_long_text_is_refused():
    assert clean("a" * 4000, set()) == "a" * 4000
    assert refused("a" * 4001) == refused("&#" + "1" * 4400) == refused(PAT + "a" * 4000) == "long"


def test_a_caller_may_set_a_longer_limit_and_the_default_stays():
    assert clean_text.MAX_CHARS == 4000
    assert clean("a" * 4001, set(), limit=10000) == "a" * 4001
    assert refused("a" * 4001) == "long"
    with pytest.raises(clean_text.Refused, match="long"):
        clean("a" * 10001, set(), limit=10000)


@pytest.mark.parametrize("text", [
    "Duplicate of #12", "duplicate of #12.", "> duplicate of org/repo#12", "- **Duplicate of** https://github.com/a/b/issues/12", "**Duplicate** of #12", "_DUPLICATE OF_ #12", "ok\n\n  1. Duplicate of GH-12",
    "# Duplicate of #12", "- [x] Duplicate of #12", "> - Duplicate  of: #12", "Duplicate of [#12](https://github.com/a/b/issues/12)", "[Duplicate](//x.example) of #12", "Dup<!-- x -->licate of #12", "Duplicate of \\#12",
    "Duplicate of `#12`", "`Duplicate of` #12", "```\nDuplicate of #12\n```", "Dupli\u200bcate of #12", "Duplicate\u00a0of #12", "Duplicate\nof\n#12", "|a|\n|-|\n|Duplicate of a/b#12|", "Duplicate of a/b#12",
    "Duplicate of www.github.com/a/b/issues/12", "Duplicate of <https://github.com/a/b/issues/12>", "~~Duplicate of #12~~"])
def test_what_marks_a_duplicate_is_refused(text):
    assert refused(text) == "command"


@pytest.mark.parametrize("text", ["this is a duplicate of #12", "It's a duplicate of music-assistant/server#12.", "Duplicate of the code in `a.py`, see #12", "duplicates of #12", "Duplicate of line 12", "- not a duplicate of #12", "No. Duplicate of #12"])
def test_a_sentence_about_a_duplicate_is_fine(text):
    assert clean(text, set()) == text


@pytest.mark.parametrize("text", [
    "<!-- marley a b c -->", "x <!--marley", "`<!-- marley x`", "```\n<!-- marley x -->\n```", "    <!-- MARLEY x -->",
    "<!-- x --> <!-- \u200bmarley x -->", "<!\0-- marley x -->"])
def test_a_marker_is_refused_wherever_it_is(text):
    assert refused(text) == "marker"


def test_a_marker_put_together_by_the_cleaning_doesnt_survive():
    assert clean("ok <!<!-- x -->-- marley a b c -->", set()) == "ok "


# ---- comments ----

@pytest.mark.parametrize("text", ["<!-- marley x - answer -->", "ok <!-- backlog#1", "`a` <!-- marley y -->"])
def test_a_comment_never_survives(text):
    with pytest.raises(Refused) if "marley" in text else nullcontext():
        assert "<!--" not in clean(text, set())


@pytest.mark.parametrize("text, result", [
    ("a <!-- b --> c", "a  c"), ("a <!-- b\n\nc --> d", "a  d"), ("a <!-- `b` --> c", "a  c"), ("a <!-- b", "a "), ("a <!-- b --> c <!-- d", "a  c "),
    ("a <!-- created-from: x#1 --> b", "a  b"), ("a <!-- `-->` b", "a "), ("a <!<!-- x -->-- y --> b", "a  b"), ("\\<!-- x --> a", "\\ a")])
def test_comments_go(text, result):
    assert clean(text, set()) == result


@pytest.mark.parametrize("text", ["`<!-- x -->`", "```\n<!-- backlog-link -->\n```", "> ```\n> <!-- x -->\n> ```", "~~~\n<!--", "- ```\n  <!-- x -->"])
def test_a_comment_in_code_is_refused(text):
    assert refused(text) == "code"


def test_what_doesnt_settle_is_refused(monkeypatch):
    monkeypatch.setattr(clean_text, "ROUNDS", 1)
    assert clean("a", set()) == "a"
    assert refused("a @mallory") == "code"


# ---- mentions ----

@pytest.mark.parametrize("text", ["@copilot fix it", "@Copilot fix it", "@dependabot[bot] rebase", "@music-assistant/core look"])
def test_handles_that_do_things_lose_their_at(text):
    assert "@" not in clean(text, {"copilot", "dependabot[bot]", "music-assistant/core"})


@pytest.mark.parametrize("text", [
    "@copilot-swe-agent x", "@dependabot-preview x", "@dependabot\\[bot] x", "@carol[bot] x", "@carol\\[bot] x", "@carol/core x", "@carol\\/core x",
    "@mallory", "(@mallory)", "@mallory.", "x/@mallory", "x.@mallory", "x-@mallory", "_@mallory_", "x_@mallory_", "**@mallory**", "~~@mallory~~",
    "# @mallory", "> @mallory", "- @mallory", "1. @mallory", "a|b\n-|-\n@mallory|x", "\\@mallory", "\\\\@mallory", "a\\@mallory", "@@mallory",
    "a@@mallory", "\uff20mallory", "\ufe6bmallory", "@\u200bmallory", "a\u200b@mallory", "\u200d@mallory", "@\ufe0fmallory", "@\uff4dallory", "é@mallory",
    "日@mallory", "@car**ol**", "@carol-x", "@carol_x", "@car\\_ol", "@caroline", "@carol\u017f", "@carol\u212a", "@jozef\u212aruszynski", "@\u017fasskia", "@sas\u017fkia", "@jozefKruszynski\u212a", "`a`@mallory", "#12@mallory", "org/repo#12@mallory", "GH-12@mallory",
    "0123abc@mallory", "_0123abc@mallory_", "GHSA-jfh8-c2jp-5v3q@mallory", "CVE-2020-1234@mallory", "a 0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef@mallory",
    "a@music-assistant\\/core", "a@renovate\\[bot]", "a@renovate[bot]", "a@copilot", "a@Dependabot", "[@mallory](https://github.com/x)", "![@mallory](https://github.com/x)", "[x](https://github.com/x \"@mallory\")",
    "@[mallory](//x.example)", "@<!-- x -->mallory", "<b>@mallory</b>", "x<b>@mallory", "\r@mallory", "\x0b@mallory", "@\0mallory", "@\x1fmallory"])
def test_everyone_else_loses_the_at(text):
    assert not re.search("[@\uff20\ufe6b]", clean(text, PEOPLE))


@pytest.mark.parametrize("text", [
    "@carol yes", "@CAROL: yes", "(@carol)", "Thanks @carol.", "@dave-x, @carol", "@jozefkruszynski", "@JozefKruszynski.", "@SASSKIA", "**@carol**", "\\@carol", "@carol's, [@carol](https://github.com/x)"])
def test_the_people_allowed_keep_it(text):
    assert clean(text, PEOPLE) == text


def test_an_escaped_at_goes_with_its_backslash():
    assert clean("a \\@mallory", PEOPLE) == "a mallory"


@pytest.mark.parametrize("entity", ["&#64;", "&#x40;", "&commat;", "&#0064;", "&@commat;", "&<!-- -->#64;", "&[](//x.example)#64;", "\\&#64;"])
def test_an_at_written_as_an_entity_is_shown_as_written(entity):
    result = clean(f"x {entity}copilot", {"copilot"})
    assert re.search(r"&amp;#?\w+;copilot", result) and "@" not in result


@pytest.mark.parametrize("entity", ["&amp;", "&lt;", "&gt;", "&#60;", "&nbsp;"])
def test_an_entity_is_shown_as_written_unless_it_is_harmless(entity):
    assert clean(f"a {entity} b", set()) == (f"a {entity} b" if entity in ("&amp;", "&lt;") else f"a &amp;{entity[1:]} b")


# ---- links ----

@pytest.mark.parametrize("url", ["https://github.com.evil.example/a", "https://evil.example/github.com", "http://github.com@evil.example", "//evil.example",
                                 "javascript:alert(1)", "https://music-assistant.io.evil.example"])
def test_other_hosts_become_text(url):
    assert url not in clean(f"see [here]({url}) and <{url}>", set())


@pytest.mark.parametrize("text, result", [
    ("[here](https://evil.example/a)", "here"), ("![pic](https://evil.example/a.png)", "pic"), ("[here](<https://evil.example/a b>)", "here"),
    ('[here](https://evil.example "title")', "here"), ("[`x`](https://evil.example)", "`x`"), ("[here](/org/repo)", "here"), ("[here](#a)", "here"),
    ("[here](mailto:a@b.example)", "here"), ("[here](https://evil.example/a_(b))", "here"), ("[![pic](https://evil.example/a.png)](https://evil.example/b)", "pic"),
    ("[![pic](https://evil.example/a.png)](https://github.com/b)", "[pic](https://github.com/b)"), ("[https://github.com/a](https://evil.example/a)", "https://github.com/a"),
    ("[a [b] c](https://evil.example/a)", "[a [b] c]\\(`evil.example`)"), ("\\[here](https://evil.example/a)", "\\[here]\\(`evil.example`)"),
    ("[here]( https://evil.example/a )", "[here]\\( `evil.example` )"), ("https://evil.example/a", "`evil.example`"), ("(see https://evil.example/a).", "(see `evil.example`)."),
    ("HTTP://EVIL.example", "`EVIL.example`"), ("www.evil.example/a", "`evil.example`"), ("https://www.evil.example/a", "`evil.example`"),
    ("<https://evil.example/a>", "`evil.example`"), ("ftp://evil.example/a", "`evil.example`"), ("https://user:pw@evil.example:8/a", "`evil.example`"),
    ("xhttps://github.com/a", "`github.com`"), ("https://mu\u017fic-assistant.io/a", "`mu\u017fic-assistant.io`"), ("www.github.com/a", "`github.com`"), ("https://raw.githubusercontent.com/a", "`raw.githubusercontent.com`"),
    ("https://gist.github.com/a", "`gist.github.com`"), ("https://github.com:8443/a", "`github.com`"), ("ssh://git@github.com/a", "`github.com`"),
    ("https://github.com\\@evil.example", "`github.com`evil.example"), ("https://xmusic-assistant.io/a", "`xmusic-assistant.io`"), ("https:// x", "`https` x"),
    ("https://github.com/?a=https://evil.example", "`github.com`"), ("a@b.example@mallory", "a@b.examplemallory"), ("\u017fmailto:a@evil.example", "\u017f`evil.example`"), ("xmpp:a@evil.example/b", "`evil.example`"), ("javascript:alert", "`javascript`"), ("`x`https://evil.example", "`x` `evil.example`"),
    ("[1]: https://evil.example/a", "[1]\\: `evil.example`"), ("[a\nb]: //evil.example", "[a\nb]\\: `evil.example`"), ("[^1]: text", "\\[^1]\\: text"),
    ("- [1]: /a", "- [1]\\: /a"), ("|https://github.com/a|https://evil.example|", "|`github.com`|`evil.example`|"),
    ("https://github.com>x", "`github.com`>x")])
def test_a_link_to_another_host_becomes_its_text(text, result):
    assert clean(text, set()) == result


@pytest.mark.parametrize("text", [
    "[here](https://github.com/music-assistant/server/pull/1#issuecomment-2)", 
    "https://github.com/a/b/blob/main/x.py#L1-L2", "(https://github.com/a).", "See https://github.com.", "http://github.com/a",
    "https://music-assistant.io/a/", "https://beta.music-assistant.io/a", "www.music-assistant.io/a", "https://music-assistant.github.io/", "**https://github.com/a**",
    "https://github.com/a?b=c&d=e", "https://GitHub.com/a", "![pic](https://github.com/user-attachments/assets/1)", "https://github.com/a/compare/v1...v2",
    "[`x`](https://github.com/a) and `y`", "[https://github.com/a](https://github.com/a)", "https://github.com/a\u00a0! (https://github.com/b\u202f?)"])
def test_links_to_our_hosts_stay(text):
    assert clean(text, set()) == text


@pytest.mark.parametrize("text, result", [
    ('[here](https://github.com/a "https://evil.example")', "[here](https://github.com/a)"), ("<https://github.com/a>.", "https://github.com/a."), ("[here](https://github.com)", "here"),
    ("<https://github.com/a>`x`", "&lt;`github.com`>`x`"), ("[a [b] c](https://github.com/a)", "[a [b] c]\\(https://github.com/a)"), ("[here](https://github.com/a)`x`", "here`x`"),
    ("[a]: https://github.com/a", "[a]\\: https://github.com/a"), ("[here]( https://github.com/a)", "[here]\\( https://github.com/a)"), ("\\[here](https://github.com/a)", "\\[here]\\(https://github.com/a)"),
    ("[here](https://github.com/a_(b))", "[here](https://github.com/a_(b))"), ("[here](<https://github.com/a>)", "here"), ("\\<https://github.com/a>", "https://github.com/a"),
    ("[here](https://github.com/?a&copy;=1&b=2&amp;c)", "[here](https://github.com/?a&amp;copy;=1&b=2&amp;c)"), ("[a \\[b\\] c](https://github.com/a)", "[a \\[b\\] c](https://github.com/a)"),
    ("[a\\](https://github.com/a)", "[a\\]\\(https://github.com/a)"), ("[here](www.music-assistant.io/a)", "here"), ("[a [b](https://github.com/b) c](https://github.com/c)", "[a [b](https://github.com/b) c]\\(https://github.com/c)"),
    ("[![p](https://github.com/p)](https://github.com/c)", "[![p](https://github.com/p)](https://github.com/c)"),
    ("[![pic](https://github.com/p.png)](//evil.example)", "![pic](https://github.com/p.png)"), ("[a](//x.example \"\n```\n@x\n```\n\")", "[a]\\(`x.example` \"\n```\n@x\n```\n\")"),
    ("[here](https://github.com?a)", "[here](https://github.com?a)"), ("[here](https://github.com#a)", "[here](https://github.com#a)"), ("https://github.com/www.evil.example", "`github.com`"),
    ("https://github.com/\u017f", "`github.com`"), ("//!.&", "`link`"), ("https://github.com/a\\_b", "`github.com`\\_b")])
def test_a_link_to_our_hosts_has_one_plain_form(text, result):
    assert clean(text, set()) == result


BREAKS = [
    "[x\\](https://github.com/(&commat;copilot))", "See [the log\\](https://github.com/?q=(&#64;mallory)).", "[x\\](https://github.com/&commat;music-assistant/core)", "![x\\](https://github.com/(&#x40;copilot))",
    "[x\\\\\\](https://github.com/(&commat;copilot))", "[ [a [b](https://github.com/b) c](https://github.com/(&commat;copilot))", "[x\\](www.music-assistant.io/(&commat;copilot))", "[x](www.music-assistant.io/a)",
    "![x](www.music-assistant.io/a)", *[f"[x\\](https://github.com/a?b{sign}&commat;copilot)" for sign in "/?#,':"], *[f"{before}[x](https://github.com/&commat;copilot)" for before in ("", "[", "[ ", "![ ", "[a [b](https://github.com/b) ", "\\")],
    "[x&commat;](https://github.com/&commat;copilot)", "https://github.com/(&commat;copilot)", "[ https://github.com/(&commat;copilot)", "<https://github.com/(&commat;copilot)>", "[a](https://github.com/&lt;b>)", "[a](https://github.com/&amp;commat;copilot)",
    "[a](https://github.com/&Tab;&commat;copilot)", "[a](https://github.com/&NewLine;&NewLine;&lbrack;b&rbrack;)", "[a\\[b](https://github.com/&commat;copilot)", "[a\\\\](https://github.com/&commat;copilot)", "@jozef\u212aruszynski", "&commat;copilot",
    "\\[the docs](https://github.com)x@evil.example/login", "the docs](https://music-assistant.io)x@evil.example/login", "[x [y](https://github.com) z](https://github.com)x@evil.example/",
    "\\[the docs](https://github.com).evil.example/login", "](https://github.com)x@evil.example/login", "[x\n\ny](https://github.com)x@evil.example/", "[`](https://github.com)x@evil.example/`",
    "(https://github.com)x@evil.example/", "**https://github.com/**x@evil.example", "**https://github.com**x@evil.example/", "!\\[p](https://github.com)x@evil.example", "\\[x](https://github.com \"t\")x@evil.example",
    "\\[x](https://github.com)&#64;evil.example/", "[x][y](https://github.com)x@evil.example/", "[^1](https://github.com)x@evil.example/", "[[x](https://github.com)](https://github.com)x@evil.example/",
    "[![a](https://github.com/a)[b](https://github.com)c](https://github.com)x@evil.example/", "https://github.com:443/a", "https://u:p@github.com/a", "https://github.com./a", "https://github.com%2eevil.example",
    "https://github.com%2f.evil.example/", "https://github.com?@evil.example", "https://github.com#@evil.example", "https://github.com;.evil.example/", "https://github.com'.evil.example/", "https://github.com_.evil.example/",
    "https://g\u0131thub.com/a", "https://github\u3002com/a", "https://github.com\uff0f.evil.example", "https://github.com\u00a0.evil.example", "https://github.com|.evil.example", "https://github.com>.evil.example/",
    "[x](https://github.com\\.evil.example/)", "[x](https://github.com?@evil.example)", "[x](https://github.com%00.evil.example/)", "[x](https://github.com:443/a)", "https:/github.com/a", "https:///evil.example",
    "See the docs:\n[docs]: https://github.com/a \"https://evil.example/login\"", "See \\[the docs](https://github.com/a \"https://evil.example/login\").",
    "See:\n[docs]: https://github.com/a \"![a [b] c](https://evil.example/p.png)\"", "See:\n[docs]: https://github.com/a \"[a [b] c](//evil.example/p)\"", "See:\n[docs]: https://github.com/a \"[a [b] c](/../../login)\"",
    "- See:\n  [docs]: https://github.com/a \"www.evil.example/login\"", "> See:\n[docs]: https://github.com/a \"https://evil.example/login\"", "|a|\n|-|\n[docs]: https://github.com/a \"https://evil.example/login\"",
    "[ ]: https://github.com/a \"https://evil.example/login\"", "a](https://github.com/a \"//evil.example\")", "[a [b](https://github.com/b) c](https://github.com/a \"![x](https://evil.example/p.png)\")",
    "x\n[a](https://github.com/a \"www.evil.example www.evil.example/x\")\\]y](https://github.com/a \"x www.evil.example/y\")", "[x]:\nhttps://evil.example", "[x]:\n  https://evil.example\n  'title'\n\n[x]",
    "[x]: <https://evil.example>\n\n[x]", "[x\\]]: https://evil.example\n\n[x\\]]", "[a](\nhttps://evil.example\n)", "[a](\n//evil.example 'x')", "[a](<//evil.example>)", "[a](//evil.example (t))", "[a](\\//evil.example)",
    "[a](&#47;/evil.example)", "[a](evil)", "[a]()", "![a][b]\n\n[b]: //evil.example/x.png", "<details>\n\n@mallory\n</details>", "<a\nhref='https://evil.example'>x</a>", "<https://github.com/a>@mallory",
    "[x](https://github.com/a 'title @mallory')", "0123456789abcdef" * 4 + "@mallory", "a@" + "b" * 70 + ".example@mallory", "a@" + ".".join(["b" * 20] * 4) + ".example@copilot", "GHSA-jfh8-c2jp-5v3q@mallory",
    "CVE-2020-1234@mallory", "a@b.example_@mallory", "a@b.example.@mallory", "a+b@c.example@copilot", "xmpp:a@b.example/c@copilot", "a@b.c/d@copilot", "x@copilot", "a@renovate[bot]", "b@music-assistant/core",
    "<`a@b.example>` `@mallory`", "<3`a@b.example>` `@mallory`", "<3`a`@b.example> `@mallory`", "<&@evil.example>", "[`x]: https://evil.example/`\n\n[y][`x] z`", "[`x]: https://evil.example/`\n\n![y][`x] z`", "[\n`x]: //evil.example/`\n\n[y][`x] z`", "[`\\[x]: //evil.example/`\n\n[y][`\\[x] z`",
    "> [`x]: //evil.example/`\n\n[y][`x] z`", "[`x\\]]: //evil.example/`\n\n[y][`x\\]] z`", "[`` a ` x]: //evil.example/``\n\n[y][`` a ` x] z``", "[`a` `x]: //evil.example/`\n\n[y][`a` `x] z`", "[^`@mallory`]", "![^`@mallory`]", "[\\^`@mallory`]", "[^a `@mallory`\nb]", "x [^https://github.com/a `<b>`]", "$a`b$ `x` @mallory `", "a\n===\n@mallory", "- [ ] ~~~\n  `@mallory\n  ~~~"]


@pytest.mark.parametrize("text", BREAKS)
def test_what_got_through_once_doesnt(text):
    result = clean(text, PEOPLE)
    assert unsafe(result) == []
    assert clean(result, PEOPLE) == result


def test_an_at_in_an_address_that_stays_is_encoded():
    text = "https://github.com/a/@types/x and [x](https://github.com/@copilot)"
    assert clean(text, {"copilot"}) == text.replace("@", "%40")


# ---- HTML, and what GitHub draws ----

@pytest.mark.parametrize("text, result", [
    ("<b>x</b>", "&lt;b>x&lt;/b>"), ("<T>", "&lt;T>"), ("a<b", "a&lt;b"), ("\\<T>", "&lt;T>"), ("<img src=x>", "&lt;img src=x>"), ("<?php", "&lt;?php"),
    ("<!doctype x>", "&lt;!doctype x>"), ("<![CDATA[x", "&lt;![CDATA[x"), ("<user@example.com>", "&lt;user@example.com>"),
    ("<std::vector>", "&lt;std::vector>"), ("a < b <= c << d <3", "a < b <= c << d <3")])
def test_html_is_escaped(text, result):
    assert clean(text, set()) == result


@pytest.mark.parametrize("title", ["`", "`x`", "\\", "a\nb"])
def test_a_title_takes_nothing_with_it(title):
    result = clean(f'[x](https://github.com/ "{title}") `a` @mallory `', set())
    assert "@" not in prose(result) and unsafe(result) == []


@pytest.mark.parametrize("text", [
    "```mermaid\nclick A href \"https://evil.example\"\n```", "~~~ Mermaid\nx\n~~~", "```&#109;ermaid\nx\n```", "- ```mermaid\n  x\n  ```", "  ```mermaid\n  x\n  ```",
    "> ```geojson\n> {}\n> ```", "```topojson\n```", "```stl\n```", "```math\nx\n```", "```\u200bmath\nx\n```", "``` mer\\maid\nx"])
def test_what_github_draws_is_refused(text):
    assert refused(text) == "code"


# ---- code ----

def test_code_is_left_alone():
    text = "Use `@property`:\n```python\n@dataclass\nclass A: ...\n```"
    assert clean(text, set()) == text


X = "@mallory <b>x</b> [x](https://evil.example) &#64; www.evil.example"
CODE = {
    "span": f"a `{X}` b", "two backticks": f"a ``{X} ` x`` b", "fence": f"a\n```\n{X}\n\n{X}\n```\nb", "info": f"```py title=x\n{X}\n```",
    "tildes": f"~~~py\n{X}\n```\n~~~", "long fence": f"````\n```\n{X}\n```\n````", "in a quote": f"> a\n> ```\n> {X}\n>\n> ```\n> b", "three backticks": f"```{X}``` b",
    "after an escaped backtick": f"\\` `{X}`", "in a table": f"a|b\n-|-\n`{X}`|x", "further in than its fence": f"```\n    {X}\n```", "two spans": f"`{X}` and ``{X}``",
    "with a backslash": f"`\\` `{X}\\`", "in a list": f"- `{X}`\n  1. `{X}`", "in a heading": f"# `{X}`", "with maths signs": f"`$x` `{X}` `x$`", "with a pipe": f"`a|{X}`\n\nx",
    "with what looks like its end": f"```\n\u00a0```\n{X}\n```"}
MOVED = {
    "in a list": (f"1. a\n   ```py\n   {X}\n     x\n  y\n   ```\n2. b", f"1. a\n```py\n{X}\n  x\ny\n```\n2. b"), "a fence a little in": (f"a\n  ```\n{X}\n   ```", f"a\n```\n{X}\n```"),
    "deep in a list": (f"- a\n  - b\n\n    ```\n    {X}\n\n    ```\n- c", f"- a\n  - b\n\n```\n{X}\n\n```\n- c"), "on an item's own line": (f"- ```py\n  {X}\n  ```", f"```py\n{X}\n```"),
    "on a number's line": (f"10) ~~~\n    {X}", f"~~~\n{X}\n~~~"), "in a quote": (f">  ```\n>  {X}\n>x\n> ```\n> b", f"> ```\n> {X}\n> x\n> ```\n> b"), "tight quote": (f">```\n>{X}\n>```", f"> ```\n> {X}\n> ```"),
    "a quote that ends": (f"> ```\n> {X}\nb", f"> ```\n> {X}\n> ```\nb"), "a deep end": (f"```\n{X}\n\t```\nb", f"```\n{X}\n```\nb"), "open": (f"a\n```\n{X}", f"a\n```\n{X}\n```")}
EVERY_CODE = [*CODE.values(), *(before for before, _ in MOVED.values())]


@pytest.mark.parametrize("kind", CODE)
def test_code_of_every_kind_is_left_alone(kind):
    assert clean(CODE[kind], set()) == CODE[kind]


@pytest.mark.parametrize("kind", MOVED)
def test_a_fence_moves_to_the_left_edge(kind):
    assert clean(MOVED[kind][0], set()) == MOVED[kind][1]


@pytest.mark.parametrize("text", EVERY_CODE)
@pytest.mark.parametrize("handle", [
    "@copilot", "@Copilot", "@copilot-swe-agent", "@dependabot", "@renovate[bot]", "@music-assistant/core", "\\@copilot", "a\\@copilot", "a@copilot", "&#64;copilot", "&commat;copilot",
    "a\u200b@copilot", "a\u00ad@copilot", "a\u202e@copilot", "a\ufe0f@copilot", "a\u200b@\u200bcopilot",
    "\uff20copilot", "@\u200bcopilot", "@dependabot\\[bot]", "<!-- x -->", "<!--"])
def test_code_with_what_does_things_is_refused(text, handle):
    assert refused(text.replace(X, handle), {"copilot"}) == "code"


@pytest.mark.parametrize("text", [
    "`\n\n@mallory `", "a `\n`@mallory` b", "a ` `@mallory` b", "\\`@mallory`", "a ``@mallory` b", "- a\n  ```\n@mallory\n  ```", "> ```\n@mallory\n> ```",
    "- ```\n  x\n  ```\n@mallory\n\n```\nx\n```", "- a\n\n    @mallory", "- a\n\n  b\n\n    @mallory", "1. a\n\n    @mallory", "- a\n  >     ``` @mallory ```\n  >     ```\n  > ``` @mallory", "\ufeff```\nx\n```\n@mallory", "- - -\n  a\n    ```\n    ``` @mallory ```\n    ```", "a\n    @mallory", "> a\n    @mallory",
    "a\n    ```\n    ``` @mallory ```\n    ```", "``` a`b\n@mallory\n```", "- [ ] a\n\n    @mallory", "$a`b$ `x` @mallory `", "[^`x`\n@mallory `]", "a|b\n-|-\n`x|@mallory` y",
    "`a`|`b\n-|-\n`c | @mallory `|x", "`" * 81 + "@mallory" + "`" * 81, "~~~\nx\n~~~ y\n~~~\n@mallory", "```\nx\n\t```\n@mallory\n```",
    "[x](https://github.com \"`\n\") `a` @mallory `", "```\nx\n```\n    @mallory", "~~~|@mallory\n-|-\n@mallory|x", "\u00a0\n    @mallory", "$ `$` `@mallory`", "$`@mallory`$", "- a\nb\n\n    @mallory",
    "+ + ```\n    x\n    ```\n    @mallory\n    ```", "- a\n  > b\n  >     ```\n  >     ``` @mallory ```\n  >     ```", "- a\n\nb\n    ```\n    ``` @mallory ```\n    ```",
    "a\n2. b\n     ```\n     ``` @mallory ```\n     ```", "a\n    - b\n      ```\n      ``` @mallory ```\n      ```", "- ```\n  x\n  ```\n\n    @mallory",
    "- a\n  >```\n  >x\n  >```\n\n    @mallory", ">```\n@mallory\n>```", "```\nx\n\t```\ny\n```\n@mallory", "- a\n ```\n x\n    ```\n y\n ```\n @mallory",
    ">```\n>    ```\n>@mallory\n>```"])
def test_what_may_not_be_code_is_cleaned(text):
    result = clean(text, set())
    assert "@" not in prose(result)
    assert unsafe(result) == []


@pytest.mark.parametrize("text, result", [
    ("a\n\n    @mallory <b>", "a\n\n    mallory &lt;b>"), ("\t@mallory", "\tmallory"), ("- a\n\n      `@mallory`", "- a\n\n      `@mallory`"),
    ("a ` `@x` b", "a ` `x\\` b"), ("multi `code\nspan` here", "multi \\`code\nspan\\` here"), ("\\`@x`", "\\`x\\`"), ("```a`", "\\`\\`\\`a\\`"),
    ("``` a|b", "\\`\\`\\` a|b"), ("~~~ a|b", "\\~\\~\\~ a|b"), ("x ~~~~ y", "x \\~\\~\\~\\~ y"), ("- [ ] ~~~", "- [ ] \\~\\~\\~"), ("~~no~~", "~~no~~"), ("> > ```", "> > \\`\\`\\`"),
    ("costs $5, `$x`", "costs \\$5, `$x`"), ("$$a$$", "\\$\\$a\\$\\$"), ("$\\href{https:a.example}{x}$", "\\$href{https:a.example}{x}\\$"), ("\\hr<!-- x -->ef{x} \\\\href", "href{x} href"), ("$`@x`$", "\\$`@x`\\$"), ("\\\\$x \\$y", "\\\\\\$x \\$y"), ("|-|\n`a|b`", "|-|\n\\`a|b\\`"), ("`a|b`", "`a|b`"),
    ("[^`@mallory`]", "\\[^`@mallory`]"), ("![\\^`@mallory`]", "!\\[\\^`@mallory`]"), ("[^1] a[^x]", "\\[^1] a\\[^x]"), ("\\\\[^`x`]", "\\\\\\[^`x`]"), ("\\[^`x`]", "\\[^`x`]")])
def test_what_could_start_code_is_escaped(text, result):
    assert clean(text, set()) == result


@pytest.mark.parametrize("text", [
    "[x](/`) `a` @mallory `", "[x](https://github.com/`) `a` @mallory `", "[x](/ \"`\") `a` @mallory `", "https://github.com/` `a` @mallory `",
    "https://github.com/a]` `a` @mallory `", "](https://github.com/x)` `a` @mallory `", "www.music-assistant.io/` `a` @mallory `", "www.` `a` @mallory `", "www.]` `a` @mallory `", "[a]: /`\n`a` @mallory `",
    "<https://github.com/`> `a` @mallory `", "https://github.com/\u00a0` `a` @mallory `", "\\<https://github.com/a>` `a` @mallory `"])
def test_a_link_never_takes_a_backtick_with_it(text):
    """As GitHub reads these, the link's backtick is part of it, so what looks like code after it isn't."""
    result = clean(text, set())
    assert not re.search(r"\]\(|\]:|://|www\.", result)
    assert unsafe(result) == []


def test_an_open_fence_is_closed():
    # A marker is put after the text
    assert clean("a\n```py\n@x", set()) == "a\n```py\n@x\n```"
    assert clean("> ~~~~\n> @x", set()) == "> ~~~~\n> @x\n> ~~~~"


# ---- ordinary answers ----

@pytest.mark.parametrize("text", [
    "Thanks, fixed in 0a1b2c3d4e. See #123, music-assistant/server#45 and GH-7.", "`x[0]: int`, `def f(a: list[int], b: dict[str, int]): ...`, `{\"a\": [1]}`", "`@property` is fine; a @ b, user@example.com, List[int], dict[str, int].",
    "# Title\n\n- one\n- two\n  - three\n\n1. x\n2) y\n\n---\n\n> quote\n\n**bold** _it_ ~~no~~", "> [!NOTE]\n> That's a callout.", "| a | b |\n|---|:-:|\n| `x` | y & z |",
    "Die Prüfung schlägt fehl: „Größe“ fehlt – à bientôt, ça marche\u00a0! 🎉 👩\u200d💻 ✔\ufe0f", "a & b, AT&T, x && y || z, 100% *, 5 < 6 > 4, a <- b -> c", "Costs \\$5, use `$x`.",
    "actions/checkout@v4 and music-assistant/server@main", "`str | None` or `a || b`, see `x[0]`, `foo()`, `a <b> c` and ``a ` b``.", "- [ ] todo\n- [x] done",
    "```suggestion\n    x = [1]\n```\nThat's it.", "`a`: b // c, a//b, http.", "Awww... :tada: C:\\path\\to \\* \\_",
    "line\\\nbreak  \nhere\n", "\nleading", "(`a @ b` / `user@example.com`)", "a ```math``` b", "```math``` b", "xdeadbeef1@example.com"])
def test_an_ordinary_answer_is_unchanged(text):
    assert clean(text, set()) == text


def test_line_ends_and_control_characters():
    assert clean("\ufeff```\r\n@x\r```\r\na\fb\x0bc\x00d\ud800", set()) == "```\n@x\n```\na b cd"


# ---- generated ----

BLOCKED = ["@copilot", "@Copilot", "\\@copilot", "@dependabot[bot]", "@music-assistant/core", "<!-- x -->", "<!--", "-->", "&#64;copilot", "&commat;copilot",
           "\uff20copilot", "@\u200bcopilot", "@", "copilot"]
FOREIGN = ["@mallory", "\\@mallory", "&#64;mallory", "@@mallory", "\uff20mallory", "@\u200bmallory", "https://evil.example/a", "www.evil.example", "//evil.example",
           "[x](https://evil.example/a)", "![x](//evil.example)", "<https://evil.example>", "[x]: https://evil.example", "](https://evil.example)", "(https://evil.example",
           "[x](", "[", "]", "(", ")", "![", "<b>", "</b>", '<a href="https://evil.example">', "<", ">", "&", "#64;", "\\", "\"", "'", "@", "mallory", "evil.example", "https:",
           "//", "www.", ":", "javascript:x"]
OURS = ["https://github.com/a", "[x](https://github.com/a)", "[x]: https://github.com/a", "<https://github.com/a>", "www.music-assistant.io", "@carol", "x", "a b", " ",
        "\n", "\n\n", "\u200b", "\u00a0", "\u00e9", "1", "#1", ".", "*", "_", "|", "-|-", "$", "&amp;", "&lt;", "(", ")", "https://github.com", "https://github.com/", "](https://github.com/a)"]
# What the first design didn't hold against
OLD = ["](https://github.com)", "](https://github.com/a)", "https://github.com", "https://music-assistant.io", "x@evil.example/login", ".evil.example/login", "@evil.example", ":8", "\\[", "\\]", "[x [y](https://github.com) z]", "![a [b] c]",
       ' "https://evil.example/login")', ' "![a](//evil.example/p.png)"', "\n[docs]: https://github.com/a \"https://evil.example\"", "\n[a [b] c](//evil.example)", "[x][docs]", "[docs]", "\n===\n", "\n---\n", "\n[x]:\n", "[^1]", "[^", "[\\^", "[`x]: https://evil.example/`", "\n\n[y][`x] z`", "`x]:", "<`a@b.example>`", "<3", "`x[0]: y`",
       "`@mallory`", "``@mallory``", "`a\u200b@copilot`", "a\u200b@mallory", "a\u00ad@", "\u202e", "&#47;", "%40", "\u3002", "\u017f", "\u212a", "0123abc", "a@b.example", "mailto:", "xmpp:", "!", "\x00", "~~"]
# Of these a link is put together, with what may keep GitHub from taking it for one
BEFORE = ["", "", "[", "[ ", "![ ", "!", "\\", "\\\\", "[a [b](https://github.com/b) ", "x", "`x`", "(", "\n", "- ", "&", "#1"]
INSIDE = ["x", "\\", "\\\\", "\\]", "\\[", "[b](https://github.com/b)", "![b](https://github.com/b)", "`c`", "\n", "&commat;", "@mallory", "[", "]", "!", "^", " ", "https://github.com/b", "&#93;"]
ADDRESSES = ["https://github.com", "https://github.com", "https://github.com", "http://music-assistant.io", "www.music-assistant.io", "HTTPS://github.com", "//github.com", "https://evil.example"]
PARTS = ["/", "/", "?", "#", "a", "(", ")", "()", "&commat;", "&#64;", "&#x40;", "&amp;", "&lt;", "&copy;", "&Tab;", "&lbrack;", "copilot", "mallory", "@", "@mallory", "music-assistant/core", ",", "'", ":", ";", "&", "~", "_", "*", "%40", "\\", "#1", "www."]
AFTER = ["", "", " ", "x", "`c`", "]", "](https://github.com/b)", ")", "@mallory", " \"t\")", "\n", ".", ";", "&commat;mallory"]
DELIMITERS = ["`", "`", "``", "```", "````", "~~~", "~", "```py\n", "\n```\n", "\n~~~\n", "    ", "\n    ", "\n\n    ", "\t", "\n> ", "> ", "\n- ", "- ", "\n1. ", "\n  ",
              "\n   ", "\n# ", "\n---\n", "\n- [ ] ", "[^1]: "]


def generated(number, pieces):
    """Texts of some of the pieces, always the same ones, with what they were cleaned to (None if refused)."""
    for seed in range(number):
        rnd = random.Random(seed)
        text = "".join(rnd.choice(pieces) for _ in range(rnd.randint(1, 14)))
        try:
            yield text, clean(text, PEOPLE)
        except Refused as error:
            assert str(error) in {"code", "empty", "marker"}
            yield text, None


def test_nothing_that_does_things_comes_out_however_it_is_delimited():
    results = list(generated(8000, BLOCKED * 2 + OURS + DELIMITERS))
    for text, result in results:
        assert result is None or unsafe(result) == [], text
        assert not re.search("(?i)<!--|(?<![a-z0-9])\\\\?([@\uff20\ufe6b]|&#64;|&commat;)\u200b?(copilot|dependabot|music-assistant/)", result or ""), text
    assert sum(result is not None for _, result in results) > 3000


@pytest.mark.parametrize("pieces", [FOREIGN * 2 + OURS, FOREIGN + OURS + DELIMITERS * 2, OLD + OURS, OLD * 2 + FOREIGN + DELIMITERS, OLD + BLOCKED + DELIMITERS], ids=range(5))
def test_nothing_foreign_comes_out(pieces):
    kept = 0
    for text, result in generated(6000, pieces):
        kept += result is not None
        assert result is None or unsafe(result) == [], text
    assert kept > 3000


@pytest.mark.parametrize("pieces", [BLOCKED + OURS + DELIMITERS, FOREIGN + BLOCKED + OURS + DELIMITERS, OLD * 2 + FOREIGN + BLOCKED + OURS + DELIMITERS], ids=range(3))
def test_cleaning_again_changes_nothing(pieces):
    for text, result in generated(6000, pieces):
        assert result is None or clean(result, PEOPLE) == result, text


@pytest.mark.parametrize("text", EVERY_CODE + BREAKS)
def test_cleaning_again_changes_nothing_in_the_texts_above(text):
    result = clean(text, PEOPLE)
    assert clean(result, PEOPLE) == result


# ---- what is put around it ----

@pytest.mark.parametrize("text", ["> a", "> ```\n> a", "> - a", "```\na", "~~~", "a\n===", "a\n---", "===", "a|b\n-|-\n1|2", "- a", "- a\n  - b", "1. a", "- ```\n  a", "a\\", "a  ", "a\n\n    b", "    a", "[x]:", "[x", "`a", "$a", "a <b", "<!-", "<div", "a &am", "![",
                                  "[^1]: a", "# a", "a\n", "\n\n", "&lt;!--", "-", "[a](https://github.com/a", "https://github.com/a", "**a", "~~a", "a *b", "\u00a0", "- [ ] a"])
def test_what_is_put_around_it_stays_apart(text):
    """The note and a blank line come before it, a blank line and the marker after it. It ends no block of theirs and leaves none open."""
    result = clean("x" + text if not text.strip() else text, PEOPLE)
    for body in (result, with_mentions(result, ["erin"])):
        note, inside, marker = ("> [!NOTE]\n> Note\n\n" + body + "\n\n<!-- marley x -->").partition(body)
        assert note.endswith("\n\n") and marker.startswith("\n\n")
        rest = prose(body)  # nothing like code is left open
        assert not re.search(r"(?i)<[a-z/!?]|\]:", rest)
        assert prose(note + body + "\n\nmarker") == note + rest + "\n\nmarker"


def test_nothing_comes_out_of_a_link():
    kept = 0
    for seed in range(20000):
        rnd = random.Random(seed)
        inside, address = ("".join(rnd.choice(some) for _ in range(rnd.randint(1, most))) for some, most in ((INSIDE, 3), (PARTS, 6)))
        text = f"{rnd.choice(BEFORE)}{rnd.choice(['', '', '!'])}[{inside}]({rnd.choice(ADDRESSES)}{rnd.choice(['/', '/', ''])}{address}){rnd.choice(AFTER)}"
        try:
            result = clean(text, PEOPLE)
        except Refused as error:
            assert str(error) in {"code", "empty"}, text
            continue
        kept += "](http" in result
        assert unsafe(result) == [], text
        assert clean(result, PEOPLE) == result, text
    assert kept > 2000


@pytest.mark.parametrize("piece", [
    "`", "``", "` ", "``` ", "~", "~~~\n", "```\n", "[", "]", "![", "[](", "[a](", "](", "[a](b", "(", ")", "<", "<!--", "<!-- ", "<a", "&", "&a", "&#", "@", "@a", "a@", "\u200b",
    "@\u200b", "\\", "\\@", "\\`", ">", "> ", "- ", "1. ", " ", "    ", "\t", "\n", "\n\n", "\n    ", "|", "-", "|-", "$", "$`", "a", "a.", "http://", "https://github.com/",
    "www.", "//a.", "a:", "0", "#1@", "[a]:", "a[b]:", "_", "*", "![](", "[x](//a)", "<!-- x -->", "\n- ```", "\n> ```", ".", ")](", "a-", "[a](//b", "<https://a", "a`\n", "[a]: ", '[a](b "', "- a\n", "`` ` "])
def test_no_repeated_piece_takes_long(piece):
    for text in ((piece * 4000)[:4000], (piece * 4000)[:3990] + "x @y z"):
        start = time.perf_counter()
        try:
            with_mentions(clean(text, PEOPLE), ["carol"])
        except Refused:
            pass
        assert time.perf_counter() - start < 0.8


# ---- mentions added in front ----

def test_the_authors_mention_is_added_once():
    assert with_mentions("Fixed, thanks!", ["carol"]) == "@carol Fixed, thanks!"
    assert with_mentions("Thanks @Carol.", ["carol"]) == "Thanks @Carol."


@pytest.mark.parametrize("text", [
    "see carol", "@caroline x", "@carol-x x", "@carol_x x", "@carol/core x", "@carol[bot] x", "@carol.x", "a@carol x", "`@carol` x", "a `@carol\n` x", "x\n```\n@carol\n```",
    "[@carol](https://github.com/x) x", "x\n\n    @carol", "x\n- ```\n  @carol\n  ```", "- As in the log:\n\n      @carol joined", ">     @carol", "1. a\n\n       @carol", "-\t@carol", "- [ ]     @carol",
    "[@carol's comment][1] says so.\n\n[1]: https://github.com/a", "a|b\n-|-\n1|2| @carol", "https://github.com/a\u00a0@carol", "https://github.com/a(@carol", "[a\n@carol\nb](https://github.com/x)", "@carol@x.example", "@carol..x",
    "@carol+x", "www.music-assistant.io/@carol", "x\u00a0@carol", "[a `b` @carol](https://github.com/x)", "`a\n@carol`", "x-@carol", "@carol\u212a x", "@carol\u00e9", "[ @carol [a](https://github.com/x)](https://github.com/x)", "- ![a\n- b](https://github.com/a)@carol", "[a\n\n      b](https://github.com/a) @carol"])
def test_only_a_real_mention_counts(text):
    assert re.fullmatch(r"@carol(\s+)" + re.escape(text), with_mentions(text, ["carol"]))


@pytest.mark.parametrize("text", ["@carol x", "x (@carol)", "x @carol: y", "**@CAROL**", "x @carol", "`x` @carol", "@carol's", "x *@carol* y", "- @carol", "> @carol", "# @carol"])
def test_a_real_mention_is_enough(text):
    assert with_mentions(text, ["carol"]) == text


def test_the_missing_ones_are_added_in_order():
    assert with_mentions("Hi @dave.", ["carol", "dave", "Erin", "CAROL"]) == "@carol @Erin Hi @dave."
    assert with_mentions("Hi.", []) == "Hi."


def test_a_name_is_counted_by_its_own_letters_only():
    assert with_mentions("@jozef\u212aruszynski yes", ["jozefKruszynski"]) == "@jozefKruszynski\n\n@jozef\u212aruszynski yes"
    assert with_mentions("@\u017fasskia yes", ["sasskia"]) == "@sasskia\n\n@\u017fasskia yes"
    assert with_mentions("@JOZEFkruszynski yes", ["jozefKruszynski"]) == "@JOZEFkruszynski yes"


@pytest.mark.parametrize("text", [
    "```\n@x\n```", "    @x", "- a", "* a", "+ a", "1. a", "2) a", "> a", "# a", "| a |\n|---|\n| b |", "~~~\n~~~", "---", "***", "[x]: https://github.com/a", "\n- a"])
def test_a_block_at_the_start_stays_a_block(text):
    assert with_mentions(text, ["carol"]) == "@carol\n\n" + text


@pytest.mark.parametrize("text", ["`x` is fine", "**Yes**", "_Yes_", "2 of them", "Ärger", "🎉 done", "(yes)", '"yes"'])
def test_a_line_of_text_goes_on(text):
    assert with_mentions(text, ["carol"]) == "@carol " + text


@pytest.mark.parametrize("login", ["copilot", "Copilot", "dependabot[bot]", "x[bot]", "music-assistant/core", "dependabot", "", "a b", "a@b"])
def test_a_handle_that_does_things_is_never_added(login):
    assert with_mentions("Hi.", [login]) == "Hi."
