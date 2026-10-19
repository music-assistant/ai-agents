# Music Assistant PR triage dashboard (DRY RUN)

## Run summary

DRY RUN: nothing was posted or merged.

**Run time:** 2026-10-19 17:10 UTC (first run, no previous state; every open PR treated as changed). 51 PRs reviewed in the monitored repos (47 open non-draft, 2 team drafts checked for reporter replies).

**Needs maintainer attention:** 34 PRs (21 ready to merge). All count as newly attention-needing on this first run; those that began within the last day:
- [frontend#3015](https://github.com/music-assistant/frontend/pull/3015) Add listing counts and seeded random sorting (ready to merge)
- [server#7073](https://github.com/music-assistant/server/pull/7073) Base album play counts on where a track was played from (ready to merge)
- [frontend#3010](https://github.com/music-assistant/frontend/pull/3010) Automate frontend backports for the stable server release (ready to merge)
- [frontend#3016](https://github.com/music-assistant/frontend/pull/3016) Give collection pages the detail page hero (ready to merge)
- [server#7101](https://github.com/music-assistant/server/pull/7101) [Backport to stable] 2.10.8 (not ready yet)
- [server#7081](https://github.com/music-assistant/server/pull/7081) Party: add configurable number of votes required to skip a song (ready to merge)
- [frontend#3014](https://github.com/music-assistant/frontend/pull/3014) Party: show skip vote progress on the guest page and dashboard (ready to merge)
- [server#6940](https://github.com/music-assistant/server/pull/6940) Add a whole-albums Autoplay mode (ready to merge)
- [server#7031](https://github.com/music-assistant/server/pull/7031) Add a command to move a track within a playlist (ready to merge)
- [server#5700](https://github.com/music-assistant/server/pull/5700) Add statistics API for play history (ready to merge)
- [server#7064](https://github.com/music-assistant/server/pull/7064) Add Subsonic API plugin provider (almost ready)
- [client#316](https://github.com/music-assistant/client/pull/316) Add typed listing support to the Python client (ready to merge)
- [server#7105](https://github.com/music-assistant/server/pull/7105) Bump `aiosendspin` to 10.2.1 to fix Opus stutter on ESP32 ESPHome speakers (ready to merge)
- [server#7082](https://github.com/music-assistant/server/pull/7082) Limit Tidal to one concurrent stream per account (almost ready)
- [server#6802](https://github.com/music-assistant/server/pull/6802) Allow impersonation on item reads and recommendations (not ready yet)
- [server#6809](https://github.com/music-assistant/server/pull/6809) Allow impersonation on playlist edits, queue commands and lyrics (almost ready)

**🔴 SLA breaches (>7 days):** 4
- 🔴 [frontend#2146](https://github.com/music-assistant/frontend/pull/2146) Improve waveform seek preview with 3-level brightness: 78 days, not ready yet
- 🔴 [frontend#2809](https://github.com/music-assistant/frontend/pull/2809) Play all of an artist's albums in the order shown: 13 days, not ready yet
- 🔴 [server#6767](https://github.com/music-assistant/server/pull/6767) Reconnect Home Assistant after an unexpected listener error: 11 days, ready to merge
- 🔴 [frontend#2943](https://github.com/music-assistant/frontend/pull/2943) Add a volume control for Music Quiz players in Remote mode: 10 days, ready to merge

**🟡 5-7 days:** [aiosonos#186](https://github.com/music-assistant/aiosonos/pull/186) (5d), [server#3611](https://github.com/music-assistant/server/pull/3611) (6d), [server#6882](https://github.com/music-assistant/server/pull/6882) (6d), [server#6959](https://github.com/music-assistant/server/pull/6959) (6d)

**Would auto-approve this run:** none. No PR met every criterion (server provider-scoped PRs by non-first-time authors with clean Claude and Copilot reviews on the current head; server#7105 is sendspin so excluded and changes requirements; no qualifying dependency bumps: aiosonos#186 has red CI).

**Reporter replies / 7-day test reminders:** none found. Caveat: music-assistant/support is outside this session's repository scope, so linked support issues could not be read (seen for frontend#2942 and frontend#2944). Reporter-reply checks for team PRs (server#7105, #7073, #7040; frontend#3010, #2944, #2942, #2926, #2896) are therefore incomplete.

**Failures / gaps:**
- Support repo unreadable (above).
- `author_association` was not exposed by the PR read tool for most PRs; it came from the PR search results (reliable) or review metadata.
- Copilot has not reviewed the current head on: frontend#2809, frontend#2926, server#3611, server#6802, server#6809, server#7064, server#7082, server#7101.
- Partial diff coverage on large PRs (see each PR's `failures` in dry-run-state.json), notably server#6940, #6948, #3611, #5537, #6809, #7064, client#316, frontend#2617, #2691, #3015.

## Matrix

| status | ready to merge | almost ready | not ready yet | auto approved |
|---|---|---|---|---|
| **needs maintainer attention** | • [server#6767 Reconnect Home Assistant after an unexpected listener error](https://github.com/music-assistant/server/pull/6767) `S` 🔴 11d<br>• [frontend#2943 Add a volume control for Music Quiz players in Remote mode](https://github.com/music-assistant/frontend/pull/2943) `M` 🔴 10d<br>• [server#6959 Keep radio playing when its stream url expires](https://github.com/music-assistant/server/pull/6959) `L` `backport` 🟡 6d<br>• [server#7008 Release sync group members when an idle group dissolves](https://github.com/music-assistant/server/pull/7008) `M`<br>• [aioslimproto#580 Fix the Now Playing progress bar and elapsed/remaining time on JiveLite](https://github.com/music-assistant/aioslimproto/pull/580) `M`<br>• [aioslimproto#581 Let an application add its own routes to the CLI web server](https://github.com/music-assistant/aioslimproto/pull/581) `M`<br>• [frontend#3006 Keep the active sidebar colour on visited links](https://github.com/music-assistant/frontend/pull/3006) `S`<br>• [aiosonos#188 Report coordinator moves, session evictions and audio clip status](https://github.com/music-assistant/aiosonos/pull/188) `XL`<br>• [server#6948 Add Web Kiosk browser player provider](https://github.com/music-assistant/server/pull/6948) `XL`<br>• [server#7055 Identify artists on MusicBrainz by their top track titles instead of streaming searches](https://github.com/music-assistant/server/pull/7055) `L`<br>• [frontend#3015 Add listing counts and seeded random sorting](https://github.com/music-assistant/frontend/pull/3015) `XL`<br>• [server#7073 Base album play counts on where a track was played from](https://github.com/music-assistant/server/pull/7073) `L`<br>• [frontend#3010 Automate frontend backports for the stable server release](https://github.com/music-assistant/frontend/pull/3010) `L`<br>• [frontend#3016 Give collection pages the detail page hero](https://github.com/music-assistant/frontend/pull/3016) `M`<br>• [server#7081 Party: add configurable number of votes required to skip a song](https://github.com/music-assistant/server/pull/7081) `L`<br>• [frontend#3014 Party: show skip vote progress on the guest page and dashboard](https://github.com/music-assistant/frontend/pull/3014) `M`<br>• [server#6940 Add a whole-albums Autoplay mode](https://github.com/music-assistant/server/pull/6940) `XL`<br>• [server#7031 Add a command to move a track within a playlist](https://github.com/music-assistant/server/pull/7031) `L`<br>• [server#5700 Add statistics API for play history](https://github.com/music-assistant/server/pull/5700) `XL`<br>• [client#316 Add typed listing support to the Python client](https://github.com/music-assistant/client/pull/316) `XL`<br>• [server#7105 Bump `aiosendspin` to 10.2.1 to fix Opus stutter on ESP32 ESPHome speakers](https://github.com/music-assistant/server/pull/7105) `S` | • [aiosonos#186 Bump ruff from 0.15.17 to 0.17.0](https://github.com/music-assistant/aiosonos/pull/186) `S` 🟡 5d<br>• [frontend#2944 Avoid background refresh to clear the name field in MusicQuiz](https://github.com/music-assistant/frontend/pull/2944) `M`<br>• [frontend#3013 Hide shuffle and artist radio for authors and narrators](https://github.com/music-assistant/frontend/pull/3013) `M`<br>• [server#7064 Add Subsonic API plugin provider](https://github.com/music-assistant/server/pull/7064) `XL` `waiting for Copilot`<br>• [server#7082 Limit Tidal to one concurrent stream per account](https://github.com/music-assistant/server/pull/7082) `L` `waiting for Copilot`<br>• [server#6809 Allow impersonation on playlist edits, queue commands and lyrics](https://github.com/music-assistant/server/pull/6809) `L` `waiting for Copilot` | • [frontend#2146 Improve waveform seek preview with 3-level brightness](https://github.com/music-assistant/frontend/pull/2146) `S` 🔴 78d<br>• [frontend#2809 Play all of an artist's albums in the order shown](https://github.com/music-assistant/frontend/pull/2809) `L` `waiting for Copilot` 🔴 13d<br>• [server#6882 Let synced lyrics lead the AI Radio post onset](https://github.com/music-assistant/server/pull/6882) `M` 🟡 6d<br>• [server#3611 Add DLNA Receiver plugin provider](https://github.com/music-assistant/server/pull/3611) `XL` `waiting for Copilot` 🟡 6d<br>• [server#7044 Let a Sendspin web/app player be shared with other devices](https://github.com/music-assistant/server/pull/7044) `L`<br>• [server#7101 [Backport to stable] 2.10.8](https://github.com/music-assistant/server/pull/7101) `XL` `waiting for Copilot`<br>• [server#6802 Allow impersonation on item reads and recommendations](https://github.com/music-assistant/server/pull/6802) `XL` `waiting for Copilot` |  |
| **waiting for author** |  | • [frontend#2710 Add optional copy text button in setup dialog](https://github.com/music-assistant/frontend/pull/2710) `M`<br>• [frontend#2859 AI Radio: Add RSS feed support for sections (#6565)](https://github.com/music-assistant/frontend/pull/2859) `M`<br>• [frontend#2942 Always show the banner for start to listen also in game](https://github.com/music-assistant/frontend/pull/2942) `M`<br>• [frontend#2999 Show same-named artists in search results](https://github.com/music-assistant/frontend/pull/2999) `M`<br>• [frontend#3003 updated PWA and touch icons](https://github.com/music-assistant/frontend/pull/3003) `S`<br>• [server#5537 Add WLED Audio Sync plugin provider](https://github.com/music-assistant/server/pull/5537) `XL` | • [aioslimproto#558 Add LMS logic for player synchronisation](https://github.com/music-assistant/aioslimproto/pull/558) `L`<br>• [frontend#2539 Add custom genre image upload and rendering](https://github.com/music-assistant/frontend/pull/2539) `L`<br>• [frontend#2617 MilkDrop visualizer on cast dashboards](https://github.com/music-assistant/frontend/pull/2617) `XL`<br>• [frontend#2688 Improve player card hierarchy and playback status](https://github.com/music-assistant/frontend/pull/2688) `M`<br>• [frontend#2691 Enhance sidebar navigation, account menus, and customisation](https://github.com/music-assistant/frontend/pull/2691) `XL`<br>• [frontend#2926 Merge thumbs view compact into thumbs view](https://github.com/music-assistant/frontend/pull/2926) `M` `waiting for Copilot`<br>• [server#6944 Add optional native volume pin when UI volume is external](https://github.com/music-assistant/server/pull/6944) `L`<br>• [server#7009 Add BookOrbit audiobook music provider](https://github.com/music-assistant/server/pull/7009) `XL`<br>• [server#7015 Fix Sendspin display Play routing to static groups](https://github.com/music-assistant/server/pull/7015) `M` |  |

Draft team PRs (checked for reporter replies only): [frontend#2896](https://github.com/music-assistant/frontend/pull/2896) Show clear sign-in errors for disabled accounts and too many attempts, [server#7040](https://github.com/music-assistant/server/pull/7040) Fix Spotify Connect position counting the pause after a resume

## Per-PR details

<details><summary><b>aioslimproto#580</b> Fix the Now Playing progress bar and elapsed/remaining time on JiveLite — ready to merge, needs maintainer attention (M)</summary>

Author: @lawrence-jeff · CI: red · Copilot: n/a (aioslimproto); an automated Copilot review exists and is green on current head (Approval recommended, 0 open findings) · head `e9350c21` · [PR](https://github.com/music-assistant/aioslimproto/pull/580)

Fixes JiveLite Now Playing status reply: waitingToPlay only sent (as 1) when buffering, status no longer gated on power, empty quality fields dropped from playlist_loop.
Two files (cli.py, tests/cli_test.py), 234 lines changed, with parametrized tests for each behaviour.
Marvin's and Copilot's buffering feedback was addressed in e9350c2; Copilot now recommends approval.
No correctness, stored-data or usage-policy concerns found. Lint and test (3.11) pass.
Only red check is the missing PR label (needs maintainer to add bugfix), then it can be merged.

**Copilot**

- Earlier finding (waitingToPlay needed during BUFFERING/BUFFER_READY) was fixed in e9350c2 and marked resolved; latest review on current head reports 0 open findings.

**Claude**

- **minor** `(PR metadata)`:None: Only failing check is 'Verify' (require-labels): the PR has no label. Contributor cannot set labels; a maintainer must add 'bugfix'. ([file/line](https://github.com/music-assistant/aioslimproto/pull/580/files))

  ```
  Adding the bugfix label so the Verify check can pass. Thanks for the fix and the before/after screenshots.
  ```

</details>

<details><summary><b>aioslimproto#581</b> Let an application add its own routes to the CLI web server — ready to merge, needs maintainer attention (M)</summary>

Author: @lawrence-jeff · CI: green · Copilot: n/a (aioslimproto); a Copilot review on the current head exists and found 0 issues · head `9f3f82b9` · [PR](https://github.com/music-assistant/aioslimproto/pull/581)

Small additive feature: optional extra_routes dict on SlimServer/SlimProtoCLI, registered on the CLI web server after /jsonrpc.js and /cometd. Default behaviour is unchanged. Four integration tests cover GET/POST, route order, built-in routes and the default. CI is green (lint, test 3.11) and Copilot found nothing. The author asked @MarvinSchenkel for design discussion on this approach, so a maintainer decision is the next step. Security note: routes are served unauthenticated on all interfaces, which the docstring states.

**Copilot**

- n/a or no findings

**Claude**

- **nit** `aioslimproto/cli.py`:224: An invalid path or a duplicate/conflicting route in extra_routes only raises inside start(), after the runner is created, not at construction. Optional: document it. Not blocking. ([file/line](https://github.com/music-assistant/aioslimproto/pull/581/files))

  ```
  Nit: a bad path in extra_routes will raise from start() rather than from the constructor. Consider mentioning this in the docstring. Not blocking.
  ```

</details>

<details><summary><b>aiosonos#188</b> Report coordinator moves, session evictions and audio clip status — ready to merge, needs maintainer attention (XL)</summary>

Author: @mnestrud · CI: green · Copilot: n/a (aiosonos); for reference Copilot's latest review covers the head SHA with 0 open findings · head `c3bdb07c` · [PR](https://github.com/music-assistant/aiosonos/pull/188)

XL PR (14 files, +2741/-164, 23 commits) adding groupCoordinatorChanged, session eviction (sessionInfo/sessionError) and audioClipStatus handling to aiosonos, plus per-id shared subscriptions and reconnect cleanup.
CI green on head c3bdb07 (pytest 3.11-3.14, lint, verify); only auto-approve skipped.
Copilot's last review is on head with 0 open findings after many rounds; author has answered each.
My skim of _base.py, client.py and group.py (source diff) found no concrete defects; docstrings use :param:, tests added. Risk is the size and concurrency complexity (session lock, generations), so a human review is advised; author offered to split the PR.
Next move is the maintainers' (author pinged MarvinSchenkel).

**Copilot**

- n/a or no findings

**Claude**

- No findings.

</details>

<details><summary><b>client#316</b> Add typed listing support to the Python client — ready to merge, needs maintainer attention (XL)</summary>

Author: @dmoo500 · CI: green · Copilot: current: latest Copilot review (2026-10-19T15:30:18Z) covers head 305d4f1, approval recommended, no open issues · head `305d4f17` · [PR](https://github.com/music-assistant/client/pull/316)

Adds typed sort, paging, random seed and sort-option discovery to the Python client with per-option schema gating, legacy params kept. Size is XL by additions+deletions (1206). CI green (lint 3.13/3.14, workflow-pins) and Copilot approves current head. MarvinSchenkel requested changes at 15:02 (pytest conversion, max-of-requirements helper, drop in_library_only forwarding); author says all three were fixed in 305d4f1 at 15:22-15:23. Awaiting Marvin's re-review. I only skimmed the diff and found no defects.

**Copilot**

- Earlier rounds (all resolved): schema gates too strict for similar_tracks limit, genre listings, provider-only artist filters, sort options by listing type; allow_dynamic_tracks default; direction-only play_media sort

**Claude**

- **nit** `music_assistant_client/music.py`:None: Large single PR (628 added lines in music.py, 472 test lines); every endpoint gate is hand-listed so drift from the server is possible. No concrete defect found in the skimmed diff. ([file/line](https://github.com/music-assistant/client/pull/316/files))

  ```
  Optional: consider documenting the per-endpoint schema table in one place for future maintainers.
  ```

</details>

<details><summary><b>frontend#2943</b> Add a volume control for Music Quiz players in Remote mode — ready to merge, needs maintainer attention 🔴 10d (M)</summary>

Author: @abb848 · CI: green · Copilot: reviewed current head (approval recommended, 0 open findings) · head `35ea766f` · [PR](https://github.com/music-assistant/frontend/pull/2943)

Adds a mute and desktop-only volume slider to the Music Quiz player header in Remote mode, backed by a shared reactive webPlayerOutput consumed by SendspinPlayer.
Uses shadcn-vue Slider/Button/Separator, lucide icons, aria labels, existing en.json keys (volume, tooltip.mute/unmute); no new Vuetify.
Tests added for control, view visibility and Sendspin propagation; CI green, Copilot approved current head.
Minor: global mute state persistence, before screenshot missing, branch behind main. Enhancement, not a bugfix, so no backport.

**Copilot**

- Earlier review on a3df72d: add tests for webPlayerOutput volume/mute propagation to Sendspin player (low). Author added two tests; resolved in review of 35ea766.

**Claude**

- **low** `src/plugins/web_player.ts`:33: webPlayerOutput is module-global and never reset. A mute set in the quiz persists after leaving the quiz and across SendspinPlayer remounts, where it was previously a per-mount ref(false). The control is only shown in quiz remote mode, so the user may find web player silent elsewhere with no obvious cue. ([file/line](https://github.com/music-assistant/frontend/pull/2943/files))

  ```
  Nit: `webPlayerOutput.muted` is now module-level state that outlives the quiz screen, so a guest who mutes here stays muted on later web-player sessions in this tab. Consider resetting `muted` when the quiz control unmounts or when SendspinPlayer mounts, or confirm this persistence is intended.
  ```
- **low** `PR description`:None: Frontend CLAUDE.md asks for before and after screenshots; only after-style screenshots are included. Branch also behind main. ([file/line](https://github.com/music-assistant/frontend/pull/2943/files))

  ```
  Could you add a before screenshot for comparison (frontend PR convention) and update the branch with main? Otherwise this looks good.
  ```

</details>

<details><summary><b>frontend#3006</b> Keep the active sidebar colour on visited links — ready to merge, needs maintainer attention (S)</summary>

Author: @CaseyRo · CI: green · Copilot: reviewed current head (53dd0c0) · head `53dd0c03` · [PR](https://github.com/music-assistant/frontend/pull/3006)

Removes two redundant :deep(a:visited) color rules from NavMain.vue and NavShortcuts.vue; :deep(a) already covers visited links and the extra specificity beat the active utility.
CI green (Verify, Test and Lint); Copilot reviewed current head with no findings.
Before/after screenshots present, PR template filled, single bugfix label, no Vuetify/translation/dependency changes.
No test needed for a pure CSS deletion. Branch is 'behind' main (mergeable_state) so may need an update before merge.
Backport set false: bug is invisible with the stock palette and clean cherry-pick onto stable was not verified.

**Copilot**

- Approval recommended, 0 open findings

**Claude**

- No findings.

</details>

<details><summary><b>frontend#3010</b> Automate frontend backports for the stable server release — ready to merge, needs maintainer attention (L)</summary>

Author: @marcelveldt · CI: green · Copilot: reviewed current head (3746f95), no open issues · head `3746f956` · [PR](https://github.com/music-assistant/frontend/pull/3010)

Adds backport-to-stable and stable-release workflows, stable .post guards and release notes in release.yml, a notes script and a README section.
CI is green and Copilot's latest review on the current head has no open issues; earlier threads are resolved.
No security issue found: PR titles go through env vars, and pull_request_target never checks out PR code.
Only low nits (an unverified `queue: max` key, no dry run of the notes script).
Branch is behind main. The author notes the files must also be cherry-picked onto stable after merge. Maintainer end-to-end validation recommended.

**Copilot**

- Reviews on earlier commits raised 5 issues (release dispatch uses mutable stable ref, version allocation ignoring merged-but-untagged backport PRs, retry cannot recreate missing backport PR, merged collection PR race, server pin target changing mid-release). Three fixed in commits, two declined by author as unlikely races; all threads resolved. Latest review on current head: no open issues, advises maintainer end-to-end validation of the stable branch reset and cross-repo publishing.

**Claude**

- **low** `.github/workflows/backport-to-stable.yml`:28: `queue: max` under `concurrency` is not a key I can confirm in the documented workflow syntax; if unsupported it could be ignored or rejected. CI (Verify, CodeQL Analyze actions) passed, so likely fine. ([file/line](https://github.com/music-assistant/frontend/pull/3010/files))

  ```
  Nit: is `queue: max` under `concurrency` a supported key? Docs only list `group` and `cancel-in-progress` as far as I know. CI passes, so just confirming it is intended and actually queues runs rather than being ignored.
  ```
- **low** `.github/scripts/stable_release_notes.py`:None: New script has no tests; the notes logic (category grouping, previous-release lookup) is only exercised in a real release. Frontend checklist items for lint, test and build are unticked, though CI is green. ([file/line](https://github.com/music-assistant/frontend/pull/3010/files))

  ```
  Optional: the release notes script is only exercised on a real .post release. Consider a dry run against an existing tag pair before the first real backport. Also the lint/test/build checklist boxes are unticked, though CI passes.
  ```

</details>

<details><summary><b>frontend#3014</b> Party: show skip vote progress on the guest page and dashboard — ready to merge, needs maintainer attention (M)</summary>

Author: @martinbuergi · CI: green · Copilot: reviewed current head: Approval recommended, no open issues (review 5568960039 on b59269b) · head `b59269be` · [PR](https://github.com/music-assistant/frontend/pull/3014)

Adds skip vote progress (Skip n/m) to the guest page and a badge on the party dashboard, driven by extra_attributes.party_skip_votes.
CI green, Copilot latest review on current head recommends approval; all earlier threads resolved with tests.
Follows conventions: Tailwind, lucide, en.json only, toasts, before/after screenshots.
Only open point: confirm schema version handling vs server#7081 (older server would show 'already voted'). Branch is behind main.

**Copilot**

- Earlier rounds: stale local vote marker on track change (fixed 0f4dba3); marker not reset on Party reload (fixed b59269b via zero-tally watcher); new CSS should be Tailwind (fixed). All resolved.

**Claude**

- **minor** `src/views/PartyGuestView.vue`:~495-500: The handler reads result.vote_counted, which only the paired server PR #7081 returns. Against the previous stable server (response is only {success:true}) vote_counted is undefined, so every skip is shown as 'already voted' and the guest button locks. Per frontend CLAUDE.md, MIN_SERVER_SCHEMA_VERSION in src/plugins/api/index.ts must be raised if the previous stable server would break. Not verified whether the server PR bumps the schema version. ([file/line](https://github.com/music-assistant/frontend/pull/3014/files))

  ```
  The new `party/skip` handling depends on `vote_counted`/`skipped`/`votes`, which an older server does not return, so every skip would be reported as 'already voted'. Since the frontend ships in lockstep with the server, please check whether server#7081 bumps the schema version and raise `MIN_SERVER_SCHEMA_VERSION` in `src/plugins/api/index.ts` accordingly if the previous stable server would break (no fallback needed).
  ```
- **nit** `src/views/PartyGuestView.vue / src/components/party/PartyTrackCard.vue`:432-434 / 196-198: The default `?? 1` for skip_votes_required is a magic number duplicated in two files; PartyTrackCard badge has no test. ([file/line](https://github.com/music-assistant/frontend/pull/3014/files))

  ```
  Nit: consider a shared constant for the default of 1 required vote, and a small test for the dashboard badge visibility rules (hidden when skip disabled, 1 vote needed, or 0 votes).
  ```

</details>

<details><summary><b>frontend#3015</b> Add listing counts and seeded random sorting — ready to merge, needs maintainer attention (XL)</summary>

Author: @dmoo500 · CI: green · Copilot: reviewed current head (cb2936a): Approval recommended, no open issues · head `cb2936a6` · [PR](https://github.com/music-assistant/frontend/pull/3015)

Adds artist shelf 'View all (N)' counts, 50-newest release shelves, and a seeded random sort for paginated library and genre listings.
CI is green and Copilot's latest review on the current head recommends approval. All earlier Copilot threads were fixed with regression tests.
My review found only nits: a count label built outside en.json and a full-fetch-then-slice for releases. There are no Vuetify additions, and the toasts and tests look fine.
The PR is large (XL) and the branch is behind main. It depends on server PRs 7050 and 7078 and raises the minimum schema to 98. A maintainer should confirm the server side has merged.

**Copilot**

- Earlier rounds (top-tracks fallback on rejection/cached-empty, stale navigation guard, spy restoration, unmount disposal, year-boundary pagination) were all resolved by the author; the final review on the current head has no open issues.

**Claude**

- **nit** `src/components/details/ReleaseShelf.vue`:140: The 'View all (N)' label and aria-label are built by string concatenation outside en.json, so the count format cannot be localized. ([file/line](https://github.com/music-assistant/frontend/pull/3015/files))

  ```
  Nit: the `(N)` suffix is concatenated in code. A translation key such as `view_all_count` with a `{count}` placeholder in en.json would let translators control the format. Not blocking.
  ```
- **nit** `src/composables/useArtistRowData.ts`:245: Releases are fetched with limit 0 (all) and then sliced to 50 client-side, so the shelf avoids the year-boundary bug but still transfers the full discography for artists with very large catalogs. ([file/line](https://github.com/music-assistant/frontend/pull/3015/files))

  ```
  Nit: fetching with limit 0 and slicing to 50 is correct for ordering, but heavy for huge catalogs. A server-side release-date ordering plus limit would be better long term.
  ```
- **info** `src/plugins/api/index.ts`:101: MIN_SERVER_SCHEMA_VERSION raised 96 to 98, as the server contract convention requires. Please confirm server PRs 7050 and 7078 are merged and that schema 98 matches them. The branch is also behind main. ([file/line](https://github.com/music-assistant/frontend/pull/3015/files))

  ```
  Please confirm server#7050 and server#7078 are merged and that schema version 98 matches them, and rebase on main before merge.
  ```

</details>

<details><summary><b>frontend#3016</b> Give collection pages the detail page hero — ready to merge, needs maintainer attention (M)</summary>

Author: @fmunkes · CI: green · Copilot: reviewed current head (a0525788) · head `a0525788` · [PR](https://github.com/music-assistant/frontend/pull/3016)

Audiobook collection pages now use shared DetailHero (blurred first-cover backdrop, stacked covers, authors/narrators, facts, Play only) instead of InfoHeader.
Composes existing details components, lucide icons, Tailwind only, translation added to en.json only, existing keys authors/narrators/collection verified.
CI green on head (an earlier Verify failure at 19:24 was superseded by passing reruns); Copilot reviewed current head with no issues; before/after screenshots present.
Only nits: magic numbers and no test for hero facts logic. Branch is behind main.
Enhancement, so no backport.

**Copilot**

- Approval recommended; no open issues.

**Claude**

- **nit** `src/components/collection/CollectionHero.vue`:~84-86: Cover sizes 132/200 and hero heights 400/360 are unnamed magic numbers (only STACK_OFFSET_RATIO is named). ([file/line](https://github.com/music-assistant/frontend/pull/3016/files))

  ```
  Nit: consider named constants for the cover sizes (132 phone / 200 desktop) and hero heights, like STACK_OFFSET_RATIO, per the no-magic-numbers guideline.
  ```
- **nit** `src/components/collection/CollectionHero.vue`:~108-123: The facts computation (name, count, summed duration) is pure logic with no test; the view test only mocks CollectionHero. ([file/line](https://github.com/music-assistant/frontend/pull/3016/files))

  ```
  Nit: the facts/duration logic could move to a helper in src/helpers/ with a colocated test, or get a small CollectionHero component test.
  ```

</details>

<details><summary><b>server#5700</b> Add statistics API for play history — ready to merge, needs maintainer attention (XL)</summary>

Author: @dmoo500 · CI: green · Copilot: approved on current head (latest Copilot reviews at c7dc2a5: 'Approval recommended', no open issues, 2026-10-19T15:19Z and 15:24Z) · head `c7dc2a5c` · [PR](https://github.com/music-assistant/server/pull/5700)

New statistics core controller (rankings, distributions, time series, play history) over the append-only play_history table, split into focused modules after Marvin's request. CI is green and Copilot recommends approval on head c7dc2a5, with all ~50 earlier threads resolved. My read of the non-test source finds no correctness, usage-policy or docstring problems, only cosmetic nits. I skimmed the 1.4k lines of tests (48+ statistics tests plus merge tests) but did not read them line by line. It is an XL new feature, so there is no backport. The author replied to Marvin's split request at 14:59Z on 2026-10-19. A maintainer re-review and merge decision is the next step.

**Copilot**

- Latest two reviews on head c7dc2a5: no open issues.
- Over the PR's life Copilot raised ~50 threads (provider identity normalisation, artist-credit dedup, library-merge history, timezone/ISO-week buckets, limit caps, cache invalidation races, domain-scoped provider IDs). All threads are resolved and the author fixed each in a follow-up commit.
- Author declined one: play_history returns ItemMapping without a played-at timestamp (out of scope, frontend does not consume it). Also left the 'today' cache staleness after local midnight (max 5 min TTL).

**Claude**

- **nit** `music_assistant/controllers/statistics/time_series.py`:1295: Heatmap SQL line is over 100 chars and the media_type filter line below it (1300) has stray extra indentation. Lint is green, so cosmetic only. ([file/line](https://github.com/music-assistant/server/pull/5700/files))

  ```
  Nit: the weekday expression on this line is very long and the `AND media_type IN (...)` line below it is indented one level too far. Consider splitting the expression over two lines and aligning the AND clauses.
  ```
- **nit** `music_assistant/controllers/statistics/time_series.py`:1190: get_plays_over_time docstring lists periods today/week/month/year, but all_time is also accepted (cutoff 0). Other endpoints document all_time. ([file/line](https://github.com/music-assistant/server/pull/5700/files))

  ```
  The docstring says period is 'today', 'week', 'month', 'year' but 'all_time' is accepted too (via _get_period_cutoff). Please either document it or reject it here. For non-UTC timezones all_time also streams one row per distinct play timestamp and converts it in Python, so cost grows with history.
  ```
- **nit** `music_assistant/controllers/statistics/cache.py`:306: Cache is only invalidated on completed plays and library merges. Library item deletion or provider (un)availability changes keep stale 'available' flags for up to 5 minutes (TTL). Acceptable, just worth knowing. ([file/line](https://github.com/music-assistant/server/pull/5700/files))

  ```
  FYI: `available` flags in top_items / artist_distribution / play_history are cached for 5 minutes and are not invalidated on library item deletion or provider changes. Fine for statistics, but consider a short note in the docstring.
  ```
- **info** `music_assistant/controllers/music/media/base.py`:3754: Merge now rewrites stored play_history/media_progress rows (item_id and embedded artist credits). Idempotent and guarded with json_valid. Pre-existing orphaned IDs from earlier merges are not backfilled (author states this explicitly). No schema change, so no DB migration needed; maintainers should confirm they accept that. ([file/line](https://github.com/music-assistant/server/pull/5700/files))

  ```
  Maintainer note: merges now carry play_history and artist credit snapshots over to the surviving item, which looks safe (idempotent, tolerates malformed JSON). Older merges that left orphaned library IDs in play_history are intentionally not repaired. Please confirm that is acceptable without a one-off migration.
  ```
- **info** `music_assistant/constants.py`:57: API_SCHEMA_VERSION bumped 98 to 99 and 'statistics' added to CONFIGURABLE_CORE_CONTROLLERS. Companion models/frontend PRs are linked (frontend#2526, models#361). The description also lists server#6792 under related PRs, which looks like a stray reference. ([file/line](https://github.com/music-assistant/server/pull/5700/files))

  ```
  The description lists `music-assistant/server/pull/6792` as a related server PR, which looks like a typo (this PR is #5700). Please fix or remove it.
  ```

</details>

<details><summary><b>server#6767</b> Reconnect Home Assistant after an unexpected listener error — ready to merge, needs maintainer attention 🔴 11d (S)</summary>

Author: @ryanmac8 · CI: green · Copilot: reviewed current head (c5dec46); 2 findings still open, author replied to the main one, no re-review · head `c5dec46f` · [PR](https://github.com/music-assistant/server/pull/6767)

Small bugfix: the HA listener now also arms the reconnect on unexpected exceptions, with traceback logging and a regression test.
CI is green on the head commit (an earlier Verify failure was superseded by a passing rerun).
Copilot's narrowing request was answered convincingly by the author; its threads remain unresolved on the same commit.
No stored data, usage-policy or docstring issues. Backport not confirmed (stable cherry-pick not checked).
Next step is a maintainer decision on the broad except.

**Copilot**

- [low] PR description: condense root cause, fix testing checklist (bot pr-checks later says title/description are good; effectively stale)
- [medium] Catch only AttributeError rather than Exception (author replied at length: hass-client leaves several errors unwrapped, retry is the same 5s load_provider path, CancelledError not caught; reasoning is sound)

**Claude**

- **nit** `music_assistant/providers/hass/__init__.py`:709: Broad except Exception is justified and logged with traceback; no change required. Optionally use logger.exception-style output but warning level is consistent with sibling branch. ([file/line](https://github.com/music-assistant/server/pull/6767/files))

  ```
  Broad catch looks reasonable given the explanation in the thread, and CancelledError still propagates. No change needed.
  ```

</details>

<details><summary><b>server#6940</b> Add a whole-albums Autoplay mode — ready to merge, needs maintainer attention (XL)</summary>

Author: @szsolt · CI: green · Copilot: reviewed current head (2e7d0f5): Approval recommended, no open findings · head `2e7d0f55` · [PR](https://github.com/music-assistant/server/pull/6940)

Adds a 'Whole albums, same artist first' Autoplay mode (autoplay.py, media_resolver.py, queue_loader.py, config, docs, 824 lines of tests). CI green on current head, Copilot approves current head. Earlier critical threads all resolved; one race in load() declined as pre-existing. Docs PR linked (music-assistant.io#1123). Needs a maintainer's human review given size (XL) and multi-provider fallback logic. Not backportable (enhancement).

**Copilot**

- Latest review on current head: no open issues.
- Across 33 commits Copilot raised ~12 threads (singles via ItemMapping, provider fetch errors, LoginFailed, album origins/source pins, single vs album matching, smart-shuffle stale queue overwrite); all marked resolved and fixed by the author, except the smart-shuffle race in load(), which the author declined as pre-existing/out of scope (thread resolved).

**Claude**

- **low** `music_assistant/controllers/player_queues/queue_loader.py`:770: Album refill with queue shuffle + Smart Shuffle can overwrite concurrent queue edits (load() copies queue before awaiting arrange()). Author states pre-existing in load(); autoplay now triggers it automatically on refill, so worth a follow-up issue. ([file/line](https://github.com/music-assistant/server/pull/6940/files))

  ```
  Thanks for the thorough work. The Smart Shuffle race in load() is pre-existing, but Autoplay now hits it without user action. Could you open a follow-up issue so it is tracked?
  ```
- **low** `PR description`:None: Description is very long (spec-style); the template asks for a quick description. Author has added a summary. Also 33 commits / 1.6k lines is a large single PR; reviewer attention needed. No stored-data migration required (additive enum option value; default unchanged). I did not read the full diff line by line; relied on tests (824 lines added) and green CI. ([file/line](https://github.com/music-assistant/server/pull/6940/files))

  ```
  Consider squashing on merge; description is fine with the summary.
  ```

</details>

<details><summary><b>server#6948</b> Add Web Kiosk browser player provider — ready to merge, needs maintainer attention (XL)</summary>

Author: @trudenboy · CI: green · Copilot: reviewed current head 257e3ae (2026-10-17T19:20:47Z): 0 open issues · head `257e3ae8` · [PR](https://github.com/music-assistant/server/pull/6948)

New Web Kiosk player provider (XL, 11k lines, 38 files) by contributor trudenboy; CI fully green on head 257e3ae.
Copilot's latest review on the current head has 0 open issues; all earlier criticals were fixed with tests.
My skim found no usage-policy issues (no provider audio URLs exposed, only MA's own flow/single stream routes), no stored-data migration needs (new provider), docstrings are in repo style.
Caveats: only partial skim (30 of 38 files listed by API); new dep segno; vendored JS bundle; large security-sensitive HTTP/WebSocket surface (token handling, origin checks) merits a human maintainer pass.
Next move is the maintainers' review and merge; no new-provider backport.

**Copilot**

- Latest Copilot review on current head: no open issues; 1 medium (end-of-track seeks losing playback position) resolved.
- Over ~25 review rounds Copilot raised many CRITICAL/PROBLEM items (token in URL, XSS in queue render, Sec-Fetch-Site/Origin WebSocket guard, clickjacking, NaN position, Sendspin identity ownership, task lifecycle, queue handover races); all marked resolved by the author with regression tests.
- Copilot summary still flags the new HTTP auth surface and cross-provider playback handovers as needing final human maintainer review.

**Claude**

- **info** `music_assistant/providers/web_kiosk/manifest.json`:7: New third-party requirement segno==1.6.6 (QR code generation); maintainers should confirm it is acceptable and pinned in requirements_all.txt. ([file/line](https://github.com/music-assistant/server/pull/6948/files))

  ```
  Thanks for the thorough work! Could you confirm `segno==1.6.6` is also reflected in `requirements_all.txt` (the generated file) and that its license is compatible? It is the only new runtime dependency.
  ```
- **info** `music_assistant/providers/web_kiosk/static/web/sendspin-js/index.js`:1: Bundled pre-built browser SDK (BUILD.json/VERSION.txt, licenses) ships in the repo; maintainers should verify provenance/reproducibility of the bundle. ([file/line](https://github.com/music-assistant/server/pull/6948/files))

  ```
  The Sendspin browser SDK is vendored as a built bundle. Please document in BUILD.json how to reproduce it from upstream source (version, commit, build command) so reviewers can verify it matches upstream.
  ```
- **info** `music_assistant/providers/web_kiosk/http_server.py`:None: Stale 'critical-gate' bot comment from 2026-10-13 says the PR is kept as draft; PR is now non-draft with all threads resolved, so no action needed. Large PR (http_server.py 1312 lines, web.js 1588, player/provider ~700-800) exceeds typical review size; only the first 30 of 38 files and the patches were skimmed by me (no line-by-line read). ([file/line](https://github.com/music-assistant/server/pull/6948/files))

  ```
  n/a
  ```

</details>

<details><summary><b>server#6959</b> Keep radio playing when its stream url expires — ready to merge, needs maintainer attention 🟡 6d (L)</summary>

Author: @MarvinSchenkel · CI: green · Copilot: reviewed current head 2ebd501: approval recommended, 0 open findings · head `2ebd5016` · [PR](https://github.com/music-assistant/server/pull/6959)

Radio streams that fail after playing audio are restarted on fresh provider stream details (max 3 quick failures, 60s of PCM resets the budget); pre-audio failures still raise so provider fallback is unchanged. Resolve logic is extracted into a shared helper. Four new tests cover refresh, no-refresh before audio, give-up and long-run restarts. All 24 checks green, Copilot reviewed the current head with 0 findings. No stored-data or usage-policy concerns (no URL exposure). Backport flag set from the bugfix label; clean cherry-pick onto stable was not verified.

**Copilot**

- Medium (resolved, author declined with reasoning): HLS metadata callback/interval not copied on refresh in _refresh_radio_stream_details
- High (fixed in 2ebd501): restart budget reset used elapsed time instead of PCM seconds delivered

**Claude**

- **nit** `music_assistant/controllers/streams/audio.py`:4580: On restart the original seek_position is passed to _get_media_stream again, so a radio stream that was started with a seek offset would re-apply it after a refresh. Radio is normally not seeked, so low impact. ([file/line](https://github.com/music-assistant/server/pull/6959/files))

  ```
  Nit: the restart loop reuses the initial `seek_position` on every restart. For radio this is normally 0, but passing 0 after the first run would be more robust.
  ```

</details>

<details><summary><b>server#7008</b> Release sync group members when an idle group dissolves — ready to merge, needs maintainer attention (M)</summary>

Author: @smellybellyy · CI: green · Copilot: reviewed current head 43aeec7 (2026-10-14) · head `43aeec7f` · [PR](https://github.com/music-assistant/server/pull/7008)

Bugfix in sync_group provider: _dissolve_syncgroup now calls trigger_player_update for each member after clearing sync_leader, so members stop reporting a dissolved group as active_group. 4 lines of code plus a regression test that also checks ordering (leader already None at trigger time). CI green on head (pytest, lint, provider-scope), Copilot found no functional issues, and my review found none. No stored-data or usage-policy concerns. Backport not asserted because I could not verify a clean cherry-pick onto stable. Awaiting maintainer review/merge.

**Copilot**

- Low: PR description too verbose, suggested condensing (thread resolved; pr-checks bot later said title/description are good). No functional issues.

**Claude**

- No findings.

</details>

<details><summary><b>server#7031</b> Add a command to move a track within a playlist — ready to merge, needs maintainer attention (L)</summary>

Author: @pcc0x · CI: green · Copilot: reviewed current head (bd3f6c1): approval recommended, no open issues · head `bd3f6c18` · [PR](https://github.com/music-assistant/server/pull/7031)

Adds music/playlists/move_playlist_track plus MusicProvider.move_playlist_track behind PLAYLIST_TRACKS_MOVE, implemented for the builtin provider (M3U move under playlist lock). Reuses the edit-rights checks of add/remove, validates positions, awaits the provider, then refreshes the provider track cache and signals the update. API_SCHEMA_VERSION bumped to 99. Tests cover the controller, the builtin provider and an e2e reorder. All 15 check runs green or skipped. No stored-data change so no migration, and no usage-policy concerns. No findings from Claude or Copilot; this is a new feature, so it is not for stable.

**Copilot**

- Earlier review (277bedf): API schema version not bumped for the new command (medium); fixed in head by bumping API_SCHEMA_VERSION 98 to 99, marked resolved

**Claude**

- No findings.

</details>

<details><summary><b>server#7055</b> Identify artists on MusicBrainz by their top track titles instead of streaming searches — ready to merge, needs maintainer attention (L)</summary>

Author: @OzGav · CI: green · Copilot: reviewed current head: approval recommended (2026-10-18T16:18:01Z, commit e559d5a) · head `e559d5ad` · [PR](https://github.com/music-assistant/server/pull/7055)

Replaces up to 75 streaming searches per artist with Last.fm top-track titles plus a MusicBrainz recording search; title matches are name-only so they never trigger merges.
CI is green on the head SHA and Copilot's review of that commit has no open issues; all earlier threads are resolved with tests.
No stored-data changes, so no migration is needed. No usage-policy concerns (no audio URLs or downloads). Tests are thorough for enrichment, Last.fm and MusicBrainz.
Only nits: MusicBrainz request volume (up to 25 per artist) and the accepted namesake risk. It is an enhancement, so not a backport. Waiting on maintainer review.

**Copilot**

- All 6 earlier threads (pagination/namesake guard, first-credit-only match, empty ranking falling back to Last.fm searches, cross-provider dedup, visibility filtering, background user=None) are resolved with author replies and tests.
- Latest review on e559d5a: no open issues.

**Claude**

- **nit** `music_assistant/providers/musicbrainz/provider.py`:783: Up to 25 sequential MusicBrainz recording searches (limit=100) per unidentified artist; relies on the MusicBrainz api client's existing rate limiting, which I could not verify from the diff. ([file/line](https://github.com/music-assistant/server/pull/7055/files))

  ```
  Non-blocking: get_artist_by_track_titles can issue up to MAX_TOP_TRACK_TITLES (25) sequential recording searches per artist at limit=100. Please confirm the MusicBrainz api client throttles these to the 1 req/s policy so a large library refresh stays within it.
  ```
- **nit** `music_assistant/providers/musicbrainz/provider.py`:776: Namesake guard only looks at the first matching artist credit per recording and a 100-result page; author accepted this knowingly (about 2% wrong matches, name-only so never merges). Maintainer judgement call, not a defect. ([file/line](https://github.com/music-assistant/server/pull/7055/files))

  ```
  FYI: accepted trade-off noted in the PR (about 2% wrong matches for lesser-known namesakes). Because the match is by_name only it never leads to a merge, so this is fine by me.
  ```

</details>

<details><summary><b>server#7073</b> Base album play counts on where a track was played from — ready to merge, needs maintainer attention (L)</summary>

Author: @marcelveldt · CI: green · Copilot: reviewed current head (297abb2): approval recommended · head `297abb2c` · [PR](https://github.com/music-assistant/server/pull/7073)

Replaces the album-credit guess (match against the last 10 enqueued items) with the queue item's recorded origin. credited_albums becomes a set of uri strings. Local-file album folders now count, and albums nested in a played folder play as part of that folder.
CI is green on the current head, with 26 checks including pytest, lint and codecov. Copilot reviewed the current head and recommends approval; its one low finding (PR description) is resolved.
Persisted credited_albums was already a list of uris, so the cache format is compatible and no migration is needed. Docstrings follow the repo style, and tests were added or updated across 7 files including an e2e test.
The usage policy is not touched. Only a theoretical None-uri nit remains. Labelled maintenance, so no backport.

**Copilot**

- Low: PR description had an extra Changes section outside the template; author replied and the thread is resolved

**Claude**

- **nit** `music_assistant/controllers/player_queues/playback_tracker.py`:None: _claim_album_credit adds cast('str', album.uri) to credited_albums without a None check. If uri were ever None, sorted() in to_cache would fail once other string uris are present. ItemMapping.uri is normally always set, so this is theoretical. ([file/line](https://github.com/music-assistant/server/pull/7073/files))

  ```
  Nit: the cast('str', album.uri) hides a possible None. Consider returning None early when album.uri is None, so a None can never end up in credited_albums and break sorted() in to_cache.
  ```

</details>

<details><summary><b>server#7081</b> Party: add configurable number of votes required to skip a song — ready to merge, needs maintainer attention (L)</summary>

Author: @martinbuergi · CI: green · Copilot: reviewed current head (33c048a) at 2026-10-19T09:19Z: no open issues · head `33c048aa` · [PR](https://github.com/music-assistant/server/pull/7081)

Adds skip_votes_required (1-50, default 1) to the Party plugin; skip_current now counts distinct guest-token votes per queue item and stores the tally in extra_attributes.
Default keeps old behaviour; only a transient queue-item attribute is stored and the tally is cleaned on reload/restart, so no migration needed.
CI is green (lint, pytest 1-3/3) and Copilot's review of the current head has no open issues; all earlier threads resolved by the author with tests.
Only open point is the author-acknowledged natural-track-end race, which needs a maintainer call (non-blocking). Frontend PR #3014 and docs PR #1137 linked.

**Copilot**

- Earlier rounds raised 5 critical/problem items (revalidate after lock, reset votes on item change, player access check, signal items_changed on tally removal, stale tally on reload, vote target across lock waits); all marked resolved.
- Latest review verdict 'Needs a closer look': the acknowledged race with natural track transitions (track ending on its own advances outside the playback lock) needs a maintainer decision.

**Claude**

- **suggestion** `music_assistant/providers/party/__init__.py`:~946-970 (skip_current): Residual race: a track that ends naturally advances outside the playback lock, so a deciding vote could skip the following track. Author acknowledged it and offered a conditional skip (skip only if item X is current) in the queue controller if maintainers want it. Low impact, party use only. ([file/line](https://github.com/music-assistant/server/pull/7081/files))

  ```
  Thanks for the thorough handling of the vote-target race. The remaining natural-transition window looks acceptable for this PR to me; a follow-up with a conditional skip in the queue controller can close it if a maintainer wants that. Non-blocking.
  ```
- **nit** `music_assistant/providers/party/__init__.py`:~1112-1122 (_get_voter_id): Fallback voter id 'anonymous' (and 'user:<id>') is shared by all callers without a token, so with threshold>1 those callers count as one voter. Fine for the guest flow, worth a short comment. ([file/line](https://github.com/music-assistant/server/pull/7081/files))

  ```
  Nit: all callers without a token collapse to the single voter 'anonymous'. That is fine for guests (each has a token), but a one-line comment would make the intent clear.
  ```

</details>

<details><summary><b>server#7105</b> Bump `aiosendspin` to 10.2.1 to fix Opus stutter on ESP32 ESPHome speakers — ready to merge, needs maintainer attention (S)</summary>

Author: @maximmaxim345 · CI: green · Copilot: reviewed current head (655c0d2) at 2026-10-19T16:27:04Z · head `655c0d22` · [PR](https://github.com/music-assistant/server/pull/7105)

Two-line bump of aiosendspin 10.2.0 to 10.2.1 in the sendspin manifest and requirements_all.txt. It fixes an Opus stutter regression on ESP32 ESPHome speakers.
All CI checks pass (lint, pytest 1/3 to 3/3, audit, CodeQL, provider-scope). The dependency audit found no vulnerabilities.
Copilot reviewed the current head and recommends approval with no findings. No human review yet, and merge state is blocked pending review.
The PR is labelled bugfix, backport-to-stable and dependencies-reviewed. Stable pins av==16.1.0, so the cherry-pick may conflict.

**Copilot**

- Approval recommended, no open issues. Both pins match and upstream release 10.2.1 confirms the Opus fix.

**Claude**

- **info** `music_assistant/providers/sendspin/manifest.json`:10: Pin bumped consistently with requirements_all.txt line 16. Dependency audit shows no known vulnerabilities. Nothing blocking. ([file/line](https://github.com/music-assistant/server/pull/7105/files))

  ```
  LGTM. The pins in manifest.json and requirements_all.txt match, and the audit is clean.
  ```
- **info** `music_assistant/providers/sendspin/manifest.json`:10: Backport note: stable has aiosendspin 10.2.0 but av==16.1.0 (dev has 18.1.0). The hunk's context line differs, so a plain cherry-pick will likely conflict and needs a manual backport. ([file/line](https://github.com/music-assistant/server/pull/7105/files))

  ```
  The backport-to-stable label is set, but stable pins av==16.1.0 next to this line, so the automatic cherry-pick will probably conflict. Check the backport job output and fix it by hand if needed.
  ```

</details>

<details><summary><b>aiosonos#186</b> Bump ruff from 0.15.17 to 0.17.0 — almost ready, needs maintainer attention 🟡 5d (S)</summary>

Author: @dependabot[bot] · CI: red · Copilot: n/a (aiosonos); a Copilot review exists on current head: approval recommended, 0 findings · head `c9dcc762` · [PR](https://github.com/music-assistant/aiosonos/pull/186)

Dependabot bump of ruff 0.15.17 to 0.17.0 (pyproject.toml only, 1+/1-).
Tests on 3.11-3.14 pass; the lint (pre-commit ruff-check) job fails with 29 CPY001 errors.
Cause: 0.17.0 stabilized CPY001 and the repo uses select=ALL.
Fix is one commit adding CPY001 to the ignore list. Dependabot cannot do this itself, so a maintainer must push.
Copilot reviewed the current head with no findings.

**Copilot**

- n/a or no findings

**Claude**

- **problem** `pyproject.toml`:None: ruff 0.17.0 stabilized CPY001 (missing copyright notice); with select=ALL the lint job fails with 29 CPY001 errors across aiosonos/, scripts/ and tests/. Fix: add CPY001 to [tool.ruff.lint] ignore. ([file/line](https://github.com/music-assistant/aiosonos/pull/186/files))

  ```
  The lint job fails with ruff 0.17.0: CPY001 (Missing copyright notice at top of file) is now stable, and select = ["ALL"] enables it, giving 29 errors. Please add "CPY001", with a comment such as '# No per-file copyright headers in this project', to [tool.ruff.lint] ignore in pyproject.toml.
  ```

**Suggested fix**

```diff
--- a/pyproject.toml
+++ b/pyproject.toml
@@ -1,6 +1,7 @@
 [tool.ruff.lint]
 ignore = [
   "ANN002", # Just annoying, not really useful
   "ANN003", # Just annoying, not really useful
   "ANN401", # Opinioated warning on disallowing dynamically typed expressions
+  "CPY001", # No per-file copyright headers in this project
   "D203", # Conflicts with other rules

```

**Claude Code prompt**

```
Repo: music-assistant/aiosonos, PR #186 (branch dependabot/pip/ruff-0.17.0, bump ruff 0.15.17 to 0.17.0). Problem: the lint CI job fails with 29 CPY001 'Missing copyright notice at top of file' errors, because ruff 0.17.0 stabilized CPY001 and [tool.ruff.lint] uses select = ["ALL"]. Fix: in pyproject.toml add "CPY001", # No per-file copyright headers in this project, to the [tool.ruff.lint] ignore list (keep it alphabetical after ANN401). Push to the PR branch (note: Dependabot stops managing the PR once edited). Test: pip install -e '.[test]' then run 'pre-commit run --all-files' and 'pytest'; both must pass.
```

</details>

<details><summary><b>frontend#2944</b> Avoid background refresh to clear the name field in MusicQuiz — almost ready, needs maintainer attention (M)</summary>

Author: @TimoPtr · CI: green · Copilot: reviewed current head (6ac0c1b) on 2026-10-15: approval recommended · head `6ac0c1b9` · [PR](https://github.com/music-assistant/frontend/pull/2944)

Fixes Music Quiz join form being wiped by event-driven info refreshes: background fetches no longer raise loading and bursts are debounced (300ms) into one fetch; timer is cancelled on unmount/clear.
Logic reviewed: request-id handling is safe, the background fetch's finally clears loading, and the !loading guard in showLanding was kept, resolving stvncode's and Copilot's earlier concern.
CI green on head, Copilot reviewed head and recommends approval. Branch is behind main (mergeable_state behind).
Remaining: missing before/after screenshots or video (required), and an optional stronger loading regression assertion in the composable test. Awaiting stvncode (requested reviewer); author replied 2026-10-15.

**Copilot**

- Low: no screenshot/video attached for UI behavior change (thread outdated, still unresolved on PR).
- Low (optional): tests/composables/useMusicQuizPlayer.test.ts:~734 - loading stays-false assertion is made after the mock already resolved, so it would pass even if fetchInfo raised loading unconditionally; use a deferred response and assert loading before resolving.
- Earlier medium finding (keep !loading guard) was addressed: guard retained in showLanding on this head.

**Claude**

- **low** `tests/composables/useMusicQuizPlayer.test.ts`:734: Burst-coalescing test checks loading only after the mocked getMusicQuizInfo has resolved, so it does not protect the core regression (background refresh must not raise loading). Use a deferred promise and assert loading.value is false while the background request is pending. ([file/line](https://github.com/music-assistant/frontend/pull/2944/files))

  ```
  The loading assertion runs after the mock has already resolved, so this would still pass if fetchInfo({background:true}) raised loading. Could you make getMusicQuizInfo return a deferred promise, advance the 300ms timer, assert player.loading.value === false while pending, then resolve it?
  ```
- **low** `(PR description)`:None: Frontend CLAUDE.md/PR standards require before and after screenshots or a short video for UI-affecting PRs; none attached. Original Copilot thread still unresolved. ([file/line](https://github.com/music-assistant/frontend/pull/2944/files))

  ```
  Per the frontend contribution standards, UI-affecting PRs need before/after screenshots or a short recording. Could you attach a short video showing the typed name and focus surviving a burst of join events (before vs after)?
  ```

**Claude Code prompt**

```
Repo music-assistant/frontend, PR #2944, branch fix/music-quiz-landing-refresh. In tests/composables/useMusicQuizPlayer.test.ts, test 'coalesces a burst of unjoined updates into one background refresh without flashing loading': make mockGetMusicQuizInfo return a deferred promise for the second call, advance timers 300ms, assert player.loading.value === false while it is pending, then resolve it and assert again. Also attach before/after screenshots or a short video to the PR description (manual, by author). Test: pnpm test:run tests/composables/useMusicQuizPlayer.test.ts, then pnpm exec vue-tsc --noEmit and pnpm lint:check.
```

</details>

<details><summary><b>frontend#3013</b> Hide shuffle and artist radio for authors and narrators — almost ready, needs maintainer attention (M)</summary>

Author: @fmunkes · CI: green · Copilot: reviewed current head (ed35640) · head `ed356406` · [PR](https://github.com/music-assistant/frontend/pull/3013)

Hides shuffle and artist radio for author/narrator artists via new isAuthorOrNarrator helper (with test), used in ArtistHero, radioRelevant, ItemContextMenu and ArtistDetails.
CI green on head; Copilot reviewed head with one low finding (screenshots).
Code looks correct and follows conventions (helper plus colocated test, no Vuetify, no new strings).
Only gap: required before/after screenshots missing; author pushed back. Branch is behind main.
No linked support issues; author is a CONTRIBUTOR.

**Copilot**

- Low: before/after screenshots missing for header and menu UI changes (ArtistHero.vue:29). Author replied the change is obvious (thread resolved).

**Claude**

- **low** `(PR description)`:None: Frontend CLAUDE.md requires before and after screenshots for UI PRs; none attached, and the author declined Copilot's request. The 'related issue' and 'related backend PR' placeholders are also unfilled. ([file/line](https://github.com/music-assistant/frontend/pull/3013/files))

  ```
  Per the frontend contribution rules, UI PRs need before and after screenshots (author/narrator header and the context/play menus, showing Play still present). Please attach them to the description, and remove or fill the unfilled related issue/backend PR placeholders.
  ```
- **low** `src/helpers/author_narrator.ts`:8: An ItemMapping of an author/narrator has no artist_type, so it is treated as a singer and shuffle/radio stay visible for it (acknowledged in code comment). The changes to radioRelevant and canPlayShuffled have no tests of their own. ([file/line](https://github.com/music-assistant/frontend/pull/3013/files))

  ```
  Nit: item mappings (e.g. from album/audiobook artist chips) bypass the new check and still offer shuffle/radio. Consider a test for radioRelevant and canPlayShuffled with an author item, and check whether mappings reach those menus.
  ```

**Claude Code prompt**

```
Repo music-assistant/frontend, PR #3013, branch author-narrator-hide-shuffle-radio. Finding: PR changes UI but has no before/after screenshots (required by CLAUDE.md). Fix: run pnpm dev, open an author and a narrator page, capture header and context/play menus before (main) and after (branch) showing Play remains, and add them to the PR description; also remove unfilled related issue/backend placeholders. Test: pnpm exec vue-tsc --noEmit, pnpm lint:check, pnpm test:run.
```

</details>

<details><summary><b>server#6809</b> Allow impersonation on playlist edits, queue commands and lyrics — almost ready, needs maintainer attention (L)</summary>

Author: @fmunkes · CI: green · Copilot: waiting for Copilot · head `1c8b81da` · [PR](https://github.com/music-assistant/server/pull/6809)

Adds allow_impersonation to playlist write, player_queues/* and lyrics commands, with player-filter checks on every queue command and visible-source checks on playlists and lyrics. All 13 review threads are resolved, including Marvin's three from today (skip hidden URI instead of raising, system_auth_context for internal leadership transfer, schema 99 after rebase), answered at 16:42. CI is green, tests were added for each access rule, no stored-data change so no migration, and no audio URL exposure. I found no new problems. Open items: Copilot has not reviewed the current head, and the base is still impersonation-reads-basic (stacked on #6802), so it is blocked until #6802 lands.

**Copilot**

- Latest Copilot review (2026-10-15T17:19Z) covers commit 48e03aa8, not current head 1c8b81da; 0 open findings there (all 8 earlier Copilot threads resolved).
- Commits since then (rebase to schema 99, hidden-URI skip in builtin playlists, system_auth_context for leadership transfer) have not been reviewed by Copilot.

**Claude**

- No findings.

</details>

<details><summary><b>server#7064</b> Add Subsonic API plugin provider — almost ready, needs maintainer attention (XL)</summary>

Author: @ndreno · CI: green · Copilot: waiting for Copilot · head `aecababc` · [PR](https://github.com/music-assistant/server/pull/7064)

Large new experimental plugin serving Subsonic API on /rest/*, jukebox-only playback (no stream/download, so usage policy respected), plus core PlaylistController.edit_playlist_tracks with test.
CI green on current head. Author pushed fixes for all 17 Copilot threads after its review; Copilot has not reviewed head aecababc yet.
My skim found two small access-control gaps (config action scope check, disabled/service users in auth). No stored-data migration needed.
Needs Copilot re-review and maintainer review; docs PR linked (music-assistant.io#1134).

**Copilot**

- Latest Copilot review covers cb9910bc, not current head aecababc (5 later commits incl. the fixes). 17 threads (8 critical, 9 problem): password reveal needing USERS_MANAGE, private playlist cover art, caller source filters for artists/byYear, player access in jukebox, jukebox delete/lock/index consistency, error translation, starred pagination, queue paging, album/artist count scoping, playlist concurrency and bulk edits. All 17 threads are resolved/outdated and the commits after the review claim to address each; not re-verified by Copilot.

**Claude**

- **problem** `music_assistant/providers/subsonic_server/__init__.py`:handle_config_action (~L118): REGENERATE_PASSWORDS action only hidden in the UI for non-managers; the handler itself does not check USERS_MANAGE, so any caller able to trigger provider config actions can rotate every user's Subsonic password. ([file/line](https://github.com/music-assistant/server/pull/7064/files))

  ```
  The regenerate-passwords button is only offered when the caller has `USERS_MANAGE`, but `handle_config_action` does not re-check it. Please enforce `has_scope(get_current_user(), Scope.USERS_MANAGE)` in the handler (and raise `InsufficientPermissions`) so the action cannot be invoked directly.
  ```
- **problem** `music_assistant/providers/subsonic_server/api.py`:_authenticate (~L124-135): After credential verification only LIBRARY_READ is checked; the user's enabled flag and SERVICE role are not. A disabled user (the config page hides them, so their password still derives from the secret) could still authenticate if get_user_by_username returns disabled users. ([file/line](https://github.com/music-assistant/server/pull/7064/files))

  ```
  `_authenticate` should reject `not user.enabled` (and `UserRole.SERVICE`, as the options page already excludes them) with WRONG_CREDENTIALS, otherwise a disabled account's derived app password keeps working. Please add a test.
  ```
- **nit** `music_assistant/providers/subsonic_server/api.py`:_authenticate: No throttling of failed auth attempts on /rest/*; app password entropy is high (24 base32 chars) so low risk. ([file/line](https://github.com/music-assistant/server/pull/7064/files))

  ```
  Consider rate limiting failed logins on /rest/* (non-blocking given the 120-bit app password).
  ```

**Suggested fix**

```diff
--- a/music_assistant/providers/subsonic_server/api.py
+++ b/music_assistant/providers/subsonic_server/api.py
@@ async def _authenticate
-        if user is None or not verify_credentials(
+        if user is None or not user.enabled or user.role == UserRole.SERVICE or not verify_credentials(
--- a/music_assistant/providers/subsonic_server/__init__.py
+++ b/music_assistant/providers/subsonic_server/__init__.py
@@ async def handle_config_action
         if action == CONF_ACTION_REGENERATE_PASSWORDS:
+            caller = get_current_user()
+            if caller is not None and not has_scope(caller, Scope.USERS_MANAGE):
+                raise InsufficientPermissions("Managing users is required")

```

**Claude Code prompt**

```
Repo music-assistant/server, PR #7064, branch subsonic-server (fork ndreno/server). In music_assistant/providers/subsonic_server/api.py _authenticate, reject users that are disabled or have UserRole.SERVICE with ErrorCode.WRONG_CREDENTIALS. In __init__.py handle_config_action, require Scope.USERS_MANAGE for CONF_ACTION_REGENERATE_PASSWORDS (raise InsufficientPermissions). Add tests in tests/providers/subsonic_server/test_api.py and test_provider.py. Run pytest tests/providers/subsonic_server and pre-commit run --all-files.
```

</details>

<details><summary><b>server#7082</b> Limit Tidal to one concurrent stream per account — almost ready, needs maintainer attention (L)</summary>

Author: @jozefKruszynski · CI: red · Copilot: waiting for Copilot · head `cba9df6b` · [PR](https://github.com/music-assistant/server/pull/7082)

Tidal now declares max_concurrent_streams=1 and refuses setup/reconfigure with an account already used by another Tidal instance, with strings, en.json and tests. The author cut the PR back after Marvin's question and replied at 16:36 (needs maintainer follow-up). CI red only from pytest 3/3: pytorch index timeout during dependency install, a rerun should fix it. Copilot's review on the current head failed on quota, so none exists for cba9df6. One real gap: the setup check uses the caller-filtered get_provider_configs, so another member's private Tidal instance is missed. Not backportable as-is.

**Copilot**

- Latest Copilot review on current head cba9df6 failed (user quota limit), so no review covers this commit.
- Earlier reviews on older commits (11e587d, cb1701d, 74a69e5) raised cross-user exclusivity, handover and unload-lifecycle issues; all addressed or dropped when the author cut the PR back to stream limit + setup check.

**Claude**

- **problem** `music_assistant/providers/tidal/setup_flow.py`:90: _account_in_use uses get_provider_configs(), which hides music sources the caller cannot see. When a member sets up Tidal, another member's private Tidal instance for the same account is not found, so duplicates (each with its own 1-stream slot) are still possible. Copilot raised exactly this earlier; it was dropped in the cut-back. ([file/line](https://github.com/music-assistant/server/pull/7082/files))

  ```
  `config.get_provider_configs()` filters out music sources the calling member cannot use (controllers/config/providers.py, `_is_hidden_source`). If member A has a private Tidal instance and member B signs in with the same account, this check will not see A's instance and will let B add a duplicate with an independent stream slot. Please read the stored provider configs unfiltered (e.g. iterate `mass.config.get(CONF_PROVIDERS, {})` filtered on domain) and add a two-user test. Keep the abort message generic so it does not leak who holds the account.
  ```
- **nit** `tests/providers/tidal/test_setup_flow.py`:None: Test mocks get_provider_configs, so it would not catch the visibility-filter gap above. ([file/line](https://github.com/music-assistant/server/pull/7082/files))

  ```
  Mock the stored config (CONF_PROVIDERS) instead and add a case where the other instance is private to another user.
  ```
- **info** `music_assistant/providers/tidal/provider.py`:111: max_concurrent_streams=1 is correct and covered by test_stream_limits. Maintainer thread (MarvinSchenkel) asked why extra code is needed; author cut back and replied, thread still unresolved. No stored-data migration needed. ([file/line](https://github.com/music-assistant/server/pull/7082/files))

  ```
  n/a
  ```

**Suggested fix**

```diff
--- a/music_assistant/providers/tidal/setup_flow.py
+++ b/music_assistant/providers/tidal/setup_flow.py
@@ async def _account_in_use(session: SetupSession, user_id: str) -> bool:
     mass = session.mass
-    for config in await mass.config.get_provider_configs(provider_domain=DOMAIN):
-        if config.instance_id == session.context.instance_id:
+    # read the stored configs: get_provider_configs hides other members' private sources
+    for instance_id, raw_conf in mass.config.get(CONF_PROVIDERS, {}).items():
+        if raw_conf.get("domain") != DOMAIN or instance_id == session.context.instance_id:
             continue
-        stored = mass.config.get_provider_setup_value(config.instance_id, CONF_USER_ID)
+        stored = mass.config.get_provider_setup_value(instance_id, CONF_USER_ID)
         if stored and str(stored) == user_id:
             return True
     return False
(also: from music_assistant.constants import CONF_PROVIDERS; update tests to mock mass.config.get)
```

**Claude Code prompt**

```
Repo music-assistant/server, PR #7082, branch jozefKruszynski/tidal-single-stream-limit (target dev). Finding: music_assistant/providers/tidal/setup_flow.py _account_in_use calls mass.config.get_provider_configs(provider_domain=DOMAIN), which filters out music sources the calling member cannot see, so another member's private Tidal instance on the same account is not detected. Fix: iterate mass.config.get(CONF_PROVIDERS, {}) (from music_assistant.constants), keep entries with domain == DOMAIN and instance_id != session.context.instance_id, compare get_provider_setup_value(instance_id, CONF_USER_ID) as str to user_id. Keep the abort message generic. Update tests/providers/tidal/test_setup_flow.py to mock mass.config.get and add a case where the holder is private to another user. Test: pytest tests/providers/tidal tests/providers/stream_limits, then pre-commit run --all-files. Also re-run the failed pytest 3/3 CI job (pytorch index timeout).
```

</details>

<details><summary><b>frontend#2146</b> Improve waveform seek preview with 3-level brightness — not ready yet, needs maintainer attention 🔴 78d (S)</summary>

Author: @dmoo500 · CI: red · Copilot: reviewed current head (cb8c883, 2026-10-05): changes recommended, 1 open finding · head `cb8c883f` · [PR](https://github.com/music-assistant/frontend/pull/2146)

Small (39 lines, 1 file) change adding a hover-preview layer to the fullscreen waveform with three brightness levels.
Design is contested: MarvinSchenkel (maintainer) said on 2026-07-16 he left out the faded hover on purpose and asked stvncode and marcelveldt to weigh in. No reply from them. tbrasser's feedback was addressed.
Copilot's current-head review has one open medium finding, which I confirmed: the layers composite to 0.65 instead of 0.5.
Verify CI fails only because the PR has no label. Test and Lint pass.
Needs a maintainer decision on whether to accept the feature at all. If yes, the author must fix the alpha and the label, and add a before screenshot.

**Copilot**

- Medium, WaveformTrack.vue:67 (also ~84): hover layer at stroke-opacity 0.5 is painted over the 0.3 dim layer, so effective alpha is 0.65, not the documented 0.5. Use an opacity that yields 0.5 or make the layer clips mutually exclusive.

**Claude**

- **problem** `src/layouts/default/PlayerOSD/WaveformTrack.vue`:67: Hover layer composites over the dim layer (0.5 over 0.3 = 0.65 effective), so the three levels are not the documented 0.3/0.5/1.0. Confirms Copilot's finding. The hover clip region always lies in the unplayed area, where the dim layer also paints. Fix: clip the dim layer to exclude the hover region, or set HOVER_ALPHA so the composite is 0.5 (about 0.286). ([file/line](https://github.com/music-assistant/frontend/pull/2146/files))

  ```
  The hover SVG is painted on top of the dim layer, so 0.5 stroke-opacity composites to 0.5 + 0.3*(1-0.5) = 0.65, not the 0.5 described in the PR. Either clip the dim layer so it does not paint under the hover region, or lower HOVER_ALPHA to about 0.29 so the composite is 0.5.
  ```
- **problem** `(PR metadata)`:None: No label on the PR, so the required Verify check fails (needs one of bugfix, enhancement, new-feature, etc.). The PR template's single Types of changes box should also be ticked. Maintainers can add the label. ([file/line](https://github.com/music-assistant/frontend/pull/2146/files))

  ```
  The Verify check fails because the PR has no label. Please make sure the Types of changes box in the PR template is ticked (exactly one) so the label can be set.
  ```
- **minor** `(PR description)`:None: CLAUDE.md asks for before and after screenshots on UI PRs. Only after screenshots are included; the before state is described in text only. ([file/line](https://github.com/music-assistant/frontend/pull/2146/files))

  ```
  Please add a before screenshot next to the after ones, as required for UI PRs.
  ```
- **minor** `src/layouts/default/PlayerOSD/WaveformTrack.vue`:81: progressClipPath and hoverClipPath use unnamed magic string 'inset(0 100% 0 0)' and duplicate the clamp logic. Could be simplified with min/max. Style only. No tests for the clip computation. ([file/line](https://github.com/music-assistant/frontend/pull/2146/files))

  ```
  Optional: compute lo = Math.min(p, h) and hi = Math.max(p, h) once to simplify both clip paths, and extract the empty-clip string into a constant.
  ```

</details>

<details><summary><b>frontend#2809</b> Play all of an artist's albums in the order shown — not ready yet, needs maintainer attention 🔴 13d (L)</summary>

Author: @RyanAtTanagra · CI: green · Copilot: waiting for Copilot · head `eea07d8c` · [PR](https://github.com/music-assistant/frontend/pull/2809)

Adds a 'Play all' action to the artist albums listing menu (ItemsListing showPlayAll prop) that loads all pages and plays with shuffle:false, QueueOption.REPLACE.
CI green; Copilot's 3 earlier findings fixed with tests, but Copilot has not reviewed current head (quota errors).
Maintainer marcelveldt objected to the design on Sep 28; author answered, no maintainer follow-up yet.
Branch has merge conflicts, playAll lacks toast/error handling, only one screenshot.
Next move is a maintainer decision on whether to accept the feature at all.

**Copilot**

- Review on older commit 627f0ec: (1) hide action when api.supportsPlayMediaShuffle is false, (2) use QueueOption.REPLACE not default, (3) add ItemsListing tests. All three addressed in eea07d8 and threads resolved.
- Reviews on current head eea07d8 (Oct 6 and Oct 7) failed: 'unable to review, requester reached quota limit'. No effective Copilot review of the current head.

**Claude**

- **problem** `src/components/ItemsListing.vue`:2254: playAll has no error handling or user feedback: api.playMedia failure is an unhandled rejection and success shows no toast (CLAUDE.md requires toast.success/toast.error on user-triggered API calls). Also loadAllItems can take long on big discographies with no feedback. ([file/line](https://github.com/music-assistant/frontend/pull/2809/files))

  ```
  playAll() awaits loadAllItems() and api.playMedia() without a try/catch. Per the frontend guidelines every user-triggered API call needs toast.success on success and toast.error on failure (errors must not be swallowed). Please wrap it in try/catch and show a toast (new strings go in src/translations/en.json only).
  ```
- **problem** `(PR-level)`:None: Maintainer marcelveldt objected to the approach on Sep 28 (server already handles this; another hidden playback entry point is confusing; asked to focus on the underlying issue first). Author replied, no maintainer agreement since. Design must be agreed before merge. ([file/line](https://github.com/music-assistant/frontend/pull/2809/files))

  ```
  Design needs maintainer sign-off before further polish: the open question from the Sep 28 review (is a context-menu Play all the right place, or should the server/shuffle behaviour be addressed instead) is unresolved.
  ```
- **problem** `(PR-level)`:None: mergeable_state is dirty: branch conflicts with main and needs a rebase. ([file/line](https://github.com/music-assistant/frontend/pull/2809/files))

  ```
  This branch has conflicts with main, please rebase.
  ```
- **minor** `(PR-level)`:None: Guidelines require before and after screenshots for UI PRs; only one screenshot is attached. ([file/line](https://github.com/music-assistant/frontend/pull/2809/files))

  ```
  Please add before and after screenshots to the description as required for frontend PRs.
  ```

</details>

<details><summary><b>server#3611</b> Add DLNA Receiver plugin provider — not ready yet, needs maintainer attention 🟡 6d (XL)</summary>

Author: @trudenboy · CI: green · Copilot: waiting for Copilot · head `0d643083` · [PR](https://github.com/music-assistant/server/pull/3611)

New alpha plugin provider exposing MA as a UPnP/DLNA MediaRenderer (SSDP, SOAP, GENA, audio proxy); XL, 6.6k lines, 102+ tests.
CI green on head 0d64308; all 58 review threads resolved, no criticals found in my skim (SSRF guard, SSDP EXT, subscription caps, recursion filter fixes are in).
Blockers: OzGav's CHANGES_REQUESTED (Aug 2) is still active; Copilot has not reviewed the current head (waiting for Copilot).
Author replied to latest feedback on Oct 13 and said they would finish up; ball is with maintainers (Marvin/OzGav requested).
Residual: DNS rebinding TOCTOU in the SSRF check (suggestion only).

**Copilot**

- Latest Copilot review (2026-04-23) covers f1ed739, not current head 0d64308 (synced from provider repo v1.2.8). Earlier Copilot rounds (eventing _send_notify returning on first callback even on >=300, _on_play bypassing plugin source proxy, etc.) were all marked resolved.

**Claude**

- **suggestion** `music_assistant/providers/dlna_receiver/urls.py`:None: validate_outbound_url resolves the hostname for the check but aiohttp resolves it again when fetching (DNS rebinding TOCTOU). RFC1918 and the MA host's own LAN IP remain reachable, so a LAN device can make MA fetch internal HTTP URLs. Loopback/link-local are blocked. ([file/line](https://github.com/music-assistant/server/pull/3611/files))

  ```
  Heads-up: `validate_outbound_url` resolves the host, but aiohttp re-resolves when fetching, so a rebinding hostname can pass the check and then hit an internal address. Consider pinning the resolved IP via a custom resolver/connector, or at least documenting the residual LAN-reachability risk. Not necessarily blocking for alpha.
  ```
- **process** `(PR)`:None: OzGav's CHANGES_REQUESTED review (2026-08-02) is still formally active although all 58 threads are resolved and the author replied on 2026-10-13; needs re-review/dismissal. Head is an automated bot sync, so Copilot has not reviewed the final code. PR is XL, so human review should re-verify the provider-repo sync did not regress earlier fixes (recursion filter, DIDL unescape). ([file/line](https://github.com/music-assistant/server/pull/3611/files))

  ```
  All threads are resolved; @OzGav @MarvinSchenkel please re-review at 0d64308 and update/dismiss the change request.
  ```
- **nit** `music_assistant/translations/en.json`:None: PR touches music_assistant/translations/en.json (+9) outside the provider dir; confirm it is the expected generated strings output. ([file/line](https://github.com/music-assistant/server/pull/3611/files))

  ```
  Please confirm the en.json change is just the generated strings.json sync.
  ```

</details>

<details><summary><b>server#6802</b> Allow impersonation on item reads and recommendations — not ready yet, needs maintainer attention (XL)</summary>

Author: @fmunkes · CI: green · Copilot: waiting for Copilot · head `49deb904` · [PR](https://github.com/music-assistant/server/pull/6802)

XL stacked PR (on #6801) adding allow_impersonation to read commands plus visible-provider resolution (get/resolve_visible_provider), per-user single-flight and per-user sonic cache. All 39 files' diffs read. CI green (23 checks). Copilot has not reviewed head 49deb90 (last review at 3ae0633, 0 open) so it is waiting for Copilot. Marvin's 2 findings were fixed at head; author just merged dev and replied. No correctness bugs found; two low notes (behaviour change in _select_provider_id, lost single-flight guard on playlist pages). Security-sensitive, needs human review.

**Copilot**

- Latest Copilot review covers 3ae0633, not the current head 49deb90 (author pushed after it).
- At 3ae0633: 0 open findings, 1 resolved (High: cross-account playlist cache contamination during provider failover). Overview flags 'Needs a closer look': cross-cutting authorization, cache isolation and elevated metadata refresh need final human security review.
- ~20 earlier Copilot rounds on this PR, all addressed by author.

**Claude**

- **low** `music_assistant/controllers/music/media/base.py`:3010: _select_provider_id now raises MediaNotFoundError for unrestricted/internal callers when no mapping has a loaded, available instance (previously returned the first mapping). This changes behaviour for admins and background code, beyond impersonation. ([file/line](https://github.com/music-assistant/server/pull/6802/files))

  ```
  `_select_provider_id` for the unrestricted path now raises `MediaNotFoundError` when no mapping has an available instance, where it used to return the first mapping and fail later (or serve a library fallback). Is that intended for internal callers (sync, metadata refresh, play)? If so, please call it out in the PR description; if not, consider falling back to the first mapping when nothing is loaded.
  ```
- **low** `music_assistant/controllers/music/media/playlists.py`:1751: @guard_single_request on _get_provider_playlist_tracks was removed when pages were inlined into _iter_provider_playlist, so concurrent identical page fetches are no longer joined into one provider call. ([file/line](https://github.com/music-assistant/server/pull/6802/files))

  ```
  Dropping `@guard_single_request` from the playlist page fetch means simultaneous requests for the same playlist page each hit the provider (rate limits, usage policy: no re-fetching what is already in flight). Consider keeping the guard on a small per-page helper that receives the resolved provider instance id (the guard key now includes user and role, so it is safe).
  ```
- **info** `music_assistant/controllers/music/media/artists.py`:1554: Marvin's earlier points (match_provider crash on hidden mapping, track album attaching a hidden library album) are fixed at head (visibility skip in both match_provider loops, first visible album in tracks.get) with tests; dev was merged in. Rebase conflict status should be re-confirmed by a maintainer. ([file/line](https://github.com/music-assistant/server/pull/6802/files))

  ```
  Verified the match_provider hidden-mapping skip and the visible-album pick in tracks.get; both have tests. Thanks.
  ```

</details>

<details><summary><b>server#6882</b> Let synced lyrics lead the AI Radio post onset — not ready yet, needs maintainer attention 🟡 6d (M)</summary>

Author: @jpittelkow · CI: green · Copilot: reviewed current head 7b9eed3 (2026-10-11T19:16Z); 1 low finding open · head `7b9eed31` · [PR](https://github.com/music-assistant/server/pull/6882)

Lyrics-led AI Radio post onset with analysis override only when more than 5 s later; gather runs both lookups in parallel. Code and tests look correct, CI green, tests cover the strict boundary, lookup failure and timeout. Copilot reviewed current head, only a low description-length nit open. Maintainer (marcelveldt) asked for a guard against late lyrics; the author replied with data and declined to add one here. Waiting on maintainer decision.

**Copilot**

- LOW (open): PR description too long, suggests condensing to a few sentences (constants.py:142)
- MEDIUM (resolved): add test for strict 5.0 s boundary; now covered by the (9.0, 4.0) test case

**Claude**

- **medium** `music_assistant/providers/ai_radio/rendering.py`:599: Open maintainer concern: lyrics now always lead, analysis can only push the onset later, so late or wrong lyrics are no longer guarded (author's own Curtis 187 case, 9.3 s vs 3.2 s, talked over the singer). marcelveldt asked for a guard; author scored the suggested DEFAULT_VOCAL_CONFIG guard (worse: 11 right), declined to add the 'voice never stops' guard (22 right, 0 over singer) and offered it as a follow-up. Needs a maintainer decision. ([file/line](https://github.com/music-assistant/server/pull/6882/files))

  ```
  The data supports the rule overall (23 vs 13 right), but the remaining risk is talking over the singer when lyrics are late. Decision needed: accept the plain rule with the 'voice never stops' guard as a follow-up, or include the guard here. Either way please keep the data in the description and note the known over-the-singer cases.
  ```

</details>

<details><summary><b>server#7044</b> Let a Sendspin web/app player be shared with other devices — not ready yet, needs maintainer attention (L)</summary>

Author: @teancom · CI: green · Copilot: reviewed current head (approval recommended) · head `31e6c701` · [PR](https://github.com/music-assistant/server/pull/7044)

Adds a 'Share with other devices' setting for Sendspin web/app players that clears the private flag, and makes the websocket event filter follow live private status.
CI is green and Copilot's latest review on the current head has no open findings; tests are thorough (310 lines).
No migration or usage-policy concern: new optional config key defaulting to False, no audio URL exposure.
Blocker is direction: marcelveldt questions the approach and prefers a client-declared flag (spec change); author replied on Oct 17 and awaits maintainers.
Stale frontend state on revocation is acknowledged and deferred.

**Copilot**

- Earlier review (on a9360598): medium/critical - restricted client keeps stale cached player/queue state when its own player is shared and leaves its filter; resolved, author rebutted that this matches existing behaviour when an admin edits a user's filter and belongs in a separate change.
- Latest review on 31e6c701: 0 open findings, approval recommended.

**Claude**

- **question** `PR design (music_assistant/providers/sendspin/player.py)`:None: Maintainer marcelveldt (MEMBER) doubts the approach: prefers the Sendspin client itself to flag private vs shared. Author notes that needs a spec change (90-day clock) and pinged maximmaxim345; no maintainer decision yet. ([file/line](https://github.com/music-assistant/server/pull/7044/files))

  ```
  Before more review effort, can we settle the direction? @marcelveldt prefers the client to declare private/shared, which needs a Sendspin spec change. If we want this server-side setting as an interim step, please say so explicitly.
  ```
- **minor** `music_assistant/controllers/webserver/websocket_client.py`:581: Sharing the own client player removes it from a restricted client's event stream without telling the frontend, so cached player/queue state goes stale until reload. Author acknowledges this and defers it; consistent with existing filter-edit behaviour. ([file/line](https://github.com/music-assistant/server/pull/7044/files))

  ```
  Known limitation acknowledged in the thread. Please open a follow-up issue for an 'access changed' notification so it is tracked.
  ```

</details>

<details><summary><b>server#7101</b> [Backport to stable] 2.10.8 — not ready yet, needs maintainer attention (XL)</summary>

Author: @github-actions[bot] · CI: pending · Copilot: waiting for Copilot · head `a363faeb` · [PR](https://github.com/music-assistant/server/pull/7101)

Automated stable release backport of 4 cherry-picks (Tidal multi-disc track numbers #7090, Spotify reconfigure account keep #7098, Sendspin Cast launch-before-stream #7074, queue position on stopped player #7022). No check runs reported on the head SHA yet and no Copilot review exists, so it cannot be called ready. My read of the diff found no correctness, migration, usage-policy or convention problems; each change ships with tests. The Sendspin/Cast change is the largest and most intricate (play generation / pending future logic), worth a maintainer look. Needs CI green before merge.

**Copilot**

- n/a or no findings

**Claude**

- No findings.

</details>

<details><summary><b>frontend#2710</b> Add optional copy text button in setup dialog — almost ready, waiting for author (M)</summary>

Author: @afeldman1 · CI: green · Copilot: reviewed current head (8ce7094) on 2026-10-05: changes recommended, 1 low finding open; also notes branch conflicts with main · head `8ce70941` · [PR](https://github.com/music-assistant/frontend/pull/2710)

Adds optional copy_text field to SetupFlowStep and a copy button on FORM and EXTERNAL setup steps, with toasts, en.json strings and 3 tests.
CI green on head 8ce7094; screenshot present; shadcn Button + lucide Copy used, no Vuetify, translations only in en.json.
Copilot's earlier findings are resolved; one low open (comment says EXTERNAL only).
Branch conflicts with main; stvncode asked for a rebase on Oct 9, no reply.
Related models#395 and server#6268 should merge first (not checked here).

**Copilot**

- Low: src/plugins/api/interfaces.ts:815 copy_text annotated [EXTERNAL] only, but FORM steps also render/test it; document both (thread unresolved)
- Earlier findings (missing i18n key, failure toast, overflow, failure test, server plumbing, screenshot) all resolved

**Claude**

- **problem** `(branch)`:None: Branch is dirty/conflicts with main; maintainer stvncode asked author to rebase on 2026-10-09, no response yet. ([file/line](https://github.com/music-assistant/frontend/pull/2710/files))

  ```
  Thanks @afeldman1! Please rebase onto main and resolve the conflicts so CI can re-run on the merged result.
  ```
- **minor** `src/plugins/api/interfaces.ts`:815: Comment says copy_text is [EXTERNAL] only but FORM steps render it too (open Copilot thread). ([file/line](https://github.com/music-assistant/frontend/pull/2710/files))

  ```
  The `[EXTERNAL]` tag is too narrow: the dialog also renders `copy_text` on FORM steps (and tests it). Please change to `// copy_text [EXTERNAL, FORM]: ...`.
  ```
- **nit** `src/components/SetupFlowDialog.vue`:52: The copy_text box (code + copy button) is duplicated verbatim for FORM (l.52-70) and EXTERNAL (l.115-132) steps; extract a small CopyTextRow sub-component per CLAUDE.md (focused sub-components, component size). Component is also already large. ([file/line](https://github.com/music-assistant/frontend/pull/2710/files))

  ```
  The copy box is duplicated in the FORM and EXTERNAL branches. Could you extract it into a small `CopyTextRow.vue` (props: text; emits copy) so both steps share it? Also consider moving the 'copy' handler logic with it.
  ```
- **nit** `tests/components/SetupFlowDialog.test.ts`:19: vi.hoisted block was fully re-indented by prettier, inflating the diff (108/34); harmless but noisy. ([file/line](https://github.com/music-assistant/frontend/pull/2710/files))

  ```
  Non-blocking: the hoisted mock block was re-indented, which makes the test diff noisy; fine if prettier requires it.
  ```

**Suggested fix**

```diff
--- a/src/plugins/api/interfaces.ts
+++ b/src/plugins/api/interfaces.ts
@@ -812,7 +812,7 @@ export interface SetupFlowStep {
   // url [EXTERNAL]: url the user must open (e.g. an OAuth authorize url)
   url?: string | null;
-  // copy_text [EXTERNAL]: optional value the user can copy to the clipboard
+  // copy_text [EXTERNAL, FORM]: optional value the user can copy to the clipboard
   copy_text?: string | null;
```

**Claude Code prompt**

```
Repo music-assistant/frontend, PR #2710, branch setup-text-copy (fork afeldman1/music-assistant-frontend). Rebase onto origin/main and resolve conflicts (likely in src/components/SetupFlowDialog.vue, en.json, tests/components/SetupFlowDialog.test.ts). Then in src/plugins/api/interfaces.ts change the copy_text comment tag from [EXTERNAL] to [EXTERNAL, FORM]. Optionally extract the duplicated copy_text box in SetupFlowDialog.vue into a CopyTextRow component. Test: pnpm exec vue-tsc --noEmit && pnpm lint:check && pnpm test:run.
```

</details>

<details><summary><b>frontend#2859</b> AI Radio: Add RSS feed support for sections (#6565) — almost ready, waiting for author (M)</summary>

Author: @FrankGiesecke · CI: green · Copilot: reviewed current head 1cd4fc1 (2026-10-05): changes recommended, 2 low findings, both unresolved · head `1cd4fc1c` · [PR](https://github.com/music-assistant/frontend/pull/2859)

Adds per-section RSS feed editor, <rss_feed> placeholder chip, API types and compile/decompile support (5 files, +163/-5). CI green; follows shadcn-vue, lucide, en.json-only conventions.
Missing: tests for new helper logic, before/after screenshots; branch has merge conflicts with main.
Copilot's two low findings on current head are unanswered; no author activity since 2026-10-05.
Paired with server PR #6541.

**Copilot**

- Low: no screenshot/video of the new RSS editor in PR description (SegmentRow.vue:159)
- Low: no tests for normalizeRssFeeds / RSS compileHost-decompileHost round trip (src/helpers/ai_radio.ts:114-116)
- Overview also says editor permits more feeds than backend accepts (no inline thread)

**Claude**

- **problem** `tests/helpers/ai_radio.test.ts`:336: New normalizeRssFeeds and RSS compile/decompile path has no tests; only an existing expectation was updated with rssFeeds: []. ([file/line](https://github.com/music-assistant/frontend/pull/2859/files))

  ```
  Please add tests for normalizeRssFeeds (URL trimming, dropping empty URLs, defaulting non-numeric counts to 5, clamping to 1-20) and an RSS-enabled compileHost/decompileHost round trip, per the helpers-need-tests convention.
  ```
- **problem** `PR description`:None: UI change without before/after screenshots, which the frontend repo requires; PR is also in a conflicting (dirty) state against main. ([file/line](https://github.com/music-assistant/frontend/pull/2859/files))

  ```
  Please add before and after screenshots (or a short video) of the RSS feeds editor, and rebase on main to resolve the merge conflicts.
  ```
- **nit** `src/components/ai-radio/SegmentRow.vue`:163: v-for keyed by array index; removing a middle feed row can reuse input state of the wrong row. ([file/line](https://github.com/music-assistant/frontend/pull/2859/files))

  ```
  Consider a stable key for feed rows instead of the index, or accept it given the controlled inputs.
  ```

**Suggested fix**

```diff
--- a/tests/helpers/ai_radio.test.ts
+++ b/tests/helpers/ai_radio.test.ts
@@
+describe("normalizeRssFeeds", () => {
+  it("trims urls, drops empty entries and clamps counts", () => {
+    expect(
+      normalizeRssFeeds([
+        { url: "  https://a.example/feed.xml ", max_articles: 99 },
+        { url: "   " },
+        { url: "https://b.example/rss", max_articles: 0 },
+        { url: "https://c.example/rss" },
+      ]),
+    ).toEqual([
+      { url: "https://a.example/feed.xml", max_articles: 20 },
+      { url: "https://b.example/rss", max_articles: 1 },
+      { url: "https://c.example/rss", max_articles: 5 },
+    ]);
+  });
+  it("returns [] for undefined", () => {
+    expect(normalizeRssFeeds(undefined)).toEqual([]);
+  });
+});

```

**Claude Code prompt**

```
Repo music-assistant/frontend, PR #2859, branch feature/rss-feed-ui (fork FrankGiesecke/frontend). Finding: new normalizeRssFeeds in src/helpers/ai_radio.ts and the rss_feeds compile/decompile path have no tests. Fix: in tests/helpers/ai_radio.test.ts add tests for normalizeRssFeeds (trim, drop empty url, default 5 for missing count, clamp 1-20, undefined -> []) and a compileHost/decompileHost round trip with a segment having rssFeeds that asserts section.rss_feeds is emitted and restored. Also rebase on main. Test: pnpm test:run, pnpm exec vue-tsc --noEmit, pnpm lint:check.
```

</details>

<details><summary><b>frontend#2942</b> Always show the banner for start to listen also in game — almost ready, waiting for author (M)</summary>

Author: @TimoPtr · CI: green · Copilot: reviewed current head (96d13ee), 3 findings, 1 resolved, 2 open · head `96d13ee6` · [PR](https://github.com/music-assistant/frontend/pull/2942)

Moves the single ListenIn instance below the landing and game branches in MusicQuizPlayerView so guests can start/stop listening mid-game, with a showListenIn computed excluding ended games. Code looks correct; tests updated and a game-ended test added. CI green on the head. Two open Copilot threads (stronger remount assertion, inaccurate test comment) are unanswered since Oct 9. An external user (abb848) suggested merging with their volume card PR #2943, also unanswered. Branch is behind main.

**Copilot**

- Medium: tests/views/MusicQuizPlayerView.test.ts:1157 assert mockListenInSetup called once after landing->game transition to prove no remount (open)
- Low: after screenshot/video needed in PR description (resolved; body now has one image)
- Low: tests/views/MusicQuizPlayerView.test.ts:1155-1156 comment says ListenIn hides itself when active, but ListenIn stays visible while listening so user can stop (open)

**Claude**

- **medium** `tests/views/MusicQuizPlayerView.test.ts`:1157: Persistence test does not prove ListenIn is not remounted; add toHaveBeenCalledOnce on mockListenInSetup after the landing-to-game transition. ([file/line](https://github.com/music-assistant/frontend/pull/2942/files))

  ```
  This only checks that a ListenIn node exists after joining. It would also pass if the landing instance were unmounted and a fresh one mounted, which is the state-loss this PR is meant to avoid. Please mount on the landing, then trigger the transition, and assert `mockListenInSetup` was called exactly once.
  ```
- **low** `tests/views/MusicQuizPlayerView.test.ts`:1156: Inaccurate comment: ListenIn does not hide itself when active, it stays visible so the user can stop. ([file/line](https://github.com/music-assistant/frontend/pull/2942/files))

  ```
  The comment says ListenIn hides itself when active, but it stays visible while listening so the guest can stop. Please reword to describe start/stop behaviour.
  ```
- **low** `PR description`:None: Frontend CLAUDE.md requires before and after screenshots; body shows one image, unclear if before is included. Branch is also behind main. ([file/line](https://github.com/music-assistant/frontend/pull/2942/files))

  ```
  Per the repo guidelines please include both before and after screenshots, and update the branch with main.
  ```

**Suggested fix**

```diff
--- a/tests/views/MusicQuizPlayerView.test.ts
+++ b/tests/views/MusicQuizPlayerView.test.ts
@@ -1152,9 +1152,10 @@
       expect(mockGameAdapterSetup).toHaveBeenCalledOnce();
       expect(wrapper.findComponent(MusicQuizJoinForm).exists()).toBe(false);
-      // The landing's join form is gone, but ListenIn persists into the game so
-      // the guest can still start (or, when active, it hides itself).
+      // The landing's join form is gone, but the same ListenIn instance persists
+      // into the game so the guest can still start or stop listening.
+      expect(mockListenInSetup).toHaveBeenCalledOnce();
       expect(wrapper.find('[data-testid="listen-in"]').exists()).toBe(true);

```

**Claude Code prompt**

```
Repo music-assistant/frontend, PR #2942, branch show_start_listening_in_game (TimoPtr). In tests/views/MusicQuizPlayerView.test.ts around line 1152-1157 (the test where the join form is gone but ListenIn persists), (1) add expect(mockListenInSetup).toHaveBeenCalledOnce() so the test proves ListenIn is not remounted across the landing-to-game transition (ensure the test mounts on the landing first and then transitions), and (2) fix the comment: ListenIn stays visible while listening so the guest can stop. Then run pnpm exec vue-tsc --noEmit, pnpm lint:check and pnpm test:run, and rebase on main.
```

</details>

<details><summary><b>frontend#2999</b> Show same-named artists in search results — almost ready, waiting for author (M)</summary>

Author: @NasaGeek · CI: green · Copilot: reviewed current head 8f53d99 (2026-10-15T05:28:15Z) · head `8f53d99d` · [PR](https://github.com/music-assistant/frontend/pull/2999)

Small bugfix stops name-dedupe of artists in CommandCenter and MediaSearch, with tests for both. CI green, Copilot reviewed current head with no findings. Reviewer stvncode raised that MediaSearch shows indistinguishable duplicate artists across providers; author has not responded since 2026-10-15. Branch is behind main. No convention violations (no Vuetify, no strings, tests added).

**Copilot**

- No findings: 'Approval recommended', 0 open findings.

**Claude**

- **problem** `src/components/MediaSearch.vue`:232: Exempting artists from dedupe makes the same artist from two providers appear twice in MediaSearch (party guest search, music quiz) with no way to tell rows apart, since these results carry no provider info. Raised by stvncode, still unanswered. ([file/line](https://github.com/music-assistant/frontend/pull/2999/files))

  ```
  With artists exempt from dedupe here, the same artist found on two providers now shows as two identical rows, and this view has no provider label to distinguish them (as stvncode noted). Either keep the name dedupe for artists in MediaSearch only (the CommandCenter already shows provider), or label rows with the provider. Also consider sharing NAME_DEDUPE_EXEMPT_TYPES instead of duplicating it in CommandCenter.vue and MediaSearch.vue.
  ```
- **nit** `src/components/CommandCenter.vue`:594: NAME_DEDUPE_EXEMPT_TYPES is duplicated verbatim in CommandCenter.vue and MediaSearch.vue; could live in a shared helper (src/helpers/) with a test. ([file/line](https://github.com/music-assistant/frontend/pull/2999/files))

  ```
  Nit: this constant is identical in MediaSearch.vue; consider one shared export in src/helpers/.
  ```

**Suggested fix**

```diff
--- a/src/components/MediaSearch.vue
+++ b/src/components/MediaSearch.vue
@@ -232,3 +232,3 @@
-const NAME_DEDUPE_EXEMPT_TYPES = new Set<MediaType>([
-  MediaType.PLAYLIST,
-  MediaType.ARTIST,
-]);
+const NAME_DEDUPE_EXEMPT_TYPES = new Set<MediaType>([MediaType.PLAYLIST]);
(and update the MediaSearch artist test to expect 1 row for same-named artists, with a comment on why)
```

**Claude Code prompt**

```
Repo music-assistant/frontend, PR #2999, branch show-dupe-artists (fork NasaGeek/mass-frontend). Finding: in src/components/MediaSearch.vue, exempting artists from name dedupe shows the same artist from two providers as indistinguishable rows (no provider info in these results). Fix: restore artist dedupe in MediaSearch only (keep exemption in CommandCenter.vue), or add a provider label to rows; update tests/components/MediaSearch.test.ts accordingly. Follow CLAUDE.md (no new Vuetify, Tailwind, en.json for strings). Test: pnpm exec vue-tsc --noEmit && pnpm lint:check && pnpm test:run. Rebase on main, as the branch is behind.
```

</details>

<details><summary><b>frontend#3003</b> updated PWA and touch icons — almost ready, waiting for author (S)</summary>

Author: @elcaptain · CI: green · Copilot: reviewed current head: Copilot could not review any files (binary PNGs are excluded from review) · head `940cb427` · [PR](https://github.com/music-assistant/frontend/pull/3003)

Replaces three PNG icons (apple-touch-icon, pwa-192, pwa-512) with gradient versions matching HA companion and MA desktop app icons.
CI green (Test and Lint, Verify); Copilot reviewed the current head but could not review binary files.
No code, translation or Vuetify changes, so conventions are not at risk.
Only gap: required before/after screenshots are missing from the PR description; branch is also behind main.
No maintainer review yet.

**Copilot**

- n/a or no findings

**Claude**

- **problem** `PR description`:None: UI-visible change (PWA/touch icons) has no before/after screenshots, which frontend CLAUDE.md requires for every PR. Description also leaves template placeholders (related issue/backend PR) unfilled and says nothing about how the icons were generated. ([file/line](https://github.com/music-assistant/frontend/pull/3003/files))

  ```
  Thanks for the icon refresh! Per our contribution guidelines, PRs that change UI need before and after screenshots. Could you add before/after images of the apple-touch-icon, pwa-192x192 and pwa-512x512 (and ideally how they look installed on a home screen or in dark/light backgrounds)? Please also remove the unused placeholder lines for related issue/backend PR from the description.
  ```
- **note** `public/pwa-512x512.png`:None: Binary diffs cannot be inspected here: icon dimensions, transparency and maskable safe-zone are unverified. Branch is behind main and head branch is the fork's main. ([file/line](https://github.com/music-assistant/frontend/pull/3003/files))

  ```
  Please confirm the PNGs keep their exact dimensions (180x180, 192x192, 512x512) and that the gradient background is opaque for the apple-touch-icon (iOS renders transparency as black). Also consider rebasing onto the latest main.
  ```

**Claude Code prompt**

```
Repo music-assistant/frontend, PR #3003 (branch main on fork elcaptain/frontend-1). Finding: PR changes UI icons (public/apple-touch-icon.png, pwa-192x192.png, pwa-512x512.png) but the description has no before/after screenshots, which CLAUDE.md requires. Fix: render the old icons (from base commit f57db00) and new icons side by side, attach before/after images to the PR description, and remove unused placeholder lines. Test: run pnpm dev, check the manifest icons in browser devtools Application tab, and verify the PNG dimensions with `file public/*.png`.
```

</details>

<details><summary><b>server#5537</b> Add WLED Audio Sync plugin provider — almost ready, waiting for author (XL)</summary>

Author: @netmindz · CI: green · Copilot: reviewed current head (46ce632, 2026-10-17T16:16Z) · head `46ce632a` · [PR](https://github.com/music-assistant/server/pull/5537)

New wled_audio_sync plugin plus shared sendspin_lights base; CI green and Copilot has no open findings on current head.
OzGav's last review (2026-10-17) left three optional simplification threads in bridge.py (unresolved) and asked for the PR description to be updated (stale path, unreleased-API line); author has not responded yet.
OzGav's earlier CHANGES_REQUESTED (09-27) is still the formal state; mergeable_state is blocked.
No stored-data migration needed (new provider); no usage-policy issues (only sends analysis features over UDP multicast, no audio).
Tests present for packet, bridge, provider, setup flow, base.

**Copilot**

- No open issues; one 'previously missed' medium: base.py _render_tick catches broad Exception (intended per maintainer request).
- Earlier criticals (zone port race, packet layout, silence on stop, Sendspin reload) are resolved; author rebutted the 44-byte layout and Sendspin reload points, threads resolved.

**Claude**

- **minor** `music_assistant/providers/wled_audio_sync/bridge.py`:206: _ensure_client_unclaimed raises SetupFailedError without the port_in_use translation key (user sees 'Setup failed') and can block a zone from recovering a stale client after a bad unload; duplicate ports are already rejected in handle_async_init. Maintainer suggests removing it. ([file/line](https://github.com/music-assistant/server/pull/5537/files))

  ```
  The sibling check in handle_async_init already prevents two instances sharing a port, and this extra guard can stop a zone reclaiming its own stale Sendspin client after an unclean unload. Please remove _ensure_client_unclaimed (and its test), or if you keep it, raise with translation_key='port_in_use' so users see the actual reason.
  ```
- **nit** `music_assistant/providers/wled_audio_sync/bridge.py`:100: Broad except Exception in start() is unnecessary because the transport is opened first and only register_client could fail; maintainer says optional. ([file/line](https://github.com/music-assistant/server/pull/5537/files))

  ```
  Since the transport is opened first, this try/except Exception can be dropped, which also avoids the broad except.
  ```
- **nit** `music_assistant/providers/wled_audio_sync/bridge.py`:113: try/finally around _send_silence in stop() is unneeded since transport.sendto reports errors via error_received. ([file/line](https://github.com/music-assistant/server/pull/5537/files))

  ```
  sendto does not raise for socket errors, so stop() can be three plain lines.
  ```
- **minor** `PR description`:0: Description still references music_assistant/providers/wled/ and says the Sendspin visualizer API is unreleased; maintainer asked for both to be fixed (2026-10-17). ([file/line](https://github.com/music-assistant/server/pull/5537))

  ```
  Please update the PR description: the path is now providers/wled_audio_sync/ and the line about the visualizer API being unreleased can go, as Hue already uses it on dev.
  ```
- **nit** `music_assistant/providers/sendspin_lights/base.py`:174: Copilot flags except Exception in _render_tick; this was explicitly requested by the maintainer (Hue-style resilient tick), so I consider it resolved by design. Suggest replying to Copilot's thread. ([file/line](https://github.com/music-assistant/server/pull/5537/files))

  ```
  Intentional: matches Hue's tick so one failed render does not stop the loop (requested in review).
  ```

**Suggested fix**

```diff
--- a/music_assistant/providers/wled_audio_sync/bridge.py
+++ b/music_assistant/providers/wled_audio_sync/bridge.py
@@ async def start(self) -> None:
-        try:
-            self._ensure_client_unclaimed()
-            self.register_client()
-        except Exception:
-            try:
-                await self.unregister_client()
-            finally:
-                self._transport.close()
-            raise
+        self.register_client()
@@ async def stop(self) -> None:
-        try:
-            self._send_silence()
-        finally:
-            try:
-                await self.unregister_client()
-            finally:
-                self._transport.close()
+        self._send_silence()
+        await self.unregister_client()
+        self._transport.close()
@@
-    def _ensure_client_unclaimed(self) -> None:
-        ...(remove helper and its test test_start_refuses_a_port_whose_client_is_already_registered)

```

**Claude Code prompt**

```
Repo: music-assistant/server, PR #5537, branch feature/wled-audio-sync (fork netmindz/music-assistant-server), base dev.
Task: address OzGav's three open non-blocking threads in music_assistant/providers/wled_audio_sync/bridge.py (_ensure_client_unclaimed ~L206, try/except in start ~L100, try/finally in stop/_send_silence ~L113) by simplifying: remove _ensure_client_unclaimed (sibling port check in provider.handle_async_init already covers duplicates), open the UDP transport first then call register_client() with no try/except, and make stop() three plain lines. Remove or trim tests in tests/providers/wled_audio_sync/test_bridge.py that cover the removed paths. Also update the PR description: path is now providers/wled_audio_sync/ and delete the line saying the Sendspin visualizer API is unreleased. Keep the single "New provider" box ticked.
Test: pytest tests/providers/wled_audio_sync tests/providers/sendspin_lights -q; pre-commit run --all-files.
```

</details>

<details><summary><b>aioslimproto#558</b> Add LMS logic for player synchronisation — not ready yet, waiting for author (L)</summary>

Author: @Carunga · CI: pending · Copilot: n/a (aioslimproto; Copilot did review current head anyway, see findings) · head `262a373e` · [PR](https://github.com/music-assistant/aioslimproto/pull/558)

Large (+746/-2) AI-assisted port of LMS sync (clock epoch, play points, SyncGroup start/resume/check) by an external contributor. Marvin's earlier blocker (resume) was addressed. No CI check runs reported. Copilot reviewed the current head: 4 open findings, incl. a high-severity 32-bit overflow in start_at. Resume untested; 10ms vs 30ms classification unresolved. Author needs to respond; then maintainer decision on scope/API.

**Copilot**

- High: client.py ~L408 start_at/unpause_at packs absolute interval into unsigned 32-bit; near 1kHz jiffies wrap (~49.7d) struct.pack raises and group never starts. Wrap future timestamps mod 2**32.
- Medium: client.py ~L366 song_elapsed_seconds lacks LMS stopped-state guard; returns stale position after STOPPED.
- Medium: models.py ~L94 squeezeplay/controller (squeezelite) map to SqueezePlay in LMS which inherits 10ms, not 30ms; classification/tests questionable (Marvin earlier asked for 30ms for software based on measured jitter - conflicting guidance, needs maintainer decision).
- Low: no tests for SyncGroup.resume (play-point delay, single-player unpause, next_check holdoff).

**Claude**

- **high** `aioslimproto/client.py`:408: start_at can produce interval >= 2**32 and crash struct.pack in _send_strm (confirms Copilot). ([file/line](https://github.com/music-assistant/aioslimproto/pull/558/files))

  ```
  start_at computes an absolute jiffies interval that is packed as unsigned 32-bit. When the player's jiffies clock is near its wrap this exceeds 2**32 and struct.pack raises, so the group never starts. Please wrap with `% 2**32` for future timestamps and keep the 0 fallback for past ones, and add a test.
  ```
- **medium** `tests/sync_test.py`:None: SyncGroup.resume has no tests; start_at fallback path (epoch None) and song_elapsed_seconds also untested. ([file/line](https://github.com/music-assistant/aioslimproto/pull/558/files))

  ```
  Please add tests for SyncGroup.resume (per-player delay from play_point[2]-paused_at, single-player plain unpause, next_check holdoff) plus start_at without epoch and song_elapsed_seconds.
  ```
- **medium** `aioslimproto/client.py`:366: song_elapsed_seconds returns stale position when stopped; resume() uses play_point not this property, so currently unused in package (dead public API). ([file/line](https://github.com/music-assistant/aioslimproto/pull/558/files))

  ```
  Add a STOPPED guard returning 0.0 as LMS does, or remove the property if nothing consumes it yet.
  ```
- **low** `aioslimproto/models.py`:94: 30ms vs 10ms for squeezelite is an open design question between maintainer data (jitter) and LMS parity; needs decision. Also overlap with #573 (device-name changes) may conflict. ([file/line](https://github.com/music-assistant/aioslimproto/pull/558/files))

  ```
  Please document the rationale for 30ms on squeezeplay (Marvin measured 10-40ms hunting) and reply to the Copilot thread so it can be resolved; check merge conflicts with #573.
  ```

</details>

<details><summary><b>frontend#2539</b> Add custom genre image upload and rendering — not ready yet, waiting for author (L)</summary>

Author: @jozefKruszynski · CI: green · Copilot: reviewed current head (2bd87383), 0 open findings, one remaining summary caveat · head `2bd87383` · [PR](https://github.com/music-assistant/frontend/pull/2539)

Adds a genre custom image dialog (upload/remove) with menu entry and cover-art rendering on genre tiles. CI green; Copilot reviewed the current head with no open findings. Code follows conventions (shadcn, en.json only, tests added, no schema gate). Blocked on server PR #5753, which is draft and conflicting; branch is behind main. Minor: removal lacks explicit toast.error; 2 MiB limit vs WebRTC deferred to a follow-up.

**Copilot**

- Resolved: schema_version gates removed (lockstep rule).
- Resolved: localized fallback for upload errors without details.
- Resolved: tests added for custom image helper, artwork selection, and dialog flows.
- Dismissed by author with reply (server replaces thumb of same type so genre never has both builtin and custom thumb): custom artwork should be resolved via getCustomImage first in editorialArtwork.ts:55 and GenreImageDialog.vue:103; Copilot marked resolved.
- Open note on current head: advertised 2 MiB limit is incompatible with remote WebRTC payload limits; author says chunking follows in a separate PR pair.

**Claude**

- **problem** `src/components/genre/GenreImageDialog.vue`:removeImage (approx. 150-160): removeImage has no catch. Failure relies on the global API error handler, since removeGenreImage does not suppress it. Repo convention wants an explicit toast.error on user-triggered API calls; also uploads show errors inline only, with no toast.error. ([file/line](https://github.com/music-assistant/frontend/pull/2539/files))

  ```
  removeImage() has no catch, so a failed removal only surfaces if the global error handler fires. Per the frontend guidelines, please add an explicit catch with toast.error(t("custom_image_remove_failed")) (new key in en.json), and consider also toasting on upload failure in addition to the inline alert.
  ```
- **nit** `src/helpers/customImage.ts`:6: Re-exports readFileAsBase64 from the DSP-specific helpers/dspIR, coupling the genre feature to an unrelated module. ([file/line](https://github.com/music-assistant/frontend/pull/2539/files))

  ```
  Re-exporting readFileAsBase64 from @/helpers/dspIR couples this helper to DSP code. Consider moving it into a neutral helper (e.g. helpers/file.ts) with its own test.
  ```
- **nit** `src/components/discover/EditorialMediaCard.vue, editorialArtwork.ts`:194-200 / 51-55: Custom-image detection is duplicated, with a repeated ('metadata' in item) guard; could be one helper (isCustomGenreArt). ([file/line](https://github.com/music-assistant/frontend/pull/2539/files))

  ```
  The same custom-image check is duplicated in editorialArtwork.ts and EditorialMediaCard.vue. A shared helper would keep the banner/cover-art decision in one place.
  ```
- **info** `PR`:None: Branch is behind main; depends on server PR #5753, which is still a draft with merge conflicts (dirty). Label 'Waiting on backend'. ([file/line](https://github.com/music-assistant/frontend/pull/2539/files))

  ```
  This depends on music-assistant/server#5753 (still draft, conflicting). Please rebase on main once the backend is ready so both can ship together.
  ```

</details>

<details><summary><b>frontend#2617</b> MilkDrop visualizer on cast dashboards — not ready yet, waiting for author (XL)</summary>

Author: @jozefKruszynski · CI: green · Copilot: reviewed current head (843c0a3), changes recommended · head `843c0a30` · [PR](https://github.com/music-assistant/frontend/pull/2617)

Large feature PR (XL, 39 files) adding MilkDrop to cast dashboards with adaptive quality, frame pacing and palette recolor; CI is green.
Copilot reviewed the current head and has 3 open threads plus 4 'previously missed' items; author already fixed earlier schema-gate and viewer_key feedback.
Still missing: required before/after screenshots, a recoverable refresh-rate latch, and test isolation fixes.
Depends on server#5928, which is draft and has merge conflicts; the PR is also behind main and labelled Waiting on backend.
Uses shadcn components, en.json only, no new Vuetify; conventions look fine apart from the console.error.

**Copilot**

- Refresh-rate latch can lock 120Hz panel to 30Hz (framePacing.ts:93, unresolved)
- Test globals/prototype overrides restored only in afterAll (VisualizerCanvasConstrained.test.ts, unresolved)
- No screenshot/video for UI changes (VisualizerConfig.vue, unresolved)
- Previously missed: stale overlapping preference fetches; slider aria-label not on thumb (2 places); tests leak mounted components

**Claude**

- **problem** `PR description`:None: UI-changing PR has no before/after screenshots or video (required by frontend CLAUDE.md; Copilot flagged it too). ([file/line](https://github.com/music-assistant/frontend/pull/2617/files))

  ```
  Per the frontend contribution rules, UI PRs need before and after screenshots (or a short video). Please add captures of the cast dashboard with the visualizer and of the new palette settings in Settings > Visualizer / player menu.
  ```
- **problem** `src/helpers/visualizer/framePacing.ts`:93: Refresh-rate latch only keeps the minimum and never resets, so a GPU-throttled first window (about 33ms gaps) can lock a 120Hz panel to 30Hz. Open Copilot thread, still unresolved. ([file/line](https://github.com/music-assistant/frontend/pull/2617/files))

  ```
  If the first 120 rAF gaps are about 33ms because the initial preset is heavy, every gap fits the 30Hz candidate and the latch can never recover to 120Hz. Please make the latch recoverable (re-evaluate on a rolling window, or take the fastest consistent gap) and add a test for a throttled first window.
  ```
- **problem** `tests/components/VisualizerCanvasConstrained.test.ts`:180: Prototype and global overrides (canvas size, ResizeObserver) restored only in afterAll, and mounted components are never unmounted, leaking rAF loops. Open Copilot thread. ([file/line](https://github.com/music-assistant/frontend/pull/2617/files))

  ```
  Please stub in beforeEach and restore in afterEach (vi.unstubAllGlobals plus restoring the HTMLCanvasElement descriptors), and unmount every wrapper from mountCanvas().
  ```
- **minor** `src/composables/visualizer/useVisualizer.ts`:112: Overlapping viewer-preference fetches (AUTHENTICATED and INITIALIZED watcher, plus sessions-updated event) can apply a stale response last. ([file/line](https://github.com/music-assistant/frontend/pull/2617/files))

  ```
  Track a request counter and ignore responses that are not the latest, or coalesce in-flight fetches.
  ```
- **minor** `src/views/settings/VisualizerConfig.vue`:171: Slider aria-label goes to SliderRoot, not the focusable thumb; same in src/layouts/default/PlayerOSD/VisualizerMenuControl.vue:50. ([file/line](https://github.com/music-assistant/frontend/pull/2617/files))

  ```
  Use the Slider wrapper's thumb-label prop instead of aria-label so screen readers announce the control.
  ```
- **minor** `src/composables/visualizer/useVisualizerCanvasEngine.ts`:None: console.error on engine init failure; frontend convention is never console.error in place of user feedback (not a user-triggered API call, so low severity). ([file/line](https://github.com/music-assistant/frontend/pull/2617/files))

  ```
  Consider console.warn plus reporting the failure via reportVisualizerCapability, or a toast if the failure is user-visible.
  ```
- **note** `PR`:None: 3847 changed lines, 39 files, 25 commits: far beyond the small single-purpose PR guideline; branch is behind main; depends on server#5928 which is a draft with merge conflicts (label Waiting on backend). ([file/line](https://github.com/music-assistant/frontend/pull/2617/files))

  ```
  Consider splitting (adaptive quality and frame pacing, palette recolor, dashboard reporting). Please also rebase on main.
  ```

</details>

<details><summary><b>frontend#2688</b> Improve player card hierarchy and playback status — not ready yet, waiting for author (M)</summary>

Author: @trisweb · CI: green · Copilot: reviewed current head (a1dde52) on 2026-10-05: changes recommended, 1 medium finding · head `a1dde528` · [PR](https://github.com/music-assistant/frontend/pull/2688)

Redesigns player cards and the Players panel (consistent title position, playing indicator, Selected badge, minimal idle card, stable alphabetical order). Tests were added and CI was green on the current head, but that run dates from 2026-09-03.
Maintainer (marcelveldt) rejected the alphabetical-only ordering and asked for selected/playing-first with toggles and no live jump. The author agreed to revert but has pushed nothing since; Copilot flags the same issue on the current head.
The icon-consistency request is unanswered, the branch has merge conflicts, and the PR lacks before screenshots. The author must act.

**Copilot**

- Medium: src/composables/useOrderedPlayers.ts:21-25 makes every consumer unconditionally alphabetical and removes selected/playing priority preferences, contradicting maintainer direction (keep priority options, only stop live jumping while the panel is open). Suggests keeping priority-aware ordering and snapshotting order on open.

**Claude**

- **high** `src/composables/useOrderedPlayers.ts`:21: Global ordering becomes alphabetical only and the 'selected first' / 'active first' preferences are removed, against explicit maintainer request (marcelveldt, 2026-09-03) and the author's own agreement to revert. Discover shelf still re-prioritises the selected player, so the two views now disagree. ([file/line](https://github.com/music-assistant/frontend/pull/2688/files))

  ```
  This still removes the priority ordering and the two display options, which @marcelveldt asked to keep (selected/active first, then playing, then alphabetical, with toggles). Please restore the priority-aware sort and instead snapshot the order when the panel opens so the list does not jump while you select a player. Also keep the Discover shelf consistent with whatever ordering the panel uses.
  ```
- **medium** `src/components/PlayerCard.vue`:96: Idle stacked cards now drop the speaker icon entirely; maintainer asked for player icon + name at a consistent position regardless of state and to favour the icon over artwork. This comment is unanswered. ([file/line](https://github.com/music-assistant/frontend/pull/2688/files))

  ```
  @marcelveldt asked for the player icon and name to stay in the same place regardless of status (icons identify players). Idle cards now hide the icon, which goes the other way. Please address that comment or explain the decision.
  ```
- **medium** `(branch)`:None: mergeable_state is dirty: branch has conflicts with main. Last commit and activity from author were 2026-09-03; CI results are from that date. ([file/line](https://github.com/music-assistant/frontend/pull/2688/files))

  ```
  This branch has conflicts with main. Please rebase and re-run CI.
  ```
- **low** `src/layouts/default/Footer.vue`:118: Unrelated footer box-shadow with hardcoded black in scoped CSS; not theme aware and not mentioned in the PR description. ([file/line](https://github.com/music-assistant/frontend/pull/2688/files))

  ```
  This footer shadow is unrelated to the player card changes and uses a hardcoded black that will not follow the theme. Please drop it or move it to a separate PR (or use a Tailwind shadow utility).
  ```
- **low** `src/components/PlayerCardTitle.vue`:12: Playing indicator and Selected badge markup is duplicated in both branches of the template; also en.json keys player_select.show_selected_player_first/show_active_players_first and player_tip.selected_player may now be unused. ([file/line](https://github.com/music-assistant/frontend/pull/2688/files))

  ```
  The indicator and badge are duplicated in both branches; consider a small sub-component. Also please check for now-unused translation keys in en.json.
  ```
- **low** `src/components/HomeWidgetRows.vue`:33: Static inline style="--ed-card-pad: 0px" against the guideline to avoid style attributes except for dynamic values. PR also has only after screenshots; frontend rules require before and after. ([file/line](https://github.com/music-assistant/frontend/pull/2688/files))

  ```
  Please avoid the static inline style (use a Tailwind arbitrary property such as [--ed-card-pad:0px]) and add before screenshots next to the after ones.
  ```

</details>

<details><summary><b>frontend#2691</b> Enhance sidebar navigation, account menus, and customisation — not ready yet, waiting for author (XL)</summary>

Author: @phiychai · CI: green · Copilot: reviewed current head 542f7f1; 14 findings (13 medium, 1 low), all 15 threads unresolved, no author reply · head `542f7f1b` · [PR](https://github.com/music-assistant/frontend/pull/2691)

Large enhancement PR (74 files) reworking sidebar, account switching, shortcuts, scrobbling indicator and PWA update. CI green on head but branch is conflicting with main.
Copilot reviewed the current head with 15 unresolved threads (account switching token revocation, scrobbling permission/loaded checks, mobile safe-area class, search hotkey regressions); author has not responded since Oct 5.
Also hand-edited en_GB.json and the PR is not small/single-purpose; before screenshots missing.
Author must address feedback and rebase.

**Copilot**

- ItemsListing.vue:1754 Ctrl/Cmd+A no longer calls preventDefault (medium)
- ItemsListing.vue:1772 search hotkey restricted to ASCII letters/digits (medium)
- AppSidebar.vue:203 Explore section missing persisted labelHidden (medium)
- NavHeaderMenu.vue:184 release notes link does not close mobile sidebar (medium)
- NavShortcuts.vue:211 navEl anchor commented out, scrollbar gutter composable dead (medium)
- NavUser.vue:103 clearing avatar URL reports success but is not sent (medium)
- NavUser.vue:109 duplicate error toast, needs suppressGlobalError (medium)
- getMenuItems.ts:330 unserialized preference writes can persist stale state (medium)
- Sidebar.vue:52 side-specific mobile sheet class removed, safe-area rules dead (medium)
- useAccountSwitcher.ts:67 Add account calls logout() which revokes the saved token (medium)
- useScrobblingStatus.ts:39 hint matching over config keys/labels gives false positives (medium)
- useScrobblingStatus.ts:89 missing lifecycle status treated as loaded (medium)
- useScrobblingStatus.ts:117 provider refresh needs config.providers.read, guests get error toast (medium)
- auth.ts:248 saved tokens not deduplicated per username (medium)
- en_GB.json:614 generated locale edited by hand (low)

**Claude**

- **problem** `src/translations/en_GB.json`:614: Hand-edited generated locale (55 added lines) ([file/line](https://github.com/music-assistant/frontend/pull/2691/files))

  ```
  Please revert all changes to `src/translations/en_GB.json`. Only `en.json` is edited in feature PRs; other locales are synced from Lokalise.
  ```
- **problem** `src/components/navigation/useAccountSwitcher / src/composables/useAccountSwitcher.ts`:67: Add account logs out server-side, revoking the token saved for switching (agrees with Copilot) ([file/line](https://github.com/music-assistant/frontend/pull/2691/files))

  ```
  `logout()` revokes the token that `rememberAccount` just saved, so the previous account cannot be switched back to. Clear only local auth state when entering the login flow.
  ```
- **problem** `src/composables/useScrobblingStatus.ts`:117: Privileged config.providers.read call for every user incl. guests triggers global error toast; plus loose loaded/hint matching ([file/line](https://github.com/music-assistant/frontend/pull/2691/files))

  ```
  Gate the refresh with `authManager.hasScope(Scope.CONFIG_PROVIDERS_READ)`, require status === LOADED explicitly, and limit hint matching to provider identity.
  ```
- **problem** `src/components/ui/sidebar/Sidebar.vue`:52: Dynamic side class removed but safe-area CSS still targets .sidebar-mobile-sheet--left/right ([file/line](https://github.com/music-assistant/frontend/pull/2691/files))

  ```
  Restore the side-specific class so mobile safe-area insets apply.
  ```
- **problem** `src/components/navigation/NavUser.vue`:109: Error path shows two toasts; clearing avatar is a silent no-op ([file/line](https://github.com/music-assistant/frontend/pull/2691/files))

  ```
  Pass suppressGlobalError: true to updateUser, and block empty save or add an explicit clear representation.
  ```
- **problem** `src/components/ItemsListing.vue`:1772: Regression in search hotkey behaviour (no preventDefault on Ctrl+A, ASCII-only activation) ([file/line](https://github.com/music-assistant/frontend/pull/2691/files))

  ```
  Restore preventDefault for Ctrl/Cmd+A and accept any single printable character for opening search.
  ```
- **minor** `PR`:None: PR is far too large and multi-purpose (74 files, ~4.9k lines: sidebar, account switching, shortcuts, PWA update, help links, new dependency @tanstack hotkeys) vs 'small and single-purpose' rule; NavHeaderMenu 350, NavUser 328, NavShortcuts 319 lines near the 300-400 limit ([file/line](https://github.com/music-assistant/frontend/pull/2691/files))

  ```
  Please consider splitting into focused PRs (sidebar layout, account switcher, keyboard shortcuts/hotkeys dependency, PWA update, help menu).
  ```
- **minor** `PR`:None: Branch has merge conflicts with main (mergeable_state dirty); only after screenshots, CLAUDE.md requires before and after ([file/line](https://github.com/music-assistant/frontend/pull/2691/files))

  ```
  Please rebase onto main and add before screenshots/video.
  ```

</details>

<details><summary><b>frontend#2926</b> Merge thumbs view compact into thumbs view — not ready yet, waiting for author (M)</summary>

Author: @pierosavi · CI: green · Copilot: waiting for Copilot · head `790ccaaa` · [PR](https://github.com/music-assistant/frontend/pull/2926)

Merges compact thumbs into thumbs view, removes PanelviewItemCompact, migrates saved panel_compact prefs, and hides actions on narrow cards via container query. CI green, but branch has merge conflicts. Two open review threads (desktop view-mode menu multi-select bug, hidden three-dot menu hurts keyboard access) are unresolved. Maintainers (remon1496, marcelveldt) question dropping the clean large-artwork option and suggest a poll or an actions toggle. No Copilot review covers the current head (quota error). Ball is with the author.

**Copilot**

- Reviews on earlier commits flagged legacy panel_compact preference migration in ItemsListing.vue and GenreDetails.vue (both resolved by the author, threads resolved).
- Review on a367fe1 flagged (medium) ItemsListing.vue:1562 close_on_click:false makes the desktop view-mode submenu multi-select with stale slider visibility (still open).
- Both Copilot reviews on current head 790ccaa say it could not review (quota limit), so there is no review of the current head.

**Claude**

- **problem** `src/components/ItemsListing.vue`:1562: close_on_click:false on view-mode submenu reportedly toggles selected on a stale snapshot in the desktop ItemContextMenu (two checkmarks, slider stays hidden after list->thumbs). Raised by stvncode and Copilot, author could not reproduce; not resolved. I did not verify ItemContextMenu behaviour myself. ([file/line](https://github.com/music-assistant/frontend/pull/2926/files))

  ```
  @pierosavi `close_on_click: false` is treated as multi-select by `ItemContextMenu` on desktop (it toggles `selected` on a snapshot rather than clearing siblings), so List and Thumbs can both show a check and the grid-size slider keeps its original `hide` state. The video likely uses the mobile/toolbar path. Please test via the desktop context menu, then either drop `close_on_click: false` (close on select) or make the menu single-select and reactive.
  ```
- **problem** `src/components/PanelviewItem.vue`:17: @max-[150px]:hidden hides the favourite and three-dot menu button on narrow cards, so keyboard, touch and screen reader users lose item actions at small sizes (open thread by stvncode, unanswered). ([file/line](https://github.com/music-assistant/frontend/pull/2926/files))

  ```
  The container query hides the whole actions row (including the three-dot MAButton) below 150px, which removes the only keyboard-reachable item menu. Please confirm that is intended, and if so make sure the same actions remain reachable (context menu on long press or right click, keyboard shortcut) and answer stvncode's thread.
  ```
- **design** `src/components/PanelviewItem.vue`:None: Product concern from remon1496 and marcelveldt: users who liked compact thumbs at large sizes (artwork only, no actions) lose that option. Marcel suggests a Discord poll or an extra toggle to show or hide actions. Needs a decision before merge. ([file/line](https://github.com/music-assistant/frontend/pull/2926/files))

  ```
  Per the discussion, large grids now always show heart and menu. Consider a separate 'show actions' toggle next to the size slider (or keep compact as an option) instead of tying actions to width only.
  ```
- **minor** `tests/components/ItemsListing.test.ts`:781: Legacy panel_compact migration is tested for ItemsListing but not for the GenreDetails genre_detail_view migration; also tooltip.view_mode_current/view.panel_compact leftovers: view.panel_compact removed but tooltip.view_mode_current appears now unused in en.json. ([file/line](https://github.com/music-assistant/frontend/pull/2926/files))

  ```
  Please add a test for the GenreDetails legacy 'panel_compact' -> 'panel' migration and remove the now unused tooltip.view_mode_current key if nothing else uses it.
  ```
- **blocker** `(branch)`:None: mergeable_state is dirty: the branch conflicts with main and needs a rebase. ([file/line](https://github.com/music-assistant/frontend/pull/2926/files))

  ```
  This branch has conflicts with main, please rebase.
  ```

</details>

<details><summary><b>server#6944</b> Add optional native volume pin when UI volume is external — not ready yet, waiting for author (L)</summary>

Author: @thelad-dev · CI: green · Copilot: reviewed current head 306c090 (2026-10-16T06:20Z): 0 open threads but verdict 'Needs a closer look' · head `306c090a` · [PR](https://github.com/music-assistant/server/pull/6944)

New opt-in 'Native player volume' setting (0-100) applied via player.volume_set under the VOLUME lock on register, re-register and config change. CI is green and tests are thorough (402 lines). Author fixed all earlier Copilot threads. Remaining gap: no re-apply on availability-only reconnects or when saved while offline (Copilot flagged CRITICAL on current head, unanswered), and Universal Player case unsupported. No migration needed (unset by default). Docs PR not linked. Next move is the author's.

**Copilot**

- [CRITICAL, controller.py:1796] Pin is only re-applied in register()/register_or_update(); availability-only reconnects (Chromecast via update_state, Sonos via _connect) and saving a pin while offline never apply it. Suggests scheduling on unavailable->available transition, coordinated with registration, plus regression tests. Not addressed by author yet.
- Earlier findings (visibility, config rollback order, error normalization, lock recheck, stale comment) all resolved by author.
- Earlier (stale commit) note: Universal Player with external volume control cannot configure the pin (no native VOLUME_SET, protocol children get no control entries); not repeated on latest review.

**Claude**

- **problem** `music_assistant/controllers/players/controller.py`:1796: Saved pin is not re-applied on availability-only reconnects or when saved while player offline (_apply_native_volume_pin returns early when not player.available and nothing retries). Feature fails its stated 'on connect/reconnect' promise for Chromecast/Sonos/MPD-style providers. ([file/line](https://github.com/music-assistant/server/pull/6944/files))

  ```
  Thanks for the work here! The pin is only applied from register()/register_or_update(), and _apply_native_volume_pin returns early when the player is unavailable. Players that recover via an availability update (e.g. Chromecast, Sonos) never get the pin re-applied, and a pin saved while offline is lost. Could you also trigger the helper on the unavailable->available transition (avoiding a duplicate write when registration just did it) and add a test for reconnect without re-registration?
  ```
- **minor** `music_assistant/controllers/config/players.py`:941: Entry is hidden for players without native VOLUME_SET, so Universal Players (protocol-backed) cannot use the pin even though the PR motivation (AVR/protocol softvol) applies; should be documented as a limitation or handled. ([file/line](https://github.com/music-assistant/server/pull/6944/files))

  ```
  For Universal/protocol-backed players there is no native VOLUME_SET, so the pin entry is hidden and the helper skips the parent. Is that intended? If so please note it in the PR description; otherwise apply it to the backing output.
  ```
- **nit** `music_assistant/constants.py`:464: Comments are long/multi-line explanations for simple code and PR checklist leaves docs-repo PR unchecked; CLAUDE.md prefers sparse comments. No data migration needed (new optional key, default None). ([file/line](https://github.com/music-assistant/server/pull/6944/files))

  ```
  Nit: consider trimming these comment blocks, and add a docs PR (or tick N/A) since this adds a user-facing setting.
  ```

</details>

<details><summary><b>server#7009</b> Add BookOrbit audiobook music provider — not ready yet, waiting for author (XL)</summary>

Author: @justinwoodland · CI: green · Copilot: reviewed current head (3240bed, 2026-10-18T06:21Z): no open issues; notes cross-provider sync/collection-ordering changes need maintainer validation · head `3240bed0` · [PR](https://github.com/music-assistant/server/pull/7009)

New BookOrbit audiobook provider (XL, ~6.6k lines, 38 files). CI green and Copilot has no open issues on the current head.
Maintainer OzGav requested changes on 2026-10-18 (11 unresolved threads); author has not responded since.
Main blockers: provider PR modifies core sync/metadata merge, mapping `details` comparison, collection sort SQL; non-en translation files edited.
Also: zero-padded series numbers stored in DB, one bad book aborts whole catalog refresh.
Next move is the author's.

**Copilot**

- Latest review on head: no open issues.
- Across ~12 earlier rounds it raised many criticals (stream grant lifetime, sync deletion protection, series ordering, pagination truncation, 429/5xx login); all marked resolved by the author.
- Final note: playback integration and shared sync/collection-ordering changes warrant final maintainer validation.

**Claude**

- **problem** `music_assistant/models/music_provider.py, music_assistant/helpers/library_sync.py, music_assistant/controllers/music/helpers.py, tests/controllers/music/test_artists.py`:2000: Provider PR changes core sync metadata merge semantics (REPLACE_EMPTY_METADATA, _library_sync_overwrite, _update_synced_library_item, metadata_for_update) for all providers. Maintainer OzGav asked for removal (unresolved). ([file/line](https://github.com/music-assistant/server/pull/7009/files))

  ```
  Per OzGav: please drop library_sync.py, the metadata_for_update change, _library_sync_overwrite, _update_synced_library_item and the switch away from update_item_in_library. BookOrbit should use the standard merge behaviour; open a separate issue if core should support sole-provider clearing.
  ```
- **problem** `music_assistant/models/music_provider.py, music_assistant/controllers/music/media/base.py`:2095: Core comparison and SQL of mapping `details` changes behaviour for every provider (re-saves items on first sync after upgrade). Move into provider override of _library_item_needs_update; drop tests/controllers/music/test_sync_details_mapping_details.py. ([file/line](https://github.com/music-assistant/server/pull/7009/files))

  ```
  Please revert the `details` comparison in _check_provider_mappings and the `pm.details` addition in get_library_item_sync_details (base.py:966, 2980). Do the change detection inside BookOrbit's _library_item_needs_update override and delete test_sync_details_mapping_details.py.
  ```
- **problem** `music_assistant/controllers/music/media/base.py`:3188: Rewrites collection ORDER BY for all providers' series; not acceptable in a provider PR. Also remove related tests in test_library_listing_queries.py. ([file/line](https://github.com/music-assistant/server/pull/7009/files))

  ```
  Please revert the collection sort changes in base.py. Once BookOrbit stores plain series numbers the existing sorting works; remove the related tests.
  ```
- **problem** `music_assistant/providers/bookorbit/helpers.py`:173: Series numbers stored zero-padded (e.g. 00000000000000000001) and shown to users in apps/HA. Store plain '1'/'1.10' and keep padded key only for in-memory sorting (like series_index_sort_key). ([file/line](https://github.com/music-assistant/server/pull/7009/files))

  ```
  Could we save the plain number ("1", "1.10") and keep the padded version only for in-memory sorting, as series_index_sort_key does for browsing? Hard to clean up once synced.
  ```
- **problem** `music_assistant/providers/bookorbit/__init__.py`:878: One failing book detail aborts the whole catalog refresh, making the provider unusable until fixed server-side. Skip broken books (mark skipped) and abort only for login/library-list failures. ([file/line](https://github.com/music-assistant/server/pull/7009/files))

  ```
  Keep books that loaded, skip broken ones via the skipped mechanism, and only abort the refresh on bigger failures such as login or library list.
  ```
- **problem** `music_assistant/translations/*.json (de, es, fr, it, nl, pl, pt_BR, ru_RU, sv_SE, zh_CN)`:3746: Ten non-English locale files edited (trailing-newline only); generated by Lokalise. Only en.json should change. Also asked earlier by OzGav. ([file/line](https://github.com/music-assistant/server/pull/7009/files))

  ```
  Please drop the changes to the other ten translation files; only en.json needs the new strings.
  ```
- **nit** `music_assistant/providers/bookorbit/constants.py`:31: Optional: 1-minute catalog TTL reloads full catalog on browse/search; consider longer interval or background refresh. ([file/line](https://github.com/music-assistant/server/pull/7009/files))

  ```
  Optional: would a longer interval or background refresh work, to avoid reloading the whole catalog every minute on large libraries?
  ```
- **nit** `PR scope`:None: 6.6k-line PR with 49 commits and core changes mixed in; once core changes are removed the PR should be provider-only and much smaller. Manifest is stage experimental, requirements empty (fine). ([file/line](https://github.com/music-assistant/server/pull/7009/files))

  ```
  Consider keeping this PR provider-only after removing the core changes.
  ```

</details>

<details><summary><b>server#7015</b> Fix Sendspin display Play routing to static groups — not ready yet, waiting for author (M)</summary>

Author: @teancom · CI: green · Copilot: reviewed current head 3f25de1 (2026-10-15): approval recommended, 0 open findings · head `3f25de15` · [PR](https://github.com/music-assistant/server/pull/7015)

Sendspin display (Controller role) in a static group can't resume after the sync group dissolves; PR routes display Play to the single matching enabled static group.
CI green, Copilot reviewed the current head with no findings, tests added (182 lines).
Maintainer maximmaxim345 left 4 unresolved threads today (07:30Z): main one asks to advertise Play only when exactly one target group exists and refresh on group changes; 3 nits.
No stored-data or usage-policy concerns. No author reply yet, so it waits on the author. PR is labeled new-feature (not a bugfix), so no backport.

**Copilot**

- n/a or no findings

**Claude**

- **problem** `music_assistant/providers/sendspin/player.py`:2665: Play is advertised on every standalone display, even with no or multiple static groups, so the button only logs a warning. Advertise only when exactly one target group exists, and refresh when groups are created or edited (raised by maximmaxim345, unresolved). ([file/line](https://github.com/music-assistant/server/pull/7015/files))

  ```
  Play is advertised on every standalone display, including ones that are in no static group (or only a dynamic one), so most displays get a Play button that only logs a warning. Please advertise Play only when exactly one enabled, available static group contains the display, and refresh that when groups are created or edited.
  ```
- **nit** `music_assistant/providers/sendspin/player.py`:2678: Once Play is only advertised with a target, the no-group warning only fires on races; use debug for the 0-group case (maintainer nit, unresolved). ([file/line](https://github.com/music-assistant/server/pull/7015/files))

  ```
  Nit: once Play is only advertised when a target exists, this only triggers if groups change in between, so debug fits better for the no-group case.
  ```
- **nit** `tests/providers/sendspin/test_display_controller.py`:122: Test relies on private role._supported_commands; assert via a real command event as in test_play_acceptance_and_routing (maintainer nit, unresolved). ([file/line](https://github.com/music-assistant/server/pull/7015/files))

  ```
  Nit: rewrite like test_play_acceptance_and_routing so the test does not rely on the private _supported_commands.
  ```
- **nit** `tests/providers/sendspin/test_display_controller.py`:176: test_no_controller_role covers a case that cannot happen because aiosendspin always creates every group role; drop it (maintainer nit, unresolved). ([file/line](https://github.com/music-assistant/server/pull/7015/files))

  ```
  Nit: aiosendspin always creates every group role, so this case cannot happen and the test can be dropped.
  ```

</details>

<details><summary><b>frontend#2896</b> Show clear sign-in errors for disabled accounts and too many attempts — draft, waiting for author (M)</summary>

Author: @marcelveldt · CI: green · Copilot: reviewed current head 02049e3: no open findings; screenshots still outstanding · head `02049e3c` · [PR](https://github.com/music-assistant/frontend/pull/2896)

Draft PR by team member marcelveldt (60 additions, 2 deletions, 3 files). Translates disabled-account and rate-limit login errors. CI green; Copilot covers current head. mergeable_state is dirty (conflicts with main). Full review skipped as draft. Linked server#6654 is a merged PR, not a support issue; no support issues linked.

**Copilot**

- Earlier: add tests for error mappings (resolved)
- Screenshots of new login error states still missing

**Claude**

- No findings.

</details>

<details><summary><b>server#7040</b> Fix Spotify Connect position counting the pause after a resume — draft, waiting for author (M)</summary>

Author: @maximmaxim345 · CI: red · Copilot: review run completed on head (copilot-pull-request-reviewer success); findings not read (draft, no full review) · head `5b424ccb` · [PR](https://github.com/music-assistant/server/pull/7040)

Draft bugfix PR (base dev, branch fix/spotify-connect-resume-position, label bugfix, 2 files). Fixes Spotify Connect position including pause length after resume. Only step 5 and metadata done, no full review. CI: only 'Verify' (PR title/description check) failed, unticked checklist item 'code change is tested and works locally'; pytest, lint, CodeQL green. No linked issues in body or comments.

**Copilot**

- n/a or no findings

**Claude**

- No findings.

</details>
