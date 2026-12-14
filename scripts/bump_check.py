"""What the routine's rules for approving a dependency bump come to (TRIAGE.md, "Auto-approval: other repositories"). Titles, release notes and
lockfile hunks are third-party text: only read here, never followed."""

import re

import review_checks

OWNED_PREFIXES = ("music-assistant", "music_assistant")
OWNED = {"aiosonos", "aioslimproto"}
HOSTS = {"registry.npmjs.org", "registry.yarnpkg.com", "pypi.org", "files.pythonhosted.org"}
JS = {"npm", "yarn", "pnpm"}  # the lockfile kinds whose package names are compared exactly
LOCKFILES = {"package-lock.json", "yarn.lock", "uv.lock", "poetry.lock", "pnpm-lock.yaml"}
GREEN = {"success", "neutral", "skipped"}

LEADING = re.compile(r"^\W+")  # an emoji, its variation selector and spaces before the words
PREFIX = re.compile(r"^\s*\w+(\([^)]*\))?!?:\s*")
DEPENDABOT = re.compile(r"^bump\s+(?P<rest>.+?)(?:\s+in\s+/\S*)?$", re.I)
RENOVATE = re.compile(r"^update\s+(?:dependency\s+)?(?P<name>[^\s,]+)\s+to\s+(?P<new>v?\d\S*)$", re.I)
PART = re.compile(r"^(?P<name>[^\s,]+)(?:\s+from\s+(?P<old>v?\d\S*)\s+to\s+(?P<new>v?\d\S*))?$", re.I)
VERSION = re.compile(r"v?(\d+(?:\.\d+)*)", re.I)  # all of a version: a pre-release or local tag is unreadable
URL = re.compile(r"([\w+.-]+)://(?:[^/\s\"'@]*@)?([^/\s\"':]*)")  # its scheme and host, which is empty for a local file
LOCAL = "a local file"
ROOT, TRANSITIVE = "root", "transitive"
RELEASE = re.compile(r"https://github\.com/music-assistant/[\w-][\w.-]*/releases/download/[\w+-][\w.+-]*/[\w+-][\w.+-]*(?=[\s;\"',}]|$)")  # our own
VALUES = {  # kind: (what a package is fetched from, whether a value that isn't a URL is a problem too)
    "npm": [(re.compile(r'"resolved"\s*:\s*"([^"]*)"'), True)],
    "yarn": [(re.compile(r'^\s*resolved\s+"?([^"\s]*)'), True), (re.compile(r'^\s*resolution:\s*"?([^"\s]*)'), False)],
    "toml": [(re.compile(r'\b(?:url|registry|git|path|directory|editable|virtual)\s*=\s*["\']([^"\']*)["\']'), True)],
    "pnpm": [(re.compile(r"\b(?:tarball|repo|registry|directory):\s*([^\s,}]+)"), True)],
}
PNPM_KEY = re.compile(r"^\s+'?/?((?:@[^/\s']+/)?[^@\s']+)@v?([^:\s'(]+)[^:\s']*'?:(?: \{\})?$")  # a package's name and version
DECLARES = {  # kind: where a line names the package it belongs to
    "npm": [re.compile(r"^\s*\"node_modules/(?:.*node_modules/)?([^\"]+)\"\s*:\s*\{")],
    "toml": [re.compile(r"^name = \"([^\"]+)\""), re.compile(r"^\s*\{\s*name = \"([^\"]+)\".*\bspecifier = ")],  # a requires-dist entry
    "yarn": [re.compile(r"^\"?((?:@[^/\s\"]+/)?[^@\s\"]+)@.*:$")],
    "pnpm": [PNPM_KEY, re.compile(r"^\s+'?((?:@[^/\s']+/)?[^@\s':]+)'?:$")],  # an importer's entry
}
NOT_PACKAGES = {"version", "resolved", "integrity", "license", "name", "node", "npm", "url", "type", "cpu", "os", "main", "bin", "dependencies",
                "devDependencies", "optionalDependencies", "peerDependencies", "importers", "packages", "snapshots", "settings", "specifier",
                "resolution", "engines", "dependenciesMeta", "transitivePeerDependencies", "peerDependenciesMeta", "patchedDependencies", "overrides", ".", "catalogs"}
