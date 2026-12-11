## Run summary

Run of 2026-12-11 19:44 UTC (gate-woken, routine; two PRs, both reviewed and posted on Actions). Posted, approved and queued nothing myself: Actions already posted a review on each head.

- **Needs maintainer attention (new):** server#8914 (almost ready): airplay-cli v0.5.25 bump in the Dockerfile, no findings, but no real AirPlay speaker test recorded (the posted review asks for one). Not auto-approved: the server rules only cover a single provider folder and AirPlay is excluded, so a maintainer approves it. Still waiting on a maintainer from earlier runs: server#8911, server#8913, mobile-app#1525, server#8908, server#8909, server#8912, server#8896, server#8874.
- **Waiting for author:** server#8786 (almost ready, XL): the historical play import for the Last.fm skill. One problem is posted: the capped-search check needs 50 results, so Spotify and Apple Music never trigger the title fallback. No maintainer has reviewed it yet. Also waiting: mobile-app#1530.
- **Question for a maintainer:** server#8786 is the server and MCP side of [backlog#624](https://github.com/music-assistant/backlog/issues/624), but that item describes a Statistics-page import, so it only partly overlaps. I made no board offer. Link it to #624, or add a new item?
- Auto-approved this run, reporter replies, schema collisions: none.
- Failures: none. Second opinions were ok on both heads.
- Support issues needing a maintainer: see [SUPPORT.md](SUPPORT.md).

<!-- The matrix below is built by scripts/dashboard.py from state.json: don't edit it. -->

