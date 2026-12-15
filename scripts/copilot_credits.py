#!/usr/bin/env python3
"""Report retained Bot-MArley Copilot AI credits from fetched Git history."""
import argparse
import json
import subprocess
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from decimal import Decimal

UTC = timezone.utc
REPO = "music-assistant/pr-triage"
STORES = {
    "gpt-results": ("results", "shadow"),
    "responses": ("responses", "drafts"),
    "dashboard-shadow": ("summaries.json",),
}
WORKFLOWS = ("review", "gpt-review", "respond", "support", "dashboard")


def instant(value):
    if type(value) is int:
        return datetime.fromtimestamp(value, UTC)
    if isinstance(value, str):
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
        if parsed.tzinfo:
            return parsed.astimezone(UTC)
    raise ValueError("expected a timestamp with timezone")


def credits(record):
    if not isinstance(record, dict):
        return None
    raw = "credits" not in record
    usage = record.get("usage")
    value = usage.get("totalNanoAiu") if raw and isinstance(usage, dict) else record.get("credits")
    if type(value) not in (int, float, Decimal):
        return None
    value = Decimal(str(value))
    if not value.is_finite() or not 0 <= value < 10**15:
        return None
    if raw:
        return value / 10**9 if value else None
    return value


def history(branch, paths):
    """Read changed versions oldest first, without checking out any data branch."""
    log = subprocess.check_output(
        ["git", "log", "--reverse", "--first-parent", "--raw", "--no-abbrev", "--no-renames",
         "--diff-filter=AM", "--format=@%ct", f"refs/remotes/origin/{branch}", "--", *paths],
        stderr=subprocess.DEVNULL,
    )
    with subprocess.Popen(["git", "cat-file", "--batch"], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                          stderr=subprocess.DEVNULL) as git:
        for line in log.splitlines():
            if line.startswith(b"@"):
                saved = instant(int(line[1:]))
            elif line.startswith(b":"):
                meta, name = line.split(b"\t", 1)
                if not name.endswith(b".json") or name.endswith(b"-posted.json"):
                    continue
                oid = meta.split()[3]
                git.stdin.write(oid + b"\n")
                git.stdin.flush()
                header = git.stdout.readline().split()
                if len(header) != 3:
                    raise OSError("missing blob")
                body = git.stdout.read(int(header[2]))
                if git.stdout.read(1) != b"\n":
                    raise OSError("short read")
                try:
                    data = json.loads(body, parse_float=Decimal)
                except (ValueError, RecursionError):
                    data = None
                yield saved, name.decode("utf-8", "replace"), oid, data


@dataclass
class Total:
    known: Decimal = Decimal(0)
    measured: int = 0
    unknown: int = 0

    def add(self, value):
        if value is None:
            self.unknown += 1
        else:
            self.known += value
            self.measured += 1


def collect(rows, start, end, totals):
    seen = set()

    def include(key, timestamp):
        if key in seen:
            return False
        seen.add(key)
        try:
            at = instant(timestamp)
        except (ValueError, OverflowError, OSError):
            at = saved
        return start <= at < end

    for saved, path, oid, data in rows:
        if path == "summaries.json":
            if start <= saved < end:
                totals["dashboard"].add(None)
        elif path.startswith("results/"):
            if path.endswith("-posted.json") or not include((path, oid), None):
                continue
            record = data if isinstance(data, dict) else {}
            if record.get("reused") or record.get("status") in ("no-run", "forced-out") or record.get("error") == "forced-out":
                continue
            live = "request_id" in record or "credits" in record or path.endswith(("-judge.json", "-claude.json"))
            totals["review" if live else "gpt-review"].add(credits(record))
        elif path.startswith("shadow/"):
            record = data if isinstance(data, dict) else {}
            if not include((path, str(record.get("run_id") or oid)), record.get("started_at")):
                continue
            legs = record.get("legs")
            if not isinstance(legs, dict):
                totals["review"].add(None)
                if "judge" not in record:
                    continue
                legs = {}
            for part in [*legs.values(), record.get("judge")]:
                if isinstance(part, dict) and (part.get("status") in ("no-run", "forced-out") or part.get("reused")
                                                or part.get("seconds") == part.get("credits") == 0):
                    continue
                totals["review"].add(credits(part))
        else:
            for i, entry in enumerate(data if isinstance(data, list) else [None]):
                support = path.startswith("responses/support-") and (not isinstance(entry, dict) or "writer" not in entry)
                total = totals["support" if support else "respond"]
                if not isinstance(entry, dict):
                    if include((path, oid, i), None):
                        total.add(None)
                    continue
                # Hosted routine entries and live review posting logs aren't writer calls.
                rid = entry.get("request_id")
                if "legs" in entry or "review" in entry or entry.get("reused"):
                    continue
                if not isinstance(rid, (str, int)) or not rid:
                    if "credits" in entry and include((path, oid, i), entry.get("time")):
                        total.add(None)
                    continue
                # A finished response can be copied to a later attempt with its old time.
                stamp = entry.get("time")
                copy = (path, rid, str(stamp), str(entry.get("credits")))
                if stamp and entry.get("writer", False) is None and copy in seen:
                    continue
                seen.add(copy)
                if include((path, rid, str(entry.get("attempt"))), stamp):
                    total.add(credits(entry))


