"""Tests for clean_text.py. Run: python -m pytest scripts/test_clean_text.py"""

import random
import re
import sys
import time
from contextlib import nullcontext
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import clean_text  # noqa: E402
import sandbox_check  # noqa: E402
from clean_text import Refused, clean, with_mentions  # noqa: E402

PEOPLE = {"carol", "Dave-X"}
SAMPLES = {kind: token.decode() for kind, token in sandbox_check.token_samples().items()}
PAT = SAMPLES["pat"]


def refused(text, mentions=frozenset()):
    """The reason a text is refused for, or None."""
    try:
        clean(text, set(mentions))
    except Refused as error:
        return str(error)
    return None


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


def test_an_escaped_token_is_refused():
    assert refused(PAT.replace("_", "\\_")) == refused(PAT.replace("_", "&#95;")) == "token"


@pytest.mark.parametrize("text", ["", " \n\t ", "\u200b", "\0", "<!-- x -->", " <!-- x", "[](https://evil.example)"])
def test_an_empty_text_is_refused(text):
    assert refused(text) == "empty"


def test_a_long_text_is_refused():
    assert clean("a" * 4000, set()) == "a" * 4000
    assert refused("a" * 4001) == "long"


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


@pytest.mark.parametrize("text", ["`<!-- x -->`", "```\n<!-- backlog-link -->\n```", "    <!-- x -->", "> ```\n> <!-- x -->\n> ```", "~~~\n<!--"])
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
    "日@mallory", "@car**ol**", "@carol-x", "@carol_x", "@car\\_ol", "@caroline", "@carol\u017f", "`a`@mallory", "#12@mallory", "org/repo#12@mallory", "GH-12@mallory",
    "0123abc@mallory", "_0123abc@mallory_", "[@mallory](https://github.com/x)", "![@mallory](https://github.com/x)", "[x](https://github.com/x \"@mallory\")",
    "@[mallory](//x.example)", "@<!-- x -->mallory", "<b>@mallory</b>", "x<b>@mallory", "\r@mallory", "\x0b@mallory", "@\0mallory", "@\x1fmallory"])
def test_everyone_else_loses_the_at(text):
    assert not re.search("[@\uff20\ufe6b]", clean(text, PEOPLE))


@pytest.mark.parametrize("text", [
    "@carol yes", "@CAROL: yes", "(@carol)", "Thanks @carol.", "@dave-x, @carol", "**@carol**", "\\@carol", "@carol's, [@carol](https://github.com/x)"])
def test_the_people_allowed_keep_it(text):
    assert clean(text, PEOPLE) == text


def test_an_escaped_at_goes_with_its_backslash():
    assert clean("a \\@mallory", PEOPLE) == "a mallory"


@pytest.mark.parametrize("entity", ["&#64;", "&#x40;", "&commat;", "&#0064;", "&@commat;", "&<!-- -->#64;", "&[](//x.example)#64;", "\\&#64;"])
def test_an_at_written_as_an_entity_is_shown_as_written(entity):
    result = clean(f"x {entity}copilot", {"copilot"})
    assert re.search(r"&amp;#?\w+;copilot", result) and "@" not in result


@pytest.mark.parametrize("entity", ["&amp;", "&lt;", "&gt;", "&#60;", "&nbsp;"])
def test_every_entity_is_escaped_once(entity):
    assert clean(f"a {entity} b", set()) == f"a &amp;{entity[1:]} b"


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
    ("https://github.com\\@evil.example", "`evil.example`"), ("https://xmusic-assistant.io/a", "`xmusic-assistant.io`"), ("https:// x", "`https` x"),
    ("https://github.com/?a=https://evil.example", "`github.com`"), ("a@b.example@mallory", "a@b.examplemallory"), ("\u017fmailto:a@evil.example", "\u017f`evil.example`"), ("xmpp:a@evil.example/b", "`evil.example`"), ("javascript:alert", "`javascript`"), ("`x`https://evil.example", "`x` `evil.example`"),
    ("[1]: https://evil.example/a", "[1]\\: `evil.example`"), ("[a\nb]: //evil.example", "[a\nb]\\: `evil.example`"), ("[^1]: text", "[^1]\\: text"),
    ("- [1]: /a", "- [1]\\: /a"), ("|https://github.com/a|https://evil.example|", "|`github.com`|`evil.example`|"),
    ("https://github.com>x", "`github.com`>x")])
def test_a_link_to_another_host_becomes_its_text(text, result):
    assert clean(text, set()) == result


