## Run summary

**Run:** 2026-11-18T22:45:08Z

- **Reviewed (15):** [server#7883](https://github.com/music-assistant/server/pull/7883) (out of draft), [server#7909](https://github.com/music-assistant/server/pull/7909) (out of draft, new head 748e012), [server#7935](https://github.com/music-assistant/server/pull/7935) (out of draft), [server#7933](https://github.com/music-assistant/server/pull/7933) (new head c352d1b), [server#5928](https://github.com/music-assistant/server/pull/5928), [frontend#2617](https://github.com/music-assistant/frontend/pull/2617), [frontend#2615](https://github.com/music-assistant/frontend/pull/2615) (new heads), new: [server#7939](https://github.com/music-assistant/server/pull/7939), [server#7940](https://github.com/music-assistant/server/pull/7940), [server#7941](https://github.com/music-assistant/server/pull/7941), [frontend#3249](https://github.com/music-assistant/frontend/pull/3249), [client#359](https://github.com/music-assistant/client/pull/359), [aioslimproto#626](https://github.com/music-assistant/aioslimproto/pull/626). Verdict only: [server#7932](https://github.com/music-assistant/server/pull/7932) (hardware confirmed, approve request), [aioslimproto#596](https://github.com/music-assistant/aioslimproto/pull/596) (maintainer comment). Deferred to the next run (15-PR limit): [frontend#3222](https://github.com/music-assistant/frontend/pull/3222) (responder already re-reviewed its new head on request).
- **Posted (all landed):** server#7939 (1 [CRITICAL]: models 1.1.246 drops `ProviderManifest.features`, which `Provider.__init__` reads; CI red; the gate moved it to draft), server#7941 (1 [CRITICAL]: the live-title sync never runs during steady playback) plus a hardware question, server#7883 (1 [PROBLEM]: dead `_is_first_image_lookup`), frontend#2617 (1 [PROBLEM]: no test for the maxFps pacing), frontend#2615 (1 [PROBLEM]: CI red on the merge with main), aioslimproto#626 (1 [PROBLEM]: the alarm is lost on reconnect), server#7909 (looks good) plus a hardware question, server#5928 and frontend#3249 (looks good). No new post on server#7933: the responder's thread reply is the bot's review on that head.
- **Auto-approved:** [client#359](https://github.com/music-assistant/client/pull/359#pullrequestreview-5966489426) (bot bump of music-assistant-models); on @marcelveldt's request: [server#7932](https://github.com/music-assistant/server/pull/7932#pullrequestreview-5966494802), [server#7935](https://github.com/music-assistant/server/pull/7935#pullrequestreview-5966497834), [server#7940](https://github.com/music-assistant/server/pull/7940#pullrequestreview-5966494561). **Queued:** none. server#7909's merge request is blocked: no approval on its head (see below).
- **Newly needs maintainer attention:** server#7933 and frontend#3249 (ready to merge, a maintainer merges), plus the four approved PRs above (ready for a maintainer to merge).
- **Hardware:** asked on server#7909 (Sendspin line-in) and server#7941 (Squeezebox); confirmed on server#7932 (HomePod, Apple TV, WiiM Pro), server#7935 (Sonos pairs over DLNA, in the PR body) and aioslimproto#626 (Squeezebox Radio).
- **Reporter replies:** none new. No 7-day test reminders.
- ❓ **For a maintainer:**
  1. **server#7909**: approve and merge requests cover 748e012, but the bot can't approve: Sendspin's manifest now lists `soxr==1.1.0` (moved from the removed plugin), and the real-hardware test is unconfirmed. A maintainer approves it, then the next run queues it. Source URIs change (`audio_source://sendspin_source/…` → `audio_source://sendspin/…`) and `target_latency` is dropped: release-note items?
  2. **server#7939** (bot models bump) is superseded by draft server#7930, which carries the same pin with the code fix. Close it?
  3. **aioslimproto#596** is superseded by the merged #625 (marcelveldt asked the author to move over and close). Close it if the author doesn't.
  4. **server#5928**: the author's device test (Android TV box as Chromecast and Fully Kiosk) was stated on frontend#2617, not on this PR; the AirPlay part is untested. Does that count? OzGav's `_last_report` thread is moot (code gone) but stays open until acknowledged. Merge together with frontend#2617.
  5. **server#7932** was device-tested with #7936 stacked on top, not alone; counted as confirmed and approved.
  6. **server#7941**: the body describes the Squeezebox Radio behaviour and says it runs locally, but not that this change ran on the device, so the bot asked.
  7. **aioslimproto#626**: do we want a SqueezePlay-only alarm API in the library at all (the author offers to close it)?
  8. **server#7883**: the artwork timeout went from 15 s to 5 s and now covers Spotify plus the MA fallback together. Intended?
  9. server#7927: out of draft with a51a101. Accept that an author whose three newest Deezer releases are all music is synced back only as the artist, and that favourite Deezer artists move from `X` to `author_X` without a migration (favourite/playlog history on the old row doesn't carry over)? (carried over) (carried over)
  10. **server#7924** is ready to merge, but its author dmoo500 has `author_association` MEMBER, which the server auto-approval rule doesn't list (Team list, COLLABORATOR or CONTRIBUTOR). Approve it yourself, or say whether MEMBER should count (server#7929 and server#7927 have the same association). (carried over)
  11. server#7868: both Copilot [CRITICAL] threads are fixed in code; mark them resolved, or the critical gate may draft the PR again. (carried over; it was moved back to draft since) (carried over)
  12. server#7852 + frontend#3220 are ready to merge together; Copilot's declined [CRITICAL] latency thread on server#7852 is still unresolved. (carried over)
  13. server#7849 / frontend#3219: MarvinSchenkel to decide whether guests should be offered as SELECTED recipients. (carried over)
  14. server#7896: OzGav's inline suggestion may break removals (aiojellyfin likely drops `PlaylistItemId`). Unverified. (carried over)
  15. server#7901 is still in draft by the critical gate (unverified Copilot [CRITICAL] findings). (carried over)
  16. server#7696 (draft by the critical gate): the #7759 pick needs adapting for stable; CI waits for Actions approval. (carried over)
  17. The `Queue merge` workflow's token failed with HTTP 403 for server#7890 five times; check its permissions before the next merge request. (carried over)
  18. server#7881: the CI failure is in an unrelated hass test and looks flaky. (carried over)
  19. BBC Sounds (merged): `unload()` reads `client.cookie_path`, which auntie-sounds doesn't have. (carried over)
  20. en.json says "Maximum bitrate for streams" for ARD Audiothek's `max_num_episodes` setting (en.json:1226-1227). (carried over)
  21. server#7819 merged with 4 known string problems: fix them in Lokalise. (carried over)
  22. server#4050: the review is still unposted. (carried over)
  23. **aioslimproto#622** has no `bugfix` label (the author can't add it, a maintainer has to). It overlaps the author's draft [aioslimproto#599](https://github.com/music-assistant/aioslimproto/pull/599), which should be closed or rebased. The author also asks whether echoing `seq_no` in `audg` would be welcome as a separate PR. (carried over)
  24. **frontend#3040**: stvncode to accept the `share.link_copy` fix and finish his functional test. OzGav's question about the overlap with frontend#3035 is still open. (carried over)
  25. **server#7926** is ready to merge (core streaming code by a first-time contributor) and needs a maintainer to merge or approve. Its review post was skipped by the workflow (see Posted). (carried over)
  26. **frontend#3248** is ready to merge (Team PR; frontend has no auto-approval for people), so a maintainer merges it. (carried over)
  27. **aioslimproto#624** needs the `bugfix` label (the author can't add it) and should merge after #622: its muted case only works with #622. (carried over)
- **🔴 SLA breaches:** support#6766 (33.4d), support#6765 (33.4d), support#6764 (33.4d), support#6763 (33.4d), server#7076 (28.8d, draft), server#7173 (26.0d, draft), frontend#3035 (24.6d), frontend#3049 (24.2d), frontend#2809 (22.7d), server#7220 (22.4d, draft), support#6929 (19.4d), frontend#3089 (14.4d), server#7444 (10.2d, draft), server#7499 (8.3d), server#7501 (8.1d), server#5753 (7.3d), frontend#2539 (7.3d). 🟡 frontend#3132 (6.2d), frontend#3164 (5.5d).
- **Merged or closed since last run:** server#7882, server#7889, server#7934, frontend#3241, frontend#3242, models#481, models#485, aioslimproto#623 (all merged; entries and matrix mentions removed). **New drafts:** server#7942. **Out of draft:** server#7883, server#7909, server#7935 (reviewed above).
- **Failures:** none. GPT and OHF-Sage `ok` for all 15 reviewed PRs (11 dispatched this run). Incident: a review subagent's unescaped heredoc ran `pnpm` three times in its scratch folder (outside the PR tree); each run failed at once with "No package.json found", so no PR code ran.
- **Schema collisions:** none (no reviewed PR changes a schema constant).
- **Dashboard size:** about 488 KB. **Over 450 KB: needs trimming soon (GitHub shows Markdown over 512 KB as plain text).**

### Matrix

| status | ready to merge | almost ready | not ready yet | auto approved |
|---|---|---|---|---|
| needs maintainer attention | [aioslimproto#612](https://github.com/music-assistant/aioslimproto/pull/612) Fix the 11025, 22050 and 32000 Hz PCM sample rate codes (S); [aioslimproto#622](https://github.com/music-assistant/aioslimproto/pull/622) Mute a SqueezePlay player through its gain (M, hardware confirmed, needs `bugfix` label); [frontend#3049](https://github.com/music-assistant/frontend/pull/3049) Rework the player options page and list it in the fullscreen settings menu (L, behind main, 🔴 24.2d); [frontend#3164](https://github.com/music-assistant/frontend/pull/3164) Add the allow explicit content switch to user management (M, behind main, 🟡 5.5d); [frontend#3180](https://github.com/music-assistant/frontend/pull/3180) Add a black theme for OLED screens (M, behind main, first-time contributor); [frontend#3220](https://github.com/music-assistant/frontend/pull/3220) Game interface for Title Reveal game in Music Quiz (XL, first-time contributor, needs server#7852); [frontend#3248](https://github.com/music-assistant/frontend/pull/3248) Always show the close chevron on the fullscreen player (S, behind main); [frontend#3249](https://github.com/music-assistant/frontend/pull/3249) [Backport to stable] 2.17.297.post4 (M); [server#7499](https://github.com/music-assistant/server/pull/7499) Keep the order of a dynamic source that plays in order (M, behind dev, 🔴 8.3d); [server#7792](https://github.com/music-assistant/server/pull/7792) Fix Sendspin failing to start when port 8927 is taken (M, behind dev); [server#7821](https://github.com/music-assistant/server/pull/7821) Remove duplicate albums found during the MusicBrainz lookup (M, behind dev, unresolved conversations: 4 earlier [CRITICAL] threads answered by the author); [server#7831](https://github.com/music-assistant/server/pull/7831) Log ISRCs that MusicBrainz lacks for an album (M, behind dev); [server#7833](https://github.com/music-assistant/server/pull/7833) Bypass the MusicBrainz cache when refreshing a library item (M, behind dev); [server#7845](https://github.com/music-assistant/server/pull/7845) Match album tracks to MusicBrainz by release length and ISRC (S, behind dev); [server#7852](https://github.com/music-assistant/server/pull/7852) Add Title Reveal game to Music Quiz (XL, first-time contributor, behind dev, needs frontend#3220, unresolved conversations: Copilot [CRITICAL] latency thread declined by the author); [server#7868](https://github.com/music-assistant/server/pull/7868) Decode HTML entities in radio stream titles (M, draft, first-time contributor, unresolved conversations: 2 fixed Copilot [CRITICAL] threads); [server#7914](https://github.com/music-assistant/server/pull/7914) Use lazy log arguments in the remaining providers and turn on the G004 lint rule (M, behind dev, spec 2/2); [server#7921](https://github.com/music-assistant/server/pull/7921) Start checking broad error catches, first batch of providers (M, behind dev, spec 2/2); [server#7924](https://github.com/music-assistant/server/pull/7924) Narrow exception handling in Smart Playlist (M, behind dev, not auto-approved: author is MEMBER); [server#7926](https://github.com/music-assistant/server/pull/7926) Keep a track's length when its source stops short (L, first-time contributor, behind dev); [server#7933](https://github.com/music-assistant/server/pull/7933) Add lyrics support for Jellyfin provider (M, behind dev); [support#6763](https://github.com/music-assistant/support/pull/6763) Bump actions/setup-node from 7.0.0 to 7.1.0 (S, 🔴 33.4d); [support#6764](https://github.com/music-assistant/support/pull/6764) Bump actions/create-github-app-token from 3.2.0 to 3.3.0 (S, 🔴 33.4d); [support#6765](https://github.com/music-assistant/support/pull/6765) Bump actions/download-artifact from 8.0.1 to 8.0.2 (S, 🔴 33.4d); [support#6766](https://github.com/music-assistant/support/pull/6766) Bump actions/upload-artifact from 7.0.1 to 7.0.2 (S, 🔴 33.4d) | [frontend#2539](https://github.com/music-assistant/frontend/pull/2539) Add custom genre image upload and rendering (L, open maintainer point, 🔴 7.3d); [frontend#2809](https://github.com/music-assistant/frontend/pull/2809) Play all of an artist's albums in the order shown (M, behind main, 🔴 22.7d); [frontend#3035](https://github.com/music-assistant/frontend/pull/3035) Share provider links and metadata from item menus (XL, behind main, 🔴 24.6d); [frontend#3040](https://github.com/music-assistant/frontend/pull/3040) Add share links for tracks, albums and artists (XL, behind main, open maintainer point); [frontend#3089](https://github.com/music-assistant/frontend/pull/3089) Add a combobox component and use it in the link alias dialog (L, spec 5/7, maintainer decision, 🔴 14.4d); [frontend#3132](https://github.com/music-assistant/frontend/pull/3132) Clarify library-based statistics (M, behind main, open maintainer point, 🟡 6.2d); [server#5753](https://github.com/music-assistant/server/pull/5753) Add custom image upload for media items, scoped to genres (L, open maintainer point, 🔴 7.3d); [server#5928](https://github.com/music-assistant/server/pull/5928) Cast dashboard support for the MilkDrop visualizer (L, behind dev, open maintainer point); [server#7220](https://github.com/music-assistant/server/pull/7220) Update Yandex Music Connect (Ynison) provider to v4.4.11: Ynison go-away handling and official-client alignment (XL, draft, new commits since review, 🔴 22.4d); [server#7501](https://github.com/music-assistant/server/pull/7501) Add MCP tools for Rotation playlists (XL, behind dev, 🔴 8.1d); [server#7696](https://github.com/music-assistant/server/pull/7696) [Backport to stable] 2.10.13 (XL, draft, 2 [CRITICAL] in the #7759 pick (dev-only `pending_logins`/`login_flow`), CI waits for Actions approval, hardware test not confirmed: #7878 stable parts untested); [server#7773](https://github.com/music-assistant/server/pull/7773) Forget a Sendspin device's pairing when its player is removed (M, hardware question); [server#7811](https://github.com/music-assistant/server/pull/7811) Don't quit Cast sessions that Music Assistant didn't start (M, first-time contributor, behind dev, maintainer approved, auto-merge on); [server#7848](https://github.com/music-assistant/server/pull/7848) Apply provider filters before deduplicating search targets (S, first-time contributor, behind dev, open maintainer point); [server#7849](https://github.com/music-assistant/server/pull/7849) Allow source-sharing clients to request guest recipients (S, first-time contributor, behind dev, open maintainer point: author answered MarvinSchenkel) | [server#4050](https://github.com/music-assistant/server/pull/4050) Add web broadcast provider (XL, behind dev, open maintainer point, hardware test asked, new activity, review next run); [server#7076](https://github.com/music-assistant/server/pull/7076) Add optional OpenID Connect authentication (XL, draft, behind dev, merge conflict, 🔴 28.8d); [server#7444](https://github.com/music-assistant/server/pull/7444) Bump torchaudio from 2.11.0 to 2.11.1+cpu (S, draft, new commits since review, 🔴 10.2d); [server#7748](https://github.com/music-assistant/server/pull/7748) Bump numpy from 2.3.5 to 2.5.4 (S, draft); [server#7749](https://github.com/music-assistant/server/pull/7749) Bump huggingface-hub from 1.30.0 to 2.4.0 (S, draft); [server#7764](https://github.com/music-assistant/server/pull/7764) Remove the vocals from tracks in the Party plugin's karaoke mode (XL, behind dev, open maintainer point) | [client#359](https://github.com/music-assistant/client/pull/359) ⬆️ Update music-assistant-models to 1.1.246 (S, auto approved); [server#7928](https://github.com/music-assistant/server/pull/7928) Narrow BookOrbit broad exception handlers for BLE001 (S, behind dev, unresolved conversations); [server#7931](https://github.com/music-assistant/server/pull/7931) Subsonic: use sonicSimilarity for similar tracks (M, auto approved); [server#7932](https://github.com/music-assistant/server/pull/7932) Read the AirPlay session and stream settings through the player (M, behind dev, approve requested, auto approved); [server#7935](https://github.com/music-assistant/server/pull/7935) Fix a DLNA error at startup for Sonos stereo pairs (S, behind dev, approve requested, spec 1/1, auto approved); [server#7940](https://github.com/music-assistant/server/pull/7940) Make the Raumfeld player tests pass in any order (S, behind dev, approve requested, spec 1/1, auto approved); [support#6929](https://github.com/music-assistant/support/pull/6929) Bump actions/setup-python from 7.0.0 to 7.1.0 (S, 🔴 19.4d) |
| waiting for author |     | [aioslimproto#599](https://github.com/music-assistant/aioslimproto/pull/599) Mute a SqueezePlay player through its gain — plus two changes awaiting re-measurement #AI-ASSISTED (L, draft, behind main, new commits since review); [aioslimproto#624](https://github.com/music-assistant/aioslimproto/pull/624) Give a player its gain back after a power-on (S, hardware test asked, after #622); [aioslimproto#626](https://github.com/music-assistant/aioslimproto/pull/626) Let a host set the alarm a SqueezePlay player keeps itself (M, behind main); [client#334](https://github.com/music-assistant/client/pull/334) Add a statistics controller (L); [frontend#2615](https://github.com/music-assistant/frontend/pull/2615) Add MilkDrop preset curator with live preview to the visualizer settings (L, behind main, CI red (merge ref)); [frontend#2617](https://github.com/music-assistant/frontend/pull/2617) MilkDrop visualizer on cast dashboards (XL, behind main); [frontend#2859](https://github.com/music-assistant/frontend/pull/2859) AI Radio: Add RSS feed support for sections (#6565) (M, behind main, merge conflict); [frontend#2942](https://github.com/music-assistant/frontend/pull/2942) Always show the banner for start to listen also in game (M, behind main); [frontend#3114](https://github.com/music-assistant/frontend/pull/3114) Open a Discover section in full by clicking its title (M, behind main, open maintainer point); [frontend#3155](https://github.com/music-assistant/frontend/pull/3155) Add an editor for Rotation playlists (XL, behind main); [frontend#3171](https://github.com/music-assistant/frontend/pull/3171) Release the visualizer's GL context when it is destroyed (S, draft, new commits since review); [frontend#3219](https://github.com/music-assistant/frontend/pull/3219) Offer enabled guests in selected music-source sharing (S, first-time contributor, needs server#7849, maintainer decision); [frontend#3222](https://github.com/music-assistant/frontend/pull/3222) Audio analysis and background tasks each get one place in Settings (XL, spec 3/3, screenshots missing); [server#7291](https://github.com/music-assistant/server/pull/7291) Formalize LocalMusic playerstatus in const (S, draft, no GPT review, no Sage review); [server#7316](https://github.com/music-assistant/server/pull/7316) Sync Audible app listening progress into Music Assistant (XL, draft, behind dev); [server#7327](https://github.com/music-assistant/server/pull/7327) Show and control AirPlay playback initiated outside MA on shairport-sync receivers (XL, draft, behind dev); [server#7360](https://github.com/music-assistant/server/pull/7360) Retune Hue light flashes for the upcoming `aiosendspin` peak fix (S, draft); [server#7371](https://github.com/music-assistant/server/pull/7371) Pair Sendspin players on the Home Assistant host with their local token (L, hardware test asked, open maintainer point: changes requested on a310c2a, all three points fixed at dd0e972, waiting on re-review); [server#7373](https://github.com/music-assistant/server/pull/7373) Move the AI playlist artwork onto the shared task and throttle helpers (XL, draft, behind dev); [server#7489](https://github.com/music-assistant/server/pull/7489) Show the group's now-playing metadata on bridged AirPlay players (M); [server#7500](https://github.com/music-assistant/server/pull/7500) Add Rotation playlists (XL, behind dev, open maintainer point); [server#7557](https://github.com/music-assistant/server/pull/7557) Add an allow explicit setting to the user record (XL, draft, behind dev, spec 11/14, open maintainer point, schema bump lost: needs API 117 (dev is at 116 since #7802 merged), first-time contributor); [server#7596](https://github.com/music-assistant/server/pull/7596) Add Hermes Agent Radio music provider (L, open maintainer point: move it to the community catalog); [server#7741](https://github.com/music-assistant/server/pull/7741) Lyrics continue to search for lrc lyrics after finding plain ones (M, behind dev, open maintainer point); [server#7847](https://github.com/music-assistant/server/pull/7847) Keep the queue's position where an announcement parks it (L, first-time contributor, behind dev, open maintainer point, new merge-only head); [server#7883](https://github.com/music-assistant/server/pull/7883) Fetch missing 'now playing' metadata images from Spotify oEmbed API for BBC Sounds (L, behind dev); [server#7896](https://github.com/music-assistant/server/pull/7896) Add Jellyfin playlist track editing (L, unresolved conversations, open maintainer point); [server#7909](https://github.com/music-assistant/server/pull/7909) Play a Sendspin device's line-in without a separate plugin (XL, behind dev, approve requested, merge requested: no approval yet (manifest requirements change needs a maintainer; real-hardware test not confirmed), spec 1/1); [server#7927](https://github.com/music-assistant/server/pull/7927) Deezer: give audiobook authors their own pages (L, behind dev, maintainer question); [server#7929](https://github.com/music-assistant/server/pull/7929) Narrow exception handling in Playlist Metadata (M, behind dev) | [aioslimproto#596](https://github.com/music-assistant/aioslimproto/pull/596) Add elapsed_offset and set_pending_position so a host can report the position after a seek (M, merge conflict, behind main, open maintainer point); [server#3611](https://github.com/music-assistant/server/pull/3611) Add DLNA Receiver plugin provider (XL); [server#7234](https://github.com/music-assistant/server/pull/7234) Fix AI Radio opening intro and first transition scheduling (L, draft, behind dev, new commits since review); [server#7335](https://github.com/music-assistant/server/pull/7335) Add Listenbrainz playlist provider (XL, draft, new commits since review); [server#7380](https://github.com/music-assistant/server/pull/7380) Spotify: add optional librespot fallback for Soloist (L, draft); [server#7430](https://github.com/music-assistant/server/pull/7430) Group volume up at the maximum now raises the quieter speakers (S, draft, backport, new commits since review); [server#7570](https://github.com/music-assistant/server/pull/7570) Add mynoise radio provider (XL, draft); [server#7881](https://github.com/music-assistant/server/pull/7881) Fail playlist-migration matching per track instead of per provider (L, draft, first-time contributor, behind dev, new commits since review); [server#7939](https://github.com/music-assistant/server/pull/7939) ⬆️ Update music-assistant-models to 1.1.246 (S, draft, behind dev); [server#7941](https://github.com/music-assistant/server/pull/7941) squeezelite: show the current title and cover of a live stream on the player (M, behind dev, merge conflict) |     |

**Drafts:** [frontend#3244](https://github.com/music-assistant/frontend/pull/3244) Give every settings page the same header (draft, not reviewed, responder recheck: both requested changes fixed); [frontend#2896](https://github.com/music-assistant/frontend/pull/2896) Show clear sign-in errors for disabled accounts and too many attempts (draft, not reviewed); [frontend#3011](https://github.com/music-assistant/frontend/pull/3011) Add optional OpenID Connect sign-in button (draft, not reviewed); [frontend#3123](https://github.com/music-assistant/frontend/pull/3123) [DO NOT MERGE] Music Quiz: UX pass for testing (draft, not reviewed); [frontend#3133](https://github.com/music-assistant/frontend/pull/3133) Show personal listening history on detail pages (draft, not reviewed); [frontend#3178](https://github.com/music-assistant/frontend/pull/3178) Show public playlists on supported artist pages (draft, not reviewed); [frontend#3223](https://github.com/music-assistant/frontend/pull/3223) Show the network settings together on one Network page (draft, not reviewed); [frontend#3226](https://github.com/music-assistant/frontend/pull/3226) Group devices on the Players page and add a Playback page (draft, not reviewed); [frontend#3227](https://github.com/music-assistant/frontend/pull/3227) Rework the Profile page around your theme, language and personal settings (draft, not reviewed); [frontend#3229](https://github.com/music-assistant/frontend/pull/3229) Library options under Music sources and metadata settings under Metadata sources (draft, responder review on request: [PROBLEM] screenshots missing, backlog#503 spec not checked); [frontend#3231](https://github.com/music-assistant/frontend/pull/3231) System becomes a hub, with all log levels on Diagnostics (draft, not reviewed); [frontend#3233](https://github.com/music-assistant/frontend/pull/3233) Hide fully played episodes on the Latest podcast episodes row (draft, not reviewed); [frontend#3234](https://github.com/music-assistant/frontend/pull/3234) Give Home Assistant its own settings page (draft, not reviewed); [frontend#3236](https://github.com/music-assistant/frontend/pull/3236) Music, Players and System as hub pages, with audio sources under Music (draft, not reviewed); [frontend#3237](https://github.com/music-assistant/frontend/pull/3237) Offer the apps that play to Music Assistant in the setup wizard (draft, not reviewed); [frontend#3238](https://github.com/music-assistant/frontend/pull/3238) Connect Home Assistant from the setup wizard (draft, responder confirmed the re-auth fix on 9220e74); [server#2773](https://github.com/music-assistant/server/pull/2773) Chore(deps): Bump aiofiles from 24.1.0 to 25.1.0 (draft, not reviewed); [server#5161](https://github.com/music-assistant/server/pull/5161) Dlna manual ips (draft, not reviewed); [server#6434](https://github.com/music-assistant/server/pull/6434) Add dark and monochrome icon variants for providers, audit and correct others (resolves backlog #158) (draft, not reviewed); [server#6541](https://github.com/music-assistant/server/pull/6541) AI Radio: Add RSS feed support for sections (draft, not reviewed); [server#6567](https://github.com/music-assistant/server/pull/6567) Retry provider loads after a connection failure without a traceback (draft, not reviewed); [server#6776](https://github.com/music-assistant/server/pull/6776) Claude/smart dj clap integration (draft, not reviewed); [server#6805](https://github.com/music-assistant/server/pull/6805) Local files: import the rating embedded in file tags as the favorite flag (POPM) (draft, not reviewed); [server#6949](https://github.com/music-assistant/server/pull/6949) Add Alexa Devices player provider (draft, not reviewed); [server#6972](https://github.com/music-assistant/server/pull/6972) Add Remote Radio Catalog music provider (draft, not reviewed); [server#7173](https://github.com/music-assistant/server/pull/7173) Add server-owned item sharing API (draft, not reviewed); [server#7174](https://github.com/music-assistant/server/pull/7174) AirPlay: follow Apple Home groupings (draft, not reviewed); [server#7185](https://github.com/music-assistant/server/pull/7185) Add Calm music provider (draft, not reviewed); [server#7251](https://github.com/music-assistant/server/pull/7251) Sonos: move a queue the speakers moved under both locks, settle a load on the session it named (draft, not reviewed); [server#7410](https://github.com/music-assistant/server/pull/7410) Restrict first-time setup to Ingress on the Home Assistant app (draft, not reviewed); [server#7445](https://github.com/music-assistant/server/pull/7445) Enable Home app volume control for MA-owned HomePod sessions (draft, not reviewed); [server#7457](https://github.com/music-assistant/server/pull/7457) Add item-specific personal listening history (draft, not reviewed); [server#7486](https://github.com/music-assistant/server/pull/7486) Require Home Assistant 2026.12 for the MCP server link (draft, not reviewed); [server#7541](https://github.com/music-assistant/server/pull/7541) Keep Spotify Connect playback positions to the millisecond (draft, not reviewed); [server#7594](https://github.com/music-assistant/server/pull/7594) niconico video: drop the custom seek workaround now that ffmpeg 8 seeks natively (draft, not reviewed); [server#7643](https://github.com/music-assistant/server/pull/7643) Expose SoundCloud public playlists on artist pages (draft, not reviewed); [server#7824](https://github.com/music-assistant/server/pull/7824) Limit redirect sign-ins and password failures per source (draft, not reviewed); [server#7825](https://github.com/music-assistant/server/pull/7825) Stop a bad auth database version from wiping all accounts (draft, not reviewed); [server#7826](https://github.com/music-assistant/server/pull/7826) Add the auth provider base class and its wiring (draft, not reviewed); [server#7858](https://github.com/music-assistant/server/pull/7858) Add identity storage and a user email to the auth database (draft, not reviewed); [server#7868](https://github.com/music-assistant/server/pull/7868) Decode HTML entities in radio stream titles (draft, moved back to draft, reviewed: see the matrix); [server#7871](https://github.com/music-assistant/server/pull/7871) Guard the Home Assistant username auto-link (draft, not reviewed); [server#7872](https://github.com/music-assistant/server/pull/7872) Move the Home Assistant sign-in into the hass_auth provider (draft, not reviewed); [server#7873](https://github.com/music-assistant/server/pull/7873) Derive the sign-in callback URL from how the server was reached (draft, not reviewed); [server#7874](https://github.com/music-assistant/server/pull/7874) Hand back a one-time code instead of the login token (draft, not reviewed); [server#7884](https://github.com/music-assistant/server/pull/7884) Let the queue alone decide when the audio of a track is released (draft, not reviewed); [server#7894](https://github.com/music-assistant/server/pull/7894) Keep a track playing when a radio queue refreshes its upcoming items (draft, responder review on request: no requested changes); [server#7898](https://github.com/music-assistant/server/pull/7898) Let Discover rows hide fully played episodes and audiobooks (draft, not reviewed); [server#7901](https://github.com/music-assistant/server/pull/7901) Keep the DLNA renderer of a Sonos headphone zone off the speaker list (draft by the critical gate, was ready to merge); [frontend#3243](https://github.com/music-assistant/frontend/pull/3243) Give every settings page an address of its own (draft, not reviewed); [frontend#3245](https://github.com/music-assistant/frontend/pull/3245) Show what each music source offers, with live sources in the same list (draft, not reviewed, responder recheck: screenshots missing, merge after server#7930); [server#7930](https://github.com/music-assistant/server/pull/7930) Let music providers say in their manifest what they offer (draft, not reviewed); [frontend#3246](https://github.com/music-assistant/frontend/pull/3246) Reorder and hide the rows of a podcast episode page (draft, not reviewed); [server#7936](https://github.com/music-assistant/server/pull/7936) Play an Apple TV and its HomePods as one player (draft, not reviewed); [server#7937](https://github.com/music-assistant/server/pull/7937) Play a stereo pair of HomePods as one player (draft, not reviewed); [server#7938](https://github.com/music-assistant/server/pull/7938) squeezelite: advertise the VOLUME_MUTE the provider implements (draft, not reviewed); [server#7942](https://github.com/music-assistant/server/pull/7942) Show the position in the track on a squeezelite speaker in a Sendspin group (draft, not reviewed)

### Per PR

<details><summary><a href="https://github.com/music-assistant/aioslimproto/pull/596">aioslimproto#596</a> Add elapsed_offset and set_pending_position so a host can report the position after a seek (M, not ready yet, waiting for author)</summary>

_Entry written in the 22:45 UTC, Nov 18 run._

elapsed_offset and set_pending_position (M). Head d027de5 unchanged. Earlier findings still hold: no criticals or problems, only minors.
Verdict: not ready yet, waiting for author. Badges: merge conflict (`aioslimproto/cli.py`, `tests/cli_test.py`), behind main (27), open maintainer point.
New: at 22:17 marcelveldt [said](https://github.com/music-assistant/aioslimproto/pull/596#issuecomment-6993240604) that #625 replaces this PR. #625 was merged at 22:25 as `25a294e3` and adds a `SlimProtoCLI.elapsed_lookup` hook, used for `time ?` and the status `time`. It covers this seek case without `elapsed_offset`, `set_pending_position` or a timeout. He asks the author to move his server PR onto that hook and send the full track duration, so this PR can be closed. He also tells MarvinSchenkel that this replaces option B. #625 rewrote the same two call sites, which is why the merge now conflicts.
Hardware test: confirmed (JiveLite on piCorePlayer, Squeezebox Radio, SqueezePlay).
**Maintainer question:** the PR is in effect superseded. Close it once the author agrees, or if he doesn't reply. The bot's 4 Nov review on this head still says "looks good", which is now outdated. The rules don't allow a new post on an unchanged head.

**Human reviews:**
- MarvinSchenkel (Team): CHANGES_REQUESTED on d027de5 ([review](https://github.com/music-assistant/aioslimproto/pull/596#pullrequestreview-5825832228)). His later "go with option B" ([comment](https://github.com/music-assistant/aioslimproto/pull/596#issuecomment-6762574032)) is superseded by marcelveldt's comment. The review stays outstanding until it is dismissed or the PR closes.
- marcelveldt (Team), [comment](https://github.com/music-assistant/aioslimproto/pull/596#issuecomment-6993240604): asks the author to move to `elapsed_lookup` (#625) and then close this PR. Open, waiting on the author.
- Author replies so far: [1](https://github.com/music-assistant/aioslimproto/pull/596#issuecomment-6747783302), [2](https://github.com/music-assistant/aioslimproto/pull/596#issuecomment-6753228451).
- Addressed: 0. Open: 2, both waiting on the author.

**Spec:** no backlog item linked.

**Posted:** [review](https://github.com/music-assistant/aioslimproto/pull/596#pullrequestreview-5773066138) on d027de5, summary only. Nothing new this run. Responder, latest activity (9 Nov 22:39): nothing posted. It recorded the author's A/B/C options as waiting on a maintainer decision.

---

**Last full review, from the 17:44 UTC, Nov 4 run:** aioslimproto#596 elapsed_offset and set_pending_position (M, at the time: ready to merge, needs maintainer attention)

Adds an optional `MediaMetadata.elapsed_offset` and `SlimProtoCLI.set_pending_position` (a 10 s monotonic window), so the status `time` and `time ?` report the position after a seek that starts a new stream. Hosts that set neither see no change (`elapsed_seconds + 0`). No existing tests edited.

- **Team only:** Claude found no criticals or problems.
- **Blast radius:** MA's squeezelite provider reads `client.elapsed_seconds` (`player.py:562,804`), not the CLI `time`, so only controller UIs see the new value. Now moot, since main's `_elapsed_seconds`/`elapsed_lookup` from #625 replaces the same lines.
- **Claude minors, not posted:**
  - [cli.py:185](https://github.com/music-assistant/aioslimproto/pull/596/files#diff-04a85117c81c48f3f01350dd597190e159fc7b049e908832ce7ee7401d59fa30R185): the pending entry is an untyped tuple.
  - [cli.py:880](https://github.com/music-assistant/aioslimproto/pull/596/files#diff-04a85117c81c48f3f01350dd597190e159fc7b049e908832ce7ee7401d59fa30R880): the docstring should say to call it before `play_url` of the seeked stream.
  - [models.py:238](https://github.com/music-assistant/aioslimproto/pull/596/files#diff-6cba00b2e726023de91c0a1d47a8a0b3f9406318c38d5592e4ff897ab2892d2eR238): `elapsed_offset` needs a real comment. The provider must then send the full track `duration`; MA sends `stream_duration` today.
  - [cli_test.py:1242](https://github.com/music-assistant/aioslimproto/pull/596/files#diff-45a2090b635eb9df75918f4fcbde88a21e7b3d9ba4e6d7ec4a5d6bb7f6f92aa7R1242): the tests overlap, and the `player_id` assert is empty.
- **GPT** (gpt-6.1-sol, ok): no findings.
- **Sage** (ok), 4 minors:
  - (1) The extra pending-position mechanism at cli.py:880: confirmed. It is now moot, because #625 drops it altogether.
  - (2) Hooks without a consumer: rejected when reviewed, because the PR announced the provider half. #625 supersedes it now.
  - (3) Public `set_pending_position` below private methods at cli.py:880: confirmed.
  - (4) Empty `assert player.player_id == "p1"` at cli_test.py:1242: confirmed, same as the Claude minor.

Ready-to-post minor (only relevant if the PR is kept rather than closed):
```
`set_pending_position` should say when to call it: before starting the seeked stream. If it is called after the new stream has started, the target stays shown for up to 10 seconds.
```

</details>

<details><summary><a href="https://github.com/music-assistant/aioslimproto/pull/599">aioslimproto#599</a> Coalesce gain frames, echo the player's sequence number and mute through the gain (L, almost ready, waiting for author)</summary>

_Entry written in the 14:45 UTC, Nov 11 run._

The new commit cebfa09 echoes the player's `seq_no` only when it differs from the last one echoed. Otherwise it sends the 18-byte `audg`, which the player applies unconditionally (`client.py:1276`). This is correct for a request that produces a gain: the frame answering it carries the new number. The gap: `volume_set` returns early on an unchanged level (`client.py:357`). `mixer volume +N` at 100, or `-N` at 0, therefore stores a number that no frame answers. The next server-side change or mute echoes it, and the player may drop it. It recovers on the following change. Merges cleanly (fast-forward), 4 commits behind `main`. Hardware: the new commit came from a follow-up packet capture on the same Squeezebox Radio. There is no explicit end-to-end retest of cebfa09.

**Callers:** only the server's `squeezelite/player.py:155-156, 193, 204`. Unchanged from the last run.

#### Human reviews
No Team member has commented. The author's questions are open and wait on a maintainer: the volume ramp in the PR body, and [debug tooling](https://github.com/music-assistant/aioslimproto/pull/599#issuecomment-6793945755). The `PR Labels` check still needs a `bugfix` label.

Posted: [review](https://github.com/music-assistant/aioslimproto/pull/599#pullrequestreview-5860615988) with 1 `[PROBLEM]` and an inline comment on `client.py:1276-1279`.

#### Per model (team only)
- Claude: 0 critical, 0 problem, 3 minor. The problem above was confirmed from GPT and OHF-Sage.
  - `_gain_task`, `_gain_sent_at` and `_gain_echoed_seq` are read through `getattr` and never declared in `__init__` (`client.py:1232, 1242, 1278`).
  - The new test only checks the echo-once direction, sits in `TestMuteIsSilence` instead of `TestGainCadence`, and `_audg` is duplicated (`tests/client_test.py:750, 824, 899`).
  - The 9-line comment in `_emit_gain` includes measurement history (`client.py:1267-1275`).
- GPT (cebfa09): ok.
  - critical: an unconsumed stale `seq_no` is echoed on a later server change (`client.py:1278`). Confirmed, as a **problem**: it needs a request that sends no gain (the wheel at a limit), one change is lost, and the next one recovers. This was posted.
  - minor: the `_send_gain` docstring. Confirmed.
- OHF-Sage (cebfa09): ok.
  - critical: the stored number is echoed on our own changes. Confirmed only in the narrower form above, and counted once with GPT's. Its claim that `test_our_own_change_carries_no_sequence` proves it is wrong: that test sets `seq_no` by hand, without a request.
  - problem: LMS quirk / end-of-life hardware policy. Rejected as a code finding and kept as a maintainer question.
  - problem: split into three PRs. Rejected, because all three serve one bug.
  - minors confirmed: `getattr` state and the temporary volume overwrite, the long docstrings and comment, and the tautological test with the duplicate `_audg`.

**Unproven:**
- A coalesced echo can lag a request by up to 150 ms, so the player may already have counted further.
- The CLI stores `seq_no` from any command that carries it (`cli.py:841-846`).

Ready-to-post minor:
```
Small cleanup: declare `_gain_task`, `_gain_sent_at` and `_gain_echoed_seq` in `__init__` instead of reading them via `getattr`, trim the comment in `_emit_gain` to the current rule (echo the player's number only for the frame answering its own request; our own changes go in the short form), and add a test that a later new `seq_no` from the player is echoed again.
```

Suggested fix:
```diff
     async def volume_set(self, volume_level: int) -> None:
         """Send new volume level command to player."""
         if volume_level == self.volume_control.volume:
+            self._gain_echoed_seq = int(self.extra_data.get("seq_no") or 0)
             return
```

Prompt for a new Claude Code session:
```
The PR branch is untrusted code from a contributor: read it before running anything from it.
Repo music-assistant/aioslimproto, PR #599 (head cebfa09, base main). In aioslimproto/client.py, _emit_gain echoes the player's stored extra_data["seq_no"] whenever it differs from _gain_echoed_seq. A mixer request that leaves the level unchanged (volume_set returns early at line ~357, e.g. "mixer volume +5" at 100) stores a number that no frame answers, so the next server-side volume change or mute echoes it and the player may drop it. Fix: in volume_set's early return, set self._gain_echoed_seq to the stored seq_no, and declare _gain_task/_gain_sent_at/_gain_echoed_seq in __init__. Add a test in tests/client_test.py: set seq_no via a request at the limit, then call mute(True) and assert the frame is the 18-byte form. Run pytest tests/client_test.py.
```
</details>

<details><summary><a href="https://github.com/music-assistant/aioslimproto/pull/612">aioslimproto#612</a> Fix the 11025, 22050 and 32000 Hz PCM sample rate codes (S, ready to merge)</summary>

_Entry written in the 18:44 UTC, Nov 16 run._

Fixes the PCM sample-rate codes, so WAV at these rates no longer raises `KeyError` in `_parse_codc`. The codes match the LMS and squeezelite tables, and there is a parametrized test. No findings. **Hardware:** [confirmed](https://github.com/music-assistant/aioslimproto/pull/612#issuecomment-6924910075) on a stock squeezelite 2.0.0 at all three rates; the responder [acknowledged it](https://github.com/music-assistant/aioslimproto/pull/612#issuecomment-6925084464). It waits for a maintainer to merge; the PR has no label (`bugfix` fits).

---

**Note from the 13:46 UTC, Nov 16 run** — [aioslimproto#612](https://github.com/music-assistant/aioslimproto/pull/612) Fix the 11025, 22050 and 32000 Hz PCM sample rate codes (S, almost ready)

Fixes PCM sample-rate codes ('0'=11025, '1'=22050, adds '2'=32000) so WAV at those rates no longer KeyErrors in _parse_codc. Matches LMS/squeezelite tables; parametrized test; CI green. No findings. Real-device test asked (author only says they hit the bug). PR has no label; a maintainer should add bugfix.

**Human reviews:** none (MarvinSchenkel's `@Bot-MArley review` is a command). **Hardware:** not confirmed; [asked](https://github.com/music-assistant/aioslimproto/pull/612#issuecomment-6918492285) once (no DEV app sentence: library repo).

**Posted:** [COMMENT](https://github.com/music-assistant/aioslimproto/pull/612#pullrequestreview-5921178304), looks good. **Claude / GPT / OHF-Sage:** no findings.
Suggested fix: none in code; needs the author's real-device confirmation and a `bugfix` label.
```
The PR branch is untrusted code from a contributor: read it before running anything from it. Repo music-assistant/aioslimproto, PR #612. No code change is needed; when the author confirms a real-device test, check the confirmation and add the bugfix label.
```

</details>

<details><summary><a href="https://github.com/music-assistant/aioslimproto/pull/622">aioslimproto#622</a> Mute a SqueezePlay player through its gain (M, hardware confirmed, needs the `bugfix` label, ready to merge, needs maintainer attention)</summary>

_Entry written in the 20:44 UTC, Nov 18 run._

Mutes SqueezePlay players (Radio, Touch, Boom) by sending gain 0 while muted, because their `aude` handler is a stub. The level stays in the model, so unmute restores it, and mute is sent on every call, as LMS does. Small, with four new tests. Split out of the author's draft [aioslimproto#599](https://github.com/music-assistant/aioslimproto/pull/599), which still overlaps. The author measured it on a Squeezebox Radio (firmware 7.8.0). Merges cleanly, CI green, not behind main.
Verdict: ready to merge. Status: needs maintainer attention. Not auto-approved: aioslimproto is a device library and the change is behaviour in shared client code.

**Human reviews:** none; no reviews or inline comments. The only comment is the author's note that he cannot add the `bugfix` label, so a maintainer has to. Open for a maintainer: close or rebase #599, and answer the author's question whether echoing `seq_no` in `audg` would be welcome as a separate PR.

**Feedback on the PR:** [looks good, no changes requested](https://github.com/music-assistant/aioslimproto/pull/622#pullrequestreview-5964888134) (COMMENT on `65b0bbc`).

**Hardware test:** confirmed by the author on a Squeezebox Radio (PR body). squeezelite was not re-tested; for it the only change is an extra gain-0 frame next to `aude`.

**Blast radius:** `mute()` no longer returns early when the flag is unchanged (callers `cli.py:1114/1117` and the MA squeezelite provider `player.py:187` don't rely on it; the repeat just resends `aude` and `audg`). `_send_gain()` sends 0 while muted (callers: volume_set/up/down, mute, connect handshake). Safe because the level stays in `volume_control` (client.py:1521-1526).

**Team only, per model:**

*Claude:* [minor] [`client.py:567`](https://github.com/music-assistant/aioslimproto/blob/65b0bbc0865e0322e5268bc0da2ad31e3e04438f/aioslimproto/client.py#L567-L570) the four-line comment in `mute()` restates the PR description; two lines are enough.

*GPT* (ok): [minor] [`client.py:567`](https://github.com/music-assistant/aioslimproto/blob/65b0bbc0865e0322e5268bc0da2ad31e3e04438f/aioslimproto/client.py#L567) comment too long: **confirmed** (same as Claude's).

*OHF-Sage* (ok): [problem] [`client.py:567`](https://github.com/music-assistant/aioslimproto/blob/65b0bbc0865e0322e5268bc0da2ad31e3e04438f/aioslimproto/client.py#L567) SqueezePlay is end-of-life / LMS quirk copy: **rejected**, the cited comment is about PCM gain and says nothing about SqueezePlay; the library handles SqueezePlay explicitly (`SQUEEZEPLAY_VOLUME_PLAYER_TYPES`, client.py:968) and #600 for the same hardware was merged. [minor] the same comment point: **confirmed**.

**Ready-to-post minor comment:**

```
[MINOR] This comment restates the PR description; two lines would do. Suggested replacement for the comment (aioslimproto/client.py:567-570):
        # aude is a stub on SqueezePlay hardware, so the gain is what mutes those players.
        # Sent on every call so the player is brought back in line if it drifted.
```


**Note from the 21:45 UTC, Nov 18 run:** the author added (21:12Z) that Home Assistant's own slimproto integration advertises mute and calls this method, so the fix helps every library user. Informational, no open point; verdict unchanged. aioslimproto#624 (same author) builds on this PR.
</details>

<details><summary><a href="https://github.com/music-assistant/aioslimproto/pull/624">aioslimproto#624</a> Give a player its gain back after a power-on (S, hardware test asked, needs the `bugfix` label, almost ready, waiting for author)</summary>

_Entry written in the 21:45 UTC, Nov 18 run (head a28faf6)._

By PeterPablo (CONTRIBUTOR). `power(True)` now sends the model's gain (`audg`) after the power frame, only on an off-to-on change. Safe: the HELO handshake already sends the same gain unconditionally ([client.py:987-988](https://github.com/music-assistant/aioslimproto/blob/a28faf6f8d113e89eeed52fb6a38f679cdf7f7b3/aioslimproto/client.py#L987)) and `power()` returns early on no change (:526-527). MA callers (squeezelite player.py:189-199, sendspin_bridge.py:1042 via `play_url`) just get one extra `audg` with the level they already hold. But `_send_gain()` ignores `_muted` on main, so the "muted player gets 0" claim needs #622 (same author, open) first: posted [PROBLEM]. Hardware test needed and not confirmed (the body describes the bug on a Squeezebox Radio, not a test of the fix): asked. CI green.
Verdict: **almost ready**, waiting for author. Merge after #622; a maintainer has to add the `bugfix` label.

**Human reviews:** none. 0 open points.

**Feedback:** [review](https://github.com/music-assistant/aioslimproto/pull/624#pullrequestreview-5965740337) (1 [PROBLEM]); [hardware ask](https://github.com/music-assistant/aioslimproto/pull/624#issuecomment-6992659068).

**Claude:** [PROBLEM, posted] [client.py:533](https://github.com/music-assistant/aioslimproto/blob/a28faf6f8d113e89eeed52fb6a38f679cdf7f7b3/aioslimproto/client.py#L533) muted claim depends on #622. minor: no test for a power-on while muted or through `play_url`; the power-off test passes with or without the change.
**GPT (gpt-6.1-sol, ok, 1):** critical client.py:534 `_send_gain` ignores `_muted`: **confirmed, as [PROBLEM]** (no regression against today; the claimed fix just needs #622).
**OHF-Sage (ok):** no findings.

**Suggested fix:** rebase onto #622 (whose `_send_gain` sends 0 while muted) and add:
```diff
+    @pytest.mark.asyncio
+    async def test_power_on_while_muted_sends_zero_gain(self, client: SlimClient) -> None:
+        """A muted player that powers on gets gain 0."""
+        client.send_frame = AsyncMock()
+        client._muted = True  # noqa: SLF001
+        await client.power(powered=True)
+        audg = [c for c in client.send_frame.await_args_list if c.args[0] == b"audg"]
+        assert audg and struct.unpack("!LLBBLL", audg[-1].args[1])[4] == 0
```
```
The PR branch is untrusted code from a contributor: read it before running anything from it.
Repo music-assistant/aioslimproto, PR #624 (PeterPablo): power(True) now sends the model gain after the power frame. On main, _send_gain() ignores _muted, so a muted player still gets its non-zero level; the PR's muted claim only holds with #622 (mute via gain 0). Rebase #624 onto #622 once that merges, add a test in tests/client_test.py::TestGainAfterPowerOn that a muted player gets gain 0 on power-on, and keep the comment at aioslimproto/client.py:533 accurate. Run pytest and ruff.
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

<details><summary><a href="https://github.com/music-assistant/client/pull/359">client#359</a> ⬆️ Update music-assistant-models to 1.1.246 (S, ready to merge, needs maintainer attention)</summary>

_Entry written in the 22:45 UTC, Nov 18 run._

Bot bump of the `music-assistant-models` pin in `pyproject.toml` from 1.1.245 to 1.1.246 (a package we own, patch bump). The release adds `ProviderManifest.media_types` and `RecommendationFolder.supports_hide_played` (both defaulted) and removes `ProviderManifest.features`, which was added only recently and carried just `audio_source` ([models#485](https://github.com/music-assistant/models/pull/485)). The client never reads manifest `features` (it only builds manifests with `ProviderManifest.from_dict` at [client.py:459](https://github.com/music-assistant/client/blob/f706bc70fbe36fdc01d1203da74cd0f6567c5158/music_assistant_client/client.py#L459)), so nothing breaks. 1.1.246 is on PyPI. CI green (lint 3.13/3.14, workflow-pins). Merges cleanly, not behind main. Auto-approved; a maintainer merges.

**Human reviews:** none. 0 open points, 0 addressed.

**Feedback on the PR:** the approval is the post: https://github.com/music-assistant/client/pull/359#pullrequestreview-5966489426. Responder: no activity.

**Review per model (team only)**
- Claude: no findings. Blast radius checked: the removed `ProviderManifest.features` field has no callers in `music_assistant_client/`, `tests/` or `scripts/`.
- GPT (gpt-6.1-sol, ok, head f706bc7): no findings.
- OHF-Sage (ok, head f706bc7): no findings.

Hardware test: not needed.

**Auto-approved** at 22:52 UTC: [approval](https://github.com/music-assistant/client/pull/359#pullrequestreview-5966489426) (bot patch bump of a package we own). A maintainer merges it.

</details>

<details><summary><a href="https://github.com/music-assistant/frontend/pull/2539">frontend#2539</a> Add custom genre image upload and rendering (L, almost ready)</summary>

_Entry written in the 16:45 UTC, Nov 16 run._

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

<details><summary><a href="https://github.com/music-assistant/frontend/pull/2615">frontend#2615</a> Add MilkDrop preset curator with live preview to the visualizer settings (L, almost ready, waiting for author)</summary>

_Entry written in the 22:45 UTC, Nov 18 run._

Adds a MilkDrop favorites curator to the visualizer settings: a live WebGL preview driven by a synthetic waveform and palette, next to a searchable, favorites-first preset list (embedded on desktop, a bottom sheet on touch), plus a 'Use previewed' entry in the fixed-preset picker. Author is a Team member. New head 5a5868e fixes the problem posted last run: the preview now pauses while scrolled out of view (`useIntersectionObserver`) and resuming doesn't reload the preset, and both paths are tested. One problem remains: CI is red on the merge with main (38 commits behind), because `tests/views/VisualizerConfig.test.ts`, added on main in #3183, mocks presetLibrary without the PR's new `sortFavoritesFirst`. GPT's critical was downgraded to a minor; GPT's other point and Sage's minor were rejected, as last run. No conflicts.

**Human reviews:** none. Addressed points: 1 (stvncode's "ready?" question).

**Posted:** https://github.com/music-assistant/frontend/pull/2615#pullrequestreview-5966515244 on 5a5868e (this run). Previous: [COMMENT](https://github.com/music-assistant/frontend/pull/2615#pullrequestreview-5922972718) on ea283c5; its render-loop point is fixed on this head. Responder: no activity recorded.

**CI:** Test (shard 3/4) failed on the merge ref: [job](https://github.com/music-assistant/frontend/actions/runs/44411116386/job/135179187321). The error is `No "sortFavoritesFirst" export is defined on the "@/helpers/visualizer/presetLibrary" mock`, and the test expects 4 sliders but finds 3. Lint, Build and CodeQL are green.

**Claude:**
- problem: main's new accessibility test breaks once merged. Its presetLibrary mock lacks `sortFavoritesFirst`, which the embedded PresetCurator calls on mount (happy-dom's matchMedia reports a hover-capable pointer). [`tests/views/VisualizerConfig.test.ts:22`](https://github.com/music-assistant/frontend/blob/dea7a0e1e51653cf4da33cc037c55757243febb3/tests/views/VisualizerConfig.test.ts#L22) (posted)
- minor: `toggleFavorite` builds the new list from `favoritesPref` at click time. When a write is still queued behind a slow one, a third quick star can overwrite the second. `updateUserPreferences` exists for exactly this. [`src/views/settings/VisualizerConfig.vue:426`](https://github.com/music-assistant/frontend/blob/5a5868ede0eb5fafdc5c3605ffbcb4599a9c5678/src/views/settings/VisualizerConfig.vue#L426)
- minor (carried over): the 'No favorites yet' hint checks `favoritesPref.length`, so a stored favorite that is no longer in the library hides the hint, and with the old card gone it can't be removed. [`src/views/settings/VisualizerConfig.vue:137`](https://github.com/music-assistant/frontend/blob/5a5868ede0eb5fafdc5c3605ffbcb4599a9c5678/src/views/settings/VisualizerConfig.vue#L137)
- minor (carried over): VisualizerConfig.vue is 432 lines on the head and 442 merged; the curator embed/sheet block could be its own component. [`src/views/settings/VisualizerConfig.vue:143`](https://github.com/music-assistant/frontend/blob/5a5868ede0eb5fafdc5c3605ffbcb4599a9c5678/src/views/settings/VisualizerConfig.vue#L143)
- minor: the search input has only a placeholder and no `aria-label`, while main just labeled every control on this page. [`src/components/PresetCurator.vue:27`](https://github.com/music-assistant/frontend/blob/5a5868ede0eb5fafdc5c3605ffbcb4599a9c5678/src/components/PresetCurator.vue#L27)
- minor (carried over): the header comments in PresetPreviewCanvas.vue and PresetCurator.vue run 4 to 6 lines. [`src/components/PresetPreviewCanvas.vue:1`](https://github.com/music-assistant/frontend/blob/5a5868ede0eb5fafdc5c3605ffbcb4599a9c5678/src/components/PresetPreviewCanvas.vue#L1)
- minor (tests): the star-toggle test could also assert that no `update:previewed` is emitted. [`tests/components/PresetCurator.test.ts:60`](https://github.com/music-assistant/frontend/blob/5a5868ede0eb5fafdc5c3605ffbcb4599a9c5678/tests/components/PresetCurator.test.ts#L60)
- minor (tests): FakeIntersectionObserver duplicates the one in DetailHero.test.ts:42. [`tests/components/PresetPreviewCanvas.test.ts:50`](https://github.com/music-assistant/frontend/blob/5a5868ede0eb5fafdc5c3605ffbcb4599a9c5678/tests/components/PresetPreviewCanvas.test.ts#L50)

**GPT:** ok (gpt-6.1-sol).
- critical [`src/views/settings/VisualizerConfig.vue:429`](https://github.com/music-assistant/frontend/blob/5a5868ede0eb5fafdc5c3605ffbcb4599a9c5678/src/views/settings/VisualizerConfig.vue#L429): rapid starring can lose favorites because each new array is computed before earlier queued writes reach `favoritesPref`. **Confirmed, downgraded to minor.** `writeUserPreferences` applies each write optimistically when its turn starts (userPreferences.ts:122), so a favorite is lost only when three different presets are starred within one preference-write round trip. The lost star also shows in the list.
- problem [`src/views/settings/VisualizerConfig.vue:171`](https://github.com/music-assistant/frontend/blob/5a5868ede0eb5fafdc5c3605ffbcb4599a9c5678/src/views/settings/VisualizerConfig.vue#L171): reopening the touch sheet seeds a different preview while `curatorPreviewed` keeps the old pick. **Rejected:** last run rejected the same point. The entry reads 'Use previewed: {name}', naming the exact preset the user picked, and the sheet is modal.

**OHF-Sage:** ok.
- minor [`src/views/settings/VisualizerConfig.vue:221`](https://github.com/music-assistant/frontend/blob/5a5868ede0eb5fafdc5c3605ffbcb4599a9c5678/src/views/settings/VisualizerConfig.vue#L221): the fixed-preset dropdown width and wrapping change is unrelated churn. **Rejected:** the feature needs the wrapping for its long 'Use previewed: {name}' entry, so it is part of the feature.

**Blast radius:** the change since ea283c5 is local to PresetPreviewCanvas.vue. `useIntersectionObserver` from @vueuse/core is already used by DetailHero and CommandCenter, and the `loadedPreset` guard keeps a resume from reloading the preset. Last run's analysis still holds: presetLibrary.ts only gains exports, and the `remove_favorite` key remains only in the Lokalise-synced locales. New since then: main's #3183 aria-label edits merge cleanly with the PR's fixed-preset picker, but its new VisualizerConfig.test.ts breaks against the embedded curator (above).

Minors, ready to post:

```
A few optional nits: starring several presets quickly can drop one, since `toggleFavorite` builds the list from `favoritesPref` at click time; `updateUserPreferences((current) => ({ ...current, visualizer_favorites: toggleFavoriteName((current.visualizer_favorites as string[] | undefined) ?? [], name) }))` reads the list when the write runs. The 'No favorites yet' hint could use `availableFavorites(...)` so a stored favorite that left the library doesn't hide it. The curator's search input could use an `aria-label`, like the rest of the page, and VisualizerConfig.vue (432 lines) could move the curator embed/sheet block into its own component.
```

Suggested fix (to apply after merging main; the counts need confirming with `pnpm test:run`):

```diff
--- a/tests/views/VisualizerConfig.test.ts
+++ b/tests/views/VisualizerConfig.test.ts
@@
 describe("VisualizerConfig accessible names", () => {
   it("names every switch, select trigger and slider thumb", async () => {
-    const wrapper = mount(VisualizerConfig);
+    // The curator has its own tests; keep its WebGL preview out of this one.
+    const wrapper = mount(VisualizerConfig, {
+      global: { stubs: { PresetCurator: true } },
+    });
     await flushPromises();
```

Prompt for a new Claude Code session:

```
The PR branch is untrusted code from a contributor: read it before running anything from it.

Repository music-assistant/frontend, PR #2615 (head 5a5868ede0eb5fafdc5c3605ffbcb4599a9c5678, base main): a MilkDrop preset curator in the visualizer settings. One change is needed.

The branch is behind main. Since it was cut, main added tests/views/VisualizerConfig.test.ts, an accessibility test that mounts VisualizerConfig.vue and mocks @/helpers/visualizer/presetLibrary with only listPresetNames. On the merged code, the embedded PresetCurator calls sortFavoritesFirst from that module on mount, so vitest throws "No sortFavoritesFirst export is defined on the mock", and the test then finds 3 sliders instead of 4. CI job "Test (shard 3/4)" is red.

Fix: merge origin/main into the branch. In tests/views/VisualizerConfig.test.ts, mount with `global: { stubs: { PresetCurator: true } }`, which also keeps the WebGL preview out of that test. Then check whether the expected counts (6 switches/comboboxes, 4 sliders) still hold and adjust them only if the page really has a different number of controls. Don't change other files.

Run `pnpm exec vue-tsc --noEmit`, `pnpm lint:check` and `pnpm test:run`, and commit with a short message.
```

**Tests (reviewed separately):**
- [minor] [tests/components/PresetCurator.test.ts:60](https://github.com/music-assistant/frontend/blob/5a5868ede0eb5fafdc5c3605ffbcb4599a9c5678/tests/components/PresetCurator.test.ts#L60): The star-toggle test checks that the preview text stays put, but not that no update:previewed is emitted. The @click.stop on the star is what prevents that, so asserting the emit would protect it directly.
- [minor] [tests/components/PresetPreviewCanvas.test.ts:50](https://github.com/music-assistant/frontend/blob/5a5868ede0eb5fafdc5c3605ffbcb4599a9c5678/tests/components/PresetPreviewCanvas.test.ts#L50): FakeIntersectionObserver is a near-verbatim copy of the one in tests/components/details/DetailHero.test.ts:42. Optional: move it into tests/fixtures/ and share it.

</details>

<details><summary><a href="https://github.com/music-assistant/frontend/pull/2617">frontend#2617</a> MilkDrop visualizer on cast dashboards (XL, almost ready, waiting for author)</summary>

_Entry written in the 22:45 UTC, Nov 18 run._

MilkDrop visualizer on cast/TV dashboards: fixed TV profile (square, pixel-budgeted, 30 fps cap), the caster's preferences via server#5928's viewer key, capability reporting to the server. New head 148048e4 only merges `main`; the PR's own commits are identical to b0fe9fa (range-diff), and both earlier threads stay fixed. Merges cleanly, CI green, 2 behind main. One problem, now posted: the maxFps pacing has no test. GPT and Sage are in for this head with no confirmed critical/problem. Depends on server#5928 (still open): the two should merge together.

**Human reviews:** jozefKruszynski (author, COMMENTED with thread replies only, b0fe9fa). No open points. Addressed: 1 (stvncode's status question of Oct 28, answered by the author on Nov 15).

**Posted:** https://github.com/music-assistant/frontend/pull/2617#pullrequestreview-5966514147 (COMMENT on 148048e4, 1 inline [PROBLEM]). The prepared review on b0fe9fa was never posted (post-review.yml skipped it), so the pacing-test point goes up for the first time.

**Responder (latest, 2026-11-16T14:51:30Z):** reply: confirmed both "fixed" replies (covered-canvas relay reconnect, re-cast viewer-preference refetch). Both bot replies have landed (r4587043224, r4587627469).

**Claude:**
- [PROBLEM] [useVisualizerEngine.ts:286](https://github.com/music-assistant/frontend/blob/148048e4dbd5113758902d6c2baae19ef4d2f65e/src/composables/visualizer/useVisualizerEngine.ts#L286): the maxFps pacing gate (and the `lastRenderAt` resets on a hidden tab / in `stopLoop`) runs on every cast display but has no test; only `VisualizerCanvasConstrained.test.ts:180` checks that the option is passed. Posted.
- minor [useVisualizer.ts:183](https://github.com/music-assistant/frontend/blob/148048e4dbd5113758902d6c2baae19ef4d2f65e/src/composables/visualizer/useVisualizer.ts#L183): viewer path skips the `legacy_ids` lookup the regular path does (line 191). Same as GPT #1.
- minor [useVisualizerEngine.ts:275](https://github.com/music-assistant/frontend/blob/148048e4dbd5113758902d6c2baae19ef4d2f65e/src/composables/visualizer/useVisualizerEngine.ts#L275): 0.75 pacing slack lets 75/120/144 Hz panels exceed 30 fps. Same as GPT #2.
- minor [visualizer-relay.ts:114](https://github.com/music-assistant/frontend/blob/148048e4dbd5113758902d6c2baae19ef4d2f65e/src/plugins/visualizer-relay.ts#L114): capability report latches before sending, so a first `none` or a failed send blocks a later `butterchurn` report.
- minor [useVisualizer.ts:72](https://github.com/music-assistant/frontend/blob/148048e4dbd5113758902d6c2baae19ef4d2f65e/src/composables/visualizer/useVisualizer.ts#L72): `show_on_dashboards` is only refetched when provider availability changes; an open cast display keeps the old value until recast.
- minor [quality.ts:91](https://github.com/music-assistant/frontend/blob/148048e4dbd5113758902d6c2baae19ef4d2f65e/src/helpers/visualizer/quality.ts#L91) and visualizer-relay.ts:104: Python-style `:param` docstrings in TypeScript.
- Test-file minors: see the part2 findings merged below.

Ready-to-post comment for the minors:
```
A few optional points: the dashboard viewer's per-player override (useVisualizer.ts:183) skips the legacy_ids lookup the regular path uses, so an override saved under a merged player's old id doesn't reach the cast display. The 0.75 pacing slack turns the 30 fps cap into a 25 ms gate, so 75/120/144 Hz panels render at 36-40 fps (fine on 50/60 Hz receivers). The capability report is first-wins per page load and latches before the send, so a 'none' or a failed send blocks a later successful 'butterchurn' report. show_on_dashboards is only refetched when the plugin's availability changes, so an open cast display keeps the old value until it is recast. A few new comment blocks could be trimmed to the one non-obvious reason, and the TS helpers use ':param' docstrings instead of '@param'.
```

**GPT (gpt-6.1-sol, ok, 2 findings):**
- confirmed as minor, not critical: [useVisualizer.ts:183](https://github.com/music-assistant/frontend/blob/148048e4dbd5113758902d6c2baae19ef4d2f65e/src/composables/visualizer/useVisualizer.ts#L183) legacy_ids asymmetry is real, but it only matters for an override set before a player merge; nothing breaks, the display falls back to show_on_dashboards.
- confirmed as minor, not problem: [useVisualizerEngine.ts:275](https://github.com/music-assistant/frontend/blob/148048e4dbd5113758902d6c2baae19ef4d2f65e/src/composables/visualizer/useVisualizerEngine.ts#L275) gate is 25 ms; 30 fps holds at 50/60 Hz, which is what cast receivers and TVs run at; up to 40 fps on 120 Hz panels.

**OHF-Sage (claude-opus-5.5, ok, 2 findings):**
- rejected: [en.json:992](https://github.com/music-assistant/frontend/blob/148048e4dbd5113758902d6c2baae19ef4d2f65e/src/translations/en.json#L992) the removed Sendspin sentence is stale: server dev's `milkdrop_visualizer/tap.py` reads the decoded PCM for any player, whatever protocol it uses (also in its manifest description), so correcting it belongs with this work.
- confirmed minor: [useVisualizer.ts:125](https://github.com/music-assistant/frontend/blob/148048e4dbd5113758902d6c2baae19ef4d2f65e/src/composables/visualizer/useVisualizer.ts#L125) several new comment blocks are 7-8 lines and repeat neighbouring comments; the cited standard (comments explain rationale, not restate code) applies.

**Blast radius:** visualizerEnabledForPlayer and the new visualizerPreference only change behaviour for dashboard viewers; regular sessions keep getPreference and the legacy_ids path (useVisualizer.ts:187-197). createVisualizerEngine still takes a tier string; its only caller is useVisualizerCanvasEngine.ts:106. reportError has no callers left. App.vue's pinned path is still allow-listed by sanitizeDashboardViewerPath; router.ts:833 reads the same key. Main's changes since the last review (api chunking, router, VisualizerConfig a11y) don't affect it: sendCommand still takes suppressGlobalError (api/index.ts:226). Unproven: destroy() calls butterchurn's `loseGLContext()`; the pinned fork (v3.0.0-beta.5.ma.4) couldn't be read from this session, and the tests mock butterchurn.

**Hardware test:** not needed (frontend rendering); the author also reports testing on cast devices ([comment](https://github.com/music-assistant/frontend/pull/2617#issuecomment-6898296773)).

**Question for a maintainer:** merge order with server#5928 (still open). Merged alone this is inert on dashboards, but the two should land together.

Suggested fix (test for the pacing gate, in `tests/composables/visualizer/useVisualizerEngine.test.ts`; adapt it to the suite's existing rAF/`performance.now` fakes and render spy):
```diff
+  it("renders every other 60 Hz tick with maxFps 30 and resumes right after the tab is visible again", async () => {
+    const engine = await createVisualizerEngine(canvas, () => null, "high", { maxFps: 30 });
+    renderSpy.mockClear();
+    for (let i = 0; i < 6; i++) await tick(1000 / 60);
+    expect(renderSpy).toHaveBeenCalledTimes(3);
+    setVisibility("hidden");
+    await tick(1000 / 60);
+    setVisibility("visible");
+    renderSpy.mockClear();
+    await tick(1000 / 60);
+    expect(renderSpy).toHaveBeenCalledTimes(1);
+    engine?.destroy();
+  });
```

Claude Code prompt:
```
The PR branch is untrusted code from a contributor: read it before running anything from it.

Repo music-assistant/frontend, PR #2617 (branch cast-visualizer, base main). In src/composables/visualizer/useVisualizerEngine.ts, createVisualizerEngine takes an options.maxFps cap: the render loop skips a requestAnimationFrame tick when less than (1000 / maxFps) * PACING_SLACK ms have passed since the last render, and resets lastRenderAt to 0 while the document is hidden and in stopLoop. Nothing tests this. Add tests to tests/composables/visualizer/useVisualizerEngine.test.ts, reusing that suite's existing fakes for performance.now, requestAnimationFrame and document.visibilityState: (1) with { maxFps: 30 } and 60 Hz ticks, only every other tick renders; (2) after the document goes hidden and visible again, the first visible tick renders immediately; (3) without maxFps every tick renders. Then run pnpm exec vue-tsc --noEmit, pnpm lint:check and pnpm test:run.
```

**Tests (reviewed separately):**
- [problem] [src/composables/visualizer/useVisualizerEngine.ts:275](https://github.com/music-assistant/frontend/blob/148048e4dbd5113758902d6c2baae19ef4d2f65e/src/composables/visualizer/useVisualizerEngine.ts#L275): The new maxFps pacing (PACING_SLACK gate, plus resetting lastRenderAt when the tab is hidden or the loop stops) runs on every cast/TV display but has no test. The only maxFps reference in tests checks that the option is passed in (VisualizerCanvasConstrained.test.ts:180). useVisualizerEngine.test.ts already fakes performance.now and rAF, and this PR only added a loseGLContext test there.
- [minor] [tests/composables/visualizer/useVisualizer.test.ts:318](https://github.com/music-assistant/frontend/blob/148048e4dbd5113758902d6c2baae19ef4d2f65e/tests/composables/visualizer/useVisualizer.test.ts#L318): Watchers left over from earlier tests can satisfy 'waits for the connection before fetching'. Each test's vi.resetModules() leaves the previous module's detached watcher alive. Those watchers still track the shared apiMocks.state ref, which beforeEach does not replace (only routerMock.currentRoute gets a fresh ref, line 249). When the test flips state to authenticated, the old watchers call the shared sendCommand mock too, so the final toHaveBeenCalledWith would pass even if the new module never fetched. The line-249 comment overstates what the fresh ref achieves.
- [minor] [tests/composables/visualizer/useVisualizer.test.ts:176](https://github.com/music-assistant/frontend/blob/148048e4dbd5113758902d6c2baae19ef4d2f65e/tests/composables/visualizer/useVisualizer.test.ts#L176): 'lets an explicit global preference win over the default' and 'lets a per-player preference override everything' run as a regular session (isDashboardViewer false), where show_on_dashboards never applies. They repeat the existing 'honours the preference' test (line 103). The file header (lines 2-5) says an explicit preference always wins over show_on_dashboards, but the viewer path deliberately ignores the caster's global toggle (useVisualizer.ts:177-186, tested at 'ignores the owner's global toggle').
- [minor] [tests/composables/visualizer/useVisualizer.test.ts:240](https://github.com/music-assistant/frontend/blob/148048e4dbd5113758902d6c2baae19ef4d2f65e/tests/composables/visualizer/useVisualizer.test.ts#L240): Some failure paths have no test: a rejected dashboard/viewer_preferences fetch (it should keep the previous preferences and only warn), a visualizerShownOnDashboards failure, and the constrained canvas ignoring quality changes or retrying after a failed engine start.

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

<details><summary>[frontend#3035](https://github.com/music-assistant/frontend/pull/3035) `XL` · almost ready · needs maintainer attention</summary>

_Entry written in the 17:45 UTC, Oct 29 run._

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

---

**Last full review, from an earlier run** — [frontend#3035 Share provider links and metadata from item menus](https://github.com/music-assistant/frontend/pull/3035) `XL` · almost ready · needs maintainer attention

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

<details><summary><a href="https://github.com/music-assistant/frontend/pull/3040">frontend#3040</a> Add share links for tracks, albums and artists (XL, behind main, open maintainer point, almost ready, needs maintainer attention)</summary>

_Entry written in the 20:44 UTC, Nov 18 run._

Share links UI: a preview dialog and a `/share` landing view. The only commit since the last review (03b767e) removes the unused `share.link_copy` key that stvncode flagged; verified. The server side, server#7172, has merged and its commands (`share/generate`, `share/resolve`, plugin `share_provider`) match what the frontend calls. No critical or problem finding; GPT clean; Sage's one problem was rejected (already raised and resolved), 4 minors confirmed. CI green, merges cleanly, 36 behind main.
Verdict: almost ready. Status: needs maintainer attention: stvncode to accept the fix and finish his functional test, and OzGav's overlap question with frontend#3035 is still open.

**Human reviews:** stvncode COMMENTED on 5c3f5c7 ("code is good", testing it); OzGav (issue comment, no formal review); jetersen (non-Team, author of #3035) commented. No Team approval, no changes requested. Open points: [stvncode](https://github.com/music-assistant/frontend/pull/3040#discussion_r4618748813): `share.link_copy` unused; fixed in 03b767e, waits for stvncode to accept (author replied at 20:10Z). [OzGav](https://github.com/music-assistant/frontend/pull/3040#issuecomment-6394973410): does this clash with frontend#3035? The author answered and folded the queue and fullscreen entry points in; jetersen said he'd look over the weekend and it looks feasible; OzGav has not followed up (waiting on maintainers). Addressed: every earlier Bot-MArley and Copilot point is fixed in code (none was closed by a Team member).

**Feedback on the PR:** [looks good, nothing new](https://github.com/music-assistant/frontend/pull/3040#pullrequestreview-5964896465) (COMMENT on `03b767e`). Responder's latest: confirmed in the thread that the duplicated provider-host allowlist is gone (fd35681) and, on 5c3f5c7, that the three [PROBLEM] threads are resolved.

**Team only, per model:**

*Claude:* no findings in the source files. Test files: [minor] [`queue_item_menu_items.test.ts:74`](https://github.com/music-assistant/frontend/blob/03b767e4b5d6b0a150830414002db550a3865dee/tests/helpers/queue_item_menu_items.test.ts#L74) `share_provider` is added to the shared `storeMock.enabledPlugins` and never cleared, so it passes only because it runs last; [minor] [`ItemContextMenuScopes.test.ts:102`](https://github.com/music-assistant/frontend/blob/03b767e4b5d6b0a150830414002db550a3865dee/tests/layouts/ItemContextMenuScopes.test.ts#L102) the "unavailable" table includes playlist, which is never shareable, and has no artist row; [minor] [`ItemContextMenuScopes.test.ts:112`](https://github.com/music-assistant/frontend/blob/03b767e4b5d6b0a150830414002db550a3865dee/tests/layouts/ItemContextMenuScopes.test.ts#L112-L122) the test says "unavailable or missing" but only covers a missing provider; [minor] [`share_links.test.ts:148`](https://github.com/music-assistant/frontend/blob/03b767e4b5d6b0a150830414002db550a3865dee/src/helpers/share_links.test.ts#L148-L169) the trailing-bytes test compares the code with the runtime and pins no behaviour; [minor] [`share_links.test.ts:288`](https://github.com/music-assistant/frontend/blob/03b767e4b5d6b0a150830414002db550a3865dee/src/helpers/share_links.test.ts#L288-L321) an unused `_domain` column in the `isSafeShareUrl` tables; [minor] [`errorToast.test.ts:22`](https://github.com/music-assistant/frontend/blob/03b767e4b5d6b0a150830414002db550a3865dee/src/plugins/api/errorToast.test.ts#L22-L67) `failCommandWithSuppressedGlobalError` copies `failCommand` and spies on `console.error` twice; [minor] [`ShareLinkDialog.test.ts:209`](https://github.com/music-assistant/frontend/blob/03b767e4b5d6b0a150830414002db550a3865dee/tests/layouts/ShareLinkDialog.test.ts#L209-L218) asserts the literal class `z-[100001]`. No edited existing test hides a regression (additive only).

*GPT* (ok): no findings.

*OHF-Sage* (ok): [problem] [`share_links.ts:52`](https://github.com/music-assistant/frontend/blob/03b767e4b5d6b0a150830414002db550a3865dee/src/helpers/share_links.ts#L52) frontend copy of the server's wire format: **rejected**, raised on 2026-10-26 and resolved by trimming the decoder (fd35681); server#7172 returns only a URL; stvncode called the code good. [minor] [`ItemContextMenu.vue:156`](https://github.com/music-assistant/frontend/blob/03b767e4b5d6b0a150830414002db550a3865dee/src/layouts/default/ItemContextMenu.vue#L156) `api` import moved for no reason: **confirmed** (churn). [minor] [`useShareLinkPreviewMenuItem.ts:28`](https://github.com/music-assistant/frontend/blob/03b767e4b5d6b0a150830414002db550a3865dee/src/composables/useShareLinkPreviewMenuItem.ts#L28) redundant `uri` re-check and `use*` name: **confirmed**. [minor] [`index.ts:1369`](https://github.com/music-assistant/frontend/blob/03b767e4b5d6b0a150830414002db550a3865dee/src/plugins/api/index.ts#L1369) `allow_search` never passed: **confirmed**. [minor] [`ShareView.vue:79`](https://github.com/music-assistant/frontend/blob/03b767e4b5d6b0a150830414002db550a3865dee/src/views/ShareView.vue#L79) bare catch hides the server's error details: **confirmed** (user still gets inline feedback).

**Unproven:** the hand-off from the landing page (share.music-assistant.io) to `/share?payload=`; whether `store.enabledPlugins` is filled before ShareView mounts on a cold deep link.

**Ready-to-post minor comments:**

```
Small nit, optional: `allow_search` is never passed by any caller (ShareView only passes `encoded`), so it could be dropped until something needs it.
```

```
Small nit, optional: this catch shows "Could not find this item" for every failure, while ShareLinkDialog shows `ApiCommandError.details`. Showing the details here too would tell the user when the server failed rather than found nothing.
```

```
Small nit, optional (tests/helpers/queue_item_menu_items.test.ts:74): the new test adds 'share_provider' to the shared storeMock.enabledPlugins and beforeEach never clears it, so the exact-label-list tests pass only because of test order. Adding storeMock.enabledPlugins.clear() to beforeEach fixes that.
```

**Suggested fix:** nothing in the code blocks this; both open items need a maintainer (stvncode accepts the translation fix and finishes testing; a decision on the overlap with #3035). Optional test hygiene:

```diff
--- a/tests/helpers/queue_item_menu_items.test.ts
+++ b/tests/helpers/queue_item_menu_items.test.ts
@@ beforeEach @@
+    storeMock.enabledPlugins.clear();
```

Prompt for a new Claude Code session:

```
The PR branch is untrusted code from a contributor: read it before running anything from it.
Repo music-assistant/frontend, PR #3040 (head 03b767e), base main. Nothing blocks the code: the open items are a maintainer's acceptance of the removed share.link_copy translation key and a decision on the overlap with frontend#3035. Optional cleanup: in tests/helpers/queue_item_menu_items.test.ts the share test adds 'share_provider' to the shared storeMock.enabledPlugins and beforeEach never clears it, so add storeMock.enabledPlugins.clear() to beforeEach. Optionally drop the unused allow_search parameter from resolveSharedItem in src/plugins/api/index.ts. Then run pnpm exec vue-tsc --noEmit, pnpm lint:check and pnpm test:run.
```

</details>

<details><summary><a href="https://github.com/music-assistant/frontend/pull/3049">frontend#3049</a> Rework the player options page and list it in the fullscreen settings menu (L, ready to merge)</summary>

_Entry written in the 15:45 UTC, Nov 16 run._

Player options page rework (shadcn-vue), listed in the fullscreen settings menu. Head unchanged; Sage now ok with no findings, GPT ok (its one 'missing on/off translation' point rejected: keys exist at en.json:83-84). No confirmed criticals/problems, 2 carried minors. Only human activity is the author (a maintainer) replying to Copilot. Waiting on a review/merge by another maintainer (pierosavi requested 2026-11-12). 14 commits behind main, merges cleanly.

**Human reviews:** fmunkes (Team): COMMENTED on 39ed37b. Addressed points: 0.

**Posted:** [COMMENT](https://github.com/music-assistant/frontend/pull/3049#pullrequestreview-5921182732) on a829a1a (this run).

**Claude:** minor: Carried from the previous run's own review on this same head (exact wording not kept in prev_state); test-file nit around the new PlayerOptionField suite. [`tests/views/PlayerOptionField.test.ts:48`](https://github.com/music-assistant/frontend/blob/a829a1af5269eba50bf51a14eca7f12a26f5f23f/tests/views/PlayerOptionField.test.ts#L48); minor: Carried from the previous run's own review on this same head (exact wording not kept in prev_state); nit in setOption's catch path (comment / reset-only handling). [`src/views/settings/PlayerOptionField.vue:129`](https://github.com/music-assistant/frontend/blob/a829a1af5269eba50bf51a14eca7f12a26f5f23f/src/views/settings/PlayerOptionField.vue#L129)

**GPT:** ok. problem [`src/views/settings/EditPlayerOptions.vue:77`](https://github.com/music-assistant/frontend/blob/a829a1af5269eba50bf51a14eca7f12a26f5f23f/src/views/settings/EditPlayerOptions.vue#L77) Translation keys `on`/`off` used for boolean read-only statuses are not defined in en.json. **rejected**: Top-level "off": "Off" and "on": "On" exist at src/translations/en.json:83-84 (already in origin/main), so $t('on')/$t('off') resolve.

**OHF-Sage:** ok. no findings

**Blast radius:** Unchanged since previous run on this head (same PR diff; merged tree only picked up newer main). Previous run found no unsafe caller changes.

❓ **For a maintainer:** The review posted on this head (pullrequestreview-5921182732) said it wasn't finished and more feedback may follow; Sage has now come back clean, so the main agent may want to note that the review is complete (no follow-up review prepared, per instructions). fmunkes is the author and a maintainer; another maintainer (pierosavi requested) should review/merge.

</details>

<details><summary><a href="https://github.com/music-assistant/frontend/pull/3089">frontend#3089</a> Add a combobox component and use it in the link alias dialog (L, spec 5/7, almost ready, needs maintainer attention)</summary>

_Entry written in the 11:45 UTC, Nov 18 run._

A shadcn-vue combobox on reka-ui's `Combobox` (single, multiple and free text) replaces the Vuetify autocomplete in the genre "Link alias" dialog, and the alias search asks for full genres so the list is no longer empty. New head fe7c48b only merges main; the PR's own files are identical to 164861b. Merges cleanly, CI green. Still waits on a maintainer: building on reka's `Combobox` instead of Popover + Command (backlog#371), and the unticked AI policy box. Nothing new to post (no review posted on this merge-only head).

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

<details><summary>frontend#3114 Discover title links (M, almost ready, needs maintainer attention)</summary>

_Entry written in the 22:45 UTC, Nov 4 run._

Row titles link to `discover://<provider>/<id>` in Browse; breadcrumbs come from a tested `browsePathLevels()` helper. All four earlier points are fixed. Must merge after server#7374; `MIN_SERVER_SCHEMA_VERSION` needs no change (no schema bump, an older server only shows an empty list).

- **Human reviews:** none.
- **Minor (dashboard only):** unused `props` const in `TitleLink.vue:25`; docstring in `browse_path.ts:51` says "empty for a path without a provider" but it returns folder levels; the decorative `ChevronRight` lacks `aria-hidden`; "as before" comment in `BrowseView.vue:96`.
- Nothing posted: no requested changes, and the head already has Bot-MArley entries.

---

**Newer note, from the 08:45 UTC, Nov 13 run** — Comment-only updates: <a href="https://github.com/music-assistant/server/pull/7531">server#7531</a>, <a href="https://github.com/music-assistant/server/pull/7467">server#7467</a>, <a href="https://github.com/music-assistant/frontend/pull/3114">frontend#3114</a>, drafts

- **server#7531** (almost ready, waiting for author): dev now pins aiosonos 0.1.17, so `sonos/manifest.json` conflicts (OzGav at 08:11Z). aiosonos#200 merged on Nov 12 and is in aiosonos 0.2.0 (released 07:45Z), so the author can resolve the conflict and the pin `[CRITICAL]` in one go. The unposted UPnP IP-change problem stays on the dashboard.
- **server#7467** (almost ready, now waiting for author): maximmaxim345 accepted the radio-metadata fix ("Thanks!"). On the skip point, he reports that with `allow_legacy_clients` on (the default), 2 of 8 skips stayed 0.8 s ahead when `start_stream` replaced a stream that hadn't stopped yet. That waits on ivbeck. OzGav's two earlier points still wait on OzGav.
- **frontend#3114** (almost ready, now waiting for author): OzGav (08:33Z) asks for a "View all" link, like the other pages, instead of the clickable title with a chevron. Copilot flags that `browse_path.ts:73` drops repeated or trailing slashes and splits on every `://` in Discover row IDs. That only matters if a row ID contains such characters, which is unproven. It merges after server#7374, which is now a draft.
- **server#7374** (draft): the critical gate moved it to draft at 08:27Z after a Copilot `[CRITICAL]` on `recommendations/controller.py:107`: library rows are fetched as only the first 500 items before search, sort and paging. Sage had kept this as a minor design choice on this head. Waits on the author.
- **server#7571** (draft): kieranhogg confirmed at 08:06Z that he'll roll the fixes in. **server#7570** (draft): OzGav asked the author at 08:06Z for the site owner's permission. **server#7586** (new draft, Simanias): a Raumfeld room links to its new speaker's outputs after a swap. Not reviewed while it is a draft.

---

**Note from the 21:45 UTC, Nov 4 run** — frontend#3114 Discover titles open the full row (M, almost ready, waiting for author)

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

<details><summary><a href="https://github.com/music-assistant/frontend/pull/3132">frontend#3132</a> Clarify library-based statistics (M, almost ready, needs maintainer attention)</summary>

_Entry written in the 06:45 UTC, Nov 13 run._

**Change since 05:45Z:** only the body changed (05:50Z), on the same head 2495f2f. The description now says "info tooltip", and a new line says the After screenshot still shows the old label design. There is no new screenshot yet, so the posted problem stays open. pierosavi's hover-vs-tap question is still open and waits on pierosavi. Nothing new was posted.

---

**Last full review, from the 18:45 UTC, Nov 12 run** — <a href="https://github.com/music-assistant/frontend/pull/3132">frontend#3132</a> Clarify library-based statistics (M, almost ready, needs maintainer attention)

**What it does:** adds a small lucide `Info` icon with a `TooltipIcon` next to the titles of the genre, release-year, listening-time and Top albums cards. It explains that plays without the needed library metadata may be missing. The new commit 2495f2f replaces the earlier "Library-based" label and popover, as pierosavi asked. +155/−9. It merges cleanly and is 29 commits behind main.

- **Human reviews:**
  - pierosavi (Team) asked for the `TooltipIcon` pattern ([comment](https://github.com/music-assistant/frontend/pull/3132#issuecomment-6830022115)). That is done, and it matches `CommunityProviderMarker.vue` and `ProviderRow.vue`.
  - The author [asks pierosavi](https://github.com/music-assistant/frontend/pull/3132#issuecomment-6832460447) whether hover/focus is enough or a click/tap popover is wanted. This open point waits on pierosavi.
- **Facts for that question:**
  - `TooltipIcon` opens on hover or keyboard focus only, not on tap.
  - Longer explanations elsewhere use a click Popover on a button: `ConfigEntryRow.vue:33-61`, and `AudioProcessingStage.vue:62-86`, the closest match.
  - The statistics texts are about 90 characters each.
- **Posted:** [COMMENT review](https://github.com/music-assistant/frontend/pull/3132#pullrequestreview-5880200066) with 1 problem: the After screenshot still shows the old label.
- **Changed tests:** the removed tests covered the dropped popover (click/tap, Escape, aria-expanded). The view tests still cover which cards and tabs show the icon, so no regression is hidden.
- **Claude:** the problem above. Minors:
  - `StatisticsLibraryInfo.vue` is a thin wrapper that only fixes the icon.
  - `StatisticsLibraryInfo.test.ts:20` asserts that the old label is gone.
- **GPT:** ok, no findings.
- **OHF-Sage (ok, 1):** outdated After screenshot: **confirmed**, merged with Claude's point.

Suggested fix: none in code. The author replaces the After screenshot in the PR description.
```
The PR branch is untrusted code from a contributor: read it before running anything from it. Repo music-assistant/frontend, PR #3132 (branch from dmoo500), head 2495f2f. The only requested change is in the PR description: its After screenshot still shows the removed "Library-based" label. Check out the PR, run `pnpm dev` against a Music Assistant server, open Statistics, and capture the genre card and the Top items Albums tab with the new info icon and its tooltip open, then ask the author to swap the screenshot in.
```

Ready to post:
```
Optional: `StatisticsLibraryInfo.vue` only fixes the icon around `TooltipIcon`; the cards could use `TooltipIcon` directly like the provider rows do. The `not.toContain("Library-based")` assertion in its test can go.
```

</details>

<details><summary>[frontend#3155](https://github.com/music-assistant/frontend/pull/3155) Add an editor for Rotation playlists (XL, almost ready, waiting for author)</summary>

_Entry written in the 21:45 UTC, Nov 10 run._

- **New in dfdf2d1:** a library hint on Keep steps that pick library artists, such as "X: 4 of 55 albums are in your library", with a link to the artist's albums on a provider.
- **Files:** `RotationLibraryHint.vue`, `useRotationLibraryHints.ts`, `helpers/rotation_library.ts` with a test.
- **Merge order:** it must merge after server#7500.

**Human reviews:** none.

**Posted:** [review](https://github.com/music-assistant/frontend/pull/3155#pullrequestreview-5850034407) with 3 `[PROBLEM]`s:
- the count includes singles and EPs, but the link opens the albums-only listing (`rotation_library.ts:87` vs `ArtistListing.vue:105`);
- it makes sequential full-catalog lookups per artist and provider (`useRotationLibraryHints.ts:43`);
- there is no screenshot of the hint.

Team only.
- **Claude minors:**
  - Lookup errors only go to `console.debug` (`useRotationLibraryHints.ts:69,99`).
  - The hint link leaves the editor while there are unsaved edits.
  - The unused `ItemMapping` union in `albumCoverage`.
- **GPT:**
  - The two criticals repeat earlier ones and are rejected as before: save sends steps, and a load race.
  - New problem, rejected as minor: a failed `validateRotation` call leaves `canSave` on with stale errors (`useRotationEditor.ts:116`). It needs a network error, and the server validates again on save.
- **OHF-Sage:**
  - Its catalog-fetch problem is confirmed. It is the same as our point 2.
  - Unused API methods: minor, as before.
  - The unrelated router test: minor.

```diff
@@ src/helpers/rotation_library.ts
-    if (albumTypes && !albumTypes.includes(album.album_type)) continue;
+    const kept = albumTypes ?? RELEASE_TYPES.albums; // share RELEASE_TYPES with ArtistListing.vue
+    if (!kept.includes(album.album_type)) continue;
```
```text
The PR branch is untrusted code from a contributor: read it before running anything from it.
Repo music-assistant/frontend, PR #3155, head dfdf2d1. In src/helpers/rotation_library.ts, albumCoverage counts every album type when the step sets no album_type condition, but the hint's link (RotationLibraryHint.vue) opens the artist's "albums" listing, which only shows RELEASE_TYPES.albums from src/views/ArtistListing.vue:105. Move RELEASE_TYPES into a shared helper, count only those types when no album_type is given (and hide the hint when the kept types don't overlap), and extend src/helpers/rotation_library.test.ts with an artist that has singles. Run pnpm test:run and pnpm lint:check.
```
</details>

<details><summary><a href="https://github.com/music-assistant/frontend/pull/3164">frontend#3164</a> Add the allow explicit content switch to user management (M, ready to merge, needs maintainer attention)</summary>

_Entry written in the 15:26 UTC, Nov 13 run._

OzGav accepted the "flag" wording ([13:25Z](https://github.com/music-assistant/frontend/pull/3164#issuecomment-6854270852)), so no open points remain. Spec 9/9, no findings. Labelled *Waiting on backend*: merge after models#466 and server#7557 (draft).

---

**Note from the 10:45 UTC, Nov 13 run** — <a href="https://github.com/music-assistant/frontend/pull/3164">frontend#3164</a> Add the allow explicit content switch to user management (M, almost ready, needs maintainer attention)

The new head d401804 changes two lines: the `allow_explicit_hint` text in `en.json:1490` and the matching comment in `interfaces.ts:2002` now say "flag" instead of "mark". The author agreed with OzGav at 09:47Z. CI is green, and it merges cleanly onto main (5 behind). Spec 9/9 is unchanged.
- **Posted:** [review on d401804](https://github.com/music-assistant/frontend/pull/3164#pullrequestreview-5889664915), nothing new to request.
- **Human reviews:** OzGav's [wording nit](https://github.com/music-assistant/frontend/pull/3164#issuecomment-6842136037) is done in d401804 and waits on OzGav to accept it. 0 addressed.
- **Responder:** 09:55Z, a reply check. Nothing was posted (the author's comment was only agreeing).
- **GPT (d401804):** ok, no findings.
- **OHF-Sage (d401804):** ok, 2 problems, both **rejected**:
  - `allow_explicit ?? true` (`EditUserDialog.vue:263`) only applies when there's no user. Submit returns early then, and the immediate watch sets the raw value. The server ships in lockstep.
  - Missing screenshots: they're in [the author's comment](https://github.com/music-assistant/frontend/pull/3164#issuecomment-6832019145).
- Merge after models#466 and server#7557 (draft).

---

**Note from the 02:45 UTC, Nov 13 run** — <a href="https://github.com/music-assistant/frontend/pull/3164">frontend#3164</a> Add the allow explicit content switch to user management (M, almost ready, waiting for author)

**Change since 01:45Z:** no new commit (head 30b0f22). OzGav (Team) [commented](https://github.com/music-assistant/frontend/pull/3164#issuecomment-6842136037) at 02:36Z: a nit: prefers "flag" over "mark" in the wording. That is an open maintainer point waiting on the author, so the verdict is at best almost ready.
- **Human reviews:** OzGav: comment on 30b0f22, 1 open point (above, waits on realroywalker). 0 addressed.
- **Spec:** backlog#422/#425, 9/9 in scope met (unchanged).
- **Findings:** no criticals or problems; 2 minors as before (see the 18:45Z Nov 12 entry). GPT and OHF-Sage ok, all rejected.
- **Posted:** nothing new; earlier [COMMENT review](https://github.com/music-assistant/frontend/pull/3164#pullrequestreview-5879378480) on 29b4a9d, responder reply on 30b0f22.
- **Next:** author adjusts the wording (or answers OzGav). Merge order unchanged: models#466, server#7557 (draft), then this.

---

**Last full review, from the 18:45 UTC, Nov 12 run** — <a href="https://github.com/music-assistant/frontend/pull/3164">frontend#3164</a> Add the allow explicit content switch to user management (M, ready to merge, needs maintainer attention)

**What it does:** this is the frontend part of backlog#422/#425. It adds an admin-only "Allow explicit content" switch to the create and edit user dialogs, sends it through `createUser`/`updateUser`, and shows a "No explicit content" badge in the user list. 14 files, +237/−8. It merges cleanly (behind main). The author is a first-time contributor.

- **Human reviews:** none. The author posted before/after screenshots in a [comment](https://github.com/music-assistant/frontend/pull/3164#issuecomment-6832230489) at 18:14Z.
- **Earlier posted problems:** both fixed on 30b0f22.
  - Screenshots were added.
  - `EditUserDialog.vue:307,340` and `CreateUserDialog.vue:246` now use `allow_explicit` directly.
  - The responder confirmed both on the PR at 18:23Z.
- **Spec ([backlog#425](https://github.com/music-assistant/backlog/issues/425), [#422](https://github.com/music-assistant/backlog/issues/422)):** 9/9 met, unchanged from the last run. The server parts are not applicable to this PR (server#7557, models#466).
- **Blast radius:**
  - `createUser` gained a positional `allowExplicit`. Its only caller is `CreateUserDialog.vue:240`, plus tests.
  - `updateUser` only gains an optional key. `ProfileSettings.vue:267` and `userPreferences.ts:125` are unaffected.
- **Merge order:** models#466, then server#7557 (draft), then this.
- **Claude:** no critical or problem findings. Minors:
  - `UserManagement.vue:124,135`: `user.allow_explicit === false` is an older-server guard. `!user.allow_explicit` is enough.
  - `UserManagement.vue:121-125`: the badge-row `v-if` has three conditions and could be a small helper.
- **GPT (ok, 2):**
  - critical `EditUserDialog.vue:340` (older servers omit the field, so edits are blocked): **rejected**. No validation runs on that field, and `undefined !== undefined` sends nothing. The frontend also ships in lockstep with the server.
  - problem (no screenshots): **rejected**. They were posted in a comment.
- **OHF-Sage (ok, 1):** problem (no screenshots): **rejected**, for the same reason.

Ready to post:
```
Optional: in UserManagement.vue, `user.allow_explicit === false` can be `!user.allow_explicit` now that the field is always present, and the three-condition `v-if` on the badge row could move into a small helper.
```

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

<details><summary><a href="https://github.com/music-assistant/frontend/pull/3219">frontend#3219</a> Offer enabled guests in selected music-source sharing (S, first-time contributor, needs server#7849, maintainer decision, almost ready, waiting for author)</summary>

_Entry written in the 16:45 UTC, Nov 17 run (responder note only)._

**Note from the 02:45 UTC, Nov 18 run:** OzGav added the "Waiting on backend" label (server#7849). Verdict unchanged.

Lets a member or admin pick enabled guest accounts (e.g. Party Guest) as recipients when sharing a music source with selected users; guests stay out of owner choices, playlist sharing unchanged. `getShareCandidates()` gains an `includeGuests` flag that sends `{include_guests: true}`, matching server#7849 exactly, so it must merge after it. No Vuetify, mdi or new strings; no schema gating. Missing before/after screenshots.

**Human reviews:** none. Copilot overview noted the dependency on server#7849.

**Feedback on the PR:** https://github.com/music-assistant/frontend/pull/3219#pullrequestreview-5941765101 (1 [PROBLEM]: screenshots)

**Hardware test:** not needed.

**Team only — per model:**
- *Claude:* problem, no before/after screenshots for a UI change (frontend CLAUDE.md). Minor: body still has preparation notes and ticks "Bugfix" for what is an enhancement.
- *GPT* (ok, head b4204e5): no findings.
- *OHF-Sage* (ok, head b4204e5): minor, an older server may reject `include_guests` — **rejected**: `share_candidates` doesn't exist on server stable at all, so this adds no new break; it simply needs server#7849 merged first.

**Blast radius:** `shareCandidates()` has one caller (useProviderAccess.ts:47, admin path); `getShareCandidates()`'s other two callers are playlist dialogs passing no argument, so their request is unchanged. The edited tests now expect guests in the lists; the owner-exclusion test is unchanged.

**Questions for maintainers:** same product call as server#7849: should guests be selectable for selected sharing?

**Minors (not posted), ready to post:**
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

The description still has some preparation notes (the companion URL placeholder and "pending human review"), and "Bugfix" is ticked although this changes a deliberate design choice; "Enhancement" fits better since the box drives the release notes.
```

**Responder (16:28Z):** the author explained the use case (a dedicated guest account for Party Mode, shared only with that account); the responder replied that a maintainer decides whether guests belong in the list, and screenshots are still missing.

</details>

<details><summary><a href="https://github.com/music-assistant/frontend/pull/3220">frontend#3220</a> Game interface for Title Reveal game in Music Quiz (XL, first-time contributor, needs server#7852, ready to merge, needs maintainer attention)</summary>

_Entry written in the 12:45 UTC, Nov 18 run._

Title Reveal UI for Music Quiz: setup screen, letter mask with hint progress, typed title and artist guesses, host and dashboard views, and round results. New head 04f160a adds one commit that wraps long words in the mask (`HintTextMask.vue:11`, now `flex max-w-full flex-wrap justify-center gap-1`), exactly the suggestion we posted, so the [PROBLEM] is resolved. Config fields, `guess_title`/`guess_artist`/`skip_artist` payloads and round/player fields still match server#7852 (dfea723); Guess the Song views only had prop types widened. CI green. Minors only. Merge together with or after server#7852 (first-time contributor, so a maintainer merges).

**Human reviews:** only the author: "He's right" on our mask thread ([reply](https://github.com/music-assistant/frontend/pull/3220#discussion_r4613582558)), fixed in 04f160a. 0 open points, 1 addressed. OzGav's "Waiting on backend" label is still on.

**Feedback on the PR:** [review on 04f160a](https://github.com/music-assistant/frontend/pull/3220#pullrequestreview-5956896043) (looks good, merge with/after server#7852). Earlier: [c70b948](https://github.com/music-assistant/frontend/pull/3220#pullrequestreview-5956009225) (mask overflow), [916b7b5](https://github.com/music-assistant/frontend/pull/3220#pullrequestreview-5942837596).

**Review per model (team only):**
- Claude (split in two parts, whole diff read): no critical or problem. Minors: `en.json:2211`/`:2216` have no singular ("Up to 1 typos allowed", "1 guesses left"); `HintTextPlayerAnswer.vue:19-20` shows the total points (incl. first and artist bonuses) next to a "First! +X" badge, while the reveal summary uses `title_points`; `MusicQuizPlayerView.vue:351-381` grows the view to 498 lines (round results could move to a helper); `tests/views/MusicQuizPlayerView.test.ts:~678` uses a timeline round fixture for the title_reveal case. Changed existing tests (`registry.test.ts`, `MusicQuizPlayerView.test.ts`) are additive only.
- Blast radius: `submitMusicQuizAnswer` type widened, only caller `useMusicQuizPlayer.ts:193` in the non-multiple-choice branch; `last_answer` union handled by `helpers/music_quiz.ts:238-243` falling back to `.points`. Safe.
- GPT (ok, 04f160a): no findings.
- OHF-Sage (ok, 04f160a): 1 minor, `TitleRevealSetup.vue:40`, hint speed/typo tolerance/artist bonus could be fixed defaults ([standard](https://github.com/music-assistant/server/pull/2968#discussion_r2689490850)). Kept as a minor: product choice; the other quiz setups expose similar options.
- For maintainers: Title Reveal doesn't wait for the server to report it available; the never-gate-on-schema rule says accept that.

Ready-to-post comment (minor):
```
Small one: "{0} guesses left" and "Up to {0} typos allowed" read oddly at 1 ("1 guesses left"). The repo's plural pattern (e.g. `settings.players_total` in Players.vue) would fix it: `"{count} guess left | {count} guesses left"` with `$t(key, n, { count: n })`.
```

</details>

<details><summary><a href="https://github.com/music-assistant/frontend/pull/3222">frontend#3222</a> Audio analysis and background tasks each get one place in Settings (XL, spec 3/3, screenshots missing, almost ready, waiting for author)</summary>

_Entry written in the 04:45 UTC, Nov 18 run._

Adds a table of which settings each page shows (`settings_pages.ts`), a form block that saves each owner's changed keys separately (`useSettingsPage`, `SettingsPageForm`), and a shared link-row card (`SettingsLinkRows`). Audio analysis settings move from System › Streams to the analysis status page, which opens from the Audio analysis page. Background tasks is listed once under System, with a "Task settings" row. The new head d2af483 only merges `main` (frontend#3221). The PR's own diff is identical to b42a0a5 apart from hunk offsets, and only `en.json` overlaps, which merges cleanly. So the earlier review stands.
Verdict: **almost ready**: the screenshots the frontend standards require for UI changes are still missing (raised earlier, still open). The spec gap is gone: marcelveldt said the player page's link rows go in a follow-up PR and backlog#500 stays open. Status: waiting for author (screenshots).
Blast radius: all safe (unchanged from b42a0a5). `ProviderSettingsLinks` keeps its test ids through the prefix. Nothing else imported the deleted `AudioAnalysisConcurrency.vue`. Hidden Streams entries are still passed to the form and saved. The Settings.vue tab mapping covers the same 5 provider types. The new rows use the same scopes as their routes.
Hardware: not needed.

**Spec ([backlog#500](https://github.com/music-assistant/backlog/issues/500)):**

| requirement | status | evidence |
|---|---|---|
| Table of settings per page, form block saving per module, shared link-row card | met | `settings_pages.ts`, `useSettingsPage.ts`, `SettingsLinkRows.vue` |
| Audio analysis: status page holds the settings, no System entry, gone from Streams | met | `AudioAnalysis.vue`, `EditCoreConfig.vue`, `SystemConfig.vue` |
| Background tasks listed once, "Task settings" row | met | `BackgroundTasks.vue`, `SystemConfig.vue` |
| Player page link rows use the shared card | not applicable to this PR | follow-up PR, per the author ([reply](https://github.com/music-assistant/frontend/pull/3222#discussion_r4608998967)); the PR says only "related to" #500 |

**Human reviews:** marcelveldt (author) [answered](https://github.com/music-assistant/frontend/pull/3222#discussion_r4608998967) the [CRITICAL] spec thread (follow-up PR), and the responder agreed. The conversation is still unresolved, and a maintainer has to resolve it before merge. The three earlier bot threads on 53f286a are settled. Nothing open from people.

**Posted:** [review on b42a0a5](https://github.com/music-assistant/frontend/pull/3222#pullrequestreview-5950547676) ([CRITICAL] spec item, now out of scope). The responder's [thread reply](https://github.com/music-assistant/frontend/pull/3222#discussion_r4609005924) is a Bot-MArley review on d2af483, so there's no new post for this head. Earlier: responder review on dde85af (4 problems, including screenshots) and replies on 53f286a.

**Team only, per model (d2af483):**
- Claude: no findings (diff unchanged). Nit: `providerSettingsSectionName` could use `Object.hasOwn`.
- GPT: ok.
  - critical [`EditCoreConfig.vue:106`](https://github.com/music-assistant/frontend/blob/d2af483d4b8b87f82e85366dd48e38875d683d4e/src/views/settings/EditCoreConfig.vue#L106), custom role with core write but not system manage loses the settings: **rejected**. The server keeps both scopes out of custom roles (`CUSTOM_ROLE_FORBIDDEN_SCOPES`); this was settled in [the earlier thread](https://github.com/music-assistant/frontend/pull/3222#discussion_r4607242371).
  - problem: player link rows not migrated: **rejected**, follow-up PR (see spec).
  - problem: screenshots missing: **confirmed**, already raised.
- OHF-Sage: ok.
  - problem: screenshots missing: **confirmed**, counted once with GPT's, already raised.
  - minor `useSettingsPage.ts:39`, owner-kind layer with one kind: already raised; the author keeps it for #3223/#3226.
  - minor: "tested locally" and AI Policy checkboxes unticked: **confirmed**, minor.
- Still-valid minors from b42a0a5 (OHF-Sage): `settings_pages.ts:75` `background_tasks.sources` never rendered; `SettingsLinkRows.vue:19` icons without `aria-hidden`; `Settings.vue:525` breadcrumb without `to` not disabled.

Ready-to-post minor:
```
Minor: a few small things. In settings_pages.ts (line 75), background_tasks.sources is never rendered. The icons in SettingsLinkRows.vue (line 19) could use aria-hidden. The breadcrumb in Settings.vue (line 525) has no `to` but isn't disabled. The "tested locally" and AI Policy checkboxes in the description are still unticked.
```

</details>

<details><summary><a href="https://github.com/music-assistant/frontend/pull/3248">frontend#3248</a> Always show the close chevron on the fullscreen player (S, behind main, ready to merge, needs maintainer attention)</summary>

_Entry written in the 21:45 UTC, Nov 18 run (head 5a56647)._

By pierosavi (Team), closes support#6937. Drops `v-if="!store.mobileLayout"` from the close chevron in [PlayerFullscreen.vue](https://github.com/music-assistant/frontend/blob/5a56647b3d479ae7d8eab30ac06b9327f8681a60/src/layouts/default/PlayerOSD/PlayerFullscreen.vue#L38), so the player can be closed on phones and tablets when a kiosk WebView (Fully Kiosk pull-to-refresh) eats the swipe down. The chevron is in the toolbar's `#prepend`, below the drag handle's own row, so they can't overlap, and `PanelDragHandle` ignores taps on buttons. `store` is still used; no test asserted the old hidden state. Before/after screenshots for tablet and phone; one change type ticked. CI green, 1 behind main.
Verdict: **ready to merge**, needs maintainer attention (Team PR, frontend has no auto-approval for people).

**Human reviews:** none. 0 open points. The author verified it on support#6937 himself (no reporter reply).

**Feedback:** [looks good](https://github.com/music-assistant/frontend/pull/3248#pullrequestreview-5965736908).

**Claude:** no findings.
**GPT (gpt-6.1-sol, ok):** no findings.
**OHF-Sage (ok, 1):** minor, no regression test that the chevron renders with `mobileLayout` true: **confirmed minor**.

**Ready-to-post comments:**
```
Minor: a small test in tests/layouts/PlayerFullscreen.test.ts that the close chevron renders and closes the player with store.mobileLayout = true would stop the v-if from coming back.
```
</details>

<details><summary><a href="https://github.com/music-assistant/frontend/pull/3249">frontend#3249</a> [Backport to stable] 2.17.297.post4 (M, ready to merge, needs maintainer attention)</summary>

_Entry written in the 22:45 UTC, Nov 18 run._

Bot-opened backport to `stable` for frontend 2.17.297.post4, cherry-picking #3242 (the volume slider ignoring the mouse on touchscreen PCs). The patch is identical to the main commit [769fe42](https://github.com/music-assistant/frontend/commit/769fe42f8db4c5aebf7f780fdff9d4ad310352e0), which @pierosavi approved and verified ("Fix verified"). The slider now has `pointer-events: none` by default and enables them only while a mouse or pen hovers it (not in relative mode, not muted), replacing the `@media (pointer: coarse)` rule. Merges cleanly, not behind stable, CI green (Test and Lint). No findings. This is not a dependency bump, so it is not auto-approved: a maintainer merges it with **Rebase and merge**, which publishes 2.17.297.post4 and opens the server pin PR.

**Human reviews:** none on this PR (approval and verification were on #3242). Open points: none. Addressed: 0.

**Posted feedback:** https://github.com/music-assistant/frontend/pull/3249#pullrequestreview-5966501464. Responder: no activity.

**Hardware test:** not needed (frontend UI input routing).

**Blast radius:** self-contained in `PlayerVolume.vue`. The removed `pointer: coarse` and relative-mode rules are covered by the new default plus the `.pointer-hover:not(.relative-mode, .muted)` exception ([PlayerVolume.vue#L1378-L1390](https://github.com/music-assistant/frontend/blob/4f1f20c0974e7b05cd27eadac8d84b437f6f87ef/src/layouts/default/PlayerOSD/PlayerVolume.vue#L1378-L1390)). Muted already disabled slider pointer events ([#L1243-L1246](https://github.com/music-assistant/frontend/blob/4f1f20c0974e7b05cd27eadac8d84b437f6f87ef/src/layouts/default/PlayerOSD/PlayerVolume.vue#L1243-L1246)), and relative-mode mouse dragging lives on the container ([onMouseDown #L1119](https://github.com/music-assistant/frontend/blob/4f1f20c0974e7b05cd27eadac8d84b437f6f87ef/src/layouts/default/PlayerOSD/PlayerVolume.vue#L1119)).

**Review per model**
- **Claude:** no findings. The earlier finding on #3242 (stale reka rect after a released capture) was fixed by the hover-gating approach and confirmed resolved there.
- **GPT (gpt-6.1-sol, ok):** 1 finding, rejected.
  - [critical, rejected] [PlayerVolume.vue#L969](https://github.com/music-assistant/frontend/blob/4f1f20c0974e7b05cd27eadac8d84b437f6f87ef/src/layouts/default/PlayerOSD/PlayerVolume.vue#L969): if a mouse is resting over the slider when a finger touches it, `isPointerHovering` stays true, so the touch hits the slider (`touch-none`, [Slider.vue#L36](https://github.com/music-assistant/frontend/blob/4f1f20c0974e7b05cd27eadac8d84b437f6f87ef/src/components/ui/slider/Slider.vue#L36)) instead of the `pan-y` row, and a vertical scroll can't start from there. Rejected as critical because the mouse has to be parked over that exact slider while a touch-scroll starts on it, and touch volume still works (`onSliderUpdate` bails on `isTouching`). It is also unproven whether Chrome sends a mouse `pointerleave` when a touch starts. If wanted, follow up on main (e.g. clear `isPointerHovering` on a touch `pointerdown`), not in this backport.
- **OHF-Sage (claude-opus-5.5, ok):** no findings.
</details>

<details><summary>[server#3611](https://github.com/music-assistant/server/pull/3611) `XL` · not ready yet · waiting for author</summary>

_Entry written in the 19:44 UTC, Oct 29 run._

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

<details><summary><a href="https://github.com/music-assistant/server/pull/4050">server#4050</a> Add web broadcast provider (XL, not ready yet), comment recheck</summary>

_Entry written in the 14:45 UTC, Nov 16 run._

New comments only, and the head is unchanged (12766da). meiser79 (not Team) asked for an idle-silence option for a Toniebox/TeddyCloud use case. The author replied that it will be a follow-up, so the point is addressed. The author asks the maintainers again whether this can merge as is. Still open: marcelveldt's architecture threads, which wait on him. Also open: the earlier critical (live items never broadcast) and 2 problems on this head, which were found but never posted (see the run summary). The hardware test is still unconfirmed (only VLC, Chrome and a raw socket client). Status is now **needs maintainer attention**.

---

**Last full review, from the 03:45 UTC, Nov 12 run** — <a href="https://github.com/music-assistant/server/pull/4050">server#4050</a> Add web broadcast provider (OzGav, XL, not ready yet, waiting for author)

- **Summary:** a new Web Broadcast player provider. Each configured station is a virtual player whose queue is served as an HTTP Shoutcast/ICY stream, through one shared ffmpeg pipeline fanned out to every listener. Core changes only by moving ICY frame building into `helpers/audio.format_icy_metadata_frame`. Core output stays byte-identical for frames under 2048 bytes: the only callers are `controllers/streams/controller.py:1608` and the provider. Merges cleanly onto dev (1 behind). No schema change and no new dependency (`python-slugify` is already core). The last round's critical and 2 problems are fixed on 12766da (`resume_from_queue`/`flow_queue_exhausted` + `mark_idle`, `restart_elapsed_time` on the first chunk, `CONF_ENTRY_HTTP_PROFILE`), and tests now cover the first and third fixes.
- **Human reviews:** marcelveldt (COMMENTED on 14011e0). 5 threads are open (the author replied, Marcel hasn't come back): [metadata sync](https://github.com/music-assistant/server/pull/4050#discussion_r3399551252), [dynamic players from URL](https://github.com/music-assistant/server/pull/4050#discussion_r3399570486), [filter params](https://github.com/music-assistant/server/pull/4050#discussion_r3399587099), [FLAC mid-stream join](https://github.com/music-assistant/server/pull/4050#discussion_r3399601427) and [architecture/naming](https://github.com/music-assistant/server/pull/4050#discussion_r3399628753). OzGav's [merge-now question](https://github.com/music-assistant/server/pull/4050#issuecomment-6810837287) waits on marcelveldt. The 3 bot threads from the last round are fixed, and the responder confirmed each one.
- **Hardware test:** asked (00:52Z). OzGav [replied](https://github.com/music-assistant/server/pull/4050#issuecomment-6813076323) that it was tested with VLC, a Chrome tab and a raw socket client on HTTP/1.0 and 1.1, with no physical radio. That's not confirmed under the rule. ❓ Maintainer decides.
- **Posted:** nothing this run (same-head guard, see the run summary). Last posted: [review on b8527a1](https://github.com/music-assistant/server/pull/4050#pullrequestreview-5867367860). Responder: at 03:15Z it replied in the 3 threads (all resolved) and in the conversation (hardware stays open for a maintainer).
- **Per model (team only):**
  - Claude (2 parts: provider.py, and the rest + blast radius):
    - critical: live items never broadcast ([provider.py:561](https://github.com/music-assistant/server/blob/12766da2d6863e01e1847f82933559564f92a853/music_assistant/providers/webradio/provider.py#L561)). `_flow_stream_needs_restart` (streams/audio.py:5762) breaks on RADIO/AUDIO_SOURCE before the first-track exemption, so the session ends at once and listeners are dropped.
    - problem: resume point overwritten with 0 ([provider.py:465-466](https://github.com/music-assistant/server/blob/12766da2d6863e01e1847f82933559564f92a853/music_assistant/providers/webradio/provider.py#L465-L466)). An empty flow log makes `playback_tracker.py:351-424` return `track_time` 0 while PLAYING. This is the same root as Sage S2.
    - minor:
      - the ICY frame length isn't capped, so a `data:` image URL with ICY "full" makes `bytes((n,))` raise (`helpers/audio.py:303-311`);
      - `strings.json` has no `manifest.description`;
      - no test runs `_run_one_flow_session`, so the first-chunk elapsed restart is untested (partly already raised by Copilot);
      - private test helpers have multi-line docstrings;
      - codec and ICY changes reach only a restarted producer;
      - `WebRadioPlayer.play()` is unreachable (never PAUSED);
      - `_join_at_live_position`'s docstring says "always writes a value" but it can return early.
  - GPT (ok):
    - G1 confirmed, downgraded to **problem**: the short EOF chunk drop at [provider.py:587](https://github.com/music-assistant/server/blob/12766da2d6863e01e1847f82933559564f92a853/music_assistant/providers/webradio/provider.py#L587) loses up to 256,000 bytes with ICY full (6 s at 320 kbps, 16 s at 128 kbps). It only happens at the end of a session, so it isn't critical.
    - G2 rejected: DSP filter params are left out on purpose, at marcelveldt's request ([thread](https://github.com/music-assistant/server/pull/4050#discussion_r3399587099)).
    - G3 confirmed minor: private-method docstrings with parameter lists.
  - OHF-Sage (ok):
    - S1 confirmed, already raised by Copilot (r4182786774): `queue.flow_mode` is set directly.
    - S2 confirmed (see the Claude problem).
    - S3 confirmed minor: `_cancel_producer` swallows the caller's `CancelledError` (provider.py:331).
    - S4 confirmed minor: renaming a station orphans its player config.
    - S5 confirmed minor: the `slugify_station_name` wrapper.
    - S6 confirmed minor: the `station_slug` property is unused.
    - S7 confirmed minor: `_run_producer` needs `noqa: PLR0915`.
    - S8 confirmed minor: long internal comments.
  - Ready-to-post review (COMMENT on 12766da). To post: `DRY_RUN=1 bash scripts/post-review.sh server 4050 COMMENT 12766da2d6863e01e1847f82933559564f92a853 message.md comments.json`, then dispatch with `-F 'inputs[allow_repeat]=true'`.

    message.md:
    ```
Thanks for the quick turnaround: the end-of-queue, elapsed-time and HTTP profile points from the last round are all fixed on this head. Looking at the station as a whole on the new code, one bigger gap turned up: a radio station (or any other live item) played on a web broadcast station never reaches the listeners, because the producer always runs a flow stream and core refuses to flow live media. There are also two smaller things around the start and end of a session.

**Requested changes**
1. [CRITICAL] Live items (`MediaType.RADIO` / `AUDIO_SOURCE`) never broadcast. The producer always starts `get_queue_flow_stream` ([provider.py#L561](https://github.com/music-assistant/server/blob/12766da2d6863e01e1847f82933559564f92a853/music_assistant/providers/webradio/provider.py#L561)), but core breaks out of a flow on a live item before yielding any audio, even when it's the first track (`_flow_stream_needs_restart`, streams/audio.py). The session ends at once, nothing follows within `_NEXT_SESSION_TIMEOUT`, and the listener is dropped with an empty body; mid-queue the radio item is silently skipped. Either stream live start items through a single-item stream, as core does, or refuse them on `play_media` with a clear error.
2. [PROBLEM] A resume point is lost when the first listener tunes in after play ([provider.py#L465-L466](https://github.com/music-assistant/server/blob/12766da2d6863e01e1847f82933559564f92a853/music_assistant/providers/webradio/provider.py#L465-L466)). With no listener there is no flow log, so the queue tracker reports 0 s within a second, and `_join_at_live_position` then overwrites the `seek_position` play_index set (an audiobook or podcast resume, or resume after stop) with 0. The live join only means something on the `resume_from_queue` path.
3. [PROBLEM] Dropping the short last chunk ([provider.py#L587](https://github.com/music-assistant/server/blob/12766da2d6863e01e1847f82933559564f92a853/music_assistant/providers/webradio/provider.py#L587)) cuts up to a full chunk off the end of every session. With ICY "full" that's 256,000 bytes, about 6 s at 320 kbps and 16 s at 128 kbps, so the end of the last track (or of the track before a format change) is lost, and with ICY disabled there's no metaint to protect. Forwarding the tail and counting the bytes until the next metadata block per listener, as core's flow route does, avoids it; the comment's "<1s" is also only true for the basic profile.
    ```

    comments.json:
    ````json
[
 {"path":"music_assistant/providers/webradio/provider.py","line":561,"body":"[CRITICAL] This always runs a flow stream, but core never flows live media: `_flow_stream_needs_restart` (streams/audio.py) breaks out on a `RADIO` or `AUDIO_SOURCE` item before yielding any audio, even when it is the first track. A radio station played on a web broadcast station ends the session at once, no next `play_media` arrives within `_NEXT_SESSION_TIMEOUT`, and the listener is dropped with an empty body; mid-queue the live item is skipped. Stream live start items through a single-item stream like core does, or refuse them in `play_media` with a clear error."},
 {"path":"music_assistant/providers/webradio/provider.py","start_line":465,"line":466,"body":"[PROBLEM] On a fresh `play_media`, play_index has cleared the flow log and set `seek_position` to the resume point (audiobook, podcast, resume after stop). With no listener yet, the tracker reports 0 s within about a second, so this overwrites that resume point with 0 and playback starts from the beginning. The live join is only needed when resuming from the queue:\n```suggestion\n                if first_iteration and station.resume_from_queue:\n                    _join_at_live_position(queue, start_item)\n```"},
 {"path":"music_assistant/providers/webradio/provider.py","line":587,"body":"[PROBLEM] This drops up to a full chunk at the end of every session: with ICY \"full\" that's 256,000 bytes (about 6 s at 320 kbps, 16 s at 128 kbps) cut off the last track at queue end or before a format change, and with ICY disabled there's no metaint to protect at all. Forwarding the tail and tracking bytes until the next metadata block per listener (as core's flow route does with `icy_bytes_until_meta`) keeps the audio and the framing correct."}
]
    ````
  - Minor (not posted):
    ```
    The ICY frame length isn't capped in `music_assistant/helpers/audio.py` (around line 303): with ICY "full" and a `data:` image URL, the frame passes 255×16 bytes and `bytes((length_byte,))` raises, ending the stream. Could you drop the StreamURL part when the frame would be too long?
    ```
    ```
    `_cancel_producer` (provider.py around line 331) has `except asyncio.CancelledError: pass`, which also swallows a cancellation of the caller (e.g. unload). Only the producer task's own cancellation should be suppressed.
    ```
    ```
    A few cleanups in the webradio provider: `station_slug` is never used, `slugify_station_name` only wraps `slugify`, `WebRadioPlayer.play()` can't be reached (the player never reports PAUSED), and several private-method docstrings carry parameter lists where one line would do. `strings.json` could also get a `manifest.description` like the other providers.
    ```

</details>

<details><summary>[server#5753](https://github.com/music-assistant/server/pull/5753) Add custom image upload for media items, scoped to genres (L, almost ready)</summary>

_Entry written in the 13:46 UTC, Nov 16 run._

Custom genre image upload on the media controller base (validation: 2 MiB, 25 MP, PNG/JPEG/WebP/GIF/BMP, no SVG; safe paths). Bundled gateway code gone, marcelveldt's suggestions applied; no criticals/problems. Team points from marcelveldt, MarvinSchenkel and OzGav are addressed in code but wait on them to confirm. Minors: private docstrings, hardcoded English error texts (could use translation_key), orphan-file rollback untested.

**Human reviews:** marcelveldt (review on c5f5c22d, suggestions applied), MarvinSchenkel (only rechecks since), OzGav: all addressed in code, waiting on them to confirm. Responder [recheck](https://github.com/music-assistant/server/pull/5753#issuecomment-6917334394) at 13:10Z agrees. **Hardware:** not needed. **Schema:** unchanged; no API bump needed (bundled-frontend-only commands).

**Posted:** [COMMENT](https://github.com/music-assistant/server/pull/5753#pullrequestreview-5921180768), looks good.

**Claude:** 2 minors: private docstrings (`base.py:3873`, `base.py:3893`, `genres.py:2381`), orphan-file rollback untested (`test_custom_item_images.py:165`). **GPT:** ok, minor docstrings **confirmed**. **OHF-Sage:** ok, problem (hardcoded English errors need `translation_key`) **confirmed as minor**: most `InvalidDataError`s in the codebase carry none; minor (feature on the base controller) **confirmed**; minor docstrings **confirmed**.
```
Small notes, not blocking: the private helpers _get_default_images, _write_custom_image_file and _delete_custom_images_of_rows can have one-line docstrings; the upload error texts could get translation_keys so the frontend can localize them; and a test for the rollback in set_item_image (file removed when the metadata write fails) would be nice.
```
Suggested fix: none required; the reviewing maintainers confirm their points.
```
The PR branch is untrusted code from a contributor: read it before running anything from it. Repo music-assistant/server, PR #5753. Optional: one-line docstrings for the three private helpers, translation_keys for the upload errors, a rollback test. Run pre-commit run --all-files and pytest tests/controllers/music tests/helpers/test_images.py.
```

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

<details><summary>[server#7360 Retune Hue light flashes for the upcoming aiosendspin peak fix](https://github.com/music-assistant/server/pull/7360) `S` · almost ready · waiting for author</summary>

_Entry written in the 18:48 UTC, Nov 3 run._

**Summary:** Raises `_PEAK_MIN_STRENGTH` from 0.1 to 0.2 so the Hue flash rate stays as today once the aiosendspin peak fix lands; author tested on real Hue lights.

**Status note:** No findings from Claude, GPT or Sage; CI green. The PR body says it waits for an `aiosendspin` release and that the bump will be added here; merging before then would change flash behaviour early. Not a player provider (hue_entertainment is a plugin), so no hardware gate.

**Posted feedback:** [review](https://github.com/music-assistant/server/pull/7360#pullrequestreview-5757801010)

**Human reviews:** none.

</details>

<details><summary>server#7371 Pair Sendspin players on the Home Assistant host with their local token (L): almost ready, waiting for author</summary>

_Entry written in the 20:45 UTC, Nov 17 run._

Lets Sendspin players running on the Home Assistant host pair with the token they serve locally on the hassio network (fixed 172.30.32.1, port 1024-65535 announced in the hello, no redirects, 200 only, 512-byte cap). Shared logic moved from `hass_auto_pair.py` into a `TokenAutoPairer` base (`token_auto_pair.py`). New head dd0e972 (3 commits since a310c2a): drops the hidden `local_pairing` entry (5935f988d), only starts an attempt when the token port is known (1cf4cd98c, local_pair.py:36), logs a refused connection or timeout at debug and keeps the warning for other errors (dd0e972, local_pair.py:82-86). Up to date with dev, merges cleanly, CI green.
Verdict: almost ready (no criticals or problems from any reviewer; arturpragacz's changes-requested is still outstanding, and the real-hardware test is unconfirmed). Status: waiting for author (hardware confirmation), and arturpragacz needs to re-review.
Hardware test: **asked** on 2026-11-04 ([comment](https://github.com/music-assistant/server/pull/7371#issuecomment-6632410289)), no answer; only the "tested locally" box is ticked. Not asked again (once per PR); Team PRs are never drafted.
Schema: no constant changed (API 119). No `music-assistant/backlog` link (the PR refers to Sendspin/backlog#86, outside this org's backlog).

**Human reviews:** arturpragacz CHANGES_REQUESTED on a310c2a (04:12Z), not re-reviewed. chrisuthe replied "Fixed in …" on all three threads at 20:40Z. Open points, all now implemented and **waiting on arturpragacz**:
1. drop the hidden `local_pairing` entry ([thread](https://github.com/music-assistant/server/pull/7371#discussion_r4595203585)) — done in 5935f988d;
2. debug log for refused connection/timeout ([thread](https://github.com/music-assistant/server/pull/7371#discussion_r4595161290)) — done, local_pair.py:82-86;
3. only request an attempt when the port is known ([thread](https://github.com/music-assistant/server/pull/7371#discussion_r4595162367)) — done, local_pair.py:36.
Addressed: 0.

**Feedback on the PR:** [review on dd0e972](https://github.com/music-assistant/server/pull/7371#pullrequestreview-5946396437) (no requested changes; notes the pending re-review, hardware confirmation and the stale description). Earlier: [a310c2a](https://github.com/music-assistant/server/pull/7371#pullrequestreview-5793787836).

### Claude
No critical or problem. Minors (not posted except the description, which went into the summary):
- minor, PR description still mentions the hidden `local_pairing` entry and the aiosendspin 10.3.0 bump; neither is in the diff any more (dev already pins `aiosendspin[server]==10.3.0`).
- minor, [tests/providers/sendspin/test_local_auto_pair.py:122-134](https://github.com/music-assistant/server/pull/7371/files): no test for the second `_needs_pairing` check after the token arrives (token_auto_pair.py:89), i.e. the user pairs by hand during the up-to-5s fetch.
- minor, [tests/providers/sendspin/test_local_auto_pair.py:237-246](https://github.com/music-assistant/server/pull/7371/files): a 200 response with a body that isn't a decodable token (`pairing_error_token_invalid`) isn't covered.
Edits to existing tests (`test_held_elsewhere.py:101`, `test_refresh_player.py:52`) only add `provider._local_auto_pairer = Mock()` for the `__new__`-built stub; no assertion changed.

### GPT (gpt-6.1-sol, ok)
- problem, local_pair.py:42: the hidden `local_pairing` setting isn't registered. **Rejected:** removed on arturpragacz's request; only the description is stale (minor above).
- minor, [token_auto_pair.py:49](https://github.com/music-assistant/server/pull/7371/files): `_get_token` and `_wants_retry` have multi-line docstrings with param lists. **Confirmed** (minor): CLAUDE.md asks for one-line private docstrings, though these are hooks for subclasses.

### OHF-Sage (ok)
- problem, local_pair.py:42: description promises a config entry the diff doesn't add. **Rejected** as a problem: the entry was dropped on request; stale description kept as a minor.
- problem, local_pair.py:55: needs `aiosendspin[server]` 10.3.0 but no bump. **Rejected:** dev's sendspin manifest and requirements_all.txt already pin 10.3.0.

### Ready-to-post comments
```
Two small test gaps you may want to close: a case where the client gets paired (or a manual attempt starts) while the local token fetch is in flight, asserting no attempt follows, and a 200 response whose body isn't a valid token, covering `pairing_error_token_invalid`.
```
```
`_get_token` and `_wants_retry` in token_auto_pair.py have multi-line docstrings with parameter lists; the project prefers one-line docstrings for private methods.
```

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

<details><summary>server#7380 librespot fallback for Soloist (L, not ready yet, waiting for author)</summary>

_Entry written in the 22:45 UTC, Nov 4 run._

Opt-in librespot fallback for the Spotify Soloist backend: when Soloist cannot start a stream (its run is busy, or Spotify says the account is already playing elsewhere), the stream is retried once via librespot, and `max_concurrent_streams` goes from 1 to 3. Merges cleanly; no schema constants change; blast radius is limited to a new optional attribute on `ProviderStreamLimitError`.

- **Human reviews:** marcelveldt (Team): "no reason to accept this PR", use librespot as the backend or add more instances: [comment](https://github.com/music-assistant/server/pull/7380#issuecomment-6643735489). Open; author has not replied.
- **Posted:** https://github.com/music-assistant/server/pull/7380#pullrequestreview-5777047573
- **Confirmed:** [CRITICAL] account-busy fallback bypasses the Spotify concurrent-stream limit (provider.py:359, audio.py:4024); [PROBLEM] setup_flow.py:495 writes config before `finish()`.
- **Rejected / minor:** GPT normalization on fallback, Soloist run matching and revoked-credential reauth: not shown to be reachable by reading, not posted. Sage: broad `except` in `_setup_fallback_backend` and fallback unload ordering are plausible but minor; hard-coded 3 in the semaphore; long comments and long private docstrings.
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

<details><summary>[server#7499](https://github.com/music-assistant/server/pull/7499) Keep the order of a dynamic source that plays in order (re-review: almost ready, needs maintainer attention)</summary>

_Entry written in the 11:44 UTC, Nov 12 run._

### server#7499 · Keep the order of a dynamic source that plays in order · jordiboehme · L (+386/−15)

**Verdict: almost ready** · needs maintainer attention since 2026-11-10T15:59:02Z · CI green on head `74579cf6`

- Adds `Provider.keeps_batch_order` (default False) and a new `ORDERED` fill mode. When a queue's only source comes from such a provider, the pool uses its batches unchanged, shuffle stays off and an added track goes to the end. Once a second source is added, it works as before.
- No provider sets the flag yet (the stacked #7500 does), so existing queues behave the same: `plays_ordered_source_only` is always False today. Blast radius checked: safe.
- One new problem that has not been posted: on an ordered-only queue `smart_shuffle_active` stays True while `shuffle_enabled` is False.
- No schema bump needed. No hardware test needed. Not a backport candidate.
- Bot-MArley's head review says "looks good", but that same review re-posted a stale inline [PROBLEM] that the head already fixes ([r4527199395](https://github.com/music-assistant/server/pull/7499#discussion_r4527199395)). Consider resolving it.

**Human reviews**
- None yet: no Team member has reviewed, approved or requested changes, and Copilot has not reviewed. 0 open points, 0 addressed.

**Bot-MArley feedback**
- [Review on e3d565f](https://github.com/music-assistant/server/pull/7499#pullrequestreview-5841364061): [PROBLEM] `adds_tracks_literally` was not recomputed when `option` is None. Fixed in head (`queue_loader.py:974-978`, plus a test).
- [Review on head 74579cf](https://github.com/music-assistant/server/pull/7499#pullrequestreview-5844970739): looks good, waiting for a maintainer.

**Claude**
- [problem] [controller.py:473](https://github.com/music-assistant/server/blob/74579cf6d3d5fdb0d8f3dd7eb67dda2c303177b4/music_assistant/controllers/player_queues/controller.py#L473): `is_smart_shuffle_active` still returns True for every dynamic queue. An ordered-only queue therefore reports `shuffle_enabled=False` together with `smart_shuffle_active=True` (set at [queue_loader.py:1237](https://github.com/music-assistant/server/blob/74579cf6d3d5fdb0d8f3dd7eb67dda2c303177b4/music_assistant/controllers/player_queues/queue_loader.py#L1237)). Its docstring is now wrong as well. [managed_pool.py:388](https://github.com/music-assistant/server/blob/74579cf6d3d5fdb0d8f3dd7eb67dda2c303177b4/music_assistant/controllers/player_queues/managed_pool.py#L388) turns shuffle off without recomputing the flag. `_clear()` fixes exactly this kind of stale flag. **Unposted** (also GPT).
- [minor] [queue_loader.py:974](https://github.com/music-assistant/server/blob/74579cf6d3d5fdb0d8f3dd7eb67dda2c303177b4/music_assistant/controllers/player_queues/queue_loader.py#L974): the `adds_tracks_literally` expression is duplicated from line 904 (also OHF-Sage).
- [minor] [test_enqueue_options.py:667](https://github.com/music-assistant/server/blob/74579cf6d3d5fdb0d8f3dd7eb67dda2c303177b4/tests/controllers/player_queues/test_enqueue_options.py#L667): the test has no ordered source, and it passes on dev too (also OHF-Sage).

**GPT**
- [problem] queue_loader.py:1237: smart_shuffle_active is still True on an ordered queue. **Confirmed.** `controller.py:473` returns True for any dynamic queue. No server logic reads the flag, and the bundled frontend shows the shuffle-off icon, so the damage is a contradictory wire state for HA and other clients plus a docstring that is now wrong.

**OHF-Sage**
- [minor] queue_loader.py:1236: the comment does not match the line below it. **Rejected.** Turning shuffle off is what makes an ADD append at the end (`_enqueue_with_option`: `if not queue.shuffle_enabled: add_at_index = len(...)+1`), so the comment explains why.
- [minor] queue_loader.py:974: duplicated expression. **Confirmed.** The citation is a real maintainer comment against duplication, and KISS is in the team rules.
- [minor] managed_pool.py:166: comment too long. **Rejected.** Its four lines explain two decisions that are not obvious from the code (only the upcoming tail is deduped, and one copy is removed per upcoming item). AGENTS.md allows comments for that.
- [minor] test_enqueue_options.py:667: the test does not exercise the ORDERED path. **Confirmed.** `source_items` is empty, `fill` is mocked, and `load()` defaults to `shuffle=False`.

**Unposted problem, ready to post** (inline on `music_assistant/controllers/player_queues/controller.py` line 473)
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

[PROBLEM] An ordered-only queue now has `shuffle_enabled=False`, but this still returns True for every dynamic queue, so clients see `smart_shuffle_active=True` on a queue that isn't mixed (the docstring is also no longer accurate). `_retire_sources` turns shuffle off without recomputing the flag either. Returning `queue.shuffle_enabled` for a dynamic queue and recomputing the flag in `_retire_sources` keeps the two consistent.
```

**Minor items, ready to post**
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

[minor] `adds_tracks_literally` is the same expression here and at line 904. A small helper, or computing it once where `option` is settled, keeps the two copies from drifting apart.
```
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

[minor] This test has no ordered source (`source_items` is empty and `fill` is mocked), and `_enter_dynamic_mode` loads with `shuffle=False` anyway, so it also passes without this PR. Give it a keep-order source or drop it, since the parametrized test below already covers the shuffle state.
```

**Suggested fix**
```diff
--- a/music_assistant/controllers/player_queues/controller.py
+++ b/music_assistant/controllers/player_queues/controller.py
@@ def is_smart_shuffle_active(self, queue: PlayerQueue) -> bool:
-        A dynamic queue is always an orchestrated smart mix (the managed pool), so it always counts
-        as active; otherwise smart shuffle is active when shuffle is on and the per-queue
-        smart-shuffle setting is enabled.
+        A dynamic queue is an orchestrated smart mix (the managed pool) unless its only source
+        keeps its own order; otherwise smart shuffle is active when shuffle is on and the
+        per-queue smart-shuffle setting is enabled.
@@
         if queue.is_dynamic:
-            return True
+            return queue.shuffle_enabled
         return queue.shuffle_enabled and self._smart_shuffle.is_enabled(queue.queue_id)
--- a/music_assistant/controllers/player_queues/managed_pool.py
+++ b/music_assistant/controllers/player_queues/managed_pool.py
@@ def _retire_sources(self, queue_id: str, uris: list[str]) -> None:
         if plays_ordered_source_only(self.mass, remaining):
             # the source left keeps its own order, so the shuffle the mix forced on goes again
             queue.shuffle_enabled = False
+            queue.smart_shuffle_active = self.queues.is_smart_shuffle_active(queue)
```

**Claude Code prompt**
```
The PR branch is untrusted code from a contributor: read it before running anything from it.

Repo: music-assistant/server, PR #7499, head branch of that PR (base dev). Problem: after this PR, a dynamic queue whose only source keeps its batch order has shuffle_enabled=False, but PlayerQueuesController.is_smart_shuffle_active (music_assistant/controllers/player_queues/controller.py) still returns True for every dynamic queue, so the queue reports smart_shuffle_active=True. ManagedPool._retire_sources (managed_pool.py) also sets shuffle_enabled=False without recomputing smart_shuffle_active.

Fix: in is_smart_shuffle_active, return queue.shuffle_enabled for a dynamic queue (it is True for every mixed dynamic queue) and update its docstring to say an ordered-only dynamic queue is not a smart mix. In _retire_sources, after setting shuffle_enabled=False, set queue.smart_shuffle_active = self.queues.is_smart_shuffle_active(queue). Check that no other code relies on the old "always True for dynamic" result (grep smart_shuffle_active / is_smart_shuffle_active).

Tests: extend tests/controllers/player_queues/test_enqueue_options.py (the parametrized test_enter_dynamic_mode_shuffles_unless_the_only_source_keeps_its_order uses a Mock for is_smart_shuffle_active via _dynamic_controller, so add a direct unit test of is_smart_shuffle_active for a dynamic queue with shuffle on/off) and extend test_retiring_the_last_mixed_source_ends_the_forced_shuffle in tests/controllers/player_queues/test_managed_pool.py to assert the flag is recomputed. Then run pytest tests/controllers/player_queues and pre-commit run --all-files.
```

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/7500">server#7500</a> Add Rotation playlists (XL, almost ready, waiting for author)</summary>

_Entry written in the 18:45 UTC, Nov 13 run._

Only comments changed, and the head is still e709473, so the earlier findings stand. New: fmunkes (Team, [16:22Z](https://github.com/music-assistant/server/pull/7500#issuecomment-6858660504)) agrees with OzGav and dmoo500 for music albums. For the audiobook use case he suggests importing the episodes as audiobooks (chapters play in order and resume), with picking a random unplayed book as a small addition. Open points: OzGav and fmunkes (Team), plus dmoo500's input, all wait on the author. MarvinSchenkel's earlier question still waits on him.

---

**Last full review, from the 11:44 UTC, Nov 12 run** — [server#7500](https://github.com/music-assistant/server/pull/7500) Add Rotation playlists (re-review: not ready yet, waiting for author)

### server #7500: Add Rotation playlists (jordiboehme), part 1 + whole-PR owner
Head `e709473c`, base `dev`, **XL** (10105+/16-, including the stacked #7499; the PR's own commit is about 9.7k lines, of which 4.1k are tests). Label `new-provider`.

**Verdict: not ready yet. Status: waiting for author since 2026-11-11T00:54:52Z.**
- The main blocker is the direction, not the code. Team member OzGav says most of this already exists (artist play order from #6690) or is a small addition to Smart Playlist, and that an 8k-line plugin is too much to maintain. dmoo500 offered to build an album mode in Smart Playlist together with the author. The author has not answered either one yet.
- MarvinSchenkel's question ("how is this different from Smart Playlist?") was answered by the author. Marvin has not come back to it.
- Code (part 1 files): 2 problems (the 5000-item sort cap combined with a swallowed error at playback, and the complexity of the round tracking) and 3 minors. 1 new problem has not been posted yet.
- Shared code: only additive controller lookups, so the blast radius is safe. No schema constants changed. No hardware test needed (plugin).

**Human reviews**
| Reviewer | Latest | Commit |
|---|---|---|
| MarvinSchenkel (team) | comment | 2026-11-10 (before e709473c) |
| OzGav (team) | comment | 2026-11-11, on e709473c |
| dmoo500 | comment | 2026-11-11, on e709473c |

Open points:
1. [MarvinSchenkel: how is this different from Smart Playlist?](https://github.com/music-assistant/server/pull/7500#issuecomment-6767121835). The author answered. **Waits on MarvinSchenkel.**
2. [OzGav: most of this exists or is a small addition; too much to maintain](https://github.com/music-assistant/server/pull/7500#issuecomment-6783675892). **Waits on the author.**
3. [dmoo500: build it as an album mode in Smart Playlist and reuse the play history](https://github.com/music-assistant/server/pull/7500#issuecomment-6789631495). **Waits on the author.**

Addressed: 0. No approvals and no changes-requested reviews.

**Bot-MArley feedback:** 5 reviews: [1](https://github.com/music-assistant/server/pull/7500#pullrequestreview-5841364619) (5ef5c693), [2](https://github.com/music-assistant/server/pull/7500#pullrequestreview-5844971544) (661cf7c7), [3](https://github.com/music-assistant/server/pull/7500#pullrequestreview-5849179238) (fde24ec8), [4](https://github.com/music-assistant/server/pull/7500#pullrequestreview-5850030825) (9f669d5f), and [5 on the current head](https://github.com/music-assistant/server/pull/7500#pullrequestreview-5850730131), which reports nothing new. Every earlier point was reported fixed.

**Schema:** API_SCHEMA_VERSION 108 = 108 and music DB_SCHEMA_VERSION 73 = 73. The PR does not touch them. Open question for the maintainers (first raised by Bot-MArley): do the plugin-registered `rotations/*` commands need an API bump? Their only clients are the bundled frontend and the bundled MCP server, so probably not.

**Blast radius:** `favorites.liked_timestamps`, `MediaControllerBase.get_library_play_stats`, and the album `get_library_play_stats` / `get_library_track_counts` / `get_library_audio_formats` are all new methods. The only callers are in `rotation_playlist/library_values.py`, and no existing behavior changed. They use bound list params (`helpers/database.py:146`).

**Hardware:** not needed (plugin, no device control).

#### Claude (part 1)
- **[PROBLEM]** [constants.py#L14](https://github.com/music-assistant/server/blob/e709473c2412a4e56906da011be937c25f32344b/music_assistant/providers/rotation_playlist/constants.py#L14): an in-memory sort stops past 5000 items ([engine.py#L405](https://github.com/music-assistant/server/blob/e709473c2412a4e56906da011be937c25f32344b/music_assistant/providers/rotation_playlist/engine.py#L405)). Only name, date added, play count, last played and random go to SQL, so "Take tracks, order by year" fails on any library with more than 5000 tracks. At playback the error becomes an empty batch with only a log warning ([__init__.py#L279](https://github.com/music-assistant/server/blob/e709473c2412a4e56906da011be937c25f32344b/music_assistant/providers/rotation_playlist/__init__.py#L279)). *New, not posted.*
- **[PROBLEM]** [__init__.py#L125](https://github.com/music-assistant/server/blob/e709473c2412a4e56906da011be937c25f32344b/music_assistant/providers/rotation_playlist/__init__.py#L125): the round tracking is very involved, with seven state structures and two paths that count plays (SCROBBLE reports plus a QUEUE_UPDATED listener). OzGav already raised this as a maintenance concern.
- **[MINOR]** [__init__.py#L392](https://github.com/music-assistant/server/blob/e709473c2412a4e56906da011be937c25f32344b/music_assistant/providers/rotation_playlist/__init__.py#L392): a steps edit that changes the grouping orphans `unit_plays`, so tracks that already played this round play again.
- **[MINOR]** [__init__.py#L259](https://github.com/music-assistant/server/blob/e709473c2412a4e56906da011be937c25f32344b/music_assistant/providers/rotation_playlist/__init__.py#L259): `get_playlist_tracks` returns `[]` for an unknown Rotation, while `get_playlist` raises `MediaNotFoundError`.
- **[MINOR]** [__init__.py#L891](https://github.com/music-assistant/server/blob/e709473c2412a4e56906da011be937c25f32344b/music_assistant/providers/rotation_playlist/__init__.py#L891): `_build_playlist(library_item: Playlist | bool | None = True)` takes a tri-state argument, and `_step_errors` is a one-line pass-through.

#### GPT (my files only)
- [__init__.py#L392](https://github.com/music-assistant/server/blob/e709473c2412a4e56906da011be937c25f32344b/music_assistant/providers/rotation_playlist/__init__.py#L392), critical. **Confirmed, downgraded to minor.** Plays stay keyed by the old unit keys. It only matters after a grouping change and only replays tracks within the current round.
- fields.py:417, engine.py:686, rounds.py:433 are part 2's files.

#### OHF-Sage (my files only)
- [__init__.py#L677](https://github.com/music-assistant/server/blob/e709473c2412a4e56906da011be937c25f32344b/music_assistant/providers/rotation_playlist/__init__.py#L677), reads queue internals. **Rejected.** The access is read-only through the public `queue_data_or_none`, which other providers also use. The cited precedent is about a provider mutating queue items.
- [constants.py#L14](https://github.com/music-assistant/server/blob/e709473c2412a4e56906da011be937c25f32344b/music_assistant/providers/rotation_playlist/constants.py#L14), 5000 cap. **Confirmed.** `year` is not a SQL sort key.
- [__init__.py#L259](https://github.com/music-assistant/server/blob/e709473c2412a4e56906da011be937c25f32344b/music_assistant/providers/rotation_playlist/__init__.py#L259), returns `[]` instead of raising. **Confirmed, minor** (only stale or unparsed Rotations hit it).
- [__init__.py#L280](https://github.com/music-assistant/server/blob/e709473c2412a4e56906da011be937c25f32344b/music_assistant/providers/rotation_playlist/__init__.py#L280), StepsError swallowed. **Confirmed**, and merged into the sort-cap finding.
- managed_pool.py, split the PR. **Rejected.** The queue change is already its own PR (#7499), and the controller lookups exist only for this plugin.
- [__init__.py#L125](https://github.com/music-assistant/server/blob/e709473c2412a4e56906da011be937c25f32344b/music_assistant/providers/rotation_playlist/__init__.py#L125), overengineered round bookkeeping. **Confirmed** (KISS).
- explain.py:47 is part 2's file.

#### Ready-to-post comments
Not posted yet (problem): sort cap
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

[PROBLEM] `BLOCKING_SORT_MAX_ITEMS = 5000` stops every sort that can't go into the library query, and `year`, `duration`, `popularity` and disc/track are not SQL sort keys. So "Take tracks, order by year" fails with `sort_too_many_items` on any library with more than 5000 tracks. At playback `get_playlist_tracks` catches that error and returns an empty batch with only a log warning, so the user just gets nothing to play. Please push these keys into the library query where it supports them, and let the error reach the caller instead of returning `[]`.
```
Minor: progress after a grouping change
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

[MINOR] A steps update only clears `played_units`. The tracks that played stay in `unit_plays` under the old unit keys, so after a grouping change (for example adding a flatten) they aren't found under the new keys and play again in the same round. Moving their uris into `state.played` when the steps change would keep the progress.
```
Minor: not-found Rotation in get_playlist_tracks
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

[MINOR] `get_playlist_tracks` returns `[]` when the Rotation can't be resolved, while `get_playlist` raises `MediaNotFoundError` in the same case. Raising the same error here would tell the queue why nothing plays.
```
Minor: tri-state parameter
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

[MINOR] `_build_playlist(library_item: Playlist | bool | None = True)` uses `True` to mean "look it up" and `None` to mean "there is none", which is hard to follow at the call sites. Passing the item explicitly, with `_playlist_for` for the lookup, would be clearer. `_step_errors` only forwards to `validate_steps` and can go.
```

### server #7500 part 2: rotation_playlist engine, rounds, fields, validation, explain, recipes, library_values

Part 2 covers the new engine, rounds, field catalog, validation, explain, recipes and library-value modules. All of them are new files inside the provider, so they have no blast radius on shared code. The code is careful and well tested. Two real issues stand out. First, album-to-track expansion is library-only by default, which plays partial albums for streaming users even though the recipes say "each album complete". Second, round_status counts albums that have nothing to play. Both GPT and Sage findings in these files were checked: GPT's ItemMapping-year critical is rejected, and the other two GPT findings plus Sage's translation finding are confirmed (two of them downgraded to minor).

**Human reviews / Bot-MArley posts:** handled by the whole-PR owner.

#### Claude
- **problem** [engine.py#L516](https://github.com/music-assistant/server/blob/e709473c2412a4e56906da011be937c25f32344b/music_assistant/providers/rotation_playlist/engine.py#L516): album->track expansion (default scope `library`) and album leaves in `playable_tracks` ([engine.py#L200](https://github.com/music-assistant/server/blob/e709473c2412a4e56906da011be937c25f32344b/music_assistant/providers/rotation_playlist/engine.py#L200)) list only the album's *library* tracks. `library_sync_album_tracks` defaults to False, so a saved streaming album usually holds only the tracks the user also saved. The recipes [albums_random_complete / favorite_artists_albums / newest_albums](https://github.com/music-assistant/server/blob/e709473c2412a4e56906da011be937c25f32344b/music_assistant/providers/rotation_playlist/recipes.py#L67) promise "each album complete". Open question for maintainers: is this intended?
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Expanding albums to tracks with the default `library` scope only lists the album's library tracks. With `library_sync_album_tracks` off (the default), a saved streaming album often has just a few of its tracks in the library, so the "each album complete" recipes would play partial albums or skip some albums entirely. Could the recipes use the `providers` scope for the album step, or is library-only intended here?
```
- **minor** [rounds.py#L487](https://github.com/music-assistant/server/blob/e709473c2412a4e56906da011be937c25f32344b/music_assistant/providers/rotation_playlist/rounds.py#L487): the private class `_Progress.__init__` has a multi-line docstring with `:param`. One line is enough.
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Small style nit: `_Progress` is private, so its `__init__` docstring can be a single line without the `:param` list.
```

#### GPT
- **critical, rejected** [fields.py#L417](https://github.com/music-assistant/server/blob/e709473c2412a4e56906da011be937c25f32344b/music_assistant/providers/rotation_playlist/fields.py#L417): ItemMapping without `year`. Rejected because `ItemMapping` declares `year: int | None = None` in music_assistant_models, so the access is safe.
- **problem, confirmed (downgraded to minor)** [engine.py#L686](https://github.com/music-assistant/server/blob/e709473c2412a4e56906da011be937c25f32344b/music_assistant/providers/rotation_playlist/engine.py#L686): `ctx.fetch_failed` is ignored by preview's `total_exact` (__init__.py:540-543), so a provider outage gives a partial preview labelled exact. round_status is library-only, so it is barely affected.
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

When a provider listing fails during preview, `ctx.fetch_failed` is set, but `total_exact` doesn't check it, so a partial preview is reported as exact. Adding `and not ctx.fetch_failed` to `total_exact` would fix that.
```
- **problem, confirmed** [rounds.py#L433](https://github.com/music-assistant/server/blob/e709473c2412a4e56906da011be937c25f32344b/music_assistant/providers/rotation_playlist/rounds.py#L433): a library album with no library tracks gives `tracks == kept == []`, so it is counted in `units_total` but can never be played. As a result `units_played` never reaches the total, which contradicts the docstring. This is common while album-track sync is off.
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

In `round_status`, a library album without library tracks ends up with `tracks` and `kept` both empty, so it is counted as an unplayed unit. Playback skips it, so the round never shows as fully played. The docstring says such units are not counted. Skipping units with no kept tracks (except the provider ones that only lack tracks because of `count_only_library`) would keep the two consistent.
```

#### OHF-Sage
- **problem, confirmed (downgraded to minor)** [explain.py#L47](https://github.com/music-assistant/server/blob/e709473c2412a4e56906da011be937c25f32344b/music_assistant/providers/rotation_playlist/explain.py#L47): the explain sentences are hardcoded English while the provider's labels, recipes and errors go through strings.json. Not a written repo rule ([precedent](https://github.com/music-assistant/server/pull/4462#discussion_r3486751116)), and the stored playlist description can't be per-client anyway.
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

The step explanations from `rotations/explain` are built from hardcoded English, while field labels, recipes and errors in this provider are localized through strings.json. Consider routing these sentences through translation keys too, at least for the API result.
```

#### Cross-check note for the whole-PR owner
Sage's `BLOCKING_SORT_MAX_ITEMS` finding (constants.py) is real in [engine.py#L405](https://github.com/music-assistant/server/blob/e709473c2412a4e56906da011be937c25f32344b/music_assistant/providers/rotation_playlist/engine.py#L405): any in-memory top-level sort, such as tracks by year, raises once more than 5000 items reach it. Then __init__.py:280 turns that into an empty batch with only a log line.

### server#7500, part 3: tests (rotation_playlist unit tests + e2e)

Part 3 covers tests/providers/rotation_playlist/** and tests/integration/test_rotation_playlist_e2e.py. All files are new and no existing test was edited.
The tests are thorough and test real behaviour: engine pushdown and paging, caps and exact counts, rounds and resume (including a track on two albums), transient vs permanent fetch errors, persistence, WebSocket serialization, API scopes and translations.
The e2e test runs real queue-controller refills across a round boundary and checks track order against the album lists, not only against the engine's own preview.
No critical or problem findings. There are 5 minor findings: a coverage gap on the failure paths other parts flagged, one test that passes even if the seed is ignored, one assertion that is always true, "old format" wording for a format that never shipped, and no test for the track `year` field.
Neither GPT nor Sage cites any file in this part.

**Claude**
- minor: [test_engine.py#L753](https://github.com/music-assistant/server/blob/e709473c2412a4e56906da011be937c25f32344b/tests/providers/rotation_playlist/test_engine.py#L753): no test checks that a failed listing makes the shown counts inexact (preview `total_exact`, round_status `exact`). No test covers an album with no tracks in round_status, or a runtime StepsError in get_playlist_tracks. These paths match GPT engine.py:686 and rounds.py:433 and Sage __init__.py:280.
- minor: [test_rounds.py#L171](https://github.com/music-assistant/server/blob/e709473c2412a4e56906da011be937c25f32344b/tests/providers/rotation_playlist/test_rounds.py#L171): test_random_sort_order_follows_seed passes even if the seed is ignored, because the random sort goes to the fake library query.
- minor: [test_rounds.py#L339](https://github.com/music-assistant/server/blob/e709473c2412a4e56906da011be937c25f32344b/tests/providers/rotation_playlist/test_rounds.py#L339): an assertion that is always true, and a next_batch result that is thrown away.
- minor: [test_rounds.py#L479](https://github.com/music-assistant/server/blob/e709473c2412a4e56906da011be937c25f32344b/tests/providers/rotation_playlist/test_rounds.py#L479) (also L346, L514, test_provider.py#L1341): tests describe an "old format" of progress.json, but the provider is new.
- minor: [test_engine.py#L95](https://github.com/music-assistant/server/blob/e709473c2412a4e56906da011be937c25f32344b/tests/providers/rotation_playlist/test_engine.py#L95): the fake album references have no year, and no test filters or sorts tracks by year.

**GPT / OHF-Sage**: no findings in these files. Note for the fields.py owner: GPT fields.py:417 (ItemMapping has no `year`) looks wrong. ItemMapping declares `year` (music_assistant_models media_item.py:307), and library tracks get albums.year (controllers/music/media/tracks.py:181). No test changes the grouping of an edited Rotation (GPT __init__.py:392).

Ready-to-post comments (minor):
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

The tests never check what a failed listing does to the counts users see. `test_fetch_errors_are_logged_without_the_url` only checks `ctx.fetch_failed`. Could you add a test that preview's `total_exact` and round_status's `exact` are false while a provider is down? Please also cover an album that lists no tracks in `round_status`, and `get_playlist_tracks` for steps that hit the sort cap at runtime.
```
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

`test_random_sort_order_follows_seed` would still pass if the seed were ignored. The random sort goes to the fake library query, which returns the same order for the same input every time. Please assert that another seed gives another order, or drop it in favour of `test_random_pushdown_uses_seed`. Separately, in `test_limit_after_expand_keeps_its_units` the album-set comparison is always true, and the first `next_batch` result is unused.
```
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Several tests talk about "the old format" of progress.json, but this provider is new, so no old format was ever released. Could you rename and reword them to describe the current behaviour (plays without a known unit)? Please also add one test that filters or sorts tracks by `year`: the fake album references have no year, so that path is untested.
```

</details>

<details><summary>[server#7501](https://github.com/music-assistant/server/pull/7501) Add MCP tools for Rotation playlists (re-review: not ready yet, waiting for author)</summary>

_Entry written in the 11:44 UTC, Nov 12 run._

### server #7501: Add MCP tools for Rotation playlists (jordiboehme), XL, not ready yet

- Adds six MCP tools for Rotations (describe/list recipes/preview/explain/create/update), plus optional `schema_overrides` and `available` on the MCP tool registry.
- Stacked on #7500 (on #7499); this review covers only the own commit (mcp_server). It cannot merge before those.
- One new **problem**: the core `mcp_server` imports `rotation_playlist` and looks it up by name. That breaks the maintainers' rule that providers never reference each other by name.
- Two minor cleanups. No schema changes, no hardware test needed.
- Status: waiting for author since 2026-11-10T22:50:37Z, once the new point is posted. A maintainer may want to confirm the preferred design first (see note).

**Human reviews**: none. No reviewers, no open points, 0 addressed. No Team approval or changes-requested.

**Bot-MArley feedback**: [latest review on this head](https://github.com/music-assistant/server/pull/7501#pullrequestreview-5850730511) said there was nothing new to request. Earlier ones: [5841364730](https://github.com/music-assistant/server/pull/7501#pullrequestreview-5841364730) (tools advertised without the plugin, now fixed), [5844971637](https://github.com/music-assistant/server/pull/7501#pullrequestreview-5844971637), [5849155979](https://github.com/music-assistant/server/pull/7501#pullrequestreview-5849155979), [5850032019](https://github.com/music-assistant/server/pull/7501#pullrequestreview-5850032019).

#### Claude
1. [PROBLEM, new_unposted] [rotation_tools.py#L9](https://github.com/music-assistant/server/blob/43109dc6edec92ae3ef8dea5bc5c6d16900ba97f/music_assistant/providers/mcp_server/rotation_tools.py#L9): a cross-provider reference by name. It shows up as imports at lines 9-10, `PROVIDER_DOMAIN` at [L19](https://github.com/music-assistant/server/blob/43109dc6edec92ae3ef8dea5bc5c6d16900ba97f/music_assistant/providers/mcp_server/rotation_tools.py#L19), and `ROTATION_INSTRUCTIONS` in [transport.py#L157](https://github.com/music-assistant/server/blob/43109dc6edec92ae3ef8dea5bc5c6d16900ba97f/music_assistant/providers/mcp_server/transport.py#L157). Note: Bot-MArley's first review asked to show the tools "only when rotation_playlist is loaded", which led to this shape. Precedents for cross-provider imports also exist (smart_playlist -> radio_playlist).
2. [minor] [rotation_tools.py#L239](https://github.com/music-assistant/server/blob/43109dc6edec92ae3ef8dea5bc5c6d16900ba97f/music_assistant/providers/mcp_server/rotation_tools.py#L239): `removed` is always false because preview is called with `include_removed=False`.
3. [minor] [tools.py#L320](https://github.com/music-assistant/server/blob/43109dc6edec92ae3ef8dea5bc5c6d16900ba97f/music_assistant/providers/mcp_server/tools.py#L320): renaming `_compact_item` to `compact_item` is churn, since nothing new uses it.

#### GPT
- [problem] rotation_playlist/__init__.py#L542, `total_exact` ignoring fetch failures. **Not verified here**: it is in #7500's code and covered by the #7500/#7499 review.

#### OHF-Sage
- [problem] [rotation_tools.py#L9](https://github.com/music-assistant/server/blob/43109dc6edec92ae3ef8dea5bc5c6d16900ba97f/music_assistant/providers/mcp_server/rotation_tools.py#L9), provider coupling: **confirmed**. The code references `rotation_playlist` by name, and the cited [OzGav comment](https://github.com/music-assistant/server/pull/4576#issuecomment-4886061463) states the rule directly. It is a maintainer precedent, not written in the repo's standards files.
- [minor] [tools.py#L319](https://github.com/music-assistant/server/blob/43109dc6edec92ae3ef8dea5bc5c6d16900ba97f/music_assistant/providers/mcp_server/tools.py#L319), `compact_item` rename churn: **confirmed**. It is only used inside tools.py.

#### Ready-to-post comments

Problem (unposted):
```
[PROBLEM] `mcp_server` imports `RotationPlaylistProvider` and `steps_json_schema`, looks the provider up by its `rotation_playlist` domain, and `transport.py` hardcodes `ROTATION_INSTRUCTIONS`. Providers shouldn't reference each other by name, and this ties the core MCP server to a beta community plugin. Please add a generic hook to the MCP registry (register and unregister tools plus extra instructions) that the Rotations provider calls when it loads and unloads, so `mcp_server` never names it.
```

Minor:
```
[MINOR] `preview_rotation` always calls `preview(..., include_removed=False)`, so `removed` in `_compact_entry` is always false. Dropping the field saves the model some context.
```
```
[MINOR] Renaming `_compact_item` to `compact_item` and moving it touches five call sites, but nothing new uses it. Please revert that part to keep the diff focused.
```

</details>

<details><summary>server#7557 Add an allow explicit setting to the user record (XL): almost ready, waiting for author</summary>

_Entry written in the 19:45 UTC, Nov 16 run._

- **Summary:** It adds a per-user `allow_explicit` flag (auth DB 5→6, API 114→115) and filters explicit items out of listings and playback for restricted members. All five changes requested at 17:54 are fixed, and the docs PR (music-assistant.io#1224) is linked. Four gaps remain, all small, so the PR is almost ready. It is from a first-time contributor, so it is never auto-approved.
- **Human reviews:** OzGav (Team) commented. One point is open and waits on OzGav: tag-reading gaps go to a separate PR, and episodes should check their own flag ([comment](https://github.com/music-assistant/server/pull/7557#issuecomment-6872363142)). The author agreed and added the episode check. 0 points addressed.
- **Spec** ([backlog#422](https://github.com/music-assistant/backlog/issues/422), [backlog#424](https://github.com/music-assistant/backlog/issues/424)): 11 of 14 met.

| requirement | result | evidence |
|---|---|---|
| auth.db v6 column, idempotent migration | met | auth.py:89, 2149, 2290-2297; the test runs it twice |
| create and update need users.manage; a member can't set their own flag | met | auth.py:1360, 1814-1820 |
| takes effect in open sessions | met | webserver/controller.py:575-576 |
| one predicate | met | provider_access.explicit_allowed |
| listings: search, browse, library SQL, recommendations | met | controller.py:736, 1057, 1122; base.py:711, 3001-3010 |
| library counts | partly met | artist sub-counts are unfiltered (artists.py:432, 545, 638) |
| episodes follow their podcast in lists | partly met | builtin playlists (playlists.py:291-298) |
| playback refusal, stored copy checked | met | queue_loader.py:1276-1286 |
| container play | met | media_resolver.py:934-971 |
| refills: radio, AI Radio, pool, continuation | met | managed_pool.py:262-268; media_resolver.py:349; playback_tracker.py:631-643 |
| refills: autoplay | partly met | next-in-series is unfiltered (queue_loader.py:787) |
| docs PR | met | music-assistant.io#1224 |
| tests | met | no next-in-series test |
| What stays: allowed users unchanged | met | caches are keyed, or narrowed on read |

- **Posted:** [review](https://github.com/music-assistant/server/pull/7557#pullrequestreview-5926562372). The responder's latest activity, at 19:51, was a reply confirming the five earlier fixes ([comment](https://github.com/music-assistant/server/pull/7557#issuecomment-6927370615)).
- **Schema:** `API_SCHEMA_VERSION` 115 (dev 114). Auth `DB_SCHEMA_VERSION` 6 (dev 5). Collides with #7787.
- **Claude:**
  - [CRITICAL] queue_loader.py:787: autoplay's next-in-series step is unfiltered (posted inline on :156).
  - [PROBLEM] builtin/__init__.py:1657: the random album pick is unfiltered (inline).
  - [PROBLEM] artists.py:432/545/638: the counts are unfiltered.
  - [PROBLEM] playlists.py:291: episodes of an explicit podcast show in builtin playlists.
  - Minors, not posted: the source.tracks overwrite (managed_pool.py:264), the per-row DB lookup (provider_access.py:468), the wrong message for an explicit start_item (media_resolver.py:401), the double filter in apply_listing (listing.py:112), private multi-line docstrings (builtin 1630-1755), a 158-character docstring line (listing_cache.py:71), and short recently-played rows (controller.py:1337).
- **GPT** (3, all confirmed):
  - G1, critical: confirmed. The real location is queue_loader.py:787.
  - G2, critical: confirmed, but graded problem because it's rare.
  - G3, minor: docstrings.
- **OHF-Sage** (4, all confirmed):
  - S1 (managed_pool:265) and S2 (N+1 at provider_access:468), both problems: downgraded to minor. S1 needs an ownership flip, and shared-queue ownership is out of scope. S2 is a local DB lookup over lists of about 10.
  - S3 and S4: minor.

```
Minor (optional): in builtin/__init__.py the new private helpers (_random_tracks, _random_album_tracks, _random_artist_tracks, _recently_added_tracks) and controller.py _library_holds_items_of have multi-line docstrings with :param: lists about cache-key internals; a one-line docstring each would match the project style.
```
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/7570">server#7570</a> Add mynoise radio provider (XL, not ready yet, waiting for author)</summary>

_Entry written in the 21:45 UTC, Nov 12 run._

New community music provider (stage experimental, first-time contributor eyecreate). Scrapes the mynoise.net index for a catalog of noise machines (bundled `catalog.json` fallback), reads each machine's generator page for its CDN layer files, downloads them into `cache_path/mynoise/audio/` and mixes them in one endless `ffmpeg -stream_loop -1`. Optional patron login unlocks Magic machines. Code is tidy and well tested, but it keeps provider audio on disk. Hardware: not needed. Schema: unchanged. Merges cleanly onto dev.

**Human reviews:** none (only codspeed[bot]).

**Posted:** [review](https://github.com/music-assistant/server/pull/7570#pullrequestreview-5882577909) with 5 inline comments: [CRITICAL] audio kept on disk forever (provider.py:358-378); [PROBLEM] fake Chrome UA (constants.py:19); [PROBLEM] broad except + uncached, unthrottled catalog fallback + blocking `catalog.json` read (catalog.py:260-271); [PROBLEM] patron login error cached as False (provider.py:334); [PROBLEM] no-op B-variant retry and silent stream end (streaming.py:146-154); [PROBLEM] `icon-mono.svg` should be `icon_monochrome.svg` (body only).

**❓ Maintainer question:** is a provider that scrapes a site with no API and "FOR PERSONAL USE ONLY" content acceptable? Could it reuse the `ambient_sounds` overlay model instead?

**Team only, per model:**
- Claude: 1 critical, 5 problems (above), minors: unused `iter_machines`/`Machine.layer_count`/`band_offset_db`/`overrides` (and the test that only covers them), patron cookie lands in the shared `mass.http_session` jar, config entry uses `value=` instead of `default_value=`, 8-line `-re` comment (streaming.py:76-82), `patron_login` docstring explains internals, private helpers above public ones, `catalog.json` is a hand-picked 5-per-category snapshot incl. 5 MAGIC entries that are always dropped, no test for the endless stream path.
- GPT: audio kept on disk ✅ confirmed (raised to critical); B-variant retry never falls back ✅ confirmed (as problem, not critical: the retry is harmless, only useless); silent end after 2 failures ✅ confirmed (merged into the retry problem).
- OHF-Sage: broad except ✅, patron False cached ✅, blocking catalog read ✅, blocking `is_file` ✅ (folded into the critical), own audio cache ✅, fake UA ✅, variant flip ✅; dead code and niche settings: minor.

Ready-to-post minor:
```
A few small cleanups: `iter_machines`, `Machine.layer_count` and the `band_offset_db`/`overrides` parameters of `resolve_layer_gains` are only used by tests, so they can go. The patron login cookie ends up in the shared `mass.http_session` cookie jar; a provider-own session via `create_clientsession` keeps it isolated. And the patron email config entry can use `default_value=""` like other providers.
```
</details>

<details><summary>[server#7596](https://github.com/music-assistant/server/pull/7596) Add Hermes Agent Radio music provider (L, almost ready, waiting for author)</summary>

_Entry written in the 13:46 UTC, Nov 16 run; human reviews updated in the 01:44 UTC, Nov 18 run._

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

<details><summary><a href="https://github.com/music-assistant/server/pull/7696">server#7696</a> [Backport to stable] 2.10.13 (XL, 2 criticals in the #7759 pick, hardware test not confirmed, almost ready, needs maintainer attention)</summary>

_Entry written in the 18:45 UTC, Nov 17 run; updated for 9697d2e in the 23:45 UTC, Nov 17 run; updated for 31efa88 in the 08:45 UTC, Nov 18 run._

**New commit 31efa88 (08:45 UTC, Nov 18 run):** adds #7759 (merged into dev at 08:00Z): blocks return URLs with a backslash, userinfo `@`, whitespace or control characters, and handles `?error=` from the identity provider at the auth callback. The pick is byte-identical to dev 8e9e4bc, but part of it depends on the pending-login code from #7836, which exists only on dev:
- **[CRITICAL]** [`controller.py:1227`](https://github.com/music-assistant/server/blob/31efa88928a8260fb6657cda38298577ca7df2cd/music_assistant/controllers/webserver/controller.py#L1227): `self.auth.pending_logins.pop(state)`. Stable has no `pending_logins` (checked in the merged worktree), so an IdP error with `state` raises `AttributeError` and lands on the generic 500 page with a traceback. Today, stable answers 400 there.
- **[CRITICAL]** [`test_auth_callback.py:15`](https://github.com/music-assistant/server/blob/31efa88928a8260fb6657cda38298577ca7df2cd/tests/controllers/webserver/test_auth_callback.py#L15): imports `controllers/webserver/helpers/login_flow.py`, which doesn't exist on stable (`helpers/` only has `auth_middleware`, `auth_providers`, `ssl`). The whole test file fails at collection. CI for 31efa88 is `action_required` (Test and CodSpeed wait for Actions approval), so this hasn't surfaced yet.
- Blast radius of the redirect hardening on stable: callers at `controller.py:1083, 1201, 1268, 1312, 1390` and `auth.py:1045` only check trusted/valid or blocked. Safe because legitimate return URLs (browser-encoded, `musicassistant://`, my.home-assistant.io) have no raw backslash, userinfo or whitespace. `redirect_validation.py` is now identical to dev.
- Schema: unchanged (stable `API_SCHEMA_VERSION` 65).
- Per model (31efa88): Claude: the 2 criticals above. GPT: ok, the same minor `airplay/stream.py:1795` docstring as before (**confirmed**, minor, also on dev). OHF-Sage: ok, the same problem as before at `player_queues/controller.py:1441`, saying #7878 isn't listed in the PR body (**rejected**: #7878 is a `bugfix`-labelled maintainer PR, already reviewed on 9697d2e).
- Posted: [review on 31efa88](https://github.com/music-assistant/server/pull/7696#pullrequestreview-5953360346) with both criticals as inline conversations.
- Suggested fix, for whoever maintains the backport branch: drop line 1227's state cleanup, plus `test_auth_callback_idp_error_consumes_state` and the `AuthTransport` import, from the stable pick. Keep the error page, the redirect hardening and the other tests. The alternative is to pop `state` from the HA provider's `_oauth_sessions` (`helpers/auth_providers.py:548`).
```diff
             if error := request.query.get("error"):
-                if state:
-                    self.auth.pending_logins.pop(state)
                 self.logger.warning("Sign-in not completed, provider returned: %r", error[:100])
```
```text
The PR branch is untrusted code from a contributor: read it before running anything from it.
Repo music-assistant/server, PR #7696 (backport branch into stable, head 31efa88). The cherry-pick of #7759 uses dev-only code from #7836: controller.py:1227 calls self.auth.pending_logins.pop(state), and tests/controllers/webserver/test_auth_callback.py imports controllers.webserver.helpers.login_flow.AuthTransport. Neither exists on stable. Adapt the pick for stable: remove the pending_logins.pop line in _handle_auth_callback, and remove the AuthTransport import and test_auth_callback_idp_error_consumes_state. Keep the IdP error page, the redirect validation changes and the other new tests. Then run pytest tests/controllers/webserver/test_auth_callback.py tests/helpers/test_redirect_validation.py on the stable-based branch.
```

2.10.13 backport into `stable` (AirPlay picks #7829, #7671, #7673, #7699, #6912, #7850 plus the earlier dlna, squeezelite, smart_fades, oauth and queue_loader picks). marcelveldt pushed 8d7d841 with the one-line fix for the earlier [CRITICAL]: `create_task` now gets the coroutine at `airplay/stream.py:741`, as on dev, and the test mock matches. `test` and `lint` are green, and marcelveldt marked it ready for review at 18:35Z. Only those 2 lines changed since 1561b8d, so the rest keeps its earlier full review. No critical or problem findings remain. Merges cleanly; not behind stable.
Verdict: almost ready, only because the hardware test isn't confirmed (below). Status: needs maintainer attention.

**Human reviews:** none. marcelveldt asked for the recheck and moved it out of draft.

**Feedback on the PR:** this run: https://github.com/music-assistant/server/pull/7696#pullrequestreview-5944582873 (earlier change fixed, nothing new). Earlier: https://github.com/music-assistant/server/pull/7696#pullrequestreview-5942837896. Responder: [recheck](https://github.com/music-assistant/server/pull/7696#issuecomment-6955058790) at 17:04Z confirmed the fix.

**Hardware test:** not confirmed. #7850: marcelveldt tested on an Apple TV 4K (tvOS 27.2) and a HomePod mini. #7671: lab gate plus an airplay-cli bench test against Shairport Sync 5.6.3, nothing on squeezelite-esp32 (the speaker it fixes). #6912, #7829 and #6819: checkbox only. #7846: lab gate only. Bot-authored PR, so no ask was posted: a maintainer decides.

**Team only — per model:**

*Claude:* no findings on 8d7d841 (earlier critical at `stream.py:741` fixed).

*GPT* (ok, head 8d7d841):
- **minor** [`airplay/stream.py:1795`](https://github.com/music-assistant/server/blob/8d7d841b7cfb2f2862a24144202686eb9add08e3/music_assistant/providers/airplay/stream.py#L1795) private docstring is multi-line with params — **confirmed** minor (same on dev).

*OHF-Sage* (ok, head 8d7d841): no findings.

**Ready-to-post minor comments:** none (the docstring belongs on dev, not the backport).

**New commit 9697d2e (this run):** adds #7878, marcelveldt's stable version of dev #7828: a speaker that reconnects to its flow stream asking for bytes past what was sent gets a 416 and its queue restarts where it was; a Cast speaker reporting a playback error while playing restarts the same way; at most 3 restarts per queue in 10 minutes. Checked line by line against dev 3b545b82f: everything it calls exists on stable (player lock, `resume`, `Player.stop_called`, Cast media status); dev's `halted_by_command` guard became `queue.state == PAUSED` (`player_queues/controller.py:2019`; a stop is still covered because stop clears the session id at `:1858`); dev's `without_member_power_on` / `offline_by_power_control` guards are dropped as stable has neither. No schema, migration or API change; two existing tests only gain `_flow_bytes_sent = {}`. CI green. Size now XL (1356 lines).
Unproven: a pause whose queue state isn't PAUSED yet when a reconnect arrives isn't caught by stable's check; a restarted group goes through stable's normal `resume`, which may power on members as a manual resume does (not a regression).
Hardware for #7878: dev #7828 tested on a Nest Hub and a Chromecast Audio (416 + restart in 0.55–0.84 s, cap on the 4th drop); the stable-only parts (PAUSED check, rebuilt ICY write loop) were never tried on a device: the bot's ask on #7878 got no answer before it merged into the backport branch.
Posted: [review on 9697d2e](https://github.com/music-assistant/server/pull/7696#pullrequestreview-5948608163) (no requested changes; a maintainer decides on hardware and merges).
Per model (9697d2e): Claude: no findings. GPT: ok, minor `airplay/stream.py:1796` multi-line private docstring (**confirmed**, minor, same on dev). OHF-Sage: ok, problem `player_queues/controller.py:1441`: the restart flow isn't listed among the cherry-picked commits in the PR body. **Rejected**: the commit is titled with #7878, which was reviewed and merged into the backport branch by a maintainer; the body is generated by the backport automation and isn't a code issue.

**Note from the 09:45 UTC, Nov 18 run:** the critical-review gate (github-actions) moved it to draft at 08:56Z because of the two unresolved [CRITICAL] threads on the #7759 pick. Drafts aren't reviewed, so the review above stands.

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/7741">server#7741</a> Lyrics continue to search for lrc lyrics after finding plain ones (M, almost ready)</summary>

_Entry written in the 15:45 UTC, Nov 16 run._

Lyrics: keep looking for LRC lyrics after plain ones. OzGav (Team) raised 5 points after the only commit, all still open on the author (LRCLIB attaching synced lyrics to local-file plain lyrics; rewritten test; pass full_track; library tracks falling through; helper placement). GPT (1 critical) rejected: same unguarded call pre-existed and is cached. Sage's 4 points all confirmed but already raised by OzGav. No new points to post. Load within policy (throttled, cached).

**Human reviews:** OzGav (Team): COMMENTED (issue comment) on 28db443; MarvinSchenkel (Team): none (only '@Bot-MArley review' command) on . Addressed points: 0.
- open, waits on author: OzGav (Team), Skip LRCLIB when plain lyrics come from a local file ([link](https://github.com/music-assistant/server/pull/7741#issuecomment-6908660470))
- open, waits on author: OzGav (Team), Keep original test_track_refresh_that_is_not_forced_keeps_the_stored_lyrics; add LRC case as new test ([link](https://github.com/music-assistant/server/pull/7741#issuecomment-6908660470))
- open, waits on author: OzGav (Team), Pass full_track instead of track to metadata provider loop ([link](https://github.com/music-assistant/server/pull/7741#issuecomment-6908660470))
- open, waits on author: OzGav (Team), Return right after library refresh instead of falling through to live providers ([link](https://github.com/music-assistant/server/pull/7741#issuecomment-6908660470))
- open, waits on author: OzGav (Team), Move _select_track_lyrics to the bottom with other private methods ([link](https://github.com/music-assistant/server/pull/7741#issuecomment-6908660470))
- already raised by OzGav: local-file LRCLIB skip; restore original test; pass full_track; return after library refresh; move private helper to bottom ([link](https://github.com/music-assistant/server/pull/7741#issuecomment-6908660470))
- already raised by Bot-MArley: Earlier review on this head: deferred to OzGav's points, nothing new; said review not finished ([link](https://github.com/music-assistant/server/pull/7741#pullrequestreview-5921364571))

**Posted:** [COMMENT](https://github.com/music-assistant/server/pull/7741#pullrequestreview-5921364571) on 28db443 (this run).

**Claude:** problem: LRCLIB now only skips when LRC exists, so plain lyrics embedded in a local file get LRCLIB synced lyrics attached (test_enrichment expectation changed to match). [`music_assistant/providers/lrclib/__init__.py:83`](https://github.com/music-assistant/server/blob/28db4431389eda11d66829426fa4ba00e23e206e/music_assistant/providers/lrclib/__init__.py#L83) (already raised by OzGav); problem: Existing test test_track_refresh_that_is_not_forced_keeps_the_stored_lyrics rewritten for the new LRC case; the 'plain result does not overwrite stored lyrics' guarantee is no longer tested. [`tests/controllers/metadata/test_enrichment.py:281`](https://github.com/music-assistant/server/blob/28db4431389eda11d66829426fa4ba00e23e206e/tests/controllers/metadata/test_enrichment.py#L281) (already raised by OzGav); minor: Library tracks without LRC now fall through to own provider and all live metadata providers on every lyrics request after the enrichment refresh already asked them (throttled/cached, so within usage policy). [`music_assistant/controllers/metadata/controller.py:509`](https://github.com/music-assistant/server/blob/28db4431389eda11d66829426fa4ba00e23e206e/music_assistant/controllers/metadata/controller.py#L509) (already raised by OzGav); minor: Metadata provider loop passes track, not full_track, so e.g. Genius does a lookup whose result is discarded. [`music_assistant/controllers/metadata/controller.py:530`](https://github.com/music-assistant/server/blob/28db4431389eda11d66829426fa4ba00e23e206e/music_assistant/controllers/metadata/controller.py#L530) (already raised by OzGav); minor: _select_track_lyrics private helper inserted mid-class instead of at the bottom. [`music_assistant/controllers/metadata/controller.py:547`](https://github.com/music-assistant/server/blob/28db4431389eda11d66829426fa4ba00e23e206e/music_assistant/controllers/metadata/controller.py#L547) (already raised by OzGav); minor: _select_track_lyrics returns a bool that is always bool(result[1]); redundant. [`music_assistant/controllers/metadata/controller.py:556`](https://github.com/music-assistant/server/blob/28db4431389eda11d66829426fa4ba00e23e206e/music_assistant/controllers/metadata/controller.py#L556)

**GPT:** ok. critical [`music_assistant/controllers/metadata/controller.py:519`](https://github.com/music-assistant/server/blob/28db4431389eda11d66829426fa4ba00e23e206e/music_assistant/controllers/metadata/controller.py#L519) Tracks with plain lyrics now reach the unguarded own-provider get_provider_item call; if it raises, the plain fallback and further LRC search are lost. **rejected**: The same unguarded call already ran for every lyric-less track before this PR; get_provider_item suppresses MediaNotFoundError and the provider get_track call is cached, and the track was just served by that provider, so a failure here is not a realistic regression (at most a minor hardening idea).

**OHF-Sage:** ok. problem [`music_assistant/controllers/metadata/controller.py:509`](https://github.com/music-assistant/server/blob/28db4431389eda11d66829426fa4ba00e23e206e/music_assistant/controllers/metadata/controller.py#L509) Library tracks fall through to live providers on every request after the refresh; return after the refresh. **confirmed**: Code does fall through (controller.py:509-511); already raised by OzGav (Team), so not reposted.; problem [`music_assistant/providers/lrclib/__init__.py:83`](https://github.com/music-assistant/server/blob/28db4431389eda11d66829426fa4ba00e23e206e/music_assistant/providers/lrclib/__init__.py#L83) Local-file plain lyrics now get LRCLIB synced lyrics attached. **confirmed**: lrclib/__init__.py:83 only checks lrc_lyrics and test_enrichment now expects synced lyrics on local plain; already raised by OzGav.; problem [`tests/controllers/metadata/test_enrichment.py:281`](https://github.com/music-assistant/server/blob/28db4431389eda11d66829426fa4ba00e23e206e/tests/controllers/metadata/test_enrichment.py#L281) Original test rewritten instead of adding a new one; local-file test input changed. **confirmed**: Diff renames/rewrites the test and changes the local-file test input; already raised by OzGav.; minor [`music_assistant/controllers/metadata/controller.py:547`](https://github.com/music-assistant/server/blob/28db4431389eda11d66829426fa4ba00e23e206e/music_assistant/controllers/metadata/controller.py#L547) _select_track_lyrics placed mid-class instead of at the bottom. **confirmed**: Server CLAUDE.md 'private methods at the bottom' applies; already raised by OzGav.

**Blast radius:** _get_track_lyrics is only called by the metadata/get_track_lyrics API command (controller.py:482); behaviour change: non-final plain lyrics now trigger further provider lookups. LRCLIB get_track_metadata (lrclib/__init__.py:83) now also runs for tracks with plain lyrics, which changes enrichment (_update_track_metadata) results for local-file tracks (already raised). No other callers affected.

Minors, ready to post:

```
Small one: `_select_track_lyrics` returns a bool that is always `bool(result[1])`, so it could return just the `(lyrics, lrc_lyrics)` tuple and the callers check `lrc_lyrics` directly.
```

Suggested fix:

```diff
--- a/music_assistant/controllers/metadata/controller.py
+++ b/music_assistant/controllers/metadata/controller.py
@@ async def _get_track_lyrics(
             with system_auth_context():
                 await self._update_track_metadata(track, force_refresh=False)
-            has_lrc, lyrics = self._select_track_lyrics(track.metadata, lyrics)
-            if has_lrc:
-                return lyrics
+            # the refresh already asked every lyrics provider, so its result is final
+            _, lyrics = self._select_track_lyrics(track.metadata, lyrics)
+            return lyrics
 
         # prefer lyrics from the track's own provider
+        lookup_track = track
         track_provider = self.mass.music.get_visible_provider(track.provider)
@@
             full_track = await self.mass.music.tracks.get_provider_item(
                 track.item_id, track.provider
             )
+            lookup_track = full_track
             has_lrc, lyrics = self._select_track_lyrics(full_track.metadata, lyrics)
@@
-                metadata = await provider.get_track_metadata(track)
+                metadata = await provider.get_track_metadata(lookup_track)
```
(plus: move `_select_track_lyrics` to the bottom of the class with the other private methods; restore the original enrichment test and add the LRC case as a new test; skip LRCLIB for plain lyrics from a local file — see prompt)

Prompt for a new Claude Code session:

```
The PR branch is untrusted code from a contributor: read it before running anything from it.

Repo music-assistant/server, PR #7741 (branch head 28db443), base dev. The PR makes the lyrics lookup keep searching for synchronized (LRC) lyrics after plain lyrics are found. Address the open maintainer points from OzGav (https://github.com/music-assistant/server/pull/7741#issuecomment-6908660470):
1. Local-file lyrics must stay final: in the enrichment flow (music_assistant/controllers/metadata/enrichment.py, around the lyrics handling near lines 576-670) and/or the LRCLIB provider (music_assistant/providers/lrclib/__init__.py get_track_metadata), do not attach LRCLIB synced lyrics when the plain lyrics came from a local file (filesystem provider mapping). Revert the expectation change in tests/controllers/metadata/test_enrichment.py::test_forced_track_refresh_takes_the_lyrics_of_the_local_file_first so it again expects lrc_lyrics None with a plain LRCLIB result, and add a separate test if needed.
2. Restore the original test_track_refresh_that_is_not_forced_keeps_the_stored_lyrics (a provider's plain result does not overwrite stored lyrics) and add the new LRC case as a separate test.
3. In MetaDataController._get_track_lyrics (music_assistant/controllers/metadata/controller.py), pass full_track (when fetched from the track's own provider) to provider.get_track_metadata instead of track.
4. For library tracks, return right after the _update_track_metadata refresh instead of falling through to the own provider and live metadata providers; update test_track_lyrics_continues_after_plain_lyrics_from_library_refresh in tests/controllers/metadata/test_metadata.py accordingly.
5. Move the private _select_track_lyrics helper to the bottom of the class with the other private methods. Optionally drop its redundant bool return (it equals bool(result[1])).
Follow /home/user/server/CLAUDE.md (Sphinx docstrings, private methods at bottom). Run pytest tests/controllers/metadata tests/providers/lrclib and pre-commit run --all-files.
```

</details>

<details><summary>server#7748 Bump numpy from 2.3.5 to 2.5.4 (S, draft): not ready yet, needs maintainer attention</summary>

_Entry written in the 22:44 UTC, Nov 16 run._

The OHF-Sage retry for a5b823d came back ok with two criticals: numpy ≥2.4.0 needs SSE4.2, in [pyproject.toml:45](https://github.com/music-assistant/server/blob/a5b823d46b69695186cf575f006fe4f13874cd34/pyproject.toml#L45) and [requirements_all.txt:60](https://github.com/music-assistant/server/blob/a5b823d46b69695186cf575f006fe4f13874cd34/requirements_all.txt#L60). Both are confirmed and are the same point as GPT's and the [CRITICAL] already posted, so they count once and nothing new was posted. A maintainer should close it, or have dependabot ignore numpy ≥2.4.

---

**Note from the 13:46 UTC, Nov 16 run** — [server#7748](https://github.com/music-assistant/server/pull/7748) Bump numpy from 2.3.5 to 2.5.4 (S, not ready yet)

numpy 2.3.5 → 2.5.4 crosses the deliberate 2.4.0 pin (SSE4.2 baseline breaks older CPUs); lint and tests fail. Posted [CRITICAL]. A maintainer should close it or ignore numpy ≥2.4 in dependabot.

**Human reviews:** none. **Posted:** [COMMENT](https://github.com/music-assistant/server/pull/7748#pullrequestreview-5921181619). **Lockfile:** only the bumped package changes; registry is PyPI.

**GPT:** ok, critical **confirmed** (same as Claude). **OHF-Sage:** no result (Write step failed).

</details>

<details><summary>[server#7749](https://github.com/music-assistant/server/pull/7749) Bump huggingface-hub from 1.30.0 to 2.4.0 (S, not ready yet)</summary>

_Entry written in the 13:46 UTC, Nov 16 run._

huggingface-hub 1.30.0 → 2.4.0 (major) in sonic_analysis/sonic_similarity; transformers 5.14.1 requires hub <2.0; CI fails. Posted [CRITICAL]. Major bump: for a human.

**Human reviews:** none. **Posted:** [COMMENT](https://github.com/music-assistant/server/pull/7749#pullrequestreview-5921182107). **Lockfile:** only the bumped package changes; registry is PyPI.

**GPT:** ok, critical **confirmed** (same as Claude; PyPI metadata: transformers 5.14.1 requires `huggingface-hub<2.0,>=1.5.0`). **OHF-Sage:** ok, none.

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

<details><summary><a href="https://github.com/music-assistant/server/pull/7773">server#7773</a> Forget a Sendspin device's pairing when its player is removed (M, almost ready, needs maintainer attention)</summary>

_Entry written in the 14:45 UTC, Nov 17 run._ New head bdd4446a is only a merge of dev; the PR diff is byte-identical to df271f66, and none of the merged dev commits touch its files, so the findings below were re-verified and still hold. Up to date with dev.

Adds PlayerProvider.on_protocol_removed(protocol_id), called by _remove_player for every protocol record it deletes and (since df271f66) for session-only protocols the controller held and did not find again. Sendspin overrides it to drop the device's pairing (unpairing in-band when connected) and guest approval. Sendspin also tracks announced clients so a removed device that reconnects gets a new player, and skips ClientUpdatedEvent for a client without a protocol. The 09:54Z [PROBLEM] (session-only players) is fixed at lifecycle.py:885 with a test in test_attach_detach.py:630; Bot-MArley's 10:45Z review on df271f66 already confirmed this. No new critical/problem findings; one earlier minor (DEVELOPMENT.md) is still open.

**Human reviews:**
- maximmaxim345 (author, replies only)
- MarvinSchenkel (recheck request only, no review)
- addressed points: 2

**Feedback on the PR:** https://github.com/music-assistant/server/pull/7773#pullrequestreview-5940674659 (triage, head bdd4446a: dev merge only, nothing new to request). Earlier: [responder review on df271f66](https://github.com/music-assistant/server/pull/7773#pullrequestreview-5937003535).

**Hardware test:** {"value": "not confirmed", "url": "https://github.com/music-assistant/server/pull/7773", "device": "sendspin-cpp-cli (software client) against a local server", "author_said": "PR body: 'Tested with sendspin-cpp-cli against a local server: removing its player while it was connected, and while it was offline across a server restart, both dropped the pairing, and it came back as a new player that needs pairing.' No physical Sendspin device named. Reported as-is; maintainers decide whether a real software client counts.", "bot_already_asked": false}

**Question:** hardware: does sendspin-cpp-cli (software client) count? bot did not ask (Team PR, carried question)

**Team only — per model:**

*Claude:*
- **minor** `DEVELOPMENT.md:254` The provider contract in DEVELOPMENT.md still says only that on_remove() reaches a protocol whose object the provider holds; it doesn't mention the new PlayerProvider.on_protocol_removed() for devices the provider holds no object for (controllers/players/README.md and the on_remove docstring were updated, DEVELOPMENT.md was not).

*GPT* (ok, head bdd4446a):
- no findings

*OHF-Sage* (ok, head bdd4446a): no findings this time. Its minor on df271f66 still applies (kept for reference):
- **minor** `tests/providers/sendspin/test_discover_players.py:77` The private test helper `_connect` has a multi-line docstring with a full `:param:` list. Under the project's docstring rules, private helpers get a one-line docstring. — confirmed: minor, the private test helper `_connect` has a multi-line docstring; not posted

**Blast radius:** Safe: PlayerProvider.on_protocol_removed is a no-op by default (music_assistant/models/player_provider.py:104) and Sendspin is the only override (music_assistant/providers/sendspin/provider.py:1056); the controller calls it after config deletion inside per-provider try/except (music_assistant/controllers/players/lifecycle.py:891-898), so no existing provider's removal behavior changes.

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/7792">server#7792</a> Fix Sendspin failing to start when port 8927 is taken (M, ready to merge)</summary>

_Entry written in the 16:45 UTC, Nov 16 run._

Sendspin falls back to a free port from 8929 up when 8927 is taken instead of failing to load; all internal URL builders (web player proxy, remote access gateway, Cast bridge, demo clients) read the provider's actual port. No critical/problem; GPT clean, Sage 1 minor (proxy polls ~5 s when Sendspin is not loaded, already noted by the responder). Team author, core files, so not auto-approvable. Waits for a maintainer to merge. Behind dev by 5, merges cleanly.

**Human reviews:** none. No open points. Addressed: 0.

**Posted:** [COMMENT](https://github.com/music-assistant/server/pull/7792#pullrequestreview-5922772974) on ffa9ec8 (by responder).

**Responder (latest, 2026-11-16T15:40:53Z):** review: Reviewed on request (M, 221+/63-, merges cleanly onto dev, not behind, CI green). No critical or problem findings; posted a COMMENT review saying it looks good and waits for a maintainer to merge. GPT ok with no findings; OHF-Sage ok with one minor (sendspin_proxy.py:110 now polls ~5 s for the provider before failing when Sendspin isn't loaded): left as minor, since the wait also covers a provider still loading at startup. Team-member PR; author says they tested with two servers on one host (web player and demo Sendspin clients). Not eligible for auto-approval (changes core files and the sendspin provider). Schema constants unchanged.

**Claude:** no findings.

**GPT:** ok, 0 findings. 

**OHF-Sage:** ok, 1 findings (each checked; see Claude review / summary for verdicts). minor music_assistant/controllers/webserver/sendspin_proxy.py:110 The retry loop that only covered transient connection errors now also polls with growing sleeps until the Sendspin provider is registered. When the provider has failed to load, every web player connection waits about 5 seconds before it fails. It would be simpler to close right away when no Sendspin

**Blast radius:** Removed: music_assistant.constants.SENDSPIN_SERVER_PORT and gateway.DEFAULT_SENDSPIN_URL. A grep of the merged tree finds no remaining references outside the files this PR updates. Changed: WebserverController.internal_sendspin_url is now str | None. Its only callers are sendspin_proxy.py:110, which retries while the URL is None, and remote_access/__init__.py:241, which passes it as a lambda that gateway._bridge_sendspin checks for None at gateway.py:1002-1006 and then closes the channel the same way a failed dial does. WebRTCGateway's sendspin_url parameter is now sendspin_url_callback, and its only constructor call is remote_access/__init__.py:241. This is safe mainly because server_port is set in SendspinProvider.__init__ and finalized in handle_async_init (provider.py:436 and 515-533), before the provider is registered. The listener binds that same value in loaded_in_mass (provider.py:1240), so every URL built after registration names the port actually bound. A provider reload unloads the old instance first (mass.py:1639, _load_provider calls unload_provider), so a reload does not see its own old listener and move the port.

**Unproven:** aiosendspin's start_server announces the port it was given over mDNS. The PR depends on this so clients can find a server on the fallback port. It is an external library, so I did not check it here; the author's test with two servers suggests it works. | Hardware clients or apps set up by hand with ws://<ip>:8927/sendspin will not reach a server that fell back to another port. Before this PR that server would have had no Sendspin at all, so this is no worse than before.

**Hardware test:** not needed

</details>

<details><summary>server#7811 Don't quit Cast sessions that Music Assistant didn't start (M): almost ready, maintainer to decide</summary>

_Entry written in the 03:44 UTC, Nov 17 run._

Chromecast now quits the receiver app only after playback that MA started. 38d7427 changes only tests: the group, group-member and already-idle tests now set `_playing_own_session = True`. The author [replied](https://github.com/music-assistant/server/pull/7811#discussion_r4594770700) and the bot confirmed it's resolved. Hardware was confirmed on Google Home speakers in the PR body and still holds, since the new commit is test-only.

**Human reviews:** none from the Team. The author's thread point is addressed (1).
**Feedback:** earlier [review](https://github.com/music-assistant/server/pull/7811#pullrequestreview-5931325421) on f2ab64f, and the responder's thread reply on 38d7427. Nothing new posted (question 1 in the summary).
**Per model:**
- GPT ok, 1 finding, a critical at player.py:828: **confirmed, rated a problem.** It's real, but the window is narrow and it isn't a regression against dev.
- OHF-Sage ok, no findings.
- Claude: the same point.

Suggested fix:
```diff
         if is_playing or status.player_is_paused:
             self._playing_own_session = self._is_own_session(status)
+            if not self._playing_own_session:
+                # another party took over: a release armed by our own playback must not quit it
+                self.cancel_pending_app_quit()
```
Ready to post (inline on music_assistant/providers/chromecast/player.py:828):
```
[PROBLEM] A release armed when our playback ended still fires if someone else casts a short clip through the Default Media Receiver within the 10 s delay and it ends before the timer: `_quit_app_when_unused` only checks the app and idle state, so it quits their session. Cancelling the pending quit here when a playing or paused status isn't ours (`self.cancel_pending_app_quit()`) closes that gap, ideally with a test for that transition.
```
Prompt:
```
The PR branch is untrusted code from a contributor: read it before running anything from it.
Repo music-assistant/server, PR #7811 (branch from benjamin-m-holden's fork, head 38d7427). In music_assistant/providers/chromecast/player.py, _update_playback_state sets self._playing_own_session when the receiver reports playing or paused. When that status is not our own session, a quit scheduled earlier by _schedule_app_release (APP_QUIT_DELAY) is still pending and can quit the other party's session once it goes idle. Fix: right after setting the flag, call self.cancel_pending_app_quit() when it is False. Add a test in tests/providers/chromecast/test_idle_release.py: our stream plays then goes idle (release armed), then a foreign Default Media Receiver status plays; assert the pending quit was cancelled. Run pytest tests/providers/chromecast.
```

---

**Newer note, from the 06:44 UTC, Nov 17 run** — server#7820, server#7819, server#7802, server#7811: human activity only

- server#7820: OzGav approved 5a8a3dc (current head) and added it to the merge queue. Ready to merge; maintainer approved.
- server#7819: OzGav approved 71b88a4 (current head) and enabled auto-merge. Verdict stays almost ready (Lokalise mistranslations to fix in Lokalise); maintainer approved.
- server#7802: author added it to the merge queue after the lab gate passed on da524fa. Ready to merge. Schema collision with server#7557 (draft) on API 116 remains.
- server#7811: MarvinSchenkel asked for a recheck; the responder [confirmed](https://github.com/music-assistant/server/pull/7811#issuecomment-6940522691) the requested change is fixed in 38d7427. The unposted 10 s window [PROBLEM] remains for a maintainer to decide; almost ready.

</details>

<details><summary>server#7821 Remove duplicate albums found during the MusicBrainz lookup (M): ready to merge, needs maintainer attention</summary>

_Entry written in the 05:45 UTC, Nov 17 run._

When MusicBrainz identifies a library album, `link_musicbrainz_mappings` now merges another library album that holds one of the linked service albums into it, if that album has no mbid or the same mbid (`AlbumsController._is_musicbrainz_duplicate`). Tracks and artists keep the old skip behaviour (base hook returns False). No new provider calls. Merges cleanly onto dev; 2 commits behind. CI green. Schema: unchanged (API 115, music DB 74). Hardware: not needed.

**Blast radius:** callers enrichment.py:934 and base.py:2537 checked. Safe because `AlbumsController._update_library_item` merges the later write-back into the re-read row (albums.py:916-963), so the merged holder's data isn't overwritten; a holder deleted earlier in a batch raises `MediaNotFoundError`, which is caught (enrichment.py:946, controller.py:753). Unproven: after a merge the album holds both track sets until duplicate-track reconciliation runs, same as any existing album merge.
**Human reviews:** none besides the author's replies to the automated review. **Feedback:** [review](https://github.com/music-assistant/server/pull/7821#pullrequestreview-5933628393) (looks good). Not auto-approved: changes core code.
**Per model (team only):**
- Claude: no critical/problem. Minors:
  - [albums.py:1207](https://github.com/music-assistant/server/pull/7821/files): `holder.mbid in (None, db_item.mbid)` treats an unidentified album as the same release. When `db_item.mbid` came from the name-search fallback (providers/musicbrainz/provider.py:232-233), a different, not-yet-enriched album could be merged wholesale (tracks, favorites, play counts). Strict equality still converges one pass later.
  - [test_musicbrainz_linking.py:284](https://github.com/music-assistant/server/pull/7821/files): no case for an album without mbid never merging, and none for the `date_added` fix in ed7eb7e.
  - [base.py:2480](https://github.com/music-assistant/server/pull/7821/files): private `_is_musicbrainz_duplicate` has a multi-line docstring with `:param:` list (also Sage).
  - [albums.py:1206](https://github.com/music-assistant/server/pull/7821/files): the inline comment is hard to follow.
- Copilot (on 40780af1, already raised): 4 [CRITICAL] threads. Race outside the lock: not valid (a concurrent merge just raises `MediaNotFoundError`). Moved tracks miss linking this pass: partly valid, but every album merge behaves this way. Stale `date_added`: fixed in ed7eb7e. Sibling instances: rare, nothing wrong is written. Author replied to all four; threads unresolved.
- GPT: ok, 1 critical (base.py:2495, sibling-instance holders not checked): **rejected**: same as Copilot's 4th point, already answered; it misses a merge rather than doing anything wrong.
- OHF-Sage: ok, 1 minor (base.py:2480 docstring, unclear comment): **confirmed**, minor.

Ready-to-post minor comment:
```
Two small things, both optional: an album without a MusicBrainz id is merged as if it were the same release (albums.py:1207). Comparing `holder.mbid == db_item.mbid` strictly would avoid merging a different, not yet identified album, and the next pass still merges real duplicates once they're identified. It would also be nice to cover "no mbid never merges" and the `date_added` fix in the tests.
```

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/7831">server#7831</a> Log ISRCs that MusicBrainz lacks for an album (M (116+19=135), ready to merge, needs maintainer attention)</summary>

_Entry written in the 14:45 UTC, Nov 17 run._ New head 0577b6fd is another merge of dev; the PR diff is byte-identical and no merged dev commit touches its files, so the findings below were re-verified. CI is now fully green. Behind dev by 2.

Adds a debug log during MusicBrainz release linking with a MagicISRC link listing the library ISRCs that the matched MB recordings lack (numbered across mediums, one per position), and makes both that hint and the existing length-mismatch hint log once per release via log_once. Refactors _recordings_in_order to return release tracks so the cross-medium track number is known. Copilot's [CRITICAL] (mismatched mbid in the positional fallback) is fixed at head by the `db_track.mbid in (None, recording.id)` guard. Clean, small, well-tested; only minor nits. CI: green on 0577b6fd.

**Human reviews:**
- copilot-pull-request-reviewer[bot]: COMMENTED on 27c210bf
- addressed points: 0

**Feedback on the PR:** https://github.com/music-assistant/server/pull/7831#pullrequestreview-5940672891 (triage, head 0577b6fd: looks good, nothing to request, checks green). Earlier: [review on be1202ec](https://github.com/music-assistant/server/pull/7831#pullrequestreview-5939687195), [review on bc987430](https://github.com/music-assistant/server/pull/7831#pullrequestreview-5937888300).

**Hardware test:** not needed

**Team only — per model:**

*Claude:*
- **minor** `music_assistant/controllers/music/media/albums.py:1242` No test for the mbid guard on the ISRC hint: The new test doesn't cover a library track with a different recording id reaching the positional fallback, which is the case this guard exists for.
- **minor** `music_assistant/controllers/music/media/albums.py:1213` Private method docstring grew to multiple lines: The private _link_tracks_to_release docstring was one line; the added paragraph describes internal logging behaviour rather than what a caller needs.

*GPT* (ok, head 0577b6fd): minor (private docstring grew), confirmed, same as ours

*OHF-Sage* (ok, head 0577b6fd): minor, same docstring point, confirmed and counted once; minor, no test that the length-mismatch hint logs once per release ([test_musicbrainz_linking.py:516](https://github.com/music-assistant/server/blob/0577b6fdca13fbf4653aa651c7fa1bd695467686/tests/controllers/music/test_musicbrainz_linking.py#L516)), confirmed as minor, not posted

Ready-to-post minors:
```
music_assistant/controllers/music/media/albums.py:1242 No test for the mbid guard on the ISRC hint: The new test doesn't cover a library track with a different recording id reaching the positional fallback, which is the case this guard exists for. Suggested fix: Add a case to test_release_tracks_log_the_isrcs_musicbrainz_lacks_once where a track's mbid differs from the release recording and assert its ISRC is not in the link.
```
```
music_assistant/controllers/music/media/albums.py:1213 Private method docstring grew to multiple lines: The private _link_tracks_to_release docstring was one line; the added paragraph describes internal logging behaviour rather than what a caller needs. Suggested fix: Keep the one-line docstring and drop the second sentence.
```

**Blast radius:** Shared code (controllers/music/media/albums.py) but changes are private: _recordings_in_order renamed to _release_tracks_in_order and now returns MusicBrainzTrack; its only caller is _link_tracks_to_release (albums.py:1228), which reads .recording from it. Length-mismatch hint now logs once per release+domain per process instead of every run (log_once checks isEnabledFor first, helpers/logging.py:111, so enabling debug later still logs). No API, DB or model changes. Release lookups include isrcs (providers/musicbrainz/provider.py:495-496), so recordings' isrcs are populated and the 'missing' set is not inflated. Controller already imported from providers.musicbrainz, so the new constants imp

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/7833">server#7833</a> Bypass the MusicBrainz cache when refreshing a library item (M (195+2=197), ready to merge, needs maintainer attention)</summary>

_Entry written in the 14:45 UTC, Nov 17 run._ New head d29ebd59 is only a merge of dev; the PR diff is byte-identical to a7daf06a and no merged dev commit touches its files or the cache, metadata or MusicBrainz code, so the findings below were re-verified. CI green.

**Summary:** A manual `music/refresh_item` now reads MusicBrainz past its 30-day cache.
- `refresh_musicbrainz()` sets a ContextVar, and `_refresh_when_asked` on `MusicBrainzAPIClient.get_data` wraps only that call in `handle_refresh(True)`.
- Other providers keep their caches, the throttler still applies (cache, then `throttle_with_retries`), and the fresh answer is written back.
- Lookups per refresh are capped by the MB constants, so the load doesn't grow with the catalogue. `get_url_data` and `get_browse_data` are not bypassed, as the body says.
- Not eligible for auto-approval, because it touches `controllers/music/controller.py`.

**Blast radius:** only `refresh_item`'s `update_metadata` call is wrapped (controller.py:2014). The only production caller is the `music/refresh_item` command (controller.py:1900). It is safe because the flag only affects `get_data` (api_client.py:72), which stays throttled, and the ContextVar is reset in `finally` (api_client.py:36-39).

**Schema:** no change. **Hardware test:** not needed. **Behind dev** by 2.

**Human reviews:** no human review points. OzGav's only review is a `@copilot review` request on an earlier head. 0 addressed.

**Feedback on the PR:** https://github.com/music-assistant/server/pull/7833#pullrequestreview-5940672285 (looks good, head d29ebd59). Earlier: [review on a7daf06a](https://github.com/music-assistant/server/pull/7833#pullrequestreview-5938719969).

**Per model (team only):**
- Claude: 3 minors.
  - [api_client.py:43](https://github.com/music-assistant/server/blob/a7daf06a6a60c2f2102ba1382498ee1c0b93464d/music_assistant/providers/musicbrainz/api_client.py#L43): the private decorator's docstring explains internals.
  - [controller.py:192](https://github.com/music-assistant/server/blob/a7daf06a6a60c2f2102ba1382498ee1c0b93464d/music_assistant/controllers/music/controller.py#L192): the core music controller imports the MusicBrainz provider.
  - [test_refresh_item.py:21](https://github.com/music-assistant/server/blob/d29ebd59b540cbeb0281ec22785944a17d641b9c/tests/controllers/music/test_refresh_item.py#L21): the test helpers have dead options.
- GPT (ok, head d29ebd59): 1 minor, the same docstring point. Confirmed.
- OHF-Sage (ok, head d29ebd59):
  - The [PROBLEM] that the core controller imports a provider is **downgraded to minor**. Controllers already import providers by name (metadata/enrichment.py:55 imports MusicBrainz, config/players.py:94 and webserver/auth.py:82 import others), and the effect is fully scoped.
  - The docstring minor is confirmed, and it is the same as ours.

Ready-to-post minor comment:
```
Two small optional things: the docstring of the private `_refresh_when_asked` could be a single line, with the reasoning in a short inline comment above `handle_refresh`; and entering `refresh_musicbrainz()` inside `MetadataController.update_metadata` when `force_refresh` is set would keep the MusicBrainz knowledge in the metadata controller (which already imports it) instead of the music controller.
```
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/7845">server#7845</a> Match album tracks to MusicBrainz by release length and ISRC (S, behind dev, ready to merge, needs maintainer attention)</summary>

_Entry written in the 15:45 UTC, Nov 17 run._

When linking library album tracks to a MusicBrainz release by disc/track position, the check now uses the length the track has on that release (falling back to the recording's) via `_lengths_agree`, and accepts a shared ISRC when the titles differ (movement-only titles on streaming services). `_recordings_in_order` now returns `MusicBrainzTrack`. No new MusicBrainz requests: the release is already fetched with +recordings+isrcs (providers/musicbrainz/provider.py:496). Two new tests, no existing test changed. Ready to merge; not auto-approvable (core code), a maintainer merges.

**Human reviews:** none. Copilot reviewed 9dc71e1 with no issues. Open points: none.

**Feedback on the PR:** https://github.com/music-assistant/server/pull/7845#pullrequestreview-5941756553

**Hardware test:** not needed.

**Team only — per model:**
- *Claude:* minor, albums.py:1232: `_recordings_in_order`'s name and docstring still say "recording" but it returns the release track.
- *GPT* (ok, head 9dc71e1): no findings.
- *OHF-Sage* (ok, head 9dc71e1): problem, albums.py:1924, ISRC-only match accepted when a length is unknown — **rejected**: the match is already anchored by disc/track position on a barcode-resolved release, and the existing ISRC path in the same file (`_durations_agree`, albums.py:1987-1991) also lets an unknown duration pass. Minor (docstring, albums.py:1232) — confirmed, same as Claude's.

**Blast radius:** all changed symbols are private with single callers in albums.py (1214, 1219). Unknown length still passes as before. Schema: API 117, music DB 74 unchanged.

**Minors (not posted), ready to post:**

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Small one: `_recordings_in_order` now returns the release track per library track, but its name and docstring still say recording (albums.py:1232). Maybe rename it to `_release_tracks_in_order` and update the docstring.
```

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/7847">server#7847</a> Keep the queue's position where an announcement parks it (L, first-time contributor, behind dev, open maintainer point, almost ready, waiting for author)</summary>

_Entry written in the 09:45 UTC, Nov 18 run (head 9f4ee1a); updated in the 15:45 UTC and 16:45 UTC, Nov 18 runs (head d6b09d3)._

**16:45 run:** comments only. MarvinSchenkel asked for a recheck; the [responder](https://github.com/music-assistant/server/pull/7847#issuecomment-6984349751) (16:16Z) confirmed d6b09d3 only merges dev, the announcement check is still in place and nothing from our review is open. OzGav's docstring point is still open and waits on the author, so the verdict stays almost ready, waiting for author.

**15:45 run: new head d6b09d3 only merges dev again** (19 dev commits; the PR's own diff is identical apart from line offsets). Merges cleanly, 2 behind dev. Second opinions on d6b09d3, both ok: *GPT* critical "an announcement that ends within the 1 s next/previous debounce leaves `starts_player=True`, so switched-off group members are powered on" (controller.py:3373) **rejected as critical, kept minor**: it needs a skip in the last second of a clip, and the queue resumes playing anyway; minor private docstrings confirmed (= OzGav's point). *OHF-Sage* problem "parking writes fake `prev_state` values, a fragile workaround" (controller.py:2843) **rejected**: the parking design was reviewed on earlier heads and has no concrete failure; its 4 minors (duplicate announcement check, reworded comments, private docstrings, oversized test module) confirmed, same as before. No new critical/problem, so nothing posted on this head. OzGav's docstring point is still open.

**New head 9f4ee1a merges dev and fixes the conflict.** The PR's own diff is otherwise identical to c8466f4: the `ATTR_ANNOUNCEMENT_IN_PROGRESS` check now sits in dev's rewritten power-on block of `handle_play_action` ([helpers.py:193](https://github.com/music-assistant/server/blob/9f4ee1a3cf73f4230ae8285ff84de6b2f618fc4e/music_assistant/controllers/player_queues/helpers.py#L193)). Dev's new `_drop_pending_step` runs before that block for a seek too, which is dev's own behavior, not the PR's. Merges cleanly, 2 commits behind dev, CI green. No schema changes.

Parks the queue as PAUSED at its resume position while an announcement plays, so the position survives the clip. **c8466f4 fixes our earlier [PROBLEM]:** the power-on check now sits in `handle_play_action` as part of `starts_unless_playing` (only `seek` and `_apply_pending_skip` use it, helpers.py:179-184) and in `_move_to_index` for next/previous (controller.py:3164-3170); a seek-during-announcement test was added. No critical/problem left; almost ready only because OzGav's point is open.

**Human reviews:**
- OzGav (Team), [comment](https://github.com/music-assistant/server/pull/7847#issuecomment-6952599329): docstrings should say what a caller needs and comments be short. **Open, waits on the author:** `_park_for_announcement` (controller.py:2783-2790) still says "Only the stop an announcement asks for gets here.", and both new private helpers have multi-line docstrings with `:param:` lists.
- Addressed: 1 (our seek/skip power-on [PROBLEM], confirmed resolved by the responder).

**Feedback on the PR:** earlier review https://github.com/music-assistant/server/pull/7847#pullrequestreview-5941799972 (dc887b9). **Responder (09:16Z, recheck asked by acuntex):** [conflict resolved, nothing from the earlier review open](https://github.com/music-assistant/server/pull/7847#issuecomment-6974197811), on 9f4ee1a. This run found nothing new to request, so that recheck stands as the feedback for this head and nothing more was posted.

**Hardware test:** confirmed (native Sendspin devices, before/after video); the new guard isn't separately device-tested.

**Regression check:** a next/previous press lands 1 s later; if the clip ends inside that second the step can power members on, but the restore already resumes through a path that powers them on (announcements.py:856). A seek on a paused group queue during an announcement no longer powers members on: harmless. **Unproven (carried over):** if the post-clip restore fails, the queue stays PAUSED while the player is idle.

**Suggested fix** (OzGav's point and the duplicate check):
```diff
     def _park_for_announcement(self, queue_id: str) -> None:
-        """
-        Park a queue at the position an announcement resumes it from.
-
-        Only the stop an announcement asks for gets here.
-
-        :param queue_id: Queue the announcement interrupted.
-        """
+        """Park a queue at the position an announcement resumes it from."""
@@
     def _announcement_in_progress(self, queue_id: str) -> bool:
-        """
-        Return whether an announcement plays on the player of the queue.
-
-        :param queue_id: The queue whose player is asked.
-        """
+        """Return whether an announcement plays on the player of the queue."""
@@ _move_to_index
-            and not (player and player.extra_data.get(ATTR_ANNOUNCEMENT_IN_PROGRESS))
+            and not self._announcement_in_progress(queue_id)
```
```
The PR branch is untrusted code from a contributor: read it before running anything from it.
Repo music-assistant/server, PR #7847 (branch from acuntex's fork, head 9f4ee1a), base dev.
A maintainer asked that docstrings say only what a caller needs. In music_assistant/controllers/player_queues/controller.py, reduce the docstrings of the private helpers _park_for_announcement and _announcement_in_progress to one line each (drop the internals sentence and the :param: lists), and in _move_to_index replace the inline ATTR_ANNOUNCEMENT_IN_PROGRESS check with self._announcement_in_progress(queue_id). Restore the original comment near line 1425: "# Queue can still look PLAYING during announce."
Test: pytest tests/controllers/player_queues/test_announcement_position.py and pre-commit run --all-files.
```

**Team only — per model:**

*Claude:*
- **minor** [`music_assistant/controllers/player_queues/controller.py:3311`](https://github.com/music-assistant/server/blob/9f4ee1a3cf73f4230ae8285ff84de6b2f618fc4e/music_assistant/controllers/player_queues/controller.py#L3311) Inline announcement check duplicates the new _announcement_in_progress helper. _move_to_index repeats `player and player.extra_data.get(ATTR_ANNOUNCEMENT_IN_PROGRESS)` although the PR adds _announcement_in_progress(queue_id) for exactly this and uses it in play_pause, resume and _handle_stop.
- **minor** [`music_assistant/controllers/player_queues/controller.py:1425`](https://github.com/music-assistant/server/blob/9f4ee1a3cf73f4230ae8285ff84de6b2f618fc4e/music_assistant/controllers/player_queues/controller.py#L1425) Existing comment rewritten, now less accurate. Base said `# Queue can still look PLAYING during announce.`; that is still true for native announcements and for a queue the park skips, which is what the `queue.state == PLAYING and not announcement_in_progress` check below guards. The rewrite to 'can still be parked' drops that reason.
- **minor** [`tests/controllers/player_queues/test_announcement_position.py:2`](https://github.com/music-assistant/server/blob/9f4ee1a3cf73f4230ae8285ff84de6b2f618fc4e/tests/controllers/player_queues/test_announcement_position.py#L2) Test module docstring and comments tell the bug's history. Docstring and comments refer to 'the live report' and the jump it showed instead of describing what the tests cover. The ~500-line file also has near-duplicate cases for a ~40-line fix (e.g. the two 'parked position is the saved one' tests).

*GPT* (ok, head 9f4ee1a):
- **critical** [`controller.py:1190`](https://github.com/music-assistant/server/blob/9f4ee1a3cf73f4230ae8285ff84de6b2f618fc4e/music_assistant/controllers/player_queues/controller.py#L1190) play/pause during an announcement on a queue that was already paused or idle now pauses instead of starting playback — **rejected**: deliberate and commented ("a press during an announcement pauses the clip"); before the PR the press started the queue on top of the clip, and the clip's restore puts the queue back as it was.
- **minor** private docstrings with parameter lists — **confirmed** (OzGav's point).

*OHF-Sage* (ok, head 9f4ee1a): duplicate announcement check (`controller.py:3311`), private docstrings (`:2783`, OzGav's point), oversized overlapping test module — all **confirmed** as minor, the same as on c8466f4.

<details><summary>Earlier second opinions (c8466f4)</summary>

*GPT* (ok, head c8466f4):
- **critical** `controller.py:3101` next/previous waiting on the playback lock past the clip end powers members on — **rejected**: the restore after the clip powers them on anyway (announcements.py:856).
- **minor** private docstrings — **confirmed** (OzGav's point).

*OHF-Sage* (ok, head c8466f4):
- **minor** `controller.py:3100` duplicate announcement check — **confirmed** (same as ours).
- **minor** `controller.py:2611` private docstrings — **confirmed** (OzGav's point).
- **minor** `controller.py:2629` hand-edits `prev_state` — **rejected**: deliberate so the PAUSED state publishes, covered by tests.
- **minor** `controller.py:2569` vague comments — **confirmed** (OzGav's point).

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/7848">server#7848</a> Apply provider filters before deduplicating search targets (S, first-time contributor, behind dev, open maintainer point, almost ready, needs maintainer attention)</summary>

_Entry written in the 16:45 UTC, Nov 17 run (human reviews and status only; the review is from the 15:45 run)._

When `providers=` is given, music/search now filters the visible, available providers by the requested instance ids/domains first and only then keeps one account per streaming domain, so an explicitly requested second account is no longer dropped. Global search (`providers=None`) picks the same targets. The test edits only remove mocks of `get_unique_providers`, which search no longer calls. Code is fine; it waits on OzGav's request to rewrite the AI-generated description.

**Human reviews:**
- OzGav (Team), [comment](https://github.com/music-assistant/server/pull/7848#issuecomment-6952483666): rewrite the description in your own words and fill the template. **Author rewrote the description in their own words at ~16:20Z; waits on OzGav to accept.**
- Copilot (addressed: the author answered "Done" and trimmed the description): trim the description to the template ([thread](https://github.com/music-assistant/server/pull/7848#discussion_r4601674664)).

**Feedback on the PR:** https://github.com/music-assistant/server/pull/7848#pullrequestreview-5941768114 (no new requested changes)

**Hardware test:** not needed.

**Team only — per model:**
- *Claude:* minor, controller.py:723-746: the per-domain collapse copies `get_unique_providers` (2585) and the requested-filter predicate is written twice; the plugin `prov.available` check is redundant.
- *GPT* (ok, head 2f4fc9b): no findings.
- *OHF-Sage* (ok, head 2f4fc9b): minor, reuse `get_active_provider_instances`/`get_unique_providers` — confirmed (same as Claude's).

**Blast radius:** only `MusicController.search` target selection (controller.py:704-747); `get_unique_providers` untouched, so its callers (radio, audiobooks, tracks, albums, podcasts, artists, mass.py) are unaffected; providers=None callers get the same targets.

**Minors (not posted), ready to post:**
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Small one: the one-account-per-service loop in search (controller.py:723-732) repeats what get_unique_providers already does, and the "requested instance or domain" check is written twice. Could this filter first and then reuse get_unique_providers?
```

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/7849">server#7849</a> Allow source-sharing clients to request guest recipients (S, first-time contributor, behind dev, open maintainer point, almost ready, needs maintainer attention)</summary>

_Entry written in the 16:45 UTC, Nov 17 run (human reviews and status only; the review is from the 15:45 run)._

Adds optional `include_guests=False` to `config/providers/share_candidates` so enabled guest accounts can be picked as SELECTED recipients; default output unchanged. Prerequisite for frontend#3219. No API_SCHEMA_VERSION bump needed (frontend-only command, per the comment above it and the shared memory rule). No new access: guests still can't call the command (auth_middleware.py:41-66), set_provider_access already accepted guest ids (owner/admin only). The only new exposure is that members with library write can list guest accounts' id, name and avatar.

**Human reviews:**
- OzGav (Team), [comment](https://github.com/music-assistant/server/pull/7849#issuecomment-6952513664): rewrite the description in your own words. **Author rewrote the description in their own words at ~16:20Z; waits on OzGav to accept.**
- Copilot (addressed: the author answered "Done" and trimmed the description): trim the description and link the actual frontend PR ([thread](https://github.com/music-assistant/server/pull/7849#discussion_r4601676940)).

**Update:** the body now links frontend#3219, so our requested change is done.

**Feedback on the PR:** https://github.com/music-assistant/server/pull/7849#pullrequestreview-5941768493. It asked to link frontend#3219 in place of the placeholder, which Copilot had already raised.

**Hardware test:** not needed.

**Team only — per model:**
- *Claude:* no findings.
- *GPT* (ok, head df42768): no findings.
- *OHF-Sage* (ok, head df42768): problem, description beyond the template — already raised by OzGav and Copilot. Problem, companion PR only a placeholder — confirmed, already raised by Copilot. Minor, labelled bugfix but it is an enhancement — confirmed minor.

**Blast radius:** only get_share_candidates (config/providers.py:447-460); default False keeps old output for the existing frontend call and tests.

**Questions for maintainers:** guests were deliberately left out of share_candidates (docstring and a test). Should guest (Party Mode) accounts be offered as SELECTED recipients of a member's own source? Sharing with everyone already reaches them, so this is a product call. Also: relabel as enhancement (no backport).

**Note from the 10:44 UTC, Nov 18 run:** MarvinSchenkel (Team) [asked the author](https://github.com/music-assistant/server/pull/7849#issuecomment-6975234531) for the use case: guests already get music through Party Mode without an explicit share. That's an open maintainer point waiting on the author, so the status is now waiting for author. Head df42768 unchanged; the verdict stays almost ready.


**Note from the 12:45 UTC, Nov 18 run:** the author [answered MarvinSchenkel](https://github.com/music-assistant/server/pull/7849#issuecomment-6978951353) (12:45Z): they have a YouTube family subscription with a dedicated account used only for guests, and want guests to get that account's source. The point now waits on MarvinSchenkel; status needs maintainer attention (since 12:45Z). Verdict unchanged (almost ready).

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/7852">server#7852</a> Add Title Reveal game to Music Quiz (XL, first-time contributor, behind dev, needs frontend#3220, unresolved conversations, ready to merge, needs maintainer attention)</summary>

_Entry written in the 10:44 UTC, Nov 18 run._

Adds the Title Reveal game to Music Quiz: a masked title with timed letter hints, typo-tolerant title guesses (a budget that grows with title length) and an optional one-shot artist bonus. All inside `providers/music_quiz/` plus 4 `en.json` error strings. New head dfea723 refuses title and artist guesses at or after the deadline, even while the deadline timer is still waiting for the lock (`answer_types/hint_text.py:178-180`), with unit and plugin tests. The PR is out of draft again (the critical gate drafted it at 00:34Z). CI green.
Verdict: **ready to merge**, no critical/problem. Status: needs maintainer attention (a maintainer merges it, together with frontend#3220; first-time contributor, so no auto-approval).
Unresolved conversation: Copilot's [CRITICAL] on [`__init__.py:1011`](https://github.com/music-assistant/server/pull/7852#discussion_r4607490719) (hints and score anchored to the assumed 1 s start latency). The author [declined](https://github.com/music-assistant/server/pull/7852#discussion_r4612075824): every quiz game anchors the answer window to the play command. We agree it's at most minor: everyone shares the anchor, so ranking and the first-solver bonus stay fair. The thread is still open, so the critical gate may draft the PR again until a maintainer resolves it. The deadline thread is [fixed](https://github.com/music-assistant/server/pull/7852#discussion_r4612406476) in dfea723.
Blast radius: only `music_quiz`; the new answer-type hooks are no-ops by default, so other quiz types are unaffected. Usage policy: sources load once per game through the cached `_get_source_track_pool`, no per-round requests. Schema: none needed (API 122). Hardware: not needed.

**Human reviews:** none. Only Copilot's two threads, both answered by the author.

**Posted:** [review on dfea723](https://github.com/music-assistant/server/pull/7852#pullrequestreview-5955167113) (looks good, a maintainer merges). Earlier: review on 31a2e4e.

**Team only, per model (dfea723):**
- Claude: no critical/problem. Minors: title cleaning re-runs for every pool track each round (`quiz_types/title_reveal.py:166`); the 1 s latency anchor above; `test_plugin.py:7055` checks `score == 0`, which proves nothing because points are only added at reveal; hint chaining after the first hint is untested (`test_plugin.py:6998`).
- GPT: ok. critical `__init__.py:1011` latency anchor: **rejected** as critical (minor, see above), already raised by Copilot.
- OHF-Sage: ok. minor: question whether both `hint_speed` and `typo_tolerance` options are needed (prefer sane defaults; [standard](https://github.com/music-assistant/server/pull/2968#discussion_r2689490850)); minor: the PR description is long and implementation-heavy. Both **confirmed** as minors.

Ready-to-post minor:
```
Minor (tests): in test_title_reveal_refuses_guesses_while_the_deadline_timer_is_pending, `score == 0` would pass even if the late guess were accepted, since points are only added at reveal. Assert that the round has no attempt or solve for the player instead. Also consider firing the second hint timer to check the hints chain.
```

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/7868">server#7868</a> Decode HTML entities in radio stream titles (M, first-time contributor, ready to merge, needs maintainer attention, unresolved conversations)</summary>

_Entry written in the 14:45 UTC, Nov 18 run._

By zackwag (first-time contributor). Some stations send entity-encoded stream titles (`I&apos;m Losing You`). After the critical gate drafted it, c6be549 and the current head 3cf12ee rework it: `clean_stream_title` hands the raw line to `parse_station_stream_title` (which decodes once, util.py:960), `title="..."`/`artist="..."` values are decoded only after extraction (util.py:994, 997), and Ogg (audio.py:5730-5732) and HLS (audio.py:6348-6349) decode their artist/title/album fields. Every path decodes exactly once; new tests cover each. Back out of draft; merges cleanly, not behind dev. CI green.
Verdict: ready to merge. Not auto-approved: first-time contributor, core helper.

**Human reviews:** none. Both Copilot [CRITICAL] threads on e1a8dab ([r4607470967](https://github.com/music-assistant/server/pull/7868#discussion_r4607470967): title cut short / decoded twice; [r4607471028](https://github.com/music-assistant/server/pull/7868#discussion_r4607471028): Ogg/HLS left encoded) are **fixed in code**; the conversations still need to be marked resolved, or the critical gate may draft it again.

**Feedback on the PR:** https://github.com/music-assistant/server/pull/7868#pullrequestreview-5958975609 (looks good).

**Blast radius:** both helpers are called only from util.py and the streams controller; no provider uses them. Safe because each path decodes once (util.py:960/987/990/994/997, audio.py:5822). Hardware test not needed. No schema changes.

**Team only — per model:**

*Claude:* no findings.

*GPT* (ok): no findings.

*OHF-Sage* (ok): [PROBLEM] audio.py:5733 double decode in `_handle_inband_metadata` if ICY titles reach it: **rejected**: its only caller is the Ogg reader (audio.py:5613), which passes raw Vorbis comments, decoded once there; ICY goes through audio.py:5822.

**Ready-to-post minor comments:** none.

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/7881">server#7881</a> Fail playlist-migration matching per track instead of per provider (L, first-time contributor, behind dev, not ready yet, waiting for author)</summary>

_Entry written in the 21:45 UTC, Nov 17 run._

Replaces "drop a provider on its first match failure" in playlist migration with `ProviderMatchFailures`: auth/unavailable errors drop at once, other errors after 3 in a row, rate limits are reported per track and never drop the provider; `_give_up` now tags `RetriesExhausted` with `backoff_time`. The rate-limit path keeps sending a search per track to providers that rate-limit behind a plain `Throttler` (Zvuk, KION): a usage-policy critical. CI: `pytest (3/3)` failed in `tests/providers/hass/test_provider.py::test_listener_exit_terminates_pending_feature_resolution` (TimeoutError), unrelated to this change (hass imports none of the changed code).
Verdict: not ready yet. Status: waiting for author.
Hardware test: not needed. Schema: none.

**Human reviews:** none.

**Feedback on the PR:** [review](https://github.com/music-assistant/server/pull/7881#pullrequestreview-5947253066): 1 [CRITICAL] (inline tracks.py:194), 1 [PROBLEM] (inline test_playlist_migration.py:1205).

**Blast radius:** `_give_up` adds `backoff_time` to every give-up `RetriesExhausted`; only two readers, both via `getattr` default: ard_audiothek/__init__.py:676 (never catches it, no change) and playlist_metadata/ai.py:1024 (now waits the real Retry-After, longer). `failed_provider_instances` → `provider_failures` rename has no other callers. Transient errors now drop a provider after 3 failures instead of 1 (bounded by batches of 5). A rate limit outlasting all retries ends as a plain `RetriesExhausted` and counts toward the breaker. **Unproven:** yandex_music's search path for a plain 429 not traced.

### Claude
- critical, [tracks.py:193-196 / playlists.py:1418-1434](https://github.com/music-assistant/server/pull/7881/files): rate limits are never recorded, so every remaining track asks the provider again. Fine for `ThrottlerManager` providers (cooldown holds calls), not for Zvuk (`zvuk_music/api_client.py:66`, `Throttler(rate_limit=5)` at :99) or KION (`kion_music/api_client.py:1212`). Before, the first 429 dropped the provider. Posted.
- problem, [test_playlist_migration.py:1233 / test_tracks.py:3017](https://github.com/music-assistant/server/pull/7881/files): tests raise raw `RateLimited`; the `RetriesExhausted` + `backoff_time` path from `throttle_with_retries` (the bug in the PR body), the `record_success` streak reset and the immediate drop on `PROVIDER_UNUSABLE_ERRORS` are untested. Posted.
- minor, playlists.py:1150-1179: a rate-limited track appears in both the provider-issues and skipped tables.
- minor, test_playlist_migration.py:1330: exact `== 3` call count only holds because mocks never yield (production gathers 5 at a time).
- minor, comment style: multi-line comments on simple constants/one-liners (music_provider.py:120-122, tracks.py:98-99, throttle_retry.py:144-145/446-447, playlists.py:1420-1421).
Edited existing tests in test_tracks.py (breaker 1 → 3) follow from the intended change and still assert a dropped provider isn't asked again; no hidden regression.

### GPT (gpt-6.1-sol, ok)
- critical, throttle_retry.py:145: an untagged `RetriesExhausted` after short/absent Retry-After counts as a provider failure and trips the breaker. **Rejected as critical:** that is the conservative, policy-safe outcome; tagging it as a rate limit would widen the critical above. At most a reporting inconsistency.

### OHF-Sage (ok)
- problem, throttle_retry.py:448: undeclared `backoff_time` set on the models `RetriesExhausted` with `# type: ignore`, rate limits detected via translation keys. **Partly confirmed, as minor:** the attribute patch is real; translation-key detection follows existing Spotify code (spotify/session.py:251, 291).
- minor, builtin/__init__.py:1073: rate-limit text duplicates `_migration_rate_limit_issue`. **Confirmed.**
- minor, music_provider.py:120: long comments on simple constants. **Confirmed.**

### Ready-to-post comments
```
Smaller points: a rate-limited track is counted in both the provider-issues and the skipped tables of the report (playlists.py:1150-1179); the rate-limit text in builtin/__init__.py:1073 repeats `_migration_rate_limit_issue`, so one formatter on `ProviderRateLimit` would keep them in sync; and `backoff_time` is set on the models `RetriesExhausted` with a `type: ignore` — a real field (or a dedicated error) would be cleaner.
```
```
A few comments explain simple constants or one-liners over two or three lines (music_provider.py:120-122, tracks.py:98-99, throttle_retry.py:144-145 and 446-447, playlists.py:1420-1421); one line each is enough.
```

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/7883">server#7883</a> Fetch missing 'now playing' metadata images from Spotify oEmbed API for BBC Sounds (L, almost ready, waiting for author)</summary>

Brings back the Spotify oEmbed artwork lookup for BBC Sounds on-demand tracks: only the segment playing is looked up, the result is cached in the segments cache, and MA's radio artwork lookup is the fallback (run on a copy of the stream details so a slow lookup can't overwrite the next track). Adds now playing for live rewind programmes from the library's rolling track history, and shows the station description on Radio items.
Load is fine: one oEmbed request per track heard, no catalogue walk, and `refresh_history` keeps to the API's poll wait (checked in auntie-sounds 3.1.0, already on dev).
One problem: the unused `_is_first_image_lookup` helper. Tests were reviewed separately by the part2 reviewer (see its findings). Behind dev by 7, merges cleanly, CI green. No hardware test needed.
_Entry written in the 22:45 UTC, Nov 18 run._

**Human reviews:** none (only Bot-MArley). No open points.

**Feedback:** https://github.com/music-assistant/server/pull/7883#pullrequestreview-5966521848. Responder's latest activity: recheck on this head at 21:19 UTC found both points of the e1b888a review fixed ([comment](https://github.com/music-assistant/server/pull/7883#issuecomment-6991961618)); earlier reviews on [fa56fb4](https://github.com/music-assistant/server/pull/7883#pullrequestreview-5947448991) and [e1b888a](https://github.com/music-assistant/server/pull/7883#pullrequestreview-5961741468).

**Claude**
- [PROBLEM] [now_playing.py#L68](https://github.com/music-assistant/server/blob/35fbbf4157d5eac440c9c9441978baad4833dcf2/music_assistant/providers/bbc_sounds/now_playing.py#L68): `_is_first_image_lookup` is never called (dead code). Posted.
- minor [now_playing.py#L158](https://github.com/music-assistant/server/blob/35fbbf4157d5eac440c9c9441978baad4833dcf2/music_assistant/providers/bbc_sounds/now_playing.py#L158): logs the library's private `history._entries` on every 10 s refresh, and L162 calls `history.lookup(at)` again just to log it.
- minor [now_playing.py#L163](https://github.com/music-assistant/server/blob/35fbbf4157d5eac440c9c9441978baad4833dcf2/music_assistant/providers/bbc_sounds/now_playing.py#L163): live programme path sets `stream_metadata` directly, not via `_set_metadata`, so no queue update is signalled when the track changes (the other two paths do).
- minor [now_playing.py#L33](https://github.com/music-assistant/server/blob/35fbbf4157d5eac440c9c9441978baad4833dcf2/music_assistant/providers/bbc_sounds/now_playing.py#L33): truncated comment.
- minor [now_playing.py#L196](https://github.com/music-assistant/server/blob/35fbbf4157d5eac440c9c9441978baad4833dcf2/music_assistant/providers/bbc_sounds/now_playing.py#L196): docstring says when it's called, not what it does.
- minor [constants.py#L19](https://github.com/music-assistant/server/blob/35fbbf4157d5eac440c9c9441978baad4833dcf2/music_assistant/providers/bbc_sounds/constants.py#L19): `ARTWORK_TIMEOUT` 15 s -> 5 s, now covering Spotify plus the MA fallback (question for the author).
- minor [streaming.py#L206](https://github.com/music-assistant/server/blob/35fbbf4157d5eac440c9c9441978baad4833dcf2/music_assistant/providers/bbc_sounds/streaming.py#L206): "no stream metadata" comment is now only half true.
- minor [adaptor.py#L333](https://github.com/music-assistant/server/blob/35fbbf4157d5eac440c9c9441978baad4833dcf2/music_assistant/providers/bbc_sounds/adaptor.py#L333): station description change is unrelated to the PR's topic.

**GPT (gpt-6.1-sol, ok)**
- rejected, critical [now_playing.py#L212](https://github.com/music-assistant/server/blob/35fbbf4157d5eac440c9c9441978baad4833dcf2/music_assistant/providers/bbc_sounds/now_playing.py#L212) "unthrottled Spotify oEmbed, 429 Retry-After not honoured": one request per track heard, user-driven, cached afterwards, no catalogue walk; after a 429 the next request comes only at the next track. Rejected the same way in both earlier reviews.

**OHF-Sage (ok)**
- confirmed, problem [now_playing.py#L68](https://github.com/music-assistant/server/blob/35fbbf4157d5eac440c9c9441978baad4833dcf2/music_assistant/providers/bbc_sounds/now_playing.py#L68): dead `_is_first_image_lookup` (cited decision on removing dead code applies).
- confirmed but downgraded to minor [adaptor.py#L333](https://github.com/music-assistant/server/blob/35fbbf4157d5eac440c9c9441978baad4833dcf2/music_assistant/providers/bbc_sounds/adaptor.py#L333): unrelated description change; 2 harmless lines, not worth a separate PR.
- confirmed, minor [test_provider.py#L3](https://github.com/music-assistant/server/blob/35fbbf4157d5eac440c9c9441978baad4833dcf2/tests/providers/bbc_sounds/test_provider.py#L3): unrelated removal of `from __future__ import annotations`.
- confirmed, minor [now_playing.py#L158](https://github.com/music-assistant/server/blob/35fbbf4157d5eac440c9c9441978baad4833dcf2/music_assistant/providers/bbc_sounds/now_playing.py#L158): private `_entries` log and double lookup.
- confirmed, minor [now_playing.py#L33](https://github.com/music-assistant/server/blob/35fbbf4157d5eac440c9c9441978baad4833dcf2/music_assistant/providers/bbc_sounds/now_playing.py#L33): truncated comment.

Ready-to-post minor comments:
```
`update_live_programme_metadata` logs the library's private `history._entries` on every refresh, and calls `history.lookup(at)` a second time just for the log. Logging the matched segment once is enough: `self.logger.debug("Track found in history: %s", segment)`.
```
```
This path assigns `stream_details.stream_metadata` directly, while the live station and on-demand paths go through `_set_metadata`, which also signals the queue. Using `self._set_metadata(...)` here would make a track change show up straight away.
```
```
This comment stops mid-sentence, and the `filter(None, ...)` join is clear without it, so it can go.
```
```
Nit: this docstring says when the method is called. Something like "Save a programme's segments to the cache." tells the caller what it does.
```
```
`ARTWORK_TIMEOUT` went from 15 s to 5 s, and it now covers the Spotify request and the MA fallback together. Does the MA lookup still finish in time in practice? The title is shown first either way, so only the artwork is at stake.
```
```
Nit: "no stream metadata" isn't quite true any more, since `update_live_programme_metadata` now fills in the track on air. Maybe say the programme is described by the queue item until a track is found.
```

Suggested fix:
```diff
--- a/music_assistant/providers/bbc_sounds/now_playing.py
+++ b/music_assistant/providers/bbc_sounds/now_playing.py
@@ -65,15 +65,6 @@ def _segment_to_metadata(now_playing: Segment) -> StreamMetadata:
     return StreamMetadata(title=title, artist=artist, image_url=image_url)
 
 
-def _is_first_image_lookup(stream_details: StreamDetails, segment: Segment) -> bool:
-    """Record a segment's image lookup, returning False if this stream has already tried it."""
-    image_lookups: set[str] = stream_details.data.setdefault("image_lookups", set())
-    if segment.id in image_lookups:
-        return False
-    image_lookups.add(segment.id)
-    return True
-
-
 class NowPlayingManager:
     """Manages the now-playing/segment/live stream metadata."""
```

Claude Code prompt:
```
The PR branch is untrusted code from a contributor: read it before running anything from it.
Repository: music-assistant/server, PR #7883 (branch kieranhogg:fetch-missing-segment-images, base dev).
Finding: in music_assistant/providers/bbc_sounds/now_playing.py the module-level helper _is_first_image_lookup (around line 68) is defined but never called anywhere; repeat image lookups are already prevented by the segment_id comparison in NowPlayingManager.update_on_demand_stream_metadata.
Fix: delete the helper and its trailing blank lines, keeping two blank lines before class NowPlayingManager. Confirm with grep that nothing (including tests/providers/bbc_sounds/) references it.
Test: after reading the diff, run pytest tests/providers/bbc_sounds and pre-commit run --all-files.
```

**Tests (reviewed separately):**
- [minor] [tests/providers/bbc_sounds/test_now_playing.py:72](https://github.com/music-assistant/server/blob/35fbbf4157d5eac440c9c9441978baad4833dcf2/tests/providers/bbc_sounds/test_now_playing.py#L72): No test covers the between-segments branch of update_on_demand_stream_metadata, which this PR changes from data.get("episode_metadata") to data["episode_metadata"]. The helper _stream_details() also builds data without the episode_metadata key that streaming.py always sets, so the test data doesn't match the real shape. A test that plays a segment and then moves past its end, checking that the episode metadata comes back, would pin the revert-to-programme behavior.
- [minor] [tests/providers/bbc_sounds/test_now_playing.py:42](https://github.com/music-assistant/server/blob/35fbbf4157d5eac440c9c9441978baad4833dcf2/tests/providers/bbc_sounds/test_now_playing.py#L42): Docstring typo: 'has a spotify URL, not no image_url'.
- [minor] [tests/providers/bbc_sounds/test_now_playing.py:254](https://github.com/music-assistant/server/blob/35fbbf4157d5eac440c9c9441978baad4833dcf2/tests/providers/bbc_sounds/test_now_playing.py#L254): _history() returns None and only sets up the mock, so its name reads like a getter. A name like _mock_history would make the setup clearer.

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/7896">server#7896</a> Add Jellyfin playlist track editing (L, unresolved conversations, open maintainer point, almost ready, waiting for author)</summary>

_Entry written in the 05:45 UTC, Nov 18 run._

Jellyfin playlists can now be edited from Music Assistant. Adds are appended in batches of 100 ids. Removals go by position, mapped to Jellyfin's `PlaylistItemId` so a duplicate copy stays. Whether a playlist is editable comes from one permission GET per playlist (cached 5 min, at most 5 at once). The new head ec5c2de fixes the earlier [PROBLEM]: timeouts and 5xx now fall back to read-only, and only a 401 is raised. It also moves the `_search_*` helpers below the public methods (dropping the lint-baseline entry) and adds 44 HTTP tests.
Verdict: **almost ready**: no critical or problem, but OzGav's inline point is open. Status: waiting for author.
Blast radius: provider only. `get_playlist`, playlist search and `get_library_playlists` make one extra cached GET per playlist; `_can_edit_playlist` (`jellyfin/__init__.py:663-684`) turns 403/404/timeouts/other errors into read-only. Load: the user's own server and own playlists, cached and capped, so not a usage-policy finding.
Schema: no change. Hardware: not needed.

**Human reviews:** OzGav (Team) commented on ec5c2de: [the remove-by-position lookup](https://github.com/music-assistant/server/pull/7896#discussion_r4609369207) uses the raw `/Playlists/{id}/Items` call without the listing's Audio filter. **Open**, waiting on the author. Addressed: 3 (Copilot's two points, Bot-MArley's earlier problem).
⚠️ On that suggestion (unverified): aiojellyfin decodes builder results into TypedDicts without a `PlaylistItemId` key, so switching to `tracks.in_playlist(...).request()` as written would likely break every removal. Keeping the raw call and adding `includeItemTypes=Audio`/`recursive=true` matches the listing safely. Jellyfin's playlist items endpoint may ignore `includeItemTypes` anyway (❓16).

**Posted:** [review on ec5c2de](https://github.com/music-assistant/server/pull/7896#pullrequestreview-5951461163) (no new requested changes; points to the open maintainer question). Earlier: [review on 34489f5](https://github.com/music-assistant/server/pull/7896#pullrequestreview-5950546207).

**Team only, per model (ec5c2de):**
- Claude: no critical or problem. Minors: the try/finally around `forget_playlist_tracks` (:707) repeats the controller's, and the ids are joined and split again. Private aiojellyfin internals (:460). `False` is cached for 5 min after a timeout or 5xx (:681). Raw `ClientResponseError` on failed writes (:706).
- GPT: ok. critical :673, a 429 without Retry-After handling: **rejected**: a self-hosted server, cached, at most 5 at once.
- OHF-Sage: ok.
  - problem :652, one request per playlist: **rejected**, the user's own server and library, cached.
  - problem :686, private internals: **confirmed** as minor.
  - problem :686, raw aiohttp errors: **confirmed** as minor.
  - minor :663, cached False: **confirmed**.
  - minor :262, reorder churn: **rejected** (follows the method-order rule and the lint ratchet).
  - minor :652, too much machinery: **rejected** (each piece answers an earlier point).

Ready-to-post minor:
```
Minor: _edit_playlist_items could take the id list directly and drop its own forget_playlist_tracks (the playlist controller already does that in a finally). A failed write could raise a typed Music Assistant error (403 -> ProviderPermissionDenied, from err) instead of the raw aiohttp error. And _can_edit_playlist caches False for 5 minutes after a timeout or 5xx, so a brief hiccup makes editable playlists read-only for a while.
```

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/7901">server#7901</a> Keep the DLNA renderer of a Sonos headphone zone off the speaker list (L, draft by the critical gate, first-time contributor, hardware confirmed, was ready to merge)</summary>

_Entry written in the 05:45 UTC, Nov 18 run; draft note added in the 07:44 UTC, Nov 18 run._

**Moved to draft (07:13Z):** OzGav requested a Copilot review at 07:02Z. Its [CRITICAL] [thread](https://github.com/music-assistant/server/pull/7901#discussion_r4610258931) on `dlna/player.py:50` says that after an upgrade, if the headphone zone's DLNA renderer attaches before the Sonos player, `_resolve_player_id()` keeps the legacy link for it (`attached_only=True` ignores the absent speaker) and the Sonos link is then rejected by the zone mismatch, so the original speaker ID and settings stay on the headphone player. It asks for the legacy link to be settled in favour of the main zone, plus a full-restart test with DLNA discovered first. The critical gate then moved the PR to draft. Not verified, since drafts aren't reviewed; the next run reviews it again once it's ready for review.

A new `get_sonos_zone` in `helpers/upnp.py` maps a Sonos UUID on port 01400 to `MAIN_ZONE` and any other port (e.g. a headphone zone's `RINCON_<mac>01500`) to its own zone. The Sonos, Sonos S1 and DLNA players report it as a `ZONE` identifier. The existing zone veto (`controllers/players/matching.py:151`) therefore stops the headphone zone's DLNA renderer from linking to the speaker it shares a MAC and IP with, as Bluesound already does. Tests cover the helper, both discovery orders and dropping a link stored by an earlier version.
Verdict: **ready to merge**. Status: needs maintainer attention. No auto-approval: it touches shared code and the sonos providers, and the author is a first-time contributor.
Blast radius: `upnp.py` only adds code. Safe because a protocol that reports no zone counts as the main zone (`matching.py:151`), so AirPlay and others still link to the speaker. Sonos reports `MAIN_ZONE` explicitly because `vetoes_device` (`matching.py:93`) only compares zones both sides report. Non-Sonos renderers get no zone, so they are unchanged.
Schema: no change. Hardware: **confirmed** in the PR body ("Tested on a Sonos Arc Ultra and a Sonos Amp, both with a headphone zone"). S1 hardware isn't mentioned (❓17). Note: the headphone-zone renderer now appears as its own DLNA player rather than being hidden.

**Human reviews:** none yet.

**Posted:** [review on 0a7ec58](https://github.com/music-assistant/server/pull/7901#pullrequestreview-5951457827) (looks good, no changes requested).

**Team only, per model (0a7ec58):** Claude: no findings. GPT: ok, no findings. OHF-Sage: ok, no findings. Copilot (requested by OzGav, 07:07Z): one [CRITICAL], above, not verified.

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/7909">server#7909</a> Play a Sendspin device's line-in without a separate plugin (XL, almost ready, waiting for author)</summary>

_Entry written in the 22:45 UTC, Nov 18 run._

Team PR by @marcelveldt, out of draft since 22:08. It folds the Sendspin Source plugin into the Sendspin provider: `sendspin_source/provider.py` becomes `sendspin/sources.py` (`SendspinSources`), and `SendspinProvider` becomes an `AudioSourceMixin` that forwards every hook of the old plugin to it. A config migration that runs on every start drops the stored `sendspin_source` config. The code is clean, with nothing critical or problem-level and 4 minors. GPT and Sage are both ok, the spec item is met (1/1), it merges cleanly (6 behind dev), and CI is green (lint, test, pytest 1-3). No schema constants changed.
**Why almost ready:** the real-hardware test is not confirmed (player provider, device line-in path), so the bot asks once. @marcelveldt asked for an approval and a merge, both recorded for this head, but the bot can't approve: `sendspin/manifest.json` now lists `soxr==1.1.0` (moved over from the removed plugin; `requirements_all.txt` is unchanged), and a manifest requirements change needs a maintainer's approval even on request. As soon as a Team member approves this head, the merge request can be queued, because lint and test are already green.

**Badges:** XL · behind dev · approve requested · merge requested: needs approval (manifest requirements + hardware test) · spec 1/1

**Human reviews:** none. No open points. The `@Bot-MArley approve`/`merge` and `/approve-dependencies` comments are commands, not review points.

**Spec check:** [music-assistant/backlog#507](https://github.com/music-assistant/backlog/issues/507) (the PR says "part of")

| Requirement | Result | Evidence |
|---|---|---|
| Server: Sendspin provides its own line-in sources, and the separate Sendspin source plugin is removed | met | [provider.py:380](https://github.com/music-assistant/server/blob/748e012deaf30bcf5b37ce62aa6216ca8358fbb6/music_assistant/providers/sendspin/provider.py#L380) AudioSourceMixin + AUDIO_SOURCE, forwarding at [provider.py:1347-1379](https://github.com/music-assistant/server/blob/748e012deaf30bcf5b37ce62aa6216ca8358fbb6/music_assistant/providers/sendspin/provider.py#L1347-L1379); `sendspin_source/` deleted; [migrations.py:87](https://github.com/music-assistant/server/blob/748e012deaf30bcf5b37ce62aa6216ca8358fbb6/music_assistant/controllers/config/migrations.py#L87) |
| Models: features in manifest | not applicable | models#480 |
| Server: plugins declare audio_source, toggles titled Audio sources | not applicable | server#7899 (this PR also declares audio_source for Sendspin) |
| Server: audio source capability out of the plugin base | not applicable | server#7890, already on dev |
| Frontend: Music sources section / Marketplace tab | not applicable | frontend |
| Frontend: setup wizard | not applicable | frontend |

Beyond the spec: drops the plugin's advanced `target_latency` option (now fixed at 500 ms) and its preview warning. Sendspin is a *player* provider that declares `audio_source`, so the planned frontend section has to list only plugins with the feature (as the spec says), or Sendspin will appear there too.

**Feedback:** https://github.com/music-assistant/server/pull/7909#pullrequestreview-5966530210 (no changes requested). Hardware ask posted as a reply. Earlier review on 163fbfa: [review 5956049827](https://github.com/music-assistant/server/pull/7909#pullrequestreview-5956049827).
**Responder:** 22:14 UTC, woken by `/approve-dependencies`, nothing to answer, nothing posted. The earlier responder review on 163fbfa (11:54) left the spec check open (no backlog access). That check is done now.
**Approve/merge requests:** approve by marcelveldt for 748e012 (22:08). Not eligible: a manifest requirements change, and the hardware test is unconfirmed. Merge by marcelveldt for 748e012 (22:14): blocked until a Team member approves. CI is green.

**Blast radius:** the shared changes are only `RETIRED_BUILTIN_PROVIDER_DOMAINS` and a docstring. The migration is idempotent and skips malformed entries, and `provider_access_migration` only reads MUSIC configs, so the missing manifest can't raise there. The core already takes audio sources from player providers: `get_audio_source_providers` uses `priority=(PLUGIN, PLAYER)` ([audio_sources.py:172](https://github.com/music-assistant/server/blob/748e012deaf30bcf5b37ce62aa6216ca8358fbb6/music_assistant/controllers/players/audio_sources.py#L172)), which `Player._collect_standing_sources` and browse both use, and the user filter only narrows MUSIC providers. `player.on_config_updated` now always calls `provider.sources`, which is safe because only `SendspinProvider` builds Sendspin players and it sets `sources` in `__init__`.

**Review per model (team only)**
- **Claude:** 0 critical, 0 problem, 4 minor (below).
- **GPT (gpt-6.1-sol, ok):** [problem] hard-coded 500 ms bridge latency drops existing target_latency settings ([sources.py:750](https://github.com/music-assistant/server/blob/748e012deaf30bcf5b37ce62aa6216ca8358fbb6/music_assistant/providers/sendspin/sources.py#L750)): **rejected as a problem, kept as minor**. The commit message says it was dropped on purpose. It was an advanced option of an alpha plugin, and 500 ms was its default. This is the same point as Sage's, counted once.
- **OHF-Sage (claude-opus-5.5, ok):** [minor] retiring the plugin deletes a custom target_latency without saying so in the PR description ([migrations.py:87](https://github.com/music-assistant/server/blob/748e012deaf30bcf5b37ce62aa6216ca8358fbb6/music_assistant/controllers/config/migrations.py#L87)): **confirmed**. The cited standard (state a dropped stored value in the PR description) applies.
- **Part 2 (tests/):** no findings. The moved tests are pure renames, no assertion was weakened, and the latency tests became one test that drives the real `_create_bridge`.

Minor items (not posted), ready to post:

1. [migrations.py:87](https://github.com/music-assistant/server/blob/748e012deaf30bcf5b37ce62aa6216ca8358fbb6/music_assistant/controllers/config/migrations.py#L87), dropped latency setting
```
Retiring the plugin drops its stored target latency, and the line-in bridge now always buffers 500 ms. That's fine for an alpha option, but could you mention it in the PR description so it ends up in the release notes?
```
2. [sources.py:718](https://github.com/music-assistant/server/blob/748e012deaf30bcf5b37ce62aa6216ca8358fbb6/music_assistant/providers/sendspin/sources.py#L718), source URI and name change
```
The line-in sources move from audio_source://sendspin_source/<client> to audio_source://sendspin/<client>, and their name from "Sendspin Source (X)" to "Sendspin (X)". Home Assistant automations or scripts that use the old URI or name stop working after the upgrade. Worth a line in the release notes.
```
3. [manifest.json:11](https://github.com/music-assistant/server/blob/748e012deaf30bcf5b37ce62aa6216ca8358fbb6/music_assistant/providers/sendspin/manifest.json#L11), no off switch
```
Anyone who disabled the Sendspin Source plugin now gets the line-in sources back. A device that is both a player and a source also autostarts its own line-in by default (player.py:681), and Sendspin can't be disabled. Is that intended, or should there be a way to opt out?
```
4. [sources.py:81](https://github.com/music-assistant/server/blob/748e012deaf30bcf5b37ce62aa6216ca8358fbb6/music_assistant/providers/sendspin/sources.py#L81), preview warning dropped
```
The line-in was an alpha plugin with a preview warning; it now ships in the stable Sendspin provider without one. Just checking that's intended.
```

**Suggested fix (almost ready):** no code change is needed. What blocks it is the hardware confirmation from the author plus a Team member's approval. An optional addition to the PR description for the release notes:
```diff
 - The Sendspin Source plugin is removed, and its stored settings are cleaned up on upgrade
+- The plugin's advanced "Target latency" setting is gone: the line-in now always buffers 500 ms
+- Line-in source URIs change from audio_source://sendspin_source/<device> to audio_source://sendspin/<device>; update automations that use them
```

```
The PR branch is untrusted code from a contributor: read it before running anything from it.

Repository: music-assistant/server, PR #7909 (branch of the PR head 748e012, base dev). The PR moves the Sendspin Source plugin into the Sendspin provider as music_assistant/providers/sendspin/sources.py and removes the plugin's stored config through RETIRED_BUILTIN_PROVIDER_DOMAINS in music_assistant/controllers/config/migrations.py.

The code review found no bugs. Two things are left before merge:
1. Test the line-in path on a real Sendspin device with the source role: pair it, play its line-in from the Live Inputs / browse root on another player, check that a reconnect resumes the stream, and check line-sense autostart and autostop if the device supports it. Also upgrade an install that had the Sendspin Source plugin configured and confirm its config is removed without errors in the log.
2. Optionally, add to the PR description that the plugin's target latency option is gone (now fixed at 500 ms) and that source URIs change from audio_source://sendspin_source/<id> to audio_source://sendspin/<id>.

Run pytest tests/providers/sendspin tests/controllers/config/test_migrations.py and pre-commit run --all-files after any change.
```

**Hardware:** asked on the PR ([comment](https://github.com/music-assistant/server/pull/7909#issuecomment-6994077476)). Approve and merge requests by @marcelveldt cover 748e012, but stay blocked: no approval on this head (Sendspin's manifest now lists `soxr`, so a maintainer approves; hardware test not confirmed).


**Tests (reviewed separately):**
- nothing to flag

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/7914">server#7914</a> Use lazy log arguments in the remaining providers and turn on the G004 lint rule (M, behind dev, spec 2/2, ready to merge, needs maintainer attention)</summary>

_Entry written in the 14:45 UTC, Nov 18 run._

By OzGav (Team). Converts the remaining f-string log calls in 11 providers to lazy `%s` arguments and removes G004 from ruff's ignore list. Every converted call has as many arguments as placeholders (Spotify's `%.1f%%` is right); a scan of the merged tree finds no f-string log message left (Audible and Plex Connect were done in the merged #7912/#7913), so the rule won't fail lint; CI green. Also adds a missing space to a MusicCast error message. Out of draft at 14:19Z; merges cleanly, 1 behind dev.
Verdict: ready to merge. Not auto-approved: 11 providers plus `pyproject.toml`.

**Human reviews:** none.

**Feedback on the PR:** https://github.com/music-assistant/server/pull/7914#pullrequestreview-5958975816 (looks good).

**Spec:** [backlog#302](https://github.com/music-assistant/backlog/issues/302) (umbrella) / sub-issue #306:

| requirement | status | evidence |
|---|---|---|
| #306: convert provider log calls to %-style | met | 11 providers here; Audible/Plex Connect in #7912/#7913; 0 f-string log messages left |
| #306: enable G004 | met | removed from `[tool.ruff.lint] ignore`; lint green on 5d20ea4 |
| #306: controllers and helpers | not applicable | done in server#6889 |
| #302: other ruff rules, mypy, baselines, tests | not applicable | other sub-issues |

**Blast radius:** only shared change is `pyproject.toml` (G004 on); safe because no f-string log calls remain. Hardware test: not needed: player providers (bluesound, musiccast, snapcast, sync_group) change only how log messages are formatted (same as #7913). No schema changes.

**Team only — per model:** *Claude:* no findings. *GPT* (ok): no findings. *OHF-Sage* (ok): no findings.

**Ready-to-post minor comments:** none.

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/7921">server#7921</a> Start checking broad error catches, first batch of providers (M, behind dev, spec 2/2 in scope, ready to merge, needs maintainer attention)</summary>

_Entry written in the 14:45 UTC, Nov 18 run._

By OzGav (Team). Turns on ruff's BLE001 with per-file ignores for every area not done yet, and handles a first batch: Audible, gPodder, Podcast RSS and VBAN catches narrowed; Audible login, Bandcamp lyrics, SiriusXM, YouTube Music and one Apple Music test keep a broad catch with a same-line `noqa` reason. Each narrowed handler still catches everything its call can raise (Audible's `_call_api` wraps `RequestError`/`RetriesExhausted` into `ProviderUnavailableError`, audible_helper.py:679; aiohttp gives `ClientError`/`TimeoutError`; aiovban only `OSError`). Merges cleanly; 1 behind dev. CI green.
Verdict: ready to merge. Not auto-approved: several providers plus `pyproject.toml`.

**Human reviews:** none.

**Feedback on the PR:** https://github.com/music-assistant/server/pull/7921#pullrequestreview-5958990321 (looks good).

**Spec:** [backlog#307](https://github.com/music-assistant/backlog/issues/307) (first batch; the rest is not applicable to this PR):

| requirement | status | evidence |
|---|---|---|
| Per hit: narrow, or keep the broad catch with a same-line reason | met for this batch | audible_helper (6 narrowed), gpodder, podcastfeed, vban_receiver; reasons on bandcamp, siriusxm, ytmusic, audible setup, apple_music test |
| Enable the rule | met | BLE001 out of the global ignore list, per-file ignores for the rest; issue planned it last, the PR explains why first |
| Remaining providers, tests, controllers/helpers/models | not applicable | still on the per-file exempt list |

**Blast radius:** `pyproject.toml` only; lint green on 679ab9d and the dev commits merged since add no new broad catches. Hardware test not needed (no player provider; VBAN plugin change only affects logging at unload). No schema changes.

**Team only — per model:**

*Claude:* minor: `RateLimited` in the narrowed tuples at audible_helper.py:527 and :643 is unreachable (the throttler turns it into `RetriesExhausted`).

*GPT* (ok): no findings.

*OHF-Sage* (ok): [PROBLEM] audible_helper.py:527 chapter fetch no longer catches `RequestError`/`RetriesExhausted`: **rejected**: `_fetch_chapters` goes through `_call_api`, which already wraps both. Minor siriusxm/streaming.py:88 `noqa` reason repeats the comment below it: **confirmed** (cosmetic).

**Ready-to-post minor comments:**
```
Minor: RateLimited in the except tuples at audible_helper.py:527 and :643 can't be raised there (throttle_with_retries turns it into RetriesExhausted), so it can go. And in siriusxm/streaming.py:88 the noqa reason and the "Deliberately broad" comment below it say the same thing; one is enough.
```

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/7924">server#7924</a> Narrow exception handling in Smart Playlist (M, behind dev, ready to merge, needs maintainer attention)</summary>

_Entry written in the 16:45 UTC, Nov 18 run (head 57e366c)._

By dmoo500 (MEMBER, not in the Team list). Replaces the 7 `except Exception` blocks in the Smart Playlist provider with specific tuples and adds shape checks to `_load_rules_from_disk`. Since the 15:45 review, 18ef539 adds `aiohttp.ClientError` to the seed tuple with a 503 regression test, and 57e366c imports `ClientError` directly. Every tuple was checked against what its call can raise (`parse_uri`, `get_controller`, the openai_compatible and hass `ai_query`, `from_dict`, `get_library_item`). Merges cleanly onto dev (2 behind). No schema change, no hardware involved.
Verdict: **ready to merge**, needs maintainer attention. ❓ **Not auto-approved:** the author's `author_association` is MEMBER, which the auto-approval rule doesn't list (Team list, COLLABORATOR or CONTRIBUTOR). Everything else qualifies (M, one provider, no manifest change, both second opinions ok, no open points). A maintainer can approve it, or confirm whether MEMBER should count.

**Blast radius:** only `providers/smart_playlist/` and its tests. `read_json` now returns `object`; its only caller (`_load_rules_from_disk`, __init__.py:1604) checks `isinstance(data, dict)`.

**Human reviews:** none from the Team. Addressed: 1 (the seed-resolution [PROBLEM], [thread](https://github.com/music-assistant/server/pull/7924#discussion_r4616821393), fixed in 18ef539 and confirmed by the responder). No open points.

**Feedback on the PR:** [review on 57e366c](https://github.com/music-assistant/server/pull/7924#pullrequestreview-5961155356) (looks good, with a maintainer to merge). Earlier: [review on 79089ce](https://github.com/music-assistant/server/pull/7924#pullrequestreview-5960101582). Responder: replied in the seed thread at 16:16Z confirming the fix.

**Team only — per model:**
- *Claude:* no criticals or problems. Minors: `return` on one invalid rules entry (__init__.py:1611) skips later playlists, and the next save drops them from the file (pre-existing, needs a hand-edited file); the hass_client `BaseHassClientError` import (:29, :1569); `orjson.JSONDecodeError` instead of `JSON_DECODE_EXCEPTIONS` (:58, :1622); `str(playlist_id)` churn (:1613). Edited tests are fine: the original case is kept and the AI tests move from `Exception` to `ProviderUnavailableError` on purpose.
- *GPT* (ok): no findings.
- *OHF-Sage* (ok): 2 problems, both **rejected as problems, kept minor** (same call as the 15:45 run): the `BaseHassClientError` coupling (:1569; both existing AI engines are covered), and `return` vs `continue` (:1611; same behaviour as before the PR, needs a malformed file).

**Ready-to-post minor comments:**
```
Minor: in _load_rules_from_disk (__init__.py:1611), `return` on one invalid entry skips every playlist after it, and the next save then writes them out of the file. `continue` would skip only the bad entry.
```
```
Minor: the plugin now imports hass_client's BaseHassClientError (__init__.py:29, 1569). Wrapping hass_client errors in a MusicAssistantError inside the hass provider's ai_query would let every AI consumer catch only MA errors.
```
```
Minor: helpers/json.py already exports JSON_DECODE_EXCEPTIONS; use it instead of importing orjson.JSONDecodeError (__init__.py:58, 1622). And `str(playlist_id)` at :1613 is not needed, JSON object keys are always strings.
```

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/7926">server#7926</a> Keep a track's length when its source stops short (L, first-time contributor, behind dev, ready to merge, needs maintainer attention)</summary>

_Entry written in the 20:44 UTC, Nov 18 run._

Stops a source that ends early (a stop, or a released stream slot) from shrinking a track's stored length: a measured length is written back only when it reaches the declared length, or the length ffmpeg reports for the file, within 2 to 10 s. Both earlier requested changes (over-declared lengths no longer corrected, edited tests that no longer tell a clean from a released source) are fixed on c4bda36. The over-declared length is now corrected through ffmpeg's reported length. The `get_ffmpeg_args` fastseek refactor is behaviour-neutral. GPT and Sage ok, minors only. Merges cleanly (7 behind dev), no schema change, no hardware test needed.
Verdict: ready to merge. Status: needs maintainer attention: core streaming code by a first-time contributor, so a maintainer should merge or approve it. Not auto-approved for that reason.

**Human reviews:** none by a Team member. Bot-MArley COMMENTED on fc0846f; its two [PROBLEM] points are fixed and confirmed in the threads. Open points: none. Addressed: 2.

**Feedback on the PR:** the "looks good" review was skipped by `post-review.yml`, because the responder's in-thread replies on c4bda36 count as a review on that head. Earlier points: [over-declared lengths](https://github.com/music-assistant/server/pull/7926#discussion_r4617677582) (fixed), [edited tests](https://github.com/music-assistant/server/pull/7926#discussion_r4617677589) (fixed). Responder's latest: [recheck comment](https://github.com/music-assistant/server/pull/7926#issuecomment-6990779394) telling the author both points are fixed.

**Blast radius:** `get_ffmpeg_args` now calls `seeks_by_byte_offset()` for the `+fastseek` decision (ffmpeg.py:688; the http+MP3 decision is unchanged; the other caller is audio.py:5080). Every `streamdetails.duration` writeback (audio.py:2736, 3486, 5225) now goes through `_store_measured_duration`; an unknown length still always stores (audio.py:410), and over-declared lengths are still corrected when ffmpeg reports a Duration (ffmpeg.py:266-269). The flow-end copy into `last_play_log_entry.duration` was removed (the per-track block at audio.py:3486 already sets it). Unproven: exact `-ss` on a local VBR MP3 with a Xing TOC could start slightly off; it stays within the guard tolerance.

**Team only, per model:**

*Claude:* [minor] [`audio.py:397`](https://github.com/music-assistant/server/blob/c4bda36e3f7fcf833ea31bbd7c33d4743d967350/music_assistant/controllers/streams/audio.py#L397-L451) the three new private helpers have multi-line docstrings with `:param:` lists. [minor] [`test_get_media_stream.py:770`](https://github.com/music-assistant/server/blob/c4bda36e3f7fcf833ea31bbd7c33d4743d967350/tests/controllers/streams/test_get_media_stream.py#L770-L789) the docstring and comment present `fade_in` as the reason the length is kept, but `get_media_stream` never reads it; the test passes unchanged on base. [minor] [`test_get_media_stream.py:598`](https://github.com/music-assistant/server/blob/c4bda36e3f7fcf833ea31bbd7c33d4743d967350/tests/controllers/streams/test_get_media_stream.py#L598-L609) `reported_duration=3600` equals the declared length, so it duplicates the test at line 581. [minor] [`test_get_media_stream.py:565`](https://github.com/music-assistant/server/blob/c4bda36e3f7fcf833ea31bbd7c33d4743d967350/tests/controllers/streams/test_get_media_stream.py#L565) the edited test is about an unknown length but is still named `..._for_full_playthrough`. Edited existing tests (declared lengths 300 to 4 and 180 to 4, 3600 to 0) track the intended behaviour change; each case still exercises the guard it was written for, so no hidden regression.

*GPT* (ok): [minor] [`audio.py:402`](https://github.com/music-assistant/server/blob/c4bda36e3f7fcf833ea31bbd7c33d4743d967350/music_assistant/controllers/streams/audio.py#L402) private helper docstrings with parameter lists: **confirmed**.

*OHF-Sage* (ok): [minor] [`audio.py:397`](https://github.com/music-assistant/server/blob/c4bda36e3f7fcf833ea31bbd7c33d4743d967350/music_assistant/controllers/streams/audio.py#L397) the same docstring point: **confirmed**. [minor] `tests/controllers/streams/test_audio_processing.py` many multi-line comments restate the next assertion: **confirmed**. [minor] PR description has an "Update" section: **rejected** (not a code standard, helps reviewers after a force-push).

**Unproven:** the exact `seconds_streamed`/`total_bytes` assertions in the new flow tests (test_audio_processing.py ~2140-2370) depend on crossfade tail pre-counting; CI is the authority.

**Ready-to-post minor comments:**

```
[MINOR] These three private helpers carry multi-line docstrings with `:param:` lists. A one-line docstring saying what each does for its caller is enough for private functions here. (music_assistant/controllers/streams/audio.py:397-451)
```

```
[MINOR] Many of the new test comments restate the assertion that follows (e.g. "no second item ever played, so nothing was blended"). Keeping only the ones that explain a non-obvious reason would make the tests easier to read. (tests/controllers/streams/test_audio_processing.py)
```

```
[MINOR] The docstring and comment present fade_in as the reason the length is kept, but get_media_stream never reads fade_in; the length is kept because requested_seek_position is set while the provider took the seek. Drop fade_in=True and reword to 'A seek delegated to the provider keeps the declared length even when the source serves the whole item.' (tests/controllers/streams/test_get_media_stream.py:770)
```

```
[MINOR] reported_duration=3600 equals the declared length, so the reported length plays no part and the test duplicates the one at line 581. A different reported length (e.g. 1800) would check that a source's own length cannot let a short delivery through. (tests/controllers/streams/test_get_media_stream.py:598)
```

```
[MINOR] After the edit this test is about an item of unknown length; test_get_media_stream_stores_measured_duration_for_unknown_length would describe it. (tests/controllers/streams/test_get_media_stream.py:565)
```

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/7927">server#7927</a> Deezer: give audiobook authors their own pages (L, behind dev, almost ready, waiting for author)</summary>

_Entry written in the 21:45 UTC, Nov 18 run (head a51a101)._

By jdaberkow (MEMBER, Deezer codeowner, not in the Team list). Deezer audiobook authors become `author_<id>` artists with their own pages; artist pages and top tracks drop audiobooks; artist search and the library list authors; bumps deezer-python-gql to 0.24.0 (needs `/approve-dependencies`). Since 45d4239: the stale-cache [CRITICAL] and the dropped-favourite [PROBLEM] are fixed, and an added author now stays when one of its three newest releases is an audiobook (partly fixes the third point). Out of draft again at 21:02Z. New [PROBLEM] posted: removing a book-only author unfavourites the Deezer music artist and the author comes back. Load: two batched, throttled `check_audiobook_ids` calls per sync, growing with the user's library only; no policy issue.
Verdict: **almost ready**, waiting for author. Not eligible for auto-approval anyway (requirements change, MEMBER association).

**❓ For a maintainer:** accept that an author whose three newest Deezer releases are all music is synced back only as the artist (the author keeps it at three for load), and that existing favourites move from `X` to `author_X` without a migration?

**CI:** `pytest (3/3)` failed in `tests/controllers/discovery/test_discovery.py::test_async_find_mdns_service_no_substring_match` (not touched by the PR; dev is green), so it looks flaky/unrelated. Everything else green.

**Human reviews:** none besides the author's replies and `@Bot-MArley recheck`. 0 open points.

**Feedback:** [review on a51a101](https://github.com/music-assistant/server/pull/7927#pullrequestreview-5965748312) (1 [PROBLEM]); earlier [45d4239](https://github.com/music-assistant/server/pull/7927#pullrequestreview-5963038269), [first](https://github.com/music-assistant/server/pull/7927#pullrequestreview-5960614325).
**Responder (latest, 20:58Z):** recheck on 436a027: cache checksum and favourite fixed; author add/sync gap partly fixed.

**Claude:**
- Earlier findings: stale cache **fixed** (`AUDIOBOOK_METADATA_VERSION` checksum, [media.py:234](https://github.com/music-assistant/server/blob/a51a101380ba4274969c858d7cf3941bd5eb0093/music_assistant/providers/deezer/media.py#L234), :679, :810, :826); `parse_author` favourite **fixed** (parsers.py:346); `library_add` no-op **partly fixed** (media.py:316-329, 1023-1043).
- [PROBLEM, posted] [media.py:906-910](https://github.com/music-assistant/server/blob/a51a101380ba4274969c858d7cf3941bd5eb0093/music_assistant/providers/deezer/media.py#L906): removing an author listed only via a library audiobook unfavourites the Deezer artist; the music artist drops on the next sync and the author returns.
- minor [media.py:1035](https://github.com/music-assistant/server/blob/a51a101380ba4274969c858d7cf3941bd5eb0093/music_assistant/providers/deezer/media.py#L1035): the second `check_audiobook_ids` runs with an empty list in the common case; guard it like `get_library_albums`.
- minor media.py:340: an audiobook skipped in `get_library_audiobooks` is only reported under AUDIOBOOK, so its book-only author can drop from the artist sync (self-heals).
- minor media.py:1057: search checks author hits one by one (`_is_author_only`, cached 7 days). minor media.py:196: unrelated favourites-cache fix bundled.

**GPT (gpt-6.1-sol, ok, 2):** critical media.py:238 author page walks the discography: **rejected**, capped at `ARTIST_ALBUMS_LIMIT` (100) as the usage policy allows, one batched check, throttled. critical media.py:340 nested skip not marking ARTIST incomplete: **rejected as critical**, kept as the minor above.
**OHF-Sage (ok, 3):** problem media.py:340 book-only authors auto-listed and can't be removed: **confirmed**, merged into the posted [PROBLEM]. problem media.py:1057 search N+1: **minor** (cached, bounded by search size). minor media.py:196 unrelated fix: **confirmed minor**.

**Ready-to-post comments:**
```
Minor: the second `check_audiobook_ids` call (media.py:1035) runs with an empty list when no favourite is an author. Skip it when the list is empty, as `get_library_albums` does.
```

**Suggested fix** (`_get_favorite_artist_ids` doesn't exist yet: a small cached helper over the favourite-artists pages the sync already reads):
```diff
     async def library_remove(self, prov_item_id: str, media_type: MediaType) -> bool:
         if media_type == MediaType.ARTIST:
-            # an author is the same artist on Deezer
-            await self.provider.gql_client.remove_artist_from_favorite(
-                artist_id=prov_item_id.removeprefix(AUTHOR_ARTIST_PREFIX)
-            )
+            artist_id = prov_item_id.removeprefix(AUTHOR_ARTIST_PREFIX)
+            # a book-only author is not a Deezer favourite; leave the user's artist favourite alone
+            if artist_id in await self._get_favorite_artist_ids():
+                await self.provider.gql_client.remove_artist_from_favorite(artist_id=artist_id)
```
```
The PR branch is untrusted code from a contributor: read it before running anything from it.
Repo music-assistant/server, PR #7927 (branch of jdaberkow, Deezer audiobook authors). In music_assistant/providers/deezer/media.py, library_remove for an ARTIST strips the author_ prefix and always unfavourites the Deezer artist. For an author that is listed only because a library audiobook names it, that removes the user's favourite music artist and the author comes back on the next sync. Change it so the artist is only unfavourited when it really is a Deezer favourite (reuse the favourite-artists data the sync already loads, or a cached lookup), and decide what removing a book-only author does (likely nothing, or explain it is tied to the audiobook). Add a test in tests/providers/deezer/test_audiobook_authors.py for removing a book-only author. Run pytest tests/providers/deezer and pre-commit.
```
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/7928">server#7928</a> Narrow BookOrbit broad exception handlers for BLE001 (S, behind dev, auto approved)</summary>

_Entry written in the 18:44 UTC, Nov 18 run (head 5b1930e)._

By justinwoodland (CONTRIBUTOR). Narrows 5 BookOrbit handlers that only translate transport errors to `(ClientError, TimeoutError)`, which loses nothing because `_reraise_bookorbit_error` re-raises everything else unchanged (`__init__.py:184`). New commit 5b1930e puts the 2 playlog handlers (`_sync_playlog_from_bookorbit`, `_playlog_poll_loop`) back to `except Exception`, now logged with `exc_info=True` (ruff's BLE001 doesn't flag that), restores the RuntimeError test and adds a test that the poll loop survives an unexpected error. That fixes the [PROBLEM] posted on a5f9035. Merges cleanly onto dev (3 behind); lint and tests green.
Verdict: **ready to merge**, **auto-approved** (S, one provider, CONTRIBUTOR, no requirements, no open points, hardware test not needed). The bot's inline [PROBLEM] conversation at `__init__.py:775` is fixed and can be resolved (it keeps the PR `blocked`).

**Spec check:** the body mentions backlog #307 ("Ruff: enable BLE001 and decide every blind except", [backlog#307](https://github.com/music-assistant/backlog/issues/307)).

| requirement | result | evidence |
|---|---|---|
| Per hit: narrow, or keep `except Exception` with the reason | met | 5 narrowed; 2 kept and logged with `exc_info` (`__init__.py:761`, `:775`), which BLE001 accepts without a noqa; the reason is the poll loop's survival, covered by `test_playlog_poll_loop_survives_unexpected_errors` |
| Providers (several PRs) | met for BookOrbit | this PR covers the bookorbit provider only |
| Controllers/helpers/models, Tests, Enable the rule | not applicable to this PR | |

Nothing beyond the spec.

**Human reviews:** none (only the pr-checks bot). No open points.

**Feedback on the PR:** [review on a5f9035](https://github.com/music-assistant/server/pull/7928#pullrequestreview-5961139611) (1 [PROBLEM], now fixed); [review on 99d0176](https://github.com/music-assistant/server/pull/7928#pullrequestreview-5962101688); **[approval on 5b1930e](https://github.com/music-assistant/server/pull/7928#pullrequestreview-5963007338)**.

**Team only — per model:**
- *Claude:* no critical or problem. Minor: `handle_async_init` (`__init__.py:290`) now only closes the owned session for LoginFailed, transport errors and cancellation; a malformed login response (JSONDecodeError) leaks one session. Minor: the PR description still says the playlog handlers are narrowed to a tuple; the code keeps `except Exception` there.
- *GPT* (ok): critical "init no longer closes the owned session on JSONDecodeError" (:290) **confirmed, downgraded to minor** (needs a malformed JSON login response; leaks one session, no crash).
- *OHF-Sage* (ok): problem "description says the playlog handlers are narrowed but the code keeps `except Exception`" (:761) **rejected as a problem**: the broad catch is deliberate (the poll loop must survive) and logged with `exc_info`; the stale description is kept as a minor. Problem "the new test locks in the broad catch" (test_playlog_sync.py:683) **rejected**: that's the behaviour the earlier review asked for. Problem "narrowing stops translating client-specific errors" (:290) **rejected**: `_reraise_bookorbit_error` re-raised every non-transport error unchanged before too (`__init__.py:184`).

**Ready-to-post minor comment:**
```
Minor: handle_async_init (__init__.py:290) now only closes the owned client session for LoginFailed, transport errors and cancellation. A cleanup-only `except Exception: await self._client.close(); raise` after the CancelledError branch keeps it closed on any other failure. The PR description also still says the playlog handlers are narrowed; they now keep the broad catch with exc_info, so it's worth updating.
```

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/7929">server#7929</a> Narrow exception handling in Playlist Metadata (M, behind dev, almost ready, waiting for author)</summary>

_Entry written in the 16:45 UTC, Nov 18 run (head c08a80e)._

By dmoo500 (MEMBER, not in the Team list). Replaces 8 `except Exception` handlers in the playlist_metadata provider with specific tuples, repairs the `test_ai.py` fixture (AsyncMocks the broad catch used to hide), switches one test's error to `UnidentifiedImageError`, and adds a failing-cover album grid test. Merges cleanly onto dev (2 behind). No schema change, no hardware involved.
Verdict: **almost ready**, waiting for author: 1 [PROBLEM] posted. Even once fixed, auto-approval hits the same MEMBER question as server#7924.

**Blast radius:** provider only. The one outside caller of `get_playlist_metadata` is `controllers/metadata/enrichment.py:732`, which catches only `MusicAssistantError` (see the problem).

**Human reviews:** none (only the pr-checks bot). No open points.

**Feedback on the PR:** [review on c08a80e](https://github.com/music-assistant/server/pull/7929#pullrequestreview-5961155496) (1 [PROBLEM], inline at __init__.py:1278).

**Team only — per model:**
- *Claude:* [PROBLEM] __init__.py:1278: `_fetch` now only catches `(MusicAssistantError, OSError, ClientError, Base64Error)`, but `get_image_data` passes through whatever a provider's `resolve_image()` raises (`helpers/images.py` only handles `FileNotFoundError`/`MediaNotFoundError`; OpenSubsonic `sonic_provider.py:354` catches only `DataNotFoundError`). The error escapes `_render` (:737) and `get_playlist_metadata`, so the playlist's metadata refresh aborts, isn't negative-cached, and fails again on every scan. Before, the tile was skipped. Posted. Minor: `MediaNotFoundError` at :769 can never reach that handler. Test edits are fine (fixture repair, deliberate contract change).
- *GPT* (ok): no findings.
- *OHF-Sage* (ok): no findings.

**Ready-to-post minor comment:**
```
Minor: get_library_item_by_prov_id already catches MediaNotFoundError and returns None (controllers/music/media/base.py:1000-1003), so the handler at __init__.py:769 only needs OperationalError.
```

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/7931">server#7931</a> Subsonic: use sonicSimilarity for similar tracks (M, auto approved, ready to merge, needs maintainer attention)</summary>

_Entry written in the 20:44 UTC, Nov 18 run._

Uses OpenSubsonic `getSonicSimilarTracks` for similar tracks when the server advertises `sonicSimilarity`, and falls back to `getSimilarSongs` on error or an empty result. Both earlier points (catch `ClientResponseError` and `TimeoutError`; add tests) are fixed in 0ef1124 and verified. No music-service load concern: one call to the user's own server per lookup, cached 3 h. API checked against the pinned py-opensonic 10.4.1. CI green, merge clean, no schema change, no hardware test needed.
Verdict: ready to merge. Status: needs maintainer attention. **Auto-approved** (opensubsonic only, CONTRIBUTOR); a maintainer merges.

**Human reviews:** none by a Team member. Bot-MArley COMMENTED on a6200c3; the author replied and the responder confirmed both points in the threads on 0ef1124. Open points: none. Addressed: 2.

**Feedback on the PR:** [approved](https://github.com/music-assistant/server/pull/7931#pullrequestreview-5964885924) (APPROVE on `0ef1124`). Earlier [PROBLEM] threads: [fallback only caught SonicError](https://github.com/music-assistant/server/pull/7931#discussion_r4619910496), [no tests](https://github.com/music-assistant/server/pull/7931#discussion_r4619910524); both fixed and confirmed by the responder.

**Team only, per model:**

*Claude:* [minor] [`sonic_provider.py:1193`](https://github.com/music-assistant/server/blob/0ef1124225cea7418450b11f20f2670d2e4f0e81/music_assistant/providers/opensubsonic/sonic_provider.py#L1193-L1197) a multi-line docstring with a `:param:` list on a private helper. [minor] [`sonic_provider.py:767`](https://github.com/music-assistant/server/blob/0ef1124225cea7418450b11f20f2670d2e4f0e81/music_assistant/providers/opensubsonic/sonic_provider.py#L767-L769) if the sonic endpoint returns only the seed track, the filtered list is empty and an empty result is returned instead of falling back; unlikely in practice.

*GPT* (ok): [critical] [`sonic_provider.py:767`](https://github.com/music-assistant/server/blob/0ef1124225cea7418450b11f20f2670d2e4f0e81/music_assistant/providers/opensubsonic/sonic_provider.py#L767) a seed-only result returns an empty list instead of falling back: **rejected as critical** (callers ask for 25+ tracks and an analysed library returns many matches; kept as Claude's minor). [minor] [`sonic_provider.py:1193`](https://github.com/music-assistant/server/blob/0ef1124225cea7418450b11f20f2670d2e4f0e81/music_assistant/providers/opensubsonic/sonic_provider.py#L1193) the private docstring: **confirmed**.

*OHF-Sage* (ok): [minor] [`sonic_provider.py:1191`](https://github.com/music-assistant/server/blob/0ef1124225cea7418450b11f20f2670d2e4f0e81/music_assistant/providers/opensubsonic/sonic_provider.py#L1191) the same private docstring: **confirmed**.

**Ready-to-post minor comments:**

```
[MINOR] Private-method docstrings are kept to one line without a parameter list. (music_assistant/providers/opensubsonic/sonic_provider.py:1193-1197)
Suggested: """Parse Subsonic songs into Tracks, including loudness and lyrics."""
```

```
[MINOR] If the server returns only the seed track, the filtered list is empty and nothing is returned instead of falling back to `getSimilarSongs`. Checking the filtered list keeps the fallback in that case. (sonic_provider.py:767-769)
Suggested:
                sonic_songs = [m.entry for m in matches if m.entry.id != prov_track_id]
                if sonic_songs:
                    return await self._parse_similar_songs(sonic_songs)
```

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/7932">server#7932</a> Read the AirPlay session and stream settings through the player (M, ready to merge, needs maintainer attention)</summary>

_Entry written in the 22:45 UTC, Nov 18 run._

A pure AirPlay refactor, groundwork for backlog#486: the stream and stream session now read the session and settings through new player properties (`session`, `sync_offset_ms`, `device_password`, `output_plan_protocol_id`). Every replaced condition was checked and behaves as before. Head de9f03e is unchanged since the last run. It is 5 commits behind dev, but none of them touch AirPlay. It merges cleanly and CI is green. GPT came back ok with no findings. Sage came back ok with one minor, now rejected. There is no schema or requirements change.
Verdict: **ready to merge**. Status: needs maintainer attention (since 22:05Z). The hardware test is now **confirmed**: marcelveldt [tested it](https://github.com/music-assistant/server/pull/7932#issuecomment-6992986998) on a HomePod, an Apple TV and a WiiM Pro (play, pause/resume, seek, next, grouping both ways), with #7936 stacked on top. **Approve on request:** marcelveldt's `@Bot-MArley approve` is recorded for de9f03e and is eligible. requirements_all.txt is unchanged, and the size and excluded-provider rules are waived.

**Human reviews:** no human reviews. marcelveldt (author, Team) posted only `@Bot-MArley` commands (review, approve, review again) and the hardware confirmation. No changes requested, no open points.

**Spec check:** [backlog#486](https://github.com/music-assistant/backlog/issues/486), reused from the 20:44 run. The PR says it is groundwork only, so 0 requirements are in scope (all n/a) and it adds nothing beyond the spec.

**Feedback on the PR:** [looks good](https://github.com/music-assistant/server/pull/7932#pullrequestreview-5964952933) (20:54, on de9f03e), plus the [hardware question](https://github.com/music-assistant/server/pull/7932#issuecomment-6991287313). Latest responder activity: it [confirmed the hardware test](https://github.com/music-assistant/server/pull/7932#issuecomment-6993194349) at 22:15. At 22:34 it posted a [fresh review on request](https://github.com/music-assistant/server/pull/7932#pullrequestreview-5966290948) that found no criticals or problems and left the approval to this run.

**Blast radius:** provider-local. `AirPlayPlayer.session` ([player.py:407-412](https://github.com/music-assistant/server/blob/de9f03ed0249d1a356658929f988b30dd5d8e454/music_assistant/providers/airplay/player.py#L407-L412)) returns the session only while the stream is running, which matches each replaced `stream and stream.running and stream.session` guard. `heal_session` and `announce._live_members` are safe too: the rejoin target requires `session is not None`, and `has_live_audio` already requires a running stream. `stop()` intentionally keeps reading the session without that check, and a new test pins this.

**Team only, per model:**

*Claude:* [minor] [`sendspin_bridge.py:926`](https://github.com/music-assistant/server/blob/de9f03ed0249d1a356658929f988b30dd5d8e454/music_assistant/providers/airplay/sendspin_bridge.py#L926): the bridge still calls `get_sync_offset_ms(self.airplay_player.config)` instead of the new `sync_offset_ms`. This makes no difference today, but the bridged path would miss a set member's settings later. `player.py:315` (`CONF_PASSWORD`) and `announce.py:349` (`stream.session`) are likely deliberate.

*GPT* (ok): no findings.

*OHF-Sage* (ok): [minor] [`player.py:426`](https://github.com/music-assistant/server/blob/de9f03ed0249d1a356658929f988b30dd5d8e454/music_assistant/providers/airplay/player.py#L426): `output_plan_protocol_id` is a one-caller passthrough. **Rejected**: the stacked follow-up #7936 overrides it for a set's speakers (`owner.output_plan_protocol_id`), so it is a seam the next PR needs, not a speculative layer. The responder's re-review reached the same conclusion.

**Ready-to-post minor comment:**

```
[MINOR] This still reads the offset from the config directly; `self.airplay_player.sync_offset_ms` would keep the bridged path in line when a set member gets the set's settings. (music_assistant/providers/airplay/sendspin_bridge.py:926)
```

**Question for a maintainer:** the device test ran with #7936 stacked on top, not on this PR alone. It counts as confirmed because the change ran on real devices.

**Auto-approved** at 22:53 UTC: [approval](https://github.com/music-assistant/server/pull/7932#pullrequestreview-5966494802) (approve on request by @marcelveldt).

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/7933">server#7933</a> Add lyrics support for Jellyfin provider (M, behind dev, ready to merge, needs maintainer attention)</summary>

_Entry written in the 22:45 UTC, Nov 18 run._

Adds Jellyfin lyrics (plain and synced, ticks converted to LRC with the shared `convert_to_lrc_lyrics` helper), fetched in `get_track`, plus parser tests. The new head `c352d1b` adds `ProviderFeature.LYRICS` to `SUPPORTED_FEATURES`, which resolves the earlier [PROBLEM] (the responder confirmed it in the thread). No criticals or problems left; one minor (skip the lyrics request when `HasLyrics` is false). GPT clean, Sage's 1 point rejected. CI green, merges cleanly (7 behind dev), no schema change, no hardware test needed (HTTP media server).
Not auto-approved: the author is a first-time contributor, so a maintainer needs to approve and merge.
Verdict: ready to merge. Status: needs maintainer attention (since 22:00 UTC, Nov 18).

**Human reviews:** none from the team. The author (@dodog) replied in the bot's thread that the flag was added. Related to support#7147 (embedded lyrics not displayed), no backlog issue.

**Feedback on the PR:** [1 [PROBLEM]: `ProviderFeature.LYRICS` missing](https://github.com/music-assistant/server/pull/7933#pullrequestreview-5964900374) (COMMENT on `ca18ef2`). Responder, 22:03 UTC: [confirmed resolved on `c352d1b`](https://github.com/music-assistant/server/pull/7933#discussion_r4621473325). No new review posted on `c352d1b` (the responder's thread reply is the bot's review object on this head).

**Blast radius:** none outside `providers/jellyfin/` and its tests. `get_track` keeps its return type and errors, and the lyrics fetch is wrapped so it can't make `get_track` fail ([`__init__.py:463`](https://github.com/music-assistant/server/blob/c352d1b79fb3371b710a239458c2a6139974f806/music_assistant/providers/jellyfin/__init__.py#L463-L470)). The `LYRICS` flag on a music provider is only read by the own-provider lookup in `_get_track_lyrics` ([`controller.py:523`](https://github.com/music-assistant/server/blob/c352d1b79fb3371b710a239458c2a6139974f806/music_assistant/controllers/metadata/controller.py#L519-L529)); the fallback loop only iterates metadata providers.

**Team only, per model:**

*Claude:* [minor] [`__init__.py:463`](https://github.com/music-assistant/server/blob/c352d1b79fb3371b710a239458c2a6139974f806/music_assistant/providers/jellyfin/__init__.py#L463-L470) every `get_track` now makes a second request (404 for most tracks), including the background metadata scan; `HasLyrics` on the track item allows skipping it. The `NotFound, ClientResponseError: pass` branch silently drops 5xx; one debug-logged branch would be simpler. Earlier [problem] (`LYRICS` flag) resolved at [`__init__.py:90`](https://github.com/music-assistant/server/blob/c352d1b79fb3371b710a239458c2a6139974f806/music_assistant/providers/jellyfin/__init__.py#L90).

*GPT* (ok, gpt-6.1-sol): no findings.

*OHF-Sage* (ok): [problem] [`__init__.py:468`](https://github.com/music-assistant/server/blob/c352d1b79fb3371b710a239458c2a6139974f806/music_assistant/providers/jellyfin/__init__.py#L468) broad `except Exception` and silent `ClientResponseError`: **rejected** as a problem (lyrics are an optional add-on, so `get_track` must never fail over them, and this branch logs at debug; no rule in the repo's own instructions requires otherwise; same point rejected on the previous head). The silent 5xx part is kept in the minor above.

**Unproven:** whether aiojellyfin raises `NotFound` or `ClientResponseError` on a 404 (either is caught); whether the track item from `get_track` carries `HasLyrics` (the test fixtures do).

**Ready-to-post minor comment:**

```
[MINOR] Most tracks have no lyrics, so this adds a 404 request to every get_track (including the background metadata scan). Jellyfin items carry HasLyrics, so you could skip the call when it's false. The two except branches could also become one that logs at debug, so a 5xx from this endpoint isn't silently dropped. (music_assistant/providers/jellyfin/__init__.py:463)
```

**Post:** no new review this run: the responder's thread reply ([review](https://github.com/music-assistant/server/pull/7933#pullrequestreview-5965899306)) is Bot-MArley's review on this head, so the workflow would skip a second one. A maintainer approves and merges (first-time contributor, no auto-approval).

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/7935">server#7935</a> Fix a DLNA error at startup for Sonos stereo pairs (S, ready to merge, needs maintainer attention)</summary>

_Entry written in the 22:45 UTC, Nov 18 run._

Badges: S, behind dev, approve requested, spec 1/1.

The DLNA poll now keeps the device it is updating in a local, so a passive Sonos stereo-pair speaker that `setup()` drops while its first poll is still waiting is skipped quietly instead of raising `'NoneType' object has no attribute 'profile_device'`. A new test reproduces the race. Merges cleanly onto dev (5 behind), CI green (lint, test, pytest). Hardware test confirmed in the author's PR body: five Sonos stereo pairs (Era 100, Roam 2, SYMFONISK), error on every start on dev, gone with the change. Approve requested by @marcelveldt for this head (8f3f6a3): eligible, approval prepared. No backport: stable does not disconnect the speaker in setup, so the bug is dev-only.

**Human reviews:** none. @marcelveldt's `@Bot-MArley review` / `@Bot-MArley approve` are commands, not points. 0 open, 0 addressed.

**Spec check:** [music-assistant/backlog#525](https://github.com/music-assistant/backlog/issues/525)

| Requirement | Result | Evidence |
|---|---|---|
| A DLNA player that is disconnected before its poll runs is skipped quietly | met | [player.py#L400-L410](https://github.com/music-assistant/server/blob/8f3f6a38f75c148ba37911f9fbf9124c4603a76b/music_assistant/providers/dlna/player.py#L400-L410) polls a local device; `_resubscribe()` returns when the device is gone; `set_dynamic_attributes` reports unavailable; test `test_a_poll_that_runs_while_setup_ignores_the_renderer_ends_quietly` |
| The Raumfeld tests pass in any order | not applicable to this PR | covered by server#7940 |

Beyond the spec: nothing.

**Feedback on the PR:** responder review on this head (on request, while draft): [review](https://github.com/music-assistant/server/pull/7935#pullrequestreview-5964870519), "looks good", noted the hardware test was still missing. The PR body has since been updated with the real-speaker test. Responder's latest activity (20:50 UTC): review on request, verdict almost ready pending hardware test and spec check; both now resolved.

**Review per model (team only)**
- Claude: no criticals or problems. Minor: the PR ticks "Maintenance / chore" for a bug fix, so it gets the `maintenance` label rather than `bugfix` in the release notes.
- GPT (gpt-6.1-sol): ok, no findings.
- OHF-Sage: ok, 1 finding, **rejected**. [player.py#L409](https://github.com/music-assistant/server/blob/8f3f6a38f75c148ba37911f9fbf9124c4603a76b/music_assistant/providers/dlna/player.py#L409) (problem): "a dropped device still reaches `_resubscribe()`". Rejected: `_resubscribe()` takes the lock and returns when `self.device` is None ([L825-L827](https://github.com/music-assistant/server/blob/8f3f6a38f75c148ba37911f9fbf9124c4603a76b/music_assistant/providers/dlna/player.py#L825-L827)), and the state update then marks the player unavailable; the cited root-cause standard does not apply, the fix sits in the poll that owns the race.

Ready-to-post (minor, not posted):
```
Small thing: this is a bug fix, but the PR has "Maintenance / chore" ticked, so it will be labelled `maintenance` instead of `bugfix` in the release notes. Worth switching the box if you want it listed as a fix.
```

**Question for a maintainer:** the hardware confirmation is in the PR body, which was updated after the 20:50 responder review; REST doesn't show who edited it, so it was treated as the author's statement.

**Auto-approved** at 22:53 UTC: [approval](https://github.com/music-assistant/server/pull/7935#pullrequestreview-5966497834) (approve on request by @marcelveldt).

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/7939">server#7939</a> ⬆️ Update music-assistant-models to 1.1.246 (S, not ready yet, waiting for author)</summary>

_Entry written in the 22:45 UTC, Nov 18 run._

Bot PR (musicassistant-bot) that bumps the music-assistant-models pin from 1.1.245 to 1.1.246 in `pyproject.toml` and `requirements_all.txt`. models 1.1.246 removes `ProviderManifest.features` ([models#485](https://github.com/music-assistant/models/pull/485)), but server still reads it in `Provider.__init__`, so every provider fails to load. CI is red on this head: lint (mypy `attr-defined`, 2 errors) and test (864 failed, 849 errors, `AttributeError: 'ProviderManifest' object has no attribute 'features'`). The same pin bump is already in [server#7930](https://github.com/music-assistant/server/pull/7930) (marcelveldt, draft), together with the code switch-over. That makes this PR redundant once #7930 merges. Badges: behind dev (3 commits). No schema constants changed. Hardware test not needed.

**Question for a maintainer:** close this PR as superseded by #7930? github-actions[bot] auto-approved this head, and its workflow would queue it once checks pass. That can't happen while CI is red.

**Human reviews:** none (only github-actions[bot] auto-approval on ad35b1a, which is a bot). No open points.

**Feedback posted:** https://github.com/music-assistant/server/pull/7939#pullrequestreview-5966497478. Responder: no activity.

**Review per model**
- **Claude:** 1 critical.
  - [CRITICAL] [pyproject.toml:30](https://github.com/music-assistant/server/blob/ad35b1a64e009820d3a4ff0a12f2443e08587434/pyproject.toml#L30): 1.1.246 drops `ProviderManifest.features`, still read at [music_assistant/models/provider.py:61](https://github.com/music-assistant/server/blob/dev/music_assistant/models/provider.py#L61) (every provider) and [tests/test_provider_manifests.py:132](https://github.com/music-assistant/server/blob/dev/tests/test_provider_manifests.py#L132). Posted.
- **GPT (gpt-6.1-sol):** ok, no findings. It missed the break above.
- **OHF-Sage:** ok, no findings.

**Blast radius:** core dependency. The only server readers of the removed attribute are the two lines above. Manifests that still have a `features` key parse fine (per models#485), so the 7 provider manifests carrying it are not a problem.

**Auto-approval:** not eligible. The verdict is not ready, the changes are core files outside a provider, and the PR changes `requirements_all.txt`. The bot-bump rule for other repositories does not cover server.

**Draft:** moved to draft by the critical-review gate after the `[CRITICAL]` review. Superseded by server#7930 (draft), which carries the same pin with the code change; a maintainer may close this one.

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/7940">server#7940</a> Make the Raumfeld player tests pass in any order (S, ready to merge, needs maintainer attention)</summary>

Team PR by @marcelveldt (maintenance). Four Raumfeld player tests now also stub `_read_zone_play_mode`, so none of them reaches the real UPnP client. The discovery controller sets the `async_upnp_client`/`zeroconf` log levels from `getEffectiveLevel()` instead of `logger.level`, with a new test for an inherited level. No findings from any reviewer; merges cleanly (3 behind dev); CI green. Approve requested by @marcelveldt for this head and eligible. Badges: behind dev, approve requested, spec 1/1.
_Entry written in the 22:45 UTC, Nov 18 run._

**Human reviews:** none. @marcelveldt's `@Bot-MArley review` / `@Bot-MArley approve` comments are commands, not open points. 0 open, 0 addressed.

**Spec check:** [music-assistant/backlog#525](https://github.com/music-assistant/backlog/issues/525) (no Team comments on the issue; PR covers only the Raumfeld part)

| Requirement | Result | Evidence |
|---|---|---|
| A DLNA player that is disconnected before its poll runs is skipped quietly | not applicable to this PR | PR scopes this to server#7935 |
| The Raumfeld tests pass in any order | met | [test_player.py#L978](https://github.com/music-assistant/server/blob/5d82006231edff3d8bdc400d8795b18476d5ca64/tests/providers/raumfeld/test_player.py#L978), L1068, L1242, L1572 stub the play-mode read; the remaining `_update_zone_source` tests already mock `_transport_action`/`_call_transport` or return before any read |

Beyond the spec: the discovery log-level fix ([controller.py#L308-L310](https://github.com/music-assistant/server/blob/5d82006231edff3d8bdc400d8795b18476d5ca64/music_assistant/controllers/discovery/controller.py#L308-L310)) and its test, which remove the root cause (session-wide DEBUG on the UPnP library in tests).

**Feedback on the PR:** responder posted a COMMENT review on this head on request: [review](https://github.com/music-assistant/server/pull/7940#pullrequestreview-5966061117) (22:16 UTC; it left the spec check open, now done). Approve on request recorded for 5d82006 by @marcelveldt.

**Review per model (team only):**
- Claude: no findings. Blast radius: `_configure_library_loggers` has one caller (controller.py:135); core controllers always set their own level ([core_controller.py#L188-L191](https://github.com/music-assistant/server/blob/5d82006231edff3d8bdc400d8795b18476d5ca64/music_assistant/models/core_controller.py#L188-L191)), so production is unchanged. No schema constants changed. Hardware test not needed (tests and core logging only).
- GPT (gpt-6.1-sol): ok, no findings.
- OHF-Sage: ok, no findings.

**Auto-approved** at 22:53 UTC: [approval](https://github.com/music-assistant/server/pull/7940#pullrequestreview-5966494561) (approve on request by @marcelveldt).

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/7941">server#7941</a> squeezelite: show the current title and cover of a live stream on the player (M, not ready yet, waiting for author)</summary>

_Entry written in the 22:45 UTC, Nov 18 run._

New PR by first-time contributor @PeterPablo (head `7da873b`, 3 behind dev, badges: `merge conflict`, `behind dev`). It copies the live title, artist and cover of a radio stream from the queue into the Squeezebox client's media through `SlimClient.update_metadata()`, with the cover proxied over http from the stream server at 160 px. A SqueezePlay won't fetch https artwork. **Critical:** the sync hangs off `update_attributes()`, which steady playback never reaches (heartbeats return early), so a new ICY title only shows after an unrelated player event. CI green (lint, test). No schema changes. squeezelite is excluded from auto-approval, and the author is a first-time contributor.
**Merge conflict** with #7934 (a2abfe6, repeat/shuffle on Squeezebox, merged today). Only import lines collide: `REPEATMODE_BY_LMS_VALUE` vs `PLAYER_ARTWORK_SIZE` and `PlayerQueue` vs `QueueItem`/`StreamMetadata` in `player.py`, and `REPEATMODE_MAP` vs `PLAYER_ARTWORK_SIZE` in `test_player.py`. Keep both sides. #7934 also added `on_queue_updated()` and `_active_queue()`, which the rebased fix can use.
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

<details><summary><a href="https://github.com/music-assistant/support/pull/6929">support#6929</a> Bump actions/setup-python from 7.0.0 to 7.1.0 (S, auto approved)</summary>

_Entry written in the 14:45 UTC, Nov 16 run._

A dependabot minor bump of the pinned action in 5 workflows. The release notes add mirror inputs, with no breaking changes. Only this action changed. CI (Test ma_triage) is green. GPT and OHF-Sage: ok, no findings. **Approved:** [review](https://github.com/music-assistant/support/pull/6929#pullrequestreview-5922071901) (it landed on the retry).

</details>
