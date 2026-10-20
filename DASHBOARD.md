# Music Assistant PR triage

## Run summary

**Run:** 2026-10-20T04:31:45Z (incremental: about 1 hour after the previous run)
- **Newly needs maintainer attention:** server#7082 (Tidal stream limit, ready to merge; jozefKruszynski marked it ready again, waits on MarvinSchenkel's re-review), frontend#3020 and frontend#3029 (dependabot bumps whose release notes list breaking changes), frontend#3021 (reka-ui bump, Test and Lint failing).
- **🔴 SLA breaches (>7 days):** unchanged: aioslimproto#558; frontend#2146; frontend#2539; frontend#2617; frontend#2809; frontend#2942; frontend#2943; server#6767; server#6882; server#6959. 🟡 server#3611, server#7008.
- **Auto-approved this run:** frontend#3019 (merged), and approved but not yet merged because main moved (behind main, retried next run): frontend#3022, #3023, #3024, #3025, #3026, #3027, #3028. aiosonos#189 stays in the column until 2026-10-26.
- **Review updates:** server#7009 has a new head (`f3db80fd`): still almost ready / waiting for author, now with 3 problems (the `_sync_library_audiobooks` override, the fingerprint seeding marks failed books as applied, the monochrome icon) and OzGav's changes-requested review. server#7106 went back to draft after Copilot's critical comment (its finding is real, problem level). Copilot reviews on frontend#2809, #2926 and #3017 heads all failed on quota, so those verdicts are unchanged.
- **Reporter replies:** nothing new. Open: frontend#3004 (support#6739), server#6959 (support#6731), server#6912 (support#6709), server#6506 (support#6500).
- **7-day test reminder:** none. support#6102 (server#6706) was auto-closed by the support bot today after 15 days without a reply.
- **Copilot requests:** none made this run; the requests for the current heads were already made in earlier runs.
- **Failures / caveats:** the merge requests for frontend#3022 to #3028 were rejected by the repository rules (behind main) and will be retried. Drafts are not reviewed. Release notes were read from the dependabot PR bodies.

## Matrix

