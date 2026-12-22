# ai-agents

Bot-MArley reviews Music Assistant pull requests, answers contributors and
triages support issues. [How Bot-MArley works](docs/bot-marley.md) maps the
workflows, commands, permissions and maintainer handoffs.

See the [PR dashboard](DASHBOARD.md) and [support dashboard](SUPPORT.md)
for work that needs attention.

## Copilot AI credits

From a full clone of this repo, refresh `origin` with `git fetch origin` first.
Run `python scripts/copilot_credits.py` (Python 3.10+, Git, standard library).
It reads local remote-tracking branches without checking them out. The default
window ends now, UTC, exclusive. Add `--as-of 2026-12-15T15:14:00Z` to repeat
a window against the same history. Missing, shallow or stale refs limit coverage.
For Actions counts and billing, `gh` needs Actions read and organization billing
read access respectively. `--offline` skips both GETs. A dash means unavailable.

The total is **partial**, not an invoice. Counts are recorded parts or attempts,
including failures with usage. Unknowns count retained records without usable
usage, not calls that left no record. Credits are summed before display rounding.

| Workflow | Evidence and limits |
| --- | --- |
| review | `gpt-results:results/` live parts use save commit time; `shadow/` uses `started_at`. Count legs and judge, not posted markers, forced-out or cached parts. A failed judge refresh can leave the old success intact (`review_act.py`). |
| gpt-review | Legacy GPT and Sage matrix results share `results/`; raw `usage.totalNanoAiu` divided by a billion, never token counts or limits. Older files lack usage. Each distinct file version counts once at commit time; identical rewrites cannot distinguish retries. |
| respond, support | `responses:responses/` and `drafts/` logs, first saved `time` per file, request and attempt. Support issue logs are `support-*.json`, not `support-state:support.json`. History recovers replaced attempts and trimmed entries. Posting updates and review logs aren't new usage. |
| dashboard | Each `dashboard-shadow:summaries.json` write is one unknown batch at commit time. `summary_save.py` keeps lines and tries, not credits. Only builds needing summaries request a writer. |

Missing or invalid times fall back to commit time. Sandbox credits already
include internal retries and support checks. One-day answer artifacts are not
durable records. Skips, early exits, failed saves and calls crossing the window
boundary prevent matching Actions creation counts one-to-one with saves.
Monthly organization AI credit rows do not isolate these bot calls over an
exact rolling interval; neither unrelated usage nor empty billing results are
treated as billed credits or subtracted from the total.

## License

[Apache License 2.0](LICENSE).