NPM_ROOT = re.compile(r"^\s*\"\"\s*:\s*\{")
NPM_ENTRY = re.compile(r"^\s*\"((?:@[^/\"]+/)?[^\"/]+)\"\s*:\s*\"[^\"]*\",?$")  # a dependencies map's entry, unless a field
OPTION = re.compile(r"(-[rceif]|--(?:requirement|constraint|editable|index-url|extra-index-url|find-links))(?![\w-])")
REQUIREMENT = re.compile(r"^([A-Za-z0-9][\w.-]*)")
MANIFESTS = {  # a manifest's changed line must be one of these: a dependency and a version, with no URL, path or other source
    "pyproject.toml": re.compile(r"^\s*\"([A-Za-z0-9][\w.-]*)(?:\[[^\]\"]*\])?\s*[^\"@:/]*\",?\s*$"),
    "package.json": re.compile(r"^\s*\"((?:@[^/\"]+/)?[^\"/]+)\"\s*:\s*\"[^\"/:]*\",?\s*$"),
}
PROVIDER_MANIFEST = re.compile(r"music_assistant/providers/[^/]+/manifest\.json")  # its "requirements" entries are written as pyproject's
QUOTED = re.compile(r'"([^"]*)"')
LIST = re.compile(r'^\s*(?:""|[\w.-]+)\s*[:=]\s*\[\s*""(?:\s*,\s*"")*\s*,?\s*\],?\s*$')  # a one-line list, once its strings are emptied
SPEC_VERSION = re.compile(r"(?<=[=<>~!,])\s*v?\d[\w.+!*-]*")
REQUIRED = re.compile(r"^\s*\{\s*name = \"([^\"]+)\"")  # an entry of requires-dist or requires-dev, with or without other keys
LOCKED = {  # kind: a version line of the package the line belongs to
    "npm": re.compile(r'^\s*"version"\s*:\s*"v?([^"]+)"'),
    "yarn": re.compile(r'^\s+version:?\s+"?v?([^"\s]+)"?$'),
    "toml": re.compile(r'^version = "v?([^"]+)"'),
    "requirements": re.compile(r"^[A-Za-z0-9][\w.-]*(?:\[[^\]]*\])?\s*==\s*v?([^\s;\\]+)"),
}
SPECIFIED = re.compile(r"^([A-Za-z0-9][\w.-]*)(?:\[[^\]]*\])?\s*(?:==|>=)\s*v?([^\s,;]+)")  # a pyproject requirement's version
RANGE = re.compile(r'^\s*"((?:@[^/"]+/)?[^"/]+)"\s*:\s*"[\^~>=\s]*v?([^"\s|]+)')  # a package.json range, without its operator
CI_UNREAD, CI_RED = "CI can't be read", "CI isn't green"
CI = (CI_UNREAD, CI_RED)


def norm(name):
    return re.sub(r"[-_.]+", "-", name.lower())


def ident(name, js):
    """A package name as it is compared: exactly in JavaScript, where -, _ and . name different packages, and PEP 503-normalised in Python."""
    return name if js else norm(name)


def bumped(title):
    """[(name, old or None, new or None)] a title says it bumps: dependabot's `Bump X from A to B` and `Bump X and Y`, renovate's `Update dependency X to vB`."""
    title = PREFIX.sub("", LEADING.sub("", title or "")).strip()
    if match := RENOVATE.match(title):
        return [(match["name"], None, match["new"])]
    if not (match := DEPENDABOT.match(title)):
        return []
    found = []
    for part in re.split(r"\s+and\s+|,\s*", match["rest"]):
        if not (one := PART.match(part.strip())):
            return []
        found.append((one["name"], one["old"], one["new"]))
    return found


def parse(version):
    match = VERSION.fullmatch((version or "").strip())
    return None if not match else [*(int(n) for n in match[1].split(".")), 0, 0][:3]


def change(old, new):
    """patch, minor or major; None when a version can't be read or the new one isn't higher."""
    before, after = parse(old), parse(new)
    if before is None or after is None or after <= before:
        return None
    return "major" if after[0] != before[0] else "minor" if after[1] != before[1] else "patch"