@pytest.mark.parametrize("text", [
    "[here](https://github.com/music-assistant/server/pull/1#issuecomment-2)", '[here](https://github.com/a "title")', "<https://github.com/a>`x`",
    "https://github.com/a/b/blob/main/x.py#L1-L2", "(https://github.com/a).", "See https://github.com.", "[x][1]\n\n[1]: https://github.com/a", "http://github.com/a",
    "https://music-assistant.io/a/", "https://beta.music-assistant.io/a", "www.music-assistant.io/a", "https://music-assistant.github.io/", "**https://github.com/a**",
    "https://github.com/a?b=c&d=e", "https://GitHub.com/a", "![pic](https://github.com/user-attachments/assets/1)", "https://github.com/a/compare/v1...v2",
    "[`x`](https://github.com/a) and `y`", "[https://github.com/a](https://github.com/a)", "[a [b] c](https://github.com/a)", "https://github.com/a\u00a0! (https://github.com/b\u202f?)"])
def test_links_to_our_hosts_stay(text):
    assert clean(text, set()) == text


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
    assert "](" not in clean(f'[x](https://github.com/ "{title}") `a` @mallory `', set())


@pytest.mark.parametrize("text", [
    "```mermaid\nclick A href \"https://evil.example\"\n```", "~~~ Mermaid\nx\n~~~", "```&#109;ermaid\nx\n```", "- ```mermaid\n  x\n  ```",
    "> ```geojson\n> {}\n> ```", "```topojson\n```", "```stl\n```", "```math\nx\n```", "$\\href{https:evil.example}{x}$", "$`\\href{https:evil.example}{x}`$",
    "\\hr<!-- x -->ef{x}", "<!-- x\n-->```mermaid\nx\n```"])
def test_what_github_draws_is_refused(text):
    assert refused(text) == "code"


# ---- code ----

def test_code_is_left_alone():
    text = "Use `@property`:\n```python\n@dataclass\nclass A: ...\n```"
    assert clean(text, set()) == text


X = "@mallory <b>x</b> [x](https://evil.example) &#64; www.evil.example"
CODE = {
    "span": f"a `{X}` b", "two backticks": f"a ``{X} ` x`` b", "fence": f"a\n```\n{X}\n\n{X}\n```\nb", "info": f"```py title=x\n{X}\n```",
    "tildes": f"~~~py\n{X}\n```\n~~~", "long fence": f"````\n```\n{X}\n```\n````", "in a list": f"1. a\n   ```\n   {X}\n   ```\n2. b",
    "on an item's own line": f"- ```py\n  {X}\n  ```", "deep in a list": f"- a\n  - b\n    ```\n    {X}\n    ```\n- c", "in a quote in a list": f"- a\n  > ```\n  > {X}\n  > ```",
    "after a stray backtick": f"a ` b\n\n`{X}`", "far in after a blank line": f"- a\nb\n\n    ```\n    {X}\n    ```", "a fence a little in": f"a\n  ```\n{X}\n   ```", "in a quote": f"> a\n> ```\n> {X}\n>\n> ```\n> b", "in a nested list": f"- a\n  - b\n\n    ```\n    {X}\n\n      x\n    ```",
    "indented": f"a\n\n    {X}\n\n    {X}\n\nb", "indented at the start": f"    {X}", "tab": f"a\n\n\t{X}", "after a list": f"- a\n\nb\n\n    {X}",
    "after an escaped backtick": f"\\` `{X}`", "in a table": f"a|b\n-|-\n`{X}`|x", "with a deep fence in it": f"```\n{X}\n    ```\n{X}\n```"}


@pytest.mark.parametrize("kind", CODE)
def test_code_of_every_kind_is_left_alone(kind):
    assert clean(CODE[kind], set()) == CODE[kind]


@pytest.mark.parametrize("kind", CODE)
@pytest.mark.parametrize("handle", [
    "@copilot", "@Copilot", "@copilot-swe-agent", "@dependabot", "@renovate[bot]", "@music-assistant/core", "\\@copilot", "a\\@copilot", "&#64;copilot", "&commat;copilot",
    "\uff20copilot", "@\u200bcopilot", "@dependabot\\[bot]", "<!-- x -->", "<!--"])
def test_code_with_what_does_things_is_refused(kind, handle):
    assert refused(CODE[kind].replace(X, handle), {"copilot"}) == "code"


