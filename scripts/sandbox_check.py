#!/usr/bin/env python3
"""Search files for tokens: what a model will read, before there is one, and what the step that had one left. Prints fixed
words and numbers only, and nothing out of a file or its name.

Usage: sandbox_check.py remove <folder>       delete the files of <folder>/repo and <folder>/frontend that hold a token
       sandbox_check.py search <folder>...    is there a token anywhere in these folders; only OPTIONAL's may be missing
       sandbox_check.py deep-after            as root, after the wipe: is there one in Docker's and containerd's folders
"""

import base64
import contextlib
import mmap
import os
import re
import secrets
import stat
import sys
from pathlib import Path

sys.dont_write_bytecode = True
DEEP = ("/var/lib/containerd", "/run/containerd", "/var/lib/docker", "/run/docker")
# Where a search may find no folder: the wipe or the runner may have removed it
OPTIONAL = ("/tmp", "/var/lib/docker/containers")
MAX_REMOVED = 3
# The folders of code a box may have, the only ones where a file with a token is removed rather than refused
CODE = ("repo", "frontend")


class RemovalRefused(Exception):
    """The folder isn't fit for a model to read. Says why in a fixed word."""


def token_kinds():
    """Every token's shape, and a fine-grained PAT's when it's encoded: name -> (a text it can't be without, pattern)."""
    head = b"github_pat_"
    kinds = {
        "pat": ([head], rb"github_pat_[A-Za-z0-9_]{36,}"),
        "other": ([b"gh%c_" % letter for letter in range(97, 123)],
                  rb"(?<![A-Za-z0-9_.-])gh[a-z]_(?!a{36}(?![A-Za-z0-9_.-]))[A-Za-z0-9_.-]{30,}"),
        "copilot": ([b"tid="], rb"tid=[A-Za-z0-9_-]{8,};(?:[a-z0-9_]{1,20}=[^;\s]{0,200};){0,20}exp=[0-9]{9,}"),
        "jwt": ([b"eyJ"], rb"eyJ[A-Za-z0-9_-]{10,2000}\.eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}"),
        "hex": ([head.hex().encode(), head.hex().upper().encode()], rb"(?i:" + head.hex().encode() + rb")[0-9a-fA-F]{72,}"),
        "reversed": ([head[::-1]], rb"[A-Za-z0-9_]{36}" + head[::-1]),
    }
    for shift in range(3):
        code = base64.b64encode(b"\0" * shift + head)[(0, 2, 3)[shift]:(shift + len(head)) * 8 // 6]
        kinds[f"base64{shift}"] = ([code], re.escape(code) + rb"[A-Za-z0-9+/=_-]{46,}")
    return {name: (needles, re.compile(pattern)) for name, (needles, pattern) in kinds.items()}


TOKENS = token_kinds()


def token_samples():
    """One made-up token of every kind."""
    token = b"github_pat_" + secrets.token_hex(30).encode()
    part = secrets.token_hex(20).encode()
    return {"pat": token, "other": b"gho_" + part, "copilot": b"tid=" + part + b";sku=x;exp=1900000000",
            "jwt": b"eyJ" + part + b".eyJ" + part + b"." + part, "hex": token.hex().encode(), "reversed": token[::-1],
            **{f"base64{n}": base64.b64encode(b"x" * n + token) for n in range(3)}}


def token_shapes(data):
    """The kinds of token in some bytes (or a mapped file)."""
    return {name for name, (needles, pattern) in TOKENS.items() if any(data.find(needle) >= 0 for needle in needles) and pattern.search(data)}


def remove_token_shaped(root):
    """Delete the files below root's CODE folders that hold a token, and return them. Raises RemovalRefused, with nothing deleted,
    when anything there is neither a plain file nor a folder (a link, also for root itself) or is git's folder in one of CODE, a
    file can't be read, one outside them holds a token, or more than three do."""
    root, hits = Path(root), []
    check_plain(root)
    for path, kinds in walk(root):
        if kinds is None:
            raise RemovalRefused("unreadable")
        if kinds:
            hits.append(Path(path))
    if len(hits) > MAX_REMOVED or any(path.relative_to(root).parts[0] not in CODE for path in hits):
        raise RemovalRefused("token-shapes")
    for path in hits:
        path.unlink()
    return hits


def search(paths):
    """The kinds of token in these folders, and "broken" if something couldn't be read. A folder that isn't there is broken,
    unless it's one of OPTIONAL."""
    found = set()
    for folder in paths:
        if str(folder) in OPTIONAL and is_missing(folder):
            continue
        for _, kinds in walk(folder):
            found |= {"broken"} if kinds is None else kinds
    return found


def deep_after(folders=DEEP):
    """The same for Docker's folders after the wipe, where one may be gone. A planted file must be found in each, or it's
    "broken": the search proves nothing."""
    found = set()
    for folder in folders:
        if is_missing(folder):
            continue
        plant_file = os.path.join(folder, ".deep-" + secrets.token_hex(8))
        samples, planted = token_samples(), set()
        try:
            Path(plant_file).write_bytes(b"\n".join(samples.values()))
            for path, kinds in walk(folder):
                if path == plant_file:
                    planted = kinds or set()
                else:
                    found |= {"broken"} if kinds is None else kinds
        except OSError:
            found.add("broken")
        finally:
            with contextlib.suppress(OSError):
                os.unlink(plant_file)
        if planted != set(samples):
            found.add("broken")
    return found


def is_missing(folder):
    """Whether it surely isn't there. One that can't be looked at isn't missing."""
    try:
        os.lstat(folder)
    except FileNotFoundError:
        return True
    except OSError:
        pass
    return False


def check_plain(root):
    """Raises RemovalRefused if root, or anything below it, is neither a plain file nor a folder, or for git's folder in CODE's."""
    try:
        paths = [os.path.join(top, name) for top, folders, files in os.walk(root) for name in folders + files]
        if os.path.islink(root) or any(os.path.join(root, code, ".git") in paths for code in CODE) or not all(stat.S_ISREG(mode) or stat.S_ISDIR(mode) for mode in (os.lstat(path).st_mode for path in paths)):
            raise RemovalRefused("not-plain")
    except OSError:
        raise RemovalRefused("unreadable") from None


def scan(path):
    """The kinds of token in one file of any size, or None if it can't be read. Links and what isn't a file hold nothing."""
    try:
        if not stat.S_ISREG(os.lstat(path).st_mode):
            return set()
        handle = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    except FileNotFoundError:
        return set()
    except OSError:
        return None
    try:
        if os.fstat(handle).st_size == 0:
            return set()
        with mmap.mmap(handle, 0, access=mmap.ACCESS_READ) as data:
            return token_shapes(data)
    except (OSError, ValueError):
        return None
    finally:
        os.close(handle)


def walk(folder):
    """(path, kinds) for every file, with kinds None for what couldn't be read, a missing or unreadable folder included."""
    broken = []
    if os.path.islink(folder):
        yield str(folder), None
        return
    for top, _, names in os.walk(folder, onerror=lambda error: None if isinstance(error, FileNotFoundError) and error.filename != str(folder) else broken.append(error)):
        for name in names:
            path = os.path.join(top, name)
            yield path, scan(path)
    if broken:
        yield str(folder), None


def report(what, found):
    """Print what a search found. Returns the exit code."""
    kinds = sorted(found - {"broken"})
    words = [f"found ({','.join(kinds)})"] * bool(kinds) + ["broken"] * ("broken" in found)
    print(f"{what}: {', '.join(words) or 'not found'}")
    return 1 if found else 0


def main(args):
    mode, rest = args[0] if args else "", args[1:]
    try:
        if mode == "remove" and len(rest) == 1:
            print(f"token-shaped files removed: {len(remove_token_shaped(rest[0]))}")
            return 0
        if mode == "search" and rest:
            return report("token-shape", search(rest))
        if mode == "deep-after" and not rest:
            return report("deep-after", deep_after())
    except RemovalRefused as error:
        print(f"token-shaped files: refused ({error})")
        return 1
    except Exception:
        # A traceback would show names of files
        print(f"{mode}: broken")
        return 1
    print("usage: sandbox_check.py remove <folder> | search <folder>... | deep-after", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
