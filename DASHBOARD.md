## Run summary

- **Run 2026-11-26 10:43 UTC (gate-triggered, 7 PRs):**
  - **Reviewed and posted:** the `pull_request_target` series by maximmaxim345 for [backlog#589](https://github.com/music-assistant/backlog/issues/589): [aiosonos#213](https://github.com/music-assistant/aiosonos/pull/213) (S), [client#368](https://github.com/music-assistant/client/pull/368) (S), [models#494](https://github.com/music-assistant/models/pull/494) (M), [frontend#3344](https://github.com/music-assistant/frontend/pull/3344) (L) and [server#8185](https://github.com/music-assistant/server/pull/8185) (L). No critical or problem findings, GPT and OHF-Sage ok, all **ready to merge** and waiting for a maintainer to review and merge (not auto-approved: not bot bumps). GitHub blocks `pull_request_target` by default from **2 Dec 2026**, so this is time-sensitive. Notes for maintainers: server#8185 has a new CodeQL alert on `dependabot-sync-manifests.yml` to triage, and `stable` in frontend keeps the old trigger until this is cherry-picked. GPT's critical and problem on server#8185 were rejected (reasons on its entry).
  - **Incremental review, posted:** [mobile-app#1405](https://github.com/music-assistant/mobile-app/pull/1405): the earlier critical (redirect to Connect on every reconnect) is fixed at 5e2dd1f; one problem left (stale user docs `app-settings.md`), now **almost ready**, waiting for the author. GPT's critical (back on the Connect screen) was rejected from reading the library's behaviour: a maintainer may want a quick on-device check. The author seadowg commented `@Bot-MArley stop`: the poller did not record a mute (maintainers only), so the PR is not muted; a maintainer may want to reply to him.
  - **Verdicts unchanged:** [server#8181](https://github.com/music-assistant/server/pull/8181): MarvinSchenkel's `recheck` was already answered by the responder (earlier problem fixed); ready to merge, needs another maintainer's approval (XL, core config migration).
  - **Auto-approved / queued on request:** none this run.
  - **Needs maintainer attention, 🔴 SLA breach:** server#4050 (10d), unchanged; no new SLA breaches from this run.
  - **Second opinions:** GPT and OHF-Sage came back ok for every reviewed head. No reporter replies, schema collisions or failures.


| status | ready to merge | almost ready | not ready yet | auto approved |
|---|---|---|---|---|
| needs maintainer attention | [aioslimproto#624](https://github.com/music-assistant/aioslimproto/pull/624) Give a player its gain back after a power-on (S); [aioslimproto#628](https://github.com/music-assistant/aioslimproto/pull/628) Restore the power state of a connecting player like LMS (M); [desktop-app#264](https://github.com/music-assistant/desktop-app/pull/264) Lokalise translations update (M); [frontend#2615](https://github.com/music-assistant/frontend/pull/2615) Add MilkDrop preset curator with live preview to the visualizer settings (L, 🟡 5.3d); [frontend#2617](https://github.com/music-assistant/frontend/pull/2617) MilkDrop visualizer on cast dashboards (XL, 🟡 5.3d); [frontend#3164](https://github.com/music-assistant/frontend/pull/3164) Add the allow explicit content switch to user management (S, 🔴 11.1d); [frontend#3178](https://github.com/music-assistant/frontend/pull/3178) Show public playlists on supported artist pages (M); [frontend#3180](https://github.com/music-assistant/frontend/pull/3180) Add a black theme for OLED screens (M, 🔴 7.5d); [frontend#3298](https://github.com/music-assistant/frontend/pull/3298) Remember desktop companion login passwords securely (XL, behind main, teancom asked for a review again); [frontend#3311](https://github.com/music-assistant/frontend/pull/3311) Open a service's page from the provider icons in the banner (M); [frontend#3312](https://github.com/music-assistant/frontend/pull/3312) Lokalise translations update (XL); [frontend#3316](https://github.com/music-assistant/frontend/pull/3316) Bump typescript-eslint from 8.72.1 to 8.73.0 (M, needs maintainer approval: lockfile also refreshes unrelated packages (rule: only the bumped packages change); maintainer decides); [frontend#3317](https://github.com/music-assistant/frontend/pull/3317) Bump lint-staged from 17.6.0 to 17.6.1 (M, needs maintainer approval: lockfile also refreshes unrelated packages (rule: only the bumped packages change); maintainer decides); [frontend#3318](https://github.com/music-assistant/frontend/pull/3318) Bump vue from 3.5.45 to 3.5.46 (L, needs maintainer approval: lockfile also re-resolves unrelated @babel/* and @emotion/serialize (csstype) packages onto versions already in the lockfile (rule: only the); [frontend#3322](https://github.com/music-assistant/frontend/pull/3322) Bump eslint from 10.14.0 to 10.15.0 (M, needs maintainer approval: lockfile also refreshes unrelated packages (rule: only the bumped packages change); maintainer decides); [frontend#3324](https://github.com/music-assistant/frontend/pull/3324) Bump vite-plugin-webfont-dl from 3.13.1 to 3.14.1 (M, needs maintainer approval: lockfile also refreshes unrelated packages (rule: only the bumped packages change); maintainer decides); [frontend#3326](https://github.com/music-assistant/frontend/pull/3326) Allow moving and removing the next track on Sendspin players (M, behind main, waiting on backend: server#8084 still open; merge after it); [frontend#3333](https://github.com/music-assistant/frontend/pull/3333) Add track release year rule to smart playlists (M, behind main, waits on server#8133); [frontend#3334](https://github.com/music-assistant/frontend/pull/3334) Open the top hit when you press Enter in search (M, spec 3/3); [frontend#3337](https://github.com/music-assistant/frontend/pull/3337) Add config form validation and move the unsaved-changes dialog to shadcn-vue (L, spec in scope; validation tests added); [frontend#3338](https://github.com/music-assistant/frontend/pull/3338) Move the config dropdowns to the shadcn-vue select (L, spec in scope); [frontend#3339](https://github.com/music-assistant/frontend/pull/3339) Move the config text, number and password fields to shadcn-vue (L, spec in scope); [frontend#3340](https://github.com/music-assistant/frontend/pull/3340) Move the config list of text values to the shadcn-vue tags input (M, spec in scope); [mobile-app#1417](https://github.com/music-assistant/mobile-app/pull/1417) Report a silent device audio share as signal absent so the server autostops it (L, behind main); [mobile-app#1432](https://github.com/music-assistant/mobile-app/pull/1432) feat: allow tapping Now Playing artwork to open lyrics (S, open maintainer point: remon1496 suggests closing it, asked formatBCE and seadowg); [server#7926](https://github.com/music-assistant/server/pull/7926) Keep a track's length when its source stops short (XL, maintainer approved, needs maintainer approval: core stream code); [server#7970](https://github.com/music-assistant/server/pull/7970) AirPlay: start a group with the members that connect (M, needs maintainer approval: AirPlay is an excluded provider and the author is a first-time contributor: a maintainer approves it); [server#8060](https://github.com/music-assistant/server/pull/8060) Keep release tests independent of local Git signing settings (S); [server#8068](https://github.com/music-assistant/server/pull/8068) Credit plays and progress to the user who added the item to the queue (L, needs maintainer approval: core queue code, CI green); [server#8081](https://github.com/music-assistant/server/pull/8081) Crossfade and hand over the next track on direct PCM queue streams (L, needs maintainer approval: core code outside a single provider); [server#8082](https://github.com/music-assistant/server/pull/8082) Play Sendspin queues track by track, switching formats without a restart (XL, approve requested, maintainer approved, backlog link to check); [server#8093](https://github.com/music-assistant/server/pull/8093) Keep a sync group playing when its AirPlay leader drops out (XL, needs maintainer approval: airplay, XL); [server#8100](https://github.com/music-assistant/server/pull/8100) Check a radio station again after its address could not be reached (M, backport, needs maintainer approval: changes core code in controllers/streams/audio.py: an admin comments `@Bot-MArley approve`, otherwise another maintainer approves); [server#8105](https://github.com/music-assistant/server/pull/8105) Check broad error catches in the last six providers (M, needs maintainer approval: 28 files across six providers, spec 1/1); [server#8108](https://github.com/music-assistant/server/pull/8108) Fix the end of some Spotify songs being cut off (S, needs maintainer approval: spotify is an excluded provider); [server#8110](https://github.com/music-assistant/server/pull/8110) Offer the NTP timing streaming mode on HomePods and Apple TVs (S, maintainer approved); [server#8112](https://github.com/music-assistant/server/pull/8112) Keep a group silent when you stop it while it changes leader (M, needs maintainer approval: core code); [server#8115](https://github.com/music-assistant/server/pull/8115) Bump CodSpeedHQ/action from 5.6.3 to 5.8.0 (S, needs maintainer approval: CI workflow, outside providers); [server#8123](https://github.com/music-assistant/server/pull/8123) Fix a Sonos speaker not starting other music while it still plays (S, backport?, approved at marcelveldt's request, merge needs a request); [server#8125](https://github.com/music-assistant/server/pull/8125) Keep volume working on a speaker after its group stops (M, maintainer approved, approve requested, behind dev); [server#8127](https://github.com/music-assistant/server/pull/8127) Fix Spotify Connect hanging after a stop with go-librespot (S, needs maintainer approval: spotify_connect is excluded, so the author comments `@Bot-MArley approve`); [server#8128](https://github.com/music-assistant/server/pull/8128) Stop searching music services for every local album in the background (XL, backport, needs maintainer approval: XL and core code, so the author comments `@Bot-MArley approve`); [server#8129](https://github.com/music-assistant/server/pull/8129) Fix Spotify Connect staying silent when playback starts outside the Spotify app (S, needs maintainer approval: spotify_connect is excluded, so the author comments `@Bot-MArley approve`); [server#8136](https://github.com/music-assistant/server/pull/8136) Spotify: halve the requests for opening and playing albums (M, behind dev, needs maintainer approval: spotify provider, `@Bot-MArley approve` lifts it); [server#8138](https://github.com/music-assistant/server/pull/8138) Fix short audio gaps in live inputs when the server briefly stalls (M, maintainer approved); [server#8139](https://github.com/music-assistant/server/pull/8139) Don't make AirPlay speakers wait 30 seconds for a source that refuses to play (M, maintainer approved); [server#8142](https://github.com/music-assistant/server/pull/8142) Keep the position and playing state steady while an announcement plays (XL, needs maintainer approval: XL and core code); [server#8143](https://github.com/music-assistant/server/pull/8143) Keep a Spotify Connect player paused in place instead of stopping it (XL, hardware confirmed, CI running, needs maintainer approval: first-time contributor, XL, core code); [server#8144](https://github.com/music-assistant/server/pull/8144) Keep Spotify Connect's playback timer position in sync on AirPlay (XL, needs maintainer approval: first-time contributor, XL, airplay); [server#8148](https://github.com/music-assistant/server/pull/8148) Fix WAV playback on Sonos for hi-res tracks and with crossfade enabled (S, needs maintainer approval: core code, author is a lead: an admin comments `@Bot-MArley approve`); [server#8153](https://github.com/music-assistant/server/pull/8153) Add iHeartRadio artist radio and live radio recommendations (S, needs maintainer approval: shared strings files, spec n/a); [server#8154](https://github.com/music-assistant/server/pull/8154) Load dev providers from several folders (M, needs maintainer approval: core code, a maintainer approves it); [server#8155](https://github.com/music-assistant/server/pull/8155) Sonos: keep crossfade after replacing upcoming tracks (S, maintainer approved, approve requested by marcelveldt, spec n/a); [server#8161](https://github.com/music-assistant/server/pull/8161) Let the owner choose when a shared account plays for others (L, approve request is for an older head, needs maintainer approval: requirements_all.txt / pyproject.toml change, frontend#3343 draft companion, spec n/a); [support#6763](https://github.com/music-assistant/support/pull/6763) Bump actions/setup-node from 7.0.0 to 7.1.0 (S, 🔴 39.0d); [support#6764](https://github.com/music-assistant/support/pull/6764) Bump actions/create-github-app-token from 3.2.0 to 3.3.0 (S, 🔴 39.0d); [support#6765](https://github.com/music-assistant/support/pull/6765) Bump actions/download-artifact from 8.0.1 to 8.0.2 (S, 🔴 39.0d); [support#6766](https://github.com/music-assistant/support/pull/6766) Bump actions/upload-artifact from 7.0.1 to 7.0.2 (S, 🔴 39.0d); [mobile-app#1418](https://github.com/music-assistant/mobile-app/pull/1418) Read device audio on a dedicated audio thread and bound the source send queue (M, behind main, maintainer said bring it); [server#8173](https://github.com/music-assistant/server/pull/8173) Show the real HomePod volume as soon as Music Assistant connects (M, needs maintainer approval: airplay is an excluded provider, `@Bot-MArley approve` to approve); [server#8177](https://github.com/music-assistant/server/pull/8177) Let the owner of a shared account go first when someone else plays it (L, needs maintainer approval: core queue and stream code, `@Bot-MArley approve` to approve); [server#8181](https://github.com/music-assistant/server/pull/8181) Connect Music Assistant to your AcoustID account (XL, needs maintainer approval: XL and core code); [aiosonos#213](https://github.com/music-assistant/aiosonos/pull/213) Keep Dependabot auto-approve working without `pull_request_target` (S); [client#368](https://github.com/music-assistant/client/pull/368) Keep Dependabot auto-approve working without `pull_request_target` (S); [frontend#3344](https://github.com/music-assistant/frontend/pull/3344) Keep PR automation working without `pull_request_target` (L, spec n/a); [models#494](https://github.com/music-assistant/models/pull/494) Keep PR automation working without `pull_request_target` (M); [server#8185](https://github.com/music-assistant/server/pull/8185) Keep PR automation working without `pull_request_target` (L, CodeQL alert to triage) | [frontend#3049](https://github.com/music-assistant/frontend/pull/3049) Rework the player options page (L, open maintainer point (pierosavi, likely moot after the split), 🔴 31.1d); [frontend#3089](https://github.com/music-assistant/frontend/pull/3089) Add a combobox component and use it in the link alias dialog (L, 🔴 19.9d); lockfile also moves semver 6.3.1 to 6.3.2 under Babel); [mobile-app#1241](https://github.com/music-assistant/mobile-app/pull/1241) Share media through Music Assistant Share Links (L, open maintainer point); [server#5753](https://github.com/music-assistant/server/pull/5753) Add custom image upload for media items, scoped to genres (L, open maintainer point); [server#5928](https://github.com/music-assistant/server/pull/5928) Cast dashboard support for the MilkDrop visualizer (L, open maintainer point, 🔴 7.9d); [server#7220](https://github.com/music-assistant/server/pull/7220) Update Yandex Music Connect (Ynison) provider to v4.4.11: Ynison go-away handling and official-client alignment (XL, draft, 🔴 28.0d); [server#8021](https://github.com/music-assistant/server/pull/8021) Show the codec and bitrate on squeezelite players (S); [server#8058](https://github.com/music-assistant/server/pull/8058) Read the ALBUMARTISTS tag from ID3 and APEv2 files (M, open maintainer point); [server#8069](https://github.com/music-assistant/server/pull/8069) Give a clear message for items that can not be favorites or library items (S, needs maintainer approval: changes core code (music controller), needs another maintainer's approval, open maintainer point); [frontend#2539](https://github.com/music-assistant/frontend/pull/2539) Add custom genre image upload and rendering (XL, open maintainer point, backend merged); [server#7848](https://github.com/music-assistant/server/pull/7848) Fix search skipping a selected account when a service has several accounts (S, open maintainer point); [server#8104](https://github.com/music-assistant/server/pull/8104) Check broad error catches in five community providers (S, needs maintainer approval, hardware-test waiver to decide); [server#8023](https://github.com/music-assistant/server/pull/8023) Fix AI Task image downloads in the Home Assistant app (M, open maintainer point); [server#8132](https://github.com/music-assistant/server/pull/8132) ⬆️ Update music-assistant-models to 1.1.251 (S, CI red: lint, test, pytest 1/3 and audit failed, so not approved by the bot yet; GPT and OHF-Sage ok); [server#8133](https://github.com/music-assistant/server/pull/8133) Add track release year filter to smart playlists (M, open point on tracks without a release date waits on a maintainer); [server#8084](https://github.com/music-assistant/server/pull/8084) Allow moving the buffered next track on Sendspin players (L, needs maintainer approval: core code, stacked on server#8083; hardware question open); [server#7557](https://github.com/music-assistant/server/pull/7557) Add an allow explicit setting to the user record (XL, 🟡 5.2d, spec 14/14, open maintainer point: OzGav, needs maintainer approval: XL, core code, first-time contributor); [server#4050](https://github.com/music-assistant/server/pull/4050) Add web broadcast provider (XL, open maintainer point, 🔴 10d) | [server#7076](https://github.com/music-assistant/server/pull/7076) Add optional OpenID Connect authentication (XL, draft, merge conflict, open maintainer point, 🔴 34.3d); [server#7444](https://github.com/music-assistant/server/pull/7444) Bump torchaudio from 2.11.0 to 2.11.1+cpu (S, draft, 🔴 15.7d); [server#7764](https://github.com/music-assistant/server/pull/7764) Remove the vocals from tracks in the Party plugin's karaoke mode (XL, open maintainer point, 🔴 7.8d); [server#8083](https://github.com/music-assistant/server/pull/8083) Replace a Sendspin next track that was already sent without a restart (L, approve requested, open critical, needs maintainer approval: open critical + dependency bump); [server#8163](https://github.com/music-assistant/server/pull/8163) ⬆️ Update music-assistant-models to 1.1.252 (S, CI red: mypy `access_allows` / `PlaylistAccess`, server code needs adapting) | [aiosonos#208](https://github.com/music-assistant/aiosonos/pull/208) Bump release-drafter/release-drafter from 7.10.0 to 7.11.0 (S); [aiosonos#209](https://github.com/music-assistant/aiosonos/pull/209) Bump ruff from 0.17.5 to 0.17.6 (S); [client#356](https://github.com/music-assistant/client/pull/356) ⬆️ Update music-assistant-models to 1.1.243 (S); [client#357](https://github.com/music-assistant/client/pull/357) ⬆️ Update music-assistant-models to 1.1.244 (S); [client#358](https://github.com/music-assistant/client/pull/358) ⬆️ Update music-assistant-models to 1.1.245 (S); [client#359](https://github.com/music-assistant/client/pull/359) ⬆️ Update music-assistant-models to 1.1.246 (S); [client#360](https://github.com/music-assistant/client/pull/360) ⬆️ Update music-assistant-models to 1.1.247 (S); [client#365](https://github.com/music-assistant/client/pull/365) ⬆️ Update music-assistant-models to 1.1.250 (S); [frontend#3313](https://github.com/music-assistant/frontend/pull/3313) Bump actions/dependency-review-action from 5.0.0 to 5.0.1 (S); [frontend#3314](https://github.com/music-assistant/frontend/pull/3314) Bump release-drafter/release-drafter from 7.10.0 to 7.11.0 (S); [frontend#3315](https://github.com/music-assistant/frontend/pull/3315) Bump actions/create-github-app-token from 3.3.0 to 3.4.0 (S); [frontend#3319](https://github.com/music-assistant/frontend/pull/3319) Bump marked from 18.2.0 to 18.2.1 (S); [frontend#3320](https://github.com/music-assistant/frontend/pull/3320) Bump tailwindcss from 4.3.3 to 4.3.5 (S); [frontend#3323](https://github.com/music-assistant/frontend/pull/3323) Bump tailwind-merge from 3.7.0 to 3.7.1 (S); [frontend#3325](https://github.com/music-assistant/frontend/pull/3325) Bump vue-i18n from 11.4.18 to 11.4.23 (M); [local-audio-addon#51](https://github.com/music-assistant/local-audio-addon/pull/51) Bump docker/login-action from 4.7.0 to 4.8.0 (S); [models#482](https://github.com/music-assistant/models/pull/482) Build(deps): Bump release-drafter/release-drafter from 7.10.0 to 7.11.0 (S); [models#492](https://github.com/music-assistant/models/pull/492) Build(deps): Bump ruff from 0.17.5 to 0.17.6 (S); [server#7798](https://github.com/music-assistant/server/pull/7798) Let the user disable audio analysis of a line-in or VBAN input (L); [server#7812](https://github.com/music-assistant/server/pull/7812) Show why a player or queue action is refused (L); [server#7815](https://github.com/music-assistant/server/pull/7815) Let the lock tests catch any wait again, not only a wait for a lock (S); [server#7851](https://github.com/music-assistant/server/pull/7851) Add the community catalog steps to the release guide (S); [server#7854](https://github.com/music-assistant/server/pull/7854) Give a power control more time to switch on before playback starts (M); [server#7856](https://github.com/music-assistant/server/pull/7856) Tell the docs site when a beta or stable release is out (S); [server#7857](https://github.com/music-assistant/server/pull/7857) Let a provider list tools for AI assistants in its manifest (L); [server#7860](https://github.com/music-assistant/server/pull/7860) Call the server lines of the community catalog channels (M); [server#7864](https://github.com/music-assistant/server/pull/7864) Fix a seek taking five seconds longer on a group of speakers (S); [server#7865](https://github.com/music-assistant/server/pull/7865) Show that playback is starting while a player starts up (L); [server#7867](https://github.com/music-assistant/server/pull/7867) Release the audio of a track as soon as its queue no longer needs it (XL); [server#7870](https://github.com/music-assistant/server/pull/7870) Let a speaker keep its music service stream when it moves to the next track (XL); [server#7876](https://github.com/music-assistant/server/pull/7876) Fix an empty setup error and a misleading log in Hue Lights Sync over ZHA (S); [server#7877](https://github.com/music-assistant/server/pull/7877) Enable multi instance support in BBC Sounds provider (M); [server#7885](https://github.com/music-assistant/server/pull/7885) Offer the tools a provider declares to AI assistants (L); [server#7888](https://github.com/music-assistant/server/pull/7888) Make three more weak server tests reliable (S); [server#7890](https://github.com/music-assistant/server/pull/7890) Let any provider type deliver audio sources (L); [server#7892](https://github.com/music-assistant/server/pull/7892) Let a provider remove the old players of the other speakers of a stereo pair or home theater set (L); [server#7899](https://github.com/music-assistant/server/pull/7899) Let a provider declare its features in its manifest (L); [server#7907](https://github.com/music-assistant/server/pull/7907) List the AI engines and what uses them for the AI settings page (L); [server#7908](https://github.com/music-assistant/server/pull/7908) Check the Marketplace's suggestion lists before every minor release (S); [server#7910](https://github.com/music-assistant/server/pull/7910) Let a provider serve a page of its own, listed in the app's menu (XL); [server#7912](https://github.com/music-assistant/server/pull/7912) Use lazy log arguments in the Audible provider (S); [server#7913](https://github.com/music-assistant/server/pull/7913) Use lazy log arguments in the Plex Connect provider (M); [server#7923](https://github.com/music-assistant/server/pull/7923) Let you clear your display name and avatar (S); [server#7928](https://github.com/music-assistant/server/pull/7928) Narrow BookOrbit broad exception handlers for BLE001 (S); [server#7931](https://github.com/music-assistant/server/pull/7931) Subsonic: use sonicSimilarity for similar tracks (M); [server#7932](https://github.com/music-assistant/server/pull/7932) Read the AirPlay session and stream settings through the player (M); [server#7935](https://github.com/music-assistant/server/pull/7935) Fix a DLNA error at startup for Sonos stereo pairs (S); [server#7936](https://github.com/music-assistant/server/pull/7936) Play an Apple TV and its HomePods as one player (XL); [server#7937](https://github.com/music-assistant/server/pull/7937) Play a stereo pair of HomePods as one player (XL); [server#7940](https://github.com/music-assistant/server/pull/7940) Make the Raumfeld player tests pass in any order (S); [server#7943](https://github.com/music-assistant/server/pull/7943) Explain both routes to someone adding a provider (M); [server#7944](https://github.com/music-assistant/server/pull/7944) Clearer texts around community providers (S); [server#7946](https://github.com/music-assistant/server/pull/7946) Run a provider from its provider or providers folder in dev mode (L); [server#7950](https://github.com/music-assistant/server/pull/7950) Play an Apple TV and its HomePods in a Sendspin group (XL); [server#7953](https://github.com/music-assistant/server/pull/7953) Narrow broad exception handlers in AriaCast Receiver (BLE001) (S); [server#7962](https://github.com/music-assistant/server/pull/7962) Emby provider: support audiobook libraries (L); [server#7964](https://github.com/music-assistant/server/pull/7964) Keep Sonos playing when crossfading into a track added after playback started (L); [server#7969](https://github.com/music-assistant/server/pull/7969) Fix an occasionally failing mDNS lookup test (S); [server#7971](https://github.com/music-assistant/server/pull/7971) Keep open sessions up to date after a profile or preference change (S); [server#7973](https://github.com/music-assistant/server/pull/7973) Shorter Spotify Soloist setup texts (S); [server#7974](https://github.com/music-assistant/server/pull/7974) List Home Assistant as an AI and text-to-speech service (S); [server#7977](https://github.com/music-assistant/server/pull/7977) Keep an Apple TV room audible after switching its audio output (M); [server#7982](https://github.com/music-assistant/server/pull/7982) Follow Home app volume changes on an idle HomePod (M); [server#7983](https://github.com/music-assistant/server/pull/7983) Describe how a player provider delivers a set of speakers (S); [server#7989](https://github.com/music-assistant/server/pull/7989) Support native decoding Jellyfin wma formats, including wmapro & wmalossless (S); [server#8004](https://github.com/music-assistant/server/pull/8004) Keep Sonos playing after the upcoming tracks are replaced (S); [server#8009](https://github.com/music-assistant/server/pull/8009) Show only the pre-announce toggle in basic announcement settings (S); [server#8076](https://github.com/music-assistant/server/pull/8076) Raumfeld: wait for the host after taking a room out of a group (M); [server#8086](https://github.com/music-assistant/server/pull/8086) Remove unneeded glib install from the base image (S); [server#8088](https://github.com/music-assistant/server/pull/8088) Let MCP tokens limited to music sources use live sources and Discover (M); [server#8090](https://github.com/music-assistant/server/pull/8090) Track FFmpeg, shairport-sync, Snapcast and go-librespot updates with Renovate (S); [server#8091](https://github.com/music-assistant/server/pull/8091) Discover players on every local network the server is connected to (S); [server#8095](https://github.com/music-assistant/server/pull/8095) ⬆️ Update music-assistant-models to 1.1.250 (S); [server#8099](https://github.com/music-assistant/server/pull/8099) Fix Apple Music start delay that grows with track length (S); [server#8103](https://github.com/music-assistant/server/pull/8103) Stop an AirPlay play echo during group setup from resuming the old queue (S, backport); [support#6929](https://github.com/music-assistant/support/pull/6929) Bump actions/setup-python from 7.0.0 to 7.1.0 (S, 🔴 25.0d); [server#7594](https://github.com/music-assistant/server/pull/7594) niconico video: drop the custom seek workaround now that ffmpeg 8 seeks natively (L, approved on marcelveldt's request, `merge requested` not yet asked: say `@Bot-MArley merge`; spec n/a); [server#8106](https://github.com/music-assistant/server/pull/8106) Fix Spotify going silent for 20 s at the end of a track (M, backport, approved at marcelveldt's request, merge needs a request); [frontend#3321](https://github.com/music-assistant/frontend/pull/3321) Bump eslint-plugin-vue from 10.11.1 to 10.12.1 (L); [server#8080](https://github.com/music-assistant/server/pull/8080) Fix Repeat One starting mid-track after a seek (S); [server#8101](https://github.com/music-assistant/server/pull/8101) Fix playback stopping when the next track changes right after a track starts (S, backport); [server#8124](https://github.com/music-assistant/server/pull/8124) Notice when a Sendspin Cast app that survived a restart closes (S, approved at marcelveldt's request, merged at 23:45 UTC); [server#8126](https://github.com/music-assistant/server/pull/8126) Follow volume changes made on a playing HomePod (M, approved at marcelveldt's request, merge needs a request); [client#366](https://github.com/music-assistant/client/pull/366) ⬆️ Update music-assistant-models to 1.1.251 (S); [server#8130](https://github.com/music-assistant/server/pull/8130) Keep syncing YouTube Music tracks when an upload can't be resolved (S); [server#8141](https://github.com/music-assistant/server/pull/8141) Add podcast and audiobook examples to the demo music provider (M); [server#8152](https://github.com/music-assistant/server/pull/8152) Show players as paused while Spotify Connect is paused (XL, approved on request of marcelveldt); [server#8157](https://github.com/music-assistant/server/pull/8157) Keep the rest of an AirPlay group together when its leader is taken out (L, approved on request of marcelveldt); [server#8158](https://github.com/music-assistant/server/pull/8158) Keep a fixed sync group whole when one of its speakers is taken out (L, approved on request of marcelveldt); [server#8160](https://github.com/music-assistant/server/pull/8160) Let a DLNA player pause, resume and seek by itself in a WAV track (XL, approved on request of marcelveldt); [client#367](https://github.com/music-assistant/client/pull/367) ⬆️ Update music-assistant-models to 1.1.252 (S); [server#8147](https://github.com/music-assistant/server/pull/8147) Follow volume changes made on the HomePods of an Apple TV (L, approved at marcelveldt's request); [server#8149](https://github.com/music-assistant/server/pull/8149) Sync podcast listening progress with your iHeartRadio account (M); [server#8159](https://github.com/music-assistant/server/pull/8159) Let an AirPlay speaker that lost its connection only come back to its own group (L, approved at marcelveldt's request); [server#8166](https://github.com/music-assistant/server/pull/8166) Fetch Deezer podcast bookmarks once per library pass (S, spec met); [server#8169](https://github.com/music-assistant/server/pull/8169) Fetch gPodder episode actions once per library pass (S, spec met); [server#8172](https://github.com/music-assistant/server/pull/8172) Fetch Audiobookshelf listening progress once per library pass (M, spec met); [server#8165](https://github.com/music-assistant/server/pull/8165) Fetch Pocket Casts listening progress once per library pass (S, spec 4/4); [server#8182](https://github.com/music-assistant/server/pull/8182) Fix ARD Sounds failing on every request (S); [server#8168](https://github.com/music-assistant/server/pull/8168) Tell the community provider template about each nightly and beta (S, approved at marcelveldt's request, merge needs a request); [server#8176](https://github.com/music-assistant/server/pull/8176) Keep WiiM and Bose SoundTouch speakers at their own volume when AirPlay starts (M, approved by Bot-MArley 09:45 UTC at marcelveldt's request, `maintainer approved`) | [server#8119](https://github.com/music-assistant/server/pull/8119) Let Cast speakers in a Sendspin group play short sounds from the start (L, backport, approved at marcelveldt's request, merge needs a request |
| waiting for author |  | [aioslimproto#626](https://github.com/music-assistant/aioslimproto/pull/626) Let a host set the alarm a SqueezePlay player keeps itself (M); [aioslimproto#634](https://github.com/music-assistant/aioslimproto/pull/634) Start a stream that ends before playback started (S); [client#334](https://github.com/music-assistant/client/pull/334) Add a statistics controller (L); [desktop-app#263](https://github.com/music-assistant/desktop-app/pull/263) feat: securely remember server login credentials (XL); [frontend#2859](https://github.com/music-assistant/frontend/pull/2859) AI Radio: Add RSS feed support for sections (#6565) (M, merge conflict); [frontend#2942](https://github.com/music-assistant/frontend/pull/2942) Always show the banner for start to listen also in game (M, open maintainer point); [frontend#3171](https://github.com/music-assistant/frontend/pull/3171) Release the visualizer's GL context when it is destroyed (S, draft); [frontend#3336](https://github.com/music-assistant/frontend/pull/3336) Move the config sliders, checkboxes and action buttons to shadcn-vue (L, spec in scope); [frontend#3342](https://github.com/music-assistant/frontend/pull/3342) Add some setup wizard UI/UX improvements (L); [server#7291](https://github.com/music-assistant/server/pull/7291) Formalize LocalMusic playerstatus in const (S, draft); [server#7316](https://github.com/music-assistant/server/pull/7316) Sync Audible app listening progress into Music Assistant (XL, draft, open maintainer point); [server#7327](https://github.com/music-assistant/server/pull/7327) Show and control AirPlay playback initiated outside MA on shairport-sync receivers (XL, draft, open maintainer point); [server#7360](https://github.com/music-assistant/server/pull/7360) Retune Hue light flashes for the upcoming `aiosendspin` peak fix (S, draft); [server#7373](https://github.com/music-assistant/server/pull/7373) Move the AI playlist artwork onto the shared task and throttle helpers (XL, draft); [server#7489](https://github.com/music-assistant/server/pull/7489) Show the group's now-playing metadata on bridged AirPlay players (M); [server#7596](https://github.com/music-assistant/server/pull/7596) Add Hermes Agent Radio music provider (L, draft, open maintainer point); [server#7643](https://github.com/music-assistant/server/pull/7643) Expose SoundCloud public playlists on artist pages (L); [server#8071](https://github.com/music-assistant/server/pull/8071) Use the shared Sendspin lights analyzer in Hue Lights Sync (XL, needs maintainer approval: XL and needs a real-hardware test); [server#8098](https://github.com/music-assistant/server/pull/8098) Keep the own names of Sendspin players that share a MAC address (M); [server#8116](https://github.com/music-assistant/server/pull/8116) Keep mains-powered Sonos speakers connected (S); [server#8121](https://github.com/music-assistant/server/pull/8121) Don't log an error when a source refuses to play on AirPlay, group or MSX speakers (L, hardware test not confirmed, approve request not granted); [server#8140](https://github.com/music-assistant/server/pull/8140) Fix a WiiM stereo pair falling apart when added to another speaker's group (M, spec 1/1, hardware test not confirmed); [server#8170](https://github.com/music-assistant/server/pull/8170) Stop retrying a Sonos speaker that is part of another speaker's set (M, needs maintainer approval: Sonos provider, real-hardware test asked); [server#8184](https://github.com/music-assistant/server/pull/8184) Bump `aiosendspin` to 11.0.0 to fix silent line-in from idle Sendspin devices (S, `backport`, needs maintainer approval: sendspin is an excluded provider); [mobile-app#1405](https://github.com/music-assistant/mobile-app/pull/1405) Add connection screen (XL, open maintainer point: formatBCE hasn't confirmed; only the stale user docs are left, waiting on the author) | [local-audio-addon#61](https://github.com/music-assistant/local-audio-addon/pull/61) Run Local Audio standalone and control it through its socket: Compose project, port option, shared socket (L); [mobile-app#1343](https://github.com/music-assistant/mobile-app/pull/1343) Add an Interface section to the settings, with configurable badges (L, merge conflict, open maintainer points: formatBCE bumped the author 11-25); [server#3611](https://github.com/music-assistant/server/pull/3611) Add DLNA Receiver plugin provider (XL, draft); [server#7234](https://github.com/music-assistant/server/pull/7234) Fix AI Radio opening intro and first transition scheduling (L, draft, open maintainer point); [server#7335](https://github.com/music-assistant/server/pull/7335) Add Listenbrainz playlist provider (XL, draft); [server#7380](https://github.com/music-assistant/server/pull/7380) Spotify: add optional librespot fallback for Soloist (L, draft, open maintainer point); [server#7430](https://github.com/music-assistant/server/pull/7430) Group volume up at the maximum now raises the quieter speakers (S, draft, backport); [server#7941](https://github.com/music-assistant/server/pull/7941) squeezelite: show the current title and cover of a live stream on the player (M, draft, merge conflict); [server#7986](https://github.com/music-assistant/server/pull/7986) New Music Provider: Live Phish (XL, draft, needs maintainer approval: new provider and verdict not ready); [server#8097](https://github.com/music-assistant/server/pull/8097) [Backport to stable] 2.10.14 (S); [mobile-app#1441](https://github.com/music-assistant/mobile-app/pull/1441) Implement WearOS and watchOS app to control media players. (XL, 9 problems, the critical is fixed, first-time contributor) |  |

**Drafts:** [frontend#2896](https://github.com/music-assistant/frontend/pull/2896) Show clear sign-in errors for disabled accounts and too many attempts (draft, not reviewed); [frontend#3011](https://github.com/music-assistant/frontend/pull/3011) Add optional OpenID Connect sign-in button (draft, not reviewed); [frontend#3123](https://github.com/music-assistant/frontend/pull/3123) [DO NOT MERGE] Music Quiz: UX pass for testing (draft, not reviewed); [frontend#3133](https://github.com/music-assistant/frontend/pull/3133) Show personal listening history on detail pages (draft, not reviewed); [frontend#3178](https://github.com/music-assistant/frontend/pull/3178) Show public playlists on supported artist pages (draft, not reviewed); [server#2773](https://github.com/music-assistant/server/pull/2773) Chore(deps): Bump aiofiles from 24.1.0 to 25.1.0 (draft, not reviewed); [server#6434](https://github.com/music-assistant/server/pull/6434) Add dark and monochrome icon variants for providers, audit and correct others (resolves backlog #158) (draft, not reviewed); [server#6541](https://github.com/music-assistant/server/pull/6541) AI Radio: Add RSS feed support for sections (draft, not reviewed); [server#6567](https://github.com/music-assistant/server/pull/6567) Retry provider loads after a connection failure without a traceback (draft, not reviewed); [server#6776](https://github.com/music-assistant/server/pull/6776) Claude/smart dj clap integration (draft, not reviewed); [server#6805](https://github.com/music-assistant/server/pull/6805) Local files: import the rating embedded in file tags as the favorite flag (POPM) (draft, not reviewed); [server#6949](https://github.com/music-assistant/server/pull/6949) Add Alexa Devices player provider (draft, not reviewed); [server#6972](https://github.com/music-assistant/server/pull/6972) Add Remote Radio Catalog music provider (draft, not reviewed); [server#7173](https://github.com/music-assistant/server/pull/7173) Add server-owned item sharing API (draft, not reviewed); [server#7174](https://github.com/music-assistant/server/pull/7174) AirPlay: follow Apple Home groupings (draft, not reviewed); [server#7185](https://github.com/music-assistant/server/pull/7185) Add Calm music provider (draft, not reviewed); [server#7251](https://github.com/music-assistant/server/pull/7251) Sonos: move a queue the speakers moved under both locks, settle a load on the session it named (draft, not reviewed); [server#7410](https://github.com/music-assistant/server/pull/7410) Restrict first-time setup to Ingress on the Home Assistant app (draft, not reviewed); [server#7445](https://github.com/music-assistant/server/pull/7445) Enable Home app volume control for MA-owned HomePod sessions (draft, not reviewed); [server#7457](https://github.com/music-assistant/server/pull/7457) Add item-specific personal listening history (draft, not reviewed); [server#7486](https://github.com/music-assistant/server/pull/7486) Require Home Assistant 2026.12 for the MCP server link (draft, not reviewed); [server#7541](https://github.com/music-assistant/server/pull/7541) Keep Spotify Connect playback positions to the millisecond (draft, not reviewed); [server#7643](https://github.com/music-assistant/server/pull/7643) Expose SoundCloud public playlists on artist pages (draft, not reviewed); [server#7824](https://github.com/music-assistant/server/pull/7824) Limit redirect sign-ins and password failures per source (draft, not reviewed); [server#7825](https://github.com/music-assistant/server/pull/7825) Stop a bad auth database version from wiping all accounts (draft, not reviewed); [server#7826](https://github.com/music-assistant/server/pull/7826) Add the auth provider base class and its wiring (draft, not reviewed); [server#7858](https://github.com/music-assistant/server/pull/7858) Add identity storage and a user email to the auth database (draft, not reviewed); [server#7868](https://github.com/music-assistant/server/pull/7868) Decode HTML entities in radio stream titles (draft, moved back to draft, reviewed: see the matrix); [server#7871](https://github.com/music-assistant/server/pull/7871) Guard the Home Assistant username auto-link (draft, not reviewed); [server#7872](https://github.com/music-assistant/server/pull/7872) Move the Home Assistant sign-in into the hass_auth provider (draft, not reviewed); [server#7873](https://github.com/music-assistant/server/pull/7873) Derive the sign-in callback URL from how the server was reached (draft, not reviewed); [server#7874](https://github.com/music-assistant/server/pull/7874) Hand back a one-time code instead of the login token (draft, not reviewed); [server#7884](https://github.com/music-assistant/server/pull/7884) Let the queue alone decide when the audio of a track is released (draft, not reviewed); [server#7894](https://github.com/music-assistant/server/pull/7894) Keep a track playing when a radio queue refreshes its upcoming items (draft, responder review on request: no requested changes); [server#7901](https://github.com/music-assistant/server/pull/7901) Keep the DLNA renderer of a Sonos headphone zone off the speaker list (draft by the critical gate, new commits since review: author says the Copilot [CRITICAL] is fixed); [frontend#3246](https://github.com/music-assistant/frontend/pull/3246) Reorder and hide the rows of a podcast episode page (draft, not reviewed); [server#7938](https://github.com/music-assistant/server/pull/7938) squeezelite: advertise the VOLUME_MUTE the provider implements (draft, not reviewed); [server#7941](https://github.com/music-assistant/server/pull/7941) squeezelite: show the current title and cover of a live stream (draft, moved to draft by the critical gate; last review: not ready yet); [frontend#3251](https://github.com/music-assistant/frontend/pull/3251) Use the shared settings card for the links on a player's page (draft, not reviewed); [server#7954](https://github.com/music-assistant/server/pull/7954) Combine Sendspin speakers into a stereo pair (draft, not reviewed); [server#7955](https://github.com/music-assistant/server/pull/7955) Keep the queue on the new track after Next while the player still reports the old stream (draft, not reviewed); [server#7956](https://github.com/music-assistant/server/pull/7956) Keep the duplicate album check from freezing a library with many same-title albums (draft, not reviewed); [server#7957](https://github.com/music-assistant/server/pull/7957) Show a connection error instead of "no libraries" when Plex setup cannot reach the server (draft, not reviewed)

### Per PR

<details><summary><a href="https://github.com/music-assistant/aioslimproto/pull/624">aioslimproto#624</a> Give a player its gain back after a power-on (S, needs the `bugfix` label, ready to merge, needs maintainer attention)</summary>

_Entry written in the 22:43 UTC, Nov 19 run (head 330446f)._

By PeterPablo (CONTRIBUTOR). `power(True)` now sends the model's gain (`audg`) after the power frame, only on an off-to-on change. The author rebased onto `main`, so #622 is in and [`_send_gain()`](https://github.com/music-assistant/aioslimproto/blob/330446f19c69cd1e9cb2401c6a853fef61ccd954/aioslimproto/client.py#L1515) sends zero gain while muted: the earlier [PROBLEM] is fixed, and `test_power_on_while_muted_sends_zero_gain` was added. Safe for callers: HELO already sends the same gain unconditionally, and `power()` returns early on no change; MA's squeezelite provider just gets one extra `audg` with the level it already holds. Hardware: the author says in their own [comment](https://github.com/music-assistant/aioslimproto/pull/624#issuecomment-7024213462) that it was tested on a real Squeezebox Radio, so it counts as confirmed. CI: lint and tests green; `Verify` fails only because the PR has no label.
Verdict: **ready to merge**, needs maintainer attention: add the `bugfix` label (the author can't), then merge. One commit behind main, which is fine.

**Human reviews:** none. 0 open points.

**Feedback:** earlier [review](https://github.com/music-assistant/aioslimproto/pull/624#pullrequestreview-5965740337) (1 [PROBLEM], now fixed); [hardware ask](https://github.com/music-assistant/aioslimproto/pull/624#issuecomment-6992659068), answered. Nothing new posted for this head.

**Claude:** no critical or problem findings. Earlier [PROBLEM] at client.py:533: fixed by the rebase. minor: the new muted test calls `mute(True)` before `power()`, and `mute()` already sends a zero-gain `audg`, so it passes even if power-on sent no gain ([tests/client_test.py:1892](https://github.com/music-assistant/aioslimproto/blob/330446f19c69cd1e9cb2401c6a853fef61ccd954/tests/client_test.py#L1892)); clearing the frames after `mute()` would make it test the change.
**GPT (grok-4.7, ok, 1):** minor tests/client_test.py:1892, the same test point: **confirmed (minor)**, not posted.
**OHF-Sage (ok):** no findings.

Ready-to-post comment (optional):
```
The muted test passes even without this change, because `mute(True)` already sends a zero-gain `audg` before `power()` runs. Clearing `send_frame.await_args_list` (or resetting the mock) after `await client.mute(True)` would make it fail if the power-on gain were dropped.
```
</details>

<details><summary><a href="https://github.com/music-assistant/aioslimproto/pull/626">aioslimproto#626</a> Let a host set the alarm a SqueezePlay player keeps itself (M, almost ready, waiting for author)</summary>

_Entry written in the 22:45 UTC, Nov 18 run._

By @PeterPablo (new PR, head `00554443`, behind main by 2, merges cleanly, CI green). Adds `SlimClient.set_alarm()` / `clear_alarm()` / `alarm_fields()` and puts the alarm keys in both the plain and the menu status answers, so a host can arm the alarm a Squeezebox Radio/Touch/Controller/Boom keeps itself (with its own snooze and fallback tone). Small, well tested; with no alarm set, the menu answer is unchanged. One problem: the alarm lives on the per-connection client, so a reconnect disarms the player and nothing tells the host to re-set it. Hardware: confirmed in the PR body (Squeezebox Radio). Related: the same author's #622 and #624 also touch `client.py` (mute/gain/power), no functional overlap, #624 merges cleanly with this one; #622 and #624 conflict with each other in `tests/client_test.py`.

**Questions for a maintainer**
- Scope: do we want this SqueezePlay-only alarm in the library? The author offers to close it otherwise. A 2024 comment ([support#1490](https://github.com/music-assistant/support/issues/1490#issuecomment-2011834530)) said MA won't chase original-Squeezebox quirks, though main now merges Radio/Touch fixes regularly. No server code uses it yet.
- Unproven: with `repeat=1` the player re-arms itself, but the status keeps sending the old, now past `alarm_next2` until the host updates it. Whether the applet then drops its self-armed alarm could not be settled by reading.
- Snooze/dismiss on the player send commands the CLI does not handle; they reach the host via `_publish_unhandled_command` ([cli.py:372](https://github.com/music-assistant/aioslimproto/blob/00554443e418adaba847de225391fd5d3a97c6e7/aioslimproto/cli.py#L372)).

**Human reviews:** none yet. 0 open points, 0 addressed.

**Feedback posted:** https://github.com/music-assistant/aioslimproto/pull/626#pullrequestreview-5966510940. Responder: no activity.

**Blast radius:** with no alarm set, the menu answer is identical (`alarm_fields()` default at [client.py:598-603](https://github.com/music-assistant/aioslimproto/blob/00554443e418adaba847de225391fd5d3a97c6e7/aioslimproto/client.py#L598-L603) equals the removed literal). The plain status answer gains `alarm_state: none` plus snooze/timeout (additive). `server.players` holds only real `SlimClient`s, so every player has `alarm_fields()`.

**Review per model**

Claude:
- [PROBLEM] (posted) [client.py:550](https://github.com/music-assistant/aioslimproto/blob/00554443e418adaba847de225391fd5d3a97c6e7/aioslimproto/client.py#L550-L555): the alarm is stored on the per-connection `SlimClient`; `server.py` `_create_client` makes a new one on reconnect, and the `PLAYER_CONNECTED` push (cli.py `playerstatus` subscription) sends `alarm_state: none`, which disarms the player. Needs a docstring note that the host must re-set it on `PLAYER_CONNECTED`, or carry it over in the server.
- [minor] [cli.py:984-985](https://github.com/music-assistant/aioslimproto/blob/00554443e418adaba847de225391fd5d3a97c6e7/aioslimproto/cli.py#L984-L985): the second `**player.alarm_fields()` in the menu branch is redundant; the base result already has it and nothing in between overrides it, so the "last, so…" comment is misleading.
  ```
  The base result already includes `**player.alarm_fields()` and nothing between there and here overrides the alarm keys, so this second spread (and its comment) can go.
  ```
- [minor] [client.py:547](https://github.com/music-assistant/aioslimproto/blob/00554443e418adaba847de225391fd5d3a97c6e7/aioslimproto/client.py#L547) / [client.py:601](https://github.com/music-assistant/aioslimproto/blob/00554443e418adaba847de225391fd5d3a97c6e7/aioslimproto/client.py#L601): 540 and 3600 are written twice (also raised by OHF-Sage).
  ```
  The 540/3600 defaults appear both in `set_alarm()`'s signature and in the no-alarm branch of `alarm_fields()`. Module-level constants would keep them in step.
  ```
- [minor] [client.py:552-555](https://github.com/music-assistant/aioslimproto/blob/00554443e418adaba847de225391fd5d3a97c6e7/aioslimproto/client.py#L552-L555): docstring explains applet internals rather than what a caller needs (also raised by OHF-Sage; the posted suggestion fixes this too).

GPT (gpt-6.1-sol, ok):
- [problem] [client.py:564](https://github.com/music-assistant/aioslimproto/blob/00554443e418adaba847de225391fd5d3a97c6e7/aioslimproto/client.py#L564) past `next_at` not validated: **rejected**. The docstring states the contract, and the server's clock is not the player's, so a check against `time.time()` guarantees nothing. At most a nice-to-have.

OHF-Sage (ok):
- [problem] [client.py:541](https://github.com/music-assistant/aioslimproto/blob/00554443e418adaba847de225391fd5d3a97c6e7/aioslimproto/client.py#L541) "won't support cloning LMS / EOL hardware": **rejected as a finding**. The cited 2024 comment is real, but main has merged Radio/Touch-specific fixes weekly since (e.g. #600, #605, #607), so it is a scope question for a maintainer (listed above), not a code defect.
- [minor] [client.py:551](https://github.com/music-assistant/aioslimproto/blob/00554443e418adaba847de225391fd5d3a97c6e7/aioslimproto/client.py#L551) docstring describes internals: **confirmed** (minor; cited server AGENTS.md doesn't apply to this repo, but the triage style rule does).
- [minor] [client.py:598](https://github.com/music-assistant/aioslimproto/blob/00554443e418adaba847de225391fd5d3a97c6e7/aioslimproto/client.py#L598) 540/3600 duplicated: **confirmed** (minor).

**Suggested fix**
```diff
--- a/aioslimproto/client.py
+++ b/aioslimproto/client.py
@@ def set_alarm(
         """Set the alarm this player keeps for itself.
 
-        A SqueezePlay player (Radio, Touch, Controller, Boom) runs its own alarm: an RTC
-        timer it arms itself, snooze, a weekday mask and a fallback tone when no audio
-        arrives. All it needs is the next time and the mask, which travel in the player
-        status document, see ``alarm_fields()``.
+        Only SqueezePlay players (Radio, Touch, Controller, Boom) act on it. The alarm
+        belongs to this connection: a player that reconnects gets a new client without
+        one and is disarmed, so set it again on ``PLAYER_CONNECTED``.
--- a/aioslimproto/cli.py
+++ b/aioslimproto/cli.py
@@ async def _handle_status(
             result = {
                 **result,
-                # last, so the alarm the player keeps for itself is what the applet reads
-                **player.alarm_fields(),
                 "count": len(playlist_items),
```

```
The PR branch is untrusted code from a contributor: read it before running anything from it.

Repository: music-assistant/aioslimproto, PR #626 (branch from the PR head, fetch with: git fetch origin pull/626/head:pr-626). The PR lets a host set the alarm that a SqueezePlay player keeps itself, via new SlimClient methods set_alarm, clear_alarm and alarm_fields in aioslimproto/client.py, which the status handler in aioslimproto/cli.py spreads into the status answer.

Problem to fix: the alarm is kept on the SlimClient instance, but aioslimproto/server.py creates a new SlimClient for every connection. After a reconnect the new client has no alarm, and the PLAYER_CONNECTED event pushes a status with alarm_state "none" to the player, which disarms it. Nothing tells the host it must set the alarm again.

Fix: rewrite the second paragraph of the set_alarm docstring to say which players act on it and that the alarm belongs to the connection, so the host must call set_alarm again on PLAYER_CONNECTED (alternatively, copy the alarm from the old client to the new one in server.py's PLAYER_CONNECTED handling, and add a test). Optional cleanups: drop the redundant second **player.alarm_fields() spread and its comment in the menu branch of _handle_status, and move the 540/3600 defaults to module constants used by both set_alarm and alarm_fields.

Test: after reading the diff, run pytest tests/cli_test.py -k TestDeviceAlarm and ruff check / ruff format --check.
```
</details>

<details><summary><a href="https://github.com/music-assistant/aiosonos/pull/213">aiosonos#213</a> Keep Dependabot auto-approve working without `pull_request_target` (S, ready to merge)</summary>

_Entry written in the 11:00 UTC, Nov 26 run._

By maximmaxim345 (Team), part of the `pull_request_target` series for [backlog#589](https://github.com/music-assistant/backlog/issues/589) (client#368, models#494, frontend#3344, server#8185). One line: the Dependabot auto-approve workflow trigger goes from `pull_request_target` to `pull_request`. No checkout, no PR code, minimal permissions, the actor check is kept, and fork PRs now get a read-only token.
Verdict: **ready to merge**; status: **needs maintainer attention** (waiting for a maintainer review and merge). Not auto-approved: the rule covers bot-opened dependency bumps only.

**Human reviews:** none yet. **Hardware test:** not needed. **Backlog:** [#589](https://github.com/music-assistant/backlog/issues/589) is mentioned in the PR; no spec check recorded (the item covers the whole series).
**Feedback:** [review posted](https://github.com/music-assistant/aiosonos/pull/213#pullrequestreview-6072814830) (looks good).

**Review per model (team only):** Claude: no critical or problem findings. GPT: ok, no findings. OHF-Sage: ok, no findings.
**Minor / not posted:** `.github/workflows/auto_approve_dependabot.yml:9` uses `github.actor` where GitHub's docs example checks `github.event.pull_request.user.login`; harmless (a maintainer push to a Dependabot branch just skips the run). Not tested live by the author: the next Dependabot PR confirms it.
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

<details><summary><a href="https://github.com/music-assistant/client/pull/368">client#368</a> Keep Dependabot auto-approve working without `pull_request_target` (S, ready to merge)</summary>

_Entry written in the 11:00 UTC, Nov 26 run._

By maximmaxim345 (Team), part of the `pull_request_target` series for [backlog#589](https://github.com/music-assistant/backlog/issues/589) (aiosonos#213, models#494, frontend#3344, server#8185). One line: the Dependabot auto-approve workflow trigger goes from `pull_request_target` to `pull_request`. No checkout, no PR code, minimal permissions, the actor check is kept, and fork PRs now get a read-only token.
Verdict: **ready to merge**; status: **needs maintainer attention** (waiting for a maintainer review and merge). Not auto-approved: the rule covers bot-opened dependency bumps only.

**Human reviews:** none yet. **Hardware test:** not needed. **Backlog:** [#589](https://github.com/music-assistant/backlog/issues/589) is mentioned in the PR; no spec check recorded (the item covers the whole series).
**Feedback:** [review posted](https://github.com/music-assistant/client/pull/368#pullrequestreview-6072815880) (looks good).

**Review per model (team only):** Claude: no critical or problem findings. GPT: ok, no findings. OHF-Sage: ok, no findings.
**Minor / not posted:** none (the `github.actor` vs PR-author condition note from aiosonos#213 applies here too; harmless).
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

_Entry written in the 05:44 UTC, Nov 19 run._

Adds a MilkDrop favorites curator to the visualizer settings: a live WebGL preview driven by a synthetic waveform and palette, next to a searchable, favorites-first preset list (embedded on desktop, a bottom sheet on touch), plus a 'Use previewed' entry in the fixed-preset picker. The author is a Team member. New head 00f6493 merges main and stubs PresetCurator in main's VisualizerConfig.test.ts, which fixes last run's [PROBLEM] (CI red on the merge). CI is green, it merges cleanly and is up to date with main. No critical or problem left; GPT and Sage are ok for this head. Ready for a maintainer to review and merge.

**Human reviews:** jozefKruszynski (author) replied in threads only. No open points. Addressed: 2 (stvncode's "ready?" question, and the author's fix reply to the CI point, confirmed by the responder).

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

<details><summary><a href="https://github.com/music-assistant/frontend/pull/3089">frontend#3089</a> Add a combobox component and use it in the link alias dialog (L, spec 5/7, almost ready, needs maintainer attention)</summary>

_Entry written in the 11:45 UTC, Nov 18 run; head updated in the 21:43 UTC, Nov 23 run._

A shadcn-vue combobox on reka-ui's `Combobox` (single, multiple and free text) replaces the Vuetify autocomplete in the genre "Link alias" dialog, and the alias search asks for full genres so the list is no longer empty. New head f2cf880 only merges main again; the PR's own change (19 files, +935/-33) is the same as at the reviewed head fe7c48b, so the earlier findings and verdict carry over. Merges cleanly, CI green. Still waits on a maintainer: building on reka's `Combobox` instead of Popover + Command (backlog#371), and the unticked AI policy box. Nothing new to post (no review posted on this merge-only head).

**Human reviews:** pierosavi (author, maintainer) answered all Copilot and earlier review threads (Nov 4). 0 open points from people; the backlog deviation is a maintainer decision.

**Spec check:** [backlog#371](https://github.com/music-assistant/backlog/issues/371) (no comments)

| requirement | status | evidence |
|---|---|---|
| Component lives in `src/components/ui/combobox/` | met | 11 components + `index.ts` |
| Built from the reka-ui popover and command | not met | built on reka `ComboboxRoot`/`ComboboxInput` (`Combobox.vue`, `ComboboxInput.vue:91`); the spec's author is the PR author, so likely deliberate, maintainer to confirm |
| Single select | met | `LinkAliasDialog.vue`, `GenreDialogs.test.ts` |
| Multiple select | met | `ComboboxInput.vue:53-58`, `Combobox.test.ts:157` |
| Free text | partly met | commits on Enter and blur, but in multiple mode typed text is dropped on blur (`ComboboxInput.vue:77`); already raised by Copilot |
| Tried in at least one caller | met | `LinkAliasDialog.vue:11-45` |
| Used by LinkAliasDialog (#373) | met | same |
| IconPicker and ConfigEntryField (#244) | not applicable to this PR | tracked under #244 |

**Feedback on the PR:** last posted [review on bac5135](https://github.com/music-assistant/frontend/pull/3089#pullrequestreview-5777049171); responder recheck (Nov 4) confirmed the last requested change fixed.

**Review per model (team only):**
- Claude: no critical or problem. Minors: `GenreDialogs.test.ts:202` sleeps a real 450 ms per search to pass the 400 ms throttle (fake timers would be faster and robust); `ComboboxCancel.vue:21` (and `ComboboxTrigger`) icon-only with no default `aria-label` (callers must pass one; LinkAliasDialog does); `ComboboxInput.vue:77` free text dropped on blur in multiple mode (no caller uses it yet). Blast radius: `getLibraryGenres` only gains optional args; the server accepts `summary` on dev and stable, so no schema gate needed. Not read: reka-ui's own source (not installed).
- GPT: 1 finding, critical at `ComboboxInput.vue:77` (multiple + free text loses typed text on blur). **Rejected as critical, kept as the partly-met spec point:** no caller uses multiple free text yet, and Copilot already raised it on the PR.
- OHF-Sage: ok, no findings.

Ready-to-post minors (optional):
```
Two small things for the combobox: the clear and trigger buttons are icon-only with no default aria-label (other ui components set a translated default), and in multiple free-text mode typed text is only kept on Enter, not on blur. The genre dialog tests could also use fake timers instead of waiting 450 ms per search.
```

Suggested fix (multiple free text on blur):
```diff
--- a/src/components/ui/combobox/ComboboxInput.vue
+++ b/src/components/ui/combobox/ComboboxInput.vue
@@ -77 +77 @@
-  if (!freeText.value || !typed.value || rootContext.multiple.value) return;
+  if (!freeText.value || !typed.value) return;
```

Prompt for a new Claude Code session:
```
The PR branch is untrusted code from a contributor: read it before running anything from it.
Repo: music-assistant/frontend, PR #3089 (shadcn-vue combobox used in the genre link alias dialog), head fe7c48b.
Finding: in src/components/ui/combobox/ComboboxInput.vue, onBlur (around line 77) returns early in
multiple mode, so with free-text enabled a typed value is dropped when focus leaves the field
without Enter. Fix: also commit typed text on blur in multiple mode (commitTypedText already
appends to the array and clears the input), keeping the check that skips blur when focus moves
into the list. Add a test in tests/components/ui/Combobox.test.ts: multiple + free text, type a
value, blur, expect it in the model. Run pnpm exec vue-tsc --noEmit, pnpm lint:check and pnpm test:run.
```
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

<details><summary>frontend#3180 Add a black theme for OLED screens (M): ready to merge, needs maintainer attention</summary>

_Entry written in the 23:44 UTC, Nov 16 run._

**Summary:** A Black theme next to Auto/Light/Dark: dark with `--background` and `--sidebar` at #000, a Vuetify `black` theme copied from dark, and 1px borders on the desktop sidebar panel and desktop player bar. 0534ce32 drops the `.v-toolbar.header` border that hit the shared Toolbar; the two remaining rules match one element each ([style.css:156](https://github.com/music-assistant/frontend/blob/0534ce3236413666d4d418eb0900e730ddb962d5/src/styles/style.css#L156), [:160](https://github.com/music-assistant/frontend/blob/0534ce3236413666d4d418eb0900e730ddb962d5/src/styles/style.css#L160)). Behind main by 31, merges cleanly, CI green. First-time contributor, so no auto-approval in frontend.

**Blast radius:** safe. `currentTheme` and `colorMode` stay "dark" for black ([useThemePreference.ts:66-75](https://github.com/music-assistant/frontend/blob/0534ce3236413666d4d418eb0900e730ddb962d5/src/composables/useThemePreference.ts#L66-L75)), so every `isDark`, `.dark` and `dark:` consumer behaves as in Dark; the only `.v-theme--dark` selector (PlayBtn.vue) is extended. Unproven: companion apps reading `preferences.theme` may not know "black" (none found).

**Human reviews:** none; the author's replies to the bot's points are addressed. 0 open points.

**Posted:** [review on 0534ce32](https://github.com/music-assistant/frontend/pull/3180#pullrequestreview-5930023601), no requested changes. Responder [reply](https://github.com/music-assistant/frontend/pull/3180#issuecomment-6932132559) confirming the toolbar fix.

**Per model (team only):**
- Claude: no findings (optional nit, not worth posting: the player-bar border could be a Tailwind arbitrary variant on the footer).
- GPT (ok): none.
- OHF-Sage (ok): minor [vuetify.ts:72](https://github.com/music-assistant/frontend/blob/0534ce3236413666d4d418eb0900e730ddb962d5/src/plugins/vuetify.ts#L72) more Vuetify-specific code to migrate. Rejected: no new Vuetify component; the theme entry is needed so existing Vuetify surfaces get the black background.
</details>

<details><summary><a href="https://github.com/music-assistant/frontend/pull/3298">frontend#3298</a> Remember desktop companion login passwords securely (XL, ready to merge, needs maintainer attention, behind main)</summary>

_Entry written in the 01:44 UTC Nov 24 run (head 4288910, incremental review on top of the 4f8c0f0 full review); verdict and second opinions updated in the 23:43 UTC, Nov 24 run._

By teancom. Opt-in 'Remember password on this device' and 'Forget saved password' on the desktop companion username/password login, through four Tauri commands gated on a native nonce (paired desktop-app#263). The new head addresses the earlier review: the save runs after the login completes without being awaited (`App.vue:315-331`, with toasts in `useDesktopSavedLogin.ts:34-58`), the controls are shadcn `Checkbox`/`Label`/`Button` (`Login.vue:213-242`) and the logic moved to `src/composables/useDesktopSavedLogin.ts` with a test. Head 4288910 only removes the committed `docs/screenshots/pr-3298/` folder, so the code is unchanged. The author has since added before/after screenshots to the PR description, which settles the last requested change; the docs folder is gone from the diff.
Verdict: **ready to merge**; status: **needs maintainer attention** (a maintainer reviews and merges; no auto-approval in frontend). CI green, behind main only, GPT and OHF-Sage both ok on this head. Hardware test: not needed. teancom also asked `@Bot-MArley review again` at 23:40; the responder handles that.

**Human reviews:** none. 0 open. Author is Team.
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

_Entry written in the 02:43 UTC, Nov 24 run._

By OzGav. Each music service in the detail-page banner now links to the item's page on that service (first link any account has, `isWebUrl` only, `target=_blank` with `rel=noopener noreferrer`, `aria-label` = service name); local file paths are not linked. Tests cover the link, no-link and first-URL cases.
Verdict: **ready to merge**; status: **needs maintainer attention**. Read in full: 4 source files + 3 test files; `isWebUrl` exists in `helpers/utils.ts:25`; CI (lint, build, 4 test shards) green.

**Human reviews:** OzGav (author) commented; Copilot's one point (use Tailwind instead of scoped CSS) was acted on and its latest review recommends approval. 0 open, 1 addressed. No Team approval yet.
**Hardware test:** not needed.
**Feedback:** [review posted](https://github.com/music-assistant/frontend/pull/3311#pullrequestreview-6032948580), no requested changes.

**Review per model:**
**Claude:** no critical or problem. **GPT (ok):** problem `helpers.ts:175` (`url: undefined` would fail the existing `toEqual` cases): **rejected**: `toEqual` ignores undefined properties and the Test shards pass on this head. **OHF-Sage (ok):** problem `DetailHeroProviders.vue:92` (scoped hover-opacity rule instead of a Tailwind container variant): **downgraded to minor**: already raised by Copilot, the file's other container-query rules (names hidden, pill, icon size) are scoped too, and the author explained why this one stays with them. Minors from Sage: no `tooltip.open_provider_link` title on the new links (icons only at narrow width), and the template comment restates the bindings.

**Minor / not posted:**
- Only one screenshot in the PR; the project asks for before and after screenshots on every frontend PR. Here only the hover underline differs.
```
[!NOTE] (ready to post if wanted) A before/after screenshot, or a short clip of the hover, would match the frontend PR rule; nothing else is blocking.
```
- Optional: `@max-[1156px]/detail-hero:hover:opacity-80` on `LINK_CLASS` would remove the new scoped rule.

</details>

<details><summary><a href="https://github.com/music-assistant/frontend/pull/3326">frontend#3326</a> Allow moving and removing the next track on Sendspin players (M, ready to merge, needs maintainer attention, behind main)</summary>

_Entry updated in the 19:43 UTC, Nov 25 run._

By maximmaxim345 (Team). The queue and item menu lock only up to the server's `last_locked_index` (new `lastLockedIndex` helper with test), so the buffered next track can be moved, deleted or played next on Sendspin players. Before/after screenshots in the body. Merges cleanly onto main (1 commit behind). Depends on server#8084, which is stacked on server#8083: merge those first, otherwise the buffered track is unlocked for every player.
Verdict: **ready to merge**. Frontend PRs aren't auto-approved.

**Human reviews:** none. 0 open points. **Spec:** no backlog item linked. **Hardware:** not needed.
**Feedback:** [review](https://github.com/music-assistant/frontend/pull/3326#pullrequestreview-6038844092) (no requested changes), posted by the responder.

**Claude (responder review):** no critical or problem. Minor, not posted: no direct test for the new `lastBuffered` delete rule and the `finishDrag` re-check (the menu and drag test files were extended for the lock itself).
**GPT (ok, 0):** none. **OHF-Sage (ok, 2):** `lastBuffered` duplicates a server rule (downgraded to minor: client and server agree today, and moving it into the server value would break play-next on the buffered track); missing tests for `finishDrag` (minor).
**19:43 UTC run:** pierosavi added the `Waiting on backend` label. It relies on [server#8084](https://github.com/music-assistant/server/pull/8084), still open. Verdict unchanged.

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

<details><summary><a href="https://github.com/music-assistant/frontend/pull/3334">frontend#3334</a> Open the top hit when you press Enter in search (M, ready to merge, needs maintainer attention, spec 3/3)</summary>

_Entry written in the 11:43 UTC, Nov 25 run (head ce3abcf)._

By pierosavi. New `useTopHitHighlight` composable: when rows land above an automatically highlighted row it sends Home to the listbox so the first row is highlighted; an arrow-key or mouse pick stays, a scrolled list is left alone. Watchers and listeners clean up through `useEventListener`, one caller (`CommandCenter.vue`), test colocated, CI green. Before and after screenshots are in the body (the live-source case has no After image).
Verdict: **ready to merge**; frontend PRs are never auto-approved, so a maintainer approves and merges. The author asked `@Bot-MArley review`.

**Human reviews:** none. 0 open points.
**Spec** [backlog#587](https://github.com/music-assistant/backlog/issues/587) (no Team comments): highlight first row when rows land above: met (useTopHitHighlight.ts:39-55); keeps an arrow pick: met (:27-29); keeps a mouse pick: met (:30-33); both repro cases: met (CommandCenter.vue:1035-1040); tests: met at unit level (useTopHitHighlight.test.ts). Beyond spec: scrolled list guard (:50), synthetic key Home instead of ArrowDown. Board: linked by the bot.
**Feedback:** [review](https://github.com/music-assistant/frontend/pull/3334#pullrequestreview-6057053432), no requested changes.

**Claude:** no critical or problem findings. minor: tests use a hand-written stand-in for reka, and the three edited `CommandCenter.test.ts` tests only check that `"Home"` was sent, so a reka change would go unnoticed; minor: [CommandCenter.vue:1040](https://github.com/music-assistant/frontend/blob/ce3abcf70dfafbf9c4104efaef1b9f9bba0d92b8/src/components/CommandCenter.vue#L1040) `resetKey` ignores scope and source changes, so an earlier arrow pick survives a chip change; minor: no After screenshot for the live-source case.
**GPT (ok, 0):** no findings.
**OHF-Sage (ok, 1):** minor useTopHitHighlight.test.ts:46, no test for `resetKey` or the CommandCenter wiring: **confirmed (minor)**, not posted.
Optional comment:
```
Small follow-up idea: a test with the real listbox (like "lets enter play a live source that loads after a reopen") for the live-source-first case would protect this against reka upgrades, since the unit tests use a stand-in.
```
</details>

<details><summary><a href="https://github.com/music-assistant/frontend/pull/3336">frontend#3336</a> Move the config sliders, checkboxes and action buttons to shadcn-vue (L, almost ready, waiting for author, spec in scope)</summary>

_Entry updated in the 19:43 UTC, Nov 25 run._ Head 077013e.

By pierosavi, part 5 of 5 (top of the stack). Sliders with their number field, checkboxes, dividers and action buttons move to shadcn-vue; `EditConfig` uses a plain `<form>`. The responder reviewed this head at 18:29 UTC on pierosavi's request; I reused that review. One [PROBLEM]: no emit tests for `SliderField` and the checkbox. Not re-reviewed by this run.

**Human reviews:** pierosavi asked `@Bot-MArley review` twice (author). Copilot's four inline points were addressed in the responder's assessment. 0 other open points.
**Spec** [backlog#244](https://github.com/music-assistant/backlog/issues/244): items in scope met per the responder's record.
**Feedback:** [review](https://github.com/music-assistant/frontend/pull/3336#pullrequestreview-6062893609) (responder), inline [problem](https://github.com/music-assistant/frontend/pull/3336#discussion_r4699171505).

**Review per model (team only):** Claude (responder): the [PROBLEM] above, confirmed by self-check. GPT: ok, none. Sage: 3 minor (moved test, reshuffled script, trimmed comments), not posted.


**Incremental, head 89b9879:** the head only reworks the validation tests; the [PROBLEM] (no emit tests for `SliderField` and the checkbox) is still open. Review [posted](https://github.com/music-assistant/frontend/pull/3336#pullrequestreview-6064085313). GPT: none. Sage: 3 minor.

</details>

<details><summary><a href="https://github.com/music-assistant/frontend/pull/3337">frontend#3337</a> Add config form validation and move the unsaved-changes dialog to shadcn-vue (L, ready to merge, needs maintainer attention, spec in scope)</summary>

_Entry updated in the 19:43 UTC, Nov 25 run._ Head 89eeaa5.

By pierosavi, part 1 of 5 of the config form stack. Adds `config_field.ts` (tested), `useConfigFormValidation`, a Save button that ignores fields not on screen, and the unsaved-changes `AlertDialog`. No critical findings; one confirmed [PROBLEM]: the composable has no tests.

**Human reviews:** none. 0 open points.
**Spec** [backlog#244](https://github.com/music-assistant/backlog/issues/244): Validation without Vuetify: partly (composable added, not yet used for display until later parts); Unsaved changes dialog on AlertDialog: met (EditConfig.vue). Everything else: not applicable to this PR.
**Feedback:** [review](https://github.com/music-assistant/frontend/pull/3337#pullrequestreview-6063292604) with the one requested change.

**Review per model (team only):**
- Claude: [PROBLEM] no tests for `useConfigFormValidation.ts:27`: confirmed (also raised by Sage). Hidden required advanced entry no longer blocks Save and sends null: rejected as a finding (server `Config.validate()` rejects a missing required value, no advanced required entry without default exists), minor note. Minor: nothing renders `validation.error` yet; "Refactor" box ticked but Save and setup-flow submit gating change; `hass_control_picker` branch not on `kind`; comment at EditConfig.vue:626 rewritten without its reason (also GPT); `data-field-kind` unused; no tests for dialog Escape and `validate()` blocking submit; EditConfig.vue is 759 lines (pre-existing).
- GPT: 2 minor (docstring says error shows on blur; rewritten comment). Sage: the no-tests problem (confirmed) and 3 minor (kind branch, comment, change type).


**Incremental, head ce75f20:** the new commit adds composable tests, so the [PROBLEM] "no tests" is fixed. Review [posted](https://github.com/music-assistant/frontend/pull/3337#pullrequestreview-6064083596). GPT critical (EditConfig.vue:466, an empty required read-only field enables Save but the v-form check may still block the submit) is **unproven by reading**; the stack already treats it that way on the base. Sage: 6 (problem about the bundled dialog move decided earlier; minors).

</details>

<details><summary><a href="https://github.com/music-assistant/frontend/pull/3338">frontend#3338</a> Move the config dropdowns to the shadcn-vue select (L, ready to merge, needs maintainer attention, spec in scope)</summary>

_Entry updated in the 19:43 UTC, Nov 25 run._ Head 6725a9e.

By pierosavi, part 2 of 5, stacked on the PR 3337 branch. `SelectField` replaces `v-select`, labels move above the control, `configFieldOptions` is a tested helper, the row chip becomes a `Badge`. No critical or problem findings. Merge the stack together.

**Human reviews:** none. 0 open points.
**Spec** [backlog#244](https://github.com/music-assistant/backlog/issues/244): Select and multiple select: met (SelectField.vue, tests in config_field.test.ts and ConfigEntryField.test.ts); ConfigEntryRow `v-chip`: met. Others: not applicable to this PR.
**Feedback:** [review](https://github.com/music-assistant/frontend/pull/3338#pullrequestreview-6063293169), no requested changes.

**Review per model (team only):**
- Claude: minor, [AIEngineSettingControl.vue:8,31](https://github.com/music-assistant/frontend/blob/6725a9e39be20f11ef53f70690f9a0b6aa83caa8/src/components/settings/ai/AIEngineSettingControl.vue#L31): the `h-12` skeleton is shorter than the new select (~70px), one-time 22px jump, dead `[&_.v-input__details]:hidden` (Sage called it a problem: downgraded to minor, cosmetic). Typeahead duplicating reka's: rejected (reka 2.11 only focuses the item, which is detached while closed). Minor: `mb-4` changes the gap above the Home Assistant picker; empty label gives "Clear " aria-label; `MIGRATED_KINDS` typed as `string`; "Refactor" box ticked.
- GPT: ok, no findings. Sage: the two points above.

Ready-to-post comment for the skeleton, if a maintainer wants it:
```
The AI engine row now loads a taller field (label above the select), so the `h-12` skeleton in AIEngineSettingControl.vue no longer matches and the row jumps a little. Maybe use a taller skeleton and drop the dead `[&_.v-input__details]:hidden`.
```


**Incremental, head changes tests only:** review [posted](https://github.com/music-assistant/frontend/pull/3338#pullrequestreview-6064083821). GPT problem (SelectField.vue:19, multi-select chips clipped by the trigger's `line-clamp-1`) is unproven by reading: the value slot is `overflow-hidden` and the chips sit in a flex-wrap span; check it in a browser.

</details>

<details><summary><a href="https://github.com/music-assistant/frontend/pull/3339">frontend#3339</a> Move the config text, number and password fields to shadcn-vue (L, ready to merge, needs maintainer attention, spec in scope)</summary>

_Entry updated in the 19:43 UTC, Nov 25 run._ Head 863c2f4.

By pierosavi, part 3 of 5. `TextField` replaces the Vuetify text, number and password fields; numbers are sent as numbers, 0 is a value, a read-only action value can be cleared. All description claims verified. No confirmed critical or problem findings.

**Human reviews:** none. 0 open points.
**Spec** [backlog#244](https://github.com/music-assistant/backlog/issues/244): Text, password and number: met (TextField.vue, ConfigEntryField.test.ts); clearing a value and the stored-secret placeholder: met. Others: not applicable to this PR.
**Feedback:** [review](https://github.com/music-assistant/frontend/pull/3339#pullrequestreview-6063293946), no requested changes.

**Review per model (team only):**
- GPT critical (number fields cannot keep an in-progress value, TextField.vue:124): rejected. The input gets a real number, so Vue's `vModelText` skips the DOM write when `looseToNumber(el.value)` matches ("1." stays); only a browser reporting "" for "-" snaps back, and the base had the same `onUpdateValue` with `v-text-field`.
- Claude minor: integer fields accept 2.5 and the server's `int(2.5)` stores 2 silently (before, `int("2.5")` raised a save error); no test for the password reveal; empty label gives "Clear " aria-label; "Refactor" box ticked. Sage: the change type.

Ready-to-post comment for the integer point:
```
Integer entries get no `step`, so 2.5 is typed, sent as the number 2.5 and the server's `int(2.5)` stores 2 without an error (before, the string "2.5" made the save fail). Consider rounding for INTEGER entries or treating `:invalid` as a validation error.
```


**Incremental, head changes tests only:** review [posted](https://github.com/music-assistant/frontend/pull/3339#pullrequestreview-6064084368). GPT problem (TextField blur remount drops the Clear click) rejected: the Clear and toggle buttons are siblings of the keyed input and are not remounted. Caret reset on numbers rejected: Vue compares the value as a string.

</details>

<details><summary><a href="https://github.com/music-assistant/frontend/pull/3340">frontend#3340</a> Move the config list of text values to the shadcn-vue tags input (M, ready to merge, needs maintainer attention, spec in scope)</summary>

_Entry updated in the 19:43 UTC, Nov 25 run._ Head 9c4af24.

By pierosavi, part 4 of 5. `StringListField` replaces `v-combobox` for free-text lists using the existing `ui/tags-input`. All description claims verified. No critical or problem findings.

**Human reviews:** none. 0 open points.
**Spec** [backlog#244](https://github.com/music-assistant/backlog/issues/244): Combobox (after #371): partly, differently: the backlog lists a combobox after #371; the PR deliberately uses tags-input since these lists have no options. For a maintainer to confirm. Others: not applicable.
**Feedback:** [review](https://github.com/music-assistant/frontend/pull/3340#pullrequestreview-6063293899), no requested changes.

**Review per model (team only):**
- Claude: chips can go out of sync with reka's copy when the emptied list is replaced by a default array: downgraded to latent (every multi-value string entry without options defaults to `[]`; entries with non-empty defaults have options and render as selects). Minor: single-line paste is added immediately (`add-on-paste`), `aria-invalid`/required on the root not the input, clear loses keyboard focus, dead `.v-combobox` CSS in ConfigEntryRow.vue:199, stale test name, "Refactor" box ticked.
- GPT: ok, no findings. Sage: the change type.


**Incremental, head changes tests only:** review [posted](https://github.com/music-assistant/frontend/pull/3340#pullrequestreview-6064084904). GPT critical (StringListField.vue:102, Clear remounts the input and a blur may add the draft) is unproven by reading: the Clear button has `@mousedown.prevent`, and whether the removal fires blur depends on the browser. At most minor.

</details>

<details><summary><a href="https://github.com/music-assistant/frontend/pull/3342">frontend#3342</a> Add some setup wizard UI/UX improvements (L, almost ready, waiting for author)</summary>

_Entry written in the 19:43 UTC, Nov 25 run._ Head a1bbacf.

By pierosavi. Follow-up to #3280: sticky step header with a "Step N of M" counter, the remote access QR in the wizard, sources collapsed to 5 with "Show all", coloured badges, advanced toggle off in the wizard's provider settings, and the Stage filter menu alignment. Full review, 26 files read. One confirmed [PROBLEM]; no backlog item linked.

**Human reviews:** none yet.
**Feedback:** [review](https://github.com/music-assistant/frontend/pull/3342#pullrequestreview-6064083226) with one inline comment.

**Review per model (team only):**
- [PROBLEM] confirmed: `advanced-settings-off` is hard-coded in [ProviderSettingsDialog.vue:34](https://github.com/music-assistant/frontend/pull/3342/files), which `HassPlayersControl` also opens (Settings > Home Assistant): advanced entries start hidden there and the toggle is not saved. Raised by Claude, GPT and Sage. Fix: opt-in prop passed by `ConfiguredProviderItem`.
- Downgraded to minor (claimed critical/problem by Claude and Sage): `ProvidersStep.vue:106-111` sets `showAll` on any increase, so adding a first source (0 to 1) shows a "Show less" button that does nothing; harmless. Ready-to-post comment:
  ```
  The "Show less" button also shows after adding the first source, when nothing is hidden. Only open the list when the count goes past `COLLAPSED_COUNT`, or show the button only when there are more than `COLLAPSED_COUNT` sources.
  ```
- Minor: header height still varies per step and no longer scrolls on small screens with the keyboard open (`OnboardingWizard.vue:52-61`); `remoteAccessLink` helper not used by `RemoteAccessSettings.vue:448` and `ServerUrlsCard.vue:236`; QR canvas `aria-label` repeats the title; bare `catch {}` in `RemoteAccessQrItem.vue:58`; wordy template comments and the `FacetedFilter` `align` docstring.
- Blast radius safe: `FacetedFilter.align` defaults to `start` (`FacetedFilter.vue:57`), the 9 other callers pass none; `AIStep` passes `status-only` and keeps the tick.

</details>

<details><summary><a href="https://github.com/music-assistant/frontend/pull/3344">frontend#3344</a> Keep PR automation working without `pull_request_target` (L, ready to merge)</summary>

_Entry written in the 11:00 UTC, Nov 26 run._

By maximmaxim345 (Team), part of the series for [backlog#589](https://github.com/music-assistant/backlog/issues/589). Replaces `pull_request_target` with a permission-less "PR event" workflow, `workflow_run` consumers (labels Apply, backport `find`) that run from `main` and find the PR through the API (head repo id, branch, exact SHA, exactly one match), and a `Verify` check on `pull_request`. `stable-release.yml` and Dependabot auto-approve move to `pull_request`.
Verdict: **ready to merge**; status: **needs maintainer attention**. Not auto-approved (not a bot bump). CI green on the head; `mergeable_state` blocked only for the missing approval.

**Human reviews:** none yet. **Hardware test:** not needed. **Backlog:** #589 mentioned; no spec check (series item).
**Feedback:** [review posted](https://github.com/music-assistant/frontend/pull/3344#pullrequestreview-6072854352) (looks good; mentions `stable` and untested forks).

**Review per model (team only):** Claude: no critical or problem findings. GPT: ok, no findings. OHF-Sage: ok, no findings. The `protect-main` ruleset requires `Verify` and `Test and Lint`; `Verify` keeps its name and source.
**For maintainers:** `stable` still has the old `pull_request_target` `stable-release.yml`: after 2 Dec 2026 each merged backport needs a manual `release.yml` run until this is cherry-picked or `stable` is reset. Fork PRs were not tested by the author.
**Minor / not posted:**
- `.github/scripts/pr-event.cjs:18`: a backport label added after merge to a fork PR whose fork was deleted is skipped with only an info log (`head_repository` null); a `core.warning` would make it visible.
- `Verify` now runs the PR's own copy of the workflow and `pr-labels.cjs`; labels are still applied by main's copy. First-time fork contributors need a maintainer to approve the run before Verify and the label appear.
- More runs in the Actions tab for every PR event.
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

<details><summary><a href="https://github.com/music-assistant/mobile-app/pull/1241">mobile-app#1241</a> Share media through Music Assistant Share Links (L, first-time contributor, open maintainer point, almost ready, needs maintainer attention)</summary>

_Entry written in the 15:43 UTC, Nov 23 run._

Adds a Share entry to the item details menu, the expanded player menu and the queue row menu, gated on schema 122, an available `share_provider` plugin and `library.read`. The new head 601fc31 uses `share/item` for the provider links (as formatBCE asked) and only calls `share/generate` for the Music Assistant link. All earlier bot findings and formatBCE's points are fixed. Only minors remain.
Verdict: **almost ready** (only because formatBCE's older CHANGES_REQUESTED review is still formally outstanding); status: **needs maintainer attention** (his re-review or approval).

**Human reviews:** formatBCE: CHANGES_REQUESTED on an older commit; his comment of Nov 22 says all points are addressed, two requests since done on 601fc31. Waits on him. 4 points addressed.
**Hardware test:** not needed.
**Feedback:** [review posted](https://github.com/music-assistant/mobile-app/pull/1241#pullrequestreview-6024678808) (no requested changes).

**Review per model (team only):** Claude: no critical or problem. GPT (ok): minors only (picker dialog dropped without dismiss if the gate flips; iPad popover anchor while the dialog dismisses). Sage (ok): minors (unrelated queue menu reset at `CollapsibleQueue.kt:290`, two fakes in tests).
**Minor / not posted:** new expect/actual share sheet duplicates `FileSharer` (`ShareLinkMenu.kt:61`); Share offered for external items (`ShareLinkMenu.kt:206-209`), add `!item.isExternalItem`; redundant `(isPlayed || !isCurrent)` at `CollapsibleQueue.kt:459`.
**Blast radius:** `ProviderIcon` gained an optional `contentDescription` defaulting to the old value; queue rows switch to `combinedClickable` only when share is offered; safe.

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Small one: `shareLinkMenuOption` offers Share for external items (`isExternalItem`), where the server finds no mapping and Share ends in "Could not create a share link". Could you hide it for them like `canBeFavorited` does?
```
</details>

<details><summary><a href="https://github.com/music-assistant/mobile-app/pull/1343">mobile-app#1343</a> Add an Interface section to the settings, with configurable badges (L, merge conflict, open maintainer points, not ready yet, waiting for author)</summary>

_Entry written in the 17:44 UTC, Nov 25 run; head unchanged, human reviews updated)._

By Stefterv (contributor). Adds `BadgeVisibility` (type, source, explicit, progress switches, all on by default) stored in `SettingsRepository` and read through `LocalBadgeVisibility`; a new `InterfaceSection` card with theme, accent, dynamic colors, badges and landscape; the theme chooser becomes a segmented button; the dynamic-colors entries are removed from the player and item overflow menus. Code is idiomatic and docs are updated. The branch conflicts with main (`ItemHeader.kt` gained `export`). CI green (detekt, compile, build). Verdict: **not ready yet**. Status: waiting for author (formatBCE asked "what do we do about it?" on 11-18, no reply).

**Human reviews:** formatBCE bumped the author again on 11-25 17:07Z ("@Stefterv bump?"), still no reply. formatBCE: CHANGES_REQUESTED on the head (item page header also affected by the switches, preview differs from real tiles, stale comments); comments: wants several PRs, the in-app progress icon, asks whether disabling progress makes sense, objects to removing the dynamic-colors menu entries, asks for a persistence test (`AccentColorPersistenceTest` style), flags uneven row heights. seadowg: CHANGES_REQUESTED (use the PR template), suggests a "Customize badges" long-press dialog. All open. remon1496: praise.

**Feedback on the PR:** none posted: every confirmed point was already raised above.

**Blast radius:** `Badges` and `ProgressBadge` are used by every grid tile and row and by `ItemHeader.kt` (the unintended consumer). `dynamicColorsMenuOption` was used only in `PlayersPager` and `ItemHeader`, both removed. Defaults are all true, so existing users see no change.

**Team only, per model:** *Claude:* [problem] header side effect (already raised); [problem] scope: menu removal, theme chooser redesign, landscape move bundled (already raised); [problem] no persistence test for the four badge keys (already raised); [minor] preview reads `LocalBadgeVisibility` for progress only; [minor] empty badge line on rows; [minor] stale comments (`InterfaceSection.kt:82`, `BufferIndicatorMenu.kt:17`, `ItemDetailsTest.kt:81`); [minor] unrelated restyle of the accent label. *GPT* (ok): [problem] `AccentColorSection.kt:76` one-time scroll may capture the default accent before the stored one arrives: **unproven** (not settled by reading). *OHF-Sage* (ok): [problem] scope: **confirmed, already raised by formatBCE**; [minor] preview: **confirmed, already raised**; [minor] docs describe the change ("replaced the top bar toggle"): **confirmed** (dashboard only).

</details>

<details><summary><a href="https://github.com/music-assistant/mobile-app/pull/1405">mobile-app#1405</a> Add connection screen (XL, almost ready, waiting for author, open maintainer point)</summary>

_Entry updated in the 11:00 UTC, Nov 26 run (incremental review of head 5e2dd1f)._

**For maintainers (07:43 UTC run):** MarvinSchenkel [explained](https://github.com/music-assistant/mobile-app/pull/1405#issuecomment-7185358555) to formatBCE that the repo is on the triage list and runs hourly (and on a tag), and the responder answered his `help` request. No code change, no new point for the author. Verdict and open points unchanged; the critical and the docs problem still wait on seadowg.

**For maintainers (22:43 UTC run):** seadowg [asked](https://github.com/music-assistant/mobile-app/pull/1405#issuecomment-7175690747) what makes Bot-MArley review before he re-requests one, and said repeated comments could get annoying; formatBCE [asked MarvinSchenkel](https://github.com/music-assistant/mobile-app/pull/1405#issuecomment-7175983117) whether it's set up at org level. The 21:48 review was posted by the previous run for the new commit d621b27 (a new commit triggers an incremental review). Not for the bot to answer; a maintainer may want to reply. Verdict and open points unchanged (the critical and the docs problem wait on seadowg).

By seadowg (COLLABORATOR). Adds a Connect screen that shows when the app is disconnected or signed out, and splits `SettingsScreen` into section files. The section split is faithful (every setting, gate and string key moved over). The navigation rule in `TopLevelNavRoot` is too broad: it redirects on every `Connected` state that isn't `Authenticated`, which includes the re-auth window after each reconnect or background resume.
Verdict: **not ready yet** (a confirmed critical); status: **waiting for author**.

**Human reviews:** [formatBCE](https://github.com/music-assistant/mobile-app/pull/1405#issuecomment-7142536191) (Team) requested changes on dda9d4e at 19:45Z: (1) the navigation rule redirects on every reconnect (blocking, same as the posted critical); (2) add a test that reconnects from a nested screen (blocking); (3) logs are unreachable while disconnected; (4) stale docs (`.claude/settings-screen.md`, `docs/app-documentation/app-settings.md` line 37) and two false comments in `TopLevelNavRoot`. 4 open, all waiting on seadowg. His earlier [glitch report](https://github.com/music-assistant/mobile-app/pull/1405#issuecomment-6999755470) is the same problem as item 1, so it counts as addressed. seadowg's `SectionCard` note was deferred. 4 open, 1 addressed.
formatBCE added on 11-25 that this is part of the fix for mobile-app#1403 (informational). **Hardware test:** not needed. **Backlog:** none linked.
**Feedback:** [review posted](https://github.com/music-assistant/mobile-app/pull/1405#pullrequestreview-6038652992) with the critical inline.

**Review per model (team only):**
- **[CRITICAL] confirmed** `TopLevelNavRoot.kt:147`: `else -> Connect` fires on `Connected` + `AwaitingAuth` (`SessionMachine.kt:285-306`, `ConnectionData.kt:28-34`); after re-auth the stack is cleared again to a new Main (`MultiBackStack` is a plain `remember`, `MainNavRoot.kt:222`). Found by Claude, GPT and OHF-Sage; the check found no guard. The old code redirected on `AuthProcessState.Failed` only.
- **[PROBLEM] confirmed** `.claude/settings-screen.md` (lines 14, 19, 39, 44-50, 209) is stale; the PR doesn't touch it.
- **[PROBLEM] confirmed** `ConnectScreen.kt`: no way to share logs or crash logs while disconnected (`MiscSettingsSection` is only reachable from Settings).
- OHF-Sage's "tests hide the regression" problem was folded into the critical (no test keeps a screen across a reconnect). GPT's and Claude's "Authenticated emission kicks the user out of Settings" (`TopLevelNavRoot.kt:139`, e.g. on `core_state_updated`) was rated minor: it already happened for auto-login sessions, and it wasn't checked or posted.

**Already raised by formatBCE:** the critical, the missing reconnect test, the log access and the stale docs and comments (items 1 to 4 of his comment). Nothing new to post.

**Minor / not posted:**
- Stale comments in `TopLevelNavRoot.kt:80-88, 125-126, 139, 154-155` and `SettingsScreen.kt:164, 236-239`.
- `TopLevelNavRoot.kt:139-145`: guard the redirect with "last is Connect" instead of "last !is Main".
- `ConnectScreen.kt:198-214` `Connecting` and `Reconnecting` branches are identical.
- `ConnectScreen.kt:118-123` the close icon reuses the all-caps "Exit app" button label as content description.
- `ConnectScreen.kt:78-110` moved code with a Java-style null check and the magic string `"webrtc"`.
- `SettingsScreen.kt` is still about 1000 lines and now holds composables that `ConnectScreen` and `ConnectionSettingsSection` import (two-way package dependency).
- `SectionCard` sets its own outer margin; the Sendspin title spacing is about 28 dp instead of 12 dp.
- `InterfaceSettingsSection` is a passthrough wrapper; the `onEnabledChange` rename is small churn; the About card now always shows.
**19:43 UTC run:** new head 973a602 is a rebase onto main; the PR's own diff is unchanged (same stat, only hunk offsets differ). Earlier findings and verdict carried over, nothing posted.

**21:43 UTC run (incremental, head d621b27):** [review posted](https://github.com/music-assistant/mobile-app/pull/1405#pullrequestreview-6065444341). Fixed: reconnect redirect (Reconnecting path), nested-screen reconnect test, logs on the Connect screen, `.claude/settings-screen.md`. Still open: **[CRITICAL] confirmed** `TopLevelNavRoot.kt:145`, `user == null` is true after Connecting -> Connected (resume after background teardown, failed send, server-hello timeout), so the stack resets to Connect then a new Main (regression vs main; the new test only covers Reconnecting). Suggested fix: redirect on `Failed`/`LoggedOut` only. **[PROBLEM] confirmed** `docs/app-documentation/app-settings.md` lines 3, 20-27, 37 still wrong. Rejected: stale `.claude/settings-screen.md` (updated in d621b27). Minor, not posted: stale comments `TopLevelNavRoot.kt:80-88,125`, `SettingsScreen.kt:165`; identical Connecting/Reconnecting branches `ConnectScreen.kt:195,204`; close icon reuses "EXIT APP" label `ConnectScreen.kt:127`; `"webrtc"` magic string; `SettingsScreen.kt` 1033 lines; typo in `ComposeTestRuleExt.kt:18`; duplicated logs wiring. Self-check: 2 confirmed, 1 rejected.

**Update, 09:43 UTC run:** only a new comment by the author (seadowg) suggesting the triage skip PRs where Bot-MArley is in `reviewers` and not in `requested_reviewers`, so it re-reviews only when asked. Not a review point; for a maintainer to consider. Verdict unchanged, still waiting on the author.

**Update, 11:00 UTC, Nov 26 run (incremental, head 5e2dd1f):** [review posted](https://github.com/music-assistant/mobile-app/pull/1405#pullrequestreview-6072816672). The delta (ba53c24, 70 changed lines) redirects to Connect on `LoggedOut`/`Failed` only (`TopLevelNavRoot.kt:146`), so the earlier **[CRITICAL]** (Connecting -> Connected resetting the stack) is **fixed**: no branch matches `NotStarted`/`InProgress`, no redirect loop, logout shows the login form on Connect. **[PROBLEM] confirmed, still open:** `docs/app-documentation/app-settings.md` lines 3, 5-14, 37 (also raised by formatBCE; Sage found it too). Verdict is now **almost ready**: only the docs point, which waits on seadowg. formatBCE's other items (nav rule, reconnect test, logs on Connect, `.claude/settings-screen.md`) are addressed in code, but he hasn't confirmed, so his point stays open.
- GPT **[CRITICAL] rejected**: `ConnectScreen.kt:122`, "Connect is the only back-stack entry and never consumes back, so Navigation3 pops it and crashes". Navigation3's `NavDisplay` only enables its back handler when the scene has a previous entry, so with `[Connect]` alone back is not consumed and the system default exits the app, like the old Settings `exitApp()`. Read from memory of the library, not proven in this repo: a maintainer may want a quick check on a device (a `BackHandler` calling `exitApp()` on Connect would make it explicit).
- GPT problem (Authenticated emission clears Settings, `TopLevelNavRoot.kt:140`): already decided minor earlier, unchanged by the delta. GPT/Sage problem "unrelated settings restructuring": kept minor (formatBCE reviewed the split without objecting).
- New minor, not posted: no UI test for the resume-from-background path (Connecting -> Connected without a user); test name `ConnectionErrorTest.kt:117` is ungrammatical; `.claude/architecture.md:477` still names `AccentColorSection`; `SettingsScreen.kt:229` comment about authentication is stale; `InterfaceSettingsSection` is a passthrough wrapper.
- seadowg (author, not a maintainer) commented `@Bot-MArley stop` at 10:19Z: the poller did not record a mute (stop is maintainers only), so the PR is not muted and the bot kept reviewing. A maintainer may want to answer him (he asked earlier to be reviewed only on request).
</details>

<details><summary><a href="https://github.com/music-assistant/mobile-app/pull/1417">mobile-app#1417</a> Report a silent device audio share as signal absent so the server autostops it (L, ready to merge, behind main)</summary>

_Entry written in the 07:43 UTC, Nov 26 run (full review of 5bfb2ff)._

**Summary:** By JavanPoirier (CONTRIBUTOR). A `SignalDetector` in sendspin-kmp reports `signal: absent` after 5 s of silent PCM and `present` when audio returns, so the server's line-sense autostop ends a forgotten device audio share. The router reports "Silence" for a server stop only after 50 s of absence. The detector runs for SPEC and RC1. Merges cleanly onto main (7 commits behind), CI green (compile, detekt, build). The ABI dump matches the code and no existing test was edited. Verdict **ready to merge**; status **needs maintainer attention** (a maintainer merges, the bot never approves mobile-app PRs by people).

**Human reviews:** formatBCE (Team) left three rounds of comments on Nov 23 (silence timing, both dialects, docs), all fixed by the author; his last comment says no further points and to merge after testing. The author reported manual testing on Nov 26. No open points, no formal review.

**Feedback posted:** [review on 5bfb2ff](https://github.com/music-assistant/mobile-app/pull/1417#pullrequestreview-6070249751) (no requested changes).

**Team only, per model:**
- Claude: no critical or problem. Blast radius is safe because `PlayerState.Connected.sourceSignal` has a default (`PlayerState.kt:15`), and every `AudioCapture` and `SourceStreamer` caller is unchanged.
- GPT: ok, no findings. OHF-Sage: ok, 2 minors (same as Claude's 2 and 3 below).
- Minor, not posted:
  - `SendspinPlayerImpl.kt:233-240` re-wraps the `SourceStreamer(...)` call without changing it (churn).
  - `SendspinPlayerImpl.kt:473-477` moves `sourceSupportFor` from private `Session` to the internal companion, which widens it; revert.
  - Stale docs: `PlayerState.kt:14` says the signal does not change while no stream runs, but `onReady` resets it on every reconnect; `.claude/architecture.md:615` still says `client/state` is sent only after clock convergence and on delay change.
  - Test gaps: no test for the reset to `Present` in `onReady`; no 32-bit input case in `SignalDetectorTest`.
  - `DeviceAudioRouter.kt:261` repeats the `Absent` check already implied by `longSilence`.

````
Thanks! Two small leftovers if you touch it again: the `SourceStreamer(...)` re-wrap and moving `sourceSupportFor` into the companion are not needed for this change, and `.claude/architecture.md` line 615 still lists when `client/state` is sent without the signal change.
````
</details>

<details><summary><a href="https://github.com/music-assistant/mobile-app/pull/1418">mobile-app#1418</a> Read device audio on a dedicated audio thread and bound the source send queue (M, ready to merge, behind main, mobile-app PRs by people are never auto-approved)</summary>

_Entry updated in the 08:44 UTC, Nov 26 run (head 60a0d66, a test-only commit: the earlier problem is fixed). Earlier: written in the 07:43 UTC run (full review of f7f3b0d)._

**Summary:** By JavanPoirier (CONTRIBUTOR). `PlaybackCapture.frames()` now reads on its own `URGENT_AUDIO` thread with a 4-block drop-oldest queue instead of a hidden 64-block `flowOn` buffer, which fixes the priority leak. `SourceStreamer`'s queue goes from 32 to 26 chunks. Merges cleanly onto main (7 commits behind), CI green. The capture lifecycle (thread, executor, `AudioRecord`) is released on cancel, stop and error, and errors reach the collector. One problem: the new stall test doesn't pin the new bound. Verdict **almost ready**; status **waiting for author**.

**Human reviews:** formatBCE (Team) commented on Nov 23 and 24 (drop `maxLatencyMs`, PCM wording, test leftovers), all fixed; his last comment says to verify, move out of draft and bring it. The author reported manual testing on Nov 26. No open points, no formal review.

**Feedback posted:** [review on f7f3b0d](https://github.com/music-assistant/mobile-app/pull/1418#pullrequestreview-6070270684) (one [PROBLEM] with an inline comment on `SendspinPlayerWireTest.kt:380`).

**Team only, per model:**
- Claude, **confirmed [PROBLEM]** [`SendspinPlayerWireTest.kt:380`](https://github.com/music-assistant/mobile-app/blob/f7f3b0d5f67ae4056a76b9242529afe24cf04b9c/sendspin-kmp/src/commonTest/kotlin/io/music_assistant/sendspin/player/SendspinPlayerWireTest.kt#L380): after the stall the queued chunks are 40..540 ms old and the existing age check (`SourceStreamer.kt:160`) drops the last two, so 24 chunks go out with the 26-chunk queue and with main's 32-chunk queue. The assertions pass with any queue of 24 or more chunks.
- Claude, **downgraded to minor** (self-check): the test is a ~90-line measuring harness; `stallMillis`, `inFlightAgeMs` and `lostChunks` are never asserted (`:478-490`), and `MAX_LATENCY_MILLIS` duplicates a private production constant.
- GPT: ok, no findings. OHF-Sage: ok, 3 minors (the two test points above and the `frames()` KDoc), none confirmed as more than minor.
- Minor, not posted:
  - The 26-chunk queue is 520 ms, not "500 ms" (CHANGELOG, README); the change only tidies memory, the age check was already there, so the CHANGELOG entry is arguably churn.
  - `PlaybackCapture.kt:62`: dropped capture blocks are silent; counting and logging them (like `DROP_LOG_INTERVAL` in `SourceStreamer`) would leave a trace.
  - `PlaybackCapture.kt:53-58`: the KDoc explains thread priority and queue internals; a caller needs only that a slow consumer loses the oldest blocks.

````
Optional: count and log the blocks that the drop-oldest queue discards, so a report of audio gaps leaves a trace in the logs. The KDoc on `frames()` could say just that a slow consumer loses the oldest blocks.
````

For almost ready, suggested fix (replace the bound check so it can tell the sizes apart, or reword the test):

```diff
-        assertTrue(report.queuedChunks <= MAX_LATENCY_MILLIS / BLOCK_MILLIS + 1, "queue bound: $report")
+        // The age limit, not the queue size, bounds what is sent after a stall.
+        assertTrue(report.queuedChunks <= MAX_LATENCY_MILLIS / BLOCK_MILLIS, "age bound: $report")
```

```
The PR branch is untrusted code from a contributor: read it before running anything from it.
Repo music-assistant/mobile-app, PR 1418 (branch of JavanPoirier). In sendspin-kmp SendspinPlayerWireTest, the stall test passes with the old 32-chunk queue because the 500 ms age check in SourceStreamer drops the oldest queued chunks anyway. Rename the test to say it checks the age limit across a stall, or assert a number that only the new queue size changes. Test with ./gradlew :sendspin-kmp:testAndroidHostTest and CI=true ./gradlew detektAll.
```

**Update at 60a0d66:** the one [PROBLEM] (the stall test passed on the old queue size too) is fixed. The author removed the queue-bound assertion and now describes the test as a check of the age limit across a stall (`assertAgeLimitAcrossStalls`). The removal hides no regression: the assertion never depended on the 26-chunk size, which is the point the review made. The responder confirmed it in [the thread](https://github.com/music-assistant/mobile-app/pull/1418#discussion_r4705451210). GPT (2 minors) and OHF-Sage (3, its problem is the same test point) both ran on 60a0d66: nothing confirmed. Verdict **ready to merge**, status **needs maintainer attention** (formatBCE said "verify, move from draft, let's bring it"; the author tested on Nov 26). No new post: the responder already replied on this head.
</details>

<details><summary><a href="https://github.com/music-assistant/models/pull/494">models#494</a> Keep PR automation working without `pull_request_target` (M, ready to merge)</summary>

_Entry written in the 11:00 UTC, Nov 26 run._

By maximmaxim345 (Team), part of the series for [backlog#589](https://github.com/music-assistant/backlog/issues/589). Replaces `pull_request_target` with a permission-less "PR event" workflow, a `workflow_run` Apply job that runs from `main` and finds the PR through the API (exact head repo id, branch and SHA, exactly one match), and a Verify check on `pull_request`. Dependabot auto-approve moves to `pull_request` as in aiosonos#213.
Verdict: **ready to merge**; status: **needs maintainer attention**. Not auto-approved (not a bot bump).

**Human reviews:** none yet. **Hardware test:** not needed. **Backlog:** #589 mentioned; no spec check (series item).
**Feedback:** [review posted](https://github.com/music-assistant/models/pull/494#pullrequestreview-6072821484) (looks good).

**Review per model (team only):** Claude: no critical or problem findings; security read of every job (no PR code with a token, no untrusted text in shell or expressions, no artifacts, no loop). GPT: ok, no findings. OHF-Sage: ok, no findings. `main` has no branch protection or rulesets, so no required check depends on the moved job.
**Minor / not posted:**
- `pr-event.yml:11`, `pr-labels.yaml:18`: labels and Verify for a first-time fork contributor wait until a maintainer approves the run.
- `pr-event.yml:9-20`: run name carries data nothing in models reads; no `branches: [main]` filter, so every PR event starts a run and an Apply run that finds nothing. Kept for consistency with the series.
</details>

<details><summary>[server#3611](https://github.com/music-assistant/server/pull/3611) `XL` · draft · not ready yet · waiting for author</summary>

_Entry written in the 19:44 UTC, Oct 29 run; draft note added in the 01:45 UTC, Nov 19 run._

**New (01:16 UTC, Nov 19):** OzGav (Team) [moved it to draft](https://github.com/music-assistant/server/pull/3611#issuecomment-6996653746), asking for the provider to move to the new community catalog (open point, waits on the author). Not re-reviewed (draft).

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

<details><summary><a href="https://github.com/music-assistant/server/pull/4050">server#4050</a> Add web broadcast provider (XL, almost ready, open maintainer point, 🔴 10d)</summary>

_Entry updated in the 08:44 UTC, Nov 26 run (incremental review of d47758e: the earlier problem is fixed). Earlier: written in the 06:48 UTC, Nov 26 run (head 57854b5, full review)._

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

<details><summary><a href="https://github.com/music-assistant/server/pull/5928">server#5928</a> Cast dashboard support for the MilkDrop visualizer (L, almost ready, needs maintainer attention)</summary>

_Entry written in the 22:45 UTC, Nov 18 run._

New head 1d231ab only merges `dev` in: the PR diff is identical to the last review (f2e486c). The merged tree still fits: no caller, signature or event this PR uses changed on `dev`. Cast dashboards get the MilkDrop visualizer with the caster's preferences, through a viewer_key that rotates on every show. No criticals or problems. GPT's critical (forced Chromecast relaunch clears the new key) is confirmed again, as a minor. Badges: behind dev (3), open maintainer point. Not ready to merge because of OzGav's moot open thread and ❓ the hardware question.

**Human reviews:** OzGav (Team), COMMENTED on b709a078. His point on [clearing `_last_report` in `unload()`](https://github.com/music-assistant/server/pull/5928#discussion_r3921625958) is open and waits on a maintainer. The author [replied again on Nov 16](https://github.com/music-assistant/server/pull/5928#discussion_r4586816578) that the attribute no longer exists, which holds in this head, so it only needs acknowledging. The author's own replies cover Copilot's earlier points (all fixed or accepted). No approvals. 0 Team points addressed.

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

<details><summary><a href="https://github.com/music-assistant/server/pull/7941">server#7941</a> squeezelite: show the current title and cover of a live stream on the player (M, not ready yet, waiting for author)</summary>

_Entry written in the 22:45 UTC, Nov 18 run._

**Update (23:45 UTC, Nov 18 run):** moved to draft by the critical-review gate at 23:09 UTC (unresolved [CRITICAL] conversation); drafts aren't re-reviewed until they come back out.

New PR by first-time contributor @PeterPablo (head `7da873b`, 3 behind dev, badges: `merge conflict`, `behind dev`). It copies the live title, artist and cover of a radio stream from the queue into the Squeezebox client's media through `SlimClient.update_metadata()`, with the cover proxied over http from the stream server at 160 px. A SqueezePlay won't fetch https artwork. **Critical:** the sync hangs off `update_attributes()`, which steady playback never reaches (heartbeats return early), so a new ICY title only shows after an unrelated player event. CI green (lint, test). No schema changes. squeezelite is excluded from auto-approval, and the author is a first-time contributor.
**Merge conflict** with #7934 (a2abfe6, repeat/shuffle on Squeezebox, merged today). Only import lines collide: `REPEATMODE_BY_LMS_VALUE` vs `PLAYER_ARTWORK_about 412 KB (412449 bytes), under the 450 KB mark.` and `PlayerQueue` vs `QueueItem`/`StreamMetadata` in `player.py`, and `REPEATMODE_MAP` vs `PLAYER_ARTWORK_about 412 KB (412449 bytes), under the 450 KB mark.` in `test_player.py`. Keep both sides. #7934 also added `on_queue_updated()` and `_active_queue()`, which the rebased fix can use.
**Hardware:** needed (player provider) and not confirmed. The body describes measuring a Squeezebox Radio (fw 7.7.3) ignoring https covers and says they run it locally, but it never says this change was run on the device. Asked, with the DEV app sentence (pr-7941).
Related open aioslimproto PRs by the same author: #622 (mute through gain), #624 (gain after power-on), #626 (host-set alarm). They are separate features, and this PR needs none of them (`update_metadata` is already in aioslimproto 3.6.5/3.6.6).

**Human reviews:** none yet. No open points.

**Feedback on the PR:** https://github.com/music-assistant/server/pull/7941#pullrequestreview-5966539458. The hardware question is posted as a separate reply. No responder activity.

**Review per model (team only)**

Claude:
- [CRITICAL] [player.py:293](https://github.com/music-assistant/server/blob/7da873b680a3aa4e9c02c2091633ddc3503ba882/music_assistant/providers/squeezelite/player.py#L293): `_sync_live_stream_metadata()` only runs from `update_attributes()`, and `handle_slim_event()` returns before it on heartbeats ([L271-274](https://github.com/music-assistant/server/blob/7da873b680a3aa4e9c02c2091633ddc3503ba882/music_assistant/providers/squeezelite/player.py#L271-L274)). ICY updates call `player_queues.signal_update()` -> `trigger_player_update()`, which fires `on_player_media_updated()` ([L132](https://github.com/music-assistant/server/blob/7da873b680a3aa4e9c02c2091633ddc3503ba882/music_assistant/providers/squeezelite/player.py#L132)), but the PR doesn't use that hook. The tests call `update_attributes()` directly. Posted.
- minor [player.py:354](https://github.com/music-assistant/server/blob/7da873b680a3aa4e9c02c2091633ddc3503ba882/music_assistant/providers/squeezelite/player.py#L354): the guard checks `client.current_media`, while `update_metadata()` writes `_buffering_media or _current_media` (aioslimproto client.py:746). That only matters during a gapless handoff after a finite stream with live metadata, which is rare.
- minor [player.py:369](https://github.com/music-assistant/server/blob/7da873b680a3aa4e9c02c2091633ddc3503ba882/music_assistant/providers/squeezelite/player.py#L369): at stream start, `_report_delivered_format()` (dev player.py:603) sends its own full replacement built from the old metadata, right after the live one. The title flips back once and is then re-sent on the next update event.
- minor [player.py:337](https://github.com/music-assistant/server/blob/7da873b680a3aa4e9c02c2091633ddc3503ba882/music_assistant/providers/squeezelite/player.py#L337): the private-method docstrings run to several paragraphs, and one has a `:param` list.

GPT (gpt-6.1-sol, ok):
- critical L293, heartbeats skip the sync: **confirmed**, same as the Claude critical.
- critical L352, update_metadata targets the buffering media: **confirmed mechanism, downgraded to minor**. It needs a buffered next stream while the live item is still current, and radios don't end, so it's narrow.
- minor L337, docstrings: **confirmed**.

OHF-Sage (ok):
- problem L350, reads queue/audio_analysis on every refresh instead of using `on_player_media_updated()`: **confirmed**, merged into the critical. The cited standard (event-driven, not piggybacking on refresh) applies.
- problem L371, reuse `helpers/images.player_image_url()`: **rejected**. That helper only rewrites URLs that are already imageproxy URLs. A station's remote https cover stays https, and proxying it is exactly what the PR needs.
- minor L338, docstrings and long comments: **confirmed**, same as the GPT minor.
- problem, PR description too long (cites AI_POLICY): **rejected**. It isn't a code finding, and the policy text couldn't be checked from this session.

Ready-to-post minor comments:
```
The update goes to the stream the player requested last (`_buffering_media` before `_current_media` in aioslimproto), but this guard checks `current_media`. During a gapless handoff, the live title of the item that's ending could land on the next item. Consider skipping the update while `self.client.next_media` is set or a new stream is buffering.
```
```
At stream start, this update and `_report_delivered_format()` each send a full replacement built from the same old metadata. The second one briefly brings back the old title until the next update re-sends the live one. Merging both into one update, or building the format update from the live metadata, would avoid the flicker.
```
```
Private-method docstrings should be a single caller-facing line, without `:param` lists. The device measurement fits in a short comment above the URL choice.
```

**Hardware:** asked on the PR ([comment](https://github.com/music-assistant/server/pull/7941#issuecomment-6994094224)). The `[CRITICAL]` inline thread may make the critical-review gate move it to draft.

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

<details><summary><a href="https://github.com/music-assistant/server/pull/8021">server#8021</a> Show the codec and bitrate on squeezelite players (S, almost ready, needs maintainer attention)</summary>

_Entry written in the 14:30 UTC, Nov 23 run (head 450d3d5)._

By lawrence-jeff. Adds the source codec and bitrate to the metadata `SqueezelitePlayer._report_delivered_format` sends, so JiveLite and Squeezebox Now Playing fill all four quality fields. Small and correct against aioslimproto 3.6.8; checks green; hardware confirmed by the author (JiveLite/piCorePlayer and a Squeezebox Radio, with photos). Open design question from marcelveldt: the line mixes the source format (codec, bitrate) with the output format (rate, bit depth).
Verdict: **almost ready**; status: **needs maintainer attention**.

**Human reviews:** marcelveldt (Team): COMMENTED on 450d3d5, [inline at player.py:650](https://github.com/music-assistant/server/pull/8021#discussion_r4649555887). The author replied ([reply](https://github.com/music-assistant/server/pull/8021#discussion_r4650049473)) and is open to whatever; **open, waiting on marcelveldt**. 0 addressed.
**Hardware test:** confirmed by the author in the PR body (JiveLite/piCorePlayer, Squeezebox Radio).
**Feedback:** none posted this run.

**Review per model:**
**Claude:** problem `player.py:650-658`: mixed formats: **already raised by @marcelveldt** (not posted again). **GPT (ok):** none. **OHF-Sage (ok):** none.

**Minor / not posted:**
- `player.py:650` comment: if the code switches to the delivered format, update the comment (`If this switches to the delivered format, please update this comment to match.`)
- `tests/providers/squeezelite/test_player.py:932` comment could be shorter.

No post this run: the only finding is marcelveldt's open point.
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

<details><summary><a href="https://github.com/music-assistant/server/pull/8068">server#8068</a> Credit plays and progress to the user who added the item to the queue (L, ready to merge, needs maintainer attention)</summary>

_Entry written in the 07:43 UTC, Nov 25 run (verdict and human reviews; the review of f7b56dd stands)._

By fmunkes. Each queue item records the user who added it (`QueueItem.userid`, from models#490), so progress reports, `mark_item_played`, album credit, playback speed, the source check and favorites follow that user. Autoplay and the dynamic pool count for the queue owner; ADD and NEXT no longer change the owner; old cached queues fall back to the queue owner. `API_SCHEMA_VERSION` 125 to 126 is right. Merges cleanly, up to date with dev. Schema: sets 126, no collision.
Verdict: **ready to merge**. Status: **needs maintainer attention** since 07:17 UTC (MarvinSchenkel asked for a recheck at 07:00, and the [responder confirmed](https://github.com/music-assistant/server/pull/8068#issuecomment-7155703585) that the one requested change is fixed). A maintainer approves it (core queue code, L, so no auto-approval, and no Team approval of this head yet). Hardware test: not needed.

**Human reviews:** no Team review of this head. Copilot's four inline findings: stream authorization and the malformed cached item were **fixed** in bda3df2; the album credit and dynamic-queue attribution points were answered by the author (a Team member) as out of scope and not made worse by this PR, so they are **waived by @fmunkes** ([1](https://github.com/music-assistant/server/pull/8068#discussion_r4660151592), [2](https://github.com/music-assistant/server/pull/8068#discussion_r4660151991)). 0 open points.
**Feedback:** [review on f7b56dd](https://github.com/music-assistant/server/pull/8068#pullrequestreview-6023800174). Nothing new posted.

**Review per model (team only)**
- Claude: [problem] the models pin `1.1.249` had no `QueueItem.userid` (lint and pytest failed): **fixed**. Dev now pins `music-assistant-models==1.1.251`, so the PR no longer changes `pyproject.toml` or `requirements_all.txt`; lint, pytest (3 shards) and CodeQL pass on 0abaa3f.
- GPT (ok, f7b56dd): no findings. OHF-Sage (ok, f7b56dd): problem on dynamic queues (`queue_loader.py:1438`, user B's add credited to A): **confirmed as a limit, not a regression**, already raised by Copilot and waived by the author as a follow-up. Minor: the rewritten comment at `queue_loader.py:739` no longer says whose sources it means.
- **Open question for a maintainer:** the GPT and OHF-Sage results are for f7b56dd; the two later heads (9c99463, 0abaa3f) only merge dev in and the PR's own diff is unchanged, so I carried them over and did not run them again.

**Minor / not posted:** `queue_loader.py:739` comment wording; the dynamic-queue limit above (author's follow-up).
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8083">server#8083</a> Replace a Sendspin next track that was already sent without a restart (L, approve requested, not ready yet, needs maintainer attention)</summary>

**Update (18:43 UTC, Nov 24 run):** by maximmaxim345. Cut logic checked sound; fallbacks covered by tests. The head already carries the bot's [review](https://github.com/music-assistant/server/pull/8083#pullrequestreview-6044452873). Still open: the earlier [CRITICAL] at `playback.py:1258` (`clear_from` sent without knowing every client honours `from_timestamp`). The author says it is intentional (cut only runs with "Allow legacy clients" off, tested on ESPHome sendspin-cpp 0.10.0 and sendspin-cli 1.0.1); it needs a maintainer decision, so it is not approved despite the approve request.

_Entry written in the 18:43 UTC, Nov 24 run._

**Human reviews:** none besides the author. 1 open bot point (waiting on a maintainer), 2 addressed.
**Blast radius:** `fade_pending` (`streams/audio.py:3712`) is read-only, one caller (`sendspin/playback.py:481`); zeroconf mock returns a done future, safe for single and double await. **Schema:** no change (API 125, DB 74). aiosendspin 11.0.0 consistent in manifest and requirements_all.txt.
**Review per model:** Claude: minor `sendspin/player.py:692,817` source autostart setting shown for old line-in firmware that never sends `signal`. GPT ok, none. OHF-Sage ok: minor, duplicated `_goodbyes_sent` in `tests/integration/conftest.py:98`.
`needs maintainer approval`: dependency bump and the open critical.
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8084">server#8084</a> Allow moving the buffered next track on Sendspin players (L, almost ready, needs maintainer attention, needs maintainer approval: core queue/stream code plus sendspin, stacked on #8083)</summary>

_Entry written in the 14:44 UTC, Nov 25 run (responder review of 60773c4 reused)._

By maximmaxim345 (Team). Sendspin players can drop an already-sent next track and play another in its place until 5 s before it starts; the queue publishes `last_locked_index` (frontend#3326 reads it). The PR's base is the branch of **server#8083**, so it can't reach dev first. No critical or problem findings, no schema change.
Verdict: **almost ready**, only because the hardware rule isn't clearly met (see below). Otherwise ready; it needs a maintainer's approval (core code plus Sendspin; the author may comment `@Bot-MArley approve` if a server admin).

**Question for a maintainer:** the PR changes a player provider and says it was tested with sendspin-cli 1.0.1 and aiosendspin scripts. Does that count as real hardware (no physical speaker is named)? I didn't ask the author, since they said how they tested.
**Human reviews:** none. 0 open points. **Spec:** no backlog item linked (Sendspin/backlog#82 is outside the board).
**Feedback:** [review](https://github.com/music-assistant/server/pull/8084#pullrequestreview-6059246090), no requested changes, posted by the responder after MarvinSchenkel's `review again`.

**Claude (responder):** no critical or problem. Minor: the last item's delete shows Remove but is ignored; the next item stays replaceable without a lock timer when its duration is unknown.
**GPT (ok, 2):** both criticals (pause doesn't move the lock timer; a pause-time edit isn't pushed to the player) **rejected** by the responder after reading the code. **OHF-Sage (ok, 0):** none.
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8097">server#8097</a> [Backport to stable] 2.10.14 (S, not ready yet, waiting for author)</summary>

_Entry written in the 08:44 UTC, Nov 24 run._

- **Summary:** automated backport of #7994 (HEOS: call `get_groups()` after a controller reconnect) to stable, with a 104-line test. The production change is fine on stable (pyheos 1.0.6 has `get_groups()` and refreshes groups on reconnect only when loaded). The test is not: it sets `mass.players.iter_protocols`, which exists only on dev.
- **Human reviews:** none.
- **Posted:** [review](https://github.com/music-assistant/server/pull/8097#pullrequestreview-6036158479) (COMMENT) with one inline `[CRITICAL]`.
- **Hardware test:** the PR changes a player provider (HEOS). Not asked: the PR is an automated backport by a bot, and the original PR is handled in server#7994. ❓ Maintainer decides.
- **Per model:**
  - Claude: critical, confirmed by the self-check: the test fails on stable ([test_provider.py:114](https://github.com/music-assistant/server/blob/cdfa53eea05a5855f0dba79ceb356eb3c601d4d1/tests/providers/heos/test_provider.py#L114); stable handler iterates `all_players`, `provider.py:211`). Blast radius: safe because pyheos refreshes the group cache before GROUPS_CHANGED (pyheos 1.0.6 `heos.py:259-264`). No schema change.
  - GPT (ok): problem, same point as the Claude critical, counted once.
  - OHF-Sage (ok): no findings.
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

<details><summary><a href="https://github.com/music-assistant/server/pull/8136">server#8136</a> Spotify: halve the requests for opening and playing albums (M, ready to merge, needs maintainer attention, behind dev, needs maintainer approval: spotify provider, `@Bot-MArley approve` lifts it)</summary>

Opening or playing a Spotify album now costs one request instead of two: the tracks come from the album object (first 50), and only longer albums fetch the rest. The one problem from the responder's full review of 4ffa96e (an extra `get_album` per `get_album_tracks` call) is fixed on 76e98e6: [`get_album_tracks`](https://github.com/music-assistant/server/blob/76e98e662b472cc312750c2589dc53ffc7742605/music_assistant/providers/spotify/provider.py#L835) keeps its year cache and signature, and the shared request goes through the 120 s `_get_album_data`. Requests never exceed dev's, nothing walks the catalogue, the throttler is untouched. Merges cleanly onto dev (4 behind), CI green. Not approved by the bot: Spotify is excluded from auto-approval; the author is a server admin and can comment `@Bot-MArley approve`.

_Entry written in the 10:43 UTC, Nov 25 run._

**Human reviews:** MarvinSchenkel (author) commented on 76e98e6; no open points. **Hardware test:** not needed. **Schema:** no change. **Backlog:** none linked (related support#7192).
**Review per model:**
- Claude (incremental 4ffa96e..76e98e6): earlier problem fixed. Pagination (offset 50, `total`, absolute offsets) has no gaps or duplicates; request count for n>50 tracks is 1+ceil((n-50)/50), same as dev. Blast radius safe because the cache key and return shape are unchanged (provider.py:835-836). Minor: [test_cached_listings.py:86-117](https://github.com/music-assistant/server/blob/76e98e662b472cc312750c2589dc53ffc7742605/tests/providers/spotify/test_cached_listings.py#L86) no test guards that `get_album_tracks` never calls `get_album`. The tests changed only their endpoint expectations; no regression hidden.
- GPT (ok): no findings. OHF-Sage (ok): no findings.
- Unread: `get_provider_item` in the media base controller (request count is the same or lower either way).

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8142">server#8142</a> Keep the position and playing state steady while an announcement plays (XL, ready to merge, needs maintainer attention, hardware test confirmed)</summary>

_Entry updated in the 08:44 UTC, Nov 26 run (head 362d0f2: base branch merged in, own diff identical to b4a2139; findings and verdict kept; GPT and OHF-Sage reran on the new head). Earlier: written in the 13:10 UTC, Nov 25 run._

By acuntex (CONTRIBUTOR), follow-up to #7847. Holds the queue's resume position during an announcement, publishes `playing` for a held queue, and keeps the Sendspin track and speed steady. No schema bump or migration is needed (`API_SCHEMA_VERSION` 125 on both, nothing stored). No confirmed critical or problem findings. Hardware test confirmed: the author [says](https://github.com/music-assistant/server/pull/8142#issuecomment-7163295934) it ran a build of this branch with a Sendspin group of a Google Nest Hub 2 and an LG TV with Takt. CI: tests green; the PR Checks "Verify" job failed at its report step (cause not visible in the log, the bot comment says title and description are fine).
Verdict: **ready to merge**. Not auto-approved: it is XL and touches core code (`player_queues`, `sendspin`), so a maintainer approves it (`needs maintainer approval`). The bot answered the author's hardware reply in the conversation.

**Human reviews:** none. 0 open points.
**Spec:** no backlog item linked.
**Feedback:** [review](https://github.com/music-assistant/server/pull/8142#pullrequestreview-6057999102), no requested changes, hardware question.

**Claude:** no critical or problem findings after the self-check. Downgraded to minor (not posted): (1) [controller.py:3876](https://github.com/music-assistant/server/blob/b4a213966d5c4026a2ada8f162af506d74a9ef13/music_assistant/controllers/player_queues/controller.py#L3876) the restore's resume waits on the published state, which the hold forces to PLAYING, so on a slow device (Cast, Sonos, AirPlay) the player can briefly show playing, idle, playing at the end of the clip; fix: wait on `ATTR_DEVICE_PLAYBACK_STATE` there (also GPT's problem 1). (2) [sendspin/playback.py:1519](https://github.com/music-assistant/server/blob/b4a213966d5c4026a2ada8f162af506d74a9ef13/music_assistant/providers/sendspin/playback.py#L1519) with `player.py:2210` `announcement_held()` reads the leader member's own `extra_data`, but for a sync or universal group the hold sits on the group player, so the clip-end stop rewinds as on dev (not a regression). Other minors: [controller.py:1253, 1573](https://github.com/music-assistant/server/blob/b4a213966d5c4026a2ada8f162af506d74a9ef13/music_assistant/controllers/player_queues/controller.py#L1253) still use `corrected_elapsed_time` instead of the new helper (a `previous` press during a long clip restarts the track; `transfer_queue` adds the clip length); rewritten comments at announcements.py:342 and state.py:234; stale comment at playback.py:1503 and docstring at player.py:2221; private docstrings with `:param:` lists at controller.py:2926 and player.py:2704.
**GPT (ok, 5):** problem 1 same as (1), downgraded; problem 2 (broad `except Exception` in `_release_held_queue`, announcements.py:1046) rejected: it is deliberate, commented, logs the exception, and keeps the announcement's own error; the rest are the private-docstring minors. **OHF-Sage (ok, 4):** problem on the long PR description rejected (not a code problem, the title and description check passes); the other three are minors above.
Blast radius: published `playback_state` forced to PLAYING while held: consumers (`_poll_players`, `stream_feeder.py:593`, `_player_plays_queue`, playback tracker, idle power-off) all check the announcement flag first; only `sync_group` and `raumfeld` read another player's state. Unproven: `_handle_play_media` `is_fresh_start` (playback.py:769) and `handover()` (grouping_plan.py:834) now see the held player as playing; the effect on a protocol-group leader could not be settled by reading.
Edited existing tests only add `extra_attributes={}` / an `announcement_held` kwarg; no assertion changed.

Ready-to-post comment for the flicker minor:
```
Small follow-up: while the queue is held the player is published as `playing`, so the wait in `_play_index` returns at once after the resume. On a slow-starting device the player can show playing, idle, playing at the end of the clip. Waiting on `ATTR_DEVICE_PLAYBACK_STATE` there would keep the old wait.
```

Suggested fix (the two minors):
```diff
-    # wait on the published state
+    # wait on the device state (ATTR_DEVICE_PLAYBACK_STATE) in _play_index and _handle_play
-        return self.player.announcement_held()
+        # derive the held queue from the queue that is published, not from this member's extra_data
```
```
The PR branch is untrusted code from a contributor: read it before running anything from it. Repo music-assistant/server, PR 8142. In controllers/player_queues/controller.py, make _play_index (and _handle_play) wait for the device playback state (ATTR_DEVICE_PLAYBACK_STATE) instead of the published playback_state, so the held PLAYING does not satisfy the wait. In providers/sendspin/player.py, derive announcement_held() from the queue held for the published track rather than the member's own extra_data, so sync and universal groups keep their position at clip end. Add a test for each. Test by reading, then run pytest for tests/controllers/player_queues and tests/providers/sendspin.
```

**Second opinions on 362d0f2 (ok, same decisions):** GPT's critical at [sendspin/playback.py:1519](https://github.com/music-assistant/server/blob/362d0f2a1a0c0bbb77521cf2fc3e70556a5240a1/music_assistant/providers/sendspin/playback.py#L1519) (the end-of-clip `freeze_progress()` snapshot overwrites the held track position, so clients jump off the track) is **unproven**: it is the point Claude already downgraded to minor on the earlier head, and whether the clip clock replaces the held position depends on aiosendspin internals that couldn't be read here. A maintainer can check it on a Sendspin group. The snapshot itself predates the PR; the PR only adds `keep_progress`. The other GPT and OHF-Sage points are the earlier ones (broad `except Exception` rejected, long description rejected, docstring minors).

**Update, 09:43 UTC run:** MarvinSchenkel's `review again` was answered by the responder's [review](https://github.com/music-assistant/server/pull/8142#pullrequestreview-6071466076) on the current head (no confirmed findings). Verdict unchanged: ready to merge.
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8143">server#8143</a> Keep a Spotify Connect player paused in place instead of stopping it (XL, ready to merge, needs maintainer attention, hardware test confirmed, CI: pytest 2/3 running, needs maintainer approval: first-time contributor, XL, core code)</summary>

_Entry written in the 17:44 UTC, Nov 25 run (head 6824ed0, incremental review of the two commits since 8531bbf)._

By LewisSmallwood (FIRST_TIME_CONTRIBUTOR). A Spotify Connect pause on Soloist holds the stream and pauses the player in place; at the core pause timeout a watcher in the `player_queues` controller now only stops the player (`cmd_stop`) and leaves the Spotify session in place, like dev. The earlier problem (the timeout released the session) is **fixed**: `_watch_source_pause` (`controller.py:3604-3637`) no longer calls `deselect_source`, and a test covers it. No schema constant changes. Usage policy: nothing to flag. Overlaps with #8144 (same file).
Verdict: **ready to merge** (no requested changes). Not auto-approved: first-time contributor, XL, core code, so another maintainer approves it. One of the three CI shards was still running at 17:55 UTC.

**Human reviews:** none. 0 open points. **Spec:** no backlog item linked.
**Hardware:** confirmed in the author's [comment](https://github.com/music-assistant/server/pull/8143#issuecomment-7164555629): a real Apple HomeView over AirPlay, together with #8144.
**Feedback:** [review on 45195f7](https://github.com/music-assistant/server/pull/8143#pullrequestreview-6058845962) with the one problem; the responder confirmed the fix in [the thread](https://github.com/music-assistant/server/pull/8143#discussion_r4697176569) and in a [recheck](https://github.com/music-assistant/server/pull/8143#issuecomment-7167913988). Nothing new posted: only minors remain.

**Blast radius (verified):** the watcher can fire for any live source (airplay_receiver, vban, yandex_ynison, sendspin, ariacast) on a player that sits paused for the pause timeout; it now gets the same `cmd_stop` as a user's Stop, which never ends the source session (`playback.py:863-912`), and several providers already call it themselves.

**Team only, per model:**
- Claude: no critical or problem. Minor: `soloist/README.md:81-82` line much longer than the paragraph; `SCENARIOS.md:2653-2655` PAUSE-15 uses full test paths while the neighbours use `file.py::test`; `controller.py:3606-3610` private docstring explains internals. Plus the nine minors of the earlier review.
- GPT (ok): problem at [`controller.py:3626`](https://github.com/music-assistant/server/blob/6824ed07e02b93f9b1140f5e7c3df686fbd066e3/music_assistant/controllers/player_queues/controller.py#L3626) (the live-source watcher lacks the `_has_waiting_start` guard): **downgraded to minor**, it needs a speaker paused while a power-on start waits longer than the timeout. Problem at [`provider.py:1231`](https://github.com/music-assistant/server/blob/6824ed07e02b93f9b1140f5e7c3df686fbd066e3/music_assistant/providers/spotify_connect/provider.py#L1231) (`pause_requested_at` stays set when a pause arrives during a hold): **downgraded to minor**, the worst case is the player pausing at once on a track-change pause within 5 s. Minor: stale comment at `provider.py:1506`, confirmed, not posted.
- OHF-Sage (ok): two problems (the plugin calls the output protocol's `pause()` directly; the 20 ms pacer poll) **rejected**: design preferences with no failing scenario, and the pause path was already reviewed on the earlier head. Minors (watcher placement in the queue controller, PAUSE-14 contradicting PAUSE-15, unrelated reformat of `-readrate` args) confirmed as minor, not posted.

Ready-to-post comment for the minor items:
```
[!NOTE]
This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Optional: PAUSE-14 in SCENARIOS.md still says a Spotify source paused on the speaker is not stopped, which now contradicts PAUSE-15. The `-readrate` argument reformat in streams/audio.py and the reworded docstring in test_get_media_stream.py are unrelated to this change.
```

**06:48 UTC run, Nov 26 (comments only, head unchanged):** MarvinSchenkel's new comment is a `@Bot-MArley recheck` command, not an open point. The responder's [recheck](https://github.com/music-assistant/server/pull/8143#issuecomment-7184190695) found everything fixed (only a test-name commit since the last one). Verdict stays ready to merge; no auto-approval (first-time contributor, XL, core code).
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8144">server#8144</a> Keep Spotify Connect's playback timer position in sync on AirPlay (XL, ready to merge, needs maintainer attention, hardware test confirmed, needs maintainer approval: first-time contributor, XL, airplay)</summary>

_Entry written in the 13:43 UTC, Nov 25 run (reviewed at 5ad542f; the later head 8a4ccdc only extracts `_handle_connection_lost` in spotify_connect/provider.py, so the findings carry over)._

By LewisSmallwood (FIRST_TIME_CONTRIBUTOR). New no-op hook `PlayerProtocol.resync_live_source()`; AirPlay implements it with `AirPlayStreamSession.resync_live()` (flush members, restart ffmpeg, warm START at Spotify's position, retry once, stop on a second failure, ffmpeg restored on cancel); Spotify Connect calls it on source select, seek, position jump and resume. Receiver scrubbing is sent on as a seek (needs airplay-cli#133, not released, Dockerfile pin `v0.5.17` unchanged: nothing breaks before). No schema bump needed (all constants unchanged). Usage policy: nothing to flag. Overlaps with #8143 (same author, same file and problem at another layer).
Verdict: **ready to merge**. Not auto-approved: first-time contributor, XL, airplay. Hardware: the body reports results on a real HomeView over AirPlay (I counted that as confirmed; groups and non-Apple/RAOP receivers were not mentioned).
Note: the PR Checks bot asked for the AI Policy checkbox to be ticked in the description (bot comment, not repeated in the review).

**Human reviews:** none. 0 open points. **Spec:** no backlog item linked.
**Feedback:** [review](https://github.com/music-assistant/server/pull/8144#pullrequestreview-6058924110), no requested changes.

**Claude:** no critical or problem. Blast radius: the hook is defined at player_protocol.py:743, overridden only at airplay/player.py:766 and called only at spotify_connect/provider.py:1567 where any result but `False` ends the loop; the base returns None (player_protocol.py:757) and `resync_live` returns None for non-AUDIO_SOURCE (stream_session.py:398). Minors: (1) [stream_session.py:1734](https://github.com/music-assistant/server/blob/5ad542f3182323d7f219cedaebf5013f6ddc4258/music_assistant/providers/airplay/stream_session.py#L1734) `_wait_for_live_anchor` counts the base start lead as cold lead when a member reports no warm lead (`warm_lead_ms` 0), so every start/seek there sleeps 0.4-0.5 s and re-flushes once more; tests only use `warm_lead_ms=600`. (2) `LIVE_ANCHOR_SLACK_MS` (stream_session.py:49) belongs in constants.py with the other timing constants. (3) multi-line/param docstrings on private methods (`_resync_live_once`, `_wait_for_live_anchor`, `_set_play_state`, `_resync_player`). (4) weak tests: the fake `_create_task` swallows `task_id`/`abort_existing` and `cancel_task` is a MagicMock (test_backend_contract.py:172, 1490, 1676). Edited existing tests only adapt to the new calls.
**GPT (ok, 1):** critical (retry uses the position from before the first attempt, [stream_session.py:421](https://github.com/music-assistant/server/blob/5ad542f3182323d7f219cedaebf5013f6ddc4258/music_assistant/providers/airplay/stream_session.py#L421)) **downgraded to minor**: true that `_resync_live_once` rebinds `position_ms` locally (`+= waited_ms`, :1680) so the retry starts from the original value, but it only matters when the first attempt fails after its cold-lead wait, a rare path, and the result is a one-off offset of at most the cold lead until the next seek; the fix is to take a fresh position per attempt.
**OHF-Sage (ok, 4):** broad `except Exception` in `resync_live` (:417, :423): rejected as a problem, deliberate and commented, the repo does the same for raw provider calls, and `CancelledError` is re-raised. Debounce with `asyncio.sleep` and a 50 ms poll loop in `_resync_player` (provider.py:1555): style preference, minor. Sync group not forwarding `resync_live_source` (provider.py:1564): a limitation, not proven to matter (the group's output protocol is its own and AirPlay members are driven by the group stream, which I could not settle by reading), minor, listed as unproven. Docstrings: minor (3).

Ready-to-post comment for the retry position:
```
Small point: `resync_live` passes the same `position_ms` to the retry, but the first attempt may already have waited out the cold lead while the source kept feeding. If the first attempt fails after that wait, the retry anchors that much behind Spotify. Reading the position again (the `get_position` callable) before each attempt would avoid it.
```
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8154">server#8154</a> Load dev providers from several folders (M, ready to merge, needs maintainer attention, needs maintainer approval: core code)</summary>

_Entry written in the 18:43 UTC, Nov 25 run._ Head 691e6f8.

By jgruber (CONTRIBUTOR). `--dev-providers-dir` can be repeated, first folder wins on a domain clash, de-duplicated paths, tests and `DEVELOPMENT.md` updated. Dev mode only, no new trust boundary, no stored data, no schema bump (API 125, DB 74 unchanged). No critical or problem findings. Not auto-approved: it changes core code (`__main__.py`, `mass.py`, `community_catalog/loader.py`, `testing.py`).

**Human reviews:** none. 0 open points.
**Feedback:** [review](https://github.com/music-assistant/server/pull/8154#pullrequestreview-6063294049), no requested changes.

**Review per model (team only):**
- Sage problem (`loader.py:162`, `loaded_at` repeats the `taken` collision check): downgraded to minor (behaviour correct, a shared dict would merge both checks). Sage problem (long PR description): downgraded to minor, no standard covers it; only its factual errors matter (says no `uv`, names `CommunityCatalogLoader` and `requirements.txt`).
- Claude minor: `full_mass_context` keeps two overlapping params with a history-style docstring (`testing.py:50-71`); `dev_providers_paths: Sequence[str]` accepts a plain `str` (`mass.py:296`); no test for the flag twice or the de-dup (`__main__.py:273-279`); three-line comment in `loader.py:155-161`; overlapping folders log a confusing message. GPT: ok, none.


</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8166">server#8166</a> Fetch Deezer podcast bookmarks once per library pass (S, ready to merge, auto approved)</summary>

_Entry written in the 00:53 UTC, Nov 26 run._

_01:44 UTC, Nov 26 run: backlog#588 was closed by OzGav; the spec is unchanged, so the verdict stands._

By OzGav (Team), maintenance, links backlog#588. A 60 s cache of the account-wide list so one library pass fetches it once, not once per podcast. Single provider, no manifest change. **Approved** by the bot on this head: [review](https://github.com/music-assistant/server/pull/8166#pullrequestreview-6067130844). A maintainer merges. Backlog link: the `Board link` run failed at the board-move step (the token cannot update the project field: `Resource not accessible by personal access token`).

**Human reviews:** only the author and Copilot (approval recommended). 0 open points.

**Spec check ([backlog#588](https://github.com/music-assistant/backlog/issues/588)):** this provider's part is **met**: 60 s cache, shared between listing and resume lookup, a test that two podcasts in a row fetch once; out-of-scope items untouched. Deezer bookmarks kept 60 s (`media.py:247`), shared by listing (`media.py:757`) and resume lookup (`streaming.py:93`), cleared after every save (`streaming.py:130`). Safe because the cache key uses the provider `instance_id` (`media.py:116`), so accounts never share bookmarks.

**Review per model (team only):** Claude (no critical or problem): minor [test_resume_position.py:130-163](https://github.com/music-assistant/server/blob/8c2ac0dd8cbf7e6070e7126ba4b7e622e30389c6/tests/providers/deezer/test_resume_position.py#L130-L163): the fake cache keeps Python objects, so the JSON round trip of the cached tuples is not tested (low risk). GPT (ok): no findings. OHF-Sage (ok): no findings.

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8173">server#8173</a> Show the real HomePod volume as soon as Music Assistant connects (M, ready to merge, needs maintainer approval: airplay is an excluded provider)</summary>

_Entry written in the 08:44 UTC, Nov 26 run._

**Summary:** By marcelveldt (Team, admin). A HomePod only reports its volume when it changes, so Music Assistant showed the stored level after connecting. Now `_connected_volume` asks the device over the MRP connection (2 s timeout, falls back to pyatv's value on no answer), for a single HomePod and for the HomePod side of an Apple TV set. Full read of the diff: no critical or problem. Hardware test confirmed in the PR body (two HomePod mini in an Apple TV set). The responder reviewed d4d4d17 with no requested changes; this run [posted a short follow-up on 0a588d1](https://github.com/music-assistant/server/pull/8173#pullrequestreview-6071059138) (refactor into a method plus a debug log) pointing to `@Bot-MArley approve`, since airplay is excluded from auto-approval. No `approve` request on file yet.

**Human reviews:** none besides the author's review request.

**Team only, per model:** Claude: no critical or problem; minors: the PR template ticks "Maintenance" although it fixes something users see, so the release notes slot it under maintenance; `_connect_mrp` sends the request even when the answer is dropped (Companion connected), costing up to 2 s under the connection lock when a device never answers; it calls pyatv internals (`send_and_receive`, `messages.create`), safe while pyatv is pinned at 0.18.0, recheck on bumps. GPT (ok): one critical at [control_player.py:1224](https://github.com/music-assistant/server/blob/0a588d131249d353c2a63fce13397195ab123f80/music_assistant/providers/airplay/control_player.py#L1224), connect-time volume is dropped when Companion is connected: **downgraded to the wasted-request minor**, because this is no regression (before the PR the connect-time MRP value was always the dropped 0.0), HomePods have no Companion, and an Apple TV with Companion keeps its old behaviour. OHF-Sage: ok, no findings. No schema constant changed.

Ready-to-post minor (not posted):
```text
Optional: skip the connect-time volume request when `_handle_volume_update` would drop the answer (Companion connected), so a device that never answers can't add 2 s to the connection pass while the connection lock is held.
```

**Update, 09:43 UTC run:** marcelveldt says both optional points are done (the bot [verified](https://github.com/music-assistant/server/pull/8173#issuecomment-7187739559) them on the head). His comment also said `@Bot-MArley approve`, but the poller did not record an approve request, so no approval was made; he needs to ask again with the command alone. Verdict unchanged: ready to merge.
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8176">server#8176</a> Keep WiiM and Bose SoundTouch speakers at their own volume when AirPlay starts (M, ready to merge, approved by Bot-MArley, <code>approve requested</code>)</summary>

_Entry written in the 09:43 UTC, Nov 26 run._

**Summary:** By marcelveldt (Team, admin). While the speaker's own control owns the volume, an AirPlay session to a WiiM or Bose SoundTouch speaker starts at the level it already had, repeated once after 2 s unless the volume was set through Music Assistant. The responder's [review](https://github.com/music-assistant/server/pull/8176#pullrequestreview-6067193410) of e9a00b0 found the one problem (the repeat guard), fixed since. The current head 31a1f74 only merges dev in: its own diff is byte-identical to e9a00b0, so that review stands. No schema change, no backlog item. Approved at marcelveldt's request ([approval](https://github.com/music-assistant/server/pull/8176)), waiting for a maintainer to merge.

**Hardware test:** confirmed from the PR body (WiiM Pro, two Edifier MS50A, two Sonos). The jumping WiiM Mini / SoundTouch were not available; marcelveldt (lead) says the reporters of support#7122 and support#7146 will try the nightly. The responder had declined the approve at 09:19 for that reason; I treated the author's real-device run plus the lead's decision as confirmation. **Question for a maintainer:** support#7146's original DLNA Bose setup is not covered by this change.

**Human reviews:** marcelveldt (author) only; the earlier thread is answered. No open points.

**Team only, per model:** Claude: no critical or problem, minors: README "Volume Ownership" section stale (airplay/README.md:476-480), long private docstring on `_resend_native_start_volume`. GPT (31a1f74): [PROBLEM] stream.py:1940 *rejected*: a command given after the first send is newer than it, and the target entry is still unexpired when the repeat runs at +2 s, so the guard holds (controllers/players/volume.py:436-441); docstring minor. OHF-Sage: [PROBLEM] constants.py:406 hardcoded provider domains *downgraded to minor* (documented constant, lead's design, no other airplay code affected); [PROBLEM] player.py:1247 read of `extra_data[ATTR_VOLUME_TARGET]` *downgraded to minor* (public constant and attribute, entry present at repeat time); docstring minor.
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8177">server#8177</a> Let the owner of a shared account go first when someone else plays it (L, ready to merge, needs maintainer approval: core queue and stream code)</summary>

_Entry written in the 09:43 UTC, Nov 26 run._

**Summary:** By marcelveldt (Team, admin). The owner's start takes the stream slot of their account back from playback for someone else; that playback continues on another free account or stops and keeps its position. The head 1806c8d is a rebase onto dev now that #8161 merged: `git range-diff` shows the patch identical to the reviewed c3a11c2, and dev's new file-stream and `release_file_streams` code does not interact with the slot take-over. No schema change, no backlog item. marcelveldt reports the lab gate passed 8/8 on this head. [Review](https://github.com/music-assistant/server/pull/8177) posted on this head, earlier [review](https://github.com/music-assistant/server/pull/8177#pullrequestreview-6067025659).

**Human reviews:** none besides the author. No open points. Hardware test: not needed (queue and stream controllers, no device code).

**Team only, per model:** Claude: no critical or problem; minors: long docstrings on private helpers in stream_feeder.py (`_gives_way` :615, `take_over_stream_slot` :243), `has_available_stream_slot` (models/music_provider.py:441) counts a reserved slot as free (harmless). GPT: ok, no findings (its result's model field reads grok-4.7). OHF-Sage: ok, no findings.
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8181">server#8181</a> Connect Music Assistant to your AcoustID account (XL, ready to merge, needs maintainer approval: XL and core code)</summary>

_Entry written in the 08:44 UTC, Nov 26 run; verdict and human reviews updated in the 09:43 UTC run._

**Summary:** By OzGav (Team). Replaces the shared custom AcoustID API key with an account link: a connect and reconnect setup flow (`setup_flow.py`, `link.py`), a stored user key sent with lookups, and a config migration that drops the old `api_key` (breaking-change label: such installs fall back to the shared app key). Merges cleanly onto dev (CI not checked), no schema constant changed, no backlog item linked. Full read, split into code and tests: the migration (idempotent, survives missing and half-written values, cannot raise), the secret handling (key encrypted at rest, headers for account calls, both keys masked in logs) and the load on AcoustID (shared throttler, cooldown, one `link_status` check per 10 minutes) all look right. One problem remains, in the tests. [Review posted](https://github.com/music-assistant/server/pull/8181#pullrequestreview-6071058885).

**Human reviews:** OzGav (author, Team) replied on the throttling thread at 07:03; the critical-gate comment is about an earlier thread his reply answers. No open points from others.

**Team only, per model:** Claude, **confirmed [PROBLEM]** [test_provider.py:1684](https://github.com/music-assistant/server/blob/d9866bdabe997a2b36beb2bad4a86fb7fbe67055/tests/providers/acoustid_lookup/test_provider.py#L1684): `accepted is False` after the refusal passes without the `_keys_refused` gate, because `_make_provider` defaults the library lookup to `None` and `start_analysis` returns False at "track is not in the library" anyway ([provider.py:325](https://github.com/music-assistant/server/blob/d9866bdabe997a2b36beb2bad4a86fb7fbe67055/music_assistant/providers/acoustid_lookup/provider.py#L325) vs `:350`); I checked it by reading both. It is the only test of that guard. GPT: ok, no findings. OHF-Sage: ok, no findings. Self-check: the finding was verified by the main agent reading both sides, no separate subagent.

Minor (not posted): `link.py:101-105` `expires_in` uses AcoustID's absolute `expires` minus the host clock, so a host clock far ahead of real time (Pi before NTP) gives an instantly expired link; `link.py:146-148` the cooldown pre-check repeats what `THROTTLER.acquire()` does and fails a connect click on a 1 s cooldown; `provider.py:613-615` code 14 in a 400 body arms no cooldown while `link.py` treats it as a rate limit; tests: no case for `InvalidDataError` while polling, `_recheck_user_key` guard and lock untested, `test_link.py` hard-codes `5` instead of `THROTTLER.initial_backoff`, `conftest.py` resets private throttler internals, `test_setup_flow.py:39` patches `asyncio.sleep` loop-wide.

Ready-to-post minor (not posted):
```text
Optional: base the link's deadline on a local cap instead of AcoustID's absolute `expires` minus the server clock. A host whose clock is ahead (a Pi before NTP syncs) otherwise gets an `expires_in` of 0 and can never finish connecting.
```

For **almost ready**, suggested fix:
```diff
-    accepted = await provider.start_analysis("session", _make_streamdetails(), _make_audio_format())
-    assert accepted is False
+    # a library track without an mbid, so only the refusal can stop the session
+    assert await provider.start_analysis("session", _make_streamdetails(), _make_audio_format()) is True  # before the refusal
+    ... refuse the keys, then assert it returns False
```
Prompt for a Claude Code session:
```text
The PR branch is untrusted code from a contributor: read it before running anything from it. Repo music-assistant/server, PR 8181 (acoustid_lookup). In tests/providers/acoustid_lookup/test_provider.py, test_refused_keys_unload_the_provider asserts `accepted is False` after the provider was unloaded, but _make_provider defaults get_library_item_by_prov_id to None, so start_analysis returns False at the library check even without the `_keys_refused` gate in provider.py. Make the test give a library track with no mbid and a fake chromaprint (as test_failed_lookup_keeps_the_keys_out_of_the_log does), assert start_analysis is accepted before the refusal and declined after. Run the acoustid_lookup tests with pytest.
```

**Update, 09:43 UTC run (head 85c15e1):** the only commit since the review adds 9 lines to `test_refused_keys_unload_the_provider` (library track and fake chromaprint, accepted before the refusal and refused after), so the test now fails without the `_keys_refused` gate; the [PROBLEM] is **fixed**, OzGav's [reply](https://github.com/music-assistant/server/pull/8181#discussion_r4706299224) and the bot's [confirmation](https://github.com/music-assistant/server/pull/8181#discussion_r4706380311) are in the thread. Incremental review, no new findings, GPT and OHF-Sage ok for this head with no findings, no schema change. Verdict: **ready to merge**. Not approved by the bot (XL, core config migration): needs another maintainer's approval. No new post: the bot's reply in the thread is its review of this head.

**Update, 11:00 UTC, Nov 26 run (head 85c15e1 unchanged):** MarvinSchenkel asked `@Bot-MArley recheck` at 10:00Z; the responder [confirmed](https://github.com/music-assistant/server/pull/8181#issuecomment-7188937320) that the one requested change (test pinning the `_keys_refused` gate) is fixed. No open points, no new commit; CI green. Verdict stays **ready to merge**, status **needs maintainer attention**: it needs another maintainer's approval (XL, config migration), then a merge.
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8184">server#8184</a> Bump `aiosendspin` to 11.0.0 to fix silent line-in from idle Sendspin devices (S, almost ready, <code>backport</code>, needs maintainer approval: sendspin is an excluded provider)</summary>

_Entry written in the 09:43 UTC, Nov 26 run._

**Summary:** By maximmaxim345 (Team). Bumps aiosendspin 10.3.0 to 11.0.0 (manifest and `requirements_all.txt` agree, PyPI only, the library's new minimums are already met), raises the Hue/LIFX peak cutoff from 0.1 to 0.2, adapts the zeroconf mocks to 11.0.0 and drops `source_support` from the demo client (11.0.0's `SendspinClient` no longer accepts it). One problem: `_supports_line_sense` still gates the autostart setting on the deprecated `line_sense` hello field. Merges cleanly, no schema change, no backlog item. [Review](https://github.com/music-assistant/server/pull/8184) posted.

**Hardware test:** confirmed from the PR body (Hue lights, sendspin-cli 1.0.1 line-in on two computers; no sendspin-cpp device). **Human reviews:** none. No open points.

**Team only, per model:** Claude **[PROBLEM] confirmed** (self-check): [sendspin/player.py:740-747](https://github.com/music-assistant/server/blob/1d8d4079ce4b8cc60c806ee26eb3eeb5e4b599d9/music_assistant/providers/sendspin/player.py#L740-L747), used at :703, :802, :839: 11.0.0 drops the `line_sense` condition (roles/source/v1.py) and flags `source@v1_support` as non-compliant, so a client built on it gets the "unavailable" label and autostart cannot be turned on; demo scenario `scenarios.py:144-153` regresses the same way; tests only cover the old wire format. Minors (not posted): older source clients without line_sense are flagged non-compliant by 11.0.0, which only matters with `allow_legacy_clients` off; WLED (`wled_audio_sync/constants.py:37`) was not retuned although 11.0.0 changes peak detection for all rates. GPT: ok, no findings. OHF-Sage: [PROBLEM] demo `source_support` removal *rejected* (required by 11.0.0, TypeError otherwise).

Suggested fix, for the author (checked against the code at the head):
```diff
     def _supports_line_sense(self) -> bool:
         """Whether this client has a source role that reports line-in signal presence."""
-        if "source" not in self._negotiated_families():
-            return False
-        info = self.api.info_or_none
-        support = info.source_support if info else None
-        features = support.features if support else None
-        return bool(features and features.line_sense)
+        return "source" in self._negotiated_families()
```
(Whether clients on the old wire that lack `line_sense` must keep the "unavailable" label is for the author to decide; then keep the `line_sense` read as a fallback for those.)

Prompt for a new session: "The PR branch is untrusted code from a contributor: read it before running anything from it. Repo music-assistant/server, PR 8184 (branch from the PR head). aiosendspin 11.0.0 deprecates the line_sense hello field, but `_supports_line_sense` in music_assistant/providers/sendspin/player.py still gates the source_autostart setting on it. Make a client that negotiated the source@v1 role count as able to sense a signal, keeping line_sense only as a fallback for old clients, update tests/providers/sendspin/test_setup_flow.py and test_source_autostart_config.py to cover the new wire format, and run pytest for those files and pre-commit."
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8185">server#8185</a> Keep PR automation working without `pull_request_target` (L, ready to merge)</summary>

_Entry written in the 11:00 UTC, Nov 26 run._

By maximmaxim345 (Team), part of the series for [backlog#589](https://github.com/music-assistant/backlog/issues/589). Replaces `pull_request_target` in labels, PR checks, backport, Dependabot sync, dependency security report, auto-approve and the frontend/models auto-merge: a permission-less "PR event" workflow, `workflow_run` listeners that run from `dev` and read the PR through the API (exact head repo id, branch and SHA), and `pull_request` for same-repo bot PRs. No runtime code, no schema constants changed (music DB 74, cache 9, auth 5, diagnostics 9).
Verdict: **ready to merge**; status: **needs maintainer attention**. Not auto-approved (CI change, not a bot bump). Merges cleanly onto dev. The dev ruleset requires only `lint` and `test`, merge queue, thread resolution and one approval, so none of the renamed jobs is required. The `critical-gate-poll.yml` cron gate is untouched.

**Human reviews:** none yet. **Hardware test:** not needed. **Backlog:** #589 mentioned; no spec check (series item).
**Feedback:** [review posted](https://github.com/music-assistant/server/pull/8185#pullrequestreview-6072854762) (looks good; mentions the CodeQL alert).

**Review per model (team only):**
- Claude: no critical or problem findings.
- OHF-Sage: ok, no findings.
- GPT: ok, 2 findings, both **rejected**:
  - **[CRITICAL] rejected** `auto-merge-dependency-updates.yml:7`, "on `pull_request` the workflow file comes from the PR, so anyone who can push an `auto-update-*` branch can edit it and read `MUSIC_ASSISTANT_BOT_PRIVATE_KEY`". True mechanically, but it needs push access to the repo, and `MUSIC_ASSISTANT_BOT_PRIVATE_KEY` is a plain repo secret (no `environment:`, used at line 343), which any push-triggered workflow on any branch can already read. Fork PRs get no secrets. No new capability for anyone, so it is a design note, not a critical. Maintainers may still prefer to keep this one privileged workflow on `workflow_run`.
  - **[PROBLEM] rejected** `pr-checks.yml:107`, "the explicit `if` replaces `success()`, so a failed App identity check no longer stops the comment step". GitHub applies the default `success()` to every `if` that has no status function, so after the failed identity step the comment step is skipped.
**Minor / not posted:**
- `dependabot-sync-manifests.yml:62-68` (CodeQL reports PR-head lines 62-70): new CodeQL critical alert "Checkout of untrusted code in a privileged context (workflow_run)" turns the CodeQL check red. The checkout of the branch by name predates the PR (the old `pull_request_target` did the same) and needs write access to a Dependabot branch, so it isn't realistically exploitable. Checking out the validated `pr.head.sha` (add it as an output) would clear the alert; otherwise a maintainer dismisses it. CodeQL is not a required check.
- Fork PRs depend on `pull_request` running (maintainer approval for first-time contributors; none while the PR has a merge conflict), so labels, the PR Checks comment and the dependency `init` status can lag.
- More runs per PR event ("PR event" plus five listeners, most jobs skipped).
- Untested by the author: fork PRs, backport label after merge, and whether a Dependabot-started `workflow_run` gets `MUSIC_ASSISTANT_BOT_PRIVATE_KEY`.
</details>

<details><summary><a href="https://github.com/music-assistant/support/pull/6929">support#6929</a> Bump actions/setup-python from 7.0.0 to 7.1.0 (S, auto approved)</summary>

_Entry written in the 14:45 UTC, Nov 16 run._

A dependabot minor bump of the pinned action in 5 workflows. The release notes add mirror inputs, with no breaking changes. Only this action changed. CI (Test ma_triage) is green. GPT and OHF-Sage: ok, no findings. **Approved:** [review](https://github.com/music-assistant/support/pull/6929#pullrequestreview-5922071901) (it landed on the retry).

</details>