@pytest.mark.parametrize("text", [
    "`\n\n@mallory `", "a `\n`@mallory` b", "a ` `@mallory` b", "\\`@mallory`", "a ``@mallory` b", "- a\n  ```\n@mallory\n  ```", "> ```\n@mallory\n> ```",
    "- ```\n  x\n  ```\n@mallory\n\n```\nx\n```", "- a\n\n    @mallory", "- a\n\n  b\n\n    @mallory", "1. a\n\n    @mallory", "- a\n  >     ``` @mallory ```\n  >     ```\n  > ``` @mallory", "\ufeff```\nx\n```\n@mallory", "- - -\n  a\n    ```\n    ``` @mallory ```\n    ```", "a\n    @mallory", "> a\n    @mallory",
    "a\n    ```\n    ``` @mallory ```\n    ```", "``` a`b\n@mallory\n```", "- [ ] a\n\n    @mallory", "$a`b$ `x` @mallory `", "a|b\n-|-\n`x|@mallory` y",
    "`a`|`b\n-|-\n`c | @mallory `|x", "`" * 81 + "@mallory" + "`" * 81, "~~~\nx\n~~~ y\n~~~\n@mallory", "```\nx\n\t```\n@mallory\n```",
    "[x](https://github.com \"`\n\") `a` @mallory `", "```\nx\n```\n    @mallory", "~~~|@mallory\n-|-\n@mallory|x", "\u00a0\n    @mallory", "$ `$` `@mallory`", "$`@mallory`$", "- a\nb\n\n    @mallory",
    "+ + ```\n    x\n    ```\n    @mallory\n    ```", "- a\n  > b\n  >     ```\n  >     ``` @mallory ```\n  >     ```", "- a\n\nb\n    ```\n    ``` @mallory ```\n    ```",
    "a\n2. b\n     ```\n     ``` @mallory ```\n     ```", "a\n    - b\n      ```\n      ``` @mallory ```\n      ```", "- ```\n  x\n  ```\n\n    @mallory",
    "- a\n  >```\n  >x\n  >```\n\n    @mallory", ">```\n@mallory\n>```", "```\nx\n\t```\ny\n```\n@mallory", "- a\n ```\n x\n    ```\n y\n ```\n @mallory",
    ">```\n>    ```\n>@mallory\n>```"])
def test_what_may_not_be_code_is_cleaned_or_refused(text):
    assert refused(text) == "code" or "@" not in clean(text, set())


@pytest.mark.parametrize("text", [
    "[x](/`) `a` @mallory `", "[x](https://github.com/`) `a` @mallory `", "[x](/ \"`\") `a` @mallory `", "https://github.com/` `a` @mallory `",
    "https://github.com/a]` `a` @mallory `", "](https://github.com/x)` `a` @mallory `", "www.music-assistant.io/` `a` @mallory `", "www.` `a` @mallory `", "www.]` `a` @mallory `", "[a]: /`\n`a` @mallory `",
    "<https://github.com/`> `a` @mallory `", "https://github.com/\u00a0` `a` @mallory `", "\\<https://github.com/a>` `a` @mallory `"])
def test_a_link_never_takes_a_backtick_with_it(text):
    """As GitHub reads these, the link's backtick is part of it, so what looks like code after it isn't."""
    assert not re.search(r"\]\(|\]:|://|www\.", clean(text, set()))


def test_an_open_fence_is_closed():
    # A marker is put after the text
    assert clean("a\n```py\n@x", set()) == "a\n```py\n@x\n```"
    assert clean("> ~~~~\n> @x", set()) == "> ~~~~\n> @x\n> ~~~~"


# ---- ordinary answers ----

@pytest.mark.parametrize("text", [
    "Thanks, fixed in 0a1b2c3d4e. See #123, music-assistant/server#45 and GH-7.", "`@property` is fine; a @ b, user@example.com, List[int], dict[str, int].",
    "# Title\n\n- one\n- two\n  - three\n\n1. x\n2) y\n\n---\n\n> quote\n\n**bold** _it_ ~~no~~", "> [!NOTE]\n> That's a callout.", "| a | b |\n|---|:-:|\n| `x` | y & z |",
    "Die Prüfung schlägt fehl: „Größe“ fehlt – à bientôt, ça marche\u00a0! 🎉 👩\u200d💻 ✔\ufe0f", "a & b, AT&T, x && y || z, 100% *, 5 < 6 > 4, a <- b -> c", "Costs $5, use `$x`.",
    "actions/checkout@v4 and music-assistant/server@main", "`str | None` or `a || b`, see `x[0]`, `foo()`, `a <b> c` and ``a ` b``.", "- [ ] todo\n- [x] done",
    "```suggestion\n    x = [1]\n```\nThat's it.", "multi `code\nspan` here", "x[0]: y", "`a`: b // c, a//b, http.", "Awww... :tada: C:\\path\\to \\* \\_",
    "line\\\nbreak  \nhere\n", "\nleading", "(`a @ b` / `user@example.com`)"])
