# Music Assistant PR triage

## Run summary

**Run:** 2026-11-06T23:45:13Z

- **Reviewed this run:** [server#7409](https://github.com/music-assistant/server/pull/7409) (out of draft, M), [server#7416](https://github.com/music-assistant/server/pull/7416) (new, S), [server#7415](https://github.com/music-assistant/server/pull/7415) (head unchanged, state refreshed), [server#7368](https://github.com/music-assistant/server/pull/7368) (new head, L), [frontend#3124](https://github.com/music-assistant/frontend/pull/3124) (new, L). frontend#3121 is no longer open and was dropped.
- **Newly needs maintainer attention / ready to merge:** all five are **ready to merge**, waiting on a maintainer. No new 🔴/🟡 SLA flags.
- **Auto-approved this run:** none. #7368 changes manifest requirements and `requirements_all.txt`, #7415 is by a first-time contributor, and #7409 and #7416 are by a Team member and touch Spotify / shared streams code.
- **Feedback posted this run:** [server#7409](https://github.com/music-assistant/server/pull/7409#pullrequestreview-5808592792), [server#7368](https://github.com/music-assistant/server/pull/7368#pullrequestreview-5808593146), [frontend#3124](https://github.com/music-assistant/frontend/pull/3124#pullrequestreview-5808593456) (all summary only, nothing requested). server#7416 and #7415 already had a Bot-MArley review on their current heads.
- **Reporter replies / 7-day reminders:** none new (checked all open Team PRs; the replies on server#7152, #7115, #6912 and frontend#3004 were already recorded).
- **Schema collisions:** none.
- **Failures / for a human:** the first batch of `GPT review` dispatches never started (no run appeared); #7368 and frontend#3124 were re-dispatched and both results came back `ok`. Reviewed from the API diff plus a local merged worktree for #7368 and frontend#3124.
- **Questions for a maintainer:** [server#7416](https://github.com/music-assistant/server/pull/7416) makes Soloist the default for new Spotify setups and removes the "terms may not allow this" bullet; earlier decisions (server#5832, #5918) shipped Soloist behind that warning with librespot preselected. Needs explicit team sign-off before merge.

**Detail (team only):**
- server#7409: Copilot's `[CRITICAL]` (a timeout can clear the crossfade boundary after intro audio was sent) is already raised and the author answered that it is the same give-up path as the 30 s wait, just sooner. Sage's problem (`soloist.py:1553`, provider reads `queue.state`) rejected: providers read queue state in ~50 places and the premise (state not PLAYING while the speaker drops a track) is unsupported. GPT: no findings. Hardware: author tested on a Sonos Era 100.
- server#7416: Sage's two problems (`strings.json:108`, `setup_flow.py:340`) are the sign-off question above, not code defects; kept as a question, not a finding.
- server#7368: minor, `provider.py:369`: `self.mass.create_task(self.host.run())` logs a second, uninformative warning on a host drop; `log_exceptions=False` would leave only the supervisor's. Ready-to-post comment:
  ```
  Minor: `create_task` also logs the ExceptionGroup when `run()` gives up, so a host drop warns twice and the first message says nothing. Passing `log_exceptions=False` would leave only the supervisor's warning, which names the cause.
  ```
  dev is 2 commits ahead (not touching raumfeld). No schema constants changed; no `hassfeld` references left; hardware tested on six rooms per the PR body.
- frontend#3124: GPT's two criticals and its problem, and Sage's problem, all match Copilot threads the author already answered (stale list when the player connects late, audio priming for `output_protocols` matches, silent 20 s timeout). The author's replies hold up in the code. Minors: the button also shows in Remote mode (probably intended); `MusicQuizDashboardView.vue` is 502 lines (pre-existing, 482 before). Over Ingress the button cannot work yet (server follow-up).
- server#7415: unchanged, see earlier runs.

### Updated this run
| PR | size | verdict | status | notes |
|---|---|---|---|---|
| [server#7409](https://github.com/music-assistant/server/pull/7409) | M | ready to merge | needs maintainer attention | Review posted, nothing requested. Copilot critical already answered by author. |
| [server#7416](https://github.com/music-assistant/server/pull/7416) | S | ready to merge | needs maintainer attention | Sign-off question open (Soloist default, ToS bullet removed). |
| [server#7415](https://github.com/music-assistant/server/pull/7415) | S | ready to merge | needs maintainer attention | Unchanged. |
| [server#7368](https://github.com/music-assistant/server/pull/7368) | L | ready to merge | needs maintainer attention | Review posted, one minor. Behind dev (2 commits), `behind dev`. |
| [frontend#3124](https://github.com/music-assistant/frontend/pull/3124) | L | ready to merge | needs maintainer attention | Review posted, nothing requested. |

## Previous run (21:44 UTC, Nov 6)

**Run:** 2026-11-06T21:44:53Z

- **Reviewed this run:** [server#7415](https://github.com/music-assistant/server/pull/7415) (new, S, first-time contributor), [frontend#3111](https://github.com/music-assistant/frontend/pull/3111) (out of draft, same head), [server#7403](https://github.com/music-assistant/server/pull/7403) (human review activity only, head unchanged).
- **Newly needs maintainer attention / ready to merge:** server#7415 (only minors, CI green, GPT and Sage ok) and frontend#3111 (no findings; Sage's one problem was rejected, see below). server#7403 drops to **almost ready / waiting for author**: jdaberkow (not in the Team list) requested changes on the current head with 3 inline points and a docs request, and the author hasn't replied. No new 🔴 SLA breaches.
- **Auto-approved this run:** none (server#7415 is by a first-time contributor).
- **Feedback posted this run:** [server#7415](https://github.com/music-assistant/server/pull/7415#pullrequestreview-5807492235) (summary only, nothing requested). frontend#3111 already has a Bot-MArley review on this head, so nothing new was posted.
- **Reporter replies / 7-day reminders:** none.
- **Schema collisions:** none.
- **Failures / for a human:** (1) Leftover "Triage run" PRs #423 (opened 19:49Z, over 90 minutes old) and #410 in pr-triage are still open; the permission classifier denied closing them, please close them. (2) server#7346, #7357, #7367 and #7372 are no longer open (merged or closed) and were dropped. (3) Reviewed from API diffs, not a local merged worktree.
- **Questions for a maintainer:** none new.

**Detail (team only):** frontend#3111: Sage reported that a library-mode "Only favorites" rule stays when switching to seed mode. Rejected: `useSmartPlaylistRulesForm.ts:117-124` keeps separate `libraryRules` and `seedRules` lists, so switching mode never carries a rule across. Its second point (default operator written in two places, `SmartPlaylistRulesList.vue:180` and `useSmartPlaylistRulesForm.ts:157`) is a minor, kept here only. server#7415 minors: test docstring explains internals (`test_parsers.py:324`); PR description repeats its explanation and leaves a placeholder.

### Updated this run
| PR | size | verdict | status | notes |
|---|---|---|---|---|
| [server#7415](https://github.com/music-assistant/server/pull/7415) | S | ready to merge | needs maintainer attention | Review posted, minors only. |
| [frontend#3111](https://github.com/music-assistant/frontend/pull/3111) | M | ready to merge | needs maintainer attention | Out of draft, no findings, behind main only. |
| [server#7403](https://github.com/music-assistant/server/pull/7403) | M | almost ready | waiting for author | Open points from jdaberkow, no author reply yet. |

## Previous run (18:44 UTC, Nov 6)

**Run:** 2026-11-06T18:44:45Z

- **Reviewed this run:** [server#7411](https://github.com/music-assistant/server/pull/7411) (new, S, dependabot bump of CodSpeedHQ/action), [server#7406](https://github.com/music-assistant/server/pull/7406) (new head `5b72de6`), [server#7407](https://github.com/music-assistant/server/pull/7407) (second opinions retried), plus re-verdicts after maintainer activity on server#7359, server#7338 and server#7316. server#7341 and server#7397 left the open set and were dropped. New draft PRs (server#7408, #7409, #7410, #7412, #7413, frontend#3122, #3123) are drafts and not reviewed.
- **Newly needs maintainer attention / ready to merge:** server#7407 (GPT and Sage now ok, only minors), server#7411 (patch bump, CI green, already approved by github-actions; not eligible for bot auto-approval, which covers provider code only), server#7359 and server#7338 (maintainer approved the current head, ready to merge). server#7406 stays almost ready (OzGav's question still open). No new 🔴/🟡.
- **Auto-approved this run:** none.
- **Feedback posted this run:** none (minors only; nothing confirmed as critical or problem).
- **Reporter replies / 7-day reminders:** none checked beyond state (no new).
- **Schema collisions:** none.
- **Failures / for a human:** (1) Leftover "Triage run 2026-11-06T02:44Z" PR #410 in pr-triage is still open; the permission classifier denied closing it again, please close it. (2) The `gpt-results/results` directory listing is capped at 1000 entries, so new result files don't show in it; fetch them by exact path. (3) Reviewed from API diffs and the commit diff, not a local merged worktree.
- **Questions for a maintainer:** server#7406 station-logo licence and OzGav's "is it worth it" point; server#7316 waits for the author after fmunkes' follow-up.

### Updated this run
| PR | size | verdict | status | notes |
|---|---|---|---|---|
| [server#7411 Bump CodSpeedHQ/action from 5.6.0 to 5.6.3](https://github.com/music-assistant/server/pull/7411) | S | ready to merge | needs maintainer attention | Patch bump, no breaking changes, CI green, GPT and Sage ok with no findings. Workflow-only change, so not eligible for auto-approval. |
| [server#7407 Keep HLS radio playing through stalls of its CDN](https://github.com/music-assistant/server/pull/7407) | M | ready to merge | needs maintainer attention | GPT and Sage ok. Minors only: private docstring with `:param` (`audio.py:5800`), constants under the unrelated restart comment (`audio.py:251`), and a new `_EXTINF_DURATION` regex (`audio.py:253`) where `helpers/hls.py` has `HLSMediaSegment.duration`; kept minor because `HLSMediaPlaylistParser` raises on odd playlists while this path must stay tolerant. |
| [server#7406 Add the Sunshine Live provider](https://github.com/music-assistant/server/pull/7406) | M | almost ready | needs maintainer attention | New head `5b72de6`, CI green, GPT and Sage ok. Minors: docstring on `_update_stream_metadata` (`provider.py:141`), private `_parse_channel` above public helpers (`helpers.py:48`), test docstring says "next hour" but cache is 60 s (`test_provider.py:367`). OzGav's point open. |
| [server#7359](https://github.com/music-assistant/server/pull/7359) | | ready to merge | needs maintainer attention | `maintainer approved` (fmunkes, current head), ready to merge. |
| [server#7338](https://github.com/music-assistant/server/pull/7338) | | almost ready | needs maintainer attention | `maintainer approved` (fmunkes, current head), ready to merge. |
| [server#7316](https://github.com/music-assistant/server/pull/7316) | | almost ready | waiting for author | fmunkes agreed with the earlier feedback and asked to remove the early return and keep the owner id only for the cache key. |

## Previous run (16:45 UTC, Nov 6)

**Run:** 2026-11-06T16:45:07Z

- **Reviewed this run:** frontend#3121 (new, S, by marcelveldt), server#7406 (new head `3678c1c`), server#7407 (new head `853321a`), server#7403 (comment activity only, head unchanged).
- **Newly needs maintainer attention:** frontend#3121 (almost ready: no before/after screenshots per frontend CLAUDE.md, local-test box unticked; code verified correct). server#7406 and server#7407 drop from ready to merge to **almost ready** only because GPT and Sage results for their new heads never arrived (`no GPT review`, `no Sage review`). Claude's own review: only minors on both. No new 🔴/🟡.
- **Auto-approved this run:** none.
- **Feedback posted this run:** none. Findings are minor only, and for server#7406/#7407 the second opinions are missing, so nothing was posted; the earlier Bot-MArley reviews stand (server#7406's is on an older head).
- **Reporter replies / 7-day reminders:** none checked beyond state (no new).
- **Schema collisions:** none new.
- **Failures / for a human:** (1) GPT/Sage results for server#7406, #7407 (and #7403's re-dispatch) never landed on `gpt-results` although the workflow runs show success; the next run retries. (2) Leftover pr-triage#410 could not be closed (permission classifier denied the close again); please close it. (3) I mistakenly dispatched one GPT review with a placeholder SHA for frontend#3121; it failed harmlessly. (4) This run reviewed from API diffs, not a local merged worktree.
- **Questions for a maintainer:** server#7406 station-logo licence and OzGav's "is it worth it" point; server#7407 ~24 s live delay; server#7403 awaits the Deezer code owner.

### Updated this run
| PR | size | verdict | status | notes |
|---|---|---|---|---|
| [frontend#3121 Show one message when a play action fails, not two](https://github.com/music-assistant/frontend/pull/3121) | S | almost ready | needs maintainer attention | GPT critical (no-`details` error still double-toasts) rejected: same as Copilot's, and marcelveldt answered that the server always sends a reason. Minor: no before/after screenshots. Ready-to-post: `Could you add before/after screenshots of the toast to the description? The frontend guidelines ask for them on UI changes.` |
| [server#7406 Add the Sunshine Live provider](https://github.com/music-assistant/server/pull/7406) | M | almost ready | needs maintainer attention | `no GPT review` `no Sage review`. Minors: failed background refresh logs a full traceback (`provider.py:339-355`); image credit only in README, use manifest `credits`; `_STREAM_URL` silently drops non-`stream.` hosts (`helpers.py:111`). OzGav's open point unanswered. |
| [server#7407 Keep HLS radio playing through stalls of its CDN](https://github.com/music-assistant/server/pull/7407) | M | almost ready | needs maintainer attention | `no GPT review` `no Sage review`. Earlier problem and Copilot criticals addressed in `853321a`. Minors: new constants sit under the unrelated restart comment (`audio.py:249-253`); 10 s playlist fetch timeout before start (`audio.py:5810`); long private docstrings. Blast radius contained to HLS+RADIO providers. |
| [server#7403 Play Deezer hi-res tracks at their real sample rate and bit depth](https://github.com/music-assistant/server/pull/7403) | M | ready to merge | needs maintainer attention | Head unchanged; no problems; OzGav pinged the Deezer owner (open). Minors: long private docstring (`streaming.py:154`), 10 s probe timeout. |

## Previous run (15:45 UTC, Nov 6)
**Run:** 2026-11-06T15:45:32Z

- **Reviewed this run:** [server#7397](https://github.com/music-assistant/server/pull/7397) (out of draft, L). Nothing else changed: frontend#3120's only new activity was Bot-MArley's own review; server#7081's head is unchanged since its last review.
- **Newly needs maintainer attention:** server#7397 (ready to merge: only minors, CI green, GPT and Sage ok). No new 🔴/🟡 SLA changes.
- **Auto-approved this run:** none (server#7397 is a Team member's PR in the spotify provider).
- **Feedback posted this run:** [server#7397](https://github.com/music-assistant/server/pull/7397#pullrequestreview-5803068354) (COMMENTED, no requested changes).
- **Reporter replies / 7-day reminders:** none new.
- **Schema collisions:** none new.
- **Failures / for a human:** leftover "Triage run 2026-11-06T02:44Z" PR #410 in pr-triage could not be closed: the permission classifier denied the close, so it is still open. Please close it.
- **Server#7397 minors (team only):** `_options_reset` is declared as a class attribute (`soloist.py:816`), should be in `__init__`; `_pin_options` private docstring has a param section (`soloist.py:1545`); backend calls `run._suits_queue` (private) at `soloist.py:574`.

## Previous run (14:45 UTC, Nov 6)
**Run:** 2026-11-06T14:45:00Z

- **Reviewed this run:** [server#7407](https://github.com/music-assistant/server/pull/7407) (new, M), [server#7406](https://github.com/music-assistant/server/pull/7406) (new, M), [frontend#3120](https://github.com/music-assistant/frontend/pull/3120) (new, M), plus re-reviews after new comments: [server#7367](https://github.com/music-assistant/server/pull/7367) (author ping, head unchanged), [frontend#3015](https://github.com/music-assistant/frontend/pull/3015) ("review again" request; head unchanged) and [models#447](https://github.com/music-assistant/models/pull/447) (dmoo500's answer). server#7363 and server#7405 left the open set and were dropped from state.
- **Newly needs maintainer attention:** server#7407, server#7406, frontend#3120 (all ready to merge). frontend#3015 moves from almost ready to ready to merge (its three prerequisites are merged). models#447 stays almost ready: marcelveldt's open question is still unanswered by him. No new 🔴/🟡 SLA changes.
- **Auto-approved this run:** none (server#7407 touches core code, server#7406 is a new provider, both by first-time contributors; server#7367 is XL).
- **Feedback posted this run:** [frontend#3120](https://github.com/music-assistant/frontend/pull/3120#pullrequestreview-5801890369) (COMMENTED, no requested changes). server#7407, server#7406, server#7367, frontend#3015 and models#447 already had a Bot-MArley review on their current head, so nothing new was posted.
- **Reporter replies / 7-day reminders:** none new (frontend#3004's reply from dentedbread on support#6739 and the support#6832 link of server#7124 are unchanged).
- **Schema collisions:** none new (earlier `API_SCHEMA_VERSION` collision between server#7359 and server#7375 unchanged). No PR in this run changes a schema constant.
- **Questions for a maintainer:** (1) server#7406: the provider icons are made from the station's logo (brand-assets page); the author found no clear licence and offers a neutral icon. (2) server#7407: stations with 4 s segments now start about 24 s behind live (was about 12 s), and the title poller follows; is that trade-off accepted? (3) frontend#3120: OHF-Sage suggested the server should send each DSP filter's original index instead of the frontend matching by settings; I rejected it as a finding (the matching handles duplicates and falls back to the old behaviour), but it is the project's "logic every client needs belongs in the server" rule if you want to push on it.
- **Failures / notes:** leftover "Triage run" PR [pr-triage#410](https://github.com/music-assistant/pr-triage/pull/410) (opened 02:45Z, older than 90 minutes) is still open: closing it was refused by this environment's permission check, so a maintainer needs to close it. No muted PRs. All GPT and OHF-Sage results were `ok` for the reviewed heads.

### Updated this run

| PR | size | verdict | status | notes |
|---|---|---|---|---|
| [server#7407 Keep HLS radio playing through stalls of its CDN](https://github.com/music-assistant/server/pull/7407) | M | ready to merge | needs maintainer attention | 2 minors (misplaced constants/comment `audio.py:252`; 10 s playlist timeout `audio.py:5793`); GPT 1 minor, Sage 3 (1 rejected: PR-description length is not a code problem); CI green; Sonos-tested; no backport (stable lacks #7139) |
| [server#7406 Add the Sunshine Live provider](https://github.com/music-assistant/server/pull/7406) | M | ready to merge | needs maintainer attention | 1 minor (`constants.py:5` comment wording); all 35 stream URLs answer; no usage-policy concern; logo-licence question above |
| [frontend#3120 Open the right DSP filter from the Audio Pipeline](https://github.com/music-assistant/frontend/pull/3120) | M | ready to merge | needs maintainer attention | 2 minors; no before screenshot (CLAUDE.md asks for both); CI green |
| [server#7367 Raumfeld without hassfeld](https://github.com/music-assistant/server/pull/7367) | XL | ready to merge | needs maintainer attention | 2 minors (stale module docstring, long private docstring); hardware-tested; author is waiting on a maintainer |
| [frontend#3015 Artist shelf counts and release-date sorting](https://github.com/music-assistant/frontend/pull/3015) | L | ready to merge | needs maintainer attention | 5 minors (stale comment, 416-line composable, dead destructure); Sage "raise MIN_SERVER_SCHEMA_VERSION" rejected (already 103); Sage fan-out rejected; bot thread about waiting for server#7376 can be resolved |
| [models#447 Add shared item sharing response models](https://github.com/music-assistant/models/pull/447) | S | almost ready | needs maintainer attention | 1 minor (`text` field needs an inline comment); Sage "reuse ProviderMapping" rejected; waits on marcelveldt |

<details><summary>Ready-to-post comments for minors (team only)</summary>

```
[minor] audio.py:252: HLS_RADIO_PLAYLIST_TIMEOUT and STREAMDETAILS_HLS_START_SEGMENTS_KEY sit between the "Signed radio urls expire…" comment and the RADIO_* constants it describes. Move them above that comment.
```
```
[minor] audio.py:5793: the start-segment request can delay stream start by up to 10 s on the same CDN that stalls for ~9 s. A 3-5 s timeout (or reusing the playlist already fetched) is enough.
```
```
[minor] models/sharing.py: add a short inline comment on `text` saying what it holds and when it is None, like the other models.
```

</details>


## Previous run (12:44 UTC, Nov 6)

**Run:** 2026-11-06T12:44:54Z

- **Reviewed this run:** [server#7403](https://github.com/music-assistant/server/pull/7403) (new head `0e493f8`, M, by jpmenil). The commit was amended onto the same parent and its changes are identical to the previously reviewed head `959b407`, so earlier findings were reused; fresh GPT and OHF-Sage results for the new head are both ok with only the same docstring minor. server#7405 only showed Bot-MArley's own review since the last run, so it was not re-reviewed. No backlog issue linked from a PR was edited; no retries due.
- **Newly needs maintainer attention:** none new. No 🔴/🟡 SLA changes.
- **Auto-approved this run:** none (server#7403 is by a first-time contributor).
- **Feedback posted this run:** none. server#7403's earlier review (no requested changes) still applies to identical code, so a second review on the amended head was skipped as noise; a maintainer can ask for one if wanted.
- **Reporter replies / 7-day reminders:** none new (support#6739, #6832 and #6977 have no reply after what was already recorded).
- **Schema collisions:** none new (earlier `API_SCHEMA_VERSION` collision between server#7359 and server#7375 unchanged).
- **Failures / notes:** leftover "Triage run" PR [pr-triage#410](https://github.com/music-assistant/pr-triage/pull/410) (open > 90 minutes) is still open: closing it was refused again in this environment, so a maintainer needs to close it. No muted PRs.

## Previous run (11:45 UTC, Nov 6)

**Run:** 2026-11-06T11:45:00Z

- **Reviewed this run:** [server#7405](https://github.com/music-assistant/server/pull/7405) (new, M, by fmunkes). server#7403 and server#7404 only showed Bot-MArley's own reviews from the last run on unchanged heads, so they were not re-reviewed. [frontend#3112](https://github.com/music-assistant/frontend/pull/3112) left the open set and was dropped from state. No backlog issue linked from a PR was edited; no retries due.
- **Newly needs maintainer attention:** server#7405 (ready to merge, test-only). No 🔴/🟡 SLA changes.
- **Auto-approved this run:** none (server#7405 is outside `music_assistant/providers/`).
- **Feedback posted this run:** [server#7405](https://github.com/music-assistant/server/pull/7405#pullrequestreview-5799669672) (COMMENTED, no requested changes).
- **Reporter replies / 7-day reminders:** none new (server#7363 reply from Boisti13 on 2026-11-03 was already recorded; the support links of server#7124 and frontend#3004 had no new reporter comment).
- **Schema collisions:** none new (earlier `API_SCHEMA_VERSION` collision between server#7359 and server#7375 unchanged).
- **Failures / notes:** leftover "Triage run" PR [pr-triage#410](https://github.com/music-assistant/pr-triage/pull/410) (open > 90 minutes) is still open: closing it was refused in this environment, so a maintainer needs to close it. No muted PRs.

### Updated this run

| PR | size | verdict | status | notes |
|---|---|---|---|---|
| [server#7405 Fix five flaky tests that block the merge queue](https://github.com/music-assistant/server/pull/7405) | M | ready to merge | needs maintainer attention | GPT ok, Sage ok, no findings; CI green; test-only, merges cleanly onto dev; Team author so a maintainer merges |

<details><summary>server#7405 review detail (team only)</summary>

- Test-only changes in 6 files. I checked in the merged worktree that `FakeClock` patches `time.monotonic` and `asyncio.sleep` in `throttle_retry`, so the second `acquire()` returns exactly 0.2 (`throttle_retry.py:165-180`); that `time.time` is what the player queue controller reads (`controller.py:1628`), so the frozen clock holds the position; and that `_wakeup` is set when work is added and cleared at the loop start (`ai.py:806,821`), which is what `_settle` now checks. Blast radius: none, no non-test code changed. Posted: [review](https://github.com/music-assistant/server/pull/7405#pullrequestreview-5799669672).
- **GPT:** no findings. **Sage:** no findings. Claude: no findings.
- The PR body leaves every "Types of changes" box unticked; not posted.

</details>

## Previous run (10:45 UTC, Nov 6)

**Run:** 2026-11-06T10:45:11Z

- **Reviewed this run:** [server#7403](https://github.com/music-assistant/server/pull/7403) (new, M) and [server#7404](https://github.com/music-assistant/server/pull/7404) (new, M). No other open PR changed since the last run (09:45Z); no backlog issue linked from a PR was edited; no retries due.
- **Newly needs maintainer attention:** server#7403 and server#7404 (both ready to merge, first-time contributors, no human review yet). No 🔴/🟡 SLA changes since the last run.
- **Auto-approved this run:** none (both from first-time contributors; server#7404 also touches core code).
- **Feedback posted this run:** [server#7403](https://github.com/music-assistant/server/pull/7403#pullrequestreview-5799061432) and [server#7404](https://github.com/music-assistant/server/pull/7404#pullrequestreview-5799061651) (both COMMENTED, no requested changes).
- **Reporter replies / 7-day reminders:** none new (frontend#3004, server#7124, server#7363, server#7152 unchanged).
- **Schema collisions:** none new (earlier `API_SCHEMA_VERSION` collision between server#7359 and server#7375 unchanged).
- **Failures / notes:** leftover "Triage run" PR [pr-triage#410](https://github.com/music-assistant/pr-triage/pull/410) (open > 90 minutes) still open: closing it was refused again in this environment, so a maintainer needs to close it. No muted PRs.

### Updated this run

| PR | size | verdict | status | notes |
|---|---|---|---|---|
| [server#7403 Play Deezer hi-res tracks at their real sample rate and bit depth](https://github.com/music-assistant/server/pull/7403) | M | ready to merge | needs maintainer attention | GPT ok, Sage ok; no confirmed problems; CI green; first-time contributor so no auto-approval |
| [server#7404 Fix missing search_name indexes on upgraded libraries](https://github.com/music-assistant/server/pull/7404) | M | ready to merge | needs maintainer attention | GPT ok, Sage ok; no confirmed problems; CI green; first-time contributor and core code, so no auto-approval |

<details><summary>server#7403 review detail (team only)</summary>

- Deezer provider reads sample rate, bit depth and channels from the FLAC STREAMINFO of the first 2 KB (Range request, decrypted with the existing Blowfish helper, cached 7 days keyed on file size), falling back to the 44.1/16 default on any failure. I checked the bit layout in `parse_flac_streaminfo` (`helpers.py`, bytes 18 to 26) and that chunk 0 is decrypted like the existing stream code (`streaming.py:353`). Merges cleanly onto dev, not behind. Blast radius: provider-only, no shared code. Posted: [review](https://github.com/music-assistant/server/pull/7403#pullrequestreview-5799061432).
- **GPT:** docstring of `_get_flac_streaminfo` too long (`streaming.py:154`): confirmed as minor.
- **Sage:** root-cause point (core builds its buffer from the declared rate, so the fix belongs in core, `streaming.py:132`): **rejected** as a blocking problem. Providers declare their format in `StreamDetails` and Deezer's API gives no resolution; whether core should probe instead is a design call for maintainers. Docstring: confirmed as minor.
- **For maintainers (unproven, not a finding):** one extra request to the audio CDN plus decrypting 2 KB per uncached FLAC track (cached 7 days, only three header numbers kept). Worth a glance against the usage policy on re-fetching.
- **Claude minor, not posted:** the 10 s probe timeout can delay track start on a slow CDN cache miss.
- Ready-to-post comment for the docstring:

```
Minor: the docstring of `_get_flac_streaminfo` lists parameters and explains how it works. For a private method one line is enough, e.g. "Return (sample_rate, bit_depth, channels) from the track's FLAC header, or None."
```
</details>

<details><summary>server#7404 review detail (team only)</summary>

- Renames the `search_name` index to `<table>_search_name_idx` in `__create_database_indexes` (`database.py:631`) so `CREATE INDEX IF NOT EXISTS` no longer collides with an older `name_nocase_idx` on `name COLLATE NOCASE`. The statement is idempotent and runs at every startup; no schema version change; no other code references the old name. Merges cleanly onto dev, not behind. Posted: [review](https://github.com/music-assistant/server/pull/7404#pullrequestreview-5799061651).
- **GPT:** no findings.
- **Sage:** leaving the legacy `name_nocase_idx` behind (`database.py:633`): kept as **minor**, not a problem. Libraries created from current dev end up with two identical indexes on `search_name` (8 tables, extra write and storage cost), but the old `name COLLATE NOCASE` index may still serve `COLLATE NOCASE` queries, so dropping it blindly is not clearly safe. Maintainers may want a one-off migration step. PR description too long: **rejected**, the pr-checks bot passed it. Test complexity and the history-style comment: confirmed as minor.
- Ready-to-post comment:

```
Minor: this leaves the old `<table>_name_nocase_idx` in place. On libraries created from current dev that index is on `search_name`, so those installs now carry two identical indexes on all 8 tables. Consider a one-off step in the music migrations that drops it when its definition is on `search_name`.
```
</details>

## Previous run (09:45 UTC, Nov 6)

**Run:** 2026-11-06T09:45:02Z

- **Reviewed this run:** none. The only non-draft PR with an update since the last run was [server#7335](https://github.com/music-assistant/server/pull/7335), and that update was Bot-MArley's own review on an unchanged head (59b69b6). Draft updates (server#7368, #7369, frontend#3117) and new drafts (server#7397, #7401) are tracked but not reviewed.
- **Newly needs maintainer attention:** none. SLA state is unchanged from the previous run.
- **Auto-approved this run:** none.
- **Feedback posted this run:** none.
- **Reporter replies / 7-day reminders:** none new (frontend#3004, server#7124, server#7363 unchanged).
- **Schema collisions:** none new (earlier `API_SCHEMA_VERSION` collision between server#7359 and server#7375 unchanged).
- **Failures / notes:** leftover "Triage run" PR [pr-triage#410](https://github.com/music-assistant/pr-triage/pull/410) (open > 90 minutes) still open: closing it was refused again in this environment, so a maintainer needs to close it. No muted PRs.

## Previous run (08:45 UTC, Nov 6)

**Run:** 2026-11-06T08:45:23Z

- **Reviewed this run:** [server#7335](https://github.com/music-assistant/server/pull/7335) (Add Listenbrainz playlist provider; left draft, XL) and a recheck of [server#7363](https://github.com/music-assistant/server/pull/7363) (OzGav asked the author to look again; head unchanged).
- **Newly needs maintainer attention:** none. server#7335 is **not ready yet, waiting for author** (4 [PROBLEM]s, 1 missing-tests point). server#7363 stays ready to merge, needs maintainer attention.
- **Auto-approved this run:** none (server#7335 is a new provider).
- **Feedback posted this run:** [server#7335](https://github.com/music-assistant/server/pull/7335#pullrequestreview-5797972942) (COMMENTED, 4 inline comments).
- **Reporter replies / 7-day reminders:** none new (frontend#3004, server#7124, server#7363 unchanged).
- **Schema collisions:** none new (earlier `API_SCHEMA_VERSION` collision between server#7359 and server#7375 unchanged).
- **Failures / notes:** leftover "Triage run" PR [pr-triage#410](https://github.com/music-assistant/pr-triage/pull/410) (open > 90 minutes) could not be closed: the environment refused it, so a maintainer needs to close it. No muted PRs. Other updates since the last run (server#7402, frontend#3118, server#7367) were Bot-MArley reviews or label changes only.

### Updated this run

| PR | size | verdict | status | notes |
|---|---|---|---|---|
| [server#7335 Add Listenbrainz playlist provider](https://github.com/music-assistant/server/pull/7335) | XL | not ready yet | waiting for author | GPT ok, Sage ok; new provider, so never auto-approved; no human reviews |

<details><summary>server#7335 review detail (team only)</summary>

- New `listenbrainz` provider (+1729): system-generated playlists, tracks resolved via MusicBrainz URLs or per-provider search. Posted: [review](https://github.com/music-assistant/server/pull/7335#pullrequestreview-5797972942). Blast radius: no shared code changed (only `translations/en.json`).
- **Posted [PROBLEM]s:** `parse_track` KeyError on optional JSPF fields (`parsers.py:80`; also GPT "critical", downgraded because I could not confirm LB omits the fields, so treat as unproven robustness gap); no miss cache / `SearchIncomplete` guard / low request priority, copied from Last.fm without its safeguards (`playlists.py:83`); playlists only in memory, empty after restart until the first full refresh (`playlists.py:135`); test asserts on `mass.music.search` while code calls `mass.music.tracks.search` (`test_playlist.py:295`); missing tests for the artist check and a refresh with real tracks.
- **GPT:** cache never expires (`playlists.py:177`): **rejected**, in-memory only, cleared on restart, no plausible failure. Parser KeyError: confirmed as problem. Docstring: minor.
- **Sage:** cross-provider reach into MusicBrainz (`playlists.py:281`): **rejected**, `lastfm_recommendations` does the same import. In-memory caches: confirmed (same as above). N+1 with no negative cache: confirmed (same as above). Minor: duplicated Last.fm resolver, log-and-reraise in `api_client.py`, docstring style.
- **Claude minor, not posted:** `refresh` catches no network errors; setup flow does not validate the username; `quote()` the username in the URL; `mappings[0]` may be an unavailable provider; `_streaming_track_providers` filters on `LIBRARY_TRACKS` not `SEARCH` and returns `list[Any]`; no `translation_key` on the scheduled task; `strings.json` lacks `manifest.description`; `documentation` empty; library-track cache entries may outlive a deleted track; `_search_result_matches` sits above the class with a long private docstring; comments restating code; several tests are brittle or unused (`hash()` timestamps, log text asserts, `hasattr` check).
</details>

<details><summary>server#7363 note (team only)</summary>

OzGav asked fmunkes (the author) at 08:21Z to take another look; no new point. OzGav's approval is of an older commit (`approved before latest changes`). Verdict unchanged.
</details>

## Previous run (07:44 UTC, Nov 6)

**Run:** 2026-11-06T07:44:42Z

- **Reviewed this run:** [server#7402](https://github.com/music-assistant/server/pull/7402) (new, S), [frontend#3118](https://github.com/music-assistant/frontend/pull/3118) (new, M), [server#7363](https://github.com/music-assistant/server/pull/7363) (new head cb5c972, dev merge) and [server#7377](https://github.com/music-assistant/server/pull/7377) (new head 9ecb73d, XL). [home-assistant-addon#50](https://github.com/music-assistant/home-assistant-addon/pull/50) only got a quote-reply from the author; head and verdict unchanged.
- **Newly needs maintainer attention:** server#7402, frontend#3118 (both ready to merge, no human review yet). server#7377 moves from waiting for author to **ready to merge, needs maintainer attention**: all earlier points are addressed on 9ecb73d, and the author asks the maintainers to confirm the usage-policy reading (in-memory decryption with the user's own license, `-readrate`). server#7363: OzGav's approval is on the previous commit (the head is the dev merge he asked for), so "approved before latest changes".
- **Auto-approved this run:** none (server#7402 and server#7377 are from first-time contributors; frontend has no auto-approval).
- **Feedback posted this run:** [server#7402](https://github.com/music-assistant/server/pull/7402#pullrequestreview-5797232673), [server#7363](https://github.com/music-assistant/server/pull/7363#pullrequestreview-5797232755), [frontend#3118](https://github.com/music-assistant/frontend/pull/3118#pullrequestreview-5797233085) (all COMMENTED, no requested changes). server#7377 already had a Bot-MArley review on its head, so nothing new.
- **Reporter replies / 7-day reminders:** none new (checked team-authored PRs; frontend#3004, server#7124, server#7363 unchanged).
- **Schema collisions:** none new (earlier `API_SCHEMA_VERSION` collision between server#7359 and server#7375 unchanged). None of this run's PRs change a schema constant.
- **Failures / notes:** leftover "Triage run" PR [pr-triage#410](https://github.com/music-assistant/pr-triage/pull/410) (open > 90 minutes) could not be closed: the attempt was refused by the environment, so a maintainer needs to close it. No muted PRs.

### Updated this run

| PR | size | verdict | status | notes |
|---|---|---|---|---|
| [server#7402 Squeezelite: report the player names set in Music Assistant to the clients](https://github.com/music-assistant/server/pull/7402) | S | ready to merge | needs maintainer attention | GPT ok, Sage ok, no findings; tested on real Squeezebox Radio / JiveLite; first-time contributor so no auto-approval; needs the new-feature label |
| [frontend#3118 Use shared SVG icons for explicit content badges](https://github.com/music-assistant/frontend/pull/3118) | M | ready to merge | needs maintainer attention | spec backlog#242 (related); 4 minors only; before/after screenshots present; CI green |
| [server#7363 Start at 0:00 when seeking to the start of an audiobook or episode](https://github.com/music-assistant/server/pull/7363) | L | ready to merge, `backport` | needs maintainer attention | head is a dev merge; `approved before latest changes` (OzGav, cb784fa); GPT ok, Sage ok, no findings |
| [server#7377 Play the live Apple Music radio stations](https://github.com/music-assistant/server/pull/7377) | XL | ready to merge | needs maintainer attention | no confirmed problems on 9ecb73d; no maintainer review yet; usage-policy confirmation requested by author |

<details><summary>server#7377 review detail (team only)</summary>

- All Bot-MArley points from earlier heads are addressed on 9ecb73d (including the refused-renewal restart loop, now a 60 s `_refused` block). No Team member has an open point. Hardware: online-service provider, author tested ~80 min on a Sonos Port and disclosed two short stutters and known limits (restart after a long outage, pause sent directly to Sonos).
- **GPT:** `PARSED_ITEM_CACHE_CHECKSUM` not bumped (`constants.py:55`, `parsers.py:371`): **minor**, only an old cached live station id could still say `is_dynamic=True`, and live stations were not reachable before. `parse_master_playlist` should use `parse_m3u` (`live_radio.py:92`): **rejected**, it needs the bandwidth value and the parser is a dozen lines. `_update_stream_metadata` docstring: minor.
- **Sage:** `live_monitor.py:44` diagnostics layer too heavy: **minor** (optional; consider plain debug logging). PR description has extra sections: rejected as a finding. `_CDN_HEADERS` duplicates `decryption_headers`: minor.
- **Claude, minor (not posted):** `_stream_segments` needs `noqa: PLR0915` (~115 lines); a stop then replay within 120 s resumes a few segments behind live.

```
[Minor] `PARSED_ITEM_CACHE_CHECKSUM` ("artist_fallback_v1") wasn't bumped although `parse_station` now sets `is_dynamic` from `isLive`; bumping it avoids stale cached stations.
```
</details>

<details><summary>server#7402 review detail (team only)</summary>

- +28/-0 in `squeezelite/provider.py` and its test: `loaded_in_mass` sets `slimproto.cli.display_name_lookup`; the private method sits below the public ones. aioslimproto 3.3.0 is already pinned. No schema, data or usage-policy impact. CI green. Human reviews: none. Posted: [review](https://github.com/music-assistant/server/pull/7402#pullrequestreview-5797232673).
- GPT and Sage: ok, no findings. Minor, not posted: test docstring is a bit long.
</details>

<details><summary>frontend#3118 review detail (team only)</summary>

- Five components and the shared `ExplicitBadge`/`ExplicitIcon` now use one SVG (custom properties for the colors); +235/-64, about 130 lines tests. Related spec: backlog#242 (mdi to lucide), not applicable as the shared custom SVG is used. Human reviews: none. Posted: [review](https://github.com/music-assistant/frontend/pull/3118#pullrequestreview-5797233085).
- **GPT:** `ExplicitBadge.vue:28` scoped block could be Tailwind utilities: **minor** (parents override the same properties with utilities, so moving them has ordering pitfalls). **Sage:** scoped rule beats the hero utilities: **rejected**, Tailwind utilities are `!important` here.
- **Claude, minor (not posted):** repeated `scale-90` utility string in InfoHeader, ListviewItemTitle and PanelviewItem; redundant `aria-hidden="false"` in PanelviewItem; tests pin Tailwind class names.
</details>

<details><summary>server#7363 note (team only)</summary>

- Head cb5c972 is a plain merge of dev (26 commits) after #7395; the PR's own diff is unchanged. OzGav approved cb784fa ("needs a careful rebase after #7395"), now done. Posted: [review](https://github.com/music-assistant/server/pull/7363#pullrequestreview-5797232755).
</details>

## Previous run (06:44 UTC, Nov 6)

**Run:** 2026-11-06T06:44:59Z

- **Reviewed this run:** [server#7377](https://github.com/music-assistant/server/pull/7377) (new head 4aa101b, XL), [server#7400](https://github.com/music-assistant/server/pull/7400) (new head bdb80b5) and [aioslimproto#581](https://github.com/music-assistant/aioslimproto/pull/581) (new head 5fbd08f). server#7398 only had my own earlier review as activity: head unchanged, findings reused.
- **Newly needs maintainer attention:** none new. [server#7377](https://github.com/music-assistant/server/pull/7377) is now **almost ready, waiting for author** (2 problems posted). server#7400 stays ready to merge; aioslimproto#581 stays almost ready (merge conflict, design decision pending). No new 🔴 SLA breaches; existing ones only count up.
- **Auto-approved this run:** none.
- **Feedback posted this run:** [server#7377](https://github.com/music-assistant/server/pull/7377#pullrequestreview-5796749462) (2 problems, review on head 4aa101b by Bot-MArley at 06:52Z). server#7400 and aioslimproto#581 already had a Bot-MArley review on their current heads, so nothing new was posted.
- **Reporter replies / 7-day reminders:** none new (frontend#3004, server#7124, server#7363 unchanged).
- **Schema collisions:** none (`API_SCHEMA_VERSION` collision between server#7359 and server#7375 from earlier runs is unchanged). server#7377 changes no schema constant.
- **Failures / notes:** the leftover "Triage run" PR [pr-triage#410](https://github.com/music-assistant/pr-triage/pull/410) (open > 90 minutes) could not be closed: this session's attempt was refused by the environment. A maintainer can close it. frontend#3115 and server#7396 left the open set and were dropped from state. No muted PRs.

### Updated this run

| PR | size | verdict | status | notes |
|---|---|---|---|---|
| [server#7377 Play the live Apple Music radio stations](https://github.com/music-assistant/server/pull/7377) | XL | almost ready | waiting for author | 2 problems posted; GPT ok, Sage ok; hardware not needed (online service); usage policy: no violation found for in-memory decryption with the user's own license |
| [server#7400 Squeezelite: start announcements on the small buffer](https://github.com/music-assistant/server/pull/7400) | S | ready to merge | needs maintainer attention | head bdb80b5 (merged with dev), same 9-line change; GPT ok, Sage ok, no findings |
| [aioslimproto#581 Let an application add its own routes to the CLI web server](https://github.com/music-assistant/aioslimproto/pull/581) | M | almost ready | needs maintainer attention | `merge conflict` (tests/cli_test.py), 14 behind main; routes now GET/HEAD only; design question to a maintainer still open |

<details><summary>server#7377 review detail (team only)</summary>

- Live Apple Music stations are listed first in the stations folder and streamed as one continuous Widevine-decrypted MP4 stream (in memory, paced with `-readrate`), with track titles shown once their audio plays. Merged with dev cleanly in my reading; the PR is in `providers/apple_music` only, nothing shared changes.
- **Human reviews:** jordiboehme (author) replied to earlier points; no Team member has an open point. Bot-MArley review on 4aa101b: [posted](https://github.com/music-assistant/server/pull/7377#pullrequestreview-5796749462).
- **Claude, confirmed (posted):**
  1. `[PROBLEM]` `live_radio.py:624`: a refused license renewal raises `UnplayableMediaError`, but the core's `_get_restarting_radio_media_stream` restarts on any `MusicAssistantError` with a fresh license, so the stream never ends if Apple grants the new one, and it can take the stream back from another device.
  2. `[PROBLEM]` (also Sage, confirmed) `live_radio.py:534`/`:549`: own `call_later` timers plus `player_queues.signal_update()` instead of `stream_metadata_update_callback`.
- **Claude, minor (not posted):** `_resume_sequence` also applies to a fresh play within 120 s (continues up to 2 minutes behind live); the "Widevine required, skip" comment in `recommendations.py:132` is stale now that live stations are supported; private helpers `_parse_emsg`/`_parse_id3`/`_syncsafe` sit above the public class (`live_radio.py:176-221`); `x-apple-renewal: true` is sent on the first license request too (`live_radio.py:660`); `live_decrypt.py:113` short `senc` subsample list silently falls back to whole-sample decryption; truncated boxes raise `IndexError`/`struct.error` instead of `UnsupportedEncryptionError`.
- **GPT:** problem at `live_radio.py:94` (use `parse_m3u` for the master playlist): **rejected**, `parse_m3u` returns `PlaylistItem`s without the bandwidth value this code needs, and the parser is a dozen lines.
- **Sage:** `live_monitor.py:44` diagnostics subsystem too heavy: minor, not posted. PR description has extra sections: rejected as a finding (the PR-description check bot already passes it).
- Ready-to-post minor comment:

```
[Minor] `_resume_sequence` also applies when a station is stopped and played again within 2 minutes, so it can continue up to 2 minutes behind live. Clearing `_resume` when a session ends because the consumer closed would keep it to restarts.
```
</details>

<details><summary>aioslimproto#581 review detail (team only)</summary>

- Head 5fbd08f restricts `extra_routes` to GET and HEAD and refuses `/jsonrpc.js` and `/cometd`. Tests match. The branch conflicts with main in `tests/cli_test.py` (needs a rebase); 14 behind.
- **GPT** critical (`cli.py:233`, `add_get` vs "every HTTP method"): **rejected as a code defect**, GET/HEAD only is the deliberate change in the latest commit and is in the docstring and tests; the stale PR description line "get every HTTP method" is already in the posted review. **Sage** problem (description mismatch): same point, already posted; minor extras (long description, docstring explains internals) stay on the dashboard.
- **Human reviews:** illright (not Team) objected to free-form `extra_routes`, the author replied; the author's design question to MarvinSchenkel is still unanswered. Posted: Bot-MArley review on 5fbd08f (no code changes requested).
- Verdict almost ready: rebase needed and the design call is a maintainer decision. `merge conflict` `behind main`.
</details>

## Previous run (04:44 UTC, Nov 6)

**Run:** 2026-11-06T04:44:37Z

- **Reviewed this run:** [server#7400](https://github.com/music-assistant/server/pull/7400) (new, S) and [server#7398](https://github.com/music-assistant/server/pull/7398) (new, M). [server#7363](https://github.com/music-assistant/server/pull/7363) and [server#7372](https://github.com/music-assistant/server/pull/7372) only had non-code activity: heads unchanged, findings reused. 141 open PRs checked (77 non-draft); no retries due.
- **Newly needs maintainer attention:** [server#7400](https://github.com/music-assistant/server/pull/7400) (ready to merge), [server#7398](https://github.com/music-assistant/server/pull/7398) (ready to merge), and server#7363 is now **maintainer approved (OzGav, current head), ready to merge**. No new 🔴 SLA breaches; existing 🔴 and 🟡 unchanged apart from the days counting up.
- **Auto-approved this run:** none. server#7400 is by a first-time contributor and touches squeezelite; server#7398 changes tests outside a single provider.
- **Feedback posted this run:** [server#7400](https://github.com/music-assistant/server/pull/7400#pullrequestreview-5795855819) and [server#7398](https://github.com/music-assistant/server/pull/7398#pullrequestreview-5795855809), neither with requested changes.
- **Reporter replies / 7-day reminders:** none new (server#7363, frontend#3004, server#7124 checked; unchanged).
- **Schema collisions:** none.
- **Failures / notes:** a leftover "Triage run 2026-11-06T02:44Z" PR ([pr-triage#410](https://github.com/music-assistant/pr-triage/pull/410), open for more than 90 minutes, state identical to main) should be closed; this session's attempt to close it was refused by the environment, so it is still open. A maintainer can close it. No muted PRs.

### Updated this run

| PR | size | verdict | status | notes |
|---|---|---|---|---|
| [server#7400 Squeezelite: start announcements on the small buffer](https://github.com/music-assistant/server/pull/7400) | S | ready to merge | needs maintainer attention (since 2026-11-06) | 1 minor (duplicate comment); GPT ok, Sage ok; CI green (`Verify`, the PR-description check, fails on an unticked checklist item); hardware test confirmed (Squeezebox Radio, JiveLite, SqueezePlay) |
| [server#7398 Add regression tests for the image loader, ingress sign-in and playlist writes](https://github.com/music-assistant/server/pull/7398) | M | ready to merge | needs maintainer attention (since 2026-11-06) | tests only; 1 minor; GPT ok, Sage ok; CI green |
| [server#7363 Start at 0:00 when seeking to the start of an audiobook or episode](https://github.com/music-assistant/server/pull/7363) | M | ready to merge, `backport` | needs maintainer attention (since 2026-11-06) | maintainer approved, ready to merge (OzGav approved cb784fa) |

<details><summary>server#7400 review detail (team only)</summary>

- Adds `MediaType.ANNOUNCEMENT` to the low-latency buffer choice in `squeezelite/player.py` and to the parametrized test. Merges cleanly onto dev.
- **Human reviews:** none. Open points: none. Hardware: the author says it was tested on a Squeezebox Radio, JiveLite on piCorePlayer and SqueezePlay, counts as confirmed.
- Blast radius: only the announcement branch of `_handle_play_url_for_slimplayer` changes; line 262 already special-cases announcements. Unproven: whether a very small buffer affects start sync when an announcement targets a sync group; not a finding.
- Minor (not posted), confirmed by GPT and Sage: the comment at `player.py:521` repeats the one above it. Ready-to-post comment:

```
[Minor] The comment on line 521 repeats the one above `low_latency_stream`. You can drop it.
```
- Posted: [review](https://github.com/music-assistant/server/pull/7400#pullrequestreview-5795855819).
</details>

<details><summary>server#7398 review detail (team only)</summary>

- Tests only (4 files, +154). All helpers and constants the new tests use exist on the merged tree (`_ready_hass_provider(details=...)`, `HASSIO_SUPERVISOR_IP`, `_get_ha_link`, `_fake_track`, `_mapping`, `_playlist`).
- **Human reviews:** none. Open points: none.
- Minor (not posted), Sage, confirmed: the `http_crlf` x `resolved` case in `tests/helpers/test_images.py:413` overlaps the existing `test_provider_resolved_url_with_control_chars_is_not_fetched`. GPT found nothing.
- Posted: [review](https://github.com/music-assistant/server/pull/7398#pullrequestreview-5795855809).
</details>

<details><summary>server#7363 maintainer approval (team only)</summary>

- OzGav approved the current head cb784fa on 2026-11-06. Bot-MArley's earlier review had no requested changes. Everything else is as in the earlier entry below. Maintainers merge what they approve.
</details>

## Previous run (00:44 UTC, Nov 6)
**Run:** 2026-11-06T00:44:49Z

- **Reviewed this run:** [server#7396](https://github.com/music-assistant/server/pull/7396) (new, S). [server#7143](https://github.com/music-assistant/server/pull/7143) and [server#7371](https://github.com/music-assistant/server/pull/7371) only had comments (the author's hardware reply; Bot-MArley's own review): head unchanged, findings reused, verdict kept. 143 open PRs checked; no retries due.
- **Newly needs maintainer attention:** [server#7396](https://github.com/music-assistant/server/pull/7396) (almost ready, see the question below). No new 🔴 SLA breaches; existing 🔴 and 🟡 unchanged apart from the days counting up.
- **Auto-approved this run:** none. server#7396 meets the mechanical rules (single provider `mcp_server`, S, Team author, GPT ok, Sage ok, CI green) but a spec question is open, so it was not approved.
- **Feedback posted this run:** [server#7396](https://github.com/music-assistant/server/pull/7396#pullrequestreview-5794217330), no requested changes.
- **Reporter replies / 7-day reminders:** none new (server#7363, Boisti13 thanked the author, is recorded and unchanged).
- **Schema collisions:** none.
- **Dropped from state:** server#7382 and server#7389 (no longer open).
- **Hardware test:** [server#7143](https://github.com/music-assistant/server/pull/7143#issuecomment-6672954606): the author says it was tested on real Echo Dot 5th gens, so `hardware_test` is now `confirmed`. The posted [PROBLEM] (resume re-anchor) is still open, so it stays almost ready, waiting for author.
- **Question for a maintainer on server#7396:** the linked backlog#382 names the `_meta` key `home-assistant.io/user_id` and asks to agree the key with the HA team. The PR switches to `io.home-assistant/user_id`, citing home-assistant/core#190779, which I can't read. Please confirm the key is agreed and update the issue. Posted as a note on the PR.
- **Failures / notes:** none. No muted PRs.

### Updated this run

| PR | size | verdict | status | notes |
|---|---|---|---|---|
| [server#7396 Use the reverse-DNS _meta key for the Home Assistant user in MCP tool calls](https://github.com/music-assistant/server/pull/7396) | S | almost ready | needs maintainer attention (since 2026-11-06) | 0 findings; GPT ok, Sage ok; CI green; merges cleanly; spec question open (backlog#382 names the old key) |
| [server#7143 Correct the Alexa player's position from the Echo's own reports](https://github.com/music-assistant/server/pull/7143) | L | almost ready | waiting for author | hardware test `confirmed` (author, 2026-11-06); 1 posted problem still open |

<details><summary>server#7396 review detail (team only)</summary>

- Changes `META_HA_USER_ID` to `io.home-assistant/user_id` and makes the impersonation test send the literal key. 4 lines added, 3 removed, merges cleanly onto dev.
- **Human reviews:** none. Open points: none. Copilot: approval recommended, no issues.
- Blast radius: the constant is read only at `mcp_server/auth.py:109` and used in the tests (`test_mcp_server.py:411,474,506`), all through the constant. No other use of the old string in the tree.
- Spec (backlog#382, HA core side, mostly not applicable to this PR): the spec names the old key. Open question above. Review per model: Claude none, GPT ok (none), Sage ok (none). Posted: [review](https://github.com/music-assistant/server/pull/7396#pullrequestreview-5794217330).
</details>

<details><summary>server#7143 hardware test update (team only)</summary>

- The author replied under the bot's question that everything was tested on real Echo Dot 5th gens ([comment](https://github.com/music-assistant/server/pull/7143#issuecomment-6672954606)). Counts as confirmed. Everything else is as in the previous entry below.
</details>

## Previous run (23:44 UTC, Nov 5)
**Run:** 2026-11-05T23:44:43Z

- **Reviewed this run:** [server#7389](https://github.com/music-assistant/server/pull/7389) (out of draft, S), [server#7382](https://github.com/music-assistant/server/pull/7382) (out of draft, L) and [server#7371](https://github.com/music-assistant/server/pull/7371) (new head a310c2a, L). server#7393 only had Bot-MArley's own review since the last run: not re-reviewed, verdict kept.
- **Newly needs maintainer attention:** [server#7389](https://github.com/music-assistant/server/pull/7389): **ready to merge** (GPT ok, Sage ok, CI green, merges cleanly). [server#7382](https://github.com/music-assistant/server/pull/7382): almost ready, see the open question below. No new 🔴 SLA breaches; existing 🔴 and 🟡 unchanged apart from the days counting up (reporter reply on server#6912 is still the oldest, since 2026-10-13).
- **Auto-approved this run:** none (all three change core controllers or a player provider with a changed dependency; authors are Team members but the provider-only rule is not met).
- **Feedback posted this run:** [server#7389](https://github.com/music-assistant/server/pull/7389#pullrequestreview-5793787141), [server#7382](https://github.com/music-assistant/server/pull/7382#pullrequestreview-5793787378) and [server#7371](https://github.com/music-assistant/server/pull/7371#pullrequestreview-5793787836), none with requested changes.
- **Reporter replies / 7-day reminders:** none new. Recorded earlier and unchanged: server#7363 (Boisti13 thanked the author), server#7152 (reporter cannot test until next week), server#6912 and frontend#3004 (reporters waiting on the PR authors).
- **Schema collisions:** none; none of the three PRs changes a schema constant. server#7371 changes a manifest requirement (`aiosendspin` 10.3.0).
- **Dropped from state:** server#7381 (merged or closed).
- **Failures / notes:** none. No muted PRs. Dispatch slip: I gave the GPT review for server#7371 the issue number of Sendspin/backlog#86 as if it were music-assistant/backlog#86, so GPT's one "problem" (missing ownership/sharing spec) is rejected. **Question for a maintainer on server#7382:** does `ErrorResultMessage.data` (first sent on the wire by this PR) need an `API_SCHEMA_VERSION` bump? The constant's comment says to bump for a new model field sent to clients and not for things only the bundled frontend uses; Copilot raised it and the author decided on no bump. Left to the team, not posted.

### Updated this run

| PR | size | verdict | status | notes |
|---|---|---|---|---|
| [server#7389 Let new models sort fields and listing types land without failing the server](https://github.com/music-assistant/server/pull/7389) | S | ready to merge | needs maintainer attention (since 2026-11-05) | 0 problems, 1 minor; GPT ok, Sage ok; CI green; merges cleanly |
| [server#7382 Tell which player holds Spotify instead of waiting 15 seconds](https://github.com/music-assistant/server/pull/7382) | L | almost ready | needs maintainer attention (since 2026-11-05) | 0 problems, 2 minors; open schema question; GPT ok, Sage ok; CI green; Copilot critical thread answered by the author |
| [server#7371 Pair Sendspin players on the Home Assistant host with their local token](https://github.com/music-assistant/server/pull/7371) | L | almost ready | needs maintainer attention (since 2026-11-04) | `behind dev` (8); open maintainer point (arturpragacz, changes requested on 3f8bc2d, author replied); hardware test `asked`, not confirmed; GPT ok, Sage ok |

<details><summary>server#7389 review detail (team only)</summary>

- Loosens the server tests so a new `SortField` or `ListingType` in a models release no longer fails the suite, and `music/sort_options` raises `InvalidDataError` for a listing without a row. Merges cleanly; no schema change.
- **Human reviews:** none. Open points: none.
- Blast radius: the other users of `LISTING_SORT_OPTIONS` and `SORT_FIELD_DEFINITIONS` (`listing.py:71`, `sorting.py:236`, `media/base.py:2772`) index with hard-coded listings and fields. Safe because every caller passes a listing or field the server defines; the removed test only guarded the enum-wide coverage.
- Review per model: Claude 1 minor (the same explanation is repeated in comments, README and test docstrings, and existing one-line comments in `sorting.py` were rewritten). GPT ok, no findings. Sage ok: same comment point, **confirmed** (minor). The edited tests keep an equivalent check (defined fields equal offered fields), so no hidden regression.
- Minor, ready to post:

```
[minor] Keep the note about models enum members in one place (the README) and leave the existing one-line comments on `SORT_FIELD_DEFINITIONS` and `LISTING_SORT_OPTIONS` as they were.
```
</details>

<details><summary>server#7382 review detail (team only)</summary>

- Another player's realtime playback holding a provider's only stream slot now refuses a start at once with `ProviderStreamHeldError` (a `ProviderStreamLimitError`), naming the player when the caller may control it, instead of waiting out the budget. The error carries `data` to API clients. Merges cleanly.
- **Human reviews:** Team author marcelveldt answered all Copilot threads. Open points from people: none. Copilot's open critical (skip window, [thread](https://github.com/music-assistant/server/pull/7382#discussion_r4487334361)) was answered by the author; the 2026-11-04 critical-gate comment is still on the PR.
- Blast radius: callers of `get_audio_buffer` and the limit error (`player_queues/controller.py:1341,1737`, `streams/controller.py:950`, `streams/audio.py:1616,1909,4722,4725`) all use `isinstance(…, ProviderStreamLimitError)`. Safe because the new error subclasses it and the refusal runs only on the last-resort pass and not for an item resuming from its own buffer (`audio.py:3986-4010`).
- Review per model: Claude 2 minors. GPT ok: private docstrings with parameter lists (`_held_stream_slots`, `_full_provider`), **confirmed** (minor, same as mine). Sage ok: `API_SCHEMA_VERSION` bump for `ErrorResultMessage.data`, **already raised by Copilot** ([thread](https://github.com/music-assistant/server/pull/7382#discussion_r4474710704)) and answered by the author; left as an open question, not posted.
- Other minor: `refuse_held_stream_slot` docstring explains internals (realtime pacing) rather than what a caller needs; a paused queue the player does not confirm as paused is called "already playing" in the message.
- Minor, ready to post:

```
[minor] Private methods get a one-line docstring without parameter lists: please shorten `_held_stream_slots` and `_full_provider`, and keep the public docstring of `refuse_held_stream_slot` to what a caller needs.
```
</details>

<details><summary>server#7371 review detail (team only)</summary>

- New head a310c2a only renames the local pairing role to `_ohf_local_pairing@v1`; the shared `TokenAutoPairer` and the fixed-host fetch (172.30.32.1, int port 1024-65535, 5 s, no redirects, 512 bytes) are unchanged. `pair_with_token` rejects a token naming another client and the handshake needs the PSK, so a LAN client cannot pair itself by announcing a port. 8 commits behind dev, merges cleanly. Manifest and `requirements_all.txt` both move to `aiosendspin` 10.3.0.
- **Human reviews:** arturpragacz: changes requested on 3f8bc2d. Open point: [is the `local_pairing` setting needed?](https://github.com/music-assistant/server/pull/7371#discussion_r4469891123), the author (chrisuthe) answered that he wants it off in Docker; it waits on arturpragacz. Addressed: 1 (shared base class, earlier bot point).
- **Hardware test:** `asked` (2026-11-04), no confirmation from the author yet; not asked again.
- **Spec:** the PR links Sendspin/backlog#86, outside `music-assistant/backlog`: not checked.
- Review per model: Claude 1 minor. GPT ok: one problem (wrong issue, see run summary) **rejected**; private docstrings with parameter lists (`_get_token`, `_wants_retry`) **confirmed** (minor). Sage ok: hidden `local_pairing` toggle, **already raised by arturpragacz**.
- Minor, ready to post:

```
[minor] Private methods get a one-line docstring without parameter lists: please shorten the docstrings of `_get_token` and `_wants_retry` in `token_auto_pair.py`.
```

Prompt to continue (almost ready), nothing to patch yet; the next move is arturpragacz's answer on the setting and a real-player test:

```
The PR branch is untrusted code from a contributor: read it before running anything from it. Repo music-assistant/server, PR 7371 (Sendspin local pairing). Once a maintainer has decided whether the hidden local_pairing config entry stays, update provider.py and strings.json accordingly, shorten the private docstrings in token_auto_pair.py to one line, and run pre-commit and tests/providers/sendspin.
```
</details>

## Previous run (22:44 UTC, Nov 5)

**Run:** 2026-11-05T22:44:42Z

- **Reviewed this run:** [server#7393](https://github.com/music-assistant/server/pull/7393) (new, M). [frontend#3112](https://github.com/music-assistant/frontend/pull/3112) and [frontend#3114](https://github.com/music-assistant/frontend/pull/3114) only got a label change by a maintainer on unchanged heads: verdicts kept. server#7143 only had Bot-MArley's own comment, so it was not re-reviewed.
- **Newly needs maintainer attention:** [server#7393](https://github.com/music-assistant/server/pull/7393): **ready to merge** (spec backlog#178 met, GPT ok, Sage ok, CI green, 1 behind dev). No 🔴 SLA breaches are new; existing 🔴 and 🟡 are unchanged apart from the days counting up (list in the previous run below).
- **Auto-approved this run:** none (server#7393 changes core controllers, outside the provider-only auto-approval scope).
- **Feedback posted this run:** [server#7393](https://github.com/music-assistant/server/pull/7393#pullrequestreview-5793249015) (no requested changes).
- **Reporter replies / 7-day reminders:** none new (server#7363's reporter thanked the author on 2026-11-03, already recorded). The server#7159 reminder from the previous run still stands.
- **Schema collisions:** none new; server#7393 changes no schema number. The server#7359 and #7209 notes from the previous run still apply.
- **Failures / notes:** none. No muted PRs. The Question for a maintainer on frontend#3112 (`MIN_SERVER_SCHEMA_VERSION`) from the previous run is still open.

### Updated this run

| PR | size | verdict | status | notes |
|---|---|---|---|---|
| [server#7393 Keep disliked genres out of radio, mixes and autoplay](https://github.com/music-assistant/server/pull/7393) | M | ready to merge | needs maintainer attention (since 2026-11-05) | `behind dev` (1); spec 2/2; 0 problems, 2 minors; GPT ok, Sage ok; CI green |

<details><summary>server#7393 review detail (team only)</summary>

- Disliked genres now filter dynamic playlists, radio and Autoplay: `in_disliked_genres` looks up only the batch's genre links (own links, else album links via EXISTS), library tracks and provider tracks mapped to library tracks. `_collect_genre_ids` drops disliked seed genres, with the random library mix as fallback. Merges cleanly; no schema or migration change.
- **Human reviews:** none. Open points: none.
- **Spec** ([backlog#178](https://github.com/music-assistant/backlog/issues/178)): per-batch lookup of the candidates' genre links instead of reading a whole genre: met (`favorites.py` `in_disliked_genres`); library tracks and provider tracks that map to a library track first: met (`_library_track_candidates`). Frontend dislike action: a suggestion to check, not a requirement of this PR. Nothing beyond the spec.
- Blast radius: all callers of `without_disliked_tracks` (`playback_tracker.py:559`, `managed_pool.py:269`, `queue_loader.py:751,783`) go through the one function and only gain the genre check; tests mock `in_disliked_genres`. Safe because the new filter only removes tracks of genres the user disliked.
- Review per model: Claude 0 critical / 0 problem / 0 minor. GPT ok: private docstring of `_library_track_candidates` is longer than one line, **confirmed** (minor). Sage ok: same docstring point (same finding, [`favorites.py:364`](https://github.com/music-assistant/server/pull/7393/files)) and the multi-line rewrite of the private `_collect_genre_ids` docstring ([`autoplay.py:201`](https://github.com/music-assistant/server/pull/7393/files)), both **confirmed** (minor).
- Minor, ready to post:

```
[minor] Private methods get a one-line docstring: please shorten the docstring of `_library_track_candidates` and keep the one-line docstring of `_collect_genre_ids` (fold the disliked-genres note into it, or an inline comment).
```
</details>

## Previous run (21:44 UTC, Nov 5)

**Run:** 2026-11-05T21:44:44Z

- **Reviewed this run:** [home-assistant-addon#50](https://github.com/music-assistant/home-assistant-addon/pull/50) (S), [server#7143](https://github.com/music-assistant/server/pull/7143) (L, out of draft), [frontend#3112](https://github.com/music-assistant/frontend/pull/3112) (L, new head and an approval) and [frontend#3015](https://github.com/music-assistant/frontend/pull/3015) (L, out of draft, split done). server#7375, #7376 and #7379 left the open set (merged) and were dropped from state; frontend#3117 is a new draft (not reviewed).
- **Newly needs maintainer attention:**
  - [frontend#3015](https://github.com/music-assistant/frontend/pull/3015): **ready to merge**; all earlier points are fixed and its server prerequisites (server#7376, models#456) are merged.
  - [home-assistant-addon#50](https://github.com/music-assistant/home-assistant-addon/pull/50): **ready to merge**; only a stale PR description left (minor).
  - [frontend#3112](https://github.com/music-assistant/frontend/pull/3112): **maintainer approved** (pierosavi on the current head); its backend (server#7375) is merged. One posted [PROBLEM] about `MIN_SERVER_SCHEMA_VERSION` is still open, see the question below.
- **🔴 SLA breaches (>7 days, no new ones this run; days only count up):** aioslimproto#558 (36d), aioslimproto#581 (21d), frontend#3004 (20d), frontend#3033 (16d), server#7076 (16d), server#7124 (14d), frontend#2710 (14d), server#6948 (14d), frontend#3035 (12d), frontend#3040 (11d), frontend#3049 (11d), frontend#3050 (11d), frontend#2809 (10d), server#7235 (9d), frontend#3014 (8d), frontend#3072 (7d). 🟡 (5–7d): server#7201 (6d), server#7312 (5d), server#7224 (5d), server#7308 (5d).
- **Auto-approved this run:** none. frontend#3015 and home-assistant-addon#50 have no auto-approval path (only bot bumps outside server); server#7143 is a player provider change and not ready (hardware test asked).
- **Feedback posted this run:** a [hardware-test question](https://github.com/music-assistant/server/pull/7143#issuecomment-6670436078) on server#7143 (Alexa is a player provider; the body only ticks "tested locally"). No new reviews: each of the four heads already has Bot-MArley's review or thread replies (server#7143 [review](https://github.com/music-assistant/server/pull/7143#pullrequestreview-5791947644), frontend#3112 [review](https://github.com/music-assistant/frontend/pull/3112#pullrequestreview-5791948735), home-assistant-addon#50 and frontend#3015 thread replies from the responder), and nothing new was confirmed beyond them.
- **Reporter replies / 7-day reminders:** none new (replies already recorded for server#7363, #6912, #7152, #7115 and frontend#3004). Reminder: [server#7159](https://github.com/music-assistant/server/pull/7159) (MarvinSchenkel, draft) asked the reporter on support#6847 on 2026-10-22 and nobody has replied for 14 days.
- **Schema collisions:** server#7375 merged, so `API_SCHEMA_VERSION` on dev is now 103 and [server#7359](https://github.com/music-assistant/server/pull/7359) (also sets 103) loses its bump: it needs 104 if it still needs one. server#7209 sets 102, below dev as well. Maintainers only; nothing posted on the PRs.
- **Question for a maintainer (not acted on):** the posted [PROBLEM] on frontend#3112 asks to raise `MIN_SERVER_SCHEMA_VERSION` to 103, but the repo rule is to raise it when the *previous stable* server would break, and stable's `API_SCHEMA_VERSION` is 65, far below the current minimum of 102. By that rule the point may not apply (and the same reading rejects the equivalent finding on frontend#3015). Please decide whether it stands.
- **Failures / notes:** none. No muted PRs. CI on server#7143: `test` and `pytest (3/3)` failed on `tests/providers/playlist_metadata/test_ai.py::test_an_unreachable_engine_is_retried_far_longer`, outside the PR's files (looks unrelated). home-assistant-addon#50 has no CI configured.

### Updated this run (supersedes the same PRs below)

| PR | size | verdict | status | notes |
|---|---|---|---|---|
| [frontend#3015 Add artist shelf counts and release-date sorting](https://github.com/music-assistant/frontend/pull/3015) | L | ready to merge | needs maintainer attention (since 2026-11-05) | `behind main` (9); 0 problems, 3 minors; GPT ok (0), Sage ok (2 rejected, 2 minor confirmed); CI green; clean merge |
| [home-assistant-addon#50 addons: map serial devices into the add-on container](https://github.com/music-assistant/home-assistant-addon/pull/50) | S | ready to merge | needs maintainer attention | `behind main` (1); dev add-on only now; GPT ok, Sage ok; 1 minor (description) |
| [frontend#3112 Let admins view the statistics of other or all users](https://github.com/music-assistant/frontend/pull/3112) | L | almost ready | needs maintainer attention | `maintainer approved` (pierosavi on e772877), backend merged; 1 posted problem open (MIN_SERVER_SCHEMA_VERSION, see question); CI green |
| [server#7143 Correct the Alexa player's position from the Echo's own reports](https://github.com/music-assistant/server/pull/7143) | L | almost ready | waiting for author | out of draft; 1 posted problem (resume re-anchor); hardware test `asked`; CI red on an unrelated test |

<details><summary>frontend#3015 review detail (team only)</summary>

- Shelves request the 50 newest albums and singles/EPs per source with `sort_field=release_date` and the matching `*_count` commands for "View all (N)". Appears on and discography are capped at 50 too. Command names and arguments match the server on dev (`artist_*_count`, `discography_count`, `release_date` sort from server#7376); the server's default order for appears on and discography is newest first, so the cap keeps the right 50.
- **Human reviews:** none besides the author (dmoo500). Earlier bot threads were answered and resolved by the responder on c67b891. Open points: none.
- **Spec:** no backlog link in the body any more; seeded random sorting (backlog#348) moved to [frontend#3113](https://github.com/music-assistant/frontend/pull/3113). Earlier asks all done: split, server prerequisites merged, before/after screenshots in the body.
- Blast radius: `useRowRequests` gained `fetchOnceValue` and scope-disposal cleanup, `fetchOnce` keeps its behavior (`orDefault(..., [])`); other callers of `useRowRequests` unaffected. `refetchOnLibraryChange` prefixes match the new keys (`releases`, `release_count:`, `*_count`).
- Review per model: Claude 0 critical / 0 problem / 3 minor. GPT ok, no findings. Sage ok: MIN_SERVER_SCHEMA_VERSION **rejected** (stable is 65, MIN already 102); request fan-out (albums and singles now each need a list and a count request) **rejected** as a problem: it follows from the 50-cap design, the test rename is intentional, and the calls go to the local server; stale comment at `useArtistRowData.ts:51` **confirmed** (minor); two disposal/fallback paths **confirmed** (minor).
- Minor, ready to post:

```
[minor] The comment "two rows fed by the same source share one request" (and the doc comment at line 38) is no longer true: albums and singles now load under `releases:albums` and `releases:singles_eps`. Please update both.
```
</details>

<details><summary>home-assistant-addon#50 review detail (team only)</summary>

- Only `music_assistant_dev/config.yaml` changes (`uart: true`); stable, beta and nightly stay `false`. Merges cleanly, one commit behind main.
- **Human reviews:** none. Both earlier threads (stable, beta) resolved after the author reverted them; the responder confirmed on 8051c69. Open points: none.
- Hardware testing: not needed (config flag only). No backlog link.
- Review per model: Claude 0 problem / 1 minor. GPT ok: asks to enable `uart` for stable and beta, **rejected** (the maintainers' feedback was to keep it dev-only). Sage ok: PR description still says "stable, beta and dev" **confirmed** (minor).
- Minor, ready to post:

```
[minor] The description still says `uart` is enabled for the stable, beta and dev add-ons, but the PR now only changes the dev add-on. Please update it.
```
</details>

<details><summary>frontend#3112 review detail (team only)</summary>

- Users selector for admins (`users.impersonate`), URL state as `users=a,b` and `all_users=true`, cards reworded for other users' data. Tests cover the selector, the request mapping and the URL handling. Merges cleanly; checks green.
- **Human reviews:** pierosavi **approved** e772877 ("not to be merged before the backend PR"; server#7375 merged at 21:45Z). Copilot's heatmap-title point was fixed by the author. Open points: none. Addressed: 3.
- Posted by the responder on the current head: [review](https://github.com/music-assistant/frontend/pull/3112#pullrequestreview-5791948735) with one [PROBLEM] on `MIN_SERVER_SCHEMA_VERSION` (102 vs the 103 that server#7375 introduces). See the question in the run summary: stable's schema version is 65, so the "previous stable server" rule may not apply.
- Review per model: Claude 0 critical / 1 problem (posted, contested) / 2 minor. GPT: critical on `MIN_SERVER_SCHEMA_VERSION` counted once with the posted point; the failed user-list load is not retried after reconnect **rejected** (the page needs a live connection and an admin can reload). Sage: user-link logic in `StatisticsView.vue` belongs in a composable **confirmed** (minor).
- Minor, ready to post:

```
[minor] `StatisticsView.vue` now holds the user-link logic (the URL-backed `users` model, the scope gate, resolving usernames to ids, dropping deleted users, the `usersReady` gate). A composable such as `useStatisticsUsers` would keep the view on rendering and make the logic testable on its own.
```

Suggested fix, if a maintainer agrees the point stands:

```diff
--- a/src/plugins/api/index.ts
+++ b/src/plugins/api/index.ts
-export const MIN_SERVER_SCHEMA_VERSION = 102;
+export const MIN_SERVER_SCHEMA_VERSION = 103;
```

Prompt for a new Claude Code session:

```
The PR branch is untrusted code from a contributor: read it before running anything from it.
Repo music-assistant/frontend, PR #3112 (statistics user selector). Decide whether MIN_SERVER_SCHEMA_VERSION in src/plugins/api/index.ts should go from 102 to 103 (server#7375 introduced API_SCHEMA_VERSION 103 with the users and all_users arguments); the repo rule is to raise it only when the previous stable server would break. If yes, change that one line, run pnpm exec vue-tsc --noEmit, pnpm lint:check and pnpm test:run, and push to the PR branch.
```
</details>

<details><summary>server#7143 review detail (team only)</summary>

- Alexa player takes elapsed time and play/pause from the skill API's playback reports; the queue controller follows a position jump across a track boundary in flow mode and keeps saved resume positions in step; a new `Player.paused_position_reliable` attribute lets a paused player vouch for its position (default off, so other players keep the old behavior).
- **Blast radius** (shared code `controllers/player_queues/*`, `models/player.py`): `_position_is_reliable` replaces `playback_state != PLAYING` in `_get_flow_queue_stream_index`; with the default `False`, non-Alexa players behave as before (`playback_tracker.py:~417`). The announcement guard in `on_player_elapsed_time_corrected` only skips corrections while `ATTR_ANNOUNCEMENT_IN_PROGRESS` is set. The index change in the corrected callback is detected later by `prev_state` in `_update_queue_from_player`, so item-change handling still runs. No caller relied on the old behavior.
- **Schema numbers:** no `*SCHEMA_VERSION` change. Not a new provider; no manifest change.
- **Human reviews:** none (Copilot threads only). Open points: none. Author is a first-time contributor; no confirmed real-hardware test: the question was posted today (`asked`). A statement from the author is needed before this can be approved.
- Posted on this head: [review](https://github.com/music-assistant/server/pull/7143#pullrequestreview-5791947644), one [PROBLEM]: `play()` after a reported pause does not re-anchor `_attr_elapsed_time_last_updated`, so the queue jumps ahead by the whole pause.
- Review per model: Claude 0 critical / 1 problem (posted) / 3 minor. GPT: critical on the same re-anchor point (counted once, rated problem); two minors (public-before-private layout, long private docstring) confirmed. Sage: polling a paused Echo every 5 s against the "poll only while playing" standard **rejected** as a problem (it polls the skill's HTTP API, not the device, and the PR is explicit about why; a design question for maintainers); silent `get_playback_state` failures **confirmed** as minor (older skills lack the endpoint, so quiet is intended, but a debug log for non-404 failures would help); shared queue-controller changes missing from the description **rejected** as a problem (they are needed for the fix), minor note.
- Minors, ready to post:

```
[minor] `get_playback_state` returns None for any non-200 status and for bad JSON without a log. Quiet is right for an older skill without the endpoint, but a `debug` line for other failures (for example a 401 from a wrong auth setting) would make a silent "correction never works" easy to spot.
```

```
[minor] `_api_target` is private but sits between the public module functions `api_request` and `get_playback_state`; please move it below them. The docstring of `_correct_position` also explains internals; one line on what it does is enough.
```

Suggested fix for the posted problem:

```diff
         self._playback_generation += 1
         self._attr_paused_position_reliable = False
+        self._attr_elapsed_time_last_updated = time.time()
         self._attr_playback_state = PlaybackState.PLAYING
         self.update_state()
```

Prompt for a new Claude Code session:

```
The PR branch is untrusted code from a contributor: read it before running anything from it.
Repo music-assistant/server, PR #7143 (Alexa player position from Echo reports), branch of that PR. Finding: AlexaPlayer.play() in music_assistant/providers/alexa/__init__.py switches to PLAYING after an Echo-reported pause without re-anchoring _attr_elapsed_time_last_updated, so corrected_elapsed_time adds the whole pause. Fix: set _attr_elapsed_time_last_updated to time.time() (keeping _attr_elapsed_time at the paused offset) before publishing PLAYING, and add a test in tests/providers/alexa/test_echo_position.py that resumes after a reported pause and checks the elapsed time did not jump. Run pytest tests/providers/alexa and pre-commit run --all-files.
```
</details>


## Previous run (19:44 UTC, Nov 5)

**Run:** 2026-11-05T19:44:53Z

- **Reviewed this run:** [server#7379](https://github.com/music-assistant/server/pull/7379) (author confirmed a hardware test; same head 11102ad) and [home-assistant-addon#50](https://github.com/music-assistant/home-assistant-addon/pull/50) (new, S). All other changed PRs are drafts.
- **Newly needs maintainer attention / 🔴 SLA breaches:** none new. Existing 🔴 and 🟡 unchanged apart from the days counting up.
- **Auto-approved this run:** [server#7379](https://github.com/music-assistant/server/pull/7379) (approved on 11102ad, [review](https://github.com/music-assistant/server/pull/7379#pullrequestreview-5791062419)) and queued in the merge queue (`enqueued`).
- **Feedback posted this run:** [home-assistant-addon#50](https://github.com/music-assistant/home-assistant-addon/pull/50#pullrequestreview-5791086199): one [PROBLEM], enabling `uart` for stable and beta although the Auracast provider is alpha and dev-only.
- **Reporter replies / 7-day reminders:** none new (server#7363 reply from the reporter already recorded).
- **Schema collisions:** `API_SCHEMA_VERSION` 103 is still set by server#7359 and server#7375 (maintainers only).
- **Failures / notes:** none. No muted PRs. GPT and Sage were not dispatched for home-assistant-addon#50 (not auto-approvable: first-time contributor, no bot bump), so it can't be ready to merge until they run; the verdict is almost ready regardless. Still waiting on a maintainer: server#7341 (approved, needs a maintainer to queue it).

### Updated this run (supersedes the same PRs below)

| PR | size | verdict | status | notes |
|---|---|---|---|---|
| [server#7379 Feature/auracast provider improvements](https://github.com/music-assistant/server/pull/7379) | M | ready to merge | auto approved | hardware test confirmed by the author; 0 findings (Claude, GPT ok, Sage ok); CI green; approved and queued |
| [home-assistant-addon#50 addons: map serial devices into the add-on container](https://github.com/music-assistant/home-assistant-addon/pull/50) | S | almost ready | waiting for author | 1 problem: `uart: true` for stable and beta, provider is dev-only alpha; author offered to stage it |

<details><summary>server#7379 review detail (team only)</summary>

- Unchanged head 11102ad, reviewed earlier with 0 findings (Claude, GPT, Sage). Author said "I have tested it on HW" ([comment](https://github.com/music-assistant/server/pull/7379#issuecomment-6666446639)), no device named, accepted as confirmed.
- All files under `providers/auracast/` and `tests/providers/auracast/`, no manifest change, author is CONTRIBUTOR, lint and test green, no open human points.
- Approved: [review](https://github.com/music-assistant/server/pull/7379#pullrequestreview-5791062419). Queue: `enqueued`.
</details>

<details><summary>home-assistant-addon#50 review detail (team only)</summary>

- Sets `uart: true` in `music_assistant`, `music_assistant_beta` and `music_assistant_dev` `config.yaml`. Auracast provider is alpha and only on server `dev` (not on `stable`), so stable/beta gain serial access without a consumer. Maintainers may want to weigh the permission change itself (apparmor stays on).
- Claude: 0 critical / 1 problem / 0 minor. GPT and Sage not requested. Hardware testing: not needed (config only). No human reviews.
- Posted: [review](https://github.com/music-assistant/home-assistant-addon/pull/50#pullrequestreview-5791086199) with 2 inline comments.
</details>

## Previous run (18:44 UTC, Nov 5)

**Run:** 2026-11-05T18:44:58Z

- **Reviewed this run:** [server#7379](https://github.com/music-assistant/server/pull/7379) (Auracast provider, new out of draft, M) and, comments only (same head 4ae2ec7), [server#7381](https://github.com/music-assistant/server/pull/7381). All other changed PRs are drafts.
- **Newly needs maintainer attention / 🔴 SLA breaches:** server#7381 got an approval from balloob on the current head: **maintainer approved, ready to merge** (maintainers merge what they approve; the bot doesn't). server#7379 is waiting for the author. No new 🔴; existing 🔴 and 🟡 unchanged apart from the days counting up.
- **Auto-approved this run:** none (server#7379 needs a real-hardware test first; server#7381 is XL).
- **Feedback posted this run:** [server#7379](https://github.com/music-assistant/server/pull/7379#pullrequestreview-5790224675) (no requested changes) plus a [hardware-test question](https://github.com/music-assistant/server/pull/7379#issuecomment-6666352146) in the conversation.
- **Reporter replies / 7-day reminders:** none new (checked all team PRs; the replies found are the ones already recorded for frontend#3004, server#6912, #7115, #7152, #7363).
- **Schema collisions:** `API_SCHEMA_VERSION` 103 is still set by server#7359 and server#7375 (maintainers only).
- **Failures / notes:** none. No muted PRs. server#6882 left the open set (merged or closed) and was dropped from state. Still waiting on a maintainer: server#7341 (approved, needs a maintainer to queue it).

### Updated this run (supersedes the same PRs below)

| PR | size | verdict | status | notes |
|---|---|---|---|---|
| [server#7379 Feature/auracast provider improvements](https://github.com/music-assistant/server/pull/7379) | M | almost ready | waiting for author | new out of draft; 0 findings (Claude, GPT ok, Sage ok); CI green; hardware test `asked` (player provider, no real-device statement); not auto-approvable until confirmed |
| [server#7381 Builtin MCP server](https://github.com/music-assistant/server/pull/7381) | XL | ready to merge | needs maintainer attention | `maintainer approved` (balloob on 4ae2ec7), ready to merge; spec 7/7; GPT ok, Sage ok |

<details><summary>server#7379 review detail (team only)</summary>

- Adds the name as Complete Local Name next to the Broadcast Name (`broadcaster.py` `_create_broadcast`) and stores a static device address per player (`player.py`, key `auracast_device_address`), validated by `parse_device_address` (static only; invalid values are replaced). Additive stored value like the existing `auracast_broadcast_id`, so no migration needed. Checked bumble 0.0.235: `Address.to_string` adds no qualifier for random addresses, so the stored string round-trips.
- Claude: 0 critical / 0 problem / 0 minor. GPT: no findings. Sage: no findings.
- Human reviews: none. Hedda's comments are off-topic ideas (serialx, ESPHome Bluetooth proxy); no open points.
- Hardware: Auracast is a player provider; the body has only the generic "tested locally" checkbox. Asked once in the conversation; waits for the author to name a device.
- Posted: [review](https://github.com/music-assistant/server/pull/7379#pullrequestreview-5790224675), [question](https://github.com/music-assistant/server/pull/7379#issuecomment-6666352146). Responder: 06:45Z request on the draft, nothing posted.
</details>

<details><summary>server#7381 human review update (team only)</summary>

- balloob approved head 4ae2ec7 at 18:21Z. No open points. Earlier review detail below is unchanged.
</details>

## Previous run (17:44 UTC, Nov 5)

**Run:** 2026-11-05T17:44:53Z

- **Reviewed this run:** none. No open PR changed since the last run (16:45Z), no new PRs, no retries due (no `review incomplete`, `no GPT review`, `no Sage review` or failed posts), and no backlog issue linked from a PR was edited after it. The matrix and details below are unchanged from the previous run.
- **Newly needs maintainer attention / 🔴 SLA breaches:** none new. Existing 🔴 and 🟡 unchanged apart from the days counting up.
- **Auto-approved this run:** none.
- **Feedback posted this run:** none.
- **Reporter replies / 7-day reminders:** none new (checked frontend#3004, server#7124, server#7363).
- **Schema collisions:** `API_SCHEMA_VERSION` 103 is still set by server#7359 and server#7375 (maintainers only).
- **Failures / notes:** none. No muted PRs. Still waiting on a maintainer: server#7341 (approved, needs a maintainer to queue it).

## Previous run (16:45 UTC, Nov 5)

**Run:** 2026-11-05T16:45:14Z

- **Reviewed this run:** [server#7377](https://github.com/music-assistant/server/pull/7377) (new head 14c9bf8), [server#7359](https://github.com/music-assistant/server/pull/7359) (new head 40f77a8, dev merged in only), [frontend#3103](https://github.com/music-assistant/frontend/pull/3103) (new head 6eb9d31) and [frontend#3112](https://github.com/music-assistant/frontend/pull/3112) (comment only, same head). The other changed PRs are drafts.
- **Newly needs maintainer attention / 🔴 SLA breaches:** frontend#3103 (ready to merge, but only after server#7359) and frontend#3112 (the author answered pierosavi's open URL point; a maintainer decides the format). server#7359 and server#7377 stay ready to merge. No new 🔴; existing 🔴 and 🟡 unchanged apart from the days counting up.
- **Auto-approved this run:** none (server#7377 is XL; server#7359 changes the playlists controller, outside `providers/`).
- **Feedback posted this run:** none. No confirmed critical or problem findings on any reviewed head.
- **Reporter replies / 7-day reminders:** none.
- **Schema collisions:** `API_SCHEMA_VERSION` 103 is still set by server#7359 and server#7375 (maintainers only). Merge order: server#7359 before frontend#3103 (it raises `MIN_SERVER_SCHEMA_VERSION` to 103).
- **Failures / notes:** none. No muted PRs. server#7377: the "Dependency Security Report / init" status step failed (workflow permission, not the PR code). Question for maintainers: server#7377 still wants a usage-policy look (in-memory Widevine decryption with the user's own token).

### Updated this run (supersedes the same PRs below)

| PR | size | verdict | status | notes |
|---|---|---|---|---|
| [server#7377 Play the live Apple Music radio stations](https://github.com/music-assistant/server/pull/7377) | XL | ready to merge | needs maintainer attention | all earlier problems fixed; 0 critical/problem; GPT ok, Sage ok; no maintainer review yet |
| [server#7359 Refuse playlist edits whose positions no longer hold the expected tracks](https://github.com/music-assistant/server/pull/7359) | M | ready to merge | needs maintainer attention | `schema collision with #7375`; CI green; GPT ok, Sage ok; merge before frontend#3103 |
| [frontend#3103 Let the server refuse stale playlist edits and drop the client-side locks](https://github.com/music-assistant/frontend/pull/3103) | XL | ready to merge | needs maintainer attention | `behind main`; spec 6/6; GPT ok, Sage ok; merge after server#7359 |
| [frontend#3112 Let admins view the statistics of other or all users](https://github.com/music-assistant/frontend/pull/3112) | L | almost ready | needs maintainer attention | `open maintainer point` (pierosavi: URL format); author replied, waiting on a maintainer |

<details><summary>Detail (team only)</summary>

- server#7377: Claude 0 critical/0 problem/4 minor (private helpers above the public class in `live_radio.py:176-221`; `_CDN_HEADERS` duplicates the user agent in `streaming.py`; fake positional `LiveSegment(0, "", 0, None, ...)` at `live_radio.py:621`; `_stream_segments` needs `noqa PLR0915`, file is 717 lines). GPT's critical (bump `PARSED_ITEM_CACHE_CHECKSUM`, `media.py:127`) downgraded to minor: old cached searches just lack live stations until they expire, and `get_station` isn't cached. Sage's problem (use `stream_metadata_update_callback` instead of timers) rejected as a design call: the metadata arrives in-band with the audio. Sage's telemetry-size and PR-description points kept as minor. Optional comment: "The cached search results keep omitting live stations until they expire; bumping `PARSED_ITEM_CACHE_CHECKSUM` in `constants.py` would make them show up straight away."
- server#7359: only the dev merge changed. Minor: multi-line docstring on private `_ensure_positions_hold`. Sage's `force_refresh` objection rejected again (the fix we asked for); a maintainer may still weigh the cost on big playlists.
- frontend#3103: GPT critical rejected (the server sends `MEDIA_ITEM_UPDATED` on refusal, `ItemsListing.vue:2543` reloads on it). Sage's missing-test point already covered by 6eb9d31. Minor: `canDragTracks` no longer checks `canSavePlaylistMoves()` so handles show while reconnecting (`ItemsListing.vue:~1472`); stale comment at `ItemsListing.vue:1507`; removing a track from the menu has no success toast (pre-existing).
- frontend#3112: no code change; [pierosavi's suggestion](https://github.com/music-assistant/frontend/pull/3112#issuecomment-6661849063) and [fmunkes's reply](https://github.com/music-assistant/frontend/pull/3112#issuecomment-6662900063).

</details>

## Previous run (15:45 UTC, Nov 5)

**Run:** 2026-11-05T15:45:00Z

- **Reviewed this run:** [server#7359](https://github.com/music-assistant/server/pull/7359) (new head 5b5cdd1, the stale-cache fix) and [frontend#3112](https://github.com/music-assistant/frontend/pull/3112) (new head 5d68c89, merge of main only).
- **Newly needs maintainer attention / 🔴 SLA breaches:** server#7359 (author fixed the requested change). No new 🔴; existing 🔴 and 🟡 unchanged apart from the days counting up.
- **Auto-approved this run:** none.
- **Feedback posted this run:** none. The responder already confirmed the fix on server#7359 at 15:34Z. frontend#3112 has nothing new to post; pierosavi's URL suggestion is already on the PR.
- **Reporter replies / 7-day reminders:** none new.
- **Schema collisions:** `API_SCHEMA_VERSION` 103 is still set by server#7359 and server#7375 (maintainers only).
- **Failures / notes:** none. No muted PRs. server#7359: pytest 3/3 failed in `tests/providers/playlist_metadata/test_ai.py::test_an_unreachable_engine_is_retried_far_longer`, a file the PR doesn't touch, so it looks flaky and needs a re-run. Question for maintainers: one second opinion objects that `force_refresh=True` in `_ensure_positions_hold` reloads the whole playlist on every guarded move or removal (slow on big, rate-limited playlists). It is the fix the earlier review asked for, so I left it as a design call. Still waiting on a maintainer: client#342 and server#7341 (unchanged).

### Updated this run (supersedes the same PRs below)

| PR | size | verdict | status | notes |
|---|---|---|---|---|
| [server#7359 Refuse playlist edits whose positions no longer hold the expected tracks](https://github.com/music-assistant/server/pull/7359) | M | almost ready | needs maintainer attention | `schema collision with #7375`; GPT ok, Sage ok; stale cache fixed; CI red on an unrelated test (re-run); perf question on `force_refresh` for a maintainer |
| [frontend#3112 Let admins view the statistics of other or all users](https://github.com/music-assistant/frontend/pull/3112) | L | almost ready | waiting for author | `open maintainer point` (pierosavi: `users=all` and comma-separated ids in the URL); GPT ok, Sage ok, no findings; `behind main` merged in |

<details><summary>server#7359 and frontend#3112 detail (team only)</summary>

- server#7359: Claude, GPT and Sage found no critical issues. Minor (not posted): the multi-line docstring on private `_ensure_positions_hold` should be one line; the docstring of `test_edit_while_another_is_checked_is_refused` says the second edit "waits" but it is refused. Sage's problem on `force_refresh` rejected, as noted above. The queued removal stays protected by the pending task check in `_ensure_order_idle`.
- frontend#3112: no findings from any reviewer. Waiting for the author to answer [pierosavi's suggestion](https://github.com/music-assistant/frontend/pull/3112#issuecomment-6661849063) (comment of 15:24Z).

</details>

## Previous run (14:46 UTC, Nov 5)

**Run:** 2026-11-05T14:46:33Z

- **Reviewed this run:** none. All 143 open PRs (68 drafts) are unchanged since the last run (latest update 13:00Z, no new heads, no new human comments), none carries a retry badge, and no linked backlog issue was edited or got a Team comment.
- **Newly needs maintainer attention / 🔴 SLA breaches:** none new. Existing 🔴 and 🟡 unchanged apart from the days counting up.
- **Auto-approved this run:** none.
- **Feedback posted this run:** none.
- **Reporter replies / 7-day reminders:** none new (server#7363: Boisti13's thanks on support#6977 is already recorded; frontend#3004 and server#7124 unchanged).
- **Schema collisions:** none; no schema constant changed.
- **Failures / notes:** none. No muted PRs. Still waiting on a maintainer: client#342 (approved on head, checks green, direct merge refused by the permission check) and server#7341 (approved, removed from the merge queue, needs a maintainer to queue it).

## Previous run (13:45 UTC, Nov 5)

**Run:** 2026-11-05T13:45:41Z

- **Reviewed this run:** [server#7381](https://github.com/music-assistant/server/pull/7381) (new head 4ae2ec7, XL; the new commit only adds explanatory comments).
- **Newly needs maintainer attention / 🔴 SLA breaches:** none new. Existing 🔴 and 🟡 unchanged apart from the days counting up.
- **Auto-approved this run:** none.
- **Feedback posted this run:** none. server#7381: GPT and Sage repeated points already rejected or minor, nothing new to post. server#6948 changed only through Bot-MArley's own review.
- **Reporter replies / 7-day reminders:** none new (server#7363: Boisti13's thanks on support#6977 is already recorded).
- **Schema collisions:** none; no schema constant changed.
- **Failures / notes:** none. No muted PRs. Question for maintainers (unchanged): server#7381 does not trust the Supervisor address tokenless (deliberate per backlog#387); GPT flags it as critical, left as a design call.


### Updated this run (supersedes the same PRs in the matrix and sections below)

| PR | size | verdict | status | notes |
|---|---|---|---|---|
| [server#6948 Add Web Kiosk browser player provider](https://github.com/music-assistant/server/pull/6948) | XL | not ready yet | needs maintainer attention | 🔴; GPT ok, Sage ok; 2 new problems posted; open maintainer point (Marvin); hardware confirmed on 1.1.1 |
| [server#7381 Builtin MCP server](https://github.com/music-assistant/server/pull/7381) | XL | ready to merge | needs maintainer attention | `spec 7/7` in scope; GPT ok, Sage ok; CI green; new head 4ae2ec7 adds comments only; HA option removed earlier per backlog#388 |
| [server#7376 Sort artist releases by full release date before paging](https://github.com/music-assistant/server/pull/7376) | S | ready to merge | needs maintainer attention | `maintainer approved`: marcelveldt approved the current head, merge is up to maintainers |

<details><summary>server#6948 review detail (team only)</summary>

- Syncs web_kiosk v1.2.0: `/view` display mode, pushed queue, Party QR, URL builder. All 49 files are the provider and its tests (plus 18 translation keys), no shared code, no schema change. Earlier party-QR, `/api` allowlist, bundle-source and `set_members` items are fixed.
- Posted (confirmed): `http_server.py:1649` Origin compared with `request.scheme` (always http, so TLS-proxy setups get 403 on `/ws` and `/builder-auth`); `http_server.py:1711` `queue=1` served without `display_mode_enabled`.
- Already raised, still open: `sendspin_bridge.py:256` `add_identifier` on the universal_player-owned player (Sage rates it critical; earlier review rated it a problem, author says deferred, tracked in trudenboy/ma-provider-web-kiosk#44); second HTTP entry on 0.0.0.0:8098 forwarding 9 API commands; Marvin's "why this provider" question, author answered, no maintainer reply.
- GPT: `/kiosk?display=1` alias (rejected: `/ws?display=1` goes to the read-only display handler), queue gating (confirmed, posted), initial snapshot vs lyric race and party player not following changes (rejected/minor: display-only cosmetic), docstring (minor). Sage: provider coupling (Sendspin/Party by name, direct queue reads, builder-auth on plain HTTP) are design questions for maintainers; not posted.
- Minor, not posted: `provider.py:729` direct `output.stop()` on the Sendspin protocol player; `#44` comments mislinked (`sendspin_bridge.py:255`, `party.py:42`); `(spec 0009)` and `CLAUDE.local.md` references to files not in the repo; manifest/strings description mismatch; builder cookie not `Secure` behind TLS proxy; README says the bundle exports two things but it exports three; `wrapSendspinHooks` reads private SDK fields; idle-timeout loop dies on an unwrapped error; no test for the HA system user refusal (http_server.py:586/700); real-time sleeps in tests; `http_server.py` is 1763 lines.
- Skipped: minified `sendspin-js/index.js` body (hash, BUILD.json, URLs checked), per-platform esbuild lock entries, flac-probe.flac.

</details>

<details><summary>server#7381 review detail (team only)</summary>

- New commit 682ce6e removes `expose_to_home_assistant` (never released, no migration) and always announces to Supervisor when running as add-on, as backlog#388 decided; the trimmed test is new in this PR.
- Spec check (backlog#381 + #387/#388): transport, protocol versions, Origin check, scopes, impersonation, discovery on announce/withdraw, community rename all met; exposure toggle n/a (#388); tokenless Supervisor path deliberately not trusted.
- Blast radius: discovery controller `_announce_mcp_server` is a no-op while `_mcp_path` is None (`controller.py:534`), only the plugin sets it. No schema change.
- Unproven: `tools.py:89-92` `play` with mode add/next sends the player's own id, a synced member's local queue may not be the audible one (already raised by Copilot; core `play_media` takes the id as given). GPT/Sage: Supervisor tokenless and the HA option rejected (superseded by #387/#388); controller holding MCP state, 500-playlist cap and the bare `except` kept as minor.
- Minor: empty `documentation` in manifest; `control_player` requires QUEUES_CONTROL for all commands; `set_playback_options` returns nulls for unset fields; no test for an impersonated user with fewer scopes.

</details>

## Previous run (11:45 UTC, Nov 5)

**Run:** 2026-11-05T11:45:34Z

- **Reviewed this run:** [server#7376](https://github.com/music-assistant/server/pull/7376) (new, S) and [server#7377](https://github.com/music-assistant/server/pull/7377) (new head 19924db). No other non-draft PR had human activity since the last run (server#7381 and server#7390 only had Bot-MArley's own reviews).
- **Newly needs maintainer attention / 🔴 SLA breaches:** server#7376 (ready to merge) and server#7377 (ready to merge, author fixed all four problems). Existing 🔴 and 🟡 unchanged apart from the days counting up.
- **Auto-approved this run:** none (both change core code or a first-time contributor's provider at size XL).
- **Feedback posted this run:** [server#7376](https://github.com/music-assistant/server/pull/7376) (no requested changes). server#7377: nothing new posted, the responder already replied on the current head.
- **Reporter replies / 7-day reminders:** none found; no team PR had a new reporter comment.
- **Schema collisions:** none new; neither PR changes a schema constant.
- **Failures / notes:** none. No muted PRs. server#7383 left the open set and was dropped from state. Question for maintainers: server#7377 still wants a usage-policy look (in-memory Widevine decryption with the user's own token).

### Updated this run (supersedes the same PRs in the matrix and sections below)

| PR | size | verdict | status | notes |
|---|---|---|---|---|
| [server#7376 Sort artist releases by full release date before paging](https://github.com/music-assistant/server/pull/7376) | S | ready to merge | needs maintainer attention | GPT ok, Sage ok (no findings); Copilot approval recommended; CI green; no maintainer review yet |
| [server#7377 Play the live Apple Music radio stations](https://github.com/music-assistant/server/pull/7377) | XL | ready to merge | needs maintainer attention | all 4 earlier problems fixed and confirmed; GPT ok, Sage ok; no maintainer review yet |

<details><summary>server#7376 review detail (team only)</summary>

- Adds `SortField.RELEASE_DATE` to artist album listings (`listing.py:163`), full date with year fallback, naive dates treated as UTC, out-of-range year as unknown, name/URI tie-breakers. Copilot's earlier out-of-range year finding is fixed on the head.
- Blast radius: only adds a sort key and a sort option; existing keys unchanged. Models 1.1.236 (which defines the field, models#456 merged) is bumped in the PR, so it also supersedes the bot bump server#7388.
- GPT and Sage: no findings. No minors.
- Not auto-approvable: touches core code outside a single provider.

</details>

<details><summary>server#7377 review detail (team only)</summary>

- Incremental review 9f2b690 to 19924db: `renew_at` now lives in `data` and is refreshed on every key load; each metadata title has its own timer, cancelled when the stream ends; private attribute access replaced by public properties and a shared `create_cdm()`; the unreachable test rewritten. All four posted problems are resolved (responder confirmed in each thread).
- GPT critical (`live_radio.py:317`, mirrors not tried when the primary media playlist fails at startup): confirmed as minor. The mirror only rotates after a stall, so a dead primary makes starts fail until it recovers, but the master playlist already works and it is a degraded failover, not a bug in normal use. Ready-to-post:
  ```
  If the primary media playlist can't be fetched when a stream starts, `_mirror_choice` is never advanced, so every retry hits the same URL. Consider incrementing it on that failure so the next start tries the mirror.
  ```
- GPT problem (blocking crypto on the event loop, `:640`): rejected, the existing song path does the same CDM work inline.
- Sage problems (`call_later` and queue signalling, shared playlist parser): rejected again, as before; no clear standard fits a live stream. Sage minor (diagnostics subsystem size) and PR description sections: kept as minor / rejected.
- Earlier minors unchanged. Usage policy: no URL exposure, no disk writes. Hardware: not needed.

</details>

## Previous run (09:45 UTC, Nov 5)

**Run:** 2026-11-05T09:45:06Z

- **Reviewed this run:** [server#7381](https://github.com/music-assistant/server/pull/7381) (new head 550903f) and [server#7377](https://github.com/music-assistant/server/pull/7377) (new head 9f2b690). No other PR had human activity since the last run (server#7390 only had Bot-MArley's own review).
- **Newly needs maintainer attention / 🔴 SLA breaches:** server#7381 is ready to merge and waits for a maintainer review. Existing 🔴 and 🟡 unchanged apart from the days counting up.
- **Auto-approved this run:** none (neither PR qualifies: core code / new provider code by a first-time contributor).
- **Feedback posted this run:** [server#7377](https://github.com/music-assistant/server/pull/7377) (4 problems) and [server#7381](https://github.com/music-assistant/server/pull/7381) (no requested changes).
- **Reporter replies / 7-day reminders:** checked server#7363, server#7124, frontend#3004: no new reporter replies.
- **Schema collisions:** none; neither PR changes a schema constant.
- **Failures / notes:** none. No muted PRs. server#7384 left the open set (merged or closed) and was dropped from state. Question for maintainers: server#7381 puts the tokenless Home Assistant route on a per-install secret path instead of the trusted ingress path from backlog#381, and has no documentation link; server#7377 does in-memory Widevine decryption of live streams with the user's own license, a usage-policy look is still advised.

### Updated this run (supersedes the same PRs in the matrix and sections below)

| PR | size | verdict | status | notes |
|---|---|---|---|---|
| [server#7381 Builtin MCP server](https://github.com/music-assistant/server/pull/7381) | XL | ready to merge | needs maintainer attention | spec 7/7; GPT ok, Sage ok; CI green; no maintainer has reviewed yet |
| [server#7377 Play the live Apple Music radio stations](https://github.com/music-assistant/server/pull/7377) | XL | almost ready | waiting for author | 4 problems posted; GPT ok, Sage ok |

<details><summary>server#7381 review detail (team only)</summary>

- Minors (not posted): `tools.py:189` `set_playback_options` returns requested values, not the resulting state; `manifest.json:4,9` stage `stable` with empty `documentation` (Sage also flags the docs link); `__init__.py:31-35` comments longer than needed; `registry.py:76` `mcp_tool` docstring explains internals; test `_post` helper docstring has a `:param` list and some tools have no tool-level tests.
- Sage "problem" (MCP-specific methods in the discovery controller, `controller.py:163`): rejected as a problem, kept as minor. The additions are inert unless the plugin registers, and the controller already announces the `music_assistant` service to Home Assistant.
- Sage "problem" (500-item playlist cap, `tools.py:269`): rejected for the post; Copilot raised it and the author declined it with a reason (add_to_playlist takes a name).
- Blast radius: `controller.py` only appends `_announce_mcp_server()` (line 530), which returns early without the plugin and catches `SupervisorError`. fastmcp_server only changes display name and description, domain unchanged. No schema change.
- Spec backlog#381: all items implemented; deviation: tokenless route is `/mcp/<secret>` on the internal site, stricter than the spec's ingress trusted path. Maintainer to accept.
- Usage policy: no provider audio URLs returned; no download or export tools.

</details>

<details><summary>server#7377 review detail (team only)</summary>

- Posted: [review](https://github.com/music-assistant/server/pull/7377) with 4 problems: `live_radio.py:361` renew_at never refreshed after a key rotation (GPT critical, downgraded to problem: only matters if renewal follows rotation); `live_radio.py:528` shared `task_id` makes a newer title cancel a pending one (GPT critical, downgraded to problem); `live_radio.py:627` private attributes of the streaming manager and duplicated CDM setup (Sage and Claude); `test_live_radio.py:838` test cannot fail.
- GPT problem (reuse `parse_m3u` for master playlists, `live_radio.py:89`): rejected, not checked as a clear standard; Sage problems on `call_later` and queue signalling (`live_radio.py:521,536`): rejected, the StreamDetails callback mechanism is not shown to fit a live stream; PR description sections: rejected.
- Minors (not posted): shared `monitor.current` breaks with two concurrent live streams (diagnostics only; `live_monitor.py:57,75-86`); no upfront CDM check in `get_stream_details`; ValueError from playlist parsing and IndexError from emsg parsing escape the handlers (`live_radio.py:372,179`); "None - Song" title (`:521`); sleep after the last retry (`:590`); private helpers above the public class (`:176-221`); stale comment at `recommendations.py:131`; `x-apple-renewal` header on first license; decrypt tests use only self-made vectors (ask author to confirm against a real stream); misnamed test at `test_live_radio.py:828`; unproven: stall timer measured across consumer back-pressure (`:378-383`), sleep after every pass (`:451`).
- Usage policy: URLs and keys stay in `StreamDetails.data` (serialize omit); no disk writes; license POST throttled; readrate kept. Unproven: server-side one-stream-per-account limit.
- Hardware: not needed (online service provider). No Team member has reviewed.

</details>

## Previous run (08:45 UTC, Nov 5)

**Run:** 2026-11-05T08:45:37Z

- **Reviewed this run:** [server#7390](https://github.com/music-assistant/server/pull/7390), [server#7384](https://github.com/music-assistant/server/pull/7384), [server#7381](https://github.com/music-assistant/server/pull/7381) (new head 213b6d4), [server#7388](https://github.com/music-assistant/server/pull/7388) and [client#342](https://github.com/music-assistant/client/pull/342) (models 1.1.236 bumps). Drafts server#7389, #7379, #7376 not reviewed.
- **Newly needs maintainer attention / 🔴 SLA breaches:** server#7390 (ready to merge, usage policy and spec backlog#375 met). **client#342 needs a maintainer to merge:** approved on its head with checks green, but this session's permission check refused the direct merge. Existing 🔴 and 🟡 unchanged apart from the days counting up.
- **Auto-approved this run:** none (client#342 was approved earlier today by the responder). 
- **Feedback posted this run:** [server#7390](https://github.com/music-assistant/server/pull/7390#pullrequestreview-5782124737) (no requested changes) and [server#7384](https://github.com/music-assistant/server/pull/7384#pullrequestreview-5782124392) (one problem: fed next item left in the Spotify queue on teardown). server#7381 got no new post: its open points (limit clamp without lower bound, test gaps) were already raised in Bot-MArley's earlier review.
- **Reporter replies / 7-day reminders:** not rechecked in depth this run; no changes seen.
- **Schema collisions:** none new; none of the reviewed PRs changes a schema constant.
- **Failures / notes:** server#7388 CI is red (`test_every_sort_field_has_a_definition`: `release_date` needs a sort definition; draft server#7389 looks like the fix), so it is not approved. No muted PRs. models#458 and client#341 closed since last run.

### Updated this run (supersedes the same PRs in the matrix and sections below)

| PR | size | verdict | status | notes |
|---|---|---|---|---|
| [server#7390 Play artists faster on providers without an artist tracks listing](https://github.com/music-assistant/server/pull/7390) | L | ready to merge | needs maintainer attention | spec 3/3 in scope; GPT ok, Sage ok; CI green |
| [server#7384 Spotify Soloist: no more silence between tracks](https://github.com/music-assistant/server/pull/7384) | XL | almost ready | waiting for author | 1 problem posted; CI green |
| [server#7381 Builtin MCP server](https://github.com/music-assistant/server/pull/7381) | XL | almost ready | waiting for author | spec 7/7 implemented; open: limit clamp (raised earlier) and two test gaps; CI green |
| [server#7388 Update music-assistant-models to 1.1.236](https://github.com/music-assistant/server/pull/7388) | S | not ready yet | waiting for author | CI red until server handles the new sort field (server#7389) |
| [client#342 Update music-assistant-models to 1.1.236](https://github.com/music-assistant/client/pull/342) | S | ready to merge | needs maintainer attention | approved, merge refused by the session; needs a maintainer |

<details><summary>server#7384 review detail (team only)</summary>

- Posted: stale next-queue entry on teardown (`soloist.py` `stop`/`feed_next`), confirmed by two readers from the code, not run on a real account.
- GPT critical NOT posted, unproven: `_hand_over` (`soloist.py:1760`) returns with the sink suspended when the outgoing item is let go with a full cushion and the next item is already claimed; `release()` only calls `_go_idle` when nothing is busy. I could not show by reading whether the next item's consumer resumes the sink. A maintainer should check on hardware.
- GPT normalization-after-settings-change: `_suits_queue` exists; not shown to fail. Not posted.
- Seek on a held item (`_acquire_item`, `soloist.py:~490`) now waits up to 2 s then raises busy instead of taking over, and the old test asserting a takeover was inverted. The code comment gives a reason (same-track twin); only speculative if the release takes over 2 s. Minor.
- Sage: ~1000-line state machine, hand-rolled timers instead of `mass.call_later`: KISS note for maintainers. Minor: multi-line private docstrings; `hint_next_item` contract vs ignored changed hint; Spotify Connect device now visible during sessions (needs an explicit OK).
- Hardware: Spotify is not a player provider, so no hardware check.

</details>

<details><summary>server#7390 review detail (team only)</summary>

- GPT critical and Sage problem (single title on an album drops B-sides/remixes): rejected, backlog#375 explicitly says to leave singles and compilations out and the PR describes it.
- Minors: private-helper docstrings with `:param:`/`:returns:` (`artists.py:1858`, `albums.py:926,947`), the public `provider_album_tracks` docstring describes internals (`albums.py:564`), one duplicate library lookup (`albums.py:569`).
- Blast radius: one caller of `get_provider_artist_tracks` (`artists.py:324`); providers with ARTIST_TRACKS return early; throttlers still apply; no schema change.

</details>

<details><summary>server#7381 review detail (team only)</summary>

- Spec backlog#381: checklist items are all implemented (plugin, transport, tools, trusted path, discovery, rename, tests). Companion Supervisor/HA core changes and docs PR are not linked.
- Open and already on the PR: `min(limit, MAX_LIMIT)` has no lower bound (`tools.py:59,203,224,240`). Suggested: `max(1, min(limit, MAX_LIMIT))`.
- Test gaps (not posted): no wrong-bearer-token case, no malformed JSON-RPC case (-32700/-32600/-32602), no scope test for the impersonated guest user.
- Minors: four dummy `.well-known` 404 routes, `set_playback_options` echoes arguments, community plugin route clash if its mount path is `/mcp`, module loggers.
- Sage: MCP-specific methods in core discovery controller: rejected, the spec puts the discovery in the controller path. Playlist cap 500: deliberate per author.

</details>

<details><summary>server#7388 / client#342</summary>

- Both bump `music-assistant-models` 1.1.234/1.1.235 to 1.1.236 (minor feature release, no breaking changes listed). No lockfile in these repos. GPT ok, Sage ok, no findings.
- server#7388 fails `tests/controllers/music/test_sorting.py::test_every_sort_field_has_a_definition` (new `release_date` sort field). Not approved or queued.
- client#342: approved by Bot-MArley on the current head, checks green. Direct merge was refused by this session's permission check, so a maintainer needs to merge it.

</details>

## Previous run (06:46 UTC, Nov 5)

**Run:** 2026-11-05T06:46:00Z

- **Reviewed this run:** [server#7377](https://github.com/music-assistant/server/pull/7377) (new head 8b1db7f). [server#7375](https://github.com/music-assistant/server/pull/7375) and [frontend#3112](https://github.com/music-assistant/frontend/pull/3112) only showed Bot-MArley's own reviews (plus a re-review request on server#7375), so nothing was redone.
- **Newly needs maintainer attention / 🔴 SLA breaches:** server#7377: the author fixed the last open problem and the responder confirmed it on the current head, so the next move is the maintainers' (usage-policy look, see below). Existing 🔴 and 🟡 unchanged apart from the days counting up.
- **Auto-approved this run:** none (server#7377 is XL from a first-time contributor, so it never qualifies). **Needs a maintainer to merge:** [client#341](https://github.com/music-assistant/client/pull/341) is still approved with checks green, but the direct merge was not retried this run (no change on the PR).
- **Feedback posted this run:** none. The responder already reviewed server#7377's current head, and no new confirmed findings came out of this run.
- **Reporter replies / 7-day reminders:** no new replies. The only newer reporter comment on a team PR is Boisti13's thanks on support#6977 (server#7363), already recorded.
- **Schema collisions:** `API_SCHEMA_VERSION` 103 is still set by server#7359 and server#7375 (maintainers only). server#7377 changes no schema constant.
- **Failures / notes:** none. GPT and Sage both returned `ok` for server#7377's new head. No muted PRs.

### Updated this run (supersedes the same PRs in the matrix and sections below)

| PR | size | verdict | status | notes |
|---|---|---|---|---|
| [server#7377 Play the live Apple Music radio stations](https://github.com/music-assistant/server/pull/7377) | XL | almost ready | needs maintainer attention | attention since 2026-11-05 06:14; no open problems; maintainer usage-policy look advised; GPT ok, Sage ok |

<details><summary>server#7377 review detail (team only)</summary>

- Change on this head (`8b1db7f`): `_prepare_next_key` and `refused_keys` were removed; `_switch_key` loads a key only when its first segment is reached (`live_radio.py:~395`), so segments on the current key are sent first. The previous open problem (thread 4476750289) is fixed and confirmed by the responder on this head. No stale references remain (`refused_keys`, `_prepare_next_key`); a refused key raises `UnplayableMediaError` and ends the stream, a network failure stalls and restarts it. The tests changed because the feature they covered was removed, and new tests cover the replacement behavior (no key request before it is needed, restart on a lasting failure).
- GPT critical rejected (as before): `renew_after` of a newly loaded key is not copied to the loop's `renew_at` (`live_radio.py:361,497`), but renewal still runs on the first schedule and `_renew_license` sets the next deadline; it only matters if the first license carried no renew-after and a later one did, which isn't shown to happen. Kept as a minor.
- Sage: provider-side fetching and in-memory decryption instead of URL plus key for ffmpeg (`:268`): not a code defect, ffmpeg cannot do the Widevine CDM exchange; this is the design question for the maintainers below. Reuse of existing HLS helpers (`:89`) rejected: `helpers/playlists.py` has no media-playlist segment/key parser. Instrumentation layer (`live_monitor.py`) kept as a minor (simplicity). PR description length is an AI-policy matter for the maintainers, not a code finding.
- Question for the maintainers: the feature decrypts Widevine live radio in memory with the user's own token. Usage policy checks hold (no stream URL leaves the server, nothing decoded is kept or written to disk, license calls are throttled, `-readrate 1` is kept), but a maintainer look is advised.
- Other minors from earlier runs are unchanged (see the sections below).

</details>

## Previous run (05:45 UTC, Nov 5)

**Run:** 2026-11-05T05:45:17Z

- **Reviewed this run:** [server#7387](https://github.com/music-assistant/server/pull/7387) (new), [server#7377](https://github.com/music-assistant/server/pull/7377) (new head 1cf2d76), [server#7375](https://github.com/music-assistant/server/pull/7375) (new head 3773c08), [frontend#3112](https://github.com/music-assistant/frontend/pull/3112) (new head dcd3615). Comment-only: [frontend#3116](https://github.com/music-assistant/frontend/pull/3116) (author's own reply, nothing to redo), [models#447](https://github.com/music-assistant/models/pull/447) (reply from dmoo500). server#7385 only showed Bot-MArley's own activity.
- **Newly needs maintainer attention / 🔴 SLA breaches:** server#7387 (ready to merge), models#447 (marcelveldt's question was answered by dmoo500; waiting for the maintainer). server#7375 and frontend#3112 stay ready to merge on their new heads. Existing 🔴 and 🟡 unchanged apart from the days counting up.
- **Auto-approved this run:** none. **Needs a maintainer to merge:** [client#341](https://github.com/music-assistant/client/pull/341) is approved on its current head with all checks green, but this session's permission check refused the direct merge again.
- **Feedback posted this run:** [server#7375](https://github.com/music-assistant/server/pull/7375#pullrequestreview-5780529802) and [frontend#3112](https://github.com/music-assistant/frontend/pull/3112#pullrequestreview-5780444824) (no requested changes). server#7387 and server#7377 already had a Bot-MArley review on their current heads, so nothing new was posted.
- **Reporter replies / 7-day reminders:** no new replies since the last run.
- **Schema collisions:** `API_SCHEMA_VERSION` 103 is still set by server#7359 and server#7375 (maintainers only). server#7387 and server#7377 change no schema constant.
- **Failures / notes:** none for posting. GPT and Sage both returned `ok` for all four heads. No muted PRs.

### Updated this run (supersedes the same PRs in the matrix and sections below)

| PR | size | verdict | status | notes |
|---|---|---|---|---|
| [server#7387 Reject oversized ID3 tags before scanning local audio files](https://github.com/music-assistant/server/pull/7387) | M | ready to merge | needs maintainer attention | `backport` candidate; checks green; GPT ok, Sage ok; maintainer decision on the 16 MiB cap, see below |
| [server#7377 Play the live Apple Music radio stations](https://github.com/music-assistant/server/pull/7377) | XL | almost ready | waiting for author | 1 open problem (already posted); GPT ok, Sage ok |
| [server#7375 Allow admins to combine statistics of several users](https://github.com/music-assistant/server/pull/7375) | M | ready to merge | needs maintainer attention | schema collision with #7359; GPT ok, Sage ok |
| [frontend#3112 Let admins view the statistics of other or all users](https://github.com/music-assistant/frontend/pull/3112) | L | ready to merge | needs maintainer attention | `behind main`; merge together with server#7375; GPT ok, Sage ok |
| [models#447 Add shared item sharing response models](https://github.com/music-assistant/models/pull/447) | M | almost ready | needs maintainer attention | `open maintainer point` (marcelveldt); attention since 2026-11-05 05:09 |
| [client#341 Update music-assistant-models to 1.1.235](https://github.com/music-assistant/client/pull/341) | S | ready to merge | needs maintainer attention | auto approved; merge refused by the session, a maintainer needs to merge |

<details><summary>server#7387 review detail (team only)</summary>

- No critical or problem findings. The two earlier Codex points (use `pread`, convert `OSError`) are fixed; the checklist boxes the earlier review asked for are ticked and `Verify` passes on this head.
- Blast radius: safe because the sync's per-file handler keeps a failed file in the scan result instead of deleting it (`filesystem_local/__init__.py:2612-2626`).
- Minor, not posted: the 16 MiB limit (`tags.py:44`, `:816`) also applies when playing a track already in the library, because `parse_tags` runs on playback (`filesystem_local/__init__.py:4078`), so such a file stops playing. The PR text accepts skipping on scan only. Maintainers decide: accept, raise the limit, or guard only during scans.
- Minor: the guard reopens the descriptor through `/dev/fd` just to `pread`; `os.pread(fd, 10, 0)` would do. The private helper `_validate_id3_tag_size` sits above the public `get_file_duration`.
- GPT: private helper ordering (minor, kept). Sage: OSError scope (rejected: the sync handler catches everything per file, and the change answers a Codex point); fixed 16 MiB cap (downgraded to the minor above); helper ordering (minor, kept); possible reuse of an existing synchsafe helper (rejected: no such helper found in this tree, unproven).

Ready-to-post comment:

```
Minor: the 16 MiB limit in `parse_tags` also applies when a track that is already in the library gets played, so a file indexed before this change stops playing. Maybe worth skipping the check outside scans, or at least mentioning it in the description.
```

</details>

<details><summary>server#7377 review detail (team only)</summary>

- Posted on this head: [review](https://github.com/music-assistant/server/pull/7377#pullrequestreview-5780048925) with replies on the earlier points. The seven earlier points are fixed; one problem is still open, thread 4476750289: `_prepare_next_key` is awaited before the current key's segments are sent (`live_radio.py:380`), so a hanging key server or CDN stalls a healthy stream until it restarts. Fix: call it after the segment loop or in a background task.
- Minors, not posted: `UnsupportedEncryptionError` is a `ValueError`, not a `MusicAssistantError`, so the radio restart loop (`audio.py:4773`) and `get_stream_details` do not handle it; a new key's `renew-after` is never used for the next renewal (`live_radio.py:362` vs `:525`; the GPT critical on this was downgraded: renewal still runs on the first schedule); the resume position is remembered on every segment (`:409`) so stop and play again within 2 minutes resumes behind the live edge, and the resume path has only one test (`test_live_radio.py:253-263`); the WXXX artwork parse splits on the first NUL including the encoding byte (`:207`); `get_station` docstring and the "Widevine" comment in `recommendations.py:97,132` are stale; private helpers sit above the public manager class (`:176-221`); weak or global patches in a few tests.
- GPT critical on refused renewals rejected: the restart loop refreshes the stream details a bounded number of times (`RADIO_MAX_FAILED_RESTARTS`) and each attempt fails on the same refusal. Sage problem on `signal_update` rejected: other providers do the same, and metadata is scheduled behind audio that is sent ahead. Sage on the PR description sections left to the maintainers (AI policy), not a code finding.
- Usage policy: no stream URLs leave the server, nothing decoded is written to disk, license calls are throttled, `-readrate 1` is kept.

</details>

<details><summary>server#7375 review detail (team only)</summary>

- No findings. Posted: [review](https://github.com/music-assistant/server/pull/7375#pullrequestreview-5780529802). `API_SCHEMA_VERSION` 103 versus dev 102. Blast radius: safe because `query_params` (`helpers/database.py:146-160`) expands list values for every statistics query.
- Sage's design point (central `allow_impersonation` dispatch instead of a per-method check) rejected: the dispatch takes one user and cannot combine several. Left to the maintainers as a design question.

</details>

<details><summary>frontend#3112 review detail (team only)</summary>

- No critical or problem findings; posted [review](https://github.com/music-assistant/frontend/pull/3112#pullrequestreview-5780444824). Screenshots are in the description.
- Minors, not posted: the "All users" item is enabled while the user list is empty (`StatisticsUserSelect.vue:18-24`; add `:disabled="!allUserIds.length"`); `"{count} users"` has no singular form (`en.json:2494`); the same translation ternary repeats in the statistics cards (move it to a computed).

</details>

<details><summary>models#447 detail (team only)</summary>

- Open point from marcelveldt (asked dmoo500 how this relates to their share feature): dmoo500 answered and recommended keeping this as the shared foundation, jetersen agrees. A Team member's point only counts as addressed once the Team member accepts, so it waits on the maintainer. Verdict unchanged otherwise (additive, tested, GPT ok, Sage ok).

</details>

## Previous run (03:44 UTC, Nov 5)

**Run:** 2026-11-05T03:44:36Z

- **Reviewed this run:** [frontend#3116](https://github.com/music-assistant/frontend/pull/3116) (new head, now ready for review), [server#7385](https://github.com/music-assistant/server/pull/7385) and [client#341](https://github.com/music-assistant/client/pull/341) (new models 1.1.235 bumps), [frontend#3114](https://github.com/music-assistant/frontend/pull/3114) (author comment only, no open points, verdict unchanged). server#7380 and frontend#3015 went back to draft and were not reviewed.
- **Newly needs maintainer attention / 🔴 SLA breaches:** frontend#3116 (ready to merge), client#341 (approved by the bot, needs a maintainer to merge, see below), server#7385 (CI red). Existing 🔴 and 🟡 unchanged apart from the days counting up.
- **Auto-approved this run:** [client#341](https://github.com/music-assistant/client/pull/341) approved on head 0df0401 (bot bump of a package we own, minor release, CI green, GPT and Sage ok). **Not merged:** the direct-merge request was refused by this session's permission check, so a maintainer needs to merge it.
- **Feedback posted this run:** [frontend#3116](https://github.com/music-assistant/frontend/pull/3116#pullrequestreview-5779609323) (no requested changes), [server#7385](https://github.com/music-assistant/server/pull/7385#pullrequestreview-5779609556) (1 problem: `SORT_FIELD_DEFINITIONS` lacks `RELEASE_DATE`).
- **Reporter replies / 7-day reminders:** no new replies.
- **Schema collisions:** none new; server#7385 and client#341 change no schema constant.
- **Failures / notes:** server#7385 fails `pytest (3/3)` because models 1.1.235 adds `SortField.RELEASE_DATE` and server dev has no definition for it; [server#7376](https://github.com/music-assistant/server/pull/7376) (draft) adds it, so merge that first. No muted PRs.

### Updated this run (supersedes the same PRs in the matrix and sections below)

| PR | size | verdict | status | notes |
|---|---|---|---|---|
| [frontend#3116 Use the library sort and filter controls on genre, browse and author pages](https://github.com/music-assistant/frontend/pull/3116) | M | ready to merge | needs maintainer attention | checks green; GPT ok, Sage ok (2 minors kept) |
| [server#7385 ⬆️ Update music-assistant-models to 1.1.235](https://github.com/music-assistant/server/pull/7385) | S | not ready yet | needs maintainer attention | CI red until server#7376 lands; 1 problem posted; GPT ok, Sage ok |
| [client#341 ⬆️ Update music-assistant-models to 1.1.235](https://github.com/music-assistant/client/pull/341) | S | ready to merge | needs maintainer attention | auto approved, needs a maintainer to merge; GPT ok, Sage ok |
| [frontend#3114 Open a Discover section in full by clicking its title](https://github.com/music-assistant/frontend/pull/3114) | M | almost ready | needs maintainer attention | unchanged; merge after server#7374 |

<details><summary>frontend#3116 review detail (team only)</summary>

- No critical or problem findings. Copilot's findings (focus loss on the expand button, blank trigger with no sort options) were fixed or reverted in later commits; the genre listings always have sort options, so the blank trigger cannot show.
- Minors, not posted: `hasOverflowMenu` in `ItemsListing.vue` copies Toolbar's private overflow rule and could drift; the focus handoff finds the button by its translated aria-label. ItemsListing.vue is now 2792 lines (limit in CLAUDE.md is 300 to 400), already over before this PR. The PR body has one screenshot and no clear before and after.
- GPT: no findings. Sage: the two minors above (kept as minor).

</details>

<details><summary>server#7385 review detail (team only)</summary>

- Only `pyproject.toml` and `requirements_all.txt` change. Models 1.1.235 is additive (release-date sorting, `tier` and `support_url` on the manifest), but `test_every_sort_field_has_a_definition` fails: `SORT_FIELD_DEFINITIONS` (`music_assistant/controllers/music/sorting.py`) has no `RELEASE_DATE` entry. server#7376 adds it.
- GPT and Sage: no findings.

</details>

<details><summary>client#341 review detail (team only)</summary>

- One-line pin change in `pyproject.toml`, CI green (lint, workflow-pins). GPT and Sage: no findings. Approved on head 0df0401. Direct merge was refused by this session's permission check; merge it by hand.

</details>

## Previous run (02:44 UTC, Nov 5)

**Run:** 2026-11-05T02:44:49Z

- **Reviewed this run:** none. server#7316 and frontend#3114 were updated since the last run, but only by Bot-MArley's own review and bot activity (heads unchanged), so nothing was redone. No `review incomplete`, `no GPT review`, `no Sage review` or `post_failed` entries are waiting for a retry, and no linked backlog issue changed.
- **Newly needs maintainer attention / 🔴 SLA breaches:** none new. Existing 🔴 and 🟡 unchanged apart from the days counting up.
- **Auto-approved this run:** none.
- **Feedback posted this run:** none.
- **Reporter replies / 7-day reminders:** no new replies since the ones already recorded.
- **Schema collisions:** unchanged.
- **PRs gone or new:** [frontend#3110](https://github.com/music-assistant/frontend/pull/3110) was merged at 02:34 UTC and is removed from state. New drafts recorded, not reviewed: server#7384, frontend#3116.
- **Failures / notes:** none. No muted PRs.

## Previous run (23:44 UTC, Nov 4)

**Run:** 2026-11-04T23:44:56Z

- **Reviewed this run:** [server#7316](https://github.com/music-assistant/server/pull/7316) (new head 320ec87), [server#7383](https://github.com/music-assistant/server/pull/7383) (new), [models#447](https://github.com/music-assistant/models/pull/447) (comment only). server#7377 and frontend#3089 showed only Bot-MArley's own activity, so nothing to redo. New drafts recorded, not reviewed: models#458, server#7382, server#7381, frontend#3115. models#456 is gone from the open list.
- **Newly needs maintainer attention / 🔴 SLA breaches:** [server#7383](https://github.com/music-assistant/server/pull/7383) (almost ready, see question 1). Existing 🔴 unchanged.
- **Auto-approved this run:** none.
- **Feedback posted this run:** [server#7316](https://github.com/music-assistant/server/pull/7316#pullrequestreview-5777647988) (1 problem: import watermarks use the non-persistent cache).
- **Reporter replies / 7-day reminders:** no new replies.
- **Schema collisions:** server#7316 no longer changes `API_SCHEMA_VERSION` (provider-only now), so the old 103 collision with server#7359 and server#7375 no longer involves it. server#7383 changes no schema constant.
- **Questions for a maintainer:** (1) server#7383: backlog#205 asks to name people next to `@music-assistant` and fill every missing documentation URL. The PR names nobody and `radio_playlist` documentation is still empty. Is that a follow-up? Nothing was posted on the PR. Its models pin bump is unreleased (models#457), which marcelveldt said is intended. The old critical-gate comment may still be on the PR. (2) models#447: marcelveldt asked dmoo500 how this relates to their share feature. It is unclear whether the author should wait for that.
- **Failures / notes:** none. server#7383 was dispatched to GPT/Sage without its backlog number (205); the results were ok. No muted PRs.

### Updated this run (supersedes the same PRs in the matrix and sections below)

| PR | size | verdict | status | notes |
|---|---|---|---|---|
| [server#7316 Import Audible app activity into Recently Played](https://github.com/music-assistant/server/pull/7316) | XL | almost ready | waiting for author | earlier points fixed; 1 problem posted (non-persistent watermarks); GPT ok, Sage ok |
| [server#7383 Mark every provider as core or community maintained](https://github.com/music-assistant/server/pull/7383) | L | almost ready | needs maintainer attention | `spec 8/10` partial, see question 1; GPT ok, Sage ok; not posted |
| [models#447 Add shared item sharing response models](https://github.com/music-assistant/models/pull/447) | M | almost ready | waiting for author | open Team question to another contributor; GPT/Sage ok |

<details><summary>server#7316 review detail (team only)</summary>

- Posted problem: `mass.cache.set` at `audible/__init__.py:522` is non-persistent (30 day expiry), so a cache clear re-imports 180 days of history.
- GPT: critical "older Audible annotation can overwrite newer MA progress" (unproven, not confirmed: needs a read of `mark_item_played` handling); critical "completed book without an existing row records no completion" (unproven); minor private docstring (confirmed minor).
- Sage: watermark persistence (confirmed, posted); over-engineered batching/timestamp parsing (minor); hourly poll not configurable (minor); PR description style (not a code finding).
- Claude minors: magic number 60 (`:94`), dead plain-string watermark branch, no translation_key on the task, over-broad `except` in `remote_history.py:310`.

</details>

<details><summary>server#7383 review detail (team only)</summary>

- No critical or problem findings. 139 manifests/scripts; `tier` valid everywhere (50 core, 86 community); runtime ignores unknown keys under the current models pin. No schema change needed.
- Spec (backlog#205): tier on manifests, validator, casing, stage: met. Documentation: partly met (`radio_playlist` empty). People next to `@music-assistant`: not met. API sends tier: waits on models release. Frontend: not applicable here.
- GPT: private docstring in `scripts/check_manifests.py:155` (minor, confirmed). Sage: scope creep (rejected, those fixes are in the spec) and codeowner re-casing noise (rejected, in the spec).

</details>

## Previous run (22:45 UTC, Nov 4)

**Run:** 2026-11-04T22:45:27Z

- **Reviewed this run:** [server#7380](https://github.com/music-assistant/server/pull/7380) (new), [server#7377](https://github.com/music-assistant/server/pull/7377) (new head 62d7cc9), [server#7374](https://github.com/music-assistant/server/pull/7374) (new head 8883344), [server#7373](https://github.com/music-assistant/server/pull/7373) (comments only, head 4192ba3 re-checked), [frontend#3114](https://github.com/music-assistant/frontend/pull/3114) (new head 442c9f8), [frontend#3089](https://github.com/music-assistant/frontend/pull/3089) (new head bac5135). New drafts recorded, not reviewed: server#7379, server#7376; frontend#3015 (new head, draft).
- **Newly needs maintainer attention / 🔴 SLA breaches:** [server#7374](https://github.com/music-assistant/server/pull/7374) is **ready to merge** (merge before frontend#3114); [frontend#3114](https://github.com/music-assistant/frontend/pull/3114) is waiting for server#7374 and a frontend review. Existing 🔴 unchanged.
- **Auto-approved this run:** none (server#7374 touches core code, so it is not eligible).
- **Feedback posted this run:** [server#7380](https://github.com/music-assistant/server/pull/7380#pullrequestreview-5777047573) (1 critical, 1 problem), [server#7377](https://github.com/music-assistant/server/pull/7377#pullrequestreview-5777053235) (1 problem), [frontend#3089](https://github.com/music-assistant/frontend/pull/3089#pullrequestreview-5777049171) (no requested changes).
- **Reporter replies / 7-day reminders:** no new replies (server#7363 / support#6977 already flagged; the other old ones unchanged).
- **Schema collisions:** unchanged: `API_SCHEMA_VERSION` 103 is set by server#7359, server#7375 and server#7316 (maintainers only). None of this run's PRs changes a schema constant.
- **Questions for a maintainer:** (1) server#7380: marcelveldt (Team) already said he won't accept the librespot fallback; should it just be closed? (2) server#7373: two problems below were not posted, see "Failures / notes". (3) frontend#3089: reka `Combobox` vs the spec's Popover + Command, and the unticked AI-policy box. Earlier questions unchanged.
- **Failures / notes:** **server#7373 and server#7374:** no review posted on the new head, because the head already carries Bot-MArley entries (the responder's thread replies) and a repeat needs `allow_repeat`, which this run isn't told to use. server#7373 has two problems nobody has raised yet; a maintainer can post them from the section below. No muted PRs. All GPT and OHF-Sage results came back `ok`.

### Updated this run (supersedes the same PRs in the matrix and sections below)

| PR | size | verdict | status | notes |
|---|---|---|---|---|
| [server#7380 Spotify: add optional librespot fallback for Soloist](https://github.com/music-assistant/server/pull/7380) | L | not ready yet | waiting for author | new; `open maintainer point` (marcelveldt rejects the feature); critical: bypasses Spotify's per-account stream limit; 1 problem posted; GPT ok, Sage ok |
| [server#7377 Play the live Apple Music radio stations](https://github.com/music-assistant/server/pull/7377) | XL | almost ready | waiting for author | earlier points all fixed; 1 problem posted (no tests for the subsample decrypt path); GPT ok, Sage ok |
| [server#7374 Browse every Discover row in full under discover://](https://github.com/music-assistant/server/pull/7374) | M | ready to merge | needs maintainer attention | earlier problem fixed; only minors; `behind dev`; GPT ok, Sage ok; merge before frontend#3114 |
| [server#7373 Move the AI playlist artwork onto the shared task and throttle helpers](https://github.com/music-assistant/server/pull/7373) | XL | almost ready | waiting for author | earlier 3 points fixed; 2 new problems, **not posted**; `behind dev`; GPT ok, Sage ok |
| [frontend#3114 Open a Discover section in full by clicking its title](https://github.com/music-assistant/frontend/pull/3114) | M | almost ready | needs maintainer attention | earlier points fixed; needs server#7374 merged first; minors only |
| [frontend#3089 Add a combobox component and use it in the link alias dialog](https://github.com/music-assistant/frontend/pull/3089) | L | almost ready | needs maintainer attention | `spec 5/7`; no requested changes posted; GPT ok, Sage ok; open maintainer question (reka Combobox base) |

<details><summary>server#7380 librespot fallback for Soloist (L, not ready yet, waiting for author)</summary>

Opt-in librespot fallback for the Spotify Soloist backend: when Soloist cannot start a stream (its run is busy, or Spotify says the account is already playing elsewhere), the stream is retried once via librespot, and `max_concurrent_streams` goes from 1 to 3. Merges cleanly; no schema constants change; blast radius is limited to a new optional attribute on `ProviderStreamLimitError`.

- **Human reviews:** marcelveldt (Team): "no reason to accept this PR", use librespot as the backend or add more instances: [comment](https://github.com/music-assistant/server/pull/7380#issuecomment-6643735489). Open; author has not replied.
- **Posted:** https://github.com/music-assistant/server/pull/7380#pullrequestreview-5777047573
- **Confirmed:** [CRITICAL] account-busy fallback bypasses the Spotify concurrent-stream limit (provider.py:359, audio.py:4024); [PROBLEM] setup_flow.py:495 writes config before `finish()`.
- **Rejected / minor:** GPT normalization on fallback, Soloist run matching and revoked-credential reauth: not shown to be reachable by reading, not posted. Sage: broad `except` in `_setup_fallback_backend` and fallback unload ordering are plausible but minor; hard-coded 3 in the semaphore; long comments and long private docstrings.
</details>

<details><summary>server#7377 Apple Music live radio (XL, almost ready, waiting for author)</summary>

All earlier Bot-MArley points are fixed in 62d7cc9 (URL leak in diagnostics, refused key re-requested, `aclosing`, error text). Source follows the usage policy (in-memory decrypt, throttled license calls, readrate kept).

- **Human reviews:** none.
- **Posted:** https://github.com/music-assistant/server/pull/7377#pullrequestreview-5777053235 (tests for the `senc` subsample layout).
- **Rejected:** GPT critical, `renew_at` not refreshed after a key rotation: unproven (renewals reschedule themselves and it depends on Apple's license timings), kept as minor.
- **Minor (dashboard only):** stale comment in `recommendations.py:132`; private helpers above the public class in `live_radio.py:176`; `UnsupportedEncryptionError` is a `ValueError`; duplicated Widevine boilerplate and private-member access in `_get_license`; own master-playlist parser; no assertion for `-readrate` in the stream-details test.
</details>

<details><summary>server#7374 discover:// browse (M, ready to merge, needs maintainer attention)</summary>

Adds `discover://` browse levels so every Discover row can be opened in full; random rows get a stable seed. Only isolated new branches; no schema change.

- **Human reviews:** none. Bot-MArley's earlier [PROBLEM] (random rows paged without a seed) is fixed and confirmed in the thread.
- **Minor (dashboard only):** without a `random_seed` the opened random rows always show the same order (the frontend sends none); library rows are capped at 500 items; double provider call in the `limit is None` branch; long private docstrings.
- Nothing posted: no requested changes, and the head already has Bot-MArley entries.
</details>

<details><summary>server#7373 AI playlist artwork on shared helpers (XL, almost ready, waiting for author)</summary>

Earlier 3 points (hung engine cooldown, one task per playlist, 15 vs 5 min) are fixed and confirmed in 4192ba3. Two problems remain, **not posted**:

1. [PROBLEM] `ai.py` `_start` sets `_working = True` and starts a cancellable background task; cancelling it while still pending (via `tasks/cancel`) removes it without running `_work`, so `_working` is never cleared and no artwork is generated until the provider reloads.
2. [PROBLEM] A playlist timeout now sets the engine cooldown on the shared engine provider (hass `ai_query` / openai_compatible), so one slow background request makes AI Radio, music quiz and smart-playlist queries on the same engine fail with `RateLimited` for 15 minutes.

Ready-to-post comment (needs `allow_repeat`):
```
1. [PROBLEM] If the "Generate AI playlist artwork" task is cancelled while it is still pending, `_work` never runs, so `_working` stays True and every later `_start` returns early until the provider reloads. Either drop the `_working` flag and rely on `run_background_task` returning the existing task for the same `task_id`, or pass `allow_cancel=False`.
2. [PROBLEM] The timeout-triggered cooldown now lives on the shared engine provider, so one slow playlist request blocks AI Radio, music quiz and smart playlists on the same engine for 15 minutes (AI Radio allows 180s, the playlist job gives up after 60s). Please keep that cooldown local to the playlist provider, or only start it for background callers.
```
Minor / rejected: GPT `_fetch_image` errors not mapped to `ProviderUnavailableError` (minor); long private docstrings.
</details>

<details><summary>frontend#3114 Discover title links (M, almost ready, needs maintainer attention)</summary>

Row titles link to `discover://<provider>/<id>` in Browse; breadcrumbs come from a tested `browsePathLevels()` helper. All four earlier points are fixed. Must merge after server#7374; `MIN_SERVER_SCHEMA_VERSION` needs no change (no schema bump, an older server only shows an empty list).

- **Human reviews:** none.
- **Minor (dashboard only):** unused `props` const in `TitleLink.vue:25`; docstring in `browse_path.ts:51` says "empty for a path without a provider" but it returns folder levels; the decorative `ChevronRight` lacks `aria-hidden`; "as before" comment in `BrowseView.vue:96`.
- Nothing posted: no requested changes, and the head already has Bot-MArley entries.
</details>

<details><summary>frontend#3089 combobox (L, almost ready, needs maintainer attention)</summary>

New shadcn-vue combobox (reka `ComboboxRoot`) used in the link alias dialog; fixes the empty alias list (`summary: false`). Clean, standards followed, no schema gating.

- **Human reviews:** none besides the author's replies; stvncode is requested. Copilot's last review on the head has no open threads. Merges cleanly; CI green.
- **Posted:** https://github.com/music-assistant/frontend/pull/3089#pullrequestreview-5777049171 (no requested changes).
- **Spec (backlog#371):** component exists, met; single select, met; free text, met; multiple select, partly met (typed text is lost on blur in multiple + free-text mode); "built from popover and command", **not met** (reka Combobox, open maintainer question); tried in one caller, met; IconPicker / ConfigEntryField, not applicable (#244).
- **Notes:** the "AI Policy" checkbox in the PR body is unticked. Minor: 450 ms real wait in `GenreDialogs.test.ts:202` (use fake timers).
</details>

---

## Previous run (21:45 UTC, Nov 4)


**Run:** 2026-11-04T21:45:03Z

- **Reviewed this run:** [server#7377](https://github.com/music-assistant/server/pull/7377) (new head f4e2c39), [server#7373](https://github.com/music-assistant/server/pull/7373) (new head 4192ba3), [server#7316](https://github.com/music-assistant/server/pull/7316) (new head 363e8e0), [frontend#3114](https://github.com/music-assistant/frontend/pull/3114) (new) and [frontend#3089](https://github.com/music-assistant/frontend/pull/3089) (new head 7866190, already covered by a Bot-MArley review from 21:23; verdict redone only). frontend#3113 only had bot activity. 137 open PRs checked.
- **Newly needs maintainer attention / 🔴 SLA breaches:** none new. Existing 🔴 unchanged.
- **Auto-approved this run:** none.
- **Feedback posted this run:** [server#7377](https://github.com/music-assistant/server/pull/7377#pullrequestreview-5776397818) (4 problems), [server#7316](https://github.com/music-assistant/server/pull/7316#pullrequestreview-5776398842) (3 problems), [frontend#3114](https://github.com/music-assistant/frontend/pull/3114#pullrequestreview-5776399393) (4 problems).
- **Reporter replies / 7-day reminders:** no new replies (server#7363 / support#6977 already flagged).
- **Schema collisions:** unchanged: `API_SCHEMA_VERSION` 103 is set by server#7359, server#7375 and now also server#7316 (maintainers only).
- **Questions for a maintainer:** (1) server#7316: fmunkes' request to drop the core changes is still unanswered by the author; the PR also changes Recently Played for every user. (2) frontend#3114 needs server#7374 first (lockstep); does the previous stable server break on `discover://` links so that `MIN_SERVER_SCHEMA_VERSION` must be raised? Unproven. Earlier questions unchanged (frontend#3089 combobox build vs backlog#371).
- **Failures / notes:** **server#7373: the review was prepared but not posted.** The `Post review` workflow skipped it because the head already has Bot-MArley review entries (the responder's thread replies at 21:47), and a repeat needs `allow_repeat`, which this run isn't told to use. A maintainer may dispatch it with `allow_repeat=true`, or post the points in the section below. No muted PRs. GPT and Sage results came back ok for all five PRs.

### Updated this run (supersedes the same PRs in the matrix and sections below)

| PR | size | verdict | status | notes |
|---|---|---|---|---|
| [server#7377 Play the live Apple Music radio stations](https://github.com/music-assistant/server/pull/7377) | XL | almost ready | waiting for author | earlier critical fixed; 4 problems posted; `behind dev`; merges cleanly; GPT ok, Sage ok |
| [server#7373 Move the AI playlist artwork onto the shared task and throttle helpers](https://github.com/music-assistant/server/pull/7373) | XL | almost ready | waiting for author | 3 problems found, **not posted** (see run summary); `behind dev`; GPT ok, Sage ok |
| [server#7316 Import Audible app activity into Recently Played](https://github.com/music-assistant/server/pull/7316) | XL | not ready yet | waiting for author | `open maintainer point` (fmunkes: no core changes); `schema collision with #7359, #7375` (API 103); 3 problems posted; `behind dev`; GPT ok, Sage ok |
| [frontend#3114 Open a Discover section in full by clicking its title](https://github.com/music-assistant/frontend/pull/3114) | M | almost ready | waiting for author | new, first-time contributor; needs server#7374; 4 problems posted; GPT ok, Sage ok |
| [frontend#3089 Add a combobox component and use it in the link alias dialog](https://github.com/music-assistant/frontend/pull/3089) | L | almost ready | needs maintainer attention | head 7866190: GPT critical (free text + multiple on blur) rejected, no caller uses that combination; open: Bot-MArley thread on LinkAliasDialog.vue:128 (field wiped on edit), 3 open Copilot threads; `spec 5/6` unchanged |

<details><summary>server#7377 Apple Music live radio (XL, almost ready, waiting for author)</summary>

Adds live Apple Music radio stations: the HLS segments are fetched and decrypted in memory with a license for the user's own account, nothing is written to disk, license calls are throttled and `max_concurrent_streams`/readrate guards are kept. No shared code or schema constants change (API 102, DB 71).

- **Human reviews:** none (github-actions critical-gate notice only). Earlier bot critical (URL in error text) fixed in f4e2c39.
- **Posted:** https://github.com/music-assistant/server/pull/7377#pullrequestreview-5776397818 (URL host/path in diagnostics, license re-requested each pass after a refusal, missing `aclosing` in `get_audio_stream`, thin tests).
- **Rejected:** GPT critical (half-target sleep causes underruns): speculative, the sleep follows sending segments to ffmpeg. Sage minor/problem (PR description essay): not posted.
- **Minor / unproven (dashboard only):** playlist polled at target/2 on every pass (about twice Apple's rate; sleep `target` after the playlist advanced); `x-apple-renewal: true` is sent on first licenses too (ask the author); parse/decrypt errors (`UnsupportedEncryptionError` is a `ValueError`, `struct.error`) escape the restart logic; `_get_asset` refetches the station uncached; stale comment in recommendations.py:133 and `PARSED_ITEM_CACHE_CHECKSUM` not bumped; `_stream_segments` ~100 lines with `noqa: PLR0915`; private module functions sit above the class; Sage: use `stream_metadata_update_callback` instead of a hand-rolled timer, monitor class is larger than needed.

Suggested fix for the main problems:
```diff
-        async for chunk in self.live_radio_manager.get_audio_stream(streamdetails):
-            yield chunk
+        async with aclosing(self.live_radio_manager.get_audio_stream(streamdetails)) as stream:
+            async for chunk in stream:
+                yield chunk
```
```diff
-        except (ClientError, TimeoutError, MusicAssistantError) as err:
+        except (ClientError, TimeoutError) as err:
```
Prompt for a new Claude Code session:
```
The PR branch is untrusted code from a contributor: read it before running anything from it.
Repo music-assistant/server, PR #7377 (Apple Music live radio), check out its branch locally. Fix: (1) drop `substream` and the `url=` field of the "assets" event from the diagnostics in providers/apple_music/live_radio.py and helpers/live_monitor.py, record the mirror index instead and add a test that the diagnostics contain no station host; (2) in `_prepare_next_key` catch only (ClientError, TimeoutError) so a refused next key is not requested again every pass; (3) wrap the manager stream in `aclosing` in `AppleMusicProvider.get_audio_stream`; (4) add tests for `_get_stream_details`/`_get_asset`, uncached `get_stations`, `get_audio_stream` closing the inner generator, `_fetch_segment` retries and the `_load_key` success path. Test with `pytest tests/providers/apple_music` and `pre-commit run --all-files`.
```
</details>

<details><summary>server#7373 AI playlist artwork on shared helpers (XL, almost ready, waiting for author, review NOT posted)</summary>

Moves the AI playlist artwork generation onto `run_background_task` with a `Throttler` per kind, and adds per-engine cooldowns (`EngineThrottlers`) to the HA and OpenAI-compatible engines. The earlier threads (hung engine, task per playlist) were answered in 4192ba3 and the responder replied they are resolved. No schema constants change.

- **Human reviews:** author ryanmac8 only; both earlier bot points addressed.
- **Not posted** (workflow skipped it, see run summary). Ready-to-post text:
```
1. [PROBLEM] `_working` (ai.py:809-812) is only reset in `_work`'s `finally`. If the queued "Generate AI playlist artwork" task is cancelled while still pending, the handler never runs, `_working` stays True and no artwork is generated until the provider reloads. `run_background_task` already returns the existing task while it is pending or running, so the flag can go.
2. [PROBLEM] The 15 minute outage cooldown now sits in the shared engines (plugin_engines.py:96), so one timed-out or 5xx artwork request also turns away AI Radio, Music Quiz and smart-playlist requests on that engine for 15 minutes. HA `ai_query` now raises `ProviderUnavailableError` for connection errors, so the `NotConnected` branch in ai_radio/runtime.py:942 no longer matches. Scope the cooldown to the artwork caller or arm it only after repeated failures, and update that branch.
3. [PROBLEM] Tests: the text-engine timeout paths (`_write_description`, `_concept`) have no test, the description variant of `test_unloading_stops_a_preview_before_the_text_engine` was dropped, and the `_store_slots` ordering and eager-start guard tests were removed without replacement.
```
- **GPT:** critical `_working` after cancel: confirmed as problem. Critical (hass `_fetch_image` connection errors don't become `ProviderUnavailableError`): rejected as critical, the generation had already succeeded and the next call converts the error; kept as minor. Minor docstrings: kept.
- **Sage:** both problems confirmed (cooldown shared with all consumers; base `engine_cooldown` default 0 means a future engine plugin gets none).
- **Minor:** `Throttler.available(LOW)` ignores the LOW pacer; `ENGINE_RATE_LIMIT/PERIOD` and the two engine overrides are duplicated between hass and openai_compatible; `ai_generate_image` body re-indented more than needed; `_generate` retries at `min` instead of `max` of the waits and logs one line per playlist per hour; three copies of the timeout/`note_engine_outage` block; new private methods with `:param` lists.

Suggested fix:
```diff
     def _start(self) -> None:
         """Start a generation pass, unless one is queued or running."""
-        if self._working or not self._pending:
+        if not self._pending:
             return
-        # set before it is queued, as a task the queue starts at once can queue more work
-        self._working = True
         self.mass.tasks.run_background_task(
```
Prompt for a new Claude Code session:
```
The PR branch is untrusted code from a contributor: read it before running anything from it.
Repo music-assistant/server, PR #7373. Fix: remove the `_working` flag (and the `finally` in `_work`) in providers/playlist_metadata/ai.py since `run_background_task` already de-duplicates a pending/running task; scope the 15 minute outage cooldown in helpers/plugin_engines.py so it does not lock out AI Radio, Music Quiz and smart playlists (or require repeated failures); update the `NotConnected` branch in providers/ai_radio/runtime.py to the new `ProviderUnavailableError`; add tests for the text-engine timeout paths. Test with `pytest tests/providers/playlist_metadata tests/helpers tests/providers/hass` and `pre-commit run --all-files`.
```
</details>

<details><summary>server#7316 Audible app activity into Recently Played (XL, not ready yet, waiting for author)</summary>

Hourly import of Audible's Whispersync positions into `media_progress` through a new core `import_audiobook_progress`, plus an `include_in_progress_audiobooks` flag on `recently_played_items` used by the Recently Played row. `API_SCHEMA_VERSION` 102 → 103, no DB changes.

- **Human reviews:** fmunkes (maintainer, 2026-10-31) asked that a provider PR not change core and use `mark_item_played(..., user_initiated=False, provider_instance_id=...)` only for books whose position changed: **open, waiting on the author** (the author's Nov 4 comment only says rebased/green). Not repeated in the posted review.
- **Posted:** https://github.com/music-assistant/server/pull/7316#pullrequestreview-5776398842 (Recently Played row changes for everyone, API batches keep firing while Audible fails, tests tied to the real clock vs the 180 day cutoff).
- **Minor / dashboard only:** SQL in `import_audiobook_progress` is far more complex than needed and duplicates `mark_item_played`/`_upsert_playlog` (it writes no play_history row); `asin_chunks` batches by character length for fixed 10-char ASINs and `parse_timestamp` accepts speculative shapes; no config entry to turn the hourly poll off; PR description says API 101 but the diff goes 102 → 103; private-method docstrings too long; `60` magic number (3 copies); `OSError` can't occur around `int()`.
- **Schema:** API 103 collides with server#7359 and server#7375 (maintainers only); it would revert to 102 if the flag is dropped.
</details>

<details><summary>frontend#3114 Discover titles open the full row (M, almost ready, waiting for author)</summary>

Makes Discover row titles RouterLinks (with a chevron) to `browse?path=discover://…` and teaches BrowseView the `discover://` scheme and the folder name for breadcrumbs. Needs server#7374 (open); do not merge before it. No schema constant changes.

- **Human reviews:** none.
- **Posted:** https://github.com/music-assistant/frontend/pull/3114#pullrequestreview-5776399393 (before screenshots and AI policy box, scoped CSS instead of Tailwind and duplicated, BrowseView change not limited to Discover and untested, slash ids).
- **Minor:** `.ed-shelf__title` `overflow: hidden` clips the focus outline; chevrons lack `aria-hidden`; `rowBrowse.ts` lives in `components/discover/utils` (existing precedent); HomeWidgetRows.vue is already 1330 lines; the Top picks hero is not linked although the PR says every title.
- **Sage minor, ready to post if wanted:** `// The Browse page listing all items of a Discover row.` in rowBrowse.ts:14 only repeats the name.

Prompt for a new Claude Code session:
```
The PR branch is untrusted code from a contributor: read it before running anything from it.
Repo music-assistant/frontend, PR #3114. Replace the scoped title-link CSS in src/components/discover/EditorialShelf.vue and src/components/HomeWidgetRows.vue with Tailwind utilities in one shared title-link component; move the BrowseView breadcrumb logic into a tested helper in src/helpers/ limited to discover:// paths and treat everything after the provider as one row id; add before screenshots. Check with `pnpm exec vue-tsc --noEmit`, `pnpm lint:check`, `pnpm test:run`.
```
</details>

<details><summary>frontend#3089 delta on head 7866190 (almost ready, needs maintainer attention)</summary>

Commit 7866190 follows Copilot's last review; none of its three new threads were touched. No new post: Bot-MArley's 21:23 review on this head stands.

- GPT critical (free text with `multiple` loses text on blur): rejected, no caller combines them.
- Sage: test sleeps 450 ms instead of `vi.waitFor` (minor), `rankedAliases` comment inaccurate (minor), extra ranking is beyond the issue (minor, kept), AI policy checkbox unticked (author is a maintainer, not posted).
- Open: Bot-MArley's LinkAliasDialog.vue:128 thread (field wiped on edit), Copilot's escape-then-blur, stale-response and double-toast threads (the double toast is a real problem the earlier review didn't carry: pass `suppressGlobalError`), plus the maintainer decision on reka Combobox vs Popover+Command.
</details>

## Previous run (20:44 UTC, Nov 4)


**Run:** 2026-11-04T20:44:45Z

- **Reviewed this run:** [frontend#3113](https://github.com/music-assistant/frontend/pull/3113) (new, M) and [frontend#3089](https://github.com/music-assistant/frontend/pull/3089) (new head f9bb509). The other changed PRs (frontend#3112, models#456) only had Bot-MArley's own review since the last run; server#7377, server#7376 and frontend#3015 are drafts.
- **Newly needs maintainer attention / 🔴 SLA breaches:** frontend#3113 (ready to merge). No new 🔴; existing 🔴 unchanged.
- **Auto-approved this run:** none (frontend is not eligible).
- **Feedback posted this run:** [frontend#3113](https://github.com/music-assistant/frontend/pull/3113) and [frontend#3089](https://github.com/music-assistant/frontend/pull/3089): no requested changes on either.
- **Reporter replies / 7-day reminders:** no new replies (server#7363 / support#6977 already flagged).
- **Schema collisions:** unchanged: `API_SCHEMA_VERSION` 103 is set by both server#7359 and server#7375 (maintainers only).
- **Questions for a maintainer:** unchanged from the previous run (frontend#3089 combobox build vs backlog#371, and the earlier ones).
- **Failures / notes:** none. No muted PRs. GPT and Sage results came back ok for both PRs.

### Updated this run (supersedes the same PRs in the matrix and sections below)

| PR | size | verdict | status | notes |
|---|---|---|---|---|
| [frontend#3113 Enable seeded random sorting in paginated listings](https://github.com/music-assistant/frontend/pull/3113) | M | ready to merge | needs maintainer attention | `spec 2/2` backlog#348 frontend part met; CI green; GPT ok (none), Sage ok (1 rejected) |
| [frontend#3089 Add a combobox component and use it in the link alias dialog](https://github.com/music-assistant/frontend/pull/3089) | L | almost ready | needs maintainer attention | `spec 5/6` (popover+command build is for a maintainer to confirm); new head fixes Copilot's points; GPT/Sage findings rejected |

<details><summary>frontend#3113 Seeded random sorting (M, ready to merge, needs maintainer attention)</summary>

Removes the filter that hid Random and Random (least played first) on paged listings and sends one `random_seed` per listing load (kept across pages, new on refresh or filter change) through every library and genre loader. The server accepts `random_seed` on dev (API 102 = MIN_SERVER_SCHEMA_VERSION).

- **Human reviews:** none.
- **Spec backlog#348, frontend part:** one seed per load: met (`useItemsListing.ts`); Random shown again on paged library views: met. backlog#280 is closed.
- **Posted:** no requested changes, https://github.com/music-assistant/frontend/pull/3113
- **Sage critical rejected:** claimed other paged listings (playlist tracks, browse, podcast episodes, similar tracks, artist sub-listings) now show Random without a seed. The server only lists random for library and genre listings (`LISTING_SORT_OPTIONS`, `sorting.py`), so those never offer it.
- **Minor (dashboard only):** the conditional spread for `random_seed` in `api/index.ts` could be a plain `random_seed`, since undefined keys are dropped on serialisation.
</details>

<details><summary>frontend#3089 delta on head f9bb509 (almost ready)</summary>

New commit 1398bff drops a stale alias pick when the search is edited, keeps an untouched selection on Enter, clears stale options on a new search and caps the list height; tests added for each.

- GPT critical 1 (genre.ts fallback only runs when no alias matches at all): rejected; needs a server result mixing a localized-name-only genre with another genre that has a literal match, and the fallback was added on request.
- GPT critical 2 (multi-select skips free text on blur): rejected; Enter commits in multi mode and the dialog uses single mode.
- Sage problem (rankedAliases is scope creep): rejected, it fixes server results being hidden, as asked in the earlier review. Sage minor (client-side workaround for server search): kept as minor.
- Posted: follow-up on the new head, no requested changes.
</details>

## Previous run (19:44 UTC, Nov 4)

**Run:** 2026-11-04T19:44:54Z

- **Reviewed this run:** [server#7377](https://github.com/music-assistant/server/pull/7377) (new), [frontend#3015](https://github.com/music-assistant/frontend/pull/3015) (new head 5118217), [models#456](https://github.com/music-assistant/models/pull/456) (new), [frontend#3112](https://github.com/music-assistant/frontend/pull/3112) (new; head moved to 0871839 mid-run, re-checked) and [server#7375](https://github.com/music-assistant/server/pull/7375) (new; the responder already reviewed and posted on this head). 134 open PRs checked; the other updates since 18:44Z were bots or Bot-MArley's own posts (server#7374, #7373, frontend#3034).
- **Newly needs maintainer attention / 🔴 SLA breaches:** models#456, frontend#3112 and server#7375 (all ready to merge). No new 🔴; existing 🔴 unchanged, longest: aioslimproto#558, server#6882, aioslimproto#581, frontend#3004.
- **Auto-approved this run:** none (server#7375 touches core statistics, not a single provider; the others are not eligible).
- **Feedback posted this run:** [server#7377](https://github.com/music-assistant/server/pull/7377#pullrequestreview-5774831751) (1 critical, 4 problems), [frontend#3015](https://github.com/music-assistant/frontend/pull/3015#pullrequestreview-5774832852) (3 problems), [models#456](https://github.com/music-assistant/models/pull/456#pullrequestreview-5774841118) (looks good), [frontend#3112](https://github.com/music-assistant/frontend/pull/3112#pullrequestreview-5774895859) (looks good). server#7375: the responder's [review](https://github.com/music-assistant/server/pull/7375#pullrequestreview-5774701084) stands.
- **Reporter replies / 7-day reminders:** no new replies. Still no reply after more than 7 days: support#6847 (server#7159) and support#6832 (server#7124).
- **Schema collisions:** `API_SCHEMA_VERSION` 103 is set by both server#7359 and server#7375. Whichever merges second loses its bump (maintainers only, not posted on the PRs).
- **Questions for a maintainer:** unchanged from the previous run. New: (1) server#7377 decrypts Widevine live radio in memory with the user's own token; I found no usage-policy violation, but it is the kind of change a maintainer should look at. (2) server#7375: should multi-user statistics follow the central `allow_impersonation` dispatch (single `user` only) or the per-method `users.impersonate` check it adds? (3) frontend#3112 should merge together with server#7375 (label "Waiting on backend").
- **Failures / notes:** none. No muted PRs. All GPT and Sage results came back ok.

### Updated this run (supersedes the same PRs in the matrix and sections below)

| PR | size | verdict | status | notes |
|---|---|---|---|---|
| [server#7377 Play the live Apple Music radio stations](https://github.com/music-assistant/server/pull/7377) | L | not ready yet | waiting for author | new, first-time contributor; 1 critical (signed URL in error text) and 4 problems posted; merges cleanly; GPT ok, Sage ok |
| [frontend#3015 Add listing counts and seeded random sorting](https://github.com/music-assistant/frontend/pull/3015) | XL | not ready yet | waiting for author | `spec 2/2` backlog#348 frontend part met; 3 problems posted (blocked on server#7376 and models#456, bundles two features, no before screenshots); GPT ok, Sage ok |
| [models#456 Add release-date sorting for media listings](https://github.com/music-assistant/models/pull/456) | S | ready to merge | needs maintainer attention | new; no findings; GPT ok, Sage ok; server#7376 needs it |
| [frontend#3112 Let admins view the statistics of other or all users](https://github.com/music-assistant/frontend/pull/3112) | L | ready to merge | needs maintainer attention | new; no findings, 2 minors; merge together with server#7375; GPT ok, Sage ok |
| [server#7375 Allow admins to combine statistics of several users](https://github.com/music-assistant/server/pull/7375) | M | ready to merge | needs maintainer attention | `schema collision with #7359` (API 103); no findings; CI green; not auto-approvable (not a single provider); GPT ok, Sage ok (1 rejected) |

<details><summary>server#7377 Apple Music live radio (L, not ready yet, waiting for author)</summary>

Adds live Apple Music radio: station listing, HLS playback with in-memory Widevine/cbcs decryption using the account's own token, key rotation, license renewal and now-playing from emsg/ID3. Merges cleanly onto dev. No usage-policy violation found (no URL exposed on purpose, nothing written to disk, readrate pacing and concurrent-stream limit kept).

- **Human reviews:** none.
- **Spec:** no backlog item linked (support#3758 only). **Hardware:** not needed (no player provider).
- **Posted:** [review](https://github.com/music-assistant/server/pull/7377#pullrequestreview-5774831751) with 1 critical and 3 inline problems.
- **Team only:** Claude: critical: raw aiohttp error text with signed URL stored in the end reason and log (`live_radio.py:323`); problems: failed key prefetch drops the playlist (`:357`), HTTP errors on license renewal retried forever (`:589`), uncached and fragile stations browse (`provider.py:149`), license-failure test proves less than its name and renewal/refusal untested; minors below. GPT: next-key failure discards playlist, confirmed as a problem (recoverable via stall restart, not critical); 401/403 on renewal retried, confirmed as a problem. Sage: duplicated Widevine setup, confirmed as minor (the posted problems already cover the rest); uncached `get_stations` confirmed (same as ours); heavy diagnostics in `live_monitor.py` kept as a minor/KISS note; PR description not following the template: not posted.
  ```
  [MINOR] `_get_license` repeats the Widevine Device/Cdm setup from `AppleMusicStreamingManager` and reads its private `_decrypt_client_id`, `_decrypt_private_key` and `_decryption_headers`. A shared helper would avoid both.
  ```
  ```
  [MINOR] `substream` in the diagnostics keeps the CDN host and path (`_safe_url` only drops the query). Consider only a short label such as "primary" or "mirror 2".
  ```
  ```
  [MINOR] `PARSED_ITEM_CACHE_CHECKSUM` isn't bumped although `parse_station` output changed, so cached search results keep hiding live stations until they expire.
  ```
  ```
  [MINOR] `_remember_position` runs for every segment, so pressing play on the same station within 120 s resumes up to two minutes behind live. Remember the position only on the restart path.
  ```
  Other minors: untyped `dict` in `StreamDetails.data`, `_stream_segments` needs `noqa: PLR0915` and the file is 681 lines, private helpers above the public class, ID3 text encoding ignored, `renew_at` not recalculated after a key rotation, tests patch the global `asyncio.sleep`.
</details>

<details><summary>frontend#3015 Listing counts and seeded random (XL, not ready yet, waiting for author)</summary>

Head 5118217 reworks the artist shelves to server-side counts, release-date sort and a 50 item cap, and brings back seeded Random sorting for library and genre listings. Merges cleanly. MIN_SERVER_SCHEMA_VERSION is 102, equal to dev, so it needs no bump.

- **Human reviews:** none open; earlier Copilot threads fixed.
- **Spec:** [backlog#348](https://github.com/music-assistant/backlog/issues/348): seed per load met, Random again on paged library views met, server items n/a (server#7078 merged). [backlog#280](https://github.com/music-assistant/backlog/issues/280) closed, delivered by frontend#2998. Shelf counts, 50 item cap and release-date sort have no backlog spec: a maintainer should confirm they belong in this PR.
- **Posted:** [review](https://github.com/music-assistant/frontend/pull/3015#pullrequestreview-5774832852) with 1 inline problem (earlier [review](https://github.com/music-assistant/frontend/pull/3015#pullrequestreview-5773944914) on the previous head).
- **Team only:** Claude: problem: `release_date` request fails on current dev until server#7376 and models#456 land (the PR body says so; posted as a merge-order point); problem: two features in one PR; problem: only after screenshots. Blast radius: removed Random filter in `useItemsListing` is safe because the server offers Random only on library and genre listings (all callers pass `randomSeed`), `fetchOnce` callers write only to their own refs. GPT: MIN_SERVER_SCHEMA_VERSION must be raised, rejected (already 102, equal to dev; stable and 2.11 betas are below). Sage: split into two PRs confirmed; MIN_SERVER rejected as above; hard-coded 0 count for non-library artists (`artistData.ts:132,242`) unproven (needs a look at how the shelf label uses 0); duplicated top-tracks fallback and repeated `random_seed` spread kept as minors. The previous request to fetch releases once is superseded by this redesign (the shelves now issue two typed lists plus two counts).
  ```
  [MINOR] `ReleaseShelf` builds "View all (N)" by concatenating strings. Pass the count to a translation key with `{count}` as `ArtistTopTracksRow` does, so locales can place it.
  ```
  ```
  [MINOR] The comment in `useArtistRowData.ts` still says two rows on the same source share one request, which is no longer true.
  ```
  Other minors: `ArtistDetails.vue` shows "0 · …" for a zero count while other metas use a truthy check; the new count loaders and refetch prefixes have no tests; the `ArtistDetails` test keeps 60 mocked items next to `itemCount` 1; client-side `isSingleOrEp` filter is redundant after the server filter.
</details>

<details><summary>models#456 Release-date sort field (S, ready to merge, needs maintainer attention)</summary>

Adds `SortField.RELEASE_DATE` ("release_date") with a round-trip test. Same pattern as the other sort fields, no findings, merges cleanly. server#7376 (draft) depends on it.

- **Human reviews:** none. **Spec:** none linked. **Hardware:** not needed.
- **Posted:** [review](https://github.com/music-assistant/models/pull/456#pullrequestreview-5774841118), looks good. Not auto-approvable (only bot dependency bumps are).
- **Team only:** Claude: no findings. GPT: none. Sage: none.
</details>

<details><summary>frontend#3112 Statistics of other or all users (L, ready to merge, needs maintainer attention)</summary>

Adds a user selector for people with `users.impersonate`; the choice lives in `?users=` and is sent as `user_ids` to the six statistics commands. Head 0871839 only switches the heatmap title to the neutral wording (Copilot's point, fixed). Merges cleanly. Waits for server#7375 (label "Waiting on backend").

- **Human reviews:** fmunkes answered Copilot's heatmap title point (addressed). No other reviews. **Spec:** none linked. **Hardware:** not needed.
- **Posted:** [review](https://github.com/music-assistant/frontend/pull/3112#pullrequestreview-5774895859), looks good.
- **Team only:** Claude: no problems. `MIN_SERVER_SCHEMA_VERSION` question (a 102 server ignores `user_ids` and shows the admin's own data): not a finding, since 102 is the unreleased dev version and stable is far below. GPT: none. Sage: only a minor (tests for the neutral wording on the other cards), kept. Blast radius: `StatisticsTeaserRow` passes no `userIds`, behavior unchanged; router `replace` now keeps other query keys, only used by this route.
  ```
  [MINOR] The hero, top-artist and listening-window cards switch to the `_other_users` keys, but only the heatmap card has a test for it. A small `it.each` per card would cover the keys built from template strings.
  ```
  ```
  [MINOR] `statistics_users_count` has no singular form, so a single user not found in the loaded list reads "1 users". Use the plural pattern of `statistics_plays`: "{count} user | {count} users".
  ```
  Also minor: "All users" is stored as an explicit id list in the URL and includes service accounts; `getAllUsers` may show a double error toast.
</details>

<details><summary>server#7375 Combine statistics of several users (M, ready to merge, needs maintainer attention)</summary>

Adds an optional `user_ids` argument to the statistics commands; other users need `users.impersonate`. `API_SCHEMA_VERSION` 102 to 103 (collides with server#7359). CI green, merges cleanly, tests cover the scope check and summed counts.

- **Human reviews:** none (fmunkes requested the bot review).
- **Spec:** none linked. **Hardware:** not needed.
- **Posted:** the responder's [review](https://github.com/music-assistant/server/pull/7375#pullrequestreview-5774701084) on this head, looks good.
- **Team only:** Claude (responder): no findings. GPT: none. Sage: per-method impersonation check instead of the central `allow_impersonation` dispatch: rejected as a finding, the central mechanism takes a single `user` and cannot sum several users, left as a design question above ([cited decision](https://github.com/music-assistant/server/pull/4592#issuecomment-4894117854)).
</details>

## Previous run (18:44 UTC, Nov 4)

**Run:** 2026-11-04T18:44:53Z

- **Reviewed this run:** [server#7374](https://github.com/music-assistant/server/pull/7374) (new), [server#7373](https://github.com/music-assistant/server/pull/7373) (new), [frontend#3034](https://github.com/music-assistant/frontend/pull/3034) (new head f0449ba), [frontend#3015](https://github.com/music-assistant/frontend/pull/3015) (new head 624557a) and [server#7371](https://github.com/music-assistant/server/pull/7371) (human reply only, head unchanged). 129 open PRs checked; the other updates since 17:44Z were bots or Bot-MArley's own posts.
- **Newly needs maintainer attention / 🔴 SLA breaches:** frontend#3034 (now **ready to merge**, waits for a maintainer review; Marvin asked stvncode) and server#7371 (chrisuthe answered arturpragacz's open point at 17:47Z, so it is back with the maintainer). No new 🔴; existing 🔴 unchanged, longest: aioslimproto#558, server#6882, aioslimproto#581, frontend#3004.
- **Auto-approved this run:** none.
- **Feedback posted this run:** [server#7374](https://github.com/music-assistant/server/pull/7374#pullrequestreview-5773943469) (1 problem), [server#7373](https://github.com/music-assistant/server/pull/7373#pullrequestreview-5773944117) (2 problems), [frontend#3015](https://github.com/music-assistant/frontend/pull/3015#pullrequestreview-5773944914) (1 problem), [frontend#3034](https://github.com/music-assistant/frontend/pull/3034#pullrequestreview-5773945303) (looks good).
- **Reporter replies / 7-day reminders:** no new replies (the replies on server#7363, #7152, #7115, #6912 and frontend#3004 were already recorded).
- **Schema collisions:** none.
- **Questions for a maintainer:** unchanged from the previous run. New: server#7373's description says "no behaviour change" but the outage cooldown goes from 15 to 5 minutes (asked on the PR).
- **Failures / notes:** none. No muted PRs. All GPT and Sage results came back ok.

### Updated this run (supersedes the same PRs in the matrix and sections below)

| PR | size | verdict | status | notes |
|---|---|---|---|---|
| [server#7374 Browse every Discover row in full under discover://](https://github.com/music-assistant/server/pull/7374) | L | almost ready | waiting for author | new; 1 problem posted (random rows paged without a seed); merges cleanly; CI green; GPT ok, Sage ok |
| [server#7373 Move the AI playlist artwork onto the shared task and throttle helpers](https://github.com/music-assistant/server/pull/7373) | XL | almost ready | waiting for author | new; 2 problems posted (hung engine gets no cooldown, task per playlist crowds shared queue); merges cleanly; CI green; GPT ok, Sage ok |
| [frontend#3034 Show the played state of audiobook collections and keep their covers when filtered](https://github.com/music-assistant/frontend/pull/3034) | L | ready to merge | needs maintainer attention | `open maintainer point` (Marvin's request that stvncode reviews, nobody has yet); conflict resolved; deps merged; schema question moot (min is 102); CI green; GPT ok, Sage ok |
| [frontend#3015 Add listing counts and seeded random sorting](https://github.com/music-assistant/frontend/pull/3015) | XL | almost ready | waiting for author | `spec` backlog#348 frontend part met; both earlier problems fixed; 1 new problem posted (release list fetched twice per source); GPT ok, Sage ok |
| [server#7371 Pair Sendspin players on the Home Assistant host with their local token](https://github.com/music-assistant/server/pull/7371) | L | almost ready | needs maintainer attention | `open maintainer point`: chrisuthe answered arturpragacz's "does local_pairing need to be configurable" (17:47Z), arturpragacz's changes-requested stands; hardware test still asked |

<details><summary>server#7374 Discover rows under discover:// (L, almost ready, waiting for author)</summary>

Adds a `discover://` browse scheme (providers, rows, items) so each Discover row opens as a full Browse page, library rows up to 500 items. Merges cleanly, no schema impact, focused tests, no existing tests changed.

- **Human reviews:** none.
- **Spec:** no backlog item linked. **Hardware:** not needed.
- **Posted:** [review](https://github.com/music-assistant/server/pull/7374#pullrequestreview-5773943469) with 1 inline problem.
- **Team only:** Claude: 1 problem (random rows `RANDOM_PLAY_COUNT`/`RANDOM` without a seed, so every 50-item page is a new draw: duplicates and gaps), 3 minors. GPT: same point rated critical, confirmed as a problem; private docstring minor confirmed. Sage: same random-rows point confirmed (counted once); 500-row cap truncating "in full" kept as a note (design limit); translation_key namespace claim unproven (unclear without the recorded decision). Blast radius: `get_recommendation_items` only caller keeps the old call when `limit` is None; `browse` branch only for `discover://`.
  ```
  The row folders could carry over the row's `image`/`icon` and `is_playable`, like `MusicProvider.browse` does for its `recommendations` folder, so playable rows stay playable from the browse page.
  ```
  ```
  Optional: the two `get_recommendation_items` calls in the controller could become one by always passing `limit` with the Discover default (10) in a constant.
  ```
  ```
  Nit: `_get_row_items` is private, so a one-line docstring is enough.
  ```
</details>

<details><summary>server#7373 AI playlist artwork on shared helpers (XL, almost ready, waiting for author)</summary>

Moves the AI playlist artwork onto `Throttler`, `run_background_task` and a new `EngineThrottlers` used by the Home Assistant and OpenAI-compatible plugins; the follow-up Marvin asked for in #6901. Merges cleanly, CI green, no schema change.

- **Human reviews:** none. **Spec:** none linked (maintainer's request in #6901 partly met: engine backoff does not cover timeouts). **Hardware:** not needed.
- **Posted:** [review](https://github.com/music-assistant/server/pull/7373#pullrequestreview-5773944117), 2 inline problems, plus the 15 to 5 minute cooldown in the body.
- **Team only:** Claude: 2 problems, 4 minors. GPT: critical "work queued while a generation runs is dropped by `run_background_task` dedupe" rejected (needs a regenerate during a run, and the next refresh queues it again; hard to show it matters); private docstring minor confirmed. Sage: other engine plugins without `EngineThrottlers` return cooldown 0 (unproven, only HA and OpenAI exist); 5-minute cooldown confirmed (posted in body); duplicated rate-limit constants minor. Blast radius: new `limit`/`count` params keep old defaults; `RateLimited` from `ai_query` caught by all other callers.
  ```
  HA's `ai_query` now raises `ProviderUnavailableError` for a lost connection. AI Radio (`ai_radio/runtime.py:942`) looks for `NotConnected` by name to show its "reconnect the provider" hint, so that hint no longer appears. Could AI Radio check for `ProviderUnavailableError` as well?
  ```
  ```
  A few existing tests were dropped or narrowed: the store-order test for `_store_lock`, the description case of the unload-during-preview test, and the "next cover waits" check after a rate-limited concept. Could the store-order and unload-before-description cases come back against the new code?
  ```
</details>

<details><summary>frontend#3034 Collection played state (L, ready to merge, needs maintainer attention)</summary>

Played-state badge on audiobook collections with server-computed counts, durations and covers. Head f0449ba merges main (DetailHero conflicts resolved, both sides kept) and adds a MutationObserver so the play button remeasures when the badge appears (the only new Copilot point). server#7170 and models#444 are merged and main's MIN_SERVER_SCHEMA_VERSION is already 102.

- **Human reviews:** [Marvin asked stvncode to review](https://github.com/music-assistant/frontend/pull/3034#issuecomment-6498208472): open, no review yet. OzGav's conflict request: addressed. fmunkes's reply to Copilot: addressed.
- **Spec:** none linked. **Hardware:** not needed.
- **Posted:** [review](https://github.com/music-assistant/frontend/pull/3034#pullrequestreview-5773945303), summary only.
- **Team only:** Claude: no findings. GPT: critical "stale badge when a book outside the filtered list changes" rejected again (author declined earlier, refresh path covers it). Sage: 2 minors (the unused `invisible` mode in `DetailHeroPlayedState.vue`, the label mapping repeated in three components).
  ```
  Minor: `DetailHeroPlayedState` keeps an `invisible` placeholder mode that `CollectionHero` never uses (it renders with `v-if`). It could go, with its aria-hidden handling and comment.
  ```
</details>

<details><summary>frontend#3015 Listing counts and seeded random (XL, almost ready, waiting for author)</summary>

Head 624557a removes the extra count request and its API wrapper (counts now come from the loaded release list) and rewrites the unmount test so it can fail. Both earlier problems are fixed. Merges cleanly; MIN_SERVER_SCHEMA_VERSION 102 on main.

- **Human reviews:** none other than the author; Copilot's threads fixed (Copilot's latest review: approval recommended, not counted).
- **Spec:** [backlog#348](https://github.com/music-assistant/backlog/issues/348) frontend requirements met (seed per load, Random again on paged library views, seed sent on library and genre calls); server items n/a (server#7078 merged); [backlog#280](https://github.com/music-assistant/backlog/issues/280) n/a.
- **Posted:** [review](https://github.com/music-assistant/frontend/pull/3015#pullrequestreview-5773944914) with 1 inline problem (single release request).
- **Team only:** Claude: 1 problem, 1 minor. Sage: two typed requests confirmed (same); other paged listings without seed rejected again (server offers Random only on library and genre listings); "View all (0)" for non-library artists (`artistData.ts:226`) unproven, would need a look at how the shelf hides a 0 count; scope and guard points already known (bundling question). GPT: no findings.
  ```
  [MINOR] A few test leftovers from the paginated version: `firstPage`/`secondPage` and `boundary-*` fixtures, and the unmount test now only checks that a disposed page caches `[]`, which nobody sees. If you go back to one release request, this test can go too.
  ```
</details>

<details><summary>server#7371 Sendspin local pairing (L, almost ready, needs maintainer attention)</summary>

Head unchanged (3f8bc2d). arturpragacz (changes requested) asked whether the hidden `local_pairing` option needs to exist; chrisuthe replied that he wants it off when running in Docker, so nothing pairs without a click. The point waits on arturpragacz. Hardware test: asked earlier, still unconfirmed. No new post.
</details>

## Previous run (17:44 UTC, Nov 4)

**Run:** 2026-11-04T17:44:52Z

- **Reviewed this run:** [frontend#3105](https://github.com/music-assistant/frontend/pull/3105) (new head 60d4230: merge of main only, conflict resolved), [frontend#3015](https://github.com/music-assistant/frontend/pull/3015) (new head 83fcc37: merge of main, full re-review) and [aioslimproto#596](https://github.com/music-assistant/aioslimproto/pull/596) (new). 126 open PRs checked; [frontend#3086](https://github.com/music-assistant/frontend/pull/3086) was merged and drops off.
- **Newly needs maintainer attention / 🔴 SLA breaches:** frontend#3105 (ready to merge) and aioslimproto#596 (ready to merge). frontend#3015 is now **waiting for author** (it left the 🔴 list). Other 🔴 unchanged, longest: aioslimproto#558, server#6882, aioslimproto#581, frontend#3004.
- **Auto-approved this run:** none.
- **Feedback posted this run:** [frontend#3105](https://github.com/music-assistant/frontend/pull/3105#pullrequestreview-5773066787) (conflict resolved, looks good), [aioslimproto#596](https://github.com/music-assistant/aioslimproto/pull/596#pullrequestreview-5773066138) (looks good), [frontend#3015](https://github.com/music-assistant/frontend/pull/3015#pullrequestreview-5773099196) (2 problems with inline comments).
- **Reporter replies / 7-day reminders:** no new replies.
- **Schema collisions:** none.
- **Questions for a maintainer:** unchanged (frontend#3089 combobox build vs backlog#371, client#334 statistics API, frontend#3033 screenshot waiver, frontend#3110 screenshots, frontend#3105 deferred playlog thread). frontend#3015 still bundles two features (shelf counts and seeded random): split or not is a maintainer call. aioslimproto#596 is library-only for now: the server squeezelite half comes later and must send the full track `duration` with `elapsed_offset`.
- **Failures / notes:** none. No muted PRs.

### Updated this run (supersedes the same PRs in the matrix and sections below)

| PR | size | verdict | status | notes |
|---|---|---|---|---|
| [frontend#3105 Update audiobook details with shared hero and configurable rows](https://github.com/music-assistant/frontend/pull/3105) | L | ready to merge | needs maintainer attention | `spec 3/3`; head 60d4230 resolves the en.json conflict, PR code unchanged; CI green; GPT ok, Sage ok (2 problems rejected as before) |
| [frontend#3015 Add listing counts and seeded random sorting](https://github.com/music-assistant/frontend/pull/3015) | XL | almost ready | waiting for author | 2 problems posted (duplicate count request, dead unmount test); merges cleanly; GPT ok (no findings), Sage ok |
| [aioslimproto#596 Add elapsed_offset and set_pending_position](https://github.com/music-assistant/aioslimproto/pull/596) | M | ready to merge | needs maintainer attention | new; hardware tested per PR body; only minors; GPT ok, Sage ok |

<details><summary>frontend#3015 Listing counts and seeded random (XL, almost ready, waiting for author)</summary>

Artist shelves get "View all (N)" counts and a 50-newest cap; paged library and genre listings offer Random again, with one seed per listing load. Head 83fcc37 merges main cleanly; MIN_SERVER_SCHEMA_VERSION is already 102 on main, and server#7050 and #7078 (schema 97, 98) are merged.

- **Human reviews:** none other than the author (dmoo500's `@Bot-MArley : recheck` of Nov 2 went unmatched by the poller, covered by this run).
- **Spec:** [backlog#348](https://github.com/music-assistant/backlog/issues/348) frontend step met (seed per load, Random shown again on paged library views); server items not applicable (server#7078 merged); [backlog#280](https://github.com/music-assistant/backlog/issues/280) not applicable. The shelf counts are in neither spec.
- **Posted:** [review](https://github.com/music-assistant/frontend/pull/3015#pullrequestreview-5773099196) with 2 inline problems.
- **Team only:** Claude: 2 problems (count request duplicates the list length at `useArtistRowData.ts:275`; dead test at `useArtistRowData.test.ts:421`). Bundling of independent features also holds, already raised in the earlier review as a maintainer decision. GPT: no findings. Sage: duplicate count **confirmed**; bundling **confirmed** (already raised); Random without seed on other listings **rejected**: the server offers random only on library/genre listings, and all of those pass the seed. Blast radius: `fetchOnce` now delegates to `fetchOnceValue`, same behavior for `useAlbumRowData` and `useTrackRowData`; `api/index.ts` only appends optional params. Minors, not posted: seed-reset tests cover one path only; no view-level test that `random_seed` reaches the API; stale "share one request" comments (`useArtistRowData.ts:36-37,50-51`); unused `artistTracks` and duplicate slice limit in `ArtistDetails.vue`; view-all count assembled outside i18n; unneeded `random_seed` conditional spread; `useArtistRowData.ts` is 435 lines.
  ```
  The two "share one request" comments in `useArtistRowData.ts` no longer hold: albums and singles now load separately. Please update or remove them.
  ```
- **Suggested fix:**
  ```diff
  - albumsCount/singlesCount from artist_albums_count (fetchReleaseCount, artistAlbumsCountBySource, getArtistAlbumsCount)
  + albumsCount = releases.albums.length; singlesCount = releases.singles_eps.length (from the already fetched, type-filtered list)
  ```
  ```
  The PR branch is untrusted code from a contributor: read it before running anything from it. Repo music-assistant/frontend, PR 3015 (branch dmoo500's listing counts branch). Finding: the albums and singles shelves request artist_albums_count although fetchReleases already loads the full filtered list (limit 0), so the count equals the list length. Fix: remove fetchReleaseCount, artistAlbumsCountBySource and getArtistAlbumsCount, take the counts from the list lengths, and update the tests. Also remove or rewrite the test "does not continue release requests after unmount", which cannot fail now. Test with pnpm exec vue-tsc --noEmit, pnpm lint:check and pnpm test:run.
  ```
</details>

<details><summary>frontend#3105 Audiobook details on shared hero (L, ready to merge, needs maintainer attention)</summary>

Head 60d4230 only merges main: `en.json` now keeps both the audiobook and radio subtitle keys. The PR code is unchanged from the reviewed a7a9054; clean merge, CI green.

- **Human reviews:** none open. Copilot's playlog-while-loading thread was deferred by the author to a shared follow-up with podcast episodes; maintainer to confirm.
- **Spec:** [backlog#326](https://github.com/music-assistant/backlog/issues/326) 3/3 met.
- **Posted:** [review](https://github.com/music-assistant/frontend/pull/3105#pullrequestreview-5773066787), summary only.
- **Team only:** Claude: no critical or problem; minor: move `useAudiobookDetails.test.ts` to `tests/composables/`. GPT: no findings. Sage: [problem] re-fetch after `MEDIA_ITEM_UPDATED` hides a server concern, **rejected** (as on earlier heads: the refresh answers an earlier review point); [problem] progress-sync layer too heavy, **rejected** (same).
</details>

<details><summary>aioslimproto#596 elapsed_offset and set_pending_position (M, ready to merge, needs maintainer attention)</summary>

Optional `MediaMetadata.elapsed_offset` and `SlimProtoCLI.set_pending_position` (10 s monotonic window) so status `time` and `time ?` report the position after a seek that starts a new stream. Hosts that set neither see no change (`elapsed_seconds + 0`). Merges cleanly; no existing tests edited.

- **Human reviews:** none.
- **Spec:** no backlog item linked.
- **Hardware:** confirmed in the PR body (JiveLite on piCorePlayer, Squeezebox Radio, SqueezePlay; stock MA 2.10.9 shows no change without the hooks). The hooked path was only tested with the author's unpublished provider change.
- **Posted:** [review](https://github.com/music-assistant/aioslimproto/pull/596#pullrequestreview-5773066138), summary only.
- **Team only:** Claude: no critical or problem. Blast radius: MA's squeezelite provider reads `client.elapsed_seconds` (`player.py:562,804`), not the CLI `time`, so only controller UIs see the new value. Minors, not posted: pending entry is an untyped tuple (`cli.py:893-898`); docstring should say to call it before `play_url` of the seeked stream; `elapsed_offset` (`models.py:238`) needs a real comment (the provider must then send the full track `duration`, MA sends `stream_duration` today); overlapping tests and an empty `player_id` assert; public method below private ones. GPT: no findings. Sage: 4 minors, 3 kept (speculative hooks without a consumer was not kept as a finding, the PR says the provider half follows).
  ```
  `set_pending_position` should say when to call it: before starting the seeked stream. If it is called after the new stream has started, the target stays shown for up to 10 seconds.
  ```
</details>

## Previous run (16:46 UTC, Nov 4)

**Run:** 2026-11-04T16:46:35Z

- **Reviewed this run:** [frontend#3105](https://github.com/music-assistant/frontend/pull/3105) (new head a7a9054: merge of main, PR code unchanged, no findings; now conflicts with main in `en.json`), [frontend#3110](https://github.com/music-assistant/frontend/pull/3110) (stvncode approved b1eea48, then asked for a rebase: conflict in `RadioDetails.vue`) and [server#7371](https://github.com/music-assistant/server/pull/7371) (arturpragacz requested changes). server#7372 and frontend#3109 only got bot comments, so they were not re-reviewed. 127 open PRs checked.
- **Newly needs maintainer attention / 🔴 SLA breaches:** none new. frontend#3105, frontend#3110 and server#7371 are now **waiting for author**. Existing 🔴 unchanged, longest: aioslimproto#558, server#6882, aioslimproto#581, frontend#3004, frontend#3015.
- **Auto-approved this run:** none.
- **Feedback posted this run:** [frontend#3105](https://github.com/music-assistant/frontend/pull/3105#pullrequestreview-5772252748) (asks to resolve the one-line en.json conflict). Nothing new on frontend#3110 and server#7371 (head unchanged, the maintainers' points are on the PRs).
- **Reporter replies / 7-day reminders:** no new replies (server#7363 / support#6977 reporter reply already known). Earlier reminders unchanged.
- **Schema collisions:** none.
- **Questions for a maintainer:** unchanged (frontend#3089 combobox build vs backlog#371, client#334 statistics API, frontend#3033 screenshot waiver, frontend#3110 screenshots). New: frontend#3105's open Copilot thread (playlog events while the page loads) was deferred by the author to a shared follow-up with podcast episodes; maintainer to confirm that is fine.
- **Failures / notes:** none. No muted PRs. GPT and Sage returned ok on frontend#3105's new head (Sage's two KISS/server-side problems rejected again: same code as the head already reviewed, the extra progress logic answers an earlier review point).

### Updated this run (supersedes the same PRs in the matrix and sections below)

| PR | size | verdict | status | notes |
|---|---|---|---|---|
| [frontend#3086 Update radio details with shared hero and configurable rows](https://github.com/music-assistant/frontend/pull/3086) | L | almost ready | needs maintainer attention | new head 88c05fb (drops the radio-only favorite handling); no findings; open point from stvncode answered by the author, he hasn't come back; `spec 7/7`; `behind main`; CI green; GPT ok, Sage ok |
| [frontend#3109 Add a play button to the track rows of detail pages](https://github.com/music-assistant/frontend/pull/3109) | L | ready to merge | needs maintainer attention | new; `spec 3/3`; `behind main`; CI green; review posted; GPT ok, Sage ok (2 minors) |
| [frontend#3110 Use the library sort and filter controls on album, playlist, podcast and radio pages](https://github.com/music-assistant/frontend/pull/3110) | M | almost ready | waiting for author | `maintainer approved` (stvncode, b1eea48) but `merge conflict` in `RadioDetails.vue`; stvncode asked for a rebase; no findings |
| [server#7372 Allow smart playlists to exclude favorites](https://github.com/music-assistant/server/pull/7372) | M | ready to merge | needs maintainer attention | new; author is a MEMBER outside the Team list, so no auto-approval; no schema change; CI green (lint, test); review posted; GPT ok (1 rejected), Sage ok (1 minor) |
| [server#7371 Pair Sendspin players on the Home Assistant host with their local token](https://github.com/music-assistant/server/pull/7371) | L | almost ready | waiting for author | `behind dev`; `open maintainer point`: arturpragacz requested changes ([is the option needed?](https://github.com/music-assistant/server/pull/7371#discussion_r4469891123)); real-device test asked, unanswered; GPT ok, Sage ok |
| [server#7359 Refuse playlist edits whose positions no longer hold the expected tracks](https://github.com/music-assistant/server/pull/7359) | M | almost ready | waiting for author | 1 problem posted (check reads the cache); API_SCHEMA_VERSION 103 intact; merge before frontend#3103 |
| [frontend#3103 Let the server refuse stale playlist edits and drop the client-side locks](https://github.com/music-assistant/frontend/pull/3103) | XL | almost ready | waiting for author | `spec 5/6`; Copilot's 4 points open, no bot post; merge after server#7359 |
| [frontend#3089 Add a combobox component and use it in the link alias dialog](https://github.com/music-assistant/frontend/pull/3089) | L | almost ready | needs maintainer attention | `spec 5/6` (build question); all earlier points fixed; no longer behind main; CI green |
| [frontend#3033 Fix provider icon missing from list rows after a reload](https://github.com/music-assistant/frontend/pull/3033) | S | ready to merge | needs maintainer attention | no findings; `behind main` (5); CI green; screenshot waiver for a maintainer |
| [server#7324 Bump av from 18.1.0 to 19.0.2](https://github.com/music-assistant/server/pull/7324) | S | not ready yet | needs maintainer attention | major bump; CI base image still ships PyAV 18.1.0 so no test runs; aiosendspin compat unverified |

<details><summary>frontend#3086 Radio details (L, almost ready, needs maintainer attention)</summary>

Radio details move to `RadioHero` (shared `DetailHero`), a `radioRows` registry and `RowsEditor`. The `providerItem` update match now checks the media type (Album, Artist, Track and Radio pass it). Head 88c05fb (2026-11-04T15:46Z) removes the radio-only load-state and `onFavoriteUpdate` code and assigns the `getRadio` response like Album and Podcast do; the earlier KISS problem is gone. Merges cleanly onto main (3 behind).

- **Human reviews:** stvncode (Team) [commented](https://github.com/music-assistant/frontend/pull/3086#issuecomment-6634238832) at 15:11Z asking to drop the radio-only favorite handling. dmoo500 [did that in 88c05fb and replied](https://github.com/music-assistant/frontend/pull/3086#issuecomment-6635083940). stvncode has not come back, so the point is **open, waiting on a maintainer**. Copilot's older favorite-race thread is outdated by the same commit.
- **Spec:** [backlog#327](https://github.com/music-assistant/backlog/issues/327) 7/7 met (carried over from the earlier check; the new head only removes favorite-race code).
- **Posted:** [review on 88c05fb](https://github.com/music-assistant/frontend/pull/3086#pullrequestreview-5771402720), summary only (earlier [review](https://github.com/music-assistant/frontend/pull/3086#pullrequestreview-5739246782)).
- **Team only:** Claude: no critical or problem. Blast radius: the only callers of `providerItem` are Album, Artist, Track and Radio views, all pass `mediaType` (`useDetailItemUpdates.ts:88`). GPT: no findings. Sage: [minor] brace-only churn in the `subscribeOwnFavorites` handler (`useDetailItemUpdates.ts:70`), confirmed, not posted; [minor] the media-type guard is outside the radio task: **rejected**, the radio page needs it so a track mapped to the same URL can't replace the radio (covered by a RadioDetails test).
  ```
  The braces added around the one-line `subscribeOwnFavorites` handler don't change behavior; please drop them to keep the diff on the radio work.
  ```
</details>

<details><summary>frontend#3109 Play button on detail-page track rows (L, ready to merge, needs maintainer attention)</summary>

New `RowPlayButton` (hover overlay over the artwork on desktop, inline button on touch) and `usePlayActionInProgress`, used in the artist top tracks row, `MediaRowList` and the track table. The long-press guard moved to a `@click.capture` on each row, so the finger-lift after a long press can't start playback. Merges cleanly onto main (behind).

- **Human reviews:** none from people. Copilot's two inline points: the hold guard is fixed by the capture handler; the touch-test `matchMedia` cleanup is still open.
- **Spec:** [backlog#359](https://github.com/music-assistant/backlog/issues/359): artist top tracks row **met** (`ArtistTopTracksRow.vue`), track similar tracks row **met** and other versions row **met** (`MediaRowList.vue`, tests in `MediaRowList.test.ts`); fullscreen queue **not applicable to this PR** (the description says it follows separately). Beyond the spec: the "Appears on" row and the album page's other-versions row get the button too (shared component), harmless.
- **Posted:** [review](https://github.com/music-assistant/frontend/pull/3109#pullrequestreview-5771370179), summary only.
- **Team only:** Claude: no critical or problem. Minor, not posted: `ArtistTopTracksRow.vue` (410 lines) and `MediaRowList.vue` (420) now pass the 400-line guideline in CLAUDE.md. GPT: no findings. Sage: [problem] touch test restores `matchMedia` only on its last line (`MediaRowList.test.ts:362`): already raised by Copilot, treated as minor (only leaks when that test already fails). [minor] `usePlayActionInProgress` has no test of its own, confirmed.
  ```
  `usePlayActionInProgress` has no unit test: the MediaRowList test only covers the plain player-id case. A small `usePlayActionInProgress.test.ts` for the active-source queue and the no-player case would cover the rest.
  ```
</details>

<details><summary>frontend#3110 Library sort and filter controls on detail lists (M, ready to merge, needs maintainer attention)</summary>

Update 2026-11-04T16:46Z: stvncode [approved b1eea48](https://github.com/music-assistant/frontend/pull/3110#pullrequestreview-5772183961) and asked for a rebase. The merge onto current main conflicts in `src/views/RadioDetails.vue` (#3086 landed). Waiting for the author to rebase, then a maintainer merges.


Adds a `showCount` prop to `ItemsListing` and switches `library-toolbar` on for the album, playlist, podcast, podcast-episode, radio-version and similar-track lists, with the count hidden where the banner already shows it. Comments in `ItemsListing.vue` that said "a library page" are reworded. Merges cleanly onto main (behind).

- **Human reviews:** none open. Copilot asked for before/after screenshots; OzGav replied "Added". The body still has a single image and the "before and after to follow" note, so a maintainer may want to check it against the screenshot rule.
- **Spec:** no backlog item linked.
- **Posted:** [review](https://github.com/music-assistant/frontend/pull/3110#pullrequestreview-5771370673), summary only.
- **Team only:** Claude: no critical or problem; all other uses of `libraryToolbar` in `ItemsListing.vue` checked for the detail-page case (`showSortChipsRow`, filter and search menu items). GPT and Sage: no findings. Minor, not posted: only one screenshot in the description.
</details>

<details><summary>server#7372 Smart playlists: exclude favorites (M, ready to merge, needs maintainer attention)</summary>

New `exclude_favorites` rule on `SmartPlaylistRules` (default off, boolean-checked, rejected together with `favorites_only`). `_evaluate_rules` drops the user's liked tracks after matching and before the limit; `get_playlist_tracks` keys the dynamic sample on the user and filters again at the return boundary; `human_readable` mentions it. No schema constant changes, no stored-data migration (an optional key with a default), only `smart_playlist` files, `manifest.json` untouched. Not auto-approved: author dmoo500 is a MEMBER outside the Team list. Merges cleanly onto dev.

- **Human reviews:** none. The three failed `Verify` runs are the PR-checks reporter from earlier title/description checks; the latest bot comment says they are fine. `lint` and `test` are green.
- **Spec:** no backlog item linked (discussion #6943 only). Companion frontend draft: frontend#3111.
- **Posted:** [review](https://github.com/music-assistant/server/pull/7372#pullrequestreview-5771371770), summary only.
- **Team only:** Claude: no critical or problem. With no current user (no session) the exclusion keeps every track, which is the same as no state. GPT [problem] "the always-false track filter makes the `== []` assertion pass without the exclusion" (`test_smart_playlist.py:3400`): **rejected**, `filter_tracks` returns the original list when the filter would empty it (`track_filter.py:67`), so without the exclusion the result would be `[track]`. Sage [minor] the boolean check is in both `from_dict` and `validate_rules` (`helpers.py:350`), confirmed, not posted.
  ```
  The `exclude_favorites` boolean check is in both `from_dict` and `validate_rules`, while `favorites_only` has neither. One of the two would do, ideally in `validate_rules` next to the conflict check.
  ```
</details>

<details><summary>server#7371 Sendspin local pairing (L, almost ready, waiting for author)</summary>

Update 2026-11-04T16:46Z: arturpragacz [requested changes](https://github.com/music-assistant/server/pull/7371#pullrequestreview-5771482136) on 3f8bc2d and [asked](https://github.com/music-assistant/server/pull/7371#discussion_r4469891123) whether the `local_pairing` option needs to be configurable (matches the minor already on the dashboard). Waiting for the author. No new post from the bot.


Update 2026-11-04T14:44:49Z: head 3f8bc2d refactors the duplicated pairing logic into `TokenAutoPairer` (HassAutoPairer and LocalAutoPairer only provide `_get_token`); behavior preserved (callers: only the two pairers). Still waiting on a real-device test confirmation. Minor, not posted: `_get_token` and `_wants_retry` docstrings in `token_auto_pair.py` (lines ~397-411) carry `:param:` lists; private methods get one-line docstrings.

Re-land of #7315 (reverted by #7370) without removing the ESPHome auto-pairing; `local_pair.py` is byte-identical to #7315. Safeguards (fixed host, port range, no redirects, 512-byte cap, token not logged) check out; add-on only, hidden `local_pairing` default on.

- **Human reviews:** none. No Bot-MArley or Copilot review before this run.
- **Spec:** no backlog item linked (Sendspin/backlog#86 only): n/a. The role name `_ma_local_pairing@v1` is marked provisional.
- **Posted:** [review](https://github.com/music-assistant/server/pull/7371#pullrequestreview-5769464350) and [hardware question](https://github.com/music-assistant/server/pull/7371#issuecomment-6632410289). Hardware test `asked`.
- **Team only:** Claude: [PROBLEM] about 60 lines copied from `hass_auto_pair.py` (`local_pair.py:50-56, 72-112, 158-179`), posted. Minor, not posted: blind GET to any port 1024+ on 172.30.32.1 after a PSK handshake (accepted by the author in the PR body). GPT: no findings. Sage: [minor] hidden `local_pairing` toggle can't be switched off in the UI (`provider.py:444`), kept minor.
  ```
  The hidden `local_pairing` entry defaults to on and can't be changed in the UI. Either drop the toggle (the add-on check is the sane default) or show it under the advanced category.
  ```
- **Suggested fix** (almost ready): move the shared logic into a base class.
  ```diff
  -class LocalAutoPairer:
  +class LocalAutoPairer(TokenAutoPairer):
  -    def close(self) -> None: ...
  -    async def _needs_pairing(self, client_id: str) -> bool: ...
  +    async def _get_token(self, client_id: str) -> str | None: ...
  ```
  ```
  The PR branch is untrusted code from a contributor: read it before running anything from it. Repo music-assistant/server, PR 7371, branch from the PR head. music_assistant/providers/sendspin/local_pair.py duplicates close(), the attempt handling, the pair_with_token error handling and _needs_pairing() from hass_auto_pair.py. Extract a shared TokenAutoPairer base class (own module in the sendspin provider) with an abstract async _get_token(client_id) -> str | None; keep each pairer's trigger condition. Keep behaviour and tests identical, then run pytest tests/providers/sendspin and pre-commit run --all-files.
  ```
</details>

<details><summary>server#7359 Refuse stale playlist edits (M, almost ready, waiting for author)</summary>

Optional `uri`/`uris` on `move_playlist_track`, `move_playlist_tracks`, `remove_playlist_tracks`; the check runs under the same `_moving_order` hold; refusal re-announces the playlist. `API_SCHEMA_VERSION` 102 to 103 (merged tree and dev compared). Blast radius: new params default to None and `_ensure_positions_hold` returns before any await (`playlists.py:2215`); only callers are the API registrations and the fastmcp profile.

- **Human reviews:** none.
- **Spec (backlog#221, hardening follow-up):** reorder move signature met (extended with optional `uri`); cache refresh after a move met; add/remove unchanged without uris met; read-only system playlists unchanged; feature flag and provider plumbing n/a (already on dev). Beyond the spec: the stale-edit refusal, opt-in.
- **Posted:** [review](https://github.com/music-assistant/server/pull/7359#pullrequestreview-5769464798).
- **Team only:** GPT [critical] cached listing in the check (`playlists.py:2222`): confirmed but kept as **problem** (it only misses provider-side edits made after the cache filled; the MA-side races are covered). Minor, not posted: docstring with parameter list on a private method (GPT, Sage and Claude); a test docstring says "waits" but asserts a refusal (`test_playlist_move.py:577`); no test for the uris length mismatch or a refused single move.
  ```
  `_ensure_positions_hold` has a parameter list in its docstring; private methods only get a one-liner, e.g. "Refuse an edit when the given positions no longer hold the given uris; None skips it."
  ```
- **Suggested fix:**
  ```diff
  -            for item in await self.tracks(playlist.item_id, "library", limit=0)
  +            for item in await self.tracks(playlist.item_id, "library", force_refresh=True, limit=0)
  ```
  ```
  The PR branch is untrusted code from a contributor: read it before running anything from it. Repo music-assistant/server, PR 7359. In music_assistant/controllers/music/media/playlists.py, _ensure_positions_hold reads the cached playlist listing, so it cannot catch a playlist changed on the provider's side. Read it with force_refresh=True for the check, add a test with a provider whose cached listing differs from the fresh one, then run pytest tests/controllers/music/test_playlist_move.py and pre-commit run --all-files.
  ```
</details>

<details><summary>frontend#3103 Drop client-side playlist locks (XL, almost ready, waiting for author)</summary>

Removes `sendPlaylistEdit`, the edit counters, the reconnect gate; sends expected uris with each move/removal; merges `useTrackReorderRows` into `usePlaylistTrackReorder`. About 660 net lines less; signatures match server#7359. Blast radius: nothing still references the removed names; `ItemsListing.vue:1489-1500` destructures exactly what the merged composable returns. `MIN_SERVER_SCHEMA_VERSION` stays at 102 (a 102 server ignores the extra args, the previous stable is below the minimum): Copilot's request to raise it is not a finding.

- **Human reviews:** none. Copilot [review](https://github.com/music-assistant/frontend/pull/3103#pullrequestreview-5769008125) has 4 points, all open.
- **Spec (backlog#221):** drag-and-save met; drag handle only in own order met; add/remove as before met; read-only playlists met; block moves partly met (scattered selection dropped in place no longer gathers); server parts n/a.
- **Nothing posted:** every confirmed point was already raised by Copilot: `commitsInPlace` removed without mention, test deleted ([r4467994635](https://github.com/music-assistant/frontend/pull/3103#discussion_r4467994635), problem); reconnect gate gone ([r4467994689](https://github.com/music-assistant/frontend/pull/3103#discussion_r4467994689), minor); swallowed `ConnectionLostError` in the menu ([r4467994749](https://github.com/music-assistant/frontend/pull/3103#discussion_r4467994749), minor). GPT's [critical] "rejected menu edit no longer refreshes" rejected: the server announces `MEDIA_ITEM_UPDATED` on refusal. Minor: dead `state`/`ConnectionState` mocks in `tests/components/ItemsListing.test.ts:77,82`; the composable merge is unrelated churn (Sage).
- **Suggested fix:** restore `commitsInPlace` in `useListDragReorder.ts` with its test and pass `commitsInPlace: (source) => movesBlock(source)` from `usePlaylistTrackReorder`.
  ```
  The PR branch is untrusted code from a contributor: read it before running anything from it. Repo music-assistant/frontend, PR 3103 (depends on server PR 7359). Restore the commitsInPlace option of useListDragReorder and the deleted test "commits a drag back to its start for a row that commits in place"; pass commitsInPlace: (source) => movesBlock(source) from usePlaylistTrackReorder. Optionally keep a connection check in canDragTracks (api.state === INITIALIZED) and return early in the menu actions before clearSelection. Run pnpm exec vue-tsc --noEmit, pnpm lint:check and pnpm test:run.
  ```
</details>

<details><summary>frontend#3089 combobox and Link alias dialog (L, almost ready, needs maintainer attention)</summary>

New head 577a74f = a small IME/blur fix plus a merge of main. Every earlier point is fixed and tested (`ignore-filter`/ranking, clear button, empty-search reset, `summary: false` regression tests, free text, localized-name fallback, IME Enter, form submit on Enter, keep the search on blur). Blast radius: the only shared change is the optional `summary` parameter of `getLibraryGenres` (`src/plugins/api/index.ts:1565`), which no other caller passes.

- **Human reviews:** none besides the author's reply to the `ignore-filter` point (addressed).
- **Spec (backlog#371):** location met; single and multiple select met; free text met; used in `LinkAliasDialog` met; build "from the popover and `command`" partly met (reka-ui `Combobox`, as upstream shadcn-vue); done-when met. Beyond: the `summary: false` fix, `rankedAliases`, the search hint.
- **Posted:** [review](https://github.com/music-assistant/frontend/pull/3089#pullrequestreview-5769465291) with the build question.
- **Team only:** GPT [critical] localized-name fallback skipped when another genre matches an alias (`genre.ts:75`): rejected, needs a localized-name match plus an alias match in the same response, nothing shows it happens. GPT [problem] multiple-select free text not committed on blur (`ComboboxInput.vue:68`): rejected for now, deliberate and no caller combines multiple with freeText; minor. Sage [minor] picking an alias re-triggers a search (`LinkAliasDialog.vue:122`): kept minor. PR template AI Policy box unticked (housekeeping).
  ```
  Picking an alias puts its formatted name into `aliasSearch`, which starts another server search. Skip the search when `aliasSearch` equals `displayAlias(selectedAlias)`.
  ```
</details>

<details><summary>frontend#3033 provider icon after reload (S, ready to merge, needs maintainer attention)</summary>

`showProvider` default moves to a computed (`ItemsListing.vue:810`), matching `showFavorite`; `api.providers` is `reactive({})` (`api/index.ts:175`) so it updates when providers load. Test fails against the old code. New commits since the posted review are merges of main only. Blast radius: only `GenreDetails.vue` and `CollectionDetails.vue` rely on the default.

- **Human reviews:** none from other people. Copilot's screenshot request was waived by the author ("Not needed"); a maintainer should accept it.
- **Posted:** [review](https://github.com/music-assistant/frontend/pull/3033#pullrequestreview-5769466234) (earlier [review](https://github.com/music-assistant/frontend/pull/3033#pullrequestreview-5701740396)).
- **Team only:** Sage [problem] "the test swaps in a reactive object, so it may not prove the fix": rejected, the real `api.providers` is reactive. GPT: none.
</details>

<details><summary>server#7324 Bump av (S, not ready yet, needs maintainer attention)</summary>

Dependabot rebased onto dev (same two lines in `manifest.json` and `requirements_all.txt`). Both points from the earlier review still stand: all three pytest shards fail in setup (`PyAV mismatch: requirements need 19.0.2, base image 1.7.0 ships 18.1.0`, run 41834763631), so no test ran; aiosendspin's behaviour on PyAV 19 (the `AVRational` change) is unverified. The server itself only imports `av` (`sendspin/playback.py:720`) and uses none of the removed APIs. GPT and Sage: no findings. Nothing new was posted (earlier [review](https://github.com/music-assistant/server/pull/7324#pullrequestreview-5729721598) and recheck replies cover it).
</details>


## Previous run (15:45 UTC, Nov 4)

**Run:** 2026-11-04T15:45:34Z

- **Reviewed this run:** frontend#3110, frontend#3109 and server#7372 (all new), and [frontend#3086](https://github.com/music-assistant/frontend/pull/3086) (new head 88c05fb: the radio-only favorite handling is gone, no findings; stvncode's open point is answered but he hasn't confirmed). 127 open PRs checked; frontend#3111 is a new draft (not reviewed).
- **Newly needs maintainer attention / 🔴 SLA breaches:** frontend#3109, frontend#3110, server#7372 (all ready to merge), frontend#3086 (open point from stvncode, answered by the author). No new 🔴; existing 🔴 unchanged, longest: aioslimproto#558, server#6882, aioslimproto#581, frontend#3004, frontend#3015.
- **Auto-approved this run:** none. server#7372 is by a MEMBER outside the Team list, so it falls outside the auto-approval rule. server#7341 (approved earlier) still needs a maintainer to queue it.
- **Feedback posted this run:** summary-only reviews on [frontend#3110](https://github.com/music-assistant/frontend/pull/3110#pullrequestreview-5771370673), [frontend#3109](https://github.com/music-assistant/frontend/pull/3109#pullrequestreview-5771370179), [server#7372](https://github.com/music-assistant/server/pull/7372#pullrequestreview-5771371770) and [frontend#3086](https://github.com/music-assistant/frontend/pull/3086#pullrequestreview-5771402720); no requested changes on any.
- **Reporter replies / 7-day reminders:** no new replies on team PRs' support issues (support#6739, #6832, #6977 unchanged). Earlier reminders unchanged (support#6816, support#6847; server#7152's reporter can't test yet).
- **Schema collisions:** none. server#7372 changes no schema constant.
- **Questions for a maintainer:** unchanged from the previous run (frontend#3089 combobox build vs backlog#371, client#334 statistics API, frontend#3033 screenshot waiver). New: frontend#3110's description still has one screenshot and a "before and after to follow" note.
- **Failures / notes:** none. No muted PRs. frontend#3106 was merged and drops off the dashboard. frontend#3086's head moved during the run (8317815 to 88c05fb); it was reviewed on the new head. GPT and Sage both returned ok on every reviewed head.

## Previous run (14:44 UTC, Nov 4)

**Run:** 2026-11-04T14:44:49Z

- **Reviewed this run:** [server#7371](https://github.com/music-assistant/server/pull/7371) (new head 3f8bc2d: the author pulled the shared pairing logic into `TokenAutoPairer`, which resolves the earlier duplication problem; no new requested changes). 124 open PRs checked; no other PR had human activity or a new head since the last run (frontend#3089's only new activity is a Copilot review, which doesn't count).
- **Newly needs maintainer attention / 🔴 SLA breaches:** none new. Existing 🔴 unchanged, longest: aioslimproto#558, server#6882, aioslimproto#581, frontend#3004, frontend#3015.
- **Auto-approved this run:** none. server#7341 (approved earlier) still needs a maintainer to queue it.
- **Feedback posted this run:** none. The responder's [review](https://github.com/music-assistant/server/pull/7371#pullrequestreview-5769464350) and thread reply on server#7371 already cover head 3f8bc2d. Hardware-test question on server#7371 was asked earlier (13:52Z), still unanswered.
- **Reporter replies / 7-day reminders:** no new replies on team PRs' support issues. Earlier reminders unchanged (support#6816, support#6847; server#7152's reporter can't test yet).
- **Schema collisions:** none.
- **Questions for a maintainer:** unchanged from the previous run (frontend#3089 combobox build vs backlog#371, client#334 statistics API, frontend#3033 screenshot waiver).
- **Failures / notes:** none. No muted PRs. server#7371: GPT ok (1 minor), Sage ok (1 minor); both raise the same minor point, confirmed (private-method docstrings in `token_auto_pair.py` have `:param:` lists), not posted.

## Previous run (12:44 UTC, Nov 4)

**Run:** 2026-11-04T12:44:59Z

- **Reviewed this run:** [frontend#3106](https://github.com/music-assistant/frontend/pull/3106) (new head a4e7c8e: the author answered all of stvncode's points; no confirmed findings, now almost ready, waiting for stvncode's re-check and a merge). 123 open PRs checked; nothing else changed. [frontend#3038](https://github.com/music-assistant/frontend/pull/3038) was merged at 12:30Z and left the report.
- **Newly needs maintainer attention / 🔴 SLA breaches:** frontend#3106 (attention since 12:32Z, open point from stvncode). No new 🔴; existing 🔴 unchanged, longest: aioslimproto#558, server#6882, aioslimproto#581, frontend#3004, frontend#3015.
- **Auto-approved this run:** none. server#7341 (approved earlier) still needs a maintainer to queue it.
- **Feedback posted this run:** [frontend#3106](https://github.com/music-assistant/frontend/pull/3106#pullrequestreview-5768518417) (summary only, no requested changes).
- **Reporter replies / 7-day reminders:** no new replies (server#7363's reporter reply on support#6977 is unchanged). Earlier reminders unchanged (support#6816, support#6847; server#7152's reporter can't test yet).
- **Schema collisions:** none.
- **Questions for a maintainer:** none new; client#334 still needs the decision on making statistics/* public client API.
- **Failures / notes:** none. No muted PRs. No backlog issue was edited since the last run.

## Previous run (11:44 UTC, Nov 4)

**Run:** 2026-11-04T11:44:57Z

- **Reviewed this run:** nothing new to post. 125 open PRs checked. [frontend#3074](https://github.com/music-assistant/frontend/pull/3074) got a new head (c122dd6, stvncode keeping bookmarks apart from the chapters of another copy) and I started the second opinions, but stvncode merged it at 11:46Z before I finished, so it left the report. [frontend#3072](https://github.com/music-assistant/frontend/pull/3072) only changed through Bot-MArley's own review of head d1e1cbb, so no re-review.
- **Newly needs maintainer attention / 🔴 SLA breaches:** none new. Existing 🔴 unchanged, longest: aioslimproto#558, server#6882, aioslimproto#581, frontend#3004, frontend#3015.
- **Auto-approved this run:** none. server#7341 (approved earlier) still needs a maintainer to queue it.
- **Feedback posted this run:** none.
- **Reporter replies / 7-day reminders:** no new replies on any team PR's support issues. Earlier reminders unchanged (support#6816, support#6847; server#7152's reporter can't test yet).
- **Schema collisions:** none.
- **Questions for a maintainer:** none new; client#334 still needs the decision on making statistics/* public client API.
- **Failures / notes:** none. No muted PRs. The GPT and OHF-Sage results for frontend#3074 c122dd6 came back `ok` but were not acted on because the PR merged.

## Previous run (10:44 UTC, Nov 4)

**Run:** 2026-11-04T10:44:56Z

- **Reviewed this run:** [server#7367](https://github.com/music-assistant/server/pull/7367) (new, XL: Raumfeld without hassfeld; no problems, hardware tested, ready to merge), [frontend#3072](https://github.com/music-assistant/frontend/pull/3072) (new head d1e1cbb; no problems, spec 4/4, still waits for stvncode), [frontend#3074](https://github.com/music-assistant/frontend/pull/3074) (new head 05882aa; earlier problem fixed, minors only; fmunkes to confirm the chapter-relative times) and [client#334](https://github.com/music-assistant/client/pull/334) (stvncode answered Marvin; comment-only recheck). 125 open PRs checked. server#7368 and #7369 are new drafts (not reviewed). frontend#3010 and #3104 were merged and left the report.
- **Newly needs maintainer attention / 🔴 SLA breaches:** server#7367 (ready to merge). client#334 attention since 09:11Z (stvncode's answer; Marvin's decision pending). No new 🔴; existing 🔴 unchanged, longest: aioslimproto#558, server#6882, aioslimproto#581, frontend#3004, frontend#3015.
- **Auto-approved this run:** none (server#7367 is XL). server#7341 (approved earlier) still needs a maintainer to queue it.
- **Feedback posted this run:** [frontend#3072](https://github.com/music-assistant/frontend/pull/3072#pullrequestreview-5767157713) (summary only, no requested changes). server#7367 and frontend#3074 already had a Bot-MArley review on their current head, so nothing new was posted.
- **Reporter replies / 7-day reminders:** no new replies. Earlier reminders unchanged (support#6816, support#6847; server#7152's reporter can't test yet).
- **Schema collisions:** none. frontend#3074's MIN_SERVER_SCHEMA_VERSION 102 matches server dev.
- **Questions for a maintainer:** none new; client#334 still needs the decision on making statistics/* public client API.
- **Failures / notes:** none. No muted PRs. Subagent reviews ran on the `opus` model alias; the exact version could not be pinned from this session.

## Previous run (08:45 UTC, Nov 4)

**Run:** 2026-11-04T08:45:03Z

- **Reviewed this run:** [frontend#3105](https://github.com/music-assistant/frontend/pull/3105) (new head 43670b8: background progress refresh now reports a failure once and only for the open page; no confirmed findings, still ready to merge). 124 open PRs checked. [frontend#3106](https://github.com/music-assistant/frontend/pull/3106) was touched only by Bot-MArley's own review; unchanged. No edited backlog issue, no `review incomplete`, `no GPT review`, `no Sage review` or failed-post record.
- **Newly needs maintainer attention / 🔴 SLA breaches:** none new. Existing 🔴 unchanged, longest: aioslimproto#558 (34 days), server#6882 (22 days), aioslimproto#581 (19 days), frontend#3004 (18 days), frontend#3015 (16 days).
- **Auto-approved this run:** none. server#7341 (approved earlier) is still open and needs a maintainer to queue it.
- **Feedback posted this run:** [frontend#3105](https://github.com/music-assistant/frontend/pull/3105#pullrequestreview-5765694303) (summary only, no requested changes).
- **Reporter replies / 7-day reminders:** no new replies (server#7363's reporter reply on support#6977 is unchanged). Earlier reminders unchanged (support#6816, support#6847).
- **Schema collisions:** none.
- **Questions for a maintainer:** server#7353 question from the previous run is still open (see its entry).
- **Failures / notes:** none. No muted PRs.

## Previous run (07:45 UTC)


**Run:** 2026-11-04T07:45:24Z

- **Reviewed this run:** [frontend#3106](https://github.com/music-assistant/frontend/pull/3106) (new; top artist/album/track cards on Discover: no confirmed findings, ready to merge), [frontend#3105](https://github.com/music-assistant/frontend/pull/3105) (new head 45d5667: progress refetch after metadata updates, no confirmed findings, still ready to merge; Copilot's open thread about a duplicate error toast is minor) and [server#7353](https://github.com/music-assistant/server/pull/7353) (head unchanged; OzGav answered fmunkes, whose point is still open, so it now waits on a maintainer). [frontend#3104](https://github.com/music-assistant/frontend/pull/3104) was touched only by a Copilot review without threads; verdict unchanged. 123 open PRs checked; no edited backlog issue, no `review incomplete`, `no GPT review`, `no Sage review` or failed-post record.
- **Newly needs maintainer attention / 🔴 SLA breaches:** frontend#3106 (ready to merge), server#7353 (almost ready, open point from fmunkes, attention since 07:18Z). No new 🔴; existing 🔴 unchanged, longest: aioslimproto#558 (34 days), server#6882 (22 days), aioslimproto#581 (19 days), frontend#3004 (18 days), frontend#3015 (16 days).
- **Auto-approved this run:** none. server#7341 (approved earlier) is still open and needs a maintainer to queue it. server#7339 was merged by a maintainer at 06:55Z and left the report.
- **Feedback posted this run:** [frontend#3106](https://github.com/music-assistant/frontend/pull/3106#pullrequestreview-5765012589) and [frontend#3105](https://github.com/music-assistant/frontend/pull/3105#pullrequestreview-5765012086), both summary only (no requested changes). Nothing new for server#7353.
- **Reporter replies / 7-day reminders:** no new replies (server#7363's reporter reply on support#6977 is unchanged). Earlier reminders unchanged (support#6816, support#6847).
- **Schema collisions:** none.
- **Questions for a maintainer:** server#7353: merge as is with a follow-up for a timestamp-aware resume rule across the list and the page (OzGav's proposal), or settle the rule first (fmunkes prefers the `get_resume_position` rule)?
- **Failures / notes:** none. No muted PRs.

## Previous run (06:45 UTC)

**Run:** 2026-11-04T06:45:22Z

- **Reviewed this run:** [frontend#3105](https://github.com/music-assistant/frontend/pull/3105) (new head 2caccd8: composable extraction done, no findings, now ready to merge, waits for a maintainer) and [server#7353](https://github.com/music-assistant/server/pull/7353) (head unchanged; new comment from fmunkes, a Team member, questioning the resume-point behavior: open maintainer point, now almost ready, waiting for author). 124 open PRs checked; nothing else changed. No PR carries a `review incomplete`, `no GPT review`, `no Sage review` or failed-post record.
- **Newly needs maintainer attention / 🔴 SLA breaches:** frontend#3105 (ready to merge). No new 🔴; existing 🔴 unchanged, longest: aioslimproto#558 (34 days), server#6882 (22 days), aioslimproto#581 (19 days), frontend#3004 (18 days), frontend#3015 (16 days).
- **Auto-approved this run:** none. server#7341 (approved earlier) is still open and needs a maintainer to queue it.
- **Feedback posted this run:** none (the responder's review on frontend#3105 head 2caccd8 counts; nothing new for server#7353, fmunkes already raised the point).
- **Reporter replies / 7-day reminders:** no new replies (server#7363's reporter reply on support#6977 is unchanged). Earlier reminders unchanged (support#6816, support#6847).
- **Schema collisions:** none.
- **Questions for a maintainer:** none.
- **Failures / notes:** none. No muted PRs.

## Previous run (05:45 UTC)

**Run:** 2026-11-04T05:45:14Z

- **Reviewed this run:** [frontend#3104](https://github.com/music-assistant/frontend/pull/3104) (left draft; icons to Lucide: no findings, ready to merge, waits for a maintainer) and [frontend#3105](https://github.com/music-assistant/frontend/pull/3105) (new; audiobook hero and rows: 1 problem, almost ready). 124 open PRs checked; nothing else changed, no human activity, no edited backlog issue. [client#340](https://github.com/music-assistant/client/pull/340) is no longer open (merged earlier). No PR carries a `review incomplete`, `no GPT review`, `no Sage review` or failed-post record.
- **Newly needs maintainer attention / 🔴 SLA breaches:** frontend#3104 (ready to merge). No new 🔴; existing 🔴 unchanged, longest: aioslimproto#558 (34 days), server#6882 (22 days), aioslimproto#581 (19 days), frontend#3004 (18 days), frontend#3015 (16 days).
- **Auto-approved this run:** none. server#7341 (approved earlier) is still open and needs a maintainer to queue it.
- **Feedback posted this run:** [frontend#3104](https://github.com/music-assistant/frontend/pull/3104#pullrequestreview-5763838012) (summary only), [frontend#3105](https://github.com/music-assistant/frontend/pull/3105#pullrequestreview-5763838361) (1 problem: move the playlog sync into a composable).
- **Reporter replies / 7-day reminders:** no new replies (server#7363's reporter reply on support#6977 is unchanged). Earlier reminders unchanged (support#6816, support#6847).
- **Schema collisions:** none.
- **Questions for a maintainer:** none.
- **Failures / notes:** none. No muted PRs.


## Previous run (04:44 UTC)

**Run:** 2026-11-04T04:44:55Z

- **Reviewed this run:** none. 124 open PRs checked; no non-draft head changed, no human activity, no new non-draft PR, no edited backlog issue since the last run (03:45Z). The only new item is draft [frontend#3104](https://github.com/music-assistant/frontend/pull/3104) (not reviewed). No PR carries a `review incomplete`, `no GPT review`, `no Sage review` or failed-post record.
- **Newly needs maintainer attention / 🔴 SLA breaches:** none new. Existing 🔴 unchanged, longest: aioslimproto#558 (34 days), server#6882 (22 days), aioslimproto#581 (19 days), frontend#3004 (18 days), frontend#3015 (16 days).
- **Auto-approved this run:** none. server#7341 (approved earlier) is still open and needs a maintainer to queue it. client#340 (auto-approved and merged 03:50Z) is no longer open.
- **Feedback posted this run:** none.
- **Reporter replies / 7-day reminders:** no new replies on linked support issues. Earlier reminders unchanged (support#6816, support#6847).
- **Schema collisions:** none.
- **Questions for a maintainer:** none.
- **Failures / notes:** none. No muted PRs.

## Previous run (03:45 UTC)

**Run:** 2026-11-04T03:45:27Z

- **Reviewed this run:** [client#340](https://github.com/music-assistant/client/pull/340) (new, bot bump of `music_assistant_models` 1.1.233 to 1.1.234). Nothing else changed: 123 open PRs checked; no non-draft head changed, no human activity (the 02:52Z update on frontend#3038 was a Copilot review), no edited backlog issue. No PR carries a `review incomplete`, `no GPT review`, `no Sage review` or failed-post record.
- **Newly needs maintainer attention / 🔴 SLA breaches:** none new. Existing 🔴 unchanged, longest: aioslimproto#558 (34 days), server#6882 (22 days), aioslimproto#581 (19 days), frontend#3004 (18 days), frontend#3015 (16 days).
- **Auto-approved this run:** [client#340](https://github.com/music-assistant/client/pull/340) (approved and merged 03:50Z). server#7341 (approved earlier) is still open, green and not queued: it needs a maintainer to queue it.
- **Feedback posted this run:** none (client#340 got an approval only).
- **Reporter replies / 7-day reminders:** no new replies on support#6739, #6832, #6977 or the other linked support issues. Earlier reminders unchanged (support#6816, support#6847).
- **Schema collisions:** none.
- **Questions for a maintainer:** none.
- **Failures / notes:** none. No muted PRs.

## Previous run (02:45 UTC)

**Run:** 2026-11-04T02:45:30Z

- **Reviewed this run:** none. 122 open PRs checked (61 non-draft); no head changed, no new PR, no human activity, no edited backlog issue since the last run (01:45Z). No PR carries a `review incomplete`, `no GPT review`, `no Sage review` or failed-post record.
- **Newly needs maintainer attention / 🔴 SLA breaches:** none new. Existing 🔴 unchanged, longest: aioslimproto#558 (34 days), server#6882 (22 days), aioslimproto#581 (19 days), frontend#3004 (18 days), frontend#3015 (16 days).
- **Auto-approved this run:** none. server#7341 (approved earlier) is still open, green and not queued: it needs a maintainer to queue it.
- **Feedback posted this run:** none.
- **Reporter replies / 7-day reminders:** no new replies on support#6739, #6832 or #6977. Earlier reminders unchanged (support#6816, support#6847).
- **Schema collisions:** none.
- **Questions for a maintainer:** none.
- **Failures / notes:** none. No muted PRs.

## Previous run (01:45 UTC)

**Run:** 2026-11-04T01:45:36Z

- **Reviewed this run:** none. 122 open PRs checked; no head changed, no new PR, no human activity, no edited backlog issue since the last run (00:45Z). No PR carries a `review incomplete`, `no GPT review`, `no Sage review` or failed-post record.
- **Newly needs maintainer attention / 🔴 SLA breaches:** none new. Existing 🔴 unchanged, longest: aioslimproto#558 (34 days), server#6882 (22), aioslimproto#581 (19), frontend#3004 (18), frontend#3015 (16).
- **Auto-approved this run:** none. server#7341 (approved earlier) is still open, green and not queued: it needs a maintainer to queue it (the merge queue removed it once).
- **Feedback posted this run:** none.
- **Reporter replies / 7-day reminders:** no new replies on support#6739, #6832 or #6977. Earlier reminders unchanged (support#6816, support#6847).
- **Schema collisions:** none.
- **Questions for a maintainer:** none.
- **Failures / notes:** none. No muted PRs.

## Previous run (00:45 UTC)
**Run:** 2026-11-04T00:45:20Z

- **Reviewed this run:** [frontend#3038](https://github.com/music-assistant/frontend/pull/3038) (new head c39f1f6: reports of a removal's task are now listened for before the removal is sent, plus `suppressGlobalError` on `getTasks`). The change is correct and tested, CI green. GPT and Sage `ok`: no new confirmed findings (success-toast point rejected as before; scope, complexity and docstring points already assessed on earlier heads and kept minor/accepted). Still almost ready, waiting for pierosavi's re-check. 122 open PRs checked; no other head changed, no new PR, no human activity, no edited backlog issue.
- **Newly needs maintainer attention / 🔴 SLA breaches:** none new. Existing 🔴 unchanged, longest: aioslimproto#558 (35 days), server#6882 (22), aioslimproto#581 (19), frontend#3004 (18), frontend#3015 (16).
- **Auto-approved this run:** none.
- **Feedback posted this run:** none (nothing new and unraised was confirmed).
- **Reporter replies / 7-day reminders:** no new replies. Earlier reminders unchanged (support#6816, support#6847).
- **Schema collisions:** none.
- **Questions for a maintainer:** none.
- **Failures / notes:** none. No muted PRs.

## Previous run (23:44 UTC)

**Run:** 2026-11-03T23:44:57Z

- **Reviewed this run:** none. 122 open PRs checked; no head changed, no new PR, no human activity, no edited backlog issue since the last run (22:46Z). No PR carries a `review incomplete`, `no GPT review`, `no Sage review` or failed-post record.
- **Merged since the last run (dropped from the matrix):** server#7349, #7354, #7361, #7362 and #7364 (the auto-approved Raumfeld PR went through the merge queue).
- **Newly needs maintainer attention / 🔴 SLA breaches:** none new. Existing 🔴 unchanged, longest: aioslimproto#558 (35 days), server#6882 (22), aioslimproto#581 (19), frontend#3004 (18), frontend#3015 (16).
- **Auto-approved this run:** none.
- **Feedback posted this run:** none.
- **Reporter replies / 7-day reminders:** no new replies on support#6739, #6832 or #6977 since the last run. Earlier reminders unchanged (support#6816, support#6847).
- **Schema collisions:** none.
- **Questions for a maintainer:** none.
- **Failures / notes:** none. No muted PRs.

## Previous run (22:46 UTC)
- **Reviewed this run:** [server#7364](https://github.com/music-assistant/server/pull/7364) (new; ready to merge, auto-approved). No other open non-draft PR had a new head, new human activity or an edited backlog issue since the last run (21:49Z). 127 open PRs checked.
- **Newly needs maintainer attention / 🔴 SLA breaches:** none new. Existing 🔴 unchanged, longest: aioslimproto#558 (35 days), server#6882 (22), aioslimproto#581 (19), frontend#3004 (18), frontend#3015 (16).
- **Auto-approved this run:** [server#7364](https://github.com/music-assistant/server/pull/7364) (Raumfeld host follows a new address): single provider, author CONTRIBUTOR, hardware test confirmed in the PR body, lint and test green, GPT and Sage `ok`, no open points. Approved on 1c817b0 ([review](https://github.com/music-assistant/server/pull/7364#pullrequestreview-5760685088)) and added to the merge queue (`enqueued`).
- **Feedback posted this run:** the approval above (no requested changes).
- **Reporter replies / 7-day reminders:** no new replies on Team PRs (support#6977 reply already recorded). Earlier reminders unchanged (support#6816, support#6847).
- **Schema collisions:** none.
- **Questions for a maintainer:** server#7364: Sage raised that the provider only checks that the host found at a new address answers as a Raumfeld host, not that it is the same host (the PR states this limit itself: our host off and exactly one other Raumfeld system on the network). I rejected it as an unrealistic edge case that would need a stored host identity, but a maintainer may disagree.
- **Failures / notes:** none. No muted PRs. Watch whether the merge queue keeps server#7364 (server#7341 was dropped from it once).

## Previous run (21:49 UTC)

**Run:** 2026-11-03T21:49:45Z

- **Reviewed this run:** none. 126 open PRs checked; no head changed, no new PR, no human activity, no edited backlog issue since the last run (20:49Z). No PR carries a `review incomplete`, `no GPT review`, `no Sage review` or failed-post record.
- **Newly needs maintainer attention / 🔴 SLA breaches:** none new. Existing 🔴 unchanged, longest: aioslimproto#558 (35 days), server#6882 (22), aioslimproto#581 (19), frontend#3004 (18), frontend#3015 (16).
- **Auto-approved this run:** none.
- **Feedback posted this run:** none.
- **Reporter replies / 7-day reminders:** no new replies on support#6739, #6832 or #6977 since the last run. Earlier reminders unchanged (support#6816, support#6847).
- **Schema collisions:** none.
- **Questions for a maintainer:** none.
- **Failures / notes:** none. No muted PRs.

## Previous run (20:49 UTC)

**Run:** 2026-11-03T20:49:30Z

- **Reviewed this run:** [server#7363](https://github.com/music-assistant/server/pull/7363) (new; ready to merge). server#7362, #7361, #7349 and frontend#3010 only had the bot's own posts, the responder's replies or a review request (heads unchanged), so no new review. Drafts server#7360 and new draft frontend#3103 not reviewed. 126 open PRs checked.
- **Newly needs maintainer attention / 🔴 SLA breaches:** server#7363 (ready to merge, waits for a maintainer; the bot's review of this head from 19:54Z is on the PR, no requested changes). No new 🔴; existing 🔴 unchanged, longest: aioslimproto#558 (35 days), server#6882 (22), aioslimproto#581 (19), frontend#3004 (18), frontend#3015 (16).
- **Waiting for author:** unchanged (server#7362, #7361 hardware question, server#7360 waits for the aiosendspin release).
- **Auto-approved this run:** none. server#7363 is Team-authored core code, outside the provider-only rule.
- **Feedback posted this run:** none new. The 19:54Z review on server#7363 (head cb784fa) already covers it.
- **Reporter replies / 7-day reminders:** support#6977 (server#7363): reporter Boisti13 thanked the author and will use the chapter-1 detail page until the fix ships. Earlier replies unchanged (frontend#3004 dentedbread, server#7152 cooljimy84, server#7115, server#6912, server#7357), reminders unchanged (support#6816, support#6847).
- **Schema collisions:** none.
- **Questions for a maintainer:** none.
- **Failures / notes:** none. No muted PRs. GPT and Sage both `ok` on server#7363 (Sage's `handle_play_action` bypass finding rejected: `seek()` is itself decorated, controller.py:1122). Backport to stable recommended for server#7363 (bugfix, label `backport-to-stable` already set).

## Previous run (18:48 UTC)

**Run:** 2026-11-03T18:48:27Z

- **Reviewed this run:** new [server#7362](https://github.com/music-assistant/server/pull/7362), [server#7361](https://github.com/music-assistant/server/pull/7361), [server#7360](https://github.com/music-assistant/server/pull/7360); new head on [server#7358](https://github.com/music-assistant/server/pull/7358); human activity on [frontend#3074](https://github.com/music-assistant/frontend/pull/3074). server#7349 and frontend#3010 only had the bot's own posts (unchanged). 125 open PRs checked.
- **Newly needs maintainer attention / 🔴 SLA breaches:** server#7358 (now ready to merge: the requested change is fixed and the author confirmed hardware tests). No new 🔴; existing 🔴 unchanged, longest: aioslimproto#558 (34 days), server#6882 (22), aioslimproto#581 (19), frontend#3004 (18), frontend#3015 (16).
- **Waiting for author:** server#7362, #7361 (hardware test question), server#7360 (waits for the aiosendspin release and bump), frontend#3074 (fmunkes' point on bookmark time display).
- **Auto-approved this run:** none. All are Team-authored; server#7362, #7361 and #7358 are also outside a single non-excluded provider (sonos, sendspin) or shared code.
- **Feedback posted this run:** [server#7362](https://github.com/music-assistant/server/pull/7362#pullrequestreview-5757800314), [server#7361](https://github.com/music-assistant/server/pull/7361#pullrequestreview-5757800718), [server#7360](https://github.com/music-assistant/server/pull/7360#pullrequestreview-5757801010) (all no requested changes); hardware questions on [server#7362](https://github.com/music-assistant/server/pull/7362#issuecomment-6612679245) and [server#7361](https://github.com/music-assistant/server/pull/7361#issuecomment-6612679800). No post on server#7358 (the responder's recheck covers the head) or frontend#3074 (nothing new confirmed).
- **Reporter replies / 7-day reminders:** no new reporter replies on Team PRs (frontend#3004's is already recorded). Earlier reminders unchanged (support#6816, support#6847).
- **Schema collisions:** none.
- **Questions for a maintainer:** server#7361: the author's screenshots show a real device but nothing says so; the bot asked for confirmation, feel free to waive it. frontend#3074: fmunkes considers the toast sufficient for the server's bookmark refusal, so the bot's earlier problem on the client-side storage rule is treated as settled.
- **Failures / notes:** none. No muted PRs. GPT and Sage both `ok` on all new heads. server#7355 and #7356 left the open list (no longer open); their entries are dropped from the state.

## Previous run (17:50 UTC)

**Run:** 2026-11-03T17:50:29Z

- **Reviewed this run:** [server#7349](https://github.com/music-assistant/server/pull/7349), [server#7352](https://github.com/music-assistant/server/pull/7352), [server#7307](https://github.com/music-assistant/server/pull/7307), [server#7354](https://github.com/music-assistant/server/pull/7354), [server#7355](https://github.com/music-assistant/server/pull/7355), [server#7356](https://github.com/music-assistant/server/pull/7356), [server#7357](https://github.com/music-assistant/server/pull/7357), [server#7358](https://github.com/music-assistant/server/pull/7358), [frontend#3010](https://github.com/music-assistant/frontend/pull/3010), [frontend#3074](https://github.com/music-assistant/frontend/pull/3074), [frontend#3086](https://github.com/music-assistant/frontend/pull/3086), [frontend#3089](https://github.com/music-assistant/frontend/pull/3089). 12 PRs of 123 open (new, new head, or human activity); frontend#3038 only had Copilot activity and was not reviewed; draft server#7359 not reviewed. 123 open PRs checked.
- **Newly needs maintainer attention / 🔴 SLA breaches:** server#7349, #7354, #7357 (ready to merge, waiting for a maintainer; #7354 and #7352 are already approved by marcelveldt, so only a merge is left), frontend#3010 (needs an approval and stvncode's OK on his point). No new 🔴; existing 🔴 still open, longest: aioslimproto#558 (34 days), server#6882 (22), aioslimproto#581 (19), frontend#3004 (18), frontend#3015 (16).
- **Waiting for author:** server#7307 (marcelveldt questioned the FLAC size approach), server#7355, #7356, #7358 (hardware test not confirmed, asked once).
- **Auto-approved this run:** none. The server PRs reviewed are Team-authored or not scoped to one provider, and the frontend is not eligible.
- **Feedback posted this run:** [server#7349](https://github.com/music-assistant/server/pull/7349#pullrequestreview-5757120623), [server#7355](https://github.com/music-assistant/server/pull/7355#pullrequestreview-5757118516), [server#7356](https://github.com/music-assistant/server/pull/7356#pullrequestreview-5757119333), [server#7358](https://github.com/music-assistant/server/pull/7358#pullrequestreview-5757119276) (all no requested changes; hardware question asked on the last three), [frontend#3010](https://github.com/music-assistant/frontend/pull/3010#pullrequestreview-5757120480) (no requested changes), [frontend#3074](https://github.com/music-assistant/frontend/pull/3074#pullrequestreview-5757121702) (1 problem: client copies the server's bookmark storage rule). No post on server#7352, #7354, #7357, #7307, frontend#3089 (reviews on the head already) or frontend#3086 (see questions).
- **Reporter replies / 7-day reminders:** no new reporter replies on Team PRs. Earlier reminders unchanged (support#6816, support#6847).
- **Schema collisions:** none. frontend#3074 raises MIN_SERVER_SCHEMA_VERSION to 102, which matches server dev.
- **Questions for a maintainer:** frontend#3086: the one problem (favorite-race handling in RadioDetails, vs. the simpler AlbumDetails pattern) partly reverses advice the bot gave earlier; keep it or simplify? server#7307: FLAC upper-bound size vs a better `calculate_content_length` estimate is marcelveldt's call. server#7355: marcelveldt's test docstring says the values come from real-speaker measurements; the bot asked for an explicit device-run confirmation anyway, a maintainer may waive it.
- **Failures / notes:** none. No muted PRs. GPT and Sage both `ok` on all heads. The responder was triggered for server#7358 at 17:48Z but no review of its own is on GitHub; the bot's review covers the head.

## Previous run (15:45 UTC)

**Run:** 2026-11-03T15:45:58Z

- **Reviewed this run:** [frontend#3089](https://github.com/music-assistant/frontend/pull/3089) (new head 6fcbf26), [frontend#3074](https://github.com/music-assistant/frontend/pull/3074) (XL, new head b0dd93c, stvncode's `recheck!`), [frontend#3038](https://github.com/music-assistant/frontend/pull/3038) (XL, new head 9588d86). server#7353 only had my own review as new activity (head unchanged). 117 open PRs checked.
- **Newly needs maintainer attention / 🔴 SLA breaches:** frontend#3074 (open maintainer decision) and frontend#3038 (waits for pierosavi) stay with the team. No new 🔴; existing 🔴 still open, longest: aioslimproto#558 (34 days), server#6882 (22), aioslimproto#581 (19), frontend#3004 (18), frontend#3015 (16).
- **Auto-approved this run:** none. All three PRs are frontend (not eligible).
- **Feedback posted this run:** [frontend#3089](https://github.com/music-assistant/frontend/pull/3089#pullrequestreview-5755273316) (1 critical: free text missing per backlog#371; 1 problem: localized-name search leaves no aliases). No new post on frontend#3074 (the responder's reply on this head counts) or frontend#3038 (nothing new confirmed).
- **Left the open list:** server#7347 (no longer open).
- **Reporter replies / 7-day reminders:** no new reporter replies. Earlier reminders unchanged (support#6816, support#6847).
- **Schema collisions:** none.
- **Questions for a maintainer:** frontend#3074: keep the episode-page swap in this PR or split it? Also, "Add bookmark" checks `podcast.provider === "library"`, which the server never sets for episodes; should the server report whether a copy can take a bookmark instead of the client copying `_bookmark_storage`? frontend#3089: is free text required in this PR or a follow-up (backlog#371 lists it, the PR description claims it)?
- **Failures / notes:** none. No muted PRs. GPT and Sage both `ok` on all three heads.

## Previous run (14:44 UTC)

**Run:** 2026-11-03T14:44:47Z

- **Reviewed this run:** server#7353 (new, S, OzGav: Spotify resume point on the episode page; no findings above minor), server#7352 (author answered the hardware question: tested on an Apple TV 4K; verdict now ready to merge), frontend#3089 (new head 2333cf9) and frontend#3074 (new head 7edc90a, XL, stvncode's UI commits). 118 open PRs checked.
- **Newly needs maintainer attention / 🔴 SLA breaches:** server#7353 and server#7352 (ready to merge, waiting for a maintainer), frontend#3074 (open maintainer decisions). No new 🔴.
- **Auto-approved this run:** none. server#7353 (spotify) and server#7352 (airplay, `requirements` changed, first-time contributor) are excluded.
- **Feedback posted this run:** [server#7353](https://github.com/music-assistant/server/pull/7353#pullrequestreview-5754256095) (no requested changes), [frontend#3074](https://github.com/music-assistant/frontend/pull/3074#pullrequestreview-5754290077) (1 problem: unrelated episode-page redesign), [frontend#3089](https://github.com/music-assistant/frontend/pull/3089#pullrequestreview-5754308049) (1 problem: no regression test). No new post on server#7352 (head unchanged).
- **Left the open list:** server#7142 (no longer open).
- **Reporter replies / 7-day reminders:** no new reporter replies. 7-day reminders still open: support#6816 (server#7116) and support#6847 (server#7159).
- **Schema collisions:** none.
- **Questions for a maintainer:** frontend#3074: the episode-page change (other episodes as a 5-row list, dropped search/sort/hide-played) is by a Team member and may be intentional: keep it in this PR or split? Error toasts for bookmark calls still undecided. frontend#3089: GPT's critical (selection kept after retyping) was rejected because 2333cf9 fixed it.
- **Failures / notes:** none. No muted PRs.

## Previous run (12:45 UTC)

**Run:** 2026-11-03T12:45:01Z

- **Reviewed this run:** [server#7352](https://github.com/music-assistant/server/pull/7352) (new, size S, by first-time contributor cleverer): pins `srptools==1.0.1` in the AirPlay manifest as a workaround for pyatv#2934. No critical or problem findings; GPT ok with none, Sage ok with one minor (nothing records why the unused-looking pin exists). Drafts server#7204 and server#7180 got new heads and were not reviewed. 118 open PRs checked; no other non-draft PR had human activity, a new head or a retry flag.
- **Newly needs maintainer attention / 🔴 SLA breaches:** none new. server#7352 waits for the author. No new 🔴.
- **Auto-approved this run:** none. server#7352 is ineligible: airplay provider, `requirements` changed, first-time contributor, hardware test not confirmed.
- **Feedback posted this run:** [server#7352 review](https://github.com/music-assistant/server/pull/7352#pullrequestreview-5752400026) (looks good, no requested changes) and a [hardware-test question](https://github.com/music-assistant/server/pull/7352#issuecomment-6604190690) (the author did not say either way, so no draft).
- **Left the open list (merged):** models#453, #454, #455, frontend#2146, server#7337, server#7350. They were removed from the matrix.
- **Reporter replies / 7-day reminders:** no new reporter replies on team PRs (frontend#3004's reply from support#6739 is the one already recorded). 7-day reminders still open: support#6816 (server#7116) and support#6847 (server#7159).
- **Schema collisions:** none.
- **Failures / notes:** none. No muted PRs. No linked backlog issue changed. Leftover "Triage run 2026-11-03T03:45Z" PR #354 was not found open this run.

## Previous run (09:44 UTC)

**Run:** 2026-11-03T09:44:59Z

- **Reviewed this run:** [models#453](https://github.com/music-assistant/models/pull/453) (pytest 9.1.1 to 9.2.0), [models#454](https://github.com/music-assistant/models/pull/454) (mypy 2.4.0 to 2.4.1) and [models#455](https://github.com/music-assistant/models/pull/455) (ruff 0.17.2 to 0.17.3), all new Dependabot dev-dependency bumps: CI green, GPT ok, Sage ok, no findings, lockfiles only touch the bumped package and point at files.pythonhosted.org. [frontend#3074](https://github.com/music-assistant/frontend/pull/3074): stvncode (Team) answered the author that he will refactor the UI this week; head unchanged, verdict stays not ready yet. server#7180 (draft) not reviewed.
- **Newly needs maintainer attention / 🔴 SLA breaches:** models#453, #454, #455 (bumps waiting for a maintainer). No new 🔴.
- **Auto-approved this run:** none. The rules need release notes showing no breaking changes, and this session cannot read pytest, mypy or ruff's release notes (those repos are not in scope), so it is unproven. Question for a maintainer: are these dev-tool bumps fine to merge by hand? pytest 9.2.0 is a minor bump, and client#337 (same bump) listed backward incompatible changes in its release notes.
- **Feedback posted this run:** none.
- **Reporter replies / 7-day reminders:** no new reporter replies. 7-day reminders still open: support#6816 (server#7116) and support#6847 (server#7159).
- **Schema collisions:** none.
- **Failures / notes:** the permission classifier refused closing the leftover "Triage run 2026-11-03T03:45Z" PR #354 again, so a maintainer can close it. server#7350 left the open list (merged). No muted PRs. No linked backlog issue changed.

## Previous run (08:45 UTC)

**Run:** 2026-11-03T08:45:20Z

- **Reviewed this run:** [server#7350](https://github.com/music-assistant/server/pull/7350) (new, Raumfeld speaker keeps its player when it moves rooms, size M, by Simanias): no critical or problem findings, GPT and Sage both ok with one minor each. 120 open PRs checked; no other non-draft PR had human activity, a new head or a retry flag since the last run. Drafts were not reviewed.
- **Newly needs maintainer attention / 🔴 SLA breaches:** none new. No new 🔴.
- **Auto-approved this run:** [server#7350](https://github.com/music-assistant/server/pull/7350) (approved on 53f74c5, enqueued in the merge queue at 08:48Z; single provider, author tried it on real speakers).
- **Feedback posted this run:** the approval on server#7350 ([review](https://github.com/music-assistant/server/pull/7350#pullrequestreview-5749290606)).
- **Questions for a maintainer:** server#7341 was removed from the merge queue at 18:54Z yesterday and still needs a maintainer to queue it. The Verify job of the PR Checks workflow shows failures on server#7350 although the bot comment says the title and description are fine; the required `lint` and `test` are green.
- **Reporter replies / 7-day reminders:** no new reporter replies on team PRs. 7-day reminders still open: support#6816 (server#7116) and support#6847 (server#7159); server#7152's reporter can't test until half term is over.
- **Schema collisions:** none.
- **Failures / notes:** the permission classifier refused closing the leftover "Triage run 2026-11-03T03:45Z" PR #354 again, so a maintainer can close it. No muted PRs. No linked backlog issue changed.

## Previous run (07:44 UTC)

**Run:** 2026-11-03T07:44:41Z

- **Reviewed this run:** [frontend#3038](https://github.com/music-assistant/frontend/pull/3038) (new head 43ebecd, almost ready), [frontend#3074](https://github.com/music-assistant/frontend/pull/3074) (new head 424544d, not ready yet, now needs a maintainer), [client#297](https://github.com/music-assistant/client/pull/297) (out of draft, almost ready) and [server#7142](https://github.com/music-assistant/server/pull/7142) (out of draft, almost ready). server#7337 and #7324 only had the responder's recheck on an unchanged head: unchanged. New draft not reviewed: server#7349; server#7321 is back in draft.
- **Newly needs maintainer attention / 🔴 SLA breaches:** frontend#3074 (author pushed back on problem-level points), client#297, server#7142. No new 🔴.
- **Auto-approved this run:** none.
- **Feedback posted this run:** none. Nothing new and unraised was confirmed: every finding on frontend#3038/#3074 was already raised by Copilot or an earlier review, and the responder already has a review on the current heads of client#297 and server#7142.
- **Questions for a maintainer:** server#7142: the author says he uses the provider at home on an unnamed speaker; is that enough hardware confirmation? Not asked on the PR. lc3py is a third git dependency: acceptable, pinned to a commit? client#297: the podcast_episode `require_schema` gate is not needed (server returns a single episode since schema 28): please accept so the point closes. frontend#3074: the author pushed back on error toasts, shadcn for the detail list and splitting the queue markup.
- **Reporter replies / 7-day reminders:** no new reporter replies. 7-day reminders still open: support#6816 (server#7116) and support#6847 (server#7159). server#7152's reporter can't test until half term is over.
- **Schema collisions:** none.
- **Failures / notes:** the permission classifier again refused closing the leftover "Triage run 2026-11-03T03:45Z" PR #354, so a maintainer can close it. Merged or closed since the last run and dropped: frontend#3090, #3092 to #3100 (merged), #3091 (closed unmerged), aiosonos#198 (merged). No muted PRs. GPT and Sage ran ok on every reviewed head.

## Previous run (05:45 UTC)

**Run:** 2026-11-03T05:45:24Z

- **Reviewed this run:** [frontend#3038](https://github.com/music-assistant/frontend/pull/3038) (new head 24700ae, author answered pierosavi's points): no findings to request, now almost ready, waits for pierosavi. New bot PRs: [server#7347](https://github.com/music-assistant/server/pull/7347) (Lokalise, ready to merge) and the Dependabot bumps frontend#3091 to #3100. No other non-draft PR changed.
- **Newly needs maintainer attention / 🔴 SLA breaches:** frontend#3038 (maintainer re-check), server#7347, frontend#3091 to #3100. No new 🔴.
- **Auto-approved this run:** none. frontend#3092 to #3100 are minor/patch bumps with green CI and both second opinions ok, but each lockfile also bumps postcss 8.5.31 to 8.5.32 and @babel/parser, which are not the bumped package. The rule says only the bumped packages may change, so none was approved; frontend#3091 is a major bump with failing CI.
- **Feedback posted this run:** [frontend#3038](https://github.com/music-assistant/frontend/pull/3038#pullrequestreview-5747750164) (nothing requested). server#7347 already had a looks-good review on this head from the 03:45 run. Nothing posted on the Dependabot PRs.
- **Questions for a maintainer:** frontend#3092 to #3100: is the lockfile churn (postcss, @babel/parser) acceptable on Dependabot bumps? If yes, they can be approved and merged by hand; the rule currently blocks auto-approval. frontend#3038: the earlier bot review asked to drop the task tracking, and pierosavi then asked for it back; it is now back and awaits pierosavi.
- **Reporter replies / 7-day reminders:** not checked this run (no PR change); earlier open reminders: support#6816 (server#7116) and support#6847 (server#7159).
- **Schema collisions:** none.
- **Failures / notes:** the permission classifier refused closing the leftover "Triage run 2026-11-03T03:45Z" PR #354 (opened 03:51, older than 90 minutes, never merged), so it is still open and a maintainer can close it; that run's state was lost, which is why server#7347 and the frontend Dependabot PRs were new here. No muted PRs. GPT and Sage ran ok on every reviewed head.

## Previous run (02:44 UTC)

**Run:** 2026-11-03T02:44:53Z

- **Reviewed this run:** [frontend#3090](https://github.com/music-assistant/frontend/pull/3090) (new, Lokalise translations sync by github-actions[bot]): ready to merge. [server#7346](https://github.com/music-assistant/server/pull/7346): same head cc0c41e, only the human-review step and verdict redone after OzGav's replies; unchanged, ready to merge. No other non-draft PR changed.
- **Newly needs maintainer attention / 🔴 SLA breaches:** frontend#3090 (a maintainer has to get lint/test to run and merge it). No new 🔴.
- **Auto-approved this run:** none. frontend#3090 is a Lokalise sync, not a bot dependency bump, so it is never auto-approved.
- **Feedback posted this run:** [frontend#3090](https://github.com/music-assistant/frontend/pull/3090#pullrequestreview-5746657809) (looks good, nothing requested; landed on bc40956).
- **Questions for a maintainer:** frontend#3090: only the four CodeQL checks ran on the bot-created PR (no lint/test), and the merge state is `blocked`. Who pushes or re-triggers the checks, as for earlier Lokalise PRs? server#7346: Copilot's older `[CRITICAL]` threads were answered by OzGav as outdated; does the critical gate still need them resolved? frontend#3074: should `MIN_SERVER_SCHEMA_VERSION` really go to 102 (server stable is on schema 65, below today's minimum of 96)?
- **Reporter replies / 7-day reminders:** none new. 7-day reminders still open: support#6816 (server#7116) and support#6847 (server#7159), the reporters haven't answered since 10-20 and 10-22. server#7152's reporter said on 2026-10-28 that they can't test until next week.
- **Schema collisions:** none.
- **Failures / notes:** none. No muted PRs. GPT and Sage ran ok on frontend#3090. No linked backlog issue changed.

## Previous run (01:45 UTC)

**Run:** 2026-11-03T01:45:22Z

- **Reviewed:** server#7346 (retry after the refused post; head cc0c41e). Feedback posted: looks good, nothing requested.

## Previous run (00:44 UTC)

**Run:** 2026-11-03T00:44:54Z

- **Reviewed this run:** [server#7346](https://github.com/music-assistant/server/pull/7346) (new, almost ready) and [frontend#3074](https://github.com/music-assistant/frontend/pull/3074) (out of draft, not ready yet). Metadata only: server#7343 and #7339 (OzGav asked for a review, the responder answered that the head was already reviewed), frontend#3034 (OzGav asked for conflicts to be resolved: now waiting for author). server#7338 only had bot activity.
- **Newly needs maintainer attention / 🔴 SLA breaches:** none new.
- **Auto-approved this run:** none.
- **Feedback posted this run:** [frontend#3074](https://github.com/music-assistant/frontend/pull/3074#pullrequestreview-5745572881) (8 problems). **server#7346: not posted.** The author pushed again (head now 58a8a32) as the review was dispatched, and `post-review.yml` refused the stale head. The next run reviews the new head (retry 1 of 3). My finding on the old head: live Added/Updated events call `async_request` before taking the device lock, so a Removed can overtake them (`controller.py:321-329`).
- **Questions for a maintainer:** server#7346 changes mDNS discovery and the MAC lookup used in player registration, and the author says unit tests only, not tried on real devices. Is that "hardware testing" territory? Not asked on the PR. frontend#3074: should `MIN_SERVER_SCHEMA_VERSION` really go to 102 (server stable is on schema 65, below today's minimum of 96)?
- **Reporter replies / 7-day reminders:** none new.
- **Schema collisions:** none. server#7292 and #7344 are merged and dropped from the report.
- **Failures / notes:** server#7346 post refused (head moved). No muted PRs. GPT and Sage ran ok on both reviewed heads.

## Previous run (23:44 UTC)

**Run:** 2026-11-02T23:44:47Z

- **Reviewed this run:** [server#7339](https://github.com/music-assistant/server/pull/7339) (out of draft, new head b3ca99f), [server#7338](https://github.com/music-assistant/server/pull/7338) (out of draft, new head ab6892c; the responder had already posted on it), server#7343 and server#7336 (comments only, same head; verdicts redone).
- **Newly needs maintainer attention / 🔴 SLA breaches:** server#7339 (ready to merge), server#7338 (almost ready: one problem, see below, not posted), server#7336 (OzGav says core has not added explicit filtering so far because providers' flags are unreliable and will revisit it in this PR; with jdaberkow's changes-requested the PR needs a maintainer decision on provider vs core). No new 🔴.
- **Auto-approved this run:** none. server#7339 and #7343 touch files outside `music_assistant/providers/<name>/` (and #7343 is by a MEMBER outside the Team list).
- **Feedback posted this run:** [server#7339](https://github.com/music-assistant/server/pull/7339) (looks good, nothing requested; dispatched 23:48Z, landed). server#7338: the responder's review on ab6892c (23:48Z) counts as the post; my one confirmed problem is **not posted**, ready-to-post comment in the section below.
- **Reporter replies / 7-day reminders:** none new; earlier reminders still open. No linked backlog issue changed.
- **Schema collisions:** none new.
- **Failures / notes:** none. No muted PRs. GPT/Sage ran ok on both reviewed heads.


## Previous run (22:45 UTC)


- **Reviewed this run:** none. No open PR changed since the last run (21:44Z). Only drafts moved (new heads on client#297, frontend#3074, server#7273 and #7142; new drafts server#7335, #7338, #7339 and #7342), and drafts are not reviewed.
- **Newly needs maintainer attention / 🔴 SLA breaches:** [server#7341](https://github.com/music-assistant/server/pull/7341) (CodSpeedHQ/action 5.6.1) was approved and enqueued at 18:48Z, but the merge queue removed it again at 18:54Z. It is still open, approved on the current head, with lint and test green. **Needs a maintainer to queue it** (not retried, per the rules). No other new 🔴.
- **Auto-approved this run:** none.
- **Feedback posted this run:** none.
- **Reporter replies / 7-day reminders:** none new; earlier reminders still open. No backlog issue linked by an open PR changed.
- **Schema collisions:** none new.
- **Failures / notes:** none. No muted PRs. server#7340 merged.

## Previous run (21:44 UTC)

**Run:** 2026-11-02T21:44:55Z

- **Reviewed this run:** server#7343 (new head b4d49d6, now ready to merge) and server#7336 (the author's reply to jdaberkow, same head; verdict redone). frontend#3079, #3086 and #3089 only had Copilot activity.
- **Newly needs maintainer attention / 🔴 SLA breaches:** server#7343 (ready to merge, a maintainer has to review it). server#7336: the author asks where the explicit filter belongs (provider or core, per profile), a maintainer decision. No new 🔴.
- **Auto-approved this run:** none. server#7343 is by a MEMBER who is not in the Team list, so it falls outside the auto-approval rule.
- **Feedback posted this run:** none; the responder already replied on server#7343's new head (nothing new confirmed).
- **Reporter replies / 7-day reminders:** none new; earlier reminders still open.
- **Schema collisions:** none new.
- **Failures / notes:** none. No muted PRs. Closed since the last run: frontend#3088, server#7340, aiosonos#196, aiosonos#197.

## Previous run (20:44 UTC)

**Run:** 2026-11-02T20:44:43Z

- **Reviewed this run:** frontend#3079 (new head 052b92d), server#7336 (jdaberkow's changes-requested review), server#7081 (out of draft at 20:20Z, head b4d7be7 already reviewed at 12:50Z) and aiosonos#198 (Dependabot rebase to head 185c3c0). 121 open PRs checked. server#7342 is a new draft, not reviewed; server#7344, frontend#3089 and #3088 only had Bot-MArley activity.
- **Newly needs maintainer attention / 🔴 SLA breaches:** server#7081 (out of draft, Marvin asked for the review; **one critical not posted, see below**), frontend#3079 (author answered OzGav, waits on OzGav), server#7336 (jdaberkow requested changes, waits on the author, and OzGav's layer question is open). No new 🔴.
- **Needs a maintainer to post:** server#7081 already has a Bot-MArley review on head b4d7be7 (12:50Z), so I did not post a second one. The review missed a critical: the voter ids stored on the queue item are raw `auth_tokens.token_id`s, which every party guest can read (queue items, `QUEUES_READ`) and, since all guests share the `party_guest` user, revoke with `auth/token/revoke`, logging other guests out. Ready-to-post comment is in the PR's section below.
- **Auto-approved this run:** none. aiosonos#198 (pytest 9.2.0) is not auto-approved: the release notes list breaking changes (CI green on 3.11 to 3.14, tests only pass `ids=` by keyword); maintainer decision.
- **Feedback posted this run:** [server#7336](https://github.com/music-assistant/server/pull/7336#pullrequestreview-5743150445) (2 problems: a failed account read falls back to `SHOW`, GW audiobooks carry no explicit flag). Nothing posted on frontend#3079 (2 minors only) or aiosonos#198.
- **Reporter replies / 7-day reminders:** none new. Earlier reminders for support#6816 (server#7116), support#6847 (server#7159) and support#6739 (frontend#3004) still open.
- **Schema collisions:** none new (server#7209 and #7292 both set `API_SCHEMA_VERSION` 102, as before).
- **Failures / notes:** none. No muted PRs. GPT's two criticals on server#7081 were rejected (Marvin decided on 2026-11-02 to leave out the lock and accepted the Repeat All edge cases).

## Previous run (19:45 UTC)

**Run:** 2026-11-02T19:45:18Z

- **Reviewed this run:** server#7344 (new), frontend#3089 (new), server#7209 (new head f685854; the responder already checked it at 19:22Z, only the verdict was redone), and the Dependabot bumps aiosonos#196, #197 and #198 (new). 123 open PRs checked; server#7343, frontend#3086 and #3088 only had bot activity since the last run.
- **Newly needs maintainer attention / 🔴 SLA breaches:** server#7344 (waits on server#7292), aiosonos#198 (major-ish changes in pytest 9.2.0 release notes, maintainer decision). server#7209 still waits on MarvinSchenkel. No new 🔴.
- **Auto-approved this run:** aiosonos#196 (ruff 0.17.3) and aiosonos#197 (mypy 2.4.1): dev-tool patch bumps, GPT and Sage ok with no findings, all checks green, approved by Bot-MArley and merged (squash).
- **Feedback posted this run:** [frontend#3089](https://github.com/music-assistant/frontend/pull/3089#pullrequestreview-5742421569) (1 problem: the combobox filters server results again on the client, add `ignore-filter`); server#7344 (looks good, no requested changes; posting was dispatched at the end of the run).
- **Reporter replies / 7-day reminders:** the reporter on support#6739 (frontend#3004, MarvinSchenkel) last commented 2026-10-16 and the PR author has not answered since; nothing new. Earlier reminders for support#6816 (server#7116) and support#6847 (server#7159) still open.
- **Schema collisions:** none new. server#7209 and server#7292 both set `API_SCHEMA_VERSION` 102 (merge order decides the second one's number).
- **Failures / notes:** none. No muted PRs. The Sage hit on frontend#3089 about the unticked AI Policy box was rejected (maintainer author, no sign of AI use). Open question for a maintainer: backlog#371 asks for multiple select and free text in the combobox, which the component only passes through (no caller exercises them), and it was built on reka-ui Combobox instead of popover+command; I marked these partly met and did not post them. The GPT result for server#7209 f685854 had not arrived at write time.

## Previous run (18:44 UTC)

**Run:** 2026-11-02T18:44:45Z

- **Reviewed this run:** server#7343 (new), server#7292 (head 9f8ba6a), server#7209 (head fd04ddd), and the Dependabot bumps server#7341 and #7340 (new). 120 open PRs checked.
- **Newly needs maintainer attention / 🔴 SLA breaches:** server#7292 (author replied to Marvin's requests; waits on him). No new 🔴.
- **Auto-approved this run:** server#7341 (CodSpeedHQ/action 5.6.1) and server#7340 (astral-sh/setup-uv 10.3.3): patch bumps, GPT and Sage ok with no findings, lint and test green, approved by Bot-MArley and added to the merge queue (both `enqueued`).
- **Feedback posted this run:** [server#7343](https://github.com/music-assistant/server/pull/7343#pullrequestreview-5741659411) (1 problem: a temporary 429/5xx from the token endpoint becomes `LoginFailed` and unloads the provider); [server#7209](https://github.com/music-assistant/server/pull/7209#pullrequestreview-5741671452) (2 problems: `API_SCHEMA_VERSION` bump lost in the merge of dev, needs 102; untested cancel/replace path of the queue timer). Nothing posted on server#7292 (no confirmed critical or problem).
- **Reporter replies / 7-day reminders:** none new; earlier reminders for support#6816 (server#7116) and support#6847 (server#7159) still open.
- **Schema collisions:** none. server#7209 should set `API_SCHEMA_VERSION` 102, which server#7292 already sets (merge order decides the second one's number).
- **Failures / notes:** none. No muted PRs.

## Previous run (17:52 UTC)

- **Reviewed this run:** frontend#2146 (new head 00d43a5, a merge of main only; PR diff unchanged, GPT and Sage re-run ok with nothing confirmed; verdict stays almost ready). 116 open PRs checked; server#7337 and frontend#3088 only had Bot-MArley activity since the last run, so nothing to redo. New draft PRs server#7338 and #7339 (OzGav) and #7335 (Tommatheussen), and the new head on draft server#7142, are not reviewed.
- **Newly needs maintainer attention / 🔴 SLA breaches:** none new. frontend#2146 still waits on the maintainers' decision (MarvinSchenkel's open point), 🔴 stays.
- **Auto-approved this run:** none.
- **Feedback posted this run:** none (no new confirmed critical or problem on frontend#2146).
- **Reporter replies / 7-day reminders:** no new replies; earlier notes stand. 7-day reminders still open: support#6816 (server#7116), support#6847 (server#7159).
- **Schema collisions:** none.
- **Failures / notes:** none. No muted PRs.

## Previous run (17:00 UTC; supersedes the same PRs in the matrix and sections below)

| PR | size | verdict | status | notes |
|---|---|---|---|---|
| [server#7337 Allow pairing a Sendspin device again after it was unpaired](https://github.com/music-assistant/server/pull/7337) | M | almost ready | needs maintainer attention | earlier critical and problem fixed; real-device test not confirmed (asked 17:06Z); CI green; 1 behind dev |
| [server#7336 Add explicit content filter to the Deezer provider](https://github.com/music-assistant/server/pull/7336) | XL | almost ready | needs maintainer attention | `open maintainer point` (OzGav: provider vs core); 3 earlier problems fixed; first-time contributor, no auto-approve |
| [server#7324 Bump av from 18.1.0 to 19.0.2](https://github.com/music-assistant/server/pull/7324) | S | not ready yet | needs maintainer attention | major bump; CI base image needs PyAV 19.0.2; review already posted on older head |
| [frontend#3088 Fix the top artist card and page scrolling on the statistics page](https://github.com/music-assistant/frontend/pull/3088) | M | ready to merge | needs maintainer attention | CI green; review posted; 2 behind main |
| [frontend#3086 Update radio details with shared hero and configurable rows](https://github.com/music-assistant/frontend/pull/3086) | L | ready to merge | needs maintainer attention | `spec 7/7`; CI green; head moved to eb34a16, no new findings; AI Policy checkbox unticked (maintainer call) |

<details><summary>Team-only notes (this run)</summary>

- server#7337: GPT 2 criticals, both **rejected**: (1) `player.py:933` hides actions for an unpaired device, but setup proceeds to pairing from the stale record, so nothing is stuck; (2) a kept guest approval makes setup skip consent, so the status text "connect it unpaired or pair it" overpromises: a real inconsistency but a minor one. Sage: none. Minors: `provider.py:970` dial lacks `retry_initial_connection=True` (the pairing dial at :1169 has it). Ready-to-post:
  ```
  Question: when unpairing leaves a guest-trust record behind, setup goes straight to pairing and never offers "connect it unpaired", yet the status text promises it. Does aiosendspin's unpair clear that record?
  ```
- server#7336: GPT/Sage fail-open to `ExplicitMode.SHOW` on a failed account read (`provider.py:494`): confirmed as real, kept **minor** (warning logged, "Hide" mode overrides, same call as last run). Sage cache reach-in (`_drop_results_cached_under_other_filter`): rejected (same pattern as other providers). GW audiobook parser sets no explicit flag (`parsers.py:702`): unproven, playback is guarded; minor. Sage option-count point: minor. Ready-to-post:
  ```
  Consider falling back to the stricter mode (or keeping the last resolved one) when the account's explicit setting can't be read, instead of SHOW.
  ```
- server#7324: GPT and Sage no findings; server code doesn't use the removed PyAV attributes (grep on dev).
- frontend#3088: GPT and Sage no findings. Minor: `StatisticsDecadeCard.vue:30` could use the bare boolean attribute.
- frontend#3086: GPT no findings; Sage one minor (repeated `providerItem` getter in four views), minor. Blast radius of the `useDetailItemUpdates` change checked: all four callers pass `mediaType`, other detail views don't use `providerItem`.
</details>

## Matrix

| status \ verdict | ready to merge | almost ready | not ready yet | auto approved |  
|---|---|---|---|---|
| **needs maintainer attention** |[server#7397 Fix rare Spotify playback hangs and wrong settings after the session rework](https://github.com/music-assistant/server/pull/7397) `L` 🟢 new (only minors; CI green; GPT ok, Sage ok; review posted 16:06Z; Team member's PR, waiting for a maintainer to merge)<br>[frontend#3120 Open the right DSP filter from the Audio Pipeline](https://github.com/music-assistant/frontend/pull/3120) `M` 🟢 new (only minors; CI green; GPT ok, Sage ok; [review posted](https://github.com/music-assistant/frontend/pull/3120#pullrequestreview-5801890369); waits for a maintainer)<br>[frontend#3015 Add artist shelf counts and release-date sorting](https://github.com/music-assistant/frontend/pull/3015) `L` `behind base` 🔴 (re-reviewed 14:45Z: ready to merge, prerequisites merged, only minors; author asked for re-review)<br>[server#7404 Fix missing search_name indexes on upgraded libraries](https://github.com/music-assistant/server/pull/7404) `M` 🟢 new (no problems, 3 minors; CI green; GPT ok, Sage ok; review posted; core code, first-time contributor, so not auto-approvable; waits for a maintainer)<br>[frontend#3113 Enable seeded random sorting in paginated listings](https://github.com/music-assistant/frontend/pull/3113) `M` `spec 2/2`<br>[server#7332 Filter an artist's discography by release type](https://github.com/music-assistant/server/pull/7332) `M` 🟢 new (no findings beyond a minor; CI green, GPT ok, Sage ok; review posted; waits for a maintainer to review and merge)<br>[frontend#3084 Show the item type icon when there is no artwork](https://github.com/music-assistant/frontend/pull/3084) `L` 🟢 new (no findings beyond a minor; CI green, GPT ok, Sage ok, screenshots present; review posted; waits for a maintainer to review and merge)<br>[models#448 Add sleep timer modes for the end of the current item or chapter](https://github.com/music-assistant/models/pull/448) `S` 🟡 6d (new head b851e38: comment-only change in player.py; no findings from any reviewer, GPT ok, Sage ok; maintainer-authored, needs another maintainer; goes with server#7209)<br>[server#7322 Bump pywam from 0.2.0 to 0.2.3](https://github.com/music-assistant/server/pull/7322) `S` `behind dev` 🟢 new (no findings, CI green, GPT ok, Sage ok, hardware tested on M7 and M5; looks-good review posted; provider requirement change by a first-time contributor, so not auto-approvable; waits for a maintainer to merge)<br>[server#7321 Keep a device available when a linked output protocol plays](https://github.com/music-assistant/server/pull/7321) `M` `draft` `behind dev` (new; no confirmed critical/problem, CI green, GPT ok, Sage ok, hardware tested; awaiting maintainer review)<br>[aioslimproto#591 Switch from setuptools to uv_build](https://github.com/music-assistant/aioslimproto/pull/591) `S` (new head 9da8f2c: license fix landed, CI green, GPT ok, Sage ok with minors only; maintainer can merge)<br>[server#7308 Give a forced-length WAV stream a header and length that agree](https://github.com/music-assistant/server/pull/7308) `L` (new head fa48e92: the earlier problem is fixed; only minors; CI green; looks-good review posted; carries #7307's changes)<br>[frontend#3014 Party: show skip vote progress on the guest page and dashboard](https://github.com/music-assistant/frontend/pull/3014) `L` `behind main` (13:38Z: Copilot reviewed head 4a25ff3, approval recommended, no open issues; GPT's schema-version point rejected (additive, ships with server#7081, merge together). Shows skip vote progress (Skip n/m) on the guest page and a vote badge on the dashboard's current track. New head 4a25ff31 (1 commit since 1da4b13b) removes the no_next_track / canRetrySkip retry state and its tests, matching server#7081's current head (e510bea5), which no longer returns no_next_track and drops votes when a skip goes through. The guest flow is simpler now, and…)<br>[client#331 chore(main): release 1.7.1](https://github.com/music-assistant/client/pull/331) `S` `automated release` (release-please 1.7.1, changelog only, new head 4ee4f21 is a rebase, CI green, GPT ok, Sage ok; release PRs are not auto-approved; maintainer can merge)<br>[frontend#3033 Fix provider icon missing from list rows after a reload](https://github.com/music-assistant/frontend/pull/3033) `S` `behind base` 🔴 11d (re-reviewed 23:45Z: ready to merge)<br>[server#7306 Stop tracks running short by storing the content length only for streams that ran to their end](https://github.com/music-assistant/server/pull/7306) `M` (new; minor only, looks-good review posted; GPT/Sage criticals rejected: aiohttp silently drops bytes past the announced length, so the cache entry heals) 🟢 new<br>[frontend#3049 Rework the player options page and list it in the fullscreen settings menu](https://github.com/music-assistant/frontend/pull/3049) `M` `no GPT review` 🟡 6d (new; Copilot approval recommended, checks pass, screenshots present, 1 minor; maintainer-authored, needs another maintainer; review posted)<br>[frontend#3050 Offer sleep timers that stop at the end of the current item or chapter](https://github.com/music-assistant/frontend/pull/3050) `M` 🟡 6d (new; no problems, 2 minor; Copilot: needs a closer look only because server#7209 is still draft, no open issues; CI green, screenshots present; review posted, no requested changes; maintainer-authored, needs another maintainer; merge after server#7209 and models#448)<br>[server#7235 Hold both queues' playback locks while a queue is transferred](https://github.com/music-assistant/server/pull/7235) `XL` `open maintainer point` (out of draft again (author replied to Copilot 13:09Z); was back in draft 23:45Z after Copilot's critical nested-lock deadlock finding; earlier: out of draft; all earlier points fixed, no problems, 5 minor; CI green; review posted, no requested changes; the author asks Marvin to decide whether serialising all queue transfers behind one turn lock is acceptable; not auto-approvable)<br>[server#7314 Match tracks to MusicBrainz when MusicBrainz links the album](https://github.com/music-assistant/server/pull/7314) `M` `behind dev` (new, by OzGav; no confirmed findings, CI green; GPT and Sage both ok; Copilot's critical about skipping the length check on a linked album is answered by OzGav (needs a wrong album merge first) and waits for a maintainer to resolve; review posted; waits for a maintainer to merge) **[09:45Z run: head e5520f5 unchanged, no findings; Marvin's change requests are implemented, responder confirmed at 09:20Z, waiting for his re-approval]**<br>[server#7313 Refetch track lyrics on a forced metadata refresh](https://github.com/music-assistant/server/pull/7313) `M` `behind dev` (new, by OzGav; no confirmed findings, CI lint and test green; GPT and Sage both ok, their lyrics-lost point is rejected as critical/problem (only possible with no lyrics provider enabled), kept as minor; waits for a maintainer to review and merge)<br>[client#337 chore(deps-dev): bump pytest from 9.1.1 to 9.2.0](https://github.com/music-assistant/client/pull/337) `S` (minor bump, CI green, GPT ok, Sage ok; release notes list backward incompatible changes, so not auto-approved; a maintainer should check the tests) <br>[server#7209 Let the sleep timer stop at the end of the current item or chapter](https://github.com/music-assistant/server/pull/7209) `XL` `open maintainer point` (new head f685854: `API_SCHEMA_VERSION` now 102 and the queue/player tests added, both problems from the earlier review fixed and confirmed by the responder; CI green, GPT pending at write time, Sage ok; still open: MarvinSchenkel's confirmation of the rework; waits on a maintainer)<br>[server#6809 Allow impersonation on playlist edits, queue commands and lyrics](https://github.com/music-assistant/server/pull/6809) `L` `open maintainer point` (head e160c2f, 20:45Z run: only a base merge and the test mock fix since the last review; no findings, looks-good review posted; Marvin to confirm his 4 points; retarget to `dev` after #6802 lands)<br>[server#6802 Allow impersonation on item reads and recommendations](https://github.com/music-assistant/server/pull/6802) `XL` `open maintainer point` (head ac68407, 20:45Z run: the test problem is fixed (the mock now honours availability), no new findings. API schema bump deferred to #6809 (already raised by Copilot). Marvin to confirm his 4 points)<br>[aioslimproto#581 Let an application add its own routes to the CLI web server](https://github.com/music-assistant/aioslimproto/pull/581) `M` `merge conflict` `behind base` 🔴 15d (22:44Z: `main` moved and `tests/cli_test.py` now conflicts, so almost ready; the author answered illright's design objection at 21:52Z; the author's question to a maintainer about the `extra_routes` design is still unanswered)<br>[frontend#3072 Offer current device when transferring a queue](https://github.com/music-assistant/frontend/pull/3072) `M` `behind main` `open maintainer point` (stvncode to confirm 2 fixed points) **Update 10:45Z:** new head d1e1cbb (13 behind main, merges cleanly): no problems, spec 4/4 met, CI green, GPT ok, Sage ok; summary-only review posted; waits for stvncode to confirm his two icon points (fixed in code).<br>[server#6940 Add a similar artists Autoplay mode](https://github.com/music-assistant/server/pull/6940) `L` 🟡 5d (shuffle point settled: author reverted the shuffle docs, docs and code now agree; CI green, GPT and Gemini no findings, 2 minor already raised by Copilot; review posted, no requested changes; waiting for Marvin's re-review)<br>[server#7228 fix(music): honor providers and media_types filters in URL-search interception](https://github.com/music-assistant/server/pull/7228) `S` 🟡 5d `no GPT review` (back in draft at 21:46Z, review of head 73ed9bc stands; head 73ed9bc: lint fails on one mypy error in the new test, review posted with that one requested change; first-time contributor, not eligible for auto-approval)<br>[aioslimproto#558 Add LMS logic for player synchronisation](https://github.com/music-assistant/aioslimproto/pull/558) `L` `merge conflict` `open maintainer point` **Update 10:45Z:** Responder review on request. 🔴 31d<br>[server#6901 Add AI generated covers and descriptions to the Playlist Metadata provider](https://github.com/music-assistant/server/pull/6901) `XL` `open maintainer point` 🔴 11d (head b03f776: the duplicated font helper is fixed and an HA image-download 429 now raises RateLimited; GPT and second opinion ok, no new findings; chrisuthe's HA scope question, Marvin's play-count thread and whether to split the XL PR still need a maintainer; review posted, no requested changes)<br>[frontend#2809 Play all of an artist's albums in the order shown](https://github.com/music-assistant/frontend/pull/2809) `M` `behind main` `open maintainer point` `open point` 🟡 5d (Adds a 'Play all' entry to the dropdown of an artist's album listing: loads all pages, then plays every playable album in shown order with REPLACE and shuffle:false. Code is small, well-guarded (failed/disposed paging, player switch, failure toast) and well-tested; CI green; merges cleanly (12 commits behind main). Copilot on head recommends approval with no open issues. Only blocker: marcelveldt's 2026-09-28 objection (server already handles it / extra playback entry in listing menu is confusing) is unanswered after the author's reply - maintainer must decide if the feature is wanted. Bot-MArley already posted a review on this exact head (2026-10-27T05:37) saying the same; nothing new to post.)<br>[frontend#3035 Share provider links and metadata from item menus](https://github.com/music-assistant/frontend/pull/3035) `XL` `no GPT review` `behind main` `draft` `no Gemini review` `open maintainer point` `open point` 🟡 6d (Adds a Share entry (copy link/text on desktop, native share sheet on mobile) to item, queue-item and fullscreen-player menus via a new server command music/share_item; raises MIN_SERVER_SCHEMA_VERSION to 100. Code is clean, tests are thorough, CI green, merges cleanly (21 commits behind main). Blocked on dependencies: server#7173 is still a draft (server dev is at schema 99) and models#447 is open, so merging now would lock out every current server. @OzGav asked about overlap with the competing frontend#3040 (dmoo500, + server#7172); the author left the choice to the team. Next move: maintainers pick an implementation. Only minor items (orphaned translation keys, small unrelated churn, magic strings, heavy race-guard logic).)<br>[server#7124 Keep same-name artists on one streaming provider apart via MusicBrainz](https://github.com/music-assistant/server/pull/7124) `L` `behind` `open maintainer point` 🔴 9d (open maintainer point: MarvinSchenkel on provider-specific code in the artists controller, OzGav proposed a helper and waits for Marvin)<br>[server#7220 Update Yandex Music Connect (Ynison) provider to v4.4.10: go-away handling and official-client alignment](https://github.com/music-assistant/server/pull/7220) `XL` (head 17f7a47, out of draft; delta since the last review and all tests read, clean merge, CI green, no problems. Every Copilot thread has a fix and a named test, but Copilot has not reviewed this head. GPT's shuffled-RADIO point confirmed as minor. Review posted; provider-only but XL, so not auto-approvable. Maintainers should judge the growing navigation-state complexity)<br>[server#7256 Clear a provider's cache after it is reconfigured](https://github.com/music-assistant/server/pull/7256) `draft` `L` `open maintainer point` (Feedback posted: trim the race guards and move the provider-cache handling out of the config controller. OzGav's wording point was adopted by the author but he has not come back, so it is formally open. Out of draft.)<br>[frontend#2710 Add optional copy text button in setup dialog](https://github.com/music-assistant/frontend/pull/2710) `M` `behind main` `open maintainer point` 🔴 8d (waiting on stvncode; labelled Waiting on backend)<br>[models#451 Add bookmarks for audiobooks and podcast episodes](https://github.com/music-assistant/models/pull/451) `S` `open maintainer point` (head f7c3dc0: field rename only, 1 minor; Marvin to confirm his event-payload point; release it so server#7292/#7209 CI can go green)<br>[client#334 Add a statistics controller](https://github.com/music-assistant/client/pull/334) `S` (new; no code issues, matches the server commands; maintainer to decide whether `statistics/*` becomes public API; works only against schema 100) **Update 10:45Z:** stvncode (Team) answered Marvin: API final for the statistics page, 👍 from him; Marvin has not come back, public-API decision still open. Head unchanged.<br>[frontend#3004 Keep the scroll position when going back to an artist page](https://github.com/music-assistant/frontend/pull/3004) `M` `behind base` 🔴 15d (re-reviewed 23:45Z: almost ready)<br>[frontend#3040 Add share link previews and shared playlist import](https://github.com/music-assistant/frontend/pull/3040) `XL` `open maintainer point` `behind main` 🔴 7d (author merged main, conflict gone; OzGav's #3035 overlap question is still open, needs server#7172; only minors, CI running on head 2d5ede5)<br>[server#7201 Stop album and track refreshes from renaming shared artists](https://github.com/music-assistant/server/pull/7201) `M` `behind dev` `open maintainer point` (09:01Z: MarvinSchenkel (Team) requested changes on head 7dc1911: editing a registered `artist.nfo` no longer updates biography, genre, sort-name or artwork. 11:58Z: OzGav replied that this is expected behaviour and intended by the PR, so the point now waits on a maintainer. Earlier looks-good review stands)<br>[server#7312 Show and control an app on a linked protocol player MA did not start](https://github.com/music-assistant/server/pull/7312) `L` `open maintainer point` (head 196f8d3: stop now quits a foreign app as OzGav asked, so the earlier stop and source-switch points are moot. No confirmed findings; GPT and Sage findings rejected or kept as minor. Needs a core maintainer's OK on the approach and OzGav to confirm his stop point; hardware tested on a Raumfeld One S)<br>[server#7224 Raumfeld: give a zone the whole track's duration for a flow stream](https://github.com/music-assistant/server/pull/7224) `M` `open maintainer point` (head 73c7529: only a minor docstring finding; GPT and Sage both ok; review posted, no changes requested. OzGav 12:34Z: root cause right, but `stream_duration` should be fixed in core (`player_media_from_queue_item`); he waits for another maintainer. Needs a maintainer decision on the layer)<br>[frontend#2999 Show same-named artists in search results](https://github.com/music-assistant/frontend/pull/2999) `M` (new head 3404247 fixes pierosavi's guest-icon and `<span>` points; no critical or problem findings; stays open until pierosavi (Team) and stvncode (Team) accept; review posted; checks green)<br>[server#7293 Sync YouTube Music podcast progress](https://github.com/music-assistant/server/pull/7293) `L` `behind dev` (09:45Z run: d1dce04, all three criticals fixed, no new findings, CI green; waits for Marvin's re-check of his change request on a live YouTube account; summary review not posted, see run summary)<br>[frontend#3079 Show the dashboard on the current device from its cast button](https://github.com/music-assistant/frontend/pull/3079) `L` `spec n/a` `open maintainer point` `behind main` (new head 052b92d: close button moved to Tailwind and the stale Forward flag cleared, so all earlier points are fixed; title changed. OzGav's open point on whether "This device" belongs in the cast menu was answered by the author at 20:22Z and waits on OzGav; CI green; GPT ok, Sage ok, 2 minors only, nothing posted)<br>[server#7336 Add explicit content filter to the Deezer provider](https://github.com/music-assistant/server/pull/7336) `XL` `open maintainer point` `behind dev` (jdaberkow requested changes 20:11Z: move filtering to core, no raw GraphQL, no podcast flag on episodes; OzGav's provider-vs-core question is open; review posted 20:51Z with 2 new problems: fails open to SHOW when the account read fails, GW audiobooks carry no explicit flag; first-time contributor, no auto-approve)<br>[server#7081 Party: add configurable number of votes required to skip a song](https://github.com/music-assistant/server/pull/7081) `M` `behind dev` 🟢 out of draft 20:20Z (follows Marvin's redesign exactly, no lock; Marvin asked for a review and is waiting on the sign-off. **One unposted critical**: voter ids are raw auth token ids, readable by every guest and usable to revoke their tokens; I had already reviewed this head at 12:50Z, so the comment is on the dashboard for a maintainer to post; CI green; merge together with frontend#3014)<br>[server#7352 Fix Apple TV pairing not working](https://github.com/music-assistant/server/pull/7352) `S` `maintainer approved` (new this run: marcelveldt approved the current head; hardware confirmed (Apple TV 4K); CI green; waits for a maintainer to merge; one optional minor (Dependabot ignore for srptools>=2))<br>[server#7358 Keep a playing group on Sendspin when a Sendspin speaker joins](https://github.com/music-assistant/server/pull/7358) `M` `behind dev` 🟢 new head 08ee16b (the one requested change is fixed: the refused join now raises `PlayerCommandFailed`; author confirmed hardware tests on a Sonos Play + WiiM Pro Plus; 2 minors (private helper docstrings/ordering); CI green, GPT ok, Sage ok; the responder's recheck stands as the post; waits for a maintainer to review and merge)<br>[frontend#3105 Update audiobook details with shared hero and configurable rows](https://github.com/music-assistant/frontend/pull/3105) `L` `spec 3/3` 🟢 new head 43670b8 (duplicate error toast on the background progress refresh fixed; no requested changes; CI green, GPT ok, Sage ok (1 problem rejected as complexity that answers a Copilot finding); Copilot approves, no open points; waits for a maintainer to merge; [review](https://github.com/music-assistant/frontend/pull/3105#pullrequestreview-5765694303))<br>[server#7415 Fix iBroadcast tracks with additional genres being skipped during sync](https://github.com/music-assistant/server/pull/7415) `S` 🟢 new (minors only; CI green; GPT ok, Sage ok; review posted; first-time contributor so not auto-approvable; waits for a maintainer)<br>[frontend#3111 Add an exclude favorites option to smart playlists](https://github.com/music-assistant/frontend/pull/3111) `M` `behind main` (out of draft; no findings; CI green; GPT ok, Sage ok; earlier review on this head still stands; companion server#7372 is merged)|[server#7407 Keep HLS radio playing through stalls of its CDN](https://github.com/music-assistant/server/pull/7407) `M` 🟡 no GPT/Sage review for new head (only minors; CI green; GPT ok, Sage ok; author tested on Sonos; review posted 14:29Z; first-time contributor, core code, not auto-approvable; maintainer to accept the ~24s live delay trade-off)<br>[server#7406 Add the Sunshine Live provider](https://github.com/music-assistant/server/pull/7406) `M` `behind dev` 🟡 no GPT/Sage review for new head (one minor; CI green; GPT ok, Sage ok; review posted 13:49Z; first-time contributor and new provider, not auto-approvable; maintainer to decide on the station-logo icons)<br>[frontend#3121 Show one message when a play action fails, not two](https://github.com/music-assistant/frontend/pull/3121) `S` (code correct; no before/after screenshots; maintainer's own PR)<br>[models#447 Add shared item sharing response models](https://github.com/music-assistant/models/pull/447) `S` `behind main` `open maintainer point` 🔴 (code ready, one minor; marcelveldt's question on dmoo500's share work is unanswered by him)<br>[server#7325 Bump usearch from 2.26.0 to 2.26.6](https://github.com/music-assistant/server/pull/7325) `S` (new; test, lint and audit jobs failing; review posted)<br>[server#7143 Correct the Alexa player's position from the Echo's own reports](https://github.com/music-assistant/server/pull/7143) `L` 🔴 9d (head 45c6ed1: Copilot reviewed, needs a closer look; one unconfirmed point on non-flow track changes; my problem left: PLAYING to PAUSED flicker)<br>[server#7076 Add optional OpenID Connect authentication](https://github.com/music-assistant/server/pull/7076) `XL` `merge conflict` `behind base` 🔴 10d (re-reviewed 23:45Z: not ready yet)<br>[server#6948 Add Web Kiosk browser player provider](https://github.com/music-assistant/server/pull/6948) `XL` `new provider` `open maintainer point` 🔴 8d (open problem: sendspin_bridge.py edits a universal_player-owned player; Marvin's question open; the author's 07:10Z comment only corrects the issue reference and nothing changed on the head; hardware confirmed for 1.1.1)<br>[server#7324 Bump av from 18.1.0 to 19.0.2](https://github.com/music-assistant/server/pull/7324) `S` (major bump, GPT ok, Sage ok, no findings; pytest fails with "PyAV mismatch: base image 1.7.0 ships 18.1.0, requirements need 19.0.2", so the base image needs a rebuild; for a human)<br>[client#297 Sync client with server API schema 101](https://github.com/music-assistant/client/pull/297) `XL` (out of draft; no critical/problem, tests and schema-40 gate fixed; podcast_episode point waits on a maintainer to accept; no maintainer review yet)<br>[frontend#3086 Update radio details with shared hero and configurable rows](https://github.com/music-assistant/frontend/pull/3086) `L` `behind main` (new this run: spec 3/3 met; CI green; GPT ok, Sage ok; no new post: the one problem (favorite-race handling in RadioDetails, KISS) partly reverses advice the bot gave earlier, so a maintainer should decide)<br>[frontend#3089 Add a combobox component and use it in the link alias dialog](https://github.com/music-assistant/frontend/pull/3089) `L` `behind main` `spec 5/6` (new this run: no new post (earlier review on this head stands); 3 optional minors; CI green; GPT ok, Sage ok; needs a second maintainer and a rebase on main)<br>[server#7353 Fix missing played status on a Spotify podcast episode page](https://github.com/music-assistant/server/pull/7353) `S` `open maintainer point` (OzGav answered fmunkes at 07:18Z and proposes the timestamp-aware resume rule as a follow-up; fmunkes has not come back, so it waits on a maintainer; head unchanged, no requested changes) | [server#7328 Allow multiple Pocket Casts instances](https://github.com/music-assistant/server/pull/7328) `S` 🟢 new (no findings, CI green, GPT ok, Sage ok; auto-approved 23:47Z and enqueued)<br>[server#7330 Bugfix/ytmusicapi fail on upload album playlist](https://github.com/music-assistant/server/pull/7330) `S` 🟢 (approved on 5ceb36a and enqueued in the merge queue; the earlier inline thread on the fixed `del` line is still unresolved)<br>[client#335](https://github.com/music-assistant/client/pull/335) `S` auto-approved and merged 2026-11-02 (dev-dependency bump)<br>[client#336](https://github.com/music-assistant/client/pull/336) `S` auto-approved and merged 2026-11-02 (dev-dependency bump)<br>[client#338](https://github.com/music-assistant/client/pull/338) `S` auto-approved and merged 2026-11-02 (dev-dependency bump)<br>[server#7341 Bump CodSpeedHQ/action from 5.6.0 to 5.6.1](https://github.com/music-assistant/server/pull/7341) `S` `needs a maintainer to queue` approved 18:48Z, removed from the merge queue at 18:54Z<br>[server#7340 Bump astral-sh/setup-uv from 10.3.2 to 10.3.3](https://github.com/music-assistant/server/pull/7340) `S` 🟢 approved 18:48Z, in the merge queue<br>[aiosonos#196 Bump ruff from 0.17.2 to 0.17.3](https://github.com/music-assistant/aiosonos/pull/196) `S` 🟢 approved and merged 19:47Z<br>[aiosonos#197 Bump mypy from 2.4.0 to 2.4.1](https://github.com/music-assistant/aiosonos/pull/197) `S` 🟢 approved and merged 19:47Z<br>[client#340 Update music-assistant-models to 1.1.234](https://github.com/music-assistant/client/pull/340) `S` 🟢 approved and merged 03:50Z|
| **waiting for author** ||[server#6368 Add support for Jellyfin Quick Connect](https://github.com/music-assistant/server/pull/6368) `L` `draft` `behind dev` (back in draft 00:11Z; earlier: out of draft; 3 requested changes: validate a saved token at startup, drop/split the `ApiKey` URL override, pass the `SetupFlowError` through; CI green; review posted)<br>[server#7172 Add provider-independent share links and playlist previews](https://github.com/music-assistant/server/pull/7172) `XL` `behind dev` `open maintainer point` (head 8bada73 only adds the requested tests for share link generation and URL validation; Copilot reviewed the head, no open issues, and asks maintainers to confirm the default share URL landing page; CI green; still open: OzGav's point to drop the per-service lookups and host tables (`links.py`); no new review posted, the earlier one stands) **Update 10:45Z:** New head 4b02b34 removes the share-side ISRC corroboration as requested.<br>[server#7204 Report Plex playback in Plex for players without Plex Connect](https://github.com/music-assistant/server/pull/7204) `L` `draft` `no GPT review` (new; 4 minor, Copilot points checked: 1 minor confirmed, 1 rejected, tests pass; review posted, no requested changes; maintainer question: reporting always on; touches two providers so not auto-approvable) (converted to draft by the critical gate at 17:49Z, unresolved Copilot CRITICAL; the review of head 3304df4 stands: 4 minor, no requested changes)<br>[server#7202 Play Apple Music purchases that Apple still sells](https://github.com/music-assistant/server/pull/7202) `M` `draft` `no GPT review` `open maintainer point` (converted to draft by the critical gate 16:46Z after Copilot's 2 CRITICAL;  2 problems posted: narrow exception handling in `_resolve_purchased_ids`, and #7203 interaction with `refresh_item`; OzGav's AI-policy comment open)<br>[server#6268 Easier setup code copy option in setup flow for Tidal/Spotify/Audible music provider](https://github.com/music-assistant/server/pull/6268) `S` `behind dev` `no GPT review` (out of draft; no problems; Copilot's 3 open points are a stale pin, frontend#2710 sequencing and an `API_SCHEMA_VERSION` question; review posted, no requested changes; merge with frontend#2710)<br>↳ now a draft: converted by OzGav at 00:59Z (the author must mark it ready again)<br>[server#7291 Formalize LocalMusic playerstatus in const](https://github.com/music-assistant/server/pull/7291) `S` (new; review posted: the new LocalMusic entry drops next/previous, and an unexplained Radio Paradise key rename; pytest red)<br>[server#7257 Show each item once in recently played](https://github.com/music-assistant/server/pull/7257) `L` `behind dev` (Marvin's three requested changes are done in f99687d; only the stale PR description is left, posted as a [PROBLEM]) to shrink the PR: dedupe on the resolved key but return the newest row's own id, revert `mark_item_unplayed` and `_get_playlog_aliases`, drop the four `mark_unplayed` tests; waits for the author)<br>[server#7299 test: cover Sonos reconnect delay cap, cancellation and shutdown](https://github.com/music-assistant/server/pull/7299) `S` (tests only, correct; one problem posted: PR title carries a `test:` prefix; not auto-approvable, `sonos` provider)<br>[server#7290 Stop DLNA renderers that refuse to pause instead of leaving them playing](https://github.com/music-assistant/server/pull/7290) `M` `behind base` (re-reviewed 23:45Z: almost ready)<br>[frontend#2859 AI Radio: Add RSS feed support for sections (#6565)](https://github.com/music-assistant/frontend/pull/2859) `M` `merge conflict` `behind base` (re-reviewed 23:45Z: almost ready)<br>[frontend#2942 Always show the banner for start to listen also in game](https://github.com/music-assistant/frontend/pull/2942) `M` `behind base` (re-reviewed 23:45Z: almost ready)<br>[frontend#2943 Add a volume control for Music Quiz players in Remote mode](https://github.com/music-assistant/frontend/pull/2943) `M` `behind base` (re-reviewed 23:45Z: almost ready) (review posted)<br>[server#7288 Fix Bluesound cutting off the end of the last track of an album](https://github.com/music-assistant/server/pull/7288) `M` `backport` (head aec69a8 out of draft; the Copilot [CRITICAL] is fixed, CI green; reviewed and "looks good" posted, waits for a maintainer to merge. Cyanogenbot says short files still cut off on N130 / Flex 2i, author replied, so a maintainer may want a quick look) **22:34Z:** Cyanogenbot (not Team) tested `test-bluesound-fixes` and the fix-last-track branch on Bluesound and still sees the early cutoff with an empty queue; the author asked for a debug log on 10-29 and none was given yet. Moved to almost ready until the author answers<br>[server#6944 Keep the last Squeezelite volume when its cache entry expires](https://github.com/music-assistant/server/pull/6944) `M` `behind dev` (new head e4c4dcd moves the volume into player config as Marvin asked; 1 problem: legacy cache value is never copied into the config, so existing installs hit the 20% reset again after the old entry expires. Author says untested on a real player: hardware reply posted 19:49Z but the draft conversion failed (token forbidden), needs a maintainer to mark it draft. Marvin's changes-requested still needs his re-look)<br>[frontend#2539 Add custom genre image upload and rendering](https://github.com/music-assistant/frontend/pull/2539) `L` `behind base` (maintainer stvncode asked the author for news on the backend PR 2026-11-01; was ready to merge; `blocked by server#5753`)<br>[server#7327 Show and control AirPlay playback initiated outside MA on shairport-sync receivers](https://github.com/music-assistant/server/pull/7327) `XL` `draft` `behind dev` (back in draft at head 18dc49c, not re-reviewed; earlier, out of draft at head 52b0f37; earlier critical and problems fixed, hardware test confirmed; 2 problems posted: README out of date after the stop change, parent output protocol cleared from the AirPlay provider)<br>[frontend#3034 Show the played state of audiobook collections](https://github.com/music-assistant/frontend/pull/3034) `merge conflict` (OzGav asked the author to resolve conflicts 00:23Z; earlier review stands)<br>[frontend#2617 MilkDrop visualizer on cast dashboards](https://github.com/music-assistant/frontend/pull/2617) `XL` `merge conflict` `behind main` (MilkDrop on cast dashboards (adaptive quality ladder, vsync pacing, engine-side artwork recolor, butterchurn v3). Head unchanged since last review; author says he has no time and may draft both PRs. Now conflicts with main in VisualizerCanvas.vue (#3067 isDark) and depends on draft server#5928. One confirmed problem (relay reconnects while covered), screenshots still missing,…)<br>[server#3611 Add DLNA Receiver plugin provider](https://github.com/music-assistant/server/pull/3611) `XL` `open maintainer point` (OzGav's changes-requested outstanding; new problems on the dashboard)<br>[frontend#2688 Improve player card hierarchy and playback status](https://github.com/music-assistant/frontend/pull/2688) `L` `merge conflict` `behind base` (re-reviewed 23:45Z: not ready yet)<br>[server#7316 Import Audible app activity into Recently Played](https://github.com/music-assistant/server/pull/7316) `XL` (new head be36167: my two earlier problems are fixed, but @fmunkes (maintainer) asked at 21:24Z for the core changes to go and for `mark_item_played(..., provider_instance_id=...)` instead, as Audiobookshelf does; that is a rework, so not ready yet; waits for the author; nothing new posted, the point is already on the PR)<br>[server#7360 Retune Hue light flashes for the upcoming `aiosendspin` peak fix](https://github.com/music-assistant/server/pull/7360) `S` (new: no findings; CI green, GPT ok, Sage ok; looks-good review posted; author tested on real Hue lights; waits for the aiosendspin release and the bump the author will add)<br>[server#7403 Play Deezer hi-res tracks at their real sample rate and bit depth](https://github.com/music-assistant/server/pull/7403) `M` (jdaberkow requested changes on the current head: stream_format_supersedes_catalog, docstring-to-comment, fetch the blowfish key before the request, docs max quality; author has not replied yet)|[server#7307 Stop tracks getting cut short by announcing a content length the stream does not exceed when nothing was measured](https://github.com/music-assistant/server/pull/7307) `M` `open maintainer point` (new this run: marcelveldt (Team) questioned the approach today: FLAC announced size is larger than the uncompressed size, and why not improve `calculate_content_length` instead; plus a docstring suggestion. Open until the author replies and Marcel accepts; earlier "waiting for a maintainer merge" note is outdated. CI green; GPT ok, Sage ok (2 minors confirmed, not posted))|

### Drafts with reporter activity (not reviewed)


- [server#7280 Fix squeezelite position jumping ahead after resume or seek](https://github.com/music-assistant/server/pull/7280) `draft`: new draft by MarvinSchenkel (not reviewed).
- [server#7152](https://github.com/music-assistant/server/pull/7152) `draft`: reporter cooljimy84 replied on support#6845 (2026-10-28T13:01Z): can't test it right now (half-term, the server is in constant use). Needs maintainer attention only once they can test.
- New heads on drafts (not reviewed): server#7247, #7234, #7220, #7195, #7142, #7081, #6949, #6805, #6762, #6368 and frontend#2146.

- [server#7081](https://github.com/music-assistant/server/pull/7081) is back in draft (its earlier review stands). server#7273 and #7256 are out of draft (see the matrix).

[server#7172](https://github.com/music-assistant/server/pull/7172) is out of draft (see the matrix).

- [server#7115 Fix Alexa failing the first play after an idle gap](https://github.com/music-assistant/server/pull/7115) `draft`: reporter profLewis answered the form and, after testing, posted logs showing the problem still happens on the skill-service add-on 1.3.7-beta.2 (support#6828, 2026-10-21T00:18Z).
- [server#6912 Keep album artwork on AirPlay when the next track shares the cover](https://github.com/music-assistant/server/pull/6912) `draft`: reporter bdeprez tested the PR build on support#6709 and reports it only half works, attached AirPlay verbose logs
- server#7268 and #7269 (new drafts by MarvinSchenkel) are no longer open, as are server#7264, #7266 and #7267 are merged or closed.
- [server#7159 Fix Bluesound multi-zone players missing on routed networks](https://github.com/music-assistant/server/pull/7159) `draft`: new draft by MarvinSchenkel (not reviewed).
- [server#7152 Fix Home Assistant player updates failing on non-text media_content_id](https://github.com/music-assistant/server/pull/7152) `draft`: new draft by MarvinSchenkel (not reviewed).
- [server#7166 Keep ICY flow streams flowing in small writes instead of one write per metadata interval](https://github.com/music-assistant/server/pull/7166) `draft`: new draft by MarvinSchenkel (not reviewed).
- [server#7174 AirPlay: follow Apple Home groupings](https://github.com/music-assistant/server/pull/7174), [frontend#3041 Leave players managed outside of Music Assistant read-only](https://github.com/music-assistant/frontend/pull/3041), [models#445 Add a managed_externally flag to the player model](https://github.com/music-assistant/models/pull/445) `draft`: new drafts by kalebakeits (not reviewed).
- [server#7185 Add Calm music provider](https://github.com/music-assistant/server/pull/7185) `draft`: new draft by first-time contributor dcode (not reviewed).
- [server#7240 Add sendspin/pair_with_token API command](https://github.com/music-assistant/server/pull/7240) `draft`: new draft by chrisuthe (not reviewed), new head 208a2e4.
- [server#7251 Sonos: move a queue the speakers moved under both locks](https://github.com/music-assistant/server/pull/7251) `draft`: new drafts (by MarvinSchenkel and mnestrud, not reviewed).
- New heads on drafts server#7247 and server#6368 (not reviewed while in draft); server#7200 (automated backport) has a new head.
- Still in draft (not reviewed): server#6918, new head on server#6762.

## Reviewed this run (22:46 UTC)

## Reviewed this run (18:48 UTC)

<details><summary>[server#7358 Keep a playing group on Sendspin when a Sendspin speaker joins](https://github.com/music-assistant/server/pull/7358) `M` · ready to merge · needs maintainer attention</summary>

**Summary:** Stops a group flipping between AirPlay and Sendspin when a Sendspin speaker joins: ungroups the stopped old protocol player and refuses a protocol-switching join when a member has no usable output on the new one.

**Status note:** New head 08ee16b. The requested change (refused join only logged) is fixed: it now raises `PlayerCommandFailed` with a translated message (`translation_owner` exists on the controller). Hardware confirmed by the author in [this comment](https://github.com/music-assistant/server/pull/7358#issuecomment-6612306787) (Sonos Play + WiiM Pro Plus over AirPlay, HA Voice over Sendspin). CI green, GPT ok, Sage ok. Maintainer approval and merge are left; not auto-approvable (outside `providers/<name>/`).

**Posted feedback:** [earlier review](https://github.com/music-assistant/server/pull/7358#pullrequestreview-5757119276); responder recheck on this head: [comment](https://github.com/music-assistant/server/pull/7358#issuecomment-6612306787) (counts as the post for this head)

**Human reviews:** maximmaxim345 (author, Team) commented on 08ee16b. No open points; 1 addressed (the bot's own thread, answered).

**Second opinions:** GPT: 1 minor (private helper docstrings with param lists), confirmed, not posted. Sage: 1 minor (`_build_protocol_group` above public tests, long docstring), confirmed, not posted. Ready-to-post minor:

```
Minor: the new private helpers have multi-line docstrings with `:param:` lists; one short caller-facing line is enough for private methods, and `_build_protocol_group` in the tests could sit below the public tests.
```

</details>

<details><summary>[server#7360 Retune Hue light flashes for the upcoming aiosendspin peak fix](https://github.com/music-assistant/server/pull/7360) `S` · almost ready · waiting for author</summary>

**Summary:** Raises `_PEAK_MIN_STRENGTH` from 0.1 to 0.2 so the Hue flash rate stays as today once the aiosendspin peak fix lands; author tested on real Hue lights.

**Status note:** No findings from Claude, GPT or Sage; CI green. The PR body says it waits for an `aiosendspin` release and that the bump will be added here; merging before then would change flash behaviour early. Not a player provider (hue_entertainment is a plugin), so no hardware gate.

**Posted feedback:** [review](https://github.com/music-assistant/server/pull/7360#pullrequestreview-5757801010)

**Human reviews:** none.

</details>

<details><summary>[frontend#3074 Add bookmarks for audiobooks and podcast episodes](https://github.com/music-assistant/frontend/pull/3074) `XL` · almost ready · waiting for author</summary>

**Summary:** Bookmarks for audiobooks and podcast episodes; head c29acdc (stvncode) reworks the podcast cache and error toasts. MIN_SERVER_SCHEMA_VERSION 96 to 102 matches server dev.

**Status note:** No new head. New human activity: fmunkes (Team) [commented](https://github.com/music-assistant/frontend/pull/3074) on the UI (bookmark time is relative to the whole book while the chapter shows its duration; suggests dropping it or showing it relative to the chapter in the full listings) and [replied](https://github.com/music-assistant/frontend/pull/3074#discussion_r4457430153) to the bot's inline problem: the toast is enough. So that problem is settled by the maintainer and no longer counts against the PR. Open Team point addressed to the author, so the PR waits for stvncode.

**Posted feedback:** [earlier review](https://github.com/music-assistant/frontend/pull/3074#pullrequestreview-5757121702) (no new post: nothing new and unraised)

**Human reviews:** fmunkes (Team) commented on c29acdc; 1 open point (bookmark time display, waiting on stvncode); stvncode is the author. Copilot's 2 open points from 17:22Z (stale podcast lookup race) are still open on the PR.

</details>

## Reviewed earlier (17:50 UTC)

<details><summary>[server#7363 Start at 0:00 when seeking to the start of an audiobook or episode](https://github.com/music-assistant/server/pull/7363) `L` · ready to merge · needs maintainer attention</summary>

Seeking to 0:00 on an audiobook or episode restarted at the resume point because `play_index` read 0 as "no position". `seek()` now calls a private `_play_index` (`None` = use the resume point, `0` = start at 0); the public `play_index` keeps its behaviour (`seek_position or None`). Most of the diff is the body moving to the bottom of the file, unchanged apart from the resume block (checked by comparing removed and added lines). A test covers both paths; the one changed test only follows the mock to the renamed method. CI green, 2 behind dev, merges cleanly.

- **Human reviews:** none by people; no open points.
- **Feedback posted:** [review on cb784fa](https://github.com/music-assistant/server/pull/7363) (COMMENTED, no requested changes). Reporter: Boisti13 thanked the author on support#6977.
- **Blast radius:** only `seek()` changed its call target; every other `play_index` caller still goes through the public method (unchanged behaviour). `seek()` keeps `@handle_play_action` (controller.py:1122), so the play-action lock still applies.
- **Per model:** Claude: no findings. GPT: ok, no findings. Sage: 1 problem, **rejected**: claims `seek()` bypasses `handle_play_action`, but `seek()` is decorated itself.
- **Backport:** recommended (bugfix, cherry-picks cleanly if `_play_index` split applies on stable; `backport-to-stable` label already set).

</details>

<details><summary>[server#7352 Fix Apple TV pairing not working](https://github.com/music-assistant/server/pull/7352) `S` · ready to merge · needs maintainer attention</summary>

**Summary:** Pins srptools==1.0.1 for the AirPlay provider to keep pyatv off srptools 2.0.0 (pyatv#2934). Head unchanged, earlier review stands.

**Status note:** marcelveldt approved the current head; hardware confirmed (Apple TV 4K); CI green; waits for a maintainer to merge; one optional minor (Dependabot ignore for srptools>=2).

**Posted feedback:** none this run.

</details>

<details><summary>[server#7307 Stop tracks getting cut short by announcing a content length the stream does not exceed when nothing was measured](https://github.com/music-assistant/server/pull/7307) `M` · not ready yet · waiting for author</summary>

**Summary:** Announces an upper-bound size when no size is measured yet and divides the forced length by playback_speed (audiobooks at 0.5x). Unproven: how forced_content_length players other than Sonos react when a body ends far short.

**Status note:** marcelveldt (Team) questioned the approach today: FLAC announced size is larger than the uncompressed size, and why not improve `calculate_content_length` instead; plus a docstring suggestion. Open until the author replies and Marcel accepts; earlier "waiting for a maintainer merge" note is outdated. CI green; GPT ok, Sage ok (2 minors confirmed, not posted).

**Posted feedback:** none this run.

</details>

<details><summary>[server#7357 Fix Sendspin output staying unavailable on some AirPlay and Cast speakers](https://github.com/music-assistant/server/pull/7357) `M` · ready to merge · needs maintainer attention</summary>

**Summary:** Re-links a refused Sendspin bridge as soon as the bridge holding the slot is removed (`_link_derived_protocols_riding_on`).

**Status note:** no findings; CI green; GPT ok, Sage ok; the responder reviewed this head (no requested changes); waits for a maintainer to approve and merge. Hardware: judged not needed (link bookkeeping only), the author did not confirm a device run.

**Posted feedback:** https://github.com/music-assistant/server/pull/7357#pullrequestreview-5756975789

</details>

<details><summary>[frontend#3010 Automate frontend backports for the stable server release](https://github.com/music-assistant/frontend/pull/3010) `L` · almost ready · needs maintainer attention</summary>

**Summary:** Automates frontend backports for the stable server release (cherry-pick PR into stable, post-release workflow, release notes script); `.post` releases only from stable.

**Status note:** no findings; CI green; GPT ok, Sage ok; looks-good review posted; stvncode's point (stable reset to older pin) is handled in code but he has not accepted it; needs a maintainer approval. After merge, workflows must be cherry-picked onto `stable` once.

**Posted feedback:** https://github.com/music-assistant/frontend/pull/3010#pullrequestreview-5757120480

</details>

<details><summary>[frontend#3086 Update radio details with shared hero and configurable rows](https://github.com/music-assistant/frontend/pull/3086) `L` · almost ready · needs maintainer attention</summary>

**Summary:** Radio details move to RadioHero (DetailHero), `radioRows` registry and RowsEditor; `useDetailItemUpdates` gets a media-type guard and an `onFavoriteUpdate` hook.

**Status note:** spec 3/3 met; CI green; GPT ok, Sage ok; no new post: the one problem (favorite-race handling in RadioDetails, KISS) partly reverses advice the bot gave earlier, so a maintainer should decide.

**Posted feedback:** none this run.

</details>

<details><summary>[frontend#3089 Add a combobox component and use it in the link alias dialog](https://github.com/music-assistant/frontend/pull/3089) `L` · almost ready · needs maintainer attention</summary>

**Summary:** shadcn-vue combobox with free-text mode, used in LinkAliasDialog; summary:false fix and rankedAliases helper.

**Status note:** no new post (earlier review on this head stands); 3 optional minors; CI green; GPT ok, Sage ok; needs a second maintainer and a rebase on main.

**Posted feedback:** none this run.

</details>

## Reviewed earlier (15:45 UTC)

<details><summary>[frontend#3089 Add a combobox component and use it in the link alias dialog](https://github.com/music-assistant/frontend/pull/3089) `L` · not ready yet · waiting for author</summary>

**Summary:** shadcn-vue combobox on reka-ui, used in `LinkAliasDialog`; head 6fcbf26 ranks results and shows every alias of a genre whose name matches. Clear-state points and `ignore-filter` are fixed. Two confirmed findings were posted. The earlier problem (no test pinning `summary: false` / the stale-response guard) is still open. Merges clean, behind main.

**Human reviews:** none besides the author (Team); Copilot's threads on clearing are handled in code.

**Spec (backlog#371):** location in `ui/combobox/` met; single select met; tried in one caller met; multiple select partly (reka's `multiple` is forwarded, no caller or styling); free text **not met** (nothing commits typed text); "popover and command" partly (built on reka `Combobox`, acceptable). Beyond spec: alias ranking, `summary` param, empty/searching texts (belong to #373).

**Posted:** [review](https://github.com/music-assistant/frontend/pull/3089#pullrequestreview-5755273316).

**Team only:** Claude: [CRITICAL] free text (`Combobox.vue`), [PROBLEM] `genre.ts:51-53` drops results of the server's localized-name fallback (`base.py:2492`), minor: result limit 25 sorted by name can exclude the exact genre. GPT: free text (confirmed, same). Sage: no `summary:false` test (already in the earlier review).

</details>

<details><summary>[frontend#3074 Add bookmarks for audiobooks and podcast episodes](https://github.com/music-assistant/frontend/pull/3074) `XL` · not ready yet · needs maintainer attention</summary>

**Summary:** bookmark tabs/rows on detail pages, queue add action, timeline markers; `MIN_SERVER_SCHEMA_VERSION` 96 to 102 matches server#7292. b0dd93c addresses most threads; all six claimed fixes verified in code and mostly tested. Merges clean, CI green.

**Human reviews:** stvncode (Team) asked for a recheck, the responder replied; the episode-page swap is waiting on a maintainer decision. Copilot has one open thread (episode eligibility).

**Posted:** responder [reply](https://github.com/music-assistant/frontend/pull/3074#pullrequestreview-5754949550) on this head; earlier [review](https://github.com/music-assistant/frontend/pull/3074#pullrequestreview-5754290077).

**Team only:**
- Already raised, still open: episode "Other episodes" swap (Bot-MArley); Copilot's `useBookmarks.ts` eligibility. My check shows it is wider than queued RSS episodes: the server never sets an episode's `podcast` to the library podcast, so "Add bookmark" is hidden for every episode of providers without own bookmark editing, and the test fixture uses a shape the server never sends. Audiobooks from a provider but in the library are also hidden.
- [PROBLEM] `PlayerFullscreen.vue` is ~2,100 lines and grows by ~150 (queue chapter/bookmark list, two dialogs, bookmark state). Not posted (one review per head). Ready-to-post:
  ```
  [PROBLEM] This file is already far over the 300-400 line guideline and the bookmark list, its two dialogs and the useBookmarks state add about 150 lines. Please move the queue chapter and bookmark block into its own component (or a usePlayingBookmarks composable).
  ```
- Minor: unused `BookmarkIcon` and `toast` imports (`PlayerFullscreen.vue:663,669`); unused key `add_bookmark_at`; rename dialog not closed with the fullscreen player (`PlayerFullscreen.vue` ~1359); `.queue-chapter--active` accent bar removed, unrelated; `useBookmarks` docstring says undefined, returns `[]`; `load()` fire-and-forget without catch; no test for an unavailable copy disabling the row; comment noise. GPT: unused imports (minor, same). Sage: scope bundling (already raised), docstring, comment noise.

</details>

## Reviewed this run (14:44 UTC)

<details><summary>[server#7353 Fix missing played status on a Spotify podcast episode page](https://github.com/music-assistant/server/pull/7353) `S` · almost ready · needs maintainer attention</summary>

**Update 07:48Z:** OzGav (the author) answered fmunkes twice (06:59Z, 07:18Z): the list (#6932) already lets MA's progress win, the page now matches, and a timestamp-aware rule for the list and the page together would be a follow-up because provider episodes carry no timestamp. fmunkes's [07:08Z comment](https://github.com/music-assistant/server/pull/7353#issuecomment-6624882522) prefers the `get_resume_position` rule (timestamp first, else highest) and offers to discuss it with marcelveldt. The point is still open and now waits on the maintainers (attention since 07:18Z). **Question for a maintainer:** merge as is with a follow-up, or settle the resume rule first? Nothing posted.

**Open maintainer point (04 Nov 06:44Z):** [fmunkes](https://github.com/music-assistant/server/pull/7353#issuecomment-6624506067) asks whether this changes behavior for all providers: provider resume info should be the source of truth, otherwise compare resume position and timestamp as in `get_resume_position`, but finishing or resetting progress outside MA must still count everywhere. Waiting on the author. Nothing new posted.

**Summary:** `get_podcast_episode` now applies Spotify's `resume_point` through a shared `_apply_resume_point` helper (spotify/provider.py), and `restore_resume_position` (podcasts.py:411-440) always lets Music Assistant's own progress win, as `episodes()` already does. The raw response is cached 12h. Three tests added, none weakened. CI green, merges clean, not behind dev. Spotify is excluded from auto-approval.

**Human reviews:** no Team reviewer besides the author. Copilot's three threads: staleness answered (cache 12h), two others pushed back by OzGav as unrealistic or pre-existing; judged not realistic. No backlog issue linked.

**Posted:** [review](https://github.com/music-assistant/server/pull/7353#pullrequestreview-5754256095) (no requested changes).

**Blast radius:** `recommendations/__init__.py:377-379` clears the resume fields before calling `restore_resume_position`, so only `episode()` (podcasts.py:288) changes behavior. `bookmarks.py:278` only reads `episode.podcast.item_id`. No `*SCHEMA_VERSION` changed.

**Team only:** GPT minor (confirmed): private helpers' docstrings are too long (provider.py:1716). Sage: 12h-stale played state (provider.py:1714), rejected, same lifetime as the episode list. Minor not posted: `_get_provider_podcast_episodes` (podcasts.py:567) still lets provider progress win; the PR body plans a follow-up.
```
[minor] Both new private helpers have multi-line docstrings with parameter lists; a one-line docstring is enough for private methods.
```

</details>

<details><summary>[frontend#3089 Add a combobox component and use it in the link alias dialog](https://github.com/music-assistant/frontend/pull/3089) `L` `behind main` · almost ready · waiting for author</summary>

**Summary:** new shadcn-vue combobox (reka-ui) replacing the Vuetify autocomplete in `LinkAliasDialog`, with `summary: false` so alias results return. Head 2333cf9 fixes Copilot's two clear-state points. Before/after screenshots present. CI green, merges clean, 14 commits behind main.

**Human reviews:** none by Team members.

**Spec check, [backlog#371](https://github.com/music-assistant/backlog/issues/371):** combobox in `ui/combobox/` met; single select met; tried in a caller (`LinkAliasDialog`) met; built on reka `Combobox` instead of popover + command (partly, reasonable); multiple select and free text exist as props but no caller uses them (partly).

**Posted:** [review on 2333cf9](https://github.com/music-assistant/frontend/pull/3089#pullrequestreview-5754308049) (no regression test) and the [earlier review](https://github.com/music-assistant/frontend/pull/3089#pullrequestreview-5742421569) (`ignore-filter`, still open).

**Team only:** GPT: critical (selection kept after retyping) rejected, fixed in 2333cf9; blur reset (minor, same as Copilot); missing tests confirmed. Sage: missing test (confirmed, merged with GPT's), extra search after pick (minor), scope: new `ui/combobox` bundled with a one-line fix (minor, rejected as a split request).
```
[minor] LinkAliasDialog.vue: after picking an alias, reka writes the display name back into `aliasSearch` and the watcher sends one more server search; skip it when `search === displayAlias(selectedAlias.value)`.
```
Suggested fix for the open problem:
```diff
         open-on-click
+        ignore-filter
         reset-model-value-on-clear
```

</details>

<details><summary>[frontend#3074 Add bookmarks for audiobooks and podcast episodes](https://github.com/music-assistant/frontend/pull/3074) `XL` `behind main` · not ready yet · needs maintainer attention</summary>

**Summary:** two new commits by stvncode rebuilt the detail list (shadcn tabs, `BookmarkRow`, `QueueBookmarkRow`, tooltips on the timeline). Fixed since the last review: aria-labels, scoped CSS and inline width, composable and tests, `LIBRARY_WRITE` check, schema 102. CI green, merges clean, behind main.

**Human reviews:** stvncode (Team) took over the UI and pushed the commits; no review state. fmunkes' pushbacks (error toasts are global; queue markup stays in `PlayerFullscreen`) have no maintainer's answer, so they stay open and wait on a maintainer. OzGav's merge-conflict note is addressed.

**Posted:** [new review](https://github.com/music-assistant/frontend/pull/3074#pullrequestreview-5754290077): the episode page's other-episodes list moved to a 5-row `MediaRowList` (drops search, sort, hide-played; three existing tests rewritten) with a restyled podcast listing, unrelated to bookmarks. Earlier [review](https://github.com/music-assistant/frontend/pull/3074#pullrequestreview-5745572881).

**Still open, already raised by others:** no screenshots; 'Add bookmark' offered for copies the server refuses (`useBookmarks.ts:62-85`, Copilot; a server-provided flag would be best).

**Team only:** GPT and Sage both flag the scope creep (confirmed). Rejected: GPT/Sage 'same icon for provider and MA bookmarks' and 'positions shown on All tab' (the PR text says chapter rows show durations; bookmark rows keep their time by design; unproven). Sage's `useBookmarks.ts:97` docstring nit is minor. Minor, not posted:
```
[minor] PlayerFullscreen.vue:662 imports `BookmarkIcon` but never uses it; remove it from the lucide import.
```
```
[minor] en.json:1207 adds `add_bookmark_at`, which nothing uses; remove the key so it isn't pushed to Lokalise.
```
```
[minor] ItemsListing.vue:29 copies DetailSectionTitle's classes; use `<DetailSectionTitle v-if="detailRow" :title="title" />` instead.
```

</details>

<details><summary>[server#7352 Fix Apple TV pairing not working](https://github.com/music-assistant/server/pull/7352) `S` · ready to merge · needs maintainer attention</summary>

**Summary:** pins `srptools==1.0.1` (manifest and requirements_all.txt) as a workaround for pyatv#2934; pyatv only requires `srptools>=0.2.0` and 2.0.0 exists. CI green. The author [confirmed](https://github.com/music-assistant/server/pull/7352#issuecomment-6604497397) pairing on an Apple TV 4K (tvOS 26.6.1), so the hardware check is met. Not auto-approvable (airplay, changed `requirements`, first-time contributor).

**Posted:** [review](https://github.com/music-assistant/server/pull/7352#pullrequestreview-5752400026) and the earlier hardware question; nothing new posted (head unchanged).

**Team only:** GPT ok, no findings. Sage minor (confirmed, not posted): nothing records why the unused-looking pin exists, and a past cleanup removed `srptools` as unused ([earlier decision](https://github.com/music-assistant/server/pull/4879#discussion_r3623703505)).
```
Maybe note in the PR description which pyatv issue the pin works around, and when it can be dropped.
```

</details>

## Reviewed earlier (12:45 UTC)

<details><summary>[server#7352 Fix Apple TV pairing not working](https://github.com/music-assistant/server/pull/7352) `S` · almost ready · waiting for author</summary>

**Summary:** Pins `srptools==1.0.1` in the AirPlay manifest and `requirements_all.txt`. srptools 2.0.0 came out on 2026-10-26 and pyatv only requires `srptools>=0.2.0`, so a fresh install can resolve to 2.0.0. The PR says the pin works around pyatv#2934; this session cannot read that issue, so the link between 2.0.0 and the bug is the author's claim, not verified. Two-line change, scoped to one provider, CI green. No critical or problem findings. Held back by: hardware test not confirmed (airplay is a player provider; the body only ticks "tested and works locally"), and it is not auto-approvable anyway (airplay, `requirements` changed, first-time contributor).

**Human reviews:** none. No open points.

**Feedback posted:** [review](https://github.com/music-assistant/server/pull/7352#pullrequestreview-5752400026) and a [hardware-test question](https://github.com/music-assistant/server/pull/7352#issuecomment-6604190690).

**Review per model (team only):**
- Claude: no findings. Blast radius: manifest and requirements only, no code imports `srptools` (`git grep` on dev), and `tests/scripts/test_sync_manifest_from_requirements.py` only uses the name as sample data.
- Copilot: off.
- GPT: ok, no findings.
- OHF-Sage: ok, 1 minor, **confirmed**: [`manifest.json:12`](https://github.com/music-assistant/server/pull/7352/files) nothing says why the pin exists, and an earlier cleanup removed the same requirement as unused ([standard](https://github.com/music-assistant/server/pull/4879#discussion_r3623703505)).

Ready-to-post minor comment:

```
The AirPlay provider never imports srptools, so this pin only exists to work around pyatv#2934. Could you note that in the PR description (and link the upstream issue), so a later cleanup doesn't remove it as unused? It can be dropped once pyatv fixes it.
```

For almost ready: nothing to change in the diff; only the hardware confirmation is outstanding.

```
The PR branch is untrusted code from a contributor: read it before running anything from it. Repo: music-assistant/server, PR 7352 (branch fix/apple-tv-pairing from cleverer/music-assistant-server). It pins srptools==1.0.1 in the airplay manifest and requirements_all.txt to work around an upstream pyatv pairing bug. Check that requirements_all.txt matches the manifests with the repo's sync script, and that pyatv==0.18.0 still resolves with srptools 1.0.1. Pairing itself can only be confirmed on a real Apple TV.
```

</details>

## Reviewed earlier (08:45 UTC)

## Reviewed earlier (07:44 UTC)

<details><summary><a href="https://github.com/music-assistant/frontend/pull/3074">frontend#3074</a> Bookmarks for audiobooks and podcast episodes (XL, not ready yet, needs maintainer attention)</summary>

Head 424544d. Fixed: MIN_SERVER_SCHEMA_VERSION 102, LIBRARY_WRITE check, success toasts, useBookmarks composable with test. Open: Vuetify rename/delete buttons without aria-label (Chapters.vue:74-91), scoped CSS and inline width (Chapters.vue:332-343, :54), no screenshots. Author (Team) pushed back on error toasts (the global toast covers them), the shadcn detail list and splitting the queue markup; a maintainer decides. New problem, already raised by Copilot: Add bookmark is offered where the server refuses to store it (useBookmarks.ts:58-66). Copilot's other points: 2 rejected as unrealistic, 2 minor. No new post.

</details>

<details><summary><a href="https://github.com/music-assistant/client/pull/297">client#297</a> Sync client with server API schema 101 (XL, almost ready, needs maintainer attention)</summary>

Head 274dde2, clean merge. All 123 commands and arguments match server dev; provider_domain gate at schema 40 is exact; podcast_episode returns a single episode since schema 28, so no gate is needed; contract tests added. No critical/problem. Minor: literal `101` in about 100 places instead of a named constant. Sage's HA-breakage problem rejected (HA reads `artists` with getattr). No maintainer review yet; the podcast_episode thread waits on a maintainer. No new post.

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/7142">server#7142</a> Auracast Provider (XL, almost ready, needs maintainer attention)</summary>

Head da4c4ea, clean merge, 154 commits behind dev, CI green. Fixed since the last look: update_config override, serial-port probing, broadcast rebuild, broadcast-name validation. Findings: **problem** setup_flow.py:135-153 and __init__.py:43-75, the same four keys are stored in setup_data and as provider options (DEVELOPMENT.md keeps one-time input in the setup flow); minors: power state not persisted (player.py:80), no-op unload() (__init__.py:84-87), lc3py git tag instead of a commit pin (maintainer decision), private-helper docstring/order, PBP feature bit, leftover PCM after stop. Human reviews: OzGav (Team) changes-requested stands, 6 replied threads wait on him; 13 of 19 points addressed. Hardware: author says he uses it at home on an unnamed speaker; unclear, not asked. Not auto-approvable. Responder already has a review on this head, so nothing posted.

Ready-to-post comment for the problem:

```
[PROBLEM] The broadcast name, manufacturer data, port and baud rate are stored twice: in the setup flow data and as editable provider options (`setup_flow.py:135-153`, `__init__.py:43-75`), with a manual rollback that can write `None` back for keys that were never set. Please keep one-time input (port, baud rate) in the setup flow and make the rest plain options read with `config.get_value`, and drop the manual `set_raw_provider_config_value` block.
```

</details>

## Reviewed earlier (05:45 UTC)

<details><summary>[frontend#3092 to #3100](https://github.com/music-assistant/frontend/pulls?q=is%3Apr+is%3Aopen+author%3Aapp%2Fdependabot) Dependabot bumps: almost ready (lockfile churn), #3091 not ready yet</summary>

eslint 10.14.0 (#3092), @tabler/icons-vue 3.50.0 (#3093), marked 18.1.2 (#3094), sass 1.107.1 (#3095), vite 8.3.5 (#3096), @lucide/vue 1.65.0 (#3097), ts-pattern 5.9.2 (#3098), zod 4.6.7 (#3099), @tanstack/vue-virtual 3.13.50 (#3100). All minor or patch, CI green, only `package.json` and `pnpm-lock.yaml` change, no non-registry sources in the lockfiles, GPT and Sage ok. Every lockfile also moves postcss 8.5.31 to 8.5.32 and adds @babel/parser 7.29.12, so the bumped package is not the only change (GPT flagged this on #3093, #3094, #3095, #3098, #3099, #3100; same in the rest). Not auto-approved; a maintainer can decide whether this churn is fine. Release notes were not checked as nothing was approved.

[frontend#3091](https://github.com/music-assistant/frontend/pull/3091): @tanstack/vue-table 8.21.3 to 9.3.1, major, no source changes, Build and Test and Lint fail. GPT critical and Sage problem confirmed: v9 replaces `useVueTable`. Needs a migration by a person.
</details>

<details><summary>[server#7347](https://github.com/music-assistant/server/pull/7347) Lokalise translations update: ready to merge, needs maintainer attention (L, review posted earlier)</summary>

Seven locale files, no code. GPT ok: `ru_RU.json` stream-profile text calls YouTube Brand Accounts corporate accounts (confirmed, minor, fix in Lokalise) and `sr_Latn.json` "Bazni UR" should be "Bazni URL" (confirmed, minor). Sage ok, none. Only CodeQL ran, merge state `blocked`. Not auto-approved (not under `providers/`). The looks-good review from the 03:45 run stands.
</details>

## Reviewed this run (02:44 UTC)

<details><summary>[frontend#3090](https://github.com/music-assistant/frontend/pull/3090) Lokalise translations update: ready to merge, needs maintainer attention (L, review posted)</summary>

Lokalise sync by github-actions[bot]: 27 `src/translations/*.json` files get the new `listing_filters`, `statistics_*`, `period_*`, sort/view-mode and action-button strings, and lose `view.panel_compact` (already gone from `en.json`; the only remaining code references are the legacy view-mode value in `grid_size.ts` and `ItemsListing.vue`, not a translation key). zh_TW is a large re-sync. The whole diff was read: all files parse as JSON, no keys that `en.json` lacks, no source changes. Merges cleanly onto main. Only the four CodeQL checks ran (token-created PR), so lint and test still have to be triggered; the merge state is `blocked`.

- **Posted:** [looks-good review](https://github.com/music-assistant/frontend/pull/3090#pullrequestreview-5746657809) on bc40956 (nothing requested).
- **Human reviews:** none.
- **Team only, review per model:** Claude: no critical or problem; minors below. GPT ok, 4 findings, all **confirmed but as minor** (these are translated strings that come from Lokalise, so they get fixed there, not in this PR): `sr_Latn.json:951` `sort.sort_by` is "Bilo koji izvor" ("Any source"), should be "Sortiraj po"; `sv_SE.json:1076` "Tummar" (anatomical thumbs) for `view.panel_short`; `de.json:3025` and `sv_SE.json:3025` `statistics_column_share` is "Teilen"/"Dela" (the verb "share"), should be "Anteil"/"Andel". Sage ok, no findings.
- **More minors (mine):** `sv_SE.json` `statistics_plays` and `statistics_activity_cell` singular "{count} spela" is not a noun, `statistics_share_accessible` reads "av från"; `de.json` `statistics_busiest_sentence_month` uses formal "Ihr" while the rest use "dein"; `zh_TW.json` re-syncs the terminology (播放清單 to 播放列表, 音樂庫 to 資料庫, which reads as "database").
- **Ready-to-post comment (translation fixes, for the Lokalise owner):**
  ```
  A few strings in this sync look wrong and are best fixed in Lokalise: sr_Latn sort.sort_by is "Bilo koji izvor" (should be "Sortiraj po"); statistics_column_share in de ("Teilen") and sv_SE ("Dela") is the verb, "Anteil"/"Andel" fits a column; sv_SE view.panel_short "Tummar" should be "Miniatyrer".
  ```
</details>

<details><summary>[server#7346](https://github.com/music-assistant/server/pull/7346): update (02:44 UTC)</summary>

Head unchanged (cc0c41e). OzGav replied "Outdated. PR simplified" to Copilot's two threads on the old head at 02:02Z; Copilot is a bot, so no human open point. Hardware testing stays "not needed" (helper, not player-provider code). lint and test green; merge state `blocked`, probably the critical gate or the missing review, which a maintainer can see. Verdict unchanged: ready to merge.
</details>

## Reviewed this run (00:44 UTC)

<details><summary>[server#7346](https://github.com/music-assistant/server/pull/7346) Time out hanging MAC address lookups: ready to merge, needs maintainer attention (S, review posted)</summary>

The PR was cut down to the MAC lookup only (`helpers/util.py`): `get_mac_address()` now gives up after 3s and later callers for the same IP share the lookup still in flight. Merges cleanly (3 commits behind dev), CI green, no schema constants change. Blast radius: signature and return type unchanged and `None` was already returned on failure, so callers (`players/controller.py` via `enrich_device_mac_address`, bluesound) are unaffected. GPT ok, Sage ok.

- **Posted:** [looks-good review](https://github.com/music-assistant/server/pull/7346#pullrequestreview-5746122046) on cc0c41e (nothing requested).
- **Rejected (Sage, problem):** the lookup still runs inside `_register_lock`, so a hanging device stalls registrations for up to 3s each time. The PR bounds a previously unbounded stall; moving MAC resolution out of the lock is a separate refactor, and it is not a regression.
- **Minor (GPT):** docstring of `_on_mac_lookup_done` (`util.py:2344`) describes internals, e.g. "Forget a finished MAC lookup."
- **Minor (Sage):** several hanging addresses can each hold a thread of the shared executor; a small semaphore would queue them. Unlikely in practice.
- **Open question for a maintainer:** the author says unit tests only, not tried on real devices. This is a helper, not player-provider code, so I did not ask for hardware testing. Please decide.
- **Unresolved conversations:** Copilot's earlier `[CRITICAL]` threads (on `util.py`, answered by the author; and on `discovery/controller.py` from an older head, no longer in the diff) may still be unresolved, and the critical-gate comment was posted at 00:49Z. `mergeable_state` is `blocked`. A maintainer may need to resolve them.

```
Optional (minor): shorten the docstring of `_on_mac_lookup_done` to """Forget a finished MAC lookup."""
```
</details>

<details><summary>[frontend#3074](https://github.com/music-assistant/frontend/pull/3074) Add bookmarks for audiobooks and podcast episodes: not ready yet, waiting for author (L, review posted)</summary>

Review posted: [link](https://github.com/music-assistant/frontend/pull/3074#pullrequestreview-5745572881). Merges cleanly onto main (behind). Server side (schema 102, `music/bookmarks`, `start_position`) is on server dev.

- **Posted problems:** MIN_SERVER_SCHEMA_VERSION 96 (`index.ts:114`); new Vuetify in `Chapters.vue`; no success toasts / unhandled errors; no `LIBRARY_WRITE` check in `isEditable`; `PlayerFullscreen.vue` +210 lines (composable/sub-component); `helpers/bookmarks.ts` stateful and untested; scoped CSS and inline width instead of Tailwind; no screenshots.
- **Not posted (minor):** `PlayerTimeline.vue:429` boundary filter differs from `groupBookmarksByChapter` (use `x.start < start + duration`); hard-coded "Music Assistant" string in three places; template expressions to computeds; copy-uri built by hand three times; decorative icons without `aria-hidden`; narrating comments; test gaps (setBookmark failure, BOOKMARKS_UPDATED refetch).
- **GPT critical, rejected as critical:** previous item's bookmarks stay visible while the next item's fetch loads (`PlayerFullscreen.vue:1386`); real but brief, kept as minor. Unproven: add-bookmark offered for unsubscribed podcast episodes (server only stores for library copies); `BOOKMARKS_UPDATED` object_id format assumed from server code (matches `bookmarks.py:172-175`); `curQueueItem` undefined for an inactive queue.
- GPT ok, Sage ok. Hardware: not needed.
</details>

## Reviewed earlier (23:44 UTC)

<details><summary>[server#7338](https://github.com/music-assistant/server/pull/7338) Update metadata now replaces outdated details: almost ready, needs maintainer attention (L, responder review posted on this head)</summary>

A forced update replaces stored single-value fields with the first source that has a value; the automatic refresh still only fills gaps; with a failed or unloaded music source it falls back to fill-only; force_refresh is now passed to the music sources. Clean merge, 2 commits behind dev, CI green, no schema change. **Blast radius:** replacement happens only when `force_refresh and not source_failed` (`enrichment.py` `_replaces_stored_values`), so every non-forced caller keeps fill-only; callers of `update_metadata(force_refresh=True)` are single-item user actions. Not proven: bulk use by external API clients. The two rewritten bio tests run with `force_refresh=True` and match the stated rule, so they hide no regression.
**Human reviews:** OzGav (author, Team) declined Copilot's loaded-filesystem-offline point; Copilot's three earlier criticals and the stale-cache critical are fixed for music sources. No open Team point.
**Team only:**
- **[PROBLEM, confirmed, not posted]** The forced update does not bypass the persistent caches of TheAudioDB (`providers/theaudiodb/__init__.py:420`) and Wikipedia (`providers/wikipedia/__init__.py:121,153`): `use_cache` sets `allow_bypass = not persistent` (`controllers/cache/helpers.py:85-86`), so `handle_refresh` does nothing for them. The claim "looks past the cache for the metadata providers" then holds only for non-persistent caches, and bio, style, mood and label from these two sources can be up to 90 days old. The new test mocks `handle_refresh`, so it cannot see this. The responder already posted on this head, so I did not add a second review. Ready-to-post:
```
[PROBLEM] A forced update does not reach the persistent caches of TheAudioDB and Wikipedia: `use_cache(..., persistent=True)` defaults `allow_bypass` to False, so `handle_refresh(force_refresh)` skips them and values up to 90 days old still replace the stored ones. Either pass `allow_bypass=True` on those cached calls or narrow the claim and comments.
```
- GPT critical 1 (ProviderUnavailableError escaping the music-source lookups): rejected, unchanged behaviour and the error aborts the update without writing. GPT critical 2 (local metadata providers overwrite when a source is unreachable): rejected, that local-provider override existed before and is documented. Sage problem (loaded provider with offline storage): rejected, already raised by Copilot and declined by the maintainer author. GPT/Sage minors (long docstrings on `_apply_fresh_values`, `_replaces_stored_values`, `_music_source_unreachable`): minor, not posted. Claude minors: re-fetching the first streaming item after `refresh_item` just fetched it (`enrichment.py:169-173`), and the comment at `:139` is now inaccurate.
- Suggested fix: pass `allow_bypass=True` on the three TheAudioDB/Wikipedia cached calls, or document the limit.
</details>

<details><summary>[server#7336] verdict redone: almost ready, needs maintainer attention (XL, same head)</summary>

OzGav (Team) replied at 23:17Z that core has not offered explicit filtering because not all providers set the flag; the team will revisit it as part of this PR. That keeps the provider-vs-core question open for maintainers; jdaberkow's changes-requested stays open; the author offered to move it to core. The posted problems still wait on the author.
</details>

## Reviewed this run (20:44 UTC)

<details><summary>[server#7081 Party: add configurable number of votes required to skip a song](https://github.com/music-assistant/server/pull/7081) · almost ready · needs maintainer attention (M, one unposted critical)</summary>

Adds `skip_votes_required` (1 to 50, default 1) to the Party plugin. Votes are kept per guest on the playing queue item (`party_skip_voters`, `party_skip_votes`) and the song skips at the threshold. Follows Marvin's 2026-10-28 design: voter id resolved first, keys popped before `await next()`, no lock. 10 new tests, no existing test changed. Out of draft at 20:20Z; head b4d7be7 unchanged since the 12:50Z review. Author martinbuergi (first-time contributor). Merges cleanly, 2 behind dev, CI green.

**Human reviews:** MarvinSchenkel's points are all addressed (queue_item_id, redesign, "leave the lock out"; his 11-02 comment says it is what he had in mind). The three Copilot findings are closed by his decision. Waiting on the author (token id fix), then Marvin's sign-off, merged together with frontend#3014. **Posted:** [review at 12:50Z](https://github.com/music-assistant/server/pull/7081) (head b4d7be7).

**Spec:** no backlog item linked; Marvin's 2026-10-28 comment is met in every point.

**Review per model:**
- Claude: 1 critical (not yet posted, confirmed from code), 4 minors.
  - **critical**, `music_assistant/providers/party/__init__.py:1114` (`_get_voter_id`, stored at line 974): `token:{token_id}` is stored in `extra_attributes`, which every client with `QUEUES_READ` receives, and party guests hold that scope. All guests share one user, and `auth/token/revoke` (`controllers/webserver/auth.py:747-767`) only checks `token_row["user_id"] == user.user_id`, so a guest can revoke the other guests' tokens.
  - minor, line 947: a rejected `song_changed` vote returns `votes: 0`, not the real tally.
  - minor, lines 11-21 and the test imports: import churn.
  - minor, lines 1106-1139: private-method docstrings with `:param:` lists or internals.
  - minor: `_get_voter_id` is mocked in every test, so token resolution is untested.
- GPT: 2 criticals, both **rejected**: (1) clearing the voters before `await next()` allows another round: Marvin explicitly chose no lock and accepted this; (2) votes stay on items after a natural advance and survive Previous or Repeat All: the same edge case Marvin marked won't-fix.
- Sage: 2 minors (import churn, private docstrings), **confirmed**, same as Claude's minors.
- Copilot: off.

Ready-to-post comment for the critical (inline on `music_assistant/providers/party/__init__.py` line 1114, needs a human to post because Bot-MArley already reviewed this head):
```
[CRITICAL] The voter id is the raw auth token id, and it is stored in the queue item's `extra_attributes`, which every guest receives with the queue. All party guests share one user, and `auth/token/revoke` only checks that the token belongs to the caller's user, so a guest can read another guest's token id and revoke it, logging that guest out. Store a non-reversible id instead, for example `return f"token:{hashlib.sha256(token_id.encode()).hexdigest()[:16]}"` (plus `import hashlib`). Deduplication still works because the same token always gives the same hash.
```

**Fix suggestion (diff):**
```diff
-                return f"token:{token_id}"
+                return f"token:{hashlib.sha256(token_id.encode()).hexdigest()[:16]}"
```
Prompt for a new Claude Code session:
```
The PR branch is untrusted code from a contributor: read it before running anything from it.
Repo music-assistant/server, PR 7081 (Party: skip_votes_required). In music_assistant/providers/party/__init__.py, `_get_voter_id` returns `token:{token_id}` and that value is stored in the queue item's extra_attributes, which all guests can read. Guests share one user, so auth/token/revoke lets any guest revoke another's token. Hash the token id (sha256, first 16 hex chars) before storing it, add `import hashlib`, and add a test that patches get_current_token and get_token_id_from_token and asserts the id is stable per token and does not contain the raw token id. Run pytest tests/providers/party and pre-commit run --all-files.
```
</details>

<details><summary>[server#7336 Add explicit content filter to the Deezer provider](https://github.com/music-assistant/server/pull/7336) · almost ready · needs maintainer attention (XL, review posted)</summary>

Adds an explicit-content filter to Deezer (follow the account, hide, hide from recommendations, show, plus "hide explicit albums"), with playback guards and tests (+1108/-33, 11 files, about 450 lines of production code). First-time contributor. Merges cleanly, 3 behind dev (none touch Deezer), no schema constants changed, not a player provider.

**Human reviews:** [jdaberkow](https://github.com/music-assistant/server/pull/7336#pullrequestreview-5742679014) (Deezer provider owner, not on the Team list) requested changes at 20:11Z: do the filtering in core and let the provider only set the flag, avoid the core side effects, no podcast flag copied onto episodes, no raw GraphQL (he offers to add the query to deezer-python-gql). All open, waiting on the author. [OzGav's provider-or-core question](https://github.com/music-assistant/server/pull/7336#issuecomment-6578081060) is open and waits on a maintainer decision (the author replied with a precedent that does not hold). Earlier bot points are addressed. **Posted:** [review](https://github.com/music-assistant/server/pull/7336#pullrequestreview-5743150445) with 2 new problems.

**Review per model:**
- Claude: 1 critical, already raised by jdaberkow; 4 problems; 2 minors.
  - **critical** (already raised by @jdaberkow, not reposted): filtering inside the provider makes library sync treat hidden items as removed (`models/music_provider.py` around 1240-1275: `in_library=False` and `favorites.clear_likes`), so hiding wipes likes; the stream guard's `MediaNotFoundError` marks the mapping unavailable (`controllers/streams/audio.py:4482`).
  - problem (already raised by jdaberkow and Sage): `_drop_results_cached_under_other_filter` clears core caches for all providers.
  - problem (already raised by jdaberkow): raw GraphQL query in `explicit_filter.py`; podcast flag copied onto episodes (`media.py:759`, `parsers.py:490`).
  - problem: default `account` mode silently starts filtering for existing installs on restricted accounts (maintainer call).
  - minor: private docstrings with `:param:` lists (`provider.py:528-584`); `is_explicit(item: Any)` could take `object`.
- GPT: 2 criticals, 1 minor. Fail-open to `SHOW` on a failed read (`provider.py:494`): **confirmed**, kept as **problem** (posted; a warning is logged and Hide overrides it, so not critical). GW audiobooks without an explicit flag (`parsers.py:675`): **confirmed** as a **problem** (posted; whether the GW data carries the flag is not shown). Docstrings: confirmed minor.
- Sage: 2 problems, 1 minor. Core cache reach: confirmed, already raised. Fail-open: confirmed, same as GPT. Too many options: **rejected**, a maintainer-level design call rather than a defect.
- Copilot: off.
</details>

<details><summary>[frontend#3079 Show the dashboard on the current device from its cast button](https://github.com/music-assistant/frontend/pull/3079) · almost ready · needs maintainer attention (L, nothing posted)</summary>

Adds a "This device" entry to the TV button menu that opens the now playing dashboard in the current browser, hiding the app chrome with a labelled close button, Escape (through `useEscapeBack`) and click to leave. Head 052b92d moves the close button's position to Tailwind utilities and clears a stale `showFullscreenPlayer` flag after browser Forward, so my earlier problem and Copilot's last point are fixed. The title was changed. Merges cleanly onto main, CI green, `this_device` and `close` exist in `en.json`.

**Human reviews:** OzGav's [open point](https://github.com/music-assistant/frontend/pull/3079#issuecomment-6566646315) (is overriding the cast button right?) was answered by the author at [20:22Z](https://github.com/music-assistant/frontend/pull/3079#issuecomment-6587578803) and now waits on OzGav. Maintainer call.

**Review per model:** Claude: no critical or problem. GPT: ok, no findings. Sage: 2 minors, **confirmed**: long comments in `DashboardNowPlayingView.vue` (about line 113) that restate the code, and the button's label and tooltip still say "Cast dashboard to a device" for users who only get "This device" (`ShowDashboardButton.vue:9`). Copilot: off.

Ready-to-post comments (minor, not posted):
```
Nit: the comment blocks added in this view (the `onDevice` preamble, `leftExplicitly`, the `useEscapeBack` note and the Forward note) are long; one short line each stating the reason would be enough.
```
```
Nit: for roles that can't cast, this button now only offers "This device", but its aria-label and title still say "Cast dashboard to a device". A more general label would fit both cases.
```
</details>

## Reviewed earlier (19:45 UTC)

<details><summary>[server#7344](https://github.com/music-assistant/server/pull/7344) Support bookmarks in the Audiobookshelf provider: ready to merge, needs maintainer attention (S, review posted)</summary>

Adds `AUDIOBOOK_BOOKMARKS(_EDIT)` to the Audiobookshelf provider with three pass-through overrides (`get_bookmarks` reads `/api/me`, `set_bookmark`, `remove_bookmark`) to aioaudiobookshelf 0.2.2; podcast episode bookmarks stay in Music Assistant. Stacked on server#7292 (base branch `audiobook_bookmarks`, the diff against dev is the whole of #7292), so merge it after that one. CI green (5 cancelled runs are superseded), no schema or stored-data change, no hardware test needed (not a player provider), no human reviews. Not auto-approvable: `manifest.json` requirement changed.

**Human reviews:** none. **Posted:** [review](https://github.com/music-assistant/server/pull/7344#pullrequestreview-5742432979) (looks good).

Team only: Claude: 3 minors. GPT: none. Sage: 1 minor (only `get_bookmarks` is tested), confirmed minor.
- `__init__.py:840` comment hard to parse. Ready to post:
  ```
  Nit: the comment reads oddly. Maybe "/api/me carries the bookmarks on every ABS version, a per-item bookmarks endpoint does not", or drop it.
  ```
- `tests/providers/audiobookshelf/test_bookmarks.py`: `set_bookmark` and `remove_bookmark` untested.
  ```
  Optional: two small tests would pin the argument mapping (start to time, name to title) for set_bookmark and remove_bookmark.
  ```
- `__init__.py:858` question: ABS rejects an empty title with HTTP 400, while the DB-backed path in #7292 accepts an empty name. Better handled in the controller than here.
</details>

<details><summary>[frontend#3089](https://github.com/music-assistant/frontend/pull/3089) Add a combobox component and use it in the link alias dialog: almost ready, waiting for author (L, spec 4/6, review posted)</summary>

Adds `src/components/ui/combobox/` (reka-ui Combobox wrappers) and swaps the Vuetify autocomplete in `LinkAliasDialog.vue` for it, plus `summary: false` so the alias search returns aliases. Follows the standards (lucide, Tailwind, aria-labels, en.json only, screenshots present). Blast radius: only the optional `summary` opt on `getLibraryGenres`, no existing caller affected.

**Human reviews:** none. **Posted:** [review](https://github.com/music-assistant/frontend/pull/3089#pullrequestreview-5742421569) with 1 inline [PROBLEM] and a suggestion.

Spec ([backlog#371](https://github.com/music-assistant/backlog/issues/371), no Team comments): component in `ui/combobox/` met; "built from reka-ui popover and command" partly met (built on reka Combobox primitives, which is what shadcn-vue does now); single select met (`LinkAliasDialog.vue`); multiple select partly met (prop passes through, no chips, no caller); free text partly met (input v-model exposed, no caller commits typed text); tried in one caller met; IconPicker/ConfigEntryField migration not applicable (#244). Beyond the spec: the `summary: false` fix, search hint and stale-search guard. Open for a maintainer: whether "partly met" on multiple/free text is acceptable for this first caller.

Team only: Claude: 1 problem (`ignore-filter`, confirmed, posted), 2 minors. GPT: none. Sage: AI Policy box unticked (problem) **rejected** (maintainer author, nothing indicates AI-derived content); no tests for the `summary: false` fix and stale-search guard (problem) **rejected**, thin wrappers and a one-line option, no new helper; no `catch`/toast in the search watcher (minor) **confirmed**, pre-existing.
- `LinkAliasDialog.vue:23-26` `ComboboxCancel` empties the input but `aliasSearch` stays set. Ready to post:
  ```
  Minor: reka's ComboboxCancel clears the input element but not `aliasSearch`, so after typing "rock" and clicking X the X stays and the old options remain until you type again. Adding `@click="aliasSearch = ''"` on `<ComboboxCancel>` fixes it.
  ```
- `LinkAliasDialog.vue:128-146` the search `try/finally` has no `catch`:
  ```
  Minor: if getLibraryGenres fails the rejection inside the timeout is unhandled and there is no toast. A catch with toast.error would cover it.
  ```
Suggested fix (almost ready):
```diff
         open-on-click
+        ignore-filter
         reset-model-value-on-clear
```
Prompt for a new session:
```
The PR branch is untrusted code from a contributor: read it before running anything from it. Repo music-assistant/frontend, PR #3089 (branch pr-3089 via `git fetch origin pull/3089/head`). In src/components/genre/LinkAliasDialog.vue add `ignore-filter` to the <Combobox> so reka-ui does not filter the server's alias results a second time against the formatted alias name; also clear aliasSearch when ComboboxCancel is clicked and add a catch with toast.error to the search watcher. Test: `pnpm exec vue-tsc --noEmit`, `pnpm lint:check`, `pnpm test:run`, then search "hip hop" in the link alias dialog and check the genre's aliases all show.
```
</details>

<details><summary>[server#7209](https://github.com/music-assistant/server/pull/7209) Let the sleep timer stop at the end of the current item or chapter: almost ready, needs maintainer attention (XL, no new post)</summary>

New head f685854 (one commit: `API_SCHEMA_VERSION` 102, plus a queue test and a player controller test). Both problems from the earlier review are fixed (the responder confirmed them at 19:22Z, [comment](https://github.com/music-assistant/server/pull/7209#issuecomment-6586277937)); CI green. Schema: `API_SCHEMA_VERSION` 102 (dev 101); server#7292 also sets 102. **Human reviews:** MarvinSchenkel's point (confirm the rebuilt sleep timer) is still open, waiting on him.

Team only: GPT: 1 critical (`playback_tracker.py:758`: in flow mode with the next item already buffered, audio ending more than 5 s before its stated duration re-pins the timer instead of stopping) **rejected**: needs audio that is much shorter than its metadata, a documented limitation, same family as the earlier rejected duration-edge findings. Sage: 2 problems (stop only fires on a position report; models pin) **rejected/not posted**: the models pin is resolved earlier and the report-driven stop is deliberate; 1 minor (heuristics) stands.
</details>

<details><summary>[aiosonos#196](https://github.com/music-assistant/aiosonos/pull/196) ruff 0.17.3 and [#197](https://github.com/music-assistant/aiosonos/pull/197) mypy 2.4.1: auto-approved and merged</summary>

Patch bumps of dev tools in `pyproject.toml` only, release notes show no breaking changes, all checks green, GPT and Sage ok with no findings. Approved by Bot-MArley and merged with squash at 19:47Z.
</details>

<details><summary>[aiosonos#198](https://github.com/music-assistant/aiosonos/pull/198) Bump pytest from 9.1.1 to 9.2.0: needs a maintainer decision (S, not auto-approved; 20:44Z: Dependabot rebased to head 185c3c0, GPT and Sage ok again with no findings, CI green on Python 3.11 to 3.14)</summary>

Minor bump of a dev tool, `pyproject.toml` only, all checks green, GPT and Sage ok with no findings. Not auto-approved because the 9.2.0 release notes list backward incompatible changes (e.g. `Metafunc.parametrize` `indirect`/`ids`/`scope` are now keyword-only, `-c` usage errors). Nothing to fix if aiosonos' tests don't pass them positionally (not checked by running). Maintainer: merge if the CI-green result is enough.
</details>

## Reviewed earlier (18:44 UTC)

<details><summary>[server#7292](https://github.com/music-assistant/server/pull/7292) Add bookmarks for audiobooks and podcast episodes: almost ready, needs maintainer attention (XL, no post)</summary>

Per-user bookmarks (provider-side when editable, else a new `bookmarks` table), three API commands, `BOOKMARKS_UPDATED`, and `play_media` `start_position`. The new head 9f8ba6a (fmunkes) folds `start_from_beginning` into `start_position`, applies the position when a whole podcast was played, and raises on no-effect input; the frontend counterpart is frontend#3074. `API_SCHEMA_VERSION` 102, new table is created by `CREATE TABLE IF NOT EXISTS`, no migration needed. CI green, merges cleanly.
**Human reviews:** MarvinSchenkel's requests ([comment](https://github.com/music-assistant/server/pull/7292#issuecomment-6577063233)) were answered by fmunkes ([reply](https://github.com/music-assistant/server/pull/7292#issuecomment-6584778172)); Marvin has not accepted yet, so **open, waiting on the maintainer**. His question about the unused provider bookmark methods is unanswered (waits on the author). OzGav's schema point is addressed.
**Feedback:** none posted (no confirmed critical or problem).
**Team only:** GPT critical (`bookmarks.py:98`, domain lookup could pick a hidden account) **rejected**: needs several accounts of one service with only a hidden one first, and the lookup deliberately prefers an available instance. Sage problem (folder `start_from_beginning` removed with its test) **rejected**: Marvin asked for exactly this refusal, the test deletion follows it; the `play_media` docstring still says the flag is honoured for folders, kept minor. Minors: orphan cleanup SQL (`database.py:168`) has no test of what it keeps or deletes; `_write_target_mappings` is private but called from `bookmarks.py:269`; parameter order differs between `bookmarks` and `set_bookmark`/`remove_bookmark`; private docstrings too long (`bookmarks.py:250`, `controller.py:196`); weak assertion at `test_podcast_latest_episode.py:135`; stale test name `test_favorite_update_reaches_its_own_user_only`.
```
Minor: the nightly orphan cleanup in `database.py` has no test that stores bookmarks on library copies plus one orphan of each type, runs `_cleanup_database()` and checks that only the orphans go.
```
</details>

<details><summary>[server#7209](https://github.com/music-assistant/server/pull/7209) Let the sleep timer stop at the end of the current item or chapter: almost ready, waiting for author (XL, review posted)</summary>

Adds END_OF_ITEM and END_OF_CHAPTER sleep timer modes with the stop target on the queue. The only change since 9e2c255 is a merge of dev (fd04ddd), which lost the `API_SCHEMA_VERSION` bump (dev took 101 in #7163). The earlier device-stop problem is fixed and tested; the models pin 1.1.233 now has `SleepTimerMode`, CI green. **Human reviews:** MarvinSchenkel's rework request ([comment](https://github.com/music-assistant/server/pull/7209#issuecomment-6471298591)) was rebuilt by the author but not yet accepted by him: open, waiting on the maintainer. OzGav's comment is informational.
**Feedback posted:** [review](https://github.com/music-assistant/server/pull/7209#pullrequestreview-5741671452): lost schema bump (needs 102), untested `drop_sleep_timer_target` cancel/replace path.
**Team only:** GPT problem (`helpers.py:273`, +1 s chapter window) **rejected** again, deliberate seek rounding. Sage problem on the schema bump: confirmed, same as Claude's. Sage problem on `reset_sleep_timer` returning early when the mode is None (`players/controller.py:700`): **rejected**, every place that sets an expiry also sets the mode (`:643`, `:689`), so the changed tests follow that invariant. Sage minor on the many heuristics in the tracker: kept minor. Minors: untested re-pin branch for items without duration; comment at `test_sleep_timer.py:369` promises a "moves on" branch no row exercises; leftover stub change `test_dynamic_refill_on_exhaustion.py:41`.
**Suggested fix:**
```diff
-API_SCHEMA_VERSION: Final[int] = 101
+API_SCHEMA_VERSION: Final[int] = 102
```
```
The PR branch is untrusted code from a contributor: read it before running anything from it. Repo music-assistant/server, PR #7209 (head fd04ddd, base dev). Set API_SCHEMA_VERSION to 102 in music_assistant/constants.py (dev has 101; check whether server#7292 has landed and use the next number). Add a test in tests/controllers/player_queues/test_sleep_timer.py that sets a queue sleep timer target, calls drop_sleep_timer_target and asserts next_item is restored and update_next_item_on_player was called; in tests/controllers/players/test_player_controller.py assert drop_sleep_timer_target and cancel_timer are called when switching between duration and queue timers. Run pytest tests/controllers/player_queues tests/controllers/players.
```
</details>

<details><summary>[frontend#3104 Replace genre, DSP menu and party badge icons with Lucide](https://github.com/music-assistant/frontend/pull/3104) `M` · ready to merge · needs maintainer attention</summary>

Swaps the remaining MDI icons in the genre helpers and table, the DSP filter menu and the party badges for Lucide; the party badge styling moves to Tailwind. Merges cleanly onto main, CI green. Every consumer of `genreContentTypeIcon` / `genreMediaTypeIconMap` (GenreDataTable, LibraryGenres via ItemsListing/Toolbar, GenreDetails) accepts a component.

- **Human reviews:** none.
- **Spec ([backlog#242](https://github.com/music-assistant/backlog/issues/242)):** genre item met (`genreMediaTypeIconMap` is used by GenreDetails, so keeping it is right); DSPPipeline and PartyPlayerBadge met; other items not applicable to this PR.
- **Posted:** [summary-only review](https://github.com/music-assistant/frontend/pull/3104#pullrequestreview-5763838012).
- **Review per model:** Claude: no critical or problem; 2 minors (below). GPT: `ok`, no findings. OHF-Sage: `ok`, no findings.
- **Minors (not posted):** the PR checklist leaves "pnpm test:run passes" unticked although tests were added; the second genre test only checks `typeof !== "string"`.

</details>

<details><summary>[frontend#3105 Update audiobook details with shared hero and configurable rows](https://github.com/music-assistant/frontend/pull/3105) `L` · ready to merge · needs maintainer attention</summary>

**Update 08:45Z, new head 43670b8** (1 commit: `getAudiobook` forwards the existing `CommandOptions` and the background progress refresh passes `suppressGlobalError`, so only the guarded catch toasts; answers Copilot's thread, which Copilot now marks resolved and recommends approval). Claude: read the incremental diff; `CommandOptions` is already exported from `src/plugins/api` and used by `updateUser`, default `getAudiobook` calls keep global error reporting; new tests cover default vs suppressed errors and no toast after navigation, disposal or a newer playlog event, no existing test weakened. CI green, merges cleanly onto main. GPT `ok`, no findings. OHF-Sage `ok`, same 1 problem as before (complexity of the progress logic): **rejected** again for the same reason, kept as a minor note. [Review](https://github.com/music-assistant/frontend/pull/3105#pullrequestreview-5765694303) posted on this head (summary only). Human reviews: only the author; no open points.

**Update 07:48Z, new head 45d5667** (2 commits since the earlier reviews; author fixed two Copilot threads: metadata updates now refetch the user's progress, and provider-route playlog events are accepted). Claude: read the incremental diff and the rest of the PR; no critical or problem. CI green, merges cleanly. GPT `ok`, no findings. OHF-Sage `ok`, 1 problem: **rejected**, it calls the extra `getAudiobook` per `MEDIA_ITEM_UPDATED` and the revision counters too complex and says per-user progress belongs on the server; the refetch answers a concrete Copilot finding and is rare, and the server claim can't be proven from here. Kept as a **minor** KISS note. The existing test in `tests/views/AudiobookDetails.test.ts` gained a mock of the refetch (not weakened: it still checks that the event's null progress is ignored). Copilot's new [thread](https://github.com/music-assistant/frontend/pull/3105#discussion_r4464957192): a failed refresh toasts twice (global toast plus the catch); valid and minor, already raised, so not posted (an unresolved conversation, which blocks the merge until resolved). Posted: [summary-only review](https://github.com/music-assistant/frontend/pull/3105#pullrequestreview-5765012086).

New head 2caccd8 (author moved the playlog logic into `useAudiobookDetails` with tests). Claude: no findings, merged tree read, `useDetailItemUpdates` `onUpdate` exists, CI green. GPT ok, no findings. OHF-Sage ok, 1 minor (move `useAudiobookDetails.test.ts` into `tests/composables/`, [precedent](https://github.com/music-assistant/frontend/pull/2548#discussion_r3799805945)); not posted. The responder's [review](https://github.com/music-assistant/frontend/pull/3105#pullrequestreview-5764055105) on this head counts as the post. The shared playlog handling with the podcast page was deferred by the author; fine as a follow-up.

Moves the audiobook page onto `AudiobookHero` (`DetailHero`) and the row registry with `RowsEditor`, and adds live listening progress. CI green, merges cleanly.

- **Human reviews:** none.
- **Spec ([backlog#326](https://github.com/music-assistant/backlog/issues/326)):** hero (cover, authors/narrators, duration, progress, favorite, providers, genres) met; rows (description, chapters, provider details) met; `InfoHeader` removed from the page, met. Nothing beyond the spec except the live progress sync.
- **Posted:** [review](https://github.com/music-assistant/frontend/pull/3105#pullrequestreview-5763838361) with 1 inline [PROBLEM] on `AudiobookDetails.vue:104`.
- **Review per model:** Claude: 1 problem (playlog/`playState` logic belongs in a composable; near-duplicate of `PodcastEpisodeDetails.vue`), 1 minor. GPT: 1 critical on `AudiobookDetails.vue:114` (route uri vs canonical uri): rejected, an event only matches by `routeUri` before the response arrives and the item's own uri is the same for the route, so there is no plausible failure. OHF-Sage: problem 1 (composable extraction): confirmed, posted; problem 2 (scope, progress sync should be its own PR): rejected, progress display is in the spec.
- **Minor (not posted):** a shared composable could serve both this page and `PodcastEpisodeDetails.vue`.

</details>

<details><summary>[client#340 Update music-assistant-models to 1.1.234](https://github.com/music-assistant/client/pull/340) `S` · ready to merge · auto approved and merged</summary>

Bot bump by `musicassistant-bot[bot]`: one line in `pyproject.toml` (`music_assistant_models==1.1.233` to `1.1.234`). The 1.1.234 release only contains dev-dependency bumps (ruff, mypy, pytest). Lint (3.13, 3.14) and workflow-pins green. Approved by Bot-MArley on 246677d, then merged directly (squash) at 03:50Z.

- **Human reviews:** none.
- **Review per model:** Claude: no findings. GPT: `ok`, no findings. OHF-Sage: `ok`, no findings.

</details>

<details><summary>[server#7341](https://github.com/music-assistant/server/pull/7341) and [server#7340](https://github.com/music-assistant/server/pull/7340) Dependabot action bumps: auto approved (S)</summary>

CodSpeedHQ/action 5.6.0 to 5.6.1 and astral-sh/setup-uv 10.3.2 to 10.3.3: one pinned commit SHA each, patch bumps, release notes show no breaking changes, GPT and Sage ok with no findings, lint and test green. Approved by Bot-MArley on the current head and added to the merge queue (status `enqueued`).
</details>

## Reviewed this run (09:45 UTC)

<details><summary>[server#7332](https://github.com/music-assistant/server/pull/7332) Filter an artist's discography by release type: ready to merge, needs maintainer review (M, review posted)</summary>

Adds an optional `album_types` filter to `discography` and `discography_count`, based on the MusicBrainz release-group type. Without a search the count uses release groups only, which fixes Copilot's performance point (tested). Merges cleanly, 1 behind dev, CI green, no schema change, no hardware needed. GPT ok (no findings), Sage ok (1 minor, same as Claude's).

**Human reviews:** none; Copilot's one point was fixed by OzGav.

**Minor (not posted):** `artists.py:680` rewords an existing comment without changing its meaning.
```
Small nit: the existing comment above the search branch in `discography_count` was reworded without its meaning changing. Could you keep the original wording ("the search runs over the assembled listing; without one only the release groups count") to keep the diff minimal?
```
</details>

<details><summary>[frontend#3084](https://github.com/music-assistant/frontend/pull/3084) Show the item type icon when there is no artwork: ready to merge, needs maintainer review (L, review posted)</summary>

Replaces ui-avatars initials and the coloured folder SVG with the media type's navigation-menu icon through `src/helpers/media_type_icon.ts` (with tests). Nothing still uses the removed exports, standards followed, before/after screenshots present. Merges cleanly, 0 behind, CI green. GPT ok, Sage ok (1 minor: icon map duplicates the menu icons, rejected as drift risk only; the map matches the menu today).

**Human reviews:** none; Copilot's two points fixed by OzGav.

**Minor (not posted):** `ShowCard.vue:24` the comment above `<Sparkles>` repeats the element.
```
Small nit: this comment just repeats what the `<Sparkles>` element below already shows, so it can be dropped.
```
</details>

<details><summary>[server#7293](https://github.com/music-assistant/server/pull/7293) Sync YouTube Music podcast progress: almost ready, needs maintainer attention (L)</summary>

Head d1dce04: media type, pause/resume reporting and first-report throttle criticals are all fixed; the last commits add nothing new. CI green, merges cleanly, 3 behind, no schema change, no hardware needed. The private `_send_request("player")` call stays; Marvin suggested it himself (r4440116145).

**Human reviews:** MarvinSchenkel CHANGES_REQUESTED on fa9fdb6; his two points (startSeconds, start in `on_stream_started`) are implemented and wait for his re-check on a live YouTube account, which the author can't do. Addressed: 2.

**Second opinions:** GPT ok, no findings. Sage ok, 1 problem (a seek or crossfade intro opens a new stream and re-announces a YouTube playback): **rejected**, it is core's `on_stream_started` contract and the design Marvin asked for; no harm shown. Unproven, a maintainer may want to decide.

**Not posted:** the summary review was refused as a repeat (COMMENTED reviews from the responder already exist on this head). OzGav asked for a review at 09:43Z.
</details>

<details><summary>[server#7314](https://github.com/music-assistant/server/pull/7314) Match tracks to MusicBrainz when MusicBrainz links the album: almost ready, waits for Marvin (M)</summary>

Head e5520f5 (unchanged): no findings, CI green, 16 behind dev, no schema change. Marvin's two requests (drop `log_once`, inline the URL) are implemented; the responder confirmed it at 09:20Z. His CHANGES_REQUESTED on c65b1ee is still open until he re-approves. GPT ok, Sage ok (1 minor, same as below).

**Minor (not posted):** `albums.py:705` the new `link_album_tracks` docstring sentence explains internal matching rules.
```
Small optional nit: the new sentence in the `link_album_tracks` docstring spells out the internal matching rules (disc numbering, lengths, release links). A caller only needs to know that tracks of a linked or length-matching service album take the release's recordings in order. The detail fits better in the inline comment that already sits above the check in `_recordings_in_order`.
```
</details>

<details><summary>[client#331](https://github.com/music-assistant/client/pull/331) chore(main): release 1.7.1: ready to merge (S, automated release)</summary>

CHANGELOG.md only (+7); the 1.7.1 entry matches the only `fix:` on main since 1.7.0 (#330). New head 4ee4f21 is a rebase. CI green, merges cleanly, 1 behind main. GPT ok, Sage ok, no findings. Release PRs are never auto-approved.
</details>

## Reviewed earlier (08:45 UTC)

<details><summary>[server#7293 Sync YouTube Music podcast progress](https://github.com/music-assistant/server/pull/7293) `L` · not ready yet · waiting for author</summary>

Reviewed head 7863057 (the head is now 031a286, see below). Posted [review](https://github.com/music-assistant/server/pull/7293#pullrequestreview-5734056157) with three [CRITICAL]s and one [PROBLEM]: `get_stream_details` never sets `media_type`, so `on_stream_started` skips every episode (ytmusic/__init__.py:785); a pause drops the playback and a native unpause never restarts it (:818); `reported_at=0.0` vs `time.monotonic()` throttles the first report and fails 3 ytmusic tests (:820); private `ytm._send_request` use (helpers.py:222). Minor: duplicated signatureTimestamp logic and two `player` calls per start, double announce on stop during announcement (already raised by Copilot). Merge is clean, no schema change, usage policy fine.

**Human reviews:** MarvinSchenkel CHANGES_REQUESTED (on fa9fdb6) is open: the startSeconds and on_stream_started changes are implemented but he has not re-reviewed.

**Models:** Claude: 2 critical + 1 problem (the same set above as 1-3) and the private API problem; GPT: media_type critical (confirmed, verified in code), pause/unpause critical (confirmed); OHF-Sage: private API problem (confirmed), seek/crossfade announce (minor, not posted).

**Open question for a maintainer:** another bot review appeared on head 031a286 shortly after; that head was not reviewed this run.
</details>

<details><summary>[server#7314](https://github.com/music-assistant/server/pull/7314) `M` · almost ready · needs maintainer attention</summary>

Head e5520f5, clean merge, CI green, no schema change. No critical or problem findings (GPT: none; Sage: 1 minor, docstring spells out internals). Marvin's change request (drop log_once) is implemented; he has not re-approved, so it stays almost ready. Minor: `_linked_albums` duplicates `provider_mappings_from_urls`; PR body still says "once per release and service" and has an unfilled related-issue placeholder. No new post (existing review stands).
</details>

<details><summary>[server#7313](https://github.com/music-assistant/server/pull/7313) `M` · ready to merge · needs maintainer attention</summary>

Head b711477, clean merge, CI green (one earlier Verify failure superseded). No problems; Bot-MArley's review on this head already says so. Minor: `handle_refresh(False)` now wraps every metadata provider call (the `nullcontext()` pattern in playlists.py:287 is safer); `force_refresh` is tested twice. Note: "Refresh item" overwrites stored lyrics before enrichment runs, so the "keep stored lyrics" claim only fully holds for `update_metadata(force_refresh=True)` (pre-existing).
</details>

<details><summary>[client#337 bump pytest 9.1.1 to 9.2.0](https://github.com/music-assistant/client/pull/337) `S` · ready to merge · needs maintainer attention</summary>

Only `pyproject.toml` changed, CI green, GPT and Sage ok with no findings. Not auto-approved: the release notes list backward incompatible changes (`-c` with a missing path is now an error; `indirect`, `ids` and `scope` of `parametrize` are keyword-only). A maintainer should confirm the tests do not rely on these, then merge.
</details>

client#335, #336 and #338 (mypy 2.4.1, pytest-asyncio 1.4.1, ruff 0.17.3): single-line pyproject bumps, CI green, GPT and Sage ok; approved and merged.

## Reviewed earlier (07:47 UTC)

<details><summary>[server#7330 Bugfix/ytmusicapi fail on upload album playlist](https://github.com/music-assistant/server/pull/7330) `S` · ready to merge · auto approved, enqueued</summary>

New head 5ceb36a uses `album.pop("audioPlaylistId", None)`, so the earlier `KeyError` problem is fixed, and the upload path has a test. Author: whitty (CONTRIBUTOR). Only `providers/ytmusic` and `tests/providers/ytmusic` change, no manifest change, no backlog link, no hardware needed, no human reviews. CI (lint, test, provider-scope) green.

- Approval posted on 5ceb36a, then queued with `merge-async` (`enqueued`). The inline thread from the earlier review on the `del` line is outdated but not resolved; if the queue rejects the PR for that, a maintainer needs to resolve it.
- Claude: 0 critical, 0 problem, 1 minor. GPT: ok, no findings. Sage: ok, 1 minor (the `playlist_id` local is small churn; confirmed, not posted).

Ready-to-post comment for the minor, if a maintainer wants it:

```
Nit: the `playlist_id` local isn't needed for this fix; keeping the diff to the `pop` change would keep the PR focused.
```

</details>

<details><summary>[frontend#3076 Move genre details to shared hero](https://github.com/music-assistant/frontend/pull/3076) `M` `behind main` · almost ready · waiting for author</summary>

New head 8002bd4 only removes the dead genre merge/delete code from `InfoHeader.vue` (stvncode asked for it at 06:58Z, dmoo500 replied at 07:31Z). Merges cleanly onto main. CI green. Imports left in InfoHeader (`eventbus`, `Genre`, `MediaType`) are all still used.

**Human reviews:** stvncode (Team): "Almost good", asked for the InfoHeader cleanup; the author did it, stvncode has not come back, so his point stays **open** ([PR conversation](https://github.com/music-assistant/frontend/pull/3076)). pierosavi (Team): header view switch and merge order, **open**, not back. dmoo500 (author, not Team) replied to everything. No Team approval, no changes requested.

**Spec ([backlog#329](https://github.com/music-assistant/backlog/issues/329)):** met for everything in scope (GenreDetails on DetailHero, merge/delete kept for library managers in `GenreHero.vue` `canManageGenre`, six rows in `genreRows.ts`, discovery shelves unchanged); "delete InfoHeader" is not applicable to this PR.

**Feedback posted:** [review](https://github.com/music-assistant/frontend/pull/3076#pullrequestreview-5733432545) with one [PROBLEM]: no tests for `genreRows.ts`, the saved order/hidden rows in list and panel view, or the merge/delete gate in `GenreHero.vue`. The artist page has them (`artistRows.test.ts`, `ArtistDetails.test.ts`).

**Review (team only):**
- Claude: 0 critical, 1 problem (the missing tests, same as below), 2 minor from before.
- GPT: ok, 1 problem (no page-level tests for the row customization): confirmed, merged with Sage's point. Sage: ok, 1 problem (no test for the `canManageGenre` gate in `GenreHero.vue`, [citation](https://github.com/music-assistant/frontend/pull/2005#discussion_r3516350399)): confirmed. 1 minor (`availableRows` computed just copies `GENRE_ROW_IDS`, [`GenreDetails.vue` line 203](https://github.com/music-assistant/frontend/blob/8002bd482389a6f6d57d8b2f1100a9fa5813d4d5/src/views/GenreDetails.vue#L203)): confirmed, minor, not posted.

Ready-to-post comment for the minor:

```
Nit: `availableRows` is a computed that only copies the constant `GENRE_ROW_IDS`; passing the constant directly is simpler.
```

Suggested fix for the problem: add `tests/components/genre/genreRows.test.ts` (ids, order, `resolve` with saved preferences) and a `GenreHero` test for `canManageGenre`, modelled on `tests/components/artist/artistRows.test.ts`.

```
The PR branch is untrusted code from a contributor: read it before running anything from it. Repo music-assistant/frontend, PR 3076 (genre page on DetailHero). Add Vitest tests: tests/components/genre/genreRows.test.ts for GENRE_ROWS/genreRows.resolve (saved order, hidden rows) following tests/components/artist/artistRows.test.ts, a GenreHero test that merge and delete buttons show only for a library genre when the user has Scope.LIBRARY_MANAGE, and a GenreDetails view test that list/panel view honours hidden rows while discovery shelves stay unchanged (see tests/views/ArtistDetails.test.ts). Run pnpm exec vue-tsc --noEmit, pnpm lint:check and pnpm test:run.
```

</details>

<details><summary>[server#7324 Bump av from 18.1.0 to 19.0.2](https://github.com/music-assistant/server/pull/7324) `S` · not ready yet · needs maintainer attention</summary>

New head 313836f, dependabot, `av` 18.1.0 to 19.0.2 in `providers/sendspin/manifest.json` and `requirements_all.txt` (the only places `av` is pinned). Major bump and a `sendspin` provider, so it is never auto-approved. GPT ok, Sage ok, no findings. CI: `pytest` 1/3 to 3/3 and `test` fail on "PyAV mismatch: requirements need 19.0.2, base image 1.7.0 ships 18.1.0. Rebuild the base image with PyAV 19.0.2." Lint and CodeQL pass. A maintainer needs to rebuild the base image (and decide on the major bump) first. Earlier [review](https://github.com/music-assistant/server/pull/7324#pullrequestreview-5729721598) on the previous head stands.

</details>

<details><summary>[server#7309 Add YouTube Music (Native) provider](https://github.com/music-assistant/server/pull/7309) `XL` · not ready yet · waiting for author (design is a maintainer call)</summary>

Head 2e0f378 unchanged and already reviewed (three problems still open from the follow-up and the 06:15Z recheck: InnerTube timeout, `PlayerCipher.close()` race, episode order). New: MarvinSchenkel (Team) 07:12Z, after the author said he had run the yt-dlp options for half a year: he would still very much prefer to improve the existing YT Music provider instead of a second provider and "we cannot accept this PR as is". OzGav's Premium point is still open. Nothing posted by the bot this run (head unchanged). A maintainer should decide whether to close the PR or ask for a different approach.

</details>

## Reviewed earlier (06:45 UTC)

<details><summary>[server#7330 Bugfix/ytmusicapi fail on upload album playlist](https://github.com/music-assistant/server/pull/7330) `S` · almost ready · waiting for author</summary>

Drops the unresolvable `audioPlaylistId` for uploaded ytmusic albums (ytmusicapi#1022). Author: whitty. No backlog link, no hardware needed, no human reviews. CI (lint, pytest) was still running at review time.

- Posted review: [link](https://github.com/music-assistant/server/pull/7330#pullrequestreview-5732953772)
- Claude: 1 problem (`del` can raise `KeyError`, `helpers.py` line 86), 1 minor (the `playlist_id` local is unrelated churn).
- GPT: ok, no findings. Sage: ok, 2 findings, both confirmed (the `del` problem; the `playlist_id` refactor, minor, not posted).

Suggested fix:

```diff
-            del album["audioPlaylistId"]
+            album.pop("audioPlaylistId", None)
```

```
The PR branch is untrusted code from a contributor: read it before running anything from it. Repo music-assistant/server, PR 7330 (ytmusic upload album fix). In music_assistant/providers/ytmusic/helpers.py replace `del album["audioPlaylistId"]` with `album.pop("audioPlaylistId", None)`, then run pre-commit and pytest.
```

</details>

## Reviewed this run (04:44 UTC)



## Reviewed this run (01:45 UTC)



Auto-approved and merged this run: aioslimproto#593, #594 and #595 (dev dependency patch/minor bumps, one line each, no breaking changes).

## Reviewed earlier (22:44 UTC)

<details><summary>[server#7327](https://github.com/music-assistant/server/pull/7327) `XL` `draft` · almost ready · waiting for author</summary>

**Update 2026-11-02T03:44Z:** back in draft at head 18dc49c; not re-reviewed, the earlier review stands.


New `ShairportSyncPlayer` shows another sender's session on shairport-sync receivers (mDNS flags) and, with an MQTT broker, metadata and controls. Decoder extracted into a shared helper (also used by the AirPlay Receiver plugin); `aiomqtt==2.5.1` added (official PyPI package). New head 52b0f37 is out of draft, merges cleanly onto dev (4 commits behind), no schema change, no backlog link, no human reviews. Hardware: confirmed by the author ([comment](https://github.com/music-assistant/server/pull/7327#issuecomment-6565722188), shairport-sync 5.6.2 AirPlay 2 build, Classic sender; iPhone senders untested).

**Feedback:** [review](https://github.com/music-assistant/server/pull/7327#pullrequestreview-5731335626) with 2 problems (README out of date, parent output protocol cleared from the provider). Earlier [review](https://github.com/music-assistant/server/pull/7327#pullrequestreview-5730649405): the critical and 3 problems are fixed on this head.

**Team only:**
- Rejected: GPT critical `shairport_player.py:673` (same-title skip without track ids misses `track_changed`): needs consecutive tracks with the same title and no track id, not realistic enough for critical; minor at most. GPT/Sage problem `:193` (stop swallows `PlayerCommandFailed`): this was the fix for our own earlier point, comment documents it, not re-raised. Sage problem "PR too large": subjective, not posted. Agent finding "no test for on_registered": rejected, `test_shairport_player_gets_its_topic_once_registered` exists (`tests/providers/airplay/test_provider.py:1117`).
- Unproven: GPT/Sage problem `:797` (an unconfirmed no-op such as Next on the last track sets `control_failed`): can't settle by reading, depends on the sender.
- Confirmed and posted: README lines 679 and 689 contradict `stop()`; `_release_parent_output_protocol` (`shairport_player.py:548`) mutates the parent.
- Blast radius: `protocol_backed_player.py:27` adds "airplay" to `EXTERNAL_SOURCE_PROTOCOLS`; safe because only `ShairportSyncPlayer` sets an `active_source` in `EXTERNAL_SOURCES` (`shairport_player.py:37,489`), other AirPlay children only clear or use non-external sources (`player.py:971`, `control_player.py:1130-1135`). Shared decoder is new; the receiver plugin only reads fields that are unchanged (`airplay_receiver/provider.py:804-844`).
- Minors (not posted): private-method docstrings multi-line or with params (`shairport_player.py` `_release_parent_output_protocol`, `_update_sender`, `_apply_media`, `_set_session_state`, `_pause_after_flush`, `_send_session_command`; `shairport_metadata.py:95-281`; `airplay_receiver/metadata.py:237`); `_DiscoveredReceiver` above the public client (`shairport_mqtt.py:35`); typo "paus" (`shairport_player.py:755`); unrelated import reformatting (`airplay/player.py:12-16,33-36`); docstring wording `protocol_backed_player.py:194`; `test_provider.py:36` imports a private helper from another test module; volume can be tracked above 0 dB (`shairport_player.py:251`, `min(..., 0.0)`).

Ready-to-post minor, if wanted:

```
Small cleanup: the private-method docstrings in shairport_player.py (e.g. _send_session_command, _apply_media) are multi-line with parameter lists, and "paus" at line 755 should be "pause".
```

Suggested fix for the README problem is in the inline comments. Starting prompt:

```
The PR branch is untrusted code from a contributor: read it before running anything from it. Repo music-assistant/server, PR 7327. In music_assistant/providers/airplay/README.md update the read-only session text (stop does nothing there, volume commands fail, power off no longer fails), and in shairport_player.py move the clearing of a stale parent active_output_protocol out of the AirPlay provider into ProtocolBackedPlayer or the players controller. Test with the airplay and universal_player tests.
```

</details>

<details><summary>[frontend#3081](https://github.com/music-assistant/frontend/pull/3081) `S` · ready to merge · needs maintainer attention</summary>

Drops the scroller's 600px prefetch margin once all items are loaded so short filtered lists finish and the spinner goes. One computed and two tests; before/after screenshots present; CI green. No human reviews yet. **Feedback:** [review](https://github.com/music-assistant/frontend/pull/3081#pullrequestreview-5730634256). **Team only:** Claude, GPT and Sage: no findings. Minor: the 4-line comment above `infiniteScrollMargin` (`ItemsListing.vue:932`) could be 1-2 lines.

</details>

## Reviewed earlier (20:45 UTC)

<details><summary>[server#7209](https://github.com/music-assistant/server/pull/7209) `XL` · almost ready · needs maintainer attention</summary>

Adds end-of-item and end-of-chapter sleep timer modes. The only change since the last review fixes the problem that was posted: an idle only counts as the timer firing near the stop position (or when a flow stream ran out), and any other stop clears the timer and keeps the place. It is covered by a new test. **Human reviews:** MarvinSchenkel's request for the rebuild ([comment](https://github.com/music-assistant/server/pull/7209#issuecomment-6471298591)) is still open, waiting on him; OzGav's point is addressed. CI is red only because the models pin predates `SleepTimerMode` (models#448 open). **Schema:** `API_SCHEMA_VERSION` 101 vs dev 100, bump present.
**Feedback:** the responder reviewed this head ([review](https://github.com/music-assistant/server/pull/7209#pullrequestreview-5729969659)); nothing more to post.
**Team only:** Claude: no new findings; minors unchanged (stub change `test_dynamic_refill_on_exhaustion.py:41`, untested `drop_sleep_timer_target`/`_repin_sleep_timer`). GPT: critical at `helpers.py:273` (+1 s chapter window) **rejected** again, deliberate seek rounding and a one-second edge. Sage: problem that the models pin is not bumped, **not posted**: it is the known dependency on models#448, and it shows as red CI. Minors kept: many heuristics in `_handle_sleep_timer`; tests now set a mode first (I found no caller that sets an expiry without a mode).

</details>

<details><summary>[server#6809](https://github.com/music-assistant/server/pull/6809) `L` · almost ready · needs maintainer attention</summary>

Lets Home Assistant change playlists and queues on a user's behalf. Since the last review: a merge of the base branch and the same test-mock fix as #6802. **Human reviews:** MarvinSchenkel has 4 open points ([1](https://github.com/music-assistant/server/pull/6809#discussion_r4313792385), [2](https://github.com/music-assistant/server/pull/6809#discussion_r4313792396), [3](https://github.com/music-assistant/server/pull/6809#discussion_r4313792406), [review](https://github.com/music-assistant/server/pull/6809#pullrequestreview-5571515960)), all fixed in code, waiting on his confirmation and on #6802 landing, then a retarget to `dev`. **Schema:** 101 vs 100 on dev.
**Feedback posted:** [looks-good review](https://github.com/music-assistant/server/pull/6809#pullrequestreview-5730216126).
**Team only:** Claude: 2 minors (no test for the delayed refill running as owner; `_check_queue_read_permission` docstring too long). GPT: critical that shuffle, repeat and seek through an allowed child of a group are refused by the leader's queue check (`player_queues/controller.py:399`) **rejected as critical**: `stop`, `play`, `pause`, `next`, `previous` and `resume` already forward to the leader queue with the same check on dev, and whether a grouped child's user may drive the leader's queue is already Marvin's open call; docstring minor confirmed. Sage: minor, the owner reset repeats in three refill paths.

</details>

<details><summary>[server#6802](https://github.com/music-assistant/server/pull/6802) `XL` · almost ready · needs maintainer attention</summary>

Impersonation on item reads and recommendations. The posted problem is fixed: the `_mass` mock now leaves out unavailable accounts like the real lookup, so the OWNER case asserts `None` for their own unavailable account, which matches `visible_provider`. **Human reviews:** MarvinSchenkel has 4 open points ([review](https://github.com/music-assistant/server/pull/6802#pullrequestreview-5571515653), [inline](https://github.com/music-assistant/server/pull/6802#discussion_r4313792141)), all fixed in code, waiting on his confirmation. **Schema:** `API_SCHEMA_VERSION` stays 100; the bump is in stacked #6809 (already raised by Copilot, [thread](https://github.com/music-assistant/server/pull/6802#discussion_r4261199738)), so the two have to merge together.
**Feedback:** the responder reviewed this head ([review](https://github.com/music-assistant/server/pull/6802#pullrequestreview-5730016404)); nothing more to post.
**Team only:** Claude: no new findings; earlier minors stay (`radio.py:396`, `playlists.py:1712`, `recommendations/controller.py:83`, `test_playlist_migration.py:382`). GPT: critical at `tracks.py:253` **rejected** as critical again (name-only album mapping, minor); critical at `artists.py:1322` **rejected**: the album fan-out could use another account only if the account went unavailable between two calls, and no plausible path shows that. Sage: minor, `_get_visible_library_item` is duplicated across controllers.

</details>

## Reviewed earlier (19:45 UTC)

<details><summary>[server#7209](https://github.com/music-assistant/server/pull/7209) `XL` · almost ready · needs maintainer attention</summary>

Adds end-of-item and end-of-chapter sleep timer modes. The 3 problems from the earlier review are fixed (announcement keeps the timer, the `is_skip` fallback is reverted, the device-skip trade-off is documented and tested). **Human reviews:** MarvinSchenkel's request for the rebuild ([comment](https://github.com/music-assistant/server/pull/7209#issuecomment-6471298591)) is open, waiting on him; OzGav's point is addressed. CI is red only because the models pin predates `SleepTimerMode` (models#448 open). **Schema:** `API_SCHEMA_VERSION` 101 vs dev 100, bump present.
**Feedback posted:** [follow-up review](https://github.com/music-assistant/server/pull/7209#pullrequestreview-5729936480), 1 inline problem at `playback_tracker.py:720`.
**Team only:** Claude: problem (idle mid-item advances queue, confirmed in `_handle_end_of_queue`), 2 minors (leftover stub change in `test_dynamic_refill_on_exhaustion.py:41`, untested `drop_sleep_timer_target`/`_repin_sleep_timer`). GPT: 2 criticals **rejected**: the +1 s chapter window is deliberate seek rounding (one-second edge case), and a backwards seek inside the item keeping the old stop is a limit of the pinned target (minor). Sage: idle mid-item critical, **confirmed**, same as Claude's problem.

</details>

<details><summary>[server#6809](https://github.com/music-assistant/server/pull/6809) `L` · almost ready · needs maintainer attention</summary>

Lets Home Assistant change playlists and queues on a user's behalf. Only change since the last review: the delayed dynamic refill runs as the queue owner. No problems. **Human reviews:** MarvinSchenkel has 4 open points ([1](https://github.com/music-assistant/server/pull/6809#discussion_r4313792385), [2](https://github.com/music-assistant/server/pull/6809#discussion_r4313792396), [3](https://github.com/music-assistant/server/pull/6809#discussion_r4313792406), [review](https://github.com/music-assistant/server/pull/6809#pullrequestreview-5571515960)), all fixed in code, waiting on his confirmation and on #6802 landing, then a retarget to `dev`. Whether a grouped child's user may drive the leader's queue is still his call. **Schema:** 101 vs 100 on dev.
**Feedback posted:** [looks-good review](https://github.com/music-assistant/server/pull/6809#pullrequestreview-5729936517).
**Team only:** Claude: 2 minors (no test for the delayed/dynamic refill running as owner; `_check_queue_read_permission` docstring too long). GPT: docstring minor, confirmed. Sage: problem that the lyrics refresh under `system_auth_context` could use another member's private source: **rejected**, the refresh fills the household library item on purpose (comment at `metadata/controller.py:476`) and only text is returned; docstring minor confirmed.

</details>

<details><summary>[server#6802](https://github.com/music-assistant/server/pull/6802) `XL` · almost ready · needs maintainer attention</summary>

Impersonation on item reads and recommendations. New since the last review: a library item is kept only through accounts the user may see, and a hidden artist's audiobooks raise `MediaNotFoundError`. **Human reviews:** MarvinSchenkel has 4 open points ([review](https://github.com/music-assistant/server/pull/6802#pullrequestreview-5571515653), [inline](https://github.com/music-assistant/server/pull/6802#discussion_r4313792141)), all fixed in code, waiting on his confirmation. **Schema:** `API_SCHEMA_VERSION` stays 100; the bump is in stacked #6809 (already raised by Copilot, [thread](https://github.com/music-assistant/server/pull/6802#discussion_r4261199738)), so the two have to merge together.
**Feedback posted:** [review](https://github.com/music-assistant/server/pull/6802#pullrequestreview-5729936336), 1 problem at `tests/helpers/test_provider_access.py:415`.
**Team only:** Claude: the edited test is a **confirmed** problem (the `_mass` mock ignores availability, the real `get_provider_instances` skips unavailable instances). Minors: `radio.py:396` strict catalog provider for non-library radios, `playlists.py:1712` dropped `@guard_single_request`, `recommendations/controller.py:83` four-line comment, `test_playlist_migration.py:382` `assert_called_with` loosened. Unproven: `radio_playlist/__init__.py:144` calls top_tracks/tracks on seeds without a try. GPT: critical on builtin playlist contents from private sources is **unproven** (the callers filter, no failing path shown); critical at `tracks.py:256` **rejected** as critical (the early return keeps only a name-only album mapping), kept as minor; docstring minor. Sage: problem that the `_select_provider_id` change is out of scope **rejected** (it answers Marvin's inline comment); other minors kept.

</details>

## Reviewed earlier (18:45 UTC)

<details><summary>[server#7209](https://github.com/music-assistant/server/pull/7209) `L` · almost ready · waiting for author</summary>

Head 473c452 applies the earlier review: the private `players._clear_sleep_timer` call is replaced by a public `reset_sleep_timer`. API_SCHEMA_VERSION 101 (dev 100) is right. Three problems posted; the models pin still needs a release of models#448.

**Human reviews:** MarvinSchenkel (Team): rework request from 2026-10-28 unconfirmed. No Team approval or changes-requested.

**Feedback posted:** [review](https://github.com/music-assistant/server/pull/7209#pullrequestreview-5729720338), 3 inline problems: `controller.py:2146`, `controller.py:1228`, `playback_tracker.py:737`.

**Review (team only), head 473c452:**
- Claude, `_handle_stop` clears the target; `announcements.py:835` stops the queue to save `resume_pos` and resumes it: **confirmed**, posted.
- Claude/Sage, `controller.py:1228` `is_skip=True` bypasses repeat-one on a load failure (`queue_loader.py:556`): **confirmed** as problem, posted.
- Claude/GPT, device skip to the enqueued item treated as natural end (`playback_tracker.py:737`): **confirmed** as problem (GPT called it critical; it is a trade-off, not broken), posted.
- GPT critical, `helpers.py:273` enabling END_OF_CHAPTER in the final second picks the next chapter: **rejected**, one-second window, deliberate seek tolerance.
- Claude minor: no advance signal after a sleep-timer stop (`playback_tracker.py:507`); three workarounds for one stop (`controller.py:2336`, `state.py:112`); tests missing for DURATION transitions (`players/controller.py:626,641`); `seconds` ignored with END_OF_* (`players/controller.py:621`); paused item timer reports `None` like no timer.
- Edited existing tests: none hide a regression. Hardware: no device code, judged not needed.
- Merge gate: the pin `music-assistant-models==1.1.232` needs a release containing models#448.

</details>

<details><summary>[models#448](https://github.com/music-assistant/models/pull/448) `S` · ready to merge · needs maintainer attention</summary>

New head b851e38 only reworks a comment in `player.py`; code and test are unchanged. No findings from any reviewer, GPT ok, Sage ok. Maintainer-authored, so another maintainer has to approve and merge. The earlier review stands; nothing new posted.

</details>

<details><summary>[server#7323](https://github.com/music-assistant/server/pull/7323) `S` · ready to merge · needs maintainer attention</summary>

aiosendspin 10.2.1 to 10.2.2 and PyChromecast 14.0.10 to 14.1.0. Manifests and requirements_all.txt only, CI green, GPT ok, Sage ok, no findings. Not auto-approvable (requirement change, sendspin). [Review](https://github.com/music-assistant/server/pull/7323#pullrequestreview-5729721397) posted.

</details>

<details><summary>[server#7326](https://github.com/music-assistant/server/pull/7326) `S` · ready to merge · needs maintainer attention</summary>

audible 0.13.0 to 0.13.1, patch. CI green, GPT ok, Sage ok, no findings. Not auto-approvable (requirement change). [Review](https://github.com/music-assistant/server/pull/7326#pullrequestreview-5729721464) posted.

</details>

<details><summary>[server#7324](https://github.com/music-assistant/server/pull/7324) `S` · not ready yet · needs maintainer attention</summary>

av 18.1.0 to 19.0.2, a major bump (drops Python 3.11, removes `CodecContext.hwaccel`, changes rational attribute types). Test jobs fail on this head; the cause was not investigated. For a human. [Review](https://github.com/music-assistant/server/pull/7324#pullrequestreview-5729721598) posted.

</details>

<details><summary>[server#7325](https://github.com/music-assistant/server/pull/7325) `S` · not ready yet · waiting for author</summary>

usearch 2.26.0 to 2.26.6, patch releases. Test, lint and audit jobs fail on this head. [Review](https://github.com/music-assistant/server/pull/7325#pullrequestreview-5729721649) posted.

</details>


## Reviewed this run (19:45 UTC)

<details><summary>[server#7316](https://github.com/music-assistant/server/pull/7316) `XL` · not ready yet · waiting for author</summary>

**Update 2026-10-31 21:45Z (head be36167):** both problems from the follow-up review are fixed (typed `InvalidDataError`, provider-keyed row now updated in place). Open point from a maintainer: [fmunkes, 21:24Z](https://github.com/music-assistant/server/pull/7316#issuecomment-6549327128) says a provider PR must not change core (`constants.py`, `controllers/music/controller.py`, `providers/recommendations`) and that progress can be imported with the existing `mark_item_played(..., fully_played=, seconds_played=, user_initiated=False, provider_instance_id=self.instance_id)`, only when the position changed since the last poll. Waiting on the author; the PR will need a rework (about 1070 lines, XL). Nothing posted: the point is already on the PR, and my earlier confirmed points are resolved.
Second opinions on be36167 (team only, none posted): GPT critical (readers don't resolve provider-keyed progress rows) *not confirmed*: could not be settled by reading, and the rework would remove this path; listed as unproven. GPT/Sage minor docstring length on private `_sync_external_history` (confirmed, minor). Sage problem "PR description has extra sections beyond the template" (not checked against the body, minor at most). Sage problem "provider calls `webserver.auth.get_user` directly" rejected: minor, and the controller re-checks the owner anyway. Sage minors: dynamic SQL is hard to maintain (confirmed, moot after rework); hourly job not behind a config entry (confirmed, minor).

**Summary:** Imports dated Audible app progress hourly into the playlog (`import_audiobook_progress`, `remote_history.py`) and adds `include_in_progress_audiobooks` to `recently_played` for the Recently Played row. Throttled (1 request per 2 s, 25 ASINs per call), per-owner watermarks, atomic SQL guard against older progress, no reporting back to Audible, no audio URLs, no DB schema change. New head 10e88cb fixes the three earlier problems (schema 101, finished books, shared parser; the responder confirmed each in its thread). Merges cleanly onto dev (dev's `API_SCHEMA_VERSION` is still 100, so the bump to 101 holds), CI green, not behind a conflicting change.

**Human reviews:** none beyond the author (3 replies, all confirmed by the responder at 19:19-19:21Z). Bots only: Codex errored twice. 3 addressed points, 0 open.
**Schema:** `API_SCHEMA_VERSION` 101 (recorded in `state.json`). No collision with another open server PR.
**Responder:** 2026-10-31 19:21Z checked the three "fixed" replies, all resolved; 19:37Z nothing to answer (`@codex review`).
**Posted:** [follow-up review](https://github.com/music-assistant/server/pull/7316#pullrequestreview-5724674116) on 10e88cb with 2 requested changes (earlier review: [5724374550](https://github.com/music-assistant/server/pull/7316#pullrequestreview-5724374550) on 39f3e63). Needed `allow_repeat` because the responder's three thread replies show up as Bot-MArley reviews on this head.

**Blast radius:** `recently_played` gains a keyword-only parameter defaulting to False; the only caller that sets it is the Recently Played row in `providers/recommendations/__init__.py:258`. The other callers (`builtin`, `audiomuse_ai`, `sonic_similarity`, `msx_bridge`, the second use in recommendations) don't pass it, so their query is unchanged (`controller.py:1206-1213`). Unproven / for the team: the row now also lists locally started, in-progress audiobooks of every provider, which overlaps the "In progress" row.

**Confirmed (posted):**
1. [PROBLEM] Progress stored under the Audible item (`provider = audible_a`, `item_id = ASIN`, i.e. played via provider browse) is used as a guard only; when it is older than the import, a second `library` row is inserted, `recently_played` lists both (items compare by URI) and `get_playback_speed` reads the new row's default 1.0 ([controller.py:1991](https://github.com/music-assistant/server/blob/10e88cb8505459798065d8e740d88abc6acb58ab/music_assistant/controllers/music/controller.py#L1991)). GPT said critical; I downgraded: it needs the provider-browse play path plus a later play in the Audible app, and the damage is a duplicate card and a reset speed. GPT.
2. [PROBLEM] Built-in `ValueError` instead of the typed `music_assistant_models.errors` (the controller has no other `raise ValueError`), and the Audible sync catches `KeyError`/`TypeError` with it ([controller.py:1947](https://github.com/music-assistant/server/blob/10e88cb8505459798065d8e740d88abc6acb58ab/music_assistant/controllers/music/controller.py#L1947), [audible/__init__.py:497](https://github.com/music-assistant/server/blob/10e88cb8505459798065d8e740d88abc6acb58ab/music_assistant/providers/audible/__init__.py#L497)). Sage ([standard](https://github.com/music-assistant/server/pull/3900#discussion_r3255835790)).

**Per model (team only):**
- **Claude:** verified both points above against the merged tree; checked the upsert (conflict keys, completion CASE, timestamp guard), scheduler registration/unload, throttling, usage policy (throttled, no URLs, nothing written to disk), tests (additions only, no existing test changed). Own minors below.
- **Copilot:** off.
- **GPT:** ok, 2 findings. critical `controller.py:1994` provider-keyed row: **confirmed** (as problem, see 1). minor `audible/__init__.py:455` multi-line docstring: **confirmed** (minor).
- **Sage:** ok, 7 findings. problem `audible/__init__.py:497` KeyError/TypeError catch: **confirmed**, merged into 2. problem `controller.py:1955` typed errors: **confirmed** (2). problem `controller.py:1985` dynamic SQL too complex: **confirmed as minor only**, the single-statement guard is deliberate (race with a local play) and is commented. minor `controller.py:1969` comment names Audible in shared code: **confirmed**. minor `audible/__init__.py:452` docstring: **confirmed** (same as GPT). minor `audible/__init__.py:91` no opt-out setting: **rejected**, no standard requires it and the poll is throttled. problem `pr.md` description has extra sections and reads like unreviewed AI output: **rejected for the verdict**, the `pr-checks` bot passes the description; the AI-policy call is the team's.

**Minor items (not posted), ready to post:**
```
[minor] `_sync_external_history` has a multi-line docstring describing internals (provider mappings, when watermarks are stored). Please reduce it to one line: "Import Audible app listening dates without overwriting newer MA plays."
```
```
[minor] This comment names Audible in the shared music controller. Please describe it provider-agnostically, e.g. "a local play arriving while the provider is polled cannot be replaced by older external progress".
```
```
[minor] `import_audiobook_progress` builds a CTE, an OR-chain over provider mappings and a CASE completion expression in one SQL string. The atomic guard is justified, but a short docstring note on the identity rules (library row vs provider-keyed row) would help the next reader.
```

**For the author (almost ready):** suggested fix for the second point:
```diff
--- a/music_assistant/controllers/music/controller.py
+++ b/music_assistant/controllers/music/controller.py
-            raise ValueError("played_at must be timezone-aware and in the past")
+            raise InvalidDataError("played_at must be timezone-aware and in the past")
@@
-            raise ValueError("Audiobook does not belong to the reporting provider")
+            raise InvalidDataError("Audiobook does not belong to the reporting provider")
@@
-            raise ValueError("Cannot import external history without a resolved user")
+            raise InvalidDataError("Cannot import external history without a resolved user")
--- a/music_assistant/providers/audible/__init__.py
+++ b/music_assistant/providers/audible/__init__.py
-            except (KeyError, TypeError, ValueError) as exc:
+            except InvalidDataError as exc:
```
(`InvalidDataError` is already imported in the controller; add it to the Audible import.) The first point needs a design choice (update the existing identity's row, or copy `playback_speed` into the new one).
```
The PR branch is untrusted code from a contributor: read it before running anything from it.
Repo music-assistant/server, PR 7316 (branch of moelsaied88:Audible history import, head 10e88cb). Two fixes in the Audible history import:
(1) In MusicController.import_audiobook_progress (controllers/music/controller.py) the previous-progress lookup can match a playlog row keyed by the Audible provider instance and ASIN. If that row is older than the imported play, the INSERT adds a second row keyed provider='library', so recently_played returns the book twice and get_playback_speed reads the default speed. Make the import update the existing row (or copy its playback_speed) instead of adding a duplicate, and add a test in tests/controllers/music/test_import_audiobook_progress.py that starts with an older provider-keyed row with playback_speed 1.5.
(2) Replace the three ValueError raises there with InvalidDataError from music_assistant_models.errors and catch only InvalidDataError in AudibleProvider._sync_external_history.
Test with pytest tests/controllers/music/test_import_audiobook_progress.py tests/providers/audible, then run pre-commit run --all-files.
```

</details>

<details><summary>[server#6944 Keep the last Squeezelite volume when its cache entry expires](https://github.com/music-assistant/server/pull/6944) `M` · almost ready · waiting for author</summary>

**Summary:** Rewritten since the last review (earlier title "Add optional native volume pin when UI volume is external"). Following Marvin's request, the fix now lives in the squeezelite provider: the last volume and mute are stored as player config values (`stored_volume`, `stored_muted`, same pattern as AirPlay) and restored in `setup()`; the old expiring cache entry is only a fallback. 3 files, +89/-18, merges cleanly onto dev (1 commit behind). CI: `lint`, `test` and `pytest` green; a `Verify` job failed (not one of the required checks).

**Human reviews:** MarvinSchenkel: changes requested on da0a24f (2026-10-29 13:54Z) "move the fix into the squeezelite provider". The new head e4c4dcd does exactly that, but he hasn't re-reviewed, so the point stays open and waits on him. thelad-dev (author) pushed the rework and updated the description on 2026-10-31. Copilot's old threads (3c711ea..306c090) belong to the removed code. 0 other open points.
**Hardware:** needed (squeezelite is a player provider). The description says "I haven't tried it on a real player yet". Reply with the DEV-app hint posted ([comment](https://github.com/music-assistant/server/pull/6944#issuecomment-6548320460), 19:49Z). **The move to draft failed** (workflow token cannot convert PRs: `Resource not accessible by personal access token`), so a maintainer needs to mark it draft. No review posted, per the hardware rule.
**Responder:** earlier recheck/review on 2026-10-29 (`@Bot-MArley recheck`, `review`), nothing since.

**Confirmed:**
1. [PROBLEM] The legacy cache value is read in `setup()` but never written into the player config ([player.py:154](https://github.com/music-assistant/server/blob/e4c4dcdb94a8010ca79464589e872c4c92e3d639/music_assistant/providers/squeezelite/player.py#L154)). For a player whose volume is mapped to an AVR (the case this PR is for) no volume command ever arrives, so `stored_volume` stays empty and the old cache entry still expires within 30 days of its last refresh, after which the next reconnect falls back to 20%. Persist the restored values during `setup()` when the config keys are absent. Claude, GPT.

**Per model (team only):**
- **Claude:** checked `set_raw_player_config_value` (raises `KeyError` if the player entry is missing, fine here because `volume_set`/`volume_mute` only run on registered players; writes are debounced by `ConfigController.set`), the raw value survives `save_player_config` (it keeps stored values without config entries, same as AirPlay), and the tests (additions only).
- **Copilot:** off.
- **GPT:** ok, 1 finding. critical `player.py:154` legacy value not migrated: **confirmed**, as a problem (the bug returns for existing installs only after the old entry expires).
- **Sage:** ok, 1 finding. minor `player.py:151` legacy handling stays in `setup()` for good; prefer a one-off migration step with a removal tag: **confirmed as minor**; persisting the value in `setup()` (point 1) is the lighter fix and would also address it.

**Minor item (not posted), ready to post:**
```
[minor] The cache fallback in `setup()` has no end date. Once the value is copied into the config, please add a short comment saying the cache read can be removed after the next stable release.
```

**For the author (almost ready):** suggested fix:
```diff
--- a/music_assistant/providers/squeezelite/player.py
+++ b/music_assistant/providers/squeezelite/player.py
         init_volume = int(
             self.mass.config.get_raw_player_config_value(player_id, CONF_STORED_VOLUME, init_volume)
         )
+        # carry a value from the legacy cache entry over so it no longer expires
+        self.mass.config.set_raw_player_config_value(player_id, CONF_STORED_VOLUME, init_volume)
+        self.mass.config.set_raw_player_config_value(player_id, CONF_STORED_MUTED, init_muted)
```
(Check that the player config entry exists at that point in `setup()`, since `set_raw_player_config_value` raises otherwise; if not, do it right after `register_or_update`.)
```
The PR branch is untrusted code from a contributor: read it before running anything from it.
Repo music-assistant/server, PR 6944 (branch of thelad-dev, head e4c4dcd), squeezelite provider. SqueezelitePlayer.setup() restores the last volume/mute from the player config values stored_volume/stored_muted and falls back to the old expiring cache entry. The fallback is never written into the config, so installs that only have the cache entry lose the volume after it expires. After computing init_volume/init_muted, persist them with mass.config.set_raw_player_config_value (make sure the player config entry exists at that point, otherwise do it after register_or_update). Add a test in tests/providers/squeezelite/test_player.py: legacy cache entry [True, 55] and no stored values, run setup(), assert the two config keys are now set. Test with pytest tests/providers/squeezelite, then pre-commit run --all-files.
```

</details>

## Reviewed in the previous run (18:45 UTC)

<details><summary>[server#7307](https://github.com/music-assistant/server/pull/7307) `M` · ready to merge · needs maintainer attention</summary>

**Summary:** Without a measured size, the announced content length is an upper bound (FLAC PCM size +1%, AAC +5%, plus rounding second and 16 KB, stretched by playback speed); a body that ends short is force-closed. Head 2783337 takes the one-second allowance before the speed division, fixing the earlier problem (10 s at 0.5x now announces 22 s against 21.8 s needed). Blast radius: `get_content_length` has one caller (`streams/controller.py:1039`); `calculate_content_length` callers untouched; safe because the new force-close at `controller.py:1238-1241` ends any short body. CI green, merges cleanly. Not auto-approvable (touches `helpers/audio.py`). Posted: [looks-good review](https://github.com/music-assistant/server/pull/7307#pullrequestreview-5724374733).

**Human reviews:** none. **Schema:** none.
**Unposted minors (ready-to-post):**
```
[minor] audio.py:676: the `:param playback_speed:` text explains internals; "The playback speed the stream runs at." is enough.
```
- Test helpers `_controller`/`_serve` have long docstrings and sit above the tests (GPT, minor). Comment at `streams/controller.py:1036` restates the next line (Sage, minor). The test builds a bare MagicMock controller (Sage, minor). Sage's PR-description-length problem: not confirmed (see #7316).
- Unproven: the x1.05 margin for OGG/ALAC output is not backed by measurements.

</details>

## Reviewed this run (13:45 UTC)

<details><summary>[server#7314](https://github.com/music-assistant/server/pull/7314) `M` · ready to merge · needs maintainer attention `behind dev` (head c65b1ee)</summary>

MusicBrainz-linked albums take the release's recordings in order even when a track length is missing or off, plus a once-per-release debug hint for differing lengths. Merges cleanly; read in full.

**Human reviews:** none from people besides the author. Copilot's `[CRITICAL]` thread ([albums.py:1207](https://github.com/music-assistant/server/pull/7314#discussion_r4432042428)) was answered by [OzGav](https://github.com/music-assistant/server/pull/7314#discussion_r4432060674) and left unchanged; the github-actions critical-gate [comment](https://github.com/music-assistant/server/pull/7314#issuecomment-6544782148) is on the PR, so the thread needs resolving by a maintainer.

**Feedback posted:** [review](https://github.com/music-assistant/server/pull/7314#pullrequestreview-5723383857), no requested changes.

**Team only:**
- Claude: no critical or problem. Blast radius: every changed private function has one caller in `albums.py`; `all(agreeing)` at albums.py:1209 keeps the old skip for unlinked services. No schema or migration needed.
- Sage [problem] skipping the length check on a linked album can store wrong MBIDs when the link points at another edition (albums.py:1207): **rejected**, same point Copilot raised and OzGav answered (needs a wrong album merge first, and the debug hint flags it); already on the PR.
- Minor, confirmed: `log_once` plus `_logged_hints` is a lot of surface for one debug line (logging.py:99); the extended `link_album_tracks` docstring spells out internals (albums.py:710); the comment on `_logged_hints` restates the code (albums.py:137).

```
[minor] `log_once` plus a controller-level `_logged_hints` set is a fair amount of new shared surface for a single DEBUG line. Consider logging it plainly at debug level, or keeping the dedupe local to this controller until a second caller needs it.
```

</details>
<details><summary>[server#7309](https://github.com/music-assistant/server/pull/7309) `XL` · almost ready · needs maintainer attention · run 2026-10-31T14:45Z (head 2e0f378)</summary>

New commit 2e0f378 ("stop rotating the session cookies") is clean: nothing else writes the cookie (`DummyCookieJar` at `__init__.py:207`), no dangling references, strings.json and en.json agree, new regression test `test_loading_leaves_the_session_cookies_alone`. Merges cleanly (96 behind dev). Nothing new posted.

**Still present from my posted follow-up:** no InnerTube timeout (innertube.py:138), `PlayerCipher.close()` race (cipher.py:172), episode positions not ranked by date (`__init__.py:596`).

**Human reviews:** OzGav's Premium point and Marvin's maintenance-burden point stay **open** (author replied to Marvin 13:45Z, [comment](https://github.com/music-assistant/server/pull/7309#issuecomment-6544168276), without answering the port question).

**Team only:**
- GPT (ok) critical: playlist continuation scoped to `musicPlaylistShelfRenderer` drops the token on the enclosing `sectionListRenderer` (parsers.py:622): **unproven**. The `playlist` fixture does carry a `nextContinuationData` token outside the shelf while `test_playlist_page` expects `continuation is None`; but the token may belong to the suggestions section, not the entries, so I can't tell from the fixture. Question for a maintainer.
- GPT criticals on library likes (`__init__.py:1045`) and the pre-signed `n` URLs (`cipher.py:138`): **rejected** as before. GPT problem, no V8 tests for the JS portal: minor, as before.
- Sage problems: own `ClientSession` (**rejected**, project helper), N+1 `_track_or_lookup` and lyrics inside `get_track` (**minor**, cached 30 days, as before), broad `except Exception` in `_fetch_account_name` and `cipher._call` (**minor**), separate package (maintainer question, not a finding). Minor: `getattr(ProviderFeature, ...)` shim, `high_quality` toggle, test comment about "older setups" describes history the provider never had (test_provider.py:195).
- For the maintainers: the existing `ytmusic` provider still rotates cookies (tests/providers/ytmusic/test_ytmusic.py:195-236); using both with the same cookie would sign this one out.

</details>
<details><summary>[server#7313](https://github.com/music-assistant/server/pull/7313) `M` · ready to merge · needs maintainer attention `behind dev` (head 1ec62a3)</summary>

A forced metadata refresh now drops the stored lyrics, re-collects them from the track's music providers and then the lyrics providers (cache bypassed), and writes them over the stored ones with `replace_metadata`; stored lyrics are kept when the online lookup could not complete. Merges cleanly (dev is 4 commits ahead). Whole diff read; only forced refresh (`music/refresh_item`) is affected, scheduled refreshes unchanged. CI: lint and test green.

**Human reviews:** none yet. **Hardware test:** not needed. **Feedback posted:** none.

- Claude: no findings.
- GPT: critical (enrichment.py:505, stored lyrics wiped when a lyrics lookup fails through the generic handler or no lyrics provider is enabled): **rejected as critical**. The lyrics providers raise `ResourceTemporarilyUnavailable`/`RateLimited` for HTTP failures, which set `retry_soon`; only a provider bug or all lyrics providers disabled reaches it. Kept as minor. Minor comment on obvious code (line 427): confirmed minor.
- OHF-Sage: problem (same point, line 512): rejected as problem, same reason, minor. Minor condition readability (line 504): rejected, subjective. Minor comment (line 427): same as GPT.

Ready-to-post minor comment:
```
Optional: the comment above the two `None` assignments restates the code, it can go. Also, a forced refresh with every lyrics provider disabled drops lyrics that came from one earlier; guarding on "a LYRICS provider ran" would keep them.
```

</details>

<details><summary>[server#7312](https://github.com/music-assistant/server/pull/7312) `L` · almost ready · needs maintainer attention `open maintainer point` (head 196f8d3)</summary>

Core: a native player that plays nothing itself shows and controls an app another party cast to its linked protocol player. Chromecast: holds a track-change idle for 5 s. Raumfeld: a room with a linked foreign app reports idle. The head removes the pause-on-stop rule, so stop quits the app (OzGav's point). Merges cleanly, CI green, hardware tested on a Raumfeld One S (PR body).

**Human reviews:** OzGav commented on 0d5d67f (inline, "stop should stop"); the author fixed it (12:21Z) and the bot replied; OzGav has not come back, so it stays **open, waiting on OzGav** ([thread](https://github.com/music-assistant/server/pull/7312#discussion_r4431649000)). The author's request that marcelveldt, MarvinSchenkel and OzGav review the core approach is also open. **Posted:** responder entries only ([latest](https://github.com/music-assistant/server/pull/7312#pullrequestreview-5722734986)).

- Claude: no problems. Read the core cache invalidation (`update_state` clears the cache; `on_protocol_player_updated` triggers the parent), command routing and the Chromecast hold logic against the merged code. The earlier [PROBLEM] about a standalone Cast device and source switch (previous run) is moot: that code is gone from the diff.
- GPT critical (player.py:2045, pausing an app over a paused player flips back to the MA track): **rejected as critical**; it is the stated design ("a paused player keeps its place"), reachable only by pausing MA, casting an app over it, then pausing the app. Left for the maintainers as a design note. GPT critical (player.py:3116, raw `current_media` lacks elapsed/source_id): **rejected**; the state's `elapsed_time` comes from the foreign player (test covers it) and nothing reads `current_media.elapsed_time` for it. GPT minor docstring: confirmed minor.
- OHF-Sage problem (raumfeld/player.py:1086, a paused cast app hides a real Spotify Connect session): **rejected as problem**, kept as minor/unproven (narrow sequence).

Ready-to-post minor comments:
```
Optional: `_in_app_track_change` and the `_linked` test helper have multi-line docstrings with parameter lists; private helpers only need one line.
```
```
Unproven: with a paused app on the linked Cast player, `_poll_room_playback` reports IDLE and skips the room renderer, so a Spotify Connect session started afterwards on the room stays hidden until the app is gone. Limiting the override to a playing app would avoid that.
```

Suggested fix for the almost-ready path: nothing required from the author; waiting on maintainers.

</details>

<details><summary>[server#7224](https://github.com/music-assistant/server/pull/7224) `M` · almost ready · needs maintainer attention `open maintainer point` (head 73c7529)</summary>

For a flow stream the Raumfeld DIDL `res` duration is the whole track (not the seconds left after a seek); single-item streams keep the shorter duration. `dataclasses.replace(media, stream_duration=None)` makes `create_didl_metadata` fall back to `media.duration`. Flow mode never arms the advance/end-watch code that reads the zone's `TrackDuration`, so nothing else depends on the old value. Merges cleanly, CI green, tested on a One S per the description.

**Human reviews:** OzGav (Team): earlier "wrong layer" point was addressed by the rewrite; his new comment (12:34Z, [link](https://github.com/music-assistant/server/pull/7224#issuecomment-6543424001)) says the cause is right but `player_media_from_queue_item()` sets `stream_duration` to the remaining time even for flow streams, so it should be fixed in core; he will wait for another maintainer. **Open, waiting on a maintainer decision** (status judged "needs maintainer attention" since OzGav defers to the others; if you read it as addressed to the author, it is waiting for author). His claim is accurate by reading `player_queues/controller.py:1889-1916`. **Posted:** [review on this head](https://github.com/music-assistant/server/pull/7224#pullrequestreview-5722411759).

- Claude, GPT and OHF-Sage: only the minor private-method docstring on `_flow_didl_metadata` (confirmed minor, not posted).

Ready-to-post minor comment:
```
Optional: `_flow_didl_metadata` is private, so a one-line docstring is enough (no `:param:` list).
```

</details>

<details><summary>[server#7309](https://github.com/music-assistant/server/pull/7309) `XL` · almost ready · needs maintainer attention `new provider` `open maintainer point` (head 96ad527; follow-up review posted)</summary>

Second YouTube Music provider (InnerTube web API with the login cookie; stream URLs signed by running the player's base.js in mini-racer). Read in two parts (all code, tests; JSON fixtures skipped as bulk). Usage policy checked: the audio URL stays in the unserialized `StreamDetails.path`, calls are throttled and cached, Premium is enforced, nothing is written to disk.

**Human reviews:** OzGav (Team): Premium must be enforced; the author added a check, OzGav not back, **open** ([comment](https://github.com/music-assistant/server/pull/7309#issuecomment-6534813176)). MarvinSchenkel (Team, 10:22Z): maintenance burden of the base.js approach, suggests porting the speed-up to the existing provider; the author replied 13:45Z (running the same setup for half a year in a desktop app) and Marvin has not come back, **open** ([comment](https://github.com/music-assistant/server/pull/7309#issuecomment-6542179629)). The separate-package question is also open.

**Posted:** [follow-up review](https://github.com/music-assistant/server/pull/7309#pullrequestreview-5723017203) with: [PROBLEM] no InnerTube timeout (innertube.py:146), [PROBLEM] `PlayerCipher.close()` races a running solve (cipher.py:172), [PROBLEM] episode positions not ranked with `rank_episodes_by_date()` (`__init__.py:609`). Earlier: [96ad527](https://github.com/music-assistant/server/pull/7309#pullrequestreview-5719907461), [e6267db](https://github.com/music-assistant/server/pull/7309#pullrequestreview-5719531938).

Not posted (minor or unproven):
- Partly played podcast episodes may get the remaining time as duration (parsers.py:784/810 read `playbackProgressText`, the row also has `durationText`); unproven, fixtures only cover 0% progress.
- GPT critical "library rows lose their like status" and the two cipher criticals (fallback for pre-signed URLs, rejected-URL return): not verified as failures, kept as unproven; the pre-signed fallback is a minor KISS point.
- base.js URL host not pinned and no size cap, no `max_memory` on the isolate (same trust model as yt-dlp's solver; minor hardening); concurrent `bootstrap()` refetches the home page at TTL expiry (minor); 400 reported as not found (minor); shared aiohttp session (Sage) and broad `except Exception` (Sage) minor; `getattr` for existing features, keep-alive default vs help text, documentation URL of the other provider, identical icons, untested cookie rotation, private-method docstring style (all minor).

Ready-to-post minor comment:
```
Optional hardening: only accept a base.js URL on youtube.com with a `/s/player/` path, cap its size, and pass `max_memory` to the V8 isolate; the player code is remote code run in-process.
```

</details>

## Reviewed this run (23:45 UTC)


<details><summary>[server#7309](https://github.com/music-assistant/server/pull/7309) `XL` · almost ready · needs maintainer attention (head 96ad527)</summary>

New experimental `ytmusic_native` provider (InnerTube web API with the login cookie, stream URLs signed by running the player JS in mini-racer). The new commit (23:31Z) fixes my four earlier problems and adds a Premium check. Merges cleanly; the earlier full read of e6267db plus this commit's whole delta (non-fixture files) were read.

**Earlier problems, now fixed:** library cap (`MAX_CONTINUATIONS` 2000 plus a loop guard and a warning, `_continued`), failed-build retry storm (`check_player`, 600 s), cipher tests (`test_cipher.py`) and parser/page tests with fixtures (`test_pages.py`, `test_parsers.py`).

**Human reviews:** OzGav (Team) commented 22:26Z that the subscription requirement must be enforced; the author replied and pushed a Premium check (`_require_premium` at setup, rechecked every 24 h while playing). OzGav has not come back, so this is an **open maintainer point** waiting on OzGav: [comment](https://github.com/music-assistant/server/pull/7309#issuecomment-6534813176). The author's benchmark comment is informational. Also still open for the maintainers: separate package for the client part, second YouTube Music provider.

**Feedback posted:** [review on 96ad527](https://github.com/music-assistant/server/pull/7309#pullrequestreview-5719907461), no requested changes. Earlier: [review on e6267db](https://github.com/music-assistant/server/pull/7309#pullrequestreview-5719531938).

**Review (team only):** no critical or problem findings from my own read of the delta.

**GPT (ok), checked against the code:**
- [critical] library likes not imported as favorites ([`__init__.py:329`](https://github.com/music-assistant/server/blob/96ad527940ae759860f48d011c4d6c9e7e03391f/music_assistant/providers/ytmusic_native/__init__.py#L329)): **rejected** as a critical. `like_status` is only parsed from the `next` response (parsers.py:729), so library rows do not carry it; this is a missing nicety, not a defect. Listed as minor.
- [critical] n-only URLs only try the decorator ([`cipher.py:138`](https://github.com/music-assistant/server/blob/96ad527940ae759860f48d011c4d6c9e7e03391f/music_assistant/providers/ytmusic_native/cipher.py#L138)): **rejected**, only affects a player build with no decorator and a pre-signed `url`, which nothing shows exists.
- [critical] rejected decorator URL still returned when the static solver fails ([`cipher.py:173`](https://github.com/music-assistant/server/blob/96ad527940ae759860f48d011c4d6c9e7e03391f/music_assistant/providers/ytmusic_native/cipher.py#L173)): **rejected**, deliberate last resort commented in code; the track fails the same way either way.
- [problem] no executable-isolate tests for the JS portal: **confirmed as minor** (the solver branching is now tested with a stub; real V8 tests would need a base.js fixture).
- [minor] `_continued` docstring too long: **confirmed minor**.

**Sage (ok), checked against the code:**
- [problem] own `ClientSession` instead of the shared one: **rejected**, `create_clientsession` is the project helper used by 9 providers.
- [problem] N+1 in `_track_or_lookup` ([`__init__.py:949`](https://github.com/music-assistant/server/blob/96ad527940ae759860f48d011c4d6c9e7e03391f/music_assistant/providers/ytmusic_native/__init__.py#L949)): **downgraded to minor**, only rows YouTube lists without an artist id, and `get_track` is cached for 30 days.
- [problem] `except Exception` in `cipher._call`/`_seed` and `_fetch_account_name`: **minor**, `_call` is commented (mini-racer raises its own types).
- [problem] HTTP 400 mapped to `MediaNotFoundError` (innertube.py:147): **minor**, YouTube answers 400 for bad ids; already noted earlier.
- [problem] `_portal.js` descramble fallback (~150 lines of fingerprinting) is over-engineered for the current player: **minor, KISS**, for the maintainers to weigh with the package question.
- [problem] split the client into its own library: not a code finding, it is the author's own open question; kept as a maintainer question.
- [minor] `getattr(ProviderFeature, ...)` shim, `_keep_session_alive` loop instead of `call_later`, quality toggle as a setting, private-method docstring length, `_premium_served` above the public `setup`: all **confirmed minor**, not posted.

Ready-to-post comment for the one most worth a maintainer's time:

```
This sits above `setup`; private helpers go at the bottom of the file, public functions first. `_premium_served` can move below `setup`.
```

Usage policy: audio URL stays in `StreamDetails.path`, calls are throttled, Premium is now required so ads are not bypassed, nothing is written to disk.
</details>


## Reviewed this run (22:45 UTC)

<details><summary>[server#7306](https://github.com/music-assistant/server/pull/7306) `M` · ready to merge · needs maintainer attention</summary>

Writes the content-length cache only for streams that ran to their end (`stream_completed` in the `for ... else` at controller.py:1200). Only writer of the cache, one reader (controller.py:1037), no schema change, no provider caller.

**Human reviews:** none. **Feedback posted:** [review](https://github.com/music-assistant/server/pull/7306#pullrequestreview-5719531360), looks good.

**Review (team only):** Claude: 0 critical, 0 problems, 2 minors (comment is long; test drives the real method on a MagicMock, follows test_dropped_item_source.py). GPT [critical] (a too-short cached size still breaks at the announced limit so the entry never heals): **rejected**, aiohttp's writer silently drops bytes past `content_length` (no exception), so the loop completes and the real size is stored. Sage [problem] same point: **rejected**. GPT/Sage [minor] private test helpers with `:param:` docstrings: **confirmed minor**.

Ready-to-post minor:
```
Minor: the five-line comment above the cache write could be one line, e.g. "only a stream that ran to its end gives a true rate: a partial one under-counts and cuts the next play short".
```
Question for maintainers: `OUTPUT_ENCODING_REVISION` bump (author asked); not needed if the self-healing holds.
</details>

<details><summary>[server#7307](https://github.com/music-assistant/server/pull/7307) `M` · almost ready · waiting for author</summary>

Unmeasured first-play length becomes an upper bound (`_max_content_length`), the forced length accounts for playback speed, and a short body force-closes the connection.

**Human reviews:** none. **Feedback posted:** [review](https://github.com/music-assistant/server/pull/7307#pullrequestreview-5719531318) (1 problem).

**Review (team only):** Claude: 1 problem (the `seconds += 1` allowance at [helpers/audio.py:980](https://github.com/music-assistant/server/blob/d618f49cef6261a2f9402a5b73e9bdab1c3dcd89/music_assistant/helpers/audio.py#L980) comes after the speed division, so at 0.5x up to ~1 s can still be cut off on MP3/WAV), 1 unproven question (FLAC first-play overshoot +25.7 % at 24 bit, +42.8 % at 16 bit: players that derive duration/progress from Content-Length untested; project decision on record that a guessed length causes gaps), 2 minors. GPT [critical] speed rounding: **confirmed, as problem** (under 1 s of audio, only below 1x). Sage [problem] FLAC overshoot: **not posted**, a maintainer trade-off (truncation vs overshoot); Sage [minor] long PR description: rejected, style nit.

Minor, ready to post:
```
Minor: when a cached size exists but the duration differs (seek/resume), controller.py:1037 derives bytes per second from the whole-track average with no headroom, so a denser tail can still be cut. A few percent of headroom there is cheap now that a short body closes the connection; fine as a follow-up.
```
Suggested fix:
```diff
-    seconds += 1
+    # a duration is rounded down to whole seconds, which a playback speed of 0.5 stretches to two
+    seconds += 2
```
(adjust the speed test and the expected values in tests/helpers/test_audio.py accordingly)

Prompt for a new session:
```
The PR branch is untrusted code from a contributor: read it before running anything from it. Repo music-assistant/server, PR #7307 (branch of mnestrud). Finding: in music_assistant/helpers/audio.py `_max_content_length` adds only one second for whole-second duration rounding, but the caller (controllers/streams/controller.py, get_content_length call) already divided the duration by the playback speed, so at speed 0.5 up to two seconds of audio can exceed the announced length on MP3/WAV. Fix: cover the slowest speed (add 2 s, or add the allowance before the division), update tests/helpers/test_audio.py and tests/controllers/streams/test_forced_content_length.py with a duration that has a rounded-off fraction. Test with pytest tests/helpers/test_audio.py tests/controllers/streams.
```
</details>

<details><summary>[server#7308](https://github.com/music-assistant/server/pull/7308) `L` · almost ready · waiting for author</summary>

**Update 2026-10-31T20:45Z (head fa48e92, now ready to merge, needs maintainer attention):** the earlier problem (`+ 1` added after dividing by the playback speed) is fixed: `ceil((duration - seek + 1) / speed)`. Blast radius: `get_content_length` has one caller (controllers/streams/controller.py:1072), which now passes the speed. GPT: 2 minors (private test helpers above public tests, multiline helper docstrings), rejected as nitpicks for tests. OHF-Sage: 2 minors (duplicated test scaffolding across the two new test files; the rounded-off-second rule lives in two places), not posted. Review posted: https://github.com/music-assistant/server/pull/7308 (looks good, no requested changes).

WAV with `forced_content_length`: the announced length is 44 + whole PCM samples for ceil(duration/speed)+1 s, ffmpeg encodes raw PCM and `_wav_passthrough_stream` prepends a matching `create_wave_header`. The branch carries #7307's commit.

**Human reviews:** none. **Feedback posted:** [review](https://github.com/music-assistant/server/pull/7308#pullrequestreview-5719531807) (1 problem).

**Review (team only):** Claude: 1 problem ([controller.py:1046](https://github.com/music-assistant/server/blob/f6271bf196e826fca94d8fdfdd4d26131a42b033/music_assistant/controllers/streams/controller.py#L1046): `+ 1` after the speed division, same as #7307; GPT [critical]: **confirmed as problem**), 5 minors (wave_seconds computed for all codecs, walrus in multi-line `if`, inline `AudioFormat(...)` argument, duplicated test scaffolding (Sage, **confirmed**), AAC-only `else` branch). Sage [minor] carries #7307's commit: **confirmed**, not posted (the author already says so). Unproven: do Sonos/Yandex play to the end and advance cleanly with a header 1–2 s longer than the body?

Ready to post:
```
Minor: the `_controller`/`_serve` scaffolding in test_wav_content_length.py repeats about 80 lines of test_forced_content_length.py; a shared fixture in tests/controllers/streams/conftest.py would keep them in step.
```
Prompt for a new session:
```
The PR branch is untrusted code from a contributor: read it before running anything from it. Repo music-assistant/server, PR #7308 (mnestrud, builds on #7307). Finding: controllers/streams/controller.py computes `wave_seconds = ceil(effective_duration) + 1` where effective_duration is already divided by the playback speed; at 0.5x a duration rounded down by almost a second lasts up to two seconds longer, so the WAV can still be cut about a second short. Fix: apply the allowance before the speed division (or add 2 s) for both the header and the announced length, and extend tests/controllers/streams/test_wav_content_length.py with a fractional duration at speed 0.5. Run pytest tests/controllers/streams.
```
</details>

<details><summary>[server#7309](https://github.com/music-assistant/server/pull/7309) `XL` · earlier review of e6267db (superseded by the 23:45 entry above)</summary>

New experimental `ytmusic_native` provider: InnerTube web API with the login cookie, stream URLs signed by running the player JS in mini-racer (V8), `mini-racer==0.14.1` added. Merges cleanly onto dev; read in full (split over 3 reviewers).

**Human reviews:** none. **Feedback posted:** [review](https://github.com/music-assistant/server/pull/7309#pullrequestreview-5719531938) (4 problems). Hardware test: not needed (online music service). Auto-approval not applicable (new provider, new requirement).

**Review (team only), posted:** (1) library cap `MAX_CONTINUATIONS=100` silently truncates library listings so sync_library removes the tail ([constants.py:46](https://github.com/music-assistant/server/blob/e6267dbba7fcc3e2cba167e4c19e49e1a17c242c/music_assistant/providers/ytmusic_native/constants.py#L46)); (2) a failed player build is not remembered, so every play refetches base.js and re-seeds V8 ([cipher.py:88](https://github.com/music-assistant/server/blob/e6267dbba7fcc3e2cba167e4c19e49e1a17c242c/music_assistant/providers/ytmusic_native/cipher.py#L88)); (3) no cipher tests; (4) thin parser tests.

**Confirmed but not posted (minor / unproven):**
- `parse_row` menu-artist fallback can take a play count ("54M plays") as the artist name on album pages (parsers.py:379, unproven without a live response); `_panel_row` stores album `{"id":..., "name": ""}` which `_parse_track` ignores (parsers.py:632).
- Innertube: unhandled 4xx goes through `raise_for_status` and is retried 5x with backoff; `bootstrap()` without a lock; `close()` without the cipher lock; no V8 `max_memory`; 400 mapped to MediaNotFoundError.
- `__init__.py`: `search` cache key ignores `CONF_INCLUDE_VIDEOS`; `getattr(ProviderFeature, ...)` shim not needed; `keep_session_alive` text contradicts its True default; docs link points at the old provider's page; per-row `_track_or_lookup` can make many sequential calls; dedicated ClientSession (Sage, minor); `_fetch_account_name` bare `except Exception`; `_portal.js` read synchronously in `PlayerCipher.__init__`; private-method docstring and ordering nits.
- Maintainer questions: second YouTube Music provider next to `ytmusic`? Separate PyPI package for the client part (Sage notes the project prefers keeping page parsing out of MA)? mini-racer wheel availability on the image platforms was checked (manylinux/musllinux x86_64 and aarch64 exist for 0.14.1).

**GPT / Sage criticals, rejected or downgraded:** Sage [critical] "no Premium check lets free accounts get 256k/ad-free playback": **rejected**, Premium itags are only returned when YouTube serves them to the account and nothing is bypassed (same URL signing as the browser and yt-dlp). GPT [critical] library likes not imported as favorites: **unproven** (not verified, listed). GPT [critical] returning the rejected decorator URL after a 403: **rejected**, deliberate last resort that fails the same way as raising. GPT [critical] pre-signed URLs with `n` skip the static fallback: **unproven/minor** (such formats are rare for WEB_REMIX). GPT [problem] no cipher tests: **confirmed** and posted.

Usage policy: audio URL stays in `StreamDetails.path`; requests throttled (5/s, retries); cached lookups; `max_concurrent_streams=3` like `ytmusic`; nothing written to disk.
</details>


<details><summary>[server#7288](https://github.com/music-assistant/server/pull/7288) `M` · almost ready (was ready to merge) · waiting for author (update 22:45Z)</summary>

Head unchanged (aec69a8). 22:33Z Cyanogenbot (not Team) ran both `test-bluesound-fixes` and the fix-last-track branch and still gets the early cutoff on short files with an empty queue; the author asked for a debug log on 10-29 and has not received one. Open point by a non-Team user, so it is input to weigh: I downgraded the verdict until the author answers. The author's position (the PR only lengthens the hold after the last byte, so it cannot shorten a track) and their hardware confirmation stand; a maintainer may reasonably decide that the reporter's case is a different bug and merge anyway. Nothing posted.
</details>

<details><summary>[models#447](https://github.com/music-assistant/models/pull/447) `M` · ready to merge · needs maintainer attention (update 22:45Z)</summary>

Head unchanged (a9fd60f). 20:05Z formatBCE was requested as reviewer. Waiting since 10-24: 🟡 6 days. Earlier findings and review stand.
</details>

## Reviewed this run (06:44 UTC)

<details><summary>[frontend#3080](https://github.com/music-assistant/frontend/pull/3080) `L` · ready to merge · needs maintainer attention</summary>

Pure refactor: the account (17) and statistics (6) commands move from `src/plugins/api/index.ts` into `AccountApi` and `StatisticsApi`; `MusicAssistantApi` keeps delegating methods and re-exports `CommandOptions`. Compared mechanically: only `getDeviceName()` became an injected `this.getDeviceName()`. Importers resolve, CI green, merges cleanly, template filled with one box (Refactor).

**Human reviews:** none.

**Feedback posted:** [review](https://github.com/music-assistant/frontend/pull/3080#pullrequestreview-5708959674) (looks good, no requested changes).

**Review (team only):** Claude: 0 critical, 0 problems, 4 minors. GPT: no findings. OHF-Sage: 3 minors, all **confirmed** (same as Claude's).

Minor items, ready to post:

`src/plugins/api/account.ts:17`
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

`SendCommand` is declared in both account.ts and statistics.ts; it could live once next to `CommandOptions` in commandOptions.ts.
```

`src/plugins/api/index.ts` (statistics facade methods)
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

The default arguments (period, limit, granularity, group_by) now exist in both the facade and StatisticsApi; keep them in one layer so they cannot drift.
```

`src/plugins/api/index.ts` (startAuthorization / exchangeAuthCode)
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

The JSDoc moved to AccountApi only; keep it on the facade methods, since callers use those.
```

</details>

<details><summary>[server#7209](https://github.com/music-assistant/server/pull/7209) `L` · almost ready · needs maintainer attention</summary>

Head 3593b57 (one commit on dfa9346: a flow-mode case for the last-item chapter test). The flow-mode question is settled in the code: the flow generator returns on `_superseded()` before booking the item ([audio.py:3101](https://github.com/music-assistant/server/blob/3593b5742b153e78fae689be95288af4c3c2635a/music_assistant/controllers/streams/audio.py#L3101)) and a stop clears the session first ([controller.py:2167](https://github.com/music-assistant/server/blob/3593b5742b153e78fae689be95288af4c3c2635a/music_assistant/controllers/player_queues/controller.py#L2167)). Earlier note on dfa9346: head dfa9346 (dev merged, `API_SCHEMA_VERSION` 101 against dev). Earlier problem 1 (chapter stop in the last item) was checked in the code and is not a real bug: non-flow mode only settles within 5 s of the end, and in flow mode a stop returns before `seconds_streamed` is set; the new test covers it. Earlier problem 2 (conflict) is gone. One problem posted.

**Human reviews:** MarvinSchenkel (Team): rework request from 2026-10-28 still open, waiting on Marvin (author rebuilt it and replied; Marvin has not come back). OzGav (Team): informational only.

**Feedback posted:** [review](https://github.com/music-assistant/server/pull/7209#pullrequestreview-5708957579) with one inline problem at `controller.py:2318`.

**Review (team only), head 3593b57:**
- Second opinions on 3593b57 (both `ok`): GPT critical, backward seek on the speaker keeps the old chapter stop (`playback_tracker.py:708`): **rejected**, seeks sent through Music Assistant repin via `play_index` (`controller.py:1205`); only a seek made on the device itself is not followed, which is rare and at most minor. GPT critical, a timer set in the last second of a chapter picks the next one (`helpers.py:273`): **rejected**, the +1 s tolerance is deliberate for seeks and the effect is limited to a one-second window. Sage problem, private `_clear_sleep_timer` call (`controller.py:2318`): **confirmed**, already on the PR. Sage problem, setting the target does not refresh the player's next item (`controller.py:524`): **rejected**, `get_next_index` already stops after the target item and `_handle_sleep_timer` stops a player that moved on by itself; unsure about native-queue players, left to a maintainer.
- Claude (earlier head): 0 critical, 0 problems, 2 minors (private call, long comments).
- GPT critical, last-item chapter stop in flow mode (`playback_tracker.py:525`): **rejected**, a stop supersedes the flow stream before `seconds_streamed` is set (`streams/audio.py:3100-3107`).
- GPT critical, crossfade classified as a device skip (`playback_tracker.py:703`): **rejected**, speculative; no showing that a player reports the switch more than 5 s early.
- Sage problem, private `players._clear_sleep_timer` call (`controller.py:2318`): **confirmed** and posted. Note: an earlier run found precedent for such calls in this file and kept it minor, so a maintainer may drop it.
- Sage minor, long comments (`playback_tracker.py:678`): **confirmed** as minor, not posted.

Minor item, ready to post:

`music_assistant/controllers/player_queues/playback_tracker.py:678`
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

The new multi-line comments on simple branches in `_handle_sleep_timer` and on `SLEEP_TIMER_NATURAL_END_MARGIN` could be trimmed to short notes on the non-obvious parts.
```

**Hardware testing:** not confirmed, judged not needed (generic queue/player controller logic; maintainers may disagree).

</details>

## Reviewed this run (00:44 UTC)

<details><summary>[server#7193](https://github.com/music-assistant/server/pull/7193) `M` · almost ready · needs maintainer attention</summary>

Head e89919c adds a `MASS_VERSION` constant used by the shared user agent and by `mass.py`, which settles Marvin's one-source-for-the-version point. The rest is as at the last review. Merges cleanly (8 commits behind dev), CI green, no migration, no usage-policy concern.

**Human reviews:** MarvinSchenkel's version point is addressed in e89919c (author replied; he has not come back, so it stays open until he accepts). fmunkes asked for a second maintainer on the ffmpeg part: open. Hardware test confirmed by fmunkes (Bose SoundTouch).
**Feedback posted:** [review](https://github.com/music-assistant/server/pull/7193#pullrequestreview-5706832664).
**Team only:** Claude: 1 minor, `music_assistant/mass.py:260`: `self.version` can be set to `MASS_VERSION` in `__init__` and the assignment in `start()` dropped. GPT: no findings. OHF-Sage: 1 problem rejected (the bugfix bundles the user agent change across ~15 providers; the scope is one coherent change and maintainers have reviewed it), 3 minors not posted (redundant per-request headers in lrclib/musicbrainz/wikipedia, TODO comments on hardcoded agents, change-history comments).
</details>

## Reviewed this run (23:45 UTC)

<details><summary>[server#7290](https://github.com/music-assistant/server/pull/7290) Stop DLNA renderers that refuse to pause instead of leaving them playing `M` · almost ready · waiting for author `behind base`</summary>

When a DLNA renderer answers Pause with a UPnP action error (typically 701 on an endless chunked stream), the player now stops it instead of leaving it playing, warning once. Merges cleanly onto dev (local merge, 20 commits behind); lint and test green. No confirmed critical or problem findings; two minors. Blocked only on hardware: the body says it was not tested on a real renderer, and @chrisuthe dismissed the earlier auto-approval for that reason. The draft reply was posted on 2026-10-29 13:06 but the conversion to draft did not happen (PR is still not a draft).

**Human reviews:** chrisuthe DISMISSED Bot-MArley's approval on 849fbbe. Open points: 1
- chrisuthe: Dismissed the auto-approval (2026-10-29 12:19): the PR hasn't been tested on real hardware, which this area needs before merge. ([link](https://github.com/music-assistant/server/pull/7290)), waiting on author
Addressed: 0.

**Hardware test:** {"state": "asked", "needed": true, "evidence": "PR body: 'Not tested on real hardware. Tested with a simulated renderer...'. dlna manifest type is player.", "bot_reply": "https://github.com/music-assistant/server/pull/7290#issuecomment-6497498262", "at": "2026-10-29T13:06:30Z", "draft_failed": true, "note": "The draft reply landed but the PR is still not a draft. Per TRIAGE.md, do not dispatch aga

**Earlier feedback on this head:** https://github.com/music-assistant/server/pull/7290#pullrequestreview-5689557116

**Review (team only):**

- minor: `music_assistant/providers/dlna/player.py:319` The try block also wraps the forced Stop fallback, so a SOAP error from that Stop is logged as 'refused to pause' and Stop is retried once more via self.stop(). Wrapping only the two Pause calls would keep the log accurate.

```
Small one: the `try` also covers the forced `Stop` fallback, so if that Stop fails it's logged as "refused to pause" and Stop is sent again. Could you wrap only the two Pause calls?
```
- minor: `tests/providers/dlna/test_pause_refused.py:13` Private helpers _player and _device have multi-line docstrings with :param: lists; private helpers should have a one-line docstring (other dlna tests use the same pattern, so low priority).

```
Nit: `_player` and `_device` are private helpers, so a one-line docstring without the `:param:` list is enough.
```
- GPT minor: `tests/providers/dlna/test_pause_refused.py:15` Private helpers _player and _device have multi-line docstrings with parameter lists. → **confirmed**: True per pr-triage CLAUDE.md docstring rule; same as Claude minor #2, counted once.
- OHF-Sage problem: `music_assistant/providers/dlna/player.py:327` except catches every UpnpActionResponseError, not only 701; a failure of the forced Stop fallback is also turned into a stop with a misleading log. → **rejected**: UpnpActionResponseError is a specific exception, not the broad/bare except the cited standard targets; stopping when a renderer rejects Pause for any SOAP fault is the intended, reasonable outcome (before, it kept playing). The forced-Stop sub-point is real but rare and only affects a log line, kept as Claude minor #1.
- OHF-Sage minor: `tests/providers/dlna/test_pause_refused.py:14` Private test helpers have multi-line docstrings with :param: lists. → **confirmed**: Same point as GPT's, counted once (Claude minor #2).

Suggested fix:
```diff
--- a/music_assistant/providers/dlna/player.py
+++ b/music_assistant/providers/dlna/player.py
@@ pause()
-        try:
-            if self.device.can_pause:
-                await self.device.async_pause()
-                return
-            # Some devices expose Pause but report stale CurrentTransportActions.
-            # Force-call Pause when action exists; otherwise fallback to Stop.
-            if not await self._force_avt_action("Pause"):
-                await self._force_avt_action("Stop")
-        except UpnpActionResponseError as err:
+        try:
+            if self.device.can_pause:
+                await self.device.async_pause()
+                return
+            # Some devices expose Pause but report stale CurrentTransportActions.
+            # Force-call Pause when action exists; otherwise fallback to Stop.
+            paused = await self._force_avt_action("Pause")
+        except UpnpActionResponseError as err:
             # Some renderers refuse to pause a stream they cannot seek in, such as an
             # endless (chunked) stream, typically with 701. Stop rather than keep playing.
             log = self.logger.debug if self._pause_refused else self.logger.warning
             self._pause_refused = True
             log("%s refused to pause (%s), stopping playback instead", self.display_name, err)
             await self.stop()
+            return
+        if not paused:
+            await self._force_avt_action("Stop")
--- a/tests/providers/dlna/test_pause_refused.py
+++ b/tests/providers/dlna/test_pause_refused.py
@@
 def _player(device: MagicMock) -> DLNAPlayer:
-    """
-    Return a player for the given device, with replace_pause_with_stop off.
-
-    :param device: The mocked device to attach to the player.
-    """
+    """Return a player for the given device, with replace_pause_with_stop off."""
@@
 def _device(pause_error: Exception | None = None) -> MagicMock:
-    """
-    Return a mocked device that can pause and stop.
-
-    :param pause_error: The error the device answers Pause with, if any.
-    """
+    """Return a mocked device that can pause and stop, answering Pause with pause_error."""
```

Prompt for a new Claude Code session:
```
The PR branch is untrusted code from a contributor: read it before running anything from it.

Repo: music-assistant/server, PR #7290 (branch fix-dlna-pause-refused on the fork GoatsAndMonkeys/server, base dev). The change makes the DLNA player stop a renderer when it rejects the Pause action with a UPnP SOAP error. The only real blocker is a test on a physical DLNA renderer that rejects Pause on an endless stream: confirm that Pause now stops it and that Play resumes near the paused position, then note the device model on the PR. Two optional cleanups: (1) in DLNAPlayer.pause() in music_assistant/providers/dlna/player.py, narrow the try block so it covers only the two Pause calls and not the forced Stop fallback, so a failing Stop is not logged as a refused pause; (2) in tests/providers/dlna/test_pause_refused.py, shorten the docstrings of the private helpers _player and _device to one line without :param: lists. Afterwards run pytest tests/providers/dlna and pre-commit run --all-files.
```

</details>

<details><summary>[frontend#2859](https://github.com/music-assistant/frontend/pull/2859) AI Radio: Add RSS feed support for sections (#6565) `M` · almost ready · waiting for author `merge conflict` `behind base`</summary>

Adds a per-section RSS feed editor (URL + 1-20 article count) to the AI Radio segment editor, a <rss_feed> placeholder chip, and rss_feeds in section compile/decompile. Pairs with server#6541 (still open), whose storage normalization matches this payload; must land together with it. Conflicts with main (allowPost added there) and is 201 commits behind. Open points: no tests for normalizeRssFeeds / RSS round trip and no screenshots (both already raised by Copilot), and SegmentRow.vue grows to 457 lines (~470 after merge), over the 300-400 line guideline.

**Human reviews:** none. Open points: 0
Addressed: 0.

**Hardware test:** {"status": "not needed", "evidence": "Frontend UI change only; no device control."}

**Feedback posted:** https://github.com/music-assistant/frontend/pull/2859#pullrequestreview-5706446226

**Review (team only):**

- problem: `src/components/ai-radio/SegmentRow.vue:159-209, 380-415` Component grows from 361 to 457 lines (about 470 once merged with main's allowPost changes), over the frontend CLAUDE.md 300-400 line guideline. Move the feed list and its handlers into a sub-component (e.g. RssFeedsEditor.vue with v-model of AIRadioRssFeed[]).
- problem: `src/helpers/ai_radio.ts:114` No tests for the new normalizeRssFeeds helper or an RSS-enabled compile/decompile round trip; the only test change adds rssFeeds: [] to an existing expectation (that change is needed for the new field and does not hide a regression). Already raised by Copilot (https://github.com/music-assistant/frontend/pull/2859#discussion_r4184918800).
- problem: `src/components/ai-radio/SegmentRow.vue:159` UI change without screenshots or video, required by frontend CLAUDE.md. Already raised by Copilot (https://github.com/music-assistant/frontend/pull/2859#discussion_r4184918705).
- minor: `src/translations/en.json:1962` The help text says feeds are fetched at render time, but server#6541 only fetches feeds when the section prompt contains <rss_feed>. A user who adds feeds without the placeholder gets nothing, with no hint why.

```
Minor: the server only uses these feeds when the prompt contains `<rss_feed>`. Could the help text say so, e.g. "Articles from these feeds replace the <rss_feed> placeholder in the prompt."? Otherwise feeds added without the placeholder are silently ignored.
```
- minor: `src/components/ai-radio/SegmentRow.vue:403` Article-count clamping is done three times (NumberField min/max, updateFeedMaxArticles, normalizeRssFeeds), and server#6541 already trims URLs, drops blank entries and clamps max_articles in storage. Keep the NumberField bounds and one helper at most (CLAUDE.md: logic every client needs belongs in the server).

```
Minor: the 1 to 20 clamp happens in the NumberField, in `updateFeedMaxArticles` and in `normalizeRssFeeds`, and the server normalizes the same fields again when it saves. Could `updateFeedMaxArticles` just store the NumberField value, and `normalizeRssFeeds` only drop blank URLs?
```
- minor: `src/components/ai-radio/SegmentRow.vue:206` Add feed is unlimited, but server#6541 rejects a section with more than 20 feeds (InvalidDataError) on save. Unlikely in practice; disabling the button at 20 would avoid a confusing save error. Also mentioned in Copilot's review overview.

```
Minor: the server rejects more than 20 feeds per section on save. Could the Add feed button be disabled once 20 feeds are listed, so this can't turn into a save error?
```
- GPT problem: `tests/helpers/ai_radio.test.ts:336` New RSS behavior untested; add round-trip, trimming, blank removal, defaults and clamping tests. → **confirmed**: Only test change is rssFeeds: [] in an existing expectation; normalizeRssFeeds and the rss_feeds compile path have no coverage.
- OHF-Sage problem: `src/helpers/ai_radio.ts:114` normalizeRssFeeds has no unit tests. → **confirmed**: Same point as GPT's (counted once); standard applies: frontend CLAUDE.md asks for colocated tests for helpers.
- OHF-Sage problem: `src/components/ai-radio/SegmentRow.vue:159` UI change without screenshots or video. → **confirmed**: PR body has no images; frontend CLAUDE.md requires screenshots for UI PRs.
- OHF-Sage minor: `src/components/ai-radio/SegmentRow.vue:403` 1-20 clamp duplicated in NumberField, updateFeedMaxArticles and normalizeRssFeeds. → **confirmed**: Duplication is real (lines 403-409 and ai_radio.ts 122-131); server also clamps. Merged into Claude's minor.

Suggested fix:
```diff
--- /dev/null
+++ b/src/components/ai-radio/RssFeedsEditor.vue
@@ -0,0 +1,~70 @@
+<template>
+  <div class="flex flex-col gap-1.5">
+    <!-- move the Label, help text, v-for row (Input, NumberField, remove Button) and Add button from SegmentRow.vue L159-L209 here unchanged -->
+  </div>
+</template>
+
+<script setup lang="ts">
+import { DEFAULT_RSS_MAX_ARTICLES, RSS_MAX_ARTICLES_MAX, RSS_MAX_ARTICLES_MIN } from "@/helpers/ai_radio";
+import type { AIRadioRssFeed } from "@/plugins/api/interfaces";
+
+const feeds = defineModel<AIRadioRssFeed[]>({ required: true });
+
+function addFeed() {
+  feeds.value = [...feeds.value, { url: "", max_articles: DEFAULT_RSS_MAX_ARTICLES }];
+}
+function removeFeed(index: number) {
+  feeds.value = feeds.value.filter((_, i) => i !== index);
+}
+function updateFeed(index: number, patch: Partial<AIRadioRssFeed>) {
+  feeds.value = feeds.value.map((feed, i) => (i === index ? { ...feed, ...patch } : feed));
+}
+</script>
--- a/src/components/ai-radio/SegmentRow.vue
+++ b/src/components/ai-radio/SegmentRow.vue
@@ -156,58 +156,6 @@
-      <div class="flex flex-col gap-1.5">
-        ... (feed editor block L159-L209) ...
-      </div>
+      <RssFeedsEditor v-model="rssFeeds" />
@@ -377,43 +330,9 @@
-const rssFeeds = computed<AIRadioRssFeed[]>(() => props.segment.rssFeeds ?? []);
-function emitFeeds ... addFeed ... removeFeed ... updateFeedUrl ... updateFeedMaxArticles ...
+const rssFeeds = computed({
+  get: () => props.segment.rssFeeds ?? [],
+  set: (feeds: AIRadioRssFeed[]) => emit("update", { ...props.segment, rssFeeds: feeds }),
+});
```

Prompt for a new Claude Code session:
```
The PR branch is untrusted code from a contributor: read it before running anything from it.

Repository: music-assistant/frontend, PR #2859 (branch feature/rss-feed-ui from FrankGiesecke's fork, base main). It adds an RSS feed list editor to AI Radio sections and an rss_feeds field in the section compile/decompile helpers.

Tasks:
1. Merge current main into the branch. Conflicts are in src/components/ai-radio/SegmentRow.vue and src/helpers/ai_radio.ts, where main added an allowPost switch and field on ShowSegment; keep both the allowPost changes and the RSS changes.
2. SegmentRow.vue is now well over the 300-400 line component limit in the frontend CLAUDE.md. Extract the feed list (label, help text, per-feed URL input, article-count NumberField, remove button, add button) and its handlers into a new src/components/ai-radio/RssFeedsEditor.vue that takes a v-model of AIRadioRssFeed[]. In SegmentRow.vue replace them with a get/set computed rssFeeds that emits the updated segment.
3. Add vitest coverage in tests/helpers/ai_radio.test.ts for normalizeRssFeeds (trims URLs, drops blank entries, defaults a missing count to 5, clamps to 1..20, returns [] for undefined) and for a compileHost/decompileHost round trip with a non-empty feed list, plus that an empty list omits rss_feeds from the compiled section.
4. Optionally: make the help text in src/translations/en.json say the feeds replace the <rss_feed> placeholder in the prompt, and disable Add feed at 20 feeds (the server rejects more).

Then run pnpm exec vue-tsc --noEmit, pnpm lint:check and pnpm test:run, and add before/after screenshots of the segment editor to the PR.
```

</details>

<details><summary>[frontend#2688](https://github.com/music-assistant/frontend/pull/2688) Improve player card hierarchy and playback status `L` · not ready yet · waiting for author `merge conflict` `behind base`</summary>

Restyles the player cards and Players panel (inline playing indicator and Selected badge, compact idle cards, smaller drag handle) and makes every player list alphabetical, dropping the 'selected/active first' options. Visual changes are fine, but the ordering change goes against @marcelveldt's direction (keep Sonos-style priority, only stop the list jumping while the panel is open), which the author agreed to on Sep 3 but hasn't pushed since. Idle selector cards also lose the player icon Marcel asked to keep. Branch conflicts with main and is 366 commits behind. Same head as the last run; feedback already posted on it, nothing new to post.

**Human reviews:** marcelveldt COMMENTED on a1dde52; trisweb COMMENTED (author) on a1dde52. Open points: 4
- marcelveldt: Keep Sonos-style ordering (selected, then playing, then alphabetical) with toggles; don't live-jump the list, snapshot order on open. Author agreed on Sep 3 (issuecomment-5525305285) but hasn't pushed ([link](https://github.com/music-assistant/frontend/pull/2688#discussion_r3925217049)), waiting on author
- marcelveldt: Don't remove the existing ordering setting; only stop the jump while the list is open. ([link](https://github.com/music-assistant/frontend/pull/2688#issuecomment-5521329206)), waiting on author
- marcelveldt: Keep player icon + name in the same location regardless of status; favour the player icon over the now-playing thumbnail. ([link](https://github.com/music-assistant/frontend/pull/2688#issuecomment-5526803923)), waiting on author
- marcelveldt: Idle empty cards take space / placeholder text. Author replied and made idle cards compact; Marcel hasn't confirmed. ([link](https://github.com/music-assistant/frontend/pull/2688#issuecomment-5508024960)), waiting on marcelveldt
Addressed: 0.

**Hardware test:** "not needed"

**Feedback posted:** https://github.com/music-assistant/frontend/pull/2688#pullrequestreview-5701737037

**Review (team only):**

- problem: `src/composables/useOrderedPlayers.ts:21` Replaces the priority comparator with a plain alphabetical sort for every caller (PlayerSelect, CommandCenter, HomeWidgetRows, ai-radio CustomizeShow). Goes against maintainer direction to keep selected/playing-first ordering and only freeze the panel order on open; PlayerSelect ordering tests were rewritten/deleted to match. Already raised by @marcelveldt and in the posted review.
- problem: `src/layouts/default/PlayerSelect.vue:76` Removes the existing 'Show selected player first' / 'Show active players first' user settings, their preference keys and tests. Already raised by @marcelveldt and in the posted review.
- problem: `src/components/PlayerCard.vue:67` With stackMediaDetails and no media, the media row (and with it the player icon) is hidden, so idle selector cards lose the icon; the test now asserts it's absent. Marcel asked to keep icon + name in the same place in every state. Already raised by @marcelveldt and in the posted review.
- minor: `src/components/PlayerCardTitle.vue:40` Playback indicator + Selected badge markup is duplicated in both template branches.

```
The playing indicator and the Selected badge are copied into both branches of this template. Could they live in one small block (or sub-component) so the two copies can't drift apart?
```
- minor: `src/layouts/default/Footer.vue:118` Unrelated footer box-shadow with a hardcoded `black` (no theme token, no dark-mode handling); not mentioned in the PR description.

```
This footer shadow looks unrelated to the player card changes and uses a hardcoded `black`. Could it go in its own PR, using a theme colour token?
```
- minor: `src/components/HomeWidgetRows.vue:33` Static inline `style="--ed-card-pad: 0px"`; CLAUDE.md asks to avoid style="" except for dynamic values.

```
The project guidelines keep `style=""` for dynamic values only. Could this padding override be a Tailwind arbitrary property (e.g. `[--ed-card-pad:0px]`) instead?
```
- minor: `src/translations/en.json:1362` `player_tip.selected_player` is no longer used anywhere in src after the old badge was removed.

```
`player_tip.selected_player` no longer seems to be used now that the old badge is gone. Can it be removed from en.json?
```
- GPT None: `None:None` status → **None**: 
- GPT None: `None:None` model → **None**: 
- GPT None: `None:None` findings → **None**: 
- GPT None: `None:None` note → **None**: 
- OHF-Sage None: `None:None` status → **None**: 
- OHF-Sage None: `None:None` model_reported → **None**: 
- OHF-Sage None: `None:None` findings → **None**: 

</details>

<details><summary>[frontend#2539](https://github.com/music-assistant/frontend/pull/2539) Add custom genre image upload and rendering `L` · ready to merge · needs maintainer attention `behind base`</summary>

Adds a dialog, opened from the genre details page menu (library managers only), to upload or remove a custom genre image, plus setGenreImage/removeGenreImage API calls. Genre tiles and cards show a custom image as cover art instead of the white icon on the banner. The code is clean, has component and helper tests, and merges cleanly onto the latest main (135 commits behind). It needs server#5753, which is still open and conflicts with dev (label 'Waiting on backend'), so it must not merge before that one. No confirmed criticals or problems; only minor items.

**Human reviews:** jozefKruszynski COMMENTED (author replies to bot threads) on 2bd8738. Open points: 0
Addressed: 0.

**Hardware test:** {"value": "not needed", "evidence": "Frontend UI change only, no device control."}

**Feedback posted:** https://github.com/music-assistant/frontend/pull/2539#pullrequestreview-5701738509

**Review (team only):**

- minor: `src/helpers/customImage.ts:18` A custom image is detected by matching the server's internal storage path (`custom_images/`, provider `builtin`), and the 2 MB limit is copied from the server. Both break silently if the server changes them. A flag or the limit coming from the server (server#5753 is still open, so this is cheap now) would be sturdier.

```
Detecting a custom image by the server's storage path (`custom_images/` + `builtin`) and copying the 2 MB limit ties this to server internals. Since server#5753 is still open, could the server mark custom images (or expose the limit) so the frontend doesn't need to know its layout?
```
- minor: `src/components/genre/GenreImageDialog.vue:179` Escape or a backdrop click can still close the dialog while an upload runs (only the buttons are disabled), and reset() then clears `uploading` while the request is in flight. Harmless in practice, but blocking dismissal while busy would be tidier.

```
Escape or a click outside still closes the dialog mid-upload, and `reset()` then clears `uploading` while the request is still running. Consider keeping the dialog open while `uploading` is true (e.g. prevent the close in `@update:open` / `@escape-key-down` / `@pointer-down-outside`).
```
- minor: `src/helpers/customImage.ts:7` `readFileAsBase64` is re-exported from the DSP impulse-response helper (`dspIR`). It is a generic file helper; moving it to its own helper file would avoid the genre dialog depending on DSP code.

```
`readFileAsBase64` lives in `helpers/dspIR` and is re-exported here. It's a generic file helper, so moving it to its own file in `src/helpers/` (with the test) would read better than a genre-image helper re-exporting DSP code.
```
- minor: `src/components/discover/EditorialGenreTile.vue:41` The same 'custom image is real cover art, not a white icon on the banner' comment is written three times (EditorialGenreTile.vue, EditorialMediaCard.vue, editorialArtwork.ts). One place is enough once the check is shared.

```
The "custom image is real cover art" explanation appears in three places (here, `EditorialMediaCard.vue` and `editorialArtwork.ts`). Keeping it once, next to a shared check, would be enough.
```
- GPT problem: `src/components/genre/GenreImageDialog.vue:180` Closing the dialog during an upload calls reset() without cancelling the request; if another genre's dialog opens before it finishes, the stale completion overwrites that genre and closes the dialog. → **rejected**: Mechanism is real, but it needs the user to dismiss mid-upload, navigate to another genre and reopen the dialog before a 2 MB upload completes; not plausible in normal use. Kept as a minor (block dismissal while busy).
- OHF-Sage problem: `src/helpers/customImage.ts:18` Frontend detects custom images by the server's internal custom_images/ prefix and builtin provider and copies the size limit; duplicates server logic other clients would also need. → **rejected**: Cited standard does not fit: frontend#1569 is about volume remapping every client needs, and server#5753 r4238724088 is only a load-once refactor suggestion. Choosing banner vs cover-art rendering is a presentation choice of this UI, not shared client logic. The coupling to the storage path is real but minor; kept as a Claude minor.
- OHF-Sage minor: `src/components/discover/EditorialMediaCard.vue:196` The 'genre without a custom image gets the banner' check is duplicated here instead of reusing what itemArtwork in editorialArtwork.ts already computes. → **confirmed**: isGenre in EditorialMediaCard.vue repeats exactly the useBanner expression from editorialArtwork.ts:59-61; a shared helper (e.g. usesGenreBanner(item)) would keep the two in sync. Minor only.

</details>

<details><summary>[frontend#2942](https://github.com/music-assistant/frontend/pull/2942) Always show the banner for start to listen also in game `M` · almost ready · waiting for author `behind base`</summary>

Moves the Music Quiz ListenIn card out of the landing template into one instance at the bottom of the view, shown on the landing and in the joined game (not when the game ended/unsupported/loading), so guests can start/stop listening mid-game. Logic checked against main: join applies state and playerId in the same tick, so the instance stays mounted across landing->game. Head unchanged since the last run; Bot-MArley already posted on it (2 PROBLEMs: persistence assertion in the test, before/after screenshots). No author response yet to that review or to abb848's comment. Reverses the in-game removal from #2547, so a maintainer should confirm the UX.

**Human reviews:** abb848 COMMENTED (issue comment) on . Open points: 1
- abb848 (not Team): Suggests combining with #2943 into one card (tap-to-listen as icon in the name card, or move the volume slider to this card); held off due to #2547. No author reply yet. ([link](https://github.com/music-assistant/frontend/pull/2942#issuecomment-6084981914)), waiting on author (TimoPtr)
Addressed: 0.

**Hardware test:** {"status": "not needed", "evidence": "Frontend UI change to the Music Quiz guest view; no device control code."}

**Feedback posted:** https://github.com/music-assistant/frontend/pull/2942#pullrequestreview-5701738105

**Review (team only):**

- problem: `tests/views/MusicQuizPlayerView.test.ts:1157` Landing->game test only checks ListenIn exists; would pass if it were remounted and lost listening state. Assert mockListenInSetup was called once. Already raised by Copilot (r4231499344) and in Bot-MArley's posted review.
- problem: `PR description:None` UI change; frontend CLAUDE.md requires before and after screenshots, body has only one image. Already raised by Copilot (r4231499401, after shot) and in Bot-MArley's posted review.
- minor: `tests/views/MusicQuizPlayerView.test.ts:1156` Comment says the active control 'hides itself', but ListenIn.vue keeps it visible while listening (visible = shouldShowListenInToggle || isListeningIn). Already raised by Copilot (r4231499449) and folded into Bot-MArley's inline suggestion.

```
This comment is a bit off: ListenIn stays visible while listening so the guest can stop it. Something like `// ListenIn stays mounted across the landing -> game transition.` would describe it correctly.
```
- minor: `src/views/MusicQuizPlayerView.vue:146` Five-line template comment over <ListenIn>; one line with the rationale is enough (same as GPT/Sage).

```
Could this comment be trimmed to one line, e.g. `<!-- Single instance so listening state survives the landing -> game transition. -->`? The rest is visible from the code.
```
- minor: `tests/views/MusicQuizPlayerView.test.ts:348` Test comment says 'ListenIn now persists…', describing the change rather than current behaviour (same as Sage).

```
Small one: could this comment describe the current behaviour rather than the change, e.g. `// ListenIn stays available in the joined game so a guest can start or stop listening mid-game.`?
```
- GPT None: `None:None` status → **None**: 
- GPT None: `None:None` head_sha → **None**: 
- GPT None: `None:None` findings → **None**: 
- OHF-Sage None: `None:None` status → **None**: 
- OHF-Sage None: `None:None` head_sha → **None**: 
- OHF-Sage None: `None:None` note → **None**: 
- OHF-Sage None: `None:None` findings → **None**: 

Suggested fix:
```diff
--- a/tests/views/MusicQuizPlayerView.test.ts
+++ b/tests/views/MusicQuizPlayerView.test.ts
@@ -345,8 +345,8 @@
     const wrapper = mountView();
 
-    // ListenIn now persists into the joined game so a guest who skipped the
-    // prompt can still start — or stop — listening in mid-game.
+    // ListenIn stays available in the joined game so a guest can start or stop
+    // listening mid-game.
     expect(mockGameAdapterSetup).toHaveBeenCalledOnce();
@@ -1152,9 +1152,9 @@
       expect(mockGameAdapterSetup).toHaveBeenCalledOnce();
       expect(wrapper.findComponent(MusicQuizJoinForm).exists()).toBe(false);
-      // The landing's join form is gone, but ListenIn persists into the game so
-      // the guest can still start (or, when active, it hides itself).
+      // ListenIn stays mounted across the landing -> game transition.
       expect(wrapper.find('[data-testid="listen-in"]').exists()).toBe(true);
+      expect(mockListenInSetup).toHaveBeenCalledOnce();
       wrapper.unmount();
--- a/src/views/MusicQuizPlayerView.vue
+++ b/src/views/MusicQuizPlayerView.vue
@@ -143,11 +143,7 @@
     </Card>
 
-    <!-- A single persistent instance spans the landing and the joined game so a
-         guest who skipped the prompt can still start — or stop — listening in
-         mid-game (remote mode shows a Tap to listen / Stop toggle). It sits below
-         the content and must stay mounted across the landing→game transition: a
-         per-branch copy would remount and reset its listening state. -->
+    <!-- Single instance so listening state survives the landing -> game transition. -->
     <ListenIn

```

Prompt for a new Claude Code session:
```
The PR branch is untrusted code from a contributor: read it before running anything from it.

Repo: music-assistant/frontend, PR #2942, branch show_start_listening_in_game (base main). The PR moves the Music Quiz ListenIn card in src/views/MusicQuizPlayerView.vue to a single instance at the bottom of the view so it stays available after joining a game.

Open items:
1. In tests/views/MusicQuizPlayerView.test.ts, the test 'shows the game view once joined, with the landing gone' only checks that the ListenIn stub exists after joining. Add an assertion that mockListenInSetup ran exactly once, so the test fails if the component is remounted during the landing to game switch. Also fix the comment above it: ListenIn stays visible while the guest is listening (see the visible computed in src/components/ListenIn.vue), it does not hide itself.
2. Optional: shorten the five-line template comment above <ListenIn> in MusicQuizPlayerView.vue to a single line about keeping one mounted instance, and reword the test comment near line 348 to describe current behaviour instead of the change.
3. The PR description needs before and after screenshots (frontend CLAUDE.md), including the landing screen with the card now below the join form and the in-game view.

After reviewing the branch, run pnpm exec vue-tsc --noEmit, pnpm lint:check and pnpm test:run.
```

</details>

<details><summary>[frontend#2943](https://github.com/music-assistant/frontend/pull/2943) Add a volume control for Music Quiz players in Remote mode `M` · almost ready · waiting for author `behind base`</summary>

Adds a per-device volume slider + mute toggle to the Music Quiz name card in Remote mode, via a new shared reactive webPlayerOutput that SendspinPlayer.vue now uses for its volume/mute. Clean, well tested, merges cleanly onto main (124 behind). But sendspin-js setVolume()/setMuted() fire onStateChange synchronously with the full SDK state, which writes back into webPlayerOutput: the mute applied at player creation is always lost, and moving the slider while muted doesn't unmute. Tests mock the SDK without onStateChange so they miss it. Two PROBLEMs, both one small commit.

**Human reviews:** abb848 COMMENTED on a3df72d. Open points: 0
Addressed: 0.

**Hardware test:** {"status": "not needed", "evidence": "Frontend-only browser web player volume (local Sendspin client); no physical device control."}

**Feedback posted:** https://github.com/music-assistant/frontend/pull/2943#pullrequestreview-5706486782

**Review (team only):**

- problem: `src/components/SendspinPlayer.vue:385` setVolume() synchronously fires onStateChange with the new SDK player's default muted=false (sendspin-js 5.0.0 StateManager setter -> notifyStateChange), overwriting webPlayerOutput.muted before setMuted(muted.value) reads it; mute kept across a remount/reconnect or set before connect is lost. Fix: snapshot both values first.
- problem: `src/components/music-quiz/MusicQuizVolumeControl.vue:125` onVolumeChange sets volume then muted=false; the volume watcher (created first) runs setVolume(), whose sync onStateChange writes the SDK's still-muted=true back; the mute watcher then sees no net change, so the slider never unmutes. Fix: one watch([volume, muted]) applying both from its args; make the test mock call onStateChange.
- minor: `src/components/music-quiz/MusicQuizVolumeControl.vue:9` Toggle button both changes its aria-label (Mute/Unmute) and sets aria-pressed, giving screen readers 'Unmute, pressed'.

```
Small accessibility nit: with `aria-pressed` the label should stay fixed (e.g. always "Mute"), otherwise screen readers announce "Unmute, pressed". Either keep a fixed label with `aria-pressed`, or drop `aria-pressed` and keep the changing label.
```
- GPT critical: `src/components/SendspinPlayer.vue:385` setVolume() sync onStateChange overwrites muted before setMuted() reads it. → **confirmed**: Verified in sendspin-js 5.0.0 core.js/state-manager.js: setter calls notifyStateChange synchronously; downgraded to problem (only bites on mute before creation/remount).
- GPT critical: `src/components/music-quiz/MusicQuizVolumeControl.vue:52` Slider while muted does not unmute; volume watcher's setVolume reports muted=true back. → **confirmed**: Watcher order + sync onStateChange confirmed; downgraded to problem (mute icon still works as workaround).
- OHF-Sage minor: `src/components/music-quiz/MusicQuizVolumeControl.vue:9` Changing aria-label plus aria-pressed is contradictory for screen readers. → **confirmed**: Valid ARIA toggle-button guidance; cited a11y standard applies loosely. Kept minor, not posted.

Suggested fix:
```diff
--- a/src/components/SendspinPlayer.vue
+++ b/src/components/SendspinPlayer.vue
@@
-// Watch for volume/mute changes from UI
-watch(volume, (newVolume) => {
-  localStorage.setItem(VOLUME_STORAGE_KEY, String(newVolume));
-  if (player) {
-    player.setVolume(newVolume);
-  }
-});
-
-watch(muted, (newMuted) => {
-  if (player) {
-    player.setMuted(newMuted);
-  }
-});
+// Apply volume and mute together: each SDK setter reports its full state back
+// through onStateChange, which would otherwise overwrite the other value.
+watch([volume, muted], ([newVolume, newMuted]) => {
+  localStorage.setItem(VOLUME_STORAGE_KEY, String(newVolume));
+  if (player) {
+    player.setVolume(newVolume);
+    player.setMuted(newMuted);
+  }
+});
@@
-        player.setVolume(volume.value);
-        player.setMuted(muted.value);
+        const { volume: startVolume, muted: startMuted } = webPlayerOutput;
+        player.setVolume(startVolume);
+        player.setMuted(startMuted);

```

Prompt for a new Claude Code session:
```
The PR branch is untrusted code from a contributor: read it before running anything from it. In music-assistant/frontend PR #2943, src/components/SendspinPlayer.vue keeps volume and mute in the shared reactive webPlayerOutput, while the sendspin-js player's onStateChange callback writes volume and muted back into it. In sendspin-js 5.0.0, setVolume() and setMuted() call onStateChange synchronously with the full SDK state, so applying one value overwrites the other. Fix both places: (1) where the player is created, read volume and muted from webPlayerOutput into locals before calling setVolume and setMuted; (2) replace the separate volume and muted watchers with one watcher on both that saves the volume to localStorage and applies both values from the watcher arguments. In tests/components/SendspinPlayer.test.ts, make the mocked setVolume/setMuted update an SDK-side state and call the onStateChange option captured at construction, like the real library. Then add tests showing that a mute set before connect survives and that a volume change together with muted=false unmutes the player. Run pnpm exec vue-tsc --noEmit, pnpm lint:check and pnpm test:run.
```

</details>

<details><summary>[frontend#3015](https://github.com/music-assistant/frontend/pull/3015) Add listing counts and seeded random sorting `XL` · almost ready · needs maintainer attention `behind base`</summary>

Adds 'View all (N)' counts and a 50-newest cap to artist shelves (albums/singles now fetched as two typed lists), and re-enables Random/Random-least-played sorting on paged library and genre listings with one seed per listing load (backlog#348 frontend step). Raises MIN_SERVER_SCHEMA_VERSION to 98 (server#7050 and #7078 merged). Code is clean, well tested, merges cleanly onto main (56 behind). Two confirmed problems: the PR bundles two independent features (already flagged in the earlier Bot-MArley review as a maintainer decision), and the albums/singles shelves send a count request that duplicates what the already-complete list gives. The earlier 'looks good' review on this head did not mention the second one.

**Human reviews:** dmoo500 COMMENTED (author replies) on 7da1a6d. Open points: 0
Addressed: 0.

**Spec:** [{"requirement": "#348: frontend afterwards: one seed per listing load", "status": "met", "evidence": "src/composables/useItemsListing.ts:174-185 (seed regenerated on clear/refresh/filter change, kept for next pages); tests/composables/useItemsListing.test.ts 'keeps a random seed across pages'"}, {"requirement": "#348: Random shown again on the paged library views", "status": "met", "evidence": "useItemsListing.ts sortOptions filter no longer removes RANDOM/RANDOM_PLAY_COUNT; seed passed in all Library*.vue and GenreDetails.vue loaders"}, {"requirement": "#348: server random_seed on library_items/genre contents, apply_listing, sort_options, tests", "status": "not applicable to this PR", "evidence": "server side, done in server#7078 (merged)"}, {"requirement": "#280 (closed, all items ticke

**Hardware test:** {"value": "not needed", "evidence": "frontend listing/UI change, no device control"}

**Feedback posted:** https://github.com/music-assistant/frontend/pull/3015#pullrequestreview-5701739355

**Review (team only):**

- problem: `src/composables/useArtistRowData.ts:217` Albums and singles/EP shelves fetch their complete type-filtered list (limit 0) and then also call artist_albums_count with the same filters; the list length already is the total. Two extra round trips per artist page (and a second provider lookup for provider sources) for no gain. Derive albumsCount/singlesCount from the cached list length and drop fetchReleaseCount, artistAlbumsCountBySource and getArtistAlbumsCount. Same as Sage #2.
- problem: `(whole PR):None` Two independent features in one XL PR (artist shelf counts/limits and seeded random sorting), against the frontend CLAUDE.md 'keep each PR small and single-purpose'. Same as Sage #1; already raised in Bot-MArley's review 5701739355 as a maintainer decision.
- minor: `src/components/artist/artistData.ts:164` Private helper artistListingSource sits between exported loaders; existing private helpers are at the bottom of the file.

```
Could `artistListingSource` move down next to the other private helpers (e.g. `providerFilterFor`), so the exported loaders stay together at the top?
```
- minor: `src/components/details/ReleaseShelf.vue:178` 'View all (N)' and its aria-label are built by string concatenation instead of a translation key with a count placeholder, so translators can't adapt the format.

```
Could the count go through a translation key with a placeholder (e.g. `"view_all_count": "View all ({count})"` in en.json) instead of appending ` (N)` in code? Some locales may want a different format.
```
- minor: `src/composables/useArtistRowData.ts:50` The comment 'two rows fed by the same source share one request' is no longer true now albums and singles fetch separate typed lists.

```
This comment still says two rows from the same source share one request, but albums and singles now load separate typed lists. Could it be updated?
```
- minor: `src/composables/useArtistRowData.ts:256` fetchReleases' pre-request disposed check and post-await identity check repeat the stale-response guard useRowRequests.fetchOnceValue already applies (loadRowData already returns when disposed). The top-tracks guard is needed (it gates a side effect), the release one isn't. Same as Sage #3.

```
`useRowRequests` already drops a response whose artist identity changed, and `loadRowData` returns early once disposed, so the extra `disposed`/`mappingsIdentity` checks in `fetchReleases` could go; the loader can just return `loadArtistReleases(...)`.
```
- minor: `src/plugins/api/index.ts:539` `...(random_seed === undefined ? {} : { random_seed })` differs from how every other optional arg is passed; undefined keys are dropped on serialization anyway (also in LibraryGenres.vue). Same as Sage #4.

```
Other optional arguments are passed straight through and undefined keys drop out when the command is serialized, so `random_seed,` would do here (and in LibraryGenres.vue) and match the rest of the file.
```
- minor: `src/composables/useArtistRowData.ts:31` ARTIST_SHELF_LIMIT (50) duplicates DISCOGRAPHY_SHELF_LIMIT (50) in ArtistDetails.vue, whose slice is now redundant since the server already returns at most 50. The composable also grew to 435 lines.

```
`ARTIST_SHELF_LIMIT` and `DISCOGRAPHY_SHELF_LIMIT` in ArtistDetails.vue are now the same limit applied twice; could the view's slice and constant go?
```
- GPT minor: `src/components/artist/artistData.ts:164` Private helper artistListingSource placed before exported loaders. → **confirmed**: True: placed above loadArtistTracks while other private helpers live at the bottom; style only.
- OHF-Sage problem: `src/composables/useArtistRowData.ts:None` Two independent features (shelf counts/limits and seeded random sorting) in one PR. → **confirmed**: Frontend CLAUDE.md states the same rule; the random-seed changes (useItemsListing, Library*.vue, GenreDetails, api seeds) and the artist-count changes don't depend on each other.
- OHF-Sage problem: `src/composables/useArtistRowData.ts:None` artist_albums_count request is redundant because each shelf fetches its full typed list (limit 0); split means four requests per shared source instead of one; changed test hides it. → **confirmed**: fetchReleases calls loadArtistReleases with limit 0 and the same albumTypes the count uses, so list length == count; the test 'requests one list for two rows' was rewritten to expect two. Standard applies (extra fetch fan-out).
- OHF-Sage minor: `src/composables/useArtistRowData.ts:None` disposed flag and per-request identity checks duplicate useRowRequests' stale guard; fallback triggered from two places. → **confirmed**: Redundant for fetchReleases; the top-tracks guard is justified since it gates the fallback side effect, so only partly applies.
- OHF-Sage minor: `src/plugins/api/index.ts:None` Conditional spread for random_seed differs from other optional args. → **confirmed**: Every other optional arg is passed directly; undefined is dropped by JSON serialization and tests use toEqual which ignores undefined keys.

Suggested fix:
```diff
diff --git a/src/composables/useArtistRowData.ts b/src/composables/useArtistRowData.ts
index 21f4015e6..3a393a59e 100644
--- a/src/composables/useArtistRowData.ts
+++ b/src/composables/useArtistRowData.ts
@@ -1,6 +1,5 @@
 import {
   ARTIST_RELEASE_TYPES,
-  artistAlbumsCountBySource,
   isSingleOrEp,
   loadArtistAppearsOn,
   loadArtistAppearsOnCount,
@@ -47,12 +46,10 @@ export function useArtistRowData(
     disposed = true;
   });
 
-  // Row data per source: two rows fed by the same source share one request and
-  // a source change in the editor loads the new one. Absent = still loading.
+  // Row data per source, one typed list per shelf; a source change in the
+  // editor loads the new one. Absent = still loading.
   const albumReleases = ref(new Map<RowSource, Album[]>());
   const singlesReleases = ref(new Map<RowSource, Album[]>());
-  const albumCounts = ref(new Map<RowSource, number | undefined>());
-  const singlesCounts = ref(new Map<RowSource, number | undefined>());
   const topTracks = ref(new Map<RowSource, Track[]>());
   const similarArtists = ref(new Map<RowSource, Artist[]>());
   const artistTracks = ref<Track[]>();
@@ -71,8 +68,6 @@ export function useArtistRowData(
     () => {
       albumReleases.value = new Map();
       singlesReleases.value = new Map();
-      albumCounts.value = new Map();
-      singlesCounts.value = new Map();
       topTracks.value = new Map();
       similarArtists.value = new Map();
       artistTracks.value = undefined;
@@ -89,7 +84,6 @@ export function useArtistRowData(
     {
       [MediaType.ALBUM]: [
         "releases",
-        "release_count:",
         "appears_on",
         "appears_on_count",
         "discography",
@@ -140,8 +134,9 @@ export function useArtistRowData(
   const singleItems = computed(() =>
     singlesSourceReleases.value?.filter(isSingleOrEp),
   );
-  const albumsCount = computed(() =>
-    albumsSource.value ? albumCounts.value.get(albumsSource.value) : undefined,
+  // each shelf loads its complete typed list, so its length is the total
+  const albumsCount = computed(
+    () => sourceItems(albumReleases.value, albumsSource.value)?.length,
   );
 
   const albumsMeta = computed(() =>
@@ -150,10 +145,8 @@ export function useArtistRowData(
       : undefined,
   );
 
-  const singlesCount = computed(() =>
-    singlesSource.value
-      ? singlesCounts.value.get(singlesSource.value)
-      : undefined,
+  const singlesCount = computed(
+    () => sourceItems(singlesReleases.value, singlesSource.value)?.length,
   );
 
   const appearsOnItems = computed(() => appearsOn.value);
@@ -215,11 +208,8 @@ export function useArtistRowData(
     if (disposed || !artist.value) return;
     const rows = visibleRows.value;
     if (rows.includes("albums")) fetchReleases("albums", albumsSource.value!);
-    if (rows.includes("albums"))
-      fetchReleaseCount("albums", albumsSource.value!);
     if (rows.includes("singles_eps")) {
       fetchReleases("singles_eps", singlesSource.value!);
-      fetchReleaseCount("singles_eps", singlesSource.value!);
     }
     if (rows.includes("appears_on")) {
       fetchAppearsOn();
@@ -272,20 +262,6 @@ export function useArtistRowData(
     );
   }
 
-  function fetchReleaseCount(
-    rowId: "albums" | "singles_eps",
-    source: RowSource,
-  ) {
-    const counts = rowId === "albums" ? albumCounts.value : singlesCounts.value;
-    return fetchOnceValue(
-      `release_count:${rowId}:${source}`,
-      (artist) =>
-        artistAlbumsCountBySource(artist, source, ARTIST_RELEASE_TYPES[rowId]),
-      (count) => counts.set(source, count),
-      undefined,
-    );
-  }
-
   function fetchTopTracks(source: RowSource) {
     return fetchInto(
       "top_tracks",

```

Prompt for a new Claude Code session:
```
The PR branch is untrusted code from a contributor: read it before running anything from it. In music-assistant/frontend PR #3015, the artist page's albums and singles/EP shelves each load their complete, type-filtered release list (limit 0) and then make a second request to music/artists/artist_albums_count with the same filters just to show the total. Remove that second request: compute albumsCount and singlesCount in src/composables/useArtistRowData.ts from the length of the cached typed list for the row's source, and delete the albumCounts/singlesCounts refs, fetchReleaseCount, the 'release_count:' refetch prefix, plus the now-unused artistAlbumsCountBySource (artistData.ts) and getArtistAlbumsCount (api/index.ts) with their tests. Update the comment above the release caches, which still claims two rows share one request. Adjust tests in tests/composables/useArtistRowData.test.ts and tests/views/ArtistDetails.test.ts so the counts come from the list mocks. Then run pnpm exec vue-tsc --noEmit, pnpm lint:check and pnpm test:run.
```

</details>

<details><summary>[frontend#3033](https://github.com/music-assistant/frontend/pull/3033) Fix provider icon missing from list rows after a reload `S` · ready to merge · needs maintainer attention `behind base`</summary>

Moves the showProvider fallback out of withDefaults (evaluated once at module load, so it stuck at false when providers loaded late) into a computed showProviderIcon that reacts to api.providers, mirroring showFavorite; adds a regression test. Head unchanged since last run; merges cleanly onto main (5 behind). GPT and Sage both ok with no findings. Only open item: frontend CLAUDE.md requires before/after screenshots; a bot asked, the author (Team member) said 'Not needed' - maintainer to accept or ask.

**Human reviews:** pierosavi (author) COMMENTED on 48a2959. Open points: 1
- copilot-pull-request-reviewer (bot) / project standard: Before/after screenshots requested; author replied 'Not needed'. Not a human point, but frontend CLAUDE.md requires screenshots, so a maintainer should accept or ask. ([link](https://github.com/music-assistant/frontend/pull/3033#discussion_r4327613791)), waiting on maintainer
Addressed: 0.

**Hardware test:** {"status": "not needed", "evidence": "frontend UI change, no device control"}

**Feedback posted:** https://github.com/music-assistant/frontend/pull/3033#pullrequestreview-5701740396

**Review (team only):**

- minor: `tests/components/ItemsListing.test.ts:2582` The test reads the internal computed via listing.vm cast instead of asserting the show-provider prop passed to the rendered row, so it is coupled to the computed's name.

```
Small nit: the test reaches into `listing.vm.showProviderIcon`. Asserting the `show-provider` prop on the rendered `ListviewItem` would test the behaviour rather than the internal computed name.
```
- minor: `PR description:None` No before/after screenshots although frontend CLAUDE.md says PRs that change UI need them (always before and after). Author replied 'Not needed' to the bot's request; maintainer decision.

```
Could you add a before/after screenshot of a list after a hard reload with multiple providers? The frontend guidelines ask for them on every UI-facing change.
```

</details>

<details><summary>[server#6882](https://github.com/music-assistant/server/pull/6882) Let synced lyrics lead the AI Radio post onset `M` · almost ready · needs maintainer attention `behind base`</summary>

AI Radio posts now take the vocal onset from synced lyrics, and the stored analysis onset replaces it only when it is more than 5 s later; both are fetched in parallel, and analysis is the fallback when the lyrics lookup fails or times out. Code and tests are correct, the change is scoped to ai_radio, and it merges cleanly onto dev (106 commits behind). Blocker is a design decision: @marcelveldt worried that late lyrics are no longer guarded against and asked the author to score a stricter-config guard; the author replied on 2026-10-12 with data showing that guard does worse and offered an alternative 'voice never stops' guard on a branch. Waiting on Marcel to choose (plain rule here, the alternative guard, or a follow-up). Bot-MArley's existing approval is shown on this head, but the queue failed on unresolved Copilot description threads.

**Human reviews:** marcelveldt COMMENTED (issue comment) on 7b9eed3. Open points: 1
- marcelveldt: Concern that with lyrics leading nothing guards against late lyrics; asked to score a DEFAULT_VOCAL_CONFIG guard, fix the title and mention the extra lyrics lookups. Author replied (https://github.com ([link](https://github.com/music-assistant/server/pull/6882#issuecomment-6122612545)), waiting on marcelveldt
Addressed: 0.

**Hardware test:** {"value": "not needed", "evidence": "ai_radio is a plugin provider (manifest type 'plugin'); the change only picks between two stored/looked-up onset sources, no device I/O."}

**Earlier feedback on this head:** https://github.com/music-assistant/server/pull/6882#pullrequestreview-5586602410

**Review (team only):**

- minor: `music_assistant/providers/ai_radio/constants.py:173` The comment on POST_ANALYSIS_ONSET_LEAD recounts the listening tests instead of describing what the constant does; the neighbouring constants use one-line comments. (Same point as GPT and Sage.)

```
Small one: could this comment just say what the constant does, e.g. `# the analysed vocal onset replaces the lyric one only when it is more than this many seconds later`? The listening-test results are already in the PR description.
```
- minor: `music_assistant/providers/ai_radio/rendering.py:771` For tracks that have an analysis onset but no stored synced lyrics, the post now waits for the lyrics lookup (up to POST_LYRICS_TIMEOUT, 8 s) where it previously returned straight away; the PR body's 'waits no longer than before' only holds for the worst case. Acceptable trade-off, but worth noting. Already raised by Copilot (https://github.com/music-assistant/server/pull/6882#discussion_r4348431455).

```
Already raised on the PR by Copilot; no new comment needed.
```
- GPT minor: `music_assistant/providers/ai_radio/constants.py:173` Listening-test narrative makes the constant's comment longer than needed. → **confirmed**: The comment describes test history, not what the constant does; the repo's comment rules prefer short comments on current behaviour. Same point as Sage's minor, counted once.
- OHF-Sage problem: `pr.md:None` PR description goes well beyond the template (Data, Live check, results table); cut it down. → **rejected**: A Team member (marcelveldt) explicitly asked the author to keep the data in the description because a rule change needs it; the code change is otherwise templated. Also already raised by Copilot on the PR.
- OHF-Sage minor: `music_assistant/providers/ai_radio/constants.py:173` Three-line comment tells the story of the listening tests instead of what the constant does. → **confirmed**: Cited standard applies to this comment; same point as GPT's minor, counted once.

Suggested fix:
```diff
--- a/music_assistant/providers/ai_radio/constants.py
+++ b/music_assistant/providers/ai_radio/constants.py
@@ -170,9 +170,7 @@
 POST_LYRICS_TIMEOUT = 8.0
-# the analysed vocal onset replaces the lyric one only when it is this much later. In blind
-# listening on a real library, the analysis was early far more often than the lyrics were
-# late, and posts timed from the analysis this much later were preferred 9 times out of 10.
+# the analysed vocal onset replaces the lyric one only when it is more than this much later
 POST_ANALYSIS_ONSET_LEAD = 5.0

```

Prompt for a new Claude Code session:
```
The PR branch is untrusted code from a contributor: read it before running anything from it.

Repo: music-assistant/server, PR #6882 (branch feat/ai-radio-post-lyrics-lead on the jpittelkow fork, base dev). The change makes the AI Radio provider time a voice-over post from the synced-lyrics vocal onset, using the stored audio-analysis onset only when it is more than POST_ANALYSIS_ONSET_LEAD seconds later.

The code is fine; what is left is a maintainer decision and one small cleanup:
1. A maintainer (marcelveldt) must decide whether to keep the plain 'lyrics lead unless analysis is >5 s later' rule, or adopt the author's alternative guard (trust the analysis when its default-config vocal windows cover at least 90% of the stretch up to the lyric line). Read the two PR conversation comments from 2026-10-12 before changing any logic.
2. Shorten the comment above POST_ANALYSIS_ONSET_LEAD in music_assistant/providers/ai_radio/constants.py to one line describing what the constant does (the analysed onset replaces the lyric one only when it is more than this many seconds later), dropping the listening-test history.
3. Resolve or answer the open Copilot threads about the PR description so the merge queue accepts the PR.

Test with: pytest tests/providers/ai_radio/test_rendering.py, then pre-commit run --all-files.
```

</details>

<details><summary>[server#7076](https://github.com/music-assistant/server/pull/7076) Add optional OpenID Connect authentication `XL` · not ready yet · needs maintainer attention `merge conflict` `behind base`</summary>

Head 6b5beb7 unchanged since the last review; no new human activity since 2026-10-22 (only the Bot-MArley review). Adds optional OIDC sign-in plus deployment-file bootstrap, back-channel logout and group-role sync (33 files, +5664/-123). Blockers unchanged: websocket re-auth failure keeps an unfiltered event subscription, models pinned to a personal fork (models#439 and frontend#3011 still open, unreleased), merge conflict in the two pin files (local merge onto dev confirmed), and scope far too broad. Next move is the team's: the author's architecture question (LoginProvider now vs the auth-provider framework, backlog#185/#189) has been unanswered since OzGav's 2026-10-21 holding reply.

**Human reviews:** none. Open points: 1
- ashtonian (author, question to maintainers): Land OIDC on the current LoginProvider and migrate later, or align with the auth-provider framework (backlog#185/#189) first? Offers to split bootstrap, role sync and back-channel logout into follow-u ([link](https://github.com/music-assistant/server/pull/7076#issuecomment-6244803164)), waiting on maintainer
Addressed: 0.

**Spec:** [{"requirement": "#189: provider under providers/oidc/ with manifest type auth", "status": "not met", "evidence": "Implemented as webserver helpers on the existing LoginProvider with webserver config entries."}, {"requirement": "#189: setup flow with presets, discovery checks, callback URLs shown, secret kept on reconfigure", "status": "not met", "evidence": "Plain config entries plus a mounted JSON file; no setup flow or presets."}, {"requirement": "#189: PKCE, nonce, state, RFC 9207 iss, token auth methods, ID-token checks, JWKS cache with rotation, userinfo fallback", "status": "partly met", "evidence": "All present in helpers/oidc.py except the RFC 9207 iss authorization-response check."}, {"requirement": "#189: test sign-in with 'link to my account'", "status": "not met", "evidence": 

**Hardware test:** {"value": "not needed", "evidence": "Webserver authentication only; no player provider or device control."}

**Feedback posted:** https://github.com/music-assistant/server/pull/7076#pullrequestreview-5615524979

**Review (team only):**

- critical: `music_assistant/controllers/webserver/websocket_client.py:511` On an already-authenticated socket, a second auth command whose token is revoked during the new re-validation loop clears the identity and unregisters the client, but the earlier event subscription stays active and the socket stays open; player_access_filter(None) means no filtering. Close the connection on this path. Already raised by Copilot (https://github.com/music-assistant/server/pull/7076#discussion_r4309722568).
- problem: `pyproject.toml:30` music-assistant-models pinned to a commit on the author's fork (also requirements_all.txt:56); frontend pin 2.17.344 lacks the OIDC button. models#439 and frontend#3011 are still open. These pins are the merge-conflict files. Already raised by Copilot (discussion_r4305859056), GPT, Sage.
- problem: `music_assistant/controllers/webserver/helpers/oidc_provider.py:312` Diverges from backlog#189 and its plan (auth provider type under providers/oidc/, setup flow, presets, RFC 9207 iss check, link-to-my-account; role mapping at creation only; back-channel logout later). Needs a maintainer decision; the author asked in https://github.com/music-assistant/server/pull/7076#issuecomment-6244803164.
- problem: `music_assistant/helpers/redirect_validation.py:63` Unrelated shared-auth changes bundled in: HTTPS-downgrade rule for every sign-in flow (existing test expectation in tests/helpers/test_redirect_validation.py:85 flipped from (True, external) to (False, blocked)), last-admin guards on disable/delete user (auth.py:1050, :1542), and the websocket re-validation loop for a pre-existing race. Already raised in Bot-MArley review 5615524979 and by Sage.
- problem: `music_assistant/controllers/webserver/auth.py:2742` _create_linked_user opens a second aiosqlite connection, forcing auth.db out of exclusive locking (auth.py:208, helpers/database.py). Already raised in Bot-MArley review 5615524979 and by Sage.
- problem: `music_assistant/helpers/util.py:2233` KISS: run_to_completion shielding, three new locks, monotonic deadlines, logout receipts and a session_revision counter for unlikely cancellation races; the README needs a table to explain it. Already raised by Sage; not posted.
- problem: `music_assistant/controllers/webserver/controller.py:231` MASS_OIDC_CONFIG_FILE adds a second configuration channel outside the config controller (overrides base_url, hides entries, reserves first-run setup). Already raised by Sage; not posted.
- minor: `tests/controllers/webserver/test_oidc_bootstrap.py:27` Shared fixtures imported from other test modules and re-exported through __all__ in about 10 files.

```
The OIDC fixtures are shared by importing them from other test modules and re-exporting them through `__all__`. Moving them into `tests/controllers/webserver/conftest.py` would be the usual pytest way and drop that boilerplate.
```
- minor: `music_assistant/controllers/webserver/README.md:236` About 150 new README lines, including merge-time notes that go stale once merged.

```
The README section is long and includes notes that only apply to this PR (publishing companions, local uv install steps). Please trim it to what a future reader needs and keep the PR-specific steps in the description.
```
- minor: `music_assistant/controllers/webserver/helpers/oidc_provider.py:52` Eleven new user-facing OIDC settings; several could be defaults or come from discovery. Already raised by Sage.

```
This adds eleven OIDC settings. Could some of them (token auth method, scopes, groups claim) be sensible defaults or come from the discovery document instead of being user-facing options?
```
- minor: `PR description:None` Long essay with extra sections beyond the template; pr-checks accepted it. Already raised by Sage.

```
Could you trim the description to a few sentences on what changed and keep to the PR template sections?
```
- GPT critical: `pyproject.toml:31` Bundled frontend pin 2.17.344 lacks the OIDC sign-in button; publish the frontend companion and bump the pin. → **confirmed**: Frontend pin unchanged and frontend#3011 still open; rated problem (merge prerequisite, server side works) and merged with the models fork-pin finding.
- OHF-Sage problem: `pr.md:None` PR description is a long essay with extra sections. → **confirmed**: True, but pr-checks accepted it, so kept as minor.
- OHF-Sage problem: `music_assistant/controllers/webserver/websocket_client.py:503` Websocket re-validation loop is an unrelated bugfix bundled in. → **confirmed**: Author's body says the race predates OIDC; merged into the scope finding.
- OHF-Sage problem: `music_assistant/helpers/redirect_validation.py:64` Shared redirect validator now blocks HTTP return URLs on HTTPS for all flows; test expectation flipped. → **confirmed**: Test expectation in test_redirect_validation.py changed; affects builtin and HA flows.
- OHF-Sage problem: `music_assistant/controllers/webserver/auth.py:1050` New last-admin guard and role lock on disable_user/delete_user. → **confirmed**: Not present on dev; merged into the scope finding.
- OHF-Sage problem: `music_assistant/controllers/webserver/auth.py:2742` Second raw aiosqlite connection and locking change in the shared DatabaseConnection helper. → **confirmed**: Seen in auth.py:208/:2742 and helpers/database.py exclusive_locking flag.
- OHF-Sage problem: `music_assistant/controllers/webserver/controller.py:231` MASS_OIDC_CONFIG_FILE is a parallel config channel overriding base_url and hiding entries. → **confirmed**: base_url returns the deployment value and get_config_entries hides oidc_* and base_url.
- OHF-Sage problem: `pyproject.toml:30` Models pinned to a personal fork commit. → **confirmed**: Seen in pyproject.toml:30 and requirements_all.txt:56; models#439 still open.
- OHF-Sage problem: `music_assistant/helpers/util.py:2233` Overengineered cancellation and locking machinery. → **confirmed**: run_to_completion shielding spread across auth.py, oidc_sessions.py, oidc_provider.py; README needs a table to explain it.
- OHF-Sage minor: `music_assistant/controllers/webserver/helpers/oidc_provider.py:52` Eleven new user-facing OIDC settings. → **confirmed**: oidc_config_entries returns 11 entries; the project standard on sane defaults applies.

</details>

<details><summary>[aioslimproto#580](https://github.com/music-assistant/aioslimproto/pull/580) Fix the Now Playing progress bar and elapsed/remaining time on JiveLite `M` · almost ready · needs maintainer attention `behind base`</summary>

Makes the CLI status reply match LMS so JiveLite's Now Playing progress bar and elapsed/remaining time work: waitingToPlay=1 only while BUFFERING/BUFFER_READY, mode/volume/queue no longer gated on power, empty quality fields dropped from playlist_loop. Well tested, merges cleanly, author tested on piCorePlayer and Squeezebox Radio. No criticals or problems; only minor comment/docstring style items. Verdict downgraded from last run's 'ready to merge' to 'almost ready' because MarvinSchenkel's waitingToPlay request was addressed by the author in e9350c2 but Marvin has not come back to accept it (author pinged him on 2026-10-27). Verify check is red, likely the missing 'bugfix' label.

**Human reviews:** MarvinSchenkel COMMENTED on cc68dab; lawrence-jeff COMMENTED (author replies) on e9350c2. Open points: 1
- MarvinSchenkel: Send waitingToPlay=1 while BUFFERING/BUFFER_READY and test both states. Author implemented it in e9350c2 (verified in the diff: cli.py:902-907 and parametrized tests), replied on 2026-10-15 and pinged ([link](https://github.com/music-assistant/aioslimproto/pull/580#discussion_r4284827017)), waiting on MarvinSchenkel
Addressed: 0.

**Hardware test:** {"value": "confirmed", "evidence": "https://github.com/music-assistant/aioslimproto/pull/580#discussion_r4288968662", "author_said": "Before/after screenshots on a piCorePlayer with stock Music Assistant and aioslimproto 3.3.0 in the PR body; after the waitingToPlay change the author tried it on a piCorePlayer (display and server status) and a Squeezebox Radio (server status)."}

**Feedback posted:** None

**Review (team only):**

- minor: `aioslimproto/cli.py:912` Four-line comment above the status dict partly describes history ('Gating on power hid the whole queue ... after a server boot') rather than the current code; one line would do.

```
Small nit: could this comment be trimmed to one line about the current behaviour, e.g. `# Like LMS's statusQuery, the reply is not gated on power; song fields follow the loaded track.`? The part about what gating used to hide describes the old code.
```
- minor: `aioslimproto/cli.py:1597` Private helper _drop_empty_quality_fields has a multi-paragraph docstring explaining Lua truthiness and call-site placement, and sits above the public create_player_item.

```
Small nit: could `_drop_empty_quality_fields` get a one-line docstring (e.g. `"""Return the item without empty type/bitrate/samplerate/samplesize keys."""`) and move below the public functions at the bottom of the file? The rationale fits better as a short inline comment at the call site.
```
- GPT minor: `aioslimproto/cli.py:1598` Shorten the private helper's docstring to a single line. → **confirmed**: Docstring is four lines of internals (Lua truthiness, why not in playlist_item_from_media_details); same as Claude minor #2.
- OHF-Sage problem: `aioslimproto/cli.py:909` Removal of power gating bundled with the progress-bar fix; should be a separate PR. → **rejected**: Same function and same goal (make the status reply shape match LMS); it is a few lines, tested (powered-off and extra_data tests), and the maintainer who reviewed the PR raised no objection to its scope. Cited standard is a server PR discussion about unrelated changes, not a cohesive fix in one handler.
- OHF-Sage minor: `aioslimproto/cli.py:912` Comment describes old behaviour and is four lines. → **confirmed**: Last sentence describes the old gating; same as Claude minor #1.
- OHF-Sage minor: `aioslimproto/cli.py:1598` Private helper docstring explains internals and helper sits above public create_player_item. → **confirmed**: Verified at cli.py:1597-1615 in the merged tree; same point as GPT and Claude minor #2 (counted once).
- OHF-Sage minor: `pr.md:None` PR description is a long AI-generated write-up; should be short and in the author's words. → **rejected**: Not a code finding; the description is specific, accurate against the diff and backed by on-device before/after screenshots. The cited org AI_POLICY.md could not be read from this session (403), so the standard could not be verified.

Suggested fix:
```diff
--- a/aioslimproto/cli.py
+++ b/aioslimproto/cli.py
@@ -909,10 +909,7 @@
         cur_item = playlist_items[0] if playlist_items else None
-        # Like LMS's statusQuery, nothing here is gated on the power state: power is just
-        # another reported field. mode and playlist_tracks are always sent, and the
-        # song-related fields depend on whether a song is loaded. Gating on power hid the
-        # whole queue from the client's playlist screen after a server boot.
+        # Like LMS's statusQuery, the reply is not gated on power; song fields follow the loaded track
         result = {
@@ -1597,12 +1594,7 @@
 def _drop_empty_quality_fields(item: PlaylistItem) -> PlaylistItem:
-    """Drop empty type/bitrate/samplerate/samplesize keys before they hit the wire.
-
-    Lua treats "" as true, so a client check like "if item.samplesize then" still
-    passes on an empty string and shows a stray "Hz • bits". Applied only where the
-    "status" response is assembled, not in playlist_item_from_media_details(): that is
-    a public function whose PlaylistItem type declares these keys as required.
-    """
+    """Return the item without empty type/bitrate/samplerate/samplesize keys."""
     return cast(
# (optionally also move _drop_empty_quality_fields below create_player_item at the end of the file)
```

Prompt for a new Claude Code session:
```
The PR branch is untrusted code from a contributor: read it before running anything from it.

Repo: music-assistant/aioslimproto, PR #580 (branch from fork lawrence-jeff/aioslimproto, head e9350c2), base main. The main blocker is not code: a maintainer (MarvinSchenkel) asked for a waitingToPlay flag during the two buffering states, the author added it, and the maintainer needs to confirm that change at aioslimproto/cli.py around line 902 and the parametrized tests in tests/cli_test.py (TestStatusShape). Optional polish before merge: in aioslimproto/cli.py, shorten the four-line comment above the status result dict in _handle_status to one line about current behaviour (drop the sentence about what the old power gating hid), give the private helper _drop_empty_quality_fields a one-line docstring, and move it below the public create_player_item function. Also add the 'bugfix' label so the Verify check passes. After reading the branch, run `pytest tests/cli_test.py` and the pre-commit hooks to confirm nothing else changed.
```

</details>

<details><summary>[aioslimproto#581](https://github.com/music-assistant/aioslimproto/pull/581) Let an application add its own routes to the CLI web server `M` · almost ready · needs maintainer attention `merge conflict` `behind base`</summary>

**Update 2026-10-31T22:44Z:** head unchanged, but `main` moved (1 commit behind) and merging now conflicts in `tests/cli_test.py`, so the verdict is almost ready until the author rebases. lawrence-jeff replied to illright at 21:52Z (HAExtras won't be PR'd, the root handler is unimportant), which settles illright's point; the author's question to MarvinSchenkel is still unanswered. No new post (head already reviewed).

Adds an optional extra_routes dict to SlimServer/SlimProtoCLI so an application (the upcoming squeezelite provider) can register its own aiohttp routes on the CLI web server, e.g. for menu artwork/icons. Purely additive, default unchanged, covered by 4 integration tests. Head unchanged since last run; merges cleanly onto main (9 behind), CI green. GPT and Sage both ok with only minor findings. The author has asked @MarvinSchenkel twice (Oct 15, Oct 27) whether this design is the preferred direction; no maintainer has replied yet (14 days, SLA breach).

**Human reviews:** none. Open points: 1
- lawrence-jeff (author): Author asks @MarvinSchenkel whether this extra_routes approach is the preferred design and what the next step is (first asked 2026-10-15, pinged again 2026-10-27). Not a review point, but a design-dir ([link](https://github.com/music-assistant/aioslimproto/pull/581#issuecomment-6450155083)), waiting on MarvinSchenkel / maintainers
Addressed: 0.

**Hardware test:** {"value": "not needed", "evidence": "Library-only opt-in hook: with extra_routes unset nothing changes in how devices are served; the device-facing behaviour (art/icons) lives in the future squeezelite provider PR, which will need its own hardware test. Author says the updated provider uses it successfully but names no device.", "author_said": "My updated provider uses [this approach] successfully

**Feedback posted:** None

**Review (team only):**

- minor: `aioslimproto/server.py:70` The extra_routes docstring entry is 11 lines and explains aiohttp internals (router frozen on start, aiohttp raising). A caller needs: path syntax/order rule, pass at construction, needs the JSON web server, no auth.
- minor: `tests/cli_test.py:1050` Private helper `_started` sits above the public test methods in TestExtraRoutes; project convention puts private helpers at the bottom.
- GPT minor: `tests/cli_test.py:1050` Private _started helper appears before the public test methods. → **confirmed**: True: the staticmethod _started is defined first in TestExtraRoutes; minor style only. Same as Claude minor #2 and Sage #2 (counted once).
- OHF-Sage minor: `aioslimproto/server.py:53` extra_routes docstring entry is ~11 lines and describes aiohttp internals; can be said more briefly. → **confirmed**: Docstring does describe router freezing / aiohttp raising; cited caller-facing-docstring standard (from server) applies by analogy to this MA library. Same as Claude minor #1.
- OHF-Sage minor: `tests/cli_test.py:1052` Private helper _started comes first in TestExtraRoutes. → **confirmed**: Same point as GPT finding and Claude minor #2; counted once.

</details>

<details><summary>[frontend#3004](https://github.com/music-assistant/frontend/pull/3004) Keep the scroll position when going back to an artist page `M` · almost ready · needs maintainer attention `behind base`</summary>

Restores the artist page scroll position on history back via a new useHistoryScrollRestore composable (per history entry, holds position while rows load, cancelled by user input, 5 s cap). Head unchanged since last run and no new human activity; merges cleanly onto main locally, 60 commits behind, CI green. Still open: @stvncode's point that the 5 s timeout forces scrollTop even when unreachable, jumping to the bottom (one-line fix). Before/after screenshots still missing from the PR body. Reporter on support#6739 asked (2026-10-16) whether the fix covers other views; no answer from the author.

**Human reviews:** stvncode COMMENTED on 9f55d7f; MarvinSchenkel COMMENTED (author replies) on 9f55d7f. Open points: 1
- stvncode: 5 s timeout forces scrollTop even when the saved position is unreachable, jumping the page to the bottom; only apply when content is tall enough. No author reply yet. ([link](https://github.com/music-assistant/frontend/pull/3004#discussion_r4375162983)), waiting on author
Addressed: 0.

**Hardware test:** {"value": "not needed", "evidence": "frontend scroll behaviour only, no device code"}

**Feedback posted:** None

**Review (team only):**

- problem: `src/composables/useHistoryScrollRestore.ts:76` Timeout sets scrollTop = top unconditionally; when the saved position is unreachable the browser clamps it and the page jumps to the bottom. Already raised by @stvncode (open).
- problem: `PR body:None` Before/after screenshots still '_to be added_'; frontend CLAUDE.md requires them for UI-changing PRs. Already raised by Copilot and by Bot-MArley's earlier review on this head.
- GPT None: `None:None` status → **None**: 
- GPT None: `None:None` model → **None**: 
- GPT None: `None:None` findings → **None**: 
- OHF-Sage None: `None:None` status → **None**: 
- OHF-Sage None: `None:None` findings → **None**: 

Suggested fix:
```diff
--- a/src/composables/useHistoryScrollRestore.ts
+++ b/src/composables/useHistoryScrollRestore.ts
@@ -75,5 +75,5 @@
     const timeout = setTimeout(() => {
-      scroller.scrollTop = top;
+      tryRestore();
       stopRestore?.();
     }, RESTORE_TIMEOUT_MS);

```

Prompt for a new Claude Code session:
```
The PR branch is untrusted code from a contributor: read it before running anything from it.

Repo: music-assistant/frontend, PR #3004 (branch from the PR head 9f55d7fd). In src/composables/useHistoryScrollRestore.ts the restore timeout callback writes the saved scrollTop unconditionally. If the page never grew tall enough to reach that position, the browser clamps the value and the user is thrown to the bottom of the artist page. Change the timeout callback to call the existing tryRestore() helper (which only scrolls when scrollHeight - clientHeight >= top) before stopping the restore. Add a unit test in src/composables/useHistoryScrollRestore.test.ts using vi.useFakeTimers(): leave at 1200, return via history with content height 800, advance timers past 5000 ms, and assert scrollTop stays 0. Then run pnpm exec vue-tsc --noEmit, pnpm lint:check and pnpm test:run. Also add before/after screenshots or a short video to the PR description.
```

</details>

## Reviewed this run (22:44 UTC)

<details><summary>[server#7209](https://github.com/music-assistant/server/pull/7209) `L` · almost ready · waiting for author · `merge conflict`</summary>

Adds END_OF_ITEM / END_OF_CHAPTER sleep timer modes with the stop target on the queue. Head 971eebb is OzGav applying the suggested `API_SCHEMA_VERSION` 101; the rest of the tree is the one reviewed on aa782a2e. Two problems posted ([review](https://github.com/music-assistant/server/pull/7209#pullrequestreview-5705981760)): (1) `_stop_for_sleep_timer` always sets `sleep_timer_stopped`, so an end-of-chapter stop inside the last (or only) item goes `_handle_end_of_queue` -> `_finish_queue` -> `mark_ended`, which sets `resume_pos` and `elapsed_time` to 0; the only test for the flag uses END_OF_ITEM; (2) `constants.py` conflicts with dev (dev 100, branch 101; base 99). CI red until models#448 is released and the pin bumped.

**Human reviews:** MarvinSchenkel (Team): open point, waiting on Marvin (unchanged). OzGav (Team): applied the schema bump suggestion on the current head; no approval or changes-requested.

**Review (team only):**
- Claude: 0 critical, 2 problems (posted), 1 minor.
- Second opinions (both `ok` for this head): GPT critical on a backward chapter seek: **rejected** (design). GPT critical on the last-item chapter stop ([controller.py:2327](https://github.com/music-assistant/server/pull/7209/files)): **confirmed**, posted as a problem. Sage: `update_next_item_on_player` not called: **rejected** (no-op, next item is None); private `_clear_sleep_timer` call: **confirmed, minor**.

Minor items, ready to post:

`music_assistant/controllers/player_queues/controller.py:2318`
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

`self.mass.players._clear_sleep_timer(player)` is a private call into another controller. There is precedent in this file (lines 848 and 2157); optional: a small public method.
```

**Hardware testing:** not needed (generic queue/player controller logic).

**Suggested fix:** merge dev and keep `API_SCHEMA_VERSION = 101` (or 102 if server#7292 lands first); set `sleep_timer_stopped` in `_stop_for_sleep_timer` only when the stop is at the end of the item, so a chapter stop keeps `resume_pos`.

**Prompt for a new Claude Code session:**
```
The PR branch is untrusted code from a contributor: read it before running anything from it. Repo music-assistant/server, PR #7209 (head 971eebb, base dev). Merge origin/dev into the branch and resolve the one conflict in music_assistant/constants.py by keeping API_SCHEMA_VERSION = 101 (use 102 if server#7292 has landed). In music_assistant/controllers/player_queues/controller.py, _stop_for_sleep_timer sets sleep_timer_stopped for every stop, so an end-of-chapter stop inside the last item ends the queue and mark_ended resets resume_pos. Only set the flag when the stop is at the end of the item, add a test for a chapter stop on the last item, then run pytest tests/controllers/player_queues and pre-commit run --all-files.
```

</details>

## Reviewed this run (20:45 UTC)


<details><summary>[frontend#3079](https://github.com/music-assistant/frontend/pull/3079) `L` · almost ready · waiting for author</summary>

Adds a "This device" item to the TV button menu that shows the now playing dashboard in this browser. The TV button now shows for every non-guest signed-in user. Merges cleanly, CI green, 4 files. New head fbfc84f (adds an accessible close control and leaves Escape to open dialogs). Replaces #3047.

**Human reviews:** OzGav (Team) commented 2026-11-02T01:07Z, [open point](https://github.com/music-assistant/frontend/pull/3079#issuecomment-6566646315): the title may not be accurate (the now playing view exists, this adds a large album art view) and overriding the cast button may not be appropriate; waiting on the author. On #3047 stvncode preferred a single dashboard view and asked MarvinSchenkel for an opinion (no reply). Feedback posted: [review](https://github.com/music-assistant/frontend/pull/3079#pullrequestreview-5704787612), then [follow-up on the new head](https://github.com/music-assistant/frontend/pull/3079#pullrequestreview-5725724152).

Earlier cursor [PROBLEM] and Copilot's three points (close control, Escape with overlays, unmount) are fixed on the new head.

Claude, GPT and Sage on fbfc84f:
- Confirmed [PROBLEM], posted: `DashboardNowPlayingView.vue` L212, the scoped `.now-playing-close` positioning rule should be Tailwind utilities on the Button (Claude and GPT found it).
- Confirmed minor, not posted (GPT): comment above `refreshDashboards` in `ShowDashboardButton.vue` restates the code.
- Confirmed minor, not posted (Sage): the button's aria-label/title still says "Cast dashboard to a device" although it now also shows the dashboard here; the PR body offers to change it.
- Confirmed minor, not posted (Sage): several multi-line comments in `DashboardNowPlayingView.vue` repeat what the code does.

Ready-to-post comment for the tooltip point:
```
The tooltip and aria-label still read "Cast dashboard to a device". Since the menu now also shows the dashboard here (and some roles only see "This device"), something like "Show dashboard" would describe it better.
```
</details>

<details><summary>[server#7163](https://github.com/music-assistant/server/pull/7163) `L` · almost ready · needs maintainer attention</summary>

Adds `move_playlist_tracks`, which moves several playlist tracks as one block that keeps its order. Head a090e4d is a rebase onto dev plus the `API_SCHEMA_VERSION` bump to 101, which fixes the earlier problem. No new findings. CI: lint and pytest 1/3, 2/3 passed, 3/3 was still running.

**Human reviews:** only the author. At 20:43Z apophisnow explained that refusing remove/move while another is running (instead of queueing) is intended, because a queued removal would run on shifted positions; the frontend shows a toast. **Open:** a maintainer has to accept this deviation from backlog#221 ("add and remove work as they do now"). Earlier feedback: [review](https://github.com/music-assistant/server/pull/7163#pullrequestreview-5646478874), [schema bump review](https://github.com/music-assistant/server/pull/7163#pullrequestreview-5702516458) (fixed, thread not yet replied to).

Spec (backlog#221 plus Team comments, block move only): block move keeping order met; 1-based positions met; permission and feature gate met; cache refresh met; per-provider translation met; smart/system playlists read-only met; add and remove as now partly met (deliberate refusal while busy). 8/9 as before.

Review per model: Claude none; GPT 1 minor (private docstrings); OHF-Sage 1 problem (the busy guard on removal, rejected as new: already raised and answered), 3 minor (guard machinery, refresh exception in `finally`, PR description).
</details>

<details><summary>[server#7162 Add the ability to reorder Tidal playlists](https://github.com/music-assistant/server/pull/7162) `L` · almost ready · needs maintainer attention</summary>

Adds `move_playlist_track(s)` to the Tidal provider with one v1 call using the playlist ETag. Head 9422536 is a rebase onto dev; the Tidal commits are unchanged and the stacked #7163 commits are new. No findings. Spec backlog#228 7/7. Goes in only after #7163; title "Feat/tidal playlist reorder" needs fixing.

**Human reviews:** none by Team members; Copilot recommended approval. Earlier [review](https://github.com/music-assistant/server/pull/7162#pullrequestreview-5634146834) stands.

Review per model: Claude none; GPT 1 critical (rejected: `move_playlist_tracks` already uses `max(length, highest position)`, which is the fix for Copilot's earlier critical) and 1 minor; OHF-Sage 1 problem (rejected: `numberOfTracks` excluding videos is existing behaviour of add/remove, no sign it happens in practice), 3 minor (long comments, PR title).
</details>

<details><summary>[server#6802](https://github.com/music-assistant/server/pull/6802) `XL` · almost ready · needs maintainer attention</summary>

Lets item, listing and recommendation reads accept `user` for impersonation. Head 57abc40 changes only a test (+3/−2). Both test problems from the earlier review are fixed and were confirmed and resolved by the responder at 20:17Z. No new findings; merges cleanly, CI green.

**Human reviews:** MarvinSchenkel [review](https://github.com/music-assistant/server/pull/6802#pullrequestreview-5571515653): his 3 points are fixed by fmunkes, but he hasn't confirmed or approved. **Open (waits on Marvin):** confirm and approve.

Not posted (minor): the PR body mentions sonic_similarity caching and FastMCP "confirm" that are not in this diff; two tests were loosened from `assert_called_once_with` to `assert_called_with`; the `_select_provider_id` change is not mentioned in the description (Sage).

Review per model: Claude none (1 minor); GPT 1 critical (rejected: `_catalog_provider` only uses the strict instance lookup for non-library items, whose provider is an exact instance id); OHF-Sage 1 problem (PR description, judged minor) and 3 minor.
</details>

<details><summary>[server#6809](https://github.com/music-assistant/server/pull/6809) `L` · almost ready · needs maintainer attention</summary>

Impersonation on playlist edits, `player_queues/*` commands and lyrics, stacked on #6802. Head 184be8c only merges its base (a test file outside this diff); the PR's own diff is unchanged. No new findings; CI green.

**Human reviews:** Marvin's 3 points (review 5571515960) are fixed by fmunkes, not yet confirmed. **Open (waits on Marvin):** confirm and approve, after #6802 lands and the PR is retargeted to `dev`. Earlier [review](https://github.com/music-assistant/server/pull/6809#pullrequestreview-5704108731) stands.

Review per model: Claude none; GPT 1 critical (not new: shuffle/repeat/seek on a grouped child checking the leader's queue was raised in r4285174746 and the author says it matches pause, next and play on dev) and 1 minor (docstring); OHF-Sage 1 problem (rejected: lyrics are shared household metadata, and the refresh as the server is what Marvin asked for).
</details>

## Reviewed this run (19:44 UTC)

<details><summary>[server#3611](https://github.com/music-assistant/server/pull/3611) `XL` · not ready yet · waiting for author</summary>

New `dlna_receiver` plugin (SSDP, SOAP, GENA; one UPnP renderer per eligible MA player), v1.3.0 on the player-bound `connected_players` model. All earlier Bot-MArley/Marvin/OzGav points look fixed in code, but OzGav's CHANGES_REQUESTED (Aug 2, 650e850f) was never withdrawn and no Team member approved the head. New problems found this run (not yet on the PR, see below). CI green.

**Human reviews:** **OzGav (Team): outstanding CHANGES_REQUESTED on 650e850f, plus three Sep 7 points the author fixed (rename to `owner_player_id`, remove conftest.py, remove the deferred import): OPEN, waiting on OzGav.** **MarvinSchenkel (Team): ~25 points over three rounds (last COMMENTED on 538e0b7d, Aug 9), author says all fixed: OPEN, waiting on Marvin.** marcelveldt (Team): fine to add as long as maintained. Open maintainer call: the `dlna` player provider should skip these virtual renderers (author proposes a separate upstream change; patch in the author's repo). No Team approval.

**Feedback posted:** none this run (the responder replied in the threads on this head at 19:25Z (counts as the post for this head); no new review).

**Review (team only):**
- Claude: 0 critical, 9 problem, 14 minor.
- **problem** strings.json / translations/en.json / `__init__.py` still describe `target_players`; the shared `connected_players` description says an empty selection keeps the plugin idle, but an empty selection creates a renderer for every eligible player.
- **problem** provider.py:538-552, 601-614: pause/resume call `output.pause()`/`output.play()` on the Player directly, skipping `mass.players.cmd_pause`/`cmd_play` (playback lock, queue/group handling). Reconcile with `can_play_pause=False`.
- **problem** renderer.py:458-493 + provider.py:649-657: SetVolume/SetMute set cached state before the player command and let `MusicAssistantError` escape, so the control point gets a bare HTTP 500 instead of a UPnP fault.
- **problem** PR description is a long Features/Architecture/Files/Testing/Notes essay; the description instructions ask for a few sentences in the author's own words.
- **problem** metadata.py:66-68 (consumed at provider.py:565): `upnp:albumArtURI` from the DIDL sent by any LAN control point goes unvalidated into `StreamMetadata.image_url`, which the server fetches for palette extraction: blind SSRF that bypasses `validate_outbound_url`. Validate it like the stream URL.
- **problem** metadata.py:85-90: `parse_duration` raises `OverflowError` on `duration="inf"`/`1e999` (only `ValueError, TypeError` are caught), so a sender can make every GetPositionInfo fail. Catch `OverflowError`.
- **problem** tests/providers/dlna_receiver/test_provider.py: ~25 sync tests call `asyncio.run()` although `asyncio_mode = auto`; the file mixes three styles. Make them plain `async def`.
- **problem** tests: no test of the real `_validate_outbound_url` on a redirect to loopback in `get_audio_stream`; `_on_set_volume`/`_on_set_mute`, HTTP SUBSCRIBE/UNSUBSCRIBE and M-SEARCH ST filtering are untested.
- **problem** No Team-confirmed real-device run, but see hardware note.
- Second opinions (both `ok` for this head): GPT: ssdp.py:172 `ssdp:all` single response: confirmed, minor. Pause closing the stream discards the claim: **rejected** (unproven). Stop targets `inst.player_id` instead of the claim owner: confirmed, minor. SetVolume/SetMute bare 500: **confirmed** (problem). Sage: `target_players` strings, direct pause/resume, SetVolume/SetMute errors, PR description essay: **confirmed**; VERSION file, bare `create_task`, scaffolding leftovers, 2 s metadata poll, advanced options, docstring style: confirmed, minor.

Minor items and anything not posted, ready to post:

`ssdp.py:55-103`
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Sockets leak on partial startup failure (`send_sock`, `recv_sock` not closed if the endpoint creation or membership join fails).
```

`ssdp.py:137-197`
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

M-SEARCH only checks `"M-SEARCH" in text`, spawns an uncapped delayed-response task per datagram and answers `ssdp:all` once; byebye sends 3 NTs while alive sends 6.
```

`eventing.py:117-122`
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

GENA callbacks are not tied to the subscriber and unlimited per subscription; cap them.
```

`lifecycle.py:99-100`
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

One failing renderer (busy port) aborts the whole provider startup; catch per player.
```

`scpd/AVTransport.xml`
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Missing GetDeviceCapabilities, GetTransportSettings, Next, Previous, GetCurrentTransportActions; RenderingControl lacks ListPresets/SelectPreset.
```

`renderer.py:381-385`
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Stop with no claim returns 701; UPnP Stop is valid in any state, so succeed as a no-op.
```

`provider.py:618-627`
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Stop/Pause target `inst.player_id`, not the claim owner.
```

`provider.py:146-156`
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

`bind_ip` and `http_port` should be `category="advanced"`.
```

`misc`
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Magic SOAP codes/timeouts, long private docstrings and obvious comments, wall-clock `time.time()` for elapsed time, DIDL logged at INFO, VERSION file unused, `"__default__"` fallback dead code, repeated SOAPAction parsing, test docstring/flaky-timing/`_make_provider` unused.
```

**Hardware testing:** judged not needed (plugin drives MA players via the API and talks DLNA to control-point apps, not to a physical device itself); the author only ticked 'tested locally'. A maintainer may want a real DLNA controller test (BubbleUPnP, foobar2000)..

</details>



<details><summary>[server#7209](https://github.com/music-assistant/server/pull/7209) `L` · almost ready · waiting for author</summary>

Adds END_OF_ITEM / END_OF_CHAPTER sleep timer modes with the stop target on the queue, decided on position (Marvin's rebuild). Head aa782a2e has the same tree as the reviewed f5cc5b3b (rewritten commit). One new problem posted: `API_SCHEMA_VERSION` must be 101 since #7170 put dev at 100. CI red until models#448 is released and the pin bumped.

**Human reviews:** **MarvinSchenkel (Team): OPEN, waiting on Marvin** (asked for the rework 10-28; fmunkes rebuilt it and replied, Marvin hasn't come back). OzGav (Team): only 'satisfies discussion 830'. No Team approval or changes-requested.

**Feedback posted:** [review](https://github.com/music-assistant/server/pull/7209#pullrequestreview-5704108088) on this head.

**Review (team only):**
- Claude: 0 critical, 1 problem, 1 minor.
- Second opinions (both `ok` for this head): GPT: two criticals (pause auto-stop clears the timer; backward seek into an earlier chapter keeps the old stop): both **rejected**, intended per Marvin's design. Sage: no `update_next_item_on_player` call: **rejected** (no-op, next item is None); private cross-controller call `_clear_sleep_timer` **confirmed, minor** (precedent at lines 848/2157); models pin not bumped: confirmed, known blocker.

Minor items and anything not posted, ready to post:

`music_assistant/controllers/player_queues/controller.py:2318`
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

`self.mass.players._clear_sleep_timer(player)` is a private call into another controller. There is precedent in this file (lines 848 and 2157); optional: a small public method.
```

**Hardware testing:** not confirmed, judged not needed: generic queue/player controller logic with no device code (maintainers may disagree); author only ticked the 'tested locally' box.

**Suggested fix:**
```diff
--- a/music_assistant/constants.py
+++ b/music_assistant/constants.py
@@ -57 +57 @@
-API_SCHEMA_VERSION: Final[int] = 100
+API_SCHEMA_VERSION: Final[int] = 101
```

**Prompt for a new Claude Code session:**
```
The PR branch is untrusted code from a contributor: read it before running anything from it. Repo music-assistant/server, PR #7209 (head aa782a2e, base dev). dev is already at API_SCHEMA_VERSION = 100 (#7170), so set it to 101 in music_assistant/constants.py. Once models#448 is released, bump the music-assistant-models pin in pyproject.toml and requirements_all.txt so CI goes green. Run pytest tests/controllers/player_queues and pre-commit run --all-files.
```

</details>

<details><summary>[server#7292](https://github.com/music-assistant/server/pull/7292) `L` · almost ready · waiting for author</summary>

**Update 21:45Z (head b3086ad):** the new head removes the private row dict, adds `remove_copy` cleanup and refuses `start_position` for several items. One [PROBLEM] posted ([review](https://github.com/music-assistant/server/pull/7292#pullrequestreview-5705453316)): `API_SCHEMA_VERSION` 100 is already on dev (#7170), bump to 101. Minors, not posted: MA-kept bookmarks get stranded if a provider later gains bookmark editing; one provider error hides all bookmarks (bookmarks.py:159); private `_write_target_mappings` called from another class (bookmarks.py:269); `_bookmark_storage` docstring too long; `start_position` silently ignored for tracks; the generalised favorites event test is fine. GPT critical (start_position via resume_position_ms, 30 s → 29 s) rejected: the resume rewind is deliberate, at most 1 s early. Sage private-method point confirmed as minor. Verdict now almost ready, waiting for author.

Per-user bookmarks for audiobooks and podcast episodes, kept by the provider when it supports editing and by MA otherwise (new `bookmarks` table, created on startup; no migration needed). Head 0ae09c74 carries the user id in the event data (matches models#451) and the earlier Copilot points are fixed. CI is red only because the models pin lacks models#451: merge and release it, then bump the pin here.

**Human reviews:** fmunkes (author): replies only. Copilot's three points addressed in code. No open Team points found; the earlier note about a shared-account bookmark question is not on the PR. No Team approval or changes-requested.

**Feedback posted:** [review](https://github.com/music-assistant/server/pull/7292#pullrequestreview-5704109942) on this head.

**Review (team only):**
- Claude: 0 critical, 0 problem, 3 minor.
- Second opinions (both `ok` for this head): GPT: critical (provider gains bookmark-edit support after local bookmarks exist, so those rows can't be deleted): **rejected** as speculative. Private docstring minor: confirmed. Sage: docstring and loosened test assertion: **confirmed, minor**.

Minor items and anything not posted, ready to post:

`music_assistant/controllers/music/bookmarks.py:200`
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Private-method docstrings stay at one line, e.g. 'Return the user's row of a copy, and the provider storing its bookmarks.'
```

`tests/controllers/webserver/test_event_dispatch.py:285`
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Parametrizing the favorite test and loosening its assertion to `sent == "user1" or sent["user_id"] == "user1"` weakens the favorite check. A separate bookmark test would keep it strict.
```

`music_assistant/controllers/music/bookmarks.py:231`
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Calls the private `self.mass.music._write_target_mappings(...)` from a sibling controller; all other callers are inside `controller.py`. Optional: a public wrapper.
```

**Hardware testing:** not needed.

No code fix is needed from the author; it waits on the dependency and the Team members named above.

</details>


<details><summary>[frontend#3076](https://github.com/music-assistant/frontend/pull/3076) `M` · almost ready · needs maintainer attention</summary>

Moves the genre page from InfoHeader to the shared DetailHero (new GenreHero, row registry with RowsEditor, description row, lucide icons). View switch is now a header button and `additionalMenuItems` is gone; DetailHero rebuilds its menu when `editableRows` changes (tested). Earlier requested changes (source badge, scoped CSS, Edit rows after view switch) are fixed in the head. The responder's 18:20Z note that the view switch was 'still to come' is stale. CI green.

**Human reviews:** **pierosavi (Team): OPEN, waiting on pierosavi** (wanted the view switch in the header and #2926 merged first; both are in the head, he hasn't come back). stvncode (Team): asked for his view, only replied #2926 merged. dmoo500 (not Team, author) replied to everything. No Team approval, no changes-requested.

**Spec ([backlog](https://github.com/music-assistant/backlog/issues/329)):**

| Requirement | Result | Evidence |
|---|---|---|
| Move GenreDetails off InfoHeader onto DetailHero | met | GenreDetails.vue uses GenreHero, which wraps DetailHero |
| Keep merge and delete for library managers | met | GenreHero.vue `canManageGenre` |
| Decide whether sections join a rows registry | met | `genreRows.ts` covers the six rows; discovery shelves stay dynamic |
| Delete InfoHeader.vue once all pages are done | not applicable | later work |

Nothing beyond the spec that it says must stay unchanged.

**Feedback posted:** [review](https://github.com/music-assistant/frontend/pull/3076#pullrequestreview-5703596535) on this head.

**Review (team only):**
- Claude: 0 critical, 0 problem, 2 minor.
- Second opinions (both `ok` for head 2d5ede5; GPT: no findings; Sage findings repeat the earlier ones, the 'PR too large' and race-guard points from the second opinions are rejected as not realistic problems for this cohesive feature). Previous head: GPT: no findings. Sage: `availableRows` computed over a constant (GenreDetails.vue:196), **confirmed, minor**.

Minor items and anything not posted, ready to post:

`src/views/GenreDetails.vue:196`
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

`availableRows` copies a constant and never changes, so a computed isn't needed. Pass `GENRE_ROW_IDS` straight to `genreRows.resolve` and `:available-ids`.
```

`src/components/genre/genreRows.ts`
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Artist, album and track rows have a small test for their registry. A short test (rows and ids, order/hidden resolve) would match that.
```

**Hardware testing:** not needed (UI only).

No code fix is needed from the author; it waits on the dependency and the Team members named above.

</details>


<details><summary>[frontend#3040](https://github.com/music-assistant/frontend/pull/3040) `XL` · almost ready · needs maintainer attention</summary>

Share-link preview dialog, `/share` landing view and shared-playlist import (needs server#7172, now out of draft but unmerged). Head 2d5ede5 is a merge of main that keeps both the `/share` and `/statistics` routes, so it merges cleanly again. Earlier findings still hold (minors only). CI was still running at 05:45Z. Waiting on OzGav's decision about the #3035 overlap.

**Human reviews:** **OzGav (Team): 'clash with #3035?' (10-25), the author replied twice, OzGav hasn't come back: OPEN, waiting on OzGav** (earlier state said addressed; corrected). No Team approval or changes-requested.

**Feedback posted:** none this run (the new head only merges main; the earlier Bot-MArley reviews stand and the second opinions add nothing new).

**Review (team only):**
- Claude: 0 critical, 1 problem, 8 minor.
- **problem** Merge conflict in src/plugins/router.ts: please rebase and keep both the `/statistics` and `/share` routes.
- Second opinions (both `ok` for this head): GPT: no findings. Sage: provider host/base-URL tables duplicate the server's (confirmed, minor, already raised, author declined); `isUnresolvedSharedTrack` relies on `builtin` + `share-preview://` ids (confirmed fact, server-side note); ~45 lines of share-search logic inline in `ItemContextMenu.vue` (confirmed, minor); counters + `dialogActive` reconciliation duplicated in ShareLinkDialog/ShareView (confirmed, minor); `item.uri === uri` dead code (**rejected**); unused `encodeSharedTrack` and `en.json` keys (confirmed).

Minor items and anything not posted, ready to post:

`src/helpers/share_links.ts:99`
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

`encodeSharedTrack` is only used by its own test. Remove it and its test, or use it.
```

`src/translations/en.json:~2288`
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Unused keys `share.link_copy`, `share.playlist_tracks`, `share.show_track`.
```

`src/composables/useShareLinkPreviewMenuItem.ts:20`
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

No Vue reactivity, so it is a plain helper; pure functions go in `src/helpers/`.
```

**Hardware testing:** not needed.

</details>

<details><summary>[frontend#2710](https://github.com/music-assistant/frontend/pull/2710) `M` · almost ready · needs maintainer attention</summary>

Copy button for an optional `copy_text` on FORM and EXTERNAL setup-flow steps. Follows the project rules; no critical or problem findings. Labelled 'Waiting on backend' (server#6268, models#395). 36 commits behind main.

**Human reviews:** **stvncode (Team): 'can i let you rebase this one pls?' (10-09), author rebased 10-23, stvncode hasn't come back: OPEN, waiting on stvncode.** OzGav only added the 'Waiting on backend' label. No Team approval.

**Feedback posted:** none this run (head unchanged, Bot-MArley review 5623927232 stands; no new post).

**Review (team only):**
- Claude: 0 critical, 0 problem, 2 minor.
- Second opinions (both `ok` for this head): GPT: no findings. Sage: duplicated copy-text row in FORM and EXTERNAL branches (SetupFlowDialog.vue:115): **confirmed, minor**.

Minor items and anything not posted, ready to post:

`src/components/SetupFlowDialog.vue:57 and :115`
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

The copy-text row is duplicated in the FORM and EXTERNAL branches and the copies already differ (only one sets `type="button"`). Pull it into one small component or shared block.
```

`src/components/SetupFlowDialog.vue`
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

`copyExternalText` also serves the FORM step; rename to `copyStepText`.
```

**Hardware testing:** not needed.

No code fix is needed from the author; it waits on the dependency and the Team members named above.

</details>

<details><summary>[models#451](https://github.com/music-assistant/models/pull/451) `S` · almost ready · needs maintainer attention</summary>

**Update 21:45Z (head f7c3dc0):** only renames two fields (`provider_instance`, `item_id`). [Review posted](https://github.com/music-assistant/models/pull/451#pullrequestreview-5705455492), no requested changes. Marvin's [event payload point](https://github.com/music-assistant/models/pull/451#discussion_r4412798645) is fixed but he has not accepted it (open, waits on him). Minor, not posted: add inline comments to `MediaItemBookmark` fields (`start` in seconds, meaning of `stored_by_music_assistant`). Sage's two problems rejected: the fields are used by clients (frontend#3074 Chapters.vue).

Adds `MediaItemBookmark`, `EventType.BOOKMARKS_UPDATED` and four bookmark provider features. Head 8a837e24 drops the separate payload class and carries the user id in `MassEvent.data`, as Marvin asked. No findings. server#7292 depends on this being merged and released. CI green.

**Human reviews:** **MarvinSchenkel (Team): OPEN, waiting on Marvin** (use `MassEvent.data`; fmunkes replied 'Changed now' at 19:24Z and pushed 8a837e2, Marvin hasn't come back). No Team approval or changes-requested.

**Feedback posted:** [review](https://github.com/music-assistant/models/pull/451#pullrequestreview-5704109201) on this head.

**Review (team only):**
- Claude: 0 critical, 0 problem, 2 minor.
- Second opinions (both `ok` for this head): GPT: no findings. Sage: `stored_by_music_assistant` leaks server state (metadata.py:126) and `provider_instance_id`/`provider_item_id` duplicate the uri (metadata.py:124): both **rejected**, frontend#3074 uses all three fields as part of the client contract.

Minor items and anything not posted, ready to post:

`tests/test_media_item_bookmark.py`
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Optional: `tests/test_media_item_favorite.py` has a test for the new enum member of its event; none for the four bookmark features. The server tests cover the event, so fine to skip.
```

**Hardware testing:** not needed.

No code fix is needed from the author; it waits on the dependency and the Team members named above.

</details>

<details><summary>[models#447](https://github.com/music-assistant/models/pull/447) `M` · ready to merge · needs maintainer attention</summary>

Adds `ItemShareLink` and `ItemShareInfo` dataclasses for the server's share command. Purely additive, conventional, tested. CI green. GPT and Sage are `ok` for this head now (the earlier GPT failure was an auth error). Author jetersen is a first-time contributor and the repo has no auto-approval for people.

**Human reviews:** No human reviews or comments. No Team approval or changes-requested.

**Feedback posted:** none this run (head unchanged, Bot-MArley review 5638097041 stands; no new post).

**Review (team only):**
- Claude: 0 critical, 0 problem, 1 minor.
- Second opinions (both `ok` for this head): GPT: no findings. Sage: reuse `ProviderMapping` (**rejected**: it carries internal fields and an optional url), field comments (confirmed, minor).

Minor items and anything not posted, ready to post:

`music_assistant_models/sharing.py:14 and :24`
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Could you add short `#` comments above `text` and `url`? For example, when `text` is set instead of links, and that `url` is a public provider page, not a playback URL.
```

**Hardware testing:** not needed.

</details>

<details><summary>[aiosonos#195](https://github.com/music-assistant/aiosonos/pull/195) `L` · ready to merge · needs maintainer attention</summary>

`stop()` now sends the local-API `playbackSession leaveSession` instead of `suspend` plus a fake `loadStreamUrl clear`, with a throwaway session as fallback; namespace events go through `_deliver_event` so reply and event keep wire order. Changed tests follow the new behaviour (checked, no hidden regression). Hardware confirmed by the author on an Era 300, a Play:3 and an Arc. Author mnestrud is not in the Team list; no auto-approval for this repo. CI green. New to triage this run.

**Human reviews:** No reviews. One issue comment by the author at 19:34Z ('FYI leaveSession is u', truncated, no actionable point). No Team approval or changes-requested.

**Feedback posted:** [review](https://github.com/music-assistant/aiosonos/pull/195#pullrequestreview-5704110020) on this head.

**Review (team only):**
- Claude: 0 critical, 0 problem, 5 minor.
- Second opinions (both `ok` for this head): GPT: long private docstrings: confirmed, minor. Sage: unused `queue_version` (confirmed, minor), docstring firmware trivia (confirmed, minor), private docstrings (confirmed, minor), PR description is AI-written changelog: **rejected/unverified** (the description discloses it; the cited org AI policy was not readable, a maintainer can decide).

Minor items and anything not posted, ready to post:

`aiosonos/group.py:~709 and aiosonos/api/websockets.py:~303`
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

The private helpers `_clear_queue` and `_deliver_event` have long docstrings describing internals (and a `Raises` line). A one-line summary plus a short inline comment would be enough.
```

`aiosonos/api/namespaces/playback_session.py:258`
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

The public `leave_session` docstring says which firmware it was verified on. That belongs in the PR, not in what a caller needs to know.
```

`aiosonos/api/namespaces/playback_session.py:252`
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Nothing passes `queue_version` yet, so it could wait until it is needed.
```

`aiosonos/group.py:~337`
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Question: if `active_session_id` is stale and line-in or another app is playing, `ERROR_INVALID_OBJECT_ID` now ends the stop without stopping anything. Is that case covered?
```

`tests/test_send_command_timeout.py`
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

`test_stop_fallback_refusal_is_still_suppressed`: the name no longer matches, the refusal is now logged.
```

**Hardware testing:** confirmed by the author in the PR body (Era 300, Play:3, Arc).

</details>


## Reviewed this run (18:45 UTC)

<details><summary>[server#6948](https://github.com/music-assistant/server/pull/6948) `XL` · not ready yet · needs maintainer attention</summary>

**Update 21:45Z:** GPT and Sage results for this head were already `ok`; the stale `no GPT review` badge is cleared, the earlier assessment stands.

Adds `web_kiosk`, a new player provider (HTTP/WebSocket server on port 8098) that turns a browser into an MA player, in HTML5 flow or Sendspin mode, with URL builder, lyrics, waveform, opt-in Party QR and an allowlisted `/api` proxy. Head `aefcd31` (1.1.3), +12437 across 44 files, clean merge, CI green. New provider, so never auto-approved. Usage-policy check: no concerns. The earlier bot points on Party QR, `/api` allowlist, bundle source and test doubles are fixed; one stays open.

**Human reviews:** [MarvinSchenkel asked](https://github.com/music-assistant/server/pull/6948#issuecomment-6359253609) why the provider is needed next to the Sendspin web player; the author [replied](https://github.com/music-assistant/server/pull/6948#issuecomment-6361329952), Marvin has not accepted: open, waiting on Marvin. Maintainer decision: take on a 12k-line provider developed in and synced from another repo. **Hardware:** confirmed on a Lenovo TB-J606L for 1.1.1 ([comment](https://github.com/music-assistant/server/pull/6948#issuecomment-6499405000)); the 1.1.2/1.1.3 changes (task ownership, seek fix, `cmd_set_members` fallback) are not confirmed. **Feedback:** nothing new posted (earlier [review](https://github.com/music-assistant/server/pull/6948) on this head already covers the open point).

**Review (team only):**
- **problem** `sendspin_bridge.py:256` (already raised by an earlier bot review, open): `parent.device_info.add_identifier` changes state of a `universal_player`-owned player. Author documents it as an exception (no hand-off API yet, his repo issue #44). Maintainer decides, or a hand-off API is added. Sage rated it critical; kept as problem since it is a documented exception.
- GPT critical `provider.py:409` (removal of the Sendspin client id for linked leaders/followers): **rejected**, `cmd_set_members` resolves the member through the players controller and the author tested the fallback on hardware; nothing shows the failure.
- Sage problems on cross-provider references (`party.py:62`, `sendspin_bridge.py:116`), the `/api` proxy (`http_server.py:360`), `PlaybackClaim` complexity (`player.py:631`), bare `except` (`http_server.py:799`), PR description: **not posted**; the first three are inherent to the design and covered by Marvin's open question, the Party QR route was accepted earlier, the rest are minor.
- minor `http_server.py:187-308`: ten near-identical `broadcast_*` methods; a `_broadcast` helper would cut ~80 lines.
- minor `provider.py:795-820`: the 30-minute idle loop looks unreachable (players are unregistered 5 s after their last socket closes).
- minor `player.py:129,307,417` `current_stream_url` only read by tests; `player.py:133,149,180` `output_format` never read; `http_server.py:354` `/stream/{player_id}.mp3` route never matches.
- minor `sendspin_bridge.py:255`, `party.py:41`, `player.py:159`: "issue #44" / "spec 0009" refer to another repository.
- minor defensive `getattr` on typed objects: `http_server.py:1006-1013`, `provider.py:606-613,639,738`.
- minor docstrings: private methods with long docstrings or `:param:` (`http_server.py:1017-1021,1217-1222,1230-1235,1251-1258,1264-1269,1334-1339`, `player.py:560-566`); public docstrings that explain internals (`provider.py:267-274,283-288,493-501`).
- minor INFO logging of every transport command and the stream URI (`player.py:303,381,393,406`); private state used across classes (`sendspin_bridge.py:267`, `player.py:652-696`).
- static assets (no critical/problem): minor `web.js:62,70` `?token=` fallback and a stored token that can't be cleared; `url-builder.js:16-17` no hint to use a low-privilege token; `web.js:1519-1528` relies on private SDK `_on*` fields; `sendspin/README.md:21-23,28-32` inaccurate or history wording; indentation in `web.js:1575-1593`, `builder-login.html:35-45`.
- tests: **problem** (not posted: the head already has reviews, so it stays here for a maintainer) tests refer to `CLAUDE.local.md`, which is not in the repo (`conftest.py:23,282,308`, `test_invariants.py:1`, `test_playback_claim.py:1`, `test_shadow_state.py:4`); minors: unused `_kiosk_queue` (`test_provider.py:971`), copied docstring (`test_browser_registration.py:486`), wall-clock sleeps (`test_provider.py:121,136,152`, `test_http_server.py:262,281,320,324`, `test_browser_registration.py:1216,1384`), double `gather` (`test_sendspin_bridge.py:184`), history comment (`test_provider.py:316`), idle-timeout only tested on the keep side (`test_provider.py:263`), asserts copy wording (`test_init.py:57`).
- Skipped: vendored minified `static/web/sendspin-js/index.js` (hash matches BUILD.json, provenance checked, not rebuilt), `package-lock.json` (only registry URLs/integrity checked), the FLAC probe.

Ready-to-post comment for the tests problem (not posted yet, flagged for a maintainer):
```
[PROBLEM] These files point to `CLAUDE.local.md` for the lock hierarchy and suite rules, but that file isn't in the repo, so a contributor who trips one of the autouse guards is sent to a document they can't read. Please state each rule inline and drop the references.
```

</details>

<details><summary>[frontend#3072](https://github.com/music-assistant/frontend/pull/3072) `M` · almost ready · needs maintainer attention</summary>

Adds this device's own (hidden) player to "Transfer queue", listed first with a separator, plus a shared `getPlayerIcon` helper used by "Transfer queue" and "Play on". By pierosavi (Team); head `aa6df4c`, clean merge, behind main by 5, CI green, before/after screenshots in the body. No findings.

**Human reviews:** stvncode (Team) has two points, both fixed in code in `8d773d7`: [shared icon helper](https://github.com/music-assistant/frontend/pull/3072#pullrequestreview-5701810218) and [`icon: null` handling](https://github.com/music-assistant/frontend/pull/3072#discussion_r4415429894). Neither is accepted yet: open, waiting on stvncode. After that it is ready for a maintainer to merge.

**Spec ([backlog#364](https://github.com/music-assistant/backlog/issues/364)) 4/4 met:** this device offered on itself (met, filter in `player_menu_items.ts` and test), nobody else can push a queue onto a personal device (met, other hidden players stay out), player icon (met), this device first with a divider (met). **Hardware:** not applicable. **Feedback:** [review](https://github.com/music-assistant/frontend/pull/3072#pullrequestreview-5703331482) (no requested changes).

**Review (team only):** Claude none. GPT: minor `src/helpers/context_menu_item.ts:19` comment only restates `separatorAfter` (**confirmed**, minor, not posted). Sage: none.

Ready-to-post comment:
```
Nit: this comment just restates the `separatorAfter` property name, so it can go.
```

Suggested fix, nothing needed beyond stvncode's confirmation.

</details>

<details><summary>[frontend#3034](https://github.com/music-assistant/frontend/pull/3034) `M` · almost ready · needs maintainer attention</summary>

**Update 21:45Z:** GPT and Sage results for this head were already `ok`; the stale `no GPT review` badge is cleared. Still has a merge conflict with main.

Shows a finished/in-progress badge on audiobook collections (list rows and header) and keeps their count, duration and covers when a listing is filtered, using server-computed collection metadata (server#7170 and models#444 are merged). By fmunkes (Team); head `52e1407`, **merge conflict** in `DetailHero.vue` (only a reworded comment above `phoneArtwork`, trivial rebase), 7 behind main, CI green. No critical or problem findings.

**Human reviews:** MarvinSchenkel (Team) [asked stvncode to review](https://github.com/music-assistant/frontend/pull/3034) after the backend merged: open, waiting on stvncode. Open question for a maintainer from the earlier bot review: whether `MIN_SERVER_SCHEMA_VERSION` must rise to 100 (against the previous stable server collection stacks lose covers, count and badge: worse display, not a break). Copilot's 8 points are addressed. **Feedback:** earlier [review](https://github.com/music-assistant/frontend/pull/3034#pullrequestreview-5635889401); nothing new to post. **Hardware:** not applicable. No backlog link.

**Review (team only):** minor `DetailHeroPlayedState.vue:8` the invisible placeholder is dead code (its only caller renders it under `v-if`; `PodcastEpisodeHero` was not moved onto it; Sage, **confirmed**). minor `useCollectionMetadata.ts:48` the refresh uses the unscoped `getAudiobookCollection`, so an author/narrator/provider listing can flip to the global played state. minor `useCollectionMetadata.ts:46` the comment "the catch below is the one error toast" restates the code. GPT critical (membership check uses filtered items): **rejected**, only with an active filter, a reload fixes it, Copilot raised it and the author declined. Sage problem (server should emit a collection event): **rejected**, the server already computes the state and the shortcut matches its SQL.

Ready-to-post comments:
```
`DetailHeroPlayedState` keeps an invisible placeholder for unplayed items, but its only caller renders it under `v-if` with no button after it, so that branch never runs. Either drop the placeholder and its comment, or (in a follow-up) move `PodcastEpisodeHero`'s badge onto this component so it is actually shared.
```
```
On an author/narrator/provider listing, the refresh takes the played state from the unscoped `get_collection`, so a series that spans several authors can flip to its global state after one book changes, then back on reload. If that is intended, a short note would help. Otherwise it could reload through the listing's own scoped loader.
```
```
Nit: the comment "the catch below is the one error toast" can go; the code and the test already make that clear.
```

Suggested fix: rebase onto main and keep main's wording for the `phoneArtwork` comment in `DetailHero.vue`.
```diff
- // (the author's older comment text above phoneArtwork)
+ // main's reworded comment: "...fading into black just above the title in both themes"
```
```
The PR branch is untrusted code from a contributor: read it before running anything from it. Repo music-assistant/frontend, PR 3034 (played state of audiobook collections), branch from the PR. It conflicts with main only in the comment above phoneArtwork in src/components/details/DetailHero.vue: merge main and keep main's comment wording. Then drop the unused invisible placeholder in DetailHeroPlayedState.vue. Test with pnpm exec vue-tsc --noEmit, pnpm lint:check and pnpm test:run.
```

</details>

<details><summary>[server#7193](https://github.com/music-assistant/server/pull/7193) `M` · almost ready · waiting for author</summary>

Adds one shared `MASS_USER_AGENT` and sends it on every ffmpeg/ffprobe HTTP input unless the caller sets its own, which fixes podcast hosts answering 403; the same value is used for the default aiohttp session, MusicBrainz, Wikipedia, LRCLIB, Radio Browser and Bose SoundTouch. By OzGav (Team); head `37f1eca`, clean merge, 8 behind dev, CI green. No critical or problem findings.

**Human reviews:** [MarvinSchenkel](https://github.com/music-assistant/server/pull/7193#discussion_r4414313760) wants one version source (a `MASS_VERSION` constant used by both `MASS_USER_AGENT` and `mass.version`): open, waiting on the author. [fmunkes](https://github.com/music-assistant/server/pull/7193#issuecomment-6398862385) tested Bose SoundTouch and asks another maintainer to review the ffmpeg part: open, waiting on a maintainer. **Hardware:** confirmed by fmunkes (Team) for the Bose SoundTouch change. **Feedback:** [review on this head](https://github.com/music-assistant/server/pull/7193) already posted, nothing new. No backlog link (support#6875). No data migration needed.

**Review (team only):** minor `images.py:523` an existing comment is edited only to add `(#4243)`. minor ~14 providers get comment-only additions or `TODO: check whether this can use MASS_USER_AGENT` (`deezer/gw_client.py:23`, `ard_audiothek/__init__.py:102`, `orf_radiothek/__init__.py:265,281`, `nicovideo/constants.py:22`, `storytel/storytel_helper.py:198`, and others). minor `musicbrainz/api_client.py:65`, `wikipedia/__init__.py:198`, `lrclib/__init__.py:160` per-request User-Agent is redundant now that the session default starts with `MASS_USER_AGENT`. GPT: none. Sage: RSS feed UA problem **rejected** (feed fetch keeps its browser UA, `podcast_parsers.py:56`), unrelated provider comments **confirmed as minor**, redundant UA **confirmed**, images.py **confirmed**, version duplicate **already raised by Marvin**.

Ready-to-post comments:
```
Small one: this existing comment only gains a PR reference. Could you leave it as it was? `git blame` already points to the PR.
```
```
Optional: the comments and TODOs on provider-specific user agents don't change behaviour. Consider dropping the TODOs in favour of one backlog issue that lists ARD, ORF, nicovideo and Storytel, so this bugfix diff stays focused on the ffmpeg change.
```
```
Optional: the session's default user agent now starts with `MASS_USER_AGENT`, so these per-request `User-Agent` headers could simply be dropped.
```

Not auto-approved: Team author with an open maintainer point, and it spans many providers and core files.

</details>

## Reviewed in the previous run (17:45 UTC)

<details><summary>[frontend#3035](https://github.com/music-assistant/frontend/pull/3035) `XL` · almost ready · needs maintainer attention</summary>

**Head:** `aa7a82b`

**Summary**
Adds a Share entry (copy link/text on desktop, native share sheet on mobile) to item, queue-item and fullscreen-player menus via new server command music/share_item, prepared when the menu opens. CI green, mergeable (36 commits behind main). Two confirmed problems are already posted on this head (follow-up review 2026-10-29): the unnecessary MIN_SERVER_SCHEMA_VERSION bump to 100 and getters with side effects / over-engineered race handling. Depends on server#7173 (still draft, and its 99->100 bump now collides with dev already at 100) and models#447 (open). OzGav's question about overlap with competing frontend#3040 (+ server#7172) is open: the author left the choice to the team. Next move: maintainers pick an implementation; nothing new to post.

**Findings (team only)**
- `problem` src/plugins/api/index.ts:102 (claude, confirmed: True) MIN_SERVER_SCHEMA_VERSION raised 96 -> 100 without need: a missing music/share_item just hides Share (suppressGlobalError + silent catch), so the previous stable server does not break; and server dev is already at schema 100 from an unrelated change while server#7173 (still draft) also bumps 99->100, so 100 does not even guarantee the command exists.
- `problem` src/plugins/api/index.ts:102 (sage, confirmed: True) (Sage #3) Raising MIN_SERVER_SCHEMA_VERSION to 100 forces older-server web-app users to update though Share degrades silently.
- `problem` src/composables/useItemSharing.ts:93 (claude, confirmed: True) disabled/hide getters call checkContext(), which mutates state, prepareGeneration and menuItem.action/subItems during render; derived state should be side-effect free.
- `problem` src/composables/useItemSharing.ts:93 (sage, confirmed: True) (Sage #0) Getters with side effects (same as above).
- `problem` src/composables/useItemSharing.ts:66 (sage, confirmed: True) (Sage #1) Race handling (generation counter, context snapshots, live-access getters, repeated invalidation) is far heavier than a Share action needs; KISS.
- `problem` src/composables/useItemSharing.ts:144 (sage, confirmed: False) (Sage #2) Bare catch turns every share_item failure into a hidden entry.
- `minor` src/components/ProviderDetails.vue:61 (sage, confirmed: True) (Sage #4) Changes the existing 'open provider link' tooltip/menu label to 'Open on {provider}', a separate UI change unrelated to Share; it also leaves tooltip.open_provider_link orphaned in en.json.
- `minor` src/layouts/default/PlayerOSD/Player.vue:156 (sage, confirmed: True) (Sage #5) Removes a blank line in an otherwise untouched file; tests/layouts/Player.test.ts adds curQueueItem handling Player.vue does not need. Unrelated churn.
- `minor` src/helpers/queue_item_menu_items.ts:47 (sage, confirmed: True) (Sage #6) Share block inserted between the 'go to this item's radio' comment and the radio code it describes.
- `minor` src/translations/en.json:1561 (sage, confirmed: True) (Sage #7) provider_links.load_failed is added but unused.
- `minor` src/composables/useItemSharing.ts:71 (sage, confirmed: True) (Sage #8) checkContext compares store.currentUser by identity; App.vue replaces the user object on PROVIDERS_UPDATED refresh and ProfileSettings save, so an open menu's Share click then toasts 'Failed to copy/share' though nothing relevant changed.
- `minor` src/composables/useItemSharing.ts:554 (claude, confirmed: True) hasShareAccess uses raw strings ['authenticated','initialized'] instead of the existing ConnectionState enum (src/plugins/api/index.ts:141); CLAUDE.md asks for no magic strings.
- `minor` src/translations/en.json:1048 (claude, confirmed: True) tooltip.open_provider_link becomes unused after the ProviderDetails change; remove it or keep the old label.

**Ready-to-post minor comments**
```
[
 {
  "file": "src/components/ProviderDetails.vue",
  "line": 61,
  "body": "This changes the existing \"open provider link\" tooltip and menu label to \"Open on {provider}\". It is a nice touch but unrelated to Share, and it leaves `tooltip.open_provider_link` unused in `en.json`. Could it go in its own PR (or be dropped here)?"
 },
 {
  "file": "src/layouts/default/PlayerOSD/Player.vue",
  "line": 156,
  "body": "Small unrelated churn: this blank-line removal and the `curQueueItem` reset in `tests/layouts/Player.test.ts` are not needed for this feature. Could you revert them?"
 },
 {
  "file": "src/helpers/queue_item_menu_items.ts",
  "line": 47,
  "body": "The share block now sits between the \"go to this item's radio\" comment and the radio code it describes. Could you move it above the comment?"
 },
 {
  "file": "src/translations/en.json",
  "line": 1561,
  "body": "`provider_links.load_failed` is no longer used now that failed lookups hide Share silently. Could you drop it?"
 },
 {
  "file": "src/composables/useItemSharing.ts",
  "line": 554,
  "body": "Could this use `ConnectionState.AUTHENTICATED` / `ConnectionState.INITIALIZED` from `@/plugins/api` instead of the raw strings?"
 }
]
```

**Suggested fix / session prompt**
```
{
 "diff": "--- a/src/plugins/api/index.ts\n+++ b/src/plugins/api/index.ts\n-export const MIN_SERVER_SCHEMA_VERSION = 100;\n+export const MIN_SERVER_SCHEMA_VERSION = 96;\n--- a/src/composables/useItemSharing.ts\n+++ b/src/composables/useItemSharing.ts\n@@\n-  let prepareGeneration = 0;\n-  let context: { uri: string; user: typeof store.currentUser } | undefined = {\n-    uri: item.uri,\n-    user: store.currentUser,\n-  };\n-  const state = reactive({ disabled: true, hide: false });\n-  const checkContext = () => { ... };\n+  let prepareGeneration = 0;\n+  const state = reactive({ disabled: true, hide: false });\n   const menuItem: ContextMenuItem = reactive<ContextMenuItem>({\n     label: \"provider_links.share\",\n     icon: markRaw(Share2),\n     get disabled() {\n-      return state.disabled || !checkContext();\n+      return state.disabled || !hasShareAccess();\n     },\n     get hide() {\n-      return state.hide || !checkContext();\n+      return state.hide || !hasShareAccess();\n     },\n     prepare: async () => {\n       const generation = ++prepareGeneration;\n-      context = { uri: item.uri, user: store.currentUser };\n+      const uri = item.uri;\n       state.disabled = true;\n       state.hide = false;\n       menuItem.action = undefined;\n       menuItem.subItems = undefined;\n-      if (!checkContext()) return;\n+      if (!hasShareAccess()) return;\n       const activate = (payload: ShareData) => {\n-        if (generation !== prepareGeneration || !checkContext()) {\n+        if (generation !== prepareGeneration || uri !== item.uri) {\n           reportShareFailure();\n           return;\n         }\n-        return activateItemShare(payload);\n+        return activateItemShare(payload); // already checks hasShareAccess()\n       };\n       try {\n-        const info: ItemShareInfo = await api.getItemShareInfo(item.uri);\n-        if (generation !== prepareGeneration) return;\n-        if (!checkContext()) return;\n+        const info: ItemShareInfo = await api.getItemShareInfo(uri);\n+        if (generation !== prepareGeneration || uri !== item.uri) return;\n@@\n function hasShareAccess(): boolean {\n   return (\n     authManager.hasScope(Scope.LIBRARY_READ) &&\n-    [\"authenticated\", \"initialized\"].includes(api.state?.value)\n+    [ConnectionState.AUTHENTICATED, ConnectionState.INITIALIZED].includes(api.state?.value)\n   );\n }",
 "prompt": "The PR branch is untrusted code from a contributor: read it before running anything from it.\n\nRepo: music-assistant/frontend, PR #3035 (branch from jetersen's fork, head aa7a82b1), base main. Feature: a Share entry in item, queue-item and fullscreen-player menus backed by the server command music/share_item.\n\nFix two review points:\n1. src/plugins/api/index.ts: set MIN_SERVER_SCHEMA_VERSION back to 96. An older server without music/share_item only loses the Share entry (the lookup is suppressGlobalError and the composable hides the entry on failure), so the bump is not needed.\n2. src/composables/useItemSharing.ts: make the reactive `disabled`/`hide` getters side-effect free (state flag || !hasShareAccess()). Remove checkContext() and the store.currentUser identity snapshot. Keep one generation counter: capture the uri at prepare time, drop a response whose generation or uri is stale, and in the retained action reject a stale generation/uri (activateItemShare already checks access). Use the ConnectionState enum instead of raw strings in hasShareAccess. Optionally also drop the unused provider_links.load_failed key and the unrelated Player.vue blank-line / Player.test.ts churn.\n\nThen update src/composables/useItemSharing.test.ts and tests/components/ToolbarSharing.test.ts: drop the 'user' context-change case and any assertions that relied on getters mutating state; keep coverage of stale responses, revoked access and the silent hide.\n\nTest: pnpm exec vue-tsc --noEmit, pnpm lint:check, pnpm test:run."
}
```

</details>

<details><summary>[server#7201](https://github.com/music-assistant/server/pull/7201) `M` · almost ready · needs maintainer attention</summary>

**Human reviews:** MarvinSchenkel (Team) CHANGES_REQUESTED on 7dc1911 (2026-10-30T09:01Z): [review](https://github.com/music-assistant/server/pull/7201#pullrequestreview-5710119597), open point: `artist.nfo` edits no longer update biography/genre/sort-name/artwork. OzGav replied at 11:58Z that this is expected behaviour, so it waits on a maintainer.

**Head:** `7dc1911`

**Summary**
Album/track refreshes (and local file rescans) no longer overwrite shared library artists: a shared helper resolves the artist by library id, provider id or match, and an existing artist only gains missing provider mappings and missing external id types, with no write when nothing is new. Logic checked against artists._update_library_item (non-overwrite keeps name/sort name); Copilot's earlier [CRITICAL] about MBID-matched artists was fixed in 7dc19112 with a test. 7 new tests, no existing tests changed, CI green. Only minor style points (private docstring length, helper placement / private cross-controller call). Ready to merge; it is outside auto-approval scope (core controllers) so needs a maintainer to approve and merge. Bot-MArley already posted on this head.

**Findings (team only)**
- `minor` music_assistant/controllers/music/media/base.py:3657 (gpt, confirmed: True) Private helper _get_library_artist_id has a multi-line docstring describing matching/merge internals; per the review style a one-line summary (e.g. 'Return the library id of the artist, adding it when it is not in the library yet.') is enough.
- `minor` music_assistant/controllers/music/media/base.py:3657 (sage, confirmed: True) Same docstring point as GPT (private-method docstring explains internals).
- `minor` music_assistant/controllers/music/media/base.py:3674 (sage, confirmed: True) The artist-only helpers live in the generic MediaControllerBase and call the artists controller's private _get_library_item_by_match on another controller instance; consider moving them to ArtistsController as a public method (e.g. get_or_add_library_artist_id) that albums and tracks call.

**Ready-to-post minor comments**
```
[
 {
  "file": "music_assistant/controllers/music/media/base.py",
  "line": 3657,
  "body": "Minor: this is a private helper, so a one-line docstring is enough, e.g. `\"\"\"Return the library id of the artist, adding it to the library when it is not there yet.\"\"\"` The matching details can go."
 },
 {
  "file": "music_assistant/controllers/music/media/base.py",
  "line": 3674,
  "body": "Minor: these two helpers are artist-specific and call the artists controller's private `_get_library_item_by_match`. Consider moving them onto `ArtistsController` as one public method (e.g. `get_or_add_library_artist_id`) that albums and tracks call."
 }
]
```

</details>

<details><summary>[frontend#3049](https://github.com/music-assistant/frontend/pull/3049) `L` · ready to merge · needs maintainer attention</summary>

**Head:** `39ed37b`

**Summary**
Reworks the player options page onto shadcn-vue (Switch/Select/Slider/Input), moves control choice, sorting, parsing and formatting into a tested helper, and re-adds the Options entry to the fullscreen player's settings submenu. Fixes per-keystroke sends and numbers sent as strings, the 0-min_value slider bug and the double error toast. The page now reads options from the reactive api.players store (server sends PLAYER_UPDATED alongside PLAYER_OPTIONS_UPDATED, so updates still arrive). GPT and Sage both returned ok with no findings; only 2 minor findings of our own. Merges cleanly (behind main by 32 commits, no overlap with changed files). Team-authored by fmunkes, so it needs another maintainer to review and merge.

**Findings (team only)**
- `minor` tests/views/PlayerOptionField.test.ts:802 (claude, confirmed: True) Component tests cover only the text/number input commit path; the switch, select (entry key to value mapping) and slider value-commit paths, and their reset on a failed command, are untested. The pure helpers are well covered.
- `minor` src/views/settings/PlayerOptionField.vue:678 (claude, confirmed: True) The catch resets the field without a toast; server errors are toasted by the API layer (handleResultMessage), but a ConnectionLostError is not. Acceptable given the reconnect indicator and consistent with other player commands.

**Ready-to-post minor comments**
```
[
 {
  "path": "tests/views/PlayerOptionField.test.ts",
  "line": 802,
  "body": "Optional: the tests cover the typed-input path well. A case each for the switch, the select (entry key mapped back to its value) and the slider's value-commit, including the reset after a failed command, would cover the rest of the field."
 }
]
```

</details>

<details><summary>[models#448](https://github.com/music-assistant/models/pull/448) `S` · ready to merge · needs maintainer attention</summary>

**Head:** `9f0ce69`

**Summary**
Adds a `SleepTimerMode` StrEnum (duration, end_of_item, end_of_chapter, unknown, with the usual `_missing_` fallback to UNKNOWN) and an optional `Player.sleep_timer_mode` field (default None), plus a test for the round trip, an unknown value and payloads without the key. Purely additive and backward compatible: older payloads deserialize to None, and the Player serialize hooks need no change. It follows the existing enum and field conventions. The companion server PR is music-assistant/server#7209. CI is green (lint, test 3.13/3.14). The PR is 5 commits behind main, but none of those commits touch these files, so it merges cleanly. No findings from any reviewer.

**Findings (team only)**
- none

</details>

<details><summary>[frontend#3050](https://github.com/music-assistant/frontend/pull/3050) `L` · ready to merge · needs maintainer attention</summary>

**Head:** `f842e48`

**Summary**
Adds 'End of track/episode/audiobook' and 'End of chapter' entries to the sleep timer menu, a SleepTimerMode enum, a `mode` argument on setSleepTimer and a `sleep_timer_mode` field on Player. The indicator now shows the item or chapter end while paused. New helper and button tests cover the menu eligibility, selection and the paused label, and CI is green. GPT and Sage results are now both ok: GPT's toast point is confirmed as minor (already raised by Copilot, declined by the Team author), and Sage's test-location point is rejected. No new critical or problem was found, so no follow-up post is needed. Merge only after server#7209 and models#448 (both still open).

**Findings (team only)**
- `minor` src/helpers/sleep_timer.ts:111 (gpt, confirmed: True) The new item and chapter actions call setSleepTimer without a success toast. CLAUDE.md asks for feedback on every user-triggered API call, but the existing duration presets and cancel in this same menu have none either, the indicator appearing gives visible feedback, and failures go through the API's global error reporting. The author (Team) declined it as out of scope, which is reasonable; a follow-up for the whole menu would fix it.
- `minor` src/helpers/sleep_timer.test.ts:1 (sage, confirmed: False) The test is colocated in src/helpers/ rather than in tests/.
- `minor` src/layouts/default/PlayerOSD/PlayerControlBtn/SleepTimerBtn.vue:20 (claude, confirmed: True) `{{ remaining || $t(modeLabel!) }}` puts a non-null assertion and logic in the template. A small `displayText` computed would be cleaner, per CLAUDE.md's guidance to move template expressions to computed properties.
- `minor` src/plugins/api/index.ts:2459 (claude, confirmed: True) MIN_SERVER_SCHEMA_VERSION (96) is not raised. The new menu entries depend only on the queue state, not on sleep_timer_mode, so the web app on the previous stable server would offer 'End of track' and similar entries that fail when used (server rejects the call without seconds/with mode). Duration presets keep working because `mode: undefined` is dropped from the payload. The standards accept small differences on the web app, so this is a maintainer call (same question as frontend#3034).

**Ready-to-post minor comments**
```
[
 {
  "file": "src/layouts/default/PlayerOSD/PlayerControlBtn/SleepTimerBtn.vue",
  "line": 20,
  "body": "Minor: `remaining || $t(modeLabel!)` could move into a small computed (e.g. `displayText`), which keeps the template simple and drops the non-null assertion."
 },
 {
  "file": "src/plugins/api/index.ts",
  "line": 2459,
  "body": "Question: on the previous stable server, the web app will offer the new 'End of ...' entries and they'll fail when picked, since the old server doesn't know `mode`. Is that acceptable as a small web-app difference, or should `MIN_SERVER_SCHEMA_VERSION` be raised with server#7209?"
 },
 {
  "file": "src/helpers/sleep_timer.ts",
  "line": 111,
  "body": "Minor, for a follow-up: the sleep timer menu (presets, new end-of-item/chapter entries, cancel) shows no success toast, which CLAUDE.md asks for on user-triggered API calls. Fine to keep out of this PR."
 }
]
```

</details>


<details><summary>[server#6901](https://github.com/music-assistant/server/pull/6901) `XL` · almost ready · needs maintainer attention</summary>

**Head:** `62bc569`

**Summary**
Adds an 'AI generated' artwork template to Playlist Metadata (cover via an image engine, optional AI descriptions), a new ImageEngine plugin type, and image engines in the Home Assistant (AI Task) and OpenAI Compatible plugins. XL (5991+/97-, 18 files) and conflicts with dev (183 behind); CI green, tests are extensive. Code looks functionally sound after many rounds of automated review; one confirmed problem to post (duplicated _get_font). Maintainer decisions pending: borrowing AI_QUERY instead of a models-side image feature, whether the ~1,860-line ai.py worker/backoff machinery should be simplified or the PR split. Open Team points: MarvinSchenkel's play-count thread (author dropped the code, needs Marvin to close) and chrisuthe's Frigate-style toggle question (author asked for clarification). Needs maintainer attention since 2026-10-20 (9 days, SLA red).

**Findings (team only)**
- `problem` music_assistant/providers/playlist_metadata/ai.py:1845 (gpt, confirmed: True) _get_font (ai.py L1845-1860) is a verbatim copy of _get_font in playlist_metadata/__init__.py L1087 (same paths, same fallback). Move it to a small shared module in the provider and import it from both.
- `minor` music_assistant/providers/playlist_metadata/ai.py:956 (gpt, confirmed: True) Many private methods (_backing_off, _failed, _pause_if_unreachable, _paused_for, _record_failure, _reserve, _record, ...) have multi-line docstrings with :param: lists; private-method docstrings should be one line.
- `problem` music_assistant/providers/playlist_metadata/ai.py:1356 (sage, confirmed: False) Sage: provider coupling - finds smart_playlist provider by domain and calls get_smart_playlist_rules; _is_unservable calls builtin resolve_image.
- `problem` music_assistant/providers/playlist_metadata/ai.py:633 (sage, confirmed: False) Sage: description mutated in place on the passed playlist to work around the metadata controller's merge.
- `problem` music_assistant/helpers/plugin_engines.py:59 (sage, confirmed: True) Image engines are collected from plugins declaring ProviderFeature.AI_QUERY instead of a dedicated image-generation feature in the models package; hass advertises AI_QUERY when only image engines exist.
- `problem` music_assistant/providers/playlist_metadata/ai.py:1332 (sage, confirmed: False) Sage: broad except Exception blocks in track/rule reading, cover/description generation, option lists and worker loop.
- `problem` music_assistant/providers/playlist_metadata/ai.py:190 (sage, confirmed: True) ai.py is ~1,860 lines with its own worker queue, cached hourly throttle, per-engine pauses, separate failure/outage backoff ladders, store/refresh locks and refresh-ordering events: far more machinery than a cover/description feature needs, hard to maintain.
- `minor` music_assistant/providers/playlist_metadata/ai.py:309 (sage, confirmed: True) About 17 new settings (fallback template, style, custom prompt, title overlay, three preview settings + button, descriptions, scope, extra playlists, text engine, prompt-engine toggle, max per hour, regenerate). Several (fallback template, title overlay, prompt-engine toggle, preview style/prompt) could be fixed defaults.
- `minor` music_assistant/providers/playlist_metadata/ai.py:799 (sage, confirmed: False) Sage: worker waits with its own Event + asyncio.timeout loop; mass.call_later with a task_id would avoid custom timer logic.
- `minor` music_assistant/providers/playlist_metadata/ai.py:458 (sage, confirmed: True) ActionUnavailable messages shown on the settings page (pick a playlist, pick an engine, hourly limit, engine unreachable, unloading) are hard-coded English with no translation_key.
- `minor` music_assistant/providers/playlist_metadata/ai.py:190 (sage, confirmed: True) Long comments/docstrings that restate the code (class attribute comments, multi-line private docstrings).
- `minor` music_assistant/providers/playlist_metadata/ai.py:1347 (claude, confirmed: True) _smart_playlist_rules re-implements the provider's existing _get_smart_playlist_rules (__init__.py:512); reuse or replace the old one instead of keeping two readers of the same rules.
- `minor` music_assistant/providers/hass/__init__.py:1226 (claude, confirmed: True) `if ai_engines or image_engines` is redundant: every ai_task entity already becomes an AIEngine, so image_engines is always a subset of ai_engines (the matching test can never fail on this).
- `minor` music_assistant/providers/playlist_metadata/ai.py:1151 (claude, confirmed: True) _has_own_artwork calls the provider's private _is_our_image; make it public or pass it in.
- `minor` tests/providers/playlist_metadata/test_ai.py:143 (claude, confirmed: True) test_bold_prompt_matches_the_cronicle_script / 'reproduces the original prompt' refers to an external script maintainers can't see; rename to describe the behaviour.

**Ready-to-post minor comments**
```
[
 {
  "file": "music_assistant/providers/playlist_metadata/ai.py",
  "line": 956,
  "comment": "Minor: the private methods here (`_backing_off`, `_failed`, `_pause_if_unreachable`, `_record_failure`, `_reserve`, `_record`, ...) carry multi-line docstrings with `:param:` lists. One-line docstrings are enough for private methods; keep the detail for the public ones."
 },
 {
  "file": "music_assistant/providers/playlist_metadata/ai.py",
  "line": 458,
  "comment": "Minor: these `ActionUnavailable` messages are shown on the settings page but are English-only. `MusicAssistantError` takes a `translation_key` (and `translation_args`), so they can go through `strings.json` like the rest of the settings text."
 },
 {
  "file": "music_assistant/providers/playlist_metadata/ai.py",
  "line": 1347,
  "comment": "Minor: this re-implements `_get_smart_playlist_rules` in `__init__.py`. Could the provider use one of them for both (this version, which looks the provider up by instance, seems the better one to keep)?"
 },
 {
  "file": "music_assistant/providers/hass/__init__.py",
  "line": 1226,
  "comment": "Minor: every `ai_task` entity is already an AI engine, so `image_engines` is always a subset of `ai_engines` and `or image_engines` never changes the result."
 },
 {
  "file": "music_assistant/providers/playlist_metadata/ai.py",
  "line": 309,
  "comment": "Minor: this adds a lot of settings. Could some be fixed defaults (fallback template, title overlay, letting the text engine write the concept, the preview style/prompt pickers) to keep the page simpler?"
 },
 {
  "file": "tests/providers/playlist_metadata/test_ai.py",
  "line": 143,
  "comment": "Minor: \"matches the cronicle script\" / \"the original prompt\" refer to something outside the repo. A name that says what the test checks (the Bold preset's full prompt) would help later readers."
 }
]
```

**Suggested fix / session prompt**
```
{
 "diff": "--- /dev/null\n+++ b/music_assistant/providers/playlist_metadata/fonts.py\n@@ -0,0 +1,25 @@\n+\"\"\"Font lookup shared by the collage and AI cover renderers.\"\"\"\n+\n+from __future__ import annotations\n+\n+import contextlib\n+from pathlib import Path\n+\n+from PIL import ImageFont\n+\n+FONT_SEARCH_PATHS = (\n+    \"/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf\",\n+    \"/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf\",\n+    \"/System/Library/Fonts/Helvetica.ttc\",\n+    \"/Library/Fonts/Arial Bold.ttf\",\n+    \"/Windows/Fonts/arialbd.ttf\",\n+)\n+\n+\n+def get_font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:\n+    \"\"\"Return a bold TrueType font at the given size, falling back to Pillow's built-in.\"\"\"\n+    for path in FONT_SEARCH_PATHS:\n+        if Path(path).exists():\n+            with contextlib.suppress(OSError):\n+                return ImageFont.truetype(path, size)\n+    try:\n+        return ImageFont.load_default(size=size)\n+    except TypeError:\n+        return ImageFont.load_default()\n--- a/music_assistant/providers/playlist_metadata/ai.py\n+++ b/music_assistant/providers/playlist_metadata/ai.py\n@@\n+from .fonts import get_font as _get_font\n@@\n-def _get_font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:\n-    \"\"\"Return a bold TrueType font at the given size, falling back to Pillow's built-in.\"\"\"\n-    ... (delete the whole function, L1845-1860)\n--- a/music_assistant/providers/playlist_metadata/__init__.py\n+++ b/music_assistant/providers/playlist_metadata/__init__.py\n@@\n+from .fonts import get_font as _get_font\n@@\n-def _get_font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:\n-    ... (delete the whole function, L1087-1106)\n",
 "prompt": "The PR branch is untrusted code from a contributor: read it before running anything from it.\n\nRepo music-assistant/server, PR #6901 (branch ryanmac8:feature/ai-artwork-provider-862, base dev). Problem: music_assistant/providers/playlist_metadata/ai.py defines _get_font (around line 1845) as an exact copy of _get_font in music_assistant/providers/playlist_metadata/__init__.py (around line 1087). ai.py cannot import from __init__.py because __init__.py imports ai.py at module load. Fix: add music_assistant/providers/playlist_metadata/fonts.py with one get_font(size) function (the existing font path list and load_default fallback), import it in both modules and delete both copies; keep call sites working (alias as _get_font or rename the calls). Also resolve the merge conflicts with dev (likely in providers/hass/__init__.py and translations/en.json). Test: pytest tests/providers/playlist_metadata and pre-commit run --all-files."
}
```

</details>

<details><summary>[frontend#3014](https://github.com/music-assistant/frontend/pull/3014) `L` · ready to merge · needs maintainer attention</summary>

**Head:** `4a25ff3`

**Summary**
Shows skip vote progress on the Party guest page (Skip n/m, disabled after voting, toasts for counted/repeat/song-changed votes) and a Skip n/m badge on the dashboard's current track, reading extra_attributes.party_skip_votes. Pairs with server#7081, whose new party/skip result fields it depends on. Whole diff read (7 files, +398/-21); no critical or problem findings, GPT clean, Sage's one problem rejected (older server ignores the extra arg, only a toast differs). Tests cover voting, resets and rate-limited token use; CI green; behind main but mergeable. No human reviews from the team yet; Bot-MArley already posted on this head, so nothing new to post. Waiting for a maintainer to merge together with server#7081.

**Findings (team only)**
- `problem` src/views/PartyGuestView.vue:487 (sage, confirmed: False) party/skip always sends queue_item_id and relies on vote_counted/song_changed/skipped; with the previous stable server the guest would see 'already voted' after a real skip, so MIN_SERVER_SCHEMA_VERSION should be raised.
- `minor` src/views/PartyGuestView.vue:433 (sage, confirmed: True) Skip-vote state (required/tally computeds, voted-item ref, two reset watchers) is added straight into a ~670-line view; could live in a guest composable, and skipVotesRequired is duplicated in PartyTrackCard.vue.
- `minor` src/views/PartyGuestView.vue:466 (sage, confirmed: True) The comment 'a vote is for the track the guest sees, so wait until it is known' is duplicated almost verbatim in PartyQueueSection.vue (line 57 of the diff).
- `minor` src/components/party/PartyTrackCard.vue:67 (sage, confirmed: False) Decorative SkipForward icon in the skip-vote badge isn't marked aria-hidden.
- `minor` src/views/PartyGuestView.vue:466 (claude, confirmed: True) skipCurrentSong returns silently when the current item is unknown; harmless since the button is disabled in that state, but the result shape is an inline cast rather than a named interface.

**Ready-to-post minor comments**
```
[
 "Minor, optional: the skip-vote state (required votes, tally, voted item and the two reset watchers) could move into a small guest composable so `PartyGuestView.vue` stays focused on rendering; `skipVotesRequired` is also computed the same way in `PartyTrackCard.vue`.",
 "Minor: the comment \"a vote is for the track the guest sees, so wait until it is known\" appears in both `PartyQueueSection.vue` and `PartyGuestView.vue`; keeping it in one place is enough."
]
```

</details>

<details><summary>[server#7235](https://github.com/music-assistant/server/pull/7235) `XL` · ready to merge · needs maintainer attention</summary>

**Head:** `6442a50`

**Summary**
Makes transfer_queue hold the source and target playback locks (strict) for the whole transfer via a new PlayerController.get_playback_locks, which serialises multi-player lock commands with a server-wide turn lock, orders group locks first, retakes locks after a regroup and lets the source be released early; the ad-hoc leadership handover now holds both leaders through regroup and resume. Whole diff read; no criticals or problems confirmed; GPT and Sage both ok (one Sage problem rejected); CI green; mergeable onto dev (63 commits behind, no overlap with transfer_queue). Bot-MArley already posted on this head, nothing new to post. Waiting on a maintainer: the author asked @MarvinSchenkel to accept the server-wide serialisation trade-off (up to 120 s wait, then ResourceBusyError) and declined Copilot's latest [CRITICAL] as a known, bounded limit, so the critical-gate conversation needs resolving or override-critical.

**Findings (team only)**
- `minor` music_assistant/controllers/players/controller.py:316 (gpt, confirmed: True) get_playback_locks docstring is ~20 lines explaining the turn lock, deadlock reasoning, lock order and regroup retakes. Per CLAUDE.md, keep the docstring to what a caller needs (locks the players, yields a release callback, strict semantics, ResourceBusyError) and leave the mechanics to the README Locking section.
- `minor` music_assistant/controllers/players/controller.py:316 (sage, confirmed: True) Same docstring point as above (duplicate, counted once).
- `problem` music_assistant/controllers/players/controller.py:313 (sage, confirmed: False) Locking machinery (global turn lock, retake loop, early-release callback, turn bypass) is heavier than needed; suggests taking source and target locks in a fixed order via get_group_and_player_lock.
- `minor` music_assistant/controllers/players/controller.py:4175 (sage, confirmed: True) The 4-line comment in _transfer_ad_hoc_leadership (and the 2-line comments before the lock and before release_lock in transfer_queue, player_queues/controller.py 1237 and 1340) are dense deadlock narratives; one short line each would do.
- `minor` pr.md:None (sage, confirmed: False) PR description: AI-derived content not in a quote block and conversational tone.
- `minor` music_assistant/controllers/players/controller.py:368 (claude, confirmed: True) Known limit: a transfer holding standalone `a` and waiting for `c`, while `a` is regrouped under `c` and a leadership handover on `c` (which bypasses the turn) waits for `a`, stalls both until the 120 s strict timeout; the transfer then fails with ResourceBusyError before changing anything. Rare (needs a concurrent API transfer, regroup and leader unjoin) and bounded, so acceptable, but worth a maintainer's nod.
- `minor` tests/controllers/players/test_playback_locks.py:317 (claude, confirmed: True) test_playback_locks_run_two_transfers_across_a_regroup_in_turn relies on real sleeps (0.02 / 0.075 s against a 0.1 s slow threshold) to land between two tasks' thresholds; on a loaded CI runner this can flake. Prefer events or a larger margin.
- `minor` music_assistant/controllers/player_queues/controller.py:1239 (claude, confirmed: True) The whole 120-line transfer_queue body is re-indented under the lock, which makes the diff hard to review and keeps the PLR0915 noqa. Moving the body into a private _transfer_queue_locked(...) called under the lock would keep the diff to a few lines.

**Ready-to-post minor comments**
```
[
 {
  "file": "music_assistant/controllers/players/controller.py",
  "line": 316,
  "body": "Minor: this docstring explains the turn lock, the lock order and the regroup retakes. Could it say only what a caller needs (locks these players, yields a callback that frees one player's locks early, what strict does, when ResourceBusyError is raised) and leave the mechanics to the Locking section of the README?"
 },
 {
  "file": "music_assistant/controllers/players/controller.py",
  "line": 4175,
  "body": "Minor: this comment (and the ones before the lock and before `release_lock` in `transfer_queue`) is hard to follow. One short line each would do, e.g. `# hold both leaders through regroup and resume, so a transfer between them can't deadlock`."
 },
 {
  "file": "tests/controllers/players/test_playback_locks.py",
  "line": 317,
  "body": "Minor: this test depends on real sleeps landing in a ~25 ms window between two slow thresholds, which can flake on a busy CI runner. Could it be driven by events, or use a wider margin?"
 },
 {
  "file": "music_assistant/controllers/player_queues/controller.py",
  "line": 1239,
  "body": "Minor: moving the existing body into a private `_transfer_queue_locked(...)` and calling it under the lock would keep this diff to a few lines and make the change easier to review."
 }
]
```

</details>

## Reviewed earlier

<details><summary>[frontend#2539 Add custom genre image upload and rendering](https://github.com/music-assistant/frontend/pull/2539) `L` · almost ready · needs maintainer attention</summary>

**Author:** jozefKruszynski · **Head:** `2bd8738`

**Summary**
Adds a dialog to upload/remove a custom genre image (library managers, genre details menu) and renders custom images as real cover art on genre tiles/cards. Whole diff read; merges cleanly into main (131 behind); CI green. No critical/problem findings: GPT's dialog race and Sage's server-logic concern were rejected as unrealistic/minor; 4 minors left. Blocked on server#5753 (open, conflicting, under review) since frontend ships in lockstep. Needs a maintainer review and must merge together with the server PR.

**Findings (team only)**
- `minor` src/helpers/customImage.ts:18 getCustomImage() detects a custom upload by the server's storage layout (provider 'builtin' + 'custom_images/' path prefix), and MAX_CUSTOM_IMAGE_BYTES is copied from the server. It works with server#5753 as written, but a flag or distinct provider on the image from the server would avoid the coupling. Display-only, so not a blocker.
- `minor` src/components/discover/EditorialMediaCard.vue:196 The 'genre without a custom image gets the banner' condition is duplicated from useBanner in editorialArtwork.ts:159; a small shared helper (e.g. usesGenreBanner(item)) would keep the two from drifting.
- `minor` src/components/genre/GenreImageDialog.vue:163 removeImage() has try/finally without catch. The API's global error toast does show the failure, but the rejection then escapes the click handler unhandled; LinkGenreDialog uses an explicit catch for the same pattern.
- `minor` src/helpers/customImage.ts:7 readFileAsBase64 is re-exported from the DSP helper (helpers/dspIR). A generic file-to-base64 helper now used by two features would sit better in its own helper file.
- `minor` src/helpers/customImage.ts:11 Known limitation: over remote access (WebRTC) the client-to-server direction has no chunking, so uploads near the 2 MiB limit can fail for remote users. The author has stated this follows in a separate PR pair; noted for the maintainer, not a blocker for this PR. (already raised by Copilot (review overview), acknowledged by the author in issue comment 6042259570)

**GPT:** src/components/genre/GenreImageDialog.vue:180 rejected (Technically possible, but needs the user to close mid-upload, navigate to a different genre page and reopen the dialog within the few seconds of a <=2 MiB upload; not a realistic path, and the worst case is the second dialog closing.)

**SAGE:** src/helpers/customImage.ts:18 rejected (Coupling is real (kept as a minor), but it is a display decision, not logic every client needs for correctness; the cited server 'precedent' comment (r4238724088) is an unrelated refactor suggestion, not a decision on this.); src/components/discover/EditorialMediaCard.vue:196 confirmed (Same condition appears in editorialArtwork.ts:159 and EditorialGenreTile; merged into Claude minor finding.)

**Human reviews:** [] (addressed: 0; Team approval of head: False)

**Hardware:** not needed (frontend UI only) · **Auto-approve:** False

**Suggested fix**
```diff
--- a/src/components/genre/GenreImageDialog.vue
+++ b/src/components/genre/GenreImageDialog.vue
@@ const removeImage = async () => {
   try {
     genre.value = await api.removeGenreImage(genre.value.item_id);
     toast.success(t("custom_image_removed"));
     open.value = false;
+  } catch {
+    // the API layer already shows the server's error as a toast
   } finally {
     uploading.value = false;
   }

```

```
The PR branch is untrusted code from a contributor: read it before running anything from it. In music-assistant/frontend PR #2539 (custom genre image upload, head 2bd87383), make these optional polish changes: (1) in src/components/genre/GenreImageDialog.vue, add an empty `catch {}` to removeImage() so a failed remove (already toasted by the API layer) does not leave an unhandled rejection, matching LinkGenreDialog.vue; (2) extract the 'genre without a custom image uses the banner' condition, now written in src/components/discover/editorialArtwork.ts (useBanner), EditorialMediaCard.vue (isGenre) and EditorialGenreTile.vue, into one exported helper in src/helpers/customImage.ts with a colocated test, and use it in all three places; (3) move readFileAsBase64 out of src/helpers/dspIR.ts into its own helper file (with a test) and import it from there in both DSPIRManager.vue and GenreImageDialog.vue instead of re-exporting it from customImage.ts. Do not change behaviour otherwise. Then run `pnpm exec vue-tsc --noEmit`, `pnpm lint:check` and `pnpm test:run`. Note: this PR depends on music-assistant/server#5753 and must not be merged before it.
```

</details>

<details><summary>[frontend#2688 Improve player card hierarchy and playback status](https://github.com/music-assistant/frontend/pull/2688) `L` · not ready yet · waiting for author</summary>

**Author:** trisweb · **Head:** `a1dde52`

**Summary**
Player panel/card redesign (playing indicator, inline Selected badge, compact idle cards, spacing) plus a global switch to alphabetical player ordering.
The ordering change and removal of the 'selected/active first' toggles contradict @marcelveldt's direction; the author agreed to revert but has pushed nothing since 2026-09-03.
Idle selector cards drop the player icon, which Marcel asked to keep alongside the name.
Merge conflicts with main (HomeWidgetRows.vue, PlayerSelect.test.ts), 362 commits behind; CI green; GPT 0 findings, Sage 8 (all confirmed, some downgraded).

**Findings (team only)**
- `problem` src/composables/useOrderedPlayers.ts:21 Ordering becomes plain alphabetical for every consumer (PlayerSelect, HomeWidgetRows, CommandCenter, ai-radio CustomizeShow): the selected player, 'this device' and playing players no longer come first, and the PlayerSelect tests were rewritten to lock that in (builtin player now sorts last). Maintainer direction is to keep the Sonos-style priority order (selected, then playing, then the rest A-Z) and only stop the list from jumping while the panel is open, by taking the sort order when it opens. The author agreed on 2026-09-03 but no commit followed. (already raised by @marcelveldt (r3925217049, issuecomment-5521329206), Copilot, Sage)
- `problem` src/layouts/default/PlayerSelect.vue:76 Removes the existing 'Show selected player first' / 'Show active players first' toggles and their preference keys; maintainer asked to keep these settings. Their en.json strings are left orphaned. (already raised by @marcelveldt (issuecomment-5521329206, r3925217049), Sage)
- `problem` src/components/PlayerCard.vue:67 In the stacked selector layout an idle card with no media hides the whole media row, so the player icon disappears and only the name remains (test now asserts .player-icon is absent). Maintainer asked for player icon + name to sit in the same place regardless of playback state. (already raised by @marcelveldt (issuecomment-5526803923), Sage)
- `minor` src/layouts/default/Footer.vue:118 Unrelated footer box-shadow with a hard-coded 'black' (not a theme token) widens a single-purpose PR. (already raised by Sage)
- `minor` src/components/PlayerCardTitle.vue:40 Playback indicator + Selected badge markup is duplicated in both template branches; extract once. (already raised by Sage)
- `minor` src/components/PlayerCardTitle.vue:12 Indicator uses `hidden` when not playing, so no space is reserved (despite the test name 'reserves a title slot'); the Selected badge shifts when playback starts. Use `invisible` or rename the test. (already raised by Sage)
- `minor` src/components/discover/utils/playerShelf.ts:1 New prioritizeSelectedPlayer helper only exists to re-add selected-first ordering that useOrderedPlayers already provided; it becomes unnecessary once the composable keeps priority ordering. Also `style="--ed-card-pad: 0px"` in HomeWidgetRows.vue is a static inline style (CLAUDE.md: only for dynamic values), and en.json `player_tip.selected_player` is now unused. (already raised by Sage (shelf inconsistency))

**SAGE:** src/composables/useOrderedPlayers.ts:21 confirmed (Diff replaces comparePlayers with localeCompare only; contradicts @marcelveldt direction.); src/layouts/default/PlayerSelect.vue:76 confirmed (Both DropdownMenuCheckboxItems and preference keys are deleted.); tests/layouts/PlayerSelect.test.ts:399 confirmed (Three ordering tests deleted/inverted; duplicate of the ordering finding, merged into it.); src/components/HomeWidgetRows.vue:463 confirmed (Shelf loses playing-first priority and needs a new helper only because the composable lost it; downgraded to minor, resolved by the ordering fix.); src/components/PlayerCard.vue:73 confirmed (Media row is v-if'd out when !hasStackedDetails; test asserts .player-icon absent; matches @marcelveldt's icon request.); src/layouts/default/Footer.vue:118 confirmed (Unrelated to the panel redesign; one-line, downgraded to minor.); src/components/PlayerCardTitle.vue:40 confirmed (Identical blocks at lines 12-32 and 40-59.); src/components/PlayerCardTitle.vue:12 confirmed (`hidden` is display:none; badge follows the indicator, so it moves when playback starts.)

**Human reviews:** [{"who": "marcelveldt", "link": "https://github.com/music-assistant/frontend/pull/2688#discussion_r3925217049", "waiting_on": "author", "text": "Keep Sonos-style ordering by default (selected, playing, rest A-Z) with the toggles; only stop the live jump by grabbing the sort order on open. Author agreed in issuecomment-5525305285 but pushed no commit since (last commit 2026-09-03T02:08Z, before the comment)."}, {"who": "marcelveldt", "link": "https://github.com/music-assistant/frontend/pull/2688#issuecomment-5521329206", "waiting_on": "author", "text": "Don't remove player ordering / the existing setting; with 20 players you need the selected and playing ones easy to find. Same topic as above."}, {"who": "marcelveldt", "link": "https://github.com/music-assistant/frontend/pull/2688#issuecomment-5526803923", "waiting_on": "author", "text": "Keep player icon + name in a consistent location regardless of status; favour the player icon over the now-playing thumbnail. No reply or commit yet."}, {"who": "marcelveldt", "link": "https://github.com/music-assistant/frontend/pull/2688#issuecomment-5508024960", "waiting_on": "maintainer", "text": "Idle empty cards take a lot of space; placeholder text? Author replied and later commits made idle cards one line, but Marcel has not accepted it (and his later icon comment conflicts with dropping the icon)."}] (addressed: 0; Team approval of head: False)

**Hardware:** not needed (frontend UI only) · **Auto-approve:** False

</details>

<details><summary>[frontend#2942 Always show the banner for start to listen also in game](https://github.com/music-assistant/frontend/pull/2942) `M` · almost ready · waiting for author</summary>

**Author:** TimoPtr · **Head:** `96d13ee`

**Summary**
Moves the Music Quiz ListenIn card out of the landing branch into one persistent instance at the bottom of the page, so it also shows during the game (support#6682).
The code is correct: showListenIn excludes the ended, unsupported and loading states, and one instance keeps listening state across landing->game. CI is green and the PR merges cleanly, though it is 120 commits behind.
Remaining: the transition test does not prove the instance persists, the before screenshot is missing, and some test/template comments are wrong or verbose.
This reverses #2547's deliberate removal of the toggle from the in-game view, so a maintainer should sign off on the UX. abb848's suggestion to merge it with #2943 has no reply.

**Findings (team only)**
- `problem` tests/views/MusicQuizPlayerView.test.ts:1157 The landing-to-game transition test only checks that a ListenIn node exists after joining. The whole point of moving ListenIn out of the branches is that one instance stays mounted so listening state survives the transition, and the test would still pass if it were remounted. Assert mockListenInSetup was called exactly once. (already raised by Copilot)
- `problem` None:None The repo's CLAUDE.md asks for before and after screenshots on every UI PR. The description has one image (the new state). A before screenshot is missing. Showing the landing screen is also needed, because ListenIn moved there from above the join form to below it. (already raised by Copilot (asked for an after screenshot; one image has since been added))
- `minor` tests/views/MusicQuizPlayerView.test.ts:1156 The comment says ListenIn 'hides itself' when active. That is wrong: ListenIn.vue keeps itself visible while listening (visible = shouldShowListenInToggle || isListeningIn) so the user can stop it. (already raised by Copilot)
- `minor` src/views/MusicQuizPlayerView.vue:146 The five-line template comment above <ListenIn> is longer than it needs to be. One line explaining that a single instance must stay mounted across the landing-to-game transition would do. The script comment above showListenIn mostly restates the code. (already raised by GPT, Sage)
- `minor` tests/views/MusicQuizPlayerView.test.ts:348 The test comment 'ListenIn now persists into the joined game...' describes the change rather than the current behaviour. Drop 'now'. (already raised by GPT)

**GPT:** src/views/MusicQuizPlayerView.vue:146 confirmed (Read the code: the 5-line comment restates the placement and toggle behaviour. Only the remount rationale is non-obvious.); tests/views/MusicQuizPlayerView.test.ts:348 confirmed (Both comments are phrased relative to the old behaviour ('now persists'). The line 1155 comment is also factually wrong about hiding.)

**SAGE:** src/views/MusicQuizPlayerView.vue:146 confirmed (Same finding as GPT #1 (deduped).)

**Human reviews:** [{"who": "abb848", "link": "https://github.com/music-assistant/frontend/pull/2942#issuecomment-6084981914", "waiting_on": "author", "text": "Suggests combining this with #2943: either turn their volume icon in the name card into the 'tap to listen' button, or move the volume slider into this card, so fewer cards are on screen. No reply from the author."}, {"who": "Copilot", "link": "https://github.com/music-assistant/frontend/pull/2942#discussion_r4231499344", "waiting_on": "author", "text": "Assert ListenIn setup runs once across the transition (also raised by GPT/Claude). No reply and no later commit."}, {"who": "Copilot", "link": "https://github.com/music-assistant/frontend/pull/2942#discussion_r4231499449", "waiting_on": "author", "text": "The 'hides itself' test comment is inaccurate (also raised by Claude/GPT)."}, {"who": "Copilot", "link": "https://github.com/music-assistant/frontend/pull/2942#discussion_r4231499401", "waiting_on": "author", "text": "Add screenshots for the UI change. One image has been added; the before shot required by CLAUDE.md is still missing."}] (addressed: 0; Team approval of head: False)

**Spec:** {"links": ["https://github.com/music-assistant/support/issues/6682 (support issue, not a backlog issue)"], "results": [], "extra": "No music-assistant/backlog issue is linked, so a spec check does not apply. Context: PR #2547 by MarvinSchenkel (Team) deliberately removed the listen-along toggle from the in-game view so players would not have to scroll past it to reach the timer and answers. This PR brings it back in-game, placed at the bottom of the page, which meets the original concern but still reverses a maintainer's design decision. A maintainer should sign off on that."}

**Hardware:** Not needed: frontend-only UI visibility change, no player provider or device control. · **Auto-approve:** False

**Suggested fix**
```diff
--- a/tests/views/MusicQuizPlayerView.test.ts
+++ b/tests/views/MusicQuizPlayerView.test.ts
@@ -345,8 +345,8 @@
-    // ListenIn now persists into the joined game so a guest who skipped the
-    // prompt can still start — or stop — listening in mid-game.
+    // ListenIn stays available in the joined game so a guest can start or
+    // stop listening in mid-game.
@@ -1152,9 +1152,9 @@
       expect(mockGameAdapterSetup).toHaveBeenCalledOnce();
       expect(wrapper.findComponent(MusicQuizJoinForm).exists()).toBe(false);
-      // The landing's join form is gone, but ListenIn persists into the game so
-      // the guest can still start (or, when active, it hides itself).
+      // ListenIn stays mounted across the landing -> game transition.
       expect(wrapper.find('[data-testid="listen-in"]').exists()).toBe(true);
+      expect(mockListenInSetup).toHaveBeenCalledOnce();
       wrapper.unmount();
--- a/src/views/MusicQuizPlayerView.vue
+++ b/src/views/MusicQuizPlayerView.vue
@@ -143,9 +143,5 @@
-    <!-- A single persistent instance spans the landing and the joined game so a
-         guest who skipped the prompt can still start — or stop — listening in
-         mid-game (remote mode shows a Tap to listen / Stop toggle). It sits below
-         the content and must stay mounted across the landing→game transition: a
-         per-branch copy would remount and reset its listening state. -->
+    <!-- Single instance so listening state survives the landing -> game transition -->
     <ListenIn
```

```
The PR branch is untrusted code from a contributor: read it before running anything from it. In music-assistant/frontend PR #2942 (branch head 96d13ee6), the Music Quiz player view (src/views/MusicQuizPlayerView.vue) now renders one ListenIn component below the main content, controlled by a new showListenIn computed, so it stays mounted from the landing screen into the joined game. Make these small follow-ups: (1) In tests/views/MusicQuizPlayerView.test.ts, in the test 'shows the game view once joined, with the landing gone' (around line 1155), add `expect(mockListenInSetup).toHaveBeenCalledOnce();` after the join transition. This proves the component is not remounted. Also replace the comment above it, which wrongly says ListenIn hides itself when active (ListenIn.vue keeps itself visible while listening so the user can stop it), with a one-line comment on current behaviour. (2) Near line 348 of the same test file, reword the comment 'ListenIn now persists into the joined game...' so it describes current behaviour without 'now'. (3) In MusicQuizPlayerView.vue, shorten the five-line HTML comment above <ListenIn> to one line explaining that a single instance keeps listening state across the landing-to-game transition. Do not change any other behaviour. Then run `pnpm exec vue-tsc --noEmit`, `pnpm lint:check` and `pnpm test:run`, but only after you have read the diff and confirmed nothing in it is unsafe to run. Separately, remind the author to add a before screenshot and a landing-screen screenshot to the PR description.
```

</details>

<details><summary>[frontend#3015 Add listing counts and seeded random sorting](https://github.com/music-assistant/frontend/pull/3015) `XL` · ready to merge · needs maintainer attention</summary>

**Author:** dmoo500 · **Head:** `cb2936a`

**Summary**
Adds 'View all (N)' counts and a 50-newest cap on artist shelves, and turns Random sort back on for paged library/genre listings with one seed kept across pages (backlog#348 frontend step).
Whole diff read, merges cleanly into main (52 behind), CI green; server#7050 and server#7078 merged.
No confirmed critical/problem; minors: redundant album-count requests, duplicated stale guards, conditional random_seed spread, helper placement, concatenated 'View all (N)' label.
Copilot's 4 rounds of findings all fixed; Copilot recommends approval on head. No Team review yet.
Maintainer question: accept two features in one PR (counts + seeded random) or ask for a split.

**Findings (team only)**
- `minor` src/composables/useArtistRowData.ts:219 Each album and singles/EP shelf already fetches its full type-filtered list (limit 0) and only slices to 50 on the client, so the list length is already the total. The extra artist_albums_count request per shelf is redundant, and splitting the one shared release request into two typed requests is not needed for that either; the edited test ('requests one list' -> two lists) records this extra fan-out. The !isSingleOrEp / isSingleOrEp filters on the typed lists are now no-ops too. Impact is small (cheap SQL count / cached provider listing), so minor. (already raised by Sage)
- `minor` src/composables/useArtistRowData.ts:45 The disposed flag and the per-request mappingsIdentity/requestIsCurrent checks in fetchReleases repeat the stale-response guard useRowRequests already applies before storing; the top-tracks fallback is also triggered from two places (loadRowData and the top-tracks loader). The composable grew from 275 to 435 lines, past the 300-400 line guideline. (already raised by Sage)
- `minor` src/plugins/api/index.ts:539 `...(random_seed === undefined ? {} : { random_seed })` (7 API wrappers plus LibraryGenres.vue:68) differs from how every other optional argument is passed; undefined keys are dropped on serialization anyway, so `random_seed,` would do. (already raised by Sage)
- `minor` src/components/artist/artistData.ts:164 New private helper artistListingSource sits between exported loaders; the file keeps its other private helpers at the bottom. (already raised by GPT)
- `minor` src/components/details/ReleaseShelf.vue:139 'View all (N)' and its aria-label are built by string concatenation around the translated text instead of a translation key with a count placeholder, so locales cannot reorder or format the count.
- `minor` src/composables/useArtistRowData.ts:None The PR bundles two independent features (artist shelf counts/50-item limit and seeded random sorting) plus a change to when the top-tracks fallback loads all artist tracks; CLAUDE.md asks for single-purpose PRs. Both trace to the same backlog epic and the author pointed the maintainer to this PR in backlog#348, so whether to split is left to a maintainer (question, not a blocker). (already raised by Sage)

**GPT:** src/components/artist/artistData.ts:164 confirmed (Verified: helper at line 164 between exported functions; other private helpers are at file bottom (291+).)

**SAGE:** src/composables/useArtistRowData.ts:None confirmed (True that it mixes counts and seeded random sort, but both belong to the same epic and the author linked this PR for backlog#348; downgraded to minor and left as a maintainer question.); src/composables/useArtistRowData.ts:None confirmed (Verified: fetchReleases passes limit 0 and slices client-side, so list length equals the count. Real cost is small (SQL count, cached provider listing), downgraded to minor.); src/composables/useArtistRowData.ts:None confirmed (Verified: fetchOnceValue already drops responses whose identity changed; the extra guard in fetchReleases is redundant.); src/plugins/api/index.ts:None confirmed (Verified in 7 wrappers and LibraryGenres.vue; other optional args are passed as undefined.)

**Human reviews:** [] (addressed: 4; Team approval of head: False)

**Spec:** {"links": ["music-assistant/backlog#348", "music-assistant/backlog#280"], "results": [{"req": "#348: frontend sends one random_seed per listing load", "result": "met", "evidence": "useItemsListing.ts sets params.randomSeed on clear/refresh/filter change or when unset, keeps it for loadNextPage; all 7 library views and GenreDetails pass it; test 'keeps a random seed across pages'."}, {"req": "#348: Random shown again on the paged library views", "result": "met", "evidence": "Filter hiding RANDOM/RANDOM_PLAY_COUNT for paged sortListing removed; server offers random only on LIBRARY_* listings (and genre contents), all of which now pass a seed."}, {"req": "#348 server-side items (seeded SQL, apply_listing, tests)", "result": "N/A", "evidence": "Server scope; server#7078 merged and on dev."}, {"req": "#280: every listing pages on the server", "result": "N/A", "evidence": "Issue closed and delivered by frontend#2998; this PR only consumes server#7050 artist listing counts that came out of that work. Counts on artist shelves are not spelled out in #280's checklist."}], "extra": "Server dependencies server#7050 (counts) and server#7078 (seeded random) are merged; server dev is at API_SCHEMA_VERSION 100 and the PR raises MIN_SERVER_SCHEMA_VERSION 96 -> 98. Scope beyond spec: shelves now cap at 50 newest items and the top-tracks row no longer loads all artist tracks unless top tracks are empty/failed (uses artist_tracks_count instead)."}

**Hardware:** not needed (frontend listing UI only) · **Auto-approve:** False

</details>

<details><summary>[frontend#3033 Fix provider icon missing from list rows after a reload](https://github.com/music-assistant/frontend/pull/3033) `S` · ready to merge · needs maintainer attention</summary>

**Author:** pierosavi · **Head:** `f094578`

**Summary**
Moves the showProvider fallback (more than one provider loaded) out of withDefaults, which was evaluated once at module load, into a computed that reacts to api.providers. This matches the existing showFavorite pattern, and the PR adds a test. The fix is correct: api.providers is reactive, and explicit :show-provider="false" callers still win through ??.
Whole diff read, merges cleanly into main, CI green, GPT and Sage both ok with no findings. Only one minor test-style note.
Open: Copilot asked for screenshots and the author (Team) declined. A maintainer should accept that or ask for them, then review and approve.

**Findings (team only)**
- `minor` tests/components/ItemsListing.test.ts:2582 The new test reads the internal computed through a cast on listing.vm instead of checking the show-provider prop passed to the rendered ListviewItem, so it is tied to the computed's name rather than the visible behaviour. Optional.

**Human reviews:** [{"who": "Copilot (bot)", "link": "https://github.com/music-assistant/frontend/pull/3033#discussion_r4327613791", "waiting_on": "maintainer", "text": "Before/after screenshots missing (frontend CLAUDE.md requires them for UI PRs); author (Team) replied 'Not needed'. A maintainer should decide whether to waive this for a load-timing fix."}] (addressed: 0; Team approval of head: False)

**Hardware:** not needed (frontend list rendering only) · **Auto-approve:** False

</details>

<details><summary>[frontend#3035 Share provider links and metadata from item menus](https://github.com/music-assistant/frontend/pull/3035) `XL` · almost ready · needs maintainer attention</summary>

**Author:** jetersen · **Head:** `aa7a82b`

**Summary**
Adds a Share entry (copy link or text on desktop, native share sheet on mobile) to item, queue-item and fullscreen-player menus, via a new server command music/share_item. Tests are thorough, CI is green and it merges cleanly (32 behind main). Two confirmed problems: the MIN_SERVER_SCHEMA_VERSION bump to 100 isn't needed, and side-effecting reactive getters plus heavy race-guard state need simplifying. It can't land before server#7173 (draft) and models#447. OzGav's question about overlap with the competing frontend#3040 / server#7172 still waits on a maintainer decision.

**Findings (team only)**
- `problem` src/plugins/api/index.ts:102 MIN_SERVER_SCHEMA_VERSION is raised from 96 to 100, but nothing here breaks on an older server: the share lookup already hides the entry silently on any failure, and the command depends on server#7173, which isn't in schema 100 anyway (server dev reached 100 through the unrelated #7170). The raise only turns away public web app users on servers 96-99 for no gain. Revert to 96. (already raised by OHF-Sage)
- `problem` src/composables/useItemSharing.ts:93 The `disabled` and `hide` getters call `checkContext()`, which mutates `state`, `prepareGeneration`, `menuItem.action` and `menuItem.subItems` while the menu renders. Together with generation counters, context snapshots (uri + user object identity) and rechecks at four points, this is far more machinery than a Share action needs (KISS), and the user-identity check fails a click with a 'Failed to copy' toast if `store.currentUser` is refreshed (App.vue refreshes it after preference writes). A simpler design: the generation counter for stale responses, `hasShareAccess()` as a side-effect-free check in the getters, and the access check in `activateItemShare`. (already raised by OHF-Sage)
- `minor` src/components/ProviderDetails.vue:62 Changing the existing 'open provider link' tooltip and menu label to 'Open on {provider}' is unrelated to Share (single-purpose PR). It also leaves `tooltip.open_provider_link` in en.json (line ~1047) with no users. (already raised by OHF-Sage)
- `minor` src/translations/en.json:1586 `provider_links.load_failed` is added but never used. Failed lookups are hidden silently. (already raised by OHF-Sage)
- `minor` src/composables/useItemSharing.ts:148 Magic strings `["authenticated", "initialized"]`: use `ConnectionState.AUTHENTICATED` / `ConnectionState.INITIALIZED` from `@/plugins/api` (CLAUDE.md: no magic strings).
- `minor` src/helpers/queue_item_menu_items.ts:45 The share block was inserted between the 'go to this item's radio' comment and the radio code it describes. Move it above the comment. (already raised by OHF-Sage)
- `minor` src/layouts/default/PlayerOSD/Player.vue:156 Unrelated churn: a removed blank line in Player.vue, and a `curQueueItem` reset added to tests/layouts/Player.test.ts that Player.vue doesn't need. (already raised by OHF-Sage)
- `minor` src/layouts/default/ItemContextMenu.vue:233 The `filter` + `if (length)` + `await Promise.all` at the end of the event handler awaits nothing useful. `evt.items.forEach((item) => item.prepare?.())` does the same.
- `minor` src/composables/useItemSharing.ts:1 The file lives in composables/ and is named `useItemSharing`, but it exports no `use*` composable, only plain functions (`getItemShareMenuItem`, `activateItemShare`). A helper-style name such as `item_sharing.ts` would fit better.

**SAGE:** src/composables/useItemSharing.ts:93 confirmed (Verified at lines 93-98 and 72-87: the getters run checkContext, which changes prepareGeneration, state and action/subItems. Merged into Claude finding #2.); src/composables/useItemSharing.ts:66 confirmed (Confirmed as a KISS concern. Deduped into the same finding as the side-effecting getters (Claude finding #2).); src/composables/useItemSharing.ts:144 rejected (The lookup is a background preload at menu open, not a user-triggered call, so a toast on every menu open would be noise. Bot-MArley's own earlier review asked for exactly this silent hide, and user-triggered share/copy failures do toast.); src/plugins/api/index.ts:102 confirmed (Verified: on failure, Share hides itself, and the instructions say to raise MIN only when the previous stable server would break outright. Server dev's schema 100 comes from unrelated #7170, so it doesn't even imply share_item exists. Claude finding #1.); src/components/ProviderDetails.vue:61 confirmed (It is unrelated scope, but only a 2-line label tweak, so downgraded to minor. It also orphans tooltip.open_provider_link in en.json.); src/layouts/default/PlayerOSD/Player.vue:156 confirmed (Verified in the diff. Player.vue is otherwise untouched.); src/helpers/queue_item_menu_items.ts:47 confirmed (Verified: the comment at line 45 now sits above the share block.); src/translations/en.json:1561 confirmed (Grep finds no usage in src.); src/composables/useItemSharing.ts:71 confirmed (App.vue reassigns store.currentUser after preference refreshes, so it is possible but rare while a menu is open. Minor, folded into Claude finding #2.)

**Human reviews:** [{"who": "OzGav", "link": "https://github.com/music-assistant/frontend/pull/3035#issuecomment-6394975720", "waiting_on": "maintainers", "text": "Asked whether this clashes with frontend#3040. The author (2026-10-25) agreed it probably does and left it to the team to merge the two or pick one. OzGav hasn't followed up, so the decision is still with the maintainers."}] (addressed: 1; Team approval of head: False)

**Hardware:** not needed (frontend menu and clipboard/share UI only, no player provider or device control) · **Auto-approve:** False

**Suggested fix**
```diff
--- a/src/plugins/api/index.ts
+++ b/src/plugins/api/index.ts
@@
-export const MIN_SERVER_SCHEMA_VERSION = 100;
+export const MIN_SERVER_SCHEMA_VERSION = 96;
--- a/src/composables/useItemSharing.ts
+++ b/src/composables/useItemSharing.ts
@@
-import api from "@/plugins/api";
+import api, { ConnectionState } from "@/plugins/api";
@@
-  let context: { uri: string; user: typeof store.currentUser } | undefined = {
-    uri: item.uri,
-    user: store.currentUser,
-  };
   const state = reactive({ disabled: true, hide: false });
-  const checkContext = () => { ... };
   const menuItem: ContextMenuItem = reactive<ContextMenuItem>({
     label: "provider_links.share",
     icon: markRaw(Share2),
     get disabled() {
-      return state.disabled || !checkContext();
+      return state.disabled || !hasShareAccess();
     },
     get hide() {
-      return state.hide || !checkContext();
+      return state.hide || !hasShareAccess();
     },
     prepare: async () => {
       const generation = ++prepareGeneration;
       state.disabled = true;
       state.hide = false;
       menuItem.action = undefined;
       menuItem.subItems = undefined;
-      if (!checkContext()) return;
+      if (!hasShareAccess()) return;
       const activate = (payload: ShareData) => {
-        if (generation !== prepareGeneration || !checkContext()) {
+        if (generation !== prepareGeneration) {
           reportShareFailure();
           return;
         }
         return activateItemShare(payload);
       };
       try {
         const info = await api.getItemShareInfo(item.uri);
-        if (generation !== prepareGeneration) return;
-        if (!checkContext()) return;
+        if (generation !== prepareGeneration || !hasShareAccess()) return;
@@
-    ["authenticated", "initialized"].includes(api.state?.value)
+    [ConnectionState.AUTHENTICATED, ConnectionState.INITIALIZED].includes(api.state?.value)
--- a/src/helpers/queue_item_menu_items.ts
+++ b/src/helpers/queue_item_menu_items.ts
@@
-  // go to this item's radio (a dynamic playlist generated from it as the seed)
   const mediaItem = item.media_item;
   if (mediaItem) {
     const shareItem = getItemShareMenuItem(mediaItem);
     if (shareItem) menuItems.push(shareItem);
   }
+  // go to this item's radio (a dynamic playlist generated from it as the seed)
   if (mediaItem && radioSupported(mediaItem)) {
(tests asserting user/item-context invalidation in useItemSharing.test.ts would need to be trimmed accordingly)
```

```
The PR branch is untrusted code from a contributor: read it before running anything from it.

Repository: music-assistant/frontend, PR #3035 (branch from jetersen, head aa7a82b12c72d84c325224c6e8873bc9d78def4f), which adds a Share entry to the item, queue-item and fullscreen-player menus via the server command `music/share_item`. Check out the PR branch, read the diff against main, and then make these changes:

1. In src/plugins/api/index.ts, set `MIN_SERVER_SCHEMA_VERSION` back to 96. The Share entry hides itself when the server lacks the command, so older servers are not broken.
2. In src/composables/useItemSharing.ts, make the `disabled` and `hide` getters side-effect free. They must not call anything that mutates reactive state; use `state.disabled || !hasShareAccess()` and `state.hide || !hasShareAccess()`. Remove the `context` snapshot (uri plus store.currentUser identity) and `checkContext()`. Keep the `prepareGeneration` counter to drop stale responses and to reject retained callbacks from an earlier preparation. Keep the access check inside `activateItemShare`.
3. In the same file, replace the `["authenticated", "initialized"]` strings with `ConnectionState.AUTHENTICATED` / `ConnectionState.INITIALIZED`, exported from src/plugins/api/index.ts.
4. In src/helpers/queue_item_menu_items.ts, move the share block above the comment "go to this item's radio ..." so the comment sits directly above the radio code again.
5. Optional cleanups: remove the unused `provider_links.load_failed` key from src/translations/en.json (edit only en.json, never other locales); in src/layouts/default/ItemContextMenu.vue replace the filter/if/await Promise.all block with `evt.items.forEach((item) => item.prepare?.())`; revert the unrelated blank-line removal in src/layouts/default/PlayerOSD/Player.vue and the unneeded curQueueItem additions in tests/layouts/Player.test.ts.
6. Update src/composables/useItemSharing.test.ts and tests/components/ToolbarSharing.test.ts: drop the tests for user/item context invalidation that no longer applies, and keep the stale-response, access-revocation and retry tests passing.

After reviewing the code yourself, run `pnpm exec vue-tsc --noEmit`, `pnpm lint:check` and `pnpm test:run`. Do not push or comment on GitHub; report the diff.
```

</details>

<details><summary>[frontend#3049 Rework the player options page and list it in the fullscreen settings menu](https://github.com/music-assistant/frontend/pull/3049) `L` · ready to merge · needs maintainer attention</summary>

**Author:** fmunkes · **Head:** `39ed37b`

**Summary**
Moves the player options page from Vuetify to shadcn-vue, adds pure helpers in src/helpers/player_options.ts with colocated tests, and restores the Options entry in the fullscreen player's settings submenu.
It also fixes three bugs: values were sent on every keystroke, numbers went to the server as strings, and a 0 minimum never got a slider. The double error toast is gone too.
The server emits PLAYER_UPDATED on option changes, so it is safe to drop the PLAYER_OPTIONS_UPDATED subscription and rely on api.players reactivity.
CI is green, the test merge is clean (28 behind), GPT and Sage found nothing, and there are only 2 minor findings.
The author is a maintainer, so another maintainer needs to approve and merge.

**Findings (team only)**
- `minor` src/views/settings/PlayerOptionField.vue:130 setOption shows no success toast, which the README API-feedback rule asks for. It matches other live player controls (the control itself shows the new value) and the old page had none either, so this is a maintainer call, not a blocker.
- `minor` tests/helpers/player_menu_items.test.ts:291 The existing test was extended to include the new Options entry (not a hidden regression), but there is no case checking that the entry is left out for a player without options.

**Human reviews:** [] (addressed: 0; Team approval of head: False)

**Hardware:** Not needed: frontend settings UI only; it sends the existing players/cmd/set_option command and does not touch a player provider. · **Auto-approve:** False

</details>

<details><summary>[frontend#3050 Offer sleep timers that stop at the end of the current item or chapter](https://github.com/music-assistant/frontend/pull/3050) `L` · ready to merge · needs maintainer attention</summary>

**Author:** fmunkes · **Head:** `f842e48`

**Summary**
Adds End of track/episode/audiobook and End of chapter entries to the sleep timer menu, plus an indicator label while a paused end-of-content timer waits.
Whole diff read, merges cleanly (28 behind main), CI green, screenshots present, tests added (colocated helper test + SleepTimerBtn case).
No critical/problem findings; GPT's toast point is real but matches existing presets (minor); Sage's test-location point contradicts README and is rejected.
Only human activity is the author (Team) replying to Copilot; no maintainer approval yet.
Merge after server#7209 and models#448; maintainer to decide whether to raise MIN_SERVER_SCHEMA_VERSION.

**Findings (team only)**
- `minor` src/helpers/sleep_timer.ts:111 The new end-of-item/end-of-chapter actions give no success toast, which CLAUDE.md asks for on every user-triggered API call. The existing duration presets don't either, the indicator shows the result, and failures still reach the global error toast; the author declined to widen scope. Fine as a follow-up for the whole menu. (already raised by Copilot (inline 4372107903), GPT)
- `minor` src/plugins/api/index.ts:102 MIN_SERVER_SCHEMA_VERSION stays at 96 while server#7209 moves the API schema to 100. Against the previous stable server the new menu entries are offered (sleep_timer_mode is unchecked) but setSleepTimer without seconds would fail. Only the new entries break, so whether to bump is a maintainer call (same question as frontend#3034).

**GPT:** src/helpers/sleep_timer.ts:111 confirmed (True that no success toast is shown, but downgraded to minor: the existing presets in the same menu behave identically, the indicator reflects the result, errors still hit the global error toast; author declined scope widening.)

**SAGE:** src/helpers/sleep_timer.test.ts:1 rejected (README.md:88 and CLAUDE.md explicitly require new helper tests to be colocated (src/helpers/foo.test.ts); many src/helpers/*.test.ts already exist. The cited older precedent is superseded.)

**Human reviews:** [] (addressed: 0; Team approval of head: False)

**Hardware:** not needed (frontend UI only; no player provider or device-control code) · **Auto-approve:** False

</details>

<details><summary>[models#448 Add sleep timer modes for the end of the current item or chapter](https://github.com/music-assistant/models/pull/448) `S` · ready to merge · needs maintainer attention</summary>

**Author:** fmunkes · **Head:** `9f0ce69`

**Summary**
Adds SleepTimerMode enum (DURATION, END_OF_ITEM, END_OF_CHAPTER, UNKNOWN fallback) and optional Player.sleep_timer_mode, with a round-trip/unknown-value/legacy-payload test.
Small (32 additions), additive, backwards compatible, merges cleanly, CI green; GPT and Sage both ok with no findings.
Only a minor doc nit: the sleep_timer_expires_at comment no longer fully describes when it is None.
Goes together with server#7209 (still open); merge in lockstep. Needs a maintainer other than the author to approve and merge.

**Findings (team only)**
- `minor` music_assistant_models/player.py:469 The existing sleep_timer_expires_at comment still says it is None when no sleep timer is set, but with the new modes it is also None while paused with an end-of-item/chapter timer active. Clients that use expires_at to decide whether a timer is running would hide an active timer. Suggest updating that comment to point to sleep_timer_mode as the indicator of an active timer.

**Human reviews:** [] (addressed: 0; Team approval of head: False)

**Hardware:** not needed (models-only change, no player provider or device control code) · **Auto-approve:** False

</details>

<details><summary>[server#6882 Let synced lyrics lead the AI Radio post onset](https://github.com/music-assistant/server/pull/6882) `M` · almost ready · needs maintainer attention</summary>

**Author:** jpittelkow · **Head:** `4734ce6`

**Summary**
AI Radio post onset now prefers the synced-lyrics onset and only uses the stored analysis onset when it is >5 s later; both are fetched concurrently, analysis is the fallback when lyrics fail/time out.
Code is small and correct, well tested (boundary, timeout, failure cases); the one edited existing test reflects the intended extra lyrics lookup, not a hidden regression.
Merges cleanly (106 behind dev, no overlap), CI green. Only a minor comment-length nit.
Blocking item is a maintainer decision: marcelveldt's late-lyrics concern; author answered with data and offered a guard variant, Marcel has not replied.
Prior run marked this 'ready to merge'; downgraded because the Team point is still open.

**Findings (team only)**
- `minor` music_assistant/providers/ai_radio/constants.py:173 The comment on POST_ANALYSIS_ONSET_LEAD retells the listening-test results instead of saying what the constant does; the other constants use one-line comments. One line like 'the analysed onset replaces the lyric one only when it is this much later' is enough, the data belongs in the PR description. (already raised by OHF-Sage, GPT)

**GPT:** music_assistant/providers/ai_radio/constants.py:173 confirmed (Comment is three lines of change history/experiment narrative; duplicate of the Sage minor and my own minor.)

**SAGE:** pr.md:None rejected (Rejected: maintainer marcelveldt explicitly asked to keep the data in the description ('that is exactly what a rule change needs, so keep it in the description'); template sections are all present.); music_assistant/providers/ai_radio/constants.py:173 confirmed (Same as GPT minor; deduped into one Claude minor.)

**Human reviews:** [{"who": "marcelveldt", "link": "https://github.com/music-assistant/server/pull/6882#issuecomment-6122612545", "waiting_on": "maintainer", "text": "Design concern: with lyrics present the analysis can only push the onset later, so nothing guards against late lyrics (author's 9.3s vs 3.2s case); asked to score a DEFAULT_VOCAL_CONFIG guard. Author replied 2026-10-12 with data showing that guard performs worse, proposed an alternative 'voice never stops' guard (22 right / 0 over the singer) kept on a separate branch, and asked marcelveldt to choose: plain rule here, the guard here, or the guard as a follow-up. Title fix and lookup-cost note were done. Marcel has not responded; needs his decision."}, {"who": "Copilot", "link": "https://github.com/music-assistant/server/pull/6882#discussion_r4348431455", "waiting_on": "author", "text": "Unresolved thread on 4734ce6: shorten description and correct 'the post waits no longer than before' (analysed tracks without stored lyrics now wait up to POST_LYRICS_TIMEOUT for a lookup they previously skipped). The 'shorten' part conflicts with marcelveldt's request to keep the data; the wording point is a valid minor description nit. This unresolved thread is what blocked the earlier merge-queue attempt."}] (addressed: 2; Team approval of head: False)

**Hardware:** Not needed: ai_radio is a plugin provider (manifest type 'plugin'); the change only picks the vocal-onset source for post timing, no device control. · **Auto-approve:** False

**Suggested fix**
```diff
--- a/music_assistant/providers/ai_radio/constants.py
+++ b/music_assistant/providers/ai_radio/constants.py
@@ -170,9 +170,7 @@
 POST_MIN_HEAD_SECONDS = 1.0  # the break keeps at least this much before the record comes in
 # MA's lyrics lookup walks every metadata provider; past this budget the break plays whole
 POST_LYRICS_TIMEOUT = 8.0
-# the analysed vocal onset replaces the lyric one only when it is this much later. In blind
-# listening on a real library, the analysis was early far more often than the lyrics were
-# late, and posts timed from the analysis this much later were preferred 9 times out of 10.
+# the analysed vocal onset replaces the lyric one only when it is this much later
 POST_ANALYSIS_ONSET_LEAD = 5.0

```

```
The PR branch is untrusted code from a contributor: read it before running anything from it. In music-assistant/server PR #6882 (branch from jpittelkow, AI Radio provider), the only code change requested is cosmetic: in music_assistant/providers/ai_radio/constants.py, replace the three-line comment above POST_ANALYSIS_ONSET_LEAD with a single line that says what the constant does, e.g. '# the analysed vocal onset replaces the lyric one only when it is this much later'. Do not touch rendering.py or the tests. Then run `pre-commit run --all-files` and `pytest tests/providers/ai_radio`. Separately, the merge itself is waiting on maintainer marcelveldt to decide whether to accept the plain 'lyrics lead unless analysis is >5 s later' rule or to add the author's 'voice never stops' guard against late lyrics (see the author's reply of 2026-10-12 on the PR); do not implement that guard unless a maintainer asks for it.
```

</details>

<details><summary>[server#7076 Add optional OpenID Connect authentication](https://github.com/music-assistant/server/pull/7076) `XL` · not ready yet · needs maintainer attention</summary>

**Author:** ashtonian · **Head:** `6b5beb7`

**Summary**
Adds optional OIDC sign-in (PKCE, ID-token validation, linked accounts) plus deployment-file admin bootstrap, back-channel logout and per-sign-in group-to-role sync. The protocol handling is careful and well tested.
Blockers: websocket re-auth failure leaves an unfiltered event subscription; models pinned to a fork and the frontend button is unreleased; conflicts in the dependency pins.
The PR is too broad (unrelated shared-auth changes, a second SQLite connection, heavy cancellation machinery) and diverges from the backlog#189 plan.
The author's architecture question to maintainers (LoginProvider now vs the auth-provider framework) is still unanswered, so it needs a maintainer decision.

**Findings (team only)**
- `critical` music_assistant/controllers/webserver/websocket_client.py:511 If an already-authenticated socket sends a second auth command and that token is revoked during validation, the re-validation branch clears the identity and unregisters the client. The event subscription from the first auth stays active, though, and the socket stays open. With _authenticated_user None, player_access_filter(None) returns None, so the socket keeps receiving player and queue events with no filter, and later revocations can no longer reach it. Before dev, a failed re-auth never cleared the identity, so this path is new. Close the connection (self.cancel()) or unsubscribe events on this branch. (already raised by Copilot (discussion_r4309722568))
- `problem` pyproject.toml:30 music-assistant-models is pinned to a commit in a personal fork, in pyproject.toml:30 and requirements_all.txt:56. The bundled frontend (2.17.344) has no OIDC sign-in button. models#439 and frontend#3011 must be merged and released, and both files bumped to those releases, before this can land. The pins are also the merge-conflict files. (already raised by Copilot (discussion_r4305859056), GPT, Sage)
- `problem` music_assistant/controllers/webserver/helpers/oidc_provider.py:312 Spec divergence from backlog#189 and its plan (docs/plans/sign-in-identity-providers.md). The plan calls for an `oidc` provider of the new `auth` type under providers/oidc/, with a setup flow, presets, an RFC 9207 `iss` check and test sign-in with 'link to my account'. This PR adds webserver config entries on the existing LoginProvider. The plan applies role mapping at creation only; this PR syncs roles on every sign-in, including demotion and session revocation. The plan lists back-channel logout as a later item; this PR ships it. A maintainer needs to decide whether to accept this interim design (the author asked). (already raised by author's own question (issue comment 6244803164))
- `problem` music_assistant/helpers/redirect_validation.py:63 Several unrelated shared-auth changes are bundled into this feature PR. (1) A new HTTPS-downgrade block in the shared redirect validator changes builtin and Home Assistant sign-in too, and the existing test expectation in tests/helpers/test_redirect_validation.py:85 was flipped from (True, external) to (False, blocked). (2) New last-admin guards and the role lock on disable_user and delete_user (auth.py:1050, :1542). (3) The WebSocket auth re-validation loop, which by the author's own description fixes a race that predates OIDC. Each should be its own PR so it can be reviewed and backported separately. (already raised by Bot-MArley review 5615524979, Sage)
- `problem` music_assistant/controllers/webserver/auth.py:2742 _create_linked_user opens a second raw aiosqlite connection for one user+link insert. To make that possible, auth.db is switched out of exclusive locking mode for everything (auth.py:208, helpers/database.py). A compensating delete on the shared connection would keep the DatabaseConnection helper unchanged. (already raised by Bot-MArley (inline 4349327904), Sage)
- `problem` music_assistant/helpers/util.py:2233 Too complex for the problem (KISS). Pieces: run_to_completion wrapped around many awaits, three new locks (user_link_lock, _user_role_lock, the session-store lock), monotonic sign-in deadlines rechecked at every stage, logout receipts, a session_revision counter, and a README table that is needed to explain the cancellation boundaries. Most of this exists to handle cancellation races that are very unlikely in a home media server, and it will be hard for maintainers to keep correct. (already raised by Sage)
- `problem` music_assistant/controllers/webserver/controller.py:231 MASS_OIDC_CONFIG_FILE adds a second configuration channel outside the config controller. A mounted JSON file overrides the core base_url, hides config entries and reserves first-run setup. The backlog plan does not include it, and it makes the deployment-file bootstrap a separate feature from OIDC sign-in. (already raised by Sage)
- `minor` tests/controllers/webserver/test_oidc_bootstrap.py:27 Fixtures are shared by importing them from other test modules and re-exporting them through __all__, in about 10 files. Shared fixtures belong in tests/controllers/webserver/conftest.py.
- `minor` music_assistant/controllers/webserver/README.md:236 The README gains about 150 lines. They include merge-time notes ('Publish the companion models/frontend packages and update server pins before merging', uv pip install of sibling checkouts) that go stale as soon as this merges.
- `minor` music_assistant/controllers/webserver/helpers/oidc_provider.py:52 Eleven new user-facing OIDC settings, including token auth method, scopes, groups claim and free-form JSON role mapping. Several could be defaults or derived from discovery. (already raised by Sage)
- `minor` PR description:None The description is a long essay with extra sections (Validation, Companions, Merge prerequisites, Related) on top of the template. The pr-checks bot accepted it, so this is minor. (already raised by Sage)

**GPT:** pyproject.toml:31 confirmed (Confirmed: the frontend pin is unchanged and the PR body says it lacks the button. Rated problem rather than critical because the server side works and this is a merge prerequisite; merged with the models fork-pin finding.)

**SAGE:** pr.md:None confirmed (Factually true, but the repo's pr-checks bot accepted the description, so kept as minor.); music_assistant/controllers/webserver/websocket_client.py:503 confirmed (Confirmed: the PR body says the race predates OIDC and also affected manual revocation; merged into the scope finding.); music_assistant/helpers/redirect_validation.py:64 confirmed (Confirmed: test_redirect_validation.py expectation changed from (True, external) to (False, blocked); affects builtin and HA flows.); music_assistant/controllers/webserver/auth.py:1050 confirmed (Confirmed: on dev, disable_user and delete_user did not call _ensure_not_last_admin; merged into the scope finding.); music_assistant/controllers/webserver/auth.py:2742 confirmed (Confirmed in auth.py:208 and :2742 and helpers/database.py; already raised by Bot-MArley on this head.); music_assistant/controllers/webserver/controller.py:231 confirmed (Confirmed: base_url property returns oidc_deployment.base_url and get_config_entries hides oidc_* and base_url.); pyproject.toml:30 confirmed (Confirmed in pyproject.toml:30 and requirements_all.txt:56.); music_assistant/helpers/util.py:2233 confirmed (Confirmed: cancellation shielding is spread across auth.py, oidc_sessions.py and oidc_provider.py, and the README needs a table to explain it.); music_assistant/controllers/webserver/helpers/oidc_provider.py:52 confirmed (Confirmed: oidc_config_entries returns 11 entries.)

**Human reviews:** [{"who": "ashtonian (author, question to maintainers)", "link": "https://github.com/music-assistant/server/pull/7076#issuecomment-6244803164", "waiting_on": "maintainer", "text": "Land OIDC on the current LoginProvider and migrate later, or align with the auth-provider framework (backlog#185/#189) before merging? The author offers to split bootstrap, role sync and back-channel logout into follow-ups."}] (addressed: 0; Team approval of head: False)

**Spec:** {"links": ["https://github.com/music-assistant/backlog/issues/189", "https://github.com/music-assistant/backlog/issues/183", "https://github.com/music-assistant/backlog/blob/main/docs/plans/sign-in-identity-providers.md"], "results": [{"req": "#189: provider files under providers/oidc/ (__init__, client, setup_flow, presets, constants, strings.json, icon.svg), manifest type auth", "result": "not met", "evidence": "Implemented as webserver helpers (helpers/oidc*.py) on the existing LoginProvider with webserver config entries; the PR body says it does not use ProviderType.AUTH."}, {"req": "#189: setup flow with presets (Authentik, Authelia, Keycloak, Pocket ID, Google), discovery checks, callback URLs shown, secret kept on reconfigure", "result": "not met", "evidence": "No setup flow or presets; plain config entries plus a mounted JSON file."}, {"req": "#189: login with PKCE, nonce, state, RFC 9207 iss, token endpoint auth methods, every ID token check, JWKS cache with key rotation, userinfo fallback", "result": "partly", "evidence": "PKCE S256, nonce, state, three auth methods, ID-token checks, JWKS cache and rotation retry, subject-checked UserInfo are all present (helpers/oidc.py). No RFC 9207 `iss` authorization-response parameter check."}, {"req": "#189: test sign-in step with 'link to my account' (SetupFlowContext.owner_user_id)", "result": "not met", "evidence": "No linking to existing accounts; collisions always create a separate account."}, {"req": "#189: tests against a fake IdP on a pytest-aiohttp server", "result": "met", "evidence": "tests/controllers/webserver/test_oidc.py runs a real HTTPS aiohttp IdP fixture."}, {"req": "#189: DEVELOPMENT.md notes for auth providers", "result": "not met", "evidence": "Only the webserver README was extended."}, {"req": "Plan section 7 and #183: group/role mapping applied at account creation only", "result": "not met", "evidence": "Roles re-sync on every sign-in, including demotion, and unmatched groups revoke sessions (

**Hardware:** not needed (webserver authentication only, no player provider or device control) · **Auto-approve:** False

</details>

<details><summary>[server#7143 Correct the Alexa player's position from the Echo's own reports](https://github.com/music-assistant/server/pull/7143) `L` · not ready yet · waiting for author</summary>

**Author:** nyakaspeter · **Head:** `45c6ed1`

**Summary**
Alexa now corrects its elapsed time/play state from the companion skill API's Echo reports, with supporting core queue changes. CI green, merges cleanly, whole diff read. One confirmed critical: the new resume-position block in on_player_elapsed_time_corrected also runs for non-flow players and wipes the outgoing track's played time on every track change (it is no longer marked played). One problem: the fake PLAYING-then-PAUSED update in _correct_position. Supersedes the earlier 'no requested changes' bot review on this head.

**Findings (team only)**
- `critical` music_assistant/controllers/player_queues/controller.py:1464 The new PLAYING block in on_player_elapsed_time_corrected runs for every player, not only flow-mode ones. On a normal non-flow track change the player's elapsed time drops from ~240 s to 0, which is a position jump, and that callback runs before the queue has moved current_item to the new track. prev_state still names the outgoing track, so its last_playing_elapsed_time is overwritten with ~0; the following queue update then reports the outgoing track with seconds_played < 5 and drops the report, so finished tracks (and audiobook/podcast episodes) are no longer marked played or scrobbled on non-flow players. (already raised by Copilot (review 5628321307 on 45c6ed1, 'previously missed issue'))
- `problem` music_assistant/providers/alexa/__init__.py:628 On a paused Echo report, _correct_position first publishes a fake PLAYING state with the offset, then PAUSED, to get around the rule in _get_flow_queue_stream_index that only a playing player's flow position counts. After every pause sent from MA (pause() sets PAUSED, then the Echo's STOPPED report arrives with a new observedAt) this causes a PAUSED -> PLAYING -> PAUSED blip in player and queue state events (HA, frontend, progress reports). The paused flow offset should be reconciled in the queue controller instead of faking a state. (already raised by Copilot (inline 4342698351, root cause); Sage (problem))
- `minor` music_assistant/providers/alexa/__init__.py:254 get_playback_state returns None on non-200, network errors and bad JSON without any log line, so a misconfigured skill API URL/credentials (401/404) looks identical to an older skill. A debug log before returning None would help support. (already raised by Sage)
- `minor` music_assistant/providers/alexa/__init__.py:335 _playback_generation is bumped twice per command with the same comment repeated in stop/play/pause/play_media; a small helper or context manager around the Amazon call would keep this in one place. (already raised by Sage)
- `minor` music_assistant/providers/alexa/__init__.py:598 Private method _correct_position has a multi-paragraph docstring describing flow-mode internals, and get_playback_state's docstring explains an implementation detail ('unlike api_request this is quiet'); keep them to a short caller-facing line. (already raised by Sage)
- `minor` music_assistant/providers/alexa/__init__.py:610 The generation fence only catches commands that overlap the lookup. A poll that starts after pause() returned but before the skill receives the Echo's STOPPED event can apply a newer, not-yet-applied PLAYING report and flip MA back to PLAYING until the next report (~one poll interval). Transient and self-correcting, so minor. (already raised by GPT (as critical))

**GPT:** music_assistant/providers/alexa/__init__.py:611 confirmed (Race is real in code (only overlap is fenced, observedAt check only blocks already-applied reports), but the effect is a transient wrong PLAYING state until the next Echo report a few seconds later; downgraded to minor.)

**SAGE:** music_assistant/providers/alexa/__init__.py:388 rejected (The 5 s paused poll hits the user's own companion skill API (with 60 s back-off when unreachable), Amazon volume reads stay at the 30 s idle pace, and catching Alexa's self-resume after voice requests is the point of the fix; a push channel from the skill is a design option for maintainers, not a defect.); music_assistant/providers/alexa/__init__.py:628 confirmed (Verified: _get_flow_queue_stream_index (playback_tracker.py:417) ignores non-PLAYING positions; every MA pause followed by the Echo's STOPPED report produces a PAUSED->PLAYING->PAUSED blip. Same as my problem finding.); music_assistant/controllers/player_queues/controller.py:1424 rejected (The controller/tracker changes are what make the Alexa correction work (cross-track jump, resume positions, announcements) and come with their own tests, so they are not unrelated churn; their real risk is captured by the confirmed non-flow critical.); music_assistant/providers/alexa/__init__.py:257 confirmed (Verified no log on non-200/ClientError/ValueError; quiet-by-design for older skills, so a debug log is a nice-to-have: downgraded to minor.); music_assistant/providers/alexa/__init__.py:338 confirmed (Verified in stop/play/pause/play_media.); music_assistant/providers/alexa/__init__.py:598 confirmed (Verified; violates the repo's caller-facing docstring rule and the one-line private docstring preference.)

**Human reviews:** [] (addressed: 0; Team approval of head: False)

**Hardware:** Needed (Alexa is a player provider). Author states testing with an Echo Dot and the updated skill, but on top of 2.10.7, not on dev with the new volume polling; the dev combination is only covered by unit tests. The non-flow regression affects other player providers and is not covered by that test. · **Auto-approve:** False

</details>

<details><summary>[server#7163 Add a command to move several playlist tracks as one block](https://github.com/music-assistant/server/pull/7163) `L` · almost ready · needs maintainer attention</summary>

**Author:** apophisnow · **Head:** `81bc061`

**Summary**
Adds music/playlists/move_playlist_tracks with a default that replays single moves and a one-write builtin override, plus thorough tests. CI green, merges cleanly (111 behind dev). No confirmed critical/problem findings; only minor docstring/efficiency notes. Open item: the new busy guard makes existing remove/move commands refuse concurrent edits, against backlog#221 'add and remove work as they do now'. A maintainer needs to sign off on that (already asked in the earlier bot review, no reply yet).

**Findings (team only)**
- `minor` music_assistant/controllers/music/media/playlists.py:2146 The new private helpers _get_reorderable_playlist, _ensure_order_idle and _moving_order have multi-line docstrings with :param:/:raises: lists; the review standard asks for one-line docstrings on private methods. (already raised by GPT (file ...-sage.json))
- `minor` music_assistant/models/music_provider.py:704 The default move_playlist_tracks pages through the whole provider listing only to learn the playlist length, and the controller then pages through it again (past the cache) after the move, so a replayed block move on a large playlist costs two full listings plus N single moves. Acceptable for a fallback, but worth noting for providers with slow/throttled listing APIs; a native override avoids it.

**GPT:** music_assistant/controllers/music/media/playlists.py:2149 confirmed (Verified at playlists.py:2146-2205 in head; matches the private-docstring rule (minor). Note: this file is the -sage.json one, but its model field says gpt-6.1-sol, so the two result files look mislabeled.)

**SAGE:** music_assistant/controllers/music/media/playlists.py:178 rejected (constants.py says not to bump for a command only the bundled frontend uses; the single-track move_playlist_track (#7031) set that precedent and no external client uses reordering.); music_assistant/controllers/music/media/playlists.py:494 rejected (Behaviour change is real but tied to the feature: block moves are position-based, so a concurrent removal would shift positions and move the wrong tracks. The PR body declares it, and the frontend companion (#3038) handles a refusal. The spec deviation is tracked as a maintainer question (spec item 'add and remove work as they do now'), not as a separate problem.); music_assistant/controllers/music/media/playlists.py:579 rejected (_refresh_provider_playlist_tracks already catches PROVIDER_FETCH_ERRORS and only logs them, so only an unrealistic DB-write failure in _request_metadata_refresh could mask the error; an extra refresh after a rejected move is harmless.)

**Human reviews:** [] (addressed: 2; Team approval of head: False)

**Spec:** {"links": ["music-assistant/backlog#221"], "results": [{"req": "Endpoint that accepts an ordered list of positions and moves them as one block (backlog comments by stvncode/dentedbread)", "result": "met", "evidence": "music/playlists/move_playlist_tracks(db_playlist_id, positions, to_position) registered at playlists.py:178"}, {"req": "Moved tracks keep their relative order", "result": "met", "evidence": "positions sorted before handing to provider; move_playlist_block / playlist_block_move_steps keep playlist order; exhaustive 6-track test"}, {"req": "Gated on PLAYLIST_TRACKS_MOVE, separate from PLAYLIST_TRACKS_EDIT", "result": "met", "evidence": "_get_reorderable_playlist checks the feature; test_move_tracks_without_the_feature_is_refused"}, {"req": "Positions are 1-based, to_position is where the (first) track ends up", "result": "met", "evidence": "validation in controller and validate_playlist_block_move"}, {"req": "Server refreshes cached playlist tracks after a move so all clients see the new order", "result": "met", "evidence": "_refresh_provider_playlist_tracks + _request_metadata_refresh in finally, also after partial failure"}, {"req": "Each provider maps positions to its own API", "result": "met", "evidence": "MusicProvider default replays single moves; builtin overrides with one M3U rewrite; Tidal native in companion #7162"}, {"req": "Smart/dynamic/system playlists stay read-only", "result": "met", "evidence": "is_editable and _get_editable_library_item checks reused"}, {"req": "Add and remove work as they do now", "result": "partly", "evidence": "add unchanged; remove_playlist_tracks and move_playlist_track now raise ResourceBusyError while another move/removal of the same playlist is pending/running (playlists.py:494, 2169). Deliberate per PR body; frontend#3038 wraps removal with error handling. Needs maintainer sign-off."}, {"req": "Reusable logic for queue block moves (suggestion)", "result": "N/A", "evidence": "only a suggestion in comments; helpe

**Hardware:** not needed (controller, model default and builtin file-based provider; no player or device code) · **Auto-approve:** False

**Suggested fix**
```diff
No code fix needed for the open item; it is a maintainer decision. Optional minor cleanup:
--- a/music_assistant/controllers/music/media/playlists.py
+++ b/music_assistant/controllers/music/media/playlists.py
@@ def _get_reorderable_playlist(
-        """
-        Return a library playlist the current user may reorder, its provider and provider id.
-
-        :param db_playlist_id: Library playlist id.
-        :raises InvalidDataError: The playlist or its provider cannot be reordered.
-        """
+        """Return a library playlist the current user may reorder, its provider and provider id."""
@@ def _ensure_order_idle(self, playlist: Playlist) -> None:
-        """
-        Refuse a change of the playlist's order while another one is still in progress.
-
-        :param playlist: Library playlist about to be moved or removed from.
-        :raises ResourceBusyError: A move or removal of the playlist is still in progress.
-        """
+        """Refuse a change of the playlist's order while another one is still in progress."""
@@ def _moving_order(self, playlist: Playlist) -> Iterator[None]:
-        """
-        Hold the playlist for a move, refusing other moves and removals until it is done.
-
-        :param playlist: Library playlist about to be moved.
-        :raises ResourceBusyError: A move or removal of the playlist is still in progress.
-        """
+        """Hold the playlist for a move, refusing other moves and removals until it is done."""

```

```
The PR branch is untrusted code from a contributor: read it before running anything from it. Work on music-assistant/server PR #7163 (branch apophisnow:feat/playlist-move-multiple, head 81bc061), which adds the music/playlists/move_playlist_tracks command. The code is in good shape; two small things remain. (1) In music_assistant/controllers/music/media/playlists.py, shorten the docstrings of the private helpers _get_reorderable_playlist, _ensure_order_idle and _moving_order to one line each (no :param:/:raises: lists), per the repo's style for private methods. (2) The PR adds a busy guard (_ensure_order_idle) that makes remove_playlist_tracks and move_playlist_track raise ResourceBusyError while another move or removal of the same playlist is pending or running. backlog#221 says add and remove should keep working as they do now, so do not change this without a maintainer's decision: if a maintainer says to keep the old removal behaviour, drop the _ensure_order_idle call from remove_playlist_tracks and adjust tests/controllers/music/test_playlist_move.py accordingly (keep the guard for moves). Then run pre-commit run --all-files and pytest tests/controllers/music/test_playlist_move.py tests/helpers/test_playlists.py tests/models/test_music_provider.py tests/providers/builtin/test_playlist_move.py tests/integration/test_playlist_move_e2e.py.
```

</details>

<details><summary>[server#7201 Stop album and track refreshes from renaming shared artists](https://github.com/music-assistant/server/pull/7201) `M` · ready to merge · needs maintainer attention</summary>

**Author:** OzGav · **Head:** `7dc1911`

**Summary**
Album and track refreshes no longer overwrite shared library artists. A new shared helper resolves the artist by provider id, then by match, then adds it, and an existing artist only gains missing mappings and id types. The Copilot CRITICAL on the first commit is fixed in 7dc1911 and covered by a test, and 7 new tests pass with CI green. The branch merges cleanly into dev (77 behind). Only minor style points remain (private docstring, helper placement). The author is a maintainer, so it needs another maintainer to approve.

**Findings (team only)**
- `minor` music_assistant/controllers/music/media/base.py:3657 The private helper `_get_library_artist_id` has a multi-line docstring that explains how matching and merging work inside. The project prefers a one-line docstring for private methods, such as "Return the library id of an artist, adding it or only its missing ids when needed." (already raised by GPT and OHF-Sage findings (same point))
- `minor` music_assistant/controllers/music/media/base.py:3674 Two artist-only helpers sit in the generic media controller base and reach into `artists._get_library_item_by_match`. Python-wise that is the same base class, so it works, but the helpers would be easier to find as a public method on the artists controller, such as `artists.get_or_add_library_id(artist)`, which albums and tracks then call. (already raised by OHF-Sage finding)
- `minor` music_assistant/controllers/music/media/base.py:3696 `_add_new_artist_ids` saves through the public `update_item_in_library`, which also drops the artist's cached images and calls `on_item_updated` on every music provider mapped to it, on top of the enclosing track/album write. Only the builtin provider implements `on_item_updated` today and it ignores artists, so this is harmless now, but calling the artists controller's internal update would do only the id/mapping merge.

**GPT:** music_assistant/controllers/music/media/base.py:3657 confirmed (Docstring is a summary plus a 3-line paragraph on a private method; CLAUDE.md/review rules prefer one line. Duplicate of Sage finding 2.)

**SAGE:** music_assistant/controllers/music/media/base.py:3674 confirmed (Placement point is valid (artist-only logic in the generic base). The private-access part is weaker: `_get_library_item_by_match` is defined on the same base class, so it is not truly another class's private method. Kept as minor.); music_assistant/controllers/music/media/base.py:3657 confirmed (Same as the GPT finding; deduplicated.)

**Human reviews:** [] (addressed: 1; Team approval of head: False)

**Hardware:** not needed (library/controller logic only, no player provider or device streaming) · **Auto-approve:** False

</details>

## Details per PR

<details><summary>[server#7322 Bump pywam from 0.2.0 to 0.2.3](https://github.com/music-assistant/server/pull/7322) `S` · ready to merge · needs maintainer attention</summary>

Bumps `pywam` from 0.2.0 to 0.2.3 in `samsung_wam/manifest.json` and `requirements_all.txt`, so provider setup no longer fails when the speaker's `GetPresetList` takes about 10 s. Both files agree, the new version is on PyPI, CI is green, and the PR is 1 commit behind dev. No backlog item is linked.

- **Human reviews:** none, no open points.
- **Hardware:** confirmed in the PR body (M7 and M5).
- **Feedback posted:** https://github.com/music-assistant/server/pull/7322#pullrequestreview-5729186595
- **Latest activity (02:31 UTC):** OzGav commented with only an `@Oliver-Stevens` ping, no point raised.
- **Models:** Claude: no findings. GPT: ok, no findings. Sage: ok, no findings. Copilot reviews are off.
- **Auto-approval:** not eligible: the manifest `requirements` change and the author is a first-time contributor.

</details>


<details><summary>[aioslimproto#591 Switch from setuptools to uv_build](https://github.com/music-assistant/aioslimproto/pull/591) `S` ready to merge · needs maintainer attention</summary>

Switches the build backend to `uv_build`, sets `module-root = ""` and `source-include = ["font/**"]`, adds `py.typed`, and (new head 9da8f2c) the SPDX `license` plus `license-files`. The release workflow builds with `python3 -m build`, which works with any PEP 517 backend. CI is green. Whole diff read (+8/−3). Hardware: not needed.

#### Human reviews
None from people. The only open point (Copilot's license comment) is fixed by the new commit; the responder confirmed this in the conversation at 09:56Z.

#### Findings
- Claude: no critical or problem findings on the current head. Minor (not posted): the old `[tool.setuptools*]` tables are dead config and could be removed.
- GPT: ok, no findings.
- OHF-Sage: ok, 2 minors, both confirmed as minor and not posted: dead `[tool.setuptools*]` tables, and `source-include = ["font/**"]` looks like it matches nothing, since the fonts live in `aioslimproto/font/` (unproven; uv may already package the whole module dir).
- Earlier review: https://github.com/music-assistant/aioslimproto/pull/591#pullrequestreview-5724129053; responder reply: https://github.com/music-assistant/aioslimproto/pull/591#issuecomment-6556404600

```text
Optional minor comment:
Small cleanup: the `[tool.setuptools*]` tables are unused now, and `source-include = ["font/**"]` may not match `aioslimproto/font/`. Could you remove or fix them?
```

</details>

<details><summary>[server#7300 Let the critical-review gate act on Bot-MArley's findings](https://github.com/music-assistant/server/pull/7300) `S` · ready to merge · needs maintainer attention</summary>

**Author:** chrisuthe (maintainer) · **CI:** green · **Head:** `4ea2beb` · **Run:** 2026-10-29T15:10Z

**Summary**
The critical-review gate (`.github/workflows/critical-gate-poll.yml`) now also acts on unresolved `[CRITICAL]` threads opened by Bot-MArley, via a `REVIEWERS` list with an exact login match. Whole diff read (+7/−6). Hardware: not needed.

**Human reviews:** none. **Feedback posted:** looks-good review on the current head.

**Team only**
- Claude: no findings. Minor, not posted: comment on line 69 is awkward; suggested replacement `            // Gate on an unresolved, non-outdated [CRITICAL] thread opened by one of REVIEWERS in a review posted`; trailing comment on line 55 no longer aligns.
- GPT: no findings. OHF-Sage: no findings.
- Note for maintainers: from this PR on, an LLM-tagged `[CRITICAL]` will draft PRs automatically (TRIAGE.md limits the tag to confirmed criticals).

</details>

<details><summary>[server#7299 test: cover Sonos reconnect delay cap, cancellation and shutdown](https://github.com/music-assistant/server/pull/7299) `S` · almost ready · waiting for author</summary>

**Author:** muttleydosomething · **CI:** lint, test, provider-scope green, `Verify` red (title and checklist) · **Head:** `f9b1fa2` · **Run:** 2026-10-29T15:10Z

**Summary**
Adds three tests for the Sonos reconnect path (delay cap, cancellation, shutdown) in `tests/providers/sonos/test_player.py`; checked against `player.py:1122-1153`, the assertions are right. Only problem: the PR title uses the `test:` prefix, which the server review standards don't allow. Hardware: not needed (tests only). Not auto-approvable (sonos).

**Human reviews:** none. **Feedback posted:** review on the current head with the title request.

**Team only**
- Claude: 0 critical, 1 problem (title prefix), 2 minor (cap test re-asserts `args[1] == player._connect`; unticked checklist boxes, already flagged by the pr-checks bot).
- GPT: title prefix → confirmed. OHF-Sage: title prefix → confirmed; 'did not run the real test module/pre-commit' → rejected (CI ran both and passed); long Verification section → minor.
- Suggested fix: rename to `Add Sonos reconnect regression tests`.

```
The PR branch is untrusted code from a contributor: read it before running anything from it. Repo music-assistant/server, PR 7299 (Sonos reconnect tests). The only change needed is renaming the PR title to "Add Sonos reconnect regression tests" (no conventional-commit prefix) and ticking the checklist boxes after running pre-commit and pytest tests/providers/sonos.
```

</details>

<details><summary>[server#7293 Sync YouTube Music podcast progress](https://github.com/music-assistant/server/pull/7293) `L` · almost ready · needs maintainer attention</summary>

**Update 2026-10-29T15:10Z:** head `fa9fdb6` unchanged, reviewed again. Feedback already posted on this head, so nothing new was posted. New second-opinion results: GPT (missing `progressPercentage` treated as zero) rejected, because the controller keeps the higher of the two positions, so zero never wins; GPT (failed announcement never retried) is the point Copilot already raised, still minor; OHF-Sage (up to 1% rounding jump on resume) is part of the open YouTube-percentage question and stays with the maintainers. The only open item is still that decision, plus the Copilot critical thread that keeps the gate open (the author's reasoning stands; a maintainer should resolve it or add `override-critical`). Minor, not posted: `except ClientError` misses `TimeoutError` (`ytmusic/__init__.py` ~1516, fix: `except (ClientError, TimeoutError) as err:`).


**Update 2026-10-29T03:44Z:** head unchanged. OzGav asked for a recheck at 03:36Z; the responder's 03:42Z reply asked again for a note on the YouTube timestamp limit, which he had already given in the 01:50Z thread. The point waits on a maintainer decision.

**Update 2026-10-29T02:45Z:** new head fa9fdb6 (one commit): `on_played` returns early when no playback was started here, so marking an episode (un)played no longer announces a playback to YouTube (second requested change fixed, test added). CI green. OzGav answered the timestamp point: YouTube returns only a whole percentage, so there is nothing to compare and the higher position wins; that mark unplayed does not reset YouTube's progress is a limit he accepts. Left for a maintainer. New GPT/Sage points: missing `progressPercentage` treated as position 0 (rejected: the controller keeps the higher position, 0 never wins); rounding up to 1% (about 36 s on a one-hour episode) is the same open timestamp point; catching `KeyError` and every request error as "unavailable" (minor, confirmed, same ask OzGav made on server#7281). Not posted.

**Author:** OzGav (Team) · **Head:** `fa9fdb6` · **Run:** 2026-10-29T02:45:04Z

**Summary**
Reports a podcast episode's position to YouTube Music (at most every 5 min, one playback id per play) and reads YouTube's progress percentage back as the resume point. Tested, CI green, Copilot's earlier threads answered by the author. Two problems left.

**Human reviews:** none besides the author's replies; the timestamp point is answered by the author and waits on a maintainer. **Backlog/spec:** none linked. **Feedback posted:** [review](https://github.com/music-assistant/server/pull/7293#pullrequestreview-5691560749) and two thread replies, all on the previous head.

**Team only**
- Claude: 2 problems (no timestamp from `get_resume_position`, so the higher position always wins and mark-unplayed is undone, [line 738](https://github.com/music-assistant/server/pull/7293/files); mark played/unplayed reaches `on_played` with no cached playback and announces a new YouTube playback, line 769), 1 minor (the swallowed announcement failure).
- GPT: swallowed announcement ping failure (line 1512), confirmed as minor (transient, affects only that playback). Sage: missing timestamp (confirmed, posted with the project standard link) and the same swallowed failure (minor, confirmed).
- Minor, not posted: a failed announcement ping still marks the playback as announced, which contradicts the "tried again with the next report" comment.

</details>

<details><summary>[server#7291 Formalize LocalMusic playerstatus in const](https://github.com/music-assistant/server/pull/7291) `S` · almost ready · waiting for author</summary>

**Author:** Cyanogenbot (MEMBER, not in Team list) · **Head:** `27aebad` · **Run:** 2026-10-28T22:44:49Z

**Summary**
Adds a `LocalMusic` source to the Bluesound `PLAYER_SOURCE_MAP`. Two behaviour changes in `const.py`: the new entry sets `can_next_previous=False` (the `_resolve_source` fallback it replaces enables it), and `SOURCE_RADIOPARADISE` is renamed from "RadioParadise" to "Radio Paradise" (it is the lookup key against the device's service/name). `pytest` is red; description and checklist incomplete.

**Human reviews:** none. **Backlog/spec:** none linked. **Feedback posted:** [review](https://github.com/music-assistant/server/pull/7291#pullrequestreview-5690713157).

**Team only**
- Claude: 2 problems (next/previous dropped; Radio Paradise key rename, unexplained), 1 minor (description and unticked checklist, the PR checks bot already commented).
- GPT: next/previous finding, confirmed. Sage: Radio Paradise rename, confirmed; description and pre-commit checklist minors, confirmed as minor.
- Question for a maintainer: whether the pytest failure is this PR's (cause not inspected).

</details>


<details><summary>[server#7290 Stop DLNA renderers that refuse to pause instead of leaving them playing](https://github.com/music-assistant/server/pull/7290) `M` `backport` `needs a maintainer to queue` · ready to merge · needs maintainer attention</summary>

**Update 2026-10-29 (run 13:00Z):** chrisuthe dismissed the bot approval (no real-hardware test); author says "Not tested on real hardware". Hardware message posted; draft conversion failed (token). Two optional minors: `except UpnpActionResponseError` also catches non-701 errors and the forced Stop (Sage rated it a problem; confirmed as minor, since stopping is the user-wanted outcome); one-line docstrings for the test helpers `_player`/`_device`. Status: waiting for author.

Catches UpnpActionResponseError on Pause and stops the renderer (same outcome as replace_pause_with_stop). Small, tested, CI green, merges cleanly. Auto-approved; queue request denied, needs a maintainer to queue.

**Human reviews:** none, nothing open. **Feedback posted:** [approval](https://github.com/music-assistant/server/pull/7290#pullrequestreview-5689557116). Queue request denied; a maintainer needs to queue it. It touches the same lines of `pause()` as the author's #7273, so whichever merges second needs a rebase.

**Team only:** Claude: 2 minor (comment on `_pause_refused` restates the code; the warning could mention the 'Replace Pause with Stop' option). Sage's point (catches every `UpnpActionResponseError`, not only 701): rejected, stopping on any refused Pause is the intended outcome and a failing Stop is already caught by `@catch_request_errors`. GPT/Sage test-helper docstring nit: minor, not posted.

```
Minor: the private test helpers `_player` and `_device` in tests/providers/dlna/test_pause_refused.py can use one-line docstrings without :param: lists.
```

</details>

<details><summary>[frontend#3073 Replace the Vuetify Container wrapper with plain elements](https://github.com/music-assistant/frontend/pull/3073) `L` `spec 1/1` `open maintainer point` · almost ready · needs maintainer attention</summary>

Replaces Container in all 14 places with plain divs and Tailwind padding; deletes Container.vue, useContainer and its test; DetailAdminCard override becomes a small provide/inject helper. Paddings match. CI green. One minor.

**Human reviews:** none, nothing open. **Feedback posted:** [review](https://github.com/music-assistant/frontend/pull/3073#pullrequestreview-5689556704).

**Spec** ([backlog#372](https://github.com/music-assistant/backlog/issues/372)): replace Container (14 importers) with plain elements: met. Delete Container.vue, useContainer.ts and its test: met. Update parent CSS targeting `.v-container`: met (`DetailAdminCard`). ListItem and Button items: not applicable to this PR. Nothing beyond the spec except the small `useDetailAdminCard` helper.

**Team only:** Claude: 1 minor (`UserProfile.vue` 156-157: `margin: 0 auto; width: 100%` is now a no-op). Sage's two "problems" (old scoped paddings overrode `px-5` and friends, so padding changed): rejected, Tailwind utilities are `!important` here, so they already won over Container's scoped padding. Sage's minors (no test for the composable): not posted.

```
Minor: in src/views/UserProfile.vue the `.profile-container` rule can drop `margin: 0 auto; width: 100%;`, which no longer do anything.
```

</details>

<details><summary>[server#7288 Fix Bluesound cutting off the end of the last track of an album](https://github.com/music-assistant/server/pull/7288) `M` `backport` · ready to merge · needs maintainer attention</summary>

**Author:** GoatsAndMonkeys (CONTRIBUTOR) · **CI:** green · **Head:** `aec69a8` · merges cleanly, behind dev by 2 · **Attention since:** 2026-10-30T16:51:30Z (back out of draft)

**Summary**
At the end of a queue the flow stream (forced_content_length players such as Bluesound) holds the idle connection for (seconds streamed minus the player's corrected elapsed time) + 8 s, capped at 180 s, letting go early on a new session or shutdown. The new commit `aec69a8` extends the idle-resume watcher to `60 + FLOW_STREAM_LEAD_OUT_MAX_SECONDS` iterations, fixing the earlier Copilot [CRITICAL] (watcher outlasting the hold) with tests. Not auto-approved: it changes the streams controller, not a single provider.

**Hardware test:** confirmed in the PR body (vdleun, NAD T758v3, BluOS 4.16.6, 41 min album).
**Human reviews:** none from the team. Cyanogenbot reported the fix doesn't help short files on a Node N130 / Flex 2i; the author replied (Oct 29) that this is a different case and asked for a debug log, so it counts as addressed but is worth a look. The Copilot thread was answered by the author.
**Feedback posted:** [review](https://github.com/music-assistant/server/pull/7288#pullrequestreview-5715808247) (looks good, waits for a maintainer to merge). Earlier: [review](https://github.com/music-assistant/server/pull/7288#pullrequestreview-5688030259).

**Team only**
- Claude: 0 critical, 0 problem. Minor: the private helper `_get_flow_stream_lead_out` has a multi-paragraph docstring with a parameter list.
- GPT: ok; same docstring point, minor, **confirmed**.
- OHF-Sage: ok; problem "`seconds_streamed or 0` drops non-tail `None` probe entries" **rejected**: the tail entry is finalized before the response closes and a probe entry covers only a few seconds; polling-loop and docstring minors noted, not worth posting.

Minor, not posted (ready to post):
```
[MINOR] Private-method docstrings are one line in this project; the pacing explanation fits in an inline comment instead.
```

</details>

<details><summary>[server#7256 Clear a provider's cache after it is reconfigured](https://github.com/music-assistant/server/pull/7256) `L` `open maintainer point` · almost ready · needs maintainer attention</summary>

Trimmed version (about 30 production lines): a reconfigure unloads the instance, calls MusicController.clear_provider_cache (non-persistent cache except library snapshots, persisted recommendations, library listings), then reloads. Earlier requests (trim race guards, move cache knowledge out of the config controller) are done. CI green, merges cleanly. Only minors remain.

**Human reviews:** OzGav (Team): COMMENTED on 8d8614d. Open: [his wording suggestion](https://github.com/music-assistant/server/pull/7256#discussion_r4396047609) (comment should say why, not how). The author adopted it and replied, the comment on the current head now reads as a why-comment, but OzGav has not come back, so it waits on him (a Team member's point is only addressed when they accept it). No approval of the current head. No code change is needed from the author; no fix diff or session prompt is suggested.

**Spec:** no backlog item. Support issues: support#6878, support#6706.

**Feedback posted:** [review](https://github.com/music-assistant/server/pull/7256#pullrequestreview-5689555448).

**Team only:** Claude: 2 minor. (1) `controller.py` ~545: `exclude_category=CACHE_CATEGORY_PREV_LIBRARY_IDS` (1) is reused by other providers (audible, storytel, pandora) for their own data, so their category-1 entries survive a reconfigure; not a regression. (2) `clear_provider_cache` docstring second paragraph reads awkwardly. GPT: finding that a pending recommendation store task can write back after the delete: rejected (a tiny window, and the race guards were removed on request; stale data only until expiry). Sage: docstring minor, same as (2).

```
Minor: the `clear_provider_cache` docstring could read: "Persistent entries and the library snapshots used by the next sync are kept; the account's recommendations are removed."
```

</details>

<details><summary>[server#7279 Improve Listenbrainz_scrobble setup failure handling](https://github.com/music-assistant/server/pull/7279) `M` · almost ready · needs maintainer attention</summary>

Gives ListenBrainz scrobble setup translated, logged errors: `access_denied` for 401/403, `endpoint_not_found` for 404 and `connection_failed` for connection errors and timeouts. Only an explicit `valid: false` raises `InvalidToken`. Head 2531709 implements what OzGav proposed on the 401/403 thread; no findings.

**Human reviews:** OzGav (Team) commented on 2026-10-29T11:03Z with a middle-ground proposal for 401/403; the author agreed at 11:15Z and pushed the change. OzGav has not yet confirmed it, so the point counts as open (waiting on a maintainer); thread https://github.com/music-assistant/server/pull/7279#discussion_r4404134207. No changes requested, no approval.

**Spec:** no backlog item linked.

**Feedback posted:** a looks-good review on head 2531709 (waiting for a maintainer). The earlier review is [here](https://github.com/music-assistant/server/pull/7279#pullrequestreview-5687631184).

**For the team:** Claude: no findings. GPT: none. OHF-Sage: 2 minor, both rejected: other untranslated `SetupFailedError` paths are out of this PR's scope, and stripping a trailing `/1` from the Base URL is a new behavior nobody asked for.

Suggested fix: none needed; a maintainer confirms the open thread and approves.
</details>

<details><summary>[server#7242 Update Yandex Station provider to v1.7.9: Alice speech API commands and report-driven playback state](https://github.com/music-assistant/server/pull/7242) `XL` `behind dev` · almost ready · needs maintainer attention</summary>

**Author:** trudenboy · **Head:** `4c980cc` · **Run:** 2026-10-28T16:47Z · **Attention since:** 2026-10-28T05:45:00Z

**Summary**
Adds `yandex_station/say` and an opt-in `yandex_station/command` API, and moves playback state to what the Station reports with a `VoiceRecovery` state machine for resuming after Alice. Whole diff read, CI green, merges cleanly, no migration. No change since the last review (head 4c980cc). Open decisions for a maintainer: accept the size/complexity of the resume logic (14 review rounds of edge cases, mixed with the API feature), the `API_SCHEMA_VERSION` question, and sign-off on the `yandex_station/command` API.

**Human reviews:** No Team comments. Copilot's schema-bump point was declined by the author and needs a maintainer decision.
**Backlog/spec:** none linked.
**Feedback posted:** [review](https://github.com/music-assistant/server/pull/7242#pullrequestreview-5685535008) on the current head.

**Team only**
- Claude: 0 critical, 1 problem, 5 minor. problem KISS/scope: two state enums plus generation counters in `player.py`/`voice.py`, test sections named after review rounds → maintainer decision, not posted again.
- GPT: ok. problem `player.py:499` every play_media treated as part of the running resume → rejected (not verified as reachable in normal use).
- OHF-Sage: ok. problem no `API_SCHEMA_VERSION` bump → already raised by Copilot, author declined, maintainer decision. problem mixed scope → same as Claude's. problem `_unmute_station_for_alice` catches `Exception` at debug level → rejected (best-effort unmute, logged).
- Minor, not posted: file-wide mypy disable in `tests/providers/yandex_station/test_player_state.py:10-13`; round-numbered test section headers; multi-line docstrings on private helpers; duplicated debug line `glagol.py:191`; unrelated `protobuf.py:70` exception narrowing.

</details>

<details><summary>[models#452 Add the artist to listening time results](https://github.com/music-assistant/models/pull/452) `S` · ready to merge · needs maintainer attention</summary>

Adds an optional `item: ItemMapping | None` to `ListeningTimeItem` (the artist when grouped by artist, `None` for a genre), so clients can tell same-named artists apart. Defaults to `None`, so older payloads still load; round-trip and old-payload tests added. CI green (the `Apply` label job is red, not a code check), merges cleanly. Companion to server#7283, which needs a models release and a pin bump after this. Backlog#21 is a generic umbrella issue, so the spec check is not applicable.

**Human reviews:** none. No open points.

**Feedback posted:** [looks-good review](https://github.com/music-assistant/models/pull/452#pullrequestreview-5695746777).

**Per model (team only):**
- Claude: no findings.
- Copilot: off (it reviewed anyway, approval recommended, no open issues).
- GPT: no findings.
- OHF-Sage: no findings.

</details>

<details><summary>[client#331 chore(main): release 1.7.1](https://github.com/music-assistant/client/pull/331) `S` `automated release` · ready to merge · needs maintainer attention</summary>

**Author:** musicassistant-bot[bot] · **Head:** `7c44576` · **Run:** 2026-10-28T16:47Z · **Attention since:** 2026-10-28T16:47:25Z

**Summary**
Release-please PR: adds the 1.7.1 changelog entry (one fix, #330). Only CHANGELOG.md changes, as in the previous release PR; the patch bump is right. CI green, merges cleanly. Ready for a maintainer to merge (publishes a draft release). Release PRs are not auto-approved.

**Human reviews:** none.
**Backlog/spec:** none linked.
**Feedback posted:** [review](https://github.com/music-assistant/client/pull/331#pullrequestreview-5686504521) on the current head.

**Team only**
- Claude: no findings (minor, not part of the PR: `.release-please-manifest.json` still says 1.0.0, no effect).
- GPT: ok, no findings. OHF-Sage: ok, no findings.

</details>




<details><summary>[server#7257 Show each item once in recently played](https://github.com/music-assistant/server/pull/7257) `L` `behind dev` · almost ready · waiting for author</summary>

**Author:** GoatsAndMonkeys (CONTRIBUTOR) · **CI:** green · **Head:** `f99687d` · merges cleanly, behind dev by 4 · **Attention since:** 2026-10-28T11:54:31Z

**Summary**
`recently_played` resolves provider rows to the library item through the unique provider mapping key only to dedupe, keeps the newest play per entry and returns it under that play's own `item_id`/`provider`; one streamed cursor is closed once `limit` entries are found. Since the last run the author did everything Marvin asked on Oct 29 (`mark_item_unplayed` and `_get_playlog_aliases` reverted, four unmark tests dropped, test updated). The PR description still describes the old behaviour.

**Human reviews:** OzGav commented on `1f31106`; MarvinSchenkel asked for the shrink (done in `f99687d`, confirmed by his `@Bot-MArley recheck`, answered by the responder). No open maintainer point left. 2 addressed earlier.
**Feedback posted:** [review](https://github.com/music-assistant/server/pull/7257#pullrequestreview-5715807578): one [PROBLEM], the PR description is stale. Responder recheck: [comment](https://github.com/music-assistant/server/pull/7257#issuecomment-6527619620).

**Team only**
- Claude: no critical or problem in the code; minor: `_get_newest_playlog_entries` has a single caller (acceptable).
- GPT: ok; 1 critical (`mark_item_unplayed` doesn't clear older plays under other ids) **rejected**: Marvin explicitly asked to revert that and handle it in a separate PR.
- OHF-Sage: ok; problem on `mark_item_unplayed` **rejected** (same reason); problem "description doesn't match diff" **confirmed** (posted); minor single-caller helper as above.
- Next move: author updates the PR description, then a maintainer can take it.

</details>

<details><summary>[server#7250 Fix Snapcast queue not advancing to the next track](https://github.com/music-assistant/server/pull/7250) `S` · ready to merge · needs maintainer attention</summary>

**Author:** MarvinSchenkel (maintainer) · **Head:** `ee3933a` · **Attention since:** 2026-10-27T17:29Z · +142/−27, 4 files · merges cleanly, not behind dev · CI green

**Summary**
Snapcast's flow-mode playback anchor came from property overrides that the player's change detection never noticed, so the queue never advanced. The anchor is now tracked `_attr_` state in `_process_snapcast_client_state`, and a delayed `_snap_on_stream_update` refreshes the players once the snapserver buffer has played out. The music anchor is kept during a native announcement. Tests added, none changed.

**Human reviews:** none. **Backlog/spec:** none linked. **Feedback posted:** [review](https://github.com/music-assistant/server/pull/7250#pullrequestreview-5671686629), no requested changes.

**For the team only**
- Claude: 0 critical, 0 problem, 1 minor. Copilot (head): approval recommended, no open issues. GPT: no findings.
- Minor, `snapcast/ma_stream.py` ~L428 (`_wait_stream_idle` finally): after the stream ends the anchor is not republished until the next start; negligible since the player is idle. Optional: call `self._snap_on_stream_update()` after resetting `_streaming_started_at`.
```
Optional nit: after `_streaming_started_at = None` in `_wait_stream_idle`, consider calling `self._snap_on_stream_update()` so the published anchor is cleared right away.
```
</details>

<details><summary>[server#7249 Fix disconnected players showing as available and playing](https://github.com/music-assistant/server/pull/7249) `S` · ready to merge · needs maintainer attention</summary>

**Author:** MarvinSchenkel (maintainer) · **Head:** `a1d0262` · **Attention since:** 2026-10-27T17:31Z · +40/−1, 4 files · merges cleanly, not behind dev · CI green

**Summary**
A debounced `update_state` could republish an unregistered player as available and playing. `signal_player_state_update` now returns when the player is no longer the registered instance, and `_handle_stop` raises `PlayerUnavailableError` instead of a bare KeyError for a removed queue. One regression test per fix.

**Human reviews:** none. **Backlog/spec:** none linked (support#6581 mentioned as related, closed). **Feedback posted:** [review](https://github.com/music-assistant/server/pull/7249#pullrequestreview-5671686969), no requested changes.

**For the team only**
- Claude: no findings. Copilot (head): approval recommended. GPT: no findings. Not auto-approvable: core controllers, maintainer-authored.
</details>


<details><summary>[server#7247 Keep genres a provider adds after import when the genre scan runs](https://github.com/music-assistant/server/pull/7247) `S` · almost ready · waiting for author</summary>

**Author:** GoatsAndMonkeys (first-time contributor) · **Head:** `b18f46b` · +116/−3, 3 files · merges cleanly, 3 behind dev · CI green

**Summary**
Fixes support#6883. Reworked per OzGav: `sync_media_item_genres` returns the names it linked and unlinked and `_sync_item_genres` applies both to `metadata.genres` through `replace_metadata` (fires `MEDIA_ITEM_UPDATED`); the fast path is unchanged and the podcast fix is split out. 4 new tests. Open: a provider's sync now also removes genres that came from online enrichment or from another provider mapping, and that persists.

**Human reviews:** OzGav commented (4 points, all addressed in this head). Open: the author's question on removing genres of other origin ([comment](https://github.com/music-assistant/server/pull/7247#issuecomment-6448258430)), waiting on a maintainer. No approval. **Backlog/spec:** none. **Feedback posted:** [review](https://github.com/music-assistant/server/pull/7247#pullrequestreview-5671688169), 1 requested change. Copilot requested on the new head.

**For the team only**
- Claude: 1 problem, 2 minor. Copilot: no review on this head yet (earlier CRITICAL thread seems addressed). GPT: 1 problem, [`genres.py` L1251](https://github.com/music-assistant/server/blob/b18f46b03a141f8db469256ed98fefddb2beecbe/music_assistant/controllers/music/media/genres.py#L1251): two tags mapping to one genre only report one alias as removed. Rejected as a problem (narrow case), noted as minor.
- Problem: [`music_provider.py` L1407-1423](https://github.com/music-assistant/server/blob/b18f46b03a141f8db469256ed98fefddb2beecbe/music_assistant/models/music_provider.py#L1407-L1423) removal provenance (posted).
- Minor: `genres.py` L1248 uses `.lower()` while `music_provider.py` L2105 `_genre_key` mimics SQLite's ASCII `LOWER(TRIM())`; use one helper. Minor: `get_library_item` loads the whole item only to read `metadata.genres`.
```
Small consistency nit: `kept` in genres.py compares with `.lower()` while `_genre_key` in music_provider.py mimics SQLite's ASCII-only LOWER(TRIM()). One shared helper would keep the two in step for non-ASCII names.
```
**Suggested fix:** apply `removed` only when the item has a single provider mapping and no enrichment genres; the cleaner long-term fix is a provider-instance column on the genre mapping, which needs a migration (ask a maintainer).
```
Repo: music-assistant/server, PR #7247, branch of GoatsAndMonkeys. In music_provider.py _sync_item_genres (L1407-1423) the removal half deletes genres that this provider did not report, including genres merged by online enrichment or reported by another provider mapping. Limit the removal to links that came from this provider, or skip removal when the item has several mappings or enriched genres, and add a test for an item with genres from two providers. Run pytest tests/controllers/music and pre-commit run --all-files.
```
</details>

<details><summary>[server#7263 Fix NetEase Cloud Music bitrate unit (bps to kbps)](https://github.com/music-assistant/server/pull/7263) `S` · almost ready · needs maintainer attention</summary>

**Author:** lcisconl (FIRST_TIME_CONTRIBUTOR) · **CI:** lint, test, pytest, provider-scope green on head. Earlier 'PR Labels' and 'PR Checks' failures (08:03/08:17Z) were from previous PR-body edits; later reruns… · **Head:** `b8791ec` · merges cleanly, 7 commits behind dev (merges cleanly) · **Attention since:** 2026-10-28T12:12:25Z

**Summary**
One-line fix: NetEase provider overwrote audio_format.bit_rate with the raw bps `br` after AudioFormat's own bps->kbps conversion; it now applies the same >10000 rule. Provider-only, merges cleanly (7 commits behind dev), lint/test green. Only gap: no provider-level test (Copilot, confirmed). New since last run: @OzGav pinged codeowner @xiasi0 at 12:12Z; next move is the codeowner's/maintainers'. Question for maintainers: is the missing test worth blocking a 2-line fix, or merge after codeowner ack?

**Since last run:** Head unchanged. Only new activity: maintainer @OzGav posted an issue comment at 12:12Z that just pings '@xiasi0' (the NetEase provider codeowner per manifest.json), presumably asking for the codeowner's input. No new reviews, inline comments or commits.

**Human reviews:** @OzGav COMMENTED (issue comment, ping to codeowner @xiasi0) on `b8791ec`. **Open points:** [OzGav](https://github.com/music-assistant/server/pull/7263#issuecomment-6468655939) waiting on xiasi0 (provider codeowner): Maintainer pinged NetEase codeowner @xiasi0, presumably for review/ack; no reply yet.. **Addressed:** 0. **Backlog/spec:** none linked.
**Feedback posted:** none new this run (head unchanged; the earlier review on this head stands).

**Team only**
- Copilot: on head; medium Add provider-level regression test mocking /song/url/v1 asserting 3351266->3351 and 320 unchanged → confirmed; low Reword/consolidate PR description, drop Validation section → rejected
- GPT: ok
- Gemini: ok; minor (Gemini: problem) `music_assistant/providers/neteasecloudmusic/__init__.py:1954` Duplicates AudioFormat.__post_init__ >10000 conversion; pass br into the AudioFormat constructor instead → confirmed (Valid simplification (models audio_format.py:40-42 does the same conversion), but the PR's fix is behaviourally…)
- Own review: 0 critical, 1 problem, 1 minor.
  - problem `music_assistant/providers/neteasecloudmusic/__init__.py:1954`: No test covering the stream-details bitrate conversion; existing NetEase tests do not exercise get_stream_details. (already raised by Copilot https://github.com/music-assistant/server/pull/7263#discussion_r4398465855)
  - minor `music_assistant/providers/neteasecloudmusic/__init__.py:1954`: Conversion rule duplicated from AudioFormat.__post_init__; passing br into the constructor would reuse it. (already raised by Gemini (same finding))

Ready to post (minor, not posted):

```text
[!NOTE] (team to post if wanted) music_assistant/providers/neteasecloudmusic/__init__.py:1954
Minor: `AudioFormat.__post_init__` already converts values above 10000 from bps to kbps. Passing the stream `br` into the `AudioFormat(...)` call above (e.g. `bit_rate=_to_positive_int(stream_info.get("br")) or inferred_format.bit_rate`) would reuse that instead of repeating the rule here.
```

Suggested fix:

```diff
Add tests/providers/neteasecloudmusic/test_stream_details.py: using the existing conftest provider fixture, patch the provider's API call for /song/url/v1 to return [{"url": "https://example/x.flac?expire=...", "br": 3351266, "type": "flac", ...}] and assert (await provider.get_stream_details(item_id)).audio_format.bit_rate == 3351; repeat with br=320 -> 320.
```

Prompt for a new Claude Code session:

```text
In /home/user/server on the PR #7263 branch, add a pytest test file tests/providers/neteasecloudmusic/test_stream_details.py. Read tests/providers/neteasecloudmusic/conftest.py and an existing test (e.g. test_library_tracks.py) to reuse the provider fixture and the way API calls are mocked. Mock the /song/url/v1 response used by _get_track_stream_details in music_assistant/providers/neteasecloudmusic/__init__.py (around line 1900-1980) so one stream entry has br=3351266 and assert get_stream_details returns StreamDetails.audio_format.bit_rate == 3351; parametrize a second case with br=320 expecting 320. Also mock any detail/quality lookups the method needs. Run pytest tests/providers/neteasecloudmusic and pre-commit run --all-files. Do not change provider code.
```


**Update 2026-10-29T10:45:26Z:** codeowner @xiasi0 replied (10:45Z): verified locally with a real NetEase account (128000 bps becomes 128 kbps). He also says the Copilot items still stand: add the provider-level regression test (bps conversion and kbps preserved) and update the PR description. Same head, no new commits. OzGav has not come back, so his point stays open; next move is the author (test, description) and OzGav.

</details>



<details><summary>[server#6368 Add support for Jellyfin Quick Connect](https://github.com/music-assistant/server/pull/6368) `L` `draft` `behind dev` · almost ready · waiting for author</summary>

**Update 2026-10-27T22:32Z:** first review (out of draft), head `bcf644a`.

**Summary.** Adds Quick Connect sign-in to the Jellyfin provider next to username/password. The access token, user id and device id are stored in setup data (new optional keys, existing password installs unchanged, no migration needed). Size L (+429/-17, 8 files, about 200 lines tests), merges cleanly, 21 commits behind dev, CI green. Copilot reviewed the head ("needs a closer look"); two of its threads are fixed in code but unresolved on GitHub, one (saved token never validated) is still open. No backlog item linked; companion frontend#2710 (copy button) is open.

**Human reviews.** OzGav's points (constants split into #7177, checklist, scope) are all addressed; Marvin's "any update?" was answered by marking the PR ready. No approvals.

**Feedback posted:** [review](https://github.com/music-assistant/server/pull/6368#pullrequestreview-5675395560) with 3 requested changes.

**Findings**

Claude
- problem: a saved token is never used at startup, a revoked token loads a failing provider instead of `LoginFailed` ([__init__.py:215](https://github.com/music-assistant/server/blob/bcf644aaa4580096ea2476cb6383d59e5e618412/music_assistant/providers/jellyfin/__init__.py#L215)). Also raised by Copilot, GPT and Gemini (confirmed).
- problem: `JellyfinConnection` overrides aiojellyfin's private `_build_url` and rewrites `authenticate_by_name`, switching stream URLs from `api_key` to `ApiKey` for every user; not needed for Quick Connect ([__init__.py:95](https://github.com/music-assistant/server/blob/bcf644aaa4580096ea2476cb6383d59e5e618412/music_assistant/providers/jellyfin/__init__.py#L95)). Gemini confirmed.
- problem (posted as requested change 3): `errors = {"base": err.translation_key or str(err)}` drops the translation owner and args ([setup_flow.py:137](https://github.com/music-assistant/server/blob/bcf644aaa4580096ea2476cb6383d59e5e618412/music_assistant/providers/jellyfin/setup_flow.py#L137)). Gemini confirmed.
- minor, not posted: two unrelated auth-manager tests renamed (`tests/test_webserver_auth.py:243`, `:356`); also GPT, confirmed.
```
These two renames in test_webserver_auth.py aren't related to Jellyfin Quick Connect, please revert them.
```
- minor, not posted: raw aiohttp/KeyError text shown as the form error ([setup_flow.py:124](https://github.com/music-assistant/server/blob/bcf644aaa4580096ea2476cb6383d59e5e618412/music_assistant/providers/jellyfin/setup_flow.py#L124)); on reconfigure the sign-in method always defaults to password even for Quick Connect setups ([setup_flow.py:53](https://github.com/music-assistant/server/blob/bcf644aaa4580096ea2476cb6383d59e5e618412/music_assistant/providers/jellyfin/setup_flow.py#L53)).

GPT: 2 findings, confirmed (token validation, test renames). Gemini: 3 findings, all confirmed.

Suggested fix for finding 1:

```diff
                 self._client = JellyfinConnection(
                     session_config,
                     str(self.get_setup_value(CONF_USER_ID)),
                     str(access_token),
                 )
+                await self._client.get_media_folders()
```

```
Repo: music-assistant/server, PR #6368 (branch of afeldman1), Jellyfin provider.
Fix: in handle_async_init after building JellyfinConnection from a saved token, make one authenticated request (e.g. get_media_folders()) and raise LoginFailed on an auth error; drop or split the ApiKey/_build_url override; use errors = {"base": err} in setup_flow.py:137. Test: pytest tests/providers/jellyfin and tests/test_webserver_auth.py.
```

</details>

<details><summary>[server#7224 Raumfeld: start a flow at least 8 s before the end of its first track](https://github.com/music-assistant/server/pull/7224) `M` · almost ready · needs maintainer attention</summary>

**Update 2026-10-31T09:45Z:** new head `73c7529` (author replied to OzGav at 09:13Z, then pushed). The provider restart logic and the `mass._tracked_timers` coupling are gone; `_flow_didl_metadata` sets `stream_duration=None` for flow streams so `create_didl_metadata` uses the full `media.duration` (`helpers/upnp.py:215`). Both call sites (`play_media`, `_announce_flow_item`) use it, `dataclasses` is imported, tests cover flow vs single item. No new findings from my read. OzGav's point is still open and waits for him. GPT/Sage dispatched for this head, results pending, nothing posted.

**Update 13:38Z:** head unchanged (5d4668d), review already posted. Copilot reviewed the head: approval recommended. GPT and Gemini only minor docstring nits (player.py:2211, test_player.py:2481), confirmed minor. Open Team point: OzGav's [comment](https://github.com/music-assistant/server/pull/7224#issuecomment-6457662907) that the fix belongs in core, unanswered by the author, so waiting for author. Also reads core-private `mass._tracked_timers`. Verdict almost ready (a Team point is open).


**Update 2026-10-28T01:32Z:** head unchanged. OzGav (maintainer) commented at 00:50Z that the fix is in the wrong layer: the provider skips `play_media()`, fakes PLAYING and drives `play_index()` itself, copying queue internals. This matches our open question; the author hasn't replied. Status stays needs maintainer attention, an open maintainer point.


**Update 2026-10-27T22:32Z:** re-reviewed head `5d4668d`. The only new commit merges dev: the conflict from #7216 is resolved (flow announcements and the earlier start both kept, `_drop_flow()` now called on the earlier-start path), it merges cleanly, is not behind dev, CI is green. Copilot's latest review covers `8224a23`, no open issues. GPT: 1 minor (multi-line docstrings on private helpers), confirmed. Gemini: 1 problem (clamp `seek_position` instead of restarting; rejected as a design alternative, the coupling question is already open and raised earlier) and the same docstring minor. Posted: [review](https://github.com/music-assistant/server/pull/7224#pullrequestreview-5675392278). Still open for a maintainer: the provider reads `mass._tracked_timers` and the `queue_play_index_*` task id (`player.py:2280`). New minor: `_start_flow_earlier` repeats the flow-URL parsing `_is_queue_flow()` already does (`player.py:2219`).


**Update 2026-10-27T19:32Z:** re-reviewed head `8224a23`.

**Summary.** Raumfeld provider: when a flow stream would start with less than 8 s of its first track left, `play_media` reports PLAYING and spawns a task that re-runs `play_index` for the same item at `duration - 8 s` (scaled by playback speed), so the zone doesn't drop and re-request the stream. Logic is sound after six Copilot rounds and CI is green, but the branch **no longer merges onto dev**: #7216 (flow track announcements, merged 2026-10-27 19:04Z) touches the same constants, `_changes_playback`, class attributes, `on_unload` and `play_media`. Needs a rebase; nothing else blocking.

**State.** Size M (+252/-1), 29 commits behind dev, merge conflict in `music_assistant/providers/raumfeld/player.py` and `tests/providers/raumfeld/test_player.py`. CI green on head. Copilot reviewed head `8224a23a`: no open issues ("needs a closer look" by a human). Bot-MArley already posted "looks good" on this head before the conflict appeared.

**Human reviews.** No maintainer reviews or comments. Only the author (@Simanias) replying to Copilot; all 6 Copilot threads were addressed in code (fa0afcab -> 8224a23a).

**Question for maintainers.** The skip guard in `_restart_flow` reads `self.mass._tracked_timers` (private) and hard-codes the queue controller's `queue_play_index_{queue_id}` task id. Copilot suggested tracking this at the queue level ([thread](https://github.com/music-assistant/server/pull/7224#discussion_r4385125906)); the author kept it in the provider to keep the PR small. Accept that, or ask for a small public helper on the queue controller?

**Findings**

Claude
- problem: merge conflict with dev after #7216 ([player.py:80](https://github.com/music-assistant/server/blob/8224a23ac2bf43e9dbec10919afd444cc86b640c/music_assistant/providers/raumfeld/player.py#L80), [player.py:164](https://github.com/music-assistant/server/blob/8224a23ac2bf43e9dbec10919afd444cc86b640c/music_assistant/providers/raumfeld/player.py#L164), [player.py:219](https://github.com/music-assistant/server/blob/8224a23ac2bf43e9dbec10919afd444cc86b640c/music_assistant/providers/raumfeld/player.py#L219), [player.py:345](https://github.com/music-assistant/server/blob/8224a23ac2bf43e9dbec10919afd444cc86b640c/music_assistant/providers/raumfeld/player.py#L345), [player.py:644](https://github.com/music-assistant/server/blob/8224a23ac2bf43e9dbec10919afd444cc86b640c/music_assistant/providers/raumfeld/player.py#L644), tests at [test_player.py:2142](https://github.com/music-assistant/server/blob/8224a23ac2bf43e9dbec10919afd444cc86b640c/tests/providers/raumfeld/test_player.py#L2142)). After rebase, `_start_flow_earlier` can reuse dev's `_is_queue_flow(url)` instead of re-parsing the url, and the early return should sit where the new announcement state (`_flow_url`, announce timer/task) is reset or left consistent.
- minor: provider couples to core internals (`mass._tracked_timers`, `queue_play_index_*` id) at [player.py:2043](https://github.com/music-assistant/server/blob/8224a23ac2bf43e9dbec10919afd444cc86b640c/music_assistant/providers/raumfeld/player.py#L2043) (see question above; related to Copilot thread).
- minor: private helpers `_start_flow_earlier` / `_restart_flow` / test `_flow_start` have multi-line docstrings with `:param:` lists ([player.py:1980](https://github.com/music-assistant/server/blob/8224a23ac2bf43e9dbec10919afd444cc86b640c/music_assistant/providers/raumfeld/player.py#L1980), [player.py:2030](https://github.com/music-assistant/server/blob/8224a23ac2bf43e9dbec10919afd444cc86b640c/music_assistant/providers/raumfeld/player.py#L2030), [test_player.py:2172](https://github.com/music-assistant/server/blob/8224a23ac2bf43e9dbec10919afd444cc86b640c/tests/providers/raumfeld/test_player.py#L2172)).
- minor: `_restart_flow` doesn't catch `ResourceBusyError`/`PlayerCommandFailed` like the provider's other background restarts ([player.py:2036](https://github.com/music-assistant/server/blob/8224a23ac2bf43e9dbec10919afd444cc86b640c/music_assistant/providers/raumfeld/player.py#L2036)); mass logs the task exception and the next poll corrects the faked PLAYING state, so low impact.

Copilot: none open on head (6 earlier threads all addressed).

GPT (ok)
- minor, private-method docstrings with param lists ([player.py:1981](https://github.com/music-assistant/server/blob/8224a23ac2bf43e9dbec10919afd444cc86b640c/music_assistant/providers/raumfeld/player.py#L1981)): **confirmed** (same as Claude minor).

Gemini (status failed: output not parsed; findings recovered from raw output)
- problem, stale `current_media` makes the queue briefly revert `current_item` before the restart ([player.py:2028](https://github.com/music-assistant/server/blob/8224a23ac2bf43e9dbec10919afd444cc86b640c/music_assistant/providers/raumfeld/player.py#L2028)): **rejected**: already raised by Copilot ([thread](https://github.com/music-assistant/server/pull/7224#discussion_r4376049509)) and handled by restarting by `queue_item_id`; at most a brief UI flicker while the lock is released.
- problem, coupling to `_tracked_timers` / hard-coded task id + no error handling in `_restart_flow` ([player.py:2047](https://github.com/music-assistant/server/blob/8224a23ac2bf43e9dbec10919afd444cc86b640c/music_assistant/providers/raumfeld/player.py#L2047)): **partly confirmed, as minor**: coupling is real but was discussed with Copilot and is a maintainer call; exceptions are logged by `mass.create_task` and polling corrects state.
- minor, private docstrings ([player.py:1980](https://github.com/music-assistant/server/blob/8224a23ac2bf43e9dbec10919afd444cc86b640c/music_assistant/providers/raumfeld/player.py#L1980)): **confirmed** (duplicate).
- minor, `_flow_start` test helper docstring ([test_player.py:2144](https://github.com/music-assistant/server/blob/8224a23ac2bf43e9dbec10919afd444cc86b640c/tests/providers/raumfeld/test_player.py#L2172)): **confirmed** (duplicate).

**Ready-to-post minor comments**

```
Small style nit: per the docstring rules, private helpers get a one-line docstring without a `:param:` list. Could `_start_flow_earlier`, `_restart_flow` and the `_flow_start` test helper be trimmed to one line each?
```

```
The skip check reads `self.mass._tracked_timers` and the queue controller's `queue_play_index_<queue>` task id directly. That works today, but it breaks silently if the queue controller renames that task. A small public helper on the player queues controller (e.g. "is a play_index pending for this queue") would keep the provider off core internals.
```

**Fix (after rebasing onto dev)**

```diff
     def _start_flow_earlier(self, media: PlayerMedia, url: str) -> bool:
-        """
-        Start a flow that would begin in the last seconds of a track a little earlier.
-
-        :param media: The media MA asked to play.
-        :param url: The stream url MA resolved for it.
-        :return: Whether the flow is started again from an earlier position instead.
-        """
-        # the url tells a flow stream apart, also one that crossfade forces with the
-        # room's own flow setting off: <base url>/flow/<session>/<queue id>/...
-        base_url = self.mass.streams.base_url
-        parts = url.removeprefix(f"{base_url}/").split("/") if url.startswith(base_url) else []
-        if not media.source_id or len(parts) < 3 or parts[0] != "flow":
+        """Restart a flow that would begin in the last seconds of a track a little earlier."""
+        # the url also tells apart a flow that crossfade forces with the room's flow setting off
+        if not media.source_id or not self._is_queue_flow(url):
             return False
```

**Prompt for a new Claude Code session**

```
In music-assistant/server, PR #7224 (branch of @Simanias, "Raumfeld: start a flow at least 8 s before the end of its first track", head 8224a23a) no longer merges onto dev: PR #7216 (Raumfeld flow-mode track announcements) changed the same parts of music_assistant/providers/raumfeld/player.py and tests/providers/raumfeld/test_player.py. Rebase the PR branch onto origin/dev and resolve the conflicts by keeping both features:
- keep dev's FLOW_ANNOUNCE_* constants and add FLOW_MIN_FIRST_TRACK next to them;
- in _changes_playback keep dev's announcement-task cancel and the PR's cancel of player._flow_restart;
- keep dev's _flow_url/_announced_* class attributes and add _flow_restart;
- in on_unload keep dev's cancel_timer/cancel_task and the PR's _flow_restart.cancel();
- in play_media call `if self._start_flow_earlier(media, url): return` right after resolve_stream_url, but make sure dev's announcement state is not left pointing at the previous flow (reset _flow_url/_announced_* and cancel the announce timer/task before returning, or place the check after that reset);
- in _start_flow_earlier reuse dev's self._is_queue_flow(url) instead of parsing the url again, if that keeps the existing tests passing;
- trim the docstrings of _start_flow_earlier, _restart_flow and the test helper _flow_start to one line (private helpers, no :param: lists);
- keep both sets of tests in tests/providers/raumfeld/test_player.py.
Then run `pytest tests/providers/raumfeld` and `pre-commit run --all-files`, and force-push the rebased branch.
```

</details>


<details><summary>[server#7234 Fix AI Radio opening intro and first transition scheduling](https://github.com/music-assistant/server/pull/7234) `L` `draft` `no GPT review` `behind` · not ready yet · waiting for author</summary>

**Update 2026-10-28 (run 14:46Z):** Now a draft: converted by OzGav at 00:35Z (earlier the critical gate had converted it). Head unchanged.

**Update 2026-10-27T19:32Z:** re-reviewed head `051a56c`.

**Summary:** Adds a `PluginProvider.on_queue_start` hook that `_enqueue_with_option` awaits before `play_index` on PLAY and REPLACE. AI Radio uses it to splice the show's intro and transitions in before the player buffers the first item. The PR also reworks `set_queue_dj`, `_ensure_show_dj` and `_maybe_detach_show_dj` locking and adds grouped multi-clip slots. Size L (+827/-69, 5 files, about 470 lines of them tests). It merges cleanly into dev but is 21 commits behind. CI is red only because `pytest (2/3)` hit a 503 from download.pytorch.org during `uv pip install`, an infra flake that needs a re-run.

**Human reviews**
- @OzGav (team) **CHANGES_REQUESTED** on the current head ([review](https://github.com/music-assistant/server/pull/7234#pullrequestreview-5661556806)). Open points:
  1. [queue_loader.py:251](https://github.com/music-assistant/server/pull/7234#discussion_r4384525934): catch the expected errors, not `Exception`. Reaffirmed in [this comment](https://github.com/music-assistant/server/pull/7234#issuecomment-6445523905). **open**
  2. [plugin.py:81](https://github.com/music-assistant/server/pull/7234#discussion_r4384531236): no implementation details in the docstring. **open**
  3. Scope ([question](https://github.com/music-assistant/server/pull/7234#issuecomment-6432339030), [follow-up](https://github.com/music-assistant/server/pull/7234#issuecomment-6445523905)): adapt `_replan_queue` for the first pass instead of the separate planning path in `on_queue_start`, move multi-clip slots to a follow-up PR, and justify any remaining locking with the specific race. The author agreed to a smaller PR. **open**, waiting for author since 2026-10-27T15:05Z.
- The earlier Bot-MArley point (a plugin exception blocks playback) was addressed in 051a56c0. Its "looks good" review on this head is now superseded by OzGav's changes request.

**Copilot:** its latest review covers the head (051a56c0) with no open threads. It flags one "previously missed" point: `_enter_dynamic_mode` still calls `play_index` directly ([queue_loader.py:1166](https://github.com/music-assistant/server/blob/051a56c07bf5441cd59c75cc3f54aca925c301ec/music_assistant/controllers/player_queues/queue_loader.py#L1166)), so dynamic PLAY/REPLACE skips the hook. Low impact because a show queue is rarely dynamic, and it is moot if the PR is reworked around `_replan_queue`. Earlier Copilot criticals were all resolved in later commits.

**Findings by model**
- Claude:
  - minor: [queue_dj.py:145](https://github.com/music-assistant/server/blob/051a56c07bf5441cd59c75cc3f54aca925c301ec/music_assistant/providers/ai_radio/queue_dj.py#L145) passes a positional magic `-2` as `guard_index` to `_splice_dj_slot` (the other caller uses keywords). Use a keyword argument and a named value, or drop this call when the path moves into `_replan_queue`.
  - Already raised by @OzGav: duplicate planning path, scope creep, broad `except Exception`, and internals in the hook docstring.
- GPT: failed (Copilot CLI auth 401), no review.
- Gemini:
  - problem, rejected: replan between `update_items` and `play_index` runs against a stale `current_index` ([queue_dj.py:158](https://github.com/music-assistant/server/blob/051a56c07bf5441cd59c75cc3f54aca925c301ec/music_assistant/providers/ai_radio/queue_dj.py#L158)). dev already has the same window after `load()`. Splices at the new start are blocked by `too_close`/`occupied`, and the prepared gaps sit in `decided_gap_ids`, so no plausible extra transition results.
  - problem, rejected: missing `EVENT_QUEUE_DJ_UPDATED` on arm/detach. dev never emitted it on the success paths of `set_queue_dj`/`_ensure_show_dj`/detach either, only on failure and load, so this is not a regression.

**Ready-to-post minor comment** (queue_dj.py:145):
```
Small one: pass this as `guard_index=...` with a named value instead of a bare positional `-2`, so it's clear it disables the buffer guard for a not-yet-started batch. (Moot if this path moves into `_replan_queue`.)
```

Verdict: **not ready yet**. A maintainer requested a scope rework, so the next move is the author's.
</details>


<details><summary>[server#7228 fix(music): honor providers and media_types filters in URL-search interception](https://github.com/music-assistant/server/pull/7228) `S` `no GPT review` · almost ready · needs maintainer attention</summary>

**Update 2026-10-26 21:32Z:** no new head; the activity since the last run was my own review. Copilot's last review covers an older commit (`566fe01`), so a review of `73ed9bc` was requested (accepted).

**Update 2026-10-26 20:32Z:** new head `73ed9bc` resolves the scoped call against the requested instance (fixes Copilot's open critical). CI: **lint fails** on one mypy error (`tests/controllers/music/test_search.py:908-911`, `await_args` is Optional); [review](https://github.com/music-assistant/server/pull/7228#pullrequestreview-5658610438) posted with that one change and a suggestion block. Verdict moved to almost ready until lint is green. Not posted (judgement call for a maintainer): the instance is picked from `self.mass.providers` (unfiltered, `controller.py` ~3174-3184) instead of the user-visible `self.providers` with `prov.available`; not a regression. Minor: comments in `_search_shareable_url`/`search()`/test helper are long and one describes history, dead helper `_match_by_instance_or_domain` (test_search.py:819), PR body says 3 tests, there are 4. GPT: failed (401). Copilot has no review on this head yet.

**Earlier update 2026-10-26 19:32Z:** the author rewrote the PR (head `566fe01`): `media_types` and `providers` are now passed into `_search_shareable_url`, which resolves the URL only on the scoped call whose target matches the URL's provider and returns empty for excluded types, so the frontend's per-target search works. Three tests, CI green. [Review](https://github.com/music-assistant/server/pull/7228#pullrequestreview-5657910789) posted, no requested changes. Copilot review requested on the head. Minor only: the new comments are longer than needed. GPT: failed (401). The findings below are from the earlier head `0c1a3a7` and are fixed.

Stops a pasted shareable URL from appearing once per provider in the progressive search by skipping URL interception when `providers` is set, and masks URL-resolved items by `media_types`. First-time contributor (jgruber); merges cleanly onto dev; no stored data touched. Tests pass in CI, lint fails (mypy type args, ruff format, D213 in the new test docstrings).

**Human reviews:** none (only the pr-checks bot: title prefix and unticked pre-commit box, open). **Backlog/spec:** none linked; support#6869 is not readable by the bot.

**Feedback:** review prepared (COMMENT, 2 requested changes, 1 inline comment on `controller.py:684-701`) but the Post review run stayed queued and nothing landed: `post_failed`, retried next run. Copilot review requested on the head.

**Team only:**
- Claude, critical, `controller.py:684`: `providers is None` is never true for the frontend (`useProgressiveSearch.ts:294` calls `api.search(term, types, limit, [targetId])` per target), so URL resolution no longer works in the UI. Intercept when `providers is None` or the URL's provider is one of the requested providers.
- Claude, problem, `controller.py:686-701`: the `media_types` mask misses radio and is overbuilt; pass `media_types` to `_search_shareable_url` and return `SearchResults()` after `parse_uri` when the type isn't requested.
- Claude, problem: lint fails (mypy, ruff format, D213).
- Minor: long comments (`controller.py:679-691`), one line each is enough; scoped-providers test needs to change with the fix; title should describe the user-facing change.
- GPT: failed (401). Copilot: no review yet.

</details>




<details><summary>[server#7172 Add provider-independent share links and playlist previews](https://github.com/music-assistant/server/pull/7172) `XL` `behind dev` `open maintainer point` · almost ready · waiting for author</summary>

**Update 2026-10-28T04:50Z:** Head `8bada73` (only adds 44 lines of tests: `generate_share_link` happy path and default base URL, plus `http://`, lookalike-host and userinfo negatives for `is_valid_provider_link`, which is what the earlier review asked for). CI green, 67 commits behind dev, merges cleanly. Copilot reviewed the head: no open issues, asks maintainers to confirm where the default `share.music-assistant.io` landing page is hosted and the coordinated release. No new review posted: no new confirmed problems, and the earlier review plus OzGav's open point (drop the per-service Deezer/Apple/YouTube lookups and URL tables, `links.py`) still stand with the author. GPT: 1 problem, rejected (album barcode ambiguity needs duplicate catalogue copies without MBIDs); 1 minor confirmed (trailing slash in the base URL, `__init__.py` L163). Gemini: 1 problem, rejected (`ItemMapping`/`Album` do not validate `external_ids` at construction, only `add_external_id` does); minor stale comment (L71, repeat) and trailing slash confirmed; query ignoring `payload.artists` rejected.

**Team only, minor items (not posted):** `resolver.py` L229 `_isrc_candidate_corroborated` is a second, stricter rule next to core's (already raised); direct external-ID resolution (`resolver.py` L100) uses core's `get_item_by_external_id`, which ignores the user's visible sources (judged not worth a request: core API, single-household use); `manifest.json` has no `documentation`, icon or `stage`; `__init__.py` L71 stale comment, L405 docstring says "no provider links" but stubs carry `provider_refs`, L459-481 pass-through wrappers, L162 trailing slash, L194 untranslated preview errors; `compare.py` L1245 public function among private helpers. Tests: `test_share_resolution.py` L312 passes for the wrong reason (the payload has no duration; add `duration=218`), L111/L129/L258/L348/L378 `search.assert_not_called()` cannot fail, L351/L574 docstrings claim more than the tests check, no test for the artist MB_ARTIST guard (`resolver.py` L140); `test_share_playlists.py` L367 pins a core M3U round-trip bug as expected, L175/L437 bloated or mostly testing core helpers; `test_share_payload.py` L274/L366 check a removed `"v"` field; `test_import_matching.py` L575 weak fake. The `test_import_matching.py` change only adds a test and `compare.py` is a pure rename, so no regression is hidden.


**Update 2026-10-27T21:32Z:** Head 22be284, out of draft again (an automated critical gate keeps flipping it back; it holds on Copilot's explicit-flag finding, which the author declined with reasoning). Merges cleanly onto dev. Review posted (<https://github.com/music-assistant/server/pull/7172#pullrequestreview-5674816356>): 1 requested change, add tests for `generate_share_link` (URL format, default base URL) and negative cases for `is_valid_provider_link` (`http://`, lookalike host such as `open.spotify.com.evil.com`, userinfo). Still open from earlier reviews, not repeated: private strict ISRC check `_isrc_candidate_corroborated` (`resolver.py:229`) beside the core one, and the per-service host tables in `links.py:11-43` (OzGav, needs a maintainer decision). The Deezer/Apple/YouTube Music lookups and the private matcher are gone. GPT: both findings rejected (import drops the ISRC deliberately; explicitness already raised by Copilot). Gemini: 4 minors confirmed. Minor, not posted: stale comment `__init__.py:71`, wrong docstring `__init__.py:405` ("no provider links"), pass-through wrappers `__init__.py:474-481`, `compare_track_artist_credits` placed among private helpers in `compare.py`, `share_base_url` with trailing `/` gives `//#` (`__init__.py:162`), preview errors without `translation_key` (`__init__.py:190-244`), no `limit` cap on preview (`__init__.py:185`), duplicated TrackStub-to-payload copy, `# -----` banners, one-line docstrings without `:param:`. Test-side minor: `test_trailing_pipe_corrupts_m3u_metadata_on_builtin_rewrite` pins a core bug, the importer test stubs `enrich_provider_mappings`, and several error paths are untested.

**Update 2026-10-27T18:34Z:** Head 8c84d38, 58 commits behind dev, CI green. Review posted (<https://github.com/music-assistant/server/pull/7172#pullrequestreview-5672499784>): 1 requested change, test-only wrappers in `__init__.py:443-469`. Already raised by OzGav, so not posted: the ISRC rules layered on core matching (`resolver.py:221/229`; Gemini's problem on the same lines counts once) and the hard-coded host tables in `links.py`. Not posted, for the team: `manifest.json` has no `documentation`, `stage` or icon and the codeowner is the generic `@music-assistant` (unchecked against the manifest rules); minor: duplicated TrackStub-to-payload conversion, repeated validation in `payload.py`, deprecated `library_matching=True`, a base URL ending in `/` gives `//#`, stale comment at `__init__.py:71`, `compare_track_artist_credits` public among private helpers, re-sharing an imported playlist loses metadata for unresolved entries (Copilot too); in `test_share_provider.py`: L430 passes without the version check (add `duration=218`), L1290 and L1474 overlap, the file is 1857 lines of repeated builders, a `||` in a track title fails the whole import (maintainer to confirm).


**Author:** dmoo500 · **CI:** green · **Head:** `f15955b` · 54 commits behind dev, merges cleanly · +2924/−1, 10 files

**Summary**
New `share_provider` plugin: provider-independent share links for tracks, albums, artists and playlists, a read-only playlist preview and a confirmed M3U import. The move to core matching and the removal of the Deezer/iTunes lookups address most of OzGav's separation-of-concerns points. Copilot's latest review has no open issues.

**Human reviews:** OzGav (maintainer) commented on 2026-10-26 ([comment](https://github.com/music-assistant/server/pull/7172#issuecomment-6418217269)) and agreed the plan on 22:41Z (keep M3U, use core matching, drop service-specific code); no reply since the new commits. Still open for maintainers: whether the host tables in `links.py` (six services, artwork CDNs) are acceptable, where the landing page is hosted, and an end-to-end test with frontend#3040. Earlier points are addressed. **Backlog/spec:** none linked.

**Feedback posted:** [review](https://github.com/music-assistant/server/pull/7172#pullrequestreview-5670894441) with 3 requested changes (inline).

**Team only:** Claude: 0 critical, 2 problems, 8 minor. Copilot on head: no open issues. GPT: 1 problem, confirmed (`resolver.py:161`, same item from two providers is ambiguous).
- problem (posted): `resolver.py:189` ISRC corroboration on every core match.
- problem (posted): `payload.py:106-108` unknown provider ref or art host rejects the whole link.
- problem (posted, GPT confirmed): `resolver.py:161` / `168` ambiguity per provider rather than per identity.
- minor: `__init__.py:70` stale comment about the removed enrichment; `:390` docstring says "(no provider links)"; `:1-10` module docstring omits albums.
- minor: `__init__.py:408` stubs serialize an empty `provider_refs`; use `build_provider_refs(track) or None`.
- minor: `__init__.py:161` trailing slash in the base URL gives `//#`; `.rstrip("/")`.
- minor: `__init__.py:188-195` preview raises without `translation_key` while import translates the same errors; `:432-458` pass-through wrappers exist only for tests; `:218-230` and `:295-307` duplicate TrackStub to SharePayload conversion.
- minor (tests): `test_share_provider.py:427-446` lacks `duration` so it does not test the version check; `test_import_matching.py:575-660` and `test_share_provider.py:1162-1192`, `1303-1323` test core behaviour; 1637-line test file calls private methods.
- minor: `strings.json` description differs from `manifest.json`.

**Update 2026-10-29T10:45:26Z:** New head 4b02b34 removes the share-side ISRC corroboration as requested (responder confirmed in [comments](https://github.com/music-assistant/server/pull/7172#issuecomment)); CI green. Minor, not posted: rename `compare_track_artist_credits` is now unneeded churn (compare.py:1245); test_share_resolution.py:414 stubs LOOSE where core rates LIKELY and duplicates another test; stale comment at __init__.py:71; `base_url` trailing slash gives `//#` at __init__.py:163; wrappers into private resolver methods (__init__.py:474-481). Open: OzGav's host-table point (author asked if the lists are acceptable), landing page domain and repo transfer. GPT's album-dedup point rejected as speculative.

</details>


<details><summary>[server#7204 Report Plex playback in Plex for players without Plex Connect](https://github.com/music-assistant/server/pull/7204) `L` `draft` `no GPT review` · almost ready · waiting for author</summary>

Moves Plex timeline reporting into a new `PlexPlaybackReporter` in the Plex provider so every player shows up in Plex Now Playing/history; Plex Connect only hands over play-queue params. Clean merge, ruff and 288 plex tests pass, no migration needed, no usage-policy concern.

- **Human reviews:** none. Maintainer question: reporting is now always on for every player (browser players included) with no opt-out.
- **Posted:** [review](https://github.com/music-assistant/server/pull/7204#pullrequestreview-5644433648) (no requested changes).
- **Team only:** Copilot (17:44Z, head): two high points. `playback_reporter.py:203` preloaded stream reported: rejected, `_seen_timeline` only reads `queue.current_item`. `playback_reporter.py:242` failed pause/stop report treated as delivered: confirmed minor, only a transient connection failure loses one update and the code comment says it is deliberate. GPT: failed (401). Minor findings:
  1. `playback_reporter.py:126`: `_run` ends on an unexpected exception, so reporting stays off until reload.
  2. `plex/__init__.py:444`: `stop()` sends no "stopped" for open sessions.
  3. `playback_reporter.py:160,188,218` and `plex_connect/timeline.py:234`: private docstrings too long.

```
[!NOTE]
This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

In `_run`, only `_send` catches errors, and only Plex API/request ones. Any other exception ends the task and reporting stays off for every player until the provider reloads. Wrapping `_report_queues()` in a `try/except Exception` with a debug log would keep it alive.
```

</details>

<details><summary>[frontend#3049 Rework the player options page and list it in the fullscreen settings menu](https://github.com/music-assistant/frontend/pull/3049) `M` `no GPT review` · ready to merge · needs maintainer attention</summary>

Moves the player options page to shadcn-vue and restores the Options entry in the fullscreen settings menu; fixes keystroke sends, string numbers, the 0-minimum slider and the double toast. Follows the repo standards; clean merge; type check, lint and full tests pass; screenshots now in the body.

- **Human reviews:** fmunkes answered Copilot's two points (control-only access out of scope; no toast for connection loss); all 3 points addressed.
- **Posted:** [review](https://github.com/music-assistant/frontend/pull/3049#pullrequestreview-5644433751) (no requested changes).
- **Team only:** Copilot approval recommended, no open issues. GPT: failed (401). Minor: `tests/helpers/player_menu_items.test.ts:291` no test covers a player without options; suggested test: "leaves the options shortcut out for a player without options" asserting `settings.category.options` is not in the submenu.

</details>

<details><summary>[server#7202 Play Apple Music purchases that Apple still sells](https://github.com/music-assistant/server/pull/7202) `M` `no GPT review` `open maintainer point` · not ready yet · waiting for author</summary>

Library sync promotes purchased tracks that Apple still sells (one batched catalog lookup per window); library items with a key server take the Widevine path, and the licence request uses webPlayback's `songId` as `adamId`. 6 files (+290/−18), merges cleanly, CI green. Plays only what the user's account owns, nothing stored: no usage-policy issue. Copilot review requested this run (accepted).

**Human reviews:** OzGav's [AI-policy comment](https://github.com/music-assistant/server/pull/7202#issuecomment-6399905490), no reply from the author: open, 0 addressed.

**Feedback posted:** [review](https://github.com/music-assistant/server/pull/7202#pullrequestreview-5644160977) with 2 requested changes and one inline suggestion.

**Review per model:** Claude: 0 critical, 2 problems (posted), 4 minor. GPT: failed (Copilot CLI token invalid, 401).

Problems (posted): (1) `library.py` L490-493 `_resolve_purchased_ids` catches only `MediaNotFoundError`, so a rate limit aborts the sync; (2) after #7203, `music/refresh_item` hides purchases again.

Minor (not posted):
- `streaming.py` L70-74: library items are now classified by whether a key server exists, not by ID form; confirm uploads / iTunes Match tracks still play as HTTP.
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Question: library items are now sent down the Widevine path whenever webPlayback returns an `hls-key-server-url`. Does an uploaded or iTunes Match track still play as plain HTTP, i.e. does webPlayback send no key server URL for those?
```
- Docstrings: `_resolve_purchased_ids` (L470-486), `_promote_purchase` (L504-514), `_get_decryption_key`, `_get_license` gained long docstrings / `:param:` lists on private methods.
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Private methods get a one-line docstring without a parameter list; the measurements in `_resolve_purchased_ids` fit better in the PR description.
```
- Comments: `_is_available` docstring rewritten with a library-manager cross reference (parsers.py L431-447); the 4-line comment at streaming.py L149-152 could be 1-2 lines.
</details>

<details><summary>[server#7201 Stop album and track refreshes from renaming shared artists](https://github.com/music-assistant/server/pull/7201) `M` `no GPT review` `behind dev` · ready to merge · needs maintainer attention</summary>

Album and track refreshes no longer rename existing library artists: a shared helper `_get_library_artist_id` looks the artist up by provider id or match and only adds missing mappings and id types. 4 files (+238/−48, ~70 lines of code), 7 new tests, no existing test edited, CI green, merges cleanly, Copilot (head 7dc1911): approval recommended, earlier CRITICAL fixed. Maintainer-authored (OzGav): needs another maintainer; not auto-approvable (controllers).

**Human reviews:** none besides the author's reply to Copilot. 0 open, 1 addressed.

**Feedback posted:** [review](https://github.com/music-assistant/server/pull/7201#pullrequestreview-5644161268), no requested changes. GPT: failed (Copilot CLI token invalid, 401).

Minor (not posted):
- `base.py` L3696: `_add_new_artist_ids` saves via `update_item_in_library`, which clears artwork caches and fires events on every new mapping; `_update_library_item` would avoid that churn.
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Minor: `_add_new_artist_ids` goes through `update_item_in_library`, the user-edit path, which drops cached artwork and calls `on_item_updated` on every provider just because a mapping was added. Calling `_update_library_item` (plus the event) would avoid that churn.
```
- The helpers are artist-specific but live on `MediaControllerBase` and call the private `artists._get_library_item_by_match`; a public method on `ArtistsController` would fit better.
- The new-artist path matches twice more inside `add_item_to_library` (low impact).
- Private docstring at L3657-3663 is 5 lines of internals.
</details>

<details><summary>[server#7081 Party: add configurable number of votes required to skip a song](https://github.com/music-assistant/server/pull/7081) `L` · not ready yet · waiting for author</summary>

**Author:** martinbuergi (first-time contributor) · **CI:** green · **Head:** `27d3a9b` (unchanged) · +655/−19, 4 files · merges cleanly, 164 commits behind dev · `behind dev`

**Summary**
Adds the advanced `skip_votes_required` entry (1-50, default 1) to the Party plugin; `party/skip` records one vote per guest token for the playing item and skips at the threshold. At 10:41Z MarvinSchenkel asked for a redesign: store the ledger on the queue item (`extra_attributes["party_skip_voters"]` next to `party_skip_votes`), drop the plugin-side state, listener, locks and `_has_next_track` (target about 60 lines plus tests), and accept that `next()` does nothing on the last track. The proposal holds up against the code (`next()` sets `current_item` before its first await, so the existing `queue_item_id` check rejects late votes). Frontend#3014 has to change with it (drops `no_next_track`).

**Human reviews:** MarvinSchenkel: late-vote point addressed in 9357d1e; **open, waits on the author:** [redesign request](https://github.com/music-assistant/server/pull/7081#issuecomment-6466876776). No approvals. **Backlog/spec:** none linked. **Feedback posted:** [earlier review on 27d3a9b](https://github.com/music-assistant/server/pull/7081#pullrequestreview-5644161296); no new post, the head is unchanged.

**Team only**
- Copilot: approval recommended on the head. GPT and Gemini (now both ok): one minor each, confirmed: private-method docstrings (`_get_voter_id` 1145, `_has_next_track` 1173, `_remove_stale_skip_tally` 1205, and others) are multi-line with params; most go away with the redesign.
- Observation: with repeat-all on a multi-item queue an item keeps its `queue_item_id` when the queue wraps, so a partial ledger could return; rare in party use.

</details>

<details><summary>[frontend#3014 Party: show skip vote progress on the guest page and dashboard](https://github.com/music-assistant/frontend/pull/3014) `L` · ready to merge · needs maintainer attention 🔴 9d</summary>

**Update 13:38Z:** Copilot reviewed head 4a25ff3 (approval recommended, no open issues). GPT problem rejected: server#7081 is additive and must merge together with this PR; the schema-version bump belongs with that server release. Minor: PartyGuestView.vue:508 check order, duplicated comment PartyQueueSection.vue:121. Review already posted on this head.


**Author:** martinbuergi (FIRST_TIME_CONTRIBUTOR) · **CI:** All green on head: Lint, Test shards 1-4, Build, Verify, Test and Lint (auto-approve skipped). · **Head:** `4a25ff3` · merges cleanly, 11 commits behind main (merges cleanly) · **Attention since:** 2026-10-18T12:41:17Z · (re-requested 12:50Z, accepted) · Copilot re-requested on the new head (12:50Z, accepted); merge together with server#7081

**Summary**
Shows skip vote progress (Skip n/m) on the guest page and a vote badge on the dashboard's current track. New head 4a25ff31 (1 commit since 1da4b13b) removes the no_next_track / canRetrySkip retry state and its tests, matching server#7081's current head (e510bea5), which no longer returns no_next_track and drops votes when a skip goes through. The guest flow is simpler now, and the frontend contract matches the server exactly. No confirmed problems from any source; CI green; screenshots present. Merge together with server#7081, which is still open.

**Human reviews:** none. **Open points:** no open points. **Addressed:** 4. **Backlog/spec:** none linked.

"not applicable (no linked backlog issue)"
**Feedback posted:** [review on 4a25ff3](https://github.com/music-assistant/frontend/pull/3014#pullrequestreview-5682831255).

**Team only**
- Copilot: not on head yet; None Retry eligibility lost after reload (comment 4371203677), left out by author → rejected
- GPT: ok
- Gemini: ok
- Own review: 0 critical, 0 problem, 1 minor.
  - minor `src/views/PartyGuestView.vue:518`: When enough votes land on the last track of the queue, the server returns skipped=true but next() does nothing (as when the host presses next), so the guest sees 'Song skipped!' while the song keeps playing. The commit chose this deliberately, matching host behavior. Optional UX polish only.

Ready to post (minor, not posted):

```text
[!NOTE] (team to post if wanted) src/views/PartyGuestView.vue:518
Small UX note, no need to change it here: when the deciding vote lands on the last song of the queue, the server reports `skipped` but nothing actually skips, so guests see "Song skipped!" while the song keeps playing. Fine to keep if that's the intended match with the host's next button.
```

</details>

<details><summary>[server#7195 Raumfeld: show an app cast to a room's speaker as an external source](https://github.com/music-assistant/server/pull/7195) `M` `no GPT review` `open maintainer point` `draft` · not ready yet · draft</summary>

A Raumfeld room whose host plays nothing shows an app cast to its built-in Chromecast as an external source, with title, cover, state and controls, routed to the Chromecast output. New head 592dd59 fixes the earlier problem (stale Spotify Connect flag blocking the cast fallback, now with a test) and drops the Chromecast hunks that belong to #7196. Merges cleanly (416 additions, 3 deletions in the Raumfeld provider and its tests); CI green; no stored data.

**Open point (maintainer):** OzGav [asked](https://github.com/music-assistant/server/pull/7195#issuecomment-6398045066) that all of this go through the core players controller (a provider can't reference another), with the pause-instead-of-stop rule in the Chromecast provider, to be agreed with Marcel or Marvin first; he asked to hold this PR until then. Waiting on the author.

- **Human reviews:** OzGav (maintainer): the duplicated #7196 changes are fixed in the new head (addressed); the provider-vs-core point above is open, waiting on the author. Simanias (author) replied. **Copilot:** review requested for the new head (pending); its last review (1f48268) had one open point, now fixed. **GPT:** failed (token 401).
- **Posted feedback:** [review](https://github.com/music-assistant/server/pull/7195#pullrequestreview-5643422890), only points to OzGav's open question.
- **Claude:** 0 critical, 0 problems on the current code; the design question above is the blocker. 1 minor (not posted): in `tests/providers/raumfeld/test_player.py` `test_a_play_during_the_poll_is_not_overwritten_by_cast_playback` repeats the whole patch block of `_poll_idle_room`; a parameter for the volume mock would remove the copy.
</details>


<details><summary>[server#6268 Easier setup code copy option in setup flow for Tidal/Spotify/Audible music provider](https://github.com/music-assistant/server/pull/6268) `S` `behind dev` `no GPT review` · almost ready · needs maintainer attention</summary>

**Update 2026-10-28 (run 14:46Z):** Now a draft again: converted by OzGav at 00:59Z. Head unchanged; the author must mark it ready.

Adds an optional `copy_text` to setup flow form and external steps and sets it for the Tidal device code and the Spotify and Audible URLs, with tests. The pinned models (1.1.228) already has the field. No backlog item linked. CI green.

- **Human reviews:** OzGav's title and "will you progress" points and MarvinSchenkel's draft request are all addressed. 3 addressed, 0 open.
- **Feedback posted:** [review](https://github.com/music-assistant/server/pull/6268#pullrequestreview-5642088327), no requested changes.
- **Team only:** Claude: 0 problems, 2 minor (maintainer call whether `API_SCHEMA_VERSION` (`music_assistant/constants.py:57`) needs a bump; with frontend#2710 Audible's login URL and Spotify's callback URL show twice, once in the step text and once as copy row). Copilot: needs a closer look, 3 open: stale models pin claim (rejected: dev pins 1.1.228), frontend pin lacks `copy_text` (valid, release sequencing with frontend#2710), schema bump (see above). GPT: failed (401).
- Suggested next step: merge after or with frontend#2710 is released and the frontend pin is bumped.
</details>

<details><summary>[server#7191 Run tini as PID 1 so orphaned child processes are reaped](https://github.com/music-assistant/server/pull/7191) `S` `backport` `no GPT review` · ready to merge · needs maintainer attention</summary>

Installs tini and runs it with `-s` before the existing entrypoint, so orphaned Soloist crash-handler children are reaped (support#6873). Dockerfile only, merges cleanly, CI green. Likely cherry-picks onto stable.

- **Human reviews:** none.
- **Feedback posted:** [review](https://github.com/music-assistant/server/pull/7191#pullrequestreview-5641362733), no requested changes.
- **Reviews (team only):** Claude: no findings. Copilot: approval recommended; its one low point (shorten the description) rejected, the template is followed. GPT: failed (401).
- **Auto-approval:** not eligible (not a provider change, first-time contributor, no GPT review).

</details>

<details><summary>[frontend#3050 Offer sleep timers that stop at the end of the current item or chapter](https://github.com/music-assistant/frontend/pull/3050) `M` `no GPT review` · ready to merge · needs maintainer attention</summary>

Adds "End of track/episode/audiobook" and "End of chapter" to the sleep timer menu (only when the queue item has a duration, chapter entry only with chapters) and shows the waited-for end in the indicator while paused. Author fmunkes (maintainer), head `f842e48`, 17 files, +291/−19, CI green. Needs server#7209 (draft) and models#448 first.
- **Human reviews:** none besides the author's own replies; Copilot's three earlier points (older-server gate, toast, screenshots) are resolved on this head, the toast point was declined by the author for the existing presets too.
- **Feedback posted:** [review](https://github.com/music-assistant/frontend/pull/3050#pullrequestreview-5645111534), no requested changes.
- **Claude:** 0 problems, 2 minor (not posted). Copilot: needs a closer look (companion still draft), no open issues. GPT: failed (auth 401).
- **For maintainers:** (1) the new menu actions give no toast, as with the existing presets; (2) `MIN_SERVER_SCHEMA_VERSION` stays 96 while server#7209 bumps the schema to 100, so a previous stable server would reject the new `mode` argument. Ready-to-post comment if wanted:
```
Should MIN_SERVER_SCHEMA_VERSION be raised to 100 here? The previous stable server doesn't know the `mode` argument of players/sleep_timer/set, so the new menu entries would fail on it.
```

</details>

<details><summary>[models#448 Add sleep timer modes for the end of the current item or chapter](https://github.com/music-assistant/models/pull/448) `S` `no GPT review` · ready to merge · needs maintainer attention</summary>

Adds `SleepTimerMode` and the optional `Player.sleep_timer_mode`, with a test for the round trip, an unknown value and a payload without the key. Author fmunkes (maintainer), head `9f0ce69`, 3 files, +32/−0, merges cleanly, CI green.
- **Human reviews:** none.
- **Feedback posted:** [review](https://github.com/music-assistant/models/pull/448#pullrequestreview-5645111681), no requested changes.
- **Claude:** 0 findings. Copilot: approval recommended, no open issues. GPT: failed (auth 401).

</details>



<details><summary>[server#7206 Bump pytest-cov from 7.0.0 to 7.1.0](https://github.com/music-assistant/server/pull/7206) `S` `dependabot` · needs maintainer attention</summary>

Minor dev-dependency bump in `pyproject.toml`; changelog: consistent total coverage computation and sqlite3 ResourceWarning handling. CI green. Not auto-approved (not a provider-scoped change, not an owned package). No review posted.

</details>

<details><summary>[server#7207 Bump soco from 0.31.2 to 0.32.0](https://github.com/music-assistant/server/pull/7207) `S` `dependabot` · needs maintainer attention</summary>

Minor bump of soco in the `sonos_s1` manifest and `requirements_all.txt`. Release notes list fixes and additions (queue reordering, favorites write API, multi-port players, ZoneGroupState updates) and name no breaking change. CI green. Not auto-approved: manifest `requirements` change and `sonos` in the provider name. No review posted.

</details>

<details><summary>[server#7208 Bump fastmcp from 4.1.0 to 4.1.3](https://github.com/music-assistant/server/pull/7208) `S` `dependabot` · needs maintainer attention</summary>

Patch bump in `fastmcp_server/manifest.json` and `requirements_all.txt`; supersedes #7178. Release notes: certifi requirement raised after a CA incident, public-client OAuth, visibility and timeout fixes. CI green. Not auto-approved: manifest `requirements` change. No review posted.

</details>

<details><summary>[server#7163 Add a command to move several playlist tracks as one block](https://github.com/music-assistant/server/pull/7163) `L` `no GPT review` `spec 8/9` · almost ready · needs maintainer attention</summary>

**Attention since:** 2026-10-23T04:18:54Z · **Author:** apophisnow (maintainer) · **Head:** `81bc061` · CI green · merges cleanly (behind dev, no overlap) · 9 files, +773/−24 · touches `controllers/`, so not auto-approvable

**Summary**
Adds `music/playlists/move_playlist_tracks`. The default replays the block as single moves, builtin rewrites its M3U once, and two pure helpers carry the ordering, with an exhaustive test. New commits since the last review: provider works out "move to the end", shared block validation, and a "one move or removal at a time" guard that raises `ResourceBusyError`.

**Human reviews:** apophisnow (author) only, replies on the two Copilot threads. 0 open points, 2 addressed. Copilot reviewed head `81bc061`: approval recommended, no open issues.

**Posted feedback:** [review](https://github.com/music-assistant/server/pull/7163#pullrequestreview-5646478874) with one requested change: confirm the busy refusal on `move_playlist_track` and `remove_playlist_tracks` (`playlists.py:493`), and make sure the frontend handles a refused removal.

**Spec check:** [backlog#221](https://github.com/music-assistant/backlog/issues/221)

| Requirement | Result | Evidence |
|---|---|---|
| New endpoint taking an array of positions | met | `playlists.py:543`, `LIBRARY_WRITE` |
| Moved tracks keep their order | met | `helpers/playlists.py:662`, block-move tests |
| Gated on `PLAYLIST_TRACKS_MOVE` | met | `_get_reorderable_playlist`, refusal test |
| 1-based positions, `to_position` is block start | met | `validate_playlist_block_move` |
| Cache refreshes after a move, also on partial failure | met | `playlists.py:578-586`, tests |
| Providers map to their own API | met | `music_provider.py:683`, builtin, Tidal in server#7162 |
| Smart/dynamic/system playlists read-only | met | `is_editable` check |
| Add and remove work as they do now | partly met | remove now refuses while another edit is busy |
| Drag handle, Apple Music/Nicovideo/QQ/YouSee left out | not applicable | frontend#3038 |

**Team only:** Claude: 0 problems, 2 minor. GPT: failed (token 401), `no GPT review`.
- minor: private methods `_get_reorderable_playlist`, `_ensure_order_idle`, `_moving_order` (`playlists.py:2146`, `:2169`, `:2192`) have multi-line docstrings with param lists.
```
Private method docstrings should be one line, without :param:/:raises: lists.
```
- minor: the comment at `playlists.py:493` is cryptic.
```
# refuse instead of queueing: positions go stale once another edit changes the order
```

**Suggested fix:** shorten the three docstrings and either keep the old queueing for single moves and removals or confirm the refusal with a maintainer; make the frontend remove action show a toast on `ResourceBusyError`.

```
Repo music-assistant/server, PR 7163, branch of apophisnow's move_playlist_tracks. In music_assistant/controllers/music/media/playlists.py, move_playlist_track and remove_playlist_tracks now raise ResourceBusyError while another move/removal of the same playlist runs (line ~493). Backlog#221 says add and remove work as they do now. Decide: restore queueing for those two commands or get a maintainer OK, and make sure frontend ItemContextMenu.vue (removePlaylistTracks) shows a toast.error on the error. Test: pytest tests/controllers/music/test_playlist_move.py tests/integration/test_playlist_move_e2e.py.
```
</details>

<details><summary>[frontend#3035 Share provider links and metadata from item menus](https://github.com/music-assistant/frontend/pull/3035) `XL` `no GPT review` `behind main` `open maintainer point` `open point` · almost ready · needs maintainer attention</summary>

**Update 2026-10-27T12:50Z:** re-reviewed head `aa7a82b`; verdict almost ready, needs maintainer attention since 2026-10-25T09:00:03Z. GPT: failed (Copilot CLI 401), so `no GPT review` and no auto-approval. Copilot on head: no. Feedback: no new review posted (head already reviewed by Bot-MArley).

Adds a Share entry (copy link/text on desktop, native share sheet on mobile) to item, queue-item and fullscreen-player menus via a new server command music/share_item; raises MIN_SERVER_SCHEMA_VERSION to 100. Code is clean, tests are thorough, CI green, merges cleanly (21 commits behind main). Blocked on dependencies: server#7173 is still a draft (server dev is at schema 99) and models#447 is open, so merging now would lock out every current server. @OzGav asked about overlap with the competing frontend#3040 (dmoo500, + server#7172); the author left the choice to the team. Next move: maintainers pick an implementation. Only minor items (orphaned translation keys, small unrelated churn, magic strings, heavy race-guard logic).

Minor (team only, not posted):
- `src/translations/en.json:1027`: `tooltip.open_provider_link` is no longer used anywhere after ProviderDetails.vue switched to `provider_links.open_on`; drop the orphaned key. `provider_links.load_failed` (en.json:1561) is added but never used since the error toast was removed.
- `src/components/ProviderDetails.vue:61`: Changing the provider-link tooltip/menu label to "Open on {provider}" is unrelated to sharing; consider a separate PR to keep this one single-purpose.
- `src/layouts/default/PlayerOSD/Player.vue:156`: Only removes a blank line (and Player.test.ts adds an unused curQueueItem reset); unrelated churn.
- `src/composables/useItemSharing.ts:148`: `["authenticated", "initialized"]` are magic strings; use `ConnectionState.AUTHENTICATED` / `ConnectionState.INITIALIZED`.
- `src/composables/useItemSharing.ts:70`: KISS: generation counters, context snapshots and re-checking scope/user/connection at click time (with getters that mutate state while rendering) is a lot of machinery for a share button; a single request token per prepare() would cover stale responses. Scope revocation while a menu is open isn't a realistic case.


**Suggested fix:**
```diff
```diff
--- a/src/composables/useItemSharing.ts
+++ b/src/composables/useItemSharing.ts
@@
-import api from "@/plugins/api";
+import api, { ConnectionState } from "@/plugins/api";
@@ function hasShareAccess(): boolean {
   return (
     authManager.hasScope(Scope.LIBRARY_READ) &&
-    ["authenticated", "initialized"].includes(api.state?.value)
+    [ConnectionState.AUTHENTICATED, ConnectionState.INITIALIZED].includes(
+      api.state?.value,
+    )
   );
 }
--- a/src/translations/en.json
+++ b/src/translations/en.json
@@
-        "open_provider_link": "Open this item on the music source's website",
@@
-        "load_failed": "Failed to load sharing details",
```
```

**Prompt for a new Claude Code session:**
```
Repo music-assistant/frontend, PR #3035 (branch feat/provider-link-sharing on jetersen/frontend). Optional minor cleanups only; the PR is blocked on server#7173 and on a maintainer choosing between it and frontend#3040. 1) In src/composables/useItemSharing.ts hasShareAccess(), replace the strings 'authenticated'/'initialized' with ConnectionState.AUTHENTICATED/INITIALIZED (exported from src/plugins/api/index.ts; check how other files import it). 2) In src/translations/en.json remove the now-unused tooltip.open_provider_link and provider_links.load_failed keys (grep src and tests first to confirm no use). 3) Revert the blank-line-only change in src/layouts/default/PlayerOSD/Player.vue. Then run pnpm exec vue-tsc --noEmit, pnpm lint:check and pnpm test:run.
```


**Update 2026-10-25T09:00Z:** the author replied to OzGav's question about frontend#3040 (went off mobile-app#1240; could merge the work or pick either). OzGav's decision is open. The review below is unchanged for head `aa7a82b`.

**Update 2026-10-24T11:31Z:** head `732856a` (3 commits ahead, 1 behind main, merges cleanly, CI all green). Adds Share to the item, queue-item and fullscreen-player menus on the server `music/share_item` command; raises `MIN_SERVER_SCHEMA_VERSION` 96 → 100. The earlier problem (error toast when a menu merely opens) is fixed and covered by tests. 0 critical, 0 problems, 4 minor. **Do not merge before server#7173 (draft, API schema 100) and models#447.** Copilot: the request on this head did not appear on the timeline, still waiting. GPT: failed (401). Human reviews: none. Feedback posted: [review](https://github.com/music-assistant/frontend/pull/3035) on 732856a, no requested changes.

Minor, for the team (not posted):

1. `src/translations/en.json`, `provider_links.load_failed` is unused now.
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

`provider_links.load_failed` is no longer used since the lookup failure is silent, could you drop it?
```
2. `src/translations/en.json`, `tooltip.open_provider_link` has no remaining users.
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

`tooltip.open_provider_link` has no users left after switching to `provider_links.open_on`, so it can be removed from en.json.
```
3. `src/composables/useItemSharing.ts` (~L321): string literals instead of the `ConnectionState` enum.
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Could you use the `ConnectionState` enum (`AUTHENTICATED`, `INITIALIZED`) instead of the string literals here?
```
4. `src/layouts/default/PlayerOSD/Player.vue:157`: unrelated blank-line removal.
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

This blank-line removal in Player.vue is unrelated, please drop the file from the PR.
```

**Review per model:** Claude: as above. Copilot: pending. GPT: failed (Copilot CLI 401).

**Earlier updates (head 3316646):** rewritten onto the server sharing API; first review posted [here](https://github.com/music-assistant/frontend/pull/3035#pullrequestreview-5635203765).
- **Update 12:39Z:** new head aa7a82b (invalidates stale sharing requests/actions); [new review](https://github.com/music-assistant/frontend/pull/3035#pullrequestreview-5638263407), no requested changes; CI green, behind main by one translations commit, merges cleanly. GPT failed (401). Copilot re-requested; the request did not show on the timeline (still no Copilot review on this PR). Minor: (1) `useItemSharing.ts:66-95` ~80 lines of race machinery with side-effecting getters, the generation guard alone would do; (2) `useItemSharing.ts:75-77` compares `store.currentUser` by identity, which is replaced on each `PROVIDERS_UPDATED`, so Share can vanish while a menu is open, compare `user_id`; (3) unused strings `provider_links.load_failed` and `tooltip.open_provider_link` in en.json; (4) unrelated blank-line deletion in `PlayerOSD/Player.vue:157`.
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

`store.currentUser` is replaced with a new object on every providers refresh, so this identity check can invalidate the menu for the same user. Comparing `user_id` avoids that.
```

</details>

<details><summary>[server#7142 Auracast Provider](https://github.com/music-assistant/server/pull/7142) `XL` `draft` · not ready yet · waiting for author</summary>

**Author:** Yagoor (first-time contributor) · **Head:** `829b144e` · **Update 21:32Z:** Copilot reviewed this head at 20:43Z (8 CRITICAL, 3 PROBLEM: missing config validators, queue resume before the player is re-registered, ISO broadcaster feature check, no elapsed-time anchor, stream-task teardown race, EOF not drained, probing the busy UART, baud rate asked after discovery, output filters ignored, pause ignored mid-chunk, stale setup data winning) and the critical gate converted the PR to draft at 20:48Z; most overlap my findings below. Verdict unchanged · **CI:** green · merges cleanly onto dev, not behind

**Summary**

New provider that broadcasts MA's PCM stream as an LE Audio (Auracast) broadcast through a UART Bluetooth controller, using `bumble` and `lc3py`. 15 files, +1595; whole diff read in two parts, 25 tests pass locally, ruff/mypy clean, no usage-policy issue (no provider audio exposed). The problems are in the setup flow, config handling and the playback lifecycle. The `lc3py @ git+https://github.com/google/liblc3.git@v1.1.3` requirement needs a maintainer decision (git-sourced, native build, no PyPI aarch64 wheel; Dockerfile already has a TODO to remove git/compilers). Copilot had not reviewed; Bot-MArley requested it at 20:34Z (accepted). Not auto-approvable: first-time contributor, adds requirements, XL.

**Copilot:** reviewed 829b144 at 20:43Z (8 CRITICAL, 3 PROBLEM, see the update above); requested 20:34:37Z by Bot-MArley.

**GPT review** (2 problems, both confirmed)

1. **problem, confirmed** ([setup_flow.py:54](https://github.com/music-assistant/server/blob/829b144e18117701e91a460f06a83b454b123c61/music_assistant/providers/auracast/setup_flow.py#L54)): reconfigure probes every serial port, including the one the running player is broadcasting on (a second HCI transport, power on/off).

````
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Reconfiguring probes the controller even while the player is broadcasting on it. Could you reuse the known capabilities or release the controller before probing?
````

2. **problem, confirmed** ([broadcaster.py:270](https://github.com/music-assistant/server/blob/829b144e18117701e91a460f06a83b454b123c61/music_assistant/providers/auracast/broadcaster.py#L270)): `_validate_controller` only checks LE Periodic Advertising; a BT 5.0 controller can have that without isochronous broadcasting, so setup accepts controllers where `create_big` fails on every play.

````
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

`_validate_controller` only checks LE Periodic Advertising support. Could you also check isochronous broadcaster support, so controllers that can't run `create_big` are rejected in setup?
````

**Claude review** (0 critical, 8 problems, 12 minor)

1. **problem**, [__init__.py:80](https://github.com/music-assistant/server/blob/829b144e18117701e91a460f06a83b454b123c61/music_assistant/providers/auracast/__init__.py#L80): `update_config` awaits the reload and then resumes the queue, but the player only returns later in the post-load discovery task, so the resume hits a missing queue/player and the settings save errors. The base `update_config` already reloads; remove the override.

````
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

`update_config` resumes the queue right after the reload, but the player is only registered again later by discovery, so the resume fails and saving a setting while playing shows an error. Could you drop the override? The base class reloads on changes and the player's `on_unload` stops playback.
````

2. **problem**, [__init__.py:68](https://github.com/music-assistant/server/blob/829b144e18117701e91a460f06a83b454b123c61/music_assistant/providers/auracast/__init__.py#L68): the `manufacturer_data` entry has no `validate=`, so an invalid value typed in provider settings makes `AuracastPlayer.__init__` raise in `discover_players` and the provider loads without a player.

````
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

The `manufacturer_data` config entry has no validation, so a bad value typed in settings makes the player fail to load. Could you add `validate=` (and one for the baudrate) here as well?
````

3. **problem**, [player.py:110](https://github.com/music-assistant/server/blob/829b144e18117701e91a460f06a83b454b123c61/music_assistant/providers/auracast/player.py#L110): every `play_media` tears down and rebuilds the broadcast (controller power cycle, new random static address), so receivers lose sync on every skip. Keep the broadcaster running until stop/unload with a stable address.

````
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Each `play_media` rebuilds the whole broadcast with a new random address, so receivers drop out on every track change. Could you keep the broadcaster running across `play_media` and tear it down only on stop/power-off/unload, with a stable address per instance?
````

4. **problem**, [player.py:222](https://github.com/music-assistant/server/blob/829b144e18117701e91a460f06a83b454b123c61/music_assistant/providers/auracast/player.py#L222): `_apply_volume` is a pure-Python loop over ~96k samples/s on the event loop; numpy is already a core dependency.

````
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

`_apply_volume` loops over every sample in Python (about 96k per second). Could you use numpy (`np.frombuffer(pcm, '<i2')`, scale, `astype`) instead?
````

5. **problem**, [setup_flow.py:52](https://github.com/music-assistant/server/blob/829b144e18117701e91a460f06a83b454b123c61/music_assistant/providers/auracast/setup_flow.py#L52): the same keys live in `setup_data` and `values`, and the merge lets the stale `setup_data` win, so reconfigure shows an old broadcast name and overwrites a later edit. Keep only setup-only data (port, `_controller_stack`) in `setup_data`.

````
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

`serial_port`, `broadcast_name`, `manufacturer_data` and `baudrate` are stored in both `setup_data` and `values`, and the merge `{**values, **setup_data}` lets the stale copy win (rename the broadcast in settings, then reconfigure: the form shows the old name and overwrites your edit). Could you keep only setup-only data in `setup_data` and leave the others as normal config entries?
````

6. **problem**, [setup_flow.py:124](https://github.com/music-assistant/server/blob/829b144e18117701e91a460f06a83b454b123c61/music_assistant/providers/auracast/setup_flow.py#L124): setup opens every serial port at 1 Mbaud and sends HCI reset/power traffic (up to 8 s per port); on HA installs this can hit in-use Zigbee/Z-Wave sticks. List ports, let the user pick one, and probe only that port.

````
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Setup probes every serial port on the host, which can disturb ports used by ZHA/zigbee2mqtt and can take long with several ports. Could you list the ports (`list_ports.comports()`), let the user choose, and probe only the selected one?
````

7. **problem**, [__init__.py:55](https://github.com/music-assistant/server/blob/829b144e18117701e91a460f06a83b454b123c61/music_assistant/providers/auracast/__init__.py#L55): `baudrate` is a free-text STRING entry, so `int(...)` raises `ValueError` on e.g. `"1M"` and breaks reconfigure and the settings page. Make it `INTEGER` with a range (changing the type after release would need a migration).

````
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

`baudrate` is a STRING entry, so a value like `1M` makes `int()` raise and breaks reconfigure and the settings page. Could you make it `ConfigEntryType.INTEGER` with a range now? Changing the type after release would need a migration.
````

8. **problem** (PR description): "New feature" is ticked instead of "New music/player/metadata/plugin provider", so the label and release notes are wrong; and `manifest.json` lacks `documentation` and `stage`.

````
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Could you tick only 'New music/player/metadata/plugin provider' in the PR description instead of 'New feature'? Also, `manifest.json` has no `documentation` link or `stage` (alpha/beta would fit a new hardware-specific provider).
````

9. **needs a maintainer decision**: the `lc3py @ git+...liblc3.git@v1.1.3` requirement (see summary).
10. **minor**: hard-coded macOS default `"/dev/cu.usbmodem112301"` (`__init__.py:36`, `player.py:87`); `default_value` built from `get_setup_value`; redundant `unload` override; three identical except branches in `broadcaster.py:193-203`; unused `sample_rate`/`frame_duration_us` fields; needless `async` on `_read_controller_stack`; `manufacturer = "Bluetooth SIG"`; undeclared `pyserial` dependency; dead `_validate_baudrate`; `except BaseException` + `isinstance` in `run_setup`; missing `strings.json` step title/description and `translation_key` for the "no controller" error; magic `timeout=8`.

**Prompt for a new Claude Code session**

```
Repo music-assistant/server, PR #7142 (Yagoor, head 829b144, base dev), provider music_assistant/providers/auracast. Fix: (1) remove the update_config and unload overrides in __init__.py; (2) validate manufacturer_data and make baudrate an INTEGER entry with a range, drop _validate_baudrate; (3) keep the broadcaster running across play_media with a stable address, stop only on stop/unload; (4) numpy for _apply_volume; (5) setup flow: keep only setup-only data in setup_data, list serial ports and probe only the chosen one, do not probe the port a running player uses, and check isochronous broadcaster support in _validate_controller; (6) add documentation and stage to manifest.json and strings for the controller step. Test: pytest tests/providers/auracast, then pre-commit run --all-files.
```

</details>


<details><summary>[server#6940 Add a similar artists Autoplay mode](https://github.com/music-assistant/server/pull/6940) `L` · almost ready · needs maintainer attention</summary>

**Update 2026-10-27T23:32Z:** re-reviewed head `74ff959` (the author reverted the shuffle docs commit; GPT and Gemini no findings; CI green; merges cleanly). Our shuffle request is settled: docs and strings no longer promise shuffling, and the code plays the artist's tracks in the same order as playing that artist. No problems. [Review posted](https://github.com/music-assistant/server/pull/6940#pullrequestreview-5675893857), no requested changes. Our inline thread 4394991918 can be resolved by a maintainer. Waiting for @MarvinSchenkel's re-review (asked by the author on Oct 27).

- Minor, already raised by Copilot ([4335531927](https://github.com/music-assistant/server/pull/6940#discussion_r4335531927), author declined), `queue_loader.py:795`: "the same way as playing that artist" is not exact when the queue already has shuffle or Smart Shuffle on, since this refill drops `plays_albums`. Defensible, maintainer call.
- Minor, already raised by Copilot ([4333307177](https://github.com/music-assistant/server/pull/6940#discussion_r4333307177), author declined with a reason), `autoplay.py:177`: queued artists are excluded by name only.


**Update 2026-10-27T22:32Z:** re-reviewed head `a3e7d07`. New commits: docs/strings now say that with shuffle on the similar artist's tracks are shuffled into the queue (`1a91cafd`), plus a dev merge (clean, not behind). **Requested change posted** ([review](https://github.com/music-assistant/server/pull/6940#pullrequestreview-5675403029)): `_fill_autoplay_similar_artist` calls `load()` without `shuffle` ([queue_loader.py:795](https://github.com/music-assistant/server/blob/a3e7d07b6690b0980e7c8e1153f36ec2fec6d467/music_assistant/controllers/player_queues/queue_loader.py#L795)), so tracks stay in resolved order, contradicting the new wording. GPT and Gemini both raised it; confirmed (the other autoplay modes at lines 594/677/746 also skip `shuffle`, so the simplest fix may be to change the wording). The earlier Copilot shuffle thread is superseded by this. CI is red on `tests/providers/sendspin/test_dsp_channel_alignment.py` (not touched by the PR, passes on dev): re-run the pytest shard. Marvin's re-review is still pending.


**Update 2026-10-27T19:32Z:** re-reviewed head `8fe7fdf`.

**Summary:** Adds a `similar_artists` Autoplay mode. When the queue runs low it takes the last track's first artist (resolved to its library copy), lists that artist's similar artists, skips any whose name already appears in the queue, and queues the first one that loads through the normal artist resolver, so the "Items to select" and "Order to play an artist in" settings apply. Disliked tracks are left out. The option is greyed out when no music provider offers similar artists. The PR was scoped down as @MarvinSchenkel asked on Oct 20 ([comment](https://github.com/music-assistant/server/pull/6940#issuecomment-6293035925)). It merges cleanly into dev (92 commits behind), CI is green, and GPT and Gemini found nothing. No confirmed critical or problem findings.

**Human reviews**
- @MarvinSchenkel (team), [Oct 20](https://github.com/music-assistant/server/pull/6940#issuecomment-6293035925): scope down to the similar-artist step and use the existing artist resolver. **Addressed**: the PR now does exactly that. The author asked for a re-review on [Oct 27 08:50Z](https://github.com/music-assistant/server/pull/6940#issuecomment-6437564972), and Marvin hasn't re-reviewed yet.
- @OzGav (team), [Oct 14](https://github.com/music-assistant/server/pull/6940#issuecomment-6157966682): merge conflicts. **Addressed** (resolved, and it merges cleanly now).

**Copilot** (latest review [on head 8fe7fdf7](https://github.com/music-assistant/server/pull/6940#pullrequestreview-5598092011)): 1 open thread.
- [CRITICAL] [Smart Shuffle can reorder the album-ordered refill](https://github.com/music-assistant/server/pull/6940#discussion_r4335531927). **Rejected**: the author replied that Autoplay leaves shuffle alone. That matches `_apply_shuffle` (`controller.py:2255`), which only settles shuffle for PLAY/REPLACE, so a manual ADD of an artist into a shuffled queue gets the same reordering. The thread is still unresolved on GitHub.
- Earlier [name-only artist match](https://github.com/music-assistant/server/pull/6940#discussion_r4333307177): the author's reasoning holds, because library and provider copies have different IDs. Accepted as is.

**Findings**
- Claude: 1 minor
  - minor, [config.py:380-383](https://github.com/music-assistant/server/blob/8fe7fdf72cee696b16fa1f4e585d6a85c1a16bd0/music_assistant/controllers/player_queues/config.py#L380-L383): the option is only enabled when a *music* provider has `SIMILAR_ARTISTS`. For library artists, `similar_artists()` falls back to metadata providers (e.g. Last.fm Recommendations), so a local-files-only setup with Last.fm would work, but the option is greyed out. This is the same pattern as the existing `similar` check, so it's minor.
- Copilot: 1 critical (rejected, see above)
- GPT: none
- Gemini: none

Ready-to-post comment (minor, optional):
```
The similar artists option is greyed out unless a music provider supports SIMILAR_ARTISTS, but for library artists `similar_artists()` also falls back to metadata providers such as Last.fm Recommendations. A local-files setup with Last.fm could use this mode, so it might be worth also counting metadata providers with that feature here (non-blocking).
```

**Next step:** a maintainer re-reviews and merges, ideally @MarvinSchenkel since he asked for the rescope. Someone also needs to resolve the open Copilot shuffle thread, which is held by the critical-gate.
</details>


<details><summary>[server#6901 Add AI generated covers and descriptions to the Playlist Metadata provider](https://github.com/music-assistant/server/pull/6901) `XL` `behind dev` 🟡 5d `open maintainer point` · almost ready (reviewed on 62bc569) · needs maintainer attention</summary>

`XL` 🔴 10d `open maintainer point` · almost ready (reviewed on b03f776) · needs maintainer attention</summary>

**Update (2026-10-30T15:47Z run):** new head `b03f776` (3 commits since 62bc569, merged cleanly with dev, CI green). `a197dd2` moves the duplicated font lookup into `playlist_metadata/fonts.py` (`get_font`), imported by `__init__.py` and `ai.py`: the earlier [PROBLEM] is fixed (the responder confirmed in the thread). It also maps an HA image-download 429 to `RateLimited` with the Retry-After backoff (`hass/__init__.py`, test added), which is the point I had rejected as minor earlier; harmless. `b03f776` only types the header lookup for mypy. No new findings. GPT ok: one minor, confirmed (private helpers such as `_process` at `ai.py:846` have multi-line docstrings with `:param:` lists); it matches the earlier docstring minor. Second opinion ok: the same points as before (cross-provider access, AI_QUERY borrowed for images, size of ai.py, hand-rolled timers, setting count) which stay maintainer decisions on scope, not requested changes. Nothing new posted.


**Update 15:32Z:** new head `62bc569` (one commit, answering Copilot's last two points). `get_playlist_metadata` marks the playlist while it runs (`refreshing()`), and the worker's `_refresh_playlist` waits for those runs before applying a new cover or description; a preview style that finds the image engine unreachable or rate limited pauses it, and the other styles and later previews are skipped. Tests added; no deadlock path (the three `_refresh_playlist` callers run in the worker or hourly pass, not inside `get_playlist_metadata`). Copilot reviewed the head: no open issues, one 'previously missed' CRITICAL (`hass/__init__.py:732`, an HA image-download 429 is not mapped to `RateLimited`): **rejected**, the download is a local signed fetch from HA's media endpoint, which doesn't rate limit, and generation limits arrive on the `generate_image` service call; at most minor. GPT: failed (401). [Review posted](https://github.com/music-assistant/server/pull/6901#pullrequestreview-5654673243), no requested changes. Open for the maintainers: chrisuthe's HA 'use for AI services' question and whether to split this XL PR.

**Update 20:50Z:** out of draft again with head `055f1c1`. The two commits since 839144b only turn a failing image download into an outage or rate limit (HA and openai_compatible, `helpers.py:121-130`: 429 raises `RateLimited` with the Retry-After backoff, 408/5xx raises `ProviderUnavailableError`, the signed link stays out of the message); `ai.py` already handles both so the engine pauses. This answers Copilot's last open point; tests added. No new findings. Still open for the maintainers: chrisuthe's question on the HA "use for AI services" scope and whether to split the descriptions part out of this XL PR. Copilot has not reviewed 055f1c1 and the review request did not take effect. GPT failed again (auth 401).

**Update 05:31Z:** converted to draft with new head 05ea062 (superseded by the update above).

**Update 04:35Z:** new head 839144b (one commit, +193/-35 in `ai.py` and its tests). A rate-limited or unreachable text engine is now paused per engine (`image`/`text`) and also holds covers that need a concept (`_paused_for`), previews skip a paused text engine, and a cover or description already made is put back at once without using a slot of the hourly limit. This answers the two "previously missed" items in Copilot's review of 38e8b7a. No new problems found. GPT: 1 minor, confirmed (multi-line docstrings with param lists on private helpers; the three it cites predate this commit but the new `_pause_if_unreachable` and `_paused_for` do the same). Copilot requested on the new head at 04:35Z (accepted, on the timeline). CI not re-checked. Verdict unchanged: almost ready.

Optional comment for the minor finding:

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

The new private helpers `_pause_if_unreachable` and `_paused_for` (and `_queue_missing_cover` / `_queue_missing_description`) have multi-line docstrings with `:param:` lists or return notes. For private methods a one-line docstring is enough.
```

**Update 00:35Z:** new head 38e8b7a (one commit). A preview that is storing its reservation when the provider unloads now asks no text engine (checks `_stopped` after the reservation, and the description and renders are cancelled together on unload); this fixes the CRITICAL Copilot raised on 30be262, with a parametrized test. CI green. Copilot requested on the new head at 00:33Z (accepted, confirmed on timeline). GPT: 1 minor, confirmed (multi-line docstrings with param lists on private helpers such as `_record_failure`, `ai.py:978`). Verdict unchanged: almost ready (open design points for the maintainers).

**Update 15:31Z:** new head 30be262 (two small commits after afccae4). The AI cover is now returned in the metadata ahead of the playlist's other images instead of mutating `playlist.metadata.images` in place (this resolves Copilot's earlier 'not saved' finding); a test and a fake-reply fix accompany it. Copilot reviewed 30be262: no open issues, plus one 'previously missed' CRITICAL in unchanged code (`ai.py:1092`, a preview description can start a paid text request after unload). That needs the user to press Preview at the moment the provider unloads, so I rate it minor (an optional `_stopped` check). CI green. Verdict unchanged; chrisuthe's scope question below is still open. No GPT review.

**Update 13:32Z:** no new commit (head afccae4). chrisuthe (maintainer) commented at 12:47Z that HA providers (e.g. Frigate's integration) now offer a per-provider option for being used as an AI service, and asked whether to explore that too. It is a scope question for the maintainers (in scope or a follow-up PR), not a changes-requested review. Copilot's agentic review of afccae4 timed out, so the head has no valid Copilot review. Verdict and status unchanged.


**Author:** ryanmac8 · **Head:** `afccae4a` · **CI:** green (All check runs on afccae4 succeeded (lint, test, pytest 1-3/3, audit, provider-scope, CodSpeed); auto-approve, re-cut and back-sync were skipped. mergeable_state is 'blocked' because a required review) · **Attention since:** 2026-10-21T04:14:15Z

**Summary**

The head is the same as at the last triage (afccae4). The author answered all of Copilot's 2026-10-20 CRITICALs on 10-20/10-21. The OpenAI image path now asks for inline b64_json and only downloads links on the exact configured origin, with no redirects followed, and I confirmed this in code. The author also dropped the tracks.py stats change, as MarvinSchenkel asked. Copilot's partial Lite review of the head has 2 findings, both not valid. CI is green, the PR merges cleanly into dev (41 commits behind), and no migration is needed: only new config keys with defaults. The previous verdict still holds: almost ready, with only minor findings, and the next move is the maintainers'.

**Next move:** MarvinSchenkel/maintainers: decide on the open design points (image engines gated on AI_QUERY with no feature of their own; whether to split the descriptions part out of this XL PR) and review. The optional _get_font dedup can go in as one commit.

**Copilot:** Copilot's latest review (2026-10-21T05:32Z) covers the head afccae4, but at 'Lite' effort and with a warning that the full agentic review timed out, so it is a partial review. It resolves the 3 CRITICALs from the 2026-10-20 reviews of 89f3b14 (mDNS, scheme enforcement, preview cancel on unload). I checked those at head: the custom resolver is gone, links are only fetched from the exact configured scheme, host and port through mass.http_session with allow_redirects=False, and stop() cancels the preview renders while render() checks _stopped. It raises 2 new findings, both not valid: (1, High) the in-place AI cover might not be saved, but the enrichment caller stores the whole mutated playlist with overwrite=True; (2, Medium) the test read mock switches between body and b"" on purpose so one response can be reused. Neither is tagged CRITICAL, so the critical-gate left the PR ready for review.

**Questions for maintainers**

- Image engines have no ProviderFeature of their own and are collected from AI_QUERY plugins (helpers/plugin_engines.py get_image_engines; models/plugin.py). Should the models package get a separate image feature first, or is this OK for now?
- This XL PR (+5544) bundles AI covers, AI descriptions, a preview UI and image engines in two plugins. Should descriptions, or the hass/openai image engines, go in a separate PR?
- The author's 2026-10-20 question (inline-only vs link download) is answered by the author's own 10-21 change, which supports both with a strict same-origin download. A maintainer may still want to confirm that LiteLLM in front of BFL/fal.ai (CDN links) failing with a clear error is acceptable.

**Review** (Claude: 0 critical, 0 problem, 3 minor)

1. **minor** (Copilot), [music_assistant/providers/playlist_metadata/__init__.py](https://github.com/music-assistant/server/blob/afccae4a2887a51d87c45e0014ad8ad51e8cf242/music_assistant/providers/playlist_metadata/__init__.py#L238): Copilot (High, on afccae4): the AI cover is set on playlist.metadata.images in place and may not be returned, so it might not be saved. Assessed as not valid: the only caller, MetadataController._update_playlist_metadata (controllers/metadata/enrichment.py:~483), mutates the same Playlist object and stores it with update_item_in_library(..., overwrite=True), so in-place changes are persisted. The worker path goes through the same update_metadata(force_refresh=True). No change needed; the thread can be resolved.

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

I checked this one against the only caller. `_update_playlist_metadata` in `controllers/metadata/enrichment.py` passes in the library playlist, applies any returned metadata to it, and then stores that whole playlist with `update_item_in_library(..., overwrite=True)`, so the in-place cover is saved. No change is needed here and the thread can be resolved. (https://github.com/music-assistant/server/pull/6901/files)
```

2. **minor** (Copilot), [tests/providers/openai_compatible/test_provider.py](https://github.com/music-assistant/server/blob/afccae4a2887a51d87c45e0014ad8ad51e8cf242/tests/providers/openai_compatible/test_provider.py#L1046): Copilot (Medium, on afccae4): the `_json_response` read mock switches between body and b"" on each call. Assessed as not a real issue: the switching is on purpose (the inline comment says so), because some tests reuse one mock response for several requests, and `_read_limited` reads each response until b"" once. It can't hide a bug in the current code.

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

The switching in `_json_response` is on purpose: some tests reuse one fake response for several requests, and `_read_limited` reads each response once until it gets `b""`. A mock that returned the body only once would break those tests without catching anything new. No change needed here. (https://github.com/music-assistant/server/pull/6901/files)
```

3. **minor** (Claude), [music_assistant/providers/playlist_metadata/ai.py](https://github.com/music-assistant/server/blob/afccae4a2887a51d87c45e0014ad8ad51e8cf242/music_assistant/providers/playlist_metadata/ai.py#L1720): `_get_font` in ai.py copies the existing `_get_font` in playlist_metadata/__init__.py line for line (same font paths and fallback). Keep one copy, for example by importing it from .ai in __init__.py, which already imports from .ai.

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

`_get_font` in `ai.py` is a copy of the `_get_font` that already exists in `playlist_metadata/__init__.py`, with the same font paths and fallback. Could you keep only one? `__init__.py` already imports from `.ai`, so it can import the helper from there and drop its own copy. (https://github.com/music-assistant/server/pull/6901/files)
```

4. **minor** (Claude), [tests/providers/playlist_metadata/test_ai.py](https://github.com/music-assistant/server/blob/afccae4a2887a51d87c45e0014ad8ad51e8cf242/tests/providers/playlist_metadata/test_ai.py#L143): Test name `test_bold_prompt_matches_the_cronicle_script` (docstring: 'reproduces the original prompt') points at the author's private Cronicle script, which means nothing in this repo.

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

`test_bold_prompt_matches_the_cronicle_script` refers to a script that isn't part of this repo, so future readers won't know what it means. A name like `test_bold_prompt_is_built_from_the_preset` would say what the test checks. (https://github.com/music-assistant/server/pull/6901/files)
```

5. **minor** (Claude), [music_assistant/providers/playlist_metadata/ai.py](https://github.com/music-assistant/server/blob/afccae4a2887a51d87c45e0014ad8ad51e8cf242/music_assistant/providers/playlist_metadata/ai.py#L1293): Many private methods carry multi-line docstrings with :param: lists, and some describe internals, e.g. `_record` ('recorded before anything is awaited, so a check ... happen as one step'), `_backing_off`, `_failed`, `_record_failure`, `_reserve`, `_throttle_delay`, `_available`, `_process`, plus `_download`/`_read_limited` in openai_compatible/helpers.py and `_fetch_image` in hass. The house style asks for one-line docstrings on private methods, with internals in inline comments.

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Several private methods in `ai.py`, such as `_record`, `_backing_off`, `_failed` and `_reserve`, have multi-line docstrings with `:param:` lists, and some explain how they work inside. The project style keeps docstrings on private methods to one line and puts details about internals in inline comments where they are needed. Trimming these would make the new module read more like the rest of the codebase. (https://github.com/music-assistant/server/pull/6901/files)
```

**Suggested fix**

```diff
--- a/music_assistant/providers/playlist_metadata/__init__.py
+++ b/music_assistant/providers/playlist_metadata/__init__.py
@@
-from .ai import PREVIEW_KEYS, AIArtwork
+from .ai import PREVIEW_KEYS, AIArtwork, _get_font
@@
-def _get_font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
-    """Return a TrueType font at the given size, falling back to Pillow's built-in."""
-    font_search_paths = [
-        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
-        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
-        "/System/Library/Fonts/Helvetica.ttc",
-        "/Library/Fonts/Arial Bold.ttf",
-        "/Windows/Fonts/arialbd.ttf",
-    ]
-    for path in font_search_paths:
-        if Path(path).exists():
-            try:
-                return ImageFont.truetype(path, size)
-            except OSError:
-                pass
-    try:
-        return ImageFont.load_default(size=size)
-    except TypeError:
-        return ImageFont.load_default()
--- a/tests/providers/playlist_metadata/test_ai.py
+++ b/tests/providers/playlist_metadata/test_ai.py
@@
-async def test_bold_prompt_matches_the_cronicle_script(
+async def test_bold_prompt_is_built_from_the_preset(
```

**Prompt for a new Claude Code session**

```
Repository: music-assistant/server, PR #6901 (branch feature/ai-artwork-provider-862 on the fork ryanmac8/server, base dev). Title: "Add AI generated covers and descriptions to the Playlist Metadata provider".

Two small cleanups, no behaviour change:
1. `music_assistant/providers/playlist_metadata/ai.py` adds a `_get_font(size)` helper that is a line-for-line copy of the existing `_get_font` in `music_assistant/providers/playlist_metadata/__init__.py` (same font paths, same fallback). Keep only one copy. Because `__init__.py` already imports from `.ai`, keep the helper in `ai.py`, delete the copy in `__init__.py`, and import it there (`from .ai import PREVIEW_KEYS, AIArtwork, _get_font`). Check that no import cycle is introduced and that every `_get_font` call site in `__init__.py` still resolves. If you prefer, rename it to a public `get_font` instead.
2. In `tests/providers/playlist_metadata/test_ai.py`, rename `test_bold_prompt_matches_the_cronicle_script` to something that does not point at a private script, for example `test_bold_prompt_is_built_from_the_preset`, and update its docstring ("reproduces the original prompt") to match.

Test it: `pytest tests/providers/playlist_metadata -q`, then `pre-commit run --all-files`. Do not push or comment on GitHub without the developer's explicit consent.
```

</details>

<details><summary>[server#7235 Hold both queues' playback locks while a queue is transferred](https://github.com/music-assistant/server/pull/7235) `XL` `draft` `open maintainer point` · almost ready · needs maintainer attention</summary>

**Update 13:38Z:** head unchanged (6442a50), out of draft again; author replied to Copilot's last critical (nested leadership handover can stall up to 120 s then ResourceBusyError) calling it a known limit. No confirmed problem from GPT/Gemini (only docstring minors, controller.py:316 and :3346). Maintainer decisions open: serialising multi-player lock commands, accepting that limit, README Locking paragraph. Verdict almost ready.


**Update 2026-10-27T23:32Z:** reviewed head `6442a50` in full (two halves). The author fixed Copilot's four lock-ordering and handover points and our mypy point; the merge is clean, CI is green, GPT and Gemini found only two minor docstring points (both confirmed). No critical issues, no problems. [Review posted](https://github.com/music-assistant/server/pull/7235#pullrequestreview-5675899284), no requested changes. Copilot has not reviewed this head yet (requested 23:38Z, accepted).

**Open maintainer point:** the author asks @MarvinSchenkel whether it is acceptable that a server-wide turn lock serialises all queue transfers, so an unrelated transfer can wait up to 120 s (`PLAYER_LOCK_STRICT_TIMEOUT`) behind one stuck on a busy player, then fail with `ResourceBusyError`. Not auto-approvable (XL, core controller).

**Minor (not posted):**
1. `players/controller.py:315-339`: the `get_playback_locks` docstring explains the turn, lock order and re-take mechanics; keep what a caller needs.
2. `players/controller.py:3343-3346`: private `_playback_lock_order` docstring has a `:param:` list; one line is enough.
3. `player_queues/controller.py:1340`: hard-to-parse comment. Suggested: "release the source: a group target starts its members in separate tasks, which may need the source's lock."
4. `tests/controllers/players/test_player_grouping.py` ~1074: `test_ad_hoc_leadership_transfer_holds_both_leaders_until_the_resume` never calls `set_initialized()`, so `synced_to` stays `None` and the test does not set up the case in its docstring; also private test helpers `_with_real_locks` and `_play_action` sit between tests, and `test_playback_locks_run_two_transfers_across_a_regroup_in_turn` relies on wall-clock sleeps and repeats the ungroup test.

Ready-to-post comment for item 1:

```
The docstring explains how the turn and lock order work; callers only need what gets locked, `strict`, the release callable and what it raises. The mechanics could move to inline comments.
```

---


**Update 2026-10-27T18:34Z:** Head 964c636 (out of draft). Review of this head posted (<https://github.com/music-assistant/server/pull/7235#pullrequestreview-5672471364>): 1 requested change, the mypy error at `tests/controllers/players/test_playback_locks.py:178` (`MockPlayer` gets a `PlayerProvider`, expects `MockProvider`), which is why lint is red. Minor, not posted: the helper is generic for one caller with two players; `get_playback_locks` docstring explains internals; `_playback_lock_order` has a multi-line `:param:` docstring (GPT and Gemini confirmed); README paragraph is long. Copilot only reviewed 0fa7f83, re-requested 18:39Z; its 2 criticals look fixed with regression tests. GPT and Gemini: minor only.


**Update 2026-10-27T13:55Z:** new PR by mnestrud (contributor), head `0fa7f83`, reviewed in full: no critical issues, no problems, 3 minor. Merges cleanly (12 commits behind dev), CI green. Copilot review requested at 13:45Z (accepted, shows as a review_requested event). GPT failed (401), `no GPT review`; not auto-approvable (touches core controllers). Feedback: [review](https://github.com/music-assistant/server/pull/7235#pullrequestreview-5668044158) (looks good, no requested changes).

Adds `PlayerController.get_playback_locks` (several players' locks in a deadlock-safe order, with early release) and runs `transfer_queue` under the source and target locks; 8 new tests plus a README paragraph. No realistic deadlock found against the existing lock paths.

**Human reviews:** none. Open: the author's README question to @MarvinSchenkel in the description (waiting on Marvin).

**Minor (not posted):** the `get_playback_locks` docstring (controller.py:312-328) explains internals and could be 3 lines; the comment at controller.py:338 restates the annotation; the helper is ~70 lines for one caller (KISS note, justified by the early release).

</details>

<details><summary>[server#7124 Keep same-name artists on one streaming provider apart via MusicBrainz](https://github.com/music-assistant/server/pull/7124) `L` `behind` · almost ready · needs maintainer attention</summary>

**Update 2026-10-28T01:32Z:** GPT and Gemini results arrived. Both flag the multi-line private docstrings in `artists.py` (minor, confirmed). Gemini's `BYPASS_CACHE` point on `musicbrainz/api_client.py` `get_url_data` (manual `cache.get` ignores the contextvar) is **rejected**: nothing sets `BYPASS_CACHE` for that call, so it isn't a realistic failure. Verdict unchanged.


**Update 2026-10-27T19:32Z:** re-reviewed head `3ac44a4`.

**Keep same-name artists on one streaming provider apart via MusicBrainz** by @OzGav (team), L (884+/14-, 9 files), bugfix, 89 commits behind dev but merges cleanly, CI green.

When a name-only artist match hits a library artist that already holds a *different* id on the same streaming provider, the PR looks up the missing MBID(s) through the provider URL on the MusicBrainz mirror and rejects the match only if MusicBrainz links them to different artists. Unknown/ambiguous/failed lookups or no MusicBrainz provider keep the old name match. Adds `log_once`, `MUSICBRAINZ_WEB_URL`, `get_mbids_by_url`, and a URL lookup cache that keeps settled answers 30 days and unknown/ambiguous ones 1 day.

**Verdict: almost ready, needs maintainer attention.** No confirmed bugs. The one open point is @MarvinSchenkel's: `_artist_url` puts provider-specific code (`apple_music` storefront) in the generic artists controller (https://github.com/music-assistant/server/blob/3ac44a43d37afe3be9d5e225f292950fd46fa093/music_assistant/controllers/music/media/artists.py#L2395). @OzGav replied on 2026-10-22 with a precedent in the MusicBrainz provider and offered to move it into a `canonical_mapping_url` helper in `helpers/uri.py`. Marvin hasn't answered yet.

#### Human reviews
| Who | Point | State |
|---|---|---|
| @MarvinSchenkel | "A generic controller cannot know about any specific provider implementations" on `_artist_url` ([r4346641063](https://github.com/music-assistant/server/pull/7124#discussion_r4346641063)) | **open**: author proposed a helper and is waiting for Marvin's go-ahead |
| Bot-MArley (earlier run, this head) | drop `backport-to-stable` (depends on dev-only code) | addressed: the label has been removed |

Copilot: latest review (5600991150) covers head 3ac44a43, "Approval recommended", no open issues. Its earlier points were all fixed except "Resolve recovered MBIDs before inserting differently named artists" ([r4337197972](https://github.com/music-assistant/server/pull/7124#discussion_r4337197972)), which the author declined with reasons. I agree it's a rare case, and the result is a duplicate the user can merge, not a wrong merge.

Support issue: music-assistant/support#6832. No backlog issue.

#### Findings
**Claude:** no critical or problem findings. Minor:
- [artists.py#L115](https://github.com/music-assistant/server/blob/3ac44a43d37afe3be9d5e225f292950fd46fa093/music_assistant/controllers/music/media/artists.py#L115): the 4-line comment on `_match_lookups` repeats `_ArtistLookups`. 1 line is enough.
- [artists.py#L1993](https://github.com/music-assistant/server/blob/3ac44a43d37afe3be9d5e225f292950fd46fa093/music_assistant/controllers/music/media/artists.py#L1993), [#L2036](https://github.com/music-assistant/server/blob/3ac44a43d37afe3be9d5e225f292950fd46fa093/music_assistant/controllers/music/media/artists.py#L2036): the private `_same_provider_other_ids` and `_mbid_by_mapping` have multi-line docstrings with `:param:` lists.
- `get_mbid_by_url` (used by album/track/artist identification) now goes through `get_url_data`, so unknown URLs are re-asked after 1 day instead of 30. This is intended and only hits our own mirror. FYI only.

**GPT:** 1 minor, confirmed (private docstrings with param lists, same as above).
**Gemini:** 3 minor. `_match_lookups` comment: confirmed (same as above). Private docstrings: confirmed for the two helpers. The `_confirm_library_candidate` override can keep a short multi-line docstring like its base hook. `get_url_data` docstring explains cache expiry: rejected, because how stale an answer can be is relevant to callers.

Ready-to-post minor comments:
```
artists.py L115: This comment repeats what `_ArtistLookups` already says. Something like `# MusicBrainz lookups per artist object being added, see _ArtistLookups` is enough.
```
```
artists.py L1993 / L2036: Private helpers get a one-line docstring here. Could you drop the `:param:` lists on `_same_provider_other_ids` and `_mbid_by_mapping`?
```

#### Fix for the open point (if Marvin agrees with the helper)
```diff
--- a/music_assistant/helpers/uri.py
+++ b/music_assistant/helpers/uri.py
@@ def apple_storefront_from_url(url: str) -> str | None:
+def canonical_mapping_url(
+    provider_domain: str, media_type: MediaType, item_id: str, url: str | None
+) -> str | None:
+    """Return the public URL of a provider mapping in the form MusicBrainz links to it."""
+    storefront = apple_storefront_from_url(url) if url else None
+    return canonical_provider_url(provider_domain, media_type, item_id, storefront)
--- a/music_assistant/controllers/music/media/artists.py
+++ b/music_assistant/controllers/music/media/artists.py
-        if (url := _artist_url(mapping)) is None:
+        if (
+            url := canonical_mapping_url(
+                mapping.provider_domain, MediaType.ARTIST, mapping.item_id, mapping.url
+            )
+        ) is None:
@@
-def _artist_url(mapping: ProviderMapping) -> str | None:
-    """Return the streaming artist URL of a provider mapping, in the form MusicBrainz links it."""
-    storefront = None
-    if mapping.provider_domain == "apple_music" and mapping.url:
-        storefront = apple_storefront_from_url(mapping.url)
-    return canonical_provider_url(
-        mapping.provider_domain, MediaType.ARTIST, mapping.item_id, storefront
-    )
```
(`apple_storefront_from_url` already returns None for non-Apple hosts, so no domain check is needed. The MusicBrainz provider at `provider.py` ~L1184 can use the same helper.)

Prompt for a new Claude Code session:
```
In music-assistant/server, check out the branch of PR #7124 (claude/upbeat-babbage-z0of77). A maintainer asked that the generic artists controller not contain provider-specific code. In music_assistant/helpers/uri.py add
`canonical_mapping_url(provider_domain: str, media_type: MediaType, item_id: str, url: str | None) -> str | None`
that returns canonical_provider_url(provider_domain, media_type, item_id, apple_storefront_from_url(url) if url else None), with a one-line docstring. apple_storefront_from_url already returns None for non-Apple hosts. Replace the module-level `_artist_url` in music_assistant/controllers/music/media/artists.py with a call to it (MediaType.ARTIST, mapping.url) and drop the now-unused imports. Use the same helper in music_assistant/providers/musicbrainz/provider.py where it builds the storefront for apple_music before canonical_provider_url (around reverse URL lookup, ~line 1184). Keep the existing qobuz skip there. Add a colocated test for the helper in tests/ (Apple URL with storefront, Apple without url -> None, Deezer). Also trim the 4-line comment on `self._match_lookups` to one line and make the docstrings of `_same_provider_other_ids` and `_mbid_by_mapping` one line without :param: lists. Run pytest on tests/controllers/music/test_artists_same_name.py and tests/providers/musicbrainz, then `pre-commit run --all-files`. Commit; do not push.
```

</details>


<details><summary>[frontend#2999 Show same-named artists in search results](https://github.com/music-assistant/frontend/pull/2999) `M` almost ready · needs maintainer attention</summary>

**Update 2026-11-02T03:44Z:** new head 3404247 (force-push, 3 commits, rebased on current main; clean merge, 0 behind, CI green). It loads the provider manifests for guests (`App.vue`, new `fetchProviderManifests` in the API plugin, `providers/manifests` has the same `PROVIDERS_READ` scope as `providers`, which guests already call) and swaps the icon wrapper for a `<span>`: pierosavi's two 10-29 points are fixed in code, but as a Team member he has to accept them, so they stay open and the status is needs maintainer attention. Review posted ([link](https://github.com/music-assistant/frontend/pull/2999#pullrequestreview-5731894782), summary only). GPT: no findings. Sage: scope-creep problem at `MediaSearch.vue:65` rejected (the icons answer stvncode's request and the guest manifest load makes them render); duplicated `NAME_DEDUPE_EXEMPT_TYPES` in `CommandCenter.vue:597`/`MediaSearch.vue:237` confirmed as minor (the duplication of `dedupeKey` pre-dates the PR; optional follow-up, ready-to-post comment below).

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

`NAME_DEDUPE_EXEMPT_TYPES` and `dedupeKey` are now copied into both CommandCenter and MediaSearch. The duplication was already there, so this is not blocking. A shared helper in `src/helpers/` with a small test would keep the two searches from drifting apart, and that could be a follow-up.
```

**Update 2026-10-29T03:44Z:** force-push at 02:46Z (rebased onto main, squashed to 2 commits); file contents are identical to the earlier head, 0 behind main. CI green. GPT: no findings. Sage: provider-icon scope point rejected (it answers stvncode's request), duplicated dedupe logic confirmed as minor. stvncode's 10-15 point still waits on his acceptance. Nothing to post.

**Update 16:33Z:** head df91f8c is a merge of main by pierosavi; PR files identical to c15df94. CI green, 0 behind main. The 3 minor findings still hold (`<div>` inside `<button>` at `MediaSearch.vue:65`, stale comment above `NAME_DEDUPE_EXEMPT_TYPES`, duplicated dedupe key across `MediaSearch.vue`/`CommandCenter.vue`). GPT: no findings. Copilot re-requested for the head; its review of c15df94 had no open issues. stvncode's earlier question was addressed by the provider icons.

**Update 05:31Z:** Copilot reviewed head c15df94 at 04:38Z: "Approval recommended", no open issues (its one earlier finding is resolved). With GPT's no findings and my 3 minor findings, the verdict is now ready to merge (behind main only; no maintainer has requested changes).

**Update 04:35Z:** new head c15df94 (one commit): the provider icon wrapper is now Tailwind (`flex shrink-0 items-center justify-center`), which resolves Copilot's only finding on b08d457; the grid keeps one scoped column rule. New test for the icons in MediaSearch, ProviderIcon mocks in the quiz setup tests. Minor leftover: a `<div>` inside a `<button>` is invalid HTML (use a `<span>`). GPT: no findings. Copilot requested on the new head at 04:35Z (accepted). Verdict unchanged: almost ready.

**Author:** NasaGeek · **Head:** `b08d457c` · **CI:** green (Verify, Lint, Test (4 shards), Build and Test and Lint all pass on b08d457. auto-approve was skipped.) · **Attention since:** 2026-10-21T04:57:19Z

**Summary**

Artists are now exempt from name-based dedupe in CommandCenter and MediaSearch, so same-named artists show as separate results. Library and provider copies of the same artist are still merged by provider mapping in useProgressiveSearch. In the second commit, MediaSearch (party guest search and music quiz) now shows a provider icon on each row, which answers stvncode's review comment about telling rows apart. This matches what CommandCenter already does. Tests cover both components, and the quiz tests only gained a ProviderIcon mock. CI is green and the PR merges cleanly into main. The remaining findings are minor: a stale comment, a <div> inside <button> with new scoped CSS, and duplicated dedupe logic.

**Next move:** Maintainer (stvncode) checks that the provider-icon follow-up resolves his comment and merges. The minor findings are optional.

**Copilot:** review on b08d457 (07:46Z) is "Changes recommended" with one low-severity finding: the new scoped `.media-search-result-provider` rule should be Tailwind utilities (`flex shrink-0 items-center justify-center`), per the frontend CLAUDE.md. It matches my own minor finding on the same CSS. The earlier review on 8f53d99 had no findings.

**Questions for maintainers**

- The PR body has a single image labeled 'Before/After', and a later comment shows only the after state of the provider icons. frontend CLAUDE.md requires both before and after screenshots. Is that enough, or should we ask for a separate before screenshot?

**Review** (Claude: 0 critical, 0 problem, 3 minor)

1. **minor** (Claude), [src/components/MediaSearch.vue](https://github.com/music-assistant/frontend/blob/b08d457c4080015e5cff1e965554113ab31ead24/src/components/MediaSearch.vue#L231): The comment above dedupeKey still says 'The results show no provider information', but this PR now adds a provider icon to every row, so the stated reason for collapsing is out of date.

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

The comment above `dedupeKey` still says the results show no provider information. Since rows now show a provider icon, that is no longer true. Could you reword it so it explains why tracks and albums are still collapsed by name? https://github.com/music-assistant/frontend/pull/2999/files
```

2. **minor** (Claude), [src/components/MediaSearch.vue](https://github.com/music-assistant/frontend/blob/b08d457c4080015e5cff1e965554113ab31ead24/src/components/MediaSearch.vue#L65): The new provider-icon wrapper is a <div> inside a <button>, and a button allows only phrasing content. It is also styled through a new scoped CSS class, where the CLAUDE.md rule is Tailwind first. CommandCenter uses `flex shrink-0 items-center` for the same thing.

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Small one: the provider-icon wrapper is a `<div>` inside a `<button>`, which is not valid HTML. A `<span class="flex shrink-0 items-center justify-center">` would fix that. It would also replace the new `.media-search-result-provider` scoped CSS, since our guidelines prefer Tailwind utilities. https://github.com/music-assistant/frontend/pull/2999/files
```

3. **minor** (Claude), [src/components/CommandCenter.vue](https://github.com/music-assistant/frontend/blob/b08d457c4080015e5cff1e965554113ab31ead24/src/components/CommandCenter.vue#L594): NAME_DEDUPE_EXEMPT_TYPES and dedupeKey are now defined identically in CommandCenter.vue and MediaSearch.vue, apart from the version suffix. The duplication was there before this PR, but CLAUDE.md asks for pure functions in src/helpers/ with a colocated test. This is optional and could be a follow-up.

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

`NAME_DEDUPE_EXEMPT_TYPES` and `dedupeKey` are now copied into both CommandCenter and MediaSearch. The duplication was already there, so this is not blocking. A shared helper in `src/helpers/` with a small test would keep the two searches from drifting apart, and that could be a follow-up. https://github.com/music-assistant/frontend/pull/2999/files
```


**Update 2026-10-29T14:06Z:** Human reviews: pierosavi (Team) commented at 13:37Z (open, waits on the author): the same-named artists look good now, but for a real guest session the provider icons are empty because only `fetchProviders()` runs and `providerManifests` is never loaded; asks to load the manifests for guests and to use a `<span>` instead of the `<div>` in the `<button>`. stvncode's earlier point is still not accepted. Head unchanged, nothing new to post.
</details>

<details><summary>[server#7076 Add optional OpenID Connect authentication](https://github.com/music-assistant/server/pull/7076) `XL` `merge conflict` · not ready yet · waiting for author</summary>

**Author:** ashtonian · **Head:** `6b5beb79` · **CI:** lint and test green · **Merge conflict:** `pyproject.toml`, `requirements_all.txt` · **Last activity:** 2026-10-21T03:51Z

**Summary**

Adds OIDC sign-in (discovery, PKCE, ID-token checks, back-channel logout, group-role mapping, deployment bootstrap): 33 files, +5664/-123, about 2.7k source lines and 3.8k test lines. Core protocol handling looks careful, but `models` is pinned to the author's fork (which also causes the merge conflict), Copilot's open websocket re-auth finding is valid, and the scope is far too broad for one PR. One existing test (`test_redirect_validation`) was changed to pass against a cross-cutting HTTPS-downgrade rule.

**Next move:** The author drops the fork pin, fixes the websocket re-auth path and splits the PR. Open question for the maintainers: land on the current LoginProvider or wait for the auth-provider framework (backlog#185/#189), and should the new auth.db tables go through DB_SCHEMA_VERSION?

**Copilot:** Review on the head has 2 open: [CRITICAL] failed websocket re-auth keeps the event subscription (valid, I agree), [PROBLEM] fork-pinned models and unreleased frontend companion (valid). No test covers the re-auth case.

**Claude review** (1 critical, 4 problem, 5 minor)

1. **critical**, [pyproject.toml](https://github.com/music-assistant/server/blob/6b5beb7936d55a2bc0bf16cac33bb28e85893e7b/pyproject.toml#L30): music-assistant-models is pinned to a commit on the author's personal fork (git+https://github.com/ashtonian/music-assistant-models@82a0865...), mirrored in requirements_all.txt. This cannot ship (supply chain + not installable from PyPI), it is the cause of the merge conflict with dev (models 1.1.226 / frontend 2.17.347), and the frontend companion (frontend#3011) is unreleased so users would not see an OIDC button. Copilot flags the same.

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

The models dependency points at a commit on a personal fork, which we can't ship. This needs music-assistant/models#439 released and pinned to that version here (and in requirements_all.txt), rebased on current dev, which also clears the merge conflict.
```

2. **problem**, [music_assistant/controllers/webserver/auth.py](https://github.com/music-assistant/server/blob/6b5beb7936d55a2bc0bf16cac33bb28e85893e7b/music_assistant/controllers/webserver/auth.py): Scope/KISS: ~2.7k non-test lines (plus ~3.8k test lines) bundle core OIDC login with a deployment-file admin bootstrap (MASS_OIDC_CONFIG_FILE overriding base_url), back-channel logout with two new durable tables, group-to-role sync, a websocket session_revision re-validation loop, an HTTPS-downgrade rule in the shared redirect helper, new last-admin guards on disable/delete user, a second sqlite connection and a locking-mode change for auth.db, and run_to_completion wrappers throughout. Much of this is generic auth hardening unrelated to OIDC. Very hard to review and maintain; the author himself asks whether to align with the planned auth-provider framework (backlog#185/#189) first. Suggest a minimal first PR: discovery + code/PKCE + ID-token validation + linked user creation, with bootstrap, back-channel logout, role mapping and the generic hardening as separate follow-ups.

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

This is a lot to land in one go: core OIDC login plus deployment bootstrap, back-channel logout, group-to-role sync and several generic auth hardening changes (websocket re-validation, redirect downgrade rule, last-admin guards, auth.db locking). Could you split it so the first PR is only the core sign-in flow and the rest follows as focused PRs? That also makes it easier to decide how it fits the planned auth-provider framework.
```

3. **problem**, [music_assistant/controllers/webserver/websocket_client.py](https://github.com/music-assistant/server/blob/6b5beb7936d55a2bc0bf16cac33bb28e85893e7b/music_assistant/controllers/webserver/websocket_client.py#L507): Agree with Copilot's latest open finding: if an already-authenticated socket sends a second auth command and that token is revoked during the new re-validation loop, the handler clears _authenticated_user/_token_id and unregisters but leaves the earlier event subscription active, and a None user means no player filter, so restricted events can leak. Narrow race, but a new privilege leak introduced here. Simplest fix: close the connection (or reject auth on an already-authenticated socket) instead of clearing state.

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

When re-validation fails here on a socket that was already authenticated, the old event subscription stays active while the user is cleared, so player filtering no longer applies. Closing the connection on this path (or refusing a second auth command) would avoid that without extra bookkeeping.
```

4. **problem**, [music_assistant/controllers/webserver/auth.py](https://github.com/music-assistant/server/blob/6b5beb7936d55a2bc0bf16cac33bb28e85893e7b/music_assistant/controllers/webserver/auth.py): _create_linked_user opens a second aiosqlite connection with BEGIN IMMEDIATE to make user+link atomic, and to allow that auth.db is switched from locking_mode=exclusive to normal for every operation (new exclusive_locking flag in helpers/database.py). That changes locking for the whole auth DB just for one insert pair. Simpler: insert both rows on the shared connection and delete the user row on failure, the same pattern this PR already uses in create_token.

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Opening a second SQLite connection here also forces auth.db out of exclusive locking mode for everything. Inserting the user and link on the normal connection and deleting the user if the link insert fails (as create_token now does) would keep this simple and leave the database helper unchanged.
```

5. **minor**, [music_assistant/helpers/redirect_validation.py](https://github.com/music-assistant/server/blob/6b5beb7936d55a2bc0bf16cac33bb28e85893e7b/music_assistant/helpers/redirect_validation.py#L64): New HTTPS-downgrade rule in the shared is_allowed_redirect_url changes behaviour for all existing sign-in/setup redirects, not just OIDC. Reasonable hardening, but it belongs in its own PR so it can be tested against existing reverse-proxy setups.

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

This downgrade check applies to every existing redirect flow, not just OIDC. It looks sensible, but please move it to its own PR so it can be checked against current reverse-proxy setups on its own.
```

6. **minor**, [music_assistant/controllers/webserver/helpers/oidc_sessions.py](https://github.com/music-assistant/server/blob/6b5beb7936d55a2bc0bf16cac33bb28e85893e7b/music_assistant/controllers/webserver/helpers/oidc_sessions.py#L54): oidc_sessions/oidc_logouts are created in a separate setup() outside the versioned _setup_database/DB_SCHEMA_VERSION (5) path. Idempotent and additive so no data migration is needed, but it bypasses the existing schema-versioning pattern; maintainers should decide whether these belong in _setup_database with a version bump. Also note the new 'oidc' provider_type rows break downgrades (README mentions backing up auth.db).

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

These tables are created outside the versioned auth schema in _setup_database. Could they move there (with a DB_SCHEMA_VERSION bump) so auth.db changes stay in one place?
```

7. **minor**, [music_assistant/controllers/webserver/README.md](https://github.com/music-assistant/server/blob/6b5beb7936d55a2bc0bf16cac33bb28e85893e7b/music_assistant/controllers/webserver/README.md): ~150 dense README lines, including dev-only notes ('Publish the companion packages ... before merging', local uv install commands) that belong in the PR description, not the README.

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

The README section is long and includes notes that only apply to this PR (publishing companions, local uv install steps). Please trim it to what a future reader needs and keep the PR-specific steps in the description.
```

8. **problem**, [tests/helpers/test_redirect_validation.py](https://github.com/music-assistant/server/blob/6b5beb7936d55a2bc0bf16cac33bb28e85893e7b/tests/helpers/test_redirect_validation.py#L85): An existing test was changed to pass against new behaviour: http://ma.example.com with external_url https://ma.example.com flipped from (True, 'external') to (False, 'blocked'). The source change in is_allowed_redirect_url applies to every login flow (builtin, Home Assistant, OIDC), and the new tests show it now also blocks http://localhost and private-IP return URLs whenever the request arrives over HTTPS or X-Forwarded-Proto https, which were unconditionally trusted before. Defensible as security hardening, but it is a cross-cutting behaviour change unrelated to adding OIDC and could break any existing client that returns to a plain-HTTP loopback/LAN URL while the server is reached over HTTPS. Should be split into its own PR (or explicitly accepted by a maintainer).

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

This flips an existing expectation: the HTTPS-downgrade check now applies to every sign-in flow, and also blocks `http://localhost` and LAN return URLs whenever the request came in over HTTPS. That is reasonable hardening, but it changes behaviour for builtin and Home Assistant login too. Could you move it to a separate PR so it can be reviewed and released on its own?
```

9. **minor**, [tests/controllers/webserver/test_oidc.py](https://github.com/music-assistant/server/blob/6b5beb7936d55a2bc0bf16cac33bb28e85893e7b/tests/controllers/webserver/test_oidc.py): Fixtures (idp, auth_manager, provider, bootstrap_server, deployment_file) and helpers (configure, sign_in, logout_token) are shared by importing them from other test modules and re-exporting via __all__ in 9 files. pytest recommends conftest.py for shared fixtures; a tests/controllers/webserver/oidc conftest (or the existing conftest.py) would remove the import/__all__ boilerplate.

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

The OIDC fixtures are shared by importing them from `test_oidc.py` and re-exporting through `__all__` in nine modules. Moving `idp`, `auth_manager`, `provider` and the sign-in helpers into a `conftest.py` would be the usual pytest way and drop that boilerplate.
```

10. **minor**, [tests/controllers/webserver/test_oidc_operation_cancellation.py](https://github.com/music-assistant/server/blob/6b5beb7936d55a2bc0bf16cac33bb28e85893e7b/tests/controllers/webserver/test_oidc_operation_cancellation.py): Around 3,800 lines of new tests, many patching private internals (_lock, _user_role_lock, _commit_linked_user, pending_logins._pending) and intercepting SQL by string prefix (startswith('DELETE FROM auth_tokens'), patching aiosqlite.Connection.execute). These lock-in the current implementation and will break on harmless refactors. Several cases also wait on real time (asyncio.wait timeout=1.1 across ~13 parametrized cases), adding ~15 s to the suite. The size of the cancellation/deadline matrix mirrors the complexity of the source and supports the KISS concern on the source side; a module named test_oidc_review_regressions also reflects review rounds rather than behaviour.

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Many of these tests pause on private locks or match SQL by string prefix, so they will break on harmless refactors, and the `timeout=1.1` waits add about 15 seconds of real time. The size of this cancellation and deadline matrix is also a sign the underlying locking may be more complex than needed. Could the deadline tests use a patched clock instead of real waits, and could the review-round module be folded into the behaviour-named files?
```

**Prompt for a new Claude Code session**

```
Repo music-assistant/server, PR #7076 (branch ashtonian:feat/oidc-login, base dev). Fixes needed: 1) Replace the git+ fork pin of music-assistant-models in pyproject.toml and requirements_all.txt with the released version from music-assistant/models#439 once published, then rebase on dev (conflicts in those two files with models 1.1.226 / frontend 2.17.347). 2) In music_assistant/controllers/webserver/websocket_client.py _handle_auth_command, when the session_revision re-validation loop finds the token invalid, close the connection (or refuse a second auth command on an already-authenticated socket) instead of clearing _authenticated_user while the old event subscription stays active. 3) In auth.py _create_linked_user, drop the second aiosqlite connection: insert user and user_auth_providers rows on self.database and delete the user row if linking fails; then revert the exclusive_locking parameter in helpers/database.py and the auth.db setup call. 4) Consider moving the HTTPS-downgrade change in helpers/redirect_validation.py, the last-admin guards in disable/delete_user and the websocket session_revision loop into separate PRs. Test: pytest tests/controllers/webserver tests/test_webserver_auth.py tests/helpers -n auto --dist loadfile; pre-commit run --all-files.
```


</details>

<details><summary>[frontend#3004 Keep the scroll position when going back to an artist page](https://github.com/music-assistant/frontend/pull/3004) `M` `behind` · almost ready · waiting for author</summary>

**Update 2026-10-27T19:32Z:** re-reviewed head `9f55d7f`.

**Summary:** Adds `useHistoryScrollRestore` so going back to an artist page lands where you left it. It saves the `.content-section` scroll position per history entry, restores it once the rows are tall enough, keeps it in place while rows above settle (cancelled by wheel, pointer or key input, 5 s cap), and `ArtistDetails` skips its scroll-to-top for that visit. Small, focused, well tested. CI is green, it merges cleanly and it's 48 commits behind main. One maintainer point is still open.

**Human reviews**
- @stvncode ([comment](https://github.com/music-assistant/frontend/pull/3004#discussion_r4375162983), on the current head): the 5 s timeout sets `scrollTop = top` unconditionally, so when the saved position can't be reached (for example a row failed to load) the page jumps to the bottom. **Open**, no reply from the author yet. I confirmed it: `tryRestore` already applies the position on every resize, so the forced write in the timeout only matters in exactly that unreachable case.
- @MarvinSchenkel (author) replied to all Copilot threads. He fixed the router mock, pointerdown cancel and late-load reset, and deliberately left the same-URL history-menu jump and the HA reconstructed-entry collisions as rare cases where the worst outcome is landing at the top. I agree those are realistic to leave.

**Findings**
- Claude: no new critical or problem findings. The open timeout point is @stvncode's (see above). I checked the entry key timing (it's taken on arrival, since history has already moved when you go back), the ArtistDetails→ArtistDetails reuse through `onBeforeRouteUpdate`, and cleanup on scope dispose. All fine.
- Copilot (covers head 9f55d7fd): no open code findings. It notes the before/after screenshots are still "to be added" in the PR body ([src/views/ArtistDetails.vue:255](https://github.com/music-assistant/frontend/pull/3004/files)), which the repo standards require for UI changes.
- GPT: ok, no findings.
- Gemini: ok, no findings.

**Fix for the open point (one commit)**
```diff
--- a/src/composables/useHistoryScrollRestore.ts
+++ b/src/composables/useHistoryScrollRestore.ts
@@ -75,4 +75,1 @@
-    const timeout = setTimeout(() => {
-      scroller.scrollTop = top;
-      stopRestore?.();
-    }, RESTORE_TIMEOUT_MS);
+    const timeout = setTimeout(() => stopRestore?.(), RESTORE_TIMEOUT_MS);
```

**Prompt for a new Claude Code session**
```
In music-assistant/frontend, check out PR #3004 (branch for "Keep the scroll position when going back to an artist page").
In src/composables/useHistoryScrollRestore.ts, the 5 s timeout in startRestore() sets scroller.scrollTop = top unconditionally.
When the saved position is no longer reachable, the browser clamps it and the page jumps to the bottom (review comment by stvncode).
tryRestore() already applies the position on every resize once the content is tall enough, so change the timeout to only stop the restore:
  const timeout = setTimeout(() => stopRestore?.(), RESTORE_TIMEOUT_MS);
Add a test in src/composables/useHistoryScrollRestore.test.ts using vi.useFakeTimers(): leave at 1200, return through history with content height 800,
advance timers past 5000 ms and expect scrollTop to stay 0. Restore real timers in afterEach.
Run pnpm exec vue-tsc --noEmit, pnpm lint:check and pnpm test:run. Also add the before/after screenshots or a short video to the PR description.
```

</details>


<details><summary>[frontend#2809 Play all of an artist's albums in the order shown](https://github.com/music-assistant/frontend/pull/2809) `M` `behind main` `open maintainer point` `open point` · almost ready · needs maintainer attention</summary>

**Update 2026-10-27T12:50Z:** re-reviewed head `efeb477`; verdict almost ready, needs maintainer attention since 2026-10-27T05:20:07Z. GPT: failed (Copilot CLI 401), so and no auto-approval. Copilot on head: yes. Feedback: no new review posted (head already reviewed by Bot-MArley).

Adds a 'Play all' entry to the dropdown of an artist's album listing: loads all pages, then plays every playable album in shown order with REPLACE and shuffle:false. Code is small, well-guarded (failed/disposed paging, player switch, failure toast) and well-tested; CI green; merges cleanly (12 commits behind main). Copilot on head recommends approval with no open issues. Only blocker: marcelveldt's 2026-09-28 objection (server already handles it / extra playback entry in listing menu is confusing) is unanswered after the author's reply - maintainer must decide if the feature is wanted. Bot-MArley already posted a review on this exact head (2026-10-27T05:37) saying the same; nothing new to post.

Minor (team only, not posted):
- `src/components/ItemsListing.vue:2288`: Small follow-up: `playMedia` does take `suppressGlobalError` in its options (`src/plugins/api/index.ts`), so you can pass `{ shuffle: false, suppressGlobalError: true }` here and drop the comment above the `console.error`. That avoids showing both the generic server error and "Play action failed" when the server rejects the request.


**Suggested fix:**
```diff
--- a/src/components/ItemsListing.vue
+++ b/src/components/ItemsListing.vue
@@ -2285,9 +2285,12 @@ async function playAll() {
   try {
     // the order only holds for the options that start playing right away
-    await api.playMedia(uris, QueueOption.REPLACE, { shuffle: false });
+    await api.playMedia(uris, QueueOption.REPLACE, {
+      shuffle: false,
+      suppressGlobalError: true,
+    });
   } catch (err) {
-    // a lost connection rejects without the api layer's own toast
     console.error("[ItemsListing] play all failed", err);
     toast.error(t("play_failed"));
   }
```

**Prompt for a new Claude Code session:**
```
Repo music-assistant/frontend, PR #2809 (branch artist-albums-play-all, author RyanAtTanagra). Optional polish only, the code is otherwise ready; the open item is a maintainer decision (marcelveldt) on whether the feature is wanted. In src/components/ItemsListing.vue, function playAll(), change `api.playMedia(uris, QueueOption.REPLACE, { shuffle: false })` to pass `suppressGlobalError: true` as well (PlayMediaOptions supports it, see src/plugins/api/index.ts playMedia), and remove the now-wrong comment `// a lost connection rejects without the api layer's own toast`. If tests/components/ItemsListing.test.ts asserts the exact options `{ shuffle: false }`, update those assertions to include suppressGlobalError: true. Then run pnpm exec vue-tsc --noEmit, pnpm lint:check and pnpm test:run.
```


**Update 2026-10-27T06:35Z:** Copilot reviewed efeb477: approval recommended, no open issues; its three earlier findings and my failure-toast problem are resolved. Only marcelveldt's open point remains.

**Update 2026-10-27T05:40Z:** new head efeb477 (rebased onto main, clean merge, +1 commit). It addresses all three Copilot findings from e0da8ad: `playAll` returns unless every page loaded and the listing is alive, keeps to the player it started on, and wraps `playMedia` in try/catch with `toast.error(t("play_failed"))`. Tests cover each case. CI green. Claude: 0 critical, 0 problems; code reads fine. Minor: a server-side failure shows the api layer's global toast plus `play_failed` (the author left this as is, same as `media_item_actions`); `console.error` next to the toast; the PR shows one screenshot only, CLAUDE.md asks for before and after. **Feedback posted:** [review](https://github.com/music-assistant/frontend/pull/2809#pullrequestreview-5662692074), no requested code changes. **Open question for maintainers:** marcelveldt (2026-09-28) said the server already handles this and that a second way to start playback hidden in the listing menu is confusing; the author replied the same day and nobody has answered since. GPT: failed (token 401). Copilot re-requested on efeb477 (accepted).

**Update 2026-10-22T19:31:58Z:** new head e0da8ad (rebased onto main, clean merge, `supportsPlayMediaShuffle` gate dropped). Copilot reviewed it: 3 comments. Confirmed: a failed play request gives no `toast.error` and is an unhandled rejection (CLAUDE.md requires feedback; already raised by Copilot, not re-posted). Minor: a failed page can lead to a partial discography; switching speakers while paging plays on the new one. GPT review failed (auth). The gate problem I posted earlier is fixed. Open: marcelveldt's question whether this belongs in the frontend.

**Update 2026-10-20T13:32Z:** Copilot has now reviewed the head (3 findings: `play_media.shuffle` needs schema 51, enqueue option `ADD`/`NEXT` ignores `shuffle: false`, no test for the new menu action). PR has a merge conflict, no new commits.

**Attention since:** 2026-09-28T15:38:20Z

'Play all' in an artist's album listing. Conflicts with main in all 4 code files, 203 commits behind, and it gates on api.supportsPlayMediaShuffle, which CLAUDE.md forbids and main removed in #2891. marcelveldt questioned whether the feature belongs in the frontend and nobody has answered the author. Copilot's reviews of the head failed on quota.

**Next move:** Maintainer decides on direction before the author rebases.

**Findings and ready-to-post comments:**

- **problem** [src/components/ItemsListing.vue:1253](https://github.com/music-assistant/frontend/pull/2809/files)

```markdown
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The frontend ships in lockstep with the server, so we don't gate features on schema_version. Main also removed `api.supportsPlayMediaShuffle` in #2891, so this won't compile after a rebase. Could you drop the check (and the matching test and mock field) when you rebase?
```

- **minor** [src/components/ItemsListing.vue:2248](https://github.com/music-assistant/frontend/pull/2809/files)

```markdown
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Every user-triggered API call should give feedback. Could you wrap this in try/catch with `toast.error(...)` and maybe a `toast.success(...)`?
```

Open question for maintainers: marcelveldt questioned whether this action belongs in the frontend (2026-09-28); the author's reply is unanswered.


**Run 2026-10-28T11:33Z (retry):** no new activity since the last review; head efeb477 unchanged. GPT (retry worked): one minor, rejected: the second error toast on a failed play request is the same as the existing play actions and was chosen on purpose by the author (reply on r4385343346). Gemini: no findings. Copilot on the head: approval recommended. marcelveldt's 2026-09-28 objection is still open and waits on a maintainer.
</details>

<details><summary>[aioslimproto#558 Add LMS logic for player synchronisation](https://github.com/music-assistant/aioslimproto/pull/558) `L` 🔴 26d · almost ready · needs maintainer attention</summary>

**Author:** Carunga · **CI:** pending · **Mergeable:** dirty · **Head:** `262a373e` · **Attention since:** 2026-09-30T20:28:21Z

**Summary**

Ports LMS sync logic (trackJiffiesEpoch, playPoint, _syncStart, _CheckSync, _Resume) into a new aioslimproto/sync.py plus clock/play-point helpers on SlimClient. The port looks faithful. The author addressed all four of Marvin's comments on 2026-09-30, including the blocking missing _Resume. Marvin has not re-reviewed since. Open items: the new resume() path has no tests, the branch has merge conflicts (mergeable_state dirty, and #573 touches device naming too), no CI runs exist on the head SHA, and there are a few minor robustness and docstring nits.

**Next move:** The author answered all of Marvin's comments (including the blocking _Resume) on 2026-09-30 and Marvin hasn't re-reviewed. The branch also needs a rebase (dirty), and the companion server PR #6476 needs to be coordinated.

**Linked support issues:** support#6550

**Copilot** (on head: n/a, blocking: False): Per routine rules there is no Copilot gate for aioslimproto. A Copilot review does exist on the head SHA (2026-10-13), with 4 findings: 32-bit wrap in start_at (high), stale play_point when stopped, squeezeplay classed as 30ms vs LMS SqueezePlay inheriting Squeezebox2's 10ms, and missing resume tests. I assessed these myself: the wrap and stopped-state findings are minor, missing resume tests is a problem, and the 30ms software deadband is what Marvin explicitly asked for based on his traces, so it is not a finding.

**Claude review**

- **problem**: SyncGroup.resume() has no tests ([aioslimproto/sync.py:82](https://github.com/music-assistant/aioslimproto/blob/262a373ec12de8bbc38c508df27953edf010caaf/aioslimproto/sync.py#L82)). resume() was added to fix the blocker in Marvin's review (pause-era play points causing 1-2.5s skips) and has timing and sign logic: a per-player delay from play_point[2] - paused_at, a plain unpause for a single player, and the next_check holdoff. tests/sync_test.py covers start() and check() but not resume(), so a regression in the fix Marvin asked for would go unnoticed.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Thanks for adding the `_Resume` port. Since that was the blocker in the last review, could you add a few tests for `SyncGroup.resume()`? Covering the plain unpause for a single player, the per-player delay when a member's position has moved past `paused_at`, and the `next_check` holdoff would catch timing or sign regressions here.
````

Suggested fix:

```diff
+class TestSyncResume:
+    async def test_single_player_plain_unpause(self, make_client):
+        only = make_client("a")
+        await SyncGroup().resume([only], paused_at=10.0, now=1000.0)
+        only._send_strm.assert_called_once_with(b"u", replay_gain=0)
+
+    async def test_delays_player_past_pause_point_and_holds_off_check(self, make_client):
+        a, b = make_client("a"), make_client("b")
+        for c, elapsed_ms in ((a, 10_000), (b, 10_300)):
+            c._jiffies_epoch = 0.0; c._jiffies = 5_000_000; c._elapsed_milliseconds = elapsed_ms
+        group = SyncGroup()
+        await group.resume([a, b], paused_at=10.0, now=1000.0)
+        assert a._send_strm.call_args.kwargs["replay_gain"] == 1_000_200
+        assert b._send_strm.call_args.kwargs["replay_gain"] == 1_000_500
+        assert group.next_check == pytest.approx(1002.2)
```

- **minor**: start_at interval can exceed 32 bits near jiffies wrap ([aioslimproto/client.py:407](https://github.com/music-assistant/aioslimproto/blob/262a373ec12de8bbc38c508df27953edf010caaf/aioslimproto/client.py#L407)). The unpause jiffies target is packed as an unsigned 32-bit field. If the target lands just after the player's ~49.7-day jiffies wrap, struct.pack raises and the group never starts. The window is only a few hundred ms per wrap, so this is rare, but `% 2**32` fixes it for free.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Small one: the `strm u` interval is packed as an unsigned 32-bit value, so a target that falls just after the player's jiffies wrap (about every 49.7 days) would make `struct.pack` raise. Wrapping it with `% 2**32` avoids that.
````

- **minor**: play_point stays valid after the player stops ([aioslimproto/client.py:341](https://github.com/music-assistant/aioslimproto/blob/262a373ec12de8bbc38c508df27953edf010caaf/aioslimproto/client.py#L341)). After STMu the elapsed counters are not cleared, while later STMt heartbeats keep refreshing jiffies. A stopped member can therefore keep presenting a 'recent' play point with a stale position, and check() will send it skip-ahead commands. The impact is low (it shows up as the most-behind player, not the reference), but a state guard would match LMS.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

`play_point` keeps returning a value after the player stops, because the elapsed counters survive STMu while heartbeats keep the jiffies fresh. Returning None when the state is STOPPED would stop `check()` from trying to correct a stopped member.
````

- **minor**: Docstrings and comments explain internals at length ([aioslimproto/sync.py:51](https://github.com/music-assistant/aioslimproto/blob/262a373ec12de8bbc38c508df27953edf010caaf/aioslimproto/sync.py#L51)). The start() and resume() docstrings carry implementation history and observations (measured 276-441ms offsets, a paragraph on MA volume ownership and fade_volume), and check() has a 5-line comment on the unreachable pauseFor branch. These belong in the PR discussion or a short inline comment; docstrings should tell the caller what the method does. const.py also keeps commented-out constants with noqa ERA001 (line 27), which is dead code.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Could you trim the docstrings of `start()` and `resume()` to what a caller needs? The measured offsets and the volume/fade reasoning fit better in the PR description. The 5-line comment on the unreachable pauseFor branch could be one line, and the commented-out `PLAY_POINT_LIST_SIZE`/`MAX_STARTTIME_VARIATION` constants can go until that path is implemented.
````

Prompt for a new Claude Code session:

````
Repo: music-assistant/aioslimproto, PR #558 (head branch Carunga:better-squeeze-sync, base main). Tasks: (1) Rebase onto main and resolve the conflicts (mergeable_state is dirty; PR #573 also touches device-type naming in aioslimproto/models.py). (2) Add tests to tests/sync_test.py for SyncGroup.resume() in aioslimproto/sync.py: a single client gets a plain `strm u` with replay_gain=0; with two clients (set _jiffies_epoch=0.0, _jiffies, _elapsed_milliseconds) a client whose play_point[2] exceeds paused_at gets start_at delayed by that amount (check the replay_gain jiffies target via the mocked _send_strm), a client at or before paused_at gets the base now+0.2s, and group.next_check == now + 0.2 + 2.0 afterwards. (3) In SlimClient.start_at (aioslimproto/client.py), wrap the interval with `% 2**32` before unpause_at. (4) Make SlimClient.play_point return None when self._state == PlayerState.STOPPED. Test with `pytest` and `pre-commit run --all-files`. Do not post to GitHub.
````


**Update 2026-10-29T10:45:26Z:** Responder review on request (MarvinSchenkel, 10:29Z, [review](https://github.com/music-assistant/aioslimproto/pull/558#pullrequestreview-5696234559)) on the same head: merges conflict with main (`_process_stat_stmt` in client.py); requested change is to resolve it. Still open for maintainers: no tests for `SyncGroup.resume`, AI-policy point (author does not fully understand the ported protocol), quirk-for-quirk LMS port vs clean base, 30ms vs 10ms min sync adjust for squeezeplay/controller. Verdict stays almost ready.

</details>

<details><summary>[frontend#2539 Add custom genre image upload and rendering](https://github.com/music-assistant/frontend/pull/2539) `L` 🔴 19d · ready to merge · needs maintainer attention</summary>

**Author:** jozefKruszynski · **CI:** green · **Mergeable:** behind · **Head:** `2bd87383` · **Attention since:** 2026-10-07T17:32:05Z

**Summary**

Adds a shadcn-vue dialog to upload/remove a custom genre image (library managers, genre details page menu), new api.setGenreImage/removeGenreImage wrappers, a getCustomImage helper with tests, and renders custom genre images as real cover art in editorial tiles/cards. Clean, follows frontend standards (shadcn, lucide, en.json only, toasts, no schema gating after Copilot feedback, tests added). Only minor nits: the genre-icon-vs-custom check is duplicated in three places and customImage.ts re-exports readFileAsBase64 from dspIR. Remote (WebRTC) uploads near 2 MiB may hit transport limits; the author has acknowledged this and plans a separate chunking PR pair. Depends on server PR #5753.

**Next move:** Author (a maintainer) addressed all Copilot feedback on 2026-10-07; needs a review/approval from another maintainer and the paired server PR #5753. Branch is behind main.

**Copilot** (on head: true, blocking: False): Latest Copilot review (on head 2bd87383) has 0 open findings; earlier schema_version-gating, error-fallback and missing-test findings were fixed, and the two custom-image-precedence threads were answered by the author (server keeps one thumb per type) and marked resolved. Its overview still mentions the 2 MiB vs WebRTC transport limit, which the author defers to a follow-up PR.

**Claude review**

- **minor**: Genre-icon check duplicated in three places ([src/components/discover/EditorialMediaCard.vue:194](https://github.com/music-assistant/frontend/blob/2bd873832bcecdc99d9fbfb95060aea7ba6c7e1f/src/components/discover/EditorialMediaCard.vue#L194)). The same 'genre without a custom image' condition is written out in editorialArtwork.ts (useBanner), EditorialMediaCard.vue (isGenre) and EditorialGenreTile.vue (hasCustomImage). A single helper such as usesGenreIcon(item) in src/helpers/customImage.ts would keep the three in sync.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Small one: the 'genre without a custom image' check now lives in editorialArtwork.ts, EditorialMediaCard.vue and EditorialGenreTile.vue. Could we pull it into one helper (e.g. usesGenreIcon(item) next to getCustomImage) so the three can't drift apart?
````

- **minor**: Re-export of readFileAsBase64 from dspIR ([src/helpers/customImage.ts:7](https://github.com/music-assistant/frontend/blob/2bd873832bcecdc99d9fbfb95060aea7ba6c7e1f/src/helpers/customImage.ts#L7)). customImage.ts re-exports readFileAsBase64 from the DSP impulse-response helper, which couples genre images to the DSP module. Importing it directly in the dialog, or moving it to a generic file helper, would be clearer.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Nit: customImage.ts re-exports readFileAsBase64 from helpers/dspIR, so genre images now depend on the DSP helper. Maybe import it from dspIR directly in the dialog, or move it to a small generic file helper both can share.
````

- **minor**: 2 MiB limit vs remote WebRTC transport (follow-up acknowledged) ([src/helpers/customImage.ts:11](https://github.com/music-assistant/frontend/blob/2bd873832bcecdc99d9fbfb95060aea7ba6c7e1f/src/helpers/customImage.ts#L11)). Copilot noted that a 2 MiB file (about 2.7 MB as base64) may exceed what the WebRTC remote transport can send in one client-to-server message, so uploads over remote access can fail. The author has said client-to-server chunking will follow in a separate PR pair; the DSP IR upload has the same limitation, so this is not blocking.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Just noting for the record: large uploads over remote access may still fail until the client-to-server chunking you mentioned lands. Fine to handle in the follow-up PR pair, the DSP IR upload has the same limitation today.
````

</details>

<details><summary>[frontend#2942 Always show the banner for start to listen also in game](https://github.com/music-assistant/frontend/pull/2942) `M` 🔴 17d · almost ready · needs maintainer attention</summary>

**Author:** TimoPtr · **CI:** green · **Mergeable:** behind · **Head:** `96d13ee6` · **Attention since:** 2026-10-09T14:57:28Z

**Summary**

Moves the single ListenIn instance out of the landing branch to the bottom of the player view so it stays mounted from the landing into the joined game (guests can start/stop listening mid-game). Code is small and correct: showListenIn excludes ended/unsupported/loading states and the instance survives the landing->game transition. It deliberately reverses part of maintainer PR #2547 (Marvin), which removed the listen-along toggle from the in-game view, and it also moves the landing prompt below the join form/Continue button. A maintainer should confirm that product decision. Rest is minor: an inaccurate/overlong comment, a test that does not assert the single-mount it claims, and only one screenshot.

**Next move:** No maintainer review yet; needs a maintainer call on reversing #2547's in-game placement. Copilot nits are not addressed yet.

**Linked support issues:** support#6682

**Copilot** (on head: true, blocking: False): One COMMENTED review on head 96d13ee6 ('changes recommended', 3 findings): assert ListenIn setup runs once to prove persistence (medium), add an after screenshot (low; PR body now has one image, but frontend CLAUDE.md asks for before and after), and fix the inaccurate 'hides itself' test comment (low). None are code bugs.

**Claude review**

- **minor**: Reverses #2547 in-game decision; landing prompt now below join form ([src/views/MusicQuizPlayerView.vue:146](https://github.com/music-assistant/frontend/blob/96d13ee6f8e0a19dabb55784641645fd18f26d5f/src/views/MusicQuizPlayerView.vue#L146)). #2547 intentionally dropped the listen-along toggle from the game view. This PR brings it back (at the bottom, so the countdown stays visible) and also moves the landing toggle under the join form/Continue button. Not a code bug, but a product call a maintainer should confirm (there is also overlap with #2943's volume control, as abb848 noted).

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Thanks! Heads-up that #2547 intentionally removed the listen-along toggle from the in-game view, and this also moves the landing toggle below the join button. Putting it at the bottom keeps the countdown in view, so it may well be fine, but we'd like a maintainer to confirm the placement (and how it fits with the volume control in #2943) before merging.
````

- **minor**: Test comment is wrong and does not check single mount ([tests/views/MusicQuizPlayerView.test.ts:1155](https://github.com/music-assistant/frontend/blob/96d13ee6f8e0a19dabb55784641645fd18f26d5f/tests/views/MusicQuizPlayerView.test.ts#L1155)). The comment says the active control 'hides itself', but ListenIn stays visible while listening (visible = shouldShowListenInToggle || isListeningIn) so the guest can stop. The test also only checks the node exists; asserting mockListenInSetup was called once would actually cover the 'must stay mounted' requirement (same as Copilot's notes).

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Small one in this test: ListenIn stays visible while listening so the guest can stop, so the 'hides itself' part of the comment isn't accurate. Could you also add `expect(mockListenInSetup).toHaveBeenCalledOnce()` after the join? That's what actually proves the instance isn't remounted across the landing to game transition.
````

- **minor**: Overlong comments / change-describing test comments ([src/views/MusicQuizPlayerView.vue:272](https://github.com/music-assistant/frontend/blob/96d13ee6f8e0a19dabb55784641645fd18f26d5f/src/views/MusicQuizPlayerView.vue#L272)). The 5-line template comment and 3-line computed comment restate what the code shows; one line would do. Test comments like 'ListenIn now persists into the joined game' describe the change rather than the current behaviour.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Could you trim the comments a bit? One line above the ListenIn block (e.g. 'Single instance so listening state survives landing to game') is enough, and the test comments should describe current behaviour rather than saying what 'now' changed.
````

Prompt for a new Claude Code session:

````
Repo music-assistant/frontend, PR #2942 (branch show_start_listening_in_game from TimoPtr's fork, head 96d13ee6). In tests/views/MusicQuizPlayerView.test.ts, in the test that emits 'join' from MusicQuizJoinForm and then checks ListenIn (around line 1152-1157): add `expect(mockListenInSetup).toHaveBeenCalledOnce();` after the join so the test proves ListenIn is not remounted across the landing to game transition, and fix the comment to say ListenIn stays mounted so the guest can start or stop listening (it does not hide itself while active). Also in the same file replace comments saying 'ListenIn now persists...' with present-tense descriptions, and in src/views/MusicQuizPlayerView.vue shorten the 5-line template comment above <ListenIn> and the 3-line comment above showListenIn to one line each. Do not change behaviour. Run `pnpm exec vue-tsc --noEmit`, `pnpm lint:check` and `pnpm test:run`.
````

</details>

<details><summary>[frontend#2943 Add a volume control for Music Quiz players in Remote mode](https://github.com/music-assistant/frontend/pull/2943) `M` 🔴 17d · ready to merge · needs maintainer attention</summary>

**Author:** abb848 · **CI:** green · **Mergeable:** behind · **Head:** `35ea766f` · **Attention since:** 2026-10-09T16:31:16Z

**Summary**

Adds a mute toggle (plus a volume slider on desktop) to the Music Quiz player header, shown only in Remote mode when listen-in is supported. A new module-level reactive webPlayerOutput in web_player.ts holds volume/muted, and SendspinPlayer now uses it via toRef and applies the mute before connect. Uses shadcn Button/Slider/Separator, lucide icons, existing translation keys, aria labels, and has tests for the control, view visibility and Sendspin propagation. Small, focused and clean; no issues found.

**Next move:** No maintainer has reviewed yet. The author addressed Copilot's only finding, Copilot now recommends approval, and CI is green. The branch is behind main but has no conflicts.

**Copilot** (on head: true, blocking: False): Latest Copilot review (on head 35ea766f) says approval recommended with 0 open findings. Its one earlier low-severity finding, missing tests for webPlayerOutput reaching setVolume/setMuted, was resolved when the author added two SendspinPlayer tests.

**Claude review**

No findings.

</details>

<details><summary>[frontend#2617 MilkDrop visualizer on cast dashboards](https://github.com/music-assistant/frontend/pull/2617) `XL` · not ready yet · waiting for author</summary>

**Author:** jozefKruszynski (MEMBER) · **CI:** All green on head: Test and Lint, Verify, CodeQL, Security Checks success; auto-approve skipped. · **Head:** `843c0a3` · merge conflict (src/components/VisualizerCanvas.vue), 25 commits behind main (117 ahead, diverged)

**Summary**
MilkDrop on cast dashboards (adaptive quality ladder, vsync pacing, engine-side artwork recolor, butterchurn v3). Head unchanged since last review; author says he has no time and may draft both PRs. Now conflicts with main in VisualizerCanvas.vue (#3067 isDark) and depends on draft server#5928. One confirmed problem (relay reconnects while covered), screenshots still missing, 11 minors. Schema question resolved: no MIN_SERVER_SCHEMA_VERSION bump needed (best-effort calls).

**Since last run:** Head unchanged. 12:15Z stvncode (team) asked about the backend PR status; 12:27Z the author replied he has had no time, both PRs have drifted from main/dev, and he may put both into draft. Main also gained #3067 which now conflicts.

**Human reviews:** @jozefKruszynski COMMENTED (author replies) on `44ee8f8`. **Open points:** no open points. **Addressed:** 3. **Backlog/spec:** none linked.
**Feedback posted:** none new this run (head unchanged; the earlier review on this head stands).

**Team only**
- Copilot: on head; None Restore test global/prototype overrides after each test, not afterAll → confirmed (minor, tests/ - part 2); None Refresh-rate latch can stick at 30Hz → rejected; None No screenshots for UI changes → confirmed (problem); None Overlapping viewer preference fetches can apply stale responses (useVisualizer.ts:100) → rejected; None Palette slider aria-label not on thumb (VisualizerMenuControl.vue:49, VisualizerConfig.vue:171) → confirmed (minor); None VisualizerCanvasConstrained tests never unmount → confirmed (minor, tests/ - part 2); None config watcher for every session → addressed; None schema gate → addressed; None console.warn spy not restored → addressed; None No MilkDrop over remote connection → rejected
- GPT: ok; problem `src/helpers/visualizer/framePacing.ts:47` 40fps on 120Hz despite 30fps cap → confirmed (downgraded to minor) (intentional per tests, but contradicts the 'at or below' maxFps comment); problem `src/composables/visualizer/useVisualizerCanvasEngine.ts:276` player watcher reconnects relay while covered → confirmed (teardown leaves initialized true; main gated on engine); minor `src/helpers/visualizer/adaptiveQuality.ts:12` history comment → confirmed ()
- Gemini: ok; problem `src/composables/visualizer/useVisualizerCanvasEngine.ts:152` rebuild picks a new random preset and resets adaptive state → confirmed (downgraded to minor) (only on rebuilds to/from ladder floor; reset is the designed per-preset behaviour); problem `src/composables/visualizer/useVisualizerCanvasEngine.ts:160` superseded createEngine treated as init failure → confirmed (downgraded to minor) (needs cover/uncover or quality change during chunk load; same pattern on main); problem `src/helpers/visualizer/adaptiveQuality.ts:117` ceiling set before payoff verdict blocks revert → confirmed (downgraded to minor) (stays one level lower until the next preset change); minor `src/helpers/visualizer/adaptiveQuality.ts:11` history comments → confirmed (duplicate of GPT) ()
- Own review: 0 critical, 4 problem, 16 minor.
  - problem `src/composables/visualizer/useVisualizerCanvasEngine.ts:276`: playerId watcher reconnects the relay while covered (initialized stays true after teardown); main gated it on engine, which teardown nulls, so this is a regression: a player switch with the fullscreen player open leaves a hidden second relay socket streaming. Fix: `if (initialized && !options.covered())`.
  - problem `src/components/VisualizerCanvas.vue`: Merge conflict with main #3067 (Vuetify theme read -> isDark). New useVisualizerPalette.ts:18,49 still reads vuetify.theme.current; should switch to isDark on rebase (and its test drop the vuetify mock).
  - problem `(PR body)`: UI changes (settings slider + switch, OSD menu slider, recolored visualizer) but no before/after screenshots. (already raised by Copilot https://github.com/music-assistant/frontend/pull/2617#discussion_r4233179430)
  - problem `(dependency)`: Depends on server#5928 (draft, dirty): dashboard/viewer_preferences, milkdrop_visualizer/config, milkdrop_visualizer/report_capability do not exist on server dev. Calls are best-effort/quiet so nothing breaks, but the cast feature is inert until the server PR lands; lockstep means they should land together. No MIN_SERVER_SCHEMA_VERSION bump needed (answers last run's open question).
  - minor `src/helpers/visualizer/adaptiveQuality.ts:10`: History comment ('used to live here... removed rather than hardened'); similar in useVisualizerPalette.ts:7 and useVisualizerPalette.test.ts:2-3.
  - minor `src/composables/visualizer/useVisualizerPalette.ts:96`: paletteActive/rampActive returned but unused outside the test (dead exports).
  - minor `src/views/settings/VisualizerConfig.vue:171`: Slider label passed as aria-label (goes to SliderRoot); the wrapper's thumb-label is what names the focusable thumb. Same at VisualizerMenuControl.vue:49. (already raised by Copilot (review 5474847427, previously-missed section))
  - minor `src/composables/visualizer/useVisualizerEngine.ts:170`: maxFps comment says 'at or below it' but pacing deliberately renders 40fps under a 30fps cap on 120Hz (pacedIntervalMs test asserts it); either fix the comment or pace at <= cap.
  - minor `src/composables/visualizer/useVisualizerCanvasEngine.ts:152`: Every engine rebuild calls applyPreset(0), which in random mode picks a new preset; on adaptive displays the rebuild to/from the ladder floor swaps the preset and resets the controller's per-preset state.
  - minor `src/composables/visualizer/useVisualizerCanvasEngine.ts:160`: initialize() treats a superseded createEngine (cover/uncover or quality change during the chunk load) as a start failure: false 'failed to start' report, closes the fresh relay and resets initialized while the newer engine installs without a relay. Narrow timing window; check engineRequestId instead of engine === null.
  - minor `src/helpers/visualizer/adaptiveQuality.ts:131`: On a level's second failure ceiling is set to the next level before the payoff verdict, so a 'did not pay' revert is clamped and stays at the lower level until the next preset change.
  - minor `src/plugins/visualizer-relay.ts:100`: Docstring style mixed: Sphinx ':param:' (here, quality.ts boundedRenderSize, dashboard_viewer_access.ts, VisualizerEngine interface) next to JSDoc '@param' (reportVisualizerRender, createVisualizerEngine).
  - minor `src/plugins/visualizer-relay.ts:200`: Repeated Math.round(x * 10) / 10 / *100 rounding literals; a small round helper would do.
  - minor `src/plugins/visualizer-relay.ts:1`: File sizes over the 300-400 line guideline: visualizer-relay.ts 531, useVisualizerEngine.ts 481, VisualizerConfig.vue 480, VisualizerMenuControl.vue 432.
  - minor `(scope)`: Not single-purpose: also bundles the butterchurn v3 bump, Fully Kiosk param restore (restoreStrayViewerParams), SW auto-update for dashboard viewers (ReloadPrompt.vue) and remote error reporting.
  - minor `package.json:38` (tests/part 2): butterchurn-presets moves from 2.4.7 to the upstream 3.0.0-beta.4 (npm 'beta' tag, latest is still 2.4.7), but the PR body only mentions the butterchurn engine moving to v3. The bump is coupled to the v3 preset format change in presetLibrary.ts, so it belongs here, but it should be mentioned in the description given the 'no dependency bumps in a feature PR' rule.
  - minor `tests/components/VisualizerCanvas.test.ts:294` (tests/part 2): 'hands the engine a ramp built from the relay's palette' is the same palette and the same assertion as the ramp test in VisualizerCanvasConstrained.test.ts:249. One of the two can go.
  - minor `tests/components/VisualizerCanvasConstrained.test.ts:3` (tests/part 2): The header says a dashboard viewer 'tints in a shader instead of through the CSS compositor', but this PR removes the CSS tint for every session, so that distinction no longer exists. Drop or reword it.
  - minor `tests/composables/visualizer/useVisualizer.test.ts:2` (tests/part 2): The 7-line header says any session with no stored preference follows show_on_dashboards, but the test at the 'leaves a regular session off' case asserts the opposite for regular sessions (only dashboard viewers follow it). Shorten it and make it accurate.
  - minor `tests/composables/visualizer/useVisualizerEngine.test.ts:38` (tests/part 2): The comment says the capability flags must be present even when false, but the `default` export of the butterchurn mock has supportsPaletteColors without supportsPaletteRamp. Harmless today, but it is inconsistent with the comment.

Ready to post (minor, not posted):

```text
[!NOTE] (team to post if wanted) src/helpers/visualizer/adaptiveQuality.ts:10
History comment ('used to live here... removed rather than hardened'); similar in useVisualizerPalette.ts:7 and useVisualizerPalette.test.ts:2-3.
```

```text
[!NOTE] (team to post if wanted) src/composables/visualizer/useVisualizerPalette.ts:96
paletteActive/rampActive returned but unused outside the test (dead exports).
```

```text
[!NOTE] (team to post if wanted) src/views/settings/VisualizerConfig.vue:171
Slider label passed as aria-label (goes to SliderRoot); the wrapper's thumb-label is what names the focusable thumb. Same at VisualizerMenuControl.vue:49.
```

```text
[!NOTE] (team to post if wanted) src/composables/visualizer/useVisualizerEngine.ts:170
maxFps comment says 'at or below it' but pacing deliberately renders 40fps under a 30fps cap on 120Hz (pacedIntervalMs test asserts it); either fix the comment or pace at <= cap.
```

```text
[!NOTE] (team to post if wanted) src/composables/visualizer/useVisualizerCanvasEngine.ts:152
Every engine rebuild calls applyPreset(0), which in random mode picks a new preset; on adaptive displays the rebuild to/from the ladder floor swaps the preset and resets the controller's per-preset state.
```

```text
[!NOTE] (team to post if wanted) src/composables/visualizer/useVisualizerCanvasEngine.ts:160
initialize() treats a superseded createEngine (cover/uncover or quality change during the chunk load) as a start failure: false 'failed to start' report, closes the fresh relay and resets initialized while the newer engine installs without a relay. Narrow timing window; check engineRequestId instead of engine === null.
```

```text
[!NOTE] (team to post if wanted) src/helpers/visualizer/adaptiveQuality.ts:131
On a level's second failure ceiling is set to the next level before the payoff verdict, so a 'did not pay' revert is clamped and stays at the lower level until the next preset change.
```

```text
[!NOTE] (team to post if wanted) src/plugins/visualizer-relay.ts:100
Docstring style mixed: Sphinx ':param:' (here, quality.ts boundedRenderSize, dashboard_viewer_access.ts, VisualizerEngine interface) next to JSDoc '@param' (reportVisualizerRender, createVisualizerEngine).
```

```text
[!NOTE] (team to post if wanted) src/plugins/visualizer-relay.ts:200
Repeated Math.round(x * 10) / 10 / *100 rounding literals; a small round helper would do.
```

```text
[!NOTE] (team to post if wanted) src/plugins/visualizer-relay.ts:1
File sizes over the 300-400 line guideline: visualizer-relay.ts 531, useVisualizerEngine.ts 481, VisualizerConfig.vue 480, VisualizerMenuControl.vue 432.
```

</details>

<details><summary>[server#6882 Let synced lyrics lead the AI Radio post onset](https://github.com/music-assistant/server/pull/6882) `M` 🔴 14d · ready to merge · auto approved · `needs a maintainer to queue` · `unresolved conversations`</summary>

**Author:** jpittelkow (CONTRIBUTOR) · **Head:** `4734ce6` (a merge of dev made through GitHub's "Update branch" by the Bot-MArley account at 2026-10-22T12:16Z, before this run; the PR's own patch is identical to 7b9eed3) · **CI:** green · merges cleanly, 0 behind · single provider (ai_radio), 3 files · no linked backlog item · **Attention since:** 2026-10-12T20:30:11Z

**Summary**

Synced lyrics set the post onset unless the audio analysis onset is more than 5 s later; the two lookups run in parallel and fall back to the analysis onset on timeout. One existing test now expects a lyrics lookup, which is the documented cost (extra lookup, capped at 8 s).

**Human reviews**

- marcelveldt (maintainer), [comment](https://github.com/music-assistant/server/pull/6882#issuecomment-6122612545): late-lyrics concern. The author [answered with data](https://github.com/music-assistant/server/pull/6882#issuecomment-6132089259) and marcelveldt has not come back, so the point counts as addressed. He may still want to choose between the plain rule and the author's "voice never stops" guard.
- No changes requested. Bot-MArley's approval (2026-10-20T14:35Z, on 7b9eed3) is shown by GitHub against the current head.
- Copilot reviewed the head 4734ce6 at 12:42Z: one low open point, again about the PR description ([r4348431455](https://github.com/music-assistant/server/pull/6882#discussion_r4348431455); also notes the extra lyrics-lookup wait); no code findings. Lint and test are green. Not re-queued: the unresolved conversation persists.
- Merge-queue request failed earlier on an unresolved conversation: Copilot's thread [r4240087918](https://github.com/music-assistant/server/pull/6882#discussion_r4240087918) (shorten the PR description), which marcelveldt told the author not to do. A maintainer can resolve it and queue.

**Review: Claude**

- **minor**, `music_assistant/providers/ai_radio/constants.py:173`: the comment on `POST_ANALYSIS_ONSET_LEAD` retells the listening study.

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Small nit: the comment on `POST_ANALYSIS_ONSET_LEAD` reads like study notes. Something like `# the analysed onset replaces the lyric one only when it is this much later` is enough; the data already lives in the PR description.
```
[music_assistant/providers/ai_radio/constants.py:173](https://github.com/music-assistant/server/pull/6882/files)

**Review: Copilot**

Last review on 7b9eed3 ("needs a closer look", one open description thread, no code problems). A request by Bot-MArley at 12:39Z for the new head is pending, so it is not queued this run.

**Review: GPT (gpt-6.1-sol)**

No findings.

**Note:** the earlier approval body used the header "MArk-BotMA" and a "Generated by Claude Code" footer, which pr-triage CLAUDE.md forbids; the posting script should be checked.

</details>

<details><summary>[aioslimproto#580 Fix the Now Playing progress bar and elapsed/remaining time on JiveLite](https://github.com/music-assistant/aioslimproto/pull/580) `M` 🔴 11d · ready to merge · needs maintainer attention</summary>

**Update 2026-10-27T18:34Z:** Review posted (<https://github.com/music-assistant/aioslimproto/pull/580#pullrequestreview-5672466934>), no requested changes. Author pinged Marvin again on 2026-10-27. Minor, not posted: the 4-line history comment at `cli.py:910` should be one line about the current code; `_drop_empty_quality_fields` (`cli.py:1597`) has a multi-line internals docstring and sits above the public `create_player_item`. GPT and Gemini: the same two. `Verify` is red, probably the missing label.

```
Small style nits: shorten the comment at cli.py:910 to one line describing the current code, and give `_drop_empty_quality_fields` a one-line docstring and move it below `create_player_item`.
```


**Author:** lawrence-jeff · **CI:** failed · **Mergeable:** unstable · **Head:** `e9350c21` · **Attention since:** 2026-10-15T22:35:53Z

**Summary**

Changes the shape of the status reply to match LMS so JiveLite's Now Playing bar works: waitingToPlay is sent as 1 only while BUFFERING/BUFFER_READY, mode/queue/volume are no longer gated on player.powered, song fields are sent only when a track is loaded, and empty quality fields are dropped from playlist_loop. The logic is correct and small, and new tests cover each case. Marvin's buffering feedback (also raised by Copilot) is addressed in e9350c2. Only minor comment/docstring style nits. The only CI failure is the label check: a maintainer has to add the `bugfix` label.

**Next move:** Author pushed e9350c2 and replied to Marvin's waitingToPlay feedback. Waiting on maintainer re-review, the bugfix label (needed for the Verify check) and merge.

**Copilot** (on head: true, blocking: False): Copilot's first review (cc68dabb) flagged that waitingToPlay should be sent during BUFFERING/BUFFER_READY. Its latest review is on head e9350c21: 'Approval recommended', 0 open findings, and the earlier finding is marked resolved.

**Claude review**

- **minor**: Comment describes the old behaviour and is longer than needed ([aioslimproto/cli.py:910](https://github.com/music-assistant/aioslimproto/blob/e9350c2195a4228823c1a17baca609c4dfce8cf9/aioslimproto/cli.py#L910)). The 4-line comment ends with 'Gating on power hid the whole queue ... after a server boot', which describes what changed rather than the current code. One line along the lines of 'Like LMS statusQuery, power is only a reported field and gates nothing' is enough.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Small nit on the comment above the result dict: the last sentence explains what the old power gating broke, which belongs in the PR description rather than the code. Could you cut it down to one line, e.g. "Like LMS statusQuery, power is just a reported field and does not gate the rest"?
````

- **minor**: Private helper has a multi-line docstring about internals, placed among public functions ([aioslimproto/cli.py:1597](https://github.com/music-assistant/aioslimproto/blob/e9350c2195a4228823c1a17baca609c4dfce8cf9/aioslimproto/cli.py#L1597)). _drop_empty_quality_fields has a 6-line docstring that explains the Lua truthiness and why it is not applied in playlist_item_from_media_details. Private functions should get a one-line docstring and go at the bottom of the module, after the public create_player_item.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

`_drop_empty_quality_fields` is a private helper, so a one-line docstring is enough (e.g. "Drop empty quality keys; clients treat an empty string as set."). Could you also move it below `create_player_item`, so the private helpers sit after the public functions?
````

</details>

<details><summary>[aioslimproto#581 Let an application add its own routes to the CLI web server](https://github.com/music-assistant/aioslimproto/pull/581) `M` 🔴 11d · ready to merge · needs maintainer attention</summary>

**Update 2026-10-27T18:34Z:** Review posted (<https://github.com/music-assistant/aioslimproto/pull/581#pullrequestreview-5672466213>), no requested changes. Author asked again on 2026-10-27 for next steps (open point waiting on MarvinSchenkel: is this generic route hook the wanted approach?). Minor, not posted: `server.py:53` docstring is about 11 lines and repeats `cli.py`; `cli.py:224` says routes "cannot replace /jsonrpc.js or /cometd" but passing those paths makes `start()` raise `RuntimeError`; GPT: private `_started` test helper sits above the public tests (`tests/cli_test.py:1052`).

```
Two docstring nits: cut the extra_routes entry in server.py:53 to 2-3 lines, and fix the cli.py:224 wording (those paths raise a RuntimeError in start()).
```


**Author:** lawrence-jeff · **Head:** `9f3f82b9` · **Attention since:** 2026-10-15T23:35:58Z · **Mergeable:** clean

**Summary**

Lets an application register extra routes on the CLI web server. Whole diff read this run (earlier run was incomplete). One minor docstring finding, no problems. CI green, no changes requested.

**Next move:** A maintainer review and merge.

**Copilot:** No Copilot gate for this repo; a Copilot review exists on the head (no open findings).

**Claude review** (0 critical, 0 problems, 1 minor)

1. **minor**, [aioslimproto/server.py:53](https://github.com/music-assistant/aioslimproto/blob/9f3f82b9b55b0dc1681743976b496fcdacacbade/aioslimproto/server.py#L53): extra_routes docstring explains aiohttp internals at length. The 11-line entry covers router freezing, route matching order and the unauthenticated listener. A caller needs less than this, and the aiohttp details are already covered by its own docs and by test_the_routes_are_matched_in_the_order_given.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The extra_routes docstring is quite long and goes into how aiohttp's router works. Could you cut it down to what a caller needs: {path: handler}, passed at construction, needs cli_port_json, and the handlers must do their own auth? The rest is aiohttp behavior.
````

</details>

<details><summary>[frontend#3015 Add listing counts and seeded random sorting](https://github.com/music-assistant/frontend/pull/3015) `XL` 🔴 8d · ready to merge · needs maintainer attention</summary>

**Author:** dmoo500 · **CI:** green · **Mergeable:** behind · **Head:** `cb2936a6` · **Attention since:** 2026-10-18T15:46:52Z

**Summary**

Adds 'View all (N)' totals to the artist shelves using the new server count commands, caps the albums and singles/EP shelves at the newest 50, and turns on seeded random sorting in paged library and genre listings. MIN_SERVER_SCHEMA_VERSION goes up to 98, which matches server dev (the count commands and random_seed are there). The code is correct and well tested, and CI is green. I found only minor KISS and cleanup points: the album/single counts duplicate data the page already fetches, and some stale-request guards left over from a removed pagination loop are now redundant. The PR also bundles two features.

**Next move:** No maintainer has reviewed yet. The author addressed every Copilot round and the latest Copilot review on head is clean, CI is green, and the branch is only behind main.

**Copilot** (on head: true, blocking: False): Copilot reviewed 5 times. Its earlier findings were a missing top-tracks fallback on rejection, stale fallbacks after navigation, an unrestored console.error spy, cached-empty top tracks leaving skeletons, and year-boundary pagination dropping newer releases plus requests continuing after unmount. The author fixed each one in follow-up commits. Its latest review, on head cb2936a6, says 'Approval recommended, no open issues'.

**Claude review**

- **minor**: Album/single counts duplicate the full list already fetched ([src/composables/useArtistRowData.ts:275](https://github.com/music-assistant/frontend/blob/cb2936a6995f7d6147168a1596c76ed53f18b58c/src/composables/useArtistRowData.ts#L275)). fetchReleases already loads the complete, type-filtered release list (limit: 0) for each shelf, so its length is the total. fetchReleaseCount and artistAlbumsCountBySource add an extra request per shelf and about 60 lines of code plus tests for a number the page already has. For a provider artist the server even computes the count by loading the same full listing again.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The albums and singles/EP shelves already fetch the full typed list (`limit: 0`) before slicing to 50, so `albumReleases.get(source)?.length` is already the total. Could we drop `fetchReleaseCount`/`artistAlbumsCountBySource` and derive the count from that list? It saves two requests per artist page and a fair amount of code. The separate count commands still make sense for appears-on, discography and tracks, which are now paged.
````

- **minor**: Redundant stale-request guards in fetchReleases ([src/composables/useArtistRowData.ts:255](https://github.com/music-assistant/frontend/blob/cb2936a6995f7d6147168a1596c76ed53f18b58c/src/composables/useArtistRowData.ts#L255)). The disposed check and the mappingsIdentity comparison inside the fetchReleases loader repeat what useRowRequests.fetchOnceValue already does: it drops a response once the identity has changed. They look like leftovers from the year-boundary pagination loop that was removed later. A plain loadArtistReleases call would do. In the same spirit, the refetch prefixes 'appears_on_count', 'discography_count' and 'artist_tracks_count' are already covered by the 'appears_on', 'discography' and 'artist_tracks' prefix matches.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Now that the paging loop is gone, the `disposed`/`mappingsIdentity` checks inside the `fetchReleases` loader repeat what `useRowRequests` already does: it drops responses for a changed identity. Could this go back to a plain `loadArtistReleases(artist, source, { limit: 0, albumTypes })` call? Also, `forget()` matches keys by prefix, so the extra `*_count` entries in `refetchOnLibraryChange` are already covered by `appears_on`, `discography` and `artist_tracks`.
````

- **minor**: appears_on meta shows a zero count, unlike the other rows ([src/views/ArtistDetails.vue:330](https://github.com/music-assistant/frontend/blob/cb2936a6995f7d6147168a1596c76ed53f18b58c/src/views/ArtistDetails.vue#L330)). The other rows show their meta only when the count is truthy. appears_on checks only for undefined, so a count of 0 (for example a provider artist, where the loader returns 0) renders as '0 · <hint>' in the rows editor.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Small inconsistency: the other rows hide their count when it is 0, but `appears_on` checks only for `undefined`, so a provider artist (count 0) shows '0 · …' in the rows editor. Using the same truthy check as the other rows keeps them consistent.
````

- **minor**: Count appended by string concatenation instead of a translation key ([src/components/details/ReleaseShelf.vue:139](https://github.com/music-assistant/frontend/blob/cb2936a6995f7d6147168a1596c76ed53f18b58c/src/components/details/ReleaseShelf.vue#L139)). 'View all (N)' is built as `${$t('view_all')} (${count})`, and the aria label is built the same way. Some languages place the count differently, so an en.json key with a {count} placeholder would let Lokalise translators handle it.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Could the 'View all (N)' label use a translation key with a `{count}` placeholder in en.json, for both the text and the aria label, instead of appending ` (N)` in code? That leaves the count's placement and formatting to the translators.
````

- **minor**: PR bundles two unrelated features ([src/composables/useItemsListing.ts:174](https://github.com/music-assistant/frontend/blob/cb2936a6995f7d6147168a1596c76ed53f18b58c/src/composables/useItemsListing.ts#L174)). Shelf counts with the 50-item cap and seeded random sorting for paged listings are independent changes that touch different files. The project asks for small, single-purpose PRs. They would be easier to review and revert separately, though both are already reviewed here.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

This PR bundles two independent features: artist shelf counts and seeded random sorting for paged listings. They're both in good shape, but next time a separate PR for each would be easier to review and revert.
````

</details>

<details><summary>[frontend#3033 Fix provider icon missing from list rows after a reload](https://github.com/music-assistant/frontend/pull/3033) `S` 🟡 6d · ready to merge · needs maintainer attention</summary>

**Update 2026-10-29 (run 13:00Z), head f094578c:** only a merge of main since the last review; fix and regression test unchanged and correct, CI green, no findings. Waiting for a Team approval. Maintainer call: the frontend CLAUDE.md asks for before/after screenshots; author said not needed (reactivity fix).

**Author:** pierosavi (maintainer) · **Head:** `48a2959` · **CI:** green · merges cleanly, not behind main · **Attention since:** 2026-10-20T14:31:08Z · no linked backlog item

**Summary**

Moves the `showProvider` default of `ItemsListing` from a value frozen at import into a computed that follows the loaded providers (same pattern as `showFavorite`). 36 additions, one test.

**Human reviews**

- pierosavi (the author) answered Copilot's screenshot request with "Not needed" at 11:43Z ([thread](https://github.com/music-assistant/frontend/pull/3033#discussion_r4347889163)). Frontend `CLAUDE.md` says to always include before and after screenshots, so a maintainer has to decide whether to accept that. No other human review, no approval.

**Review: Claude**

- **minor**, `tests/components/ItemsListing.test.ts:2453`: the test reads the internal computed through a `vm` cast.

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Small nit on the test: it reads `showProviderIcon` off the vm, so renaming the computed breaks it without any behaviour change. Checking the `showProvider` prop on a rendered `ListviewItem` would be sturdier. Not blocking.
```
[tests/components/ItemsListing.test.ts:2453](https://github.com/music-assistant/frontend/pull/3033/files)

**Review: Copilot**

Reviewed the current head: needs a closer look, only because before/after screenshots are missing.

**Review: GPT (gpt-6.1-sol)**

No findings.

**For a maintainer:** accept "Not needed" for the screenshots? A backport to stable would need a manual port (cherry-pick conflicts).

</details>

<details><summary>[frontend#3010 Automate frontend backports for the stable server release](https://github.com/music-assistant/frontend/pull/3010) `L` `behind` · almost ready · waiting for author</summary>

**Update 2026-10-27T19:32Z:** re-reviewed head `3746f95`.

**Summary:** CI-only PR (548+/15-, L) that automates frontend stable backports: it adds `backport-to-stable.yml` (cherry-picks labeled main PRs onto `backport/<pin>.postN` and resets `stable` to the server's pin), `stable-release.yml` (dispatches release on merge), a `stable_release_notes.py` notes generator, and `.post` handling in `release.yml`. It is a close copy of the server workflow, but it uses the older push-path PR lookup, which the server has since hardened against association lag. CI is green and the PR merges cleanly. It is 43 commits behind main.

**Human reviews**
- @marcelveldt (author) replied to all five Copilot threads. Two were fixed (c716ffa1, fd838328) and three were declined as too unlikely (release dispatch race, version reuse in the merge window, server cycle advancing mid-release). All are addressed.
- @stvncode ([comment](https://github.com/music-assistant/frontend/pull/3010#discussion_r4375436132), `backport-to-stable.yml:130`, current head): if `stable` is reset to a pin from before this PR, the new workflows disappear from `stable` and auto-release stops without any warning. He asks for a warning or skip, or for it to be documented. **Open**: no reply from the author since 2026-10-26. (The README already mentions it partly: "a fix to the release workflows reaches the stable channel only with that reset". Today `stable` = `2.17.297.post1` = the server pin, so the bootstrap cherry-pick in the PR body works. The risk only comes back if the next server X.Y.0 pins a main release cut before this PR merges.)

**Copilot:** latest review is on 3746f956 (current head). It reports no open issues and asks for an end-to-end check by a maintainer.

**Findings**
- Claude: no new findings of its own. Confirms GPT's problem below.
- GPT (problem, confirmed): [backport-to-stable.yml:56-64](https://github.com/music-assistant/frontend/blob/3746f956343a63aeb9b8b63c5943edd1c869c0e5/.github/workflows/backport-to-stable.yml#L56-L64) uses a single `listPullRequestsAssociatedWithCommit` on push. The commit-to-PR association can lag the push, so a PR labeled before merging can be skipped without any error, and no later event retries it. The server's `backport-to-stable.yml` (lines 43-80) already parses `(#N)` from the squash subject and retries `pulls.get` up to 5 times, then calls `setFailed`. The comment there says this lag happens in practice.
- Gemini: no findings.

**Verdict:** almost ready. One commit to port the server's push lookup, plus a reply to (or fix for) @stvncode's open point.

Fix:
```diff
             if (context.eventName === 'push') {
+              const labelled = pr => pr.labels.some(l => l.name === label);
+              const unconfirmed = [];
               for (const commit of context.payload.commits) {
-                const { data: prs } = await github.rest.repos.listPullRequestsAssociatedWithCommit({
-                  owner: context.repo.owner,
-                  repo: context.repo.repo,
-                  commit_sha: commit.id,
-                });
-                const pr = prs.find(p => p.merge_commit_sha === commit.id && wanted(p));
-                if (pr) result.push(entry(pr));
+                // Squash subjects end with the PR number; the commit-to-PR association lags the push.
+                const number = commit.message.split('\n')[0].match(/\(#(\d+)\)$/)?.[1];
+                if (!number) {
+                  const { data: prs } = await github.rest.repos.listPullRequestsAssociatedWithCommit({
+                    owner: context.repo.owner,
+                    repo: context.repo.repo,
+                    commit_sha: commit.id,
+                  });
+                  const pr = prs.find(p => p.merge_commit_sha === commit.id && wanted(p));
+                  if (pr) result.push(entry(pr));
+                  continue;
+                }
+                for (let attempt = 1; ; attempt++) {
+                  const { data: pr } = await github.rest.pulls.get({
+                    owner: context.repo.owner,
+                    repo: context.repo.repo,
+                    pull_number: Number(number),
+                  });
+                  if (!labelled(pr)) break;
+                  if (wanted(pr) && pr.merge_commit_sha === commit.id) {
+                    result.push(entry(pr));
+                    break;
+                  }
+                  if (attempt === 5) {
+                    unconfirmed.push(`#${number}`);
+                    break;
+                  }
+                  await new Promise(resolve => setTimeout(resolve, 3000));
+                }
+              }
+              if (unconfirmed.length) {
+                core.setFailed(`Could not confirm the merge of labelled ${unconfirmed.join(', ')}, backport manually`);
               }
             } else if (context.payload.label?.name === label) {
```

Prompt for a new Claude Code session:
```
In music-assistant/frontend PR #3010 (branch for "Automate frontend backports for the stable server release"), edit .github/workflows/backport-to-stable.yml. In the `find` job's github-script, the push branch currently resolves each pushed commit to a PR with a single listPullRequestsAssociatedWithCommit call. That association lags the push, so labeled PRs can be silently skipped. Replace that loop with the logic from music-assistant/server .github/workflows/backport-to-stable.yml (the `if (context.eventName === 'push')` block): parse `(#N)` from the commit subject, fall back to listPullRequestsAssociatedWithCommit when there is no number, otherwise retry pulls.get up to 5 times (3s apart) until the PR is merged with merge_commit_sha === commit.id, skip PRs without the label, and core.setFailed listing unconfirmed PRs. Keep base ref 'main'. Do not change anything else. Also reply to stvncode's review comment at backport-to-stable.yml:130 (stable reset to a pre-PR pin drops the new workflows), either by adding a warning in the sync step when .github/workflows/stable-release.yml is missing on the reset commit, or by explaining why the README note is enough.
```

</details>


<details><summary>[frontend#2688 Improve player card hierarchy and playback status](https://github.com/music-assistant/frontend/pull/2688) `L` · not ready yet · waiting for author</summary>

**Author:** trisweb · **CI:** green · **Mergeable:** dirty · **Head:** `a1dde528`

**Summary**

Redesigns player cards (stable title position, now-playing AudioLines indicator, inline 'Selected' badge, compact idle cards) and makes the player list strictly alphabetical by removing the selected/active-first ordering and its two preferences. The ordering removal contradicts marcelveldt's explicit direction (keep Sonos-style priority ordering with toggles, only freeze order while the panel is open); the author agreed to revert it on 2026-09-03 but has not pushed since. The visual changes look fine. Branch has merge conflicts (dirty). Marcel's ask about keeping the player icon consistently next to the name is still open.

**Next move:** Author agreed on 2026-09-03 to restore the sort preferences and look at the player-icon feedback but has not pushed since; branch also has merge conflicts.

**Copilot** (on head: true, blocking: True): One medium finding on head a1dde528: the global alphabetical ordering contradicts unresolved maintainer direction; keep priority-aware ordering and freeze the panel order on open instead.

**Claude review**

- **problem**: Priority ordering and preferences removed against maintainer direction ([src/composables/useOrderedPlayers.ts:21](https://github.com/music-assistant/frontend/blob/a1dde528976e1b31368069a39666443eda3a91ec/src/composables/useOrderedPlayers.ts#L21)). useOrderedPlayers is now alphabetical-only for every consumer (PlayerSelect, CommandCenter, onboarding, AI radio, Discover), and the 'show selected/active players first' toggles are deleted. marcelveldt asked to keep the selected → playing → alphabetical default with toggles and only stop the list from jumping while the panel is open; the author agreed to that but the change is still in the PR.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The sorting change is still in here: useOrderedPlayers is now plain alphabetical everywhere and the two ordering toggles are gone. As discussed with Marcel, please restore the priority ordering and its preferences, and instead snapshot the order when the player panel opens so selecting a player doesn't make the list jump. That also lets you drop the separate prioritizeSelectedPlayer helper for the Discover shelf.
````

- **minor**: Orphaned translation keys ([src/translations/en.json:2674](https://github.com/music-assistant/frontend/blob/a1dde528976e1b31368069a39666443eda3a91ec/src/translations/en.json#L2674)). With this PR, player_select.show_active_players_first, show_selected_player_first and player_tip.selected_player are no longer referenced. Moot once the ordering preferences are restored, but selected_player still becomes unused.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Small one: player_tip.selected_player is no longer used after this change (and the two ordering keys too, if they stay removed), so they can be dropped from en.json.
````

- **minor**: Duplicated indicator and badge markup ([src/components/PlayerCardTitle.vue:40](https://github.com/music-assistant/frontend/blob/a1dde528976e1b31368069a39666443eda3a91ec/src/components/PlayerCardTitle.vue#L40)). The playback indicator span and Selected badge are copy-pasted in both the member-list and single-title branches; a small sub-component or shared template block would keep them in sync.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The playing indicator and Selected badge are duplicated in both title layouts. Could you pull them into one small component so they can't drift apart?
````

- **minor**: Unrelated hardcoded footer shadow ([src/layouts/default/Footer.vue:118](https://github.com/music-assistant/frontend/blob/a1dde528976e1b31368069a39666443eda3a91ec/src/layouts/default/Footer.vue#L118)). Adds a scoped box-shadow with a hardcoded black color to the Vuetify footer, which is outside the player-card scope and not themed for light/dark.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The footer box-shadow seems unrelated to the player card work and uses a hardcoded black. Could you drop it here, or use a themed Tailwind shadow in a separate PR?
````

</details>

<details><summary>[frontend#2859 AI Radio: Add RSS feed support for sections (#6565)](https://github.com/music-assistant/frontend/pull/2859) `M` · almost ready · waiting for author</summary>

**Author:** FrankGiesecke · **CI:** green · **Mergeable:** dirty · **Head:** `1cd4fc1c`

**Summary**

Adds a per-section RSS feed editor (url + max_articles) and a <rss_feed> placeholder chip to the AI Radio SegmentRow, plus compile/decompile support in helpers/ai_radio.ts. Code is clean and uses shadcn-vue/lucide/en.json correctly. Gaps: no tests for the new normalizeRssFeeds/compile path, SegmentRow.vue grows to 457 lines (over the 300-400 guideline), no screenshots, and the branch has merge conflicts (dirty). Companion server PR music-assistant/server#6541 is still open, so this must land in lockstep with it.

**Next move:** Branch has merge conflicts (dirty), Copilot's test/screenshot feedback is unanswered, and the companion server PR #6541 is still open.

**Copilot** (on head: true, blocking: False): Copilot COMMENTED on head 1cd4fc1c with two low-severity findings: add screenshots/video of the new RSS editor (also required by frontend CLAUDE.md), and add tests for feed normalization and an RSS-enabled compile/decompile round trip. Its overview also notes the editor allows more feeds than the backend accepts.

**Claude review**

- **problem**: No tests for normalizeRssFeeds or RSS compile/decompile ([src/helpers/ai_radio.ts:114](https://github.com/music-assistant/frontend/blob/1cd4fc1c71a8fa66f98b9858a57ae736dbb336b1/src/helpers/ai_radio.ts#L114)). The only test change adds rssFeeds: [] to an existing decompile expectation. Project standards require helper tests, and normalizeRssFeeds (trimming, dropping empty URLs, defaulting and clamping counts) plus the compileHost/decompileHost round trip with feeds have no coverage.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Could you add tests for normalizeRssFeeds (URL trimming, dropping empty entries, defaulting/clamping max_articles) and a compileHost/decompileHost round trip with rss_feeds set? The helper already has compile/decompile tests, so a few cases there would catch payload regressions.
````

- **minor**: SegmentRow.vue now 457 lines; extract the feed editor ([src/components/ai-radio/SegmentRow.vue:159](https://github.com/music-assistant/frontend/blob/1cd4fc1c71a8fa66f98b9858a57ae736dbb336b1/src/components/ai-radio/SegmentRow.vue#L159)). CLAUDE.md asks to keep components under 300-400 lines. The RSS feed list (template block plus add/remove/update functions) is self-contained and would fit well in its own RssFeedsEditor.vue with a v-model.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

SegmentRow.vue is now around 457 lines, above the 300-400 line guideline. The RSS feed list is self-contained, so moving it into a small RssFeedsEditor component with a v-model of AIRadioRssFeed[] would keep SegmentRow lean.
````

- **minor**: Duplicated clamping logic ([src/components/ai-radio/SegmentRow.vue:403](https://github.com/music-assistant/frontend/blob/1cd4fc1c71a8fa66f98b9858a57ae736dbb336b1/src/components/ai-radio/SegmentRow.vue#L403)). updateFeedMaxArticles repeats the round/clamp/default logic that normalizeRssFeeds already has. A small exported clampRssMaxArticles helper in helpers/ai_radio.ts (tested) would keep both in sync.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

updateFeedMaxArticles duplicates the clamp/default logic from normalizeRssFeeds. A small exported helper like clampRssMaxArticles in helpers/ai_radio.ts, used by both, would keep them in sync.
````

- **minor**: No feed count limit while the server caps at 20 ([src/components/ai-radio/SegmentRow.vue:204](https://github.com/music-assistant/frontend/blob/1cd4fc1c71a8fa66f98b9858a57ae736dbb336b1/src/components/ai-radio/SegmentRow.vue#L204)). The companion server PR drops feeds beyond RSS_MAX_FEEDS_PER_SECTION = 20 silently. Disabling the Add feed button at that count would avoid users configuring feeds that are quietly ignored.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The server PR caps a section at 20 feeds and silently drops the rest. Could the Add feed button be disabled once that limit is reached, so users don't configure feeds that get ignored?
````

- **minor**: Unneeded rssFeeds: [] on every template ([src/helpers/ai_radio.ts:184](https://github.com/music-assistant/frontend/blob/1cd4fc1c71a8fa66f98b9858a57ae736dbb336b1/src/helpers/ai_radio.ts#L184)). rssFeeds is optional and every reader already falls back with ?? [] / normalizeRssFeeds, so adding rssFeeds: [] to all six GENERIC_SEGMENT_TEMPLATES is churn.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Since rssFeeds is optional and every read already falls back to an empty list, the rssFeeds: [] lines on the generic templates aren't needed and could be dropped.
````

Prompt for a new Claude Code session:

````
Repo music-assistant/frontend, PR #2859 (branch feature/rss-feed-ui on fork FrankGiesecke/frontend). Follow /home/user/frontend/CLAUDE.md. Tasks: (1) Rebase/merge main to resolve conflicts. (2) In src/helpers/ai_radio.ts export a clampRssMaxArticles(value: unknown): number helper (round, clamp to RSS_MAX_ARTICLES_MIN..RSS_MAX_ARTICLES_MAX, default DEFAULT_RSS_MAX_ARTICLES when not finite) and use it in both normalizeRssFeeds and SegmentRow.vue updateFeedMaxArticles. (3) Add tests in tests/helpers/ai_radio.test.ts for normalizeRssFeeds (trims URLs, drops empty/whitespace URLs, defaults missing max_articles to 5, clamps 0->1 and 50->20, non-array input -> []) and a compileHost/decompileHost round trip where a segment has rssFeeds, asserting sections carry rss_feeds and that sections without feeds omit the key. (4) Optionally move the RSS feed list from src/components/ai-radio/SegmentRow.vue into a new RssFeedsEditor.vue with v-model to bring SegmentRow under ~400 lines, and disable 'Add feed' at 20 feeds (server RSS_MAX_FEEDS_PER_SECTION). (5) Run pnpm exec vue-tsc --noEmit, pnpm lint:check, pnpm test:run. Add before/after screenshots to the PR description. Note the server PR music-assistant/server#6541 must be merged together with this one.
````

</details>

<details><summary>[server#7143 Correct the Alexa player's position from the Echo's own reports](https://github.com/music-assistant/server/pull/7143) `L` · almost ready (reviewed on 45c6ed1) · needs maintainer attention</summary>

**Update 2026-10-23 13:32Z:** Copilot reviewed 45c6ed1 (needs a closer look) and flagged one CRITICAL in code that did not change since its last review: [player_queues/controller.py ~1464](https://github.com/music-assistant/server/pull/7143/files). On a non-flow track change, a position-jump report might overwrite the outgoing track's saved position before `queue.current_item` updates, which would also suppress its final report. Not confirmed: it depends on when the jump is detected, and Alexa itself is flow-only, so other player types would have to hit it. Left for a maintainer; not counted toward the verdict. My PLAYING to PAUSED flicker problem is still open (a review is already posted on this head).

**Update 12:33Z:** ready for review again on head `45c6ed1`, re-reviewed. The last commit adds an announcement guard in `on_player_elapsed_time_corrected` and a tracker branch for item changes while not playing; both cover Copilot's last two CRITICAL threads, and CI is green. The PLAYING to PAUSED flicker problem below still stands (`_correct_position` still sets PLAYING first). A [summary-only review](https://github.com/music-assistant/server/pull/7143#pullrequestreview-5628264191) went out on this head and did not list the flicker; the comment below is still ready to post. Minor: the `_playback_generation += 1` plus its comment is repeated four times and could be a small helper. GPT failed (Copilot CLI 401). Copilot requested on the head 12:33Z.

**Update 21:32Z:** left draft with head `2a61aed`; reviewed now (the delta from d194f4c is the generation guard fix and tests in `alexa/__init__.py`). The four earlier Copilot CRITICAL points are addressed in code (generation bumped before and after each command, queue follows track crossings), but the PLAYING to PAUSED flicker problem below still stands. Copilot has not reviewed this head (request sent 21:35Z); GPT failed (Copilot CLI token returns 401). No new feedback posted: waiting for Copilot on the head.

**Update (second run, 12:33:45Z):** one problem in addition to the minors listed: `alexa/__init__.py:620` `_correct_position` fakes PLAYING and then PAUSED when the Echo reports a pause, so HA and automations see a PLAYING to PAUSED flicker on every voice request. The PR already touches the controller, so it should accept an authoritative paused position there (`on_player_elapsed_time_corrected` / `_get_flow_queue_stream_index`). GPT (gpt-6.1-sol, ok): stale STOPPED report overwriting an MA resume `:603` **confirmed, downgraded to minor**; `_correct_position` multi-line docstring **confirmed**. Copilot requested for d194f4c at 12:37Z (accepted).

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Thanks for the thorough work here. One thing: when the Echo reports STOPPED or PAUSED, `_correct_position` briefly sets the player to PLAYING and then back to PAUSED so the flow queue follows the position. That shows up as a real PLAYING to PAUSED flicker for HA and automations on every voice request. Since this PR already touches the queue controller, could the controller accept an authoritative paused position (e.g. in `on_player_elapsed_time_corrected` / `_get_flow_queue_stream_index`) so the provider can drop the fake PLAYING step?
```
[music_assistant/providers/alexa/__init__.py:620](https://github.com/music-assistant/server/pull/7143/files)


**Author:** nyakaspeter (first-time contributor) · **Head:** `d194f4c` · marked ready again at 12:16Z (the critical gate had redrafted it twice) · **CI:** green · merges cleanly, behind dev by 12 · not auto-approvable (also changes `controllers/player_queues/`) · no linked backlog item (companion PR timlaing/music-assistant-alexa-skill#38)

**Summary**

Polls the skill's `/alexa/playback-state` to correct the Alexa player's elapsed time and play/pause state, and teaches the shared `player_queues` controller to move to the right track when a flow-mode position jump crosses a track boundary. Earlier Copilot findings (stale reports, paused offset, wrong track, blocking poll) look addressed in this head. Does nothing until the skill PR ships.

**Human reviews:** none; no open points.

**Review: Claude** (4 minor)

- **minor**, `music_assistant/providers/alexa/__init__.py:620`: a paused report briefly sets the player to PLAYING so the queue accepts the offset, which emits a PLAYING blip to event listeners.

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Setting the player to PLAYING for one `update_state()` so the queue accepts the paused offset works, but it emits a short PLAYING state to every listener (HA included). Could `on_player_elapsed_time_corrected` accept the authoritative paused offset instead, or could the PLAYING step only run when the offset actually differs?
```
[music_assistant/providers/alexa/__init__.py:620](https://github.com/music-assistant/server/pull/7143/files)

- **minor**, `music_assistant/controllers/player_queues/controller.py:1459`: the track-boundary block duplicates `_update_current_index_from_player` and changes behaviour for every flow-mode player.

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

The track-boundary handling in `on_player_elapsed_time_corrected` repeats the current/next item block from `_update_current_index_from_player`, and it changes behaviour for every flow-mode player on a seek or buffer correction. A shared helper would keep them in sync, and a queue-controller maintainer should look at it.
```
[music_assistant/controllers/player_queues/controller.py:1459](https://github.com/music-assistant/server/pull/7143/files)

- **minor**, `music_assistant/providers/alexa/__init__.py:254`: a 404 from an older skill returns None without backing off, so each Echo is polled every 5 s indefinitely.

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

When the skill API answers 404 (older skill versions), we retry on every 5-second poll per Echo, indefinitely. Could the 404 case also set `_playback_state_retry_at`, with a longer delay?
```
[music_assistant/providers/alexa/__init__.py:254](https://github.com/music-assistant/server/pull/7143/files)

- **minor**, `music_assistant/providers/alexa/__init__.py:252`: `ClientTimeout(total=5)` is a magic number.

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Nit: please move the 5 s timeout of the playback-state request into a named constant next to the other timeouts.
```
[music_assistant/providers/alexa/__init__.py:252](https://github.com/music-assistant/server/pull/7143/files)

**Review: Copilot**

Last review on 492ce35 (not the head): its open CRITICAL (paused correction keeps the wrong track) is addressed by the head commit. A review of d194f4c is pending (request at 12:37:38Z). If it posts a new CRITICAL the gate redrafts the PR.

**Review: GPT (gpt-6.1-sol)**

Failed (empty error, no findings).

**Suggested fix (404 back-off)**

```diff
+PLAYBACK_STATE_UNSUPPORTED_RETRY_DELAY = 600
+PLAYBACK_STATE_TIMEOUT = 5
-            timeout=aiohttp.ClientTimeout(total=5),
+            timeout=aiohttp.ClientTimeout(total=PLAYBACK_STATE_TIMEOUT),
+            if resp.status == 404:
+                provider._playback_state_retry_at = provider.mass.loop.time() + PLAYBACK_STATE_UNSUPPORTED_RETRY_DELAY
+                return None
```

```
In music-assistant/server, PR #7143 (fork branch nyakaspeter:alexa-echo-position, base dev): in music_assistant/providers/alexa/__init__.py make a 404 from /alexa/playback-state set provider._playback_state_retry_at to loop.time() + PLAYBACK_STATE_UNSUPPORTED_RETRY_DELAY (new constant, 600 s) and replace ClientTimeout(total=5) with a PLAYBACK_STATE_TIMEOUT constant. Update tests/providers/alexa/test_echo_position.py so the 404 case backs off too. Run pytest tests/providers/alexa and pre-commit run --all-files. Do not post on GitHub.
```

**For a maintainer:** should a queue-controller owner review the shared-controller change, or should it be split out? Merge before the skill PR #38 ships?

</details>

<details><summary>[server#7220 Update Yandex Music Connect (Ynison) provider to v4.4.10: go-away handling and official-client alignment](https://github.com/music-assistant/server/pull/7220) `XL` · almost ready · needs maintainer attention</summary>

**Update 2026-10-28T17:47Z:** new head 1f5b224, CI green, no critical or problem findings, no review posted (GPT result missing; retried next run). Minor: stale comments/test text from renames, `client` vs `self._ynison` in `_complete_track`, six-field navigation state (KISS). Sage notes the refactor is bundled with the fix; accepted for a provider synced from upstream.


**Author:** trudenboy (CONTRIBUTOR) · **CI:** green (11 success, 6 skipped) · **Head:** `17f7a47` · +4192/−1039 · merges cleanly · out of draft

**Update 2026-10-28 (run 15:38Z):** head 17f7a47 (v4.4.10). Read in full: the delta since 2c0b9b8 (468 lines), constants and reconnect policy, and all of `tests/`. The older parts of `provider.py` were only skimmed, earlier runs read them in full. Each version answers specific Copilot criticals with a fix and a named test; no regression found. Edited tests (`TestSendProgressToYnison` removed, "failed" to "superseded") are explained by moves into `report_status` and are covered again. Copilot has not reviewed the head (last on 984e515); a request was sent, not confirmed on the timeline.

**Summary**
Syncs Ynison to v4.4.10: go-away window, 1/5/30 s reconnect ladder then 300 s, de-duplicated heartbeats, `PlaybackSession`, pure queue helpers, navigation echoes. No migration, no usage-policy concern.

**Human reviews:** none. **Open points:** none. **Backlog/spec:** none linked.
**Feedback posted:** [review on 17f7a47](https://github.com/music-assistant/server/pull/7220#pullrequestreview-5685535086).

**Team only**
- Copilot: not on head.
- GPT: ok; problem `queue_model.py:204` shuffled RADIO queues bypass the 200-item window: confirmed in code (documented behaviour, only unshuffled lists are trimmed), downgraded to minor.
- Sage: ok; bundling many changes in one PR: rejected (version sync of an external repo); `wait_connected` 50 ms polling: minor; stale comments naming removed attributes: minor.
- Own review: 0 critical, 0 problem, 7 minor, among them: an explicit Next can race the 5 s heartbeat and apply old progress to the new item (`ynison_client.py:580`, small window, dev has it too; skip best-effort reports while `_unadopted_navigation` is set); navigation state keeps growing (KISS, maintainer judgment); multi-line private docstring `_signal_track_completion`; test-double copies client registration logic (`_wire_queue_mutation`); stale comments after the rename.


</details>

<details><summary>[server#7297 Show song details from Italian RadioMediaset radio stations](https://github.com/music-assistant/server/pull/7297) `M` `behind dev` · ready to merge · needs maintainer attention</summary>

**Author:** OzGav (Team) · **Head:** `85cee30` · **Run:** 2026-10-29T03:44Z

**Summary**
Adds a branch to the station title parser for RadioMediaset stations (`ARTIST~TRACK~ALBUM~YEAR~...`), shown as "Artist - Track" and used for the artwork lookup with the album. The function is renamed to `parse_station_stream_title`; tests added, existing assertions unchanged. CI green, Copilot approved an earlier commit (this head only rewords a comment), 1 commit behind dev (unrelated). Not auto-approvable: it changes `controllers/` and `helpers/`, not a single provider.

**Human reviews:** none. **Feedback posted:** [review](https://github.com/music-assistant/server/pull/7297#pullrequestreview-5692611056), looks good.

**Team only**
- Claude: 0 problems; 1 minor, optional: the rename adds some churn. GPT and OHF-Sage: no findings.
</details>

<details><summary>[client#334](https://github.com/music-assistant/client/pull/334) `S` · almost ready · needs maintainer attention</summary>

Adds a `statistics` controller with a typed method for each of the 8 server `statistics/*` commands, gated on schema version 100, with tests and a README line. Command names, parameters and return types match server dev and models 1.1.232. Merges cleanly, lint is green, no code issues.

**Human reviews:** none yet.

**Feedback posted:** [review](https://github.com/music-assistant/client/pull/334#pullrequestreview-5705455676), no requested changes.

**For a maintainer:** this makes `statistics/*` part of the client's public API; server#7282/#7283 skipped schema bumps on the grounds that only the bundled frontend used it. Also, schema 100 is only on dev, so every call raises `InvalidServerVersion` against the current nightly (schema 99) and stable.

**Review (team only):** Claude 0 critical, 0 problem, 1 minor (gating all 8 calls on 100 also blocks commands that existed at 99: no real impact). GPT and Sage: no findings.

</details>


<details><summary>[server#7312](https://github.com/music-assistant/server/pull/7312) `L` · almost ready · needs maintainer attention</summary>

By Simanias (CONTRIBUTOR), base dev, merges cleanly, CI green. Moves "show an app cast to a speaker" from the Raumfeld provider into core: when a native player plays nothing itself and a linked protocol player plays an app MA did not start, the player shows that app's source, state, position and media, and transport commands go to the protocol player. Chromecast stop now pauses a playing foreign app that can pause. Replaces #7195. Head 9bf2214 fixes the earlier problem (pause only while playing; no idle wait on a source switch when an app is shown).

**Human reviews:** none by Team members yet. Open: the author asked @marcelveldt, @MarvinSchenkel and @OzGav to look at the core approach (waits on the maintainers).

**Posted:** [review on 0d5d67f](https://github.com/music-assistant/server/pull/7312#pullrequestreview-5722428680); on 9bf2214 only the [thread reply](https://github.com/music-assistant/server/pull/7312#pullrequestreview-5722455484) saying the earlier point is resolved. The new problem below was not posted (the head already has a Bot-MArley review entry).

**Team only:**
- Claude: [PROBLEM] `controller.py:4928` with `chromecast/player.py:196-202`: a standalone Cast device playing a phone's app has no `foreign_protocol_player`, so a source switch takes the `else` branch; the new `stop()` only pauses the app, the wait for IDLE times out, and the paused app stays the active source (Cast trusts its reported source, player.py:3621-3635), overruling the MA queue. Before this PR the stop quit the app. Same on a linked player when selecting the MA queue (paused app still shown). Minor: foreign `current_media` is returned raw, so no palette (frontend falls back to player-level elapsed time); minor: the 5 s track-change hold also applies after MA's own quit if an idle status arrives before the app id changes (unproven). Blast radius: safe because `update_state` clears cached properties (player.py:2185) and protocol updates call `mark_state_dirty` (controller.py:1794); no recursion; hold timer always ends (chromecast/player.py:742). No schema constant changed, no migration.
- GPT: critical `models/player.py:3116` (raw current_media lacks position): rejected, the player-level elapsed time works and the author's test shows position; critical `models/player.py:2047` (paused app over paused MA track drops the foreign player, Play resumes the MA queue): rejected, it is the stated design ("own playback outranks the app unless the app plays over a paused player"); minor docstring `chromecast/player.py:716`: rejected, already within the existing style and no private `:param:` rule violation worth posting.
- Sage: problem `raumfeld/player.py:1086` (room forced IDLE while any linked app is paused): rejected as a problem, narrow case (Spotify Connect started on the room while a Cast app is paused), unproven; minors `controller.py:4928` (no wait for apps that get quit) and `chromecast/player.py:715` (two timers): rejected, the first is covered by my confirmed problem, the second is style only.
- Ready-to-post comment (inline on `music_assistant/controllers/players/controller.py` line 4928):
```
[PROBLEM] This only covers an app on a linked protocol player. A standalone Cast device playing a phone's app has no `foreign_protocol_player`, so it takes the `else` branch: the new `stop()` only pauses the app, the wait for IDLE times out, and the paused app stays the active source (Cast trusts its reported source), overruling the MA queue. Before this PR the stop quit the app. When the source changes the app should be ended rather than paused, and a test should cover the standalone path.
```
</details>

<details><summary>Run 2026-10-31T10:45:20Z: server#7224, server#7309, aioslimproto#581 rechecks</summary>

- server#7224 head 73c7529: GPT and Sage both `ok`, each with only the minor private-method docstring on `_flow_didl_metadata` (player.py:1737), confirmed; nothing blocking. Review posted: [link](https://github.com/music-assistant/server/pull/7224#pullrequestreview-5722411759). Open: OzGav's layering point (author replied, waits for OzGav). Responder 09:22Z posted nothing (the comment was addressed to a maintainer). The github-actions critical-gate comment from 10-26 is still on the PR.
- server#7309 head 96ad527 unchanged and already reviewed. New: MarvinSchenkel's [comment](https://github.com/music-assistant/server/pull/7309) (maintenance burden; port the speed-up to the existing provider). Team open points: OzGav (Premium, author pushed a check, OzGav not back) and Marvin (waits on the author and maintainers). Almost ready at best.
- aioslimproto#581 head 9f3f82b unchanged and already reviewed. New: illright's design objection (not Team): replace the free-form `extra_routes` with applet/icon manifests, a cover-art handler and an `add_route` method. No reply from the author yet. Input to weigh; does not block the verdict.
</details>


<details><summary>[server#7319](https://github.com/music-assistant/server/pull/7319) Support moving a track within a Deezer playlist `M` · ready to merge · needs maintainer attention</summary>

Adds `PLAYLIST_TRACKS_MOVE` to the Deezer provider and bumps `deezer-python-gql` to 0.21.0 (which provides `move_track_in_playlist`, checked in the published wheel). Moves down, up and to the top verified by hand; tests cover them, an invalid position and a failed move. CI green; merges cleanly.

**Human reviews:** OzGav (Team): APPROVED on 9aaf213c (2026-11-02T00:39Z), maintainer approved, ready to merge; no open points. **Posted:** [review](https://github.com/music-assistant/server/pull/7319#pullrequestreview-5727265056) (no requested changes).

**Models:** Claude: no findings. GPT: ok, no findings. OHF-Sage: ok, no findings.

</details>

<details><summary>[server#7321](https://github.com/music-assistant/server/pull/7321) Keep a device available when a linked output protocol plays `M` · ready to merge · needs maintainer attention</summary>

Adds `Player.own_available` and makes `Player.available` true while the player's own transport is up or any linked output can play. Native output selection, `_get_control_target` and snapcast `synced_to` use `own_available`. Native selection also now honors `needs_setup` (flagged by the author as extra scope). Tests added; CI green; merges cleanly, one commit behind dev. No Team review yet. Hardware test confirmed in the body (Snapcast speaker with AirPlay and Chromecast).

- **Human reviews:** none from the Team; the author's design-note comment only. 0 open points.
- **Feedback posted:** [review](https://github.com/music-assistant/server/pull/7321#pullrequestreview-5728139524) (summary only).
- **Review per model (team only):**
  - Claude: no critical or problem. Minor: inline comments in `player.py` restate the code and run long (`output_protocols` and the input snapshot); the native `needs_setup` gate in `_select_best_output_protocol` is extra scope with no test.
  - GPT: critical at `player.py:562`, native grouping could pick a dead native path for an offline Snapcast member. **Rejected as a finding, unproven:** can't show a failure by reading; Snapcast group assignment of an offline client was not settled. Minor, `_setup` helper above the tests: **confirmed (minor)**.
  - Sage: problem at `player.py:542`, widened `available` still read by grouping and native volume/power. **Rejected as a finding, unproven** (same open question; the aggregate is the stated design). Minor, `own_available and not needs_setup` repeated four times: **confirmed (minor)**.
- **Unproven (blast radius):** who else reads `available`/`state.available` for a native player with linked outputs: `controller.py:2368,3760,3799`, `protocol_linking.py:2182`, and native volume/power via `get_player(raise_unavailable=True)`. Safe by reading: `ProtocolBackedPlayer` overrides `available` (`protocol_backed_player.py:47`); protocol players have no linked outputs, so no recursion.
- **Schema:** no `*SCHEMA_VERSION` change needed or made.

Minor comment, ready to post:

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

The `own_available and not needs_setup` check now appears four times (two in `_select_best_output_protocol`, two in `output_protocols`). An own-transport counterpart of `available_for_playback` would keep them from drifting apart.
```

</details>