def is_lockfile(path):
    name = path.rsplit("/", 1)[-1]
    return name in LOCKFILES or bool(re.fullmatch(r"requirements.*\.txt", name))


def kind_of(path):
    name = path.rsplit("/", 1)[-1]
    return {"package-lock.json": "npm", "yarn.lock": "yarn", "pnpm-lock.yaml": "pnpm", "uv.lock": "toml", "poetry.lock": "toml"}.get(name, "requirements")


def declared(kind, content):
    for rx in DECLARES.get(kind, []):
        if (match := rx.search(content)) and match[1] not in NOT_PACKAGES:
            return ident(match[1], kind in JS)
    return None


def walk(kind, patch):
    """(sign, content, package, place) for each line of a lockfile's hunks, the unchanged ones too. A line belongs to the last package declared
    above it on its own side of the diff. place is ROOT for an entry of npm's root package's dependency maps, TRANSITIVE for one of pnpm's
    packages: or snapshots: entries, and None otherwise."""
    start = {"-": (None, None), "+": (None, None)}
    own, before, old, meta, requires, section = dict(start), "", "", None, None, None
    for line in patch.splitlines():
        if line.startswith("@@"):
            # git's hunk header ends with the last line above it that starts with a letter: in pnpm-lock.yaml, the top-level key it is under
            own, before, old, meta, requires = dict(start), "", "", None, None
            section = m[1].split(":")[0] if (m := re.match(r"^@@[^@]*@@ (\S.*)$", line)) else None
            continue
        if line[:1] not in ("+", "-", " "):
            continue
        sign, content = line[0], line[1:].rstrip()
        package, place = own["-" if sign == "-" else "+"]
        if kind == "requirements":
            stripped = content.strip()
            if stripped and not stripped.startswith("#"):
                # pip reads each line as a requirement of its own, but a --hash line after a backslash belongs to the requirement above
                if (old if sign == "-" else before).endswith("\\") and content[0].isspace():
                    package = package if stripped.startswith("--hash") else None
                else:
                    package = norm(m[1]) if (m := REQUIREMENT.match(stripped)) else None
        elif kind == "npm":
            # a dependencies map names a package only in the root package's; inside a node_modules block its entries stay with that package
            if NPM_ROOT.match(content):
                package, place = None, ROOT
            elif name := declared(kind, content):
                package, place = name, None
            elif (place == ROOT or package is None) and (m := NPM_ENTRY.match(content)) and m[1] not in NOT_PACKAGES:
                package, place = m[1], ROOT
        else:
            indent = len(content) - len(content.lstrip())
            if meta is not None and indent <= meta:
                meta = None
            if kind == "pnpm" and content and not indent:
                section = content.split(":")[0]  # importers, packages, snapshots or a setting
            if kind == "toml":
                # uv.lock's entries of what a package asks for name a package; those of its dependencies = [ don't
                if content.startswith(("[", "name = ")) or content.startswith("]") and requires == "dist":
                    requires = None
                if content.startswith("requires-dist = ["):
                    requires = "dist"
                elif content == "[package.metadata.requires-dev]":
                    requires = "dev"
            if content.strip() == "peerDependenciesMeta:":
                meta = indent  # the keys below name peers' settings, not packages that change
            elif meta is None:
                required = REQUIRED.match(content) if requires else None
                if name := norm(required[1]) if required else declared(kind, content):
                    transitive = kind == "pnpm" and indent == 2 and PNPM_KEY.match(content) and section in ("packages", "snapshots")
                    package, place = name, TRANSITIVE if transitive else None
        for side in ("-", "+") if sign == " " else sign:
            own[side] = (package, place)
        if sign != "+":
            old = content  # a continuation is judged on its own side of the diff
        if sign != "-":
            before = content
        yield sign, content, package, place


def where(scheme, host):
    """Where a URL points, None for an official registry."""
    scheme, host = scheme.lower(), host.lower()
    if scheme == "file" or not host:
        return LOCAL
    if host not in HOSTS:
        return host
    return None if scheme == "https" else f"{scheme}://{host}"


