## Run summary

- **Run 2026-12-01 08:51 UTC (gate-triggered, 4 PRs, nothing posted):** [server#8377](https://github.com/music-assistant/server/pull/8377): MarvinSchenkel approved the current head, so it is maintainer approved, ready to merge. [server#8371](https://github.com/music-assistant/server/pull/8371) (new in the dashboard): the responder's recheck found the cliairplay v0.5.20 bump fixed; the head is only a rebase (own diff identical, bump landed on `dev` via #8383), ready to merge, needs another maintainer's approval (airplay). [server#8392](https://github.com/music-assistant/server/pull/8392) (new): docs-only, responder review clean, ready to merge, needs a maintainer's approval, and developers.music-assistant.io#23 should merge first. [aioslimproto#636](https://github.com/music-assistant/aioslimproto/pull/636): Marvin posted a test build and asked the reporter in support#6800; no reply yet, hardware test still unconfirmed, waiting for author. Approved: none. Queued: none. SLA breaches: none new. Reporter replies: none. Fixed a broken matrix separator row. Failures: none.
- **Run 2026-12-01 07:51 UTC (gate-triggered, 2 PRs):** [server#8386](https://github.com/music-assistant/server/pull/8386) was already approved by the responder at marcelveldt's request on the current head (261c5e7, rebase, same own change); GPT and Sage ok, no findings, and marcelveldt merged it at 07:53 UTC, so it drops off. [server#8391](https://github.com/music-assistant/server/pull/8391) (Sonos hiccup fix) was rebased onto dev with an identical own change, so the responder's clean review carries over, GPT and Sage ok (one Sage minor on a test name, not posted), hardware confirmed on a Sonos Beam; ready to merge but not approved, since sonos is excluded from auto-approval: it needs another maintainer's approval or marcelveldt's `@Bot-MArley approve`. Nothing posted by this run. Approved: none by this run. Queued: none. Failures: none.
- **Run 2026-12-01 07:05 UTC (gate-triggered, 3 PRs):** [server#8390](https://github.com/music-assistant/server/pull/8390) is new and needs a maintainer decision: maximmaxim345 asked `@Bot-MArley approve`, review is clean (responder review reused, GPT and Sage ok, CI green), but it is a Sendspin player provider and the author only tested with `sendspin-cpp-cli` (a software client), so I did not approve. Please say if that counts as a hardware test. [server#8332](https://github.com/music-assistant/server/pull/8332) and [server#8344](https://github.com/music-assistant/server/pull/8344): repeat rechecks by MarvinSchenkel at unchanged heads, nothing new, nothing posted. Approved: none. Queued: none. Failures: none.
- **Run 2026-12-01 04:45 UTC (gate-triggered, 3 PRs, comments and reviews only):** [server#8233](https://github.com/music-assistant/server/pull/8233) now has a merge conflict and OzGav asked the author to resolve it, so it moves from ready to merge to almost ready, waiting for author. [server#8382](https://github.com/music-assistant/server/pull/8382) got two new open points from OzGav (APEv2 mapping with a test, and a targeted checksum reset in the migration), still almost ready, waiting for author. [server#8389](https://github.com/music-assistant/server/pull/8389) (Lokalise sync) was approved by OzGav on the current head: maintainer approved, ready to merge. Nothing posted on GitHub (heads unchanged, points already made by the maintainer). Approved: none. Queued: none. Failures: none.
- **Run 2026-12-01 03:52 UTC (gate-triggered, 11 PRs):** Approved by Bot-MArley: eight dependabot bumps in frontend, [#3377](https://github.com/music-assistant/frontend/pull/3377) marked, [#3378](https://github.com/music-assistant/frontend/pull/3378) @tanstack/vue-form, [#3379](https://github.com/music-assistant/frontend/pull/3379) typescript-eslint, [#3381](https://github.com/music-assistant/frontend/pull/3381) dompurify, [#3383](https://github.com/music-assistant/frontend/pull/3383) eslint, [#3384](https://github.com/music-assistant/frontend/pull/3384) vite, [#3385](https://github.com/music-assistant/frontend/pull/3385) lint-staged, [#3386](https://github.com/music-assistant/frontend/pull/3386) vue-i18n (patch/minor, CI green, lockfile hashes verified against the npm registry, GPT and Sage clean). Not approved: [frontend#3380](https://github.com/music-assistant/frontend/pull/3380) reka-ui (CI tests fail in 3 shards) and [frontend#3382](https://github.com/music-assistant/frontend/pull/3382) @vue/test-utils (release notes list a breaking change about prop reactivity). [server#8389](https://github.com/music-assistant/server/pull/8389) is a Lokalise sync by github-actions[bot], clean, a maintainer merges. All bumps also change the transitive `postcss` 8.5.33 → 8.5.34 in the lockfile (real release, hash verified), seen as harmless. Queued: none. Failures: none.
- **Run 2026-12-01 02:52 UTC (gate-triggered, 2 PRs):** Reviews posted on [frontend#3376](https://github.com/music-assistant/frontend/pull/3376) (Lokalise sync, XL, no findings, ready to merge, a maintainer merges) and [server#8388](https://github.com/music-assistant/server/pull/8388) (frontend 2.17.386 bump, no findings, wheel hash verified; not approved because CI `test` failed, `pytest 1/3` cancelled, so it needs a re-run). Both new, needing maintainer attention. Approved: none. Queued: none. Failures: none.
- **Run 2026-12-01 01:10 UTC (gate-triggered, 1 PR):** [server#8332](https://github.com/music-assistant/server/pull/8332) head only rebased onto `dev` (PR diff identical to the reviewed head, merges cleanly), so earlier verdict kept (ready to merge, needs another maintainer's approval), nothing posted. Approved: none. Queued: none. Failures: none.
- **Carried over from the 23:44 UTC run (7 PRs):**
  - **Reviews posted:** [mobile-app#1462](https://github.com/music-assistant/mobile-app/pull/1462) (full review, no critical or problem, ready to merge, a maintainer approves and merges). Nothing else needed a post.
  - **Needs maintainer attention (new):** [server#8342](https://github.com/music-assistant/server/pull/8342): OzGav approved the current head, ready to merge. [server#8274](https://github.com/music-assistant/server/pull/8274): OzGav commented `@Bot-MArley approve` again (23:27), still no poller record, so no approval was given; another maintainer approves it or an admin asks. [server#8335](https://github.com/music-assistant/server/pull/8335): bot-approved; OzGav waits a little for jfeil's comment before merging.
  - **Rechecked, unchanged:** [server#8344](https://github.com/music-assistant/server/pull/8344) head only merges `dev` in (PR's own diff identical, no new post). [server#8377](https://github.com/music-assistant/server/pull/8377): OzGav asked hatharry for his view, no answer yet. [server#8382](https://github.com/music-assistant/server/pull/8382): OzGav says it needs a documentation PR, waiting for author.
  - **Approved this run:** none. **Queued on request:** none. Schema collisions: none new. Reporter replies: not checked (not `daily`). Copilot reviews are off. Failures: none.

| status | ready to merge | almost ready | not ready yet | auto approved |
|---|---|---|---|---|
|  needs maintainer attention | [server#8386](https://github.com/music-assistant/server/pull/8386) Show the announcement volume setting a speaker really uses (M, approved by the bot at marcelveldt's request); [server#8391](https://github.com/music-assistant/server/pull/8391) Keep a Sonos track playing when the speaker reports a hiccup it recovers from (M, needs maintainer approval: sonos is excluded from auto-approval); [frontend#3376](https://github.com/music-assistant/frontend/pull/3376) Lokalise translations update (XL); [mobile-app#1462](https://github.com/music-assistant/mobile-app/pull/1462) Book progress refinements (L); [server#8373](https://github.com/music-assistant/server/pull/8373) Keep the end of a track after seeking in an MP3 stream (S, behind dev, approved by the bot at marcelveldt's request); [server#8337](https://github.com/music-assistant/server/pull/8337) Remember the exact length of a track for the next time it plays (M, approved by the bot at marcelveldt's request); [server#8369](https://github.com/music-assistant/server/pull/8369) Turn Smart Fades off on systems below its recommended hardware (M, approved by the bot at marcelveldt's request, backport label); [server#8328](https://github.com/music-assistant/server/pull/8328) Add tests for the audio helpers (L, needs maintainer approval: core test file, spec 1/1); [server#8329](https://github.com/music-assistant/server/pull/8329) Add tests for the Sendspin proxy (M, needs maintainer approval: core test file, spec 1/1); [mobile-app#1455](https://github.com/music-assistant/mobile-app/pull/1455) Choose the provider of a new playlist (L); [server#8317](https://github.com/music-assistant/server/pull/8317) Fix a speaker that won't turn off while its sync group changes leader (M, needs maintainer approval: core controller code); [server#8310](https://github.com/music-assistant/server/pull/8310) Stop showing the output channel mode on a Sendspin bridge (M, behind dev, approved by the bot at marcelveldt's request); [desktop-app#268](https://github.com/music-assistant/desktop-app/pull/268) Fix Discord activity reply matching and retries (M); [server#8311](https://github.com/music-assistant/server/pull/8311) Bump wiim from 0.3.1 to 0.4.1 (S, needs maintainer approval: dependency change, the repo's dependency workflow handles it); [server#8312](https://github.com/music-assistant/server/pull/8312) Bump tomli from 2.4.1 to 2.5.0 (S, test-only dependency); [server#8313](https://github.com/music-assistant/server/pull/8313) Bump yoto-api from 4.5.1 to 4.6.0 (S, needs maintainer approval: dependency change; OzGav asked codeowner pantsman0 whether to merge); [frontend#3373](https://github.com/music-assistant/frontend/pull/3373) Show a podcast's episode count from the server (S, needs server#8305 merged first); [server#8305](https://github.com/music-assistant/server/pull/8305) Keep a library podcast's episode count up to date (M, behind dev, needs maintainer approval: core code, the author can comment `@Bot-MArley approve`); [frontend#3372](https://github.com/music-assistant/frontend/pull/3372) Pick the right plural form in background task schedule labels (M, reporter confirmed the translations are updated); [server#8320](https://github.com/music-assistant/server/pull/8320) Playback quality: universal group members lossless on Sonos (L, approved by Bot-MArley 07:00 UTC at marcelveldt's request); [server#8323](https://github.com/music-assistant/server/pull/8323) Keep a universal group together when a speaker briefly stops playing (S, approved by Bot-MArley 06:59 UTC at marcelveldt's request); [server#8301](https://github.com/music-assistant/server/pull/8301) Playback quality: a universal group follows the setting of each member (L, approved by Bot-MArley 13:44 UTC at marcelveldt's request, behind dev); [server#8299](https://github.com/music-assistant/server/pull/8299) Playback quality: separate settings for radio and live sources (XL, approved by the bot at marcelveldt's request, behind dev); [server#8296](https://github.com/music-assistant/server/pull/8296) [Backport to stable] 2.10.15 (M, stable, needs maintainer approval: core code in a bot-opened backport, `test` still running); [server#8287](https://github.com/music-assistant/server/pull/8287) Play from another account when your Spotify account is playing on another device (L, needs maintainer approval: core code, the author can comment `@Bot-MArley approve`); [server#8288](https://github.com/music-assistant/server/pull/8288) Add a party mode to Hue and LIFX Lights Sync (M, needs maintainer approval: two providers and the shared analyzer); [server#8286](https://github.com/music-assistant/server/pull/8286) Sync OpenSubsonic library and album tracks without per-track lyrics fetches (M, behind dev, needs maintainer approval: first-time contributor); [server#8281](https://github.com/music-assistant/server/pull/8281) Play playlist songs from your other services when the playlist's own service cannot play them (XL, needs another maintainer's approval: core code, XL); [server#8267](https://github.com/music-assistant/server/pull/8267) Let Refresh item fix an artist that got another artist's MusicBrainz details (L, needs maintainer approval: core code, author is a maintainer); [server#8270](https://github.com/music-assistant/server/pull/8270) Add recommended albums and playlists to Apple Music recommendations (L, maintainer approved, ready to merge); [frontend#3349](https://github.com/music-assistant/frontend/pull/3349) Ignore the release of the press that opened the item menu (S, behind main; a maintainer may ask for a before/after clip); [frontend#3345](https://github.com/music-assistant/frontend/pull/3345) Fix the Music Quiz dashboard on older Cast receivers (S); [server#8200](https://github.com/music-assistant/server/pull/8200) Update airplay-cli to v0.5.19 (S, maintainer approved, ready to merge, dependency bump outside providers/ so no bot approval); [server#8201](https://github.com/music-assistant/server/pull/8201) Squeezelite: connect a player in its saved power state (M, needs maintainer approval: first-time contributor); [server#8230](https://github.com/music-assistant/server/pull/8230) Let the stream of a sync group follow the group's leader (M, needs maintainer approval: core code, the author can comment `@Bot-MArley approve`); [server#8202](https://github.com/music-assistant/server/pull/8202) Lokalise translations update (L, translation sync, needs maintainer approval: outside providers/); [server#8188](https://github.com/music-assistant/server/pull/8188) Play podcast episodes from Spotify playlists instead of failing on them as tracks (M, needs maintainer approval: first-time contributor); [server#8189](https://github.com/music-assistant/server/pull/8189) Apply quick small volume changes on Sonos speakers playing over AirPlay (M, needs maintainer approval: airplay, hardware tested); [aioslimproto#628](https://github.com/music-assistant/aioslimproto/pull/628) Restore the power state of a connecting player like LMS (M); [desktop-app#264](https://github.com/music-assistant/desktop-app/pull/264) Lokalise translations update (M); [frontend#2615](https://github.com/music-assistant/frontend/pull/2615) Add MilkDrop preset curator with live preview to the visualizer settings (L, 🟡 5.3d); [frontend#2617](https://github.com/music-assistant/frontend/pull/2617) MilkDrop visualizer on cast dashboards (XL, 🟡 5.3d); [frontend#3164](https://github.com/music-assistant/frontend/pull/3164) Add the allow explicit content switch to user management (S, 🔴 11.1d); [frontend#3178](https://github.com/music-assistant/frontend/pull/3178) Show public playlists on supported artist pages (M); [frontend#3311](https://github.com/music-assistant/frontend/pull/3311) Open a service's page from the provider icons in the banner (M, behind main); [frontend#3312](https://github.com/music-assistant/frontend/pull/3312) Lokalise translations update (XL); [frontend#3316](https://github.com/music-assistant/frontend/pull/3316) Bump typescript-eslint from 8.72.1 to 8.73.0 (M, needs maintainer approval: lockfile also refreshes unrelated packages (rule: only the bumped packages change); maintainer decides); [frontend#3317](https://github.com/music-assistant/frontend/pull/3317) Bump lint-staged from 17.6.0 to 17.6.1 (M, needs maintainer approval: lockfile also refreshes unrelated packages (rule: only the bumped packages change); maintainer decides); [frontend#3318](https://github.com/music-assistant/frontend/pull/3318) Bump vue from 3.5.45 to 3.5.46 (L, needs maintainer approval: lockfile also re-resolves unrelated @babel/* and @emotion/serialize (csstype) packages onto versions already in the lockfile (rule: only the); [frontend#3322](https://github.com/music-assistant/frontend/pull/3322) Bump eslint from 10.14.0 to 10.15.0 (M, needs maintainer approval: lockfile also refreshes unrelated packages (rule: only the bumped packages change); maintainer decides); [frontend#3324](https://github.com/music-assistant/frontend/pull/3324) Bump vite-plugin-webfont-dl from 3.13.1 to 3.14.1 (M, needs maintainer approval: lockfile also refreshes unrelated packages (rule: only the bumped packages change); maintainer decides); [frontend#3333](https://github.com/music-assistant/frontend/pull/3333) Add track release year rule to smart playlists (M, behind main, waits on server#8133); [frontend#3337](https://github.com/music-assistant/frontend/pull/3337) Add config form validation and move the unsaved-changes dialog to shadcn-vue (L, spec in scope; validation tests added); [frontend#3338](https://github.com/music-assistant/frontend/pull/3338) Move the config dropdowns to the shadcn-vue select (L, spec in scope); [frontend#3339](https://github.com/music-assistant/frontend/pull/3339) Move the config text, number and password fields to shadcn-vue (L, spec in scope); [frontend#3340](https://github.com/music-assistant/frontend/pull/3340) Move the config list of text values to the shadcn-vue tags input (M, spec in scope); [mobile-app#1417](https://github.com/music-assistant/mobile-app/pull/1417) Report a silent device audio share as signal absent so the server autostops it (L, behind main); [mobile-app#1432](https://github.com/music-assistant/mobile-app/pull/1432) feat: allow tapping Now Playing artwork to open lyrics (S, open maintainer point: remon1496 suggests closing it, asked formatBCE and seadowg); [server#7926](https://github.com/music-assistant/server/pull/7926) Keep a track's length when its source stops short (XL, maintainer approved, needs maintainer approval: core stream code); [server#7970](https://github.com/music-assistant/server/pull/7970) AirPlay: start a group with the members that connect (M, needs maintainer approval: AirPlay is an excluded provider and the author is a first-time contributor: a maintainer approves it); [server#8060](https://github.com/music-assistant/server/pull/8060) Keep release tests independent of local Git signing settings (S); [server#8081](https://github.com/music-assistant/server/pull/8081) Crossfade and hand over the next track on direct PCM queue streams (L, needs maintainer approval: core code outside a single provider); [server#8082](https://github.com/music-assistant/server/pull/8082) Play Sendspin queues track by track, switching formats without a restart (XL, approve requested, maintainer approved, backlog link to check); [server#8093](https://github.com/music-assistant/server/pull/8093) Keep a sync group playing when its AirPlay leader drops out (XL, needs maintainer approval: airplay, XL); [server#8100](https://github.com/music-assistant/server/pull/8100) Check a radio station again after its address could not be reached (M, backport, needs maintainer approval: changes core code in controllers/streams/audio.py: an admin comments `@Bot-MArley approve`, otherwise another maintainer approves); [server#8105](https://github.com/music-assistant/server/pull/8105) Check broad error catches in the last six providers (M, needs maintainer approval: 28 files across six providers, spec 1/1); [server#8108](https://github.com/music-assistant/server/pull/8108) Fix the end of some Spotify songs being cut off (S, needs maintainer approval: spotify is an excluded provider); [server#8110](https://github.com/music-assistant/server/pull/8110) Offer the NTP timing streaming mode on HomePods and Apple TVs (S, maintainer approved); [server#8112](https://github.com/music-assistant/server/pull/8112) Keep a group silent when you stop it while it changes leader (M, needs maintainer approval: core code); [server#8115](https://github.com/music-assistant/server/pull/8115) Bump CodSpeedHQ/action from 5.6.3 to 5.8.0 (S, needs maintainer approval: CI workflow, outside providers); [server#8123](https://github.com/music-assistant/server/pull/8123) Fix a Sonos speaker not starting other music while it still plays (S, backport?, approved at marcelveldt's request, merge needs a request); [server#8125](https://github.com/music-assistant/server/pull/8125) Keep volume working on a speaker after its group stops (M, maintainer approved, approve requested, behind dev); [server#8127](https://github.com/music-assistant/server/pull/8127) Fix Spotify Connect hanging after a stop with go-librespot (S, needs maintainer approval: spotify_connect is excluded, so the author comments `@Bot-MArley approve`); [server#8128](https://github.com/music-assistant/server/pull/8128) Stop searching music services for every local album in the background (XL, backport, needs maintainer approval: XL and core code, so the author comments `@Bot-MArley approve`); [server#8129](https://github.com/music-assistant/server/pull/8129) Fix Spotify Connect staying silent when playback starts outside the Spotify app (S, needs maintainer approval: spotify_connect is excluded, so the author comments `@Bot-MArley approve`); [server#8136](https://github.com/music-assistant/server/pull/8136) Spotify: halve the requests for opening and playing albums (M, behind dev, needs maintainer approval: spotify provider, `@Bot-MArley approve` lifts it); [server#8138](https://github.com/music-assistant/server/pull/8138) Fix short audio gaps in live inputs when the server briefly stalls (M, maintainer approved); [server#8139](https://github.com/music-assistant/server/pull/8139) Don't make AirPlay speakers wait 30 seconds for a source that refuses to play (M, maintainer approved); [server#8148](https://github.com/music-assistant/server/pull/8148) Fix WAV playback on Sonos for hi-res tracks and with crossfade enabled (S, needs maintainer approval: core code, author is a lead: an admin comments `@Bot-MArley approve`); [server#8153](https://github.com/music-assistant/server/pull/8153) Add iHeartRadio artist radio and live radio recommendations (S, needs maintainer approval: shared strings files, spec n/a); [server#8154](https://github.com/music-assistant/server/pull/8154) Load dev providers from several folders (M, maintainer approved (MarvinSchenkel, 691e6f8)); [server#8155](https://github.com/music-assistant/server/pull/8155) Sonos: keep crossfade after replacing upcoming tracks (S, maintainer approved, approve requested by marcelveldt, spec n/a); [support#6763](https://github.com/music-assistant/support/pull/6763) Bump actions/setup-node from 7.0.0 to 7.1.0 (S, 🔴 39.0d); [support#6764](https://github.com/music-assistant/support/pull/6764) Bump actions/create-github-app-token from 3.2.0 to 3.3.0 (S, 🔴 39.0d); [support#6765](https://github.com/music-assistant/support/pull/6765) Bump actions/download-artifact from 8.0.1 to 8.0.2 (S, 🔴 39.0d); [support#6766](https://github.com/music-assistant/support/pull/6766) Bump actions/upload-artifact from 7.0.1 to 7.0.2 (S, 🔴 39.0d); [mobile-app#1418](https://github.com/music-assistant/mobile-app/pull/1418) Read device audio on a dedicated audio thread and bound the source send queue (M, behind main, maintainer said bring it); [aiosonos#213](https://github.com/music-assistant/aiosonos/pull/213) Keep Dependabot auto-approve working without `pull_request_target` (S); [client#368](https://github.com/music-assistant/client/pull/368) Keep Dependabot auto-approve working without `pull_request_target` (S); [frontend#3344](https://github.com/music-assistant/frontend/pull/3344) Keep PR automation working without `pull_request_target` (L, spec n/a); [models#494](https://github.com/music-assistant/models/pull/494) Keep PR automation working without `pull_request_target` (M); [server#8185](https://github.com/music-assistant/server/pull/8185) Keep PR automation working without `pull_request_target` (L, CodeQL alert to triage); [frontend#3346](https://github.com/music-assistant/frontend/pull/3346) Update the Web player to sendspin-js 6.1.0 (S); [frontend#3343](https://github.com/music-assistant/frontend/pull/3343) Let the owner choose when a shared account plays for others (L); [frontend#3347](https://github.com/music-assistant/frontend/pull/3347) Browse the Marketplace from one toolbar, with smaller cards (XL, behind main); [server#7271](https://github.com/music-assistant/server/pull/7271) Keep a WiiM seek from jumping ahead by the previous stream's position (M, needs maintainer approval: PR body still says not tested on hardware, but Marvin tested it); [server#8083](https://github.com/music-assistant/server/pull/8083) Replace a Sendspin next track that was already sent without a restart (L, needs maintainer approval: core code and sendspin, ask again with `@Bot-MArley approve` for this head); [frontend#3348](https://github.com/music-assistant/frontend/pull/3348) Show music sources in a list with columns, or as Marketplace cards (L, stacked on #3347); [server#8021](https://github.com/music-assistant/server/pull/8021) Show the codec and bitrate on squeezelite players (S, maintainer approved, ready to merge); [server#8194](https://github.com/music-assistant/server/pull/8194) Stop a Sonos in flow mode from replaying tracks at the end of a stream (M, maintainer approved, ready to merge); [frontend#3352](https://github.com/music-assistant/frontend/pull/3352) Give a player's output protocols and player controls their own settings pages (XL); [frontend#3354](https://github.com/music-assistant/frontend/pull/3354) Save settings from one bar at the bottom of the page (L); [server#8216](https://github.com/music-assistant/server/pull/8216) Developer guide: when a provider moves to the community catalog (S, approved before latest changes, doc only; needs maintainer approval: outside providers/, the author can comment `@Bot-MArley approve` again); [server#8218](https://github.com/music-assistant/server/pull/8218) Add a skip command for players (M, approved on request, schema bump 127 lands with #8068, maintainer merges); [server#8226](https://github.com/music-assistant/server/pull/8226) ⬆️ Update music-assistant-models to 1.1.253 (S, dependency bump outside providers/ so no bot approval, pytest still running); [server#7541](https://github.com/music-assistant/server/pull/7541) Keep Spotify Connect playback positions to the millisecond (M, needs maintainer approval: spotify_connect is excluded from auto-approval); [server#8233](https://github.com/music-assistant/server/pull/8233) Report WiiM device inputs and external streaming services as the active source (L, needs maintainer approval: first-time contributor, hardware tested); [server#8234](https://github.com/music-assistant/server/pull/8234) Keep a track starting fast after a player drops a request (M, approved by Bot-MArley at marcelveldt's request, say `@Bot-MArley merge` to queue); [server#8236](https://github.com/music-assistant/server/pull/8236) Keep a paused squeezelite player from playing again by itself (S, needs maintainer approval: squeezelite and a dependency pin, add `dependencies-reviewed`, hardware tested); [frontend#3362](https://github.com/music-assistant/frontend/pull/3362) Anchor long-press menus to the touch position (S, behind main); [server#8251](https://github.com/music-assistant/server/pull/8251) Alexa: default the flow mode sample rate to 48 kHz (S, needs maintainer approval: first-time contributor); [frontend#3366](https://github.com/music-assistant/frontend/pull/3366) Keep the add button visible on phones in settings lists (S, behind main); [server#8256](https://github.com/music-assistant/server/pull/8256) Remove unused status call from Spotify Connect's go-librespot client (S, maintainer approved, approve requested); [server#8253](https://github.com/music-assistant/server/pull/8253) Let two speakers read a track with crossfade at the same time (L, maintainer approved, approve requested); [server#8259](https://github.com/music-assistant/server/pull/8259) Playback quality: a radio station at the compressed level shows its titles on a Sonos speaker (M, maintainer approved, approve requested); [server#8263](https://github.com/music-assistant/server/pull/8263) Keep a Sonos sync group playing when its leader is taken out in the Sonos app (M, needs maintainer approval: changes core code in player_protocol.py, approve requested but not yet recorded); [server#8252](https://github.com/music-assistant/server/pull/8252) Alexa: send the player id and track timing to the skill (S, needs maintainer approval: first-time contributor, hardware test confirmed, behind dev); [aioslimproto#624](https://github.com/music-assistant/aioslimproto/pull/624) Give a player its gain back after a power-on (S, verify label missing); [aioslimproto#626](https://github.com/music-assistant/aioslimproto/pull/626) Let a host set the alarm a SqueezePlay player keeps itself (M); [server#8274](https://github.com/music-assistant/server/pull/8274) Stop using a podcast's website as its address (S, needs maintainer approval: shared code in podcast_parsers.py, OzGav's `@Bot-MArley approve` has no poller record, so the approve request does not count); [frontend#3370](https://github.com/music-assistant/frontend/pull/3370) Open the copy another music service has when finding an item (M, merge after server#8273, label "Waiting on backend"); [server#8273](https://github.com/music-assistant/server/pull/8273) Play a browsed album from your other services when its own service cannot play it (L, needs maintainer approval: core code, author is a maintainer, behind dev); [server#8280](https://github.com/music-assistant/server/pull/8280) Playback quality: keep radio playing on Sonos when the speaker ends a long lossless stream (M, needs maintainer approval: sonos, the author can comment `@Bot-MArley approve`; hardware tested); [server#8293](https://github.com/music-assistant/server/pull/8293) Keep the queue moving past a short first track in flow mode (S, `approved` by Bot-MArley at marcelveldt's request, ready to merge); [server#8294](https://github.com/music-assistant/server/pull/8294) Give each self-titled album its own folder in Local files (M, needs maintainer approval: shared helper `util.py`, the author can comment `@Bot-MArley approve`); [server#8291](https://github.com/music-assistant/server/pull/8291) Remove a Sonos lint exception and an unused player helper (S, `approved` by Bot-MArley at marcelveldt's request, ready to merge); [server#8292](https://github.com/music-assistant/server/pull/8292) Stop Sonos logging a warning for every MP3 track that plays fine (S, `approved` by Bot-MArley at marcelveldt's request after the Sonos Roam SL test, ready to merge); [server#8295](https://github.com/music-assistant/server/pull/8295) Fix WebDAV setup failing for a share served at the server root (S, `approved` by Bot-MArley, ready to merge); [server#8308](https://github.com/music-assistant/server/pull/8308) Add Spotify recently played albums and playlists row (M, needs maintainer approval: first-time contributor and spotify, CI pytest 3/3 failing: author says unrelated Snapcast test); [server#8309](https://github.com/music-assistant/server/pull/8309) Fix tracks that stop before their end on Google Cast speakers (L, approved by Bot-MArley 17:50 UTC at marcelveldt's request); [mobile-app#1452](https://github.com/music-assistant/mobile-app/pull/1452) Restructure settings screen state (M, compile still running); [server#8314](https://github.com/music-assistant/server/pull/8314) Playback quality: live sources lossless on Sonos (XL, approved by the bot at marcelveldt's request, approve requested); [models#496](https://github.com/music-assistant/models/pull/496) Keep the fraction of a second in durations (M); [server#8332](https://github.com/music-assistant/server/pull/8332) Tidy up method order in the remaining providers (XL, needs maintainer approval: several providers, responder review at 14f179a, behind dev); [server#8342](https://github.com/music-assistant/server/pull/8342) ARD Sounds: browse the shows by category (L, maintainer approved); [server#8345](https://github.com/music-assistant/server/pull/8345) Trim the audio helper and Sendspin proxy tests (M, needs maintainer approval: test-only, outside a provider folder, spec in scope met); [server#8341](https://github.com/music-assistant/server/pull/8341) Fix flaky Sonos hand-over test that depended on wall-clock time (S, needs maintainer approval: sonos, Team author); [server#8344](https://github.com/music-assistant/server/pull/8344) Ask to try again later when a radio station is full (M, needs maintainer approval: core, Team author); [desktop-app#269](https://github.com/music-assistant/desktop-app/pull/269) Preserve maximized windows when reopening from the tray (S, first-time contributor, review posted); [server#8142](https://github.com/music-assistant/server/pull/8142) Keep the position and playing state steady while an announcement plays (XL, maintainer approved, ready to merge); [server#8192](https://github.com/music-assistant/server/pull/8192) Bug fixes for BBC Sounds (M, needs maintainer approval: also changes a lint baseline file); [server#8377](https://github.com/music-assistant/server/pull/8377) Give Emby albums and artists their MusicBrainz ids (M, first-time contributor, maintainer approved, ready to merge); [server#8378](https://github.com/music-assistant/server/pull/8378) Keep a small playlist's share in a mixed queue once its songs were played this week (M, approved by the bot at marcelveldt's request); [server#8379](https://github.com/music-assistant/server/pull/8379) Fix Home Assistant sign-in when the External URL is not reachable from the add-on (M, approved by the bot at marcelveldt's request); [server#8193](https://github.com/music-assistant/server/pull/8193) Minor improvements to BBC Sounds (L, approved by the bot, waits for a merge); [server#8384](https://github.com/music-assistant/server/pull/8384) Play announcements to several speakers of one group at the same time (M, approved by the bot at marcelveldt's request, hardware test confirmed for Sonos); [models#502](https://github.com/music-assistant/models/pull/502) Add optional disc subtitle to Track (S, needs maintainer approval: not a bot bump; server#8382 needs a models release and pin bump after it); [server#8383](https://github.com/music-assistant/server/pull/8383) Update airplay-cli to v0.5.20 (S, dependencies, needs maintainer approval: Dockerfile is outside a provider's folder); [frontend#3382](https://github.com/music-assistant/frontend/pull/3382) Bump @vue/test-utils 2.5.1 → 2.6.0 (S, breaking change in release notes, needs maintainer approval); [server#8389](https://github.com/music-assistant/server/pull/8389) Lokalise translations update (S); [server#8371](https://github.com/music-assistant/server/pull/8371) Fix AirPlay speakers stuck on "password required" after a busy pairing attempt (M, backport, needs maintainer approval: airplay is excluded from auto-approval); [server#8392](https://github.com/music-assistant/server/pull/8392) Point developers to the end-to-end test lab (S, needs maintainer approval: docs-only, outside a provider folder; merge developers.music-assistant.io#23 first) | [server#8330](https://github.com/music-assistant/server/pull/8330) Tidy up method order in the player providers (XL, needs maintainer approval: several providers, hardware question for a maintainer); [server#8307](https://github.com/music-assistant/server/pull/8307) Don't append an Audiobookshelf subtitle that only repeats the series position (S, open maintainer point: fmunkes objects to the change; approved by Bot-MArley 16:51 UTC before that); [server#8316](https://github.com/music-assistant/server/pull/8316) Take durations with a fraction of a second from the models (XL, needs maintainer approval: core code and requirements change, hardware test unconfirmed, see entry); [server#8279](https://github.com/music-assistant/server/pull/8279) Show the episodes of CBC Listen shows that are only available in Canada (M, behind dev, needs maintainer approval: first-time contributor, approved by a non-maintainer, `open maintainer point`: the author answered @OzGav's request, waiting on OzGav); [frontend#3049](https://github.com/music-assistant/frontend/pull/3049) Rework the player options page (L, open maintainer point (pierosavi, likely moot after the split), 🔴 31.1d); [frontend#3089](https://github.com/music-assistant/frontend/pull/3089) Add a combobox component and use it in the link alias dialog (L, 🔴 19.9d); lockfile also moves semver 6.3.1 to 6.3.2 under Babel); [server#5753](https://github.com/music-assistant/server/pull/5753) Add custom image upload for media items, scoped to genres (L, open maintainer point); [server#7220](https://github.com/music-assistant/server/pull/7220) Update Yandex Music Connect (Ynison) provider to v4.4.11: Ynison go-away handling and official-client alignment (XL, draft, 🔴 28.0d); [server#8058](https://github.com/music-assistant/server/pull/8058) Read the ALBUMARTISTS tag from ID3 and APEv2 files (M, open maintainer point); [server#8069](https://github.com/music-assistant/server/pull/8069) Give a clear message for items that can not be favorites or library items (S, needs maintainer approval: changes core code (music controller), needs another maintainer's approval, open maintainer point); [frontend#2539](https://github.com/music-assistant/frontend/pull/2539) Add custom genre image upload and rendering (XL, open maintainer point, backend merged); [server#7848](https://github.com/music-assistant/server/pull/7848) Fix search skipping a selected account when a service has several accounts (S, open maintainer point); [server#8104](https://github.com/music-assistant/server/pull/8104) Check broad error catches in five community providers (S, needs maintainer approval, hardware-test waiver to decide); [server#8023](https://github.com/music-assistant/server/pull/8023) Fix AI Task image downloads in the Home Assistant app (M, open maintainer point); [server#8132](https://github.com/music-assistant/server/pull/8132) ⬆️ Update music-assistant-models to 1.1.251 (S, CI red: lint, test, pytest 1/3 and audit failed, so not approved by the bot yet; GPT and OHF-Sage ok); [server#8133](https://github.com/music-assistant/server/pull/8133) Add track release year filter to smart playlists (M, open point on tracks without a release date waits on a maintainer); hardware question open); [server#7557](https://github.com/music-assistant/server/pull/7557) Add an allow explicit setting to the user record (XL, 🟡 5.2d, spec 14/14, open maintainer point: OzGav, needs maintainer approval: XL, core code, first-time contributor); [server#4050](https://github.com/music-assistant/server/pull/4050) Add web broadcast provider (XL, open maintainer point, 🔴 10d); [server#5928](https://github.com/music-assistant/server/pull/5928) Cast dashboard support for the MilkDrop visualizer (L, open maintainer points, 🔴 10.0d); [frontend#3290](https://github.com/music-assistant/frontend/pull/3290) Unify the media detail page headers (XL, behind main, open maintainer point: OzGav); [frontend#3334](https://github.com/music-assistant/frontend/pull/3334) Open the top hit when you press Enter in search (M, open maintainer point: stvncode hasn't confirmed, spec 3/3); [server#8227](https://github.com/music-assistant/server/pull/8227) Show a queue as paused on speakers that can't pause (XL, needs maintainer approval: hardware test only on Sendspin, Sonos/DLNA/MusicCast untested on hardware); [server#8181](https://github.com/music-assistant/server/pull/8181) Connect Music Assistant to your AcoustID account (XL, open maintainer point: Marvin's re-review pending, needs maintainer approval: XL and core config migration); [server#8097](https://github.com/music-assistant/server/pull/8097) [Backport to stable] 2.10.14 (XL, unrelated Dockerfile changes in the airplay-cli pick); [frontend#3298](https://github.com/music-assistant/frontend/pull/3298) Remember desktop companion login passwords securely (XL, behind main, open maintainer point: stvncode asked for two changes and asked marcelveldt to decide the approach); [server#8144](https://github.com/music-assistant/server/pull/8144) Keep Spotify Connect's playback timer position in sync on AirPlay (XL, behind dev, open maintainer point: marcelveldt to confirm the start re-sync change, needs maintainer approval: XL, airplay and spotify_connect); [frontend#3380](https://github.com/music-assistant/frontend/pull/3380) Bump reka-ui 2.11.0 → 2.12.0 (S, CI test failed); [server#8390](https://github.com/music-assistant/server/pull/8390) Fix the Sendspin position of sped up audiobooks and podcasts (S, approve requested but not given: player provider, hardware test only on a software client, maintainer to decide, behind dev) | [server#7076](https://github.com/music-assistant/server/pull/7076) Add optional OpenID Connect authentication (XL, draft, merge conflict, open maintainer point, 🔴 34.3d); [server#7444](https://github.com/music-assistant/server/pull/7444) Bump torchaudio from 2.11.0 to 2.11.1+cpu (S, draft, 🔴 15.7d); [server#7764](https://github.com/music-assistant/server/pull/7764) Remove the vocals from tracks in the Party plugin's karaoke mode (XL, open maintainer point, 🔴 7.8d); [server#8163](https://github.com/music-assistant/server/pull/8163) ⬆️ Update music-assistant-models to 1.1.252 (S, CI red: mypy `access_allows` / `PlaylistAccess`, server code needs adapting); [server#8306](https://github.com/music-assistant/server/pull/8306) Play local Dolby Atmos (E-AC-3) files on Sonos home theater speakers (L, needs a maintainer decision on core fit, backlog#494; crossfade problem); [server#8324](https://github.com/music-assistant/server/pull/8324) ⬆️ Update music-assistant-models to 1.1.255 (S, CI red: lint, 38 mypy errors from the float durations, the same bump comes with the server fix in draft server#8316) | [aiosonos#208](https://github.com/music-assistant/aiosonos/pull/208) Bump release-drafter/release-drafter from 7.10.0 to 7.11.0 (S); [aiosonos#209](https://github.com/music-assistant/aiosonos/pull/209) Bump ruff from 0.17.5 to 0.17.6 (S); [client#356](https://github.com/music-assistant/client/pull/356) ⬆️ Update music-assistant-models to 1.1.243 (S); [client#357](https://github.com/music-assistant/client/pull/357) ⬆️ Update music-assistant-models to 1.1.244 (S); [client#358](https://github.com/music-assistant/client/pull/358) ⬆️ Update music-assistant-models to 1.1.245 (S); [client#359](https://github.com/music-assistant/client/pull/359) ⬆️ Update music-assistant-models to 1.1.246 (S); [client#360](https://github.com/music-assistant/client/pull/360) ⬆️ Update music-assistant-models to 1.1.247 (S); [client#365](https://github.com/music-assistant/client/pull/365) ⬆️ Update music-assistant-models to 1.1.250 (S); [frontend#3313](https://github.com/music-assistant/frontend/pull/3313) Bump actions/dependency-review-action from 5.0.0 to 5.0.1 (S); [frontend#3314](https://github.com/music-assistant/frontend/pull/3314) Bump release-drafter/release-drafter from 7.10.0 to 7.11.0 (S); [frontend#3315](https://github.com/music-assistant/frontend/pull/3315) Bump actions/create-github-app-token from 3.3.0 to 3.4.0 (S); [frontend#3319](https://github.com/music-assistant/frontend/pull/3319) Bump marked from 18.2.0 to 18.2.1 (S); [frontend#3320](https://github.com/music-assistant/frontend/pull/3320) Bump tailwindcss from 4.3.3 to 4.3.5 (S); [frontend#3323](https://github.com/music-assistant/frontend/pull/3323) Bump tailwind-merge from 3.7.0 to 3.7.1 (S); [frontend#3325](https://github.com/music-assistant/frontend/pull/3325) Bump vue-i18n from 11.4.18 to 11.4.23 (M); [local-audio-addon#51](https://github.com/music-assistant/local-audio-addon/pull/51) Bump docker/login-action from 4.7.0 to 4.8.0 (S); [models#482](https://github.com/music-assistant/models/pull/482) Build(deps): Bump release-drafter/release-drafter from 7.10.0 to 7.11.0 (S); [models#492](https://github.com/music-assistant/models/pull/492) Build(deps): Bump ruff from 0.17.5 to 0.17.6 (S); [server#7798](https://github.com/music-assistant/server/pull/7798) Let the user disable audio analysis of a line-in or VBAN input (L); [server#7812](https://github.com/music-assistant/server/pull/7812) Show why a player or queue action is refused (L); [server#7815](https://github.com/music-assistant/server/pull/7815) Let the lock tests catch any wait again, not only a wait for a lock (S); [server#7851](https://github.com/music-assistant/server/pull/7851) Add the community catalog steps to the release guide (S); [server#7854](https://github.com/music-assistant/server/pull/7854) Give a power control more time to switch on before playback starts (M); [server#7856](https://github.com/music-assistant/server/pull/7856) Tell the docs site when a beta or stable release is out (S); [server#7857](https://github.com/music-assistant/server/pull/7857) Let a provider list tools for AI assistants in its manifest (L); [server#7860](https://github.com/music-assistant/server/pull/7860) Call the server lines of the community catalog channels (M); [server#7864](https://github.com/music-assistant/server/pull/7864) Fix a seek taking five seconds longer on a group of speakers (S); [server#7865](https://github.com/music-assistant/server/pull/7865) Show that playback is starting while a player starts up (L); [server#7867](https://github.com/music-assistant/server/pull/7867) Release the audio of a track as soon as its queue no longer needs it (XL); [server#7870](https://github.com/music-assistant/server/pull/7870) Let a speaker keep its music service stream when it moves to the next track (XL); [server#7876](https://github.com/music-assistant/server/pull/7876) Fix an empty setup error and a misleading log in Hue Lights Sync over ZHA (S); [server#7877](https://github.com/music-assistant/server/pull/7877) Enable multi instance support in BBC Sounds provider (M); [server#7885](https://github.com/music-assistant/server/pull/7885) Offer the tools a provider declares to AI assistants (L); [server#7888](https://github.com/music-assistant/server/pull/7888) Make three more weak server tests reliable (S); [server#7890](https://github.com/music-assistant/server/pull/7890) Let any provider type deliver audio sources (L); [server#7892](https://github.com/music-assistant/server/pull/7892) Let a provider remove the old players of the other speakers of a stereo pair or home theater set (L); [server#7899](https://github.com/music-assistant/server/pull/7899) Let a provider declare its features in its manifest (L); [server#7907](https://github.com/music-assistant/server/pull/7907) List the AI engines and what uses them for the AI settings page (L); [server#7908](https://github.com/music-assistant/server/pull/7908) Check the Marketplace's suggestion lists before every minor release (S); [server#7910](https://github.com/music-assistant/server/pull/7910) Let a provider serve a page of its own, listed in the app's menu (XL); [server#7912](https://github.com/music-assistant/server/pull/7912) Use lazy log arguments in the Audible provider (S); [server#7913](https://github.com/music-assistant/server/pull/7913) Use lazy log arguments in the Plex Connect provider (M); [server#7923](https://github.com/music-assistant/server/pull/7923) Let you clear your display name and avatar (S); [server#7928](https://github.com/music-assistant/server/pull/7928) Narrow BookOrbit broad exception handlers for BLE001 (S); [server#7931](https://github.com/music-assistant/server/pull/7931) Subsonic: use sonicSimilarity for similar tracks (M); [server#7932](https://github.com/music-assistant/server/pull/7932) Read the AirPlay session and stream settings through the player (M); [server#7935](https://github.com/music-assistant/server/pull/7935) Fix a DLNA error at startup for Sonos stereo pairs (S); [server#7936](https://github.com/music-assistant/server/pull/7936) Play an Apple TV and its HomePods as one player (XL); [server#7937](https://github.com/music-assistant/server/pull/7937) Play a stereo pair of HomePods as one player (XL); [server#7940](https://github.com/music-assistant/server/pull/7940) Make the Raumfeld player tests pass in any order (S); [server#7943](https://github.com/music-assistant/server/pull/7943) Explain both routes to someone adding a provider (M); [server#7944](https://github.com/music-assistant/server/pull/7944) Clearer texts around community providers (S); [server#7946](https://github.com/music-assistant/server/pull/7946) Run a provider from its provider or providers folder in dev mode (L); [server#7950](https://github.com/music-assistant/server/pull/7950) Play an Apple TV and its HomePods in a Sendspin group (XL); [server#7953](https://github.com/music-assistant/server/pull/7953) Narrow broad exception handlers in AriaCast Receiver (BLE001) (S); [server#7962](https://github.com/music-assistant/server/pull/7962) Emby provider: support audiobook libraries (L); [server#7964](https://github.com/music-assistant/server/pull/7964) Keep Sonos playing when crossfading into a track added after playback started (L); [server#7969](https://github.com/music-assistant/server/pull/7969) Fix an occasionally failing mDNS lookup test (S); [server#7971](https://github.com/music-assistant/server/pull/7971) Keep open sessions up to date after a profile or preference change (S); [server#7973](https://github.com/music-assistant/server/pull/7973) Shorter Spotify Soloist setup texts (S); [server#7974](https://github.com/music-assistant/server/pull/7974) List Home Assistant as an AI and text-to-speech service (S); [server#7977](https://github.com/music-assistant/server/pull/7977) Keep an Apple TV room audible after switching its audio output (M); [server#7982](https://github.com/music-assistant/server/pull/7982) Follow Home app volume changes on an idle HomePod (M); [server#7983](https://github.com/music-assistant/server/pull/7983) Describe how a player provider delivers a set of speakers (S); [server#7989](https://github.com/music-assistant/server/pull/7989) Support native decoding Jellyfin wma formats, including wmapro & wmalossless (S); [server#8004](https://github.com/music-assistant/server/pull/8004) Keep Sonos playing after the upcoming tracks are replaced (S); [server#8009](https://github.com/music-assistant/server/pull/8009) Show only the pre-announce toggle in basic announcement settings (S); [server#8086](https://github.com/music-assistant/server/pull/8086) Remove unneeded glib install from the base image (S); [server#8088](https://github.com/music-assistant/server/pull/8088) Let MCP tokens limited to music sources use live sources and Discover (M); [server#8090](https://github.com/music-assistant/server/pull/8090) Track FFmpeg, shairport-sync, Snapcast and go-librespot updates with Renovate (S); [server#8091](https://github.com/music-assistant/server/pull/8091) Discover players on every local network the server is connected to (S); [server#8095](https://github.com/music-assistant/server/pull/8095) ⬆️ Update music-assistant-models to 1.1.250 (S); [server#8099](https://github.com/music-assistant/server/pull/8099) Fix Apple Music start delay that grows with track length (S); [server#8103](https://github.com/music-assistant/server/pull/8103) Stop an AirPlay play echo during group setup from resuming the old queue (S, backport); [support#6929](https://github.com/music-assistant/support/pull/6929) Bump actions/setup-python from 7.0.0 to 7.1.0 (S, 🔴 25.0d); [server#7594](https://github.com/music-assistant/server/pull/7594) niconico video: drop the custom seek workaround now that ffmpeg 8 seeks natively (L, approved on marcelveldt's request, `merge requested` not yet asked: say `@Bot-MArley merge`; spec n/a); [server#8106](https://github.com/music-assistant/server/pull/8106) Fix Spotify going silent for 20 s at the end of a track (M, backport, approved at marcelveldt's request, merge needs a request); [frontend#3321](https://github.com/music-assistant/frontend/pull/3321) Bump eslint-plugin-vue from 10.11.1 to 10.12.1 (L); [server#8080](https://github.com/music-assistant/server/pull/8080) Fix Repeat One starting mid-track after a seek (S); [server#8101](https://github.com/music-assistant/server/pull/8101) Fix playback stopping when the next track changes right after a track starts (S, backport); [server#8124](https://github.com/music-assistant/server/pull/8124) Notice when a Sendspin Cast app that survived a restart closes (S, approved at marcelveldt's request, merged at 23:45 UTC); [server#8126](https://github.com/music-assistant/server/pull/8126) Follow volume changes made on a playing HomePod (M, approved at marcelveldt's request, merge needs a request); [client#366](https://github.com/music-assistant/client/pull/366) ⬆️ Update music-assistant-models to 1.1.251 (S); [server#8130](https://github.com/music-assistant/server/pull/8130) Keep syncing YouTube Music tracks when an upload can't be resolved (S); [server#8141](https://github.com/music-assistant/server/pull/8141) Add podcast and audiobook examples to the demo music provider (M); [server#8152](https://github.com/music-assistant/server/pull/8152) Show players as paused while Spotify Connect is paused (XL, approved on request of marcelveldt); [server#8157](https://github.com/music-assistant/server/pull/8157) Keep the rest of an AirPlay group together when its leader is taken out (L, approved on request of marcelveldt); [server#8158](https://github.com/music-assistant/server/pull/8158) Keep a fixed sync group whole when one of its speakers is taken out (L, approved on request of marcelveldt); [server#8160](https://github.com/music-assistant/server/pull/8160) Let a DLNA player pause, resume and seek by itself in a WAV track (XL, approved on request of marcelveldt); [client#367](https://github.com/music-assistant/client/pull/367) ⬆️ Update music-assistant-models to 1.1.252 (S); [server#8147](https://github.com/music-assistant/server/pull/8147) Follow volume changes made on the HomePods of an Apple TV (L, approved at marcelveldt's request); [server#8149](https://github.com/music-assistant/server/pull/8149) Sync podcast listening progress with your iHeartRadio account (M); [server#8159](https://github.com/music-assistant/server/pull/8159) Let an AirPlay speaker that lost its connection only come back to its own group (L, approved at marcelveldt's request); [server#8166](https://github.com/music-assistant/server/pull/8166) Fetch Deezer podcast bookmarks once per library pass (S, spec met); [server#8169](https://github.com/music-assistant/server/pull/8169) Fetch gPodder episode actions once per library pass (S, spec met); [server#8172](https://github.com/music-assistant/server/pull/8172) Fetch Audiobookshelf listening progress once per library pass (M, spec met); [server#8165](https://github.com/music-assistant/server/pull/8165) Fetch Pocket Casts listening progress once per library pass (S, spec 4/4); [server#8182](https://github.com/music-assistant/server/pull/8182) Fix ARD Sounds failing on every request (S); [server#8168](https://github.com/music-assistant/server/pull/8168) Tell the community provider template about each nightly and beta (S, approved at marcelveldt's request, merge needs a request); [server#8176](https://github.com/music-assistant/server/pull/8176) Keep WiiM and Bose SoundTouch speakers at their own volume when AirPlay starts (M, approved by Bot-MArley 09:45 UTC at marcelveldt's request, `maintainer approved`); [server#7997](https://github.com/music-assistant/server/pull/7997) Don't create dashboard displays for Chromecast Audio and Home Mini speakers (M, approved by Bot-MArley 14:56 UTC, waiting for the reporters in support#7018); [server#8175](https://github.com/music-assistant/server/pull/8175) Keep a sync group together while Spotify Connect is paused (M, approved by Bot-MArley 14:27 UTC at marcelveldt's request, merge needs a request); [server#8186](https://github.com/music-assistant/server/pull/8186) Give the AI playlist cover tests more time on a slow test machine (S, approved by Bot-MArley 14:27 UTC at marcelveldt's request); [server#8191](https://github.com/music-assistant/server/pull/8191) Let a player pause, resume and seek by itself in an MP3 track (L, approved by Bot-MArley 14:35 UTC at marcelveldt's request); [server#8173](https://github.com/music-assistant/server/pull/8173) Show the real HomePod volume as soon as Music Assistant connects (M, approved by Bot-MArley 18:33 UTC at marcelveldt's request); [server#8198](https://github.com/music-assistant/server/pull/8198) Give every stream a head start of 6 seconds instead of 10 (M, approved by Bot-MArley 19:32 UTC at marcelveldt's request); [server#8199](https://github.com/music-assistant/server/pull/8199) Fix the server stalling for minutes during the genre scan on large libraries (L, approved by Bot-MArley 19:14 UTC at marcelveldt's request); [server#8197](https://github.com/music-assistant/server/pull/8197) Let Edifier and other LinkPlay speakers use their own volume control (L, approved by Bot-MArley 18:45 UTC at marcelveldt's request); [server#8209](https://github.com/music-assistant/server/pull/8209) Fix missing now-playing info on Sendspin players for streams without a known length (S, approved on request, hardware confirmed); [server#8210](https://github.com/music-assistant/server/pull/8210) Pause and seek on a Cast device itself when it plays track by track (S, enhancement, approved on request, hardware confirmed); [server#8211](https://github.com/music-assistant/server/pull/8211) Remove the fixed content length setting: players get what they need by themselves (L, enhancement, behind dev, approved on request, hardware confirmed on DLNA only); [server#8214](https://github.com/music-assistant/server/pull/8214) Show the right position when a DLNA player moves on to the next track (M, bugfix, backport, behind dev, approved on request, hardware confirmed); [server#8215](https://github.com/music-assistant/server/pull/8215) Make the stream capacity tests independent of the test runner's speed (M, behind dev, approved on request, test-only); [server#8232](https://github.com/music-assistant/server/pull/8232) Fix flaky play request deadline test (S, approved at @MarvinSchenkel's request); [server#8239](https://github.com/music-assistant/server/pull/8239) Playback quality: DLNA players default to lossless, uncompressed (S, approved by Bot-MArley 12:49 UTC); [server#8241](https://github.com/music-assistant/server/pull/8241) Playback quality: Cast devices play track by track in high quality, compressed by default (S, approved by Bot-MArley 12:49 UTC); [server#8242](https://github.com/music-assistant/server/pull/8242) Show the right position when a DLNA player starts again after a stop (M, approved by Bot-MArley 12:43 UTC at marcelveldt's request); [client#370](https://github.com/music-assistant/client/pull/370) ⬆️ Update music-assistant-models to 1.1.254 (S); [server#8262](https://github.com/music-assistant/server/pull/8262) Playback quality: flow mode plays lossless on a Sonos speaker (L, maintainer approved by Bot-MArley, approve requested, hardware confirmed); [server#8275](https://github.com/music-assistant/server/pull/8275) Send 16 bit audio to players for 16 bit and compressed sources (L, approved by the bot at @marcelveldt's request, merged 13:50 UTC); [server#8283](https://github.com/music-assistant/server/pull/8283) Bring the cache README and the throttler docstrings in line with the code (S, approved by Bot-MArley 00:00 UTC at @marcelveldt's request, maintainer merges); [server#8298](https://github.com/music-assistant/server/pull/8298) Playback quality: show the setting on Snapcast players (M, maintainer approved, ready to merge, spec n/a); [server#8302](https://github.com/music-assistant/server/pull/8302) Playback quality: Sendspin players use the setting instead of a preferred format (L, approved 15:24 UTC at marcelveldt's request, not merge-requested); [server#8315](https://github.com/music-assistant/server/pull/8315) Fix a DLNA speaker playing an old next track after an announcement (S, approved by Bot-MArley 22:47 UTC, ready to merge); [client#371](https://github.com/music-assistant/client/pull/371) ⬆️ Update music-assistant-models to 1.1.255 (S); [server#8335](https://github.com/music-assistant/server/pull/8335) Show the song and program that play on ARD Sounds radio stations (L, approved this run); [server#8340](https://github.com/music-assistant/server/pull/8340) Playback quality: WiiM players default to lossless, uncompressed (S, approved at marcelveldt's request) |  | [server#8301](https://github.com/music-assistant/server/pull/8301) Playback quality: a universal group follows the setting of each member (L, approved by Bot-MArley 13:44 UTC at marcelveldt's request); [server#8119](https://github.com/music-assistant/server/pull/8119) Let Cast speakers in a Sendspin group play short sounds from the start (L, backport, approved at marcelveldt's request, merge needs a request; [server#8177](https://github.com/music-assistant/server/pull/8177) Let the owner of a shared account go first when someone else plays it (L, approved by Bot-MArley 11:16 UTC at marcelveldt's request); [server#8178](https://github.com/music-assistant/server/pull/8178) Keep playing the next track after a seek or a repeat on players that fetch files (M, approved by Bot-MArley 11:16 UTC at marcelveldt's request); [server#8183](https://github.com/music-assistant/server/pull/8183) Use the speaker's own volume control by default again (L, approved by Bot-MArley 11:29 UTC at marcelveldt's request); [server#7993](https://github.com/music-assistant/server/pull/7993) Sync Audible audiobooks that have no cover image (S, backport, approved by Bot-MArley 12:47 UTC, waiting for the reporter in support#7098); [server#8179](https://github.com/music-assistant/server/pull/8179) Let a player pause, resume and seek by itself in a queue with crossfade (WAV) (XL, approved by Bot-MArley 12:45 UTC at marcelveldt's request); [server#8208](https://github.com/music-assistant/server/pull/8208) Make timing-dependent tests reliable (S, approved at marcelveldt's request, maintainer merges); [client#369](https://github.com/music-assistant/client/pull/369) ⬆️ Update music-assistant-models to 1.1.253 (S, approved); [server#8212](https://github.com/music-assistant/server/pull/8212) Playback quality: pick a quality level per player instead of an output codec (XL, approved by Bot-MArley 11:24 UTC at marcelveldt's request, merge needs a request); [server#8235](https://github.com/music-assistant/server/pull/8235) Show an AirPlay Receiver pause on Sonos speakers right away (S, approved by Bot-MArley 11:31 UTC at marcelveldt's request, merged 11:45 UTC); [server#8249](https://github.com/music-assistant/server/pull/8249) Update go-librespot to 0.10.7 and Snapcast to 0.35.0 (M, approved by Bot-MArley 17:19 UTC at marcelveldt's request, ready to merge); [server#8285](https://github.com/music-assistant/server/pull/8285) Update music-assistant-frontend to 2.17.385 (S, approved by Bot-MArley 16:45 UTC, ready to merge); [server#8368](https://github.com/music-assistant/server/pull/8368) A universal group follows its speakers right away (M, approved at marcelveldt's request, behind dev, a maintainer merges) ; [server#8376](https://github.com/music-assistant/server/pull/8376) Use cached recommendations when refilling an Endless Mix (S, approved by Bot-MArley this run, author in the Team); [frontend#3377](https://github.com/music-assistant/frontend/pull/3377) Bump marked 18.2.1 → 18.3.0 (S, approved by Bot-MArley this run); [frontend#3378](https://github.com/music-assistant/frontend/pull/3378) Bump @tanstack/vue-form 1.33.5 → 1.33.6 (M, approved by Bot-MArley this run); [frontend#3379](https://github.com/music-assistant/frontend/pull/3379) Bump typescript-eslint 8.73.0 → 8.74.0 (L, approved by Bot-MArley this run); [frontend#3381](https://github.com/music-assistant/frontend/pull/3381) Bump dompurify 3.4.17 → 3.5.0 (S, approved by Bot-MArley this run); [frontend#3383](https://github.com/music-assistant/frontend/pull/3383) Bump eslint 10.15.0 → 10.16.0 (L, approved by Bot-MArley this run); [frontend#3384](https://github.com/music-assistant/frontend/pull/3384) Bump vite 8.3.8 → 8.4.0 (L, approved by Bot-MArley this run); [frontend#3385](https://github.com/music-assistant/frontend/pull/3385) Bump lint-staged 17.6.1 → 17.6.2 (S, approved by Bot-MArley this run); [frontend#3386](https://github.com/music-assistant/frontend/pull/3386) Bump vue-i18n 11.4.23 → 11.4.24 (M, approved by Bot-MArley this run) |
|  waiting for author | | [aioslimproto#636](https://github.com/music-assistant/aioslimproto/pull/636) Answer CometD keep-alive connects on an open stream like LMS (M, hardware test asked); [aioslimproto#637](https://github.com/music-assistant/aioslimproto/pull/637) Report the new stream as current media after a flush (S, hardware test asked); [mobile-app#1456](https://github.com/music-assistant/mobile-app/pull/1456) Keep one audio focus client across AudioTrack rebuilds (M, no GPT review, unrelated change requested); [aioslimproto#634](https://github.com/music-assistant/aioslimproto/pull/634) Start a stream that ends before playback started (S); [client#334](https://github.com/music-assistant/client/pull/334) Add a statistics controller (L); [desktop-app#263](https://github.com/music-assistant/desktop-app/pull/263) feat: securely remember server login credentials (XL); [frontend#2859](https://github.com/music-assistant/frontend/pull/2859) AI Radio: Add RSS feed support for sections (#6565) (M, merge conflict); [frontend#2942](https://github.com/music-assistant/frontend/pull/2942) Always show the banner for start to listen also in game (M, open maintainer point); [frontend#3171](https://github.com/music-assistant/frontend/pull/3171) Release the visualizer's GL context when it is destroyed (S, draft); [frontend#3336](https://github.com/music-assistant/frontend/pull/3336) Move the config sliders, checkboxes and action buttons to shadcn-vue (L, spec in scope); [server#8102](https://github.com/music-assistant/server/pull/8102) Fix Bluesound player going unavailable when mDNS announces only IPv6 (M, backport, asked about a real-device test); [server#7291](https://github.com/music-assistant/server/pull/7291) Formalize LocalMusic playerstatus in const (S, draft); [server#7316](https://github.com/music-assistant/server/pull/7316) Sync Audible app listening progress into Music Assistant (XL, draft, open maintainer point); [server#7327](https://github.com/music-assistant/server/pull/7327) Show and control AirPlay playback initiated outside MA on shairport-sync receivers (XL, draft, open maintainer point); [server#7360](https://github.com/music-assistant/server/pull/7360) Retune Hue light flashes for the upcoming `aiosendspin` peak fix (S, draft); [server#7373](https://github.com/music-assistant/server/pull/7373) Move the AI playlist artwork onto the shared task and throttle helpers (XL, draft); [server#7489](https://github.com/music-assistant/server/pull/7489) Show the group's now-playing metadata on bridged AirPlay players (M); [server#7596](https://github.com/music-assistant/server/pull/7596) Add Hermes Agent Radio music provider (L, draft, open maintainer point); [server#7643](https://github.com/music-assistant/server/pull/7643) Expose SoundCloud public playlists on artist pages (L); [server#8071](https://github.com/music-assistant/server/pull/8071) Use the shared Sendspin lights analyzer in Hue Lights Sync (XL, needs maintainer approval: XL and needs a real-hardware test); [server#8098](https://github.com/music-assistant/server/pull/8098) Keep the own names of Sendspin players that share a MAC address (M); [server#8116](https://github.com/music-assistant/server/pull/8116) Keep mains-powered Sonos speakers connected (S); [server#8121](https://github.com/music-assistant/server/pull/8121) Don't log an error when a source refuses to play on AirPlay, group or MSX speakers (L, hardware test not confirmed, approve request not granted); [server#8140](https://github.com/music-assistant/server/pull/8140) Fix a WiiM stereo pair falling apart when added to another speaker's group (M, spec 1/1, hardware test not confirmed); [server#8170](https://github.com/music-assistant/server/pull/8170) Stop retrying a Sonos speaker that is part of another speaker's set (M, needs maintainer approval: Sonos provider, real-hardware test asked); only the stale user docs are left, waiting on the author); [frontend#3342](https://github.com/music-assistant/frontend/pull/3342) Add some setup wizard UI/UX improvements (L, behind main, open maintainer point); 3 doc links to fix); [server#8143](https://github.com/music-assistant/server/pull/8143) Keep a Spotify Connect speaker connected while paused (M, needs maintainer approval: first-time contributor and airplay; marcelveldt asked the author to retest); [server#8068](https://github.com/music-assistant/server/pull/8068) Credit plays and progress to the user who added the item to the queue (L, 1 problem: recent-play filter for an ownerless queue, not posted yet; open maintainer point (Marvin)); [server#8204](https://github.com/music-assistant/server/pull/8204) Stop the speakers taken out of a playing group along with its leader (S, hardware test not confirmed, approve requested); [server#8206](https://github.com/music-assistant/server/pull/8206) Fix a sync group that keeps failing after its leader refused a member (M, 1 problem, hardware test not confirmed, approve requested (older head), spec 1/1); [server#8254](https://github.com/music-assistant/server/pull/8254) Group RSS podcasts under one Browse folder (M); [server#7938](https://github.com/music-assistant/server/pull/7938) squeezelite: advertise the VOLUME_MUTE the provider implements (S, needs maintainer approval: first-time contributor, player provider, asked about a real-device test); [server#7941](https://github.com/music-assistant/server/pull/7941) squeezelite: show the current title and cover of a live stream on the player (M, hardware confirmed, spec n/a, needs maintainer approval: squeezelite and first-time contributor; one problem: PR description out of date); [server#8290](https://github.com/music-assistant/server/pull/8290) Keep a sync group from pulling speakers back after its leader switches to TV (S, behind dev, needs maintainer approval: first-time contributor); [frontend#3180](https://github.com/music-assistant/frontend/pull/3180) Add a black theme for OLED screens (M, merge conflict, behind main, bumped by author, needs maintainer attention since Nov 16: 13d); [server#8300](https://github.com/music-assistant/server/pull/8300) Offer the lower slimproto sample rates to Squeezelite players (S, description out of date, needs maintainer approval: player provider); [server#8367](https://github.com/music-assistant/server/pull/8367) Samsung WAM: fail at once on commands the speaker refuses (S, hardware test asked, needs maintainer approval: player provider, Team author); [server#8284](https://github.com/music-assistant/server/pull/8284) Use the saved streaming mode of an AirPlay speaker whose AirPlay record arrives late (M, open maintainer point: marcelveldt asked for a different fix); [mobile-app#1461](https://github.com/music-assistant/mobile-app/pull/1461) Improve the announcement dialog (L); [server#8380](https://github.com/music-assistant/server/pull/8380) Make the Endless Mix more varied and less obscure (M); [frontend#3375](https://github.com/music-assistant/frontend/pull/3375) Display disc subtitles in album track headings (M, one [PROBLEM] posted: long subtitles overflow the fixed-height header row); [server#8382](https://github.com/music-assistant/server/pull/8382) Preserve album disc subtitles from local file tags (M, one [PROBLEM] posted: bump the models pin after models#502 is released; CI red until then) | [server#8260](https://github.com/music-assistant/server/pull/8260) Fix artist accumulation on library item merge (S, failing CI: breaks merge tests); [local-audio-addon#61](https://github.com/music-assistant/local-audio-addon/pull/61) Run Local Audio standalone and control it through its socket: Compose project, port option, shared socket (L); [mobile-app#1343](https://github.com/music-assistant/mobile-app/pull/1343) Add an Interface section to the settings, with configurable badges (L, merge conflict, open maintainer points: formatBCE bumped the author 11-25); [server#7234](https://github.com/music-assistant/server/pull/7234) Fix AI Radio opening intro and first transition scheduling (L, draft, open maintainer point); [server#7335](https://github.com/music-assistant/server/pull/7335) Add Listenbrainz playlist provider (XL, draft); [server#7380](https://github.com/music-assistant/server/pull/7380) Spotify: add optional librespot fallback for Soloist (L, draft, open maintainer point); [server#7430](https://github.com/music-assistant/server/pull/7430) Group volume up at the maximum now raises the quieter speakers (S, draft, backport); [server#7986](https://github.com/music-assistant/server/pull/7986) New Music Provider: Live Phish (XL, draft, needs maintainer approval: new provider and verdict not ready); [mobile-app#1441](https://github.com/music-assistant/mobile-app/pull/1441) Implement WearOS and watchOS app to control media players. (XL, 9 problems, the critical is fixed, first-time contributor); [mobile-app#1446](https://github.com/music-assistant/mobile-app/pull/1446) fix: filter visible providers by active user's provider_filter (S, open maintainer point: formatBCE requested changes); [mobile-app#1458](https://github.com/music-assistant/mobile-app/pull/1458) Prepare smartphone app for watch connection (L, formatBCE requested changes); [mobile-app#1459](https://github.com/music-assistant/mobile-app/pull/1459) Add Wear OS companion app (Android-only) (XL, on hold per formatBCE) | |

**Drafts:** [frontend#2896](https://github.com/music-assistant/frontend/pull/2896) Show clear sign-in errors for disabled accounts and too many attempts (draft, not reviewed); [frontend#3011](https://github.com/music-assistant/frontend/pull/3011) Add optional OpenID Connect sign-in button (draft, not reviewed); [frontend#3123](https://github.com/music-assistant/frontend/pull/3123) [DO NOT MERGE] Music Quiz: UX pass for testing (draft, not reviewed); [frontend#3133](https://github.com/music-assistant/frontend/pull/3133) Show personal listening history on detail pages (draft, not reviewed); [frontend#3178](https://github.com/music-assistant/frontend/pull/3178) Show public playlists on supported artist pages (draft, not reviewed); [server#2773](https://github.com/music-assistant/server/pull/2773) Chore(deps): Bump aiofiles from 24.1.0 to 25.1.0 (draft, not reviewed); [server#6434](https://github.com/music-assistant/server/pull/6434) Add dark and monochrome icon variants for providers, audit and correct others (resolves backlog #158) (draft, not reviewed); [server#6541](https://github.com/music-assistant/server/pull/6541) AI Radio: Add RSS feed support for sections (draft, not reviewed); [server#6567](https://github.com/music-assistant/server/pull/6567) Retry provider loads after a connection failure without a traceback (draft, not reviewed); [server#6776](https://github.com/music-assistant/server/pull/6776) Claude/smart dj clap integration (draft, not reviewed); [server#6805](https://github.com/music-assistant/server/pull/6805) Local files: import the rating embedded in file tags as the favorite flag (POPM) (draft, not reviewed); [server#6949](https://github.com/music-assistant/server/pull/6949) Add Alexa Devices player provider (draft, not reviewed); [server#6972](https://github.com/music-assistant/server/pull/6972) Add Remote Radio Catalog music provider (draft, not reviewed); [server#7173](https://github.com/music-assistant/server/pull/7173) Add server-owned item sharing API (draft, not reviewed); [server#7174](https://github.com/music-assistant/server/pull/7174) AirPlay: follow Apple Home groupings (draft, not reviewed); [server#7185](https://github.com/music-assistant/server/pull/7185) Add Calm music provider (draft, not reviewed); [server#7251](https://github.com/music-assistant/server/pull/7251) Sonos: move a queue the speakers moved under both locks, settle a load on the session it named (draft, not reviewed); [server#7410](https://github.com/music-assistant/server/pull/7410) Restrict first-time setup to Ingress on the Home Assistant app (draft, not reviewed); [server#7445](https://github.com/music-assistant/server/pull/7445) Enable Home app volume control for MA-owned HomePod sessions (draft, not reviewed); [server#7457](https://github.com/music-assistant/server/pull/7457) Add item-specific personal listening history (draft, not reviewed); [server#7486](https://github.com/music-assistant/server/pull/7486) Require Home Assistant 2026.12 for the MCP server link (draft, not reviewed); [server#7541](https://github.com/music-assistant/server/pull/7541) Keep Spotify Connect playback positions to the millisecond (draft, not reviewed); [server#7643](https://github.com/music-assistant/server/pull/7643) Expose SoundCloud public playlists on artist pages (draft, not reviewed); [server#7824](https://github.com/music-assistant/server/pull/7824) Limit redirect sign-ins and password failures per source (draft, not reviewed); [server#7825](https://github.com/music-assistant/server/pull/7825) Stop a bad auth database version from wiping all accounts (draft, not reviewed); [server#7826](https://github.com/music-assistant/server/pull/7826) Add the auth provider base class and its wiring (draft, not reviewed); [server#7858](https://github.com/music-assistant/server/pull/7858) Add identity storage and a user email to the auth database (draft, not reviewed); [server#7868](https://github.com/music-assistant/server/pull/7868) Decode HTML entities in radio stream titles (draft, moved back to draft, reviewed: see the matrix); [server#7871](https://github.com/music-assistant/server/pull/7871) Guard the Home Assistant username auto-link (draft, not reviewed); [server#7872](https://github.com/music-assistant/server/pull/7872) Move the Home Assistant sign-in into the hass_auth provider (draft, not reviewed); [server#7873](https://github.com/music-assistant/server/pull/7873) Derive the sign-in callback URL from how the server was reached (draft, not reviewed); [server#7874](https://github.com/music-assistant/server/pull/7874) Hand back a one-time code instead of the login token (draft, not reviewed); [server#7884](https://github.com/music-assistant/server/pull/7884) Let the queue alone decide when the audio of a track is released (draft, not reviewed); [server#7894](https://github.com/music-assistant/server/pull/7894) Keep a track playing when a radio queue refreshes its upcoming items (draft, responder review on request: no requested changes); [server#7901](https://github.com/music-assistant/server/pull/7901) Keep the DLNA renderer of a Sonos headphone zone off the speaker list (draft by the critical gate, new commits since review: author says the Copilot [CRITICAL] is fixed); [frontend#3246](https://github.com/music-assistant/frontend/pull/3246) Reorder and hide the rows of a podcast episode page (draft, not reviewed); [server#7938](https://github.com/music-assistant/server/pull/7938) squeezelite: advertise the VOLUME_MUTE the provider implements (draft, not reviewed); [server#7941](https://github.com/music-assistant/server/pull/7941) squeezelite: show the current title and cover of a live stream (draft, moved to draft by the critical gate; last review: not ready yet); [frontend#3251](https://github.com/music-assistant/frontend/pull/3251) Use the shared settings card for the links on a player's page (draft, not reviewed); [server#7954](https://github.com/music-assistant/server/pull/7954) Combine Sendspin speakers into a stereo pair (draft, not reviewed); [server#7955](https://github.com/music-assistant/server/pull/7955) Keep the queue on the new track after Next while the player still reports the old stream (draft, not reviewed); [server#7956](https://github.com/music-assistant/server/pull/7956) Keep the duplicate album check from freezing a library with many same-title albums (draft, not reviewed); [server#7957](https://github.com/music-assistant/server/pull/7957) Show a connection error instead of "no libraries" when Plex setup cannot reach the server (draft, not reviewed)

### Per PR

<details><summary><a href="https://github.com/music-assistant/aioslimproto/pull/624">aioslimproto#624</a> Give a player its gain back after a power-on (S, ready to merge, needs maintainer attention)</summary>

_Entry written in the 12:43 UTC, Nov 28 run._

By @PeterPablo. Sends the model's gain once after a power-on (off to on only). The new head `744d41e` is a rebase onto main: the PR's own diff is identical to the reviewed head `330446f`, so the earlier review and verdict stand. CI is green except `Verify`, which fails because the PR has no label (the author can't add one, the bot doesn't label; it is a `bugfix`). Hardware: confirmed by the author (Squeezebox Radio).

**Human reviews:** none by people other than the author. 0 open points, 2 addressed.

**Review per model (earlier head, still valid):** Claude 0 critical, 0 problem, 1 minor (the muted power-on test passes without the change, confirmed by GPT as minor). OHF-Sage: no findings.
</details>

<details><summary><a href="https://github.com/music-assistant/aioslimproto/pull/626">aioslimproto#626</a> Let a host set the alarm a SqueezePlay player keeps itself (M, ready to merge, needs maintainer attention)</summary>

_Entry written in the 12:43 UTC, Nov 28 run._

By @PeterPablo, head `81cd24f` (CI green; `Verify` fails only for a missing `new-feature` label). Adds `set_alarm()`, `clear_alarm()` and `alarm_fields()` so a host can arm the alarm of a Squeezebox Radio/Touch/Controller/Boom. Since the last review the author carried the alarm over to the next connection in `server.py` (with tests): the earlier problem is **fixed**. No critical or problem finding left. Hardware: confirmed (Squeezebox Radio, PR body).

**Questions for a maintainer:** scope (should the library hold this SqueezePlay-only alarm; a 2024 comment said MA won't chase original-Squeezebox quirks, though main merges Radio/Touch fixes now); a repeating alarm keeps sending a past `alarm_next` until the host sets it again (can't be settled by reading).

**Human reviews:** none by Team members. The author asks the scope question above. 0 open points, 1 addressed.

**Feedback posted:** https://github.com/music-assistant/aioslimproto/pull/626#pullrequestreview-6097864594 (no requested changes). Responder: confirmed the carry-over at 12:30 UTC.

**Review per model**
- Claude (all minor, not posted): [client.py:623](https://github.com/music-assistant/aioslimproto/blob/81cd24fdfccdaaa8e152b778bea04b817e5898e5/aioslimproto/client.py#L623) `restore_alarm` docstring says the alarm survives a server restart, but `_alarms` is in memory only (and it explains internals); [cli.py:996](https://github.com/music-assistant/aioslimproto/blob/81cd24fdfccdaaa8e152b778bea04b817e5898e5/aioslimproto/cli.py#L996) redundant second `**player.alarm_fields()` and a wrong comment; [client.py:567](https://github.com/music-assistant/aioslimproto/blob/81cd24fdfccdaaa8e152b778bea04b817e5898e5/aioslimproto/client.py#L567) 540/3600 written twice; [client.py:571](https://github.com/music-assistant/aioslimproto/blob/81cd24fdfccdaaa8e152b778bea04b817e5898e5/aioslimproto/client.py#L571) docstring explains applet internals.
- GPT (grok-4.7, ok): critical "a host restart disarms the player": **rejected**, re-arming after a restart is the host's job and `alarm_state: none` was sent before this PR too (the docstring should say so, see above). Minor "past `next_at` not checked": **rejected**, documented contract.
- OHF-Sage (ok): problem "old registered-but-disconnected client's alarm not carried over": **rejected**, unreachable from MA (a natural disconnect removes the client in the same call; only a host calling `disconnect()` itself gets there; optional fix in `server.py:238-244`). Problem "LMS-clone / EOL hardware standard": **rejected as a finding**, kept as the scope question. Minors: confirmed (same as Claude's).

Ready-to-post comment for the docstring point:
```
`restore_alarm` says the alarm survives "a Wi-Fi drop or a server restart", but `_alarms` only lives in memory, so after a host restart the first status push sends `alarm_state: none`. Please say that the host has to call `set_alarm()` again on `PLAYER_CONNECTED` after a restart, and keep the docstring to what a caller needs.
```
</details>

<details><summary><a href="https://github.com/music-assistant/aioslimproto/pull/636">aioslimproto#636</a> Answer CometD keep-alive connects on an open stream like LMS (M, almost ready, waiting for author, hardware test asked)</summary>

_Entry written in the 18:44 UTC, Nov 30 run (review by the responder)._

Eversolo streamers drop their Squeeze Connect session every ~130 s because their 5 s `/meta/connect` follow-ups on the open stream go unanswered. The PR takes over the stream's incoming bytes through aiohttp's `set_parser`, answers the follow-up `POST /cometd` requests as chunks like LMS, and ends the session when the client closes. Full review: no critical or problem findings. Linked [support#6800](https://github.com/music-assistant/support/issues/6800).

**Update 08:51 UTC:** MarvinSchenkel [posted a test build](https://github.com/music-assistant/aioslimproto/pull/636#issuecomment-7304755645) (server branch `slim-6800` pins this head) and asked the reporter to test in support#6800; no reporter reply yet, so the hardware test stays unconfirmed. Head unchanged.
**Human reviews:** none. **Hardware test:** asked once on [this comment](https://github.com/music-assistant/aioslimproto/pull/636#issuecomment-7288394938); it is a Team PR, so not moved to draft. CI green, merges cleanly.
**Feedback:** [review](https://github.com/music-assistant/aioslimproto/pull/636#pullrequestreview-6118189370), no requested changes.
**Review per model:** **Claude:** no critical or problem; 4 minors, not posted: unguarded follow-up request errors drop the connection ([cli.py:1559](https://github.com/music-assistant/aioslimproto/blob/c34cec4446edb6283612c09cf9e23073a7c39554/aioslimproto/cli.py#L1559)), unbounded parser buffer ([cli.py:1735](https://github.com/music-assistant/aioslimproto/blob/c34cec4446edb6283612c09cf9e23073a7c39554/aioslimproto/cli.py#L1735)), narrow request parsing ([cli.py:1738](https://github.com/music-assistant/aioslimproto/blob/c34cec4446edb6283612c09cf9e23073a7c39554/aioslimproto/cli.py#L1738)), and no byte-by-byte or pipelined splitter test. **GPT (ok):** none. **OHF-Sage (ok):** 1 minor, the same as the first one (not counted as a problem: a malformed follow-up from a real player is unlikely).

</details>

<details><summary><a href="https://github.com/music-assistant/aioslimproto/pull/637">aioslimproto#637</a> Report the new stream as current media after a flush (S, almost ready, waiting for author, hardware test asked)</summary>

_Entry written in the 18:44 UTC, Nov 30 run (review by the responder)._

After a flush, `current_media` kept the flushed stream until the first STMs (1 to 3 s), so the Music Assistant queue jumped back to the previous track. A flush now clears `_current_media` and `current_media` falls back to the buffering stream, as LMS does; a gapless handoff still keeps the old track. Full review: no critical or problem findings. Linked [support#7284](https://github.com/music-assistant/support/issues/7284).

**Human reviews:** none. **Hardware test:** asked once on [this comment](https://github.com/music-assistant/aioslimproto/pull/637#issuecomment-7288395677); it is a Team PR, so not moved to draft. CI green, merges cleanly.
**Feedback:** [review](https://github.com/music-assistant/aioslimproto/pull/637#pullrequestreview-6117647422), no requested changes.
**Review per model:** **Claude:** no findings. **GPT (ok):** none. **OHF-Sage (ok):** none.

</details>

<details><summary>[client#334](https://github.com/music-assistant/client/pull/334) Add a statistics controller (L, almost ready, waiting for author)</summary>

_Entry written in the 15:45 UTC, Nov 10 run._

Head unchanged, review already posted. MarvinSchenkel [replied](https://github.com/music-assistant/client/pull/334) on the Discord thread and asked to keep this PR on hold until the API discussion (extending `play_history`, per-item filtering) is final. No action for the bot; the earlier "is the API final" point is resolved by the hold.

---

**Note from the 14:45 UTC, Nov 8 run** — client#334 Add a statistics controller (L, almost ready, needs maintainer attention)

- Unchanged since the last run. The author added a [comment](https://github.com/music-assistant/client/pull/334#issuecomment-6722447312) about a Discord proposal that would extend `play_history`. Waiting on MarvinSchenkel's decision on public client API. Review [already posted](https://github.com/music-assistant/client/pull/334#pullrequestreview-5816952482).

---

**Last full review, from the 07:45 UTC, Nov 8 run** — client#334 Add a statistics controller (L, almost ready, needs maintainer attention)

- Eight typed methods matching the server `statistics/*` commands, gated on schema 100, with tests. The latest push only merges `main`; the PR's own files and size are unchanged and lint is green. No code issues.
- **Human reviews:** stvncode and MarvinSchenkel took part. Open point, waiting on MarvinSchenkel: [is the API final / public client API decision](https://github.com/music-assistant/client/pull/334#issuecomment-6575243610); stvncode answered, Marvin hasn't come back. Needs attention since 2026-11-04.
- Posted: [review](https://github.com/music-assistant/client/pull/334#pullrequestreview-5816952482) on the current head.
- **Team only:** Claude: no code findings (one earlier minor). GPT: ok, none. Sage: ok, none. Question for a maintainer: whether making `statistics/*` public client API is acceptable.

</details>

<details><summary><a href="https://github.com/music-assistant/desktop-app/pull/263">desktop-app#263</a> feat: securely remember server login credentials (XL, almost ready, waiting for author)</summary>

_Entry written in the 14:43 UTC, Nov 23 run (head d25514e; both second opinions in).; updated in the 15:43 UTC, Nov 23 run._

**Update (15:43 UTC run):** the GPT and OHF-Sage results arrived for d25514e. Checked against the code: **confirmed [PROBLEM]** `remembered_login.rs:76-98` swallows every `keyring` error (except `NoEntry`) as `()` with no log, so a locked keychain, missing Secret Service or refused D-Bus call looks like "unsupported" (posted as a follow-up review). **Downgraded to minor:** the nonce cleared at page-load `Started` (`initial_navigation.rs:598-601`); a navigation that never commits is not a normal flow and it fails safe. **Rejected:** layered access checks (each layer covers a different case, `remembered_login.rs:153-165`), comment about test helpers (`:64-65`). **Minor, confirmed:** dead `navigation_started` assertion at `lib.rs:2673`. Verdict moves from ready to merge to **almost ready**, status waiting for author. Follow-up posted: [review](https://github.com/music-assistant/desktop-app/pull/263).

By teancom. Native Tauri commands that store `{version, username, password}` in the OS credential store (keyring 4.2; Flatpak gets only the secrets talk-name), keyed by the SHA-256 of base URL + server_id, guarded by a verified selection, a per-document nonce and re-checks after each blocking call. Sound for the stated threat model; author reports macOS, Windows ARM64, Linux/GNOME and Flatpak runs. All 12 build jobs and lint green. Contract with frontend#3298 matches.
Verdict: **ready to merge**; status: **needs maintainer attention**.

**Human reviews:** No human reviews. 0 open. Author is Team. Main moved (#262 changed Cargo.lock, cargo-sources.json, lib.rs): a rebase and regenerated lockfile are advisable.
**Hardware test:** not needed.
**Feedback:** [review posted](https://github.com/music-assistant/desktop-app/pull/263#pullrequestreview-6023795564) (no requested changes; it suggests a rebase with a regenerated lockfile).

**Review per model:**
**Claude:** no critical or problem. **OHF-Sage (ok):** problem `remembered_login.rs:81` keyring errors never logged: **rejected** as a problem (Claude's own minor; only diagnosability, log the error kind, never the value); minors: redundant `context` token next to the nonce, stale test at `lib.rs:2673`. **GPT (ok):** problem `initial_navigation.rs:601` (page-load Started clears the nonce while the old document may remain if the navigation is cancelled): **rejected**: it fails closed (remember/restore stay off until a reload), and an in-app navigation that is started and then cancelled on the login page is not a normal flow.

**Minor / not posted:**
- `remembered_login.rs:12-14` `MAX_BLOB = 2400` counts UTF-8 bytes while the Windows store writes UTF-16 (unverified); `:77-95` log the keyring error kind with `log::warn!` (never the value); `lib.rs:1836` `page_load_event` ignores which window fired; `initial_navigation.rs:144` an empty or oversized `server_id` fails the whole connection; tests grep the Rust source with `include_str!`.


</details>

<details><summary><a href="https://github.com/music-assistant/desktop-app/pull/269">desktop-app#269</a> Preserve maximized windows when reopening from the tray (S, ready to merge, needs maintainer attention, first-time contributor, not auto-approved)</summary>

_Entry written in the 15:44 UTC, Nov 30 run; human reviews updated in the 16:43 UTC run._

Skips the saved-position restore in `show_app_window` when the window is maximized or fullscreen, because Tao's Windows backend clears the maximized flag on `set_position`. The stash is still taken (cleared) on every show. Reads correct against the merged code (`src-tauri/src/lib.rs:825`). CI green, 7 lines.

**Human reviews:** none from reviewers, no open points. The author commented "Works" at 16:39 UTC ([comment](https://github.com/music-assistant/desktop-app/pull/269#issuecomment-7285029413)); it doesn't say what was tested, so the Windows manual check from the description is only loosely confirmed.

**Claude:** minor, not posted: no unit test for the new condition (it needs a live window, so reasonable). GPT and Sage both ok, no findings. [Review posted](https://github.com/music-assistant/desktop-app/pull/269#pullrequestreview-6115400186), no requested changes; it asks the author to confirm the Windows manual check from the description.

**Not auto-approved:** only bot dependency bumps are approved outside server; a maintainer reviews and merges. Hardware testing: not needed (window geometry, no device).

</details>

<details><summary><a href="https://github.com/music-assistant/frontend/pull/2539">frontend#2539</a> Add custom genre image upload and rendering (L, almost ready)</summary>

**Update (16:43 UTC, Nov 24 run):** only the labels changed (new-feature, Backend changes merged). No new human activity; head a43aa32 unchanged, earlier findings and verdict stand.

_Entry written in the 18:43 UTC, Nov 23 run._

**18:43 run:** Incremental review of a43aa32 (one commit: drops the unused `file_hint`/`image_type` arguments so the calls match server#5753). No new findings; the double-toast and test-mock minors are still open. GPT: nothing. OHF-Sage's two [PROBLEM]s about the WebRTC chunking/DSP files were **rejected**: frontend#3160 is merged, those files are no longer in the diff on the merged base. Sage's minor (failed upload shows an inline alert instead of a toast) and the MiB/MB wording are minor. Still behind main (111 commits). stvncode's point is still open (he has not come back). Nothing posted.

Custom genre image upload and rendering. Earlier [PROBLEM] (stale copy of frontend#3160) resolved: the author merged #3160's head c0dc4a9 and the shared files now match it exactly; Sage's repeat of that point rejected. No critical/problem. Minors: double error toast on a failed remove (removeGenreImage lacks suppressGlobalError; Sage also), leftover schema_version in test mocks, MB vs MiB wording. stvncode's (Team) question answered by the author, waits on him. Merge order: #3160, server#5753, then this (it now contains all of #3160).

**Human reviews:** jozefKruszynski (COMMENTED (PR author, thread replies), 36ddf96). Open points: [stvncode](https://github.com/music-assistant/frontend/pull/2539#issuecomment-6563885263): Asked for news on the backend PR. Author answered 2026-11-11 (issuecomment-6800762434) with the merge order; stvncode has not come back. (waiting on maintainer). Addressed: 0.

**Posted:** [COMMENT](https://github.com/music-assistant/frontend/pull/2539#pullrequestreview-5921371061) on 36ddf96 (by triage).

**Responder (latest, 2026-11-16T15:49:43Z):** reply: Author merged frontend#3160's head into this PR. Verified the shared files match #3160's head (c0dc4a9) exactly; index.ts and en.json differ only by this PR's genre additions. Confirmed the overlap/conflict point as resolved.

**Claude:** minor: Remove failure shows two error toasts: removeGenreImage does not pass suppressGlobalError, while GenreImageDialog.vue:167 catches and shows its own toast.error(custom_image_remove_failed). When the server rejects the remove, the global handler (index.ts:3735) toasts the server error and the dialog toasts again. Other callers that report failures themselves opt out (index.ts:1368, 3007). [`src/plugins/api/index.ts:1789`](https://github.com/music-assistant/frontend/blob/cc1a2d9ce22506b5cd6f28efe82a4c8138268b2e/src/plugins/api/index.ts#L1789); minor: Leftover schema_version in api mocks: Both new mocks still set `serverInfo: { value: { schema_version: ... } }` (here and in src/components/discover/editorialArtwork.test.ts:19), left over from the schema_version gate that was removed after review. Nothing under test reads schema_version, so the field is dead and suggests a gate the project forbids. [`tests/components/genre/GenreImageDialog.test.ts:18`](https://github.com/music-assistant/frontend/blob/cc1a2d9ce22506b5cd6f28efe82a4c8138268b2e/tests/components/genre/GenreImageDialog.test.ts#L18)

**GPT:** ok, 0 findings. 

**OHF-Sage:** ok, 3 findings (each checked; see Claude review / summary for verdicts). problem src/plugins/remote/webrtc-transport.ts:208 This PR also includes the remote-access chunking work: WebRTC send chunking, MessageTooLargeError, the sendCommand rethrow and the DSP IR upload handling. The description says that work is tracked in frontend#3160. Mixing it into the genre-image feature makes both harder to review and merge, so it s | problem src/plugins/api/index.ts:1793 `removeGenreImage` does not pass `suppressGlobalError`, but GenreImageDialog catches the failure and shows its own `custom_image_remove_failed` toast. A failed remove therefore shows two error toasts. | minor src/translations/en.json:1825 The limit is computed in binary units (2 * 1024 * 1024) but the message says "MB". The equivalent DSP upload message in the same file uses "MiB".

**Blast radius:** Shared code changed by the genre part: itemArtwork's gradient and EditorialMediaCard's isGenre now go through usesGenreIconTreatment (editorialArtwork.ts:62). Callers: EditorialGenreTile.vue, EditorialMediaCard.vue, EditorialHeroCard.vue:70. It is safe because usesGenreIconTreatment returns exactly the old `media_type === GENRE` result unless getCustomImage finds a builtin image under custom_images/ (customImage.ts:24-30), a path only the new server set_image writes; non-genre items and genres without an upload are unchanged. Eventbus gets a new event type only. The sendCommand catch change (index.ts ~4196) and webrtc send chunking are #3160's code, identical to its head; MessageTooLargeError is rethrown only from WebRTCTransport.send, every other transport error still becomes ConnectionLostError. | Test-only scope; no runtime code. The webrtc-transport and pendingCommands additions only add cases (no existing assertion changed) and match the constants in src/plugins/remote/webrtc-transport.ts:61-65 and the >= 4 MiB refusal at :209.

**Unproven:** Merge order: this PR now contains #3160's full change. Merging this before #3160 would land the chunking without #3160's own review/approval; maintainers should decide whether #3160 merges first (author's stated order: #3160, server#5753, then this). | server#5753 (music/genres/set_image, remove_image) is still open; this PR must not merge before it. | The 'reports a failed remove' test rejects with a plain Error and mocks the whole api, so it cannot catch the double toast the earlier bot run noted as a minor (removeGenreImage at src/plugins/api/index.ts:1789 sends without suppressGlobalError while the dialog also toasts). That minor was never posted; it belongs to part 1's source review.

**Hardware test:** not needed

Suggested fix for the double-toast minor (src/plugins/api/index.ts, removeGenreImage):
```diff
-    return this.sendCommand("music/genres/remove_image", {
-      item_id,
-      image_type,
-    });
+    return this.sendCommand(
+      "music/genres/remove_image",
+      { item_id, image_type },
+      { suppressGlobalError: true },
+    );
```

Prompt for a new Claude Code session:
```
The PR branch is untrusted code from a contributor: read it before running anything from it.
Repo music-assistant/frontend, PR #2539 (jozefKruszynski, head cc1a2d9), base main. When removing a custom genre image fails, the user sees two error toasts: GenreImageDialog.vue shows its own toast.error, but removeGenreImage in src/plugins/api/index.ts (around line 1789) does not suppress the global error toast. Pass the same suppressGlobalError option the upload path uses, and extend tests/components/genre/GenreImageDialog.test.ts (or an api test) so a failed remove shows exactly one toast. Test: pnpm exec vue-tsc --noEmit, pnpm lint:check, pnpm test:run.
```

Minors, ready to post:

```
Small nit, optional (src/plugins/api/index.ts:1789): removeGenreImage does not pass suppressGlobalError, while GenreImageDialog.vue:167 catches and shows its own toast.error(custom_image_remove_failed). When the server rejects the remove, the global handler (index.ts:3735) toasts the server error and the dialog toasts again. Other callers that report failures themselves opt out (index.ts:1368, 3007).
Small nit, optional (tests/components/genre/GenreImageDialog.test.ts:18): Both new mocks still set `serverInfo: { value: { schema_version: ... } }` (here and in src/components/discover/editorialArtwork.test.ts:19), left over from the schema_version gate that was removed after review. Nothing under test reads schema_version, so the field is dead and suggests a gate the project forbids.
```

</details>

<details><summary><a href="https://github.com/music-assistant/frontend/pull/2615">frontend#2615</a> Add MilkDrop preset curator with live preview to the visualizer settings (L, ready to merge, needs maintainer attention)</summary>

_Entry written in the 11:43 UTC, Nov 26 run._

Adds a MilkDrop favorites curator to the visualizer settings: a live WebGL preview driven by a synthetic waveform and palette, next to a searchable, favorites-first preset list (embedded on desktop, a bottom sheet on touch), plus a 'Use previewed' entry in the fixed-preset picker. The author is a Team member. New head 00f6493 merges main and stubs PresetCurator in main's VisualizerConfig.test.ts, which fixes last run's [PROBLEM] (CI red on the merge). CI is green, it merges cleanly and is up to date with main. No critical or problem left; GPT and Sage are ok for this head. Ready for a maintainer to review and merge.

**Human reviews:** jozefKruszynski (author) replied in his threads; the earlier points are resolved. MarvinSchenkel commented 26 Nov 11:04 ([comment](https://github.com/music-assistant/frontend/pull/2615#issuecomment-7190226499)): "Cool addition! Code wise I will have to trust @stvncode judgement here". Praise, not an open point; the PR waits on stvncode's code review. 0 open points, 2 addressed.

**Posted:** [COMMENT on 00f6493](https://github.com/music-assistant/frontend/pull/2615#pullrequestreview-5969964819), this run: looks good, no requested changes. Earlier: [5a5868e](https://github.com/music-assistant/frontend/pull/2615#pullrequestreview-5966515244), [ea283c5](https://github.com/music-assistant/frontend/pull/2615#pullrequestreview-5922972718).
**Responder (latest, 2026-11-19T05:31:50Z):** reply on 00f6493 confirming the VisualizerConfig test fix ([comment](https://github.com/music-assistant/frontend/pull/2615#issuecomment-7000694302)).

**Claude** (no critical or problem):
- fixed: the CI-red test. [`tests/views/VisualizerConfig.test.ts:22`](https://github.com/music-assistant/frontend/blob/00f64936acb95432826d4c316a5059e7d4ea13ee/tests/views/VisualizerConfig.test.ts#L22) now spreads `importOriginal()` and stubs PresetCurator. The edit only adapts mocks; the 6 controls / 4 sliders assertions are unchanged.
- minor: `toggleFavorite` builds the list from `favoritesPref` at click time, so three quick stars inside one write round trip can lose one; `updateUserPreferences` exists for this. [`VisualizerConfig.vue:436`](https://github.com/music-assistant/frontend/blob/00f64936acb95432826d4c316a5059e7d4ea13ee/src/views/settings/VisualizerConfig.vue#L436)
- minor: the 'No favorites yet' hint checks `favoritesPref.length`, so a stored favorite that left the library hides it, and it can't be removed any more. [`VisualizerConfig.vue:140`](https://github.com/music-assistant/frontend/blob/00f64936acb95432826d4c316a5059e7d4ea13ee/src/views/settings/VisualizerConfig.vue#L140)
- minor: VisualizerConfig.vue is 442 lines merged; the curator sheet block (lines 140-179) could be its own component.
- minor: the search input has a placeholder but no `aria-label`. [`PresetCurator.vue:28`](https://github.com/music-assistant/frontend/blob/00f64936acb95432826d4c316a5059e7d4ea13ee/src/components/PresetCurator.vue#L28)
- minor: long header comments in PresetPreviewCanvas.vue:1-8 and PresetCurator.vue:1-5.
- minor (new): [`pointer.ts:1`](https://github.com/music-assistant/frontend/blob/00f64936acb95432826d4c316a5059e7d4ea13ee/src/helpers/visualizer/pointer.ts#L1) docstring still says "hover previews", but previews are click-only since ea283c5; this only picks embed versus sheet.
- minor (tests): the star-toggle test could assert no `update:previewed` ([PresetCurator.test.ts:56](https://github.com/music-assistant/frontend/blob/00f64936acb95432826d4c316a5059e7d4ea13ee/tests/components/PresetCurator.test.ts#L56)); FakeIntersectionObserver duplicates DetailHero.test.ts ([PresetPreviewCanvas.test.ts:50](https://github.com/music-assistant/frontend/blob/00f64936acb95432826d4c316a5059e7d4ea13ee/tests/components/PresetPreviewCanvas.test.ts#L50)).

**GPT (gpt-6.1-sol, ok, 2 findings):**
- critical, **confirmed as minor**: [`VisualizerConfig.vue:439`](https://github.com/music-assistant/frontend/blob/00f64936acb95432826d4c316a5059e7d4ea13ee/src/views/settings/VisualizerConfig.vue#L439) favorites toggle race. It is real but needs several distinct stars within one preference-write round trip, and the result is visible in the list.
- problem, **rejected**: [`PresetCurator.vue:111`](https://github.com/music-assistant/frontend/blob/00f64936acb95432826d4c316a5059e7d4ea13ee/src/components/PresetCurator.vue#L111) 'Use previewed' mismatch after reopening the touch sheet. The entry names the exact preset it applies, so nothing is applied that the user didn't see named (same as the last two runs).

**OHF-Sage (claude-opus-5.5, ok, 3 findings):**
- minor, **confirmed**: [`VisualizerConfig.vue:300`](https://github.com/music-assistant/frontend/blob/00f64936acb95432826d4c316a5059e7d4ea13ee/src/views/settings/VisualizerConfig.vue#L300) a stale favorite can't be removed (same as the hint minor above).
- minor, **rejected**: [`VisualizerConfig.vue:230`](https://github.com/music-assistant/frontend/blob/00f64936acb95432826d4c316a5059e7d4ea13ee/src/views/settings/VisualizerConfig.vue#L230) dropdown width and wrapping as separate churn: the long 'Use previewed: {name}' entry needs it.
- minor, **confirmed**: [`PresetPreviewCanvas.vue:1`](https://github.com/music-assistant/frontend/blob/00f64936acb95432826d4c316a5059e7d4ea13ee/src/components/PresetPreviewCanvas.vue#L1) the header comment walks through internals.

**Blast radius:** presetLibrary.ts only gains two exports (`sortFavoritesFirst`, `toggleFavoriteName`), imported only by PresetCurator.vue:79 and VisualizerConfig.vue:371. The removed `visualizer.remove_favorite` key has no users left. The engine calls match the `VisualizerEngine` interface (useVisualizerEngine.ts:26-63). Of the main commits merged in, only #3183 (aria-labels) touches VisualizerConfig.vue, and all of its labels survive (VisualizerConfig.vue:224-226).

**Hardware test:** not needed (frontend settings UI).

Minors, ready to post:

```
A few optional nits: starring several presets quickly can drop one, since `toggleFavorite` builds the list from `favoritesPref` at click time; `updateUserPreferences((current) => ({ ...current, visualizer_favorites: toggleFavoriteName((current.visualizer_favorites as string[] | undefined) ?? [], name) }))` reads the list when the write runs. The 'No favorites yet' hint could use `availableFavorites(...)` so a stored favorite that left the library doesn't hide it. The curator's search input could use an `aria-label`, like the rest of the page, and VisualizerConfig.vue (442 lines) could move the curator embed/sheet block into its own component. The `pointer.ts` docstring still mentions hover previews, which are click-only now.
```

</details>

<details><summary><a href="https://github.com/music-assistant/frontend/pull/2617">frontend#2617</a> MilkDrop visualizer on cast dashboards (XL, ready to merge, needs maintainer attention)</summary>

_Entry written in the 05:44 UTC, Nov 19 run._

MilkDrop visualizer on cast/TV dashboards: a fixed TV profile (square, pixel-budgeted, 30 fps cap), the caster's preferences through server#5928's viewer key, and capability reporting to the server. New head 4bb9728 adds only tests (`useVisualizerEngine.test.ts`, a `{ maxFps: 30 }` suite), which fixes last run's [PROBLEM]: the 25 ms gate and the hidden-tab reset are now covered. Merges cleanly onto main (10 behind). Full diff re-read in two parts: no critical or problem. GPT and Sage are ok for this head; their problems are confirmed as minors or rejected. Depends on server#5928 (still open): merge that first.

**Human reviews:** jozefKruszynski (author) replied in threads only, latest on 4bb9728. No open points. Addressed: 4 (stvncode's status question, and the three bot threads: relay reconnect, re-cast refetch, pacing tests).

**Posted:** nothing new this run. The `Post review` workflow [skipped](https://github.com/music-assistant/pr-triage/actions/runs/44468097272) the "looks good" review because the responder's thread reply ([review 5969801573](https://github.com/music-assistant/frontend/pull/2617#pullrequestreview-5969801573)) already counts as a Bot-MArley review on this head. Earlier: [148048e4](https://github.com/music-assistant/frontend/pull/2617#pullrequestreview-5966514147) with 1 [PROBLEM], now fixed.
**Responder (latest, 2026-11-19T05:31:57Z):** reply confirming the pacing tests resolve the thread ([r4624723021](https://github.com/music-assistant/frontend/pull/2617#discussion_r4624723021)).

Ready-to-post summary (optional, for a maintainer):
```
This brings the MilkDrop visualizer to cast dashboards: a constrained TV profile with a 30 fps cap, viewer preferences fetched per dashboard, and capability reporting so receivers without a console still show up. The latest commit adds the frame-rate-cap tests that were asked for, and the earlier threads are all resolved. It looks good to us: no requested changes. It needs the server commands from music-assistant/server#5928, so that one should merge first.
```

**Claude** (no critical or problem):
- fixed: the maxFps gate is untested. The new suite renders every other 60 Hz tick, which fails without the gate, and renders on the first visible tick after a hidden one, which fails without the reset. [useVisualizerEngine.test.ts:268](https://github.com/music-assistant/frontend/blob/4bb972872e20c0e946366acfed00be567a933a2a/tests/composables/visualizer/useVisualizerEngine.test.ts#L268)
- minor (new): the `lastRenderAt` reset in `stopLoop` still has no test. It only matters when play resumes within 25 ms of the last render. [useVisualizerEngine.ts:242](https://github.com/music-assistant/frontend/blob/4bb972872e20c0e946366acfed00be567a933a2a/src/composables/visualizer/useVisualizerEngine.ts#L242)
- minor (new): `destroy()` calls `loseGLContext()`, which throws in butterchurn when WEBGL_lose_context is missing and would stop teardown before the relay closes. Practically every WebGL2 browser has it; a try/catch would do. [useVisualizerEngine.ts:382](https://github.com/music-assistant/frontend/blob/4bb972872e20c0e946366acfed00be567a933a2a/src/composables/visualizer/useVisualizerEngine.ts#L382)
- minor (new): the new frame-rate suite copies about 30 lines of setup, and the file header still says it only covers the pause envelope. [useVisualizerEngine.test.ts:1](https://github.com/music-assistant/frontend/blob/4bb972872e20c0e946366acfed00be567a933a2a/tests/composables/visualizer/useVisualizerEngine.test.ts#L1)
- minor (carried over): the viewer path skips `legacy_ids` ([useVisualizer.ts:181](https://github.com/music-assistant/frontend/blob/4bb972872e20c0e946366acfed00be567a933a2a/src/composables/visualizer/useVisualizer.ts#L181)). PACING_SLACK 0.75 lets 75/120/144 Hz panels reach 36-40 fps ([useVisualizerEngine.ts:27](https://github.com/music-assistant/frontend/blob/4bb972872e20c0e946366acfed00be567a933a2a/src/composables/visualizer/useVisualizerEngine.ts#L27)). The capability report latches before the send ([visualizer-relay.ts:114](https://github.com/music-assistant/frontend/blob/4bb972872e20c0e946366acfed00be567a933a2a/src/plugins/visualizer-relay.ts#L114)). `show_on_dashboards` is refetched only on an availability change ([useVisualizer.ts:73](https://github.com/music-assistant/frontend/blob/4bb972872e20c0e946366acfed00be567a933a2a/src/composables/visualizer/useVisualizer.ts#L73)), probably harmless since a config change reloads the provider. There are `:param` docstrings in TS (quality.ts:91, visualizer-relay.ts:104), and long comment blocks (useVisualizer.ts:92-99, 125-133).
- minor (tests, carried over): leftover detached watchers can satisfy 'waits for the connection before fetching' ([useVisualizer.test.ts:318](https://github.com/music-assistant/frontend/blob/4bb972872e20c0e946366acfed00be567a933a2a/tests/composables/visualizer/useVisualizer.test.ts#L318)). Two regular-session tests repeat 'honours the preference', and the header overstates ([useVisualizer.test.ts:176](https://github.com/music-assistant/frontend/blob/4bb972872e20c0e946366acfed00be567a933a2a/tests/composables/visualizer/useVisualizer.test.ts#L176)). There are no failure-path tests (viewer_preferences rejection, `visualizerShownOnDashboards` failure, constrained canvas retry).
- Changed existing tests (VisualizerCanvas, DashboardNowPlayingLink, PlayerFullscreen, DashboardNowPlayingView, useVisualizer, useVisualizerPalette) only add or reshape mocks; no assertion was weakened.

**GPT (gpt-6.1-sol, ok, 3 findings):**
- problem, **confirmed as minor**: [useVisualizerEngine.ts:275](https://github.com/music-assistant/frontend/blob/4bb972872e20c0e946366acfed00be567a933a2a/src/composables/visualizer/useVisualizerEngine.ts#L275) the pacing slack exceeds 30 fps above 60 Hz. Cast receivers and TVs run at 50/60 Hz, where the cap holds.
- problem, **confirmed as minor**: [useVisualizerCanvasEngine.ts:149](https://github.com/music-assistant/frontend/blob/4bb972872e20c0e946366acfed00be567a933a2a/src/composables/visualizer/useVisualizerCanvasEngine.ts#L149) a cover or unmount during engine creation leaves `engine` null, so `initialize` reports `none` and the once-per-page latch blocks the later `butterchurn` report. Only the fleet telemetry is wrong; rendering retries on uncover. This is the same root as the latch minor.
- problem, **confirmed as minor**: [useVisualizer.ts:177](https://github.com/music-assistant/frontend/blob/4bb972872e20c0e946366acfed00be567a933a2a/src/composables/visualizer/useVisualizer.ts#L177) `legacy_ids` on the viewer path. It only matters for an override saved before a player merge, and the display falls back to `show_on_dashboards`.

**OHF-Sage (claude-opus-5.5, ok, 3 findings):**
- minor, **confirmed**: [visualizer-relay.ts:151](https://github.com/music-assistant/frontend/blob/4bb972872e20c0e946366acfed00be567a933a2a/src/plugins/visualizer-relay.ts#L151) a failed `milkdrop_visualizer/config` becomes `false` until the next availability change.
- minor, **confirmed**: [useVisualizerEngine.ts:115](https://github.com/music-assistant/frontend/blob/4bb972872e20c0e946366acfed00be567a933a2a/src/composables/visualizer/useVisualizerEngine.ts#L115) the `visualizerRenderer()` docstring explains butterchurn internals.
- minor, **confirmed**: [useVisualizer.ts:125](https://github.com/music-assistant/frontend/blob/4bb972872e20c0e946366acfed00be567a933a2a/src/composables/visualizer/useVisualizer.ts#L125) long comment block.

**Blast radius:** `reportError` was removed from the relay client, and nothing calls it. `createVisualizerEngine` only gained optional parameters; its only caller is useVisualizerCanvasEngine.ts:106. Non-viewer behaviour of `visualizerEnabledForPlayer` and `visualizerPreference` is unchanged, because the new branch is gated on `isDashboardViewer()` (useVisualizer.ts:164-177). The App.vue pinned path still goes through `sanitizeDashboardViewerPath`. The 10 main commits merged in don't touch anything it relies on. Server#5928's `dashboard/viewer_preferences`, `milkdrop_visualizer/config` and `report_capability` match the frontend's calls.

**Hardware test:** not needed (frontend rendering). The author also reports testing on cast devices ([comment](https://github.com/music-assistant/frontend/pull/2617#issuecomment-6898296773)).

**Question for a maintainer:** merge server#5928 first, then this one.

Ready-to-post comment for the minors:
```
A few optional points: the dashboard viewer's per-player override (useVisualizer.ts:181) skips the legacy_ids lookup the regular path uses, so an override saved under a merged player's old id doesn't reach the cast display. The 0.75 pacing slack turns the 30 fps cap into a 25 ms gate, so 75/120/144 Hz panels render at 36-40 fps (fine on 50/60 Hz receivers). The capability report is first-wins per page load and latches before the send, so a 'none' (a failed send, or the canvas covered while the engine is still loading) blocks a later successful 'butterchurn' report. destroy() could wrap loseGLContext() in a try/catch so a missing WEBGL_lose_context extension can't stop teardown. A few new comment blocks could be trimmed to the one non-obvious reason, and the TS helpers use ':param' docstrings instead of '@param'.
```

</details>

<details><summary>[frontend#2859](https://github.com/music-assistant/frontend/pull/2859) AI Radio: Add RSS feed support for sections (#6565) `M` · almost ready · waiting for author `merge conflict` `behind base`</summary>

_Entry written in the 23:45 UTC, Oct 29 run._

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

<details><summary>[frontend#2942](https://github.com/music-assistant/frontend/pull/2942) Always show the banner for start to listen also in game `M` · almost ready · waiting for author `behind base`</summary>

_Entry written in the 23:45 UTC, Oct 29 run._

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

<details><summary><a href="https://github.com/music-assistant/frontend/pull/3049">frontend#3049</a> Rework the player options page (L, almost ready, needs maintainer attention, open maintainer point, 🔴 31d)</summary>

_Entry written in the 20:43 UTC, Nov 25 run._

By fmunkes (maintainer). New head 633a012 (the author dropped the fullscreen-menu part and merged main; merges cleanly, checks green). Full review of the whole diff: moves the player options page to shadcn-vue, reads options reactively from `api.players`, sends typed values on change as numbers, fixes the 0-bound slider. No criticals or problems; GPT ok with no findings, OHF-Sage ok with one minor. Blast radius safe: `PlayerOptionField` is imported only by `EditPlayerOptions.vue` and its test; the route passes `playerId` (`src/plugins/router.ts:836-842`); the server sends `PLAYER_UPDATED` before options updates (`state_updates.py:238-245`).
Verdict: **almost ready** only because of the open maintainer point below. Status: needs maintainer attention.

**Human reviews:** OPEN: [pierosavi asked why player options return to the fullscreen settings menu](https://github.com/music-assistant/frontend/pull/3049#issuecomment-7104210542); [fmunkes answered and then split that part out](https://github.com/music-assistant/frontend/pull/3049#issuecomment-7173231525). The question looks moot now, but pierosavi (review requested) hasn't come back, so it waits on him. Copilot's earlier two inline points were answered by the author (out of scope / not applicable). Addressed points: 0.

**Posted:** [COMMENT](https://github.com/music-assistant/frontend/pull/3049#pullrequestreview-6064841292) on 633a012, no requested changes.

**Team-only findings (not posted):**
- Claude: 0 critical, 0 problem, 3 minor.
  - minor, [PlayerOptionField.vue:148-160](https://github.com/music-assistant/frontend/blob/633a0126d1afda0518f18dcb33c6a71fd4682fdd/src/views/settings/PlayerOptionField.vue#L148-L160): `resetToServerValue()` only matters for Input and Slider; a `ConnectionLostError` while disconnected gets no toast.
  - minor, [tests/views/PlayerOptionField.test.ts:776-790](https://github.com/music-assistant/frontend/blob/633a0126d1afda0518f18dcb33c6a71fd4682fdd/tests/views/PlayerOptionField.test.ts#L776-L790): one test covers two cases, and `typeInto("abc")` on a number input hits the empty-string branch. Split it.
  - minor (same point as GPT/Sage below): no `toast.success` on a successful set; the old code had none either.
- GPT: ok, no findings.
- OHF-Sage: ok, 1 minor ([PlayerOptionField.vue:121](https://github.com/music-assistant/frontend/blob/633a0126d1afda0518f18dcb33c6a71fd4682fdd/src/views/settings/PlayerOptionField.vue#L121), no success toast): confirmed as minor, not posted.

Ready-to-post comment for the minor about the test:
```
The "invalid input" test also covers the API-rejection rollback, and `typeInto(input, "abc")` on a `type="number"` input becomes "" in jsdom, so it never reaches non-numeric parsing. Splitting it into two tests (or using a STRING option for the rollback) would make both cases explicit.
```

**Suggested fix (optional):** none needed for merge.

</details>

<details><summary><a href="https://github.com/music-assistant/frontend/pull/3164">frontend#3164</a> Add the allow explicit content switch to user management (S, behind main, ready to merge, needs maintainer attention)</summary>

_Entry written in the 10:44 UTC, Nov 20 run._

By realroywalker (first-time contributor). Adds an "allow explicit content" switch to the create and edit user dialogs and a "No explicit content" badge in the users list (backlog #422 and #425, spec 9/9 met). The new head only rebases the 5 PR commits onto a newer main; only test-file context differs from d401804 (range-diff). Merges cleanly, CI green, behind main. OzGav's "flag instead of mark" nit is applied. Depends on server#7557 (draft): until it lands the server drops `allow_explicit`, so merge together or after. No `MIN_SERVER_SCHEMA_VERSION` bump needed.
Verdict: **ready to merge**. Status: needs maintainer attention (a maintainer merges). Not auto-approved: frontend PRs by people are never auto-approved.

**Human reviews:** OzGav commented "Yes looks good" (Nov 13, issue comment). No changes requested, 0 open points, 1 addressed (wording).

**Feedback on the PR:** [looks good, merge order note](https://github.com/music-assistant/frontend/pull/3164#pullrequestreview-5991711054).

**Team only, per model:**
*Claude:* no critical or problem. [minor] `EditUserDialog.vue:340` `resetForm` has no `?? true` fallback while `defaultValues` (263) has one; not reachable once the server sends the field.
*GPT* (ok): no findings.
*OHF-Sage* (ok): [problem] `EditUserDialog.vue:120` the switch also shows for the Home Assistant system account, which the spec says is never restricted: **downgraded to minor** (an admin toggling it just sees no effect; hiding it with `!isSystemAccount` would match the password field). [problem] no screenshots: **rejected**, before and after screenshots are in the author's comment of Nov 12. [minor] `?? true` fallback: **rejected** (known, server ships in lockstep).

Ready-to-post minor comment:

```
Small nit, optional: the switch also shows for the Home Assistant system account (isSystemAccount), but plays through that account are never restricted, so toggling it does nothing. Wrapping the field in v-if="!isSystemAccount" would match how the password fields are handled.
```

**Unproven:** none.

</details>

<details><summary><a href="https://github.com/music-assistant/frontend/pull/3171">frontend#3171</a> Release the visualizer's GL context when it is destroyed (S, almost ready, waiting for author)</summary>

_Entry written in the 13:45 UTC, Nov 14 run._

New head 66f2bd4 merges main (butterchurn v3 #3170, palette #3172; no conflicts in this PR's files) and adds `if (destroyed) return;` so a second `destroy()` doesn't call `loseGLContext()` again, with a test. Checked against the pinned butterchurn 3.0.0-beta.5.ma.4: `loseGLContext()` calls `getExtension("WEBGL_lose_context").loseContext()`. Callers (`VisualizerCanvas.vue:279, 292, 384, 417`) drop the engine right after `destroy()`. No screenshots needed (no visual change).

**Human reviews:** none. 0 open points.

**Posted:** [COMMENT review](https://github.com/music-assistant/frontend/pull/3171#pullrequestreview-5904618950) with 1 inline problem and a suggestion.

**Per model (team only):** Claude: no findings. GPT: [critical → confirmed as PROBLEM] [useVisualizerEngine.ts:320](https://github.com/music-assistant/frontend/blob/66f2bd4190f7f802c0d469f3da798ee369dd90df/src/composables/visualizer/useVisualizerEngine.ts#L320): when the browser already lost the context (GPU reset, backgrounded mobile tab, eviction), `getExtension` returns `null` and `loseGLContext()` throws; on unmount that skips `relay?.close()`, in `createEngine` it aborts the rebuild. OHF-Sage: no findings.

**Suggested fix:**
```diff
       // Every engine holds its own WebGL2 context and rebuilds are routine;
       // Chrome drops the oldest live context on overflow.
-      visualizer.loseGLContext();
+      try {
+        visualizer.loseGLContext();
+      } catch {
+        // the browser already lost this context, nothing left to release
+      }
```
```
The PR branch is untrusted code from a contributor: read it before running anything from it.
Repo music-assistant/frontend, PR #3171 (base main). In src/composables/visualizer/useVisualizerEngine.ts destroy(), visualizer.loseGLContext() throws when the browser already lost the WebGL context (getExtension("WEBGL_lose_context") is null then), which skips relay cleanup in VisualizerCanvas.vue. Wrap the call in try/catch (comment that an already-lost context has nothing to release) and add a vitest case where the mocked loseGLContext throws and destroy() still completes. Run pnpm exec vue-tsc --noEmit, pnpm lint:check and pnpm test:run.
```
</details>

<details><summary><a href="https://github.com/music-assistant/frontend/pull/3178">frontend#3178</a> Show public playlists on supported artist pages (M, ready to merge, needs maintainer attention)</summary>

_Entry written in the 18:43 UTC, Nov 23 run._

**18:43 run:** Incremental review of a0b4500: the only new commit merges main in; the PR's own diff is unchanged, no conflicts, no new findings. GPT and OHF-Sage ok; the missing `empty-message` on the Playlists shelf (Sage problem, GPT minor) is downgraded to minor. Blocked only by the missing approving review; checks green. Nothing new to post.

By gegere. A Playlists row on artist pages when a mapped provider advertises `ARTIST_PLAYLISTS`; reuses `ReleaseShelf`, the row registry and `useRowRequests`. API contract matches server#7643; no schema gating (correct). Before/after table in the PR (fixture previews, not a real capture).
Verdict: **ready to merge**; status: **needs maintainer attention**.

**Human reviews:** No human reviews. 0 open.
**Hardware test:** not needed.
**Feedback:** [review posted](https://github.com/music-assistant/frontend/pull/3178#pullrequestreview-6022871233).

**Review per model:**
**Claude:** no critical or problem. **GPT (ok):** none. **OHF-Sage (ok):** minor `ReleaseShelf.vue:161` stale comment.

**Minor / not posted:**
- `ReleaseShelf.vue:158-163` comment still says every card shows the type, and on an artist page the owner repeats the artist name: `Could we drop the owner branch, or update the comment above subtitle()?`
- `ArtistDetails.vue:34` add a `<!-- playlists -->` marker; `artistRows.ts:148` document the playlists row in the docstring; default order (above Albums) is a product call.

Maintainer call: a real screenshot would be better than the fixture previews.
</details>

<details><summary>frontend#3180 Add a black theme for OLED screens (M): almost ready, waiting for author (merge conflict)</summary>

_Entry written in the 23:44 UTC, Nov 16 run; conflict, bump and verdict updated in the 08:43 UTC, Nov 29 run._

**Update, Nov 29:** main moved on (200 commits) and the PR now conflicts with it in `src/composables/useInterfaceSettings.ts`, `PlayBtn.vue` and `src/styles/style.css`, so it is no longer ready to merge; the author needs to rebase. Status is waiting for author, but note the PR has waited since Nov 16 (13 days, past the 7-day SLA) and the author [bumped it](https://github.com/music-assistant/frontend/pull/3180#issuecomment-7252968816) asking for a review or another approach. A maintainer may want to look at the approach while the author rebases. Nothing was posted on the PR (same head, already reviewed).

**Summary:** A Black theme next to Auto/Light/Dark: dark with `--background` and `--sidebar` at #000, a Vuetify `black` theme copied from dark, and 1px borders on the desktop sidebar panel and desktop player bar. 0534ce32 drops the `.v-toolbar.header` border that hit the shared Toolbar; the two remaining rules match one element each ([style.css:156](https://github.com/music-assistant/frontend/blob/0534ce3236413666d4d418eb0900e730ddb962d5/src/styles/style.css#L156), [:160](https://github.com/music-assistant/frontend/blob/0534ce3236413666d4d418eb0900e730ddb962d5/src/styles/style.css#L160)). Behind main by 200 and conflicts with main (see update), CI green on the old base. First-time contributor, so no auto-approval in frontend.

**Blast radius:** safe. `currentTheme` and `colorMode` stay "dark" for black ([useThemePreference.ts:66-75](https://github.com/music-assistant/frontend/blob/0534ce3236413666d4d418eb0900e730ddb962d5/src/composables/useThemePreference.ts#L66-L75)), so every `isDark`, `.dark` and `dark:` consumer behaves as in Dark; the only `.v-theme--dark` selector (PlayBtn.vue) is extended. Unproven: companion apps reading `preferences.theme` may not know "black" (none found).

**Human reviews:** none; the author's replies to the bot's points are addressed. 0 open points.

**Posted:** [review on 0534ce32](https://github.com/music-assistant/frontend/pull/3180#pullrequestreview-5930023601), no requested changes. Responder [reply](https://github.com/music-assistant/frontend/pull/3180#issuecomment-6932132559) confirming the toolbar fix.

**Per model (team only):**
- Claude: no findings (optional nit, not worth posting: the player-bar border could be a Tailwind arbitrary variant on the footer).
- GPT (ok): none.
- OHF-Sage (ok): minor [vuetify.ts:72](https://github.com/music-assistant/frontend/blob/0534ce3236413666d4d418eb0900e730ddb962d5/src/plugins/vuetify.ts#L72) more Vuetify-specific code to migrate. Rejected: no new Vuetify component; the theme entry is needed so existing Vuetify surfaces get the black background.
</details>

<details><summary><a href="https://github.com/music-assistant/frontend/pull/3298">frontend#3298</a> Remember desktop companion login passwords securely (XL, almost ready, needs maintainer attention, behind main, open maintainer point)</summary>

_Entry written in the 01:44 UTC Nov 24 run (head 4288910, incremental review on top of the 4f8c0f0 full review); human reviews and verdict updated in the 07:43 UTC, Nov 29 run._

By teancom. Opt-in 'Remember password on this device' and 'Forget saved password' on the desktop companion username/password login, through four Tauri commands gated on a native nonce (paired desktop-app#263). The new head addresses the earlier review: the save runs after the login completes without being awaited (`App.vue:315-331`, with toasts in `useDesktopSavedLogin.ts:34-58`), the controls are shadcn `Checkbox`/`Label`/`Button` (`Login.vue:213-242`) and the logic moved to `src/composables/useDesktopSavedLogin.ts` with a test. Head 4288910 only removes the committed `docs/screenshots/pr-3298/` folder, so the code is unchanged. The author has since added before/after screenshots to the PR description, which settles the last requested change; the docs folder is gone from the diff.
Verdict: **almost ready** (open maintainer point from stvncode, see below); status: **needs maintainer attention** (marcelveldt is asked to decide the approach; the two code points wait on the author; no auto-approval in frontend). CI green, behind main only, GPT and OHF-Sage both ok on this head. Hardware test: not needed. teancom also asked `@Bot-MArley review again` at 23:40; the responder handles that.

**Human reviews:** [stvncode (Team) commented on 4288910](https://github.com/music-assistant/frontend/pull/3298#pullrequestreview-6101863660) at 07:12 UTC Nov 29. 3 open points, none addressed yet: (1) [unticking "Remember password" doesn't forget the saved password](https://github.com/music-assistant/frontend/pull/3298#discussion_r4730438204), waiting on the author; (2) [connection identity built in both `Login.vue` and `App.vue`, move to one helper in `src/helpers/connection_identity.ts`](https://github.com/music-assistant/frontend/pull/3298#discussion_r4730438207), waiting on the author; (3) the review question to @marcelveldt: store passwords in the OS credential store, or add a "Switch server" action that keeps each server's token (desktop-app#254)? Waiting on marcelveldt, and it may make the PR's approach moot. Points 1 and 2 match the two minors below (already raised by @stvncode). Author is Team.
**Feedback:** [review posted](https://github.com/music-assistant/frontend/pull/3298#pullrequestreview-6032390882), covering the screenshot point (previous: [pullrequestreview-6022871451](https://github.com/music-assistant/frontend/pull/3298#pullrequestreview-6022871451)).

**Review per model:**
**Claude** (full review, self-check: confirmed 1, downgraded 3, rejected 0): [PROBLEM] `docs/screenshots/pr-3298/` committed, no screenshots in the description: **confirmed**, posted, now **fixed** (folder removed, screenshots in the description). Earlier four problems: save blocking, raw controls and logic in Login.vue **fixed**; screenshots now in the PR body but see above. **Downgraded to minor:** unticking Remember never deletes the saved password and the box is re-ticked on the next launch (`App.vue:268-283`, `useDesktopSavedLogin.ts:139`; explicit Forget exists, so a UX question); connection identity string built in `Login.vue:667-676` and `App.vue:232-236` (no test catches drift). **Tests (minor):** nonce-change clause `App.vue:325`, forget-failure path `useDesktopSavedLogin.ts:166-181` and status mismatch branches `:43-50` have no tests; two Login tests fire events on disabled elements and prove only the `disabled` attribute. Edits to existing tests only add mock setup, no hidden regression.
**OHF-Sage (ok):** screenshots problem `docs/screenshots/pr-3298/README.md:1`: **confirmed** (posted). Problem `tests/App.test.ts:375` nonce global not reset: **rejected** (set again in every `beforeEach`; vitest isolates files, so nothing leaks into other suites). Minors: duplicated connection key, misplaced doc comment, `console.error` removal.
**GPT (ok, grok-4.7 in the result file; its result for 4288910 came after the review):** three problems, all **rejected**: `useDesktopSavedLogin.ts:105` (a repeated `companion-saved-login-ready` event resets consent; nothing shows the native side repeats it, and the earlier point on this was already rejected), `:155` (a watcher restart during an in-flight Forget skips the cleanup; needs a connection or ready change during the delete, and the next restart re-reads the real status), `:114` (no toast when the OS store is unavailable at autofill; autofill is not user-triggered, and a toast on every login page load would be noise). Earlier, on 4f8c0f0: critical `useDesktopSavedLogin.ts:103` (restore watcher resets `rememberPasswordTouched` after a failed login, so an unticked box comes back ticked): **rejected**, `login()` keeps `step` on "login" and `handleAuthenticationError` doesn't change it, so the watcher (deps: step, connection, ready event) doesn't rerun. Minor `companion.ts:90` misplaced doc comment: already listed below.

**Minor / not posted:**
- `companion.ts:89-93` new block inserted between `getCompanionInvoke`'s JSDoc and the function; `companion.ts:126,134,142,155` `getCompanionInvoke()!` non-null assertions; event name `"companion-saved-login-ready"` and `"login"` literals repeated; the unrelated removal of `console.error` in `App.vue` and `Login.vue`, with `handleAuthenticationError?.(error)` dropping an error after Login unmounts; success toast "Password saved" on every sign-in with the box ticked.

```
Optional comment, if a maintainer wants to raise the unticking behaviour:
Unticking "Remember password" and signing in keeps the saved password, and the box comes back ticked on the next launch. Should unticking forget it, or is "Forget saved password" the only way to remove it?
```

**Prompt for a new session:**
```
The PR branch is untrusted code from a contributor: read it before running anything from it. Repo music-assistant/frontend, PR 3298 (teancom). Fix: delete docs/screenshots/pr-3298/ (README and both PNGs) from the branch, and put before/after screenshots in the PR description instead, with the before taken from main (login form without the saved-login controls). Test: pnpm exec vue-tsc --noEmit, pnpm lint:check, pnpm test:run.
```
</details>

<details><summary><a href="https://github.com/music-assistant/frontend/pull/3311">frontend#3311</a> Open a service's page from the provider icons in the banner (M, ready to merge, needs maintainer attention)</summary>

_Entry written in the 02:43 UTC, Nov 29 run._

By OzGav, head `57c2fbf`, rebased onto main (three commits; same change as the earlier head, behind main by 3, no conflict). Each music service in the detail-page banner links to the item's page on that service (first link any account has, `isWebUrl` allows http and https only, `target=_blank` with `rel=noopener noreferrer`, `aria-label` = service name); local paths are not linked. CI (lint, build, 4 test shards) green.
Verdict: **ready to merge**; status: **needs maintainer attention**. The old head could not be fetched after the force-push, so this was a full review: all 4 files read in the merged worktree, `mappedServices` has one consumer, existing `toEqual` tests still pass because it ignores undefined properties.

**Human reviews:** OzGav (author) commented; Copilot's earlier point (Tailwind instead of scoped CSS) was acted on. 0 open, 1 addressed. No Team approval yet.
**Hardware test:** not needed.
**Feedback:** [review posted](https://github.com/music-assistant/frontend/pull/3311#pullrequestreview-6101132188), no requested changes.

**Review per model:** **Claude:** no critical or problem, 3 minors (below). **GPT (ok):** no findings. **OHF-Sage (ok):** minor `DetailHeroProviders.vue:107` (scoped hover-opacity rule, could be `@max-[1156px]/detail-hero:hover:opacity-80`); the file's other container-query rules are scoped too, as before. Not posted.

**Minor / not posted:**
- Focus ring on `LINK_CLASS` (`DetailHeroProviders.vue:47`) reaches into the Vuetify variable; `DetailHeroLink.vue:4` uses `focus-visible:rounded ... focus-visible:outline-primary`.
```
[!NOTE] (ready to post if wanted) Optional: DetailHeroLink.vue uses `focus-visible:rounded ... focus-visible:outline-primary` for the same focus ring; matching it keeps the two hero links in step.
```
- The no-link test does not check that unlinked spans lack `aria-label`, `target` and `rel`.
- The new CSS comment at line 106 could be shorter: `/* icon-only links dim on hover */`.
- Only one screenshot in the PR; the project asks for before and after.

</details>

<details><summary><a href="https://github.com/music-assistant/frontend/pull/3333">frontend#3333</a> Add track release year rule to smart playlists (M, ready to merge, needs maintainer attention)</summary>

_Entry written in the 07:43 UTC, Nov 25 run (incremental review of b2eaf10)._

By dmoo500 (MEMBER, not in the Team list). Adds a "Track release year" rule to the smart playlist editor and read-only view, sending `track_year_from` / `track_year_to` (contract matches server#8133). The new commit b2eaf10 limits `flex-wrap` to the track-year row, adds a hint that tracks without a release date are excluded (`SmartPlaylistRulesList.vue`, `en.json`) and a test. CI green, merges cleanly onto main (behind main by 2, fine).
Verdict: **ready to merge**. Status: **needs maintainer attention** (since 07:05 UTC). It is the companion of [server#8133](https://github.com/music-assistant/server/pull/8133), which still has an open point for a maintainer, and it carries the `Waiting on backend` label. Hardware test: not needed. No backlog link. Not auto-approved (frontend is only approved for bot bumps).

**Human reviews:** none by Team members. The author added the before/after screenshots (narrow and wide) at 07:05; the earlier requested change is fixed (the responder confirmed in its [07:17 reply](https://github.com/music-assistant/frontend/pull/3333#issuecomment-7155700869)). 0 open points, 1 addressed.
**Posted:** [review on 744ff65](https://github.com/music-assistant/frontend/pull/3333#pullrequestreview-6053114784). Nothing new posted for b2eaf10: the responder's reply covers it.

**Review per model (team only)**
- Claude (incremental, delta read in full): the screenshots problem is **fixed**. No new problem. The earlier minor about `flex-wrap` hitting every rule is **fixed** by this commit.
- GPT (ok, b2eaf10): no findings. OHF-Sage (ok, b2eaf10): problem on one-off widths of the track-year row (`SmartPlaylistRuleRow.vue:11`): **rejected/downgraded to nit as before**, unchanged by the delta and a Team-adjacent decision the responder accepted ("keeping the longer label is fine"). Minors: range formatting copied from the year block with `!= null` vs `> 0` (`SmartPlaylistRulesView.vue:318`, `useSmartPlaylistRulesForm.ts:335`); the new warning test sits in `SmartPlaylistFavorites.test.ts` (`:19`).
- Minors, not posted: add-rule menu `w-[160px]` to `w-max` for all fields (`SmartPlaylistRulesList.vue:98`); same `CalendarRange` icon for both year rules; no reversed-range test.
</details>

<details><summary><a href="https://github.com/music-assistant/frontend/pull/3370">frontend#3370</a> Open the copy another music service has when finding an item (M, ready to merge, needs maintainer attention)</summary>

_Entry written in the 12:43 UTC, Nov 28 run; verdict and human reviews updated in the 13:43 UTC run._

By @OzGav (maintainer), head `f618a23`, CI green, merges cleanly, label "Waiting on backend" (pairs with server#8273). When "Find on your music services" returns an item from another service, the app shows a "Found on …" toast and opens its page; library items keep the update event; the latest commit adds a loading toast while the search runs. No critical finding. Copilot's two points (audiobook authors/narrators routing, a library merge shown as a service copy) were fixed by the author with tests: settled. Matches what server#8273 returns; harmless on its own.

**Screenshots problem: addressed.** The description now has a video (the author struck the "not useful" line), which was the one posted problem. I could not play the video, so its content is not checked, and it shows the after state only. Merge it after server#8273 (label "Waiting on backend"); the team merges, the bot does not approve frontend PRs.

**Human reviews:** none other than the author's replies to Copilot. **Feedback posted:** https://github.com/music-assistant/frontend/pull/3370#pullrequestreview-6097892895.

**Review per model**
- Claude: [problem, posted, now addressed] no screenshots/video. Minors (not posted): [ItemContextMenu.vue:1336](https://github.com/music-assistant/frontend/blob/f618a23d076e870b46b8b63b97c7556f3b954588/src/layouts/default/ItemContextMenu.vue#L1336) the condition checks the uri changed, not the service, so a same-service relink says "Found on X"; navigating to the copy even if the user moved on during the search ([:1352](https://github.com/music-assistant/frontend/blob/f618a23d076e870b46b8b63b97c7556f3b954588/src/layouts/default/ItemContextMenu.vue#L1352), GPT's point).
- GPT (ok): navigates after the search even if the user moved on: **downgraded to minor** (the user pressed Find on purpose).
- OHF-Sage (ok): no screenshots: confirmed at the time, addressed by the video.
</details>

<details><summary><a href="https://github.com/music-assistant/frontend/pull/3373">frontend#3373</a> Show a podcast's episode count from the server (S, ready to merge, needs maintainer attention: server#8305 first)</summary>

_Entry written in the 14:43 UTC, Nov 29 run; 15:43 UTC run: only the labels changed ("Waiting on backend" added), nothing else new._

By @OzGav (maintainer), head `fdd7d8a`. The podcast page shows the server's stored `total_episodes` in the hero and rows editor and counts episodes itself only when it is 0, null or missing. Blast radius: `episodeCount` is only used in `PodcastDetails.vue:7,117-119`, so the change stays in this view. Not an older-server fallback (no schema gating). Needs server#8305 merged first; clean merge onto main.

**Hardware:** not needed. **Human reviews:** Copilot's one thread (stale count for non-library podcasts, `PodcastDetails.vue:161`) was answered and declined by OzGav, a Team member: waived. No other human reviews. **Feedback posted:** [review](https://github.com/music-assistant/frontend/pull/3373#pullrequestreview-6103379184).

**Review per model**
- Claude: no critical or problem. Candidate [problem] `PodcastDetails.vue:97-102`: a library podcast from a service without library sync (e.g. Podcast Index) keeps the count from add time, up to about 90 days; downgraded to minor by the check (user can use Refresh, display-only). [minor] comment at `:159-161` overstates when the count arrives; [minor] `countEpisodes` turned from a declaration into a `const` (churn, `:174`); [minor] "Maintenance / chore" is ticked but the runtime behaviour changes; "Enhancement" fits and drives the label.
- Copilot: one thread, waived by OzGav.
- GPT: ok, no findings. OHF-Sage: ok, three minors (the `const` churn, no screenshots, the ticked type), all not posted; the missing screenshots are reasonable here since nothing changes on screen.

Ready-to-post comment for the template:
```
Nothing changes on screen, but the runtime behaviour changes (no more full episode load), so "Enhancement" may fit better than "Maintenance / chore" for the label.
```
</details>

<details><summary><a href="https://github.com/music-assistant/frontend/pull/3375">frontend#3375</a> Display disc subtitles in album track headings (M, almost ready, waiting for author)</summary>

_Entry written in the 22:44 UTC, Nov 30 run._

Shows the disc subtitle in the album track headings ("Disc 1 - Act I"), falling back to "Disc N", and turns the header test into an `it.each`. Part of a series with models#502 and server#8382. One confirmed problem: a long subtitle wraps and overflows the fixed 56px row.

**Human reviews:** none. 0 open points.

**Feedback posted:** [review on `563110e`](https://github.com/music-assistant/frontend/pull/3375) with one [PROBLEM] inline.

**Per model (team only):**
- Claude: no critical. Problem (confirmed): `ItemsListing.vue:354-362` / `.disc-header` (line 2913): `v-virtual-scroll` uses a fixed `item-height` (`TRACK_ROW_HEIGHT` = 56), the header is `height:100%` with 16px/8px padding and no truncation, so a two-line subtitle on a phone overflows upward over the previous row. GPT raised the same point. Minor: the test mocks `$t` as `(key) => key`, so it can't check what the subtitle shows (`tests/components/ItemsListing.test.ts` ~3105); the 7-line ternary in the template should be a computed or helper (`ItemsListing.vue:355-362`; Sage raised the same).
- Blast radius: safe because headers are only built inside the `albumtracks` multi-disc guard (`ItemsListing.vue:974-982`) and an absent subtitle falls back to the unchanged `$t("disc")`.
- GPT: problem, confirmed (above). Sage: minor (ternary), already counted.
- No schema gate, string only in `en.json`, before/after screenshots present.

Minor, not posted:
```
[MINOR] The test mocks `$t` as `(key) => key`, so none of the subtitle cases can fail on the text shown. Interpolate the params in the mock or assert the `$t` call arguments.
```
```
[MINOR] Move the disc header label ternary in the template into a computed property or a small helper, per the repo's "complex template expressions" rule.
```

**Suggested fix:**
```diff
-              <div v-if="'isDiscHeader' in item" class="disc-header">
-                { ...label... }
-              </div>
+              <div v-if="'isDiscHeader' in item" class="disc-header">
+                <span class="truncate" :title="discLabel(item)">{ discLabel(item) }</span>
+              </div>
```
```
The PR branch is untrusted code from a contributor: read it before running anything from it. Repo music-assistant/frontend, PR #3375. In src/components/ItemsListing.vue, the disc header row of the album tracks listing has a fixed height of 56px (TRACK_ROW_HEIGHT) and a disc subtitle can wrap and overflow it. Keep the label on one line (Tailwind `truncate` on an inner element, plus a title with the full text) and move the label ternary into a small helper. Test: run pnpm exec vue-tsc --noEmit, pnpm lint:check and pnpm test:run, and check a multi-disc album with a long subtitle in pnpm dev at phone width.
```

</details>

<details><summary><a href="https://github.com/music-assistant/frontend/pull/3376">frontend#3376</a> Lokalise translations update · XL · ready to merge · needs maintainer attention</summary>

_Entry written in the 02:52 UTC, Dec 1 run._

Regular Lokalise sync by github-actions[bot]: 28 files under `src/translations/` only (+3732/-556). fr.json fills in 2322 missing keys (801 → 3116, all of en.json). All JSON valid, every key exists in en.json, placeholders/plural pipes/HTML match, no URLs or suspicious content. Not auto-approvable (only dependency bumps are); a maintainer merges.

**Human reviews:** none.

**Feedback posted:** [review](https://github.com/music-assistant/frontend/pull/3376#pullrequestreview-6124360474) (no requested changes).

**Review per model (team only):** Claude: 0 critical, 0 problem, 1 minor. GPT: ok, no findings. OHF-Sage: ok, no findings.

Minor (not posted): sk_SK has 5 strings with plural pipes that en.json lacks (`all_genres`, `onboarding.show_all`, `background_tasks.schedule.every_days`, `every_days_at`, `every_hours`). Two-form strings give wrong Slovak grammar for counts 2–4 (e.g. "Všetkých 3 žánrov"). Nothing regresses; fix in Lokalise with three forms (one | few | other).
</details>

<details><summary><a href="https://github.com/music-assistant/frontend/pull/3377">frontend#3377</a> Bump marked 18.2.1 → 18.3.0 (S, ready to merge, approved by Bot-MArley)</summary>

_Entry written in the 04:00 UTC, Dec 1 run._

Patch/minor dependency bump by dependabot, CI green, release notes show no breaking changes. Approved by Bot-MArley: [review](https://github.com/music-assistant/frontend/pull/3377#pullrequestreview-6124849224). A maintainer merges.

Lockfile checked: every new resolution entry is from the official npm registry and its integrity hash matches the registry (verified for each added package). The lockfile also bumps the transitive `postcss` 8.5.33 → 8.5.34 (a real, trusted-publisher release from 2026-11-27, hash verified); it appears in every dependabot PR of this batch.

**Human reviews:** none.

**Second opinions:** GPT and OHF-Sage both `ok`, no findings. Claude: no critical, problem or minor findings.

</details>

<details><summary><a href="https://github.com/music-assistant/frontend/pull/3378">frontend#3378</a> Bump @tanstack/vue-form 1.33.5 → 1.33.6 (M, ready to merge, approved by Bot-MArley)</summary>

_Entry written in the 04:00 UTC, Dec 1 run._

Patch/minor dependency bump by dependabot, CI green, release notes show no breaking changes. Approved by Bot-MArley: [review](https://github.com/music-assistant/frontend/pull/3378#pullrequestreview-6124849886). A maintainer merges.

Lockfile checked: every new resolution entry is from the official npm registry and its integrity hash matches the registry (verified for each added package). The lockfile also bumps the transitive `postcss` 8.5.33 → 8.5.34 (a real, trusted-publisher release from 2026-11-27, hash verified); it appears in every dependabot PR of this batch.

**Human reviews:** none.

**Second opinions:** GPT and OHF-Sage both `ok`, no findings. Claude: no critical, problem or minor findings.

</details>

<details><summary><a href="https://github.com/music-assistant/frontend/pull/3379">frontend#3379</a> Bump typescript-eslint 8.73.0 → 8.74.0 (L, ready to merge, approved by Bot-MArley)</summary>

_Entry written in the 04:00 UTC, Dec 1 run._

Patch/minor dependency bump by dependabot, CI green, release notes show no breaking changes. Approved by Bot-MArley: [review](https://github.com/music-assistant/frontend/pull/3379#pullrequestreview-6124851584). A maintainer merges.

Lockfile checked: every new resolution entry is from the official npm registry and its integrity hash matches the registry (verified for each added package). The lockfile also bumps the transitive `postcss` 8.5.33 → 8.5.34 (a real, trusted-publisher release from 2026-11-27, hash verified); it appears in every dependabot PR of this batch.

**Human reviews:** none.

**Second opinions:** GPT and OHF-Sage both `ok`, no findings. Claude: no critical, problem or minor findings.

</details>

<details><summary><a href="https://github.com/music-assistant/frontend/pull/3380">frontend#3380</a> Bump reka-ui 2.11.0 → 2.12.0 (S, almost ready, CI test failed)</summary>

_Entry written in the 04:00 UTC, Dec 1 run._

Minor bump of reka-ui (UI primitives), but `Test and Lint` fails: test shards 1, 2 and 4 failed ([run](https://github.com/music-assistant/frontend/actions/runs/46570942588)). Not approved, no post (bot PR). A maintainer should look at whether the failing tests need adjusting for reka-ui 2.12.0 or whether dependabot should be told to skip it.

Lockfile checked: every new resolution entry is from the official npm registry and its integrity hash matches the registry (verified for each added package). The lockfile also bumps the transitive `postcss` 8.5.33 → 8.5.34 (a real, trusted-publisher release from 2026-11-27, hash verified); it appears in every dependabot PR of this batch.

**Human reviews:** none.

**Second opinions:** GPT and OHF-Sage both `ok`, no findings. Claude: no critical, problem or minor findings.

</details>

<details><summary><a href="https://github.com/music-assistant/frontend/pull/3381">frontend#3381</a> Bump dompurify 3.4.17 → 3.5.0 (S, ready to merge, approved by Bot-MArley)</summary>

_Entry written in the 04:00 UTC, Dec 1 run._

Patch/minor dependency bump by dependabot, CI green, release notes show no breaking changes. Approved by Bot-MArley: [review](https://github.com/music-assistant/frontend/pull/3381#pullrequestreview-6124848862). A maintainer merges.

Lockfile checked: every new resolution entry is from the official npm registry and its integrity hash matches the registry (verified for each added package). The lockfile also bumps the transitive `postcss` 8.5.33 → 8.5.34 (a real, trusted-publisher release from 2026-11-27, hash verified); it appears in every dependabot PR of this batch.

**Human reviews:** none.

**Second opinions:** GPT and OHF-Sage both `ok`, no findings. Claude: no critical, problem or minor findings.

Note for maintainers: dompurify 3.5.0 hardens sanitizing (custom elements in SVG/MathML removed, IN_PLACE fail-closed); the notes list these as fixes, not breaking changes.

</details>

<details><summary><a href="https://github.com/music-assistant/frontend/pull/3382">frontend#3382</a> Bump @vue/test-utils 2.5.1 → 2.6.0 (S, ready to merge, not auto-approved: breaking change in release notes)</summary>

_Entry written in the 04:00 UTC, Dec 1 run._

CI green and both second opinions are clean, but the 2.6.0 release notes list a **breaking change**: plain object and array props are no longer deeply reactive, so tests that mutate props in place must wrap values in `reactive()`. CI passes, so the existing tests seem unaffected, but the rule is no approval with a breaking change; a maintainer decides.

Lockfile checked: every new resolution entry is from the official npm registry and its integrity hash matches the registry (verified for each added package). The lockfile also bumps the transitive `postcss` 8.5.33 → 8.5.34 (a real, trusted-publisher release from 2026-11-27, hash verified); it appears in every dependabot PR of this batch.

**Human reviews:** none.

**Second opinions:** GPT and OHF-Sage both `ok`, no findings. Claude: no critical, problem or minor findings.

</details>

<details><summary><a href="https://github.com/music-assistant/frontend/pull/3383">frontend#3383</a> Bump eslint 10.15.0 → 10.16.0 (L, ready to merge, approved by Bot-MArley)</summary>

_Entry written in the 04:00 UTC, Dec 1 run._

Patch/minor dependency bump by dependabot, CI green, release notes show no breaking changes. Approved by Bot-MArley: [review](https://github.com/music-assistant/frontend/pull/3383#pullrequestreview-6124848663). A maintainer merges.

Lockfile checked: every new resolution entry is from the official npm registry and its integrity hash matches the registry (verified for each added package). The lockfile also bumps the transitive `postcss` 8.5.33 → 8.5.34 (a real, trusted-publisher release from 2026-11-27, hash verified); it appears in every dependabot PR of this batch.

**Human reviews:** none.

**Second opinions:** GPT and OHF-Sage both `ok`, no findings. Claude: no critical, problem or minor findings.

</details>

<details><summary><a href="https://github.com/music-assistant/frontend/pull/3384">frontend#3384</a> Bump vite 8.3.8 → 8.4.0 (L, ready to merge, approved by Bot-MArley)</summary>

_Entry written in the 04:00 UTC, Dec 1 run._

Patch/minor dependency bump by dependabot, CI green, release notes show no breaking changes. Approved by Bot-MArley: [review](https://github.com/music-assistant/frontend/pull/3384#pullrequestreview-6124848659). A maintainer merges.

Lockfile checked: every new resolution entry is from the official npm registry and its integrity hash matches the registry (verified for each added package). The lockfile also bumps the transitive `postcss` 8.5.33 → 8.5.34 (a real, trusted-publisher release from 2026-11-27, hash verified); it appears in every dependabot PR of this batch.

**Human reviews:** none.

**Second opinions:** GPT and OHF-Sage both `ok`, no findings. Claude: no critical, problem or minor findings.

Note: vite 8.4.0 deprecates `--configLoader=runner` (stabilises `--configLoader`); the repo doesn't pass that flag in its scripts as far as the diff shows.

</details>

<details><summary><a href="https://github.com/music-assistant/frontend/pull/3385">frontend#3385</a> Bump lint-staged 17.6.1 → 17.6.2 (S, ready to merge, approved by Bot-MArley)</summary>

_Entry written in the 04:00 UTC, Dec 1 run._

Patch/minor dependency bump by dependabot, CI green, release notes show no breaking changes. Approved by Bot-MArley: [review](https://github.com/music-assistant/frontend/pull/3385#pullrequestreview-6124848466). A maintainer merges.

Lockfile checked: every new resolution entry is from the official npm registry and its integrity hash matches the registry (verified for each added package). The lockfile also bumps the transitive `postcss` 8.5.33 → 8.5.34 (a real, trusted-publisher release from 2026-11-27, hash verified); it appears in every dependabot PR of this batch.

**Human reviews:** none.

**Second opinions:** GPT and OHF-Sage both `ok`, no findings. Claude: no critical, problem or minor findings.

</details>

<details><summary><a href="https://github.com/music-assistant/frontend/pull/3386">frontend#3386</a> Bump vue-i18n 11.4.23 → 11.4.24 (M, ready to merge, approved by Bot-MArley)</summary>

_Entry written in the 04:00 UTC, Dec 1 run._

Patch/minor dependency bump by dependabot, CI green, release notes show no breaking changes. Approved by Bot-MArley: [review](https://github.com/music-assistant/frontend/pull/3386#pullrequestreview-6124848347). A maintainer merges.

Lockfile checked: every new resolution entry is from the official npm registry and its integrity hash matches the registry (verified for each added package). The lockfile also bumps the transitive `postcss` 8.5.33 → 8.5.34 (a real, trusted-publisher release from 2026-11-27, hash verified); it appears in every dependabot PR of this batch.

**Human reviews:** none.

**Second opinions:** GPT and OHF-Sage both `ok`, no findings. Claude: no critical, problem or minor findings.

</details>

<details><summary><a href="https://github.com/music-assistant/local-audio-addon/pull/61">local-audio-addon#61</a> Run Local Audio standalone and control it through its socket: Compose project, port option, shared socket (L, not ready yet, waiting for author)</summary>

_Entry written in the 14:30 UTC, Nov 23 run (head 08ab7a8)._

By florian-asche. Adds a standalone Compose project, renames the build compose file, adds a `SENDSPIN_PORT`/`port` option and shares the control socket with other HA apps. The shell side is solid (port validation, injection protection, quoting, smoke tests). The standalone Compose project has real problems and the PR bundles four changes. CI and smoke tests green.
Verdict: **not ready yet**; status: **waiting for author**.

**Human reviews:** No human reviews. 0 open.
**Hardware test:** not confirmed; author says not tested on real hardware or HAOS.
**Feedback:** [review posted](https://github.com/music-assistant/local-audio-addon/pull/61#pullrequestreview-6022873860).

**Review per model:**
**Claude** (self-check: confirmed 6, downgraded 3): [CRITICAL] `docker-compose.yml:14,55` socket dir on host tmpfs, owner set only by a one-shot service, so the player can't create `control.sock` after a reboot: **confirmed**; `.env.example:97` `SENDSPIN_ALLOW_UNPAIRED=true` active by default: **downgraded to problem** (disclosed, PR asks for the decision); rename changes what existing users run: **confirmed**; fixed `container_name` `:22`: **confirmed**; `/etc/timezone` mount `:58`: **confirmed**; README `:278` contradicts the design: **confirmed**; no version bump/CHANGELOG: **confirmed**; apparmor unconfined `:27`: **downgraded to minor**; four features in one PR: **downgraded to minor**. **GPT (ok):** two criticals, **not confirmed yet (unverified, listed here only)**: (a) `config.yaml:39` s6-overlay mounts a tmpfs on /run and covers the bind, so `control.sock` never appears in the app_config folder (this would break the whole HA socket share; needs a test on HAOS); (b) docker-compose always bind-mounts the Pulse runtime dir, `/etc/timezone` and `/var/run/dbus`, failing where missing (the `/etc/timezone` part is confirmed above). **OHF-Sage (ok):** same as the problems above.

**Minor / not posted:**
- `Dockerfile:178-185` `chmod 0777` without the sticky bit on `/run/sendspin-cli` (1777); `README.md:107` says eighteen variables, the table has 19; `ENV_FILE` undocumented; `chown -R` on a user-set dir; `.env.example:102` 'for now' wording; long comments in `config.yaml`/`Dockerfile`.
- Unproven: with the socket dir on persistent `app_config` storage a stale `control.sock` may survive restarts; does sendspin-cli unlink before bind()?

For a human: the author says not tested on real Avahi/audio or HAOS. Not drafted or asked about hardware by the bot (not clear the hardware rule covers a Docker audio add-on); a maintainer may want to.
</details>

<details><summary><a href="https://github.com/music-assistant/mobile-app/pull/1343">mobile-app#1343</a> Add an Interface section to the settings, with configurable badges (L, merge conflict, open maintainer points, not ready yet, waiting for author)</summary>

_Entry written in the 17:44 UTC, Nov 25 run; head unchanged, human reviews updated)._

By Stefterv (contributor). Adds `BadgeVisibility` (type, source, explicit, progress switches, all on by default) stored in `SettingsRepository` and read through `LocalBadgeVisibility`; a new `InterfaceSection` card with theme, accent, dynamic colors, badges and landscape; the theme chooser becomes a segmented button; the dynamic-colors entries are removed from the player and item overflow menus. Code is idiomatic and docs are updated. The branch conflicts with main (`ItemHeader.kt` gained `export`). CI green (detekt, compile, build). Verdict: **not ready yet**. Status: waiting for author (formatBCE asked "what do we do about it?" on 11-18, no reply).

**Human reviews:** formatBCE bumped the author again on 11-25 17:07Z ("@Stefterv bump?"), still no reply. formatBCE: CHANGES_REQUESTED on the head (item page header also affected by the switches, preview differs from real tiles, stale comments); comments: wants several PRs, the in-app progress icon, asks whether disabling progress makes sense, objects to removing the dynamic-colors menu entries, asks for a persistence test (`AccentColorPersistenceTest` style), flags uneven row heights. seadowg: CHANGES_REQUESTED (use the PR template), suggests a "Customize badges" long-press dialog. All open. remon1496: praise.

**Feedback on the PR:** none posted: every confirmed point was already raised above.

**Blast radius:** `Badges` and `ProgressBadge` are used by every grid tile and row and by `ItemHeader.kt` (the unintended consumer). `dynamicColorsMenuOption` was used only in `PlayersPager` and `ItemHeader`, both removed. Defaults are all true, so existing users see no change.

**Team only, per model:** *Claude:* [problem] header side effect (already raised); [problem] scope: menu removal, theme chooser redesign, landscape move bundled (already raised); [problem] no persistence test for the four badge keys (already raised); [minor] preview reads `LocalBadgeVisibility` for progress only; [minor] empty badge line on rows; [minor] stale comments (`InterfaceSection.kt:82`, `BufferIndicatorMenu.kt:17`, `ItemDetailsTest.kt:81`); [minor] unrelated restyle of the accent label. *GPT* (ok): [problem] `AccentColorSection.kt:76` one-time scroll may capture the default accent before the stored one arrives: **unproven** (not settled by reading). *OHF-Sage* (ok): [problem] scope: **confirmed, already raised by formatBCE**; [minor] preview: **confirmed, already raised**; [minor] docs describe the change ("replaced the top bar toggle"): **confirmed** (dashboard only).

</details>

<details><summary><a href="https://github.com/music-assistant/mobile-app/pull/1458">mobile-app#1458</a> Prepare smartphone app for watch connection (L, almost ready, needs maintainer attention, open maintainer point)</summary>

_Entry written in the 14:00 UTC, Nov 30 run; human reviews updated in the 14:43 UTC run._

_The 21:44 UTC, Nov 30 run: formatBCE (a maintainer) requested changes on 1e80863 at 21:26: inert without the watch app on Android (`CapabilityClient`), never gate the revocation, the `savedToken` fix, the Siri commit in its own PR, plus should-fix and nit items. Verdict now **not ready yet**, status **waiting for author**. The earlier open point (universal for any wearable) is dropped: official watch apps only._

Adds a `:watch-contract` module and a `WatchConfigPublisher` that sends the server address and token to a paired Wear OS or Apple watch (first contribution). One bug: the failed-auto-login check uses `wasAutoLogin` instead of the failure's `savedToken`. Review posted: https://github.com/music-assistant/mobile-app/pull/1458#pullrequestreview-6113477709. Hardware: not a player provider; Android tested by the author, iOS only on the simulator.

**Human reviews:** @formatBCE requested changes on 1e80863 ([review](https://github.com/music-assistant/mobile-app/pull/1458#pullrequestreview-6113719792)): make sure the change is universal for any wearable app and state it. The author [replied](https://github.com/music-assistant/mobile-app/pull/1458#issuecomment-7281163400) that it cannot be universal (platform-specific APIs). Open, waiting on @formatBCE.

**Review per model:**
- Claude: [problem, confirmed] `WatchConfigPublisher.kt:70-71` wrong flag (cold-start auto-login without reply signs the watch out; rejected token after an earlier auto-login is never revoked); the test builds a state the real client never produces. [problem, downgraded to minor] `.claude/dependencies.md` is not updated for `play-services-wearable` (guidelines.md maintenance rule; project-structure.md and architecture.md also stale). Minor: first Google Play services dependency (phones without Play services unproven); unrelated `MA_NO_SIRI` switch in `iOSApp.swift:318-337` although the PR says no unrelated changes; misleading comment on the no-op `WatchLink` fallback in `SharedModule.kt:166-174`; unused iOS framework and empty `commonTest` in `watch-contract/build.gradle.kts`; long comments.
- GPT: critical on the same `wasAutoLogin` point: counted once, at problem (self-check). Docs problem: minor. MA_NO_SIRI: minor.
- Sage: same `wasAutoLogin` problem plus the test (one point), `MA_NO_SIRI` problem (kept as minor, an unrelated change a maintainer can waive), `runCatching` too broad (minor), long comment, unused framework.

Ready-to-post (minor, not posted):
```
Please add play-services-wearable to .claude/dependencies.md and the watch-contract module to .claude/project-structure.md (guidelines.md maintenance rules). The MA_NO_SIRI switch in iOSApp.swift is unrelated to the watch link and would fit better in its own PR.
```

</details>

<details><summary><a href="https://github.com/music-assistant/mobile-app/pull/1459">mobile-app#1459</a> Add Wear OS companion app (Android-only) (XL, almost ready, waiting for author, no GPT result read, needs maintainer decision on GMS dependency)</summary>

_Entry written in the 14:43 UTC, Nov 30 run._

_The 21:44 UTC, Nov 30 run: formatBCE (a maintainer) asks to **hold this PR**: #1458 goes first and inert, then a shared core module extracted in the main app, then the watch app on top. Release path and real-watch testing are needed later. Verdict **not ready yet**, status **waiting for author**._

New Wear OS app (`:wearApp`, `:watchShared`, `:watch-contract`) by a first-time contributor. Full review by three readers, whole diff read. Two confirmed problems posted; it also carries #1458's phone-side code (stack on #1458).

**Human reviews:** none.

**Posted:** review with 2 inline problems on 45f12b5 (feedback requested from @MrSnowflake).

**Claude (self-check: 1 confirmed, 3 downgraded):**
- [PROBLEM, downgraded from critical] `WatchConfigPublisher.kt:71` tests `wasAutoLogin` instead of `savedToken == KEEP_AND_RETRY` (same as the open point on #1458); the test locks in the wrong state.
- [PROBLEM, confirmed] `WatchServerConfig.kt:47` drops plain http image URLs the phone sends through the imageproxy.
- [MINOR, downgraded] release signing path in `wearApp/build.gradle.kts:50-58` is wrong for CI, but no workflow builds the watch release; versionCode 1019 hardcoded.
- [MINOR, downgraded] duplicates #1458's phone-side files (8 of 10 byte-identical; `libs.versions.toml` and `settings.gradle.kts` would conflict); body doesn't say it is stacked.
- Unposted for the team: first Google Play services dependency in the phone app (`play-services-wearable`), `WatchConfigPublisher` starts eagerly for every Android user and writes the token to the Data Layer even without a watch: a maintainer decision. Unused `coil.compose`, `material-icons-extended`, ktor websocket/json and four unused drawables with minify off. QueueSheet.kt is 716 lines (KISS). Stale or history-style comments across NowPlayingScreen, QueueSheet, wear-app.md (492 lines); duplicate version key `androidx-lifecycle-android`; unused `serverId`; `MaSession.kt:202` sets the connection before auth.
- GPT: result file could not be parsed this run (retry next run). OHF-Sage: ok, findings overlap the above (coil, icons, versionCode, broad catches).

**Update, 22:44 UTC run:** formatBCE (Team) [agreed](https://github.com/music-assistant/mobile-app/pull/1459#issuecomment-7292310519) after discussion that the watch apps live in this repo, and laid out a merge order (mobile-app#1458 first, inert without the watch app). The author said they will report back after testing on an iPhone and Apple Watch. No new commit; the earlier review and the two open [PROBLEM] points stand. Waiting for author.

</details>

<details><summary><a href="https://github.com/music-assistant/models/pull/502">models#502</a> Add optional disc subtitle to Track (S, ready to merge, needs maintainer attention, needs maintainer approval: not a bot bump)</summary>

_Entry written in the 22:44 UTC, Nov 30 run._

Adds an optional `disc_subtitle: str | None = None` to `Track` and a round-trip test. It serializes cleanly with mashumaro, older clients ignore the extra key, and server#8382 uses it the same way (per album, from file tags). models has no version or schema constant to bump.

**Human reviews:** none. 0 open points.

**Feedback posted:** [review on `ba45716`](https://github.com/music-assistant/models/pull/502): looks good, merge and release models first, then server#8382 bumps its pin.

**Per model (team only):**
- Claude: no critical or problem. Minor: `media_item.py:370-371` sits under the "only populated when a FULL track is requested" comment that belongs to `audio_metadata`, though the server fills `disc_subtitle` on listings too; move it next to `disc_number` / `track_number`. Blast radius safe because `Track.__eq__`/`__hash__` compare `uri` only and the server writes track rows from explicit column dicts.
- GPT: ok, no findings. Sage: problem, rejected: it wants the field on `MediaItemMetadata`, but the subtitle belongs to the album-track relation like `disc_number`, which is also top-level on `Track`.

Minor, not posted:
```
[MINOR] Move `disc_subtitle` next to `disc_number` / `track_number`: it is not under the "only populated when a FULL track is requested" rule of the comment above it.
```

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/4050">server#4050</a> Add web broadcast provider (XL, almost ready, open maintainer point, 🔴 10d)</summary>

_Entry updated in the 12:44 UTC, Nov 27 run (incremental review of 25e7464). Earlier: 08:44 UTC, Nov 26 run (d47758e); written in the 06:48 UTC, Nov 26 run (57854b5, full)._

**Update at 25e7464 (incremental, 139 lines, 12:44 UTC run):** stations now stream in MP3 through dev's per-player playback quality setting (`playback_quality_codecs`, `default_playback_quality`, provider.py:865-875) and the fixed content length setting and its route are removed. No new critical or problem; no new minor. No migration needed: the provider is new and dev's generic migrations already drop `requires_fixed_content_length` and map a stored codec. Shared code (`streams/controller.py`, `helpers/audio.py`) unchanged, no schema constant changed (API 127). GPT's two problems (header control characters, ICY title without artist) and Sage's three problems (`queue.flow_mode` and `seek_position` writes, class after helpers) were all downgraded to minor; the two that matter are already on the list below. Still open minors: `_icy_title_for_queue` skips `shown_stream_metadata` (provider.py:802-809), private helpers above the public class (745-809), long private docstrings, `_sanitize_header` strips only CR/LF/tab (provider.py:771, `helpers.util.sanitize_http_header_value` exists), core's 'Prefer WAV for live sources' toggle does nothing on a station (players.py:1311). Posted [a short review](https://github.com/music-assistant/server/pull/4050#pullrequestreview-6088427876): no new changes, still waiting on the maintainers' design questions. Verdict stays **almost ready**, status **needs maintainer attention**; hardware test still `asked` (VLC, Chrome, raw socket only).

**Summary:** OzGav's new Web Broadcast player provider. Each configured station is a virtual player whose queue is served as an HTTP Shoutcast/ICY stream (MP3 or AAC) through one shared ffmpeg pipeline fanned out to every listener. Since the last review the author moved it to the new player model, lets a station broadcast radio and other live sources, keeps the resume point, waits for the next item, and refuses media a station cannot broadcast (Spotify Connect, announcements). Core changes only by moving ICY frame building into `helpers/audio.format_icy_metadata_frame`. Merges cleanly onto dev, no schema constant changed, no new dependency. All earlier critical and problem findings are fixed in the current code. The one problem (track broadcasts bypassed `get_stream`) is fixed at d47758e. Verdict **almost ready**, held back by the open design threads of marcelveldt. Status **needs maintainer attention**.

**Responder (07:17 UTC):** MarvinSchenkel asked `@Bot-MArley review again` ([comment](https://github.com/music-assistant/server/pull/4050#issuecomment-7185002430)); the responder reviewed 57854b5 in full and posted [this review](https://github.com/music-assistant/server/pull/4050#pullrequestreview-6069931689): no new critical or problem, the `get_stream` problem is still open. GPT's critical (non-latin-1 icy-name) was rejected, and Sage's problem (provider writes `queue.flow_mode` and `seek_position`) was downgraded to minor by the self-check. Verdict, status and open points are unchanged, and nothing was posted by the 07:43 run.

**Human reviews:** marcelveldt (Team) commented on 14011e0; his architecture threads (dynamic players, naming, overlap with `MultiClientStream`) are still open and wait on him, and OzGav asked whether it can merge as is with dynamic mode as a follow-up ([comment](https://github.com/music-assistant/server/pull/4050#issuecomment-6810837287)). meiser79's idle-silence request is a follow-up the author agreed to (addressed). Hardware test: asked on Nov 12; the author tested with VLC, a Chrome tab and a raw socket client only, so it stays `asked` (Team member's PR, never moved to draft).

**Feedback posted:** [review on 57854b5](https://github.com/music-assistant/server/pull/4050#pullrequestreview-6069782076) (one [PROBLEM], with an inline comment on `provider.py:551-560`).

**Team only, per model:**
- Claude, **confirmed [PROBLEM]** [`provider.py:551-560`](https://github.com/music-assistant/server/blob/57854b53ce286e2a4620bf7727d0f020ccc96f44/music_assistant/providers/webradio/provider.py#L551-L560): track items call `get_queue_flow_stream` directly, so they skip the active output stream count, the overlay mix and the processing context (`controller.py:1793`, `:2085-2088`, `:2641`). Audio analysis then keeps its idle budget next to the realtime ffmpeg, and an enabled overlay is not broadcast. Fix: use `get_stream(..., force_flow_mode=True)` for every item (test at `test_provider.py:622-633` pins the old behaviour).
- Claude, **already raised by Copilot** (thread 4182786981, mostly addressed): tests missing for slow-listener eviction, the `no_subscribers`/`stopped` exits of `_run_one_flow_session`, ICY title updates, the main path of `_handle_stream_request`, `refresh_station_route`, `stop()`, the reconnect race and the forced-cancel fallback. Self-check: confirmed as a problem, narrower than claimed; not posted again.
- Claude, **downgraded to minor** (self-check): ICY title uses `stream_title`, core uses `audio_analysis.shown_stream_metadata` (`provider.py:835-842`); same result today, since no shipped provider reports recognised metadata. Sage raised the same point: minor.
- Claude, **rejected** (self-check): `codeowners` is `@music-assistant`; OzGav chose that himself in b8527a1, and 50 manifests do the same.
- Minor: every MP3 producer restart writes an ID3v2 header into the open body (`provider.py:561-571`; `extra_output_args=["-id3v2_version","0"]`). An announcement on a playing station stops the queue first and drops all listeners (`provider.py:962-1002`). `test_icy_metadata_frame.py` sits in `tests/core` instead of `tests/helpers/test_audio.py` and has no case for a payload of 2048 bytes or more. `strings.json` lacks `manifest.description`. The English `"(unavailable)"` goes into a translated label (`provider.py:917`). The private helpers (`provider.py:778-842`) sit above the public class. Private docstrings with `:param:` lists (`provider.py:341-347` and others). The docstring at `provider.py:141-142` is wrong about `supported_features`, and the `"stopped"`/`"ended"` return docs at `:547-549` are inaccurate. `slugify_station_name` only wraps `slugify`. `icon.svg` carries editor metadata.
- Blast radius: `format_icy_metadata_frame` is byte-identical for frames under 2048 bytes; callers are `controller.py:1861` and `provider.py:580`. For 2048 to 4080 bytes it now frames correctly (the old `chr(n).encode()` corrupted it), above 4080 it raises `ValueError` (not plausible for a title plus URL). Safe because the one core caller only writes the returned bytes.
- Usage policy: no service audio URL exposed, nothing written to disk, no music-service API calls, one upstream per station. Open question for maintainers: the station URL `/webradio/<slug>.mp3` is stable, guessable and unauthenticated.
- OHF-Sage (ok): [PROBLEM] `queue.flow_mode = True` set by the provider (`provider.py:984`) is **rejected**: already raised by Copilot, intentional and commented. [PROBLEM] `_join_at_live_position` writes `seek_position` (`provider.py:826`) is **rejected**: guarded by `allow_seek`, and core sets the same attribute on the same item (`provider.py:454`). [PROBLEM] ICY title: **downgraded** (see above). Minor: provider in a single 1000-line file; `helpers.py` wrapper.
- GPT: (ok, grok-4.7 per result file) one critical at [`provider.py:804`](https://github.com/music-assistant/server/blob/57854b53ce286e2a4620bf7727d0f020ccc96f44/music_assistant/providers/webradio/provider.py#L804): `_sanitize_header` strips CR/LF/tab only and aiohttp supposedly encodes headers as latin-1, so a non-latin-1 station name gives a 500. **Rejected**: aiohttp serialises response headers as UTF-8, and the earlier head decision on this point was minor (admin-set value). A maintainer can double-check on a station named with non-latin-1 characters.

Ready-to-post minor (not posted):
```text
Optional: pass `extra_output_args=["-id3v2_version", "0"]` to `get_ffmpeg_stream` for the MP3 producer, so a restart doesn't write an ID3v2 header into the stream of listeners who stay connected.
```

**Update at d47758e (incremental, one commit):** `_queue_stream` now feeds every item through `streams.get_stream(..., force_flow_mode=True)` ([provider.py:592-611](https://github.com/music-assistant/server/blob/d47758e949ec9e36a16deb93db41679324a81bc9/music_assistant/providers/webradio/provider.py#L592-L611)), so tracks get the output stream count, overlay mix and processing context; live items keep the single-item path. **Fixed**, no new critical or problem; the edited test pinned the old behaviour and its replacement covers TRACK, RADIO and AUDIO_SOURCE. The responder confirmed it in the thread at 08:12, so nothing new was posted. Blast radius: only the private `_run_one_flow_session`/`_queue_stream`; core is unchanged.
GPT (ok): critical at `provider.py:524` (a reconnect between the clean exit and the `finally` gets a 503) **rejected**: the lock release, the `return` and the `finally` run with no await in between, so no listener can start a producer in that gap. Problems: `flow_mode` write and `seek_position` write **rejected** (earlier decisions kept); `_sanitize_header` vs the shared `sanitize_http_header_value` stays **minor** (admin-set value, earlier decision). OHF-Sage (ok): the same `flow_mode` and `seek_position` points, rejected; the 995-line provider file is a minor. Verdict stays **almost ready**: marcelveldt's design threads and the unconfirmed hardware test.

Ready-to-post minor (not posted):
```text
Optional: use `sanitize_http_header_value` from `helpers/util.py` for `icy-name` and `icy-description` instead of `_sanitize_header`. It also strips the other control characters, and core uses it for the same headers.
```

**Update, 09:43 UTC run:** MarvinSchenkel asked for a recheck; the responder [replied](https://github.com/music-assistant/server/pull/4050#issuecomment-7187733538) that the `get_stream` change request is fixed at d47758e. The design threads and the real-hardware question still wait on marcelveldt. Verdict unchanged.
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/5928">server#5928</a> Cast dashboard support for the MilkDrop visualizer (L, almost ready, needs maintainer attention, 🔴 10.0d)</summary>

_Entry written in the 14:43 UTC, Nov 26 run (human reviews and verdict updated)._

New head 1d231ab only merges `dev` in: the PR diff is identical to the last review (f2e486c). The merged tree still fits: no caller, signature or event this PR uses changed on `dev`. Cast dashboards get the MilkDrop visualizer with the caster's preferences, through a viewer_key that rotates on every show. No criticals or problems. GPT's critical (forced Chromecast relaunch clears the new key) is confirmed again, as a minor. Badges: behind dev (3), open maintainer point. Not ready to merge because of OzGav's moot open thread and ❓ the hardware question.

**Human reviews:** OzGav's `_last_report` point is moot but stays open until OzGav or a maintainer acknowledges it. MarvinSchenkel ([comment](https://github.com/music-assistant/server/pull/5928#issuecomment-7190926713)) says the code looks fine but per-user preferences break the Home Assistant integration (media_player per device, automations cannot pass preferences); suggests dashboard settings in MA configurable per dashboard device instead of per user, and asks for @marcelveldt's opinion. The author replied at 14:26Z that he awaits instruction. Open Team point, waiting on marcelveldt's decision, then the author. 2 open points.

**Hardware:** ❓ needed (Chromecast, Apple TV and Fully Kiosk launch paths). [On frontend#2617](https://github.com/music-assistant/frontend/pull/2617#issuecomment-6898296773) the author says both halves were tested on an Android TV box used as a Chromecast receiver and as a Fully Kiosk display, but not on this PR. The AirPlay change (it only passes `dashboard_id`) is untested. Not asked again: Team author, and he already said it.

**Posted:** https://github.com/music-assistant/server/pull/5928#pullrequestreview-5966516556 (COMMENT, looks good). Previous: [COMMENT on f2e486c](https://github.com/music-assistant/server/pull/5928#pullrequestreview-5921183553). Responder: on Nov 16, 14:32Z, MarvinSchenkel asked for a review of f2e486c. It was already reviewed, so the responder replied with a link.

**Blast radius:** `resolve_dashboard_url` gets `dashboard_id=None`. Its callers are [airplay](https://github.com/music-assistant/server/blob/1d231abbfc80f742e2c247427a6cd16be7b3fceb/music_assistant/providers/airplay/dashboard.py#L173), [chromecast](https://github.com/music-assistant/server/blob/1d231abbfc80f742e2c247427a6cd16be7b3fceb/music_assistant/providers/chromecast/dashboard.py#L155) and [fully_kiosk](https://github.com/music-assistant/server/blob/1d231abbfc80f742e2c247427a6cd16be7b3fceb/music_assistant/providers/fully_kiosk/dashboard.py#L103), all updated. Safe because `_dashboard_route` only adds a query when an id is given ([controller.py:529-538](https://github.com/music-assistant/server/blob/1d231abbfc80f742e2c247427a6cd16be7b3fceb/music_assistant/controllers/dashboard/controller.py#L529-L538)), so the validation call at [controller.py:195](https://github.com/music-assistant/server/blob/1d231abbfc80f742e2c247427a6cd16be7b3fceb/music_assistant/controllers/dashboard/controller.py#L195) is unchanged. `auth.update_user` adds one read and a notify, only when preferences are passed. Schema: no constants changed. The new commands are used only by the bundled frontend, so no bump is needed.

**Claude:** 0 critical, 0 problem, 5 minor (unchanged from last run):
- [controller.py:269](https://github.com/music-assistant/server/blob/1d231abbfc80f742e2c247427a6cd16be7b3fceb/music_assistant/controllers/dashboard/controller.py#L269): the `get_viewer_preferences` docstring explains internals.
- [fully_kiosk/dashboard.py:30](https://github.com/music-assistant/server/blob/1d231abbfc80f742e2c247427a6cd16be7b3fceb/music_assistant/providers/fully_kiosk/dashboard.py#L30): `_escape_for_fully` sits above the public class.
- [controller.py:533](https://github.com/music-assistant/server/blob/1d231abbfc80f742e2c247427a6cd16be7b3fceb/music_assistant/controllers/dashboard/controller.py#L533): `_dashboard_route` mints keys as a side effect.
- [test_controller.py:481](https://github.com/music-assistant/server/blob/1d231abbfc80f742e2c247427a6cd16be7b3fceb/tests/controllers/dashboard/test_controller.py#L481): the unregister test doesn't check that the viewer key is removed.
- [test_controller.py:1041](https://github.com/music-assistant/server/blob/1d231abbfc80f742e2c247427a6cd16be7b3fceb/tests/controllers/dashboard/test_controller.py#L1041): the rewritten owner `get_url` test dropped its `/party` route check.

The edited tests were checked: none hide a regression. Unproven: the Fully Kiosk double-escape (needs a device).

**GPT (gpt-6.1-sol):** ok, 1 finding:
- critical: a forced Chromecast relaunch lets the old listener's `end_session` clear the new viewer key and owner ([chromecast/dashboard.py:177](https://github.com/music-assistant/server/blob/1d231abbfc80f742e2c247427a6cd16be7b3fceb/music_assistant/providers/chromecast/dashboard.py#L177) → [controller.py:390](https://github.com/music-assistant/server/blob/1d231abbfc80f742e2c247427a6cd16be7b3fceb/music_assistant/controllers/dashboard/controller.py#L390)). **Confirmed as minor:** the old listener is only dropped after the launch, so a new session id from a forced launch calls `_session_lost`. It only happens on the rare forced-relaunch path, and the display then shows default visualizer preferences until the next cast.

**OHF-Sage:** ok, 3 minors:
- KISS on the restore try/finally in [show_dashboard](https://github.com/music-assistant/server/blob/1d231abbfc80f742e2c247427a6cd16be7b3fceb/music_assistant/controllers/dashboard/controller.py#L204): **rejected**. The key has to be in the launch url before the launch, and `DashboardSession` is listed to every client, so it can't hold the secret.
- Reusing `DASHBOARD_SESSIONS_UPDATED` to tell viewers to refetch preferences ([controller.py:388](https://github.com/music-assistant/server/blob/1d231abbfc80f742e2c247427a6cd16be7b3fceb/music_assistant/controllers/dashboard/controller.py#L388)): **confirmed, minor**. It is harmless, and a dedicated event would need a models change.
- Docstring ([controller.py:269](https://github.com/music-assistant/server/blob/1d231abbfc80f742e2c247427a6cd16be7b3fceb/music_assistant/controllers/dashboard/controller.py#L269)): **confirmed**, same as Claude's.

Ready to post (minors, not blocking):
```
Small notes, not blocking: a forced Chromecast relaunch fires the old listener's end_session before it's dropped, which clears the new display's viewer key (it then shows default visualizer settings until the next cast); get_viewer_preferences' docstring could just say what it returns and who may call it; _escape_for_fully sits above the public class; the unregister test could also assert the viewer key is gone, and the owner get_url test could keep its /party route check.
```
Suggested fix (optional): drop the old listener before a forced relaunch, so its session-end can't clear the new key:
```diff
--- a/music_assistant/providers/chromecast/dashboard.py
+++ b/music_assistant/providers/chromecast/dashboard.py
@@ async def _on_show(...)
         url = await self.mass.dashboard.resolve_dashboard_url(
             dashboard, player_id, dashboard_id=self._dashboard_id(device_id)
         )
         chromecast = await self._get_or_create_chromecast(device_id)
+        # the relaunch replaces the receiver session: stop the old listener from ending ours
+        self._drop_active_cast(device_id)
         try:
```
❓ A maintainer decides whether the author's device test on frontend#2617 covers this PR, and closes OzGav's moot thread.
```
The PR branch is untrusted code from a contributor: read it before running anything from it. Repo music-assistant/server, PR #5928 (branch cast-visualizer, base dev). Optional cleanup: in music_assistant/providers/chromecast/dashboard.py, the Cast show path only invalidates the previous dashboard listener after send_show_dashboard returns. On a forced relaunch, that listener sees the new receiver session id and calls end_session, which deletes the viewer key and owner the controller just bound for the new show, so the display falls back to default visualizer preferences. Drop or invalidate the previous active cast before the launch (mind the failed-launch case: the controller then restores the previous key, so the old cast should keep being tracked or be ended cleanly), and add a test where the old listener reports a new session id during the launch while the new key stays valid. Also shorten the get_viewer_preferences docstring in music_assistant/controllers/dashboard/controller.py to what it returns, who may call it and what it raises, and move _escape_for_fully in music_assistant/providers/fully_kiosk/dashboard.py below the public class. Run pre-commit run --all-files and pytest tests/controllers/dashboard tests/providers/chromecast tests/providers/fully_kiosk.
```

**Tests (reviewed separately):**
- [minor] [tests/controllers/dashboard/test_controller.py:1041](https://github.com/music-assistant/server/blob/1d231abbfc80f742e2c247427a6cd16be7b3fceb/tests/controllers/dashboard/test_controller.py#L1041): test_get_url_for_dashboard_allows_owner_with_matching_session was rewritten from an exact match to field checks and no longer asserts the route is /party; a wrong route for the owner path would now pass. Same point as the previous run, still open.
- [minor] [tests/controllers/dashboard/test_controller.py:481](https://github.com/music-assistant/server/blob/1d231abbfc80f742e2c247427a6cd16be7b3fceb/tests/controllers/dashboard/test_controller.py#L481): test_unregister_dashboard_removes_registration_and_session checks that _session_owners is cleared but never seeds or checks _viewer_keys, so a regression that keeps the secret key after unregister goes unnoticed. Same point as the previous run, still open.

</details>

<details><summary>[server#7076](https://github.com/music-assistant/server/pull/7076) Add optional OpenID Connect authentication `XL` · not ready yet · needs maintainer attention `merge conflict` `behind base`</summary>

_Entry written in the 23:45 UTC, Oct 29 run._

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

<details><summary>server#7316 review detail (team only)</summary>

_Entry written in the 23:44 UTC, Nov 4 run._

- Posted problem: `mass.cache.set` at `audible/__init__.py:522` is non-persistent (30 day expiry), so a cache clear re-imports 180 days of history.
- GPT: critical "older Audible annotation can overwrite newer MA progress" (unproven, not confirmed: needs a read of `mark_item_played` handling); critical "completed book without an existing row records no completion" (unproven); minor private docstring (confirmed minor).
- Sage: watermark persistence (confirmed, posted); over-engineered batching/timestamp parsing (minor); hourly poll not configurable (minor); PR description style (not a code finding).
- Claude minors: magic number 60 (`:94`), dead plain-string watermark branch, no translation_key on the task, over-broad `except` in `remote_history.py:310`.

---

**Note from the 21:45 UTC, Nov 4 run** — server#7316 Audible app activity into Recently Played (XL, not ready yet, waiting for author)

Hourly import of Audible's Whispersync positions into `media_progress` through a new core `import_audiobook_progress`, plus an `include_in_progress_audiobooks` flag on `recently_played_items` used by the Recently Played row. `API_SCHEMA_VERSION` 102 → 103, no DB changes.

- **Human reviews:** fmunkes (maintainer, 2026-10-31) asked that a provider PR not change core and use `mark_item_played(..., user_initiated=False, provider_instance_id=...)` only for books whose position changed: **open, waiting on the author** (the author's Nov 4 comment only says rebased/green). Not repeated in the posted review.
- **Posted:** https://github.com/music-assistant/server/pull/7316#pullrequestreview-5776398842 (Recently Played row changes for everyone, API batches keep firing while Audible fails, tests tied to the real clock vs the 180 day cutoff).
- **Minor / dashboard only:** SQL in `import_audiobook_progress` is far more complex than needed and duplicates `mark_item_played`/`_upsert_playlog` (it writes no play_history row); `asin_chunks` batches by character length for fixed 10-char ASINs and `parse_timestamp` accepts speculative shapes; no config entry to turn the hourly poll off; PR description says API 101 but the diff goes 102 → 103; private-method docstrings too long; `60` magic number (3 copies); `OSError` can't occur around `int()`.
- **Schema:** API 103 collides with server#7359 and server#7375 (maintainers only); it would revert to 102 if the flag is dropped.

---

**Last full review, from an earlier run** — [server#7316](https://github.com/music-assistant/server/pull/7316) `XL` · not ready yet · waiting for author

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

<details><summary>[server#7327](https://github.com/music-assistant/server/pull/7327) Show and control AirPlay playback initiated outside MA on shairport-sync receivers (re-review: almost ready, needs maintainer attention)</summary>

_Entry written in the 11:44 UTC, Nov 12 run._

Shairport-sync external AirPlay session player (XL). Head 18dc49c unchanged; earlier findings kept (0 critical, 0 problem, 8 minor). Hardware confirmed.
Verdict: almost ready, needs maintainer attention (since 2026-11-06T23:49Z) because marcelveldt's MQTT question is answered but he hasn't come back.
New: OzGav asked the author on 2026-11-10 to reply to each Copilot problem and resolve the threads. Nothing pushed.

**Human reviews:**
- marcelveldt (Team): MQTT dependency question ([comment](https://github.com/music-assistant/server/pull/7327#issuecomment-6609262800)), author answered ([reply](https://github.com/music-assistant/server/pull/7327#issuecomment-6698918637)). **Open, waiting on marcelveldt.**
- OzGav (Team): reply to each Copilot problem and resolve the conversations ([comment](https://github.com/music-assistant/server/pull/7327#issuecomment-6758064625)). **Open, waiting on the author.**
No Team approval or CHANGES_REQUESTED.

---

**Newer note, from the 04:45 UTC, Nov 13 run** — <a href="https://github.com/music-assistant/server/pull/7373">server#7373</a> and <a href="https://github.com/music-assistant/server/pull/7327">server#7327</a> moved to draft

OzGav moved both to draft (03:58Z and 03:54Z) "due to the outstanding issues", asking the authors to mark them ready again when done. Not reviewed while in draft; earlier findings stay in `state.json`.

---

**Note from the 03:44 UTC, Nov 10 run** — [server#7467](https://github.com/music-assistant/server/pull/7467) and [server#7327](https://github.com/music-assistant/server/pull/7327) (almost ready, waiting for author)

Heads unchanged, earlier findings reused. server#7467: OzGav asks for before/after on the MA web player and mobile app (including the Pi + Deezer skip case) and whether this is a partial fix. server#7327: OzGav asks the author to answer each Copilot problem and resolve the conversations. Both are open Team points, so neither is ready to merge.

---

**Last full review, from an earlier run** — [server#7327](https://github.com/music-assistant/server/pull/7327) `XL` · almost ready · needs maintainer attention

New `ShairportSyncPlayer` shows another sender's session on shairport-sync receivers (mDNS flags) and, with an MQTT broker, metadata and controls. Decoder extracted into a shared helper (also used by the AirPlay Receiver plugin); `aiomqtt==2.5.1` added. Head 18dc49c is out of draft again, read in full, merges cleanly onto dev (behind), no schema change, no backlog link. Hardware: confirmed by the author ([comment](https://github.com/music-assistant/server/pull/7327#issuecomment-6565722188), shairport-sync 5.6.2, Classic sender; iPhone senders untested). Both problems from the earlier review are fixed on this head.

**Human reviews:** marcelveldt (Team) asked on 2026-11-03 whether the MQTT dependency is needed ([comment](https://github.com/music-assistant/server/pull/7327#issuecomment-6609262800)); the author replied 2026-11-06 ([comment](https://github.com/music-assistant/server/pull/7327#issuecomment-6698918637)): detection uses only the mDNS bit, MQTT is opt-in. **Open, waiting on marcelveldt** (`attention_since` 2026-11-06T23:49Z). The earlier Bot-MArley and Copilot inline conversations are still unresolved on GitHub although the code changed.

**Feedback:** [review on 18dc49c](https://github.com/music-assistant/server/pull/7327#pullrequestreview-5808992215) (summary only, nothing requested). Earlier [review](https://github.com/music-assistant/server/pull/7327#pullrequestreview-5731335626).

**Team only:**
- Rejected: GPT critical `shairport_player.py:301` (held foreign playback not re-presented after stream end on receivers without a session flag): a foreign sender keeps sending events that present it; edge case on old builds. GPT critical `:158` (mute capability kept on external session): `volume_mute` raises a clear `PlayerCommandFailed`; cosmetic, minor at most. Sage problem `shairport_mqtt.py:190` (broad except): it logs with `logger.exception` to keep the link up for all receivers, with a comment saying why. Sage problem `airplay_receiver/metadata.py:234` (split the receiver refactor): consumer keys checked and behaviour preserved, sharing the decoder is the stated aim. Sage problem `shairport_player.py:105` (too complex): subjective, the state machine is hardware tested and covered by tests.
- Blast radius: `controller.py:2142` now runs the takeover check on protocol players' state changes, safe because `plays_external_source()` (`protocol_backed_player.py:38-49`) is only true for chromecast/dlna/airplay players with an external active source. Unproven: when a pin is cleared from the protocol side the protocol player is not ungrouped (`controller.py:3601`).
- Minors (not posted): `shairport_metadata.py:187` pvol truncated with `int()` while `volume_set` rounds (slider drifts one point); `:15` fixed 44100 Hz for `prgr`; `:238` a replace clears the cached playback rate (iPhone path); `controller.py:3554` stale docstring on `_check_external_source_takeover`; private-method docstrings with `:param` lists (`controller.py:3608`, `airplay_receiver/metadata.py:236`, `shairport_metadata.py`, `shairport_player.py`); MQTT defaults duplicated in `provider.py:255/335`; every ssnc event now reaches the receiver's `_on_metadata_update` (noisy, harmless).

Ready-to-post minor, if wanted:

```
Small cleanup: the private-method docstrings in shairport_player.py, shairport_metadata.py and controller.py (e.g. _release_output_protocol_taken_over) are multi-line with :param lists; one line is enough for private methods.
```

</details>

<details><summary>server#7335 review detail (team only)</summary>

_Entry written in the 08:45 UTC, Nov 6 run._

- New `listenbrainz` provider (+1729): system-generated playlists, tracks resolved via MusicBrainz URLs or per-provider search. Posted: [review](https://github.com/music-assistant/server/pull/7335#pullrequestreview-5797972942). Blast radius: no shared code changed (only `translations/en.json`).
- **Posted [PROBLEM]s:** `parse_track` KeyError on optional JSPF fields (`parsers.py:80`; also GPT "critical", downgraded because I could not confirm LB omits the fields, so treat as unproven robustness gap); no miss cache / `SearchIncomplete` guard / low request priority, copied from Last.fm without its safeguards (`playlists.py:83`); playlists only in memory, empty after restart until the first full refresh (`playlists.py:135`); test asserts on `mass.music.search` while code calls `mass.music.tracks.search` (`test_playlist.py:295`); missing tests for the artist check and a refresh with real tracks.
- **GPT:** cache never expires (`playlists.py:177`): **rejected**, in-memory only, cleared on restart, no plausible failure. Parser KeyError: confirmed as problem. Docstring: minor.
- **Sage:** cross-provider reach into MusicBrainz (`playlists.py:281`): **rejected**, `lastfm_recommendations` does the same import. In-memory caches: confirmed (same as above). N+1 with no negative cache: confirmed (same as above). Minor: duplicated Last.fm resolver, log-and-reraise in `api_client.py`, docstring style.
- **Claude minor, not posted:** `refresh` catches no network errors; setup flow does not validate the username; `quote()` the username in the URL; `mappings[0]` may be an unavailable provider; `_streaming_track_providers` filters on `LIBRARY_TRACKS` not `SEARCH` and returns `list[Any]`; no `translation_key` on the scheduled task; `strings.json` lacks `manifest.description`; `documentation` empty; library-track cache entries may outlive a deleted track; `_search_result_matches` sits above the class with a long private docstring; comments restating code; several tests are brittle or unused (`hash()` timestamps, log text asserts, `hasattr` check).
</details>

<details><summary>[server#7373](https://github.com/music-assistant/server/pull/7373) Move the AI playlist artwork onto the shared task and throttle helpers (re-review: almost ready, waiting for author)</summary>

_Entry written in the 11:44 UTC, Nov 12 run._

## server #7373: Move the AI playlist artwork onto the shared task and throttle helpers (ryanmac8)

Head `ebfc4a9` · size **XL** (+1123/−539) · verdict **almost ready** · **waiting for author** since 2026-11-10T04:55Z

- Moves the playlist artwork's own queue, hourly deques and engine pause onto `Throttler`, one `run_background_task` pass, and a new shared per-engine `EngineThrottlers` (hass and openai_compatible). The cooldown only holds back LOW priority work.
- The shared helper changes are additive. `Throttler.acquire()` behaves the same, and the new `PluginProvider` methods default to "no cooldown". No schema or migration changes.
- Bot-MArley's two current-head problems (the preview is refused during a cooldown, the per-playlist retry wave) have no reply from the author yet.
- OzGav's three change requests look fixed in code but are still waiting on him.
- No new critical or problem findings. Both GPT findings rejected. The three Sage findings are confirmed as minor.
- Hardware test: not needed (AI Task / OpenAI-compatible plugin code only).

### Human reviews
| Reviewer | Latest | Commit |
|---|---|---|
| OzGav (team) | CHANGES_REQUESTED | 4192ba37 |

Open points (all waiting on **OzGav**, the author replied 2026-11-10 and the code backs each reply):
- [Cooldown leaks into AI Radio / quiz](https://github.com/music-assistant/server/pull/7373#discussion_r4501960045). Now only LOW priority waits (`plugin_engines.py:94-98`).
- [AI Radio `NotConnected` name match](https://github.com/music-assistant/server/pull/7373#discussion_r4501963227). Now handles `ProviderUnavailableError`/`RateLimited` (`ai_radio/runtime.py:939-953`).
- [`_working` stuck after a cancel while pending](https://github.com/music-assistant/server/pull/7373#discussion_r4501967772). The flag is gone and a test was added.

Addressed: 0. MarvinSchenkel only asked for a bot recheck.

### Bot-MArley feedback
- Current head: [review 5836928794](https://github.com/music-assistant/server/pull/7373#pullrequestreview-5836928794). Two PROBLEMs: [preview cooldown](https://github.com/music-assistant/server/pull/7373#discussion_r4521271191) and [backlog retry wave](https://github.com/music-assistant/server/pull/7373#discussion_r4521271195). No reply yet.
- Earlier: [review on d6a09af](https://github.com/music-assistant/server/pull/7373#pullrequestreview-5773944117). All three points resolved ([recheck](https://github.com/music-assistant/server/pull/7373#issuecomment-6733627368)).

### Claude
- **problem** (already posted by Bot-MArley): the preview is turned away during a cooldown. [ai.py#L463](https://github.com/music-assistant/server/blob/ebfc4a97e18ca457c86e70b117b470d5ea24826b/music_assistant/providers/playlist_metadata/ai.py#L463), [#L1211](https://github.com/music-assistant/server/blob/ebfc4a97e18ca457c86e70b117b470d5ea24826b/music_assistant/providers/playlist_metadata/ai.py#L1211), [#L1220](https://github.com/music-assistant/server/blob/ebfc4a97e18ca457c86e70b117b470d5ea24826b/music_assistant/providers/playlist_metadata/ai.py#L1220)
- **problem** (already posted by Bot-MArley): every held-back playlist gets its own retry timer and is re-fetched and logged at INFO on each wave. [ai.py#L856](https://github.com/music-assistant/server/blob/ebfc4a97e18ca457c86e70b117b470d5ea24826b/music_assistant/providers/playlist_metadata/ai.py#L856)
- **minor**: private-helper docstrings carry `:param:` lists. [ai.py#L1101](https://github.com/music-assistant/server/blob/ebfc4a97e18ca457c86e70b117b470d5ea24826b/music_assistant/providers/playlist_metadata/ai.py#L1101)
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

[SUGGESTION] The new private helpers (`_queue`, `_cooldown`, `_take_slots`, `_slots`, `_slots_key`, `_store_slots`) have multi-line docstrings with parameter lists. A one-line summary is enough for private methods.
```
- **minor**: "Refactor (no behaviour change)" is ticked, but the PR lists behaviour changes itself.
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

[SUGGESTION] The description notes several behaviour changes (AI Radio's error wording, `ProviderUnavailableError` from Home Assistant, a 60/min flood guard per engine, a new background task in the task list), so "Refactor (no behaviour change)" doesn't fit. Since that box sets the label and the release notes, could you tick "Enhancement" or "Maintenance" instead?
```
- **minor**: the store-order test was removed without a replacement. `_store_slots` still relies on `_store_lock`. [ai.py#L1150](https://github.com/music-assistant/server/blob/ebfc4a97e18ca457c86e70b117b470d5ea24826b/music_assistant/providers/playlist_metadata/ai.py#L1150)
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

[SUGGESTION] `test_the_newest_generation_times_are_stored_last` was removed, but `_store_slots` still depends on `_store_lock` to store the newest slot history last. A small test with two concurrent `_take_slots` calls and a slow first `cache.set` would keep that covered.
```

### GPT
- critical, hass `_fetch_image` connection errors don't arm the cooldown ([hass#L785](https://github.com/music-assistant/server/blob/ebfc4a97e18ca457c86e70b117b470d5ea24826b/music_assistant/providers/hass/__init__.py#L785)): **rejected**. The download runs right after a successful websocket call to the same HA, and 408/429/5xx are already mapped. A failure there is rare and costs at most one slot under the existing failure backoff, so it is minor at most.
- problem, AI Radio / quiz timeouts don't call `note_engine_outage()` ([runtime.py#L956](https://github.com/music-assistant/server/blob/ebfc4a97e18ca457c86e70b117b470d5ea24826b/music_assistant/providers/ai_radio/runtime.py#L956)): **rejected**. They never fed the artwork pause before this PR, and the cooldown only gates background work, so this is no regression.

### OHF-Sage
- problem, "Refactor" box despite behaviour changes / essay description: **confirmed as minor**. The template says the box drives the label and release notes, but the description states the changes openly. The "essay" part couldn't be checked against AI_POLICY here.
- minor, store-order test deleted: **confirmed**. `_store_slots` still relies on the lock.
- minor, private docstrings with parameter lists: **confirmed**. The team rule applies.

### Suggested fix (the two posted problems)
```diff
--- a/music_assistant/providers/playlist_metadata/ai.py
+++ b/music_assistant/providers/playlist_metadata/ai.py
@@ async def preview(self) -> tuple[ConfigEntry, ...]:
         async with self._preview_lock:
-            if paused := self._cooldown(image_engine):
-                raise ActionUnavailable(
-                    "The image engine could not be reached, "
-                    f"try again in {paused // 60 + 1} minute(s)"
-                )
             # previews count towards the hourly limit, like the covers they preview, and take
@@ async def _render_preview(
             if self._stopped:
                 raise ActionUnavailable("The provider is unloading")
-            if self._cooldown(engine):
-                # an earlier style found the engine unreachable or rate limited
-                raise ActionUnavailable("The image engine could not be reached")
             return await self._render(playlist, engine, look, context, concept)
@@ async def _preview_description(
-        if engine is None or self._cooldown(engine):
+        if engine is None:
             return ""
@@ async def _work(self) -> None:
         while self._pending and not self._stopped:
+            if wait := self._no_slot_for():
+                # nothing can be generated now, so the rest waits without being fetched
+                self._waiting.update(self._pending)
+                self._pending.clear()
+                self._retry_later(wait)
+                return
             item_id = next(iter(self._pending))
@@ async def _generate(self, item_id: str) -> None:
         if retry_in and not self._stopped:
-            self.logger.info(
-                "Waiting for the hourly limit or the engine, continuing with '%s' in %d minutes",
-                playlist.name,
-                retry_in // 60 + 1,
-            )
             self._waiting.add(item_id)
-            self.mass.call_later(
-                retry_in,
-                self._queue,
-                item_id,
-                task_id=self._task_id(f"retry_{item_id}"),
-            )
+            self._retry_later(retry_in)
+
+    def _no_slot_for(self) -> int:
+        """Return the seconds until an enabled kind has a free slot, 0 when one has."""
+        waits = []
+        for kind, enabled in (
+            (KIND_COVER, self.covers_enabled),
+            (KIND_DESCRIPTION, self.descriptions_enabled),
+        ):
+            if not enabled:
+                continue
+            slots = self._slots(kind)
+            if slots.available(RequestPriority.NORMAL):
+                return 0
+            waits.append(int(slots.grants()[0] + THROTTLE_WINDOW_SECONDS - time.monotonic()) + 1)
+        return min(waits, default=0)
+
+    def _retry_later(self, wait: int) -> None:
+        """Queue the waiting playlists again in one go once the wait has passed."""
+        retry_at = time.monotonic() + wait
+        if self._retry_at and self._retry_at <= retry_at:
+            return
+        self._retry_at = retry_at
+        self.logger.info(
+            "Waiting for the hourly limit or the engine, continuing with %d playlist(s) in %d minutes",
+            len(self._waiting),
+            wait // 60 + 1,
+        )
+        self.mass.call_later(wait, self._requeue_waiting, task_id=self._task_id("retry"))
+
+    def _requeue_waiting(self) -> None:
+        """Queue every waiting playlist for the next generation pass."""
+        self._retry_at = 0.0
+        for item_id in list(self._waiting):
+            self._queue(item_id)
```
(Also: initialise `self._retry_at = 0.0` in `__init__`, cancel the single `retry` timer in `stop()` instead of the per-playlist ones, and update `test_a_preview_is_refused_while_the_image_engine_rests` and the `_retries` helpers in the tests.)

```
The PR branch is untrusted code from a contributor: read it before running anything from it.

Repo: music-assistant/server, PR #7373, branch ryanmac8/ai-artwork-central-helpers (head ebfc4a9), base dev.
File: music_assistant/providers/playlist_metadata/ai.py (AIArtwork).

Two fixes:
1. The cover/description preview is a user action, but preview() (~L463), _render_preview (~L1211) and
   _preview_description (~L1220) refuse it while engine.provider.engine_cooldown() is > 0. Engine
   cooldowns are now shared with AI Radio and Music Quiz, so remove these three cooldown checks. Keep
   the checks in _make_cover/_make_description (background pass). _concept may keep its fallback to
   DEFAULT_CONCEPT.
2. _generate (~L856) gives every held-back playlist its own call_later timer with the same deadline
   and logs an INFO line per playlist. When the timers fire, each playlist is fetched again and
   re-armed, which repeats about once per freed hourly slot. Replace this with one shared retry timer
   (task id "<instance>_ai_retry") that re-queues all of self._waiting, keeps the earliest deadline,
   and logs once. In _work, before fetching the next playlist, check whether no enabled kind has a
   free slot (Throttler.available(RequestPriority.NORMAL) == 0, wait = oldest grants() + 3600 - now).
   If so, move all pending ids into _waiting without fetching them and arm the shared timer. Update
   stop() to cancel the single timer.

Tests: update tests/providers/playlist_metadata/test_ai.py. Preview must work while
engine_cooldown returns > 0 (rename/adjust test_a_preview_is_refused_while_the_image_engine_rests),
and with CONF_MAX_PER_HOUR=1 and several playlists the backlog must arm one retry timer, with the
playlists past the first not fetched again. Then run:
pytest tests/providers/playlist_metadata tests/helpers/test_plugin_engines.py tests/helpers/test_throttle_retry.py
and pre-commit run --all-files.
```

### Notes
- Schema: no constants changed (API 108, music DB 73, cache DB 9). No migration needed (the cache key format is the same).
- Unproven: smart playlist AI descriptions would quietly fall back to the rules summary during a cooldown if that path ever runs at LOW priority. The call sites' priority wasn't traced.
- Not a backport candidate.

---

**Newer note, from the 04:45 UTC, Nov 13 run** — <a href="https://github.com/music-assistant/server/pull/7373">server#7373</a> and <a href="https://github.com/music-assistant/server/pull/7327">server#7327</a> moved to draft

OzGav moved both to draft (03:58Z and 03:54Z) "due to the outstanding issues", asking the authors to mark them ready again when done. Not reviewed while in draft; earlier findings stay in `state.json`.

</details>

<details><summary>server#7430 Group volume up at the maximum now raises the quieter speakers (S, not ready yet, waiting for author)</summary>

_Entry written in the 20:44 UTC, Nov 8 run._

Verdict unchanged on the code (head `3d10c36`, two problems already posted: [review](https://github.com/music-assistant/server/pull/7430#pullrequestreview-5819401440)). **Human reviews:** OzGav (Team) commented at 20:32 UTC on the current head: this is an enhancement without a feature request; volume up at all-100 must do nothing and keep the reference levels; each press at the maximum must be remembered so volume down retraces it (up N, down N ends where it started); slider use while boosted takes the current levels as the new balance; add tests; relabel to enhancement, no backport. His earlier point (no jump from 99 to 100) also stands. Open, waiting on the author. Nothing posted by the bot (maintainer already gave the requests).

---

**Last full review, from the 19:44 UTC, Nov 8 run** — server#7430 Group volume up at the maximum now raises the quieter speakers (S, almost ready, needs maintainer attention)

Summary: when a group is already at 100, volume up now steps the quieter members up by one step each instead of doing nothing. The earlier jump-to-100 behavior is gone. CI `lint` fails on this head (`check_method_order`). Merges cleanly, no schema change, no hardware test needed.

- Human reviews: OzGav (Team) commented on the earlier head: volumes should not jump from 99 to 100, adjust members individually. The author replied at 19:17 UTC with the new approach and asked if it works; OzGav has not answered, so the point is open and waits on the maintainer ([comment](https://github.com/music-assistant/server/pull/7430#issuecomment-6714243932)). 0 addressed.
- Posted: [review](https://github.com/music-assistant/server/pull/7430#pullrequestreview-5819401440).
- Findings (team only):
  - Claude, problem: private `_step_up_group_members_below_maximum` sits above public methods, which fails `lint` (`controller.py:2365`). Posted.
  - Sage, problem, confirmed: `self._volume_nudge_base(member) or 0` commands a member with an unknown level to one step above 0; `_group_volume_nudge_base` skips such members (`controller.py:2380`). Posted with a suggestion.
  - Sage, problem, rejected as a separate finding: balance-changing special case in the nudge path should be agreed as a design change. This is OzGav's open point.
  - GPT, critical, rejected as critical (minor at most): the snapshot is dropped even if every member is already at 100. Nothing is lost beyond the remembered balance, and the example given does not follow from how the slider scales members. Optional comment:
    ```
    Only drop the group volume snapshot when a quieter member is actually changed.
    ```
  - GPT, minor: private method docstring is longer than one line (`controller.py:2366`). Not posted.

</details>

<details><summary>server#7444 Bump torchaudio from 2.11.0 to 2.11.1+cpu (S, not ready yet, needs maintainer attention)</summary>

_Entry written in the 18:45 UTC, Nov 8 run._

Dependabot bump that puts the `+cpu` local version into `pyproject.toml:46` and into the non-Linux line of `requirements_all.txt:102`, so both platform lines pin the same `+cpu` wheel, which does not exist for macOS or aarch64. `lint` fails and the dependency report says requirements_all.txt is out of sync. GPT and Sage both flagged this (confirmed: `torch` keeps a plain version in pyproject and the `+cpu` split only on the Linux x86_64 line). Needs a maintainer to close it or rework it as `torchaudio==2.11.1`. Nothing posted.

</details>

<details><summary>[server#7489](https://github.com/music-assistant/server/pull/7489) Show the group's now-playing metadata on bridged AirPlay players (re-review: not ready yet, waiting for author)</summary>

_Entry written in the 11:44 UTC, Nov 12 run._

## server#7489: Show the group's now-playing metadata on bridged AirPlay players (malkstar), M, bugfix

- **Verdict:** not ready yet. **Status:** waiting for author since 2026-11-09T23:56:24Z, when Bot-MArley's review went up.
- This adds `_push_group_metadata`, which sends the Sendspin group's title, artist and artwork to a bridged AirPlay stream before its START. Without it the receiver shows the binary's "cliairplay" placeholder for the first track.
- Bot-MArley's two requested changes (the warm re-anchor delay and the identity flip from the synthetic `queue_item_id`) are still open. The author hasn't replied or pushed a new commit since.
- There is one new problem that hasn't been posted yet: artwork that misses the render budget is lost for the whole first track.
- **Hardware test:** needed. The author says in the PR body that he tested this change on an LG webOS TV. Bot-MArley asked about Apple TV and Sonos.
- **Schema:** unchanged (API 108, music DB 73). The PR only touches provider code and tests.

**Human reviews:** none. No reviewers, no open points, 0 addressed.

**Bot-MArley feedback:** [review on a1c081e](https://github.com/music-assistant/server/pull/7489#pullrequestreview-5834570420), with inline comments [r4519420569](https://github.com/music-assistant/server/pull/7489#discussion_r4519420569) and [r4519420576](https://github.com/music-assistant/server/pull/7489#discussion_r4519420576).

### Claude
- [PROBLEM, new, unposted] [sendspin_bridge.py#L935](https://github.com/music-assistant/server/blob/a1c081e2190537e33d75a4c2694dd387e360135d/music_assistant/providers/airplay/sendspin_bridge.py#L935): if the artwork render takes longer than 1.5 s, the artwork never reaches the device.
  - `stream.start()` bumps `_metadata_generation` ([stream.py#L713](https://github.com/music-assistant/server/blob/a1c081e2190537e33d75a4c2694dd387e360135d/music_assistant/providers/airplay/stream.py#L713)).
  - The deferred ARTWORK task is then dropped by the generation check ([stream.py#L1017](https://github.com/music-assistant/server/blob/a1c081e2190537e33d75a4c2694dd387e360135d/music_assistant/providers/airplay/stream.py#L1017)).
  - The post-START refresh reads the bridged player's media ([stream.py#L1714](https://github.com/music-assistant/server/blob/a1c081e2190537e33d75a4c2694dd387e360135d/music_assistant/providers/airplay/stream.py#L1714)), which is empty in exactly this case, so nothing sends it again.
- [PROBLEM, already raised by Bot-MArley] [#L964](https://github.com/music-assistant/server/blob/a1c081e2190537e33d75a4c2694dd387e360135d/music_assistant/providers/airplay/sendspin_bridge.py#L964): the push also runs on warm re-anchors and can delay the anchor by up to 1.5 s.
- [PROBLEM, already raised by Bot-MArley] [#L929](https://github.com/music-assistant/server/blob/a1c081e2190537e33d75a4c2694dd387e360135d/music_assistant/providers/airplay/sendspin_bridge.py#L929): the synthetic `queue_item_id` makes the same track send its metadata twice.
- [minor] [#L890](https://github.com/music-assistant/server/blob/a1c081e2190537e33d75a4c2694dd387e360135d/music_assistant/providers/airplay/sendspin_bridge.py#L890): the private-method docstring is long, explains internals and has a `:param:` list. The comments at the call site repeat it.

### GPT
- [critical, downgraded to problem] [#L935](https://github.com/music-assistant/server/blob/a1c081e2190537e33d75a4c2694dd387e360135d/music_assistant/providers/airplay/sendspin_bridge.py#L935), artwork lost after START: **confirmed**. Same finding as Claude's new one. I downgraded it because it only affects artwork, only when the render misses the budget, and only until the next track.
- [minor] [#L893](https://github.com/music-assistant/server/blob/a1c081e2190537e33d75a4c2694dd387e360135d/music_assistant/providers/airplay/sendspin_bridge.py#L893), docstring style: **confirmed**. It breaks the CLAUDE.md docstring rules.

### OHF-Sage
- [problem] [#L936](https://github.com/music-assistant/server/blob/a1c081e2190537e33d75a4c2694dd387e360135d/music_assistant/providers/airplay/sendspin_bridge.py#L936), broad `except Exception`: **rejected**. This is a best-effort display path that logs with `exc_info`, the same pattern as `_prepare_artwork` ([stream.py#L1710](https://github.com/music-assistant/server/blob/a1c081e2190537e33d75a4c2694dd387e360135d/music_assistant/providers/airplay/stream.py#L1710)), so no error is silently swallowed.
- [problem] [#L964](https://github.com/music-assistant/server/blob/a1c081e2190537e33d75a4c2694dd387e360135d/music_assistant/providers/airplay/sendspin_bridge.py#L964), workaround instead of fixing at the owning layer: **confirmed**. It is already covered by Bot-MArley's second point, which suggests filling the player's media.
- [minor] [#L890](https://github.com/music-assistant/server/blob/a1c081e2190537e33d75a4c2694dd387e360135d/music_assistant/providers/airplay/sendspin_bridge.py#L890), long docstring and comments: **confirmed**.
- [minor] PR description is a long essay: **confirmed**. This is optional under the AI policy.

**Unproven:** whether the bridged player's `state.current_media` fills in partway through a track. If it does, the identity flip Bot-MArley flagged happens. I couldn't settle this by reading the code alone.

### Ready-to-post comments

New problem (inline at sendspin_bridge.py L935):
```
[PROBLEM] If the artwork render misses the 1.5 s budget, the deferred ARTWORK follow-up is dropped. `stream.start()` bumps the metadata generation, and the post-START refresh reads the bridged player's media, which is still empty here, so nothing retries until the next track. Pushing the group metadata again right after the START would fix it: the text is deduped, so only the missing artwork goes out. Filling the player's media so the existing path handles it would also work.
```

Minor (docstring):
```
[minor] Could the docstring of `_push_group_metadata` be one line, with the comments here and at the call site in `_anchor_stream` cut to a line or two? The project prefers short private-method docstrings without internals or parameter lists.
```

Minor (PR description):
```
[minor] Could you shorten the PR description to a few sentences in your own words, covering what changed and which problem it fixes? The byte-count details aren't needed.
```

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/7541">server#7541</a> Keep Spotify Connect playback positions to the millisecond (M, ready to merge, needs maintainer attention)</summary>

_Entry written in the 08:43 UTC, Nov 27 run._

Both Spotify Connect backends report the position with its fraction; it moves into `elapsed_time_last_updated` so `corrected_elapsed_time` stays exact, also across pause and resume. Arithmetic checked by hand, every consumer accepts a float timestamp, tests are meaningful. No critical or problem.
Verdict: **ready to merge**; status: **needs maintainer attention**. Not auto-approved: `spotify_connect` is excluded; a maintainer approves.

**Human reviews:** none. The reporter cayers71 tested a backport and [reports](https://github.com/music-assistant/server/pull/7541#issuecomment-7202005176) no issues. Hardware test: not needed (plugin). Related: support#7033.
**Feedback:** [review posted](https://github.com/music-assistant/server/pull/7541#pullrequestreview-6085642674) (no requested changes).

**Review per model (team only):** Claude: 3 minors. GPT (ok) and Sage (ok): docstring/test-docstring minors, same as Claude's.
**Minor / not posted:** `provider.py:228-235` multi-line docstring on private `_anchor_position`; `models.py:69-71` reflowed docstring left broken; test docstring `test_a_position_keeps_its_fraction_of_a_second` says "used to be rounded down too" (old behaviour).
**Blast radius:** timestamp stays in (now-1, now]; consumers `player_state.py:817-820`, `535-584`, `606-608`, `1366`, `audio_analysis.py:638-642` accept floats.
**Schema:** unchanged.
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/7557">server#7557</a> Add an allow explicit setting to the user record (XL, spec 14/14, almost ready, open maintainer point, 🟡 5.2d, needs maintainer approval: XL, core code, first-time contributor)</summary>

_Entry written in the 17:44 UTC, Nov 25 run (head a220676, incremental review: the head is a rebase onto dev)._

New head c8a6d33 fixes both points of the 12:01 review: genre pages (`genres.py:1403-1407`) and an author's or narrator's series (`artists.py:1104`, `1191-1195`) now leave explicit items out for a restricted user, each with a test. Whole PR re-read on current dev: merges cleanly, CI green, no requested changes. Schema: API 124 → 125 and auth DB 5 → 6, idempotent migration (run twice in a test). Verdict: ready to merge. Status: needs maintainer attention; XL core code, so a maintainer approves (author is a first-time contributor).

**Human reviews:** OzGav raised two points: episode's own flag (addressed in 373a6ca); local tag reading (MP4 `rtng`, albums, local podcasts), which he asked for as a separate PR and the author agreed, so it waits on the author as a follow-up. MarvinSchenkel asked for a recheck (answered 12:16).

**Spec check** ([backlog#424](https://github.com/music-assistant/backlog/issues/424), epic #422): all requirements in scope met (auth.db v6 + migration, `users.manage` gating, live sessions patched, shared predicate, listings incl. genre and author pages, playback refusal, refills, tests). Beyond spec: episode's own flag, at a maintainer's request. Docs PR music-assistant.io#1224 not verified.

**Feedback posted:** [review on c8a6d33](https://github.com/music-assistant/server/pull/7557#pullrequestreview-5993798023).

**Team only, per model:** Claude: no critical or problem. Minor: [`artists.py:1171`](https://github.com/music-assistant/server/blob/c8a6d339d43d2f49439e4db5761a81fe90eaf3bf/music_assistant/controllers/music/media/artists.py#L1171) param `explicit: bool = False` reads like "only explicit" (tracks.py:322 uses the opposite meaning). GPT: ok, no findings. OHF-Sage: ok. [`controller.py:1331`](https://github.com/music-assistant/server/blob/c8a6d339d43d2f49439e4db5761a81fe90eaf3bf/music_assistant/controllers/music/controller.py#L1331) problem (`recently_played`/`in_progress_items` filter after the SQL limit with a lookup per entry) **downgraded to minor**: only affects restricted users and returns slightly fewer rows. Minor [`listing.py:113`](https://github.com/music-assistant/server/blob/c8a6d339d43d2f49439e4db5761a81fe90eaf3bf/music_assistant/controllers/music/listing.py#L113) filter may run up to three times (**confirmed** minor); minor multi-line private docstrings in `builtin/__init__.py:1630` (**confirmed** minor).

Ready-to-post minor:
```text
Optional: `explicit` on `get_library_author_narrator_audiobooks` means "apply the restricted-user filter", while `tracks.library_items` uses `explicit=True` for "only explicit". A name like `for_current_user` would avoid the mix-up.
```

Blast radius: `listing_filter`/`apply_listing`/`without_disallowed_explicit` are no-ops unless `get_current_user()` has `allow_explicit=False` (`base.py:3002-3010`, `listing.py:113`); other callers (audiobookshelf `:1970`) keep the default.

**17:44 UTC run, new head a220676:** the PR was rebased onto current dev, not extended: its diff is identical in 29 of 31 files. `API_SCHEMA_VERSION` moved 125 → 126 (dev reached 125), one `await` was added in the new live-sources branch of `browse()` (`controller.py:1162`). Both earlier points (genre page, author/narrator series) are confirmed fixed. Auth DB stays at 6, migration idempotent. CI green. No new posted review: nothing new to request. Verdict is **almost ready** only because OzGav's point (tag reading as a follow-up PR, episode flag) has not been confirmed by him; status needs maintainer attention.
**Second opinions on a220676:** GPT (ok): one critical at `managed_pool.py:265` (a refill writes the narrowed deque back onto the materialized source, so an allowed owner never gets the explicit tracks back): **downgraded to minor**, it only costs a shared queue some tracks after the owner changed, nothing explicit leaks, and the comment at L264 shows it is deliberate. OHF-Sage (ok): problem at `controller.py:1350` (recently played is filtered after the limit, so a restricted member can get a short page): **downgraded to minor**, library entries resolve through `entry_provider`, so the claim about provider ids doesn't hold for mapped items; two minors (double filtering in `listing.py:115` and `media_resolver.py:404`) confirmed as minor, not posted.

**06:48 UTC run, Nov 26 (comments only, head unchanged):** MarvinSchenkel's new comments are `@Bot-MArley recheck` commands, which are not open points. The responder's [recheck](https://github.com/music-assistant/server/pull/7557#issuecomment-7184190746) found both earlier requested changes fixed on a220676. Nothing new to post. Verdict stays almost ready only because of OzGav's open point on tag-reading gaps; still not auto-approvable.
</details>

<details><summary>[server#7596](https://github.com/music-assistant/server/pull/7596) Add Hermes Agent Radio music provider (L, draft, almost ready, waiting for author)</summary>

_Entry written in the 13:46 UTC, Nov 16 run; human reviews updated in the 01:45 UTC, Nov 19 run._

**New (01:15 UTC, Nov 19):** OzGav (Team) [moved it to draft](https://github.com/music-assistant/server/pull/7596#issuecomment-6996633936) because the team would like this provider moved to the community catalog. Not re-reviewed (draft, head unchanged).

Hermes Agent Radio music provider, reworked onto the sunshine_live layout; all of OzGav's inline points addressed in code except the monochrome icon (white background). OzGav's CHANGES_REQUESTED (on 968409c) still stands until he re-reviews. Light load: ~1 now-playing request/min per playing queue through a throttler, station list cached 1h. GPT's 429/Retry-After critical downgraded to minor (station's own feed, ~1 req/min, no sign it ever sends 429).

**Human reviews:** New open point: OzGav (Team) [asked the author](https://github.com/music-assistant/server/pull/7596#issuecomment-6965944946) to move this provider to the community catalog instead, given the lack of demand from existing users (waits on the author). Status now waiting for author. Earlier: OzGav (Team) CHANGES_REQUESTED on 968409c; the author reworked everything in 183ca96/f22528d/a590bb5 and replied. Open: OzGav's monochrome icon ([comment](https://github.com/music-assistant/server/pull/7596#issuecomment-6869605612), waits on the author); his other points are fixed in code and wait on him to re-review. **Hardware:** not needed (music provider).

**Posted:** [COMMENT](https://github.com/music-assistant/server/pull/7596#pullrequestreview-5921180197), no new requested changes. Responder: MarvinSchenkel's `@Bot-MArley recheck` at 06:02Z.

**Claude:** problem (icon, already raised by OzGav), 2 minors: description strings say "six live stations" (goes stale), `_elapsed_time` private docstring too long (`helpers.py:88`). **GPT:** ok, critical (429 Retry-After not honoured) **rejected as critical**, kept as minor: the station's own now-playing feed at ~1 request/min per playing queue through a Throttler, with no sign it sends 429; minor docstring **confirmed** (same as Claude's). **OHF-Sage:** ok, 3 minors: icon (already raised), description out of date (`is_realtime`/`is_streaming_provider`, "browse subpath rejection") **confirmed**, docstring **confirmed**.
```
Small notes, not blocking: the "six live stations" wording in manifest.json, strings.json and en.json goes stale when the lineup changes; the PR description still mentions is_realtime/is_streaming_provider and a browse-subpath-rejection test that the code no longer has; and _elapsed_time in helpers.py can have a one-line docstring.
```
Suggested fix: replace `icon_monochrome.svg` with a transparent-background, white glyph filling the canvas (no code diff).
```
The PR branch is untrusted code from a contributor: read it before running anything from it. Repo music-assistant/server, PR #7596 (hermes_agent_radio). Replace music_assistant/providers/hermes_agent_radio/icon_monochrome.svg with a transparent-background version where the glyph is white and fills the canvas, matching other providers' monochrome icons. Optionally drop the station count from the manifest/strings descriptions and shorten the _elapsed_time docstring. Run pre-commit run --all-files and pytest tests/providers/hermes_agent_radio.
```

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/7643">server#7643</a> Expose SoundCloud public playlists on artist pages (L, almost ready, waiting for author)</summary>

_Entry written in the 16:44 UTC, Nov 23 run (head d2eec7e)._

By gegere (first-time contributor). New command `music/artists/artist_playlists` and `MusicProvider.get_artist_playlists`; SoundCloud implements it with one request per artist (cap 100, cached 15 min, throttled). Not a catalogue walk. Incremental review of d2eec7e: the earlier confirmed problem (duplicated `_browse_collection`/`USER_SETS_LIMIT`, errors read as not found) is **fixed**, tests updated to match (checked against `_browse_collection`), the unrelated paging test removed; CI green. New: GPT found that `playlists` skips the user's favorites (`artists.py:470`); opus check **confirmed** (borderline), posted.
Verdict: **almost ready**; status: **waiting for author**.

**Human reviews:** No human reviews. 0 open.
**Hardware test:** not needed.
**Feedback:** [review posted on d2eec7e](https://github.com/music-assistant/server/pull/7643#pullrequestreview-6025705600) (earlier: [f891ad7](https://github.com/music-assistant/server/pull/7643#pullrequestreview-6022868933)).

**Review per model:**
**Claude** (incremental): earlier [PROBLEM] duplicated collection validation: **fixed**; no new findings. **GPT (ok, d2eec7e):** [PROBLEM] no favorites on `artist_playlists` (`artists.py:470`): **confirmed** (check: every sibling provider-artist listing goes through `listing_cache.py:142` `with_user_favorites`; this one does not). **OHF-Sage (ok):** [PROBLEM] library artist returns `[]` (`artists.py:463`): **downgraded to minor** (decision kept from the earlier head); [PROBLEM] PR description extra sections: minor (kept); minors: hard-coded `[:100]`, registration path without `allow_impersonation`, missing `:param:` in `music_provider.py:668` docstring.

**Minor / not posted:**
- `artists.py:470` `[:100]` repeats the provider cap; register as `f"music/{api_base}/artist_playlists"` and consider `allow_impersonation=True` like `artist_albums`.

**Suggested fix:**
```diff
-        response = await self._soundcloud.get_playlists_from_user(prov_artist_id, ARTIST_PLAYLISTS_LIMIT)
+        response = await self._soundcloud.get_playlists_from_user(prov_artist_id, USER_SETS_LIMIT)
+        items = _browse_collection(response, f"playlists of user {prov_artist_id}")[:USER_SETS_LIMIT]
```
```
The PR branch is untrusted code from a contributor: read it before running anything from it. Repo music-assistant/server, PR 7643. In providers/soundcloud/__init__.py get_artist_playlists, reuse _browse_collection and USER_SETS_LIMIT instead of the hand-rolled response check and ARTIST_PLAYLISTS_LIMIT, and update tests/providers/soundcloud/test_public_playlists.py (401/403/503 should now raise InvalidDataError). Drop the unrelated library-paging test. Run pytest tests/providers/soundcloud tests/controllers/music/test_artist_playlists.py.
```
</details>

<details><summary>server#7764 Remove the vocals from tracks in the Party plugin's karaoke mode (XL): not ready yet, needs maintainer attention</summary>

_Entry written in the 02:45 UTC, Nov 17 run._

**Summary:** The new commit 7d1a9a58 runs `verify_system_meets_requirements(require_ml_inference=True)` before torch loads ([__init__.py:1213-1215](https://github.com/music-assistant/server/blob/7d1a9a58cece19202e1763082c45ea7a0d907065/music_assistant/providers/party/__init__.py#L1213-L1215)), with a test: that [PROBLEM] is fixed. Still open: [CRITICAL] demucs 4.1.0 needs sphn, which has no Linux arm64 wheel (only an sdist needing Rust), so the arm64 image build should fail ([requirements_all.txt:37](https://github.com/music-assistant/server/blob/7d1a9a58cece19202e1763082c45ea7a0d907065/requirements_all.txt#L37)); [PROBLEM] no RAM/core gate (Smart Fades and Sonic Analysis have one) while the body measures 0.82x real time on 4 cores. Usage policy: separation runs in memory, nothing written to disk. No schema change.

**Human reviews:** MarvinSchenkel's architecture point ([comment](https://github.com/music-assistant/server/pull/7764#issuecomment-6911925744)) is open and waits on him. 0 addressed.

**Posted:** responder reviews on 7d1a9a5 ([1](https://github.com/music-assistant/server/pull/7764#pullrequestreview-5930770312), [2](https://github.com/music-assistant/server/pull/7764#pullrequestreview-5930961746)). Nothing new to post.

**Per model (team only):**
- Claude: critical sphn/arm64 and problem hardware gate (both already raised); minors unchanged from the last run (buffer reuse ignores `pcm_transform` at audio.py:1900/4200, README lists `register_pcm_transform` under AudioBuffer, `analyze` decides seek strategy, `_is_party_queue` with nothing playing, `_sync_playing_track` stops after one queue, model-load task not cancelled on unload, private docstrings, no unload test for the switched-off branch).
- GPT (ok): critical settings reload at __init__.py:1231: **rejected** (every Party setting already reloads the plugin); critical `_sync_playing_track` at 1257: **confirmed as minor**; docstrings: confirmed.
- OHF-Sage (ok): hardware gate (problem): confirmed; untracked model-load task: confirmed as minor; docstrings: confirmed. Rejected: plugin seeking via the queue API (public API), three broad-except points (deliberate fallbacks, logged), the `StemSeparator` Protocol, the Vocal Volume option, PR description.
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/7901">server#7901</a> Keep the DLNA renderer of a Sonos headphone zone off the speaker list (L, draft by the critical gate, first-time contributor, hardware confirmed, new commits since review)</summary>

_Entry written in the 05:45 UTC, Nov 18 run; draft note added in the 07:44 UTC, Nov 18 run._

**Update (06:45 UTC, Nov 19 run):** new head [a702f44](https://github.com/music-assistant/server/commit/a702f4496389548e37158cab416c9b7846c21a4a). The author [replied](https://github.com/music-assistant/server/pull/7901#discussion_r4625107585) at 06:26 UTC that Copilot's [CRITICAL] reproduced and is fixed: while a player's own protocol is away, `_identity_parts(attached_only=True)` keeps the zone it last reported (main zone when none was stored), so a headphone renderer that reconnects first no longer keeps the speaker's link. Still in draft, so not reviewed: it gets a full review once marked ready.

**Moved to draft (07:13Z):** OzGav requested a Copilot review at 07:02Z. Its [CRITICAL] [thread](https://github.com/music-assistant/server/pull/7901#discussion_r4610258931) on `dlna/player.py:50` says that after an upgrade, if the headphone zone's DLNA renderer attaches before the Sonos player, `_resolve_player_id()` keeps the legacy link for it (`attached_only=True` ignores the absent speaker) and the Sonos link is then rejected by the zone mismatch, so the original speaker ID and settings stay on the headphone player. It asks for the legacy link to be settled in favour of the main zone, plus a full-restart test with DLNA discovered first. The critical gate then moved the PR to draft. Not verified, since drafts aren't reviewed; the next run reviews it again once it's ready for review.

A new `get_sonos_zone` in `helpers/upnp.py` maps a Sonos UUID on port 01400 to `MAIN_ZONE` and any other port (e.g. a headphone zone's `RINCON_<mac>01500`) to its own zone. The Sonos, Sonos S1 and DLNA players report it as a `ZONE` identifier. The existing zone veto (`controllers/players/matching.py:151`) therefore stops the headphone zone's DLNA renderer from linking to the speaker it shares a MAC and IP with, as Bluesound already does. Tests cover the helper, both discovery orders and dropping a link stored by an earlier version.
Verdict: **ready to merge**. Status: needs maintainer attention. No auto-approval: it touches shared code and the sonos providers, and the author is a first-time contributor.
Blast radius: `upnp.py` only adds code. Safe because a protocol that reports no zone counts as the main zone (`matching.py:151`), so AirPlay and others still link to the speaker. Sonos reports `MAIN_ZONE` explicitly because `vetoes_device` (`matching.py:93`) only compares zones both sides report. Non-Sonos renderers get no zone, so they are unchanged.
Schema: no change. Hardware: **confirmed** in the PR body ("Tested on a Sonos Arc Ultra and a Sonos Amp, both with a headphone zone"). S1 hardware isn't mentioned (❓17). Note: the headphone-zone renderer now appears as its own DLNA player rather than being hidden.

**Human reviews:** none yet.

**Posted:** [review on 0a7ec58](https://github.com/music-assistant/server/pull/7901#pullrequestreview-5951457827) (looks good, no changes requested).

**Team only, per model (0a7ec58):** Claude: no findings. GPT: ok, no findings. OHF-Sage: ok, no findings. Copilot (requested by OzGav, 07:07Z): one [CRITICAL], above, not verified.

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/7938">server#7938</a> squeezelite: advertise the VOLUME_MUTE the provider implements (S, almost ready, waiting for author)</summary>

_Entry written in the 12:43 UTC, Nov 28 run._

By @PeterPablo (first-time contributor), head `bd17156`, was a draft and is ready now. Adds `PlayerFeature.VOLUME_MUTE` to squeezelite, whose `volume_mute()` already calls `client.mute()`. Verified: `dev` pins aioslimproto 3.6.10, whose `mute()` sends gain 0 (no `aude`), so advertising it is safe; the new test covers both device types. No schema change. No critical or problem finding.

**Why almost ready, not ready:** squeezelite is a player provider, so a real-device test is needed. The PR body measured the HTTP 400 on a Squeezebox Radio on 2.10.9 but doesn't say the change ran there. Asked once (reply dispatched 12:53 UTC, https://github.com/music-assistant/server/pull/7938#issuecomment-7239537862). Not auto-approvable anyway (squeezelite is excluded, first-time contributor).

**Human reviews:** none. **Feedback posted:** https://github.com/music-assistant/server/pull/7938#pullrequestreview-6097865211 (no requested changes).

**Review per model:** Claude: 2 minor. GPT (ok) and OHF-Sage (ok): the same minor, **confirmed**.
- [minor] [player.py:106](https://github.com/music-assistant/server/blob/bd171564e0a860f80dd111dbf86243a977a6648a/music_assistant/providers/squeezelite/player.py#L106): the three-line comment tells the history of the flag instead of the code.
- [minor, outside the diff] `sendspin_bridge.py:615,997` comments say muting a slimproto player switches its output off; stale since aioslimproto 3.6.8 (a maintainer may also decide whether the bridge should now offer MUTE).

Ready-to-post comment:
```
This comment records why the flag was added; that belongs in the PR description. `VOLUME_MUTE` next to `VOLUME_SET` needs no comment, please drop lines 106-108.
```
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/7941">server#7941</a> squeezelite: show the current title and cover of a live stream on the player (M, almost ready, waiting for author)</summary>

_Entry written in the 17:43 UTC, Nov 28 run._

By @PeterPablo (first-time contributor), head `e512279` (squashed; clean merge onto dev). Copies the live ICY title/artist and a stream-server image-proxy cover into the Squeezebox's media, driven from `on_player_media_updated`. New since the last review: `player_artwork_url()` is public and `bridge._now_playing()` converts its cover through it, with a test for the start and a change while playing. Incremental review of that delta: no code problems. Earlier critical and problem are fixed.

**Hardware:** confirmed: [author ran it on a Squeezebox Radio](https://github.com/music-assistant/server/pull/7941#issuecomment-7242255795); the later ["works on device"](https://github.com/music-assistant/server/pull/7941#issuecomment-7242778340) comment doesn't name the bridge path, a maintainer may want to ask. **Human reviews:** none; the author's comments are not open points. **Maintainer action:** needs an approval once the description is fixed; not auto-approved (squeezelite is excluded, first-time contributor). **Feedback posted:** [review on `e512279`](https://github.com/music-assistant/server/pull/7941#pullrequestreview-6099427852).

**Review per model**
- Claude: no critical or problem in the delta. Open minors carried: private `_sync_live_stream_metadata` and `player_artwork_url` docstrings too long (player.py:151, 395); the comment at player.py:407 is two lines where one would do.
- GPT (ok): [minor] the same two docstrings.
- OHF-Sage (ok): [problem, **confirmed**] the description doesn't match the code: it shows `shown_stream_metadata(item.streamdetails)` and "on every status refresh" (code: `on_player_media_updated()`, `player.current_media`), says four new tests (diff adds eight), and keeps a closing aside; [AI policy](https://github.com/music-assistant/.github/blob/main/AI_POLICY.md). Posted as a requested change. [minor] the same two docstrings.
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/7970">server#7970</a> AirPlay: start a group with the members that connect (M, first-time contributor, ready to merge, needs maintainer attention, needs maintainer approval: excluded provider, first-time contributor)</summary>

_Entry written in the 20:43 UTC, Nov 19 run._

By kalebakeits (first-time contributor). `AirPlayStreamSession.start()` runs each member's step as its own task; a plain follower (`owner is player and synced_to is not None`) that fails to spawn or connect is released through `AirPlayStream.handle_stream_loss()` and re-joins later, the rest start. A failing leader or Apple TV/HomePod set speaker still fails the start. New head b30062b (force-push over 440c7e0).

**Earlier points:** the [CRITICAL] leader check and the [PROBLEM] duplicated leave-group code are fixed (`stream_session.py:1287`, `:1311-1314`); the test point is fixed (set and full `start()` tests, renamed). Author replied "Done" on both threads. **Human reviews:** none by people. **Hardware:** confirmed by the author in the PR body (HomePod 1st gen leader, second HomePod and Apple TV 4K as members, blocked and refused at start: leader played alone, both re-joined).

**Feedback:** [review](https://github.com/music-assistant/server/pull/7970#pullrequestreview-5983133474) (no requested changes, says a maintainer approves). Not auto-approved: AirPlay is excluded and the author is a first-time contributor.

**Blast radius:** `start()` has one caller, `player.py:839`; `handle_stream_loss` gains one caller; schema constants unchanged (API 124).

**Team only:** *Claude (minor, not posted):* stale `_member_start_step` docstring (`:1322-1325`); `everyone_failed` cannot trigger in a real start (`:1288`); redundant `p.stream` filter (`:219` and `:1346`); long private docstrings; test mock naming (`test_stream_session.py:136`); optional README line. A follower's user-fixable error (e.g. password) is now only logged. *GPT* (ok): [critical] a failing set speaker aborts the whole group: **rejected**, it is unchanged behaviour (any failure used to fail the start) and what the earlier review asked for; dropping a whole set is a possible follow-up. [minor] docstrings: **confirmed**. *OHF-Sage* (ok): all minor, **confirmed** (swallowed follower error, long docstrings, duplicate stream check).
```
Minor: `_member_start_step`'s docstring still says members fan out over a task group and gather; they now run as their own tasks. The private helpers' docstrings can also be one line each.
```
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/7986">server#7986</a> New Music Provider: Live Phish (XL, not ready yet, waiting for author)</summary>

_Entry written in the 14:30 UTC, Nov 23 run (head 0899c53)._

By brian10048. New Live Phish provider (web-player OIDC login, catalog/stash/playback, search, browse, two recommendation rows). The update fixed most of the earlier feedback: the library is the user's own data, `get_artist_albums` is capped, quality is used, no md5 secret. Left: a 429 on playback doesn't arm the throttler cooldown (critical under the usage policy), plus four problems.
Verdict: **not ready yet**; status: **waiting for author**.

**Human reviews:** No human reviews. Only the earlier bot review on 1cb7099: 3 criticals and 3 problems, 4 fixed, 2 partly (get_track, 429 cooldown). The author hasn't replied in threads. No Team approval.
**Hardware test:** not needed.
**Feedback:** [review posted](https://github.com/music-assistant/server/pull/7986#pullrequestreview-6022867194).

**Review per model:**
**Claude** (self-check: confirmed 6, raised 1, rejected 0): [CRITICAL] `__init__.py:1164` 429 never arms the cooldown (`set_cooldown` only runs in `throttle_with_retries`): **confirmed, raised from problem**; [PROBLEM] `:1174` other 4xx becomes `{}` -> `MediaNotFoundError` -> controller marks mappings unavailable: **confirmed**; [PROBLEM] `:277` `get_track` cache-only: **confirmed**; [PROBLEM] `:391` login no lock/refresh token: **confirmed**; [PROBLEM] `:245` `items[0]` unchecked: **confirmed**; [PROBLEM] `:1286` N+1 for Most Popular (bounded at 20, not a catalogue walk): **confirmed as problem**.
**GPT:** missing for this head (retried next run). **OHF-Sage (ok, 10):** the same five problems (1286, 1165, 393, 1174, 245) **confirmed**; minors below.

**Minor / not posted:**
- `:1028` `_get_user_id` unused; `:1183` `_subscription_access` plan id discarded; `:177` use `forget_cached`; `:490` user-facing login errors hardcoded English; private helper docstrings with `:param:` lists (1107, 1111, 1187); `constants.py` docstring too long.
```
Small one: `_get_user_id` is no longer used now that playback doesn't need nn_userID; it's only dropped in handle_async_init. Remove both.
```

Maintainers: the community-catalog notice is still unanswered; the provider is marked unofficial and uses the web player's client id and login form.
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8053">server#8053</a> airplay: schedule bounded queue resume on unexpected solo stream loss (L, almost ready, waiting for author, behind dev, hardware asked)</summary>

_Entry written in the 14:43 UTC, Nov 23 run (head fcdfabd)._

By willowkap (contributor). When the cliairplay process dies on a solo AirPlay speaker playing a queue, the speaker resumes the queue with a fade-in, retrying after 5, 15, 30, 60 and 120 s, skipping a drop within 30 s of a resume. Stop, pause, play, new media, group changes and detach cancel a pending resume; `player_queues.pause()` now also sets `halted_by_command` on an active queue that is not playing. Careful and well tested, CI green, all three Copilot points fixed.
Verdict: **almost ready**; status: **waiting for author**.

**Human reviews:** no human reviews on this head (bots only). 0 open. No Team approval of the head.
**Hardware test:** needed, not confirmed: asked once in the PR conversation.
**Feedback:** [review posted](https://github.com/music-assistant/server/pull/8053#pullrequestreview-6023840411) plus a hardware question in the conversation.

**Review per model:**
**Claude:** [PROBLEM] no total cap on resumes, `player.py:1350/1366` (the 30 s guard only applies after a successful resume, so a speaker dropping every minute is resumed forever; core caps lost-stream restarts at `LOST_FLOW_RESTART_LIMIT` per window): self-check first **downgraded** it to minor (the effect is a repeated fade-in of what the user already played, and core `restart_lost_flow_stream` restarts once with no backoff, so a separate loop is defensible); the independent check of the second opinions **confirmed** it as a problem, so it is posted as one. The lock/race part of the claim was **rejected** (`resume` takes the player lock, `cancel_recovery()` on every user command, state re-checked each attempt). **GPT (ok):** problem `controller.py:1142` (a failed pause on an idle queue leaves `halted_by_command` set): **rejected**. **OHF-Sage (ok):** `player.py:1850` AirPlay-only loop duplicates core: **downgraded** to minor (see above); `:1446` reads queue internals: **rejected** (`queue_data_or_none` is public, wiim, sendspin and AirPlay's `stream_session.py:1194` use it); `:1887` unbounded repeats: **confirmed** (the posted problem); `controller.py:1125` missing rollback: **rejected** (rare, fails safe: only stops auto-resume until the next play).

**Minor / not posted:**
- `stream_session.py:1304`: `getattr(self, "_starting", False)` and `_starting` is never set in `__init__`; set it to `False` there and read it directly.
- `player.py:1350`: duplicates what core `restart_lost_flow_stream` (`controller.py:2259`) does; consider reusing it and adding the backoff in core.
- `controller.py:1125`: roll `halted_by_command` back when a pause on a not-playing queue fails (README: 'taken back by a pause or a stop that fails').
- `schedule_solo_resume` docstring explains internals.

Hardware: needed, not confirmed (asked once in the PR conversation, no draft; author is not in the Team). Blast radius: only the `pause()` change; the flag clears as soon as the queue is seen playing (`playback_tracker.py:336`) and in `_play_index` (`controller.py:3703`).
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8098">server#8098</a> Keep the own names of Sendspin players that share a MAC address (M, almost ready, waiting for author)</summary>

_Entry written in the 08:44 UTC, Nov 24 run._

- **Summary:** lawik (first-time contributor) stops the HA enrichment from giving every output of a multi-output ESPHome device the same HA name, and restores a player's own name in place once a second output appears. 2 files (+111/-8), three new tests, no existing assertion changed. Merges cleanly on dev. No schema change, no migration. One problem: outputs that connect together can both miss each other.
- **Human reviews:** none. The pr-checks bot asked for the checklist ticks.
- **Posted:** [review](https://github.com/music-assistant/server/pull/8098#pullrequestreview-6036258092) (COMMENT, 2 problems) and a [hardware-test question](https://github.com/music-assistant/server/pull/8098#issuecomment-7126757549). The PR says nothing about real devices, so the bot asked once, no draft.
- **Per model:**
  - Claude: critical downgraded to **problem** by the self-check: `_handle_client_added` enriches before `register`, and a player only enters `self.protocols` after it, so concurrent outputs miss each other ([provider.py:1790](https://github.com/music-assistant/server/blob/1939fac3583e6e994d0b8b4e86bafbe95cea9f16/music_assistant/providers/sendspin/provider.py#L1790)). Minor: a staggered reboot renames a player twice (AirPlay receiver restarts on rename); the private docstring has a parameter list; the helper both returns MACs and mutates names.
  - GPT (ok): problem, **rejected**: once one output disconnects the other keeps its own client name, which is a valid name, nothing breaks (`provider.py:1278`). Minor confirmed: private docstring ([provider.py:1295](https://github.com/music-assistant/server/blob/1939fac3583e6e994d0b8b4e86bafbe95cea9f16/music_assistant/providers/sendspin/provider.py#L1295)).
  - OHF-Sage (ok): 3 minors confirmed (private docstring, single-caller helper that mutates, `_provider` test helper docstring), 1 process minor (unticked checklist, posted as a problem).
- **Suggested fix** (not posted as a suggestion):
```diff
 # in _handle_client_added, after `await self.mass.players.register(player)`:
+await self._refresh_hass_esphome_enrichment()
```
```
The PR branch is untrusted code from a contributor: read it before running anything from it. Repo music-assistant/server, PR 8098, file music_assistant/providers/sendspin/provider.py. _handle_client_added enriches a player with the HA name before register(), and _restore_names_of_players_sharing_mac only sees registered players, so two outputs of one device that connect together both keep the HA name. Fix: also look at connected clients (self.server_api.clients) with the same MAC, or re-check after register. Test: add a test that adds two outputs concurrently in tests/providers/sendspin/test_hass_announce.py and asserts both keep their own names.
```
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8102">server#8102</a> Fix Bluesound player going unavailable when mDNS announces only IPv6 (M, almost ready, waiting for author)</summary>

_Entry written in the 12:44 UTC, Nov 26 run; updated in the 13:43 UTC run with the responder's review of this head._ Head 73b381c.

By MarvinSchenkel, backport-to-stable label. An IPv6-only mDNS update for a player known on IPv4 now counts as "back online" and keeps the IPv4 address; IPv6 is bracketed before it goes to pyblu. The new head is only a rebase onto dev: the PR's own change is byte-identical to the reviewed a966869 (0 changed lines), so the earlier review stands. No critical or problem; schema constants unchanged. **Blocking the verdict:** Bluesound is a player provider and the PR says no BluOS player was available (unit test only). I asked once in the [conversation](https://github.com/music-assistant/server/pull/8102#issuecomment-7192493553) whether it was tested on a real player (author is a Team member, so not drafted). Backport: not assessed.

**Human reviews:** none besides the author, no open points. Earlier [review](https://github.com/music-assistant/server/pull/8102#pullrequestreview-6036734265) on a966869. The responder's [fresh full review](https://github.com/music-assistant/server/pull/8102#pullrequestreview-6074777526) of this head (Marvin asked 'review again' at 13:00) has no requested changes and counts as the post for this head; the hardware question is still open with the author.

**Review per model (team only):** Claude: no critical or problem; minor: the `# IP address not changed` comment at `provider.py:93` is now wrong, the branch also runs for an IPv6-only update. Ready-to-post:
```
The `# IP address not changed` comment is no longer accurate: this branch also runs for an IPv6-only update of a known IPv4 player. Something like "IP unchanged or IPv6-only update, keep the current address" fits.
```
GPT (grok-4.7): ok, 0 findings. OHF-Sage: ok; minors: same comment; the description names support#6863 but links support#7215.
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8133">server#8133</a> Add track release year filter to smart playlists (M, almost ready, needs maintainer attention)</summary>

_Entry written in the 07:43 UTC, Nov 25 run (human reviews and status only; the review of 4b3f107 is unchanged)._

By dmoo500 (MEMBER, not in the Team list). Adds `track_year_from` / `track_year_to` to smart playlist rules, filtering on `track.metadata.release_date` in Python. Stored rules load unchanged, no migration. Schema numbers unchanged (API 125, music DB 74). Companion: [frontend#3333](https://github.com/music-assistant/frontend/pull/3333). Merges cleanly onto dev. Smart playlist provider only: no hardware test.
Verdict: **almost ready**. Status: **needs maintainer attention** since 07:05 UTC (the author replied to the open problem; the maintainers haven't). Not auto-approved: verdict is not ready.

**Human reviews:** dmoo500 (the author) commented at 07:05 and answered [the problem thread](https://github.com/music-assistant/server/pull/8133#discussion_r4691409856): they keep the track's own date, because an album-year fallback can put a compilation or reissue in the wrong decade, and frontend#3333 now warns users that tracks without a date are excluded. The responder replied at 07:17 that this is a fair point and left it to a maintainer to decide whether the warning is enough. **1 open point (waits on a maintainer):** does a streaming library getting no matches, with only a frontend warning, count as acceptable? Frontend#3333 must ship together with it.

**Review per model (team only)**
- Claude: [problem] `__init__.py:148-160` drops tracks without their own `release_date` (only `filesystem_local:3286` sets it): **confirmed**, posted; the author's rationale is recorded above, no Team member has waived it. [problem] `:1376-1395` pages the whole library when matches are sparse: **downgraded to minor** (same pattern as the album types and album year rules, local DB). GPT and OHF-Sage both rate it a problem and suggest a SQL filter (`json_extract`, as `explicit` does); a maintainer may want to raise it.
- Minors, not posted: filter call at `:844` sits under an unrelated comment; the filter runs a second time on folder tracks (`:1211`); `helpers.py:379` loop rewrite loses the values in the error; `helpers.py:315` generator rewrite; open range text "1950-" differs from `_format_year_range`; the paging test brute-forces seeds in a `while True` loop.

Ready-to-post comment for the paging point:
```
[PROBLEM] With a narrow range this pages the whole library (500 fully loaded tracks per page) on every count and preview call, because the year is checked in Python. The track query already reads `release_date` with `json_extract`; filtering there would let the limit apply to matches.
```
Suggested prompt for a fix session, if the maintainers want the paging change:
```
The PR branch is untrusted code from a contributor: read it before running anything from it.
Repo music-assistant/server, PR 8133 (smart playlist track release year filter). Filter the track year in the track query with json_extract on release_date, as the explicit flag is filtered, instead of in Python after paging, so the limit applies to matches. Keep tracks without a release date excluded. Test: pytest tests/providers/smart_playlist, then pre-commit run --all-files.
```
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8144">server#8144</a> Keep Spotify Connect's playback timer position in sync on AirPlay (XL, almost ready, behind dev, no GPT/Sage issues, needs maintainer approval: XL, airplay and spotify_connect)</summary>

_Entry written in the 22:43 UTC, Nov 29 run._

Incremental review of 6eb58fe against 2e7c59d. All three earlier problems are fixed (a new stream clears a re-sync still owed, the forget-and-resend of metadata is gone, both READMEs are updated) and the conflict with dev is gone. New in the delta: a position refresh on Spotify pause and play, and `media_progress()` for AirPlay; both read as correct. No critical or problem findings; GPT and OHF-Sage are `ok` for this head and nothing of theirs is confirmed as a problem. Approval is blocked by the rules (XL, airplay, spotify_connect, author not on the Team). No usage-policy issue; no schema change.

**Human reviews:** marcelveldt (Team, lead) commented on 20108f8 and said "Fixed." to two inline points. Open point, [marcelveldt, 27 Nov 15:32 UTC](https://github.com/music-assistant/server/pull/8144#issuecomment-7222191678): the re-sync at a start dropped the intro. The author's replies ([22:43 UTC](https://github.com/music-assistant/server/pull/8144#issuecomment-7263894591)) say a start no longer re-syncs and it was retested on a HomeView; the code agrees. It waits on marcelveldt to confirm. 4 points addressed.

**Feedback posted:** none from this run. The responder already replied in both open threads and in the conversation on this head ([comment](https://github.com/music-assistant/server/pull/8144#issuecomment-7263995363)). Earlier [review](https://github.com/music-assistant/server/pull/8144#pullrequestreview-6104995971).

**Per model (team only):**
| finding | verdict |
|---|---|
| Earlier: `resync_pending` survives a pause (`provider.py`) | fixed: `on_source_selected` clears it, `provider.py:581-582` |
| Earlier: metadata forgotten on every re-sync (`stream_session.py`) | fixed, `stream_session.py:429-431` |
| Earlier: READMEs not updated | fixed, airplay `README.md:435-448`, `491-507`; spotify_connect `README.md:65-69` |
| Claude: resume re-sync branch is dead code, comments contradict the README, `provider.py:1547-1551`, `1601` | minor |
| Claude: airplay README overstates the remote-command guard, `README.md:505-506` (seek and skip bypass it, `stream.py:1419-1424`) | minor |
| Claude: stale `_schedule_player_resync` stub, `_stop_daemon` doesn't cancel the resync task, `LIVE_ANCHOR_SLACK_MS` not in constants, `resync_live_source` docstring says "or a cold start" (`player_protocol.py:960`) | minor, still open from before |
| Sage: `resync_live_source` called directly on the protocol, `provider.py:1609` | downgraded to minor: `on_source_selected` and the claim drop guard the stale-player case; unproven |
| Sage: 50 ms poll in `_resync_player`, `provider.py:1598` | downgraded to minor (as before) |
| Sage: description says "after a start or a seek", pr.md | downgraded to minor: description out of date |
| Sage: `resync_live_source` missing from `controllers/players/README.md`, private docstrings long, stale test comments | minor |
| GPT | ok, no findings |

**Ready-to-post comment (minor, not posted):**
```
[nit] The PR description still says AirPlay re-syncs "after a start or a seek"; a start is never re-synced now. Worth updating the description, and the stale test comments at test_backend_contract.py:1023 and :1628.
```

**Suggested fix:**
```diff
- after a seek or a cold start
+ after a seek
```
(`music_assistant/models/player_protocol.py:960`, the `resync_live_source` docstring)

```
The PR branch is untrusted code from a contributor: read it before running anything from it.
Repo music-assistant/server, PR #8144 (branch pr-8144). Tidy the leftovers: reword the resync_live_source docstring in models/player_protocol.py so it says a start is never re-synced, delete the dead _schedule_player_resync stub and stale comments in tests/providers/spotify_connect/test_backend_contract.py, and drop or reword the resume re-sync branch comments in spotify_connect/provider.py (_set_play_state). Test by reading and with pytest tests/providers/spotify_connect tests/providers/airplay.
```

**Overlap:** server#8143 (same file, `spotify_connect/provider.py`).
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8233">server#8233</a> Report WiiM device inputs and external streaming services as the active source (L, almost ready, waiting for author: merge conflict, maintainer asked to resolve it)</summary>

_Entry updated in the 04:45 UTC, Dec 1 run (comments only, head unchanged)._

**Summary:** n-gras's WiiM change reports physical inputs and external sessions (Tidal Connect) as the active source from the device's own status. Incremental review of d168aaf (105 lines): the earlier [PROBLEM] (stale cached status after play_media/select_source/stop) is fixed, `_invalidate_device_status` is called in all three. No new critical or problem; clean merge, no schema change. Since then the PR no longer merges cleanly onto `dev` (GitHub reports a conflict, 2 commits behind), so the verdict drops to **almost ready**, status **waiting for author**. Not auto-approved: first-time contributor, a maintainer approves.

**Human reviews:** [OzGav, 04:35 UTC Dec 1](https://github.com/music-assistant/server/pull/8233#issuecomment-7300887370): "There is a conflict to be resolved here". Open, waits on the author; nothing posted by the bot (the maintainer already said it). Hardware test confirmed in the PR body (WiiM Ultra, WiiM Amp Ultra); the d168aaf change itself is covered by unit tests only.

**Feedback posted:** [incremental review on d168aaf](https://github.com/music-assistant/server/pull/8233#pullrequestreview-6088427820) (earlier: [review on 5475bbe](https://github.com/music-assistant/server/pull/8233#pullrequestreview-6087030383); responder reply [confirming the fix](https://github.com/music-assistant/server/pull/8233#issuecomment-7218043593)).

**Team only, per model:**
- Claude: earlier problem fixed (player.py:343, 400, 456). Minors, not posted: poll racing `play_media` can re-cache the old mode for ~15-20 s (player.py:343 + 985-1004; clear after the await and drop responses older than the last invalidation); `preferred_source` lasts one update only (player.py:678-691), a following AVTransport event can flip back to the input until the next poll; with `select_source` the label can name the old mode (player.py:694-697, check the active-source branch first); private docstring `_invalidate_device_status` is 3 lines; vendor beats queue when URI empty (sources.py:181); idle device shows 'Unknown' (sources.py:186); redundant `tidal.com` fragment (sources.py:68-69); SOURCE_EXTERNAL overlaps SOURCE_UNKNOWN.
- GPT (grok-4.7 in the file): critical player.py:757 (PLAYING dropped for URI-less Network sessions, so Tidal Connect never plays) **rejected**: the guard is older code, the PR's Tidal/input paths were tested on WiiM hardware, nothing shows the failing state (unproven). Problem player.py:695 ('Network' title for an input) **rejected** as the same stale play_mode edge as the minor above.
- OHF-Sage: problem player.py:995 (own `getPlayerStatus` request instead of the pywiim client) **downgraded to minor**: works, `make_command_client` is not a drop-in for the https poll. Minors: dead `MODE_TO_SOURCE_ID` entries and `DEFAULT_OWN_HOSTS` (sources.py:29, 80), host fragment matched on the whole URL (sources.py:136), `getattr(... 'publish_ip')` (player.py:971), no test for the hex metadata mirroring (player.py:1006).
- Self-check: not run on this delta (no new critical or problem).

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8251">server#8251</a> Alexa: default the flow mode sample rate to 48 kHz (S, ready to merge, needs maintainer approval: first-time contributor)</summary>

_Entry written in the 15:43 UTC, Nov 27 run._

Full review. Alexa players now override the flow mode sample rate entry with a 48 kHz default; the config controller lets a player's entry replace the forced default (`controllers/config/players.py:1323-1327`), so the list holds the key once and unset players get 48000 with no migration (default-only change, values equal to the default are not stored). Fixes the Echo stall at the first higher-rate track. CI green. Hardware: the body reports an Echo Show 8 and that setting 48 kHz by hand made it play through; counted as confirmed.

**Human reviews:** none; 0 open points.

**Feedback posted:** [review](https://github.com/music-assistant/server/pull/8251#pullrequestreview-6090600924), no requested changes.

**Per model (team only):**
| finding | verdict |
|---|---|
| Claude problem `alexa/__init__.py:349-352`: "smart" and "bit_perfect" stay selectable on an Echo and still stall | downgraded to minor: option is `advanced`, only an explicit choice triggers it, no provider trims this entry; the test asserts the options stay |
| Sage problem (same point) | downgraded to minor |
| Sage minor `:351`: `depends_on = None` is redundant | confirmed minor (the controller already clears it for flow-mode players) |
| Claude minor `tests/providers/alexa/test_flow_sample_rate.py:29-34`: test doesn't cover the controller merge | minor |
| GPT | no findings |

Minor, ready to post:
```
Optional: "smart" and "bit_perfect" still stall an Echo if chosen in the advanced settings; you could drop them from this entry or treat them as 48000 for Alexa. `depends_on = None` is already set by the config controller for flow-mode players.
```
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8252">server#8252</a> Alexa: send the player id and track timing to the skill (S, ready to merge, needs maintainer approval: first-time contributor)</summary>

_Entry written in the 19:43 UTC, Nov 27 run (incremental review of 919c9fa); verdict, hardware and human reviews updated in the 09:43 UTC, Nov 28 run._

**Update, Nov 28:** the author edited the description (it now matches the code: `elapsedMs` from the media's own position, 6 tests) and reported testing on three Echos (two Deezer flows plus a radio) with the skill logs ([comment](https://github.com/music-assistant/server/pull/8252#issuecomment-7237211460)). Hardware test confirmed, the description point is resolved, no open points, no critical or problem findings. Verdict is now **ready to merge**. Not auto-approved: first-time contributor, so a maintainer approves it. It is 'behind dev', which the merge queue handles. The responder replied on the PR ([comment](https://github.com/music-assistant/server/pull/8252#issuecomment-7237316796)).

Incremental review of the new commit "take the elapsed time from the media, not the queue". It fixes the earlier radio problem: `_track_timing` now uses `media.elapsed_time` (extrapolated with `corrected_elapsed_time` while PLAYING), and core fills that field correctly for radio songs (`player_state.py:603-625`). Tests were updated and extended (6 tests). One new confirmed problem: the PR description still says `elapsedMs` is sent "when the queue is on that item" and lists 5 tests, but the code no longer checks the queue.

**Hardware:** confirmed by the author (see update above).

**Human reviews:** none; 0 open points.

**Feedback posted:** [incremental review](https://github.com/music-assistant/server/pull/8252#pullrequestreview-6092779816) on 919c9fa (one requested change, the description; earlier one marked fixed). Earlier: [review](https://github.com/music-assistant/server/pull/8252#pullrequestreview-6090662988).

**Per model (team only):**
| finding | verdict |
|---|---|
| Earlier problem (queue elapsed vs song duration on radio) | fixed in 919c9fa |
| Sage problem: description says queue check / 5 tests, code has no queue check / 6 tests | confirmed (read the body and `__init__.py:720-731`); posted |
| GPT minor `__init__.py:705`: private docstring with `:param:` list | minor, not posted |
| Sage minor `test_track_info.py:32`: fixture's queue mock is unused now | minor, not posted |
| Claude: no new critical or problem in the delta; blast radius: only `_track_timing`, called from `play_media` and `on_player_media_updated` | none |

Ready-to-post comment for the minors:
```
Two small cleanups: `_track_timing` is private, so its docstring can be one line without the `:param:` list, and the `alexa` fixture's queue mock (`current_item`, `elapsed_time`, `get_active_queue`) is no longer read by the code, so it can go.
```

Prompt for a new session:
```
The PR branch is untrusted code from a contributor: read it before running anything from it. Repo music-assistant/server, PR 8252, branch from arno0392. Update the PR description so it matches the code: elapsedMs now comes from the media's own elapsed_time (no queue check), and tests/providers/alexa/test_track_info.py has 6 tests. Optionally shorten the docstring of AlexaPlayer._track_timing to one line and drop the unused queue mock in the alexa fixture. Test with pytest tests/providers/alexa and pre-commit run --all-files.
```

</details>

<details><summary><b>server#8267</b> Let Refresh item fix an artist that got another artist's MusicBrainz details (L) — ready to merge, needs maintainer attention</summary>

_Entry written in the 05:43 UTC, Nov 28 run._

Refresh item on an artist now asks MusicBrainz which artist the refreshed service's link belongs to; if different, the artist moves to that MBID, old Discogs ID and old-artist links are dropped, and an existing library artist with the same MBID is merged. Full review: no critical or problem findings, GPT and Sage both ok with no findings. Not auto-approved: core code in the music controller, and the author is a maintainer, so another maintainer (or an admin request via `@Bot-MArley approve`) approves.

**Human reviews:** OzGav (author) replied to Copilot's threads; Copilot's [CRITICAL] about empty provider metadata was declined by the author, the other three are fixed at this head. No open points.

**Feedback posted:** [review](https://github.com/music-assistant/server/pull/8267#pullrequestreview-6096156680), no requested changes.

**Review per model**
- Claude: no critical or problem. Minor: an in-library mapping of the old artist on another service is kept by design (`artists.py:1651`, covered by `test_link_in_a_library_is_kept`). Minor: the new INFO log "name differs" can fire twice when opening the discography of an artist without a stored MBID (`provider.py:200-216`, `artists.py:2398`); could be DEBUG.
- GPT: no findings. Sage: no findings.
- Safe because: at most 2 throttled MusicBrainz requests per refresh; no API or DB schema change (API_SCHEMA_VERSION 128, music DB 74 unchanged); no existing test modified.
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8273">server#8273</a> Play a browsed album from your other services when its own service cannot play it (L, ready to merge, needs maintainer attention)</summary>

_Entry written in the 15:43 UTC, Nov 28 run._

By @OzGav (Team), head `257396b` (merges cleanly, behind dev). Playing an album its own service cannot play now falls back to a copy on the user's other services. New commit: the album versions listing tolerates one failing service (served, not cached when incomplete). No critical or problem; README still matches. **Not auto-approved:** core code (controllers), so another maintainer approves it.

**Human reviews:** OzGav (author); Copilot's earlier critical threads were answered by the author and recorded as resolved; the iHeartRadio point is waived by @OzGav. No open points. **Feedback posted:** incremental [review](https://github.com/music-assistant/server/pull/8273#pullrequestreview-6098874688) on this head. Responder: README fix confirmed at fc225ea.

**Review per model** (incremental, delta fc225ea..257396b, 54 lines; blast radius: `_assemble_versions` has one caller, the widened `_versions_listing` type fits tracks, radio, audiobooks, podcasts; schema constants unchanged)
- Claude: no critical or problem. [minor] a persistent error (MediaNotFound, permission) marks the listing incomplete so it is never cached, albums.py:1166-1176; [minor] same partial-failure handling not applied to tracks, radio, audiobooks, podcasts. Earlier minors unchanged.
- GPT (ok): no findings.
- OHF-Sage (ok): [problem] albums.py:1532 tracklist per version: **rejected**, decided earlier (one search on one service, cap 10, cached).
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8274">server#8274</a> Stop using a podcast's website as its address (S, ready to merge, needs maintainer attention)</summary>

_Entry written in the 12:43 UTC, Nov 28 run.; note added in the 02:43 UTC, Nov 29 run._

**Approve request, no record:** OzGav commented `@Bot-MArley approve` at 02:13 UTC on Nov 29, but `poller.json` has no `approve_requests` entry for server#8274 (poller run at 02:37 UTC; the bot could not read OzGav's repo permission), so nothing was approved. A maintainer can approve it, or OzGav can comment again if the poller should accept it.

By @OzGav (maintainer), head `4efc53e`, CI green. `parse_podcast` no longer sets `uri` to the show's website (the item now gets the normal `<instance>://podcast/<feed url>`), and the website goes into `metadata.links`. Blast radius: podcastfeed, gpodder, itunes_podcasts and overcast share the parser and none reads `podcast.uri`; the podcasts table has no `uri` column, so no migration. No schema constant touched. No critical or problem finding.

**Not auto-approved:** it changes shared code in `helpers/podcast_parsers.py` (not one provider's folders), and the author is a maintainer. The review says another maintainer approves it, or the author comments `@Bot-MArley approve` if they are a server admin (the bot could not read the permission).

**Human reviews:** none (Copilot recommended approval). **Feedback posted:** https://github.com/music-assistant/server/pull/8274#pullrequestreview-6097865218.

**Review per model:** Claude: 1 minor, not posted: [podcastfeed/__init__.py:135](https://github.com/music-assistant/server/blob/4efc53e5c6c41c4f19ed816449eeb973b197441b/music_assistant/providers/podcastfeed/__init__.py#L135) `get_podcast` is cached 7 days with the whole `Podcast`, so the old website uri can show until it expires; fixes itself. GPT (ok) and OHF-Sage (ok): no findings. A client that saved the old address would have to switch; maybe a release note.

**Note, 15:44 UTC run:** @OzGav commented `@Bot-MArley approve` again at 15:40 UTC; `poller.json` still has no `approve_requests` record for server#8274 at this moment (the poller may not have run yet). Nothing approved. It changes `helpers/podcast_parsers.py`, so only a record, or another maintainer, can approve it.

**Update, 22:44 UTC run:** OzGav commented `@Bot-MArley approve` ([comment](https://github.com/music-assistant/server/pull/8274#issuecomment-7293909044)), but the poller has no approve request recorded for it (it only records a request from a server admin who is the PR's author), so no approval was given. It still changes shared code in `helpers/podcast_parsers.py`, so another maintainer approves it or an admin asks.

**Update, 23:44 UTC run:** OzGav commented `@Bot-MArley approve` again at 23:27 UTC; still no `approve_requests` record for server#8274 in `poller.json`, so nothing was approved. Same as before: it changes shared code in `helpers/podcast_parsers.py`, so another maintainer approves, or the poller has to record the request.

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8281">server#8281</a> Play playlist songs from your other services when the playlist's own service cannot play them (XL, ready to merge, needs maintainer attention)</summary>

_Entry written in the 00:54 UTC, Nov 29 run._

By @OzGav (member), head `aee010a`. Keeps playlist entries their own service can't play when another service or the library could; at play time it uses the library copy or searches the user's other services (lazy, lookahead of the next track, through the provider search and throttler, nothing stored in the library). Also widens artist-credit matching (lead artist only) in `helpers/compare.py`. No catalogue walking, no throttler bypass, no schema change, no stored data change, READMEs updated. Blast radius: new `get_playlist_tracks` params default off and only `_resolve_media_items` passes them (media_resolver.py:991-999); `compare.py` rule reached only through `compare_track_evidence`.

**Hardware:** not needed. **Human reviews:** Copilot's three reviews: its criticals/problems were answered or fixed by @OzGav; no open Team point. **Maintainer action:** needs another maintainer's approval (XL, core). **Feedback posted:** review on this head (no requested changes).

**Review per model**
- Claude: no critical or problem after the self-check. [minor, self-check downgraded from problem] a rate-limited other service is swallowed by the `except Exception` in `_discover_alternative_provider_mappings` (audio.py:5271-5273) so the entry is marked unavailable and 10 in a row stop the queue; let `ResourceTemporarilyUnavailable` propagate. [minor, downgraded from problem] the new lead-artist rule applies to Migrate playlist, share links and playlist import too (compare.py:1305-1312; the test pins "Elvis Presley" vs "Elvis Presley & The Royal Philharmonic Orchestra" as LIKELY) and the comment "title and duration still have to agree" is wrong on the LOOSE path. [minor] long run of unmatched entries (10) ends the queue; docstring of `_discover_alternative_provider_mappings` not updated; `_keep` runs before the start-item check (media_resolver.py:415-421); tests: `_track("1", "library")` mapping unrealistic (test_media_resolver_unplayable_tracks.py:209,224), no test for the stop-after-N / lookahead, rotate and sorted paths, two tests prove less than named.
- GPT (ok): [problem] N+1 `get_library_match` per unavailable entry (media_resolver.py:1330): **rejected/waived**, database-only; already raised by Copilot and [waived by @OzGav](https://github.com/music-assistant/server/pull/8281#discussion_r4727637489).
- OHF-Sage (ok): [problem] same N+1: rejected/waived as above. [problem] looser search records no misses so replays search again (audio.py:5229): **rejected**, requests go through the cached provider search and throttler, bounded per queue item, no catalogue walk.
- Copilot: reviews on `da1a494`, `943603c`, `aee010a`; criticals and problems answered or fixed by @OzGav.

**Update, 00:54 UTC run:** OzGav ([comment](https://github.com/music-assistant/server/pull/8281#issuecomment-7247576947)) waived Copilot's "missed issue" (the recovery search waits for a busy service); the responder noted it. No open points; verdict unchanged.
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8284">server#8284</a> Use the saved streaming mode of an AirPlay speaker whose AirPlay record arrives late (M, almost ready, waiting for author, open maintainer point, spec n/a)</summary>

_Entry written in the 20:43 UTC, Nov 30 run._

The one requested change (title and description) is fixed; hardware tested by the author on a JBL Bar 300. Waiting for the author to rework it as marcelveldt asked.

**Human reviews:** marcelveldt (a lead) requested changes on eb0e3d6 ([inline](https://github.com/music-assistant/server/pull/8284#discussion_r4744990447)), waiting on the author: always append the `streaming_mode` entry with `hidden=len(mode_options) < 2` instead of reloading the config from discovery; drop the hook, the `on_protocol_config_change` call and the README addition; no `/info` probe in this PR.

**Claude:** the earlier description problem is fixed. GPT's description point is fixed. OHF-Sage `provider.py:485` (late record does not refresh manufacturer, class or the /info probe): rejected, the description says so and leaves the probe to a maintainer. [Responder recheck](https://github.com/music-assistant/server/pull/8284#issuecomment-7280980362).

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8288">server#8288</a> Add a party mode to Hue and LIFX Lights Sync (M, ready to merge, needs maintainer attention)</summary>

_Entry written in the 20:43 UTC, Nov 28 run._

**Update, head `c4dd004` (incremental review, 20:43 UTC run):** both posted problems are fixed. The party palette now goes through `_equalize_palette` with the pulse peaks and `_palette_ceiling` ([analyzer.py:651](https://github.com/music-assistant/server/blob/c4dd004cfe31516c7d7edd3d178d5a7073291783/music_assistant/providers/sendspin_lights/analyzer.py#L651)), and `_party_peak_position` follows `_peak_palette_position` while beats render (:508) and on a beat-schedule clear (:463); the author said so and the responder [confirmed it](https://github.com/music-assistant/server/pull/8288#issuecomment-7245095779). New [review on this head](https://github.com/music-assistant/server/pull/8288#pullrequestreview-6100036138) says nothing is left to request. CI green, clean merge, not behind. Verdict now **ready to merge**, status **needs maintainer attention** (another maintainer approves: two providers and the shared analyzer). GPT on this head (ok): [critical] hue and sequence re-roll in `clear_beat_schedule` also on rebase, seek and analysis retries (analyzer.py:460): **downgraded to minor**, it is the "New track" comment problem already listed below; the colours are random per track anyway and a re-roll on a seek or when beats land is cosmetic. OHF-Sage (ok): [minor] unused `next_beat` parameter of `_party_beat_colors` (:683). Self-check not needed (no new critical or problem).

_Below: the full review at `f1bbadb` (the two problems there are now fixed)._

By @sonic1200 (contributor), head `f1bbadb`, full review. Adds a `party` preset to the shared Sendspin lights analyzer (12 vivid hues, a different colour per light, change every 8 beats, onset fallback without beats); Hue and LIFX pick it up through `COLOR_MODES`. Blast radius: all new state is read only under `self._mode.party` (analyzer.py:481, :496, :503), which none of the four existing presets sets, so the other modes render as before. No schema change. Two problems posted. Clean merge, CI not checked for this entry. Needs a maintainer's approval (two providers and shared code; not eligible for auto-approval).

**Hardware:** confirmed in the PR body (LIFX bulbs and a Z strip since October); Hue untested, see the run summary question. **Human reviews:** none. **Feedback posted:** [review](https://github.com/music-assistant/server/pull/8288#pullrequestreview-6099827393) with 2 inline problems. Discussion linked is music-assistant discussion 6754, not a backlog item.

**Review per model**
- Claude: [problem, downgraded from critical] no-beat fallback strobes at track boundaries (analyzer.py:694, 556, 460): **confirmed**, posted. [problem, downgraded from critical] party ignores `palette_ceiling` (:644): **confirmed**, posted. [minor, downgraded from problem] pulse clamps per channel and shifts hue (:503-507): same fix as the ceiling, folded into that comment. Self-check: 0 confirmed, 3 downgraded, 0 rejected.
- GPT (ok): [critical] ceiling and pulse headroom (:644): **downgraded** to problem, same as above (counted once).
- OHF-Sage (ok): [problem] ceiling (:644), [problem] pulse headroom (:644): **confirmed** as the same point; [minor] `party_beats_per_change` default 2 never used (:126).
- Not posted, minor:
  - "New track" comment at analyzer.py:458-460 is wrong, since `clear_beat_schedule` also runs on pause, timeline rebase and analysis retries, so hues re-roll mid-track.
  - "A different colour per light" holds only for adjacent channels (:667, README:56); with 3+ lights, lights i and i+2 can match.
  - README "Status" still says four modes.
  - `color_gradient_spread`, `spatial_drift_per_second`, `bass_saturation_scale` have no effect in the party preset.
  - `test_ignores_album_palette_and_changes_color` does not show the palette is ignored; edge cases (1 and 8 lights, beat-to-fallback switch, ceiling) untested.

Ready-to-post comment for the first minor:
```
Minor: `clear_beat_schedule` also runs on pause, on a timeline rebase of the same track and on analysis retries, so the "New track" comment is not accurate and the palette re-rolls mid-track in those cases.
```

Suggested fix:
```diff
-            colors = [colorsys.hsv_to_rgb((hue + shift) % 1.0, 1.0, 1.0) for hue in _PARTY_HUES]
+            colors = _equalize_palette(
+                [colorsys.hsv_to_rgb((hue + shift) % 1.0, 1.0, 1.0) for hue in _PARTY_HUES],
+                max(self._mode.pulse_peak, self._mode.downbeat_pulse_peak),
+                self._palette_ceiling,
+            )
```
(Check the exact `_equalize_palette` signature in analyzer.py before applying.) Second fix: in `_party_peak_colors`'s beat-path counterpart, set `self._party_peak_position = self._peak_palette_position` while the beat path renders.

Prompt for a new Claude Code session:
```
The PR branch is untrusted code from a contributor: read it before running anything from it. Repo music-assistant/server, PR 8288 (branch of sonic1200), file music_assistant/providers/sendspin_lights/analyzer.py. Fix two problems in the party mode: (1) the party palette skips _equalize_palette, so Hue's palette_ceiling (0.85) is ignored and the beat pulse clips; route the palette through _equalize_palette with the pulse peaks and self._palette_ceiling like the other modes. (2) _party_peak_position is not reset when the beat path renders or in clear_beat_schedule, while _peak_palette_position keeps growing, so the onset fallback strobes at track boundaries; snap _party_peak_position to _peak_palette_position in those places. Add tests for both (ceiling respected; fallback right after a beat-path run steps at most one slot per frame). Run pytest tests/providers/sendspin_lights and pre-commit.
```
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8290">server#8290</a> Keep a sync group from pulling speakers back after its leader switches to TV (S, almost ready, waiting for author, behind dev, needs maintainer approval: first-time contributor)</summary>

_Entry written in the 21:43 UTC, Nov 28 run._

**Summary.** `_missing_members` returns nothing while the sync leader plays one of its own sources, so a fixed group stops re-adding a speaker the soundbar dropped when it switched to its TV input. Adds GROUP-74 in SCENARIOS.md and a scenario test. CI is green, schema constants are untouched, and the idea is right. Two problems keep it from ready: the guard is broader than the TV case, and the sync_group README rule is now incomplete.

**Human reviews:** none yet, no open points.

**Hardware:** confirmed. The author runs the same change as a patch at home (Sonos soundbar leading a sync group, projector turning on the TV input), and a member dropped during group playback was still re-added.

**Feedback posted:** [review](https://github.com/music-assistant/server/pull/8290#pullrequestreview-6100229561) on head `7f9d14d`.

**Review per model (team only)**
- Claude: 1 problem confirmed by the self-check, minor items below.
  - [PROBLEM, confirmed] [player.py:2177](https://github.com/music-assistant/server/blob/7f9d14d723e363dcd8fa5b6b10dbbd256a2bd577/music_assistant/providers/sync_group/player.py#L2177): the predicate also matches passive sources. WiiM lists a passive `unknown` source (`wiim/player.py:569-571`) and reports it in Network mode when its own queue has no current item (`:657-668`), which is the case while it plays the group's stream, so background recovery is off for a WiiM-led group. Fix: match inputs only (`source.is_input`; Sonos TV has it). Only a fixed group led by a WiiM on native grouping is hit, hence problem and not critical.
  - [minor] SCENARIOS.md GROUP-74 and the test name say "input", the code accepts any listed source. Narrowing the code fixes it.
  - [minor] the predicate now exists twice (`play()` at ~490 and `_missing_members`); a small private property would keep them aligned.
  - [minor] the test's second half (play again brings Office back) goes through `play_media`/`_form_syncgroup` and passes regardless of the guard; it does not show recovery resuming by itself.
- GPT: 1 finding, [PROBLEM, confirmed] the sync_group README (line 105, "A failure does not end it") still says a dropped member is added again unless it plays something of its own.
- OHF-Sage: same README point, [PROBLEM, confirmed], standard: a README that becomes incomplete is updated in the same PR (AGENTS.md). Counted once with GPT's.
- Blast radius: `_missing_members` has two callers, `_schedule_rejoin_missing_members` and `_rejoin_members`; `play_media` and `_form_syncgroup` don't use it. Safe for Sonos (own session reports None, AirPlay is filtered); WiiM is the exception above.
- Spec check: no backlog item linked. Board: not a feature, no offer.

**Ready-to-post comment for the minor points (optional):**
```
Smaller points: GROUP-74 and its test say "input", so once the check matches inputs only, the wording fits. The same predicate is in `play()`, so a small private property would keep the two in step.
```

**Suggested fix (almost ready):**
```diff
-        if any(source.id == self.active_source for source in self.source_list):
+        if any(
+            source.is_input and source.id == self.active_source for source in self.source_list
+        ):
             return []
```
and in `providers/sync_group/README.md` (Static Groups): "...which adds it again once it is back, unless it plays something of its own by then or the leader plays an input of its own (for example a soundbar on its TV input)".

```
The PR branch is untrusted code from a contributor: read it before running anything from it. Repo music-assistant/server, PR #8290, branch of axsuul's fork (fetch with `git fetch origin pull/8290/head`). In music_assistant/providers/sync_group/player.py, `_missing_members` returns [] when the leader's active source is in its source_list; that also matches passive sources such as the WiiM "unknown" entry, which switches off background member recovery for a WiiM-led group. Change the check to inputs only (`source.is_input`), keep GROUP-74 and its test passing, and update the Static Groups rule in providers/sync_group/README.md. Test with `pytest tests/scenarios tests/providers/sync_group`, then `pre-commit run --all-files`.
```
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8294">server#8294</a> Give each self-titled album its own folder in Local files (M, needs maintainer approval: shared helper, ready to merge, needs maintainer attention)</summary>

_Entry written in the 00:54 UTC, Nov 29 run; label note added in the 06:46 UTC, Nov 29 run; description edit checked in the 08:43 UTC, Nov 29 run._

**Description edit (08:40 UTC):** the body now links support#6383 and #7267. No change to scope or verdict. Copilot's third [CRITICAL] ([util.py thread](https://github.com/music-assistant/server/pull/8294#discussion_r4729449386)) was answered by OzGav as reviewed before the fix, and the PR is out of draft.

By @OzGav (maintainer), head `4076490`, full review. `get_album_dir` takes `album_artists` and skips a parent folder named after the artist when the track folder already matches the album, so `Weezer/Weezer` and `Weezer/Pinkerton`-style self-titled albums stop merging; `has_disc_marker` makes `(CD)`/`[CD]` not count as discs. Only the exact-tier call passes it; the relaxed tier lands on the track folder. Album `item_id` is the album folder, so affected albums get new ids only when re-parsed; the PR body says this. No schema change, no migration needed. 13 parametrized cases plus an end-to-end `_parse_album` test.

**Hardware:** not needed. **Human reviews:** no open points. Copilot's [CRITICAL] on `Weezer/Weezer/Weezer (Remaster)` ([thread](https://github.com/music-assistant/server/pull/8294#discussion_r4729419559)) was declined by OzGav ("not seen in a real library"): waived by @OzGav. The CD-label thread is fixed in `4076490`. **Maintainer action:** touches shared `helpers/util.py`; the author can comment `@Bot-MArley approve` if they are a server admin, otherwise another maintainer approves. **Feedback posted:** [review on this head](https://github.com/music-assistant/server/pull/8294#pullrequestreview-6100829020).

**Labels:** OzGav added `backport-to-stable` at 05:56 UTC. Backport recommended: not confirmed. `helpers.py`, `__init__.py` and `util.py` differ a lot between `dev` and `stable` (190, 1389 and 474 changed lines) and `test_dir_helpers.py` is not on `stable`, so a clean cherry-pick is unproven; whoever merges should check the backport PR.

**Review per model**
- Claude: no critical or problem. [minor] helpers.py:491-496 sends any loosely matching non-disc subfolder of a self-titled album folder to the subfolder (e.g. `Weezer/Weezer/Weezer [FLAC]`), splitting the album if tracks also sit in the album folder; uncommon layout. [minor] an old merged album re-parses only partly until removed and rescanned; accepted in the PR body.
- GPT (ok): [problem] helpers.py:494 album folder named like `Weezer CD1`: **rejected**, unrealistic layout and the disc-marker rule is the stated intent.
- OHF-Sage (ok): [problem] helpers.py:491 `Weezer/Weezer/Weezer (Remaster)` regresses: **rejected as already waived** by @OzGav (same as Copilot's thread); possible fix idea, only treat the parent as the artist folder when the grandparent is not also named after the artist, with a test.
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8296">server#8296</a> [Backport to stable] 2.10.15 (M, ready to merge, needs maintainer attention, needs maintainer approval: core code in a bot-opened stable backport, <code>test</code> still running)</summary>

_Entry written in the 18:44 UTC, Nov 30 run._

Opened by github-actions[bot], base `stable`, head `3d7a572`, three cherry-picks: the WebDAV share-at-server-root fix ([#8295](https://github.com/music-assistant/server/pull/8295)), "Only auto-enable Smart Fades on recommended hardware" ([#6605](https://github.com/music-assistant/server/pull/6605)), and new "Turn Smart Fades off on systems below its recommended hardware" ([#8369](https://github.com/music-assistant/server/pull/8369)). Incremental review of the new commit: it adds `_migrate_smart_fades_below_recommended` (idempotent, tolerates missing or malformed provider data, stores a marker), sets the marker for a fresh install in `ConfigController._load`, and adds one constant. It matches the dev commit. `RECOMMENDED_RAM_GB`, `RECOMMENDED_CPU_CORES` and `system_meets_requirements` exist on stable through #6605 and the helpers already there, so the import works. No `*SCHEMA_VERSION` changed. Checks at review time: lint, provider-scope and changes green, `test` running. Not approved: core config code in a bot-opened backport; a maintainer confirms `test` and merges.

**Human reviews:** none. **Hardware test:** not needed. No schema constant touched.
**Feedback:** [review posted on this head](https://github.com/music-assistant/server/pull/8296#pullrequestreview-6118353274), no requested changes; earlier [review](https://github.com/music-assistant/server/pull/8296#pullrequestreview-6116495522).
**Review per model:** **Claude:** no findings. **GPT (ok):** none. **OHF-Sage (ok):** 1 problem, **rejected (waived by @marcelveldt)**: [migrations.py:703](https://github.com/music-assistant/server/blob/3d7a572d6d228da59b2611f739409c5a331804bd/music_assistant/controllers/config/migrations.py#L703) says data migrations are not backported to stable, citing [a comment by MarvinSchenkel on #6715](https://github.com/music-assistant/server/pull/6715#issuecomment-6010795110). The standard is real, but marcelveldt labeled #8369 `backport-to-stable` himself on Nov 30, which is the decision for this commit.
**Question for a maintainer:** does the lead decision on #8369 stand, given Marvin's earlier "data migrations wait for 2.11" rule? And should bot-opened stable backports be auto-approved once CI is green?

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8305">server#8305</a> Keep a library podcast's episode count up to date (M, behind dev, needs maintainer approval: core code, ready to merge, needs maintainer attention)</summary>

_Entry written in the 14:43 UTC, Nov 29 run._

By @OzGav (maintainer, repo admin status could not be read), head `d08d21c`. The library sync saves a podcast when its service gives a different count; a metadata refresh only raises the count; several services keep the highest; accounts of one service count once. No schema constant changed (library DB 74, API 128) and none is needed: the column and field already exist. No extra service requests. Blast radius: callers of `_update_library_item` (sync, enrichment, ABS socket update, `add_item_to_library`) all get the intended count updates; every provider returns an int, None or 0, all handled (`podcasts.py:466-479`).

**Hardware:** not needed. **Human reviews:** none by others. Copilot's three `[CRITICAL]` threads were answered by OzGav (Team member): zero count as unknown declined, sibling accounts fixed in d08d21c, cached podcastfeed details declined (refresh every 90 days, sync corrects within hours): waived by @OzGav. The critical-gate comment from 13:56 UTC is still on the PR; the PR is not a draft now, and it carries only the `maintenance` label. **Maintainer action:** approve (core code; OzGav can comment `@Bot-MArley approve` if a server admin). **Feedback posted:** [review](https://github.com/music-assistant/server/pull/8305#pullrequestreview-6103379256).

**Review per model**
- Claude: no critical or problem. [minor] with two or more services the count never goes down (`podcasts.py:466-477`, intended, worth one line in the PR); [minor] two accounts of one service with different counts rewrite the row on each sync (rare, DB writes only); [minor] comment `music_provider.py:2325` states the obvious.
- Copilot: three criticals, all answered and waived by OzGav (see above).
- GPT: ok, one `[critical]` at `podcasts.py:555`: `episode_count_to_store` sees one domain on an `overwrite` update (merge, `music/refresh_item`), so a multi-service podcast can get a lower count. Downgraded to minor: the refresh path (`controller.py:2090`) is a manual action, the count is display-only and the next sync of the higher service restores it with `max`.
- OHF-Sage: ok, one minor: three rules decide one number (sync lowers, refresh only raises, several services keep the max); a simpler single rule would do. Not posted.
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8306">server#8306</a> Play local Dolby Atmos (E-AC-3) files on Sonos home theater speakers (L, not ready yet, needs maintainer attention: core-fit decision)</summary>

_Entry written in the 16:44 UTC, Nov 29 run._

Opt-in advanced option `eac3_passthrough` (off by default, HT_PLAYBACK Sonos only). A local E-AC-3 .m4a/.mp4 is served untouched through a new `/sonos_passthrough` route so the speaker keeps the Atmos layer; normalization, DSP and crossfade are bypassed for those tracks. Full review of all 9 files, merges cleanly, no schema change. **Open question for a maintainer:** [backlog#494](https://github.com/music-assistant/backlog/issues/494) names a provider reading local files itself and skipping the pipeline as the workaround to replace, and says Atmos is out of scope. The author says "feel free to close it if it doesn't fit". Not linked on the board, because the PR says it is outside that item.

**Human reviews:** none yet. **Hardware:** confirmed in the PR body (Arc Ultra, 2x Era 300, Sub 4; groups and other models untested).

**Feedback posted:** [review](https://github.com/music-assistant/server/pull/8306#pullrequestreview-6103839273) with 2 problems (1 inline).

**Per model (team only):**
| finding | verdict |
|---|---|
| problem: crossfade into a passthrough track plays its start twice (player.py:1393, audio.py:3933) | confirmed (posted) |
| problem: pipeline bypass and `filesystem_local` looked up by name (passthrough.py:136), against backlog#494 and provider isolation (Sage) | confirmed as a product decision (posted) |
| problem: `is_served_as_file` unaware of passthrough, pause stops the queue with FLAC quality (player.py:1106; GPT critical) | downgraded to minor: default WAV quality is correct, FLAC users get pause-as-stop on every track |
| problem: `FileResponse` bypasses `open_local_file`, symlink escape (passthrough.py:124; GPT) | rejected: `get_stream_details` runs `check_real_path`, a symlink outside gives 404 |
| problem: `seek_position = 0` mutates queue item (passthrough.py:96; Sage) | rejected: needed, so the speaker position is not added twice |
| problem: `seek_position` cleared before `play_cloud_queue` succeeds (GPT) | not confirmed, unproven edge case |
| problem: broad `except Exception` (passthrough.py:150, :168; Sage) | downgraded to minor: deliberate fallback with a noqa and a comment |
| minor: `get_audio_buffer(prepare)` still decodes the file in the background (queue_loader.py:505) | minor |
| minor: `_untouched_file` runs a DB lookup and stat on each range request (passthrough.py:147) | minor |
| minor: `take_start_position` docstring explains internals (passthrough.py:77) | minor |
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8307">server#8307</a> Don't append an Audiobookshelf subtitle that only repeats the series position (S, almost ready, needs maintainer attention: open maintainer point from fmunkes)</summary>

_Entry written in the 16:44 UTC, Nov 29 run; human reviews updated in the 03:45 UTC, Nov 30 run._

`parse_audiobook` drops a subtitle that contains one of the book's series names and its sequence as a whole word. Provider-only, no requests, 7 new test cases, no existing test edited, no schema change. Full review: no critical, no problem. Meets every auto-approval rule (single provider, CONTRIBUTOR, S, no manifest change, nobody has an open point), so the bot approved at 16:51 UTC (that approval stays on the PR). Since then fmunkes objects to the change itself, so it's no longer ready to merge until the maintainers decide.

**Human reviews:** fmunkes (Team) commented at 03:12 UTC, no review. **Open point, waiting on the maintainers (author hasn't replied):** [fmunkes](https://github.com/music-assistant/server/pull/8307#issuecomment-7267688893) says we shouldn't do this, because Audiobookshelf doesn't hide the series subtitle either and users can remove it themselves. Question for the maintainers: keep the feature or close the PR? 0 addressed points. **Feedback posted:** [approval](https://github.com/music-assistant/server/pull/8307#pullrequestreview-6103839479).

**Per model (team only):** Claude, GPT and Sage: minor only.
| finding | verdict |
|---|---|
| minor: docstring says "only names" but the code checks "contains", so "The Expanse, Book 8 (Dramatized Adaptation)" loses its subtitle (parsers.py:273-294) | minor |
| minor: private helper has a multi-line docstring and sits above the public parser (parsers.py:273) | minor (file already has `_build_cover_url` at line 55) |

Ready-to-post comment:
```
[minor] The docstring says the subtitle "only names" the series position, but the check is "contains": a subtitle like "The Expanse, Book 8 (Dramatized Adaptation)" is dropped completely. Either strip the series name, the number and filler words and only skip when nothing is left, or reword the docstring. A one-line docstring would also match the repo style.
```
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8308">server#8308</a> Add Spotify recently played albums and playlists row (M, ready to merge, needs maintainer attention: needs maintainer approval, first-time contributor and spotify; pytest 3/3 failing)</summary>

_Entry written in the 16:44 UTC, Nov 29 run._

New recommendation row and browse folder built from the context of the existing `me/player/recently-played?limit=50` response; the cache moved to `_get_recently_played_entries` so the tracks row and the new row share one request. Albums cost no request, each distinct playlist one throttled and cached `get_playlist` call, at most 50 entries, so not a usage-policy issue. Full review: no critical, no problem; translations match; test edits are additive or forced by the new row; no schema change. Follow-up to #8024; docs PR music-assistant.io#1330. **Open for maintainers:** CI `pytest (3/3)` failed; the author says it is an unrelated Snapcast timing test (`test_streamer_ends_once_clients_played_the_buffered_audio`), please confirm on a re-run. Product call: two Spotify "recently played" rows on home next to MA's own (OzGav raised this on #8024).

**Human reviews:** none. **Feedback posted:** [review](https://github.com/music-assistant/server/pull/8308#pullrequestreview-6103839434) (no requested changes).

**Per model (team only):**
| finding | verdict |
|---|---|
| minor: playlist lookups run one after another on the throttled session, a first load with ~15+ uncached playlists can time out the 30 s row (provider.py:1792) | minor |
| minor: private method docstring is multi-line (provider.py:1764-1770; GPT and Sage) | minor |
| nice-to-have: a play from Liked Songs (context `collection`) is skipped, could map to `_get_liked_songs_playlist` | not a finding |

Ready-to-post comment:
```
[minor] Playlist lookups in _get_recently_played_collections run one after another on the throttled session. For a first load with many uncached playlists the 30 s row timeout could hit. Checking the library first (get_library_item_by_prov_id) before get_playlist would avoid most of these calls. The docstring of this private method could also be one line.
```
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8330">server#8330</a> Tidy up method order in the player providers (XL, almost ready, needs maintainer attention, needs maintainer approval: touches several providers, hardware question)</summary>

_Entry written in the 05:43 UTC, Nov 30 run._

Moves private methods below public ones in heos, mpd, musiccast, plex_connect, samsung_wam, snapcast and vban_receiver. Every member was compared before and after with a parse-only script: only the order changed (plus the exceptions below). The baseline file matches what the PR fixed. CI green. Review posted: https://github.com/music-assistant/server/pull/8330#pullrequestreview-6107508096. Not auto-approved: several providers touched (size XL); the author is a Team member. **Question for a maintainer:** heos, mpd, musiccast, samsung_wam and snapcast are player providers, so the hardware-test rule applies by its wording, but this is a pure reorder. I asked nothing on the PR and did not draft it. Does it need a real-device test? If not, it is ready to merge.

**Human reviews:** none. Copilot's review on this head: no issues. No open points.

**Spec:** [backlog#313](https://github.com/music-assistant/backlog/issues/313) (item stays open, other provider PRs remain): pure moves, no behaviour change. Met apart from the notes below.

**Review per model:**
- Claude: no critical. Problem downgraded to minor by the self-check: `plex_connect/queue_commands.py:222` comment changed from "as above" to "as in _play_from_plex_queue" because the method moved (necessary; 106 chars, E501 is ignored). Minor: `mpd/player.py:183` `reconnect` now sits outside the "Connection helpers" header; `musiccast/musiccast.py:459` `_group_update` sits above `# Internal client functions`.
- GPT: ok, no findings. Sage: ok, no findings. Copilot: not requested (off).

**Note, 15:44 UTC run:** at the request of @MarvinSchenkel the responder reviewed the new head `d500caf` (dev merged in, PR's own change identical): [incremental review](https://github.com/music-assistant/server/pull/8330#pullrequestreview-6114818917), no findings; GPT and Sage ok. Verdict unchanged (hardware question for a maintainer, several providers).

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8332">server#8332</a> Tidy up method order in the remaining providers (XL, ready to merge, needs maintainer attention, needs maintainer approval: several providers)</summary>

_Entry written in the 14:00 UTC, Nov 30 run; head rechecked in the 01:10 UTC, Dec 1 run._

Moves private methods below public ones in nine providers (audiobookshelf and its helpers were added since the first review) and drains `private_methods_not_last.txt` for backlog#313. Every method is unchanged apart from order, decorators and comments moved with their methods, and each removed baseline line is no longer violated. Review posted: https://github.com/music-assistant/server/pull/8332#pullrequestreview-6113483702. Needs another maintainer's approval. Hardware: not needed.

**Human reviews:** none. No open points.

**Spec:** [backlog#313](https://github.com/music-assistant/backlog/issues/313): the "Providers" step. Met; the item stays open.

**Review per model:**
- Claude (two parts): no findings. Compared each file's members by AST with base. Note for the team: orf_radiothek repeats four section banners, cosmetic.
- GPT and Sage: ok, no findings.

**Note, 15:44 UTC run:** at the request of @MarvinSchenkel the responder did a full review of the new head `14f179a` (Audible and Party added, 12 files, 86 methods out of the baseline): [review](https://github.com/music-assistant/server/pull/8332#pullrequestreview-6114830558), AST-equal, no findings; GPT and Sage ok. Still ready to merge; needs a maintainer's approval (XL, several providers).

**Note, 01:10 UTC Dec 1 run:** the head is now `f60d3ca`, a rebase onto `dev`. The PR's own diff is identical to the reviewed `14f179a` (same 13 files, same changed lines, merges cleanly), so the earlier findings and verdict stand and nothing new was posted. Behind dev by 3 commits.

**Note, 07:02 UTC run:** repeat [recheck](https://github.com/music-assistant/server/pull/8332#issuecomment-7302405036) asked by @MarvinSchenkel at the unchanged head `f60d3ca`; the responder's [reply](https://github.com/music-assistant/server/pull/8332#pullrequestreview-6125997586) stands. No human review, nothing open.

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8344">server#8344</a> Ask to try again later when a radio station is full (M, ready to merge, needs maintainer attention, needs maintainer approval: core streams code, author is a Team member)</summary>

_Entry written in the 14:43 UTC, Nov 30 run._

Both earlier problems are fixed on 262faef (Ogg reader checks the server's answer; errors.py in the README). One minor left.

**Human reviews:** author @OzGav answered the three Copilot critical threads; reviewed as: thread 1 minor (waived by @OzGav), threads 2 and 3 not realistic. No open point.

**Claude (incremental):** minor `controller.py:1976`: `load_next_queue_item` still marks a full station unavailable when the queue advances by itself (one-line fix: re-raise with `ProviderStreamLimitError`). GPT raised the same point (downgraded). Sage's test-gap point rejected: tests exist. [Responder recheck](https://github.com/music-assistant/server/pull/8344#issuecomment-7281277606). No schema change.

**Note, 15:44 UTC run:** repeat [responder recheck](https://github.com/music-assistant/server/pull/8344#issuecomment-7282645857) at the unchanged head `262faef` (asked by @MarvinSchenkel): both earlier changes still fixed, nothing open.

**Update, 22:44 UTC run:** The new head 20978a8 only rebases the PR onto dev: its own diff is identical to the reviewed 262faef (checked line by line), so the earlier findings and verdict stand and nothing new was posted. No schema constant changed.

**Update, 23:44 UTC run:** head moved to `3af9a73`, which only merges `dev` into the reviewed head `20978a8`. None of the PR's 11 files is touched by the merged commits, so the PR's own diff is the same; earlier findings and verdict carry over. No new post.

**Note, 07:02 UTC run:** another [recheck](https://github.com/music-assistant/server/pull/8344#issuecomment-7302432525) asked by @MarvinSchenkel at the unchanged head `3af9a73`: both earlier changes fixed, nothing open. No new post.

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8371">server#8371</a> Fix AirPlay speakers stuck on "password required" after a busy pairing attempt (M, ready to merge, needs maintainer attention, needs maintainer approval: airplay is excluded from auto-approval and the author is a Team member, backport)</summary>

_Entry written in the 08:51 UTC, Dec 1 run._

Handles cliairplay's new `pairing_refused` code: a speaker that turns a pairing attempt away for now gets a "try again" error and no longer gets the "password required" marker; the marker-cleanup key is renamed to `_v2`. The head only changed because the PR was rebased onto `dev`: the airplay code and tests are identical to the reviewed head, and the Dockerfile cliairplay v0.5.20 bump (the one open point) landed on `dev` through #8383, so the point is fixed. CI green. Not approved: it touches airplay, so another maintainer approves.
**Human reviews:** none. The responder's [recheck](https://github.com/music-assistant/server/pull/8371#issuecomment-7304959924) confirmed the bump is fixed.
**Feedback:** [review](https://github.com/music-assistant/server/pull/8371#pullrequestreview-6116705060) (responder, on 2c1a345).
**Review per model:** **Claude (responder review, reused):** no critical or problem; the Dockerfile pin was the one note (downgraded from critical by the self-check, now fixed on `dev`). **GPT (ok, on 70d5f16):** none. **OHF-Sage (ok, on 70d5f16):** 2 criticals about the v0.5.19 pin ([stream.py:2095](https://github.com/music-assistant/server/blob/ac2b561c7a6fa5dc5109f897c64ba175b0dbd08a/music_assistant/providers/airplay/stream.py#L2095), [constants.py:65](https://github.com/music-assistant/server/blob/ac2b561c7a6fa5dc5109f897c64ba175b0dbd08a/music_assistant/providers/airplay/constants.py#L65)), both rejected: `dev` pins v0.5.20 now. Results are for the head before the rebase; the own diff is identical (compared by patch).

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8377">server#8377</a> Give Emby albums and artists their MusicBrainz ids (M, ready to merge, needs maintainer attention, maintainer approved, ready to merge)</summary>

_Entry written in the 08:51 UTC, Dec 1 run._

_The 21:44 UTC, Nov 30 run: the author edited the description (tested on his own Emby library, details added); no code change. Verdict unchanged: ready to merge; the bot does not approve (first-time contributor), a maintainer merges._

Requests `ProviderIds` for Emby albums and artists and adds the MusicBrainz release, release group and artist ids as external ids, matching Jellyfin. Every fetch path requests the field, tests cover the mappings and an invalid id. Posted a no-changes [review](https://github.com/music-assistant/server/pull/8377#pullrequestreview-6120308987); a maintainer merges.

**Human reviews:** [MarvinSchenkel approved the current head](https://github.com/music-assistant/server/pull/8377#pullrequestreview-6120308987) at 08:33 UTC (maintainer approved, ready to merge; the bot doesn't merge). Earlier:  none.

**Claude:** no critical or problem findings. Minor (not posted): `parsers.py:467-480` the private helper `_add_musicbrainz_ids` has a multi-line docstring with a `:param:` list. GPT and OHF-Sage: ok, the same minor (confirmed). The PR checklist boxes for pre-commit and pytest are unticked (the PR-checks bot comment).

Ready-to-post comment:
```
Private helpers keep a one-line docstring: `"""Add the MusicBrainz ids Emby holds for an item to the media item, skipping invalid ones."""`
```

**Update, 23:44 UTC run:** OzGav asked @hatharry (Emby codeowner) for his view at 22:55 UTC; no answer yet. That is a question to a maintainer, not a request to the author. Head unchanged, nothing new to post.

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8382">server#8382</a> Preserve album disc subtitles from local file tags (M, almost ready, waiting for author, schema API 129 / DB 75)</summary>

_Entry updated in the 04:45 UTC, Dec 1 run (comments only, head unchanged)._

Stores the disc subtitle from local file tags (ID3, Vorbis, MP4, CUE) per album track in a new `album_tracks.disc_subtitle` column (DB schema 75, idempotent migration; API schema 129), reads it into `Track`, and documents it in the music README. Needs models#502 released and the pin bumped.

**Human reviews:** OzGav, 2 open points, both wait on the author: [documentation PR needed](https://github.com/music-assistant/server/pull/8382#issuecomment-7294345410); [APEv2 `DiscSubtitle` should be mapped explicitly in `_parse_apev2_tags` with a test case](https://github.com/music-assistant/server/pull/8382#issuecomment-7300679524); [the migration should reset the stored checksum of local tracks on multi-disc albums (disc_number > 1) so existing files get re-read, instead of waiting for a file change or a full rescan](https://github.com/music-assistant/server/pull/8382#issuecomment-7300736339). That makes 3 open points. Verdict stays almost ready, waiting for author; head unchanged, nothing new posted. The last point supersedes the "existing libraries only get subtitles when a file changes" minor above.

**Feedback posted:** [review on `3f41fb4`](https://github.com/music-assistant/server/pull/8382) with one [PROBLEM] (pin).

**Per model (team only):**
- Claude: one reported as critical, downgraded to problem by my check: `pyproject.toml:30` / `requirements_all.txt:56` still pin `music-assistant-models==1.1.255`, so `Track(..., disc_subtitle=...)` (`filesystem_local/__init__.py:3216`, `cue.py:548`) and `item.disc_subtitle` (`tracks.py:1901`, `:1959`) fail until the pin is bumped. It is a merge order dependency, not a defect in the code, and CI (`test`, `pytest`, `lint`) is red because of it. Minor: the migration helper `_add_disc_subtitle_columns` (`migrations.py:1482-1498`) re-implements `_table_columns`, sits above a public function, has a plural name for one column and only logs on `sqlite3.Error`; list handling in `tags.py:534-543` is unneeded; no test for the filesystem/CUE wiring.
- Schema: `API_SCHEMA_VERSION` 128 to 129 (new model field, justified), music `DB_SCHEMA_VERSION` 74 to 75 with a `<= 74` migration step (correct, idempotent). No other constant changed.
- Blast radius: safe because every non-filesystem caller uses `overwrite=False`, where a None subtitle keeps the stored value (`tracks.py:2108`); the column always exists (`database.py:546`, `migrations.py:1448`).
- GPT: problem, rejected as realistic: `_set_album_track` (`albums.py:1839`) replaces the row with a None subtitle, but its only caller is the backfill, which fires only for library rows with `track_number == 0` (`album_tracks.py:130-132`), which never hold a stored subtitle. Sage: minor, the existing libraries only get subtitles when a file changes; the README says so.
- Usage policy: local tag parsing only.

Minor, not posted:
```
[MINOR] `_add_disc_subtitle_columns` repeats `_table_columns`; follow the `<= 73` step above it (a plain `ALTER TABLE ... ADD COLUMN` that ignores "duplicate column"), move the helper below the public functions, and let a real SQL error raise like the neighbouring steps so the backup and reset path runs.
```

**Update, 23:44 UTC run:** OzGav at 22:49 UTC: the change needs a documentation PR as well. That is an open point for the author, so the PR stays waiting for author. Head unchanged, nothing new to post.

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8391">server#8391</a> Keep a Sonos track playing when the speaker reports a hiccup it recovers from (M, ready to merge, needs maintainer attention, needs maintainer approval: sonos is excluded from auto-approval)</summary>

_Entry written in the 07:51 UTC, Dec 1 run._

An `update` error report from a Sonos speaker that keeps playing no longer releases the track's source, and the `final` report with the same report id is no longer dropped as a duplicate (it still releases the source, without a second warning). Full review by the responder at 4e04126 (reused): no critical or problem findings. fa81d7b is a rebase onto dev (3078809); I compared the PR's own diff against the reviewed head and it is identical (234 lines each), so the earlier findings carry over. CI green on fa81d7b. GPT `ok`, no findings. Sage `ok`, one minor: `test_a_failure_reported_only_through_the_cloud_queue_releases_the_item` (tests/providers/sonos/test_cloud_queue.py:1409) feeds an `update` report and still says the item is released, which only passes because `release_failed_item` is mocked.

**Hardware:** confirmed in the PR body (verified on a Sonos Beam Gen 2). **Not approved:** the sonos provider is excluded from auto-approval; another maintainer approves, or marcelveldt (admin, author) comments `@Bot-MArley approve`.

**Human reviews:** none, no open points. **Feedback posted:** [review at 4e04126](https://github.com/music-assistant/server/pull/8391#pullrequestreview-6126958832) (responder); nothing new posted for the rebased head. No schema change.

Ready-to-post minor, if wanted:
```
Minor: `test_a_failure_reported_only_through_the_cloud_queue_releases_the_item` feeds an `update` report, which no longer releases the source on its own; it only passes because `release_failed_item` is mocked. Rename it or feed a `final` report.
```

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8392">server#8392</a> Point developers to the end-to-end test lab (S, ready to merge, needs maintainer attention, needs maintainer approval: docs-only change outside a provider folder and the author is a Team member)</summary>

_Entry written in the 08:51 UTC, Dec 1 run._

Docs only: a short "End-to-end testing" section in `DEVELOPMENT.md` and a pointer to the lab's `docs/pr-gate.md` in `AGENTS.md`. The lines match the lab on `main`. Merge note: the site link `/server/test/#end-to-end-test-lab` depends on [developers.music-assistant.io#23](https://github.com/music-assistant/developers.music-assistant.io/pull/23), still open, so that should merge first. The PR is out of draft now.
**Human reviews:** none.
**Feedback:** [review](https://github.com/music-assistant/server/pull/8392#pullrequestreview-6127578684) (responder), no requested changes.
**Review per model:** **Claude (responder review, reused):** no findings. **GPT (ok):** none. **OHF-Sage (ok):** none.
**Minor, not posted:** the "Types of changes" boxes in the PR body are all unticked; the title check bot was fine with it, a maintainer may want a `documentation` tick.

</details>

<details><summary><a href="https://github.com/music-assistant/support/pull/6929">support#6929</a> Bump actions/setup-python from 7.0.0 to 7.1.0 (S, auto approved)</summary>

_Entry written in the 14:45 UTC, Nov 16 run._

A dependabot minor bump of the pinned action in 5 workflows. The release notes add mirror inputs, with no breaking changes. Only this action changed. CI (Test ma_triage) is green. GPT and OHF-Sage: ok, no findings. **Approved:** [review](https://github.com/music-assistant/support/pull/6929#pullrequestreview-5922071901) (it landed on the retry).

</details>