| status \ verdict | ready to merge | almost ready | not ready yet | auto approved |
|---|---|---|---|---|
| **needs maintainer attention** | [frontend#3018 Lokalise translations update](https://github.com/music-assistant/frontend/pull/3018) `L` `waiting for Copilot`<br>[server#7110 Bump aiohttp from 3.14.3 to 3.14.4](https://github.com/music-assistant/server/pull/7110) `S` `waiting for Copilot`<br>[server#7111 Lokalise translations update](https://github.com/music-assistant/server/pull/7111) `L` `waiting for Copilot`<br>[frontend#3017 Show the in library icon on artist and album pages](https://github.com/music-assistant/frontend/pull/3017) `M` `waiting for Copilot`<br>[server#7015 Fix Sendspin display Play routing to static groups](https://github.com/music-assistant/server/pull/7015) `L` `waiting for Copilot`<br>[frontend#2539 Add custom genre image upload and rendering](https://github.com/music-assistant/frontend/pull/2539) `L` 🔴 12d<br>[server#6767 Reconnect Home Assistant after an unexpected listener error](https://github.com/music-assistant/server/pull/6767) `S` `backport` 🔴 11d<br>[frontend#2943 Add a volume control for Music Quiz players in Remote mode](https://github.com/music-assistant/frontend/pull/2943) `M` 🔴 10d<br>[server#6882 Let synced lyrics lead the AI Radio post onset](https://github.com/music-assistant/server/pull/6882) `M` 🔴 7d<br>[server#6959 Keep radio playing when its stream url expires](https://github.com/music-assistant/server/pull/6959) `M` 🔴 7d<br>[server#7008 Release sync group members when an idle group dissolves](https://github.com/music-assistant/server/pull/7008) `S` `backport` 🟡 5d<br>[frontend#3003 updated PWA and touch icons](https://github.com/music-assistant/frontend/pull/3003) `S`<br>[frontend#2944 Avoid background refresh to clear the name field in MusicQuiz](https://github.com/music-assistant/frontend/pull/2944) `M` `backport`<br>[aioslimproto#580 Fix the Now Playing progress bar and elapsed/remaining time on JiveLite](https://github.com/music-assistant/aioslimproto/pull/580) `M`<br>[aioslimproto#581 Let an application add its own routes to the CLI web server](https://github.com/music-assistant/aioslimproto/pull/581) `M`<br>[server#6940 Add a whole-albums Autoplay mode](https://github.com/music-assistant/server/pull/6940) `XL`<br>[frontend#3006 Keep the active sidebar colour on visited links](https://github.com/music-assistant/frontend/pull/3006) `S` `backport`<br>[frontend#3013 Hide shuffle and artist radio for authors and narrators](https://github.com/music-assistant/frontend/pull/3013) `M`<br>[frontend#3014 Party: show skip vote progress on the guest page and dashboard](https://github.com/music-assistant/frontend/pull/3014) `M`<br>[frontend#3015 Add listing counts and seeded random sorting](https://github.com/music-assistant/frontend/pull/3015) `XL`<br>[frontend#3016 Give collection pages the detail page hero](https://github.com/music-assistant/frontend/pull/3016) `M`<br>[frontend#3010 Automate frontend backports for the stable server release](https://github.com/music-assistant/frontend/pull/3010) `L`<br>[server#7101 [Backport to stable] 2.10.8](https://github.com/music-assistant/server/pull/7101) `XL` `waiting for Copilot`<br>[server#7081 Party: add configurable number of votes required to skip a song](https://github.com/music-assistant/server/pull/7081) `L`<br>[server#5700 Add statistics API for play history](https://github.com/music-assistant/server/pull/5700) `XL`<br>[server#7082 Limit Tidal to one concurrent stream per account](https://github.com/music-assistant/server/pull/7082) `M` `backport`<br>[server#6802 Allow impersonation on item reads and recommendations](https://github.com/music-assistant/server/pull/6802) `XL` `waiting for Copilot`<br>[server#6809 Allow impersonation on playlist edits, queue commands and lyrics](https://github.com/music-assistant/server/pull/6809) `L` `waiting for Copilot`<br>[server#7108 Bump CodSpeedHQ/action from 5.4.2 to 5.5.0](https://github.com/music-assistant/server/pull/7108) `S` | [aioslimproto#558 Add LMS logic for player synchronisation](https://github.com/music-assistant/aioslimproto/pull/558) `L` 🔴 19d<br>[frontend#2942 Always show the banner for start to listen also in game](https://github.com/music-assistant/frontend/pull/2942) `M` 🔴 10d<br>[frontend#2617 MilkDrop visualizer on cast dashboards](https://github.com/music-assistant/frontend/pull/2617) `XL` 🔴 10d<br>[server#7031 Add a command to move a track within a playlist](https://github.com/music-assistant/server/pull/7031) `L`<br>[client#316 Add typed listing support to the Python client](https://github.com/music-assistant/client/pull/316) `XL`<br>[aiosonos#190 Bump ruff from 0.15.17 to 0.17.1](https://github.com/music-assistant/aiosonos/pull/190) `S`<br>[frontend#3020 Bump oxlint and eslint-plugin-oxlint](https://github.com/music-assistant/frontend/pull/3020) `S` (release notes list breaking changes; needs a human)<br>[frontend#3029 Bump vue-router from 5.2.0 to 5.4.0](https://github.com/music-assistant/frontend/pull/3029) `S` (release notes list a breaking change in experimental API; needs a human) | [frontend#2146 Improve waveform seek preview with 3-level brightness](https://github.com/music-assistant/frontend/pull/2146) `S` 🔴 84d<br>[frontend#2809 Play all of an artist's albums in the order shown](https://github.com/music-assistant/frontend/pull/2809) `M` `waiting for Copilot` 🔴 21d<br>[server#3611 Add DLNA Receiver plugin provider](https://github.com/music-assistant/server/pull/3611) `XL` `waiting for Copilot` 🟡 6d<br>[aiosonos#188 Report coordinator moves, session evictions and audio clip status](https://github.com/music-assistant/aiosonos/pull/188) `XL`<br>[server#7044 Let a Sendspin web/app player be shared with other devices](https://github.com/music-assistant/server/pull/7044) `L`<br>[server#6948 Add Web Kiosk browser player provider](https://github.com/music-assistant/server/pull/6948) `XL`<br>[frontend#3021 Bump reka-ui from 2.10.5 to 2.11.0](https://github.com/music-assistant/frontend/pull/3021) `S` (Test and Lint failing) | [aiosonos#189 Bump pre-commit from 4.6.2 to 4.7.0](https://github.com/music-assistant/aiosonos/pull/189) `S` (merged by MArk-BotMA)<br>[frontend#3022 Bump vue-i18n from 11.4.12 to 11.4.14](https://github.com/music-assistant/frontend/pull/3022) `S` approved 2026-10-20, `behind main` (merges next run)<br>[frontend#3023 Bump vite from 8.3.2 to 8.3.4](https://github.com/music-assistant/frontend/pull/3023) `S` approved 2026-10-20, `behind main` (merges next run)<br>[frontend#3024 Bump vue from 3.5.43 to 3.5.44](https://github.com/music-assistant/frontend/pull/3024) `S` approved 2026-10-20, `behind main` (merges next run)<br>[frontend#3025 Bump @vitejs/plugin-vue from 6.0.9 to 6.0.10](https://github.com/music-assistant/frontend/pull/3025) `S` approved 2026-10-20, `behind main` (merges next run)<br>[frontend#3026 Bump swiper from 14.2.0 to 14.3.0](https://github.com/music-assistant/frontend/pull/3026) `S` approved 2026-10-20, `behind main` (merges next run)<br>[frontend#3027 Bump @types/node from 26.6.4 to 26.6.5](https://github.com/music-assistant/frontend/pull/3027) `S` approved 2026-10-20, `behind main` (merges next run)<br>[frontend#3028 Bump prettier from 3.9.9 to 3.9.10](https://github.com/music-assistant/frontend/pull/3028) `S` approved 2026-10-20, `behind main` (merges next run) |
| **waiting for author** | - | [server#7064 Add Subsonic API plugin provider](https://github.com/music-assistant/server/pull/7064) `XL` `waiting for Copilot`<br>[frontend#2710 Add optional copy text button in setup dialog](https://github.com/music-assistant/frontend/pull/2710) `M`<br>[frontend#2859 AI Radio: Add RSS feed support for sections (#6565)](https://github.com/music-assistant/frontend/pull/2859) `M`<br>[frontend#2999 Show same-named artists in search results](https://github.com/music-assistant/frontend/pull/2999) `M` `backport`<br>[server#5537 Add WLED Audio Sync plugin provider](https://github.com/music-assistant/server/pull/5537) `XL`<br>[server#6944 Add optional native volume pin when UI volume is external](https://github.com/music-assistant/server/pull/6944) `L`<br>[server#7009 Add BookOrbit audiobook music provider](https://github.com/music-assistant/server/pull/7009) `XL` `waiting for Copilot`<br>[server#7068 implement set_favorite for Pandora provider to supply thumbs up/down for tracks](https://github.com/music-assistant/server/pull/7068) `L` `waiting for Copilot` | [frontend#2688 Improve player card hierarchy and playback status](https://github.com/music-assistant/frontend/pull/2688) `L`<br>[frontend#2691 Enhance sidebar navigation, account menus, and customisation](https://github.com/music-assistant/frontend/pull/2691) `XL`<br>[frontend#2926 Merge thumbs view compact into thumbs view](https://github.com/music-assistant/frontend/pull/2926) `M` `waiting for Copilot` | - |

### Drafts with reporter activity (not reviewed)

- [server#7106 Keep a provider's progress sync on its own account](https://github.com/music-assistant/server/pull/7106) `draft` `backport`: fmunkes' PR; the critical gate made it a draft after Copilot's [CRITICAL] comment (a reset reported by a provider skips `invalidate_listings`, so the cached episode listing can keep stale progress). Waiting for the author, not reviewed as a draft
- [frontend#3004 Keep the scroll position when going back to an artist page](https://github.com/music-assistant/frontend/pull/3004) `draft`: reporter dentedbread replied on support#6739 asking whether the fix is global (Playlists view); PR author has not answered yet
- [server#6506 Fix a blank album cover after renaming an album folder on a filesystem share](https://github.com/music-assistant/server/pull/6506) `draft` 🔴 11d: another user (mzaufl) on support#6500 says the cause matches the stale-mapping scenario in this PR
- [server#6912 Keep album artwork on AirPlay when the next track shares the cover](https://github.com/music-assistant/server/pull/6912) `draft` 🟡 5d: reporter bdeprez tested the PR build on support#6709 and reports it only half works, attached AirPlay verbose logs
- [server#6706 Show track artwork on Cast devices in a Universal Group](https://github.com/music-assistant/server/pull/6706) `draft`: support#6102 was auto-closed today after no reporter reply since 2026-10-05

## Details per PR

<details><summary>[frontend#3020 Bump oxlint and eslint-plugin-oxlint](https://github.com/music-assistant/frontend/pull/3020) `S` · almost ready · needs maintainer attention</summary>

Dependabot bump, `package.json` and lockfile only, CI green. Not auto-approved: the oxlint release notes list `[BREAKING]` AST comment-attachment changes. They look internal (JS plugin API), but the rule is no breaking changes in the notes, so a maintainer should decide.

</details>

<details><summary>[frontend#3021 Bump reka-ui from 2.10.5 to 2.11.0](https://github.com/music-assistant/frontend/pull/3021) `S` · not ready yet · needs maintainer attention</summary>

Dependabot minor bump, `package.json` and lockfile only. Not approved because **Test and Lint fails** on the head. A maintainer should check whether the new reka-ui version breaks something or whether it is a flake.

</details>

<details><summary>[frontend#3029 Bump vue-router from 5.2.0 to 5.4.0](https://github.com/music-assistant/frontend/pull/3029) `S` · almost ready · needs maintainer attention</summary>

Dependabot minor bump, CI green. Not auto-approved: the release notes have a "Breaking Changes" entry (experimental API: normalize query values to arrays). Probably irrelevant to us if the experimental API is unused, but a maintainer should confirm.

</details>

<details><summary>Auto-approved frontend dependabot bumps #3022 to #3028 (behind main, merge next run)</summary>

Approved by MArk-BotMA on 2026-10-20 (patch/minor, no breaking changes in the notes, CI green): vue-i18n 11.4.14, vite 8.3.4, vue 3.5.44, @vitejs/plugin-vue 6.0.10, swiper 14.3.0, @types/node 26.6.5, prettier 3.9.10. After #3019 (actions/create-github-app-token 3.3.0) merged, main moved and the merge requests were rejected ("2 of 2 required status checks are expected": the branches are behind main). Retry next run once Dependabot has rebased and checks are green.

</details>

<details><summary>[server#7110 Bump aiohttp from 3.14.3 to 3.14.4](https://github.com/music-assistant/server/pull/7110) `S` `waiting for Copilot` · ready to merge · needs maintainer attention</summary>

**Author:** dependabot[bot] · **Head:** `bcb4aa5a` · **Attention since:** 2026-10-20T02:40:36Z

**Summary**

Dependabot patch bump of aiohttp 3.14.3 to 3.14.4 in pyproject.toml, requirements_all.txt and the ariacast_receiver manifest. Whole diff read, no findings. CI green, mergeable clean. Not eligible for auto-approval (server only auto-approves single-provider changes or bumps of our own packages).

**Next move:** A maintainer merge. Release notes could not be fetched (aio-libs repo not in scope); skim them for breaking changes.

**Copilot** (on head: false): none yet.

**Claude review** (0 critical, 0 problems, 0 minor): no findings.

</details>

<details><summary>[server#7111 Lokalise translations update](https://github.com/music-assistant/server/pull/7111) `L` `waiting for Copilot` · ready to merge · needs maintainer attention</summary>

**Author:** github-actions[bot] · **Head:** `dfcc1261` · **Attention since:** 2026-10-20T03:09:17Z

**Summary**

Automated Lokalise sync (+285/-49) touching 5 locale files (es, nl, ru_RU, sk_SK, sr_Latn) only. Whole diff read; every changed file parses as valid JSON. Only the checks CodeQL ran on the head, no lint/test (translation-only). Mergeable state blocked (needs approval).

**Next move:** A maintainer review and merge. My Copilot request was not accepted.

**Copilot** (on head: false): none yet.

**Claude review** (0 critical, 0 problems, 0 minor): no findings.

</details>

<details><summary>[frontend#3018 Lokalise translations update](https://github.com/music-assistant/frontend/pull/3018) `L` `waiting for Copilot` · ready to merge · needs maintainer attention</summary>

**Author:** github-actions[bot] · **CI:** green · **Mergeable:** blocked (needs approval) · **Head:** `72d338f0` · **Attention since:** 2026-10-20T02:18:02Z

**Summary**

Automated Lokalise sync (+526/-124) that only touches 11 locale files (bg_BG, de, es, ko_KR, nb, nl, ru_RU, sk_SK, sr_Latn, sv_SE, zh_TW). `en.json` is untouched, as the frontend rules require. Whole diff read and every changed file parses as valid JSON.

**Next move:** A maintainer review and merge. My Copilot request was not accepted.

**Copilot** (on head: false): none yet.

**Claude review** (0 critical, 0 problems, 0 minor): no findings.

</details>

<details><summary>[frontend#3017 Show the in library icon on artist and album pages](https://github.com/music-assistant/frontend/pull/3017) `M` `waiting for Copilot` · ready to merge · needs maintainer attention</summary>

**Author:** OzGav (maintainer) · **CI:** green (Test and Lint, Verify) · **Mergeable:** blocked (needs approval) · **Head:** `6370a26b` · **Attention since:** 2026-10-20T00:54:15Z

**Summary**

Adds one shared `ItemSourceBadge` (plus `DetailHeroSourceBadge` for hero headers) and uses it on the artist, album, track, playlist, podcast and InfoHeader views. The in-library icon now shows on artist and album pages and copies the library URI on click, with success and error toasts. Whole diff read (503 lines), tests added, translation keys already exist in `en.json`. No problems, 2 minor findings.

**Next move:** a maintainer review and merge.

**Copilot** (on head: false, blocking: False): the review on the head failed with "the user who requested the review has reached their quota limit". I requested one myself; it was not accepted, so look again next run.

**Claude review** (0 critical, 0 problems, 2 minor)

1. minor, [ItemSourceBadge.vue style block](https://github.com/music-assistant/frontend/pull/3017/files): a new scoped `<style>` for hover opacity and focus outline, which Tailwind utilities (`hover:opacity-80`, `focus-visible:outline-2`) express. CLAUDE.md asks for utilities first.

```
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The hover and focus styles in the scoped `<style>` block could be Tailwind utilities (`hover:opacity-80`, `focus-visible:outline-2 focus-visible:outline-offset-2`), per the frontend guidelines. Optional.
```

2. minor, PR description: only one screenshot, and the "Related backend PR" placeholder `<link to PR>` is still there. The frontend guidelines ask for before and after screenshots.

```
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Could you add a before screenshot next to the after one, and remove the `<link to PR>` placeholder (no backend PR is needed)?
```

</details>

<details><summary>[frontend#2146 Improve waveform seek preview with 3-level brightness](https://github.com/music-assistant/frontend/pull/2146) `S` 🔴 84d · not ready yet · needs maintainer attention</summary>

**Author:** dmoo500 · **CI:** failed · **Mergeable:** behind · **Head:** `cb8c883f` · **Attention since:** 2026-07-27T12:20:12Z

**Summary**

Adds a mid-brightness hover layer to the fullscreen waveform so seek preview differs from played/unplayed (forward: full 0->progress, half progress->hover; backward: full 0->hover, half hover->progress). Code is small and correct. Blocker is product, not code: MarvinSchenkel said he deliberately left out hover fading and doesn't see this as an improvement, asked stvncode/marcelveldt for opinions, and nobody has decided since (author waiting since late July). Also: no label / PR template not used, so the Verify check fails, and the branch is behind main.

**Next move:** Design decision pending: MarvinSchenkel objected to hover fading and asked stvncode/marcelveldt to weigh in. The author reworked it after feedback and has been waiting since. Question for maintainers: do you want this behavior at all?

**Copilot** (on head: true, blocking: False): One medium finding on the head commit: the 0.5 hover layer sits on top of the 0.3 dim layer, so it ends up at about 0.65 instead of the documented 0.5. Its overview also says the backward-seek clip contradicts the description, which is outdated and not the code. Both are cosmetic: the three levels are still visually distinct.

**Claude review**

- **problem**: PR template not used, no label: Verify check fails ([PR description:None](https://github.com/music-assistant/frontend/blob/cb8c883fbaeb7ac6470f375de43e66a81dc8d38d/PR description#LNone)). The body doesn't follow .github/pull_request_template.md, so no 'Types of changes' box is ticked and no label is set. The required-labels Verify job fails on that. Frontend CLAUDE.md requires the template with exactly one box ticked.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Could you switch the description to the PR template and tick one 'Types of changes' box (probably enhancement)? That sets the label, which the failing Verify check needs, and feeds the release notes.
````

- **minor**: progressClipPath can be one line ([src/layouts/default/PlayerOSD/WaveformTrack.vue:81](https://github.com/music-assistant/frontend/blob/cb8c883fbaeb7ac6470f375de43e66a81dc8d38d/src/layouts/default/PlayerOSD/WaveformTrack.vue#L81)). Both branches return inset with the smaller of progress and hover, so the computed reduces to `inset(0 ${100 - (props.hoverPercent == null ? p : Math.min(p, h))}% 0 0)`.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Small simplification: progressClipPath always clips at the smaller of progress and hover while hovering, so a Math.min would replace the if/else branches.
````

- **minor**: Description of backward seek is out of date ([PR description:None](https://github.com/music-assistant/frontend/blob/cb8c883fbaeb7ac6470f375de43e66a81dc8d38d/PR description#LNone)). The body still says backward seek dims 0->hover to mid-brightness, but after the tbrasser feedback the code shows full 0->hover and half hover->progress. The body also lists hover alpha as 0.5, but drawn over the 0.3 dim layer it ends up at about 0.65 (Copilot's point). Three levels are still distinct, so this only matters for accuracy.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The description still describes the old backward-seek behavior (0 to hover at mid brightness). Could you update it to match the current code (full 0 to hover, half hover to progress) so the release notes are right?
````

</details>

<details><summary>[frontend#2809 Play all of an artist's albums in the order shown](https://github.com/music-assistant/frontend/pull/2809) `M` `waiting for Copilot` · not ready yet · needs maintainer attention</summary>

**Author:** RyanAtTanagra · **Head:** `eea07d8c` · **Attention since:** 2026-09-28T15:38:20Z · **Mergeable:** dirty

**Summary**

Adds Play all for an artist's albums in the order shown. Whole diff read this run. One problem: it gates the button on `api.supportsPlayMediaShuffle`, a schema_version check, which the frontend CLAUDE.md forbids. Two minors (no toast feedback, wordy comment). Branch has conflicts.

**Next move:** The author should drop the schema gate and add feedback.

**Copilot:** Copilot could not review the head (quota error); still waiting for a review.

**Claude review** (0 critical, 1 problems, 2 minor)

1. **problem**, [src/components/ItemsListing.vue:1252](https://github.com/music-assistant/frontend/blob/eea07d8c4bbc5d319c42884680313b3658cd637e/src/components/ItemsListing.vue#L1252): Gates the menu item on a server schema version. CLAUDE.md says never gate on schema_version or add an older-server fallback, because the frontend ships in lockstep with the server. `api.supportsPlayMediaShuffle` is a schema_version >= 51 check, so this adds a new older-server gate. The tests also add a case for the gate (hidden when unsupported).

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Our frontend guidelines say not to gate on `schema_version` or add older-server fallbacks, since the frontend ships with the matching server. Could you drop the `api.supportsPlayMediaShuffle` check here (and the 'not offered' test)? If the previous stable server would really break, the rule is to raise `MIN_SERVER_SCHEMA_VERSION` instead.
````

2. **minor**, [src/components/ItemsListing.vue:2248](https://github.com/music-assistant/frontend/blob/eea07d8c4bbc5d319c42884680313b3658cd637e/src/components/ItemsListing.vue#L2248): No success feedback for the play action. CLAUDE.md asks for toast.success on success of every user-triggered API call. playAll gives none (errors are probably toasted globally by sendCommand). Also, if there are no playable items, nothing happens silently.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Per our guidelines a user-triggered API call should show `toast.success(...)` when it succeeds. Could you add one here (and maybe a short message when nothing in the listing is playable, rather than doing nothing)? That needs a new string in `en.json`.
````

3. **minor**, [src/components/ItemsListing.vue:2252](https://github.com/music-assistant/frontend/blob/eea07d8c4bbc5d319c42884680313b3658cd637e/src/components/ItemsListing.vue#L2252): Comment is wordy. The two-line comment about REPLACE explains rationale well but could be one line; the other new comment on the menu item will be unnecessary once the gate is removed.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Small nit: this comment could be a single line, e.g. `// REPLACE starts playing right away, so the order holds`.
````

</details>

<details><summary>[aioslimproto#558 Add LMS logic for player synchronisation](https://github.com/music-assistant/aioslimproto/pull/558) `L` 🔴 18d · almost ready · needs maintainer attention</summary>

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

</details>

<details><summary>[frontend#2539 Add custom genre image upload and rendering](https://github.com/music-assistant/frontend/pull/2539) `L` 🔴 12d · ready to merge · needs maintainer attention</summary>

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

<details><summary>[server#6767 Reconnect Home Assistant after an unexpected listener error](https://github.com/music-assistant/server/pull/6767) `S` `backport` 🔴 11d · ready to merge · needs maintainer attention</summary>

**Author:** ryanmac8 · **CI:** green · **Mergeable:** blocked · **Head:** `c5dec46f` · **Attention since:** 2026-10-08T04:51:37Z

**Summary**

Adds a broad `except Exception` to the HA provider's `_hass_listener` so unexpected hass-client errors (e.g. the 1.3.1 heartbeat AttributeError) log a traceback and fall through to the existing 5s load_provider reconnect instead of leaving the provider permanently disconnected. Adds a regression test mirroring the existing BaseHassClientError reconnect test. Small, correct, CancelledError still propagates, startup path unaffected (_startup_complete gate). Copilot asked to narrow the catch to AttributeError; author's reasoning (callbacks are dispatched off-task, several unwrapped client/aiohttp errors exist, same retry cadence, traceback logged) holds up. Clean cherry-pick onto stable.

**Next move:** No maintainer review yet; author answered Copilot's narrowing comment (2026-10-08T13:22Z), CI green, waiting on maintainer review/approval (mergeable_state blocked = needs approval).

**Copilot** (on head: true, blocking: False): Two Copilot reviews on head c5dec46: (1) PROBLEM on the PR description (condense root cause, drop testing note/Claude attribution, untick full pytest) - the current body is concise, has no attribution, and the PR-checks bot accepts it, so this looks addressed; (2) PROBLEM/medium: narrow `except Exception` to the known AttributeError. Author replied with a reasoned rebuttal (MA callbacks run via call_soon/tasks so cannot reach this handler, hass-client/aiohttp leave several error types unwrapped, reuses the existing 5s retry, traceback logged, CancelledError not caught). I agree with the author; not blocking, but a maintainer may want to acknowledge the thread.

**Claude review**

No findings.

</details>

<details><summary>[frontend#2942 Always show the banner for start to listen also in game](https://github.com/music-assistant/frontend/pull/2942) `M` 🔴 10d · almost ready · needs maintainer attention</summary>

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

<details><summary>[frontend#2943 Add a volume control for Music Quiz players in Remote mode](https://github.com/music-assistant/frontend/pull/2943) `M` 🔴 10d · ready to merge · needs maintainer attention</summary>

**Author:** abb848 · **CI:** green · **Mergeable:** behind · **Head:** `35ea766f` · **Attention since:** 2026-10-09T16:31:16Z

**Summary**

Adds a mute toggle (plus a volume slider on desktop) to the Music Quiz player header, shown only in Remote mode when listen-in is supported. A new module-level reactive webPlayerOutput in web_player.ts holds volume/muted, and SendspinPlayer now uses it via toRef and applies the mute before connect. Uses shadcn Button/Slider/Separator, lucide icons, existing translation keys, aria labels, and has tests for the control, view visibility and Sendspin propagation. Small, focused and clean; no issues found.

**Next move:** No maintainer has reviewed yet. The author addressed Copilot's only finding, Copilot now recommends approval, and CI is green. The branch is behind main but has no conflicts.

**Copilot** (on head: true, blocking: False): Latest Copilot review (on head 35ea766f) says approval recommended with 0 open findings. Its one earlier low-severity finding, missing tests for webPlayerOutput reaching setVolume/setMuted, was resolved when the author added two SendspinPlayer tests.

**Claude review**

No findings.

</details>

<details><summary>[frontend#2617 MilkDrop visualizer on cast dashboards](https://github.com/music-assistant/frontend/pull/2617) `XL` · almost ready · needs maintainer attention</summary>

**Author:** jozefKruszynski · **Head:** `843c0a30` · **Attention since:** 2026-10-09T19:59:20Z · **Mergeable:** behind

**Summary**

MilkDrop visualizer on cast dashboards. Whole diff read (pnpm-lock.yaml skipped as lockfile). No problems, 13 minors (dead exports, history-style comments, a 530-line composable, JSDoc/`:param:` mix, repeated rounding literal). Open question: part 1 did not confirm that MIN_SERVER_SCHEMA_VERSION is raised for the new `dashboard/viewer_preferences` command. Branch is behind main.

**Next move:** Check the schema version question and update the branch.

**Copilot:** Copilot reviewed the head (comments only).

**Claude review** (0 critical, 0 problems, 13 minor) · skipped: pnpm-lock.yaml (lockfile)

1. **minor**, [src/composables/visualizer/useVisualizerPalette.ts:86](https://github.com/music-assistant/frontend/blob/843c0a3039485b1184bc2b14573639770f4fea5f/src/composables/visualizer/useVisualizerPalette.ts#L86): paletteActive and rampActive are only used by the test. Both computeds are returned but VisualizerCanvas.vue never reads them; only the new test touches paletteActive.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

paletteActive and rampActive don't seem to be used anywhere outside the test. Could we drop them (and test paletteColors directly) to keep the composable lean?
````

2. **minor**, [src/helpers/visualizer/adaptiveQuality.ts:11](https://github.com/music-assistant/frontend/blob/843c0a3039485b1184bc2b14573639770f4fea5f/src/helpers/visualizer/adaptiveQuality.ts#L11): Header comment describes removed code. The comment explains that a chain of remedies 'used to live here' and was removed; it should describe the current code only.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

This paragraph describes what used to be here rather than what the controller does now. I'd trim it to the one line that the ladder is the only mechanism.
````

3. **minor**, [src/composables/visualizer/useVisualizerPalette.test.ts:3](https://github.com/music-assistant/frontend/blob/843c0a3039485b1184bc2b14573639770f4fea5f/src/composables/visualizer/useVisualizerPalette.test.ts#L3): Test header describes history. 'it used to be covered only indirectly' is change-history wording rather than describing the tests.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Small nit: 'used to be covered only indirectly' is history, the header can just say what the tests cover.
````

4. **minor**, [src/composables/visualizer/useVisualizerPalette.ts:8](https://github.com/music-assistant/frontend/blob/843c0a3039485b1184bc2b14573639770f4fea5f/src/composables/visualizer/useVisualizerPalette.ts#L8): Comments reference the old flat tint. Header and the paletteColors comment refer to 'the old flat tint' that no longer exists, which only makes sense to someone who saw the previous version.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The references to the old/flat tint here describe what changed rather than the current code. Consider rewording to just say why on_dark/on_light are chosen for thin foreground elements.
````

5. **minor**, [src/composables/visualizer/useVisualizerEngine.ts:404](https://github.com/music-assistant/frontend/blob/843c0a3039485b1184bc2b14573639770f4fea5f/src/composables/visualizer/useVisualizerEngine.ts#L404): Comment explains history of v2 to v3 packs. The comment about packs being renamed against v2 is change history; one line saying the stored name may be missing from the packs is enough.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

This comment is about the v2 to v3 migration rather than the current behaviour. Maybe just 'a stored name can be missing from the packs, so fall back to a random one'.
````

6. **minor**, [src/composables/visualizer/useVisualizerCanvasEngine.ts:161](https://github.com/music-assistant/frontend/blob/843c0a3039485b1184bc2b14573639770f4fea5f/src/composables/visualizer/useVisualizerCanvasEngine.ts#L161): Orphaned comment in initialize(). The comment about a player resolving while the chunk downloads sits above the capability report and describes the playerId watcher, not the code beneath it.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

This comment reads like it belongs to the playerId watcher further down, and it sits directly above the capability report comment. Could be removed or moved.
````

7. **minor**, [src/composables/visualizer/useVisualizerEngine.ts:59](https://github.com/music-assistant/frontend/blob/843c0a3039485b1184bc2b14573639770f4fea5f/src/composables/visualizer/useVisualizerEngine.ts#L59): Doc uses :param: style and file is large. New JSDoc uses ':param colors:' while the rest of the file uses '@param'. useVisualizerEngine.ts is also now around 530 lines, over the 300-400 line guideline.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The new docs use `:param` where the rest of the file uses `@param`. Also this file is now well past the 300-400 line guideline, so the pacing/perf sampling part might be worth splitting out.
````

8. **minor**, [src/helpers/dashboard_viewer_access.ts:43](https://github.com/music-assistant/frontend/blob/843c0a3039485b1184bc2b14573639770f4fea5f/src/helpers/dashboard_viewer_access.ts#L43): JSDoc uses :param: style. restoreStrayViewerParams documents params with ':param x:' (server Sphinx style) instead of JSDoc '@param'; the comment is also long for what it does.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Frontend docs use `@param`, not the `:param:` form. The explanation could also be shorter, two lines on the Fully Kiosk double decoding would do.
````

9. **minor**, [src/helpers/visualizer/adaptiveQuality.ts:170](https://github.com/music-assistant/frontend/blob/843c0a3039485b1184bc2b14573639770f4fea5f/src/helpers/visualizer/adaptiveQuality.ts#L170): Second failed step down is not reverted. When a step down did not pay and the level was already failed twice (ceiling == level), Math.max(level - 1, ceiling) re-applies the current lower level, so a non-fill-bound display stays at the blurrier level instead of returning. Only on a repeated failure for the same preset.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

When a step down doesn't pay, level-1 gets clamped to the ceiling, which on the second failure equals the lower level just stepped to. So the display stays at the reduced quality although the verdict says pixels were not the problem. Is that intended?
````

10. **minor**, [package.json:38](https://github.com/music-assistant/frontend/blob/843c0a3039485b1184bc2b14573639770f4fea5f/package.json#L38): Dependency bump in feature PR. butterchurn-presets is bumped from 2.4.7 to 3.0.0-beta.4 alongside the butterchurn fork bump. CLAUDE.md asks not to bump dependencies in a feature PR, though here it is coupled to the engine change (v3 presets).

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The presets bump is needed for the v3 engine, so it looks justified, but worth a line in the PR description since it is a beta pack and renames/drops presets.
````

11. **minor**, [src/helpers/visualizer/framePacing.test.ts:21](https://github.com/music-assistant/frontend/blob/843c0a3039485b1184bc2b14573639770f4fea5f/src/helpers/visualizer/framePacing.test.ts#L21): Comment describes history instead of current behaviour. 'a seed whose windows a too-fast tick used to claim' describes what changed rather than what the seed is for.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Small nit: this comment says what a too-fast tick 'used to' do. Could be reworded to describe the seed itself, e.g. 'a seed whose jittery windows would fit a too-fast tick without the minK check'.
````

12. **minor**, [src/plugins/visualizer-relay.ts:191](https://github.com/music-assistant/frontend/blob/843c0a3039485b1184bc2b14573639770f4fea5f/src/plugins/visualizer-relay.ts#L191): Docstring style differs from sibling function. reportVisualizerRender uses JSDoc '@param x -' while sendCapabilityReport right above uses ':param x:'. The doc also explains the heartbeat internals (TV_STEADY_REPORT_EVERY) rather than what a caller needs.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The docstring here uses `@param` while `sendCapabilityReport` just above (and `boundedRenderSize` in quality.ts) use `:param name:`. Worth picking one. The heartbeat detail also reads more like internals than something callers need.
````

13. **minor**, [src/plugins/visualizer-relay.ts:208](https://github.com/music-assistant/frontend/blob/843c0a3039485b1184bc2b14573639770f4fea5f/src/plugins/visualizer-relay.ts#L208): Repeated rounding literals in render report. The report body repeats `Math.round(x * 10) / 10` and `Math.round(x * 100) / 100` about ten times with bare 10/100 values, against the no-magic-numbers rule.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The `Math.round(x * 10) / 10` and `* 100) / 100` pattern repeats about ten times. A tiny `round(value, decimals)` helper in `src/helpers/visualizer/` (with a test) would remove the bare literals and shorten this block.
````

**Suggested fix**

No single patch; the minor findings above can be handled in one commit.

````
Repo: music-assistant/frontend. PR: #2617 (MilkDrop visualizer on cast dashboards). Check out the PR branch. Fix these findings: (1) src/composables/visualizer/useVisualizerPalette.ts: paletteActive and rampActive are only used by the test; (2) src/helpers/visualizer/adaptiveQuality.ts: Header comment describes removed code; (3) src/composables/visualizer/useVisualizerPalette.test.ts: Test header describes history; (4) src/composables/visualizer/useVisualizerPalette.ts: Comments reference the old flat tint; (5) src/composables/visualizer/useVisualizerEngine.ts: Comment explains history of v2 to v3 packs; (6) src/composables/visualizer/useVisualizerCanvasEngine.ts: Orphaned comment in initialize(). Keep the change minimal and follow the repo's CLAUDE.md. Test with the repo's test suite and linters (server: `pytest` and `pre-commit run --all-files`; frontend: `pnpm exec vue-tsc --noEmit`, `pnpm lint:check`, `pnpm test:run`).
````

</details>

<details><summary>[server#6882 Let synced lyrics lead the AI Radio post onset](https://github.com/music-assistant/server/pull/6882) `M` 🔴 7d · ready to merge · needs maintainer attention</summary>

**Author:** jpittelkow · **CI:** green · **Mergeable:** blocked · **Head:** `7b9eed31` · **Attention since:** 2026-10-12T20:30:11Z

**Summary**

AI Radio posts now take their vocal onset from synced lyrics, and the stored analysis onset replaces it only when it is more than 5 s later. Both sources are read in parallel, and the analysis is the fallback when the lyrics lookup fails or times out. The code is small and correct, the tests cover the strict 5 s boundary and both fallbacks, and CI is green. There are no code problems. What's still open is a design call: marcelveldt worried that nothing guards against late lyrics anymore (the 9.3 s vs 3.2 s case). The author scored his suggested guard, found it doesn't separate the tracks, and offered a 'voice never stops' guard on a branch as an alternative. Marcel hasn't answered yet.

**Next move:** The author answered marcelveldt's design concern (no guard against late lyrics) with data, and fixed the title and the description. Marcel needs to choose between the plain rule in this PR and the author's optional 'voice never stops' guard.

**Copilot** (on head: true, blocking: False): Copilot's latest review is on the head commit 7b9eed3. Its earlier medium finding, that the strict 5 s boundary needed a test, is resolved. The only open finding is low severity and asks for a shorter PR description, which marcelveldt explicitly asked the author not to do ('keep it in the description'). Copilot raises no code problems.

**Claude review**

- **minor**: Analysed tracks now wait on the lyrics lookup ([music_assistant/providers/ai_radio/rendering.py:583](https://github.com/music-assistant/server/blob/7b9eed31eca4249fa25435c97b6226af0be1fcd1/music_assistant/providers/ai_radio/rendering.py#L583)). Before this PR, a track with a stored analysis onset returned immediately. Now it also waits for the lyrics lookup (up to POST_LYRICS_TIMEOUT, 8 s) whenever it has no stored lrc_lyrics. So 'the post waits no longer than before' only holds compared with tracks that have no analysis. This is accepted in the description and is probably fine, but a maintainer should know the first clip of a show can now be delayed this way.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Small note: a track with a stored analysis used to resolve straight away, and now it waits for the lyrics lookup (up to 8 s) when it has no stored synced lyrics. That's probably acceptable since the clip is resolved before it airs, but it's a bit more than 'no longer than before' for analysed tracks. Could you adjust that line in the description so it's accurate?
````

</details>

<details><summary>[server#3611 Add DLNA Receiver plugin provider](https://github.com/music-assistant/server/pull/3611) `XL` `waiting for Copilot` · not ready yet · needs maintainer attention</summary>

**Author:** trudenboy · **Head:** `0d643083` · **Attention since:** 2026-10-13T08:52:12Z · **Mergeable:** blocked

**Summary**

DLNA Receiver plugin provider. Whole diff read this run. Two problems: Stop/Pause act on the player even when it is not playing the DLNA stream, and icon.svg is missing. 19 minors (SSDP details, SCPD mandatory actions, DNS-rebinding window in URL validation, long docstrings). OzGav has a changes-requested review outstanding.

**Next move:** Author to fix the two problems and answer OzGav.

**Copilot:** No Copilot review on the head (last one on f1ed739 from April).

**Claude review** (0 critical, 2 problems, 19 minor)

1. **problem**, [music_assistant/providers/dlna_receiver/provider.py:636](https://github.com/music-assistant/server/blob/0d643083b8b68f7722e19cb3bc8b2c82c8a86ae4/music_assistant/providers/dlna_receiver/provider.py#L636): Stop/Pause/volume act on the player even when it is not playing the DLNA stream. _on_stop calls cmd_stop on the bound player unconditionally, and _on_pause pauses the output player. A control point that sends Stop on disconnect (or on a stale session) will stop whatever else the player is playing, e.g. a Spotify queue.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

`_on_stop` (and `_on_pause`) act on the player no matter what it is playing. If a sender app sends Stop on disconnect while the player is playing something else from MA, it will get stopped. Could we only act when this renderer holds the claim (`self._claims.get(source_id)`) or the transport state is PLAYING/PAUSED?
````

2. **problem**, [music_assistant/providers/dlna_receiver/manifest.json:1](https://github.com/music-assistant/server/blob/0d643083b8b68f7722e19cb3bc8b2c82c8a86ae4/music_assistant/providers/dlna_receiver/manifest.json#L1): Missing icon.svg. The demo plugin provider ships an icon.svg; this provider has none (only an icon name in the manifest).

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The demo plugin provider ships an `icon.svg` next to the manifest and this one has none. Could you add one (under 5KB)?
````

3. **minor**, [music_assistant/providers/dlna_receiver/renderer.py:92](https://github.com/music-assistant/server/blob/0d643083b8b68f7722e19cb3bc8b2c82c8a86ae4/music_assistant/providers/dlna_receiver/renderer.py#L92): Volume/mute state is never synced with the MA player. self.volume starts at 50 and mute at False; GetVolume/GetMute and the initial GENA event report these, not the player's real values, and MA-side volume changes are not propagated.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

`GetVolume` and the initial RenderingControl event always report 50/unmuted until the sender changes it, so a control point shows a wrong slider. Reading the bound player's `volume_level`/`volume_muted` here would be more accurate.
````

4. **minor**, [music_assistant/providers/dlna_receiver/eventing.py:75](https://github.com/music-assistant/server/blob/0d643083b8b68f7722e19cb3bc8b2c82c8a86ae4/music_assistant/providers/dlna_receiver/eventing.py#L75): Owned-session fallback adds complexity. EventingManager can create and close its own aiohttp session, but the only caller (UPnPRenderer) always passes mass.http_session. The fallback is only for 'standalone/test use'.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The private-session fallback (`_owns_session`, creating/closing in start/stop) is only for tests. The renderer always injects `mass.http_session`, so making `session` required would remove that branch.
````

5. **minor**, [music_assistant/providers/dlna_receiver/metadata.py:68](https://github.com/music-assistant/server/blob/0d643083b8b68f7722e19cb3bc8b2c82c8a86ae4/music_assistant/providers/dlna_receiver/metadata.py#L68): DIDL albumArtURI is passed on unvalidated. image_url comes from sender-supplied DIDL and goes straight into StreamMetadata, while the stream URL itself is checked with validate_outbound_url. Any consumer that fetches it (image proxy) gets a LAN-supplied URL.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

`albumArtURI` is taken from the sender's DIDL as-is, whereas the stream URI goes through `validate_outbound_url`. It would be consistent to validate (or drop) non-http(s) / disallowed art URLs before they reach `StreamMetadata.image_url`.
````

6. **minor**, [music_assistant/providers/dlna_receiver/provider.py:666](https://github.com/music-assistant/server/blob/0d643083b8b68f7722e19cb3bc8b2c82c8a86ae4/music_assistant/providers/dlna_receiver/provider.py#L666): Magic numbers in provider. 30 (push interval), 2 (loop sleep), 10/30 timeouts and 6 redirects are inline literals.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

A few inline numbers (30s metadata resync, 2s loop sleep, 10/30s socket timeouts, 5 redirects) would read better as named constants in `constants.py`.
````

7. **minor**, [music_assistant/providers/dlna_receiver/provider.py:516](https://github.com/music-assistant/server/blob/0d643083b8b68f7722e19cb3bc8b2c82c8a86ae4/music_assistant/providers/dlna_receiver/provider.py#L516): Private-method docstrings too long / explain internals. Private helpers like _on_set_transport_uri, _is_concrete_ipv4 and EventingManager.__init__ / _parse_callback_header have long docstrings with param lists or implementation rationale; unload docstring describes internals. Guidelines want one-liners for private methods.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Several private methods (`_on_set_transport_uri`, `_is_concrete_ipv4`, `EventingManager.__init__`, `_parse_callback_header`, `_extract_xml_value`) have long docstrings with param lists or implementation rationale. For private methods a one-liner is enough, and the why can be a short inline comment.
````

8. **minor**, [music_assistant/providers/dlna_receiver/VERSION:1](https://github.com/music-assistant/server/blob/0d643083b8b68f7722e19cb3bc8b2c82c8a86ae4/music_assistant/providers/dlna_receiver/VERSION#L1): VERSION file is not a provider convention. No other provider ships a VERSION file; 1.2.8 for a new alpha provider is also confusing.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Other providers don't have a `VERSION` file, and `1.2.8` is odd for a new alpha provider. Is it used by anything? If not, I'd drop it.
````

9. **minor**, [music_assistant/providers/dlna_receiver/ssdp.py:172](https://github.com/music-assistant/server/blob/0d643083b8b68f7722e19cb3bc8b2c82c8a86ae4/music_assistant/providers/dlna_receiver/ssdp.py#L172): ssdp:all search answered with a single non-standard USN. For ST ssdp:all the response echoes ST: ssdp:all with USN udn::ssdp:all. Per UDA a ssdp:all search should get one response per NT (rootdevice, uuid, device type, each service), each with its own ST/USN. Control points that search with ssdp:all may not recognise the device.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

For an `ssdp:all` search this replies once with `ST: ssdp:all` / `USN: <udn>::ssdp:all`, which isn't a valid USN. The spec expects one response per NT (rootdevice, uuid, device type, each service) with its real ST. Worth looping over the same list you use in `_send_alive` for that case.
````

10. **minor**, [music_assistant/providers/dlna_receiver/ssdp.py:234](https://github.com/music-assistant/server/blob/0d643083b8b68f7722e19cb3bc8b2c82c8a86ae4/music_assistant/providers/dlna_receiver/ssdp.py#L234): byebye covers fewer NTs than alive. _send_alive advertises 6 NTs including the three services, but _send_byebye only sends rootdevice, uuid and device type, so service entries stay cached on control points until max-age expires.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

`_send_alive` announces six NTs but `_send_byebye` only withdraws three (the service types are missing). Control points can keep showing the AVTransport/RenderingControl/ConnectionManager entries until max-age expires after a player disappears. Sharing one NT list between both would fix it.
````

11. **minor**, [music_assistant/providers/dlna_receiver/ssdp.py:49](https://github.com/music-assistant/server/blob/0d643083b8b68f7722e19cb3bc8b2c82c8a86ae4/music_assistant/providers/dlna_receiver/ssdp.py#L49): start() leaks the send transport/socket if it fails midway. If binding the receive socket raises (including the new SetupFailedError) or SSDP_PORT join fails, self._transport stays open and _running stays True. Whether this matters depends on whether callers always invoke stop() after a failed start(); not verified in this part.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

If `start()` fails after the send transport was created (e.g. the port 1900 bind error you handle below), that transport is never closed. Either close it on failure here or make sure the caller always runs `stop()` on a half-started advertiser.
````

12. **minor**, [music_assistant/providers/dlna_receiver/ssdp.py:281](https://github.com/music-assistant/server/blob/0d643083b8b68f7722e19cb3bc8b2c82c8a86ae4/music_assistant/providers/dlna_receiver/ssdp.py#L281): Over-long docstrings/comments in ssdp.py. _parse_mx_delay docstring explains internals and why secrets is used instead of random; handle_search docstring cites spec sections; large comment blocks in start(); redundant `reuse_port_enabled = False` in the except branch. secrets for jitter is also unusual.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Small style nit: `_parse_mx_delay` has a long docstring that explains internals (why `secrets` over `random`, how the float is built), and the `handle_search` docstring and the comments in `start()` are longer than needed. One or two lines each would do, and `random.uniform(0, capped)` would make the helper trivial. `reuse_port_enabled = False` in the except branch is also redundant.
````

13. **minor**, [music_assistant/providers/dlna_receiver/urls.py:40](https://github.com/music-assistant/server/blob/0d643083b8b68f7722e19cb3bc8b2c82c8a86ae4/music_assistant/providers/dlna_receiver/urls.py#L40): Outbound URL is validated by resolving DNS separately from the actual fetch. validate_outbound_url resolves the host and checks all addresses, but the later aiohttp request resolves it again, so a hostname that changes its answer between calls (DNS rebinding) can reach loopback/link-local. Only a LAN attacker controlling DNS can exploit it, so low impact.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The check resolves the hostname, but aiohttp resolves it again when fetching, so a name that answers differently the second time would bypass the loopback/link-local filter. Low risk on a home LAN, but if you want it airtight, connect to the validated IP (custom resolver/connector) instead of re-resolving.
````

14. **minor**, [music_assistant/providers/dlna_receiver/urls.py:84](https://github.com/music-assistant/server/blob/0d643083b8b68f7722e19cb3bc8b2c82c8a86ae4/music_assistant/providers/dlna_receiver/urls.py#L84): redact_url docstring and comments too long. Docstring and inline comments explain rationale at length; a short docstring would do.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The `redact_url` docstring and the two inline comments are longer than needed. A one-line docstring ("Return a log-safe URL without userinfo, query and fragment") says what callers need.
````

15. **minor**, [music_assistant/providers/dlna_receiver/scpd/AVTransport.xml:7](https://github.com/music-assistant/server/blob/0d643083b8b68f7722e19cb3bc8b2c82c8a86ae4/music_assistant/providers/dlna_receiver/scpd/AVTransport.xml#L7): SCPDs omit actions that UPnP AV:1 marks mandatory. AVTransport lacks GetDeviceCapabilities, GetTransportSettings, Next and Previous; RenderingControl lacks ListPresets and SelectPreset. NextAVTransportURI(+MetaData) variables are declared without a SetNextAVTransportURI action. Some controllers call these during setup; not verified against the handler code in other parts.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Per the UPnP AV:1 spec AVTransport requires `GetDeviceCapabilities`, `GetTransportSettings`, `Next` and `Previous`, and RenderingControl requires `ListPresets`/`SelectPreset`. Some control points call them during setup and may treat the renderer as broken if they 500/404. Adding minimal stubs (or confirming target apps don't need them) would be safer.
````

16. **minor**, [music_assistant/providers/dlna_receiver/scpd/AVTransport.xml:231](https://github.com/music-assistant/server/blob/0d643083b8b68f7722e19cb3bc8b2c82c8a86ae4/music_assistant/providers/dlna_receiver/scpd/AVTransport.xml#L231): TransportState evented directly alongside LastChange. AVTransport state is meant to be evented through LastChange only; individual variables like TransportState are sendEvents=no in the standard SCPD. Duplicating may produce double events or confuse strict control points.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

In the standard AVTransport SCPD only `LastChange` is evented and `TransportState` is `sendEvents="no"`. Having both set to yes can lead to duplicate or unexpected events on strict control points; worth checking what `EventingManager` actually sends.
````

17. **minor**, [tests/providers/dlna_receiver/test_provider.py:469](https://github.com/music-assistant/server/blob/0d643083b8b68f7722e19cb3bc8b2c82c8a86ae4/tests/providers/dlna_receiver/test_provider.py#L469): Redundant local imports of names already imported at module top. MediaNotFoundError and AudioError are imported at the top of the file and again inside several test functions with noqa.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

`MediaNotFoundError` and `AudioError` are already imported at the top of this file, so the function-local imports (here and in the tests below) can go.
````

18. **minor**, [tests/providers/dlna_receiver/test_provider.py:632](https://github.com/music-assistant/server/blob/0d643083b8b68f7722e19cb3bc8b2c82c8a86ae4/tests/providers/dlna_receiver/test_provider.py#L632): Tests monkeypatch asyncio.sleep globally. monkeypatch.setattr(asyncio, 'sleep', ...) replaces the global coroutine for the whole loop while the test runs; fragile and can affect other tasks (e.g. the mass stub's tasks).

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Patching `asyncio.sleep` globally is fragile since anything else running on the loop gets the fake too. Injecting the sleep (or making the interval a module constant you patch) would keep the tests more isolated.
````

19. **minor**, [tests/providers/dlna_receiver/test_renderer.py:422](https://github.com/music-assistant/server/blob/0d643083b8b68f7722e19cb3bc8b2c82c8a86ae4/tests/providers/dlna_receiver/test_renderer.py#L422): Docstring describes what changed. The docstring says 'Previously the renderer eagerly wrote current_uri...', which is history rather than current behaviour. Comments should describe the code as it is.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

This docstring describes what the code did previously. Could you reword it to state the current behaviour only (a rejected callback gives a 716 fault and leaves state untouched)? The same goes for the 'Without this...' wording in test_start_learns_ephemeral_port.
````

20. **minor**, [tests/providers/dlna_receiver/test_renderer.py:481](https://github.com/music-assistant/server/blob/0d643083b8b68f7722e19cb3bc8b2c82c8a86ae4/tests/providers/dlna_receiver/test_renderer.py#L481): Tight 0.2s timeout may be flaky on slow CI. The SUBSCRIBE test asserts the response arrives within 0.2s while the callback is blocked. On a loaded CI runner this could fail intermittently; a larger bound (e.g. 1s) still proves the response is not waiting on the blocked callback.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

A 0.2s timeout could be flaky on a loaded CI runner. Raising it to ~1s would still prove the response doesn't wait on the blocked callback.
````

21. **minor**, [tests/providers/dlna_receiver/test_renderer.py:541](https://github.com/music-assistant/server/blob/0d643083b8b68f7722e19cb3bc8b2c82c8a86ae4/tests/providers/dlna_receiver/test_renderer.py#L541): Weak assertion in test_set_mute. `assert "1" in text` matches almost any SOAP response (e.g. the 1 in 'urn:...:1'), so GetMute is not really verified. Same weakness for "Play" in the AVTransport SCPD test.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

`"1" in text` will match the service version in the namespace, so this doesn't verify GetMute. Asserting `<CurrentMute>1</CurrentMute>` would make it meaningful.
````

</details>

<details><summary>[server#6959 Keep radio playing when its stream url expires](https://github.com/music-assistant/server/pull/6959) `M` 🟡 6d · ready to merge · needs maintainer attention</summary>

**Author:** MarvinSchenkel · **CI:** green · **Mergeable:** blocked · **Head:** `2ebd5016` · **Attention since:** 2026-10-13T11:56:27Z

**Summary**

Radio streams that fail after they have played now ask the same provider instance for fresh stream details, update them in place and carry on. Runs under 60 s of PCM count toward a limit of 3 restarts, and a stream that fails before any audio raises as before, so fallback is unchanged. The radio URL resolve block moved into a shared helper with no behaviour change. TuneIn's get_stream_details uses refresh=True, so a restart gets a new signed URL. The ffmpeg log in support#6731 ends with an error code ('Task finished with error code -1'), which reaches the new except branch. Four focused tests were added and no existing tests changed. I found no problems.

**Next move:** Author (maintainer MarvinSchenkel) answered both Copilot threads and pushed a fix. Copilot now recommends approval and CI is green. The PR is blocked only on a required approval from another maintainer.

**Reporter:** reporter amsound replied on support#6731 (2026-10-16T08:16Z) with a log and says the fix does not work for them

**Linked support issues:** support#6731

**Copilot** (on head: true, blocking: False): Latest review on head 2ebd501: 'Approval recommended', 0 open findings. Earlier [PROBLEM] about counting refresh latency as playtime toward the restart budget was fixed in 2ebd501 (budget now based on PCM bytes delivered). Earlier [PROBLEM] about the HLS metadata callback not being copied on refresh was declined by the author with a reasonable rationale: the same provider and station keep the same stream type, so the original callback still applies.

**Claude review**

No findings.

</details>

<details><summary>[server#7068 implement set_favorite for Pandora provider to supply thumbs up/down for tracks](https://github.com/music-assistant/server/pull/7068) `L` `waiting for Copilot` · almost ready · waiting for author</summary>

**Author:** drawsmcgraw (first-time contributor) · **CI:** green · **Mergeable:** blocked (needs approval) · **Head:** `3e92d690` · **Attention since:** 2026-10-19T19:27:46Z

**Update (2026-10-20T01:31Z):** OzGav requested changes on head `3e92d690`: a like on a Pandora track outside the retained fragment errors after MA already stored the like; a stale thumb reference is kept and fails again on every clear; concurrent like/dislike on one track can store the wrong thumb. The PR title also has to become a user-facing sentence. Next move is the author's.

**Summary**

Adds `FAVORITE_TRACKS_EDIT` to the Pandora provider: a like sends thumbs up, a dislike thumbs down (`station/addFeedback`), and a clear sends `deleteFeedback` using feedback ids kept in the persistent cache. Copilot's three findings on an older commit are fixed in later commits, and OzGav's docstring comment is addressed. No maintainer has requested changes. Logic and tests look correct; only minor style points are left. Copilot has not reviewed the head yet. Not a bugfix, no backport. Does not touch manifest requirements.

**Next move:** a maintainer review. The minor items are optional.

**Copilot** (on head: false, blocking: False): Only review is on adeb99d3, and its findings are fixed. Waiting for a review of the head.

**Claude review** (0 critical, 0 problems, 6 minor)

1. minor, [provider.py L341-346](https://github.com/music-assistant/server/pull/7068/files): a like on a track no longer in a retained fragment raises `MediaNotFoundError` after the like is already stored in MA.

```
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Liking a Pandora track that's no longer in a retained fragment (e.g. after a restart, or from the library view) raises `MediaNotFoundError`, but the like is already stored in MA by then. Would logging a warning and returning be a better fit here?
```

2. minor, [provider.py L630-636, L661-666](https://github.com/music-assistant/server/pull/7068/files): private docstrings with `:param:` lists.

```
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Small style point: private methods get a one-line docstring without a `:param:` list here. Could you trim `_remember_feedback`, `_clear_feedback` and `_set_kept_feedback`?
```

3. minor, [constants.py L12-14, provider.py L103, L152, L336-351, L453-455, L614-617, L669](https://github.com/music-assistant/server/pull/7068/files): long or obvious comments, one describing history.

```
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Several comments are longer than they need to be, and some repeat each other (the feedback-id rationale appears in both constants.py and set_favorite). Could you cut them to a line or two, or drop the obvious ones? The `rated before feedback ids were kept` comment also describes history that never shipped.
```

4. minor, [tests/providers/pandora/test_fragments.py L150](https://github.com/music-assistant/server/pull/7068/files): an existing test docstring was rewritten and dropped its original purpose.

```
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Small thing: the rewritten docstring drops the original purpose (pending withholds served tracks). Could you keep it and add the rating use next to it?
```

5. minor, [provider.py L656](https://github.com/music-assistant/server/pull/7068/files): `isPositive` is read back from Pandora's response instead of taken from `favorite`.

```
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Nit: `isPositive` is read back from Pandora's response although we already know it from `favorite`. Storing `favorite` directly avoids a wrong delete flag if the response ever omits it.
```

6. minor, [tests/providers/pandora/test_throttle.py L795-797](https://github.com/music-assistant/server/pull/7068/files): `test_rate_covers_a_request_with_its_recovery_and_retry` only pins a constant.

```
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

`test_rate_covers_a_request_with_its_recovery_and_retry` only pins a constant, and `test_a_relogin_and_retry_go_out_without_waiting` already checks the behaviour. It could be dropped.
```

**Suggested fix**

```diff
-        await self._remember_feedback(prov_item_id, result)
+        await self._remember_feedback(prov_item_id, result, favorite)
...
-                "isPositive": bool(result.get("isPositive")),
+                "isPositive": favorite,
```
(plus one-line docstrings for the three private helpers)

```
Repo: music-assistant/server. PR: #7068 (Pandora set_favorite). Check out the PR branch. Fix these minor findings in music_assistant/providers/pandora/provider.py and constants.py: (1) _remember_feedback should take the `favorite` flag and store it as isPositive instead of reading it from Pandora's response; (2) make the docstrings of _remember_feedback, _clear_feedback and _set_kept_feedback one line with no :param: list; (3) shorten the long comments to one or two lines and drop obvious ones such as "every request takes a slot"; (4) restore the original purpose in the docstring at tests/providers/pandora/test_fragments.py ~L150; (5) optionally drop test_rate_covers_a_request_with_its_recovery_and_retry in test_throttle.py. Test with `pytest tests/providers/pandora` and `pre-commit run --all-files`.
```

</details>

<details><summary>[server#7008 Release sync group members when an idle group dissolves](https://github.com/music-assistant/server/pull/7008) `S` `backport` · ready to merge · needs maintainer attention</summary>

**Author:** smellybellyy · **CI:** green · **Mergeable:** blocked · **Head:** `43aeec7f` · **Attention since:** 2026-10-14T18:56:00Z

**Summary**

Small, correct bugfix: after _dissolve_syncgroup clears sync_leader, it triggers a state update for each member so their cached active_group is recalculated. Without it, an idle-grace dissolve that leaves the group's own state unchanged sends no fan-out (_forward_state_update only runs on changed values), and members stay hidden. The comment is short and the regression test checks that the trigger happens after the leader is cleared. Debounced triggers make duplicate updates harmless. No findings.

**Next move:** chrisuthe approved the current head on 2026-10-19. CI is green; a maintainer can merge it (first-time contributor, so the bot does not auto-approve).

**Copilot** (on head: true, blocking: False): One review on the head SHA, marked low severity. No functional issues. Its only inline note (tagged [PROBLEM]) asks for a shorter PR description, not a code change. The pr-checks bot has since accepted the description.

**Claude review**

No findings.

</details>

<details><summary>[frontend#3003 updated PWA and touch icons](https://github.com/music-assistant/frontend/pull/3003) `S` · ready to merge · needs maintainer attention</summary>

**Author:** elcaptain · **CI:** green · **Mergeable:** behind · **Head:** `940cb427` · **Attention since:** 2026-10-15T11:41:30Z

**Summary**

Replaces the three PWA/touch icon PNGs (apple-touch-icon 256x256, pwa-192x192, pwa-512x512) with a new full-bleed light-blue gradient background and a white house/MA logo, to match the HA companion and desktop app icons. Dimensions and file names are the same, so vite.config.ts and index.html still point at valid files. Files are now 2-3x larger (largest 62 KB) and carry a Display P3 ICC profile. The logo sits well inside the maskable safe zone, which suits the 'any maskable' 512 entry better than the old edge-to-edge house did. No code changes; CI green. Whether to adopt the new look is a branding call for a maintainer.

**Next move:** No maintainer review yet. A maintainer needs to approve the new icon design (branding call); the branch is behind main.

**Skipped / not fully reviewed:** Binary PNGs only: checked file type, dimensions (unchanged), sizes and the rendered images (old vs new), but not pixel-level alpha/opacity, because PIL is not installed. The corners look opaque when rendered.

**Copilot** (on head: true, blocking: False): Copilot reviewed the head SHA but couldn't review any files (binary images are excluded by default). No findings.

**Claude review**

No findings.

</details>

<details><summary>[frontend#2944 Avoid background refresh to clear the name field in MusicQuiz](https://github.com/music-assistant/frontend/pull/2944) `M` `backport` · ready to merge · needs maintainer attention</summary>

**Author:** TimoPtr · **CI:** green · **Mergeable:** behind · **Head:** `6ac0c1b9` · **Attention since:** 2026-10-15T12:43:14Z

**Summary**

Fixes the Music Quiz join form being remounted (wiping the typed name) on every lobby game_updated event. Event-driven info refreshes are now debounced (300ms) and run as 'background' fetches that don't raise the loading flag; the !loading guard on showLanding is kept so foreground resetToJoinInfo still shows a spinner instead of stale info (addressing stvncode's review). Logic is small and correct: timers are cancelled on unmount/clearActivePlayer, request-id handling still clears loading correctly when a background fetch supersedes a foreground one. Only minor nits: an overlong comment in the view, a test that can't actually catch a loading flash, and no recording in the PR body.

**Next move:** Author pushed 6ac0c1b restoring the !loading guard and replied to stvncode's stale-info comment on 2026-10-15; awaiting maintainer re-review/merge.

**Linked support issues:** support#6684

**Copilot** (on head: true, blocking: False): Latest Copilot review (on head 6ac0c1b) says 'Approval recommended, no blocking defects'. Remaining open findings are low severity: attach visual evidence (recording) for the loading/focus behaviour change, and an optional test improvement (assert loading stays false while the background request is pending using a deferred promise). Its earlier medium finding (removing the !loading guard exposes stale info during resetToJoinInfo) was fixed in the head commit by restoring the guard.

**Claude review**

- **minor**: Overlong comment on showLanding ([src/views/MusicQuizPlayerView.vue:264](https://github.com/music-assistant/frontend/blob/6ac0c1b9add38b5489c7360f2cbaf9ec20253c19/src/views/MusicQuizPlayerView.vue#L264)). A five-line comment explaining where `loading` is and isn't raised sits inside the computed; it documents composable internals and reads like a change note. One line would do (or drop it, since fetchInfo already carries a comment).

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Small nit: the five-line comment in `showLanding` mostly explains how the composable raises `loading`, which is already noted at `fetchInfo`. Could you trim it to a single line, e.g. "loading only reflects foreground loads, so this doesn't remount the join form on background refreshes"?
````

- **minor**: Test can't detect a loading flash during the background fetch ([tests/composables/useMusicQuizPlayer.test.ts:734](https://github.com/music-assistant/frontend/blob/6ac0c1b9add38b5489c7360f2cbaf9ec20253c19/tests/composables/useMusicQuizPlayer.test.ts#L734)). The mocked getMusicQuizInfo resolves immediately, so the final `loading === false` assertion runs after the request settles and would still pass if fetchInfo raised loading unconditionally (Copilot raised the same). A deferred promise checked before resolving would actually guard the regression.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The new burst test checks `loading` only after the mocked request has already resolved, so it would still pass if the background fetch raised `loading`. Using a deferred promise for the second `getMusicQuizInfo` call and asserting `loading` is false while it's pending would make this a real regression test for the name-wiping bug.
````

- **minor**: No recording in the PR ([src/views/MusicQuizPlayerView.vue:264](https://github.com/music-assistant/frontend/blob/6ac0c1b9add38b5489c7360f2cbaf9ec20253c19/src/views/MusicQuizPlayerView.vue#L264)). Frontend CLAUDE.md asks for screenshots/short video on UI-changing PRs. The change is behavioural (focus/typed name survive join events) rather than visual, so a short clip would be the useful evidence; maintainer call whether it's required here.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Could you attach a short screen recording showing the typed name and focus surviving while other players join? The project asks for visual evidence on PRs that change UI behaviour, and it makes this one quick to verify.
````

</details>

<details><summary>[aioslimproto#580 Fix the Now Playing progress bar and elapsed/remaining time on JiveLite](https://github.com/music-assistant/aioslimproto/pull/580) `M` · ready to merge · needs maintainer attention</summary>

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

<details><summary>[aioslimproto#581 Let an application add its own routes to the CLI web server](https://github.com/music-assistant/aioslimproto/pull/581) `M` · ready to merge · needs maintainer attention</summary>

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

<details><summary>[server#6940 Add a whole-albums Autoplay mode](https://github.com/music-assistant/server/pull/6940) `XL` · ready to merge · needs maintainer attention</summary>

**Author:** szsolt · **Head:** `2e7d0f55` · **Attention since:** 2026-10-16T01:25:34Z · **Mergeable:** blocked

**Summary**

Adds a whole-albums Autoplay mode. Whole diff read this run. No stored data changes (new enum value only), so no migration needed. 4 minors. CI green, no changes requested. XL, so not eligible for auto-approval.

**Next move:** A maintainer review and merge.

**Copilot:** Copilot reviewed the head (comments only).

**Claude review** (0 critical, 0 problems, 4 minor)

1. **minor**, [music_assistant/controllers/player_queues/queue_loader.py:708](https://github.com/music-assistant/server/blob/2e7d0f5511b43fd0ae6996a40e3fc8c169ec0b03/music_assistant/controllers/player_queues/queue_loader.py#L708): Empty `if album_tracks: pass` branch. The if/elif chain uses a `pass` branch only to skip the other modes, which is harder to read than needed.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The `if album_tracks: pass` branch just exists to skip the other modes. Could you restructure it, e.g. only run the elif chain when `not album_tracks`, so there's no empty branch?
````

2. **minor**, [music_assistant/controllers/player_queues/controller.py:1866](https://github.com/music-assistant/server/blob/2e7d0f5511b43fd0ae6996a40e3fc8c169ec0b03/music_assistant/controllers/player_queues/controller.py#L1866): Public wrapper calls a private method of MediaResolver. resolve_library_artist forwards to MediaResolver._resolve_library_artist, reaching into a private member from another class.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

`resolve_library_artist` calls `MediaResolver._resolve_library_artist`, a private method. Since Autoplay now needs it, consider making it public on the resolver (like `artist_album_candidates`) and forwarding to that.
````

3. **minor**, [music_assistant/controllers/player_queues/autoplay.py:368](https://github.com/music-assistant/server/blob/2e7d0f5511b43fd0ae6996a40e3fc8c169ec0b03/music_assistant/controllers/player_queues/autoplay.py#L368): Private-method docstring with param list. _album_tracks_to_play has a multi-line docstring with :param entries; same for _first_copy_with_tracks and _artist_selection in media_resolver.py. Project style wants private docstrings to be one line.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Small style nit: private methods like `_album_tracks_to_play` (and `_first_copy_with_tracks`, `_artist_selection` in media_resolver.py) have multi-line docstrings with `:param` lists. A one-line docstring is enough for private helpers.
````

4. **minor**, [music_assistant/controllers/player_queues/media_resolver.py:805](https://github.com/music-assistant/server/blob/2e7d0f5511b43fd0ae6996a40e3fc8c169ec0b03/music_assistant/controllers/player_queues/media_resolver.py#L805): Unrequested comment removal. The original comment in _album_copy_tracks explaining why a library copy plays only its saved tracks was shortened when the method moved to _first_copy_with_tracks.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

When moving the copy-fallback logic you shortened the existing comment about the library copy only playing its saved tracks (the original also explained that another copy outside the library would play the album in full). Worth keeping the original wording.
````

</details>

<details><summary>[frontend#3006 Keep the active sidebar colour on visited links](https://github.com/music-assistant/frontend/pull/3006) `S` `backport` · ready to merge · needs maintainer attention</summary>

**Author:** CaseyRo · **CI:** green · **Mergeable:** behind · **Head:** `53dd0c03` · **Attention since:** 2026-10-16T11:21:26Z

**Summary**

Removes the redundant scoped `:deep(a:visited) { color: inherit !important }` rules from NavMain.vue and NavShortcuts.vue (-8 lines). Those rules compile to `[data-v] a:visited` (0,2,1), which outranks the `data-[active=true]:text-sidebar-accent-foreground` utility (0,2,0), so a visited active item lost its accent colour. With them gone, `:deep(a)` (0,1,1) still resets the link colour and the utility wins again. The change is correct, minimal and on-scope, and the PR has before/after screenshots and exactly one type box ticked. No findings.

**Next move:** Clean PR with CI green and a Copilot approval recommendation. No maintainer has reviewed it yet. The branch is behind main, so it may need an update before merging.

**Copilot** (on head: true, blocking: False): Copilot reviewed head 53dd0c03 (COMMENTED, 'Approval recommended', 0 open findings, no inline comments).

**Claude review**

No findings.

</details>

<details><summary>[aiosonos#188 Report coordinator moves, session evictions and audio clip status](https://github.com/music-assistant/aiosonos/pull/188) `XL` · not ready yet · needs maintainer attention</summary>

**Author:** mnestrud · **Head:** `c3bdb07c` · **Attention since:** 2026-10-16T14:52:40Z · **Mergeable:** clean

**Summary**

Reports coordinator moves, session evictions and audio clip status. Whole diff read this run. The one problem is a KISS flag: the session-race machinery (lock, generation counter, eviction counters) plus about 1400 lines of race tests is more than the problem seems to need. Existing test edits follow the async_init change and do not hide a regression. CI green.

**Next move:** A maintainer decision on whether the complexity is acceptable.

**Copilot:** Copilot reviewed the head (comments only, assessed earlier).

**Claude review** (0 critical, 1 problems, 7 minor)

1. **problem**, [aiosonos/group.py:592](https://github.com/music-assistant/aiosonos/blob/c3bdb07c91ab9292adc1dda4b3c32c04216b1e7a/aiosonos/group.py#L592): Session tracking is far more machinery than the problem needs. Handling an eviction now needs a lock held through create/subscribe/load, a cleanup generation counter, an eviction counter, an evicted-session id, a subscribed-session id and a 150-line creation routine, backed by ~1400 lines of race tests. Most of the races covered (eviction while createSession is in flight, speaker handing back the same id, stop queued behind a play) are hard to hit in normal use.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

This session handling feels heavier than what we need: lock, cleanup generation, eviction counter, evicted-id and subscribed-id all interact, and the test file is 1400 lines of race scenarios. Could we keep the core (subscribe to the session, clear active_session_id and signal SESSION_ERROR on eviction) and drop the handling for the races that are hard to hit in practice? That would be much easier to review and maintain.
````

2. **minor**, [aiosonos/group.py:304](https://github.com/music-assistant/aiosonos/blob/c3bdb07c91ab9292adc1dda4b3c32c04216b1e7a/aiosonos/group.py#L304): stop() can wait behind a stalled play for the full chain of timeouts. stop() and play_cloud_queue()/play_stream_url() share one lock held through createSession, subscribe and load, each up to COMMAND_TIMEOUT (10s). A stop pressed while a play is stalled can wait about 30s before anything is sent.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Since stop() waits on the same lock that is held during create, subscribe and load (10s timeout each), a stop issued while the player is slow to answer a play can sit for up to ~30s. Is that delay acceptable for a stop button, or should stop not queue behind a pending play?
````

3. **minor**, [aiosonos/group.py:712](https://github.com/music-assistant/aiosonos/blob/c3bdb07c91ab9292adc1dda4b3c32c04216b1e7a/aiosonos/group.py#L712): Private-method docstrings with parameter lists or multiple lines. _handle_session_error has a :param list, _handle_refused_load (line 684) a multi-line docstring, and client.py _handle_group_coordinator_changed (line 298) a multi-line docstring with params. Private methods should have a one-line docstring.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Style nit: private methods like `_handle_session_error`, `_handle_refused_load` and `_handle_group_coordinator_changed` have multi-line docstrings, some with :param lists. A one-line docstring is enough for private methods.
````

4. **minor**, [aiosonos/group.py:98](https://github.com/music-assistant/aiosonos/blob/c3bdb07c91ab9292adc1dda4b3c32c04216b1e7a/aiosonos/group.py#L98): Long explanatory comments and docstrings that describe internals. The new __init__ fields (lines 98-115), _create_playback_session and the public create_playback_session/stop docstrings (lines 304, 431) explain how the code works internally (generation counters, ordering of events) rather than what the caller needs; many comments run 3-4 lines.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

A lot of the new comments are 3-4 lines and the public docstrings of `create_playback_session` and `stop` explain internals (what happens on eviction while creating, ordering under the lock). Could these be trimmed to what a caller needs to know, with one or two lines for the inline comments?
````

5. **minor**, [aiosonos/client.py:138](https://github.com/music-assistant/aiosonos/blob/c3bdb07c91ab9292adc1dda4b3c32c04216b1e7a/aiosonos/client.py#L138): getattr(self, "api", None) to probe an attribute never initialised. connect() uses getattr because the client does not define self.api in __init__. Declaring api as optional (or initialising it) in __init__ would be clearer than getattr, though changing its type would touch other callers.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

`getattr(self, "api", None)` hides that `api` is only set in `connect()`. Could this be a declared attribute in `__init__` instead, so the type checker and readers can see it?
````

6. **minor**, [tests/test_session_and_clips.py:1](https://github.com/music-assistant/aiosonos/blob/c3bdb07c91ab9292adc1dda4b3c32c04216b1e7a/tests/test_session_and_clips.py#L1): Very large test file with many near-duplicate race scenarios. 1429 lines for one feature, many tests varying only the order of eviction, cleanup and subscribe events. Existing tests edited (test_group_cleanup coordinatorId additions, test_remote_group_sends_no_command replacing the old remote-group test) follow the intentional behaviour change in async_init and do not appear to hide a regression.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

This test file is ~1400 lines with many variations of the same eviction/cleanup race. If the session handling is simplified, most of these can go; otherwise consider grouping them with parametrization.
````

7. **minor**, [tests/test_websockets.py:501](https://github.com/music-assistant/aiosonos/blob/c3bdb07c91ab9292adc1dda4b3c32c04216b1e7a/tests/test_websockets.py#L501): Weak negative assertion. The test only checks that the text 'event listener' is absent from the log. It would also pass if the handler never ran or logged under a different message.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

This assertion would also pass if the handler logged something else or did nothing. Could you assert that no records were logged at all (e.g. `assert not caplog.records`)?
````

8. **minor**, [tests/test_websockets.py:363](https://github.com/music-assistant/aiosonos/blob/c3bdb07c91ab9292adc1dda4b3c32c04216b1e7a/tests/test_websockets.py#L363): Test helper with unclear docstring and loose typing. _listener_args has a docstring ('put callback on the message's loop') that does not describe what it does, and uses bare `tuple` types. It chooses the subscribe() positional args depending on event type.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The docstring for `_listener_args` is hard to follow. Maybe say it returns the (callback, error_callback) arguments for subscribe() so that `callback` receives the given message.
````

</details>

<details><summary>[server#7044 Let a Sendspin web/app player be shared with other devices](https://github.com/music-assistant/server/pull/7044) `L` · not ready yet · needs maintainer attention</summary>

**Author:** teancom · **CI:** green · **Mergeable:** blocked · **Head:** `31e6c701` · **Attention since:** 2026-10-17T15:01:03Z

**Summary**

Adds a 'Share with other devices' boolean setting for Sendspin web/app players (not virtual players) that clears the private flag while keeping standalone type and hidden/HA defaults; websocket event filter now re-reads player.private on every event so sharing revokes the owner-exemption. Code is small, well-scoped and well tested; CI green; Copilot's latest review on head is clean. Blocker is design, not code: marcelveldt (2026-10-17) questioned the approach and prefers the Sendspin client itself flagging private/shared; teancom replied that this needs a spec change and pinged maximmaxim345. Waiting on maintainers to decide the approach.

**Next move:** marcelveldt questioned the approach (client should flag privacy itself); author teancom replied that needs a Sendspin spec change and asked marcelveldt/maximmaxim345 how to proceed. Maintainers must decide: accept server-side setting or go the spec route.

**Copilot** (on head: true, blocking: False): Latest Copilot review (31e6c701, head) recommends approval with 0 open findings. Its earlier finding on a9360598 (stale cached player/queue state in the frontend when a restricted owner's player becomes shared and drops out of its filter) is marked resolved; the author argued it matches existing behaviour when an admin edits a user's filter and that a proper 'access changed' notification needs separate frontend work.

**Claude review**

No findings.

</details>

<details><summary>[server#6948 Add Web Kiosk browser player provider](https://github.com/music-assistant/server/pull/6948) `XL` · not ready yet · needs maintainer attention</summary>

**Author:** trudenboy · **CI:** green · **Mergeable:** blocked · **Head:** `257e3ae8` · **Attention since:** 2026-10-17T18:41:20Z

**Summary**

New Web Kiosk player provider (11k additions, 38 files): a browser served from its own aiohttp server on 0.0.0.0:8098 becomes an MA player (HTML5 flow stream or Sendspin). Group 0 covers the core Python files (http_server, player, party, ownership, lyrics, constants, manifest). The code is careful, but it is a lot of concurrency machinery (playback generations, PlaybackClaim, outbound locks, flow rebuilds), and the kiosk port also reverse-proxies the full MA JSON-RPC API. CI is green, Copilot's latest review on head has no open issues, and no maintainer has reviewed it yet.

**Next move:** No Team member has reviewed yet. The author addressed every Copilot round, the last push is green and Copilot is clean on head, so the PR now needs a maintainer design review of an 11k-line new provider (API proxy, own HTTP port, Sendspin coupling).

**Skipped / not fully reviewed:** flac-probe.flac is binary (not reviewed); sendspin-js/index.js minified bundle only scanned for suspicious APIs/URLs, not reviewed line by line; player-controls.css and SVG icons skimmed

**Copilot** (on head: true, blocking: False): Copilot ran 34 review rounds. The latest one, on head 257e3ae8 (2026-10-17T19:20Z), reports 'No open issues' and resolved the last end-of-track seek finding, but rates the PR 'Needs a closer look': the new HTTP authentication surface and the cross-provider playback handovers need final maintainer review. Its 21 still-anchored older threads all have author replies. One of them flags provider isolation in sendspin_bridge.py, which reaches into a universal_player-owned player (group 1).

**Claude review**

- **critical**: Vendored minified third-party bundle without reproducible build ([music_assistant/providers/web_kiosk/static/web/sendspin-js/index.js:1](https://github.com/music-assistant/server/blob/257e3ae8b69c79795479cf3ad6c5e6f1a8650bb6/music_assistant/providers/web_kiosk/static/web/sendspin-js/index.js#L1)). A 198 KB esbuild-minified IIFE of @sendspin/sendspin-js 5.0.0 plus @noble/* is committed. BUILD.json lists versions and a sha256 of the file itself, but there is no build script/lockfile in the repo, so reviewers cannot verify it matches upstream. A scan found no obvious exfiltration (only a WebSocket to the Sendspin URL and localStorage), but per policy minified vendored code needs explicit maintainer sign-off.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

This adds a ~200 KB minified bundle of sendspin-js and the noble crypto libs that we can't really review or reproduce from this repo. Could you add the build script (package.json/lockfile plus the esbuild command) so the bundle can be regenerated and checked against the published npm packages, or explain how a maintainer can verify it? I didn't spot anything suspicious in a quick scan, but we need a reproducible path before shipping vendored minified code.
````

- **problem**: Kiosk port re-exposes the full MA API through a reverse proxy ([music_assistant/providers/web_kiosk/http_server.py:958](https://github.com/music-assistant/server/blob/257e3ae8b69c79795479cf3ad6c5e6f1a8650bb6/music_assistant/providers/web_kiosk/http_server.py#L958)). POST /api (and /imageproxy) on 0.0.0.0:8098 forwards any JSON-RPC call plus the caller's Authorization header to the MA webserver over loopback (internal_base_url). The MA API then becomes reachable on all interfaces over plain HTTP even when a user bound the webserver to one interface or put it behind an HTTPS reverse proxy. MA also sees every proxied caller as 127.0.0.1, so the peer-keyed auth-exchange and join-code rate-limit buckets of all kiosk clients collapse into one. A maintainer should decide whether a second API entry point is acceptable or whether the page should call the MA webserver directly (CORS) or use a small set of kiosk-specific commands.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The `/api` route here turns the kiosk port into a second, plain-HTTP entry point for the whole MA JSON-RPC API on 0.0.0.0, so it bypasses whatever bind address or HTTPS reverse proxy the user configured for the webserver. Since every proxied request reaches MA from loopback, the peer-based rate limiting also lumps all kiosk clients together. Could the page talk to the MA webserver directly, or could the kiosk expose only the few commands it needs? We'd like a maintainer to sign off on this before it goes in.
````

- **problem**: Mutates another provider's (universal_player) player identity ([music_assistant/providers/web_kiosk/sendspin_bridge.py:254](https://github.com/music-assistant/server/blob/257e3ae8b69c79795479cf3ad6c5e6f1a8650bb6/music_assistant/providers/web_kiosk/sendspin_bridge.py#L254)). prepare_player looks up the protocol parent, checks parent.provider.domain == 'universal_player' and adds a UUID identifier to its device_info. This couples the kiosk to universal_player internals and bypasses provider isolation; Copilot raised the same point and the thread got no reply.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

prepare_player reaches into a player owned by universal_player (matched by domain string) and changes its device identity. That ties this provider to another provider's internals and is easy to break when universal_player changes. Could this adoption live in the generic protocol-linking / bridge-claim layer (e.g. a provider-neutral hook on the Sendspin provider) instead? Copilot raised this earlier and it still seems open.
````

- **minor**: Reaches into the Party plugin by command name ([music_assistant/providers/web_kiosk/party.py:54](https://github.com/music-assistant/server/blob/257e3ae8b69c79795479cf3ad6c5e6f1a8650bb6/music_assistant/providers/web_kiosk/party.py#L54)). The adapter looks up `party/url` and `party/config` in mass.command_handlers and calls their targets directly, which couples this provider to another provider's internal API (standards: providers must not reference each other by name). msx_bridge does the same through get_provider("party"), so there is precedent, and the code is now duplicated across two providers.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

This calls the Party plugin's `party/url` and `party/config` handlers directly, so the provider depends on another provider's internals, and msx_bridge has an almost identical adapter. Would a small shared helper, or a generic hook the Party plugin offers, work instead, so both kiosk-style providers use the same code?
````

- **minor**: Nine near-identical broadcast_* methods ([music_assistant/providers/web_kiosk/http_server.py:228](https://github.com/music-assistant/server/blob/257e3ae8b69c79795479cf3ad6c5e6f1a8650bb6/music_assistant/providers/web_kiosk/http_server.py#L228)). broadcast_pause/resume/stop/seek/volume/mute/wave/lyrics/sendspin all repeat the same 'get clients, json.dumps, loop and _post' body (and broadcast_mute skips the empty check the others have). A single `_broadcast(player_id, payload)` helper would remove about 100 lines.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The broadcast_* methods all repeat the same 'serialize, loop over open sockets, _post' body. One `_broadcast(player_id, payload)` helper would make this file a good deal shorter and keep them consistent (broadcast_mute currently skips the empty check).
````

- **minor**: Production code works around a test double ([music_assistant/providers/web_kiosk/http_server.py:1032](https://github.com/music-assistant/server/blob/257e3ae8b69c79795479cf3ad6c5e6f1a8650bb6/music_assistant/providers/web_kiosk/http_server.py#L1032)). `_own_socket_task` returns early when the task is not an asyncio.Future, because the test mock of mass.create_task returns the coroutine. The tests should provide a realistic create_task instead of production code special-casing them.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

`_own_socket_task` has a branch only because the test double for `mass.create_task` returns a coroutine. It would be cleaner to make the fixture return a real task and drop that check here.
````

- **minor**: Broad except Exception in background paths ([music_assistant/providers/web_kiosk/http_server.py:781](https://github.com/music-assistant/server/blob/257e3ae8b69c79795479cf3ad6c5e6f1a8650bb6/music_assistant/providers/web_kiosk/http_server.py#L781)). _close_socket (line 781) and _prepare_page (line 794) catch Exception. They do log with logger.exception, but the standards ask for specific exception types.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The two `except Exception` blocks in `_close_socket` and `_prepare_page` log the error, which helps, but could they catch the specific errors you expect (MusicAssistantError, ConnectionError, TimeoutError) so that real bugs still surface?
````

- **minor**: Comments describe history and external specs ([music_assistant/providers/web_kiosk/http_server.py:902](https://github.com/music-assistant/server/blob/257e3ae8b69c79795479cf3ad6c5e6f1a8650bb6/music_assistant/providers/web_kiosk/http_server.py#L902)). 'A paused reconnect used to skip it and open the track at 0:00.' (http_server.py:902) describes past behavior, and player.py:159 points to '(spec 0009)', which is not in the repo. Several private methods also have multi-line docstrings (e.g. player.py:_served_duration, http_server.py:_reject_invalid_stream_token, _get_prefix, _get_player_id_and_device_param, _ensure_player_for_request).

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

A few comments describe history ('used to skip it...') or point to a 'spec 0009' that isn't in the repo, so please reword them to describe the current code. Per AGENTS.md, private-method docstrings should also be one line.
````

- **minor**: Sendspin fallback is very complex for what it does ([music_assistant/providers/web_kiosk/provider.py:355](https://github.com/music-assistant/server/blob/257e3ae8b69c79795479cf3ad6c5e6f1a8650bb6/music_assistant/providers/web_kiosk/provider.py#L355)). fallback_sendspin layers playback_lock, _player_lock, PlaybackClaim take-over, identity re-checks, _hand_back_output and _resume_inside_track, with long explanatory comments; this grew from many review iterations. It is hard to maintain and reason about; worth asking whether a simpler 'stop Sendspin output, switch to native, resume queue' path would be acceptable.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The Sendspin-to-HTML5 fallback has grown into a lot of interlocking state (two locks, a playback claim, identity re-checks, hand-back on failure). It may well be correct, but it's hard for us to maintain. Is there a simpler path, e.g. stop the Sendspin output, switch the active output to native and resume the queue, accepting a small race on concurrent pause?
````

- **minor**: Production code branches for test doubles ([music_assistant/providers/web_kiosk/provider.py:445](https://github.com/music-assistant/server/blob/257e3ae8b69c79795479cf3ad6c5e6f1a8650bb6/music_assistant/providers/web_kiosk/provider.py#L445)). run_owned and _spawn/_own check whether mass.create_task returned a Future because 'the test double for mass.create_task hands the coroutine back'. Production code should not carry branches to accommodate mocks; fix the fixture instead.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

run_owned/_spawn/_own contain branches that only exist because the test mock of mass.create_task returns the coroutine. Could the fixture return a real task instead, so these isinstance/iscoroutine branches can go?
````

- **minor**: Claim validation and bridge identifier registration duplicated ([music_assistant/providers/web_kiosk/sendspin_bridge.py:237](https://github.com/music-assistant/server/blob/257e3ae8b69c79795479cf3ad6c5e6f1a8650bb6/music_assistant/providers/web_kiosk/sendspin_bridge.py#L237)). The same 'claim is None or player_id/client_id mismatch -> InvalidDataError' check appears in provider._set_sendspin_owner, WebKioskSendspinBridge.start and prepare_player, and register_bridge_identifiers/underlying_player is done in both start and prepare_player. A small helper would keep these in sync.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The Sendspin claim check and the register_bridge_identifiers/register_bridge_underlying_player calls are repeated in prepare_player, the bridge's start() and _set_sendspin_owner. A small shared helper would keep them from drifting apart.
````

- **minor**: getattr on typed objects ([music_assistant/providers/web_kiosk/provider.py:603](https://github.com/music-assistant/server/blob/257e3ae8b69c79795479cf3ad6c5e6f1a8650bb6/music_assistant/providers/web_kiosk/provider.py#L603)). _current_wave/_current_lyrics/_queue_item use getattr(..., None) on QueueItem, ProviderMapping and PlayerQueue attributes that are always present, which hides typing and adds noise. Plain attribute access is simpler.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

_current_wave and friends use getattr(x, 'attr', None) on QueueItem, ProviderMapping and PlayerQueue fields that always exist. Plain attribute access (with a None check on the queue item) would be simpler and keep type checking useful.
````

- **minor**: Docstrings explain internals ([music_assistant/providers/web_kiosk/provider.py:255](https://github.com/music-assistant/server/blob/257e3ae8b69c79795479cf3ad6c5e6f1a8650bb6/music_assistant/providers/web_kiosk/provider.py#L255)). note_sendspin_client_id (sendspin-js/aiosendspin versions), get_stream_token (why it is derived) and run_owned describe implementation details rather than what the caller needs, against the server docstring guideline.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

A few docstrings (note_sendspin_client_id, get_stream_token, run_owned) explain internals and library versions rather than what a caller needs. Per our docstring guideline, could those details move to inline comments or be trimmed?
````

- **minor**: Separate MA username/password form on the kiosk port ([music_assistant/providers/web_kiosk/static/web/builder-login.html:31](https://github.com/music-assistant/server/blob/257e3ae8b69c79795479cf3ad6c5e6f1a8650bb6/music_assistant/providers/web_kiosk/static/web/builder-login.html#L31)). The URL builder adds its own login page posting MA credentials to /builder-auth on the provider's HTTP port, a second credential-entry surface outside the MA frontend; the inline script indentation is also broken. Consider token-only or reusing MA's own login.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The builder login adds a second place where users type their MA username and password, on the kiosk's own port rather than MA's login. Would token-only (or a link to MA's login) be enough here? Minor: the indentation in the inline script is off.
````

- **minor**: Comments point to CLAUDE.local.md, which is not in the repo ([tests/providers/web_kiosk/conftest.py:23](https://github.com/music-assistant/server/blob/257e3ae8b69c79795479cf3ad6c5e6f1a8650bb6/tests/providers/web_kiosk/conftest.py#L23)). The lock-hierarchy comment and the docstrings of the task_errors_are_retrieved and lock_order fixtures (lines 23, 282, 308) cite CLAUDE.local.md as the source of the rules. That file is the author's local notes and is not part of the PR, and test_invariants.py and test_playback_claim.py have the same references. State the rule inline instead, e.g. 'a task holding a lock never takes an earlier one'.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The conftest (and test_invariants.py / test_playback_claim.py) refer to `CLAUDE.local.md` for the lock hierarchy and the unretrieved-task rule, but that file isn't in the repo, so the reference leads nowhere for other contributors. Could you drop the reference and keep the rule in the comment itself? The one-line explanation already there is enough.
````

- **minor**: Browser tests cited for the web.js fixes are not in the PR ([music_assistant/providers/web_kiosk/static/web/web.js:1](https://github.com/music-assistant/server/blob/257e3ae8b69c79795479cf3ad6c5e6f1a8650bb6/music_assistant/providers/web_kiosk/static/web/web.js#L1)). The PR body claims 94 browser-script tests, and the replies to Copilot's CRITICAL threads on web.js (playback_error reporting, single-flight Sendspin init, seek end margin, fallback) name kiosk.test.mjs cases as regression coverage. No .mjs or other JS test file is in this PR, so the 1588-line page has no coverage in the repo that a maintainer or CI can run. A maintainer should decide whether to bring those tests in or accept the page as untested here.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Several of the fixes for the earlier review findings on `web.js` point to `kiosk.test.mjs` cases as regression coverage, but those browser tests aren't part of this PR, so nothing in this repo or its CI exercises the kiosk page. Could you mention where they live and how to run them, or include them if the maintainers want them in-tree? It would help reviewers check the page's behaviour claims.
````

- **minor**: Copy-pasted docstring on the group websocket test ([tests/providers/web_kiosk/test_browser_registration.py:486](https://github.com/music-assistant/server/blob/257e3ae8b69c79795479cf3ad6c5e6f1a8650bb6/tests/providers/web_kiosk/test_browser_registration.py#L486)). test_group_websocket_follows_membership_and_name has the same docstring as test_kiosk_state_follows_incoming_sendspin_group ("The MA-visible state follows an active linked output..."). This test actually checks that the page's `group` messages track membership and the leader's name.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The docstring on `test_group_websocket_follows_membership_and_name` is the same as the one on the previous test. This test checks that the page's `group` message follows membership and the leader's renames, so something like "The page's group message follows membership and the leader's name" would describe it better.
````

- **minor**: browser_registry 5-tuple type repeated about 25 times ([tests/providers/web_kiosk/test_browser_registration.py:163](https://github.com/music-assistant/server/blob/257e3ae8b69c79795479cf3ad6c5e6f1a8650bb6/tests/providers/web_kiosk/test_browser_registration.py#L163)). Every test and helper spells out `tuple[PlayerController, SendspinProvider, UniversalPlayerProvider, Mock, list[asyncio.Task[Any]]]` in full. The file already defines a `FallbackSetup` alias, so one `BrowserRegistry` alias (or a small dataclass, which would also remove the `browser_registry[4]` index access) would remove a lot of noise.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The `browser_registry` fixture's 5-tuple type is written out in full in roughly 25 signatures. A `BrowserRegistry = tuple[...]` alias next to `FallbackSetup` (or a small dataclass, so `_finish` doesn't need `browser_registry[4]`) would make the file a lot easier to read.
````

- **minor**: _proof duplicates the challenge-answer code in connect_owned_ws ([tests/providers/web_kiosk/test_browser_registration.py:1286](https://github.com/music-assistant/server/blob/257e3ae8b69c79795479cf3ad6c5e6f1a8650bb6/tests/providers/web_kiosk/test_browser_registration.py#L1286)). `_proof` repeats the X25519 exchange and HMAC from `connect_owned_ws` (lines 61-73). Moving `_proof` to the top and calling it from `connect_owned_ws` keeps one copy.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

`_proof` repeats the X25519 + HMAC code from `connect_owned_ws` at the top of the file. Could `connect_owned_ws` just call `_proof(CLIENT_KEY, challenge)`, so there's only one copy of the handshake logic?
````

- **minor**: Lyrics wait swallows a 0.3 s timeout before asserting ([tests/providers/web_kiosk/test_browser_registration.py:437](https://github.com/music-assistant/server/blob/257e3ae8b69c79795479cf3ad6c5e6f1a8650bb6/tests/providers/web_kiosk/test_browser_registration.py#L437)). The first lyrics wait wraps a 0.3 s `asyncio.timeout` in `suppress(TimeoutError)` and only then asserts that lyrics arrived. On a slow CI runner this fails with a misleading message, while the later waits in the same test use a plain 1 s timeout. Several other tests rely on fixed `asyncio.sleep(0.05)` for ordering too.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The first lyrics wait here suppresses a 0.3 s timeout and then asserts that lyrics arrived, so a slow CI runner could make it flaky. Using the same plain `async with asyncio.timeout(1)` loop as the later waits in this test would fail just as clearly without the tight window.
````

- **minor**: Provider tests call a private core method ([tests/providers/web_kiosk/test_browser_registration.py:1111](https://github.com/music-assistant/server/blob/257e3ae8b69c79795479cf3ad6c5e6f1a8650bb6/tests/providers/web_kiosk/test_browser_registration.py#L1111)). Several tests assert on `registry._select_best_output_protocol(kiosk)` and set `_attr_*` on a core Player. This ties the provider tests to private PlayerController internals, so a core refactor would break the web_kiosk tests. Asserting on public state such as `kiosk.active_output_protocol` or the player a play command reaches would be more robust.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

A number of tests assert on `registry._select_best_output_protocol(...)`, which is a private PlayerController method. That couples these provider tests to core internals, so a refactor in the player controller would break them. Where possible, could they assert on public behaviour instead, such as `active_output_protocol` or which player a play command reaches?
````

- **minor**: Module docstring points to a spec that isn't in the repo ([tests/providers/web_kiosk/test_flow_stream.py:1](https://github.com/music-assistant/server/blob/257e3ae8b69c79795479cf3ad6c5e6f1a8650bb6/tests/providers/web_kiosk/test_flow_stream.py#L1)). The module docstring says "(spec 0009)", which refers to the author's external spec numbering. Nothing in this repo explains it.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The module docstring mentions "spec 0009", which isn't part of this repo, so readers can't follow the reference. Could you drop it, or say in a few words what the spec requires?
````

- **minor**: Docstrings reference CLAUDE.local.md, which is not in the repo ([tests/providers/web_kiosk/test_invariants.py:1](https://github.com/music-assistant/server/blob/257e3ae8b69c79795479cf3ad6c5e6f1a8650bb6/tests/providers/web_kiosk/test_invariants.py#L1)). test_invariants.py and test_playback_claim.py (line 1 of each), plus conftest.py, say 'see CLAUDE.local.md'. That is the author's local AI-instructions file and is not part of the PR, so the rules these tests enforce (lock hierarchy, playback claims) are documented nowhere a maintainer can read them.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The module docstrings here and in test_playback_claim.py/conftest.py point to CLAUDE.local.md, but that file isn't in the repo. Could you describe the lock order and the playback-claim rule briefly in the docstrings (or in a provider README) instead, so the guards make sense to whoever maintains this later?
````

- **minor**: Fixed asyncio.sleep(0.05) waits instead of events ([tests/providers/web_kiosk/test_http_server.py:262](https://github.com/music-assistant/server/blob/257e3ae8b69c79795479cf3ad6c5e6f1a8650bb6/tests/providers/web_kiosk/test_http_server.py#L262)). Several WS tests wait a fixed 50 ms before asserting (lines 262, 281, 320/324, 1016, 1085, 1350), while others in the same file already wait on an event (e.g. the processed Event on on_player_activity). Under pytest -n auto on a loaded runner the fixed sleeps can flake.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

A few WS tests sleep a fixed 0.05 s before asserting (for example the ended/playback_error tests and the close-tab tests). Other tests in this file already wait on an event hooked into on_player_activity. Using that same pattern here would keep these tests from flaking on a busy CI runner.
````

- **minor**: Duplicate wait-for-message helper ([tests/providers/web_kiosk/test_http_server.py:903](https://github.com/music-assistant/server/blob/257e3ae8b69c79795479cf3ad6c5e6f1a8650bb6/tests/providers/web_kiosk/test_http_server.py#L903)). The local next_play() helper inside test_html5_reconnect_prepares_stream_at_current_song_position does the same thing as the module helper _next_message() (line 1314). _next_message also sits between tests in the middle of the file instead of next to the other helpers.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

next_play() here duplicates _next_message() further down the file. Could this test use _next_message(socket, "play"), with that helper moved up next to _serve_flow? That keeps the helpers in one place.
````

- **minor**: Idle-timeout test only covers the keep path and patches globals ([tests/providers/web_kiosk/test_provider.py:262](https://github.com/music-assistant/server/blob/257e3ae8b69c79795479cf3ad6c5e6f1a8650bb6/tests/providers/web_kiosk/test_provider.py#L262)). test_idle_timeout_keeps_a_connected_browser monkeypatches time.monotonic and asyncio.sleep globally, and the event loop uses both. It also only checks that a connected browser is kept. No test shows that a disconnected, idle player is actually unregistered, so the test would still pass if the cleanup loop never removed anything.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The idle-timeout test only checks that a connected kiosk is kept. Nothing tests that an idle, disconnected kiosk actually gets unregistered. Could you add that case? Please also patch `provider_module.time.monotonic` / `provider_module.asyncio.sleep` instead of the global modules, because the event loop depends on those too.
````

- **minor**: Repeated test boilerplate ([tests/providers/web_kiosk/test_provider.py:339](https://github.com/music-assistant/server/blob/257e3ae8b69c79795479cf3ad6c5e6f1a8650bb6/tests/providers/web_kiosk/test_provider.py#L339)). The task-collecting spawn() helper is redefined in about 6 tests, even though a _run_tasks helper already exists. The Sendspin client-id literal and the PlayerQueue(...) construction are also copy-pasted many times. A shared fixture or helper in conftest.py, plus a module constant like the BROWSER_CLIENT_ID in test_sendspin_bridge.py, would make this 1000-line file noticeably shorter.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

test_provider.py redefines the same `spawn()` task-collector in about six tests and repeats the client-id literal and the `PlayerQueue(...)` setup many times. A small fixture in conftest.py (for example one returning the collected task list) and a module-level client-id constant would cut a lot of noise. This is optional cleanup, not a blocker.
````

- **minor**: Comment refers to the fix history ([tests/providers/web_kiosk/test_provider.py:315](https://github.com/music-assistant/server/blob/257e3ae8b69c79795479cf3ad6c5e6f1a8650bb6/tests/providers/web_kiosk/test_provider.py#L315)). 'Cleanup even on the pre-fix failure so no dangling task survives the test.' describes the change history rather than the current code. Per the project's comment guidelines it should just say why the cleanup is there.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Small nit: the comment 'Cleanup even on the pre-fix failure...' refers to the history of the fix. Something like 'Cancel the removal task so it cannot outlive the test.' would describe the current code.
````

</details>

<details><summary>[frontend#3013 Hide shuffle and artist radio for authors and narrators](https://github.com/music-assistant/frontend/pull/3013) `M` · ready to merge · needs maintainer attention</summary>

**Author:** fmunkes · **CI:** green · **Mergeable:** behind · **Head:** `ed356406` · **Attention since:** 2026-10-18T12:41:14Z

**Summary**

Adds a shared isAuthorOrNarrator helper (with a colocated test) and uses it to hide the Shuffle and Artist radio buttons in ArtistHero, drop 'Go to artist radio' (via radioRelevant, so radioSupported and the queue item menu follow) and 'Play shuffled' for a single author or narrator in ItemContextMenu, and reuse it in ArtistDetails.isAudiobookArtist. Small and focused, and it follows the helpers/test conventions. Play stays. I found no correctness problems. The only open point is the screenshots the frontend CLAUDE.md asks for; Copilot raised it and the author (a maintainer) replied that the change is self-evident.

**Next move:** The author (fmunkes, a maintainer) answered Copilot's only comment. CI is green and no other maintainer has reviewed yet. The branch is behind main, so it needs an update before merging.

**Copilot** (on head: true, blocking: False): One low-severity finding on head ed356406: before/after screenshots are missing for the header and menu UI changes. The author replied that the change only hides buttons, so it is obvious. Copilot found no code issues.

**Claude review**

- **minor**: No before/after screenshots ([src/components/artist/ArtistHero.vue:29](https://github.com/music-assistant/frontend/blob/ed356406abddd81674e5db335ab59052282cbf12/src/components/artist/ArtistHero.vue#L29)). The frontend CLAUDE.md and the review precedents ask for before/after screenshots on UI PRs. The author argued that hiding buttons makes them unnecessary here. That is a reasonable call for a maintainer, but it is still a deviation from the documented rule.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Small thing: the repo guidelines ask for before/after screenshots on UI changes. A quick shot of an author page header and its context menu would be enough. If you think it's unnecessary for a pure hide, that's fine too.
````

</details>

<details><summary>[frontend#3014 Party: show skip vote progress on the guest page and dashboard](https://github.com/music-assistant/frontend/pull/3014) `M` · ready to merge · needs maintainer attention</summary>

**Author:** martinbuergi · **CI:** green · **Mergeable:** behind · **Head:** `b59269be` · **Attention since:** 2026-10-18T12:41:17Z

**Summary**

Adds skip-vote UI for the new Party 'Votes Required to Skip' setting: guest Skip button shows N/M and disables after voting, dashboard shows a Skip N/M badge on the current track. Code matches the response contract of server PR #7081 (skipped/vote_counted/votes/votes_required, extra_attributes.party_skip_votes) and is clean, tested and Tailwind/lucide/en.json compliant. Copilot's latest review on head recommends approval. Dependency: server PR music-assistant/server#7081 is still OPEN; merging this first would make every skip on the current server show the 'already voted' toast (vote_counted is undefined), so merge after (or together with) the server PR. Branch is behind main.

**Next move:** No maintainer review yet; author addressed all Copilot feedback. Question for maintainer: merge only after server#7081 (still open) lands, since this PR depends on its party/skip response fields.

**Copilot** (on head: true, blocking: False): Latest Copilot review (b59269b, head) says 'Approval recommended', no open issues. Earlier findings (reset vote marker on track change; reset after Party plugin reload; Tailwind for new badge CSS) were addressed in 0f4dba3 and b59269b.

**Claude review**

- **minor**: Skip-vote state could live in a composable ([src/views/PartyGuestView.vue:433](https://github.com/music-assistant/frontend/blob/b59269be5448f640dfbab121289b4a72f35fff75/src/views/PartyGuestView.vue#L433)). PartyGuestView.vue is already ~670 lines, well past the 300-400 line guideline, and this adds another block of skip-vote state (refs, two watchers, computed). Moving skipVotes/skipVotesRequired/hasVotedToSkip into a small composable would keep the view leaner; not blocking.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Small optional thing: PartyGuestView.vue is already well over the 300-400 line guideline, and the new skip-vote state (skipVotes, the voted-item marker and its two watchers) is a nicely self-contained block. Pulling it into a small composable such as useSkipVotes would keep the view leaner. Happy for this to be a follow-up.
````

</details>

<details><summary>[frontend#3015 Add listing counts and seeded random sorting](https://github.com/music-assistant/frontend/pull/3015) `XL` · ready to merge · needs maintainer attention</summary>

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

<details><summary>[frontend#3016 Give collection pages the detail page hero](https://github.com/music-assistant/frontend/pull/3016) `M` · ready to merge · needs maintainer attention</summary>

**Author:** fmunkes · **CI:** green · **Mergeable:** behind · **Head:** `a0525788` · **Attention since:** 2026-10-18T19:24:19Z

**Summary**

Replaces InfoHeader on audiobook collection pages with a new CollectionHero built on the shared DetailHero, DetailHeroFacts and DetailHeroPlayButton. It shows stacked covers, a blurred first-cover backdrop, authors and narrators, and a 'Collection · N audiobooks · duration' facts line. Uses Tailwind and lucide, adds one en.json key, and follows the PlaylistDetails listing pattern. The snapshot fetch passes limit 0, which the server treats as returning all items, so the stats are complete. The test edit only swaps the mocked component name. No issues found.

**Next move:** Opened by maintainer fmunkes, not reviewed by any other Team member yet; waiting on a maintainer review and merge (branch is behind main).

**Copilot** (on head: true, blocking: False): One COMMENTED overview review on head a0525788: 'Approval recommended', no open issues, no inline comments.

**Claude review**

No findings.

</details>

<details><summary>[frontend#3010 Automate frontend backports for the stable server release](https://github.com/music-assistant/frontend/pull/3010) `L` · ready to merge · needs maintainer attention</summary>

**Author:** marcelveldt · **CI:** green · **Mergeable:** behind · **Head:** `3746f956` · **Attention since:** 2026-10-18T19:45:31Z

**Summary**

CI-only PR by maintainer marcelveldt that automates frontend .post backports for the stable server channel. It adds backport-to-stable.yml (cherry-pick -x labeled main PRs into a collected backport/<pin>.postN PR, reset stable to the server's stable pin), stable-release.yml (merging the backport PR dispatches release.yml on stable), branch checks, notes and make_latest handling in release.yml, a release-notes script and a README section. It mirrors the server's backport flow. I found no correctness or security issues: no PR code runs under pull_request_target, titles go through env, and the flow is idempotent on re-runs. Copilot's last review on head has no open issues. The author answered the earlier race-condition findings and they are realistic to waive.

**Next move:** The maintainer author answered every Copilot thread and pushed the head commit. It is waiting on a second maintainer's review and merge, and the branch is behind main.

**Copilot** (on head: true, blocking: False): Copilot reviewed 3 times. Its latest review on head 3746f956 says 'No open issues' and only suggests end-to-end maintainer validation of the privileged stable reset and the cross-repo publishing. Its earlier findings were either fixed (merged backport PRs now count toward version allocation, re-adding the label repairs the PR) or waived by the author as unrealistic races: stable moving between merge and dispatch, a backport PR merging mid-run, a server X.Y.0 landing during a ~15 min release.

**Claude review**

- **minor**: Nothing enforces 'Rebase and merge' on the backport PR ([.github/workflows/stable-release.yml:17](https://github.com/music-assistant/frontend/blob/3746f956343a63aeb9b8b63c5943edd1c869c0e5/.github/workflows/stable-release.yml#L17)). The release notes script and the 'already on stable' check depend on the cherry-pick trailers and '(#N)' subjects that a rebase merge keeps. If someone squash-merges the backport PR with a description-based commit message, the release still dispatches, but the notes list no fixes. The PR body tells people to rebase, so this is low risk. Turning off squash merges on `stable`, or a short note in the dispatch step, would close the gap.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Small thing: the .post notes and the 'already on stable' check rely on the backport PR being merged with Rebase and merge. A squash merge would still release, but the notes could end up with no fixes listed. Maybe allow only rebase merges on `stable` in the branch settings so nobody can pick the wrong button.
````

</details>

<details><summary>[server#7101 [Backport to stable] 2.10.8](https://github.com/music-assistant/server/pull/7101) `XL` `waiting for Copilot` · ready to merge · needs maintainer attention</summary>

**Author:** github-actions[bot] · **Head:** `a363faeb` · **Attention since:** 2026-10-19T06:40:36Z · **Mergeable:** unstable

**Summary**

Backport of four stable fixes (Tidal #7090, Spotify #7098, Sendspin Cast launch #7074 and queue position #7022). Whole diff read; it is a faithful backport (commits and per-file stats match). 2 minors, inherited from the originals. No existing tests edited.

**Next move:** A maintainer review and merge.

**Copilot:** No Copilot review on the head yet.

**Claude review** (0 critical, 0 problems, 2 minor)

1. **minor**, [music_assistant/providers/sendspin/player.py:2216](https://github.com/music-assistant/server/blob/a363faebcdfdd0f9e0d308bf51a4406acd7c1b3c/music_assistant/providers/sendspin/player.py#L2216): Private method docstring with parameter list. _wait_for_cast_app is private but has a multi-line docstring with :param/:return: lines, against the project convention of one-line docstrings for private methods. Inherited from the original commit.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Small style nit, not for this backport: `_wait_for_cast_app` is private, so a one-line docstring without the :param/:return list would match our convention. Fine to leave here since this mirrors the dev commit.
````

2. **minor**, [music_assistant/providers/sendspin/player.py:1318](https://github.com/music-assistant/server/blob/a363faebcdfdd0f9e0d308bf51a4406acd7c1b3c/music_assistant/providers/sendspin/player.py#L1318): Long explanatory comment block on class attributes. The four-line comment above _play_generation explains internals of the group-stop handling that is already commented at the usage sites. Inherited from the original commit.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Minor: the comment above `_play_generation` is quite long and repeats what the comments at the call sites say. Could be one or two lines. Not blocking for a backport.
````

</details>

<details><summary>[server#7081 Party: add configurable number of votes required to skip a song](https://github.com/music-assistant/server/pull/7081) `L` · ready to merge · needs maintainer attention</summary>

**Author:** martinbuergi · **CI:** green · **Mergeable:** blocked · **Head:** `33c048aa` · **Attention since:** 2026-10-19T08:22:18Z

**Summary**

Adds a 'Votes Required to Skip' setting (1-50, default 1) to the Party plugin. party/skip now records one vote per guest token for the current queue item, skips once the threshold is reached, and shows the tally on the item as extra_attributes['party_skip_votes'].
The vote logic holds up: it checks player access, re-checks the target item under the player's playback lock (which is re-entrant, so next() does not deadlock), resets votes on track change via QUEUE_UPDATED, and cleans up stale tallies on load and unload. It has good test coverage, and the default keeps current behaviour, so no migration is needed.
Findings are minor docstring style only. Open maintainer question: the author acknowledges a tiny race where a natural track end between the check and next() could skip the following song. Fixing it would need a conditional skip in the queue controller core, and the author offers to add one. Copilot flags the same point for a maintainer decision.

**Next move:** The author fixed every Copilot finding and pushed 33c048a. Copilot is clean on head and no maintainer has reviewed yet. A maintainer needs to decide whether the remaining natural-track-end race is acceptable or needs a conditional skip in the queue controller.

**Copilot** (on head: true, blocking: False): The latest Copilot review (33c048aa = head) reports no open issues. Every earlier CRITICAL/PROBLEM thread is resolved by the author's fixes: re-checking the queue under the lock, resetting votes on track change, the player access check, signalling items_changed when the tally is removed, the item-id target under the playback lock, and stale tally cleanup. Copilot marks the PR 'Needs a closer look' only because the acknowledged race with natural track transitions needs a maintainer's decision.

**Claude review**

- **minor**: Private-method docstrings too long ([music_assistant/providers/party/__init__.py:1112](https://github.com/music-assistant/server/blob/33c048aa29a9d883f135f5a3a08389253a9acc35/music_assistant/providers/party/__init__.py#L1112)). _get_voter_id, _get_playing_item, _on_queue_updated and _remove_stale_skip_tally have multi-line docstrings with :param: lists, and some explain internals (shared guest user and per-guest tokens, cache restore). Project style for private methods is a single-line docstring; move any needed explanation into a short inline comment.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Small style nit: the new private helpers (`_get_voter_id`, `_get_playing_item`, `_on_queue_updated`, `_remove_stale_skip_tally`) have multi-line docstrings with param lists. We keep private-method docstrings to one line, so could you shorten them and move the why (per-guest tokens, tallies restored from the cache) into a short inline comment where it's really needed?
````

</details>

<details><summary>[server#7031 Add a command to move a track within a playlist](https://github.com/music-assistant/server/pull/7031) `L` · almost ready · needs maintainer attention</summary>

**Author:** pcc0x · **CI:** green · **Mergeable:** blocked · **Head:** `bd3f6c18` · **Attention since:** 2026-10-19T10:11:16Z

**Summary**

Adds music/playlists/move_playlist_track (awaited, LIBRARY_WRITE, same edit-rights/editable/feature checks as remove) plus MusicProvider.move_playlist_track behind PLAYLIST_TRACKS_MOVE, implemented for builtin M3U playlists under the playlist lock, with API_SCHEMA_VERSION 98->99. The models enum is present in the pinned models 1.1.225. Core logic is clean and well tested. The one real issue: after each move the controller force-refreshes every page of the provider playlist, which add/remove don't do. Builtin doesn't need it (its cache is keyed on file mtime), and streaming providers will get a full API re-read on every drag.

**Next move:** Author addressed Copilot's only finding and rebased; no maintainer has reviewed yet.

**Copilot** (on head: true, blocking: False): Copilot's first review (277bedf5) flagged one medium issue: API_SCHEMA_VERSION was not bumped. The author bumped it to 99 and rebased. Copilot's latest review on head bd3f6c18 says 'Approval recommended, no open issues'.

**Claude review**

- **problem**: Forced full re-read of the provider playlist after every move ([music_assistant/controllers/music/media/playlists.py:531](https://github.com/music-assistant/server/blob/bd3f6c189e68955cca51ff031d3635b797d270f6/music_assistant/controllers/music/media/playlists.py#L531)). _refresh_provider_playlist_tracks re-fetches every page with the cache bypassed after each move. Builtin, the only implementer, already invalidates its own playlist cache through the file-mtime checksum, so here it just re-reads and resolves the whole M3U again. Once a streaming provider gets the feature, every drag in the UI turns into a full paginated API re-read. add/remove rely on _request_metadata_refresh plus the provider's own cache invalidation, and a move should do the same (KISS, and the server CLAUDE.md asks not to re-fetch from service APIs without need).

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Could you drop `_refresh_provider_playlist_tracks`? The builtin provider already keys its playlist-tracks cache on the file mtime, so the forced re-read only repeats work, and for streaming providers it would re-fetch every page from their API on every drag. Add and remove just call `_request_metadata_refresh` and leave cache invalidation to the provider. A provider that adds move support later can invalidate its own cache in `move_playlist_track`.
````

Suggested fix:

```diff
@@ async def move_playlist_track(
         await provider.move_playlist_track(playlist_prov_item_id, from_position, to_position)
-        await self._refresh_provider_playlist_tracks(playlist_prov_item_id, provider.instance_id)
         await self._request_metadata_refresh(playlist)
(and drop _refresh_provider_playlist_tracks plus the page/bypass assertions in tests/controllers/music/test_playlist_move.py)
```

- **minor**: Private-method docstring with a parameter list ([music_assistant/controllers/music/media/playlists.py:2097](https://github.com/music-assistant/server/blob/bd3f6c189e68955cca51ff031d3635b797d270f6/music_assistant/controllers/music/media/playlists.py#L2097)). Per the project docstring guidance, private methods get a one-line docstring without :param: lists. This goes away if the method is removed as suggested above.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Small style nit: private helpers here get a one-line docstring without `:param:` entries. This goes away anyway if the refresh helper is dropped.
````

Prompt for a new Claude Code session:

````
Repo music-assistant/server, PR #7031 (branch playlist-move-track on fork pcc0x/server, targets dev). In music_assistant/controllers/music/media/playlists.py, move_playlist_track (around line 531) calls self._refresh_provider_playlist_tracks(...) after provider.move_playlist_track, which force-refreshes every page of the provider playlist. Remove that call and delete the _refresh_provider_playlist_tracks private method (around line 2093); keep `await self._request_metadata_refresh(playlist)`, matching how remove_playlist_tracks works. The builtin provider already invalidates its playlist-tracks cache through the M3U file mtime checksum. In tests/controllers/music/test_playlist_move.py, remove the bypass_seen/get_playlist_tracks page assertions and the related mock setup in _provider() and in test_move_to_the_same_position_changes_nothing, and drop the now unused BYPASS_CACHE import. Keep the remaining assertions (provider called, MEDIA_ITEM_UPDATED signalled, last_refresh None). Verify with: pytest tests/controllers/music/test_playlist_move.py tests/providers/builtin/test_playlist_move.py tests/integration/test_playlist_move_e2e.py (the e2e test must still show the new order) and pre-commit run --all-files.
````

</details>

<details><summary>[server#5700 Add statistics API for play history](https://github.com/music-assistant/server/pull/5700) `XL` · ready to merge · needs maintainer attention</summary>

**Author:** dmoo500 · **CI:** green · **Mergeable:** blocked · **Head:** `c7dc2a5c` · **Attention since:** 2026-10-19T14:59:32Z

**Summary**

Adds a new statistics core controller (top items, genre/artist/decade distribution, plays over time, heatmap, listening time, play history, play count) built on the existing play_history table, with user- and generation-scoped caching, MCP read-only policy, an API_SCHEMA_VERSION bump, and merge handling that moves play_history rows and embedded artist credits to the surviving library item. No schema change, and the existing play_history indexes cover the queries. I found no blocking issues in group 0, only minor KISS and comment points. One policy question for a maintainer: the endpoints deliberately ignore per-user provider visibility (visible_music_sources/provider_filter), while music/recently_played_items applies it. MarvinSchenkel's only request (split the controller) was done in the head commit.

**Next move:** MarvinSchenkel asked for the controller to be split. The author pushed the split (c7dc2a5c), replied, and CI plus Copilot are green on head, so this waits on maintainer re-review and approval.

**Copilot** (on head: true, blocking: False): Copilot reviewed head c7dc2a5c twice (15:19 and 15:24 on 2026-10-19), both 'Approval recommended, No open issues'. Its many earlier [CRITICAL] threads (cross-user user_id param, merge history preservation, artist credit dedup, granularity/group_by validation, etc.) were fixed or answered. Two old provider_filter CRITICALs were answered with 'intentional, history ignores provider_filter', not changed; see the maintainer question.

**Claude review**

- **minor**: Statistics ignore per-user provider visibility (maintainer decision) ([music_assistant/controllers/statistics/history.py:101](https://github.com/music-assistant/server/blob/c7dc2a5cce46a453e1233b090b28571bb70f70c6/music_assistant/controllers/statistics/history.py#L101)). music/recently_played_items limits results to sources the user can see (visible_music_sources), but every statistics endpoint returns all of the user's own history, including items from sources an admin has since hidden from that user. The author says this is on purpose (history should outlive provider access). Only the user's own plays are exposed, but a maintainer should confirm this fits the provider-access model.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Question for the maintainers more than a fix request: the statistics endpoints return the user's full history even for sources an admin has since hidden from them, while music/recently_played_items applies visible_music_sources. Is that the intended behaviour for provider access, or should history from hidden sources be dropped here too?
````

- **minor**: top_items(ARTIST) duplicates artist_distribution ([music_assistant/controllers/statistics/rankings.py:70](https://github.com/music-assistant/server/blob/c7dc2a5cce46a453e1233b090b28571bb70f70c6/music_assistant/controllers/statistics/rankings.py#L70)). The ARTIST branch of get_top_items runs the same TRACK_ARTISTS_CTE aggregation as get_artist_distribution, and both build the same TopItemResult/ItemMapping list with duplicated image parsing. Two commands now return identical data from two copies of the code.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

get_top_items(MediaType.ARTIST) and get_artist_distribution run the same query and build the same TopItemResult list. Could one delegate to the other, or could artist_distribution be dropped in favour of top_items, so there is only one copy to maintain?
````

- **minor**: Two implementations of each time bucketing (UTC SQL vs local Python) ([music_assistant/controllers/statistics/time_series.py:73](https://github.com/music-assistant/server/blob/c7dc2a5cce46a453e1233b090b28571bb70f70c6/music_assistant/controllers/statistics/time_series.py#L73)). plays_over_time and listening_activity each have a SQL path for UTC and a Python path for every other timezone. The Python path also handles UTC (ZoneInfo('UTC')), so keeping both doubles the logic that has to stay consistent, for example the Monday-based week calculation.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

plays_over_time and listening_activity bucket in SQL for UTC and in Python for every other timezone. The Python path handles UTC just as well, so using it alone would remove the duplicated week/weekday logic. Worth simplifying unless the SQL path is measurably faster.
````

- **minor**: Single-use helpers and a removed existing comment in mark_item_played ([music_assistant/controllers/music/controller.py:1998](https://github.com/music-assistant/server/blob/c7dc2a5cce46a453e1233b090b28571bb70f70c6/music_assistant/controllers/music/controller.py#L1998)). _get_playlog_user_ids and _commit_playlog_updates each wrap two lines and have one caller, and moving the code dropped the existing NOTE that a report without a user updates the playlog for all users. That is unneeded churn in a hot path.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Small one: _get_playlog_user_ids and _commit_playlog_updates each have a single caller and wrap two lines, and moving the code dropped the existing NOTE about updating every user when no user is known. Could you inline them and keep that comment?
````

- **minor**: Comments that restate the code ([music_assistant/controllers/statistics/base.py:98](https://github.com/music-assistant/server/blob/c7dc2a5cce46a453e1233b090b28571bb70f70c6/music_assistant/controllers/statistics/base.py#L98)). Comments like '# 7 days ago', '# 30 days ago', '# Beginning of time (0)' (base.py), '# Parse image from DB and convert to MediaItemImage object' (rankings.py:146) and '# SQLite date formatting based on granularity' (time_series.py:63) only restate the next line.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Minor style point: a few comments only restate the next line ('# 7 days ago', '# Beginning of time (0)', '# Parse image from DB...', '# SQLite date formatting...'). Per AGENTS.md they can go.
````

- **minor**: Statistics registered as a configurable core controller with no settings of its own ([music_assistant/constants.py:357](https://github.com/music-assistant/server/blob/c7dc2a5cce46a453e1233b090b28571bb70f70c6/music_assistant/constants.py#L357)). Adding 'statistics' to CONFIGURABLE_CORE_CONTROLLERS gives it a core settings page, but the controller defines no config entries, so the page only shows the default log-level entry. Dashboard and diagnostics are not registered this way.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Is it intentional to add statistics to CONFIGURABLE_CORE_CONTROLLERS? It has no config entries of its own, so users get a settings page that only holds the log level, which the dashboard and diagnostics controllers don't have either.
````

- **minor**: Repeated get_current_user patch boilerplate ([tests/controllers/statistics/test_controller.py:84](https://github.com/music-assistant/server/blob/c7dc2a5cce46a453e1233b090b28571bb70f70c6/tests/controllers/statistics/test_controller.py#L84)). The same `patch("music_assistant.controllers.webserver.helpers.auth_middleware.get_current_user", return_value=user)` block appears about 30 times, which inflates the file to almost 1400 lines. A small helper context manager or fixture would make the tests much shorter and easier to read.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The `get_current_user` patch is repeated about 30 times in this file. Could you pull it into a small helper (e.g. `def as_user(user): return patch(..., return_value=user)`) or a fixture? That would cut a lot of noise from an already long test module.
````

- **minor**: Tests depend on private controller internals ([tests/controllers/statistics/test_controller.py:1257](https://github.com/music-assistant/server/blob/c7dc2a5cce46a453e1233b090b28571bb70f70c6/tests/controllers/statistics/test_controller.py#L1257)). test_statistics_cache_global_invalidation_rotates_all_user_keys asserts on `mass.statistics._statistics_user_cache_generations`, and test_today_cutoff_uses_local_midnight (line 955) calls `_get_period_cutoff` directly. Any internal refactor will break these tests even when behaviour stays the same. Asserting through the public API (cached value recomputed after invalidation) is enough.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

A couple of tests assert on private state (`_statistics_user_cache_generations`, `_get_period_cutoff`). The cache test already proves the behaviour through `cached_value` recomputing, so the generation-dict assertions could go. That way an internal refactor won't break the tests while the behaviour stays the same.
````

- **minor**: Test name/docstring describe refactor history ([tests/controllers/statistics/test_controller.py:31](https://github.com/music-assistant/server/blob/c7dc2a5cce46a453e1233b090b28571bb70f70c6/tests/controllers/statistics/test_controller.py#L31)). `test_statistics_api_registration_is_unchanged` with the docstring "All statistics mixins retain their registered commands..." describes a past refactor, not the current contract, which is odd for an API this PR adds new. Something like `test_statistics_api_registration` with a docstring that states what is registered fits the comment-style guidelines better.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Small naming nit: `test_statistics_api_registration_is_unchanged` and its "retain" docstring read like history from an earlier refactor, but this API is new in this PR. Maybe rename it to `test_statistics_api_registration` and describe the expected commands and scopes instead.
````

- **minor**: Result-cap constant used to mean DB default limit ([tests/controllers/statistics/test_controller.py:1349](https://github.com/music-assistant/server/blob/c7dc2a5cce46a453e1233b090b28571bb70f70c6/tests/controllers/statistics/test_controller.py#L1349)). The test checks that played_item_ids is not truncated to the database helper's 500-row default, but it builds the data set from `MAX_STATISTICS_RESULT_LIMIT + 1`. Both values happen to be 500 today. If the cap changes, the test quietly stops covering what it was written for.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

This test is about the DB helper's 500-row default, but it sizes its data with `MAX_STATISTICS_RESULT_LIMIT + 1`, which only works because both are 500 right now. A local `DB_DEFAULT_LIMIT = 500` (or the helper's own default, if it's exposed) would keep the test meaningful if the cap ever changes.
````

</details>

<details><summary>[server#7064 Add Subsonic API plugin provider](https://github.com/music-assistant/server/pull/7064) `XL` `waiting for Copilot` · almost ready · waiting for author</summary>

**Author:** ndreno · **CI:** green · **Mergeable:** blocked · **Head:** `aecababc`

**Summary**

Adds an experimental subsonic_server plugin that serves the (Open)Subsonic API on /rest/* (browse, favorites, playlists, jukebox on an MA player; no stream/download, so it stays within the usage policy), plus a small core PlaylistController.edit_playlist_tracks that removes and adds right away. Auth uses a per-user app password derived by HMAC from a secret kept encrypted in setup data. Only USERS_MANAGE callers see other users' passwords. Each request sets the current user and checks scopes itself. The author's last 4 commits address all 17 Copilot findings from cb9910bc: access filters, player access, the jukebox lock, paging, error translation and bulk playlist edits. Remaining: library.py runs its own SQL against the library DB and repeats the visibility rules, and setGain skips the players.control scope.

**Next move:** OzGav asked the author five product questions on 2026-10-20 (audience, value over MA apps, single speaker, client expectations, jukebox-only), so the next move is the author's. Copilot has not re-run on head.

**Copilot** (on head: false, blocking: False): There is one Copilot review, on cb9910bc (head is aecababc). It was 'Changes recommended' with 17 findings, 8 high: password reveal without USERS_MANAGE, private playlist cover art, missing source filters in getArtists/byYear, missing player access in the jukebox, buffered-item delete, jukebox races and index misalignment, error translation, 500-item caps, raw-relation counts, playlist iteration and concurrency, one-by-one playlist mutations. Each one is addressed in the later commits a3adea85/0e4f5cb1/aed0fde3/818d7ee4 (I checked them against the head code). Copilot has not re-reviewed the head. A github-actions critical-gate comment had converted the PR to draft. The PR is no longer a draft, so the author marked it ready after the fixes.

**Claude review**

- **problem**: Provider runs raw SQL on the library DB and repeats the controllers' visibility rules ([music_assistant/providers/subsonic_server/library.py:25](https://github.com/music-assistant/server/blob/aecababcba6bc17b41483eed4dca2e6d12070e51/music_assistant/providers/subsonic_server/library.py#L25)). album_track_stats and artist_album_counts build their own queries on album_tracks/album_artists/provider_mappings through mass.music.database. _visible_conditions copies the source-visibility and in_library rules that the media controllers own. Project standards say providers must not touch the database directly. This also matters for security: if core visibility rules change, this copy silently drifts and the counts can leak hidden-source data again.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

library.py builds raw SQL on the library tables and repeats the controllers' source-visibility rules in `_visible_conditions`. Providers are supposed to go through the controller API, not the database. A copy of the access rules is also easy to miss when the core rules change. Could these two batch counts move into the album and artist controllers (next to `get_library_artist_albums` / `get_library_album_tracks`) so the plugin just calls them?
````

Suggested fix:

```diff
Move both aggregates into the core controllers, e.g. AlbumsController.get_library_track_stats(album_ids) and ArtistsController.get_library_album_counts(artist_ids), built on the controllers' own visibility/listing filters (as get_library_artist_albums and get_library_album_tracks already do). Then call those from browse.py and drop the raw SQL and _visible_conditions from the plugin.
```

- **minor**: setGain changes volume without checking players.control ([music_assistant/providers/subsonic_server/jukebox.py:124](https://github.com/music-assistant/server/blob/aecababcba6bc17b41483eed4dca2e6d12070e51/music_assistant/providers/subsonic_server/jukebox.py#L124)). The jukebox only checks queues.control, but setGain calls players.cmd_volume_set, which needs players.control (players/cmd/volume_set). A custom role with queues.control and without players.control could still change the speaker's volume through Subsonic.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

`setGain` ends up in `players.cmd_volume_set`, which needs `players.control` on the regular API, but the jukebox only checks `queues.control`. That only matters for a custom role that has one scope and not the other, but since this route does its own scope checks it would be good to match the API. A `has_scope(request.user, Scope.PLAYERS_CONTROL)` check in the `setGain` branch would do it.
````

- **minor**: Naive-datetime assertion only checks truthiness ([tests/providers/subsonic_server/test_mappers.py:158](https://github.com/music-assistant/server/blob/aecababcba6bc17b41483eed4dca2e6d12070e51/tests/providers/subsonic_server/test_mappers.py#L158)). The `== "2026-10-16T15:12:06Z"` part comes after the `# noqa: DTZ001` comment, so it is commented out. The assert passes for any non-empty string and never checks that naive datetimes are treated as UTC.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Small one in `test_iso_timestamp`: the expected value ended up after the `# noqa` comment, so this line only checks that the result is truthy. Moving the naive datetime into its own variable (with the noqa there) and comparing against `"2026-10-16T15:12:06Z"` makes the naive-as-UTC case tested.
````

Prompt for a new Claude Code session:

````
Repo music-assistant/server, PR #7064 (branch `subsonic-server` from contributor ndreno, base `dev`). Read CLAUDE.md/AGENTS.md first. Two fixes: (1) music_assistant/providers/subsonic_server/library.py has `album_track_stats` and `artist_album_counts`, which run raw SQL through `mass.music.database.get_rows_from_query`, and `_visible_conditions`, which re-implements the source-visibility rules. Providers must not touch the DB directly. Add caller-scoped batch methods to the core controllers instead, e.g. `AlbumsController.get_library_track_stats(album_ids) -> dict[str, tuple[int, int]]` (visible library track count and duration per album, matching what `get_library_album_tracks` lists for the current user) and `ArtistsController.get_library_album_counts(artist_ids) -> dict[str, int]` (matching `get_library_artist_albums`: in-library albums on sources visible to the current user). Reuse the controllers' existing visibility helpers (visible_music_sources / listing_filter). Switch browse.py to them, remove the SQL helpers from library.py (keep collect_pages), and move the tests from tests/providers/subsonic_server/test_library.py to controller tests under tests/controllers/music/. (2) In music_assistant/providers/subsonic_server/jukebox.py `_run_action`, the `setGain` branch must check `has_scope(request.user, Scope.PLAYERS_CONTROL)` and raise `SubsonicError(ErrorCode.NOT_AUTHORIZED, ...)` otherwise, because players/cmd/volume_set requires that scope. Add a test in tests/providers/subsonic_server/test_jukebox.py. Run `pytest tests/providers/subsonic_server tests/controllers/music -n auto --dist loadfile` and `pre-commit run --all-files`. Use Sphinx-style docstrings, and put private methods at the bottom of the file.
````

</details>

<details><summary>[client#316 Add typed listing support to the Python client](https://github.com/music-assistant/client/pull/316) `XL` · almost ready · needs maintainer attention</summary>

**Author:** dmoo500 · **CI:** green · **Mergeable:** clean · **Head:** `305d4f17` · **Attention since:** 2026-10-19T15:23:09Z

**Summary**

Adds typed sort_field/sort_direction, search/paging and random_seed to the Python client's listing methods, plus music/sort_options discovery, get_library_genres/genre_tracks/genre_albums and typed play_media sorting. Each option is gated with a named schema constant and the max is taken per call. All new params are keyword-only, so existing positional calls still work, and the server ignores None/unknown args. The author fixed all three of Marvin's change requests in 305d4f1 (moved to pytest, max-based schema helper with a named 35 constant, in_library_only deprecated and no longer forwarded). Copilot recommends approval on head and CI is green. Only remaining step: Marvin's re-review.

**Next move:** The author pushed 305d4f1 and replied to all three of Marvin's change requests (pytest conversion, max-based schema helper, in_library_only deprecation). It needs Marvin's re-review to clear CHANGES_REQUESTED.

**Copilot** (on head: true, blocking: False): The latest Copilot review on head 305d4f1 is 'Approval recommended' with no open issues. Earlier rounds flagged schema gates that rejected compatible servers (similar_tracks limit, genre sorting/paging, provider_filter, sort-options per listing type) and a play_media sort_by/direction mix, and the author fixed each one in later commits.

**Claude review**

- **minor**: New keyword params mostly undocumented ([music_assistant_client/music.py:483](https://github.com/music-assistant/client/blob/305d4f17068e874bdb2bd81408d882212c793078/music_assistant_client/music.py#L483)). Most extended methods (artist/album/playlist tracks, versions, browse, similar_tracks, podcast episodes, genre listings) add 6-9 keyword args without :param entries. Only the library listings and in_library_only got docstring lines. Non-blocking.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Small one: most of the extended methods add several new keyword args (search, sort_field, sort_direction, limit, offset, random_seed, favorite...) without :param lines. Could you add short :param entries, at least on the container listings, so the public API is self-describing? Not blocking.
````

Prompt for a new Claude Code session:

````
Optional, non-blocking. Repo music-assistant/client, PR #316, branch feat/listing-contract-client (fork of dmoo500). In music_assistant_client/music.py, add short Sphinx-style :param entries for the new keyword-only args (search, sort_field, sort_direction, limit, offset, random_seed, favorite, provider_filter, album_types, fully_played, exclude_item_id, allow_dynamic_tracks, strict_provider_instance, player_id, preferred_provider_instances) on the methods that gained them, using the multi-line docstring format with the summary on the line after the opening quotes. Docs only, no behavior change. Test with `python -m pytest` and `SKIP=no-commit-to-branch pre-commit run --all-files`. The main blocker is Marvin's re-review, not this.
````

</details>

<details><summary>[server#7082 Limit Tidal to one concurrent stream per account](https://github.com/music-assistant/server/pull/7082) `M` `backport` · ready to merge · needs maintainer attention</summary>

**Author:** jozefKruszynski (maintainer) · **CI:** green · **Merge:** clean, 42 commits behind dev · **Head:** `cba9df6b` · **Attention since:** 2026-10-20T04:08:07Z (marked ready again after the critical gate had made it a draft); waits on MarvinSchenkel's re-review and approval.

**Summary**

This PR sets Tidal's max_concurrent_streams to 1 and makes setup and reconfigure refuse an account that another Tidal instance already holds, the same as Spotify's _account_in_use. I read the whole diff (7 files). Tests cover setup, reconfigure, a different account, a missing stored id and the stream limit.
Copilot's one new CRITICAL (cross-user filtering) does not hold: only CONFIG_PROVIDERS_WRITE users can run this flow, and they get the unfiltered config list. The author has already replied to say so.
The only Claude finding is an optional docstring nit. CI is green on the head, it merges cleanly onto dev (42 commits behind), and no maintainer has CHANGES_REQUESTED.
Next move: MarvinSchenkel re-reviews and approves. Someone should also resolve the answered Copilot thread so the critical-gate does not convert it to a draft again.

**Copilot** (on head: true, blocking: false): {"on_head": true, "blocking": false, "review": "COMMENTED on cba9df6b at 2026-10-19T22:10:02Z, 'Changes recommended', 1 open issue", "findings": [{"file": "music_assistant/providers/tidal/setup_flow.py", "line": 92, "copilot_severity": "CRITICAL", "summary": "get_provider_configs() hides other members' private sources, so setup or reconfigure could accept an account that a hidden Tidal instance already holds.", "assessment": "Not realistic, and the author's rebuttal holds. Tidal's manifest has no self_service flag, so _check_provider_setup_permission (controllers/config/providers.py:913-928) refuses setup for anyone without CONFIG_PROVIDERS_WRITE. Reconfigure applies the same check for non-self-service providers (flows.py:243). A caller with CONFIG_PROVIDERS_WRITE gets manages_all_sources=True, so _visible_sources_for_caller returns None and the list is unfiltered. An internal caller (no

**Claude review** (0 critical, 0 problems, 1 minor)

1. minor, [music_assistant/providers/tidal/setup_flow.py:81](https://github.com/music-assistant/server/pull/7082/files): The private helper _account_in_use has a multi-line docstring with a :param list. Our triage style asks private helpers to keep a one-line docstring. It copies Spotify's identical helper, so this is optional.

```
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Tiny style nit, optional: `_account_in_use` is a private helper, so a one-line docstring is enough here. Something like "Return whether another Tidal instance already holds this account." works. No need to hold the merge for it.
```

</details>

<details><summary>[server#6802 Allow impersonation on item reads and recommendations](https://github.com/music-assistant/server/pull/6802) `XL` `waiting for Copilot` · ready to merge · needs maintainer attention</summary>

**Author:** fmunkes · **CI:** green · **Mergeable:** blocked · **Head:** `49deb904` · **Attention since:** 2026-10-19T16:42:05Z

**Summary**

Lets HA impersonate a user on item reads, artist/album/playlist/podcast listings and recommendations, with every provider lookup going through new get_visible_provider/resolve_visible_provider (hidden source -> InsufficientPermissions, own account preferred over shared), visibility-aware library lookups, per-user single-flight keys and per-user listing/sonic_similarity caches. Metadata refresh runs under a new system_auth_context. I read the whole diff (all 39 files). I found no correctness or security problems: all ~25 Copilot findings and Marvin's 3 findings (match_provider crash on hidden mappings, track album on hidden sources, the down-account hard failure in _select_provider_id) are fixed with tests. Behaviour changes worth knowing: listings for an unloaded provider now raise ProviderUnavailableError instead of returning [], and API_SCHEMA_VERSION is not bumped here. The author has put the stack's bump in #6809, so the two PRs need to merge together.

**Next move:** The author (fmunkes) pushed 49deb904 and replied that all three of Marvin's review points are fixed and dev is merged in. It is waiting on Marvin's re-review and merge, in coordination with the rest of the stack (#6809 carries the schema bump).

**Copilot** (on head: false, blocking: False): Latest Copilot review is on 3ae0633d, one commit before head 49deb904. Its overview reads 'Needs a closer look' with 0 open findings, plus a generic note that the cross-user authorization, cache isolation and elevated metadata refresh need a final human security review. Every earlier Copilot finding (about 25 CRITICAL/PROBLEM: library fallbacks on hidden sources, single-flight keys by user and role, domain fallback to other accounts, cache contamination across accounts, owner-first account choice, the schema bump) was answered with a fix commit and test, except two the author argued: the in-flight window on source revocation, and hidden mappings on library items being pre-existing on dev. The head commit only changes _select_provider_id, to address Marvin's comment.

**Claude review**

- **minor**: Edited assertion codifies an unrealistic mock state ([tests/helpers/test_provider_access.py:415](https://github.com/music-assistant/server/blob/49deb9041ea65af6c2dcb4f557125abcde2d20b0/tests/helpers/test_provider_access.py#L415)). In the 'an unavailable account resolves to another account' block the old assertion (OWNER -> None) was flipped to OWNER -> mine. That only passes because the mocked get_provider_instances ignores availability; the real one drops the unavailable 'mine', so the real code returns None here. No production regression, but the test now documents behaviour that cannot happen.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Small test nit: in the 'unavailable account' block of test_visible_provider_checks_the_account_that_serves, OWNER now gets `mine` back only because the mocked get_provider_instances ignores availability. With the real mass the unavailable account is filtered out and the result is None. Could you set `mine.available = False` and have the mock filter on it, so the assertion matches what really happens?
````

- **minor**: Param list added to a private method docstring ([music_assistant/providers/sonic_similarity/provider.py:489](https://github.com/music-assistant/server/blob/49deb9041ea65af6c2dcb4f557125abcde2d20b0/music_assistant/providers/sonic_similarity/provider.py#L489)). _get_inspired_recommendations is private; the project style keeps private docstrings to one line without :param: lists. The cache-key reasoning would fit better as a short inline comment at the call site.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Style nit: `_get_inspired_recommendations` is private, so the new `:param user_id:` / `:param sources:` entries go beyond the one-line docstring we keep for private methods. A one-line inline comment at the call site ('user and sources are part of the cache key') would carry the same information.
````

</details>

<details><summary>[server#6809 Allow impersonation on playlist edits, queue commands and lyrics](https://github.com/music-assistant/server/pull/6809) `L` `waiting for Copilot` · ready to merge · needs maintainer attention</summary>

**Author:** fmunkes · **CI:** green · **Mergeable:** blocked · **Head:** `1c8b81da` · **Attention since:** 2026-10-19T16:42:10Z

**Summary**

Lets Home Assistant act as a user (`user` impersonation) on playlist create/update/add/remove, save_as_playlist, every player_queues/* command and get_track_lyrics. It applies that user's player filter and visible sources, and bumps API_SCHEMA_VERSION to 99. Every earlier Copilot finding and Marvin's three review comments (hidden URI skip, internal leadership transfer under system_auth_context, schema number) are fixed on head. Whole diff read, no correctness or security problems found, CI green. Stacked on #6802 (base impersonation-reads-basic), so it is blocked until that lands and the base is dev.

**Next move:** Author (fmunkes, maintainer) fixed all three of Marvin's 2026-10-19 comments in 1c8b81da and replied. Waiting on a maintainer re-review and on #6802 landing first.

**Copilot** (on head: false, blocking: False): Copilot's latest review is on 48e03aa8, not head 1c8b81da: 0 open findings, 'Needs a closer look' (asks for a human security review of the authorization changes). Its earlier findings were fixed or answered by the author: domain URI bypass, library lyrics path, last_refresh, own-client exemption under impersonation, self-impersonation, schema description, active-queue leader read, child shuffle/repeat, and child queue missing from the listing.

**Claude review**

- **minor**: Private-method docstring with param list ([music_assistant/controllers/player_queues/controller.py:2205](https://github.com/music-assistant/server/blob/1c8b81da53099c16402b58a52f28cf4c133dfd5f/music_assistant/controllers/player_queues/controller.py#L2205)). `_check_queue_read_permission` has a multi-line docstring with :param:/:raises:, which the triage style rule flags for private methods. It does copy its sibling `_check_player_permission`, so this is optional.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Nit: `_check_queue_read_permission` is private, so a one-line docstring is enough here. It copies the style of `_check_player_permission` next to it, so feel free to leave both as they are.
````

</details>

<details><summary>[server#7106 Keep a provider's progress sync on its own account](https://github.com/music-assistant/server/pull/7106) `M` `draft` `backport` · waiting for author</summary>

**Author:** fmunkes (maintainer) · **Head:** `16ff77b5` · draft again since 2026-10-19T22:16:38Z (critical gate after Copilot's [CRITICAL] comment); CI green; merges cleanly. Not reviewed as a draft, no verdict.

**Summary**

This draft makes mark_item_played and mark_item_unplayed skip _forward_play_report when a provider's own sync passes provider_instance_id (Audiobookshelf, gPodder, Overcast). That keeps one account's progress off the item's other music sources (support#6820).
The critical-gate converted it to a draft because of Copilot's [CRITICAL] on the head. Skipping the forward also skips the podcast listing invalidation, so a provider-reported reset can leave stale progress in the cached episode listing.
I checked it. It is real but low impact (stale display until the cache expires, mainly for Audiobookshelf resets), and the fix is one call to invalidate_listings.
CI is green, it merges cleanly onto dev (5 behind), and nobody has CHANGES_REQUESTED. It is draft, so I give no verdict and it waits on fmunkes.

**Copilot** (on head: true, blocks for now): {"on_head": true, "blocking": true, "review": "COMMENTED on 16ff77b5 at 2026-10-19T22:08:49Z, 'Changes recommended', 1 open issue", "findings": [{"file": "music_assistant/controllers/music/controller.py", "line": 2149, "copilot_severity": "CRITICAL", "summary": "When a provider reports an episode reset through mark_item_unplayed(provider_instance_id=...), the call now skips _forward_play_report. That also skips the invalidate_listings(podcast) call inside it, so the cached podcast listing can keep the old progress.", "assessment": "Valid, but problem level, not critical. invalidate_listings for the podcast only runs at the end of _forward_play_report (controller.py:3802), which the new guard now skips. The cached episode listing keeps provider-native progress (_list_provider_podcast), and _apply_resume_row leaves it alone when no playlog row exists (podcasts.py:649-656). So an Audiobooks

</details>

<details><summary>[server#7108 Bump CodSpeedHQ/action from 5.4.2 to 5.5.0](https://github.com/music-assistant/server/pull/7108) `S` · ready to merge · needs maintainer attention</summary>

**Author:** dependabot[bot] · **Head:** `32183a99` · **Attention since:** 2026-10-19T17:53:16Z · **Mergeable:** clean

**Summary**

Dependabot bump of CodSpeedHQ/action 5.4.2 to 5.5.0 in .github/workflows/codspeed.yml (pinned SHA, comment updated). Release adds Ubuntu 26.04 support and a crash fix. Whole diff read, no findings. Server workflow bumps are not eligible for auto-approval.

**Next move:** A maintainer merge.

**Copilot** (on head: true, blocking: false): Approval recommended, no open issues.

**Claude review** (0 critical, 0 problems, 0 minor)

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

<details><summary>[frontend#2691 Enhance sidebar navigation, account menus, and customisation](https://github.com/music-assistant/frontend/pull/2691) `XL` · not ready yet · waiting for author</summary>

**Author:** phiychai · **Head:** `542f7f1b` · **Attention since:** None · **Mergeable:** dirty

**Summary**

Sidebar, account menu and customisation overhaul. Whole diff read (pnpm-lock.yaml skipped as lockfile). 9 problems: type-to-search only handles A-Z/0-9, Ctrl/Cmd+A lost preventDefault, important `p-0` overrides safe-area padding, removed `sidebar-mobile-sheet--side` class leaves dead CSS, hard-coded English strings, duplicate `shortcut_mute` key, no toast on setPreference, hand-edited en_GB.json, unguarded localStorage write for up to 8 tokens. Branch has conflicts.

**Next move:** The author should address the problems and resolve conflicts.

**Copilot:** Copilot reviewed the head (comments only).

**Claude review** (0 critical, 9 problems, 29 minor) · skipped: pnpm-lock.yaml (lockfile)

1. **problem**, [src/components/ItemsListing.vue:1768](https://github.com/music-assistant/frontend/blob/542f7f1b1c1eb27948ee0ed37fa4963c42fcf5a7/src/components/ItemsListing.vue#L1768): Search-as-you-type now only handles A-Z and 0-9. The old handler reacted to any single-character key (e.key.length == 1). The new hotkey list only registers Latin letters, digits, Backspace and Escape, so accented/non-Latin characters, punctuation and Shift+letter no longer start a search. Library names often contain those.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The old listener started search for any single-character key. This list only covers A-Z/0-9, so typing something like "é", "ö", a Cyrillic or CJK letter, or an apostrophe no longer opens the search. Could this keep a plain keydown listener, or use a hotkey option that matches any printable key?
````

2. **problem**, [src/components/ItemsListing.vue:1753](https://github.com/music-assistant/frontend/blob/542f7f1b1c1eb27948ee0ed37fa4963c42fcf5a7/src/components/ItemsListing.vue#L1753): Ctrl/Cmd+A no longer prevents the browser default. e.preventDefault() was removed from the select-all branch and the hotkey is registered with preventDefault:false, so the browser's native select-all of page text runs together with selectAll().

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

`e.preventDefault()` was dropped from the Ctrl/Cmd+A branch and the hotkey is registered with `preventDefault: false`, so the browser will also select all the page text next to selecting the items. Please keep the preventDefault in that branch.
````

3. **problem**, [src/components/navigation/AccountSwitcherDialog.vue:58](https://github.com/music-assistant/frontend/blob/542f7f1b1c1eb27948ee0ed37fa4963c42fcf5a7/src/components/navigation/AccountSwitcherDialog.vue#L58): Scoped safe-area padding is overridden by p-0. The mobile panel has both the Tailwind class p-0 and a scoped .account-switcher-mobile-panel rule setting padding from --device-inset-*. All Tailwind utilities are !important in this repo, so the scoped padding never applies and device insets are ignored.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Every Tailwind utility is `!important` here, so `p-0` wins over the scoped `padding: var(--device-inset-*)` rule and the safe-area insets never apply. Drop `p-0` and use utilities such as `pt-[var(--device-inset-top)]` instead, which also lets you remove the scoped style block.
````

4. **problem**, [src/components/navigation/AppSidebar.vue:254](https://github.com/music-assistant/frontend/blob/542f7f1b1c1eb27948ee0ed37fa4963c42fcf5a7/src/components/navigation/AppSidebar.vue#L254): Hard-coded English labels on new buttons. title/aria-label on the sidebar toggle ("Toggle sidebar") and sign-out ("Sign out") buttons are literal English strings, repeated twice for the toggle. User-facing strings must go through en.json.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

"Toggle sidebar" and "Sign out" are hard-coded in title and aria-label, so they stay English in other locales. Please add keys to `en.json` and use `t(...)`. The toggle button is also rendered twice with identical props, so a single computed label would keep them in sync.
````

5. **problem**, [src/components/navigation/KeyboardShortcutsDialog.vue:51](https://github.com/music-assistant/frontend/blob/542f7f1b1c1eb27948ee0ed37fa4963c42fcf5a7/src/components/navigation/KeyboardShortcutsDialog.vue#L51): Duplicate shortcut_mute label causes duplicate v-for key. Two entries use t('shortcut_mute') (Mod+M and Mod+Shift+M) and the rows are keyed by shortcut.label, giving duplicate keys and a Vue warning. The second entry also looks mislabeled or redundant.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

`shortcut_mute` is listed twice (Mod+M and Mod+Shift+M) and rows are keyed by `shortcut.label`, so Vue gets duplicate keys. Is the second one a real shortcut? If so it needs its own label (or merge both into one row with two key combos, which `keys: string[][]` already supports).
````

6. **problem**, [src/components/navigation/NavLanguageMenu.vue:39](https://github.com/music-assistant/frontend/blob/542f7f1b1c1eb27948ee0ed37fa4963c42fcf5a7/src/components/navigation/NavLanguageMenu.vue#L39): Language change has no error handling or feedback. setPreference awaits an API call; a failure rejects unhandled and the locale is not changed, with no toast. CLAUDE.md requires toast.success/toast.error on user-triggered API calls.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

`setPreference` is a server call and nothing here catches a failure or tells the user. Please wrap it in try/catch with `toast.error(...)` (and a success toast if that matches the other preference menus).
````

7. **problem**, [src/components/ui/sidebar/Sidebar.vue:52](https://github.com/music-assistant/frontend/blob/542f7f1b1c1eb27948ee0ed37fa4963c42fcf5a7/src/components/ui/sidebar/Sidebar.vue#L52): Mobile sheet side class removed but CSS still targets it. The `sidebar-mobile-sheet--${side}` class binding was dropped, but the style block still defines `.sidebar-mobile-sheet--left` and `--right` (the inset padding and widened width). Those rules can never match now, so the device-inset padding and width are lost on mobile.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The `sidebar-mobile-sheet--left/--right` class binding was removed from the template, but the `<style>` block below still relies on those selectors for the safe-area padding and width. As written those rules never apply on mobile. Either keep the binding or move the rules onto `.sidebar-mobile-sheet`.
````

8. **problem**, [src/translations/en_GB.json:610](https://github.com/music-assistant/frontend/blob/542f7f1b1c1eb27948ee0ed37fa4963c42fcf5a7/src/translations/en_GB.json#L610): Non-English locale edited by hand. CLAUDE.md says user-facing strings go in en.json only and other locales are synced from Lokalise. This PR adds many keys to en_GB.json and removes the no-newline-at-EOF marker.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Per the frontend guidelines only en.json should be edited, the other locales come from Lokalise. Could you drop the en_GB.json changes from this PR?
````

9. **problem**, [src/plugins/auth.ts:244](https://github.com/music-assistant/frontend/blob/542f7f1b1c1eb27948ee0ed37fa4963c42fcf5a7/src/plugins/auth.ts#L244): Multiple long-lived tokens stored in localStorage; unguarded write. rememberAccount keeps up to 8 accounts' tokens in plain localStorage under ma_saved_accounts, widening exposure beyond the single current token. It is not visible in this part that logout or token revocation clears them, so stale or revoked tokens can stay. localStorage.setItem is also not wrapped in try/catch and runs inside setCurrentUser, so a quota or blocked-storage error would break user setup.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

This stores up to 8 access tokens in localStorage. Does logout clear the saved entries (and what happens with tokens that were revoked server side)? Also the setItem in rememberAccount can throw (quota/blocked storage) and it runs inside setCurrentUser, so I would wrap it in try/catch like getSavedAccounts does.
````

10. **minor**, [src/components/navigation/AccountSwitcherDialog.vue:142](https://github.com/music-assistant/frontend/blob/542f7f1b1c1eb27948ee0ed37fa4963c42fcf5a7/src/components/navigation/AccountSwitcherDialog.vue#L142): Inline z-index styles with !important. Static z-index values are set through :style and overlay-style instead of Tailwind utilities (the overlay-class already uses one); the magic numbers 100003/100004 are repeated.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

These z-index values are static, so they can be Tailwind utilities (`z-[100004]`) instead of `:style` strings, and the numbers could live in one constant.
````

11. **minor**, [src/components/navigation/AppSidebar.vue:195](https://github.com/music-assistant/frontend/blob/542f7f1b1c1eb27948ee0ed37fa4963c42fcf5a7/src/components/navigation/AppSidebar.vue#L195): Leftover placeholder comment. `<!-- Search goes here. -->` is a TODO-style placeholder with no code.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

This `<!-- Search goes here. -->` placeholder can be removed.
````

12. **minor**, [src/components/navigation/AppSidebar.vue:308](https://github.com/music-assistant/frontend/blob/542f7f1b1c1eb27948ee0ed37fa4963c42fcf5a7/src/components/navigation/AppSidebar.vue#L308): Scoped menu-button rules likely no longer match. The previous rules used :deep(); the new ones are plain scoped selectors, so they only match elements rendered directly in AppSidebar's template, while menu-button elements live in NavMain/NavShortcuts. They are also placed against !important Tailwind utilities.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

These `[data-sidebar="menu-button"]` rules lost their `:deep()`, so scoped CSS won't reach the buttons rendered in NavMain/NavShortcuts. Is this still doing anything? If it is, it probably needs `:deep()` or utilities on the buttons; if not, it can go.
````

13. **minor**, [src/components/navigation/KeyboardShortcutsDialog.vue:44](https://github.com/music-assistant/frontend/blob/542f7f1b1c1eb27948ee0ed37fa4963c42fcf5a7/src/components/navigation/KeyboardShortcutsDialog.vue#L44): Shortcut list is duplicated from where shortcuts are registered. Key combos are hard-coded for display and can drift from the real registrations (only Mod+/ is registered here).

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The key combos here are typed in by hand and can drift from the actual hotkey registrations. Maybe define them once next to the registrations and render from that.
````

14. **minor**, [src/components/navigation/NavHeaderMenu.vue:153](https://github.com/music-assistant/frontend/blob/542f7f1b1c1eb27948ee0ed37fa4963c42fcf5a7/src/components/navigation/NavHeaderMenu.vue#L153): Redundant ternary. `isMobile ? 'bottom' : 'bottom'` has identical branches.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Both branches of `:side="isMobile ? 'bottom' : 'bottom'"` are the same, so this can just be `side="bottom"`.
````

15. **minor**, [src/components/navigation/NavHeaderMenu.vue:139](https://github.com/music-assistant/frontend/blob/542f7f1b1c1eb27948ee0ed37fa4963c42fcf5a7/src/components/navigation/NavHeaderMenu.vue#L139): Scoped margin conflicts with Tailwind margin utilities; dead branches. The button has `mr-0 mt-0 mb-0` and a scoped .sidebar-header-menu margin rule, which the important utilities override. currentVersion falls back to "0.0.0" so the `currentVersion ? ... : releases` and `!currentVersion` guards never trigger.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The scoped `.sidebar-header-menu` margin is overridden by `mr-0 mt-0 mb-0` (Tailwind is `!important`), so it can be removed. Also `currentVersion` always has a value because of the "0.0.0" fallback, so the other branches/guards are dead code.
````

16. **minor**, [src/components/navigation/NavHeaderMenu.vue:101](https://github.com/music-assistant/frontend/blob/542f7f1b1c1eb27948ee0ed37fa4963c42fcf5a7/src/components/navigation/NavHeaderMenu.vue#L101): Magic strings and unconfirmed reset action. Help URLs, localStorage keys and z-index (z-[100001]) are inline literals; resetLocalUi removes a hard-coded key list with no feedback. File is ~350 lines, near the size limit.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The help URLs and the localStorage key list could be constants (the key list should ideally come from where those keys are defined so it can't go stale). The component is also getting long, so the help/developer submenus could be split out.
````

17. **minor**, [src/components/CommandCenter.vue:543](https://github.com/music-assistant/frontend/blob/542f7f1b1c1eb27948ee0ed37fa4963c42fcf5a7/src/components/CommandCenter.vue#L543): Two handlers and a long comment for Ctrl/Cmd+K. Both Mod+K handlers are registered with different `platform` values to emulate 'either modifier'. This is more machinery (and a 5-line comment) than the original 10-line check, and the old guards (no alt/shift/repeat) are now left to the library.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

This registers two `Mod+K` handlers with fake platforms just to accept both Ctrl and Meta, which is harder to follow than the original check. Registering `Control+K` and `Meta+K` explicitly would be simpler, and the comment could be a line or two.
````

18. **minor**, [src/components/navigation/NavShortcuts.vue:414](https://github.com/music-assistant/frontend/blob/542f7f1b1c1eb27948ee0ed37fa4963c42fcf5a7/src/components/navigation/NavShortcuts.vue#L414): Dead CSS and commented-out code added. New `.shortcuts-group-heading/-title/-icon/-chevron` rules are unused (template uses Tailwind), and `<!-- <div ref="navEl" ...> -->` is commented-out code. Collapse-section markup is also copy-pasted between NavMain and NavShortcuts.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The `.shortcuts-group-*` styles added here aren't used by the template, and the commented-out `navEl` div (line 211) should be deleted rather than left in (or removed along with the ref if unused). The collapsible heading markup is also duplicated with NavMain, so a small shared component would help.
````

19. **minor**, [package.json:33](https://github.com/music-assistant/frontend/blob/542f7f1b1c1eb27948ee0ed37fa4963c42fcf5a7/package.json#L33): New pre-1.0 dependency for key handling. @tanstack/vue-hotkeys ^0.10.0 (and @tanstack/hotkeys 0.8.0) is a pre-1.0 library added to replace a few small keydown listeners, with the behavior regressions above.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

This adds a pre-1.0 dependency (`@tanstack/vue-hotkeys` 0.10) for a few key handlers. Worth confirming it is needed here, and ideally split into its own PR from the sidebar redesign.
````

20. **minor**, [src/components/navigation/NavUser.vue:97](https://github.com/music-assistant/frontend/blob/542f7f1b1c1eb27948ee0ed37fa4963c42fcf5a7/src/components/navigation/NavUser.vue#L97): Avatar editor dialog never shows its error. handleAvatarUpdate catches every error and toasts, so the handler passed through useProfileAvatarEditor never throws. The dialog closes on failure and its avatarEditorError Alert is unreachable from this caller.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

handleAvatarUpdate swallows the error (toast only), so saveAvatar in the dialog always closes it as if the save worked, and the dialog's error Alert is never used. Consider rethrowing after the toast so the dialog stays open on failure.
````

21. **minor**, [src/components/navigation/NavUser.vue:1](https://github.com/music-assistant/frontend/blob/542f7f1b1c1eb27948ee0ed37fa4963c42fcf5a7/src/components/navigation/NavUser.vue#L1): NavUser is ~400 lines with a lot of inline state. The component is about 400 lines, with scrobbling glow, profile header, and switcher submenu all in one file, against the 300-400 line guideline. Some template parts have a bespoke scoped style block.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

NavUser is around 400 lines now. The profile card header (avatar, scrobbling badge, name, server badge) and the account switcher submenu would be good candidates to split into sub-components.
````

22. **minor**, [src/components/navigation/accountMenu.ts:1](https://github.com/music-assistant/frontend/blob/542f7f1b1c1eb27948ee0ed37fa4963c42fcf5a7/src/components/navigation/accountMenu.ts#L1): Five parallel 8-entry class arrays for one accent index. Five near-identical arrays of Tailwind classes are kept in sync by index to produce per-user accents. `accountSwitcherAccentClass` and `accountAccentButtonClass` look unused in this part, and `bg-primary/100` is redundant.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

This is a lot of duplicated class tables to get a per-user colour. A single array of colour names with one lookup would be simpler. Also check whether `accountSwitcherAccentClass` and `accountAccentButtonClass` are used anywhere, otherwise drop them. There is no colocated test for this helper either.
````

23. **minor**, [src/composables/useScrobblingStatus.ts:12](https://github.com/music-assistant/frontend/blob/542f7f1b1c1eb27948ee0ed37fa4963c42fcf5a7/src/composables/useScrobblingStatus.ts#L12): Scrobbling detection is heuristic and over-built. Scrobbling is detected by regexing provider domain, names and config labels, and a ScrobblingState type has one value. playerScrobblingEnabled ignores most of its params. Fetching all provider and player configs on every sidebar mount may also fail for non-admin users.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Detecting scrobblers by regex over provider names and labels is fragile, and `ScrobblingState = "ready"` plus `playerScrobblingEnabled` add indirection for little. If the server can expose which providers scrobble for this user/player, that logic belongs there per the server-boundary rule. Also confirm non-admin users don't just hit silent failures on getProviderConfigs.
````

24. **minor**, [src/composables/useScrobblingStatus.ts:149](https://github.com/music-assistant/frontend/blob/542f7f1b1c1eb27948ee0ed37fa4963c42fcf5a7/src/composables/useScrobblingStatus.ts#L149): Hardcoded English string and silent catch. `${names.length} services` is user-facing and not translated; also refresh() swallows errors without any signal.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

`${names.length} services` is a user-facing string that should go through en.json / `t()` with a count.
````

25. **minor**, [src/composables/useAccountSwitcher.ts:46](https://github.com/music-assistant/frontend/blob/542f7f1b1c1eb27948ee0ed37fa4963c42fcf5a7/src/composables/useAccountSwitcher.ts#L46): Comment does not match the code. The catch comment talks about non-admin users, but non-admins already return early via isAdmin(). The catch silently hides real API failures for admins.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

This comment says non-admins hit this catch, but they return earlier through the `isAdmin()` check. The catch actually hides genuine failures for admins, so a toast or removing the misleading comment would be better.
````

26. **minor**, [src/components/ui/dropdown-menu/DropdownMenuItem.vue:36](https://github.com/music-assistant/frontend/blob/542f7f1b1c1eb27948ee0ed37fa4963c42fcf5a7/src/components/ui/dropdown-menu/DropdownMenuItem.vue#L36): Global dropdown restyle in a feature PR. DropdownMenuItem, RadioItem, CheckboxItem, SubTrigger, Content and SubContent get h-10, gap-4, larger radius and shadow, which changes every dropdown in the app. DropdownMenuItem also sets size-[18px] twice.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

These edits restyle every dropdown menu in the app (h-10 rows, gap-4, new shadows) as part of a sidebar PR, which widens the review and screenshot surface. Consider scoping them to the account menu via classes, or splitting this into its own PR. `[&_svg:not([class*='size-'])]:size-[18px]` and `[&>svg]:size-[18px]` are redundant.
````

27. **minor**, [src/components/profile/ProfileAvatarEditorDialog.vue:57](https://github.com/music-assistant/frontend/blob/542f7f1b1c1eb27948ee0ed37fa4963c42fcf5a7/src/components/profile/ProfileAvatarEditorDialog.vue#L57): Magic z-index values and inline !important style. z-index 100003/100004 are repeated as strings and applied via style with !important, plus a duplicated hint text as placeholder and description.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The z-index values (100003/100004) are magic numbers scattered across inline styles; a shared constant or a utility class would be cleaner. `auth.avatar_url_hint` is also used for both the placeholder and the field description.
````

28. **minor**, [src/components/ui/sidebar/SidebarProvider.vue:71](https://github.com/music-assistant/frontend/blob/542f7f1b1c1eb27948ee0ed37fa4963c42fcf5a7/src/components/ui/sidebar/SidebarProvider.vue#L71): New hotkey dependency in a feature PR. The keydown listener is replaced with useHotkey from @tanstack/vue-hotkeys, which adds a dependency and may change behaviour (e.g. firing while typing in inputs).

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Swapping the small keydown listener for `@tanstack/vue-hotkeys` adds a dependency in a feature PR, which the guidelines ask to avoid. If it is already used elsewhere that is fine; otherwise the old listener was only a few lines.
````

29. **minor**, [src/components/ui/sidebar/SidebarTrigger.vue:69](https://github.com/music-assistant/frontend/blob/542f7f1b1c1eb27948ee0ed37fa4963c42fcf5a7/src/components/ui/sidebar/SidebarTrigger.vue#L69): Leftover `- 0px` in calc. The margin-left calc contains a no-op `- 0px`.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Nit: `- 0px` in this calc does nothing and can be removed.
````

30. **minor**, [src/composables/usePwaUpdate.ts:8](https://github.com/music-assistant/frontend/blob/542f7f1b1c1eb27948ee0ed37fa4963c42fcf5a7/src/composables/usePwaUpdate.ts#L8): Docstring explains internals. The docstring describes how the registration works internally rather than what a caller needs.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The docstring explains why module scope is used. A one-line description for callers (shared SW registration) is enough.
````

31. **minor**, [src/layouts/default/PlayerOSD/Player.vue:232](https://github.com/music-assistant/frontend/blob/542f7f1b1c1eb27948ee0ed37fa4963c42fcf5a7/src/layouts/default/PlayerOSD/Player.vue#L232): Ternary with identical branches and duplicate mute hotkey. The enabled option is globalPlayerHotkeysEnabled in both branches of the ternary, so the .map adds nothing beyond the cast. Mod+M and Mod+Shift+M register the same mute command. The 10 second seek and the hotkey strings are inline magic values.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The ternary on Mod+Shift+F / Mod+P returns globalPlayerHotkeysEnabled on both sides, so it can go and the map can just add the shared enabled option. Also Mod+M and Mod+Shift+M both toggle mute, is that intended? The 10s seek step could be a named constant.
````

32. **minor**, [src/plugins/auth.ts:258](https://github.com/music-assistant/frontend/blob/542f7f1b1c1eb27948ee0ed37fa4963c42fcf5a7/src/plugins/auth.ts#L258): Magic number for saved account limit. slice(0, 8) is an unnamed limit.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Please pull the 8 into a named constant (e.g. MAX_SAVED_ACCOUNTS).
````

33. **minor**, [src/composables/useSidebarPressFeedback.ts:36](https://github.com/music-assistant/frontend/blob/542f7f1b1c1eb27948ee0ed37fa4963c42fcf5a7/src/composables/useSidebarPressFeedback.ts#L36): Magic number and missing return types. The 100ms debounce between pointerdown, keydown and click is unnamed while the 650ms duration is a constant.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The 100 ms de-dupe window could be a named constant next to PRESS_FEEDBACK_DURATION_MS.
````

34. **minor**, [src/styles/style.css:122](https://github.com/music-assistant/frontend/blob/542f7f1b1c1eb27948ee0ed37fa4963c42fcf5a7/src/styles/style.css#L122): Unused or speculative CSS in a sidebar PR. The shimmer utility is documented as for future-facing AI status markers, and the scroll-fade copy plus seek-waveform and overlay keyframes are added here in bulk. Unused CSS is unrelated churn for this PR unless used elsewhere in the PR.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The shimmer utility says it is for future AI markers, and the scroll-fade copy plus the extra keyframes are big blocks of CSS. If they are not used by this PR, I would drop them and add them where needed.
````

35. **minor**, [src/styles/global.css:142](https://github.com/music-assistant/frontend/blob/542f7f1b1c1eb27948ee0ed37fa4963c42fcf5a7/src/styles/global.css#L142): Existing z-index comment reindented, near-duplicate entries. Existing lines 100001 and 999999 were reindented, which is needless churn, and the new 100003 and 100004 entries have nearly identical descriptions.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The z-index comment block got whitespace changes on existing lines, and the 100003 and 100004 descriptions read the same. Could you keep the existing lines untouched and make the difference between the two explicit?
````

36. **minor**, [tests/composables/useShortcuts.test.ts:229](https://github.com/music-assistant/frontend/blob/542f7f1b1c1eb27948ee0ed37fa4963c42fcf5a7/tests/composables/useShortcuts.test.ts#L229): Added test scaffolding unused in this diff. shortcutState, the getShortcutUri import and mockGetItemByUri are added but no test in this diff uses them, which may trip lint (unused vars) or be leftover.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

shortcutState, getShortcutUri and mockGetItemByUri don't seem to be used by any test here. Leftovers? Lint may complain.
````

37. **minor**, [tests/composables/ai-radio/prefetchGating.test.ts:84](https://github.com/music-assistant/frontend/blob/542f7f1b1c1eb27948ee0ed37fa4963c42fcf5a7/tests/composables/ai-radio/prefetchGating.test.ts#L84): Existing test rewritten, initial-load case no longer covered. The tests now import the modules once and set the provider afterwards, so they only exercise the provider-changed watcher. The old tests covered the provider already present at module load. The assertions look equivalent otherwise, but coverage narrowed.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

This test was restructured to import the modules once and add the provider afterwards. That no longer covers the case where the ai_radio provider already exists when the module loads. Is that covered elsewhere?
````

38. **minor**, [tests/components/navigation/accountMenu.test.ts:1](https://github.com/music-assistant/frontend/blob/542f7f1b1c1eb27948ee0ed37fa4963c42fcf5a7/tests/components/navigation/accountMenu.test.ts#L1): Source-string tests are brittle. Most tests assert on ?raw component source containing class strings and snippets, so they break on harmless refactors and verify no behavior. Same pattern in sidebarUpdateIndicator and collapsedSidebarAlignment tests.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

These tests mostly check that the raw .vue source contains certain strings, which fails on any refactor and doesn't check behavior. Mounting the component and asserting on rendered output would be sturdier.
````

</details>

<details><summary>[frontend#2710 Add optional copy text button in setup dialog](https://github.com/music-assistant/frontend/pull/2710) `M` · almost ready · waiting for author</summary>

**Author:** afeldman1 · **CI:** green · **Mergeable:** dirty · **Head:** `8ce70941`

**Summary**

Adds an optional copy_text field to setup flow steps and renders a copy-to-clipboard row on FORM and EXTERNAL steps, with success/error toasts, en.json strings and three tests. The code is small, clean and follows standards (shadcn Button, lucide icon, aria-label, toasts, en.json only). Blockers: the branch conflicts with main (mergeable_state dirty, stvncode asked for a rebase on 2026-10-09), and the producer server PR music-assistant/server#6268 is still open (models#395 is merged). Minor: the copy row markup is duplicated in an already 781-line component, and the interface comment only mentions EXTERNAL.

**Next move:** stvncode asked the author to rebase (the branch conflicts with main). There has been no push since, and the companion server#6268 is still open.

**Copilot** (on head: true, blocking: False): Latest Copilot review (2026-10-05, on head 8ce70941): 'Changes recommended' with one low-severity open finding: the interfaces.ts annotation should document FORM as well as EXTERNAL. It also notes the merge conflict with main. Earlier findings (missing translation keys, silent clipboard failure, overflow, failure-path test, server plumbing) have been addressed, and the server plumbing now lives in server#6268, which is still open.

**Claude review**

- **problem**: Depends on unmerged server PR #6268 ([src/plugins/api/interfaces.ts:816](https://github.com/music-assistant/frontend/blob/8ce709413d343df47e0e661a2ee83435365e0afb/src/plugins/api/interfaces.ts#L816)). The frontend ships in lockstep with the server, and nothing in the server emits copy_text until music-assistant/server#6268 merges (models#395 is already merged). This PR should merge together with or after the server PR, not before.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Thanks for this! Since the frontend ships in lockstep with the server, this should land together with or after music-assistant/server#6268, which is still open. Could you also rebase on main, since the branch currently conflicts?
````

- **minor**: Copy row markup duplicated ([src/components/SetupFlowDialog.vue:115](https://github.com/music-assistant/frontend/blob/8ce709413d343df47e0e661a2ee83435365e0afb/src/components/SetupFlowDialog.vue#L115)). The same copy_text row (code block, copy button, aria-label/title) is written out twice, once for FORM and once for EXTERNAL steps, in a component that is already about 780 lines. The project guidelines want components under 300-400 lines, so a small SetupFlowCopyText sub-component would remove the duplication and keep the dialog from growing.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The copy row is the same in the FORM and EXTERNAL branches. Could you pull it into a small sub-component (for example SetupFlowCopyText.vue that takes the text as a prop)? That removes the duplication and stops SetupFlowDialog, which is already well past the 300-400 line guideline, from getting bigger.
````

- **minor**: Comment says EXTERNAL only ([src/plugins/api/interfaces.ts:815](https://github.com/music-assistant/frontend/blob/8ce709413d343df47e0e661a2ee83435365e0afb/src/plugins/api/interfaces.ts#L815)). The field annotation says [EXTERNAL], but the PR renders and tests copy_text on FORM steps as well (Copilot raised the same point).

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Small one: the comment marks copy_text as [EXTERNAL], but the dialog also renders it on FORM steps. Could you change it to something like `[FORM, EXTERNAL]` so it matches?
````

Prompt for a new Claude Code session:

````
Repo music-assistant/frontend, PR #2710 (head branch setup-text-copy on afeldman1/music-assistant-frontend, base main). Tasks: (1) Rebase the branch onto current main and resolve the conflicts in src/components/SetupFlowDialog.vue. Main now uses `<ExternalLink class="size-4.5" />` instead of `:size="18"`, so keep main's version. (2) The copy_text row (a <div> with a <code> and a ghost icon Button with the lucide Copy icon, aria-label/title $t('settings.setup_flow.copy'), calling copyExternalText) appears twice in SetupFlowDialog.vue, in the FORM and EXTERNAL step branches. Move it into a new src/components/SetupFlowCopyText.vue that takes a typed `text: string` prop and calls copyToClipboard from @/helpers/utils with toast.success/toast.error (keys settings.setup_flow.copy_success / copy_failed), and use it in both places. Pass the different outer margin (mb-4 on the FORM one) through a class. (3) In src/plugins/api/interfaces.ts, change the comment on copy_text from `[EXTERNAL]` to `[FORM, EXTERNAL]`. Make sure the existing tests in tests/components/SetupFlowDialog.test.ts still pass; if needed, mount without a stub for the new component or move the copy tests to the new component. Run pnpm exec vue-tsc --noEmit, pnpm lint:check and pnpm test:run. Do not merge before music-assistant/server#6268.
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

<details><summary>[frontend#2926 Merge thumbs view compact into thumbs view](https://github.com/music-assistant/frontend/pull/2926) `M` `waiting for Copilot` · not ready yet · waiting for author</summary>

**Author:** pierosavi · **CI:** green · **Mergeable:** dirty · **Head:** `790ccaaa`

**Summary**

Removes the compact thumbs view (PanelviewItemCompact) so there is one thumbs view. It keeps the grid-size slider and uses a container query to hide the card actions on narrow tiles. Saved 'panel_compact' prefs are migrated to 'panel' in ItemsListing and GenreDetails, with a test. stvncode's desktop view-mode menu bug is real: close_on_click:false sends the snapshot menu into multi-select toggling. marcelveldt prefers the compact view and suggested a poll or an extra toggle, so the direction is still open. The branch also needs a rebase (mergeable_state dirty).

**Next move:** marcelveldt (owner) prefers the compact thumbs and suggested a poll or an extra show-actions toggle. The author needs to settle the direction, fix stvncode's desktop menu bug and rebase the conflicting branch.

**Copilot** (on head: false, blocking: False): Copilot's real reviews ran on e4022b3b and a367fe13. Its two high-severity findings (migrating the persisted panel_compact pref in ItemsListing and GenreDetails) are fixed in a367fe13. Its last overview flagged stale selection and slider visibility in the desktop context menu, the same bug stvncode reported. Both reviews on head 790ccaaa failed with a quota-limit error.

**Claude review**

- **problem**: close_on_click:false breaks the desktop view-mode menu ([src/components/ItemsListing.vue:1562](https://github.com/music-assistant/frontend/blob/790ccaaa3b3e2bf763bac4ca88b622b9675734bf/src/components/ItemsListing.vue#L1562)). On wide screens the view-mode item is a direct toolbar button. It opens ItemContextMenu with a snapshot of the subItems, and that menu treats close_on_click:false as multi-select: it flips `selected` on the clicked row only and never recomputes the others. Switching thumbs to list leaves two checkmarks, and the slider's `hide` flag stays stale until the menu is reopened. The overflow DropdownMenu path (mobile, or the demo's width) re-renders from the reactive menuItems, which is likely why the author couldn't reproduce it.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

I can reproduce stvncode's report on a wide window, where the view-mode button opens the global ItemContextMenu and not the toolbar dropdown. That menu treats `close_on_click: false` as multi-select and toggles `selected` on its snapshot, so you get two checkmarks, and the size slider doesn't appear until you reopen the menu. The simplest fix is to drop `close_on_click: false` from the two view-mode items. If you want the menu to stay open, ItemContextMenu needs a way to rebuild its items after the action.
````

- **minor**: Actions hidden on narrow tiles, including the menu button ([src/components/PanelviewItem.vue:17](https://github.com/music-assistant/frontend/blob/790ccaaa3b3e2bf763bac4ca88b622b9675734bf/src/components/PanelviewItem.vue#L17)). `@max-[150px]:hidden` also hides the three-dot button, so keyboard users lose the item menu at small grid sizes (stvncode asked about this too). Right-click and long-press still work for pointer users. Large tiles now always show the actions, and marcelveldt and a user prefer them hidden, which is a product decision for the maintainers.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

At small grid sizes the container query also hides the three-dot button, so keyboard users can't open the item menu any more. It would help to keep the menu button visible, or to make sure the card itself opens the context menu from the keyboard. Separately, marcelveldt suggested a toggle next to the size slider to show or hide the actions, which would also cover users who liked the clean compact look on large tiles.
````

</details>

<details><summary>[frontend#2999 Show same-named artists in search results](https://github.com/music-assistant/frontend/pull/2999) `M` `backport` · almost ready · waiting for author</summary>

**Author:** NasaGeek · **CI:** green · **Mergeable:** behind · **Head:** `8f53d99d`

**Summary**

Stops collapsing same-named artists in CommandCenter and MediaSearch results, with a regression test for each. The CommandCenter change is correct: it shows provider icons, and the server already drops provider items that are in the library, so the remaining namesakes are different artists. In MediaSearch (party guest search, music quiz) the rows show no provider info, so the same artist from Spotify and Tidal now looks like a duplicate. stvncode raised this on 2026-10-15 and the author has not replied yet. Copilot found nothing, and CI is green.

**Next move:** stvncode asked the author on 2026-10-15 how to handle the cross-provider duplicates in MediaSearch (collapse or label). There is no reply or new push yet.

**Copilot** (on head: true, blocking: False): One Copilot review on head 8f53d99: 'Approval recommended', 0 open findings, no inline comments.

**Claude review**

- **problem**: Same artist from two providers now shows as two identical rows ([src/components/MediaSearch.vue:229](https://github.com/music-assistant/frontend/blob/8f53d99d1ba7b699bd78afea8bc42c893fe4009d/src/components/MediaSearch.vue#L229)). MediaSearch rows show only name and type, with no provider icon, so the same artist from two streaming providers now appears twice with nothing to tell the rows apart. The comment above dedupeKey still says results 'show no provider information', which is why collapsing was there. The maintainer (stvncode) raised the same point and it is still open.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

In MediaSearch the result rows carry no provider info, so the same artist from Spotify and Tidal now shows as two identical "Genesis" rows. That's the point stvncode raised as well. Could you either keep collapsing artists there (CommandCenter alone already fixes the namesake case, since it shows provider icons) or add a provider icon to the MediaSearch rows like CommandCenter has? Either way the comment above dedupeKey should match the result.
````

Suggested fix:

```diff
Either keep collapsing artists in MediaSearch (drop the MediaSearch.vue hunk and its test), or label the rows the way CommandCenter does, e.g. render <ProviderIcon :domain="getListItemProviderIconDomain(item)" :size="16" /> in each result row and update the comment above dedupeKey.
```

Prompt for a new Claude Code session:

````
Repo music-assistant/frontend, PR #2999 (branch show-dupe-artists on fork NasaGeek/mass-frontend, base main). The PR exempts MediaType.ARTIST from name-based dedupe in src/components/CommandCenter.vue and src/components/MediaSearch.vue. CommandCenter is fine because its rows show a ProviderIcon. MediaSearch rows show only name and subtitle, so the same artist from two providers (e.g. Spotify and Tidal) now appears as two identical rows. Maintainer stvncode suggested collapsing or labelling them. Fix: in src/components/MediaSearch.vue, add a provider icon to each result row the way CommandCenter does (import ProviderIcon from '@/components/ProviderIcon.vue' and getListItemProviderIconDomain from '@/plugins/api/helpers', and render <ProviderIcon :domain="getListItemProviderIconDomain(item)" :size="16" /> in the row next to the name). Use Tailwind classes, no new Vuetify. Update the comment above dedupeKey, which still says the results show no provider information. If the maintainer prefers collapsing instead, revert the MediaSearch.vue hunk and its test in tests/components/MediaSearch.test.ts. Then run pnpm exec vue-tsc --noEmit, pnpm lint:check and pnpm test:run, and add before/after screenshots of the MediaSearch results.
````

</details>

<details><summary>[server#5537 Add WLED Audio Sync plugin provider](https://github.com/music-assistant/server/pull/5537) `XL` · almost ready · waiting for author</summary>

**Author:** netmindz · **Head:** `46ce632a` · **Attention since:** None · **Mergeable:** blocked

**Summary**

WLED Audio Sync plugin provider. Whole diff read this run. No correctness or security issues, 5 minors (duplicate port guard, long private docstring, magic numbers). OzGav has a changes-requested review outstanding, so this is at best almost ready.

**Next move:** Author to address OzGav's review.

**Copilot:** Copilot reviewed the head (comments only).

**Claude review** (0 critical, 0 problems, 5 minor)

1. **minor**, [music_assistant/providers/wled_audio_sync/bridge.py:206](https://github.com/music-assistant/server/blob/46ce632a01f43c62df3633f5037ec9b6e53634a2/music_assistant/providers/wled_audio_sync/bridge.py#L206): Duplicate port guard. WledProvider.handle_async_init already rejects a sibling instance on the same port with a translated error, so _ensure_client_unclaimed is a second, untranslated check for the same condition. This is more machinery than needed (KISS).

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

handle_async_init already rejects a second instance on the same port (with a translated error), so this second guard in the bridge looks redundant. Could we drop one of the two to keep the startup path simpler?
````

2. **minor**, [music_assistant/providers/wled_audio_sync/bridge.py:206](https://github.com/music-assistant/server/blob/46ce632a01f43c62df3633f5037ec9b6e53634a2/music_assistant/providers/wled_audio_sync/bridge.py#L206): Private method docstring too long. _ensure_client_unclaimed has a multi-line docstring with a :raises: section; the project style wants private-method docstrings as a single line. The inline comment below it is also longer than needed.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Small style nit: private methods get a one-line docstring, so this could be just `"""Refuse to start when this port's Sendspin client is already registered."""`. The inline comment could also be shortened to one or two lines.
````

3. **minor**, [music_assistant/providers/wled_audio_sync/packet.py:170](https://github.com/music-assistant/server/blob/46ce632a01f43c62df3633f5037ec9b6e53634a2/music_assistant/providers/wled_audio_sync/packet.py#L170): Magic numbers in conversion helpers. The 60 dB range (also 65535) in _amplitude_from_dbu16, and the 0.85 offset in _band_multiplier, are unnamed literals while the rest of the module names its constants.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Could the 60 dB range and the 0.85 base multiplier get named constants like the others in this file? It would make the Sendspin dB mapping easier to follow.
````

4. **minor**, [music_assistant/providers/wled_audio_sync/bridge.py:80](https://github.com/music-assistant/server/blob/46ce632a01f43c62df3633f5037ec9b6e53634a2/music_assistant/providers/wled_audio_sync/bridge.py#L80): Unexplained buffer_capacity literal. buffer_capacity=2048 is an inline literal with no name or explanation of why that many frames.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Maybe move `2048` to a named constant in constants.py (and say briefly how it was chosen)?
````

5. **minor**, [music_assistant/providers/wled_audio_sync/provider.py:78](https://github.com/music-assistant/server/blob/46ce632a01f43c62df3633f5037ec9b6e53634a2/music_assistant/providers/wled_audio_sync/provider.py#L78): Sibling port may be unset. Sibling port is read with get_provider_setup_value and compared without a default, while own port falls back to DEFAULT_PORT. A sibling without a stored port would never collide even though it would run on the default. Unlikely since the setup flow always stores a port.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Minor: the sibling's port is compared without the DEFAULT_PORT fallback you use for this instance, so a sibling without a stored port would slip past the check. Probably never happens via the setup flow, but a default would make it consistent.
````

**Suggested fix**

No single patch; the minor findings above can be handled in one commit.

````
Repo: music-assistant/server. PR: #5537 (Add WLED Audio Sync plugin provider). Check out the PR branch. Fix these findings: (1) music_assistant/providers/wled_audio_sync/bridge.py: Duplicate port guard; (2) music_assistant/providers/wled_audio_sync/bridge.py: Private method docstring too long; (3) music_assistant/providers/wled_audio_sync/packet.py: Magic numbers in conversion helpers; (4) music_assistant/providers/wled_audio_sync/bridge.py: Unexplained buffer_capacity literal; (5) music_assistant/providers/wled_audio_sync/provider.py: Sibling port may be unset. Keep the change minimal and follow the repo's CLAUDE.md. Test with the repo's test suite and linters (server: `pytest` and `pre-commit run --all-files`; frontend: `pnpm exec vue-tsc --noEmit`, `pnpm lint:check`, `pnpm test:run`).
````

</details>

<details><summary>[server#6944 Add optional native volume pin when UI volume is external](https://github.com/music-assistant/server/pull/6944) `L` · almost ready · waiting for author</summary>

**Author:** thelad-dev · **CI:** green · **Mergeable:** blocked · **Head:** `306c090a`

**Summary**

Adds an opt-in 'Native player volume' (0-100) player setting. When volume_control is mapped to an external control, the value is written through player.volume_set on register, on reconnect and on config change. The code is tidy and well tested, but players that connect by becoming available (Chromecast registers while unavailable, Sonos reconnects without re-registering) never get the pin. Also, the setting shows on every player with native volume, even where it does nothing. Copilot's latest review on head repeats the availability gap as CRITICAL, and nobody has answered it yet. Question for a maintainer: is a new user-facing setting the approach we want (vs a sane default), given the 'prefer sane defaults over config options' precedent?

**Next move:** Copilot's latest review on head (2026-10-16 06:20) raised a CRITICAL about availability-only reconnects, and the author has not answered or pushed since. No maintainer has reviewed yet.

**Copilot** (on head: true, blocking: True): The latest Copilot review (306c090a = head) has 0 open inline findings, and its two earlier criticals are resolved (re-check under the lock, normalized volume_set errors). Its 'previously missed' section raises a CRITICAL: availability-only connects and reconnects (Chromecast, Sonos) never re-apply the pin, and neither does a pin saved while the player is offline. The author has not answered it yet.

**Claude review**

- **problem**: Pin skipped for players that come online via availability change ([music_assistant/controllers/players/controller.py:4388](https://github.com/music-assistant/server/blob/306c090ad160207c6e6ce7ff887321c128c76ead/music_assistant/controllers/players/controller.py#L4388)). _apply_native_volume_pin returns early when the player is unavailable, and it only runs from register/register_or_update/config-change. Chromecast registers while unavailable (chromecast/player.py sets _attr_available=False and flips it later in _handle_connection_status), and Sonos reconnects without re-registering, so on those players the pin is never applied. A pin saved while the player is offline is also lost. A Chromecast Audio wired into an AVR is exactly the target setup.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The pin only runs on register/register_or_update, and `_apply_native_volume_pin` bails out while the player is unavailable. Chromecast registers unavailable and only flips `available` later in `_handle_connection_status`, and Sonos reconnects without re-registering, so on those players the pin never gets applied (same if you save it while the player is offline). Could you trigger it on the unavailable-to-available transition in the state-update handler instead (a task with a task_id is fine)? That may also let you drop the two register hooks.
````

Suggested fix:

```diff
--- a/music_assistant/controllers/players/controller.py
+++ b/music_assistant/controllers/players/controller.py
@@ (in the player state-update handler, next to the existing `"available"` changed_values check)
+        if "available" in changed_values and player.available:
+            self.mass.create_task(
+                self._apply_native_volume_pin(player),
+                task_id=f"native_volume_pin_{player_id}",
+            )
```

- **problem**: Setting visible on every player even when it is a no-op ([music_assistant/constants.py:475](https://github.com/music-assistant/server/blob/306c090ad160207c6e6ce7ff887321c128c76ead/music_assistant/constants.py#L475)). depends_on without depends_on_value/depends_on_value_not is satisfied by any truthy value, and volume_control is always set, so the entry shows on every player with native volume, including the default 'native' case where it does nothing. The frontend does evaluate depends_on_value_not live against the draft value, so excluding native hides it in the common case and still shows it while a user switches to an external control.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

`depends_on` without a value is met by any truthy value, so this setting now shows on every player that supports volume_set, including the default native case where it does nothing. The frontend evaluates `depends_on_value_not` live against the unsaved value, so `depends_on_value_not=PLAYER_CONTROL_NATIVE` hides it for most players and still shows it as soon as you pick an external control. Keep `hidden` for players without VOLUME_SET.
````

Suggested fix:

```diff
--- a/music_assistant/constants.py
+++ b/music_assistant/constants.py
@@
     category="player_controls",
     depends_on=CONF_VOLUME_CONTROL,
+    depends_on_value_not=PLAYER_CONTROL_NATIVE,
 )
```

- **minor**: More defensive than needed ([music_assistant/controllers/players/controller.py:4414](https://github.com/music-assistant/server/blob/306c090ad160207c6e6ce7ff887321c128c76ead/music_assistant/controllers/players/controller.py#L4414)). The ConfigEntry range=(0, 100) already validates the value on save, so the int()/range re-checks with their own InvalidDataError paths add little. The extra try/except normalization layer also grows the code for a simple 'set volume once' feature. Consider trimming this to a plain read and volume_set.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The config entry already has `range=(0, 100)`, so the stored value is validated on save and the int()/range re-checks (plus their tests) are mostly dead weight. Could this be trimmed to read the value, return if it is None, and call volume_set? Keeping it simple makes it easier to maintain.
````

- **minor**: Overlong comments and private-method docstrings ([music_assistant/controllers/players/controller.py:1723](https://github.com/music-assistant/server/blob/306c090ad160207c6e6ce7ff887321c128c76ead/music_assistant/controllers/players/controller.py#L1723)). Multi-line comments explain review history or caller behaviour (constants.py 464-467, config/players.py 935-939, controller.py 1723-1727, 4392-4395, 4407). The private helpers have multi-line docstrings with :param lists, and _apply_native_volume_pin's docstring describes what its callers do. Project style wants one-line private docstrings and comments only on complex blocks.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

A few comments here are long and read like review history: what the frontend does, what callers catch, and so on. Could you cut them to a line where one is needed? The two private helpers can use one-line docstrings without the `:param` lists, per AGENTS.md.
````

- **minor**: Unrelated churn: volume_control_default ([music_assistant/controllers/config/players.py:934](https://github.com/music-assistant/server/blob/306c090ad160207c6e6ce7ff887321c128c76ead/music_assistant/controllers/config/players.py#L934)). _first_enabled_control_value(volume_options) is moved into a local variable that is used only once, which has nothing to do with the feature. Revert it to keep the diff minimal.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

`volume_control_default` is only used once and isn't needed for this feature. Could you revert it to the inline call to keep the diff minimal?
````

Prompt for a new Claude Code session:

````
Repo music-assistant/server, PR #6944 (branch thelad-dev:native-volume-pin, base dev). The PR adds an opt-in CONF_NATIVE_VOLUME player setting that PlayerController._apply_native_volume_pin writes through player.volume_set when volume_control is mapped to an external control. Fix two issues. (1) The pin is never applied to players that come online through an availability change rather than re-registration: Chromecast registers while unavailable (music_assistant/providers/chromecast/player.py sets _attr_available=False and flips it in _handle_connection_status), and Sonos reconnects without re-registering. In music_assistant/controllers/players/controller.py, in the player state-update handler where changed_values is checked for 'available' (near the trigger_player_update loop for group_members/synced_to/available), schedule self._apply_native_volume_pin(player) via self.mass.create_task(..., task_id=f'native_volume_pin_{player_id}') when 'available' changed and player.available is True. Catch and log MusicAssistantError the same way the register path does. Consider whether the register/register_or_update hooks are still needed (keep the initial register call for players that are already available). Add a test in tests/controllers/players/test_native_volume_pin.py that flips available False->True and asserts volume_set is awaited. (2) In music_assistant/constants.py, add depends_on_value_not=PLAYER_CONTROL_NATIVE to CONF_ENTRY_NATIVE_VOLUME so the frontend hides it in the default native case (keep hidden for players without VOLUME_SET), and update tests/controllers/config/test_player_control_entries.py to match. Optionally trim the overlong comments and private-method docstrings to one line, and revert the unrelated volume_control_default local in controllers/config/players.py. Run `pytest tests/controllers/players/test_native_volume_pin.py tests/controllers/config/test_player_control_entries.py` and `pre-commit run --all-files`. Do not post anything to GitHub.
````

</details>

<details><summary>[server#7009 Add BookOrbit audiobook music provider](https://github.com/music-assistant/server/pull/7009) `XL` `waiting for Copilot` · almost ready · waiting for author</summary>

**Author:** justinwoodland · **CI:** green · **Merge:** clean, 4 commits behind dev · **Head:** `f3db80fd` (reviewed; previously `3d61ff57`) · OzGav has a CHANGES_REQUESTED review on this head (2026-10-20 04:24Z); the author replied he will rework the icon, no new commit yet.

**Summary**

BookOrbit audiobook provider (XL, provider folder, tests and en.json only). CI is green; it merges cleanly onto dev and is 4 commits behind.
Since the last run the author narrowed the per-book except clause, iterated on icons, and added a provider-side updatedAt fingerprint cache plus an override of core _sync_library_audiobooks that re-saves books with overwrite=True.
That override replaces whole metadata blobs, and the fingerprint seeding marks failed books as applied. Both are problems, and OzGav already asked for changes on them.
The monochrome icon is still a shaded grayscale PNG at 10.8 KB (limit 5 KB, must be flat). The author says he is reworking it.
No usage-policy or migration concerns. The 15 earlier minors remain.
Waiting for author. A maintainer should decide whether the fingerprint cache stays at all.

**Copilot** (on head: false): Last Copilot review was on 3240bed0 (2026-10-18): 'Needs a closer look', no open issues. Its 45 inline comments over earlier commits were all resolved per its overview. It has not reviewed 3d61ff57 or f3db80fd.

**Claude review** (0 critical, 3 problems, 2 minor, plus the 15 earlier minors still present)

1. problem, [music_assistant/providers/bookorbit/__init__.py:1230](https://github.com/music-assistant/server/pull/7009/files): Override of core _sync_library_audiobooks re-saves books with overwrite=True

```
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

This override hooks into core's private sync loop and re-saves changed books with `overwrite=True`, which replaces the whole metadata blob (images and anything metadata providers added), not just the title. Could you remove `_sync_library_audiobooks` and `_apply_sole_provider_titles`? If titles should follow the provider, that's a core change for a separate issue.
```

2. problem, [music_assistant/providers/bookorbit/__init__.py:288](https://github.com/music-assistant/server/pull/7009/files): Fingerprints recorded for every catalog book, even when its library update failed

```
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

`_seed_applied_mapping_details_from_catalog` marks every catalog book as applied after the sync, including books whose update failed (core catches those per item), so they won't be retried until they change again. If there's no clean way to record only successful updates without hooking the core loop, dropping the fingerprint cache and raising the missing sync `details` as a core issue may be the simpler route.
```

3. problem, [music_assistant/providers/bookorbit/icon_monochrome.png:None](https://github.com/music-assistant/server/pull/7009/files): Monochrome icon is a shaded grayscale copy and 10.8 KB

```
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The monochrome icon is still a shaded grayscale copy of the colour icon and is about 10.8 KB, over the 5 KB limit. It needs to be a flat, single-colour shape, ideally an `icon_monochrome.svg` like most other providers ship, so the apps can tint it.
```

4. minor, [music_assistant/providers/bookorbit/__init__.py:895](https://github.com/music-assistant/server/pull/7009/files): Per-book exception tuple is partly redundant

```
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

`ClientResponseError` is already a `ClientError`, and the manifest ordering errors reach this point as `ProviderUnavailableError` through `_book_with_playback_order`. So `(ClientError, TimeoutError, ProviderUnavailableError)` should be enough, and dropping `TypeError`/`ValueError` keeps real bugs from being logged as a skipped book.
```

5. minor, [music_assistant/providers/bookorbit/constants.py:40](https://github.com/music-assistant/server/pull/7009/files): Comment describes history instead of current code

```
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The `# v2: bump when sole-provider overwrite is required…` comment explains the key's history rather than the constant, and it goes stale once the overwrite override is removed. Could you drop it?
```

**Suggested fix**

```diff
diff --git a/music_assistant/providers/bookorbit/__init__.py b/music_assistant/providers/bookorbit/__init__.py
index 7b30f9f00..348703d12 100644
--- a/music_assistant/providers/bookorbit/__init__.py
+++ b/music_assistant/providers/bookorbit/__init__.py
@@ -886,15 +886,8 @@ class BookOrbitProvider(MusicProvider):
         ) -> tuple[str, dict[str, Any] | None, Exception | None]:
             try:
                 book = await self._get_book_detail(book_id, card, semaphore)
-            except (
-                ClientResponseError,
-                ClientError,
-                TimeoutError,
-                ProviderUnavailableError,
-                TypeError,
-                ValueError,
-            ) as err:
-                # Per-book HTTP/network errors, missing audio, or a bad multipart file list.
+            except (ClientError, TimeoutError, ProviderUnavailableError) as err:
+                # HTTP/network errors, or a multipart file list the manifest cannot order.
                 self.logger.warning("BookOrbit book detail %s failed: %s", book_id, err)
                 # Only record skips inside an active library sync (deletion protection).
                 if SYNC_RUN_STATE.get() is not None:
@@ -1220,47 +1213,3 @@ class BookOrbitProvider(MusicProvider):
             if artist not in found:
                 found.append(artist)
         return found[:limit]
-
-    async def _sync_library_audiobooks(self) -> set[int]:
-        """
-        Sync audiobooks, then overwrite sole-provider titles core otherwise keeps.
-
-        Core ``AudiobooksController._update_library_item`` keeps ``cur_item.name`` unless
-        ``overwrite=True``, so a normal sync update can refresh mappings/metadata while
-        leaving a stale title. Repair titles for books whose ``updatedAt`` fingerprint
-        changed (or was missing) on this run.
-        """
-        fingerprints_before = dict(self._applied_mapping_details)
-        cur_db_ids = await super()._sync_library_audiobooks()
-        changed_ids = {
-            book_id
-            for book_id, book in self._catalog.items()
-            if fingerprints_before.get(book_id) != str(book.get("updatedAt") or "")
-        }
-        await self._apply_sole_provider_titles(changed_ids)
-        return cur_db_ids
-
-    async def _apply_sole_provider_titles(self, book_ids: set[str]) -> None:
-        """Overwrite library titles for sole-provider books whose fingerprint changed."""
-        if not book_ids:
-            return
-        controller = self.mass.music.audiobooks
-        for book_id in book_ids:
-            book = self._catalog.get(book_id)
-            if book is None:
-                continue
-            prov_item = parse_audiobook(
-                book, provider_instance_id=self.instance_id, base_url=self.base_url
-            )
-            library_item = await controller.get_library_item_by_prov_mappings(
-                prov_item.provider_mappings
-            )
-            if library_item is None:
-                continue
-            if {x.provider_instance for x in library_item.provider_mappings} != {self.instance_id}:
-                continue
-            if library_item.name == prov_item.name and (library_item.sort_name or "") == (
-                prov_item.sort_name or ""
-            ):
-                continue
-            await controller.update_item_in_library(library_item.item_id, prov_item, overwrite=True)
diff --git a/music_assistant/providers/bookorbit/constants.py b/music_assistant/providers/bookorbit/constants.py
index 80a9d2deb..35a63e817 100644
--- a/music_assistant/providers/bookorbit/constants.py
+++ b/music_assistant/providers/bookorbit/constants.py
@@ -37,7 +37,6 @@ CACHE_EXPIRATION_BOOK = 24 * 3600
 # Last-applied audiobook ProviderMapping.details (updatedAt) per book id for library sync.
 # Sync-details rows omit mapping.details, so the provider remembers what it last wrote.
 CACHE_CATEGORY_LIBRARY_FINGERPRINTS = 1
-# v2: bump when sole-provider overwrite is required so stale titles are force-refreshed once.
 CACHE_KEY_LIBRARY_FINGERPRINTS = "audiobook_mapping_details_v2"
 CACHE_EXPIRATION_LIBRARY_FINGERPRINTS = 86400 * 365
 # Batch size for browse-time library lookups by provider item id.
diff --git a/tests/providers/bookorbit/test_sync.py b/tests/providers/bookorbit/test_sync.py
index 6602f8508..2be4b2c9c 100644
--- a/tests/providers/bookorbit/test_sync.py
+++ b/tests/providers/bookorbit/test_sync.py
@@ -725,46 +725,6 @@ async def test_sync_library_forces_catalog_refresh(provider: BookOrbitProvider)
     fetch.assert_awaited_once()
 
 
-@pytest.mark.asyncio
-async def test_apply_sole_provider_titles_overwrites_stale_name(
-    provider: BookOrbitProvider, book_audiobook: dict[str, Any]
-) -> None:
-    """Fingerprint-changed sole-provider books must update with overwrite=True for titles."""
-    book_id = str(book_audiobook["id"])
-    provider.base_url = "http://bo"
-    provider._catalog = {book_id: {**book_audiobook, "title": "New Title", "subtitle": None}}
-    mapping = ProviderMapping(
-        item_id=book_id,
-        provider_domain="bookorbit",
-        provider_instance=provider.instance_id,
-        in_library=True,
-        is_unique=True,
-    )
-    library_item = Audiobook(
-        item_id="10",
-        provider="library",
-        name="Old Title",
-        provider_mappings={mapping},
-        duration=1,
-    )
-    update = AsyncMock(return_value=library_item)
-    with (
-        patch.object(
-            provider.mass.music.audiobooks,
-            "get_library_item_by_prov_mappings",
-            AsyncMock(return_value=library_item),
-        ),
-        patch.object(provider.mass.music.audiobooks, "update_item_in_library", update),
-    ):
-        await provider._apply_sole_provider_titles({book_id})
-
-    update.assert_awaited_once()
-    assert update.await_args is not None
-    assert update.await_args.args[0] == "10"
-    assert update.await_args.kwargs["overwrite"] is True
-    assert update.await_args.args[1].name == "New Title"
-
-
 @pytest.mark.asyncio
 async def test_sync_library_persists_applied_mapping_details(
     provider: BookOrbitProvider, book_audiobook: dict[str, Any]

```

```
Repo: music-assistant/server. PR #7009 "Add BookOrbit audiobook music provider" (head branch of justinwoodland's fork; fetch with `git fetch origin pull/7009/head:bookorbit-7009 && git checkout bookorbit-7009`). Base branch: dev.

Read CLAUDE.md first (it covers the docstring/comment style and the rule that a new-provider PR only touches its own folder, tests and en.json).

Fix these review findings (OzGav, CHANGES_REQUESTED on f3db80fd):
1. Remove the override `BookOrbitProvider._sync_library_audiobooks` and the helper `_apply_sole_provider_titles` in music_assistant/providers/bookorbit/__init__.py. They hook core's private sync loop and call `update_item_in_library(..., overwrite=True)`, which replaces the whole metadata blob. Remove the test `test_apply_sole_provider_titles_overwrites_stale_name` in tests/providers/bookorbit/test_sync.py and the `# v2: bump when sole-provider overwrite…` comment in constants.py.
2. In `_load_catalog_books._load_book`, narrow the except tuple to `(ClientError, TimeoutError, ProviderUnavailableError)`. ClientResponseError is a ClientError, and TypeError/ValueError from manifest ordering already arrive as ProviderUnavailableError through `_book_with_playback_order`.
3. Do NOT decide alone on the fingerprint cache (`_applied_mapping_details`, which records every catalog book as applied even when its update failed). Ask the developer whether to drop the cache entirely or keep it. If it stays, find a way to keep failed books out of the recorded fingerprints without overriding core sync methods.
4. The monochrome icon must be a flat single-colour shape under 5 KB, preferably `icon_monochrome.svg` (delete icon_monochrome.png). This needs a human-made asset; leave a TODO for the author if you can't produce a faithful flat glyph.

A unified diff for items 1 and 2 is in the triage result (`suggested_fix.diff`).

Test: `pytest tests/providers/bookorbit` and `pre-commit run --all-files` (needs Python 3.14 via scripts/setup.sh). Don't post anything on GitHub.
```

</details>

<details><summary>[server#7015 Fix Sendspin display Play routing to static groups](https://github.com/music-assistant/server/pull/7015) `L` `waiting for Copilot` · ready to merge · needs maintainer attention</summary>

**Author:** teancom · **CI:** green (CodeQL python still running) · **Mergeable:** blocked (needs approval); 124 commits behind dev, merges cleanly · **Head:** `003c4370`

**Summary**

A Sendspin display on its own now accepts Play and forwards it to the single enabled, available static group it belongs to. Play is only advertised when there is exactly one such target, refreshed on player add/update/remove/config events; a display following an audio leader is left alone.
The new commit fixes everything from maximmaxim345's review and the earlier triage problem (Play advertised on every display, warning level, private attribute in tests). The one-line edit to an existing test only adds a mock for the new subscription.
Two optional minors remain. Not auto-approved: sendspin is excluded and Copilot has not reviewed the head.

**Next move:** a maintainer review and merge once Copilot has covered the head. The PR body ticks "New feature" but it is a bugfix; the box drives the label and release notes.

**Copilot** (on head: false, blocking: False): reviewed 3f25de15 (approval recommended, 0 findings). Not on head `003c4370`; a re-request was sent but did not show up on the timeline.

**Claude review**

- **minor**: Class attribute declared between methods ([music_assistant/providers/sendspin/player.py:2647](https://github.com/music-assistant/server/blob/003c4370fc7509633f756161da56216041a06be6/music_assistant/providers/sendspin/player.py#L2647)). `_unsub_player_events` sits between two methods while other instance state is set in `__init__`.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Small style nit: `_unsub_player_events` is declared as a class attribute between `group_event_cb` and `_subscribe_client_callbacks`. Could you move it to the top of the class (or set it in `__init__` like `unsub_event_cb`) so the instance state is in one place?
````

- **minor**: Subscription is never released for a disabled display ([music_assistant/providers/sendspin/player.py:2653](https://github.com/music-assistant/server/blob/003c4370fc7509633f756161da56216041a06be6/music_assistant/providers/sendspin/player.py#L2653)). `mass.subscribe` runs from the constructor, and `players.register()` skips a disabled player without unsubscribing, so each reconnect leaves a subscribed object behind. Low impact.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The new `mass.subscribe` runs from the constructor. When `players.register()` skips a disabled display, nothing ever unsubscribes it, so each reconnect of a disabled display leaves a subscribed player object behind. Could the provider call `_unsubscribe_client_callbacks()` when register skips the player, or could the subscription move to a hook that only runs for registered players?
````
</details>

<details><summary>[aiosonos#190 Bump ruff from 0.15.17 to 0.17.1](https://github.com/music-assistant/aiosonos/pull/190) `S` · almost ready · needs maintainer attention</summary>

**Author:** dependabot[bot] · **Head:** `016656c5` · **Attention since:** 2026-10-19T20:31:58Z

**Summary**

Dependabot bump of ruff to 0.17.1 (pyproject.toml only). The jump from 0.15.x to 0.17 is a pre-1.0 minor release line change and the lint check fails on the new version, so it is not auto-approved. Replaces closed #186.

**Next move:** A maintainer should fix the new lint findings (or pin ruff) before merging.

**Copilot:** No Copilot gate for aiosonos.

**Claude review** (0 critical, 1 problems, 0 minor)

1. **problem**, [pyproject.toml](https://github.com/music-assistant/aiosonos/blob/016656c556040f43a9e2ca7e65bf4d3aab9ece2f/pyproject.toml): lint fails on ruff 0.17.1. The `lint` check is red on the head, so the new ruff version reports findings in current code.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The `lint` check fails with ruff 0.17.1. Could the new findings be fixed in this PR (or ruff held back) before it merges?
````

**Suggested fix**

No single patch; the minor findings above can be handled in one commit.

````
Repo: music-assistant/aiosonos. PR: #190 (Bump ruff from 0.15.17 to 0.17.1). Check out the PR branch. Fix these findings: (1) pyproject.toml: lint fails on ruff 0.17.1. Keep the change minimal and follow the repo's CLAUDE.md. Test with the repo's test suite and linters (server: `pytest` and `pre-commit run --all-files`; frontend: `pnpm exec vue-tsc --noEmit`, `pnpm lint:check`, `pnpm test:run`).
````

</details>
