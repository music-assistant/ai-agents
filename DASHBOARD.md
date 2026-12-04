**Triage run, 13:44 UTC, Dec 4 2026** (gate payload: mobile-app#1466, server#8527, #8533, #8534, #8549, #8550)

- **Posted:** nothing new from this run. The responder had already posted for these heads: reviews on server#8527 (fe3e083) and server#8549 (49889b1, no requested changes), and approvals on server#8533 (13:36 UTC, at marcelveldt's request) and server#8550 (13:32 UTC, at MarvinSchenkel's request). server#8533 has merged since.
- **Needs maintainer attention:** server#8527 (ready to merge now: the one problem is fixed; core code, a maintainer approves it); server#8549 (ready to merge, no confirmed findings; shared helper and first-time contributor, a maintainer approves it; the realtime sink clips about the first 0.8 s when a song is started from the Spotify app, a trade-off for the maintainers to weigh); server#8550 (ready to merge, approved by Bot-MArley, hardware confirmed on a lab Sonos Play:1).
- **Waiting for author:** mobile-app#1466 (formatBCE waived the `@Preview` point and confirmed the `values-*` edits must be reverted; the author has to act on the reconnect state, the About key and the locale files); server#8534 (pure rebase to b6597a0, clean review; the approve request is for the old head 31908a7, and the `msx_bridge` hardware question was asked once at 13:03 UTC and is still open).
- **Auto-approved this run:** none (both approvals above came from the responder). **Queued on request:** none. Every 🔴 SLA breach is marked in the matrix below; none of the PRs in this run is one. No schema collisions, reporter replies or test reminders.
- **Failures:** none. GPT and OHF-Sage were `ok` on every head. The self-check on server#8549 downgraded its one problem to minor and rejected the second claim. Their results were read from `gpt-results` by file name, since the directory listing is capped at 100 files.

<!-- The matrix below is built by scripts/dashboard.py from state.json: don't edit it. -->

| status | ready to merge | almost ready | not ready yet | auto approved |
|---|---|---|---|---|
| needs maintainer attention | [aioslimproto#624](https://github.com/music-assistant/aioslimproto/pull/624) Give a player its gain back after a power-on (S, 🔴 14.6d); [aioslimproto#626](https://github.com/music-assistant/aioslimproto/pull/626) Let a host set the alarm a SqueezePlay player keeps itself (M, 🟡 6.1d, behind main); [aioslimproto#638](https://github.com/music-assistant/aioslimproto/pull/638) Report a muted player's volume negative, as LMS does (M, needs maintainer approval: aioslimproto is not covered by the auto-approval rules; a maintainer approves it); [desktop-app#269](https://github.com/music-assistant/desktop-app/pull/269) Preserve maximized windows when reopening from the tray (S, needs maintainer approval: first-time contributor; other repositories only auto-approve bot dependency bumps); [frontend#2615](https://github.com/music-assistant/frontend/pull/2615) Add MilkDrop preset curator with live preview to the visualizer settings (L, 🔴 15.4d); [frontend#2617](https://github.com/music-assistant/frontend/pull/2617) MilkDrop visualizer on cast dashboards (XL, 🔴 15.4d, behind main); [frontend#3164](https://github.com/music-assistant/frontend/pull/3164) Add the allow explicit content switch to user management (S, 🔴 21.2d, behind); [frontend#3178](https://github.com/music-assistant/frontend/pull/3178) Show public playlists on supported artist pages (M, 🔴 11.0d); [frontend#3311](https://github.com/music-assistant/frontend/pull/3311) Open a service's page from the provider icons in the banner (M, 🔴 10.5d, behind main); [frontend#3333](https://github.com/music-assistant/frontend/pull/3333) Add track release year rule to smart playlists (M, 🔴 9.3d, behind main); [server#7970](https://github.com/music-assistant/server/pull/7970) AirPlay: start a group with the members that connect (M, 🔴 14.7d, needs maintainer approval: AirPlay is an excluded provider and the author is a first-time contributor: a maintainer approves it); [server#8252](https://github.com/music-assistant/server/pull/8252) Alexa: send the player id and track timing to the skill (S, 🟡 6.2d, behind dev, needs maintainer approval: first-time contributor, so a maintainer approves it); [server#8469](https://github.com/music-assistant/server/pull/8469) Make the Bose SoundTouch remote and resume work with Music Assistant streams (L, needs maintainer approval: first-time contributor, first-time contributor); [server#8503](https://github.com/music-assistant/server/pull/8503) Bump `aiosendspin` to 12.1.1 to stop losing a sample when audio is resent (S, needs maintainer approval: changes a dependency in the sendspin provider); [server#8527](https://github.com/music-assistant/server/pull/8527) Show the title of a radio stream when the listener hears it (L, needs maintainer approval: changes core code (streams and player_queues controllers); a maintainer approves it); [server#8528](https://github.com/music-assistant/server/pull/8528) Squeezelite: offer the mute to Music Assistant again and keep it (M, needs maintainer approval: squeezelite is one of the providers excluded from auto-approval; a maintainer approves it); [server#8537](https://github.com/music-assistant/server/pull/8537) Pace live sources before ffmpeg, so a Spotify Connect skip plays sooner (S, needs maintainer approval: changes core code in streams/audio.py, maintainer merges); [server#8548](https://github.com/music-assistant/server/pull/8548) Find the next playlist song from an album saved without an artist (S, backport, needs maintainer approval: changes core code in helpers/compare.py, maintainer approves (core code)); [server#8549](https://github.com/music-assistant/server/pull/8549) Keep Soloist's capture sink playing when no stream reads it (M, needs maintainer approval: changes shared helpers/pulse_capture.py and the author is a first-time contributor; a maintainer approves it); [support#6763](https://github.com/music-assistant/support/pull/6763) Bump actions/setup-node from 7.0.0 to 7.1.0 (S, 🔴 49.1d); [support#6764](https://github.com/music-assistant/support/pull/6764) Bump actions/create-github-app-token from 3.2.0 to 3.3.0 (S, 🔴 49.1d); [support#6765](https://github.com/music-assistant/support/pull/6765) Bump actions/download-artifact from 8.0.1 to 8.0.2 (S, 🔴 49.1d); [support#6766](https://github.com/music-assistant/support/pull/6766) Bump actions/upload-artifact from 7.0.1 to 7.0.2 (S, 🔴 49.1d); [support#6929](https://github.com/music-assistant/support/pull/6929) Bump actions/setup-python from 7.0.0 to 7.1.0 (S, 🔴 35.1d) | [frontend#2539](https://github.com/music-assistant/frontend/pull/2539) Add custom genre image upload and rendering (L, 🔴 22.9d); [frontend#3049](https://github.com/music-assistant/frontend/pull/3049) Rework the player options page (L, 🔴 39.9d); [frontend#3298](https://github.com/music-assistant/frontend/pull/3298) Remember desktop companion login passwords securely (XL, 🟡 5.3d); [frontend#3396](https://github.com/music-assistant/frontend/pull/3396) Improve agent instructions (S, behind main, open maintainer point); [server#5928](https://github.com/music-assistant/server/pull/5928) Cast dashboard support for the MilkDrop visualizer (L, 🔴 18.0d, behind dev, open maintainer point); [server#7220](https://github.com/music-assistant/server/pull/7220) Update Yandex Music Connect (Ynison) provider to v4.4.11: Ynison go-away handling and official-client alignment (XL, 🔴 38.1d, draft); [server#7557](https://github.com/music-assistant/server/pull/7557) Add an allow explicit setting to the user record (XL, 🔴 14.0d, needs maintainer approval: XL, core code and many files, author is a first-time contributor: another maintainer approves it, open maintainer point, spec 12/14); [server#7643](https://github.com/music-assistant/server/pull/7643) Expose SoundCloud public playlists on artist pages (L, needs maintainer approval: changes core code in artists.py; a maintainer approves it, open maintainer point, needs maintainer approval: changes core code); [server#8133](https://github.com/music-assistant/server/pull/8133) Add track release year filter to smart playlists (M, 🔴 9.3d); [server#8144](https://github.com/music-assistant/server/pull/8144) Keep Spotify Connect's playback timer position in sync on AirPlay (XL, behind dev, needs maintainer approval: XL, touches airplay and spotify_connect, author not on the Team; another maintainer approves it); [server#8233](https://github.com/music-assistant/server/pull/8233) Report WiiM device inputs and external streaming services as the active source (L, needs maintainer approval: first-time contributor; a maintainer approves it); [server#8282](https://github.com/music-assistant/server/pull/8282) Add iHeartRadio playlists (L, needs maintainer approval: GPT and OHF-Sage both re-raise the 50-playlist limit that OzGav declined; a maintainer should confirm it is waived, open question: 50-playlist limit); [server#8284](https://github.com/music-assistant/server/pull/8284) Use the saved streaming mode of an AirPlay speaker whose AirPlay 2 record arrives late (M, needs maintainer approval: touches airplay (excluded provider); another maintainer's approval is needed); [server#8288](https://github.com/music-assistant/server/pull/8288) Add a party mode to Hue and LIFX Lights Sync (M, needs maintainer approval: touches two providers and the shared analyzer; another maintainer approves it); [server#8547](https://github.com/music-assistant/server/pull/8547) Fix center and rear channels of Sendspin line-ins with 3 or 4 channels (S, backport, needs maintainer approval: changes the sendspin provider, which is excluded from auto-approval, open maintainer point, maintainer decides if simulated test is enough, needs another maintainer's approval) | [mobile-app#1459](https://github.com/music-assistant/mobile-app/pull/1459) Add Wear OS companion app (Android-only) (XL, needs maintainer approval: XL, first-time contributor, new app); [server#7076](https://github.com/music-assistant/server/pull/7076) Add optional OpenID Connect authentication (XL, 🔴 44.4d, draft, behind, merge conflict); [server#7444](https://github.com/music-assistant/server/pull/7444) Bump torchaudio from 2.11.0 to 2.11.1+cpu (S, 🔴 25.8d, draft); [server#7764](https://github.com/music-assistant/server/pull/7764) Remove the vocals from tracks in the Party plugin's karaoke mode (XL, 🔴 17.9d, behind); [server#8306](https://github.com/music-assistant/server/pull/8306) Play local Dolby Atmos (E-AC-3) files on Sonos home theater speakers (L, needs maintainer approval: first-time contributor, sonos provider and a product decision on core fit) | [client#370](https://github.com/music-assistant/client/pull/370) ⬆️ Update music-assistant-models to 1.1.254 (S); [client#371](https://github.com/music-assistant/client/pull/371) ⬆️ Update music-assistant-models to 1.1.255 (S); [client#372](https://github.com/music-assistant/client/pull/372) ⬆️ Update music-assistant-models to 1.1.256 (S); [client#373](https://github.com/music-assistant/client/pull/373) ⬆️ Update music-assistant-models to 1.1.257 (S); [frontend#3377](https://github.com/music-assistant/frontend/pull/3377) Bump marked 18.2.1 → 18.3.0 (S); [frontend#3378](https://github.com/music-assistant/frontend/pull/3378) Bump @tanstack/vue-form 1.33.5 → 1.33.6 (M); [frontend#3379](https://github.com/music-assistant/frontend/pull/3379) Bump typescript-eslint 8.73.0 → 8.74.0 (L); [frontend#3381](https://github.com/music-assistant/frontend/pull/3381) Bump dompurify 3.4.17 → 3.5.0 (S); [frontend#3383](https://github.com/music-assistant/frontend/pull/3383) Bump eslint 10.15.0 → 10.16.0 (L); [frontend#3384](https://github.com/music-assistant/frontend/pull/3384) Bump vite 8.3.8 → 8.4.0 (L); [frontend#3385](https://github.com/music-assistant/frontend/pull/3385) Bump lint-staged 17.6.1 → 17.6.2 (S); [frontend#3386](https://github.com/music-assistant/frontend/pull/3386) Bump vue-i18n 11.4.23 → 11.4.24 (M); [server#8134](https://github.com/music-assistant/server/pull/8134) Show the progress of each track on Google Cast devices in flow mode (M); [server#8249](https://github.com/music-assistant/server/pull/8249) Update go-librespot to 0.10.7 and Snapcast to 0.35.0 (M); [server#8253](https://github.com/music-assistant/server/pull/8253) Let two speakers read a track with crossfade at the same time (L); [server#8256](https://github.com/music-assistant/server/pull/8256) Remove unused status call from Spotify Connect's go-librespot client (S); [server#8259](https://github.com/music-assistant/server/pull/8259) Playback quality: a radio station at the compressed level shows its titles on a Sonos speaker (M); [server#8262](https://github.com/music-assistant/server/pull/8262) Playback quality: flow mode plays lossless on a Sonos speaker (L); [server#8275](https://github.com/music-assistant/server/pull/8275) Send 16 bit audio to players for 16 bit and compressed sources (L); [server#8283](https://github.com/music-assistant/server/pull/8283) Bring the cache README and the throttler docstrings in line with the code (S); [server#8285](https://github.com/music-assistant/server/pull/8285) ⬆️ Update music-assistant-frontend to 2.17.385 (S); [server#8291](https://github.com/music-assistant/server/pull/8291) Remove a Sonos lint exception and an unused player helper (S); [server#8292](https://github.com/music-assistant/server/pull/8292) Stop Sonos logging a warning for every MP3 track that plays fine (S); [server#8293](https://github.com/music-assistant/server/pull/8293) Keep the queue moving past a short first track in flow mode (S); [server#8295](https://github.com/music-assistant/server/pull/8295) Fix WebDAV setup failing for a share served at the server root (S); [server#8298](https://github.com/music-assistant/server/pull/8298) Playback quality: show the setting on Snapcast players (M); [server#8299](https://github.com/music-assistant/server/pull/8299) Playback quality: separate settings for radio and live sources (XL); [server#8301](https://github.com/music-assistant/server/pull/8301) Playback quality: a universal group follows the setting of each member (L); [server#8302](https://github.com/music-assistant/server/pull/8302) Playback quality: Sendspin players use the setting instead of a preferred format (L); [server#8307](https://github.com/music-assistant/server/pull/8307) Don't append an Audiobookshelf subtitle that only repeats the series position (S); [server#8309](https://github.com/music-assistant/server/pull/8309) Fix tracks that stop before their end on Google Cast speakers (L); [server#8310](https://github.com/music-assistant/server/pull/8310) Stop showing the output channel mode on a Sendspin bridge (M); [server#8314](https://github.com/music-assistant/server/pull/8314) Playback quality: live sources lossless on Sonos (XL); [server#8315](https://github.com/music-assistant/server/pull/8315) Fix a DLNA speaker playing an old next track after an announcement (S); [server#8320](https://github.com/music-assistant/server/pull/8320) Playback quality: universal group members lossless on Sonos (L); [server#8323](https://github.com/music-assistant/server/pull/8323) Keep a universal group together when a speaker briefly stops playing (S); [server#8334](https://github.com/music-assistant/server/pull/8334) Add tests for the Samsung WAM speaker state and commands (L); [server#8335](https://github.com/music-assistant/server/pull/8335) Show the song and program that play on ARD Sounds radio stations (L); [server#8337](https://github.com/music-assistant/server/pull/8337) Remember the exact length of a track for the next time it plays (M); [server#8338](https://github.com/music-assistant/server/pull/8338) Keep a universal group playing when one of its speakers stops (M); [server#8339](https://github.com/music-assistant/server/pull/8339) Stop the Home Assistant provider tests from timing out in CI now and then (S); [server#8340](https://github.com/music-assistant/server/pull/8340) Playback quality: WiiM players default to lossless, uncompressed (S); [server#8346](https://github.com/music-assistant/server/pull/8346) Discover Sendspin speakers on every local network (M); [server#8347](https://github.com/music-assistant/server/pull/8347) Rename the Sendspin server when the server name changes (S); [server#8368](https://github.com/music-assistant/server/pull/8368) A universal group follows its speakers right away (M); [server#8369](https://github.com/music-assistant/server/pull/8369) Turn Smart Fades off on systems below its recommended hardware (M); [server#8373](https://github.com/music-assistant/server/pull/8373) Keep the end of a track after seeking in an MP3 stream (S); [server#8376](https://github.com/music-assistant/server/pull/8376) Use cached recommendations when refilling an Endless Mix (S); [server#8384](https://github.com/music-assistant/server/pull/8384) Play announcements to several speakers of one group at the same time (M); [server#8386](https://github.com/music-assistant/server/pull/8386) Show the announcement volume setting a speaker really uses (M); [server#8400](https://github.com/music-assistant/server/pull/8400) Log when an artist found through a streaming link has another name on MusicBrainz (M); [server#8404](https://github.com/music-assistant/server/pull/8404) Keep queued tracks on an Endless Mix, and play a "Play next" album as a whole (L); [server#8409](https://github.com/music-assistant/server/pull/8409) Take the Pandora stream over when a station is looked up by id (S); [server#8410](https://github.com/music-assistant/server/pull/8410) Add a troubleshooter for playback problems to a player's settings (L); [server#8411](https://github.com/music-assistant/server/pull/8411) Remember the exact length of every track once it has played (M); [server#8417](https://github.com/music-assistant/server/pull/8417) Fix a sync group staying 'playing' after another sync group takes its speakers (M); [server#8423](https://github.com/music-assistant/server/pull/8423) Fix Sendspin controls while Spotify Connect or a line-in plays (M); [server#8424](https://github.com/music-assistant/server/pull/8424) Fix flaky Sonos hand-over test that timed the give-up on real time (S); [server#8426](https://github.com/music-assistant/server/pull/8426) Remove replaced Tidal tracks from the collection under their original id (M, maintainer approved); [server#8427](https://github.com/music-assistant/server/pull/8427) Read all local files again after changing the album artist setting (L); [server#8428](https://github.com/music-assistant/server/pull/8428) Troubleshoot with the help of AI (XL); [server#8430](https://github.com/music-assistant/server/pull/8430) Plex: add, remove and reorder playlist tracks (L); [server#8433](https://github.com/music-assistant/server/pull/8433) Add a second maintainer for nugs.net (S); [server#8440](https://github.com/music-assistant/server/pull/8440) Reorder tracks in Jellyfin playlists (L); [server#8441](https://github.com/music-assistant/server/pull/8441) Crossfade and the audio overlay follow the playback method (XL); [server#8442](https://github.com/music-assistant/server/pull/8442) Explain why the AI troubleshooter leaves out a suggested setting (S); [server#8453](https://github.com/music-assistant/server/pull/8453) A continuous stream keeps the sample rate of its first track (XL); [server#8454](https://github.com/music-assistant/server/pull/8454) Pause, resume and seek in podcast episodes and audiobooks on the speaker itself (L); [server#8463](https://github.com/music-assistant/server/pull/8463) Remember the loudness of radio stations, podcasts and audiobooks after the first listen (L); [server#8477](https://github.com/music-assistant/server/pull/8477) Keep only an explicit label from iHeartRadio (S); [server#8480](https://github.com/music-assistant/server/pull/8480) Fix audio analysis waiting forever for providers that don't analyze tracks (S); [server#8482](https://github.com/music-assistant/server/pull/8482) Use the new Home Assistant Link name (S); [server#8487](https://github.com/music-assistant/server/pull/8487) Keep a universal group playing when a speaker in it is paused on the device or goes offline (L); [server#8488](https://github.com/music-assistant/server/pull/8488) Pressing play on a Sonos speaker after a pause continues the track instead of skipping it (L); [server#8489](https://github.com/music-assistant/server/pull/8489) Fix the remote access notice on the API docs page (S); [server#8490](https://github.com/music-assistant/server/pull/8490) Play track by track on every player that can (L); [server#8491](https://github.com/music-assistant/server/pull/8491) Fix flaky Sonos tests that depended on real time (M); [server#8492](https://github.com/music-assistant/server/pull/8492) Test that an item no music service has is only looked up once a week (L); [server#8494](https://github.com/music-assistant/server/pull/8494) Fix pause on a Voice PE jumping back to the first track of a flow stream (S); [server#8495](https://github.com/music-assistant/server/pull/8495) Remember related audio for a better starting volume level (L); [server#8497](https://github.com/music-assistant/server/pull/8497) Correct the volume level once while an item plays with Automatic normalization (XL); [server#8498](https://github.com/music-assistant/server/pull/8498) Faster starting volume estimate on large libraries (L); [server#8501](https://github.com/music-assistant/server/pull/8501) Fix AirPlay audio going to the wrong speaker when two devices share a network name (L); [server#8502](https://github.com/music-assistant/server/pull/8502) Set expectations when reporting a problem from the troubleshooter (S); [server#8504](https://github.com/music-assistant/server/pull/8504) Sonos: lossless FLAC that can pause, seek and play gapless (XL); [server#8518](https://github.com/music-assistant/server/pull/8518) Run the pre-commit hooks in a worktree's own virtualenv (S); [server#8522](https://github.com/music-assistant/server/pull/8522) ⬆️ Update music-assistant-frontend to 2.17.389 (S); [server#8523](https://github.com/music-assistant/server/pull/8523) Leave the shared pre-commit hook alone when setup.sh runs in a worktree (S); [server#8529](https://github.com/music-assistant/server/pull/8529) Fix mDNS devices not found again after a provider reload (S, approve requested, maintainer approval of bot only); [server#8533](https://github.com/music-assistant/server/pull/8533) Correct the facts in the streams controller README (M); [server#8539](https://github.com/music-assistant/server/pull/8539) Add tests for untested parts of audio streaming (M); [server#8550](https://github.com/music-assistant/server/pull/8550) Fix missing Sonos artwork in the web app for playback started outside Music Assistant (M, approve requested) |
| waiting for author | [aioslimproto#637](https://github.com/music-assistant/aioslimproto/pull/637) Report the new stream as current media after a flush (S) | [client#334](https://github.com/music-assistant/client/pull/334) Add a statistics controller (L); [desktop-app#263](https://github.com/music-assistant/desktop-app/pull/263) feat: securely remember server login credentials (XL); [frontend#2859](https://github.com/music-assistant/frontend/pull/2859) AI Radio: Add RSS feed support for sections (#6565) (M, behind, merge conflict); [frontend#2942](https://github.com/music-assistant/frontend/pull/2942) Always show the banner for start to listen also in game (M, behind); [frontend#3171](https://github.com/music-assistant/frontend/pull/3171) Release the visualizer's GL context when it is destroyed (S, draft); [frontend#3180](https://github.com/music-assistant/frontend/pull/3180) Add a black theme for OLED screens (M, behind main, merge conflict); [local-audio-addon#69](https://github.com/music-assistant/local-audio-addon/pull/69) Add a Docker Compose project for standalone operation (L); [mobile-app#1458](https://github.com/music-assistant/mobile-app/pull/1458) Prepare smartphone app for watch connection (L, open maintainer point, no GPT review, spec n/a (preparatory)); [mobile-app#1466](https://github.com/music-assistant/mobile-app/pull/1466) Rework settings into multiple screeens (XL); [server#7291](https://github.com/music-assistant/server/pull/7291) Formalize LocalMusic playerstatus in const (S, draft); [server#7316](https://github.com/music-assistant/server/pull/7316) Sync Audible app listening progress into Music Assistant (XL, draft, behind); [server#7327](https://github.com/music-assistant/server/pull/7327) Show and control AirPlay playback initiated outside MA on shairport-sync receivers (XL, draft, behind); [server#7373](https://github.com/music-assistant/server/pull/7373) Move the AI playlist artwork onto the shared task and throttle helpers (XL, draft, behind); [server#7489](https://github.com/music-assistant/server/pull/7489) Show the group's now-playing metadata on bridged AirPlay players (M); [server#7938](https://github.com/music-assistant/server/pull/7938) squeezelite: advertise the VOLUME_MUTE the provider implements (S, needs maintainer approval: squeezelite player provider, first-time contributor, hardware test not confirmed); [server#7941](https://github.com/music-assistant/server/pull/7941) squeezelite: show the current title and cover of a live stream on the player (M, needs maintainer approval: squeezelite is excluded from auto-approval and the author is a first-time contributor, needs maintainer approval); [server#8053](https://github.com/music-assistant/server/pull/8053) airplay: schedule bounded queue resume on unexpected solo stream loss (L); [server#8098](https://github.com/music-assistant/server/pull/8098) Keep the own names of Sendspin players that share a MAC address (M); [server#8290](https://github.com/music-assistant/server/pull/8290) Keep a sync group from pulling speakers back after its leader switches to TV (S, behind dev, needs maintainer approval: first-time contributor (author_association FIRST_TIME_CONTRIBUTOR)); [server#8449](https://github.com/music-assistant/server/pull/8449) Keep an AirPlay receiver that makes up a new random id at every start on one player (M, draft, needs maintainer approval: first-time contributor; it changes shared controller code, draft: critical gate); [server#8468](https://github.com/music-assistant/server/pull/8468) Keep the Bose SoundTouch notification websocket open on latin-1 frames (S, first-time contributor); [server#8534](https://github.com/music-assistant/server/pull/8534) Remove unused code from audio streaming (M, needs maintainer approval: changes core streams code and msx_bridge (a player provider, hardware test not confirmed); another maintainer approves it) | [server#7234](https://github.com/music-assistant/server/pull/7234) Fix AI Radio opening intro and first transition scheduling (L, draft, 21 commits behind dev); [server#7335](https://github.com/music-assistant/server/pull/7335) Add Listenbrainz playlist provider (XL, draft); [server#7430](https://github.com/music-assistant/server/pull/7430) Group volume up at the maximum now raises the quieter speakers (S, draft, backport); [server#7986](https://github.com/music-assistant/server/pull/7986) New Music Provider: Live Phish (XL, draft, behind dev, needs maintainer approval: new provider and verdict not ready) |  |

**Drafts:** [frontend#2896](https://github.com/music-assistant/frontend/pull/2896) Show clear sign-in errors for disabled accounts and too many attempts; [frontend#3011](https://github.com/music-assistant/frontend/pull/3011) Add optional OpenID Connect sign-in button; [frontend#3123](https://github.com/music-assistant/frontend/pull/3123) [DO NOT MERGE] Music Quiz: UX pass for testing; [frontend#3133](https://github.com/music-assistant/frontend/pull/3133) Show personal listening history on detail pages; [server#6434](https://github.com/music-assistant/server/pull/6434) Add dark and monochrome icon variants for providers, audit and correct others (resolves backlog #158); [server#6541](https://github.com/music-assistant/server/pull/6541) AI Radio: Add RSS feed support for sections; [server#6567](https://github.com/music-assistant/server/pull/6567) Retry provider loads after a connection failure without a traceback; [server#6805](https://github.com/music-assistant/server/pull/6805) Local files: import the rating embedded in file tags as the favorite flag (POPM); [server#6949](https://github.com/music-assistant/server/pull/6949) Add Alexa Devices player provider; [server#7185](https://github.com/music-assistant/server/pull/7185) Add Calm music provider (XL); [server#7251](https://github.com/music-assistant/server/pull/7251) Sonos: move a queue the speakers moved under both locks, settle a load on the session it named; [server#7445](https://github.com/music-assistant/server/pull/7445) Enable Home app volume control for MA-owned HomePod sessions; [server#7457](https://github.com/music-assistant/server/pull/7457) Add item-specific personal listening history; [server#7486](https://github.com/music-assistant/server/pull/7486) Require Home Assistant 2026.12 for the MCP server link; [server#7824](https://github.com/music-assistant/server/pull/7824) Limit redirect sign-ins and password failures per source; [server#7825](https://github.com/music-assistant/server/pull/7825) Stop a bad auth database version from wiping all accounts; [server#7826](https://github.com/music-assistant/server/pull/7826) Add the auth provider base class and its wiring; [server#7858](https://github.com/music-assistant/server/pull/7858) Add identity storage and a user email to the auth database; [server#7871](https://github.com/music-assistant/server/pull/7871) Guard the Home Assistant username auto-link; [server#7872](https://github.com/music-assistant/server/pull/7872) Move the Home Assistant sign-in into the hass_auth provider; [server#7873](https://github.com/music-assistant/server/pull/7873) Derive the sign-in callback URL from how the server was reached; [server#7874](https://github.com/music-assistant/server/pull/7874) Hand back a one-time code instead of the login token; [server#7901](https://github.com/music-assistant/server/pull/7901) Keep the DLNA renderer of a Sonos headphone zone off the speaker (L)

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

<details><summary><a href="https://github.com/music-assistant/aioslimproto/pull/637">aioslimproto#637</a> Report the new stream as current media after a flush (S, ready to merge, needs maintainer attention, hardware confirmed)</summary>

_Entry updated in the 12:55 UTC, Dec 1 run._

**Update:** MarvinSchenkel commented that he waits for the reporter of support#7284 to test branch `slim-7284` (this PR with server#8372) before merging. Head unchanged, nothing posted.

After a flush, `current_media` kept the flushed stream until the first STMs (1 to 3 s), so the Music Assistant queue jumped back to the previous track. A flush now clears `_current_media` and `current_media` falls back to the buffering stream, as LMS does; a gapless handoff still keeps the old track. Full review: no critical or problem findings. Linked [support#7284](https://github.com/music-assistant/support/issues/7284).

**Human reviews:** none, no open points. **Hardware test:** confirmed by the author in [this comment](https://github.com/music-assistant/aioslimproto/pull/637#issuecomment-7307025337) (real squeezelite-esp32 player with server#8372, and squeezelite in the lab). CI green, merges cleanly. Team PR: waiting for a maintainer to approve and merge.
**Feedback:** [review](https://github.com/music-assistant/aioslimproto/pull/637#pullrequestreview-6117647422), no requested changes.
**Review per model:** **Claude:** no findings. **GPT (ok):** none. **OHF-Sage (ok):** none.

</details>

<details><summary><a href="https://github.com/music-assistant/aioslimproto/pull/638">aioslimproto#638</a> Report a muted player's volume negative, as LMS does (M, ready to merge, needs maintainer attention)</summary>

_Entry written in the 08:52 UTC, Dec 4 run._

**Summary:** Status and `mixer volume ?` report a muted player's volume as negative like LMS, and `mixer volume` unmutes first; a repeated negative volume equal to the reported one is ignored (Squeezebox Radio reconnect). Checked against the LMS source. Only the squeezelite provider in server uses the library and it reads `volume_level`/`muted` directly. CI green. Author tested on JiveLite and a Squeezebox Radio (PR body). Not covered by the auto-approval rules: a maintainer approves and merges.

**Human reviews:** none.

**Feedback posted:** [review](https://github.com/music-assistant/aioslimproto/pull/638#pullrequestreview-6186052876), no requested changes.

**Review per model (team only)**
- Claude: no critical or problem. Minor, not posted ([cli.py:1129](https://github.com/music-assistant/aioslimproto/blob/ff67e8a518bf1da282062036b903135d33b0f8b8/aioslimproto/cli.py#L1129)): the repeated-volume guard also swallows a relative `mixer volume -5` on a player muted at 5; silent either way and the author knows relative commands are untested.
- GPT: ok, none. OHF-Sage: ok, none. Copilot: off.

Ready-to-post minor (not posted):

```
[MINOR] On a player muted at 5, a relative `mixer volume -5` is dropped by the repeated-volume guard (it equals minus the current level). LMS would unmute and end at 0. Only matters for a client that sends relative steps (an IR bridge); fine to leave.
```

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

_Entry written in the 22:00 UTC, Dec 2 run._

**22:00 UTC, Dec 2 update:** head e0d5eaf only merges main in. The PR's own diff is identical to the one at 3f05110 (same 13 files, 659/8), so the earlier findings and verdict carry over and nothing new is posted.

**12:55 UTC, Dec 2 update:** head 3f05110 only merges main in. The PR's own diff is identical to the one at b9520b5 (same patch id), so the earlier findings and verdict carry over and nothing new is posted.

**18:51 UTC, Dec 1 update:** head b9520b5 only merges main in (frontend#3160 is now on main, so its chunking files left the PR's diff). The PR's own remaining diff is unchanged, so the earlier findings and verdict carry over and nothing new is posted.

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

<details><summary><a href="https://github.com/music-assistant/frontend/pull/3396">frontend#3396</a> Improve agent instructions and oxlint worktree ignores (S, almost ready, needs maintainer attention, behind main)</summary>

_Entry written in the 10:43 UTC, Dec 4 run._

**Summary:** adds a codebase map, testing notes and a mobile-check rule to `CLAUDE.md` and an `AGENTS.md` symlink to it. The new commit 2107e88 documents `@/*` only, as the maintainer asked (checked: fixed), and drops the `.oxlintrc.json` change. The author then updated the description and checklist ([comment](https://github.com/music-assistant/frontend/pull/3396#issuecomment-7407839640)), and the description now matches the diff. No critical or problem findings, CI is green. No backlog item is linked. Frontend has no auto-approval for a person's PR.

**Human reviews:** stvncode (maintainer) commented on 2202a32. One point: [CLAUDE.md:21](https://github.com/music-assistant/frontend/pull/3396#discussion_r4791333672), the author replied "removed" and pushed 2107e88. It is fixed in the code, but a maintainer's point counts as addressed only when the maintainer accepts it, so it waits on stvncode. 0 other addressed points.

**Feedback posted:** [review on 2107e88](https://github.com/music-assistant/frontend/pull/3396#pullrequestreview-6186783822): no requested changes, asked the author to update the stale description (done, [confirmed](https://github.com/music-assistant/frontend/pull/3396#issuecomment-7408016084) by the responder). Earlier: [review on 2202a32](https://github.com/music-assistant/frontend/pull/3396#pullrequestreview-6152082579).

**Review per model (team only)**
- Claude: no critical or problem. Minor, posted in the summary and now fixed by the author: the description still lists the `.oxlintrc.json` worktree ignores that the diff no longer has, and still ticks `pnpm test:run` and `pnpm build` while saying they were not run.
- Copilot: off. GPT: ok, no findings.
- Sage: one problem (the description claims `.oxlintrc.json` ignores that the diff does not have). Confirmed as accurate and downgraded to minor: description only, now fixed. One minor: the checklist ticks.
</details>

<details><summary><a href="https://github.com/music-assistant/local-audio-addon/pull/69">local-audio-addon#69</a> Add a Docker Compose project for standalone operation (L, almost ready, waiting for author)</summary>

_Entry written in the 21:46 UTC, Dec 3 run._

**Summary:** adds `docker-compose.standalone.yml`, `.env.example`, a README section and version 0.3.4. The author rebased onto main, so the PR's own change is now six files and the earlier conflict is fixed. One problem from the earlier review is still open: [docker-compose.standalone.yml:46](https://github.com/music-assistant/local-audio-addon/blob/2924a73bae6fdfa70ad6f4bcd366b4fdcf3b0666/docker-compose.standalone.yml#L46) mounts the whole `$XDG_RUNTIME_DIR` read-write for every user, including with the default ALSA output, while the player runs as that uid in an AppArmor-unconfined container. Mounting only the pulse or pipewire socket, opt-in, like `docker-compose.yml`, fixes it. CI is green. Hardware: the author ran it with #66 to #68 in a standalone Docker setup.

**Human reviews:** florian-asche is the author and said the conflict is fixed (confirmed). No other human reviewers and no open points.

**Feedback posted:** [review on d92db43](https://github.com/music-assistant/local-audio-addon/pull/69#pullrequestreview-6176413848). The responder's [reply on 2924a73](https://github.com/music-assistant/local-audio-addon/pull/69#discussion_r4791543777) confirms the conflict is fixed and the mount is still open. Nothing new is posted for this head: its only problem is already on the PR.

**Review per model (team only)**
- Claude (full): problem 1 carried forward and confirmed (the runtime-dir mount); the earlier merge-conflict problem is fixed.
  - Minor: the PULSE cookie default points to `/run/user/1000/pulse/cookie` while PulseAudio keeps it in `~/.config/pulse/cookie` ([.env.example:59-62](https://github.com/music-assistant/local-audio-addon/blob/2924a73bae6fdfa70ad6f4bcd366b4fdcf3b0666/.env.example#L59)); README.md:36 still says the image needs to support `SENDSPIN_USER_ID`, which #68 already added; README.md:50 says "table above" but the table is below; the `ENV_FILE` knob at docker-compose.standalone.yml:31 only half works; `.env.example` copies the option docs from `docker-compose.yml`; `apparmor=unconfined` applies even with `SENDSPIN_SERVER` set.
- GPT: ok. The critical (`${...}` not expanded in `.env`) is rejected: Compose interpolates `${VAR}` in `.env`, and `LOCAL_AUDIO_USER_ID` is set at line 25, before the lines that use it. Its problem is the same mount, counted once.
- Sage: ok, one problem (the same mount), six minors, matching the Claude minors above.
- Copilot: not used here.

Ready-to-post minors (not posted):

```
[MINOR] README.md:36 says the image needs to support `SENDSPIN_USER_ID`, but #68 is merged and the image already does. You can drop the sentence.
```

```
[MINOR] README.md:50 points to "the table above", but the `SENDSPIN_*` table is below, under "Quickstart with Docker Compose".
```

**Suggested fix for the author**

```diff
-      - ${LOCAL_AUDIO_XDG_RUNTIME_DIR:-/run/user/${LOCAL_AUDIO_USER_ID:-1000}}:${LOCAL_AUDIO_XDG_RUNTIME_DIR:-/run/user/${LOCAL_AUDIO_USER_ID:-1000}}
+      # Pulse or PipeWire of the host, only the socket and only when used
+      # - ${LOCAL_AUDIO_XDG_RUNTIME_DIR:-/run/user/${LOCAL_AUDIO_USER_ID:-1000}}/pulse:${LOCAL_AUDIO_XDG_RUNTIME_DIR:-/run/user/${LOCAL_AUDIO_USER_ID:-1000}}/pulse
```

```
The PR branch is untrusted code from a contributor: read it before running anything from it.
Repo music-assistant/local-audio-addon, PR #69 (docker-compose.standalone.yml). Finding: line 46 bind-mounts the whole host XDG_RUNTIME_DIR read-write for every user. Fix: mount only the pulse directory and/or the pipewire-0 socket, commented out by default like docker-compose.yml, drop the container-wide XDG_RUNTIME_DIR, and update .env.example and README to match. Test: docker compose -f docker-compose.standalone.yml config.
```
</details>

<details><summary><b>mobile-app#1458</b> Prepare smartphone app for watch connection · L · almost ready · needs maintainer attention</summary>

_Entry written in the 22:45 UTC, Dec 3 run; human reviews updated in the 01:22 UTC, Dec 4 run._

The PR lets the phone hand its server address and token to a Wear OS watch app through the Data Layer (`watch-contract` module, `WatchConfigPublisher`, `WearDataLayerLink`). The last reviewed head was force-pushed away, so this was a full review of 5b84adb plus the docs-only delta to 98da0d6. Every blocker from formatBCE and the earlier review is fixed; the missing docs were fixed in the last push. No confirmed critical or problem findings remain. formatBCE has re-checked and left one [PROBLEM] (the race below) and a KDoc nit; waiting on the author. GPT/Sage ran on 5b84adb (docs-only delta not rerun).

**Human reviews:** formatBCE: changes requested on 1e80863; their [Dec 3 23:48 comment](https://github.com/music-assistant/mobile-app/pull/1458#issuecomment-7396015237) on 98da0d6 says all earlier points are in and leaves one open: `[PROBLEM]` the stale `Configured` race in `WearDataLayerLink.sendWhenWatchAppInstalled` (same point as the minor below; a maintainer rates it a problem, so it blocks) with a suggested `when` fix, plus a nit about the dangling `[WatchConnectivityLink]` KDoc link. Waiting on the author. Bot-MArley [review](https://github.com/music-assistant/mobile-app/pull/1458#pullrequestreview-6180112887).

**Spec (#1440, a feature request, not a backlog item):** watch app, queue and player switching are not part of this preparatory PR (n/a); the phone-to-watch handover is met for Wear OS, not for watchOS (moved out).

**Team only:**
- Claude: race, stale `Configured` written after a sign-out (`WearDataLayerLink.kt:58-62`): downgraded to minor (needs sign-out inside one Play services round trip; a later publish or capability event repairs it). GPT called it critical and Sage a problem; same point, counted once at the downgraded severity. Docs problem (GPT and Sage too): confirmed, fixed in 98da0d6.
- Minor: dangling KDoc links and a long KDoc in `WearDataLayerLink.kt:10-28`, an 8-line comment in `WatchConfigPublisher.kt:65-72`, a comment about another PR in `IosModule.kt:40-42`, a stale comment in `watch-contract/build.gradle.kts:21-23`, `runCatching` catches `CancellationException` (`WatchConfigPublisher.kt:38`), `Configured.toString()` includes the token (`WatchLink.kt:12-18`), removing a server from history does not tell the watch (`SettingsViewModel.kt:194-197`), "Closes #1440" should be "Part of #1440" and the body is out of date.
- Suggested race fix, ready to post:
```
[minor] Suggestion: in the capability success listener, write only if the state is still the latest, so a sign-out that came in during the check isn't overwritten: `if (info.nodes.isNotEmpty() && pending === state) putState(state)`.
```
</details>

<details><summary><a href="https://github.com/music-assistant/mobile-app/pull/1459">mobile-app#1459</a> Add Wear OS companion app (Android-only) (XL, not ready yet, needs maintainer attention, no GPT result read, needs maintainer decision on GMS dependency)</summary>

_Entry written in the 14:43 UTC, Nov 30 run; human-review note updated in the 23:45 UTC, Dec 3 run._

_The 21:44 UTC, Nov 30 run: formatBCE (a maintainer) asks to **hold this PR**: #1458 goes first and inert, then a shared core module extracted in the main app, then the watch app on top. Release path and real-watch testing are needed later. Verdict **not ready yet**, status **waiting for author**._

New Wear OS app (`:wearApp`, `:watchShared`, `:watch-contract`) by a first-time contributor. Full review by three readers, whole diff read. Two confirmed problems posted; it also carries #1458's phone-side code (stack on #1458).

**Human reviews:** formatBCE (maintainer): [hold this PR](https://github.com/music-assistant/mobile-app/pull/1459) until #1458 lands and a shared core module exists; open, and now waiting on a maintainer after the author's question (see the update below).
**Update, 23:45 UTC run:** the author [replied](https://github.com/music-assistant/mobile-app/pull/1459#issuecomment-7394947545): they are working on #1458 first, still have watch connection problems, and ask whether the team wants both watch apps in one PR. That is a question for a maintainer (formatBCE's hold is still the open point), so status is **needs maintainer attention** since 22:59 UTC, Dec 3. The responder decided nothing was to be posted. Verdict unchanged: not ready yet, head unchanged.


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

<details><summary><a href="https://github.com/music-assistant/mobile-app/pull/1466">mobile-app#1466</a> Rework settings into multiple screeens (XL, almost ready, waiting for author)</summary>

_Entry written in the 21:46 UTC, Dec 3 run; updated in the 09:43 UTC, Dec 4 run (incremental review of ec9ceb5); human reviews updated in the 13:44 UTC, Dec 4 run._

**Update, head ec9ceb5 (one line changed):** `clearFocusOnScroll()` now comes before `verticalScroll(...)` in `SettingsNavRoot.kt`, so the first requested change is fixed. The locale-file and preview problems are still open (see [review](https://github.com/music-assistant/mobile-app/pull/1466#pullrequestreview-6186829948)), as are formatBCE's points; the "below" wording of `settings_about_app_description` is formatBCE's point too, so it is not posted again. GPT and Sage ran again on ec9ceb5 with the same findings as before (also minor: user docs `app-settings.md` and `.claude/settings-screen.md` still describe the old single screen). CI is green.

**Summary:** splits Settings into a menu with Connection, Local player, Car, Interface, About and Logs sub-pages on Navigation3, with a shared top bar. `SettingsScreen.kt` became `SettingsNavRoot.kt`, and the connection form moved into `ConnectScreen.kt`. Moved code keeps its behavior (state, handlers, `enabled` gates, content descriptions) and every caller of a removed symbol was checked: `TopLevelNavRoot` is the only one, and back handling plus disconnect and logout still work. No criticals. Three confirmed problems, posted. CI: build and detekt green, one `compile` run cancelled. No backlog item linked.

**Human reviews:** seadowg is the author. formatBCE (maintainer) has three open points, all waiting on the author: [Connection page empty while reconnecting](https://github.com/music-assistant/mobile-app/pull/1466#issuecomment-7363105645) (still true at the head), [Surface without `fillMaxSize`](https://github.com/music-assistant/mobile-app/pull/1466#issuecomment-7363105645) (fixed at `SettingsNavRoot.kt:179` and `:238`, not yet confirmed by formatBCE), and [new key instead of a changed `settings_about_description`](https://github.com/music-assistant/mobile-app/pull/1466#issuecomment-7390009591). remon1496 said it looks good (addressed). In the 23:45 UTC run: formatBCE left a [review with no text](https://github.com/music-assistant/mobile-app/pull/1466#pullrequestreview-6180653397) and [replied](https://github.com/music-assistant/mobile-app/pull/1466#discussion_r4793185255) on the `values-de` finding that he thinks Lokalise won't pick the hand edits up, but would delete them and leave only English. That agrees with the posted request and waives nothing; still waiting on the author. Head unchanged, no new review. The author's note on the `rememberBackStack` cast at `SettingsNavRoot.kt:87` is harmless: the stack is never empty and the title falls back to `nav_settings`.
 **08:45 UTC Dec 4 run:** the author [disagrees on the `values-*` edits](https://github.com/music-assistant/mobile-app/pull/1466#discussion_r4797317515) (thinks Lokalise overwrites them anyway) and [wants to keep the `@Preview`](https://github.com/music-assistant/mobile-app/pull/1466#discussion_r4797388807); he [acknowledged the `clearFocusOnScroll` point](https://github.com/music-assistant/mobile-app/pull/1466#discussion_r4797465467). The responder already [replied on both](https://github.com/music-assistant/mobile-app/pull/1466#discussion_r4797421690). Head unchanged, no new review. Needs a maintainer decision (formatBCE) on locale edits and the preview; neither is waived. A maintainer can also settle the question whether Lokalise really overwrites hand edits.

 **13:44 UTC Dec 4 run:** formatBCE (maintainer) answered both disputed points at ec9ceb5. He [waived the `@Preview` point](https://github.com/music-assistant/mobile-app/pull/1466#discussion_r4800353250) (the preview may stay; he asked the author to ease the guideline rule) and [confirmed the `values-*` edits must go](https://github.com/music-assistant/mobile-app/pull/1466#discussion_r4800330872): rename by deleting and adding keys, keep the locale diffs out. The responder replied on both threads at 13:27 and recorded the waiver. The next move is the author's (revert `values-*`, reconnect-state, new About key), so the status is waiting for author. Head unchanged, so no new review.

**Feedback posted:** [review on 569fff5](https://github.com/music-assistant/mobile-app/pull/1466#pullrequestreview-6179275440) with three requested changes and three inline comments.

**Review per model (team only)**
- Claude, three parts plus self-check:
  - [PROBLEM] confirmed, posted: [SettingsNavRoot.kt:241](https://github.com/music-assistant/mobile-app/blob/569fff5690630335326e0272a385dba1e89b05d4/composeApp/src/commonMain/kotlin/io/music_assistant/client/ui/compose/settings/SettingsNavRoot.kt#L241) `clearFocusOnScroll()` after `verticalScroll`, so the keyboard never closes on scroll.
  - [PROBLEM] confirmed, posted: seven `values-*` files hand-edited to rename `settings_about_description` and `settings_sendspin_intro`; the Sendspin English meaning changed while every locale keeps the old sentence under the new key.
  - [PROBLEM] waived by [@formatBCE](https://github.com/music-assistant/mobile-app/pull/1466#discussion_r4800353250), posted earlier: [SettingsItem.kt:63](https://github.com/music-assistant/mobile-app/blob/569fff5690630335326e0272a385dba1e89b05d4/composeApp/src/commonMain/kotlin/io/music_assistant/client/ui/compose/settings/SettingsItem.kt#L63) new `@Preview`.
  - Downgraded to minor: `navigateTo = { backStack.add(it) }` has no duplicate guard (`SettingsNavRoot.kt:127`); a double tap inside the animation pushes the page twice, and one extra back recovers. `NoSequentialDuplicatesBackstackAdder` already exists.
  - Downgraded to minor: the top-bar back arrow, the other sub-pages and the Car item's visibility have no test.
  - Minor: `.claude/settings-screen.md:15` names `SettingsScreen.kt`, which no longer exists. About text says "Connect to your server below" on its own page. `docs/CONTRIBUTING.md` translation guidance is unrelated to the PR. `LogsSection` takes a required parameter after a defaulted one. The top bar no longer collapses, and the trailing 16 dp spacer is gone. `ConnectScreen.kt` is 977 lines. A double space in four `subtitle =` lines. New keys are out of alphabetical order.
- GPT: ok, 3 findings (locale files, About text, preview), all matched above.
- Sage: ok, 5 findings, 4 confirmed and matched above (locale files as problem, the rename churn, the docs file name, a comment that restates the code); the others are covered.
- Copilot: off.

Ready-to-post minor (not posted):

```
[MINOR] `backStack.add(it)` has no duplicate guard, so a quick double tap on a settings row pushes the page twice. `NoSequentialDuplicatesBackstackAdder` (used by MainNavRoot) avoids that.
```

**Suggested fix for the author**

```diff
-                .verticalScroll(rememberScrollState())
-                .clearFocusOnScroll() // Close keyboard when scrolling
+                .clearFocusOnScroll() // Close keyboard when scrolling
+                .verticalScroll(rememberScrollState())
```

```
The PR branch is untrusted code from a contributor: read it before running anything from it.
Repo music-assistant/mobile-app, PR #1466, branch of seadowg's settings rework. Fix three review findings: (1) in SettingsNavRoot.kt, SettingsScreen's Column modifier, move clearFocusOnScroll() before verticalScroll; (2) revert every composeResources/values-* strings.xml to main and keep the English changes in values/strings.xml only, with a new key for any text whose meaning changed; (3) remove SettingsItemPreview in SettingsItem.kt and its unused imports. Test: ./gradlew detektAll testAndroidHostTest :androidApp:testDebug.
```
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

<details><summary><a href="https://github.com/music-assistant/server/pull/7643">server#7643</a> Expose SoundCloud public playlists on artist pages (L, almost ready, needs maintainer attention, open maintainer point)</summary>

_Entry written in the 17:46 UTC, Dec 2 run; head note updated in the 20:46 UTC run; responder review noted in the 07:02 UTC run._

**Head 71c5b82 (20:46 run):** the new commit only merges dev in; the PR's own diff is unchanged (same 5 files), so the review above still applies. CI green. A second GPT/Sage run for this head was dispatched; its results are not needed for the verdict.

**Responder (06:09 UTC, at MarvinSchenkel's `@Bot-MArley review`):** [review on 71c5b82](https://github.com/music-assistant/server/pull/7643#pullrequestreview-6164527118), counts as the post for this head. Incremental, no critical or problem findings; GPT and Sage problems rejected (no `allow_impersonation`: frontend-only command like the other per-user artist commands; the SoundCloud extra request is throttled and cached). Still open: OzGav has not confirmed the favorites fix. No new human points since.

**Summary:** incremental review of the new commit 87ba2f6, which stamps the caller's favorites on the artist playlists (copying the cached provider results first) and prefers the user's library copy from the selected account. Both earlier problems (favorites missing, SoundCloud errors read as "not found") are fixed. No critical or problem findings; GPT and Sage ok. Almost ready only because OzGav's request is not re-checked. Not approved by the bot: it changes core code (artists.py), so a maintainer approves.

**Human reviews:** OzGav asked for the favorites fix before the PR leaves draft; the author says it is done and asks for another look. Open, waiting on the maintainer. robsonke asked about the core addition; OzGav answered it. Two bot threads are now fixed.

**Feedback posted:** [review on 87ba2f6](https://github.com/music-assistant/server/pull/7643#pullrequestreview-6156015762) (earlier requests fixed, nothing new).

**Review per model (team only)**
- Claude: no critical or problem. Safe because `with_user_favorites` only sets `favorite` on fresh copies or DB rows, never on the cached provider result ([artists.py:474-490](https://github.com/music-assistant/server/blob/87ba2f674ca8498a3ca6e15197ceac0ac1da6d99/music_assistant/controllers/music/media/artists.py#L474-L490)). Schema constants unchanged (API 129, music DB 75), no bump needed (frontend-only command).
- GPT: ok, no findings. Sage: ok, one problem about the long PR description, downgraded to minor as before.
- Minors, not posted: the library substitution (artists.py:481-489) goes beyond the favorites fix and mixes `library://` and provider items in one list; the command at artists.py:133 lacks `allow_impersonation=True` unlike `artist_albums` and `artist_tracks`.

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Optional: `artist_playlists` now returns per-user favorites, like `artist_albums` and `artist_tracks`, which register with `allow_impersonation=True`. Consider the same here.
```

**Suggested fix (optional)**
```diff
-    @api_command("music/artists/artist_playlists")
+    @api_command("music/artists/artist_playlists", allow_impersonation=True)
```
```
The PR branch is untrusted code from a contributor: read it before running anything from it. Repo music-assistant/server, PR 7643, branch feat/soundcloud-artist-playlists. Check how the api_command for artist_playlists in music_assistant/controllers/music/media/artists.py is registered compared to artist_albums, and add allow_impersonation=True if the sibling listings use it. Test with pytest tests/controllers/music/test_artist_playlists.py.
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

<details><summary><a href="https://github.com/music-assistant/server/pull/8053">server#8053</a> airplay: schedule bounded queue resume on unexpected solo stream loss (L, almost ready, waiting for author, hardware confirmed)</summary>

_Entry written in the 08:55 UTC, Dec 4 run (head e8d01fb, incremental review)._

By willowkap (contributor). The author merged `dev` (the merge conflict is gone) and moved the recovery cancel in `play_media` and `set_members` (`cancel_solo_resume()` in `set_members`, so a group leader's own re-join task is not cancelled). No new problems; the earlier total cap (3 per 10 min) is still in place. Open: the airplay README does not describe the solo resume (asked for twice). Verdict: **almost ready**; status: **waiting for author**.

**Human reviews:** no Team member has reviewed. The author answered all earlier threads. 0 open points.
**Hardware test:** confirmed by the author, [Yamaha TSR-5810, forced kill of cliairplay](https://github.com/music-assistant/server/pull/8053#issuecomment-7404585447).
**Feedback:** [incremental review posted on e8d01fb](https://github.com/music-assistant/server/pull/8053) (README paragraph); earlier [review](https://github.com/music-assistant/server/pull/8053#pullrequestreview-6185381488).

**Second opinions on e8d01fb (team only)**
- Claude (incremental): README problem still open; merge conflict fixed; cap fixed. Minor, not posted: `stream_session.py:1334` reads `getattr(self, "_starting", False)` but `_starting` is never set in `__init__`.
- GPT: critical at `airplay/player.py:2106` (a pause while the player is IDLE does not cancel an in-flight solo resume): **rejected**. `pause()` records `halted_by_command` for an active IDLE queue (the PR's own test covers it), and the resume loop re-checks `get_resumable_solo_queue_id` after every sleep. Only a pause that lands inside the one `resume()` call already running could lose; not realistic. GPT problem (README): **confirmed**, same as the open request.
- OHF-Sage: problem `controllers/player_queues/controller.py:1197` (flag stuck if the pause of an IDLE queue fails): **rejected**, the next play clears `halted_by_command` and a failing pause of an idle player returns early anyway. Problem `airplay/player.py:1635` (resume logic belongs in the controller): **downgraded to minor**, a design preference on a bugfix that works with the controller's public `resume`. Problem on the three overlapping limits: **rejected**, the cap was requested in an earlier review and is documented in the code. Problem README: **confirmed** (same). Minor `_starting`: confirmed minor. Minor formatting churn at `stream_session.py:224`: minor.
- Copilot: off.

Ready-to-post minor (not posted):

```
[MINOR] `_starting` is only assigned in `start`/`add_client` and read with `getattr(self, "_starting", False)` at stream_session.py:1334. Initialising it in `__init__` and reading it directly would be clearer.
```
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

_Entry updated in the 23:46 UTC, Dec 2 run (head 5b7f1a3, rebased again onto dev)._

**Latest (head 5b7f1a3, rebased again onto dev):** the author rebased again over #8412 (WiiM fetches files). The PR's own change is identical (same 5 files, +704/-23); only offsets and context moved. The cached-status drop in `play_media`/`stop`/`select_source` and the `preferred_source` override fit #8412's `_hand_over_file_again`/`_sync_position` code, and the tests still fit. GPT and Sage ran on this head, both ok, none confirmed: preferred_source one-shot (GPT `player.py:716`, Sage `:715`) and the `source_display_name` 'Network' title (GPT `:731`) stay as decided before (known limit, the next poll corrects it, hardware-tested); own aiohttp request (Sage `:1089`) decided before; missing `_device_status_text` tests minor. Posted a [short no-new-findings review](https://github.com/music-assistant/server/pull/8233#pullrequestreview-6161176613). Verdict almost ready: only OzGav's conflict point (solved by the rebase) waits on him; first-time contributor, so a maintainer approves.

**Update:** the author rebased and resolved the conflict with #7271's position guard in `wiim/player.py` (`_ma_stream_sent` and the device status attributes now sit together; `play_media` records the handover and drops the cached status). Own change unchanged in intent, read in full on the merged result. GPT (grok-4.7) and Sage ran again on this head, both ok, none confirmed: GPT critical (`preferred_source` only applies to one update, `player.py:366`) rejected as unproven, since the SDK `play_mode` follows the device's events and the author hardware-tested on a WiiM Ultra; GPT problems on `select_source` with Network, the URI-less PLAYING guard (`:770`) and `https://` (`:1030`, the provider already uses `http_session_no_ssl` the same way) rejected as decided on the earlier head. Sage: own `getPlayerStatus` request, cached mode vs events (`sources.py:167`, at most about 15 s of lag) and no tests for `_device_status_text` (`player.py:1039`) downgraded to minor; unused `MODE_TO_SOURCE_ID` entries and `DEFAULT_OWN_HOSTS`, and the long private docstring, minor. Posted a [short review](https://github.com/music-assistant/server/pull/8233#pullrequestreview-6131777513) on the new head. Verdict almost ready: OzGav's conflict point is open until he confirms (needs maintainer attention), and it needs another maintainer's approval (first-time contributor).

Ready-to-post minor comment, if wanted:
```
MODE_TO_SOURCE_ID holds modes that input_source_for_mode never returns (airplay, dlna, network, usb, spotify, lyrion, qobuz), and DEFAULT_OWN_HOSTS is not used. A short list of just the input modes would be simpler.
```

**Summary:** n-gras's WiiM change reports physical inputs and external sessions (Tidal Connect) as the active source from the device's own status. Incremental review of d168aaf (105 lines): the earlier [PROBLEM] (stale cached status after play_media/select_source/stop) is fixed, `_invalidate_device_status` is called in all three. No new critical or problem; clean merge, no schema change. Since then the PR no longer merges cleanly onto `dev` (GitHub reports a conflict, 2 commits behind), so the verdict drops to **almost ready**, status **waiting for author**. Not auto-approved: first-time contributor, a maintainer approves.

**Human reviews:** [OzGav, 04:35 UTC Dec 1](https://github.com/music-assistant/server/pull/8233#issuecomment-7300887370): "There is a conflict to be resolved here". Open, waits on the author; nothing posted by the bot (the maintainer already said it). Hardware test confirmed in the PR body (WiiM Ultra, WiiM Amp Ultra); the d168aaf change itself is covered by unit tests only.

**Feedback posted:** [incremental review on d168aaf](https://github.com/music-assistant/server/pull/8233#pullrequestreview-6088427820) (earlier: [review on 5475bbe](https://github.com/music-assistant/server/pull/8233#pullrequestreview-6087030383); responder reply [confirming the fix](https://github.com/music-assistant/server/pull/8233#issuecomment-7218043593)).

**Team only, per model:**
- Claude: earlier problem fixed (player.py:343, 400, 456). Minors, not posted: poll racing `play_media` can re-cache the old mode for ~15-20 s (player.py:343 + 985-1004; clear after the await and drop responses older than the last invalidation); `preferred_source` lasts one update only (player.py:678-691), a following AVTransport event can flip back to the input until the next poll; with `select_source` the label can name the old mode (player.py:694-697, check the active-source branch first); private docstring `_invalidate_device_status` is 3 lines; vendor beats queue when URI empty (sources.py:181); idle device shows 'Unknown' (sources.py:186); redundant `tidal.com` fragment (sources.py:68-69); SOURCE_EXTERNAL overlaps SOURCE_UNKNOWN.
- GPT (grok-4.7 in the file): critical player.py:757 (PLAYING dropped for URI-less Network sessions, so Tidal Connect never plays) **rejected**: the guard is older code, the PR's Tidal/input paths were tested on WiiM hardware, nothing shows the failing state (unproven). Problem player.py:695 ('Network' title for an input) **rejected** as the same stale play_mode edge as the minor above.
- OHF-Sage: problem player.py:995 (own `getPlayerStatus` request instead of the pywiim client) **downgraded to minor**: works, `make_command_client` is not a drop-in for the https poll. Minors: dead `MODE_TO_SOURCE_ID` entries and `DEFAULT_OWN_HOSTS` (sources.py:29, 80), host fragment matched on the whole URL (sources.py:136), `getattr(... 'publish_ip')` (player.py:971), no test for the hex metadata mirroring (player.py:1006).
- Self-check: not run on this delta (no new critical or problem).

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

<details><summary><a href="https://github.com/music-assistant/server/pull/8282">server#8282</a> Add iHeartRadio playlists (L, almost ready, needs maintainer attention)</summary>

_Entry written in the 13:48 UTC, Dec 3 run; responder note added in the 14:48 UTC run._

@OzGav adds library playlists to the iHeartRadio provider for signed-in accounts: one collection request (limit 50), tracks from the catalog in batches of 50, read-only, tracks listed but unavailable for on-demand playback (needs #8475 to play via other services). No critical or problem findings from the review; all changes are in `providers/iheartradio` and tests, no schema or manifest change, CI green. Copilot's earlier points on malformed answers are fixed at this head (`api.py:311-313`, `library.py:86-87`, with tests).

**Question for a maintainer:** both second opinions re-raise the one-page limit of 50 collections (`library.py:76-85`), which OzGav answered on 28 Nov ([reply](https://github.com/music-assistant/server/pull/8282#discussion_r4727645466)): the endpoint has no paging info, free accounts have few playlists, he'll revisit if a user reports it. I counted it as already raised and decided by a Team member, so nothing was posted. If a maintainer confirms it is waived, the PR is ready to merge and I approve it next run (author is Team, single non-excluded provider, no hardware needed). A lead or maintainer decision is needed; I did not guess.

**Human reviews:** none besides OzGav's replies. No open points. Copilot: 3 threads answered by the author.

**Posted:** nothing new from the triage run. The responder posted a full review on this head at MarvinSchenkel's request ([review](https://github.com/music-assistant/server/pull/8282#pullrequestreview-6171341290)), with no new requested changes. The 50-playlist question still waits on a maintainer.

**Review per model (team only):**
- Claude (full, whole diff read): no critical or problem. Usage policy fine: requests per playlist are ceil(tracks/50) only for the user's own and personalized playlists, throttled and cached; library sync reads tracks only for opted-in playlists. Minors: 4-line comment merging two comments at `library.py:82-85`; comment restating `is_editable=False` at `parsers.py:269`.
- GPT: ok, 1 critical: no paging beyond 50 collections (`library.py:76`). Already raised by Copilot and answered by the author; not counted, see question above.
- OHF-Sage: ok, 1 problem: same 50-collection limit (`library.py:77`), cites [a past review](https://github.com/music-assistant/server/pull/3640#discussion_r3072722851). Same handling.

Ready-to-post minor comment, if wanted:
```
The comment at library.py:82-85 holds two comments in one; one line each would do.
```

**Hardware test:** not needed (online service)
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8284">server#8284</a> Use the saved streaming mode of an AirPlay speaker whose AirPlay record arrives late (M, almost ready, needs maintainer attention, open maintainer point, spec n/a)</summary>

_Entry written in the 07:52 UTC, Dec 2 run; hardware note updated in the 13:47 UTC, Dec 2 run; author comment noted in the 17:46 UTC, Dec 2 run._

**Summary:** the author force-pushed a new version (f5e6f12) that does what marcelveldt asked: the `streaming_mode` entry is always appended and hidden when there is nothing to choose, like `CONF_ENABLE_HIRES`. Hook, config reload and README change are gone, no /info probe. No critical or problem findings; GPT and Sage ok with no findings. Almost ready only because marcelveldt's change request (on eb0e3d6) has not been re-checked. Not approved by the bot: touches airplay, another maintainer approves.

**Human reviews:** marcelveldt requested changes on eb0e3d6 ([inline](https://github.com/music-assistant/server/pull/8284#discussion_r4744990447)); the author replied that it is implemented. Open, waiting on the maintainer. Hardware: confirmed on this head. The edited description says the author tested this version on a JBL Bar 300 with the `_airplay` record held back. At 17:02 the author added that the retest on this head went native with NTP and the speaker was not set up again; nothing else changed.

**Feedback posted:** [review on f5e6f12](https://github.com/music-assistant/server/pull/8284#pullrequestreview-6146726559) (earlier request fixed, nothing new).

**Review per model (team only)**
- Claude: no critical or problem; checked [player.py:619-630](https://github.com/music-assistant/server/blob/f5e6f120f24443d88287582adeb9388338a6eb59/music_assistant/providers/airplay/player.py#L619-L630); the stored value survives `Config.parse`, `streaming_mode` falls back to auto while not offered (player.py:224-227); other callers of `get_config_entries` only copy entries and keep `hidden`. Schema constants unchanged.
- GPT: ok, no findings. Sage: ok, no findings.
- Minors, not posted: tests 2, 4 and 5 in `test_late_airplay_record.py` (lines 124, 169, 186) are left over from the dropped hook design and pass on dev, 210 test lines for a one-entry change; the comment at line 89 about the conftest is imprecise; the `streaming_mode_options` docstring (player.py:245) says "hides the entry entirely".

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Optional: tests 2, 4 and 5 in `test_late_airplay_record.py` check behavior this change doesn't touch (no unregister, no stream stop) and would pass on `dev`. Keeping test 1 (and 3) would be enough for a one-entry change.
```
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8288">server#8288</a> Add a party mode to Hue and LIFX Lights Sync (M, almost ready, needs maintainer attention, open maintainer point)</summary>

_Entry written in the 20:43 UTC, Nov 28 run; incremental review of `0dc9339` and human reviews updated in the 04:05 UTC, Dec 3 run._

**Incremental review of `0dc9339` (04:05 UTC, Dec 3 run):** the new commit adds `_party_peak_target()` (onsets divided by `party_beats_per_change`), uses it in `update_settings` (fixes the mid-stream switch to Party that @maximmaxim345 raised), `clear_beat_schedule` and the beat path, and makes the no-beat fallback move one colour per eight onsets. Tests now run over 20 seeds and add the switch-to-party case. No new critical or problem findings; no self-check needed. GPT: ok, no findings. OHF-Sage: ok, two minors (both unconfirmed, kept as minor): the fallback easing closes a fixed 10% per `render()` call, so Hue (30 Hz) and LIFX (20 Hz) fade at different speeds ([analyzer.py:709](https://github.com/music-assistant/server/pull/8288/files)); and the party preset sets `color_gradient_spread`, `spatial_drift_per_second` and `bass_saturation_scale` that the party path never reads. Posted: [short review on `0dc9339`](https://github.com/music-assistant/server/pull/8288#pullrequestreview-6163487535) with no requested changes.

**Human reviews (04:05 UTC, Dec 3 run):** @maximmaxim345 (maintainer) [commented on `c4dd004`](https://github.com/music-assistant/server/pull/8288#pullrequestreview-6132371482) with two inline points. The author replied to both on `0dc9339` ([update_settings race](https://github.com/music-assistant/server/pull/8288#discussion_r4779517313), [seed-dependent test](https://github.com/music-assistant/server/pull/8288#discussion_r4779522314)) and the code matches the replies. As a Team member's point, both stay open until @maximmaxim345 accepts them, so the status is **needs maintainer attention** (since Dec 3, 03:28 UTC). The author also commented that they tested on their Hue lights. Addressed points: 2 (the two problems from the first review).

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

<details><summary><a href="https://github.com/music-assistant/server/pull/8426">server#8426</a> Remove replaced Tidal tracks from the collection under their original id (M, ready to merge, needs maintainer attention)</summary>

_Entry written in the 12:55 UTC, Dec 2 run; human reviews updated in the 13:48 UTC, Dec 3 run._

@jozefKruszynski's fix for [support#7309](https://github.com/music-assistant/support/issues/7309): Tidal keeps a replaced track in the collection under its original id, so a DELETE for the live id was skipped and the track came back. Sync now caches live to original id (`CACHE_CATEGORY_COLLECTION_ORIGINAL_ID`) and a track removal sends both ids in one DELETE. No critical or problem findings, both second opinions ok, no schema change. Bot-MArley already approved this head at 12:26 UTC (responder); nothing new posted. Ready for a maintainer to merge.

**Human reviews:** MarvinSchenkel approved the current head ([review](https://github.com/music-assistant/server/pull/8426#pullrequestreview)) at 13:04 UTC: maintainer approved, ready to merge. No open points.

**Posted:** [approval at 8c216d6](https://github.com/music-assistant/server/pull/8426#pullrequestreview-6150683277) (responder).

**Review per model (team only):**
- Claude (full): no critical or problem. Blast radius safe: only `library_remove` reaches `_modify_collection` (`provider.py:318-320`), only track DELETEs change, and the cache fills only from the user's own `replaceMedia` reads (`library.py:151`, `media.py:394`). No extra requests, no schema or migration need. Minors: docstring explains internals (`provider.py:395-396`); the reverse entry is not written when `resolve_live_track_id` heals by ISRC (`provider.py:459-466`), low confidence and not a regression.
- GPT: ok, 0 findings.
- OHF-Sage: ok, 1 minor: unrelated assertion swaps to named constants in `tests/providers/tidal/test_provider.py:504`. Kept as minor; the changed assertions match the new behaviour and hide no regression.

**Hardware test:** not needed
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8449">server#8449</a> Keep an AirPlay receiver that makes up a new random id at every start on one player (M, almost ready, waiting for author)</summary>

_Entry updated in the 23:46 UTC, Dec 2 run (head d0257a7, incremental review)._

**Latest (head d0257a7, incremental review):** the author pushed 2e941ab and d0257a7. Earlier critical (takeover skipped the UUID veto for every provider) is fixed: it now needs `name_identifies_device`, set only by AirPlay (`protocol_linking.py:334-340`, `airplay/player.py:147`). README problem is fixed (`controllers/players/README.md:291-301`, `airplay/README.md:176-181`). The IP problem is fixed for locally administered ids; it stays open only for two receivers that both report their real hardware MAC, same name, and the new one getting the away one's IP. Judged minor: unlikely, and a replaced speaker is arguably meant to merge. The responder's suggested 'stored vs ARP MAC differ' rule would break the Android TV case (stored MAC is the unverified random id), so don't ask for it. GPT critical 1 and Sage problem (same IP point) downgraded to minor; GPT critical 2 (first sighting stores no ARP MAC, so a return on a new IP still makes a second player) rejected: it is the documented limit, not a regression. Minor: docstring `protocol_linking.py:324-327` and README `:295-297` say 'two MACs from ARP that differ are two devices', which the code only knows when ARP differs from the reported MAC; the 'service name is unique' premise is not true for the part after `@` in the RAOP name. No new post: the PR is a draft (critical gate); the responder already replied in the threads. Next move is the author's: resolve the thread and mark it ready.

**Summary:** a new protocol of the same provider takes over an away protocol's player when the name and the MAC or old IP match (matching skipped, the replaced protocol's vetoes dropped), plus an AirPlay `_drop_receiver_restarted_under`. The AirPlay part looks sound, but the rule is in the shared player controller, so it applies to every provider, and CI fails on it: `pytest (1/3)` in `tests/providers/mpd/test_lifecycle.py::test_a_second_server_on_the_host_gets_a_player_of_its_own` (passes on dev). Not approved: first-time contributor and shared controller code. Hardware: confirmed, the author runs it on a BenQ QS01 Android TV stick on a 2.11 nightly.

**Human reviews:** none. The pr-checks bot notes the pre-commit checklist box is unticked.

**Feedback posted:** [review](https://github.com/music-assistant/server/pull/8449#pullrequestreview-6159716869) with two inline comments: [CRITICAL] takeover rule hits every provider (`protocol_linking.py:135`), [PROBLEM] old IP is used as a match (`:345`), and the README point in the body. Schema constants: none touched.

**Review per model (team only):**
- Claude: [CRITICAL] confirmed (CI failure above; Snapcast has the same pattern). [PROBLEM] IP match: confirmed. [PROBLEM] players README not updated: confirmed. [PROBLEM] controller tested only via AirPlay: **downgraded to minor**, the existing MPD test is the negative test and catches it; a direct controller test would be nice. Minors (not posted): forced ARP lookup for any provider (`lifecycle.py:1121`); `_reported_values` mixes protocol ids into the value set (`protocol_linking.py:875`); long comments and private docstrings with `:param` lists (`lifecycle.py:1118`, `provider.py:842`).
- GPT: critical "shared IP is enough even with different MACs" ([`protocol_linking.py:345`](https://github.com/music-assistant/server/blob/4bd191403b05a3aee218ec3ed3608ce3fcd12f5e/music_assistant/controllers/players/protocol_linking.py#L345)): confirmed, counted with the IP problem at problem severity (it needs two same-name receivers and a reused address); README problem: confirmed.
- OHF-Sage: same IP-only problem (confirmed) and README problem (confirmed).

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8468">server#8468</a> Keep the Bose SoundTouch notification websocket open on latin-1 frames (S, almost ready)</summary>

_Entry written in the 08:52 UTC, Dec 3 run._

**Summary:** First-time contributor maprolim fixes the SoundTouch notification websocket dropping (close 1007) on latin-1 text frames: `ws_connect(decode_text=False)` plus a UTF-8/latin-1 decode, a 1 s to 60 s reconnect backoff (was fixed 10 s), and end-of-connection logging. Code, cancellation and cleanup are correct. One problem: no test asserts `decode_text=False`. Hardware: the PR body reports the 1007 close seen on a CineMate 120 + SoundTouch adapter, counted as confirmed. Verdict **almost ready**, status **waiting for author**. Not approvable by the bot (first-time contributor, player provider).

**Human reviews:** none.

**Posted:** [review](https://github.com/music-assistant/server/pull/8468#pullrequestreview-6166541201) with the one requested change.

**Per model (team only):**
- Claude: 0 critical, 1 problem (confirmed by self-check), 5 minor. [PROBLEM] `tests/providers/bose_soundtouch/test_client.py:250`: nothing asserts `decode_text=False`; `ws_connect` is mocked, so removing the kwarg keeps tests green. Minor, not posted: `client/client/__init__.py:349-351` the close-type end_reason is rarely reached (aiohttp ends iteration on CLOSE); `:363` `UnicodeDecodeError` in the except tuple is dead; backoff beyond what the fix needs (worst-case gap 10 s to 60 s); `test_client.py:332-333` misleading comment, patch is process-wide; `decode_notification` docstring explains internals.
- GPT (ok): no findings. Sage (ok): 1 minor, backoff resets only after 60 s stable (not confirmed as problem; KISS note, same as the Claude minor).

Ready-to-post comment (minor):
```
Optional: the backoff only resets after a connection has been up for 60 s, so a speaker that drops a working connection every 30 s (like the one described here) ends up waiting up to 60 s between reconnects, longer than the old 10 s. Resetting the delay on every successful connect would be simpler and drop WS_STABLE_CONNECTION.
```
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8469">server#8469</a> Make the Bose SoundTouch remote and resume work with Music Assistant streams (L, ready to merge)</summary>

_Entry written in the 08:52 UTC, Dec 3 run; human reviews and responder note updated in the 09:49 UTC run._

**Summary:** First-time contributor maprolim changes SoundTouch `stop()` to a UPnP Stop, `play()` to a queue resume while MA streams, and forwards remote NEXT/PREV (errorUpdate 4301/4302) to the queue. All changes are inside the provider; 17 new tests, none edited. Both Codex P2 threads are fixed on this head (slow stream start, settled state after re-read). Hardware: tested on a CineMate 120 + SoundTouch Series II adapter, on 2.10.14 rather than dev. Verdict **ready to merge**, status **needs maintainer attention**; not bot-approvable (first-time contributor). Posted a review with no requested changes.

**Human reviews:** none by people; the maintainers' attention is the next step. Codex's two threads are addressed (author replied "Fixed in 569fa03", code verified). MarvinSchenkel asked for a re-review at 09:01 ([comment](https://github.com/music-assistant/server/pull/8469#issuecomment-7373055396)); it is a command, not an open point. The responder replied at 09:05 that this head is already reviewed ([reply](https://github.com/music-assistant/server/pull/8469#issuecomment-7373170608)). Head unchanged, verdict unchanged.

**Posted:** [review](https://github.com/music-assistant/server/pull/8469#pullrequestreview-6166583745).

**Per model (team only):** 
- Claude: 0 critical, 0 problem. Two problems were downgraded to minor by the self-check: (1) `player.py:733-757` remote-PLAY detection also fires on MA's own play when DLNA is hand-picked as output protocol: one extra stream restart ~1.5 s after resume, no loop; (2) `player.py:235-248` a stale PAUSED state can outlive the 5 s own-command window if the speaker's push is dropped under `_update_lock` and the next poll lands later: one restart, needs unusual timing. Suggested fix for both: set `_attr_playback_state = PLAYING` in `play_media` and gate detection on Bose being the active output. Other minor: `_resume_after_remote_play` doesn't re-check for a newer command before `resume()` (cf. Sonos lock + session_id pattern); the 15 s skip timeout is unneeded (queue next/previous return at once); remote NEXT on the last item leaves MA showing PLAYING until the next poll; resume timer not cancelled in `on_detach`; catch-up `poll()` on connect is an untracked task; `SKIP_ERROR_KEYS` belongs in `const.py`.
- GPT (ok): no findings. Sage (ok): no findings.

Ready-to-post comment (minor, not posted):
```
Optional: when DLNA is chosen as the output, MA's own pause/play goes through DLNA and never sets _last_command_at here, so the PAUSED to PLAYING change is read as a remote press and the stream restarts once. Setting the playback state to PLAYING in play_media and only treating the change as a remote press when this protocol is the active output would cover this and the dropped-update case.
```
</details>

<details><summary><b>server#8503</b> Bump `aiosendspin` to 12.1.1 to stop losing a sample when audio is resent (S) · ready to merge · needs maintainer attention</summary>

_Entry written in the 20:48 UTC, Dec 3 run._

Patch bump of `aiosendspin[server]` 12.1.0 to 12.1.1 in the sendspin manifest and `requirements_all.txt`, both consistent, PyPI pins only. The wheel diff shows a one-line frame-rounding fix in `push_stream.py` and reconnect handling for manually configured URLs in `server.py`; no public API changes, same dependencies. Used by `provider.py:1680` (`connect_to_client(url, retry_initial_connection=True)`). No findings. Not auto-approved because it changes a dependency in the sendspin provider, so a maintainer approves it. [Review posted](https://github.com/music-assistant/server/pull/8503#pullrequestreview-6178292153).

**Human reviews:** none. Only the dependency security bot commented.

**Review per model (team only):** Claude, GPT and OHF-Sage all found nothing. Release notes returned 403, so the PyPI wheels were compared directly.
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8527">server#8527</a> Show the title of a radio stream when the listener hears it (L, ready to merge, needs maintainer attention)</summary>

_Entry written in the 13:44 UTC, Dec 4 run._

**Summary:** In-band (ICY / chained Ogg) titles are held with their buffer position until the listener reaches them (60 s at most). Incremental review of fe3e083 (one commit, 45 lines; 96 lines since the full review head, about 21% of the PR, so no fresh full review is due): it resets the heard position and the pending titles when a stream gets a new buffer, which fixes the one problem of the last review. No critical or problem findings remain. Core code (streams and player_queues controllers), so a maintainer approves it. Blast radius: the weakref in `streamdetails.data` is safe because `StreamDetails.data` is `serialize="omit"` and nothing copies it; the four providers that hand off titles only touch their own keys. No schema constant changed or needed a bump.

**Human reviews:** no Team member has reviewed. The author [replied](https://github.com/music-assistant/server/pull/8527#discussion_r4800153418) that the restart bug is fixed; the responder [confirmed](https://github.com/music-assistant/server/pull/8527#discussion_r4800196777) and, at MarvinSchenkel's `recheck`, [again](https://github.com/music-assistant/server/pull/8527#issuecomment-7413761687) that nothing is open. @teancom was mentioned in the description and has not answered.

**Feedback posted:** [review on fe3e083](https://github.com/music-assistant/server/pull/8527) and the earlier [incremental review on f276d27](https://github.com/music-assistant/server/pull/8527#pullrequestreview-6189298622). Nothing new to post.

**Review per model (team only)**
- Claude (incremental): earlier [PROBLEM] heard-position state outlives a restart: **fixed** (`inband_titles.py:116-134`, test `test_stream_played_again_counts_from_its_new_buffer`).
  - Minor: private helpers `_heard_stream_position` and `_start_again_on_new_buffer` have multi-line docstrings with `:param:` lists (`inband_titles.py:100-134`).
- GPT: ok, 3 findings. **Rejected** [critical] "60 s cap never runs when the position is stuck" (`playback_tracker.py:310`): a playing player's position is reported continuously, so the early return needs a player that plays with a frozen position, and a paused stream has no new title to hand over. **Downgraded to minor** [problem] "backward jump over 5 s adds a permanent offset" (`inband_titles.py:109`): it needs a stall over 5 s, and the only effect is a title that shows a few seconds early. Minor docstring finding matches Claude's.
- Sage: ok, 2 findings. [problem] Sonos reset workaround in core streams code (`inband_titles.py:110`): **downgraded to minor**, same reasoning as above; the Sonos quirk is the reason for the offset and the position is only read here. Minor docstrings as above.
- Copilot: off.

Ready-to-post minor (not posted):

```
[MINOR] `_heard_stream_position` and `_start_again_on_new_buffer` are private helpers; a one-line docstring without the `:param:` list is enough.
```

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8528">server#8528</a> Squeezelite: offer the mute to Music Assistant again and keep it (M, ready to merge, needs maintainer attention)</summary>

_Entry written in the 08:52 UTC, Dec 4 run._

**Summary:** Offers `VOLUME_MUTE` again, saves the mute state (`CONF_STORED_MUTED`) and restores it in `setup()` before register. Safe because the pinned aioslimproto 3.6.10 mutes with zero gain, so it doesn't depend on aioslimproto#638. Tests added, none changed. No schema change. Excluded from auto-approval (squeezelite): a maintainer approves. One CI `Verify` job from an earlier push failed; the later ones passed.

**Human reviews:** none.

**Feedback posted:** [review](https://github.com/music-assistant/server/pull/8528#pullrequestreview-6186053002), no requested changes.

**Review per model (team only)**
- Claude: no critical or problem. Minor, not posted: (1) the comments at `sendspin_bridge.py:615-616` and `:993` still say muting switches the output off, which isn't true for zero-gain mute; (2) `self._mute_tracking = False` in `setup()` (`player.py:187`) does nothing, the class default is already False; (3) the `_mute_tracking` guard covers a path that barely happens, fine to keep.
- GPT: ok, none. OHF-Sage: ok, none. Copilot: off.

Hardware: [author tested on JiveLite (piCorePlayer) and a Squeezebox Radio](https://github.com/music-assistant/server/pull/8528).

Ready-to-post minor (not posted):

```
[MINOR] The comments in `sendspin_bridge.py` (around lines 615 and 993) say a mute command switches the player's output off. With the zero-gain mute that is no longer true, so they now contradict what this PR offers. Worth updating while you're here.
```

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8529">server#8529</a> Fix mDNS devices not found again after a provider reload (S, ready to merge, needs maintainer attention)</summary>

_Entry written in the 08:45 UTC, Dec 4 run._

**Summary:** the mDNS replay after a provider reload now finds services through the unexpired PTR records of each mDNS type, not through cache key names, so devices whose SRV/TXT records expired (a HEOS receiver) are found again. S (26 lines in `discovery/controller.py` plus a test), CI green. No critical or problem findings.

**Human reviews:** none. MarvinSchenkel (author, admin) asked for the review and then for the approval.

**Approval:** [approved at MarvinSchenkel's request](https://github.com/music-assistant/server/pull/8529#pullrequestreview-6185957799) on c8471c6 by the responder (08:43 UTC Dec 4). A maintainer merges (`@Bot-MArley merge` or by hand).

**Feedback posted:** [review](https://github.com/music-assistant/server/pull/8529#pullrequestreview-6185679880), no requested changes.

**Models:** Claude (responder): no critical or problem. GPT: ok, none. OHF-Sage: ok, none. Minor, not posted: the replay passes the lowercased alias key to providers (pre-existing). The GPT result file reports model grok-4.7: worth checking the workflow's model setting.
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8534">server#8534</a> Remove unused code from audio streaming (M, almost ready, waiting for author)</summary>

_Entry written in the 13:44 UTC, Dec 4 run._

**Summary:** removes the `force_flow_mode` parameter of `StreamsController.get_stream`, the unused helpers `get_silence`, `create_wave_header` and `parse_pcm_info`, `SLOW_PROVIDERS`, duplicate cache constants, an unreachable `overlay_mixed_in(flow_mode=False)` check and the `AbortFlowStream` exception. Head b6597a0 is a pure rebase of 31908a7 (force-push 13:28 UTC, same 7 files and same lines), so the earlier review (no issues) still applies and nothing new is posted. Every removed name has no remaining caller in the merged tree; the overlay check was unreachable because `item_delivery` returns early for non-file media (`controller.py:1090`). The three edited tests keep testing the same paths. No schema change. No critical or problem findings.

**Why not ready:** the PR touches `msx_bridge/audio_stream.py` (a player provider), so the hardware rule applies. The only change there drops `force_flow_mode=False`, which was already the default, and the lab covers it with virtual players only. The bot [asked once](https://github.com/music-assistant/server/pull/8534) for a real-device confirmation (13:03 UTC) and did not approve; Team members' PRs are never drafted. The approve request is for 31908a7, not the current head, so marcelveldt asks again after confirming (or a maintainer judges the default-argument removal is no device change).

**Human reviews:** none besides the author's lab-gate comment ("streams, queue and players" green). No Team approval.

**Review per model (team only)**
- Claude: no findings. GPT: ok, none. Sage: ok, none. Copilot: off.

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8537">server#8537</a> Pace live sources before ffmpeg, so a Spotify Connect skip plays sooner (S, ready to merge, needs maintainer attention)</summary>

_Entry written in the 11:43 UTC, Dec 4 run; responder note added in the 12:45 UTC run._

Wraps the CUSTOM AudioSource generator in `realtime_pcm_pacer` before it goes to ffmpeg, so go-librespot's faster-than-realtime pipe no longer pre-fills ffmpeg's input with seconds of audio. No criticals or problems. Not auto-approved: it changes core code (`controllers/streams/audio.py`) and the author is a first-time contributor, so a maintainer approves and merges. CI is green. Badge: maintainer merges.

**Human reviews:** none. No comments or reviews from people yet.

**Hardware:** confirmed. The author measured it on a Raspberry Pi 4 with go-librespot and a Sendspin player.

**Posted:** [COMMENT on a4b809c](https://github.com/music-assistant/server/pull/8537#pullrequestreview-6188598236), looks good, says a maintainer approves it. No backlog item is linked. Responder: MarvinSchenkel asked `@Bot-MArley review` at 12:00 UTC, and the responder reviewed this head at 12:07 UTC (the review linked above, with one open point: update the stale pacing docs in provider.py, the go_librespot README and audio.py, a minor).

**Blast radius:** only `_resolve_media_stream_source` CUSTOM + AUDIO_SOURCE changes ([audio.py:6410-6420](https://github.com/music-assistant/server/blob/86a5f4c/music_assistant/controllers/streams/audio.py#L6410-L6420)). Callers: the live-source buffer fill (`audio_buffer.py:694`) and the `_iter_audio_source_pcm` fallback. The paced fast path returns before `get_media_stream`, so nothing is paced twice. Safe because `realtime_pcm_pacer` only sleeps when the producer is more than the 0.5 s burst ahead and passes non-PCM through ([helpers/audio.py:431-445](https://github.com/music-assistant/server/blob/86a5f4c/music_assistant/helpers/audio.py#L431-L445)). The keepalive sits inside the pacer, so its silence stays realtime. The existing tests that run this branch use 512 bytes (inside the burst) or OGG (passes through). The test change only adds assertions. Schema: no constants changed, none needed.

**Claude:** 0 critical, 0 problem, 2 minor, both comments outside the diff that this PR makes stale (self-check: nothing to check):
- [spotify_connect/provider.py:417](https://github.com/music-assistant/server/blob/a4b809c7964ccd20b0b653b3bff79eef43241912/music_assistant/providers/spotify_connect/provider.py#L417) calls ffmpeg readrate the "single pacing authority".
- [streams/audio.py:5759](https://github.com/music-assistant/server/blob/a4b809c7964ccd20b0b653b3bff79eef43241912/music_assistant/controllers/streams/audio.py#L5759) says `-readrate` fixes a fast producer. It is still needed for NAMED_PIPE sources.

**GPT (grok-4.7):** ok, no findings.

**OHF-Sage (claude-opus-5.5):** ok, 1 minor, **confirmed**: the `-readrate` comment at [audio.py:5762](https://github.com/music-assistant/server/blob/a4b809c7964ccd20b0b653b3bff79eef43241912/music_assistant/controllers/streams/audio.py#L5762) no longer describes the pacing. Same as Claude's second minor.

Ready to post (minor, not blocking):
```
Small note, not blocking: two comments now describe the old pacing. The one at music_assistant/controllers/streams/audio.py (the "pace ffmpeg at native rate for live sources" block) says -readrate fixes a fast producer, and the one in providers/spotify_connect/provider.py calls ffmpeg readrate the single pacing authority. Rewording them to mention realtime_pcm_pacer would keep them accurate.
```
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8547">server#8547</a> Fix center and rear channels of Sendspin line-ins with 3 or 4 channels (S, almost ready, needs maintainer attention)</summary>

_Entry written in the 12:45 UTC, Dec 4 run (responder review reused)._

**Summary:** Names the FLAC channel layout for FFmpeg when a Sendspin line-in has 3 to 8 channels, so a 3-channel source keeps its center and a 4-channel source keeps its rear channels in the stereo downmix. No findings. CI green. Bugfix with `backport-to-stable`.

**Why not ready:** it changes a player provider and was tested only with a simulated line-in (no client sends more than 2 channels today), so the hardware rule is unmet: a maintainer decides if that is enough. Sendspin is excluded from auto-approval, so another maintainer approves.

**Human reviews:** none besides the author's `@Bot-MArley review` command.

**Feedback posted:** [review](https://github.com/music-assistant/server/pull/8547#pullrequestreview-6188643972) (responder), no requested changes. Hardware: `asked` (the review says a maintainer decides; the author is a Team member, so no draft).

**Review per model (team only):** Claude (responder): no findings. GPT: ok, none. OHF-Sage: ok, none. Copilot: off.
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8548">server#8548</a> Find the next playlist song from an album saved without an artist (S, ready to merge, needs maintainer attention)</summary>

_Entry written in the 12:45 UTC, Dec 4 run._

**Summary:** One-line fix in `_compare_album_metadata` ([compare.py:337](https://github.com/music-assistant/server/blob/c895dbecb788b036c5826c164ad34021144dcebb/music_assistant/helpers/compare.py#L337)): a loose compare treats an artist-less `Album` as unknown, like an `ItemMapping`, so the playable-copy path finds the track. Strict compares, album linking and dedup are unchanged. The new test fails on `dev`. No music-service requests, no schema or DB changes. Core code: another maintainer approves. CI green.

**Human reviews:** none.

**Feedback posted:** [review](https://github.com/music-assistant/server/pull/8548#pullrequestreview-6189276830), no requested changes, says it needs another maintainer's approval. No backlog item linked. Hardware: not needed.

**Backport:** recommended. `_compare_album_metadata` and the playable-copy path are identical on `stable`; the PR lacks the `backport-to-stable` label.

**Review per model (team only):** Claude: no critical or problem. Minor, not posted: the new test covers `compare_track` only, not `compare_track_evidence` via `_same_album` (compare.py:593/674); ready-to-post comment:
```
[Optional] A one-line `compare_track_evidence` assertion (LIKELY for the matching copy) would cover the `_same_album` path that this change also moves.
```
GPT: ok, none. OHF-Sage: ok, none. Copilot: off.
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8549">server#8549</a> Keep Soloist's capture sink playing when no stream reads it (M, ready to merge, needs maintainer attention)</summary>

_Entry written in the 13:44 UTC, Dec 4 run._

**Summary:** the Spotify Connect plugin on the Soloist backend stalled once the capture FIFO was full and nothing read it. The sink is now created with `use_system_clock_for_timing=yes` (opt-in `PipeSink.create(..., realtime=True)`), and `discard_unread_audio()` empties the FIFO when a player claims the source. The Spotify music provider's backend is unchanged (the `realtime` default is False). Hardware: author tested on a Raspberry Pi 4 with Soloist and a Sendspin player, with a before/after table. No usage-policy issue. No schema change. No confirmed critical or problem findings. Not auto-approvable: it changes the shared `helpers/pulse_capture.py` and the author is a first-time contributor, so a maintainer approves it.

**For a maintainer to weigh (not posted):** starting a song from the Spotify app now clips about the first 0.8 s. The realtime sink drops what the 0.5 s `PLAY_MEDIA_DEBOUNCE_S` plus the player's startup lets pass, and the discard at claim cleans the cut. Before the PR the reader-paced sink kept the opening. The PR's own table lists the 0.8 s. It is the price of fixing the hard stall; it is not in the README. A cork or suspend of the sink until a player claims it would avoid it.

**Human reviews:** none. @MarvinSchenkel asked the responder for a review; it [posted one](https://github.com/music-assistant/server/pull/8549#pullrequestreview-6190372102) on this head with no requested changes (14:06 UTC).

**Feedback posted:** the responder's review above counts as the post for this head.

**Review per model (team only)**
- Claude: [PROBLEM] "start from the Spotify app loses the opening" (`provider.py:516`, `soloist/backend.py:525`): **downgraded to minor** by the self-check: real (about 0.8 s) but caused by the realtime sink, a deliberate trade-off, and the discard is not the cause. The second claim, 0.7 s lost on a mid-song reopen: **rejected** (the loss equals the reopen gap, tens of milliseconds, `provider.py:118-121`). Minor: the `discard_unread_audio` docstring precondition (`pulse_capture.py:469`) is not guaranteed while an old ffmpeg may still read.
- GPT: ok, 1 finding (drain steals samples on a reopen of a playing session, `provider.py:515`): **rejected**, same reason as Claude's second claim.
- Sage: ok, 1 finding (intro loss, `backend.py:525`): **downgraded to minor**, same point as Claude's.
- Copilot: off.

Ready-to-post minor (not posted):

```
[MINOR] Starting a song from the Spotify app now loses about the first 0.8 s, because the realtime sink drops audio until the player claims the source. That may be fine as the price of the stall fix, but a line about it in the Soloist README would help whoever hears the first second missing.
```

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8550">server#8550</a> Fix missing Sonos artwork in the web app for playback started outside Music Assistant (M, ready to merge, needs maintainer attention)</summary>

_Entry written in the 13:44 UTC, Dec 4 run._

**Summary:** when a Sonos speaker reports `http://` artwork that is not one of Music Assistant's own URLs (typically its LAN-only `getaa` URL for playback from the Sonos app or phone AirPlay), the player now wraps it in an imageproxy URL, as the AirPlay provider does, so the web app and remote access can load it. https URLs and own URLs stay as they are. One new `elif` (`player.py:1841`) and one private helper (`_proxied_artwork_url`, `player.py:3753`). Blast radius: single caller, and it only rewrites `current_media.image_url` as the speaker reports it; what Music Assistant sends to Sonos is unchanged. The edited AirPlay-sender test now expects the proxied URL (intended) and a pass-through test was added. No schema change. No findings.

**Hardware:** Sonos is a player provider; the author (Team member) says he tested it on a lab Sonos Play:1 (S2 17.2.7) with playback started outside Music Assistant, and the lab gate is green. Confirmed.

**Human reviews:** none besides the author. MarvinSchenkel asked with `@Bot-MArley approve`; Bot-MArley [approved](https://github.com/music-assistant/server/pull/8550) f0d8873 at 13:32 UTC (after a comment review at 13:23). A maintainer merges. Backport: a bugfix that is contained to the provider; likely a clean pick onto `stable`, not checked.

**Review per model (team only)**
- Claude: no findings. GPT: ok, none. Sage: ok, none. Copilot: off.

</details>

<details><summary><a href="https://github.com/music-assistant/support/pull/6929">support#6929</a> Bump actions/setup-python from 7.0.0 to 7.1.0 (S, auto approved)</summary>

_Entry written in the 14:45 UTC, Nov 16 run._

A dependabot minor bump of the pinned action in 5 workflows. The release notes add mirror inputs, with no breaking changes. Only this action changed. CI (Test ma_triage) is green. GPT and OHF-Sage: ok, no findings. **Approved:** [review](https://github.com/music-assistant/support/pull/6929#pullrequestreview-5922071901) (it landed on the retry).

</details>