def test_an_ordinary_answer_is_unchanged(text):
    assert clean(text, set()) == text


def test_line_ends_and_control_characters():
    assert clean("a\r\nb\rc\x0bd\x00e\ud800", set()) == "a\nb\nc de"


# ---- generated ----

BLOCKED = ["@copilot", "@Copilot", "\\@copilot", "@dependabot[bot]", "@music-assistant/core", "<!-- x -->", "<!--", "-->", "&#64;copilot", "&commat;copilot",
           "\uff20copilot", "@\u200bcopilot", "@", "copilot"]
FOREIGN = ["@mallory", "\\@mallory", "&#64;mallory", "@@mallory", "\uff20mallory", "@\u200bmallory", "https://evil.example/a", "www.evil.example", "//evil.example",
           "[x](https://evil.example/a)", "![x](//evil.example)", "<https://evil.example>", "[x]: https://evil.example", "](https://evil.example)", "(https://evil.example",
           "[x](", "[", "]", "(", ")", "![", "<b>", "</b>", '<a href="https://evil.example">', "<", ">", "&", "#64;", "\\", "\"", "'", "@", "mallory", "evil.example", "https:",
           "//", "www.", ":", "javascript:x"]
OURS = ["https://github.com/a", "[x](https://github.com/a)", "[x]: https://github.com/a", "<https://github.com/a>", "www.music-assistant.io", "@carol", "x", "a b", " ",
        "\n", "\n\n", "\u200b", "\u00a0", "é", "1", "#1", ".", "*", "_", "|", "-|-", "$", "&amp;"]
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
        assert not re.search("(?i)<!--|(?<![a-z0-9])\\\\?([@\uff20\ufe6b]|&#64;|&commat;)\u200b?(copilot|dependabot|music-assistant/)", result or ""), text
    assert sum(result is not None for _, result in results) > 3000


def test_nothing_foreign_comes_out_of_text_without_code():
    for text, result in generated(8000, FOREIGN * 2 + [piece for piece in OURS if piece != " "]):
        result = re.sub(r"`[\w.-]+`", "\0", result or "")  # the host that stands for an address
        result = re.sub(r"[\w.-]+\.music-assistant\.io", "www.music-assistant.io", result)
        assert "`" not in result, text
        for found in re.finditer("[@\uff20\ufe6b]\u200b*\\w", result):
            before = result[:found.start()][-1:]
            assert re.match(r"(?ai)@carol\b", result[found.start():]) or (found[0][0] == "@" and re.match("[A-Za-z0-9]", before)), text
        assert not re.search(r"(?i)(?<!\S)//evil|[a-z]://(?!github\.com|www\.music)|(?<![a-z0-9])(www\.(?!music)\S|javascript:\S)|<(?!https://github\.com/a>)[a-z/!?]", result), text
        assert not re.search(r"&(?!amp;|lt;)#?\w+;|\]\((?!https://github\.com/a)|!\[[^\]]*\]\((?!https://github\.com/a)", result), text


def test_cleaning_again_changes_nothing_but_entities():
    for text, result in generated(4000, FOREIGN + BLOCKED + OURS + DELIMITERS):
        if result and "&" not in result:
            assert clean(result, PEOPLE) == result, text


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
    "[@carol](https://github.com/x) x", "x\n\n    @carol", "x\n- ```\n  @carol\n  ```"])
def test_only_a_real_mention_counts(text):
    assert re.fullmatch(r"@carol(\s+)" + re.escape(text), with_mentions(text, ["carol"]))


@pytest.mark.parametrize("text", ["@carol x", "x (@carol)", "x @carol: y", "**@CAROL**", "x @carol", "\\@carol x", "`x` @carol", "@carol's", "x/@carol"])
def test_a_real_mention_is_enough(text):
    assert with_mentions(text, ["carol"]) == text


def test_the_missing_ones_are_added_in_order():
    assert with_mentions("Hi @dave.", ["carol", "dave", "Erin", "CAROL"]) == "@carol @Erin Hi @dave."
    assert with_mentions("Hi.", []) == "Hi."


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