def api(path):
    try:
        return json.loads(subprocess.check_output(["gh", "api", path], stderr=subprocess.DEVNULL, timeout=30))
    except (OSError, subprocess.SubprocessError, ValueError):
        return None


def billing(start, end):
    month = start.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    found = False
    while month < end:
        result = api(f"orgs/music-assistant/settings/billing/ai_credit/usage?year={month.year}&month={month.month}")
        if not isinstance(result, dict) or not isinstance(result.get("usageItems"), list):
            return "unavailable (organization AI credit API failed or access denied)"
        found |= bool(result["usageItems"])
        month = (month + timedelta(days=32)).replace(day=1)
    return ("not comparable (organization billing months, not bot calls in this UTC window)" if found
            else "unavailable (no organization AI credit rows; not evidence of zero spend)")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--as-of", type=instant, help="exclusive ISO timestamp with timezone")
    parser.add_argument("--offline", action="store_true", help="skip Actions and billing GETs")
    args = parser.parse_args()
    end = args.as_of or datetime.now(UTC).replace(microsecond=0)
    start = end - timedelta(days=30)
    print(f"Partial Copilot AI credits [{start.isoformat()}, {end.isoformat()})")
    totals = {name: Total() for name in WORKFLOWS}
    for branch, paths in STORES.items():
        try:
            collect(history(branch, paths), start, end, totals)
        except (OSError, subprocess.SubprocessError):
            print(f"Gap: origin/{branch} history unavailable or incomplete")
    if subprocess.run(["git", "rev-parse", "--is-shallow-repository"], capture_output=True).stdout.strip() == b"true":
        print("Gap: shallow checkout; missing history may hide attempts")
    print("workflow        known credits  measured  unknown  Actions runs (created)")
    # Actions creation times have whole-second precision.
    first = start.replace(microsecond=0) + timedelta(seconds=bool(start.microsecond))
    last = end - timedelta(microseconds=1)
    created = f"{first:%Y-%m-%dT%H:%M:%SZ}..{last:%Y-%m-%dT%H:%M:%SZ}"
    for name, total in totals.items():
        runs = None if args.offline else api(f"repos/{REPO}/actions/workflows/{name}.yml/runs?created={created}&per_page=1")
        count = runs.get("total_count") if isinstance(runs, dict) else None
        amount = format(total.known, ".9f") if total.measured else "-"
        print(f"{name:12} {amount:>16} {total.measured:9} {total.unknown:8}  {count if type(count) is int else '-'}")
    measured = sum(t.measured for t in totals.values())
    amount = format(sum(t.known for t in totals.values()), ".9f") if measured else "-"
    print(f"{'Total known':12} {amount:>16} {measured:9} {sum(t.unknown for t in totals.values()):8}")
    print("Records are parts/attempts, not runs. Unsaved calls are missing; dashboard saves omit credits.")
    print("Billing / difference:", "not checked (offline)" if args.offline else billing(start, end))


if __name__ == "__main__":
    main()