def lockfile_problems(files, names):
    """What is wrong with the lockfile hunks: a source outside the official registries, or a changed line that isn't one of names' packages."""
    problems = []
    for file in files:
        path = file["filename"]
        if not is_lockfile(path):
            continue
        if "patch" not in file:
            problems.append(f"{path} changes can't be read")
            continue
        kind, others, unknown, hosts, loose, options = kind_of(path), set(), False, set(), False, set()
        wanted = {ident(name, kind in JS) for name in names}
        for sign, content, package, place in walk(kind, file["patch"]):
            stripped = content.strip()
            if sign == " " or (kind == "requirements" and (not stripped or stripped.startswith("#"))):
                continue
            if kind == "requirements" and (option := OPTION.match(stripped)):
                options.add(option[1])
            if package is None:
                unknown = True
            elif package not in wanted and place != TRANSITIVE:  # a bump's transitive pnpm changes pass when they come from the registry
                others.add(package)
            ours = package is not None and owned(package)  # an owned package may come from our own release downloads
            if kind == "requirements":
                hosts.update(where(url[1], url[2]) for url in URL.finditer(content) if not (ours and RELEASE.match(content, url.start())))
            for rx, strict in VALUES.get(kind, []):
                for value in rx.findall(content):
                    if ours and RELEASE.fullmatch(value):
                        continue
                    if match := URL.search(value):
                        hosts.add(where(match[1], match[2]))
                    elif strict:
                        loose = True
            if kind == "toml" and re.search(r"\bsource\s*=\s*\{", content) and "registry" not in content and not (ours and RELEASE.search(content)):
                loose = True
        for host in sorted(hosts - {None}):
            problems.append(f"{path} points at {host}, not an official registry")
        if loose:
            problems.append(f"{path} has a source that isn't a registry URL")
        for option in sorted(options):
            problems.append(f"{path} changes a {option} line: a maintainer decides")
        if unknown:
            problems.append(f"{path} has a changed line the package of which can't be told")
        if others:
            problems.append(f"{path} changes packages that aren't bumped: {', '.join(sorted(others))}")
    return problems


def list_bump(old, new, entry, wanted):
    """Whether two one-line lists have the same entries in the same order, apart from wanted packages' versions."""
    before, after = QUOTED.findall(old), QUOTED.findall(new)
    if not LIST.match(QUOTED.sub('""', old)) or QUOTED.sub('""', old) != QUOTED.sub('""', new) or len(before) != len(after):
        return False
    for was, now in zip(before, after):
        if was == now:
            continue
        a, b = entry.match(f'"{was}"'), entry.match(f'"{now}"')
        if not (a and b and a[1] == b[1] and norm(a[1]) in wanted and SPEC_VERSION.sub("", was) == SPEC_VERSION.sub("", now)):
            return False
    return True


def manifest_entry(path):
    """What a manifest's changed line must match, None for a file that isn't a manifest."""
    return MANIFESTS["pyproject.toml"] if PROVIDER_MANIFEST.fullmatch(path) else MANIFESTS.get(path.rsplit("/", 1)[-1])


def manifest_problems(files, names):
    """What is wrong with the files that aren't lockfiles: each must be a manifest whose changed lines only give names' packages a version."""
    problems = []
    for file in files:
        path = file["filename"]
        if is_lockfile(path):
            continue
        entry = manifest_entry(path)
        wanted = {ident(name, entry is MANIFESTS["package.json"]) for name in names}
        if entry is None:
            problems.append(f"{path} isn't a manifest or a lockfile: a maintainer decides")
            continue
        if "patch" not in file:
            problems.append(f"{path} changes can't be read")
            continue
        changed = [line for line in file["patch"].splitlines() if line[:1] in ("+", "-") and line[1:].strip()]
        matches = [entry.match(line[1:]) for line in changed]
        others = {ident(m[1], entry is MANIFESTS["package.json"]) for m in matches if m} - wanted
        # a line that isn't one dependency must be a one-line list, paired in order with its counterpart, that only bumps names' packages
        removed = [line[1:] for line, m in zip(changed, matches) if not m and line[0] == "-"]
        added = [line[1:] for line, m in zip(changed, matches) if not m and line[0] == "+"]
        if len(removed) != len(added) or not all(list_bump(old, new, entry, wanted) for old, new in zip(removed, added)):
            problems.append(f"{path} has a changed line that isn't a bumped package's version")
        if others:
            problems.append(f"{path} changes packages that aren't bumped: {', '.join(sorted(others))}")
    return problems