| status | ready to merge | almost ready | not ready yet | auto approved |
|---|---|---|---|---|
| needs maintainer attention | [frontend#2615](https://github.com/music-assistant/frontend/pull/2615) Add MilkDrop preset curator with live preview to the visualizer settings (L, 🔴 22.6d); [frontend#2617](https://github.com/music-assistant/frontend/pull/2617) MilkDrop visualizer on cast dashboards (XL, 🔴 22.6d, behind main); [frontend#3164](https://github.com/music-assistant/frontend/pull/3164) Add the allow explicit content switch to user management (S, 🔴 28.4d, behind); [frontend#3178](https://github.com/music-assistant/frontend/pull/3178) Show public playlists on supported artist pages (M, 🔴 18.3d, Waiting on backend label); [frontend#3333](https://github.com/music-assistant/frontend/pull/3333) Add track release year rule to smart playlists (M, 🔴 16.5d, behind main); [frontend#3553](https://github.com/music-assistant/frontend/pull/3553) Show the time under the pointer when hovering any seekable timeline (S, 🟡 6.8d, needs maintainer approval: not a bot dependency bump; a maintainer approves it); [local-audio-addon#69](https://github.com/music-assistant/local-audio-addon/pull/69) Make the standalone Compose project the default and add a PulseAudio example (L, 🟡 6.8d); [mobile-app#1522](https://github.com/music-assistant/mobile-app/pull/1522) Drop the cached data when a new session has another server or user (L, maintainers merge); [mobile-app#1523](https://github.com/music-assistant/mobile-app/pull/1523) Add the Known servers list and sign in with one tap (XL, stacked on #1522 (base drop-cache-on-other-server)); [server#8874](https://github.com/music-assistant/server/pull/8874) Improved search for local media (XL, needs maintainer approval: XL size and first-time contributor: a maintainer approves it, first-time contributor); [server#8893](https://github.com/music-assistant/server/pull/8893) Keep an album's details when one of its tracks is refreshed (M, needs maintainer approval: it changes core code and the author is a maintainer, so another maintainer approves it); [server#8894](https://github.com/music-assistant/server/pull/8894) Add Podcast feed login feature (L, needs maintainer approval: it changes shared code (helpers/podcast_parsers.py) outside a single provider folder; another maintainer approves it); [server#8909](https://github.com/music-assistant/server/pull/8909) Match a combined artist credit to a track's separate artists (M, needs maintainer approval: it changes core code in controllers/music/controller.py and helpers/compare.py, so a maintainer approves it); [server#8911](https://github.com/music-assistant/server/pull/8911) Update Yandex Music provider to v3.9.1: My Waves and Music Catalog browse hubs (L, needs maintainer approval: it also changes the shared translation files (translations/en.json and references.json), outside the provider folder, unresolved conversations?); [server#8912](https://github.com/music-assistant/server/pull/8912) Bump aiohttp from 3.14.4 to 3.14.5 (S, needs maintainer approval: it changes dependencies (requirements_all.txt, pyproject.toml, a manifest) and a person opened it, so a maintainer approves it, maintainer merges); [server#8913](https://github.com/music-assistant/server/pull/8913) Show the titles of a live source on a player that shows stream titles (L, needs maintainer approval: it changes core code (streams controller, player protocol) and the Sonos S1 provider, and the author is a first-time contributor, first-time contributor, S2 untested on hardware); [support#6763](https://github.com/music-assistant/support/pull/6763) Bump actions/setup-node from 7.0.0 to 7.1.0 (S, 🔴 56.3d); [support#6764](https://github.com/music-assistant/support/pull/6764) Bump actions/create-github-app-token from 3.2.0 to 3.3.0 (S, 🔴 56.3d); [support#6765](https://github.com/music-assistant/support/pull/6765) Bump actions/download-artifact from 8.0.1 to 8.0.2 (S, 🔴 56.3d); [support#6766](https://github.com/music-assistant/support/pull/6766) Bump actions/upload-artifact from 7.0.1 to 7.0.2 (S, 🔴 56.3d); [support#6929](https://github.com/music-assistant/support/pull/6929) Bump actions/setup-python from 7.0.0 to 7.1.0 (S, 🔴 42.3d) | [aioslimproto#626](https://github.com/music-assistant/aioslimproto/pull/626) Let a host set the alarm a SqueezePlay player keeps itself (M, open maintainer point, scope question for author, author answered scope question); [frontend#3049](https://github.com/music-assistant/frontend/pull/3049) Rework the player options page (L, 🔴 47.1d); [mobile-app#1525](https://github.com/music-assistant/mobile-app/pull/1525) Keep the secrets in the Keychain and in a Keystore-sealed vault (L, stacked on #1523 (base known-servers), maintainer to decide: real-device test needed?); [server#5928](https://github.com/music-assistant/server/pull/5928) Cast dashboard support for the MilkDrop visualizer (L, 🔴 25.3d, behind dev, open maintainer point); [server#6434](https://github.com/music-assistant/server/pull/6434) Add dark and monochrome icon variants for providers, audit and correct others (resolves backlog #158) (L, behind dev, open maintainer point, spec 1/1, OzGav finishing the icons himself); [server#7557](https://github.com/music-assistant/server/pull/7557) Add an allow explicit setting to the user record (XL, 🔴 21.3d, needs maintainer approval: XL, core code and many files, author is a first-time contributor: another maintainer approves it, open maintainer point, spec 12/14, maintainer merges after 2.11); [server#7643](https://github.com/music-assistant/server/pull/7643) Expose SoundCloud public playlists on artist pages (L, 🔴 9.1d, needs maintainer approval: changes core code in artists.py; a maintainer approves it, open maintainer point, needs maintainer approval: changes core code); [server#7901](https://github.com/music-assistant/server/pull/7901) Keep the DLNA renderer of a Sonos headphone zone off the speaker (L, needs maintainer approval: sonos provider, first-time contributor: a maintainer approves it, reviewed on Actions, open maintainer point); [server#8133](https://github.com/music-assistant/server/pull/8133) Add track release year filter to smart playlists (M, open maintainer point, maintainer suggests holding); [server#8307](https://github.com/music-assistant/server/pull/8307) Don't append an Audiobookshelf subtitle that only repeats the series position (S, 🔴 11.7d, OzGav: will be closed soon, no follow-up); [server#8863](https://github.com/music-assistant/server/pull/8863) Add an OpenID Connect client for the authorization code flow (L, needs maintainer approval: changes core code (music_assistant/helpers/oidc.py), outside a single provider folder, from a first-time contributor, spec 2/2, maintainer approves); [server#8896](https://github.com/music-assistant/server/pull/8896) Add an artist order that plays top tracks in rank order (M, needs maintainer approval: author is a contributor; one problem is open, open maintainer point); [server#8908](https://github.com/music-assistant/server/pull/8908) Keep live stream now-playing info up to date on players without a position (M, hardware: no-position case untested); [server#8914](https://github.com/music-assistant/server/pull/8914) Update airplay-cli to v0.5.25 (S, needs maintainer approval: changes the Dockerfile, not a provider folder, and the AirPlay playback test is unconfirmed, maintainer merges, hardware test needed) | [server#7764](https://github.com/music-assistant/server/pull/7764) Remove the vocals from tracks in the Party plugin's karaoke mode (XL, 🔴 25.1d, behind); [server#8306](https://github.com/music-assistant/server/pull/8306) Play local Dolby Atmos (E-AC-3) files on Sonos home theater speakers (L, 🔴 12.1d, needs maintainer approval: first-time contributor, sonos provider and a product decision on core fit) | [client#376](https://github.com/music-assistant/client/pull/376) ⬆️ Update music-assistant-models to 1.1.258 (S); [client#382](https://github.com/music-assistant/client/pull/382) ⬆️ Update music-assistant-models to 1.1.260 (S); [client#383](https://github.com/music-assistant/client/pull/383) ⬆️ Update music-assistant-models to 1.1.261 (S); [client#384](https://github.com/music-assistant/client/pull/384) ⬆️ Update music-assistant-models to 1.1.262 (S); [frontend#3602](https://github.com/music-assistant/frontend/pull/3602) Show the log levels and Play &amp; queue settings in columns on wide screens (M); [frontend#3603](https://github.com/music-assistant/frontend/pull/3603) Let a row of choice buttons fill its setting (S); [frontend#3604](https://github.com/music-assistant/frontend/pull/3604) Give the name of a setting the full width of its row (S); [frontend#3606](https://github.com/music-assistant/frontend/pull/3606) Use Discover's scroll rows for the marketplace suggestions (M); [frontend#3607](https://github.com/music-assistant/frontend/pull/3607) Share smart playlists with your household, like built-in playlists (M); [frontend#3610](https://github.com/music-assistant/frontend/pull/3610) Reload an outdated tab when a page no longer loads after an update (S, maintainer merges); [frontend#3611](https://github.com/music-assistant/frontend/pull/3611) Remove sidebar shortcuts to deleted items (S); [frontend#3612](https://github.com/music-assistant/frontend/pull/3612) Keep a smart playlist's track limit when you edit its rules (S); [server#8493](https://github.com/music-assistant/server/pull/8493) Fix Tidal tracks skipping a few seconds when a segment download fails (L); [server#8542](https://github.com/music-assistant/server/pull/8542) Encode audio for a player in one place in the streams controller (M); [server#8544](https://github.com/music-assistant/server/pull/8544) Keep a busy or refused source from showing up as a broken stream (S); [server#8545](https://github.com/music-assistant/server/pull/8545) Close the source stream right away when a player stops listening (M); [server#8551](https://github.com/music-assistant/server/pull/8551) Move the code that works out a track's length into its own file (L); [server#8552](https://github.com/music-assistant/server/pull/8552) Move the item claims of the streams into their own class (M); [server#8558](https://github.com/music-assistant/server/pull/8558) Keep a resumed track seekable on speakers that play files or HLS (M); [server#8564](https://github.com/music-assistant/server/pull/8564) Ask Spotify for the account's country by name (S); [server#8567](https://github.com/music-assistant/server/pull/8567) Don't remember fanart.tv errors as missing artwork (M); [server#8568](https://github.com/music-assistant/server/pull/8568) Prepare routing metadata requests through the Music Assistant proxy (switched off) (XL); [server#8573](https://github.com/music-assistant/server/pull/8573) Keep Guess the Song wrong answers from unrelated search results (M); [server#8578](https://github.com/music-assistant/server/pull/8578) Fix ARD Sounds podcasts failing to open from search (S); [server#8580](https://github.com/music-assistant/server/pull/8580) Let an admin sync a music source that is not shared with them (S); [server#8581](https://github.com/music-assistant/server/pull/8581) Show the current tracks of a Tidal mix (M); [server#8583](https://github.com/music-assistant/server/pull/8583) Show the new state of DLNA players right after play, pause or stop (M); [server#8587](https://github.com/music-assistant/server/pull/8587) Route LRCLIB and fanart.tv lookups through the Music Assistant proxy (switched off) (M); [server#8595](https://github.com/music-assistant/server/pull/8595) Rank Spotify tracks as lossless when Spotify plays them lossless (M); [server#8597](https://github.com/music-assistant/server/pull/8597) Mask the requested url in ffmpeg's verbose request log lines (S); [server#8604](https://github.com/music-assistant/server/pull/8604); [server#8606](https://github.com/music-assistant/server/pull/8606) Keep a used-up proxy budget from holding back a provider's other requests (M); [server#8607](https://github.com/music-assistant/server/pull/8607) Route Apple Music catalog lookups through the Music Assistant proxy (switched off) (M); [server#8608](https://github.com/music-assistant/server/pull/8608) Bump astral-sh/setup-uv from 10.4.0 to 10.4.2 (S); [server#8609](https://github.com/music-assistant/server/pull/8609) Bump alexapy from 1.37.0 to 1.40.0 (S); [server#8611](https://github.com/music-assistant/server/pull/8611) Bump chardet from 7.6.0 to 7.7.0 (S); [server#8612](https://github.com/music-assistant/server/pull/8612) Faster playlist migration with Prefer local: skip streaming searches for songs found locally (L); [server#8613](https://github.com/music-assistant/server/pull/8613) Show the fallback cover when an image's source is not loaded (M); [server#8616](https://github.com/music-assistant/server/pull/8616) Give the list of kept streams its own file and names that fit (L); [server#8617](https://github.com/music-assistant/server/pull/8617); [server#8618](https://github.com/music-assistant/server/pull/8618) Route Spotify catalog lookups through the Music Assistant proxy (switched off) (L); [server#8619](https://github.com/music-assistant/server/pull/8619) Mask decryption keys and cookies in ffmpeg's verbose log lines (M); [server#8625](https://github.com/music-assistant/server/pull/8625) Align the VRT MAX tracklist with the audio that is served (L); [server#8626](https://github.com/music-assistant/server/pull/8626) Serve the VRT MAX station logos at a rendition instead of full size (S); [server#8627](https://github.com/music-assistant/server/pull/8627) Find a VRT MAX station by the names other directories use (M); [server#8628](https://github.com/music-assistant/server/pull/8628) Share the crossfade size and mode rules between the two queue streams (L); [server#8631](https://github.com/music-assistant/server/pull/8631) Check a stream request for a queue in one shared step (M); [server#8632](https://github.com/music-assistant/server/pull/8632) Split the volume normalization setup out of the queue item stream (M); [server#8633](https://github.com/music-assistant/server/pull/8633) Make the radio title timing test independent of how fast it runs (S); [server#8635](https://github.com/music-assistant/server/pull/8635) Make what clicking an item does a personal setting (M); [server#8636](https://github.com/music-assistant/server/pull/8636) Keep a Music Quiz round's result and fastest answer fixed once it's revealed (M); [server#8637](https://github.com/music-assistant/server/pull/8637) Only give the Music Quiz closest call award to real close calls (S); [server#8638](https://github.com/music-assistant/server/pull/8638) Make the streams README easier to read (M); [server#8640](https://github.com/music-assistant/server/pull/8640) Don't count the saved power and mute of a squeezelite player as a user setting (S); [server#8641](https://github.com/music-assistant/server/pull/8641) Remove the unused lyrics parameter of the TIDAL track parser (S); [server#8646](https://github.com/music-assistant/server/pull/8646) Spotify lookups the proxy answers no longer wait their turn (L); [server#8647](https://github.com/music-assistant/server/pull/8647) Explain the audio buffer and the audio handling in the streams README (S); [server#8650](https://github.com/music-assistant/server/pull/8650) Hide audio settings for screens, lights and audio inputs (M); [server#8653](https://github.com/music-assistant/server/pull/8653) Don't set up a player for a device that went away while it waited (S); [server#8659](https://github.com/music-assistant/server/pull/8659) Let the provider proxy answer MusicBrainz lookups in one go (XL); [server#8660](https://github.com/music-assistant/server/pull/8660) Send squeezelite players set to mono, left or right one channel in a group (M); [server#8661](https://github.com/music-assistant/server/pull/8661) ⬆️ Update music-assistant-models to 1.1.259 (S); [server#8666](https://github.com/music-assistant/server/pull/8666) Ask to switch to Spotify Soloist when Spotify refuses an account on librespot (M); [server#8667](https://github.com/music-assistant/server/pull/8667) Route TheAudioDB lookups through the Music Assistant proxy (switched off) (M); [server#8670](https://github.com/music-assistant/server/pull/8670) Route RadioBrowser lookups through the Music Assistant proxy (switched off) (M); [server#8674](https://github.com/music-assistant/server/pull/8674) Share the ffmpeg check and the encoder bypass of the stream tests (S); [server#8676](https://github.com/music-assistant/server/pull/8676) Keep playback smooth while large podcasts and library listings load (M); [server#8681](https://github.com/music-assistant/server/pull/8681) No server error when a speaker asks for a live source that is gone (M); [server#8682](https://github.com/music-assistant/server/pull/8682) Clearer names in the streams code for the streams of a queue (S); [server#8685](https://github.com/music-assistant/server/pull/8685) Give a Sendspin speaker its own player again when it leaves a set during its setup (M); [server#8690](https://github.com/music-assistant/server/pull/8690) Move Spotify Connect playback to the player that selects it, at its position (L); [server#8691](https://github.com/music-assistant/server/pull/8691) Fix a MusicBrainz test that counted a repeated search (S); [server#8695](https://github.com/music-assistant/server/pull/8695) Keep the cache when the library database is upgraded (M); [server#8702](https://github.com/music-assistant/server/pull/8702) Show the release year of tracks in Music Assistant playlists (M); [server#8706](https://github.com/music-assistant/server/pull/8706) End a continuous or live source stream cleanly when its encode fails (M); [server#8710](https://github.com/music-assistant/server/pull/8710) Let a user with limited music sources start a live source from Home Assistant (S); [server#8711](https://github.com/music-assistant/server/pull/8711) Fix an AirPlay test that made other tests fail at random (S); [server#8716](https://github.com/music-assistant/server/pull/8716) Tidy up the single-track stream code (M); [server#8717](https://github.com/music-assistant/server/pull/8717) Pace RadioBrowser requests (M); [server#8719](https://github.com/music-assistant/server/pull/8719) Keep Internet Archive lookups on the Music Assistant proxy after a download error (switched off) (M); [server#8720](https://github.com/music-assistant/server/pull/8720) Local files: work out a missing album artist from the album's own tracks (XL); [server#8739](https://github.com/music-assistant/server/pull/8739) Remove the codec self-assignment in _get_media_stream and test it with real ffmpeg (M); [server#8743](https://github.com/music-assistant/server/pull/8743) Make two timing-sensitive tests independent of machine load (S); [server#8756](https://github.com/music-assistant/server/pull/8756) Local files: better titles, artists and track numbers for files without tags (XL); [server#8760](https://github.com/music-assistant/server/pull/8760) Update Yandex Station provider to v1.8.1: skip link-local addresses when selecting Glagol host (M); [server#8764](https://github.com/music-assistant/server/pull/8764) Fix missing untrusted code warning when pairing Sendspin devices (S); [server#8767](https://github.com/music-assistant/server/pull/8767) Local files: album and artist from the folder for files without those tags (L); [server#8772](https://github.com/music-assistant/server/pull/8772) Keep a WiiM that plays over Squeezelite in its sync group (M); [server#8775](https://github.com/music-assistant/server/pull/8775) Drop playlist artwork the built-in provider refuses to serve (M); [server#8778](https://github.com/music-assistant/server/pull/8778) Measure radio stations again on every play with Automatic volume normalization (M); [server#8783](https://github.com/music-assistant/server/pull/8783) Make the Sendspin timer tests independent of machine load (M); [server#8789](https://github.com/music-assistant/server/pull/8789) Measure items without a loudness value under Measured loudness (M); [server#8790](https://github.com/music-assistant/server/pull/8790) Check the chime address and the player access of two player commands (M); [server#8791](https://github.com/music-assistant/server/pull/8791) Keep playlists in your Endless Mix when their service is briefly unavailable (M); [server#8792](https://github.com/music-assistant/server/pull/8792) Correct the players controller README (M); [server#8793](https://github.com/music-assistant/server/pull/8793) Bring the player queues README in line with the code (L); [server#8795](https://github.com/music-assistant/server/pull/8795) Make the player scenario texts match their tests (L); [server#8798](https://github.com/music-assistant/server/pull/8798) Keep saved queues longer than 30 days (M); [server#8800](https://github.com/music-assistant/server/pull/8800) Play each track of a genre only once (M); [server#8801](https://github.com/music-assistant/server/pull/8801) Fix "Play next", "Move to end" and "Remove" on a stopped queue (L); [server#8802](https://github.com/music-assistant/server/pull/8802) Switching shuffle off puts the queue back in its original order (L); [server#8803](https://github.com/music-assistant/server/pull/8803) Show a newly formed speaker group right away instead of after two seconds (M); [server#8806](https://github.com/music-assistant/server/pull/8806) Fix the position of a repeating track on players that play one continuous stream (M); [server#8808](https://github.com/music-assistant/server/pull/8808) Tidy up the player queue tests (M); [server#8809](https://github.com/music-assistant/server/pull/8809) Test that saved queues keep restoring after an upgrade (XL); [server#8813](https://github.com/music-assistant/server/pull/8813) Remember "play next" picks and the Smart Fades order after a restart (M); [server#8814](https://github.com/music-assistant/server/pull/8814) Add tests that keep the queue's usage policy guards in place (M); [server#8817](https://github.com/music-assistant/server/pull/8817) Show a clear message when a queue item can no longer be moved or removed (M); [server#8832](https://github.com/music-assistant/server/pull/8832) Identify more albums on MusicBrainz by their barcode (M); [server#8840](https://github.com/music-assistant/server/pull/8840) Tidy up how announcements remember and restore what a player was doing (L); [server#8845](https://github.com/music-assistant/server/pull/8845) Fix builtin playlist tracks playing from the wrong Local files source while a share is down (M); [server#8848](https://github.com/music-assistant/server/pull/8848) Refresh the Plex Discover rows after a library change is synced (S); [server#8866](https://github.com/music-assistant/server/pull/8866) No false 'running out of audio' warning for a Sonos speaker that plays on (M); [server#8867](https://github.com/music-assistant/server/pull/8867) Less stutter risk during Local files metadata updates of big artists (L); [server#8868](https://github.com/music-assistant/server/pull/8868) Keep the next track playing when a speaker group gets a new leader (L); [server#8878](https://github.com/music-assistant/server/pull/8878) Keep live radio now-playing info up to date on Sonos S1 (S); [server#8881](https://github.com/music-assistant/server/pull/8881) Alexa: ask the skill to start in French instead of only naming it (S); [server#8886](https://github.com/music-assistant/server/pull/8886) Release candidates from their own rc branch, so stable stays the stable line (XL); [server#8890](https://github.com/music-assistant/server/pull/8890) Alexa: let alexapy restore the saved Amazon session (M, maintainer merges); [server#8899](https://github.com/music-assistant/server/pull/8899) Add missing player information to ListenBrainz scrobble reports (S, maintainer merges) |
| waiting for author |  | [frontend#3171](https://github.com/music-assistant/frontend/pull/3171) Release the visualizer's GL context when it is destroyed (S, draft); [frontend#3180](https://github.com/music-assistant/frontend/pull/3180) Add a black theme for OLED screens (M, behind main, merge conflict); [mobile-app#1530](https://github.com/music-assistant/mobile-app/pull/1530) Android Auto: fix lists that load forever on large libraries (L, first-time contributor, real-device test pending); [server#7316](https://github.com/music-assistant/server/pull/7316) Sync Audible app listening progress into Music Assistant (XL, draft, behind); [server#7871](https://github.com/music-assistant/server/pull/7871) Guard the Home Assistant username auto-link (M, needs maintainer approval: changes core code outside providers (webserver controller); another maintainer approves it, reviewed on Actions); [server#8098](https://github.com/music-assistant/server/pull/8098) Keep the own names of Sendspin players that share a MAC address (M); [server#8449](https://github.com/music-assistant/server/pull/8449) Keep an AirPlay receiver that makes up a new random id at every start on one player (L, needs maintainer approval: it changes core code in the players controller and the author is a CONTRIBUTOR; a maintainer approves it, open maintainer point, reviewed on Actions); [server#8786](https://github.com/music-assistant/server/pull/8786) Add historical play import to statistics and MCP (XL, needs maintainer approval: XL and touches core controllers, so it needs another maintainer's approval, board question) | [mobile-app#1459](https://github.com/music-assistant/mobile-app/pull/1459) Add Wear OS companion app (Android-only) (XL, merge conflict, needs maintainer approval: XL, first-time contributor, new app, maintainer hold, on hold per maintainer, open maintainer point); [server#7986](https://github.com/music-assistant/server/pull/7986) New Music Provider: Live Phish (XL, draft, behind dev, needs maintainer approval: new provider and verdict not ready); [server#8555](https://github.com/music-assistant/server/pull/8555) Sync Hue lamps on Zigbee2MQTT without a Hue bridge (XL, open maintainer point) |  |

**Drafts:** [frontend#2896](https://github.com/music-assistant/frontend/pull/2896) Show clear sign-in errors for disabled accounts and too many attempts; [server#6805](https://github.com/music-assistant/server/pull/6805) Local files: import the rating embedded in file tags as the favorite flag (POPM); [server#6949](https://github.com/music-assistant/server/pull/6949) Add Alexa Devices player provider; [server#7445](https://github.com/music-assistant/server/pull/7445) Enable Home app volume control for MA-owned HomePod sessions; [server#7486](https://github.com/music-assistant/server/pull/7486) Require Home Assistant 2026.12 for the MCP server link; [server#7824](https://github.com/music-assistant/server/pull/7824) Limit redirect sign-ins and password failures per source; [server#7825](https://github.com/music-assistant/server/pull/7825) Stop a bad auth database version from wiping all accounts; [server#7826](https://github.com/music-assistant/server/pull/7826) Add the auth provider base class and its wiring; [server#7858](https://github.com/music-assistant/server/pull/7858) Add identity storage and a user email to the auth database; [server#7872](https://github.com/music-assistant/server/pull/7872) Move the Home Assistant sign-in into the hass_auth provider; [server#7873](https://github.com/music-assistant/server/pull/7873) Derive the sign-in callback URL from how the server was reached; [server#7874](https://github.com/music-assistant/server/pull/7874) Hand back a one-time code instead of the login token

### Per PR

<details><summary><a href="https://github.com/music-assistant/aioslimproto/pull/626">aioslimproto#626</a> Let a host set the alarm a SqueezePlay player keeps itself (M, almost ready, needs maintainer attention)</summary>

_Entry written in the 12:43 UTC, Nov 28 run; human reviews updated in the 06:56 UTC, Dec 9 run._

By @PeterPablo, head `81cd24f` (CI green; `Verify` fails only for a missing `new-feature` label). Adds `set_alarm()`, `clear_alarm()` and `alarm_fields()` so a host can arm the alarm of a Squeezebox Radio/Touch/Controller/Boom. Since the last review the author carried the alarm over to the next connection in `server.py` (with tests): the earlier problem is **fixed**. No critical or problem finding left. Hardware: confirmed (Squeezebox Radio, PR body).

**Questions for a maintainer:** scope (should the library hold this SqueezePlay-only alarm; a 2024 comment said MA won't chase original-Squeezebox quirks, though main merges Radio/Touch fixes now); a repeating alarm keeps sending a past `alarm_next` until the host sets it again (can't be settled by reading).

**Human reviews:** @marcelveldt (Team, lead) [asked on Dec 6 01:57 UTC](https://github.com/music-assistant/aioslimproto/pull/626#issuecomment-7449580545) what the intent is, since MA has no alarm support and cannot use this. [@PeterPablo answered on Dec 9 06:53 UTC](https://github.com/music-assistant/aioslimproto/pull/626#issuecomment-7543006960): MA will never call it; the caller is a host-side script driven by Home Assistant helpers, the device rings the alarm, and today it works around the library with a local `cli.py` patch. They offer to close the PR if the library should not carry a capability MA cannot use. Open, now waiting on a maintainer (the scope decision); the verdict stays at best almost ready until it is settled. 1 open point, 1 addressed.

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


**Update, 01:44 UTC Dec 5 run:** none open. Only labels changed this run; earlier review stands (reconnect carry-over fixed at 81cd24f).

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

_Entry written in the 17:43 UTC, Dec 6 run._

Adds a Playlists row to artist pages, shown only when a mapped provider advertises `artist_playlists`. It reuses the shared shelf, row preferences, source picker and per-source artist ID. Only minor points remain. The PR has the `Waiting on backend` label, so a maintainer decides when it merges.

**Human reviews:** no human reviews. The author is a first-time contributor, so the bot does not approve it.

**Feedback posted:** [review on 7daf9f5](https://github.com/music-assistant/frontend/pull/3178#pullrequestreview-6211913141) (posted by Actions: no requested changes).

**Review per model (team only), minor, not posted:**
- Claude + Sage: stale comment above `subtitle` in [ReleaseShelf.vue:158](https://github.com/music-assistant/frontend/blob/7daf9f5539e0269d070e1a4693415698e62646df/src/components/details/ReleaseShelf.vue#L158), which still says each card shows its type.
- Sage: the playlists shelf has no `empty-message` ([ArtistDetails.vue:34](https://github.com/music-assistant/frontend/blob/7daf9f5539e0269d070e1a4693415698e62646df/src/views/ArtistDetails.vue#L34)); no test for the new owner subtitle ([ReleaseShelf.vue:162](https://github.com/music-assistant/frontend/blob/7daf9f5539e0269d070e1a4693415698e62646df/src/components/details/ReleaseShelf.vue#L162)).
- GPT: no findings.

```
[Minor] The comment above `subtitle` in ReleaseShelf.vue still says every card shows its type or "not in library", but playlist cards now show the owner. Please update it. A test for the owner subtitle and an `empty-message` on the playlists shelf would also match the other rows.
```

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

<details><summary><a href="https://github.com/music-assistant/frontend/pull/3553">frontend#3553</a> Show the time under the pointer when hovering any seekable timeline (S, ready to merge, needs maintainer attention)</summary>

_Entry written in the 00:53 UTC, Dec 5 run._

**Summary:** by arno0392 (first-time contributor). The timeline hover label now shows the time under the pointer for any seekable item with a known duration, with the chapter name added when a chapter is hovered. Change is in `PlayerTimeline.vue` (shared by the player bar, full-screen player and dashboard) plus one test. CI green, screenshots in the PR body, tested on 2.11.0rc1. No backlog item. Not auto-approvable (not a bot bump): a maintainer approves it.

**Human reviews:** none, no open points.

**Feedback posted:** [review, no requested changes](https://github.com/music-assistant/frontend/pull/3553#pullrequestreview-6199194597).

**Review per model (team only)**
- Claude: no critical or problem. Blast radius: only `PlayerTimeline.vue` changed; safe because the guard `PlayerTimeline.vue:585` limits the label to seekable timelines and the label is `pointer-events-none`.
- GPT: ok, no findings. Sage: ok, no findings.
- Minor, not posted: label is anchored mid-height of the slider root, so on waveform tracks it covers the top half of the bars (`PlayerTimeline.vue:594`); only the plain-track case has a test (waveform, chapter-progress and non-seekable cases are untested).

```
[minor] Nice to have: add tests for the waveform track, chapter-progress mode and a non-seekable track, and anchor the label at rect.top when hasWaveform so it does not cover the bars.
```

</details>

<details><summary><a href="https://github.com/music-assistant/frontend/pull/3610">frontend#3610</a> Reload an outdated tab when a page no longer loads after an update (S, ready to merge, approved on Actions)</summary>

_Entry written in the 05:45 UTC, Dec 9 run._

Small bugfix by balloobbot: the router's chunk-load check now also recognises the Firefox, Safari and Vite wordings, so an outdated tab reloads after a server update. The existing session-storage guard still limits it to one reload. New parameterised tests cover each message. Reviewed and [approved on Actions](https://github.com/music-assistant/frontend/pull/3610#pullrequestreview-6254413546) at 05:03 UTC; a maintainer merges.

**Human reviews:** none.

**Review per model (team only):** Claude/judge: 1 minor, confirmed. GPT: no findings. OHF-Sage: 1 minor, [router.ts:971](https://github.com/music-assistant/frontend/blob/f6fc9499e41ce76dfacbede13cca3e5217ef4e6f/src/plugins/router.ts#L971), confirmed: the comment says Vite's "Unable to preload CSS" also covers a missing script, but the helper only waits on CSS links. Wording only.

```
The comment says Vite's "Unable to preload CSS" error also covers a script. Vite's preload helper only waits on stylesheet links, so please word it for CSS only.
```
</details>

<details><summary><a href="https://github.com/music-assistant/local-audio-addon/pull/69">local-audio-addon#69</a> Make the standalone Compose project the default and add a PulseAudio example (L, ready to merge, needs maintainer attention)</summary>

_Entry written in the 05:43 UTC, Dec 7 run._

**Summary:** by florian-asche. Reviewed on Actions at head 66d8497 (incremental: sound server paths derive from `SENDSPIN_USER_ID`, version 0.3.5). The earlier requested change at `docker-compose.pulse.yml:34-36` is fixed. Only minors remain; a maintainer merges. CI (amd64, aarch64, lint, manifest) green, mergeable.

**Question for a maintainer:** the Actions judge marks hardware testing as needed, because the PR body says the current files were not started and audio output is untested. The earlier runs recorded "not needed" (Compose packaging, app code unchanged), and I kept that and took no action on the PR. Say if it should be asked or drafted.

**Human reviews:** author only, no open points; 3 earlier points addressed.

**Feedback posted:** [review on 66d8497](https://github.com/music-assistant/local-audio-addon/pull/69#pullrequestreview-6215829556) (Actions), nothing requested.

**Review per model (team only)**
- Claude/judge: confirmed minors: `README.md:55` says "the table above" but the SENDSPIN_* table is below; `docker-examples/.env.example:51` copied text tells users to edit `docker-compose.yml`. Downgraded to minor: `docker-compose.pulse.yml:34-36` no `:-1000` fallback; `README.md:316` stale root/CAP_DAC_OVERRIDE sentence.
- GPT ok: critical `docker-compose.pulse.yml:36` PULSE_COOKIE rejected (same uid needs no cookie; libpulse only warns); `docker-compose.build.yml:29` rejected; others as above.
- Sage ok: `.env.example:51` minor, confirmed.

Ready-to-post comment for the table reference:
```
README.md line 55 refers to "the SENDSPIN_* table above", but that table is further down. Please say "below" or move the quickstart after the table.
```
</details>

<details><summary><a href="https://github.com/music-assistant/mobile-app/pull/1459">mobile-app#1459</a> Add Wear OS companion app (Android-only) (XL, not ready yet, waiting for author, on hold per maintainer)</summary>

_Entry written in the 13:45 UTC, Dec 9 run; human-review note updated in the 14:45 UTC run._

Wear OS app (`:wearApp`, `:watchShared`, `:watch-contract`) by a first-time contributor. Head `e880716` was reviewed on Actions, which [posted the review](https://github.com/music-assistant/mobile-app/pull/1459#pullrequestreview-6224584393) (no new requested changes beyond formatBCE's hold). Verdict **not ready yet**; status **needs maintainer attention** since 22:59 UTC, Dec 3 (the author's question on one PR for both watch apps is unanswered).

**Update, Dec 8:** formatBCE [answered](https://github.com/music-assistant/mobile-app/pull/1459#issuecomment-7522056323) the author's question (common work in one PR, then separate implementations) and [suggested](https://github.com/music-assistant/mobile-app/pull/1459#issuecomment-7522075130) closing this PR and opening aligned ones. **Update, Dec 9:** the author [agreed](https://github.com/music-assistant/mobile-app/pull/1459#issuecomment-7550549621) and asked what the shared module will be called. At 13:18 UTC, Dec 9 formatBCE [answered](https://github.com/music-assistant/mobile-app/pull/1459#issuecomment-7552310282): call it something like `WearableDeviceDataProvider`. The plan stands (close this PR, open aligned ones), so status is **waiting for author**. At 13:52 UTC the author [proposed](https://github.com/music-assistant/mobile-app/pull/1459#issuecomment-7553237126) calling the shared module `client` (`:composeApp` and `:wearApp` depend on it), and formatBCE [agreed](https://github.com/music-assistant/mobile-app/pull/1459#issuecomment-7553282356) at 13:53. Nothing changes for the verdict; the next move is the author's.

**Human reviews:** formatBCE (maintainer), [hold](https://github.com/music-assistant/mobile-app/pull/1459#issuecomment-7292310519): #1458 first and inert, then a shared core module from composeApp, then the watch app on top; release path; real-watch test; nothing for the Apple Watch yet. All still open. Open: the author's [question](https://github.com/music-assistant/mobile-app/pull/1459#issuecomment-7394947545), answered by formatBCE on Dec 9, so the next move is the author's. Addressed: the `savedToken` point (fixed in this head); the http image URL point is waived by formatBCE.

**Findings on this head (Actions judge, not redone here):**
- [PROBLEM, confirmed] `wearApp/build.gradle.kts:29` hardcoded `versionCode = 1019`; the release workflow bumps only androidApp.
- [PROBLEM, confirmed] `MaRepository.kt:433` and the rest of `:watchShared` is a second protocol client (session, DTOs, commands); formatBCE asked for a shared core. Candidate rule for memory: single protocol client in mobile-app.
- [PROBLEM, confirmed] `wearApp/build.gradle.kts:55` resolves a relative `storeFile` from `wearApp/`, not the root project.
- [PROBLEM, confirmed] `.github/workflows/android-release.yml:77` builds no watch bundle.
- [MINOR, confirmed] unused `coil.compose` (build.gradle.kts:123); `data_extraction_rules.xml:3` comment says the token is compiled in, it comes over the Data Layer; `ApiCommands.kt:5` KDoc names a "Wear module's copy" that doesn't exist; `.claude/wear-app.md:480` names RIM_INSET + QUEUE_HANDLE_HEIGHT but `NowPlayingScreen.kt:366` uses QUEUE_HANDLE_REACH; `NowPlayingScreen.kt:172` comment describes a `weight(1f, fill = false)` that isn't there.
- [MINOR, downgraded] broad catch in `MaSession.kt:254`; queue window can go stale after ~95 tracks (`MaRepository.kt:296`). Rejected: DTO decode failure (`ServerDtos.kt:15`).
- Hardware: the hardware rule targets player providers and device control, so it is recorded as not needed; formatBCE's real-watch test request is part of his hold.
- Earlier-run notes still relevant for the team: first Google Play services dependency in the phone app (`play-services-wearable`) is a maintainer decision.

</details>

<details><summary><a href="https://github.com/music-assistant/mobile-app/pull/1522">mobile-app#1522</a> Drop the cached data when a new session has another server or user (L, ready to merge, needs maintainer attention)</summary>

_Entry written in the 07:00 UTC, Dec 11 run (review done on Actions)._

By @formatBCE, head `908e7b5`. A session origin (server id and user id) decides whether cached data stays: the same origin keeps it, another origin clears MainDataSource and the lyrics, waveform and delay caches, and the screens get new ViewModels. The new head fixes both earlier points (favorite overrides are cleared on a switch, and the Main entry is replaced when the same address answers as another server). Only one minor finding is left. CI is green. Maintainers merge it (a maintainer's approval is needed, the author is a maintainer).

**Human reviews:** no person has an open point. 2 earlier points from the bot are addressed.

**Feedback posted:** [review on `908e7b5`](https://github.com/music-assistant/mobile-app/pull/1522#pullrequestreview-6294236220) (posted on Actions).

**Review per model**
- Minor, not posted: [.claude/known-servers-design.md:1](https://github.com/music-assistant/mobile-app/blob/908e7b53b011fef6814598146629c77c9b2dc0fc/.claude/known-servers-design.md#L1) a 201-line design proposal for the Known servers feature is bundled in a cache-fix PR (scope nit).
- Rejected: [TopLevelNavRoot.kt:243](https://github.com/music-assistant/mobile-app/blob/908e7b53b011fef6814598146629c77c9b2dc0fc/composeApp/src/commonMain/kotlin/io/music_assistant/client/ui/compose/TopLevelNavRoot.kt#L243) back stack decode after an update (saved state is not restored across an update; `SessionOrigin` is serializable and registered).
</details>

<details><summary><a href="https://github.com/music-assistant/mobile-app/pull/1523">mobile-app#1523</a> Add the Known servers list and sign in with one tap (XL, ready to merge, needs maintainer attention)</summary>

_Entry written in the 07:00 UTC, Dec 11 run (review done on Actions)._

By @formatBCE, head `f07b02a`, stacked on #1522 (base `drop-cache-on-other-server`, so it can only merge after #1522). Replaces the connection history dialog with a Known servers list: one token per server and user, kept after a logout behind a stored block, one tap to switch through ServerSwitcher, and the selected player stored per server. The earlier critical (a logout that did not survive an app restart) and the other requested changes are fixed. Only minors remain. CI is green. XL, so a maintainer reviews and merges it; no backlog item linked.

**Human reviews:** no person has an open point. 5 earlier points from the bot are addressed.

**Feedback posted:** [review on `f07b02a`](https://github.com/music-assistant/mobile-app/pull/1523#pullrequestreview-6294356152) (posted on Actions).

**Review per model** (all minor, not posted)
- [SettingsRepository.kt:247](https://github.com/music-assistant/mobile-app/blob/f07b02adb53cdcbf99711c335b4c9051c67de021/composeApp/src/commonMain/kotlin/io/music_assistant/client/settings/SettingsRepository.kt#L247) downgraded: the logout block is app-wide, but a tap in Known servers or a manual sign-in lifts it.
- [ServerSwitcher.kt:60](https://github.com/music-assistant/mobile-app/blob/f07b02adb53cdcbf99711c335b4c9051c67de021/composeApp/src/commonMain/kotlin/io/music_assistant/client/connection/ServerSwitcher.kt#L60) downgraded: a tap on a user without a token already shows the login form.
- Confirmed minor: [strings.xml:610](https://github.com/music-assistant/mobile-app/blob/f07b02adb53cdcbf99711c335b4c9051c67de021/composeApp/src/commonMain/composeResources/values/strings.xml#L610) unused `settings_history_direct/webrtc`; [MainDataSource.kt:1837](https://github.com/music-assistant/mobile-app/blob/f07b02adb53cdcbf99711c335b4c9051c67de021/composeApp/src/commonMain/kotlin/io/music_assistant/client/data/MainDataSource.kt#L1837) docstring names the removed `lastSelectedPlayerId`; [.claude/settings-screen.md:164](https://github.com/music-assistant/mobile-app/blob/f07b02adb53cdcbf99711c335b4c9051c67de021/.claude/settings-screen.md#L164) still says `setTokenForServer`; [AuthenticationManager.kt:538](https://github.com/music-assistant/mobile-app/blob/f07b02adb53cdcbf99711c335b4c9051c67de021/composeApp/src/commonMain/kotlin/io/music_assistant/client/auth/AuthenticationManager.kt#L538) private methods above public ones; [MainDataSource.kt:641](https://github.com/music-assistant/mobile-app/blob/f07b02adb53cdcbf99711c335b4c9051c67de021/composeApp/src/commonMain/kotlin/io/music_assistant/client/data/MainDataSource.kt#L641) `cachedOrigin` is set after the collector can read it (very short window); [KtorServiceClient.kt:658](https://github.com/music-assistant/mobile-app/blob/f07b02adb53cdcbf99711c335b4c9051c67de021/composeApp/src/commonMain/kotlin/io/music_assistant/client/api/KtorServiceClient.kt#L658) no `auth/logout` on a switch is deliberate and documented.
</details>

<details><summary><a href="https://github.com/music-assistant/mobile-app/pull/1525">mobile-app#1525</a> Keep the secrets in the Keychain and in a Keystore-sealed vault (L, almost ready, needs maintainer attention)</summary>

_Entry written in the 16:46 UTC, Dec 11 run (new head `591fe6a`, review done on Actions)._

By @formatBCE, head `591fe6a`, stacked on #1523 (base `known-servers`). Secrets move to the iOS Keychain and to an AES-GCM vault under an Android Keystore key. All three earlier problems are fixed: `open` now treats only a failed tag check as a missing value, retries once on other Keystore errors, and then throws so the app uses the plain store for that run. Only minor points are left. No backlog item linked. Not auto-approved: mobile-app approvals are for bot dependency bumps only, so a maintainer takes it from here.

**Question for a maintainer:** is a real-device test (Android phone, iPhone) required? The Actions judge says yes (upgrade from plain secrets, reconnect with the screen locked). This is app secret storage, not control of a physical device, so I think the hardware rule doesn't apply; I did not ask or draft. `hardware_test` stays `unclear`.

**Human reviews:** no person has reviewed or has an open point. 3 earlier bot points addressed.

**Feedback posted:** [review on `591fe6a`](https://github.com/music-assistant/mobile-app/pull/1525#pullrequestreview-6301708318) (posted on Actions), no requested changes.

**Review per model** (Actions judge, 591fe6a)
- No critical or problem findings. Two judge findings rejected: [KeystoreSecretCipher.kt:27](https://github.com/music-assistant/mobile-app/blob/591fe6a9cd888349f5b291817f4a855c5324db54/composeApp/src/androidMain/kotlin/io/music_assistant/client/settings/KeystoreSecretCipher.kt#L27) (a dropped write is logged on purpose and the old value is kept), [SecretsMove.kt:41](https://github.com/music-assistant/mobile-app/blob/591fe6a9cd888349f5b291817f4a855c5324db54/composeApp/src/commonMain/kotlin/io/music_assistant/client/settings/SecretsMove.kt#L41) (the list merge answers an earlier request).
- Minor: [SecretsMove.kt:57](https://github.com/music-assistant/mobile-app/blob/591fe6a9cd888349f5b291817f4a855c5324db54/composeApp/src/commonMain/kotlin/io/music_assistant/client/settings/SecretsMove.kt#L57) the warning doesn't log the exception; [EncryptedSettings.kt:85](https://github.com/music-assistant/mobile-app/blob/591fe6a9cd888349f5b291817f4a855c5324db54/composeApp/src/commonMain/kotlin/io/music_assistant/client/settings/EncryptedSettings.kt#L85) broad catch around read and decode; [SecretsMove.kt:16](https://github.com/music-assistant/mobile-app/blob/591fe6a9cd888349f5b291817f4a855c5324db54/composeApp/src/commonMain/kotlin/io/music_assistant/client/settings/SecretsMove.kt#L16) key sets duplicated next to `SettingsRepository.SECRET_STRING_KEYS`; [SecretsMove.kt:62](https://github.com/music-assistant/mobile-app/blob/591fe6a9cd888349f5b291817f4a855c5324db54/composeApp/src/commonMain/kotlin/io/music_assistant/client/settings/SecretsMove.kt#L62) multi-line docstrings on private `copy`, `merged`, `LIST_MERGES`; [EncryptedSettings.kt:9](https://github.com/music-assistant/mobile-app/blob/591fe6a9cd888349f5b291817f4a855c5324db54/composeApp/src/commonMain/kotlin/io/music_assistant/client/settings/EncryptedSettings.kt#L9) class docstring explains internals.
</details>

<details><summary><a href="https://github.com/music-assistant/mobile-app/pull/1530">mobile-app#1530</a> Android Auto: fix lists that load forever on large libraries (L, almost ready, waiting for author: real head unit test)</summary>

_Entry written in the 17:43 UTC, Dec 11 run (reviewed on Actions)._

Fixes Android Auto lists that never load because the browse answer is bigger than the binder buffer: long By name and Favorites lists get one folder per first letter (cached 5 min), every other car list is cut to a measured 200 KB parcel budget, action rows are always kept. Stays in the Android Auto browse code, tests for the budget, docs updated. No critical or problem findings from any model; one minor.

**Human reviews:** none yet. First-time contributor, so never auto-approved (mobile-app). **Hardware:** author tested on the Desktop Head Unit emulator only, which doesn't count; the posted review asks for a real head unit (no second ask). **Feedback posted:** [review](https://github.com/music-assistant/mobile-app/pull/1530#pullrequestreview-6302780598) (COMMENT). No backlog item linked (`Closes #1501` is a mobile-app issue).

**Per model (team only):** Claude, GPT and Sage reviewed on Actions.
| finding | verdict |
|---|---|
| minor: a letter folder is still cut to 200 KB, so a very common letter in a huge library loses rows with only a log line ([AutoLibrary.kt:401](https://github.com/music-assistant/mobile-app/blob/618e8e22b5f4fa80ef2841756a1d5d42cf8c9576/androidApp/src/main/kotlin/io/music_assistant/client/auto/AutoLibrary.kt#L401)) | confirmed, minor, a follow-up, not a blocker |

Ready-to-post comment:
```
[minor] A letter folder still goes through withinBinderBudget, so a very common letter (S, T) in a huge library can be cut with only a log line. Consider splitting such a folder further (two letters) in a follow-up.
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

<details><summary><a href="https://github.com/music-assistant/server/pull/6434">server#6434</a> Add dark and monochrome icon variants for providers, audit and correct others (L, almost ready, needs maintainer attention)</summary>

_Entry written in the 12:50 UTC, Dec 11 run (head `ebd78ef`, reviewed on Actions)._

By @mnestrud (CONTRIBUTOR), head `ebd78ef`, base `dev`, label `maintenance`, out of draft. The PR audits provider icons: new dark and monochrome variants, a lighter AirPlay blue, updated demo provider docstrings. OzGav is finishing the icons himself (11:41 UTC) and says he is now happy with the gpodder and somafm icons (12:30 UTC). The earlier opaque-tile, black-part and grey-gradient problems are fixed; the demo `icon_dark.svg` tile point is waived by OzGav. Actions [posted its review](https://github.com/music-assistant/server/pull/6434#pullrequestreview-6298097548) on this head with no new requested changes. The next move is the team's (OzGav's pushes and the open points below). Not auto-approved: a maintainer has open points, L-sized change across many providers. Hardware not needed, schema numbers unchanged.

**Human reviews:** OzGav: open point on dark/light/pipeline fixes for the other providers (bandcamp, ibroadcast, Radio Paradise, AriaCast, Mamma Mi, qqmusic, BBC Sounds ...) ([comment](https://github.com/music-assistant/server/pull/6434#issuecomment-5862966021)); he is doing them himself, and [accepted gpodder and somafm](https://github.com/music-assistant/server/pull/6434#issuecomment-7620498006) (the responder could not record that as a waiver, since a critical point was raised earlier). marcelveldt: [drop the DEVELOPMENT.md change](https://github.com/music-assistant/server/pull/6434#issuecomment-7358105894); the file is no longer in the PR, waiting for marcelveldt to confirm. MarvinSchenkel asked for a recheck. 4 points addressed or waived.

**Spec check** ([backlog#158](https://github.com/music-assistant/backlog/issues/158)):

| Requirement | Status | Evidence |
|---|---|---|
| Dark icon for players that do not read on dark (airplay, sonos, chromecast) | met | `airplay/icon.svg:40` lightened; OzGav decided Sonos and Chromecast already read fine |
| Or: frontend falls back to monochrome on dark | not applicable | alternative, planned as a separate frontend PR |

**Team only** (Actions judge, ebd78ef)
- [PROBLEM] confirmed, already raised by OzGav, who accepted it as is: `gpodder/icon_monochrome.svg` still has the white outline and translucent black layers; `somafm/icon_monochrome.svg` viewBox is far larger than the glyph.
- Minor: `ibroadcast/icon_dark.svg:6` leftover `sodipodi:namedview`, wrong docname; `lrclib/icon_dark.svg` white tile (downgraded); `yandex_station/icon_monochrome.svg` about 4% padding. Rejected: bandcamp `icon_dark.svg` (letters are white now).
- GPT (2 findings) and OHF-Sage (4) both ok, covered by the groups above.
- Nothing to post: no new requested changes.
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

**Update 14:43 UTC, Dec 8:** MarvinSchenkel [commented](https://github.com/music-assistant/server/pull/7557#issuecomment-7519138595) that the team is focused on the 2.11 release and will look at this PR afterwards, to merge it for 2.12. No action needed from the bot or the author.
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

<details><summary><a href="https://github.com/music-assistant/server/pull/7871">server#7871</a> Guard the Home Assistant username auto-link (M, almost ready, waiting for author)</summary>

_Entry written in the 05:45 UTC, Dec 9 run._

apophisnow's bugfix refuses a Home Assistant username link to service or system accounts, to accounts linked to another external account, and to an admin account matched by a non-admin HA user. The logic is sound and well tested. Two problems are open, both in the [review posted on Actions](https://github.com/music-assistant/server/pull/7871#pullrequestreview-6254617644). It is out of draft now. Core code outside providers, so another maintainer approves it.

**Human reviews:** none.

**Review per model (team only):**
- **[PROBLEM] confirmed**, [auth_providers.py:218 and :1055](https://github.com/music-assistant/server/blob/a4e9a08d6aa8cb08a89b3c19db40b5d2b49795f4/music_assistant/controllers/webserver/helpers/auth_providers.py#L218): the refusal is hard-coded English, with no `translation_key` and no `strings.json` entry, unlike `self_registration_disabled` and `user_account_disabled`. Found by Sage and the judge.
- **[PROBLEM] confirmed**, [webserver/README.md:259](https://github.com/music-assistant/server/blob/a4e9a08d6aa8cb08a89b3c19db40b5d2b49795f4/music_assistant/controllers/webserver/README.md#L259) and line 215: still says Ingress users are auto-created and that only a disabled account is refused. Found by Sage and the judge.
- **minor** (GPT said problem, downgraded), [auth_providers.py:1047](https://github.com/music-assistant/server/blob/a4e9a08d6aa8cb08a89b3c19db40b5d2b49795f4/music_assistant/controllers/webserver/helpers/auth_providers.py#L1047): when HA can't be asked for the role, `AuthenticationFailed` is not turned into the link refusal. The link is still refused, only the text differs, and HA was reachable moments earlier.
- **minor**, [auth_providers.py:1024](https://github.com/music-assistant/server/blob/a4e9a08d6aa8cb08a89b3c19db40b5d2b49795f4/music_assistant/controllers/webserver/helpers/auth_providers.py#L1024): multi-line docstring with `:param:`/`:raises:` on a private helper.

```
Private-method docstrings should be one line. Please shorten the docstring of `_ensure_ha_username_link_allowed` to a single line.
```

Spec: backlog#185 and #183 are related, not covered by this PR (not applicable).
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/7901">server#7901</a> Keep the DLNA renderer of a Sonos headphone zone off the speaker (L, almost ready, needs maintainer attention, hardware confirmed)</summary>

_Entry written in the 05:45 UTC, Dec 9 run._

jrhubott's bugfix makes the Sonos, Sonos S1 and DLNA players report a zone from the Sonos UUID, so the DLNA renderer of a headphone zone (same MAC and IP as the speaker) is no longer linked to the speaker's player. While the speaker's own protocol is away, its stored zone still counts, with a regression test. The rename commit is gone. [Reviewed on Actions](https://github.com/music-assistant/server/pull/7901#pullrequestreview-6254767755): no changes requested. Copilot's earlier critical (renderer attaching before Sonos) is fixed on this head, and the PR is out of draft. Sonos provider and first-time contributor, so a maintainer approves it.

**Human reviews:** marcelveldt asked [on Nov 21](https://github.com/music-assistant/server/pull/7901) which port the headphone zone announces over mDNS and which name its info endpoint returns (we always read port 1443). jrhubott [answered on Dec 8](https://github.com/music-assistant/server/pull/7901) with the mDNS name on a Patio Amp. Open, waiting on the maintainer. MarvinSchenkel pinged the author on Dec 8. The Amp Multi rename concern is moot since the rename commit was removed. 1 point addressed.

**Review per model (team only):** Claude/judge: 1 minor. GPT: none. OHF-Sage: 1 minor, rejected ([SCENARIOS.md:581](https://github.com/music-assistant/server/blob/5c5bb5906747363c32faf5af64a252e183835f19/music_assistant/controllers/players/SCENARIOS.md#L581): ZONE-5 covers a receiver that reports no zone, unchanged, and the new rule is in the players README). Judge minor, confirmed: [protocol_linking.py:432](https://github.com/music-assistant/server/blob/5c5bb5906747363c32faf5af64a252e183835f19/music_assistant/controllers/players/protocol_linking.py#L432), a protocol that is away and stored no zone now counts as the main zone, even for providers that never report zones. A wrong veto needs such a protocol put on a non-main zone player by hand. Rare.

Hardware: confirmed in the PR body (Sonos Arc Ultra and Sonos Amp with headphone zone).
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

_Entry written in the 07:43 UTC, Nov 25 run; human reviews updated in the 04:43 UTC, Dec 8 run (the review of 4b3f107 is unchanged)._

By dmoo500 (MEMBER, not in the Team list). Adds `track_year_from` / `track_year_to` to smart playlist rules, filtering on `track.metadata.release_date` in Python. Stored rules load unchanged, no migration. Schema numbers unchanged (API 125, music DB 74). Companion: [frontend#3333](https://github.com/music-assistant/frontend/pull/3333). Merges cleanly onto dev. Smart playlist provider only: no hardware test.
Verdict: **almost ready**. Status: **needs maintainer attention** since 07:05 UTC (the author replied to the open problem; the maintainers haven't). Not auto-approved: verdict is not ready.

**Human reviews:** MarvinSchenkel (lead) [commented at 09:53 UTC, Dec 7](https://github.com/music-assistant/server/pull/8133#issuecomment-7478277053): he wonders whether the feature should be added at all, since many providers set no track release date and the filter would often match 0 tracks. Open maintainer point. [dmoo500 replied at 10:55 UTC](https://github.com/music-assistant/server/pull/8133#issuecomment-7479791247): it mostly makes sense for local-file providers, and they are undecided about including it. At [13:20 UTC](https://github.com/music-assistant/server/pull/8133#issuecomment-7483308847) MarvinSchenkel asked @OzGav, as a heavy local-audio user, for an opinion. [OzGav answered at 03:43 UTC, Dec 8](https://github.com/music-assistant/server/pull/8133#issuecomment-7505064738): the feature mainly helps local files and would give streaming users an empty playlist; MusicBrainz could fill the gap (original release dates, see discussion #7114, which would also need a DB change), so he suggests holding this PR for now while that is looked at. So the scope decision is leaning to hold, and now waits on MarvinSchenkel or the author to confirm (close, keep as draft, or wait). Not posted anywhere, no reply needed from the bot. Earlier: dmoo500 (the author) kept the track date and pointed to the frontend#3333 warning in [the problem thread](https://github.com/music-assistant/server/pull/8133#discussion_r4691409856), still open.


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

_Entry written in the 16:44 UTC, Nov 29 run; human reviews updated in the 03:45 UTC, Nov 30 run; OzGav's note added in the 12:50 UTC, Dec 11 run._

`parse_audiobook` drops a subtitle that contains one of the book's series names and its sequence as a whole word. Provider-only, no requests, 7 new test cases, no existing test edited, no schema change. Full review: no critical, no problem. Meets every auto-approval rule (single provider, CONTRIBUTOR, S, no manifest change, nobody has an open point), so the bot approved at 16:51 UTC (that approval stays on the PR). Since then fmunkes objects to the change itself, so it's no longer ready to merge until the maintainers decide.

**Human reviews:** fmunkes (Team) commented at 03:12 UTC, no review. **Open point, waiting on the maintainers (author hasn't replied):** [fmunkes](https://github.com/music-assistant/server/pull/8307#issuecomment-7267688893) says we shouldn't do this, because Audiobookshelf doesn't hide the series subtitle either and users can remove it themselves. Question for the maintainers: keep the feature or close the PR? 0 addressed points. [OzGav](https://github.com/music-assistant/server/pull/8307#issuecomment-7619432594) wrote on Dec 11 that it "will be closed soon due to no follow up" (the author hasn't replied to fmunkes). **Feedback posted:** [approval](https://github.com/music-assistant/server/pull/8307#pullrequestreview-6103839479).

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

<details><summary><a href="https://github.com/music-assistant/server/pull/8449">server#8449</a> Keep an AirPlay receiver that makes up a new random id at every start on one player (L, almost ready)</summary>

_Entry written in the 19:43 UTC, Dec 6 run (head 2bc8ac2, reviewed on Actions)._

**Summary:** JavanPoirier's change makes an AirPlay protocol take the place of an away protocol with the same name and MAC (opt-in, AirPlay only), with a forced ARP lookup and a separate `arp_mac` key. Every earlier requested change is fixed on this head. No confirmed critical or problem. The PR is out of draft. Verdict **almost ready**: marcelveldt has an open question for the author, so it waits for author. Hardware: confirmed (BenQ QS01 stick, a week on a 2.11 nightly). Not bot-approvable: core players-controller code, CONTRIBUTOR.

**Human reviews:** marcelveldt, [comment of 19:18 UTC](https://github.com/music-assistant/server/pull/8449#issuecomment-7463255663): asks for the `_airplay._tcp` / `_raop._tcp` TXT records and `/info` of two restarts, to see whether anything stays the same. The author [said](https://github.com/music-assistant/server/pull/8449#issuecomment-7463255663) they will post them once the stick is on. Open, waiting on the author. Four earlier points are addressed.

**Posted:** [review by Actions](https://github.com/music-assistant/server/pull/8449#pullrequestreview-6212565144), no requested changes.

**Per model (team only):**
- Claude (Actions judge): 0 critical, 0 problem, 4 minor: lost `arp_mac` on takeover (`protocol_linking.py:774`, downgraded), forced ARP behind a MAC-NAT extender (`lifecycle.py:1126`, downgraded), long PR description (downgraded), multi-line private docstring (`protocol_linking.py:320`, confirmed).
- GPT (ok): 2 criticals. `protocol_linking.py:365` rejected (a matching ARP MAC is already caught by the stored MAC check). `protocol_linking.py:774` downgraded to minor.
- Sage (ok): 3 problems, 1 minor, none confirmed as problems: forced ARP downgraded, third MAC key rejected (the last review asked for it), PR text downgraded.

Ready-to-post comment (minor, not posted):
```
Optional: the docstring of `_returns_under_new_id` explains how the ARP MACs decide. A one-line docstring is enough for a private method; the detail fits an inline comment.
```
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8555">server#8555</a> Sync Hue lamps on Zigbee2MQTT without a Hue bridge (XL, not ready yet, waiting for author)</summary>

_Entry written in the 20:43 UTC, Dec 5 run; human reviews updated in the 13:46 UTC, Dec 10 run._

**Summary:** Adds Zigbee2MQTT sync to hue_entertainment. The earlier critical and problem threads were fixed and confirmed. The head is unchanged since the last review; marcelveldt's changes request is what keeps it at not ready yet.

**Human reviews:** @marcelveldt requested changes on 65b4e0b (20:21 UTC): [the Z2M handling doesn't belong in the provider](https://github.com/music-assistant/server/pull/8555/files#r4813148497); he asks for it as an additional backend in the hue-entertainment library first ([comment](https://github.com/music-assistant/server/pull/8555#issuecomment-7444728588)). The author [opened music-assistant/hue-entertainment#16](https://github.com/music-assistant/server/pull/8555#issuecomment-7446944999) (22:38 UTC) and then [moved the extension to arno0392/zigbee2mqtt-hue-entertainment](https://github.com/music-assistant/server/pull/8555#issuecomment-7447206780). At 23:01 UTC they [asked where the extension should live](https://github.com/music-assistant/server/pull/8555#issuecomment-7447236592) (their repo, or Koenkk/zigbee2mqtt-user-extensions under `unstable/`). The PR code hasn't changed. [marcelveldt answered at 01:32 UTC](https://github.com/music-assistant/server/pull/8555#issuecomment-7449260989) that Koenkk/zigbee2mqtt-user-extensions is best, with the docs pointing at what users activate in Z2M. [At 13:17 UTC on Dec 10 the author reported](https://github.com/music-assistant/server/pull/8555#issuecomment-7587300644) that the extension was merged into Koenkk/zigbee2mqtt-user-extensions (`unstable/hue_entertainment_bridge`, #34), so no JavaScript stays in this PR. They will update the PR to use the library once hue-entertainment#16 is merged and released. The PR code is unchanged at 65b4e0b, so the point stays open and waits on the author.

**Earlier feedback:** [review](https://github.com/music-assistant/server/pull/8555#pullrequestreview-6197976373). Earlier verdict was ready to merge; changed because of the maintainer's changes request.

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8786">server#8786</a> Add historical play import to statistics and MCP (XL, almost ready, waiting for author)</summary>

_Entry written in the 19:44 UTC, Dec 11 run (taken from the Actions review of 2b2df16)._

Adds timestamped play-history events, a candidate search for historical tracks with a bounded artist-and-title fallback, and a preview-first MCP import of single plays, for the Last.fm import skill. One problem is open and posted: the capped-search check needs 50 results, so Spotify (clamps at 20) and Apple Music (25) never trigger the title fallback, and `import_track_play` never retries there. The fix is a smaller threshold in two places. XL, but only the author has reviewed so far. No hardware test needed.

**Human reviews:** only the author, @dmoo500, has commented. No maintainer has reviewed. Three points raised in the earlier bot thread are addressed (the search cap, the description claim, and per-item searches, which the thread accepted as narrow). 0 open points.

**Board question (not posted):** [backlog#624](https://github.com/music-assistant/backlog/issues/624) (Last.fm history import) is close, but it describes an import started from the Statistics page with progress and cancel. This PR is the server and MCP side for an external skill, so it only partly overlaps. I made no offer. A maintainer decides: link it to #624, or add a new item.

**Posted:** [review on 2b2df16](https://github.com/music-assistant/server/pull/8786#pullrequestreview-6305270995) (COMMENT, one [PROBLEM] with an inline comment).

**Claude / judge (from Actions):** 0 critical, 1 problem, 2 minor.
- [history.py:139](https://github.com/music-assistant/server/blob/2b2df16de8ae00c074fb7d7debe6b8634e28740d/music_assistant/controllers/statistics/history.py#L139) and [:328](https://github.com/music-assistant/server/blob/2b2df16de8ae00c074fb7d7debe6b8634e28740d/music_assistant/controllers/statistics/history.py#L328): **problem, posted** (threshold 50 never reached on capped providers).
- minor: [history.py:523](https://github.com/music-assistant/server/blob/2b2df16de8ae00c074fb7d7debe6b8634e28740d/music_assistant/controllers/statistics/history.py#L523) `_matches_history_candidate` rejects every track with a version, so remastered-only tracks get no candidate.
- minor: [history.py:302](https://github.com/music-assistant/server/blob/2b2df16de8ae00c074fb7d7debe6b8634e28740d/music_assistant/controllers/statistics/history.py#L302) `resolve_visible_provider(strict=True)` matches an exact instance id only, but the docstrings say a domain works too.

**GPT (grok-4.7):** ok, 2 criticals on the same cause (lines 139 and 328): **downgraded** to one problem. A wrong "no candidate" result on the most used services, with no data loss.

**OHF-Sage:** ok, 2 problems, both **rejected**:
- per-item fallback searches ([history.py:447](https://github.com/music-assistant/server/blob/2b2df16de8ae00c074fb7d7debe6b8634e28740d/music_assistant/controllers/statistics/history.py#L447)): they grow with the user's own history, not a service's catalogue, run only for distinct unmatched pairs within the 200-track and 5-artist cap, through the cache and throttler, and stop when a search raises. This matches the scope agreed on the thread.
- import by repeated search ([history.py:320](https://github.com/music-assistant/server/blob/2b2df16de8ae00c074fb7d7debe6b8634e28740d/music_assistant/controllers/statistics/history.py#L320)): reuses the cached search, whereas resolving by id costs one request per imported play. A deliberate trade-off.

Ready to post (minors, not blocking):
```
Two small notes, not blocking: _matches_history_candidate drops every track that has a version, so a track a service only has as a remaster gets no candidate; and resolve_visible_provider(strict=True) only matches an exact instance id, while the docstrings in history.py and the MCP tool say a domain works too.
```
Schema: no constants changed. Needs another maintainer's approval (XL, core controllers).
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8863">server#8863</a> Add an OpenID Connect client for the authorization code flow (L, almost ready, needs maintainer attention)</summary>

_Entry written in the 01:01 UTC, Dec 10 run._

By @ashtonian (first-time contributor), head `03699fd`, CI green. Adds `music_assistant/helpers/oidc.py` and tests: discovery checks, PKCE, state and nonce, confidential and public client auth, full ID token verification with a rate-limited JWKS refresh, and a UserInfo fallback. First piece of splitting up #7076; nothing uses it yet, so no existing behaviour changes. Reviewed on Actions: no critical or problem findings, so no changes are requested. It changes core code outside a single provider folder and the author is a first-time contributor, so a maintainer approves it.

**Human reviews:** none yet.

**Spec check** ([backlog#189](https://github.com/music-assistant/backlog/issues/189), Server: OpenID Connect provider; the PR covers the protocol client only): login client (PKCE, nonce, state, token auth methods, every ID token check, JWKS rotation, UserInfo fallback): met (`helpers/oidc.py:129-334`); tests against a fake identity provider: met (`tests/helpers/test_oidc.py:159`). Provider files, setup flow, RFC 9207 callback check, test sign-in step and DEVELOPMENT.md notes: not applicable to this PR. Linked to the board this run.

**Feedback posted:** https://github.com/music-assistant/server/pull/8863#pullrequestreview-6271447266 (posted on Actions, no requested changes).

**Review per model** (from the Actions judge; all minor, none posted)
- Downgraded to minor: [oidc.py:47](https://github.com/music-assistant/server/blob/03699fd469cb0fcabaaff9616f5b1f90ac013b97/music_assistant/helpers/oidc.py#L47) module-local `OIDCError`; the future provider converts it at the boundary.
- Confirmed minor: [oidc.py:375](https://github.com/music-assistant/server/blob/03699fd469cb0fcabaaff9616f5b1f90ac013b97/music_assistant/helpers/oidc.py#L375) private helpers (`_check_metadata`, `_select_signing_key`, `_token_hash_matches`) carry multi-line `:param:` docstrings.
- Confirmed minor: [oidc.py:1](https://github.com/music-assistant/server/blob/03699fd469cb0fcabaaff9616f5b1f90ac013b97/music_assistant/helpers/oidc.py#L1) backlog#189 puts the client in the provider's `client.py`; here it is a shared helper. Placement can move when the provider lands.
- Confirmed minor: [oidc.py:185](https://github.com/music-assistant/server/blob/03699fd469cb0fcabaaff9616f5b1f90ac013b97/music_assistant/helpers/oidc.py#L185) the docstring overstates the UserInfo fallback; it is read only when `preferred_username` is missing.

Ready-to-post comment for the docstring point:
```
The docstrings of `_check_metadata`, `_select_signing_key` and `_token_hash_matches` have `:param:` lists. For private helpers a one-line docstring is enough. Also, the UserInfo fallback docstring says it fills missing profile claims, but line 185 only reads UserInfo when `preferred_username` is missing, so please word it to match.
```
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8874">server#8874</a> Improved search for local media (XL, ready to merge, needs maintainer attention: maintainer approves)</summary>

_Entry written in the 13:45 UTC, Dec 11 run (head `dcdf338`, reviewed on Actions; GPT result added); recheck note added in the 14:46 UTC run._

By @WeZyBugFix (first-time contributor), head `dcdf338`. Adds typo-tolerant matching (RapidFuzz) and number-word normalization (`21` ↔ `twenty one`) to the shared library search; "artist - title" finds the artist first and matches the title among its items. Earlier problems are fixed (ranked and capped candidate query, real helper tests, README). Actions [posted its review](https://github.com/music-assistant/server/pull/8874#pullrequestreview-6298146268) with no requested changes. GPT's retry came back ok with nothing new to post. Not auto-approved (first-time contributor, XL): a maintainer approves and merges. No backlog item, no hardware test needed.

**Human reviews:** MarvinSchenkel (Team): no open points. WeZyBugFix asked for a recheck (answered 11:23 UTC); MarvinSchenkel asked again at 14:01 and the [responder confirmed](https://github.com/music-assistant/server/pull/8874#issuecomment-7622927567) at 14:04 UTC that nothing is left open from the requested changes. 0 open, 10 addressed.

**Review per model** (Actions judge, dcdf338)
- No critical or problem findings.
- Minor: `base.py:1037` per-item loads (downgraded from problem, capped at the remaining limit, local DB); `helpers.py:326` extra alternate-grouping pass (downgraded); `base.py:3185` dead `artist_ids` filter (confirmed); `albums.py:292` restructured block drops the "handle combined artist + title search" comment (confirmed); `base.py:937` missing `:param:` entries (confirmed). Rejected: `helpers.py:208` candidate query cost (settled on an earlier head, capped at 500).
- GPT: ok, 2 findings. `helpers.py:206` candidate query cost (problem): rejected, same point as the settled one above (ranked by trigram overlap, capped at 500 per term). `base.py:3246` no ORDER BY on the artist-expanded exact query (minor): confirmed, `sort_field=None` keeps database order; only affects which of an artist's items comes first when there is no title. Not posted.
- OHF-Sage: ok, 6 findings (see above).
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8890">server#8890</a> Alexa: let alexapy restore the saved Amazon session (M, ready to merge, needs maintainer attention)</summary>

_Entry written in the 23:43 UTC, Dec 10 run._

By @arno0392 (CONTRIBUTOR), head `e905cf0`, base `dev`, label `bugfix`. Since alexapy 1.40 the provider lost its Amazon session at every start. It now uses alexapy's own `load_cookie()` (both cookie file formats) and drops the aiohttp loader. Two new tests with a fake Amazon. Tested by the author on an Echo Show 8. CI green. [Review posted by Actions](https://github.com/music-assistant/server/pull/8890#pullrequestreview-6290054956) and approved by Bot-MArley on this head (single provider, hardware confirmed, no open points). A maintainer merges.

**Human reviews:** none. Schema numbers: unchanged. No backlog link.

**Team only**
- GPT: ok, no findings. OHF-Sage / Actions judge: one minor, confirmed: the docstring of the private test helper `_load_provider` (tests/providers/alexa/test_saved_session.py:64) is multi-line with a `:param:` list. Ready-to-post comment:
```
[nit] The docstring of `_load_provider` can be one line; the details of the fake Amazon fit better as a short inline comment.
```
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8893">server#8893</a> Keep an album's details when one of its tracks is refreshed (M, ready to merge, needs maintainer attention)</summary>

_Entry written in the 02:48 UTC, Dec 11 run._

By @OzGav (MEMBER, Team), head `5fde9ac`, base `dev`, label `bugfix`. A track refresh now only links to its album or adds it, so a Spotify track's short album copy no longer wipes the album's barcode and MusicBrainz ids. Local files writes each changed album once, after the sync has read all its files, and keeps the album's other folder mappings. The earlier requested change (per-album error handling in `_refresh_changed_albums`) is fixed on this head, and Actions [posted a review](https://github.com/music-assistant/server/pull/8893#pullrequestreview-6291876855) with no requested changes. CI is green (lint, test, pytest 1-3). Not auto-approved: it changes core code (`controllers/music/media/tracks.py`) next to the provider, and the author is a maintainer, so another maintainer approves and merges it.

**Human reviews:** @OzGav (author) [commented](https://github.com/music-assistant/server/pull/8893#discussion_r4882050540) that the per-album catch and a test were added. No other people have reviewed. No open points; 1 addressed (the error handling point, confirmed fixed by Bot-MArley on the new head). Hardware: not needed. Schema numbers: unchanged. No backlog link.

**Team only**
- Claude (Actions judge): no findings on this head; the earlier problem is fixed. GPT: ok, no findings. OHF-Sage: ok, no findings.
- Backport: it is a bugfix, but I did not check whether it cherry-picks onto `stable`, so no backport recommendation.
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8894">server#8894</a> Add Podcast feed login feature (L, ready to merge, needs maintainer attention)</summary>

_Entry written in the 07:00 UTC, Dec 11 run (review done on Actions)._

By @OzGav, head `690fe45`, base `dev`. Adds an optional Basic-auth login to the Podcast RSS feed provider (set in the setup flow, sent to the host that asks for it, and a login already in the feed URL keeps working). Both redirect points from the last review are fixed and tested: a feed that moves to another origin or from http to https, and a same-host redirect at play time. Only minor style points remain. CI is green. Not auto-approved: it changes shared code in `helpers/podcast_parsers.py`, outside a single provider folder, and the author is a maintainer, so another maintainer approves it. Other podcast providers using the shared helpers behave as before. No hardware test needed. No backlog item linked.

**Human reviews:** @OzGav (author) replied "OK fixed" to both bot points. No person has an open point; 3 points addressed.

**Feedback posted:** [review on `690fe45`](https://github.com/music-assistant/server/pull/8894#pullrequestreview-6294248071) (posted on Actions), and confirmations on the two resolved threads.

**Review per model** (all minor, not posted)
- [podcast_parsers.py:298](https://github.com/music-assistant/server/blob/690fe45a0b8dc2fe855b78b7b9085f7796a13cb4/music_assistant/helpers/podcast_parsers.py#L298) downgraded: a URL with its own login that is rejected on retry raises an uncaught ValueError instead of LoginFailed; playback fails either way.
- [setup_flow.py:84](https://github.com/music-assistant/server/blob/690fe45a0b8dc2fe855b78b7b9085f7796a13cb4/music_assistant/providers/podcastfeed/setup_flow.py#L84) downgraded: a username-only login in the URL still works through the Authorization header; small consistency gap in the item id.
- [setup_flow.py:51](https://github.com/music-assistant/server/blob/690fe45a0b8dc2fe855b78b7b9085f7796a13cb4/music_assistant/providers/podcastfeed/setup_flow.py#L51) confirmed minor: `_get_stream_source`, `_apply_submitted_values` and `_validate_setup_data` have multi-line docstrings with parameter lists.
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8896">server#8896</a> Add an artist order that plays top tracks in rank order (M, almost ready, needs maintainer attention)</summary>

_Entry written in the 14:46 UTC, Dec 11 run (new head `13136f9`, review done on Actions)._

By @ryanmac8 (contributor), head `13136f9`, base `dev`. Adds the artist order "Top tracks in rank order", which plays the ranked top-tracks listing as is. The earlier problem is fixed: an artist no provider ranks now falls back to the selected tracks, shuffled, as before. Only minor findings are left. No schema constants changed, no backlog item linked, no hardware needed. Probably belongs on the board as a new item (no offer made: no maintainer asked).

**Human reviews:** OzGav (Team): [open point](https://github.com/music-assistant/server/pull/8896#issuecomment-7619489105): "Please dont overwite the PR template". The author [replied](https://github.com/music-assistant/server/pull/8896#issuecomment-7622573008) and the description now follows the template, but OzGav hasn't confirmed, so it waits on the maintainer. 1 addressed.

**Feedback posted:** [review on `13136f9`](https://github.com/music-assistant/server/pull/8896#pullrequestreview-6299841790) (posted on Actions); the [earlier inline problem](https://github.com/music-assistant/server/pull/8896#discussion_r4883409001) was answered as fixed.

**Not approved:** a maintainer has an open point, and the PR is a new feature touching core queue code.

**Review per model** (Actions judge, 13136f9)
- No critical or problem findings. The earlier problem is fixed.
- Minor: [media_resolver.py:179](https://github.com/music-assistant/server/blob/13136f9dcc5478b28b11205e100ff6b82f1d95b7/music_assistant/controllers/player_queues/media_resolver.py#L179) docstring first line doesn't mention the in-order result (confirmed); [media_resolver.py:211](https://github.com/music-assistant/server/blob/13136f9dcc5478b28b11205e100ff6b82f1d95b7/music_assistant/controllers/player_queues/media_resolver.py#L211) the order ignores the track selection (downgraded: the option's label and docs say so); [queue_loader.py:1195](https://github.com/music-assistant/server/blob/13136f9dcc5478b28b11205e100ff6b82f1d95b7/music_assistant/controllers/player_queues/queue_loader.py#L1195) `plays_albums` and `plays_in_order` are only ever ORed, one flag would do (confirmed); [test_artist_top_tracks_order.py:33](https://github.com/music-assistant/server/blob/13136f9dcc5478b28b11205e100ff6b82f1d95b7/tests/controllers/player_queues/test_artist_top_tracks_order.py#L33) helpers duplicated from `test_artist_album_order.py` (confirmed).
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8899">server#8899</a> Add missing player information to ListenBrainz scrobble reports (S, ready to merge, auto approved)</summary>

_Entry written in the 10:45 UTC, Dec 11 run (review done on Actions)._

By @Tommatheussen (contributor), head `99f417d`, base `dev`. Adds `media_player`, `media_player_version`, `submission_client` and `submission_client_version` to the ListenBrainz `additional_info`, and keeps the legacy `listening_from`. A new parametrized test checks the posted payload for both listen types. Only the `listenbrainz_scrobble` provider and its test change. No schema constants, no requirements change, no backlog item, no hardware needed. CI is green.

**Human reviews:** none.

**Feedback posted:** [approval on `99f417d`](https://github.com/music-assistant/server/pull/8899#pullrequestreview-6296994579) (posted on Actions at 10:27 UTC). A maintainer merges it.

**Review per model**
- Claude (Actions judge): no findings. GPT: no findings. OHF-Sage: no findings.
- Read by hand: the 26-line diff matches the description; the `dict[str, str | int]` annotation is right for the added `duration` int.
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8908">server#8908</a> Keep live stream now-playing info up to date on players without a position (M, almost ready, needs maintainer attention)</summary>

_Entry written in the 16:46 UTC, Dec 11 run (author's hardware reply; head unchanged)._

By @ryanmac8 (contributor), head `3fd7626`, base `dev`. The playback tracker now asks a provider's `stream_metadata_update_callback` on its interval while a live stream plays, even on players that report no usable position, and signals a queue update when the answer changes. This is the remaining half of support#7413 (BBC Sonos S1). Only minor findings. No schema constants changed, no backlog item linked.

**Hardware (maintainer decision):** after my [ask](https://github.com/music-assistant/server/pull/8908#issuecomment-7624155834) the author [replied](https://github.com/music-assistant/server/pull/8908#issuecomment-7626405905): with the branch on their own server, an iPhone and an iHeart live station, song titles and artwork now change, also when the station plays as one continuous item. Their [first reply](https://github.com/music-assistant/server/pull/8908#issuecomment-7626223568) said the iPhone reports a position and they have no Sonos S1, so the no-position case of #7413 is untested on hardware. Please decide if the unit tests are enough for it or if someone with a Sonos S1 should check. Not approved either way until then.

**Human reviews:** none.

**Feedback posted:** [review on `3fd7626`](https://github.com/music-assistant/server/pull/8908#pullrequestreview-6300579510) (posted on Actions), no requested changes. Replies in the conversation: the hardware ask and two follow-ups, posted on Actions.

**Review per model** (Actions judge, 3fd7626)
- No critical or problem findings.
- Minor, confirmed: [playback_tracker.py:375](https://github.com/music-assistant/server/blob/3fd76268b5ce88a3292a35200592e048768cce08/music_assistant/controllers/player_queues/playback_tracker.py#L375) generic HLS radio, BBC Sounds and ARD Audiothek callbacks already call `signal_update`, so a song change now sends a second QUEUE_UPDATED; [playback_tracker.py:363](https://github.com/music-assistant/server/blob/3fd76268b5ce88a3292a35200592e048768cce08/music_assistant/controllers/player_queues/playback_tracker.py#L363) private method has a multi-line docstring with a `:param:` list.
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8909">server#8909</a> Match a combined artist credit to a track's separate artists (M, ready to merge, needs maintainer attention)</summary>

_Entry written in the 15:44 UTC, Dec 11 run (review done on Actions)._

By @ryanmac8 (contributor), head `a7a65d0`, base `dev`. The by-name track lookup matches a station's combined artist credit ("FISHER & LAUREL", "Calvin Harris feat. Rihanna") against a track that lists the artists separately, so the song playing on a station can be added to favorites. The earlier problem (splitting a track's own artists on `&`/`and`) is fixed: structured artists now split on commas only, with a test. No schema constants changed, no backlog item linked, no hardware needed. It touches core code, so it isn't auto-approved: a maintainer approves it.

**Human reviews:** none. The earlier point is addressed.

**Feedback posted:** [review on `a7a65d0`](https://github.com/music-assistant/server/pull/8909#pullrequestreview-6301638084) (posted on Actions, no requested changes), after [the review on `9f3f9a7`](https://github.com/music-assistant/server/pull/8909#pullrequestreview-6300595654).

**Review per model** (Actions judge, a7a65d0)
- GPT: [PROBLEM] [compare.py:1132](https://github.com/music-assistant/server/blob/a7a65d08b78b81de873fcaeac8d0faab65fad7de/music_assistant/helpers/compare.py#L1132) a track credited only to "Mumford" matches the credit "Mumford & Sons". Downgraded to minor: the title and version must also match, and the by-name search returns the band's own track first.
- Sage: [PROBLEM] [controller.py:2470](https://github.com/music-assistant/server/blob/a7a65d08b78b81de873fcaeac8d0faab65fad7de/music_assistant/controllers/music/controller.py#L2470) the old `split_artists(artist_name, True)` fallback is dead (`True` counts as 1). Downgraded to minor: it predates this PR and the new path covers the case.
- Sage: [PROBLEM] [compare.py:82](https://github.com/music-assistant/server/blob/a7a65d08b78b81de873fcaeac8d0faab65fad7de/music_assistant/helpers/compare.py#L82) `_CREDIT_ARTIST_SPLITTER` overlaps `_FEATURED_ARTIST_SPLITTER` and the splitters in `tags.py`. Downgraded to minor: reusing the first would change other comparisons.
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8911">server#8911</a> Update Yandex Music provider to v3.9.1: My Waves and Music Catalog browse hubs (L, ready to merge, needs maintainer attention: maintainer approves, touches shared translation files)</summary>

_Entry written in the 17:43 UTC, Dec 11 run (reviewed on Actions)._

Yandex Music v3.9.1: new My Waves and Music Catalog browse hubs, legacy paths kept, a missing playlist is "not found" instead of a reconnect, new tests. Both earlier requested changes ([CRITICAL] Chart playable by item_id, [PROBLEM] unused ru_RU.json) are fixed and were confirmed on the PR. Only minors left. CI green. Provider, not a hardware change.

**Not auto-approved:** besides `yandex_music/` and its tests, it changes `music_assistant/translations/en.json` and `controllers/translations/references.json`, so the single-provider rule fails; a maintainer approves it. **Human reviews:** only the author (replies "fixed in 3.9.1" on both threads). Both of Bot-MArley's threads got a "resolved" reply; the critical-gate comment is from before that, so a maintainer may need to resolve the threads in the UI. 2 addressed points, 0 open. **Feedback posted:** [review](https://github.com/music-assistant/server/pull/8911#pullrequestreview-6302799243), plus the earlier replies on the thread.

**Per model (team only):**
| finding | verdict |
|---|---|
| minor: My Waves always adds the Personal Waves folder, the legacy browse adds it only when dashboard stations exist, so an account without them gets an empty folder ([browse.py:322](https://github.com/music-assistant/server/blob/f8521efb95197d9b64bccbfecf04e6b9354de253/music_assistant/providers/yandex_music/browse.py#L322)) | confirmed, minor (Claude and Sage) |
| minor: private `_browse_chart` and `_browse_new_releases` have multi-line docstrings with `:return:` ([provider.py:3062](https://github.com/music-assistant/server/blob/f8521efb95197d9b64bccbfecf04e6b9354de253/music_assistant/providers/yandex_music/provider.py#L3062)) | confirmed, minor |

Ready-to-post comment:
```
[minor] The My Waves hub always adds the Personal Waves folder; the legacy _browse_waves only adds it when _get_dashboard_stations_cached() returns stations. Consider the same check so accounts without dashboard stations don't get an empty folder.
```
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8912">server#8912</a> Bump aiohttp from 3.14.4 to 3.14.5 (S, ready to merge, needs maintainer attention)</summary>

_Entry written in the 15:44 UTC, Dec 11 run (review done on Actions)._

By @chemelli74 (first-time contributor), head `f8bff68`, base `dev`. Patch bump of `aiohttp` in `pyproject.toml`, `requirements_all.txt` and the AriaCast Receiver manifest. All three pins match, and 3.14.5 is a single WebSocket RSV1 fix. A person opened it and it changes dependencies, so it isn't auto-approved: a maintainer approves and merges it. No schema constants changed, no hardware needed.

**Human reviews:** none. The description edit passed the title and description check.

**Feedback posted:** [review on `f8bff68`](https://github.com/music-assistant/server/pull/8912#pullrequestreview-6301180874) (posted on Actions, no requested changes).

**Review per model** (Actions judge): no findings from GPT or Sage.
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8913">server#8913</a> Show the titles of a live source on a player that shows stream titles (L, ready to merge, needs maintainer attention: maintainer approves, core + Sonos)</summary>

_Entry written in the 17:43 UTC, Dec 11 run (reviewed on Actions)._

Frames ICY "Artist - Title" metadata into live source streams (AirPlay Receiver, Spotify Connect) for players that show stream titles, sets `shows_stream_titles` on Sonos S1, and makes the ICY block safe for network-set titles. Queue-item and flow streams are unchanged, new tests cover the main paths, CI green. Only minors.

**Not auto-approved:** changes core code (`controllers/streams`, `models/player_protocol.py`) and the Sonos S1 provider, and the author is a first-time contributor; a maintainer approves it. **Hardware:** confirmed in the PR body: Sonos Playbar on S1 11.16.2 (radio and AirPlay to a group of five). The S2 live-source path is untested on a speaker, as the author says. **Human reviews:** none. **Feedback posted:** [review](https://github.com/music-assistant/server/pull/8913#pullrequestreview-6303371522). No backlog item linked.

**Per model (team only):**
| finding | verdict |
|---|---|
| minor: summary line of the `shows_stream_titles` docstring still mentions radio only ([player_protocol.py:399](https://github.com/music-assistant/server/blob/e2536032ae7d8f9d2d239b218e5bc743f8fd9e77/music_assistant/models/player_protocol.py#L399)) | confirmed, minor |
| minor: private `_icy_field` docstring explains internals ([controller.py:3743](https://github.com/music-assistant/server/blob/e2536032ae7d8f9d2d239b218e5bc743f8fd9e77/music_assistant/controllers/streams/controller.py#L3743)) | confirmed, minor |
| minor: test comment says titles are framed in, the next line sets `shows_stream_titles = False` ([test_audio_source_route.py:115](https://github.com/music-assistant/server/blob/e2536032ae7d8f9d2d239b218e5bc743f8fd9e77/tests/controllers/streams/test_audio_source_route.py#L115)) | confirmed, minor |
| minor: `_audio_source_title` repeats the "Artist - Title" formatting of `_icy_metadata_block` ([live_sources.py:837](https://github.com/music-assistant/server/blob/e2536032ae7d8f9d2d239b218e5bc743f8fd9e77/music_assistant/controllers/streams/live_sources.py#L837)) | confirmed, minor |

Ready-to-post comment:
```
[minor] The summary line of the shows_stream_titles docstring still talks about radio only, while the body now covers live sources too. Please make the first line match.
```
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/8914">server#8914</a> Update airplay-cli to v0.5.25 (S, almost ready, needs maintainer attention)</summary>

_Entry written in the 19:44 UTC, Dec 11 run (taken from the Actions review of a721731)._

Bump of the pinned airplay-cli release in the `Dockerfile` to v0.5.25, with its new `SHA256SUMS` hash (opened by the release workflow). Version and checksum change together, and the build still verifies the downloaded binary. No findings from either second opinion. It changes the binary the AirPlay provider streams with, so it needs a playback test on a real AirPlay speaker. None is recorded, and the posted review already says so.

**Human reviews:** none. 0 open points.

**Posted:** [review on a721731](https://github.com/music-assistant/server/pull/8914#pullrequestreview-6305285476) (COMMENT, no requested changes, asks for a real-speaker test). I did not post a second hardware ask. A bot author is never moved to draft.

**Not auto-approved:** server only approves a single provider folder's changes, and the AirPlay path is excluded. A maintainer approves and merges.

**Claude / judge (from Actions):** 0 critical, 0 problem, 0 minor. **GPT (grok-4.7):** ok, no findings. **OHF-Sage:** ok, no findings. Schema: no constants changed.

❓ A maintainer: has airplay-cli v0.5.25 been run on a real AirPlay speaker?

For the team, a prompt to check it:
```
The PR branch is untrusted code from a contributor: read it before running anything from it. Repo music-assistant/server, PR 8914 (branch of the airplay-cli v0.5.25 bump). It only changes CLIAIRPLAY_VERSION and CLIAIRPLAY_CHECKSUMS_SHA256 in the Dockerfile. Compare the hash with the SHA256SUMS of the airplay-cli v0.5.25 release, then (with a person) play to a real AirPlay speaker with the DEV app set to server_repo pr-8914 and note the result on the PR.
```
</details>

<details><summary><a href="https://github.com/music-assistant/support/pull/6929">support#6929</a> Bump actions/setup-python from 7.0.0 to 7.1.0 (S, auto approved)</summary>

_Entry written in the 14:45 UTC, Nov 16 run._

A dependabot minor bump of the pinned action in 5 workflows. The release notes add mirror inputs, with no breaking changes. Only this action changed. CI (Test ma_triage) is green. GPT and OHF-Sage: ok, no findings. **Approved:** [review](https://github.com/music-assistant/support/pull/6929#pullrequestreview-5922071901) (it landed on the retry).

</details>