def versions(files, name):
    """The versions of name on removed and on added lines, without a v prefix: the lockfiles', or the manifests' when no lockfile shows name.
    A manifest's bound doesn't stand in for the version a lockfile installs."""
    locked, found = {"-": set(), "+": set()}, {"-": set(), "+": set()}
    for file in files:
        path = file["filename"]
        if "patch" not in file:
            continue
        if is_lockfile(path):
            kind = kind_of(path)
            wanted = ident(name, kind in JS)
            for sign, content, package, place in walk(kind, file["patch"]):
                if sign == " ":
                    continue
                if kind == "pnpm":
                    if (key := PNPM_KEY.match(content)) and key[1] == wanted:
                        locked[sign].add(key[2])
                elif package == wanted and place != ROOT and (line := LOCKED[kind].match(content.strip() if kind == "requirements" else content)):
                    locked[sign].add(line[1])
        elif entry := manifest_entry(path):
            js = entry is MANIFESTS["package.json"]
            for line in file["patch"].splitlines():
                if line[:1] not in ("+", "-"):
                    continue
                if js:
                    pairs = [(m[1], m[2])] if (m := RANGE.match(line[1:])) else []
                else:
                    pairs = [(m[1], m[2]) for quoted in QUOTED.findall(line) if (m := SPECIFIED.match(quoted.strip()))]
                found[line[0]].update(version for package, version in pairs if ident(package, js) == ident(name, js))
    shown = locked if locked["-"] or locked["+"] else found
    return shown["-"], shown["+"]


def ci_green(check_runs):
    # An advisory review must neither block a bump nor count as its only CI evidence.
    check_runs = [run for run in check_runs if not review_checks.is_review_check(run)]
    return bool(check_runs) and all(run.get("status") == "completed" and run.get("conclusion") in GREEN for run in check_runs)


def owned(name):
    return norm(name).startswith(tuple(norm(p) for p in OWNED_PREFIXES)) or norm(name) in OWNED


def kinds(pull, files):
    """{name: "patch", "minor", "major", "owned" or None} for each package the title bumps, graded as problems() grades it."""
    return {name: grade(name, old, new, files)[2] for name, old, new in bumped(pull["title"])}


def problems(pull, files, check_runs, triage):
    """Why a bump isn't approved, empty when the routine's rules allow it. triage is the judge's `triage` answer."""
    found = bumped(pull["title"])
    if not found:
        return ["the title doesn't say which package is bumped"]
    why = []
    for name, titled, new in found:
        old, new, kind, removed, added = grade(name, titled, new, files)
        if titled is not None and old not in removed:
            why.append(f"{name}: the lockfile's old version isn't the title's {old}" if removed else f"{name}: the lockfile doesn't show the old version")
        if kind is None:
            why.append(f"{name}: the version change can't be read")
        elif kind == "major":
            why.append(f"{name} is a major bump: a human decides")
        elif kind != "owned" and "breaking" not in (triage or {}):
            why.append("the judge said nothing about release notes")
        elif kind != "owned" and triage["breaking"]:
            why.append(f"the release notes of {name} show a breaking change")
        if new and new not in added:
            why.append(f"{name}: the lockfile's new version isn't the title's {new}" if added else f"{name}: the lockfile doesn't show the new version")
    why += lockfile_problems(files, [name for name, _, _ in found]) + manifest_problems(files, [name for name, _, _ in found])
    if check_runs is None:
        why.append(CI_UNREAD)
    elif not ci_green(check_runs):
        why.append(CI_RED)
    return list(dict.fromkeys(why))


def grade(name, old, new, files):
    """(old, new, kind, removed, added) of one bumped package, without v prefixes; a renovate title's missing old version is the lockfile's."""
    removed, added = versions(files, name)
    old, new = (v[1:] if v and v[0] in "vV" else v for v in (old, new))
    if old is None and len(removed) == 1:
        (old,) = removed
    return old, new, "owned" if owned(name) and new else change(old, new), removed, added
