## Run summary

- **Run:** 2026-11-20T06:46Z (gate-triggered, 3 PRs: aioslimproto#628, aioslimproto#630, server#7987)
- **This run:** aioslimproto#630 (SqueezeESP32 gets the SqueezePlay volume curve, new, first-time contributor): no findings from the review; GPT and OHF-Sage ok with no findings; CI green; the author runs it on two SqueezeESP32 speakers. Ready to merge; a maintainer merges. aioslimproto#628: only a `recheck` command from MarvinSchenkel, already answered by the responder at 06:09 UTC (the earlier point is addressed), nothing changed. server#7987: the head 9d24e13 was already reviewed and posted in the 05:43 UTC run, nothing new.
- **Posted this run:** a [review on aioslimproto#630](https://github.com/music-assistant/aioslimproto/pull/630#pullrequestreview-5988620565) saying it looks good, no requested changes. **Auto-approved this run:** none. **Queued on request:** none. Nothing muted.
- **Needs maintainer attention (new):** aioslimproto#630 (ready to merge). The server#7987 line is from the 05:43 UTC run; the server#7962 line below is from an earlier run.
- **Failures / for a human:** none. Earlier unticked backlog items (frontend#3246 → backlog#325, server#7936 → backlog#486) still need a manual tick.
- **Dashboard size:** see `dashboard.py size`.

- ❓ **For a maintainer:**
  1. **server#7936** (marcelveldt asked `@Bot-MArley approve`): approved on 49141b6 at 16:50 UTC. Spec checked (backlog#486, in-scope items met; Sendspin part follows in #7950), hardware confirmed on an Apple TV 4k with a HomePod, GPT and OHF-Sage ok. A maintainer merges. Open questions for the maintainers from the responder's rounds: 'Play on HomePods only' still sends Companion commands to the idle room's Apple TV (`control_player.py:280-327`), and the release notes should say HomePod players and their HA entities are removed on upgrade.
  2. **server#7833**: MarvinSchenkel's CHANGES_REQUESTED review is still outstanding, although all three of his points are done on 868abda; it needs his re-review (or dismissal). Also a maintainer's call: on a forced refresh the same MusicBrainz lookups go out up to 4 times (bounded, throttled).
  3. **server#7962** (Emby audiobooks, `CONTRIBUTOR`): ready to merge on 2a6603e, no requested changes left; needs a maintainer's approval because it touches `music_assistant/translations/en.json` (outside the provider folder). Copilot's three [CRITICAL] threads are fixed in code but not marked resolved; a maintainer can resolve them.
  3b. **server#7986** (new Live Phish provider, `CONTRIBUTOR`): three [CRITICAL] posted: library sync walks the whole public catalogue every 12 h, no 100-release cap on `get_artist_albums`, and `get_track` is cache-only so saved tracks stop playing. For the leads: the provider signs stream requests with a secret prefix from the official web player (`_subplayer_proof`) and uses the player's login form; nugs does neither. Community catalog vs server route is also still open (the author hasn't answered the bot notice).
  4. **server#7868**: both Copilot [CRITICAL] threads are fixed in code; please mark them resolved, or the critical gate may draft the PR again. Needs a maintainer to merge (core code). (carried over, updated)
  5. **server#7966**: hardware test asked of marcelveldt (Sendspin player provider; classification only). **server#7847**: acuntex still owes the device test for Marvin's new design (core announcement code, not asked).
  6. **server#7951**: new head 4b5b7f9 fixes the test point (the compilation fixture has no `releaseTypes`, an EP fixture was added); only minors are left (private helper above the public ones, a literal \"Various Artists\", a redundant comment). khers (provider owner, not in the Team list) said it is ready; a maintainer has to approve it. **frontend#2809**: OzGav suggested closing it in favour of the server's new 'Order to play an artist in' setting; waiting for the author to try it.
  7. **frontend#3040**: pierosavi tested it and asks jetersen whether it covers their case (#3035). stvncode still has to accept the `share.link_copy` fix. (carried over, updated)
  8. **server#7926** is ready to merge (core streaming code by a first-time contributor, head moved by a `dev` merge only) and needs a maintainer to merge or approve. (carried over)
  9. **server#7929** merged at 08:47 UTC with an unposted [PROBLEM] at `ai.py:831` (worker loop guard narrowed to four error types). Worth a follow-up PR restoring `except Exception` there. (carried over)
  10. **server#7947** (new provider, first-time contributor): the author moved it back to draft at 04:23 UTC, after the review with one [PROBLEM]: the shared analyzer goes in a new `light_sync/` package next to the existing `sendspin_lights/`. Still for a maintainer: (a) confirm the server route over the community catalog (the author accepts being codeowner); (b) accept `lifx-entertainment` 0.1.0, a new library with one release maintained only by the PR author; (c) accept a shared analyzer now while Hue keeps its own 1051-line copy until a follow-up (agreed in discussion #6754 per the body), or ask for the Hue switch-over in this PR. The linked docs PR (music-assistant.io#1259) couldn't be read from this session. (carried over)
  11. **aioslimproto#596** is superseded by the merged #625. The author reported at 19:02 UTC that the server side now uses `elapsed_lookup`, sends the full duration and tested fine on JiveLite / piCorePlayer, Squeezebox Radio and SqueezePlay, and asks to close this PR. A maintainer can close it, and dismiss MarvinSchenkel's outstanding CHANGES_REQUESTED. (updated)
  12. **server#5928** (frontend#2617 is now ready to merge and waits on it): the author's device test (Android TV box as Chromecast and Fully Kiosk) was stated on frontend#2617, not on this PR; the AirPlay part is untested. Does that count? OzGav's `_last_report` thread is moot (code gone) but stays open until acknowledged. Merge together with frontend#2617. (carried over)
  13. **server#7941**: the body describes the Squeezebox Radio behaviour and says it runs locally, but not that this change ran on the device, so the bot asked. The PR has since been moved to draft by the critical gate. (carried over)
  14. **aioslimproto#626**: do we want a SqueezePlay-only alarm API in the library at all (the author offers to close it)? (carried over)
  15. server#7927: out of draft with a51a101. Accept that an author whose three newest Deezer releases are all music is synced back only as the artist, and that favourite Deezer artists move from `X` to `author_X` without a migration (favourite/playlog history on the old row doesn't carry over)? (carried over)
  16. **server#7927**: its author dmoo500 has `author_association` MEMBER, which the server auto-approval rule doesn't list (Team list, COLLABORATOR or CONTRIBUTOR). Say whether MEMBER should count. (carried over, updated: #7924 and #7929 merged)
  17. server#7896: OzGav's inline suggestion may break removals (aiojellyfin likely drops `PlaylistItemId`). Unverified. OzGav now says he's happy to merge either way. (carried over, updated)
  18. server#7901 is still in draft by the critical gate. The author pushed a702f44 at 06:26 UTC and says the Copilot [CRITICAL] reproduced and is fixed; it gets a full review once marked ready, and the Copilot thread needs resolving. (carried over, updated)
  19. server#7696 (draft by the critical gate): the #7759 pick needs adapting for stable; CI waits for Actions approval. (carried over)
  20. The `Queue merge` workflow's token failed with HTTP 403 for server#7890 five times; check its permissions before the next merge request. (carried over)
  22. BBC Sounds (merged): `unload()` reads `client.cookie_path`, which auntie-sounds doesn't have. (carried over)
  23. en.json says "Maximum bitrate for streams" for ARD Audiothek's `max_num_episodes` setting (en.json:1226-1227). (carried over)
  24. server#7819 merged with 4 known string problems: fix them in Lokalise. (carried over)
  25. server#4050: the review is still unposted. (carried over)
  26. **aioslimproto#624** is ready to merge on 330446f (rebased onto main with #622; the muted case now works and has a test, the author says it ran on a real Squeezebox Radio). A maintainer has to add the `bugfix` label (the author can't; the `Verify` check fails without it) and merge. (updated)
  27. **mobile-app#1241** (share menus): [CRITICAL] posted: `music/share_item` does not exist on server `dev` (server#7173 is a draft, `dev` is at schema 124), so the gate `>= 100` would show a disabled "Sharing unavailable" row on every current server. Merge only after server#7173 (plus frontend#3035/models#447) lands. formatBCE's CHANGES_REQUESTED on the old commit b80e108 still stands and needs a re-review. Unproven: the request goes out every time any of the three menus opens, not on tap; confirm the server answers from cache without calling a service.
  28. **mobile-app#1343** (Interface settings, badges): nothing new posted, every confirmed point was already raised by formatBCE or seadowg and is open (item header also affected, dynamic-colours menu entries removed, no persistence test, uneven row height, scope too wide). The open design question is a maintainer's call: settings page, a long-press "Customize badges" dialog, or both. The author has not answered formatBCE's 11-18 ping. Both mobile-app PRs conflict with main.
  29. **local-audio-addon#50**: [CRITICAL] posted: the new `dbus/finish` runs `rm -f ${SYSTEM_BUS_DIR}/*` also when `/var/run/dbus` is the host's bind mount, and would delete the host's D-Bus socket. Also asked to clean in `run` instead (finish does not run on a crash).
  30. **local-audio-addon#47** (maintainer PR, chrisuthe): ready to merge, a maintainer other than the author reviews it. Hardware: the author ran it on Home Assistant OS with a remap source standing in for a line-in; a paired Music Assistant playing the input and a real Bluetooth device are listed as not run. Does that count as the hardware test? Unproven second-opinion finding: with `audio_panel`, a bare `pulse` input may follow PulseAudio's default source to the output monitor when a USB mic is unplugged while running (would stream the machine's own audio); passing the validated source name explicitly would avoid it. Not posted.
  31. **local-audio-addon#52**: not approved. The pin `d516772` is labelled v2.21.2, but the release notes shown on the PR list a v2.22.0 feature (`log_format`) as that commit; I could not check the tag (repo outside this session's scope). **local-audio-addon#51** was approved (minor bump, CI green).
  32. **desktop-app#248** (Lokalise bot PR) is fully superseded: main already has #257 with the same files plus `sv_SE`, so merging it changes nothing. Close it. A garbled `zh_TW` label (`音訊效輸出`, `audio_output`) should be fixed in Lokalise. **desktop-app#255**: binary `icon.icns` could not be read, a maintainer checks the icon by eye (rounded corners for older macOS). **desktop-app#256** looks good; first-time contributor, needs a maintainer to merge.
- **🔴 SLA breaches:** support#6763 (33.9d), support#6764 (33.9d), support#6765 (33.9d), support#6766 (33.9d), server#7076 (29.3d, draft), server#7173 (26.5d, draft), frontend#3035 (25.1d), frontend#3049 (24.7d), server#7220 (22.9d, draft), support#6929 (19.9d), frontend#3089 (14.9d), server#7444 (10.7d, draft), server#7501 (8.6d), frontend#2539 (7.8d), server#5753 (7.8d). 🟡 frontend#3132 (6.7d), frontend#3164 (6.0d).
- **Failures:** none.
- **Schema collisions:** none (none of the reviewed PRs changes a schema constant).
- **Auto-approved this run:** none. **Queued on request:** none. Nothing muted. Reporter replies and 7-day reminders: not checked (not in the gate payload).
- **Dashboard size:** see `dashboard.py size`.

### Matrix

| status | ready to merge | almost ready | not ready yet | auto approved |
|---|---|---|---|---|
| needs maintainer attention | [aioslimproto#612](https://github.com/music-assistant/aioslimproto/pull/612) Fix the 11025, 22050 and 32000 Hz PCM sample rate codes (S); [frontend#2615](https://github.com/music-assistant/frontend/pull/2615) Add MilkDrop preset curator with live preview to the visualizer settings (L); [frontend#2617](https://github.com/music-assistant/frontend/pull/2617) MilkDrop visualizer on cast dashboards (XL, behind main, needs server#5928); [frontend#3049](https://github.com/music-assistant/frontend/pull/3049) Rework the player options page and list it in the fullscreen settings menu (L, behind main, 🔴 24.6d); [frontend#3164](https://github.com/music-assistant/frontend/pull/3164) Add the allow explicit content switch to user management (M, behind main, 🟡 5.9d); [frontend#3180](https://github.com/music-assistant/frontend/pull/3180) Add a black theme for OLED screens (M, behind main, first-time contributor); [frontend#3233](https://github.com/music-assistant/frontend/pull/3233) Hide fully played episodes on the Latest podcast episodes row (M, behind main); [frontend#3249](https://github.com/music-assistant/frontend/pull/3249) [Backport to stable] 2.17.297.post4 (M); [server#7821](https://github.com/music-assistant/server/pull/7821) Remove duplicate albums found during the MusicBrainz lookup (M, behind dev, unresolved conversations: 4 earlier [CRITICAL] threads answered by the author); [server#7831](https://github.com/music-assistant/server/pull/7831) Log ISRCs that MusicBrainz lacks for an album (M, behind dev); [server#7845](https://github.com/music-assistant/server/pull/7845) Match album tracks to MusicBrainz by release length and ISRC (S, maintainer approved); [support#6763](https://github.com/music-assistant/support/pull/6763) Bump actions/setup-node from 7.0.0 to 7.1.0 (S, 🔴 33.8d); [support#6764](https://github.com/music-assistant/support/pull/6764) Bump actions/create-github-app-token from 3.2.0 to 3.3.0 (S, 🔴 33.8d); [support#6765](https://github.com/music-assistant/support/pull/6765) Bump actions/download-artifact from 8.0.1 to 8.0.2 (S, 🔴 33.8d); [support#6766](https://github.com/music-assistant/support/pull/6766) Bump actions/upload-artifact from 7.0.1 to 7.0.2 (S, 🔴 33.8d); [desktop-app#256](https://github.com/music-assistant/desktop-app/pull/256) fix: reconnect Sendspin when the server closes the connection (M, first-time contributor); [local-audio-addon#47](https://github.com/music-assistant/local-audio-addon/pull/47) Offer an audio input on the configuration page (L, maintainer PR, hardware: partly tested, see entry); [server#7961](https://github.com/music-assistant/server/pull/7961) Check broad error catches in the core of the server (M, behind dev, maintainer approved (chrisuthe), needs maintainer approval: core code, spec 2/3 in scope); [server#7951](https://github.com/music-assistant/server/pull/7951) Map OpenSubsonic release_types field onto MusicAssistant Album types (M, first-time contributor, behind dev, needs maintainer approval: first-time contributor, spec n/a); [frontend#3246](https://github.com/music-assistant/frontend/pull/3246) Reorder and hide the rows of a podcast episode page (L, behind main, spec 7/7); [server#7970](https://github.com/music-assistant/server/pull/7970) AirPlay: start a group with the members that connect (M, first-time contributor, needs maintainer approval: excluded provider, first-time contributor); [aioslimproto#624](https://github.com/music-assistant/aioslimproto/pull/624) Give a player its gain back after a power-on (S, needs the `bugfix` label); [aioslimproto#630](https://github.com/music-assistant/aioslimproto/pull/630) Use the SqueezePlay volume curve for SqueezeESP32 players (S, behind main, maintainer merges); [aioslimproto#628](https://github.com/music-assistant/aioslimproto/pull/628) Restore the power state of a connecting player like LMS (M, behind main, default back to off in fa064d7, maintainer merges); [server#7937](https://github.com/music-assistant/server/pull/7937) Play a stereo pair of HomePods as one player (XL, approved by the bot at marcelveldt's request, hardware confirmed, maintainer merges); [server#7977](https://github.com/music-assistant/server/pull/7977) Keep an Apple TV room audible after switching its audio output (M, approved by the bot at marcelveldt's request, hardware confirmed by a Team member); [server#7980](https://github.com/music-assistant/server/pull/7980) Check broad error catches in the team's plugin and music providers (M, spec 1/1, needs maintainer approval: core pyproject.toml); [server#7981](https://github.com/music-assistant/server/pull/7981) Remove an old upgrade step that switched disabled players back on (S, needs maintainer approval: core code); [server#7982](https://github.com/music-assistant/server/pull/7982) Follow Home app volume changes on an idle HomePod (M, approved by the bot at marcelveldt's request, hardware confirmed); [server#7984](https://github.com/music-assistant/server/pull/7984) Speed up library pages and the MusicBrainz link run on a new install (M, needs maintainer approval: core code); [server#7962](https://github.com/music-assistant/server/pull/7962) Emby provider: support audiobook libraries (L, behind dev, needs maintainer approval: also changes translations/en.json); [server#7987](https://github.com/music-assistant/server/pull/7987) Report the position in the track for a squeezelite player after a seek (M, behind dev, needs maintainer approval: squeezelite is excluded from auto-approval) | [frontend#2539](https://github.com/music-assistant/frontend/pull/2539) Add custom genre image upload and rendering (L, open maintainer point, 🔴 7.6d); [frontend#3035](https://github.com/music-assistant/frontend/pull/3035) Share provider links and metadata from item menus (XL, behind main, 🔴 24.9d); [frontend#3089](https://github.com/music-assistant/frontend/pull/3089) Add a combobox component and use it in the link alias dialog (L, spec 5/7, maintainer decision, 🔴 14.7d); [frontend#3114](https://github.com/music-assistant/frontend/pull/3114) Open a Discover section in full by clicking its title (M, behind main, open maintainer point, first-time contributor); [frontend#3132](https://github.com/music-assistant/frontend/pull/3132) Clarify library-based statistics (M, behind main, open maintainer point, 🟡 6.5d); [server#5753](https://github.com/music-assistant/server/pull/5753) Add custom image upload for media items, scoped to genres (L, open maintainer point, 🔴 7.6d); [server#5928](https://github.com/music-assistant/server/pull/5928) Cast dashboard support for the MilkDrop visualizer (L, behind dev, open maintainer point); [server#7220](https://github.com/music-assistant/server/pull/7220) Update Yandex Music Connect (Ynison) provider to v4.4.11: Ynison go-away handling and official-client alignment (XL, draft, new commits since review, 🔴 22.8d); [server#7410](https://github.com/music-assistant/server/pull/7410) Close the first-time setup 15 minutes after the server starts (M, behind dev); [server#7501](https://github.com/music-assistant/server/pull/7501) Add MCP tools for Rotation playlists (XL, behind dev, 🔴 8.4d); [server#7696](https://github.com/music-assistant/server/pull/7696) [Backport to stable] 2.10.13 (XL, draft, 2 [CRITICAL] in the #7759 pick (dev-only `pending_logins`/`login_flow`), CI waits for Actions approval, hardware test not confirmed: #7878 stable parts untested); [server#7773](https://github.com/music-assistant/server/pull/7773) Forget a Sendspin device's pairing when its player is removed (M, hardware question); [server#7811](https://github.com/music-assistant/server/pull/7811) Don't quit Cast sessions that Music Assistant didn't start (M, first-time contributor, behind dev, maintainer approved, auto-merge on); [server#7847](https://github.com/music-assistant/server/pull/7847) Hold the queue's position while an announcement plays (L, behind dev, maintainer approved, ready to merge; depends on frontend#3258, merged); [server#7868](https://github.com/music-assistant/server/pull/7868) Decode HTML entities in radio stream titles (M, behind dev, needs maintainer approval: core code, unresolved conversations); [server#7926](https://github.com/music-assistant/server/pull/7926) Keep a track's length when its source stops short (L, behind dev, needs maintainer approval: core code); [server#7945](https://github.com/music-assistant/server/pull/7945) Stop playback when a music service gives no audio for three tracks in a row (L, approve requested, new commits since review: 0f55df9 was clean, 8b9fa0e pushed mid-run); [frontend#3040](https://github.com/music-assistant/frontend/pull/3040) Add share links for tracks, albums and artists (XL, behind main, open maintainer point); [frontend#3219](https://github.com/music-assistant/frontend/pull/3219) Offer enabled guests in selected music-source sharing (S, first-time contributor, maintainer approved, auto-merge on); [server#4050](https://github.com/music-assistant/server/pull/4050) Add web broadcast provider (XL, behind dev, open maintainer point, hardware test asked, new activity, review next run); [server#7076](https://github.com/music-assistant/server/pull/7076) Add optional OpenID Connect authentication (XL, draft, behind dev, merge conflict, 🔴 29.1d); [server#7444](https://github.com/music-assistant/server/pull/7444) Bump torchaudio from 2.11.0 to 2.11.1+cpu (S, draft, new commits since review, 🔴 10.5d); [server#7748](https://github.com/music-assistant/server/pull/7748) Bump numpy from 2.3.5 to 2.5.4 (S, draft); [server#7749](https://github.com/music-assistant/server/pull/7749) Bump huggingface-hub from 1.30.0 to 2.4.0 (S, draft); [server#7764](https://github.com/music-assistant/server/pull/7764) Remove the vocals from tracks in the Party plugin's karaoke mode (XL, behind dev, open maintainer point); [server#7833](https://github.com/music-assistant/server/pull/7833) Bypass the MusicBrainz cache when refreshing a library item (M, behind dev, open maintainer point: changes requested by MarvinSchenkel, re-review pending); [desktop-app#248](https://github.com/music-assistant/desktop-app/pull/248) Lokalise translations update (M, superseded by #257 on main, close it); [desktop-app#255](https://github.com/music-assistant/desktop-app/pull/255) Update icon.icns (S, review incomplete: binary icon, a maintainer checks it by eye); [local-audio-addon#52](https://github.com/music-assistant/local-audio-addon/pull/52) Bump frenck/action-addon-linter from 2.21.1 to 2.21.2 (S, not approved: pinned SHA vs tag unverified); [server#7848](https://github.com/music-assistant/server/pull/7848) Apply provider filters before deduplicating search targets (S, behind dev, open maintainer point) 🟢 since Nov 19 | [server#7953](https://github.com/music-assistant/server/pull/7953) Narrow broad exception handlers in AriaCast Receiver (BLE001) (S, behind dev); [support#6929](https://github.com/music-assistant/support/pull/6929) Bump actions/setup-python from 7.0.0 to 7.1.0 (S, 🔴 19.8d); [aioslimproto#596](https://github.com/music-assistant/aioslimproto/pull/596) Add elapsed_offset and set_pending_position so a host can report the position after a seek (M, merge conflict, behind main; superseded by #625, author says it can be closed) | [server#7936](https://github.com/music-assistant/server/pull/7936) Play an Apple TV and its HomePods as one player (XL, approve requested, approved 16:50 UTC, a maintainer merges); [local-audio-addon#51](https://github.com/music-assistant/local-audio-addon/pull/51) Bump docker/login-action from 4.7.0 to 4.8.0 (S, approved 17:43 UTC); [server#7964](https://github.com/music-assistant/server/pull/7964) Keep Sonos playing when crossfading into a track added after playback started (L, approve requested, approved by Bot-MArley); [server#7973](https://github.com/music-assistant/server/pull/7973) Shorter Spotify Soloist setup texts (S, approved); [server#7974](https://github.com/music-assistant/server/pull/7974) List Home Assistant as an AI and text-to-speech service (S, approve requested, approved by Bot-MArley) |; [server#7969](https://github.com/music-assistant/server/pull/7969) Fix an occasionally failing mDNS lookup test (S, approve requested, approved by the bot at marcelveldt's request); [server#7971](https://github.com/music-assistant/server/pull/7971) Keep open sessions up to date after a profile or preference change (S, approve requested, approved by the bot at marcelveldt's request); [server#7950](https://github.com/music-assistant/server/pull/7950) Play an Apple TV and its HomePods in a Sendspin group (XL, maintainer approved, approve requested, spec 1/1) |
| waiting for author | [server#7499](https://github.com/music-assistant/server/pull/7499) Keep the order of a dynamic source that plays in order (M, draft, behind dev) | [aioslimproto#626](https://github.com/music-assistant/aioslimproto/pull/626) Let a host set the alarm a SqueezePlay player keeps itself (M, behind main); [client#334](https://github.com/music-assistant/client/pull/334) Add a statistics controller (L); [frontend#2809](https://github.com/music-assistant/frontend/pull/2809) Play all of an artist's albums in the order shown (M, open maintainer point); [frontend#2859](https://github.com/music-assistant/frontend/pull/2859) AI Radio: Add RSS feed support for sections (#6565) (M, behind main, merge conflict); [frontend#2942](https://github.com/music-assistant/frontend/pull/2942) Always show the banner for start to listen also in game (M, behind main); [frontend#3155](https://github.com/music-assistant/frontend/pull/3155) Add an editor for Rotation playlists (XL, behind main); [frontend#3171](https://github.com/music-assistant/frontend/pull/3171) Release the visualizer's GL context when it is destroyed (S, draft, new commits since review); [server#7291](https://github.com/music-assistant/server/pull/7291) Formalize LocalMusic playerstatus in const (S, draft, no GPT review, no Sage review); [server#7316](https://github.com/music-assistant/server/pull/7316) Sync Audible app listening progress into Music Assistant (XL, draft, behind dev); [server#7327](https://github.com/music-assistant/server/pull/7327) Show and control AirPlay playback initiated outside MA on shairport-sync receivers (XL, draft, behind dev); [server#7360](https://github.com/music-assistant/server/pull/7360) Retune Hue light flashes for the upcoming `aiosendspin` peak fix (S, draft); [server#7373](https://github.com/music-assistant/server/pull/7373) Move the AI playlist artwork onto the shared task and throttle helpers (XL, draft, behind dev); [server#7489](https://github.com/music-assistant/server/pull/7489) Show the group's now-playing metadata on bridged AirPlay players (M); [server#7500](https://github.com/music-assistant/server/pull/7500) Add Rotation playlists (XL, draft, behind dev, open maintainer point); [server#7557](https://github.com/music-assistant/server/pull/7557) Add an allow explicit setting to the user record (XL, draft, behind dev, spec 11/14, open maintainer point, schema bump lost: needs API 117 (dev is at 116 since #7802 merged), first-time contributor); [server#7596](https://github.com/music-assistant/server/pull/7596) Add Hermes Agent Radio music provider (L, draft, open maintainer point: move it to the community catalog); [server#7741](https://github.com/music-assistant/server/pull/7741) Lyrics continue to search for lrc lyrics after finding plain ones (L, merge conflict, behind dev, open maintainer point); [server#7896](https://github.com/music-assistant/server/pull/7896) Add Jellyfin playlist track editing (L, unresolved conversations, open maintainer point); [server#7927](https://github.com/music-assistant/server/pull/7927) Deezer: give audiobook authors their own pages (L, behind dev, maintainer question); [server#7947](https://github.com/music-assistant/server/pull/7947) Add LIFX Lights Sync plugin provider (XL, draft, behind dev, first-time contributor, hardware confirmed, maintainer question); [server#7978](https://github.com/music-assistant/server/pull/7978) Stop an AirPlay device from taking the model of another device with the same name (M, approve requested, hardware test not confirmed, asked by the responder); [server#7979](https://github.com/music-assistant/server/pull/7979) Check broad error catches in playback and the player providers (M, merge conflict in airplay/sendspin_bridge.py, spec 1/1, hardware waived by OzGav) | [server#3611](https://github.com/music-assistant/server/pull/3611) Add DLNA Receiver plugin provider (XL, draft, open maintainer point: move it to the community catalog); [server#7234](https://github.com/music-assistant/server/pull/7234) Fix AI Radio opening intro and first transition scheduling (L, draft, behind dev, new commits since review); [server#7335](https://github.com/music-assistant/server/pull/7335) Add Listenbrainz playlist provider (XL, draft, new commits since review); [server#7380](https://github.com/music-assistant/server/pull/7380) Spotify: add optional librespot fallback for Soloist (L, draft); [server#7430](https://github.com/music-assistant/server/pull/7430) Group volume up at the maximum now raises the quieter speakers (S, draft, backport, new commits since review); [server#7570](https://github.com/music-assistant/server/pull/7570) Add mynoise radio provider (XL, draft); [server#7881](https://github.com/music-assistant/server/pull/7881) Fail playlist-migration matching per track instead of per provider (L, first-time contributor, 1 critical posted, behind dev); [local-audio-addon#50](https://github.com/music-assistant/local-audio-addon/pull/50) Clean dbus file during stop (S, first-time contributor, [CRITICAL] deletes the host D-Bus socket); [mobile-app#1241](https://github.com/music-assistant/mobile-app/pull/1241) Share music links and text from item, player and queue menus (L, merge conflict, first-time contributor, open maintainer point, blocked on server#7173); [mobile-app#1343](https://github.com/music-assistant/mobile-app/pull/1343) Add an Interface section to the settings, with configurable badges (L, merge conflict, open maintainer points); [server#7970](https://github.com/music-assistant/server/pull/7970) AirPlay: start a group with the members that connect (M, first-time contributor, behind dev, hardware test asked); [server#7986](https://github.com/music-assistant/server/pull/7986) New Music Provider: Live Phish (XL, behind dev, new provider) |  |

**Drafts:** [frontend#2896](https://github.com/music-assistant/frontend/pull/2896) Show clear sign-in errors for disabled accounts and too many attempts (draft, not reviewed); [frontend#3011](https://github.com/music-assistant/frontend/pull/3011) Add optional OpenID Connect sign-in button (draft, not reviewed); [frontend#3123](https://github.com/music-assistant/frontend/pull/3123) [DO NOT MERGE] Music Quiz: UX pass for testing (draft, not reviewed); [frontend#3133](https://github.com/music-assistant/frontend/pull/3133) Show personal listening history on detail pages (draft, not reviewed); [frontend#3178](https://github.com/music-assistant/frontend/pull/3178) Show public playlists on supported artist pages (draft, not reviewed); [server#2773](https://github.com/music-assistant/server/pull/2773) Chore(deps): Bump aiofiles from 24.1.0 to 25.1.0 (draft, not reviewed); [server#6434](https://github.com/music-assistant/server/pull/6434) Add dark and monochrome icon variants for providers, audit and correct others (resolves backlog #158) (draft, not reviewed); [server#6541](https://github.com/music-assistant/server/pull/6541) AI Radio: Add RSS feed support for sections (draft, not reviewed); [server#6567](https://github.com/music-assistant/server/pull/6567) Retry provider loads after a connection failure without a traceback (draft, not reviewed); [server#6776](https://github.com/music-assistant/server/pull/6776) Claude/smart dj clap integration (draft, not reviewed); [server#6805](https://github.com/music-assistant/server/pull/6805) Local files: import the rating embedded in file tags as the favorite flag (POPM) (draft, not reviewed); [server#6949](https://github.com/music-assistant/server/pull/6949) Add Alexa Devices player provider (draft, not reviewed); [server#6972](https://github.com/music-assistant/server/pull/6972) Add Remote Radio Catalog music provider (draft, not reviewed); [server#7173](https://github.com/music-assistant/server/pull/7173) Add server-owned item sharing API (draft, not reviewed); [server#7174](https://github.com/music-assistant/server/pull/7174) AirPlay: follow Apple Home groupings (draft, not reviewed); [server#7185](https://github.com/music-assistant/server/pull/7185) Add Calm music provider (draft, not reviewed); [server#7251](https://github.com/music-assistant/server/pull/7251) Sonos: move a queue the speakers moved under both locks, settle a load on the session it named (draft, not reviewed); [server#7410](https://github.com/music-assistant/server/pull/7410) Restrict first-time setup to Ingress on the Home Assistant app (draft, not reviewed); [server#7445](https://github.com/music-assistant/server/pull/7445) Enable Home app volume control for MA-owned HomePod sessions (draft, not reviewed); [server#7457](https://github.com/music-assistant/server/pull/7457) Add item-specific personal listening history (draft, not reviewed); [server#7486](https://github.com/music-assistant/server/pull/7486) Require Home Assistant 2026.12 for the MCP server link (draft, not reviewed); [server#7541](https://github.com/music-assistant/server/pull/7541) Keep Spotify Connect playback positions to the millisecond (draft, not reviewed); [server#7594](https://github.com/music-assistant/server/pull/7594) niconico video: drop the custom seek workaround now that ffmpeg 8 seeks natively (draft, not reviewed); [server#7643](https://github.com/music-assistant/server/pull/7643) Expose SoundCloud public playlists on artist pages (draft, not reviewed); [server#7824](https://github.com/music-assistant/server/pull/7824) Limit redirect sign-ins and password failures per source (draft, not reviewed); [server#7825](https://github.com/music-assistant/server/pull/7825) Stop a bad auth database version from wiping all accounts (draft, not reviewed); [server#7826](https://github.com/music-assistant/server/pull/7826) Add the auth provider base class and its wiring (draft, not reviewed); [server#7858](https://github.com/music-assistant/server/pull/7858) Add identity storage and a user email to the auth database (draft, not reviewed); [server#7868](https://github.com/music-assistant/server/pull/7868) Decode HTML entities in radio stream titles (draft, moved back to draft, reviewed: see the matrix); [server#7871](https://github.com/music-assistant/server/pull/7871) Guard the Home Assistant username auto-link (draft, not reviewed); [server#7872](https://github.com/music-assistant/server/pull/7872) Move the Home Assistant sign-in into the hass_auth provider (draft, not reviewed); [server#7873](https://github.com/music-assistant/server/pull/7873) Derive the sign-in callback URL from how the server was reached (draft, not reviewed); [server#7874](https://github.com/music-assistant/server/pull/7874) Hand back a one-time code instead of the login token (draft, not reviewed); [server#7884](https://github.com/music-assistant/server/pull/7884) Let the queue alone decide when the audio of a track is released (draft, not reviewed); [server#7894](https://github.com/music-assistant/server/pull/7894) Keep a track playing when a radio queue refreshes its upcoming items (draft, responder review on request: no requested changes); [server#7901](https://github.com/music-assistant/server/pull/7901) Keep the DLNA renderer of a Sonos headphone zone off the speaker list (draft by the critical gate, new commits since review: author says the Copilot [CRITICAL] is fixed); [frontend#3246](https://github.com/music-assistant/frontend/pull/3246) Reorder and hide the rows of a podcast episode page (draft, not reviewed); [server#7938](https://github.com/music-assistant/server/pull/7938) squeezelite: advertise the VOLUME_MUTE the provider implements (draft, not reviewed); [server#7941](https://github.com/music-assistant/server/pull/7941) squeezelite: show the current title and cover of a live stream (draft, moved to draft by the critical gate; last review: not ready yet); [frontend#3251](https://github.com/music-assistant/frontend/pull/3251) Use the shared settings card for the links on a player's page (draft, not reviewed); [server#7954](https://github.com/music-assistant/server/pull/7954) Combine Sendspin speakers into a stereo pair (draft, not reviewed); [server#7955](https://github.com/music-assistant/server/pull/7955) Keep the queue on the new track after Next while the player still reports the old stream (draft, not reviewed); [server#7956](https://github.com/music-assistant/server/pull/7956) Keep the duplicate album check from freezing a library with many same-title albums (draft, not reviewed); [server#7957](https://github.com/music-assistant/server/pull/7957) Show a connection error instead of "no libraries" when Plex setup cannot reach the server (draft, not reviewed)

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

<details><summary><a href="https://github.com/music-assistant/aioslimproto/pull/628">aioslimproto#628</a> Restore the power state of a connecting player like LMS (M, ready to merge, needs maintainer attention, behind main)</summary>

_Entry written in the 01:45 UTC, Nov 20 run (head fa064d7)._

By danijel1124 (CONTRIBUTOR). Adds an optional async `initial_power(client)` callback that sets the power state a connecting player starts in. After the earlier [PROBLEM] the default is back to off: with no callback, or `None`, a player starts off as before (`client.py:972-975`). Music Assistant will pass the callback in a PR of its own. Tests cover both cases and the server passing the callback on. Hardware: tested on a Squeezebox Radio (PR body).
Verdict: **ready to merge**; a maintainer merges (not a bot bump, so no auto-approval). Behind main only.

**Human reviews:** none beyond the author. The earlier thread is addressed (the author reverted the default; the bot confirmed). 0 open points.
**Feedback:** [review at 131ff2e](https://github.com/music-assistant/aioslimproto/pull/628#pullrequestreview-5982180351); the bot's [reply on the thread](https://github.com/music-assistant/aioslimproto/pull/628#discussion_r4637190845) confirmed the fix. Nothing new posted for fa064d7.

**Claude:** no critical or problem findings; the earlier problem is fixed. Blast radius: new optional keyword, default `None`, HELO still sends power off (`client.py:992`). minor: the "Bugfix" box is ticked, but this now adds an opt-in API; "New feature" fits the release notes better.
**GPT (ok):** no findings. **OHF-Sage (ok):** no findings.

Ready-to-post comment (optional):
```
Since the default stays off, this now adds an opt-in callback rather than fixing behaviour on its own; consider ticking "New feature" instead of "Bugfix".
```

</details>

<details><summary><a href="https://github.com/music-assistant/aioslimproto/pull/630">aioslimproto#630</a> Use the SqueezePlay volume curve for SqueezeESP32 players (S, ready to merge, needs maintainer attention, behind main)</summary>

_Entry written in the 06:46 UTC, Nov 20 run (head fc902a8)._

By voroshkov (FIRST_TIME_CONTRIBUTOR), fixes #629. Adds `squeezeesp32` (device ids 100/101) to `SQUEEZEPLAY_VOLUME_PLAYER_TYPES` (`models.py:101`), so these players get the -74 dB SqueezePlay curve LMS uses instead of the Squeezebox2 one. The type name matches `DEVICE_TYPE` (`models.py:83-84`), the only consumer is `_process_helo` (`client.py:965`, volume carried over), and the new parametrized test covers both ids. Hardware: the author runs the change on two SqueezeESP32 speakers (no `audg` capture). CI green, merges cleanly, 1 commit behind main.
Verdict: **ready to merge**; no bot auto-approval for a person's PR here, so a maintainer merges.

**Human reviews:** none. 0 open points.
**Posted:** [review](https://github.com/music-assistant/aioslimproto/pull/630#pullrequestreview-5988620565), no requested changes.

**Per model (team only):** Claude: no findings (minor: the unticked "relevant label" checkbox is CI's business). GPT: ok, 0 findings. OHF-Sage: ok, 0 findings.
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

<details><summary><a href="https://github.com/music-assistant/desktop-app/pull/248">desktop-app#248</a> Lokalise translations update (M, superseded by #257, ready to merge but a no-op)</summary>

_Entry written in the 17:38 UTC, Nov 19 run._

Lokalise bot PR (head bcd854a): adds `ru.json`, a `nl.json` string and `zh_TW.json` strings. Main already has all of it through #257 (`b222f07`, plus `sv_SE`), so the PR changes nothing once merged. Verdict: **almost ready** (close it as superseded). Status: needs maintainer attention. CI shows no checks. Not auto-approvable (not a dependency bump).

**Human reviews:** none.

**Feedback on the PR:** none posted (bot PR, nothing to request).

**Team only, per model:** *Claude:* no critical/problem. *GPT* (ok): [minor] `zh_TW.json:59` garbled `audio_output` label `音訊效輸出`: **confirmed** (fix in Lokalise, not by hand). *OHF-Sage* (ok): same point, confirmed.

</details>

<details><summary><a href="https://github.com/music-assistant/desktop-app/pull/255">desktop-app#255</a> Update icon.icns (S, review incomplete, almost ready, needs maintainer attention)</summary>

_Entry written in the 17:38 UTC, Nov 19 run._

**Update (18:43 UTC run):** retried once on this head; the diff is still a binary `.icns`, so it stays review incomplete (a maintainer checks the icon by eye).

By elcaptain (member, not in the Team list). Replaces the binary `src-tauri/icons/icon.icns` with rounded corners for older macOS (macOS 26/27 mask a full-bleed icon, older systems don't). No text changes. **Review incomplete:** the binary icon can't be read from a diff, so it is listed as skipped; a maintainer checks how it looks. CI is green (all builds, lint). Verdict: **almost ready**. Status: needs maintainer attention.

**Human reviews:** none. **Feedback on the PR:** none posted.

**Team only, per model:** *Claude:* nothing to review in text. *GPT* (ok) and *OHF-Sage* (ok): no findings.

</details>

<details><summary><a href="https://github.com/music-assistant/desktop-app/pull/256">desktop-app#256</a> fix: reconnect Sendspin when the server closes the connection (M, first-time contributor, ready to merge, needs maintainer attention)</summary>

_Entry written in the 17:38 UTC, Nov 19 run._

By miguelangel-nubla (first-time contributor). In `run_authenticated_client` the `select!` branch `Some(msg) = messages.recv()` never ended on a closed channel (the other branches stay pending because their senders live in globals), so the existing reconnect loop never ran after a server close. It now matches `None`, logs, and breaks, so the loop returns `Ok(())` and the backoff reconnect takes over (`mod.rs:1210`; tail cleanup shuts down the player and clears now-playing). Two async tests run the client against an in-memory WebSocket server, for a close frame and a dropped socket. All CI builds and lint are green. The author also tested a release build on macOS against a 2.10.8 server. Verdict: **ready to merge**. Status: needs maintainer attention (first-time contributor: not auto-approvable, other repos only approve dependency bumps).

**Human reviews:** none. **Hardware:** not needed (network reconnect, no device code).

**Feedback on the PR:** [review posted](https://github.com/music-assistant/desktop-app/pull/256#pullrequestreview-5980276328) (looks good, waits for a maintainer).

**Team only, per model:** *Claude:* no findings. *GPT* (ok) and *OHF-Sage* (ok): no findings. Not covered, as the author says: a half-open connection without close frame or error is still not detected.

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

_Entry written in the 20:44 UTC, Nov 18 run; updated in the 16:45 UTC, Nov 19 run._

**Update (16:45 UTC, Nov 19 run):** pierosavi (Team) tested it at 15:33 UTC: functionality works, and asked jetersen whether this covers their case so #3035 can be closed. No head change (03b767e); stvncode's `share.link_copy` point is fixed and waits for his confirmation. Verdict unchanged.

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

<details><summary><a href="https://github.com/music-assistant/local-audio-addon/pull/47">local-audio-addon#47</a> Offer an audio input on the configuration page (L, maintainer PR, ready to merge, needs maintainer attention, hardware: partly tested)</summary>

_Entry written in the 17:38 UTC, Nov 19 run._

By chrisuthe (Team). Adds an **Audio input** dropdown (`off`, `audio_panel`, `named_source`, `test_tone`) plus an optional **Input source name**, rendered into the player's `input =` config (`common.sh`, `run`). In the Home Assistant app the run script first checks a PulseAudio input (`sendspin::app_input_is_usable`): the player's own sink or monitor, a name PulseAudio does not list, and (for `audio_panel`) any monitor are refused, so the player starts with no input and logs why. Docs, changelog, translations, compose example and tests are included (`pactl_parse_test.sh`, `smoke_test.sh`). Read all 589 lines; newlines in the composed value are still rejected by the existing loop, and `input: "off"` is quoted for YAML. CI is green. Verdict: **ready to merge**. Status: needs maintainer attention (a maintainer other than the author reviews and merges; not auto-approvable).

**Human reviews:** none. **Spec:** closes issue #23 of this repo (not a backlog item).

**Hardware (question for a maintainer):** the body says it ran on Home Assistant OS under AppArmor with a local build, including `audio_panel` with a remap source standing in for a line-in. Listed as not run: a paired Music Assistant playing the input, and a real Bluetooth device. Recorded as `confirmed` (Team author, real HAOS machine); decide whether it counts.

**Feedback on the PR:** none posted.

**Team only, per model:** *Claude:* no critical/problem. [minor] `smoke_test.sh:572-575` stray spaces between arguments instead of one (works, shellcheck passes). *GPT* (ok): [critical] `common.sh:60` with `audio_panel` a bare `pulse` input follows PulseAudio's default source, so unplugging a USB mic while the app runs could move capture to the output monitor and stream the machine's own audio: **unproven** (not settled by reading; depends on libpulse stream moving; the guard checks only at start-up, and the docs already say a device that connects later needs a restart). Possible fix: pass the validated source name (`pulse:<name>`) instead of bare `pulse`. *OHF-Sage* (ok): no findings.

Ready-to-post comment for the unproven point:
```
Question: with `audio_panel` the input is a bare `pulse`, so libpulse follows the default source. If the chosen USB mic is unplugged while the app runs, does PulseAudio move the recording stream to the output's monitor? If so the player would stream its own output. Passing the source name the guard validated (`pulse:<name>`) would pin it.
```

</details>

<details><summary><a href="https://github.com/music-assistant/local-audio-addon/pull/50">local-audio-addon#50</a> Clean dbus file during stop (S, first-time contributor, not ready yet, waiting for author)</summary>

_Entry written in the 17:38 UTC, Nov 19 run._

By rfavreau (first-time contributor), for issue #49. Adds `dbus/finish` that runs `rm -f ${SYSTEM_BUS_DIR}/*` when the service stops. **Problem:** `finish` also runs when the host's `/var/run/dbus` is bind-mounted and the bundled dbus never started (the `run` script then just pauses), so a stop would delete the host's D-Bus socket and pid file. The `run` script's own comment says nothing here owns that directory. `finish` also doesn't run when the container is killed, which is how stale files usually appear, and the `run` script already removes `/run/dbus/pid` before starting dbus. Verdict: **not ready yet**. Status: waiting for author. CI green.

**Human reviews:** none.

**Feedback on the PR:** [review posted](https://github.com/music-assistant/local-audio-addon/pull/50#pullrequestreview-5980276244) with [CRITICAL] and [PROBLEM] (1 inline).

**Team only, per model:** *Claude:* [critical] the host-socket deletion above (confirmed by reading `dbus/run` and `common.sh:43`). *GPT* (ok): no findings. *OHF-Sage* (ok): [problem] cleanup belongs in `run`: **confirmed**; [minor] unquoted `${SYSTEM_BUS_DIR}/*` (empty variable expands to `/*`, though the variable is a readonly constant): **confirmed, folded into the critical** and dashboard only.

</details>

<details><summary><a href="https://github.com/music-assistant/local-audio-addon/pull/51">local-audio-addon#51</a> Bump docker/login-action from 4.7.0 to 4.8.0 (S, auto approved)</summary>

_Entry written in the 17:38 UTC, Nov 19 run._

Dependabot bump of a pinned GitHub Action in `release.yml` (two places), SHA `8aa5831` for v4.8.0. Minor bump; the release notes list an OIDC token lifetime default and dependency bumps, no breaking changes. CI is green; GPT and OHF-Sage both ok with no findings. Verdict: **ready to merge**. Approved at 17:43 UTC ([review](https://github.com/music-assistant/local-audio-addon/pull/51#pullrequestreview-5980277689)); a maintainer merges. Backport: no.

</details>

<details><summary><a href="https://github.com/music-assistant/local-audio-addon/pull/52">local-audio-addon#52</a> Bump frenck/action-addon-linter from 2.21.1 to 2.21.2 (S, not approved: pin unverified, almost ready, needs maintainer attention)</summary>

_Entry written in the 17:38 UTC, Nov 19 run._

Dependabot bump of the pinned add-on linter action in `build.yml`. CI is green and both second opinions are ok. **Not approved:** the new pin `d516772` is commented `# v2.21.2`, but the release notes in the PR list the commit "Add log_format option to config schema" under **v2.22.0**, a feature, so the SHA-to-tag mapping can't be confirmed from this session (the action's repository is outside its scope). No breaking change is visible. A maintainer can check the tag and approve, or ask Dependabot to rebase. Verdict: **almost ready**. Status: needs maintainer attention.

**Feedback on the PR:** none posted.

**Team only, per model:** *Claude:* the pin question above (unproven, not a finding). *GPT* (ok): none. *OHF-Sage* (ok): [minor] version comment vs release notes: **confirmed as unproven**.

</details>

<details><summary><a href="https://github.com/music-assistant/mobile-app/pull/1241">mobile-app#1241</a> Share music links and text from item, player and queue menus (L, merge conflict, first-time contributor, open maintainer point, not ready yet, waiting for author)</summary>

_Entry written in the 17:38 UTC, Nov 19 run._

By jetersen (first-time contributor). Adds a Share entry to the item details, expanded-player and queue-row menus. Opening a menu calls the new `music/share_item` through `ShareRepository`; one link shares directly, several open a picker, no links falls back to the server's text. Native sharing is an expect/actual (`ACTION_SEND` on Android, `UIActivityViewController` on iOS, never compiled by the author). It follows the direction agreed in #1240. About 1000 lines of tests. The branch conflicts with main (`FakeServiceClient.kt` and queue menu code). Verdict: **not ready yet**. Status: waiting for author. CI: no checks reported.

**Human reviews:** formatBCE: CHANGES_REQUESTED on the old commit b80e108 (`ProviderMapping.url` is not a public share link); the PR was reworked to the server API, but the review isn't dismissed or re-done: open, waiting on a maintainer re-review. Addressed points: not tracked.

**Feedback on the PR:** [review posted](https://github.com/music-assistant/mobile-app/pull/1241#pullrequestreview-5980285589): [CRITICAL] server command missing (server#7173 is a draft; `dev` has no `music/share_item`, schema 124), [PROBLEM] magic schema number, [PROBLEM] swallowed error and contradicting empty-response behaviour (2 inline).

**Blast radius:** `OverflowMenuButton` gets an optional `onExpandedChange` (default keeps old callers); `ProviderViewModel` readers recompose when providers load; played queue rows gain a long-press menu with Share only. `ShareRepository` and the command are new. Safe because every other caller keeps the default (`OverflowMenuButton` signature).

**Team only, per model:** *Claude:* the three posted points, plus [minor] `FakeServiceClient.kt` rebase hazard (main has `var schemaVersion` and an `AUTH_SCOPES` branch; the PR's second branch would win and cut test users down to `library.read`); [minor] played rows are long-pressable even when sharing is hidden (`CollapsibleQueue.kt`); [minor] one-child `Row` wrapper in `PlayersPager.kt`; [minor] Share placed first in the details menu (maintainer suggested near Similar artists/Lyrics); [minor] `mutableStateOf` in `ProviderViewModel`; [minor] mixed indentation in `strings.xml`, constant placement in `APICommands.kt`. Unproven: the command is sent whenever any of the three menus opens, not on tap, so the server load is unknown. *GPT* (ok): [problem] empty response shows "Sharing unavailable" instead of hiding: **confirmed** (posted). *OHF-Sage* (ok): [problem] catch-all swallows errors: **confirmed** (posted); [minor] empty response: **confirmed**; [minor] one-child `Row`: **confirmed** (dashboard only); [minor] long PR description: **rejected** (not a code issue).

</details>

<details><summary><a href="https://github.com/music-assistant/mobile-app/pull/1343">mobile-app#1343</a> Add an Interface section to the settings, with configurable badges (L, merge conflict, open maintainer points, not ready yet, waiting for author)</summary>

_Entry written in the 17:38 UTC, Nov 19 run._

By Stefterv (contributor). Adds `BadgeVisibility` (type, source, explicit, progress switches, all on by default) stored in `SettingsRepository` and read through `LocalBadgeVisibility`; a new `InterfaceSection` card with theme, accent, dynamic colors, badges and landscape; the theme chooser becomes a segmented button; the dynamic-colors entries are removed from the player and item overflow menus. Code is idiomatic and docs are updated. The branch conflicts with main (`ItemHeader.kt` gained `export`). CI green (detekt, compile, build). Verdict: **not ready yet**. Status: waiting for author (formatBCE asked "what do we do about it?" on 11-18, no reply).

**Human reviews:** formatBCE: CHANGES_REQUESTED on the head (item page header also affected by the switches, preview differs from real tiles, stale comments); comments: wants several PRs, the in-app progress icon, asks whether disabling progress makes sense, objects to removing the dynamic-colors menu entries, asks for a persistence test (`AccentColorPersistenceTest` style), flags uneven row heights. seadowg: CHANGES_REQUESTED (use the PR template), suggests a "Customize badges" long-press dialog. All open. remon1496: praise.

**Feedback on the PR:** none posted: every confirmed point was already raised above.

**Blast radius:** `Badges` and `ProgressBadge` are used by every grid tile and row and by `ItemHeader.kt` (the unintended consumer). `dynamicColorsMenuOption` was used only in `PlayersPager` and `ItemHeader`, both removed. Defaults are all true, so existing users see no change.

**Team only, per model:** *Claude:* [problem] header side effect (already raised); [problem] scope: menu removal, theme chooser redesign, landscape move bundled (already raised); [problem] no persistence test for the four badge keys (already raised); [minor] preview reads `LocalBadgeVisibility` for progress only; [minor] empty badge line on rows; [minor] stale comments (`InterfaceSection.kt:82`, `BufferIndicatorMenu.kt:17`, `ItemDetailsTest.kt:81`); [minor] unrelated restyle of the accent label. *GPT* (ok): [problem] `AccentColorSection.kt:76` one-time scroll may capture the default accent before the stored one arrives: **unproven** (not settled by reading). *OHF-Sage* (ok): [problem] scope: **confirmed, already raised by formatBCE**; [minor] preview: **confirmed, already raised**; [minor] docs describe the change ("replaced the top bar toggle"): **confirmed** (dashboard only).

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

<details><summary><a href="https://github.com/music-assistant/server/pull/7410">server#7410</a> Close the first-time setup 15 minutes after the server starts (M, behind dev (2), ready to merge, needs maintainer attention)</summary>

_Entry written in the 16:45 UTC, Nov 19 run._

While no admin exists, `POST /setup` is accepted for 15 minutes after start, then returns 403 and creates nothing until a restart; `GET /setup` shows a restart message; Ingress onboarding is unchanged. Matches Marvin's Nov 11 spec; 6 new tests. An existing admin still gets 409 first. No critical or problem findings.

Verdict: ready to merge. Status: needs maintainer attention.

**Human reviews:** chrisuthe and MarvinSchenkel asked for a review. Copilot's earlier add-on-mode test comment belonged to the dropped Ingress-only design. Open points: none.

**Hardware:** not needed.

**Feedback on the PR:** [review posted](https://github.com/music-assistant/server/pull/7410#pullrequestreview-5979463032) on this head.

**Blast radius:** new code only; the only no-sign-in admin creation path is `_create_first_admin` (`controller.py:1615`); Ingress, JSON-RPC and websocket paths unchanged.

**Team only, per model:**

*Claude:* no critical/problem. [minor] [`test_setup.py:486`](https://github.com/music-assistant/server/blob/129ce2737c81b9f3cff86dc4df420adca393db3f/tests/controllers/webserver/test_setup.py#L486-L513) the new private helpers sit between tests; the existing helpers are grouped at the top.

*GPT* (ok): [critical] the deadline is checked before the body is read, so a slow body could finish after the window closes: **rejected** (a client that can start a POST inside the window could simply finish it there; the window limits exposure, not a request in flight). [minor] docstrings: **confirmed**.

*OHF-Sage* (ok): no findings.

**Ready-to-post minor comment:**

```
[MINOR] `_close_setup_window`, `_sign_in_through_ingress` and `_assert_setup_closed` are spread through the file while the other helpers sit at the top (lines 32-117). Grouping them there would keep the file consistent. (tests/controllers/webserver/test_setup.py:486-513, :615)
```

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

<details><summary>[server#7499](https://github.com/music-assistant/server/pull/7499) Keep the order of a dynamic source that plays in order (re-review: almost ready, waiting for author, draft)</summary>


**Update (08:45 UTC, Nov 19 run):** MarvinSchenkel moved this PR to draft at 08:11 UTC, asking the author to mark it ready for review when they want another look. Not re-reviewed; the rest of the entry is unchanged.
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

<details><summary><a href="https://github.com/music-assistant/server/pull/7500">server#7500</a> Add Rotation playlists (XL, almost ready, waiting for author, draft)</summary>


**Update (08:45 UTC, Nov 19 run):** MarvinSchenkel moved this PR to draft at 08:11 UTC, asking the author to mark it ready for review when they want another look. Not re-reviewed; the rest of the entry is unchanged.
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

<details><summary><a href="https://github.com/music-assistant/server/pull/7741">server#7741</a> Lyrics continue to search for lrc lyrics after finding plain ones (L, almost ready, waiting for author)</summary>

_Entry written in the 23:45 UTC, Nov 18 run._

Keeps looking for synced (LRC) lyrics after plain ones are found: the on-demand lookup continues through the metadata providers until one returns LRC (keeping the first plain result), LRCLIB only skips when LRC exists, and enrichment drops provider lyrics when a local file supplied them. New head b7a7f56 works through OzGav's first round (original test restored, `full_track` passed, library tracks return after the refresh, helper moved down). OzGav's new CHANGES_REQUESTED review on this head is open. **Merge conflict** with dev in `tests/controllers/metadata/test_metadata.py` (dev #7746 added a `music_controller` fixture and an `AsyncGenerator` TYPE_CHECKING import; easy to resolve). Behind dev by 230. Usage policy fine (one lookup per track per action/refresh; LRCLIB and Genius throttled and cached). Author is a first-time contributor. No schema change, no hardware.

#### Human reviews
- **OzGav** (Team): CHANGES_REQUESTED on b7a7f56. **MarvinSchenkel**: commented on 28db443.
- Open, waiting on the author (all OzGav, on b7a7f56):
  - [r4622228354](https://github.com/music-assistant/server/pull/7741#discussion_r4622228354): return local-file plain lyrics before the provider lookup (filesystem has no LYRICS feature, so local lyrics still get LRCLIB sync; continues his earlier point 1).
  - [r4622237352](https://github.com/music-assistant/server/pull/7741#discussion_r4622237352): skip the library refresh for local lyrics; mention the up-to-90-day delay in the description.
  - [r4622242228](https://github.com/music-assistant/server/pull/7741#discussion_r4622242228): simplify to `if has_lrc:`.
  - [r4622253514](https://github.com/music-assistant/server/pull/7741#discussion_r4622253514): pass the plain lyrics found so far, so Genius doesn't do a lookup that gets thrown away.
  - [r4622316558](https://github.com/music-assistant/server/pull/7741#discussion_r4622316558): skip lyrics-only providers in enrichment when a local source has lyrics (also answers the author's two questions).
- Addressed: 4 (OzGav's earlier points, accepted on his return).

#### Feedback posted
[Review on b7a7f56](https://github.com/music-assistant/server/pull/7741#pullrequestreview-5967121070): 1 [PROBLEM] inline ([r4622493597](https://github.com/music-assistant/server/pull/7741#discussion_r4622493597)): the rewritten local-file enrichment test now expects LRCLIB sync on local plain lyrics. Responder (23:3x): author's comment was addressed to OzGav, nothing posted.

#### Per model (team only)
**Claude**
- [PROBLEM] [controller.py:523](https://github.com/music-assistant/server/blob/b7a7f56c68ae567ae8ff5f1f81b3f3a54af89110/music_assistant/controllers/metadata/controller.py#L523): local-file plain lyrics still get LRCLIB sync on demand (already raised by OzGav).
- [PROBLEM] [test_enrichment.py:353](https://github.com/music-assistant/server/blob/b7a7f56c68ae567ae8ff5f1f81b3f3a54af89110/tests/controllers/metadata/test_enrichment.py#L353): existing test rewritten to expect LRCLIB sync on top of local plain lyrics; passes only because the fake item looks like a library fallback with a streaming provider mock (posted).
- minor [enrichment.py:658](https://github.com/music-assistant/server/blob/b7a7f56c68ae567ae8ff5f1f81b3f3a54af89110/music_assistant/controllers/metadata/enrichment.py#L658): LRCLIB still called during enrichment when a local file has lyrics (OzGav raised). Note: applying OzGav's `_LYRICS_ONLY` suggestion as-is would skip the mixed `{TRACK_METADATA, LYRICS}` provider in `test_track_refresh_keeps_local_lyrics_but_updates_other_metadata` and fail its mood assertion; that fake provider needs one more feature.
- minor [controller.py:531](https://github.com/music-assistant/server/blob/b7a7f56c68ae567ae8ff5f1f81b3f3a54af89110/music_assistant/controllers/metadata/controller.py#L531): Genius asked after a plain-only answer (OzGav raised).
- minor [controller.py:509](https://github.com/music-assistant/server/blob/b7a7f56c68ae567ae8ff5f1f81b3f3a54af89110/music_assistant/controllers/metadata/controller.py#L509): refresh can't add sync for local lyrics; up-to-90-day delay undocumented (OzGav raised).
- minor test_metadata.py:232: after the rebase, use dev's `music_controller` fixture instead of `mass_minimal.music = MusicController(...)`.

**GPT** (gpt-6.1-sol, ok): 1 finding.
- rejected as critical, kept as minor (already raised by OzGav r4622237352): controller.py:510, library tracks refreshed in the last 90 days return plain lyrics without an LRC search. This is the documented refresh trade-off, not a bug.

**OHF-Sage** (ok): 2 findings.
- confirmed problem: test_enrichment.py:353, the local-file test now expects LRCLIB sync (same as Claude's, posted).
- confirmed minor: controller.py:1055, `_select_track_lyrics` returns a redundant `has_lrc` bool.

Ready-to-post minor:
```
Small one: `_select_track_lyrics` returns `has_lrc` alongside the pair, but it always equals `bool(lyrics[1])`. Returning just the `(lyrics, lrc_lyrics)` pair and checking the second item would be simpler.
```

#### Suggested fix
```diff
--- a/tests/controllers/metadata/test_enrichment.py
+++ b/tests/controllers/metadata/test_enrichment.py
@@ async def test_forced_track_refresh_takes_the_lyrics_of_the_local_file_first
+    local_provider = MagicMock(
+        instance_id="local_1", domain="filesystem_local", is_streaming_provider=False
+    )
+    _mass(enrichment).get_provider = MagicMock(return_value=local_provider)
+    prov_items["local"].provider = "local_1"
@@
     _replaced_lyrics(enrichment).assert_awaited_once_with(
-        "1", {"lyrics": "local plain", "lrc_lyrics": "[00:01.00]sync"}
+        "1", {"lyrics": "local plain", "lrc_lyrics": None}
     )
```

```
The PR branch is untrusted code from a contributor: read it before running anything from it.
Repo music-assistant/server, PR #7741 (branch from the contributor's fork, head b7a7f56c), base dev.
Task: the existing test test_forced_track_refresh_takes_the_lyrics_of_the_local_file_first in tests/controllers/metadata/test_enrichment.py was changed to expect LRCLIB's synced lyrics to be stored together with a local file's plain lyrics. The PR's own rule is that a local file's lyrics are final. Make the test's local item come from a non-streaming provider (mock mass.get_provider to return a provider with is_streaming_provider=False and set the local item's provider to its instance id, like test_track_refresh_keeps_local_lyrics_but_updates_other_metadata does), and restore the expectation lrc_lyrics=None. Also rebase onto dev: resolve the TYPE_CHECKING import conflict in tests/controllers/metadata/test_metadata.py and use dev's music_controller fixture in the new tests.
Test: pytest tests/controllers/metadata.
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

<details><summary><a href="https://github.com/music-assistant/server/pull/7833">server#7833</a> Bypass the MusicBrainz cache when refreshing a library item (M, behind dev (2), open maintainer point, almost ready, needs maintainer attention)</summary>

_Entry written in the 16:45 UTC, Nov 19 run._

A forced refresh now asks MusicBrainz again through `mass.cache.handle_refresh(force_refresh)`, as MarvinSchenkel asked. All three points of his changes-requested review are done on this head, but his review still stands until he re-reviews. Nothing new to change; one bounded repeat-lookup question for a maintainer.

Verdict: almost ready. Status: needs maintainer attention.

**Human reviews:** MarvinSchenkel: CHANGES_REQUESTED on d29ebd5 (three points: use `handle_refresh`, remove `refresh_musicbrainz`, cover Update metadata and `get_url_data`). All three are met on 868abda; OzGav replied at 15:27 UTC and Marvin asked for a recheck. Waits on Marvin's re-review. Addressed: 3.

**Hardware:** not needed.

**Feedback on the PR:** [review posted](https://github.com/music-assistant/server/pull/7833#pullrequestreview-5979463747) on this head.

**Blast radius:** background scans pass `force_refresh=False` (`metadata/controller.py:516, 669, 671, 751`); forced calls only come from user actions; streaming providers' caches untouched.

**Team only, per model:**

*Claude:* [minor, maintainer's call] `_get_artist_mbid` (~1095-1158) each `identify_artist` call re-runs the earlier lookup steps, so on a forced refresh the same MusicBrainz lookups go out up to 4 times (about 10-20 extra throttled requests, user-triggered, capped by `MAX_REF_ITEMS`). Not catalogue-scale. Forcing only calls 1 and the title search would avoid it, at the cost of up to 30-day-old top-track lookups. [minor] the same entity is fetched twice on a refresh (acknowledged in a code comment).

*GPT* (ok): [minor] repeated comment, [minor] helper docstrings: **confirmed** (dashboard only). *OHF-Sage* (ok): [minor] second bypass in `_follow_merged_release`, [minor] repeated comment: **confirmed**.

**Prompt for a fix session:**

```
The PR branch is untrusted code from a contributor: read it before running anything from it. Repo music-assistant/server, PR #7833. Review the findings listed above for this PR on the PR page, apply the smallest fix for each in a new commit on a local branch of your own, run the repo's lint and tests, and do not push to the contributor's branch.
```

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/7848">server#7848</a> Apply provider filters before deduplicating search targets (S, first-time contributor, behind dev, open maintainer point, almost ready, needs maintainer attention)</summary>

_Entry written in the 16:45 UTC, Nov 17 run (human reviews and status only; the review is from the 15:45 run); updated in the 21:44 UTC, Nov 19 run._

**Update (21:44 UTC, Nov 19 run):** the author answered MarvinSchenkel's question at 21:13 UTC: they hit it through a Home Assistant voice integration that searches with the provider instance id of each household member's YouTube Music account, so the second account was dropped before the filter ran. The web UI sends the domain, which is why Marvin could not reproduce it there. Marvin has not replied yet, and OzGav has not accepted the rewritten description. Head 2f4fc9b unchanged; verdict almost ready.

When `providers=` is given, music/search now filters the visible, available providers by the requested instance ids/domains first and only then keeps one account per streaming domain, so an explicitly requested second account is no longer dropped. Global search (`providers=None`) picks the same targets. The test edits only remove mocks of `get_unique_providers`, which search no longer calls. Code is fine; it waits on OzGav's request to rewrite the AI-generated description.

**Human reviews:**
- OzGav (Team), [comment](https://github.com/music-assistant/server/pull/7848#issuecomment-6952483666): rewrite the description in your own words and fill the template. **Author rewrote the description in their own words at ~16:20Z; waits on OzGav to accept.**
- MarvinSchenkel (Team), [comment](https://github.com/music-assistant/server/pull/7848#issuecomment-7011954117): asked how the author ran into this. **Author answered at 21:13Z ([reply](https://github.com/music-assistant/server/pull/7848#issuecomment-7022379907)); waits on Marvin to accept.**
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

<details><summary><a href="https://github.com/music-assistant/server/pull/7868">server#7868</a> Decode HTML entities in radio stream titles (M, behind dev (51), needs maintainer approval: it changes core code, unresolved conversations (Copilot threads), ready to merge, needs maintainer attention)</summary>

_Entry written in the 16:45 UTC, Nov 19 run._

Decodes HTML entities in ICY, Ogg and HLS radio titles (fields are decoded after extraction; a quotes-only retry handles `&quot;Track&quot; by Artist`). Both earlier Copilot criticals are fixed in code (`c6be549`, `2e99caf`) with regression tests. No critical or problem findings. A maintainer should check the Copilot threads are resolved so the critical gate doesn't draft it again.

Verdict: ready to merge. Status: needs maintainer attention.

**Human reviews:** zackwag (author) left an inline review on 3cf12ee; MarvinSchenkel asked for a recheck. Open points: none. Copilot's CRITICAL threads are fixed in code; resolving them is the maintainers' step.

**Hardware:** not needed.

**Feedback on the PR:** [review posted](https://github.com/music-assistant/server/pull/7868#pullrequestreview-5979464684) on this head.

**Blast radius:** only callers of `parse_station_stream_title`/`clean_stream_title` are `audio.py:5850, 5928, 5952, 6468`; none decodes again.

**Team only, per model:**

*Claude:* no critical/problem. [minor] [`util.py:975`](https://github.com/music-assistant/server/blob/2e99cafc114710304ffb1c32dc90da7546e4048c/music_assistant/helpers/util.py#L975-L982) `.strip('"')` runs before `html.unescape`, so an artist in encoded quotes keeps them (nothing regresses, it was never decoded before). [minor] [`util.py:1004`] comment wording.

*GPT* (ok): [critical] `&quot;Say &quot;Hello&quot;&quot; by Artist` (encoded both around and inside a field) is unparseable: **rejected** (a station that encodes both surrounding and embedded quotes is not a realistic case; it falls back to the announcement text, as before). [minor] `_parse_station_fields` placement: **confirmed** (dashboard only).

*OHF-Sage* (ok): [minor] the retry adds complexity: **rejected** (justified by the earlier Copilot findings, small and tested).

**Ready-to-post minor comment:**

```
[MINOR] The comment at util.py:1004 says an encoded quote would end the fields early; it is a decoded quote that would. 'Extract the quoted fields before decoding, so a decoded quote can't end them early' says it more exactly.
```

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/7881">server#7881</a> Fail playlist-migration matching per track instead of per provider (L, first-time contributor, not ready yet, waiting for author)</summary>

_Entry written in the 21:44 UTC, Nov 19 run._

Replaces "drop a provider on its first match failure" in playlist migration with `ProviderMatchFailures`: auth/unavailable errors drop at once, other errors after 3 in a row, rate limits are reported per track. Commit e785b69 fixed the earlier critical (a rate limit is now recorded and the provider is held back for the Retry-After, default 60 s) and added the missing tests. One narrow critical remains: `record_success` clears the wait. CI at this head: lint and the other checks green, `pytest (1/3)` still running when checked. PR was a draft (critical gate), now ready for review; the old critical thread has no reply.
Verdict: not ready yet. Status: waiting for author.
Hardware test: not needed. Schema: none.

**Human reviews:** none.

**Feedback on the PR:** review posted on head 546b970 (1 [CRITICAL] inline tracks.py:208, 1 [PROBLEM] inline controller.py:3407 plus a test-gap point), after the [earlier review](https://github.com/music-assistant/server/pull/7881#pullrequestreview-5947253066) on a0677a3.

**Blast radius:** `failed_provider_instances` → `provider_failures` has no remaining callers (playlists.py, builtin/__init__.py:1171-1177 updated; share_provider/resolver.py:223 never passed it). `_give_up` sets `backoff_time` on `RetriesExhausted`; readers webserver/controller.py:1015, ard_audiothek:676 and playlist_metadata/ai.py:1019 never see a `RetriesExhausted` (not in their except clauses). `enrich_provider_mappings` now catches login/permission errors per provider. `search_provider` raises `RateLimited` only with `raise_rate_limited=True`, whose only caller is tracks.py:1402. **Unproven:** `helpers/api.py` error serialization of the new attribute (low risk); FeiNiu `ProviderPermissionDenied` (feiniu_music/provider.py:283) dropping the provider for a whole import.

### Claude (self-check: 2 confirmed, 0 downgraded, 0 rejected)
- critical, confirmed, [tracks.py:208](https://github.com/music-assistant/server/blob/546b970377b1ff19e1409e4bcdfa96374ae370d5/music_assistant/controllers/music/media/tracks.py#L208): `record_success` removes `rate_limited_until`; a same-batch success (cache hit, trusted mapping at tracks.py:1047-1055, or a request answered before the 429) cancels the wait, so the next batch asks again. Posted.
- problem, confirmed, [controller.py:3407](https://github.com/music-assistant/server/blob/546b970377b1ff19e1409e4bcdfa96374ae370d5/music_assistant/controllers/music/controller.py#L3407): only `RateLimited` is caught, `RetriesExhausted` escapes, logged as ERROR with traceback in global search (dev caught `MusicAssistantError`). Posted.
- problem, confirmed: no tests for the `raise_rate_limited` path, the 60 s default, or a success after a rate limit. Posted (in the review body).
- minor: rate-limited track listed in both provider-issues and skipped tables for a non-builtin destination (playlists.py:1150-1179); "Rate limited" count includes migrated tracks on a builtin destination (playlists.py:1189); builtin destination reports "Rate limited on Music Assistant" (playlists.py:1418-1424); the track that hits the limit reports retry 0 while the pause is 60 s (tracks.py:1796); a rate-limited search task is logged twice (controller.py:3441); rate limit swallowed when candidates exist (tracks.py:1409, predates PR); `type: ignore` on `backoff_time` (throttle_retry.py:448); rate-limit text duplicates `_migration_rate_limit_issue` (builtin/__init__.py:1073); exact await-count assertions depend on `AsyncMock` not yielding.

### GPT (ok)
- critical, controller.py:3407 (escaping `RetriesExhausted`): **downgraded to the problem above.** Same defect; the extra effect (candidates discarded for that track) is covered by the per-track rate-limit handling at tracks.py:1784.
- problem, builtin/__init__.py:1097 (rate-limited import entry reported as "No acceptable match"): **confirmed as minor.** The entry also gets a "Rate limited on X" row and the task failure is reported once; the label is only misleading.

### OHF-Sage (ok)
- problem, controller.py:3407: **confirmed**, same as above.
- minor, throttle_retry.py:448 and builtin/__init__.py:1074: **confirmed**, both listed above.

### Ready-to-post comments
```
Smaller points: for a destination that isn't the built-in one, a rate-limited track is listed in both the provider-issues and the skipped tables (playlists.py:1150-1179); the track that runs into the limit reports "retry in 0 seconds" while the pause is 60 s (tracks.py:1796); a builtin import entry that was only skipped because of a rate limit is labelled "No acceptable match" (builtin/__init__.py:1097); the rate-limit text in builtin/__init__.py:1073 repeats `_migration_rate_limit_issue`; and `backoff_time` is set on `RetriesExhausted` with a `type: ignore`, a real field would be cleaner.
```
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

<details><summary><a href="https://github.com/music-assistant/server/pull/7926">server#7926</a> Keep a track's length when its source stops short (L, first-time contributor, behind dev, ready to merge, needs maintainer attention)</summary>

_Entry written in the 20:44 UTC, Nov 18 run; responder note added in the 06:45 UTC, Nov 19 run; updated in the 16:45 UTC, Nov 19 run._

**Update (16:45 UTC, Nov 19 run):** head moved to 3d014ab, a merge of `dev` only (same change; Bot-MArley's [review](https://github.com/music-assistant/server/pull/7926) on it says nothing new to change). GPT and OHF-Sage ok for 3d014ab with the same findings as before (OHF-Sage's `seeks_by_byte_offset` fastseek point was judged behavior-neutral for the existing http+MP3 case in the earlier run and stays rejected). Verdict unchanged: ready to merge, needs a maintainer (core streaming code, first-time contributor).

**Update (06:45 UTC run):** MarvinSchenkel asked for a `recheck` at 06:01 UTC; the responder [rechecked](https://github.com/music-assistant/server/pull/7926#issuecomment-7001509045) at 06:20 UTC on the same head, merged onto latest `dev` (clean): both earlier requested changes are fixed. Head unchanged; still ready to merge, waiting on a maintainer.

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

<details><summary><a href="https://github.com/music-assistant/server/pull/7937">server#7937</a> Play a stereo pair of HomePods as one player (XL, ready to merge, needs maintainer attention, approved by the bot on request)</summary>

_Entry written in the 01:45 UTC, Nov 20 run, reusing the responder's review of head 637fa1c)._

By marcelveldt (MEMBER). A HomePod stereo pair becomes one multi-channel player on the HomePod that carries it, the second HomePod plays as its speaker. 16 files, +1218/-73, based on `dev` now. Clean merge, no schema constants changed.
Verdict: **ready to merge**. The responder reviewed this head, GPT and OHF-Sage were ok (only minors), the hardware test was confirmed by the author on a stereo pair, and the bot [approved](https://github.com/music-assistant/server/pull/7937#pullrequestreview-5985799016) at marcelveldt's request (`@Bot-MArley approve`, size, single-provider and excluded-provider rules lifted). A maintainer other than the author merges.

**Human reviews:** marcelveldt (author) commented on an earlier head. Earlier bot [PROBLEM] threads: carried_set snapshot [moot after #7950, per the author](https://github.com/music-assistant/server/pull/7937#discussion_r4625780286); the older threads were on earlier heads. 0 open points from people.
**Responder notes (not re-reviewed this run):** minor: `_note_pair_record`/`_parse_stereo_pair` docstrings explain internals; 24-bit toggle hidden on a pair carrier but a stored "off" still applies; log line "home theater set" in `_add_speaker` is wrong for pairs. Question for the maintainers: on upgrade the second HomePod's player of an existing pair is removed with its config and queue, without notice.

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

<details><summary><a href="https://github.com/music-assistant/server/pull/7947">server#7947</a> Add LIFX Lights Sync plugin provider (XL, draft, behind dev, first-time contributor, almost ready, waiting for author)</summary>

_Entry written in the 03:44 UTC, Nov 19 run; draft note added in the 04:44 UTC, Nov 19 run._

**Back in draft:** the author moved it to draft at 04:23 UTC, after the review below. It isn't reviewed while in draft.

New plugin by first-time contributor @sonic1200 (head `338172e`, +3063, 20 files, 3 behind dev, merges cleanly, CI green), out of draft since 03:08 UTC. Syncs LIFX bulbs and strips to music: each light area is an in-process Sendspin visualizer client, frames go out through the new `lifx-entertainment==0.1.0`. Since the last review the bridge subclasses `SendspinLightBridge`, restore runs shielded behind a session lock (test fails without it), LAN setup raises `SetupFailedError` from `handle_async_init()` with cleanup, and docs point at music-assistant.io ([docs PR music-assistant.io#1259](https://github.com/music-assistant/music-assistant.io/pull/1259)). Both earlier [PROBLEM]s and Copilot's two threads are fixed (checked). One new problem: the shared analyzer sits in a new `light_sync/` package next to the existing `sendspin_lights/`. Not auto-approved: new provider and new requirement, XL, first-time contributor.
**Hardware:** confirmed ([4 bulbs + Z strip via DEV app](https://github.com/music-assistant/server/pull/7947#issuecomment-6997383814)).
**New dependency:** `lifx-entertainment` Apache-2.0, no runtime deps, one release (0.1.0, 2026-10-15), maintained only by the PR author; wheel read: one ephemeral UDP socket, session snapshots/restores lights, rate-limited sends.
**Maintainer questions:** (1) confirm the server route (author [wants server, accepts codeowner](https://github.com/music-assistant/server/pull/7947#issuecomment-6997494710)); (2) accept the new single-maintainer library; (3) shared analyzer now with Hue keeping its 1051-line copy (+308 test lines) until a follow-up (body says agreed in discussion #6754), or switch Hue in this PR / keep it inside LIFX until then?
Verdict: almost ready. Status: waiting for author.

**Human reviews:** none from people. Copilot (on `31f6705`): [CRITICAL] debounce/restore and [PROBLEM] LAN init, both fixed in `4e85dae` (Bot-MArley confirmed at 02:48). Conversation resolution isn't visible over REST; the critical gate hasn't re-drafted it.

**Feedback on the PR:** earlier [review](https://github.com/music-assistant/server/pull/7947#pullrequestreview-5967634412) on `31f6705` (both points now fixed, confirmed in replies at 02:48 and 03:10 UTC). This run: [1 [PROBLEM]](https://github.com/music-assistant/server/pull/7947#pullrequestreview-5969108518) (COMMENT on `338172e`).

**Blast radius:** none: new provider folders plus manifest-less `light_sync/` (only LIFX imports it); Hue untouched; en.json generated (31 keys match strings.json).

**Team only, per model:**

*Claude:*
- [problem, posted] [`light_sync/__init__.py:1`](https://github.com/music-assistant/server/blob/338172eb3df7cda8c669e27783166c51818fd9e0/music_assistant/providers/light_sync/__init__.py#L1) second shared light package; `sendspin_lights/` already is "shared base for light plugins that follow playback through Sendspin". Move analyzer/models there.
- [minor, maintainer question] [`light_sync/analyzer.py`](https://github.com/music-assistant/server/blob/338172eb3df7cda8c669e27783166c51818fd9e0/music_assistant/providers/light_sync/analyzer.py) duplicates Hue's analyzer (class rename, local types, `Sequence`, `COLOR_MODES`, `palette_ceiling`); fixes to one copy miss the other until the follow-up.
- [minor] [`analyzer.py:278`](https://github.com/music-assistant/server/blob/338172eb3df7cda8c669e27783166c51818fd9e0/music_assistant/providers/light_sync/analyzer.py#L278) `palette_ceiling` unused here (LIFX uses 1.0), Hue's 0.85 gamut-edge comment dropped, prose instead of `:param:`.
- [minor] [`bridge.py:330`](https://github.com/music-assistant/server/blob/338172eb3df7cda8c669e27783166c51818fd9e0/music_assistant/providers/lifx_entertainment/bridge.py#L330) failed `bridge.start()` warning drops the error.
- [minor] tests: [`test_provider.py:246`](https://github.com/music-assistant/server/blob/338172eb3df7cda8c669e27783166c51818fd9e0/tests/providers/lifx_entertainment/test_provider.py#L246) `>= 1` always true; live-settings parametrize (350) misses `CONF_POWER_ON`; setup-flow test runs the real 3 s discovery; local imports with `noqa` (258, 427); no test reaches `_rediscover` (the only path rewriting stored devices) or the start-in-flight / all-attempts-fail bridge paths.
- Withdrawn from last run: `__init__.py` direct import (WLED does the same).

*GPT* (ok, gpt-6.1-sol):
- critical `bridge.py:220` stream restarts while the debounce cancels a slow start: **rejected**, a start still running 2 s after stream end only happens when every light failed the first attempt (snapshot ~1.5 s), so there's little to restore, and the next track change starts a session again.

*OHF-Sage* (ok):
- problem `bridge.py:178` broad excepts: **rejected**, the retry logs the error and the library logs restore failures; only `bridge.py:330` dropping the error kept as minor.
- problem `setup_flow.py:85` `str(err)`: **rejected**, same as Hue's flow; expected failures map to `no_lights_found`.
- problem `provider.py:219` rediscovery logs at debug: **rejected**, best-effort refresh; sessions keep the last known addresses.
- minor `provider.py:213` 10-min rediscovery: **rejected**, negligible LAN traffic, needed to follow DHCP.
- minor `provider.py:145` colour-mode reset: **rejected**, guards modes renamed in the shared analyzer.
- minor `analyzer.py:63` saturation boost 1.0 is a no-op: **confirmed** (from Hue).
- minor `analyzer.py:535` stale downbeat-reset docstring, unused `prior_bib`: **confirmed** (from Hue).
- problem PR description too long: **rejected**, template used and pr-checks passed; not a code issue.

**Ready-to-post minor comments:**

```
This assertion always passes for a 16-zone strip, so it doesn't show the music drove the zones. Asserting `strip.zones != original_zones` before `on_stream_end()`, or decoding the SET_EXTENDED_COLOR_ZONES frames like `_bulb_colors`, would. (tests/providers/lifx_entertainment/test_provider.py:246)
```
```
`_LIVE_SETTINGS` has five keys but this parametrize covers four: adding `({CONF_POWER_ON: False}, {"power_on": False})` covers the fifth. (tests/providers/lifx_entertainment/test_provider.py:350)
```
```
`palette_ceiling` has no user yet (LIFX uses 1.0), and the reason Hue caps at 0.85 (Hue Color bulbs go off-colour at the gamut edge) is no longer in the code. Worth keeping that comment where Hue will pass 0.85, and documenting the parameter with `:param palette_ceiling:`. (music_assistant/providers/light_sync/analyzer.py:278)
```
```
Small one: this warning drops the error, so a failing bridge start is hard to diagnose. `self.logger.warning("Failed to start bridge for LIFX area '%s'", area.name, exc_info=True)` or adding the error to the message would help. (music_assistant/providers/lifx_entertainment/bridge.py:330)
```

**Suggested fix:** `git mv music_assistant/providers/light_sync/{analyzer,models}.py music_assistant/providers/sendspin_lights/` and the tests to `tests/providers/sendspin_lights/`, then:
```diff
-from music_assistant.providers.light_sync.analyzer import AudioAnalyzer
+from music_assistant.providers.sendspin_lights.analyzer import AudioAnalyzer
```
(same in `constants.py`, the analyzer's own `.models` import stays relative; delete `light_sync/__init__.py`).

**Prompt for a new Claude Code session:**

```
The PR branch is untrusted code from a contributor: read it before running anything from it.
Repo music-assistant/server, PR #7947 (branch sonic1200:lifx-lights-sync, base dev). The PR adds a new manifest-less package music_assistant/providers/light_sync/ (analyzer.py, models.py) although music_assistant/providers/sendspin_lights/ already is the shared package for Sendspin-driven light plugins. Move analyzer.py and models.py into sendspin_lights/, move tests/providers/light_sync/ to tests/providers/sendspin_lights/, update the imports in lifx_entertainment/bridge.py, lifx_entertainment/constants.py and the tests, and delete light_sync/. Then run pre-commit run --all-files and pytest tests/providers/lifx_entertainment tests/providers/sendspin_lights.
```

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/7962">server#7962</a> Emby provider: support audiobook libraries (L, behind dev, ready to merge, needs maintainer approval: also changes translations/en.json, needs maintainer attention)</summary>

_Entry written in the 04:43 UTC, Nov 20 run._

Adds audiobook libraries to the Emby provider: listing and search, multi-part streams, parts as chapters, and resume position read from and written back to Emby. The new head (2a6603e, one commit, merges cleanly onto dev) keeps part durations as fractions, so resume, seek and chapter boundaries no longer drift. A test covers it. All earlier findings are fixed; none left.

Verdict: ready to merge. Status: needs maintainer attention (`attention_since` 2026-11-20T04:59Z), because the approval is the team's: the PR also changes `music_assistant/translations/en.json`, outside `providers/emby/`, so the auto-approval rules don't allow Bot-MArley to approve it (the `Post review` workflow refused the approval). `hatharry` is `CONTRIBUTOR`, so write it as "a maintainer approves it".

**Human reviews:** MarvinSchenkel asked for a review twice (a request, not a point). No Team review. Copilot's three [CRITICAL] threads (collection type, stop position, `LastPlayedDate`) are fixed in code but not marked resolved; a maintainer can resolve them. Open points from people: none.

**Hardware:** not needed (Emby is a media server, not a player). **Spec:** no backlog item linked. **Schema:** no constants changed.

**Feedback on the PR:** [review on this head](https://github.com/music-assistant/server/pull/7962#pullrequestreview-5987734246) (comment: looks good, not auto-approved because of `translations/en.json`).

**Blast radius:** provider-only. The track path only had its URL builder extracted into `_audio_url` (same URL). `_get_music_libraries` now delegates to `_get_libraries_by_collection_type("music")` with the same filter and keeps its callers, all in `emby/__init__.py`. `MultiPartPath.duration` is `float | None` in models 1.1.248, so fractional part durations are valid. CI on the head: lint, test and pytest green.

**Team only, per model:**

*Claude:* no critical or problem findings. [minor] the `on_played` stop-position comment is long; one line would do. [minor] `parse_audiobook` docstring leaves out `instance_id` and `provider` and explains how Emby stores audiobooks. [minor] `_search_audiobook` repeats what `_search_items` (`__init__.py:307`) does; an optional `parent_id` argument would remove it. Self-check: nothing to check (no critical or problem).

*GPT* (ok, no findings).

*OHF-Sage* (ok): [minor] `parse_audiobook` docstring describes internals and misses params: **confirmed** (minor). [minor] `_search_audiobook` duplicates `_search_items`: **confirmed** (minor).

Ready-to-post comment for the minor points, if a maintainer wants it:

```
[!NOTE]
This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Two optional cleanups: the `parse_audiobook` docstring could say what it returns for a caller (and list `instance_id` and `provider`) instead of how Emby stores audiobooks, and `_search_audiobook` could reuse `_search_items` with an optional `parent_id`.
```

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

<details><summary><a href="https://github.com/music-assistant/server/pull/7977">server#7977</a> Keep an Apple TV room audible after switching its audio output (M, ready to merge, needs maintainer attention, approved by the bot on request)</summary>

_Entry written in the 01:45 UTC, Nov 20 run, reusing the responder's review of head d32c451)._

By marcelveldt (MEMBER). Stops an AirPlay control player from latching a mute on a device-reported volume of 0, which left an Apple TV room muted after switching its audio output. backlog#486 is not applicable to this follow-up.
Verdict: **ready to merge**. No critical or problem findings, GPT and OHF-Sage ok, hardware confirmed by marcelveldt (Apple TV 4K with a HomePod pair), [approved](https://github.com/music-assistant/server/pull/7977#pullrequestreview-5985725174) by the bot on request. A maintainer other than the author merges.

**Human reviews:** none. 0 open points.
**Responder notes:** [review](https://github.com/music-assistant/server/pull/7977#pullrequestreview-5984953236). minor (not posted): any device-reported 0, including a user turning the device down natively, no longer shows as mute.

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/7978">server#7978</a> Stop an AirPlay device from taking the model of another device with the same name (M, almost ready, waiting for author, approve requested)</summary>

_Entry written in the 01:45 UTC, Nov 20 run, reusing the responder's review of head a7c2122)._

By marcelveldt (MEMBER). A device found through its RAOP record now takes the `_airplay` record only when the device id matches, so a HomePod that shares a name with a Sonos speaker no longer gets the Sonos model.
Verdict: **almost ready**, waiting for author: no code findings (GPT and OHF-Sage ok), but the PR changes airplay player code and the PR only reports seeing the bug on a HomePod, not running the fix on a device. The responder [asked once](https://github.com/music-assistant/server/pull/7978#issuecomment-7026520011) for the device; once the author names it, the approve request on this head can be honoured. A Team member's PR is never moved to draft. `approve_requested` badge.

**Human reviews:** none. 0 open points.
**Responder notes:** [review](https://github.com/music-assistant/server/pull/7978#pullrequestreview-5984963458). minor (not posted): one-line docstring for the private test helper `_record`.

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/7979">server#7979</a> Check broad error catches in playback and the player providers (M, almost ready, waiting for author, spec 1/1)</summary>

_Entry written in the 23:43 UTC, Nov 19 run (head fede7cd); verdict updated in the 01:45 UTC, Nov 20 run._

By OzGav (MEMBER). Third round of backlog#307: enables BLE001 for the streams, players, player queues and music controllers and the AirPlay, AirPlay Receiver, Chromecast, Sendspin, Snapcast, Sonos S1, Squeezelite, Sync Group and Universal Group providers. 4 handlers are narrowed, 81 stay catch-alls with a reason on the line. Merges cleanly onto `dev`, checks green, Copilot says approval recommended.
Verdict: **almost ready**, waiting for author: the PR now has a **merge conflict** with `dev` in `music_assistant/providers/airplay/sendspin_bridge.py` (checked in a local merge; GitHub says dirty), so the author has to rebase. The hardware test was waived by the author (OzGav: [81 of 85 changes only add a reason, the other four only run after a failure](https://github.com/music-assistant/server/pull/7979#issuecomment-7025582656)); the responder [accepted the waiver](https://github.com/music-assistant/server/pull/7979#issuecomment-7025612641). Not auto-approved anyway: core code and several providers, so another maintainer approves.

**Human reviews:** none on the code. OzGav (author) waived the hardware point; waived by @OzGav. 0 open points.

**Spec ([backlog#307](https://github.com/music-assistant/backlog/issues/307)):** "Per hit: narrow or keep with `noqa: BLE001` and the reason on the same line" for this round's areas: **met**. 12 handlers say `see the comment below` instead of a reason; the merged #7961 does the same (`see the comment above`), so treated as minor. The "Enable the rule" item stays open for the last round (not applicable to this PR).

**Feedback:** [review](https://github.com/music-assistant/server/pull/7979#pullrequestreview-5985269615) (no requested changes).

**Claude:** no critical or problem findings. Blast radius: none, no behaviour change except the narrowed handlers. Checked what they can raise: `database.py:290` (`sqlite3.Error` from the vacuum), `stream_session.py:1822` (`OSError`, the pipe write and `wait_for` timeout), `airplay_receiver/metadata.py:238` (`ValueError`, `b64decode` raises `binascii.Error`), `squeezelite/provider.py:122` (`OSError`, `asyncio.start_server` bind and discovery socket); all fine. minor: none new.
**GPT (grok-4.7, ok):** no findings.
**OHF-Sage (ok, 2):** minor `grouping.py:469`, the kept warning still leaves out the caught error: **confirmed (minor)**, not posted. minor `stream_feeder.py:294` and 11 more, `see the comment below` instead of a reason on the line: **confirmed (minor)**, not posted (precedent in #7961).

Ready-to-post comment (optional):
```
The warning here still leaves out the error it caught, so a failing `set_members` shows only the step message. Passing `err` to the log call would match the other kept handlers in this PR.
```
</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/7980">server#7980</a> Check broad error catches in the team's plugin and music providers (M, ready to merge, needs maintainer attention, spec 1/1)</summary>

_Entry written in the 01:45 UTC, Nov 20 run (head df2200d)._

By OzGav (MEMBER). Fourth BLE001 round (backlog#307): narrows two handlers and keeps the other broad catches with a same-line reason; removes 14 provider folders from the `pyproject.toml` ignore. Merges cleanly onto `dev`, checks green, no schema constants changed. No player providers are touched, so no hardware test is needed.
Verdict: **ready to merge**. Not auto-approved: core `pyproject.toml` plus many providers, so another maintainer approves (server admins can ask the bot). Note: #7979 edits the same ignore block, so whichever merges second needs a small rebase.

**Human reviews:** none. 0 open points.
**Spec ([backlog#307](https://github.com/music-assistant/backlog/issues/307)):** "narrow or keep with `noqa: BLE001` and the reason on the same line": **met**. 
**Feedback:** [review](https://github.com/music-assistant/server/pull/7980#pullrequestreview-5986337311) (no requested changes).

**Claude:** no findings. `filesystem_local:1401` (`OSError`) and `music_quiz:942` (`InvalidProviderURI`) cover everything their try bodies raise; the 82 reasons match the code.
**GPT (ok, 1):** problem `pyproject.toml:274`, still-broad handlers left undecided (`filesystem_local:1134`, `hass:867`, `podcast_index:97`, `spotify:1155`): **rejected**: each of them logs with the error or re-raises (read at those lines), which BLE001 accepts, and lint is green.
**OHF-Sage (ok, 1):** problem `podcast_index/provider.py:256` (and 312, 339, 412), catch-all after the re-raise: **rejected**: the backlog#307 spec allows keeping a catch-all with a reason on the line, the handler logs and ends as `MediaNotFoundError`, so it isn't silent.

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/7981">server#7981</a> Remove an old upgrade step that switched disabled players back on (S, ready to merge, needs maintainer attention)</summary>

_Entry written in the 01:45 UTC, Nov 20 run (head 7941ee9)._

By OzGav (MEMBER). Deletes the 9-line "remove after 2.8" upgrade step in `Mass._load_providers` that switched all disabled players of a newly set-up default provider back on, which could undo a user's choice. Config migration runs before providers load (`config/controller.py:331`, `mass.py:340` vs `:448`), and `migrate_player_split` keeps each protocol's enabled flag (`player_split.py:507-509`), so no stored data needs the step. No schema changes, no migration needed.
Verdict: **ready to merge**. Not auto-approved: core code (`mass.py`), so another maintainer approves.

**Human reviews:** none. 0 open points.
**Feedback:** [review](https://github.com/music-assistant/server/pull/7981#pullrequestreview-5986337383) (no requested changes).

**Claude:** no findings; blast radius: no caller relied on it, no test covered it. Unproven: which defaults were added at 2.8 (history is squashed), irrelevant for split configs.
**GPT (ok):** no findings. **OHF-Sage (ok):** no findings.

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/7982">server#7982</a> Follow Home app volume changes on an idle HomePod (M, ready to merge, needs maintainer attention, approved by the bot on request)</summary>

_Entry written in the 01:45 UTC, Nov 20 run, reusing the responder's review of head 0ab91e7)._

By marcelveldt (MEMBER). Lets an idle HomePod's volume changes (from the Home app or another sender) reach Music Assistant while playback behaviour is unchanged; includes the #7977 zero-volume change. backlog#491 is left to #7937.
Verdict: **ready to merge**. No findings, GPT and OHF-Sage ok, hardware confirmed by marcelveldt (HomePod stereo pair, 27.2.1), [approved](https://github.com/music-assistant/server/pull/7982#pullrequestreview-5985874108) by the bot on request. A maintainer other than the author merges.

**Human reviews:** none. 0 open points.
**Responder notes:** [review](https://github.com/music-assistant/server/pull/7982#pullrequestreview-5985476588). minor (not posted): the streaming case of the new idle test duplicates `test_native_volume_update_ignored_while_streaming`. Unproven minor: other third-party receivers with a transient MRP tunnel now follow MRP volume while idle.

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/7984">server#7984</a> Speed up library pages and the MusicBrainz link run on a new install (M, ready to merge, needs maintainer attention)</summary>

_Entry written in the 01:45 UTC, Nov 20 run (head 788e511)._

By OzGav (MEMBER). On a new install SQLite has no planner statistics until a clean shutdown, so the external-id lookup used the wrong index. Forces `external_id_lookup_item_id_idx` (`INDEXED BY`) in the library listings and the MusicBrainz link run's check, and creates the index with the table so it exists before any migration reads the library. All callers filter on media type plus item id, so the forced index always fits. `DB_SCHEMA_VERSION` stays 74, no migration needed, MusicBrainz request count unchanged. Query-plan tests added. Checks green.
Verdict: **ready to merge**. Not auto-approved: core code (music and metadata controllers), so another maintainer approves.

**Human reviews:** none. 0 open points.
**Feedback:** [review](https://github.com/music-assistant/server/pull/7984#pullrequestreview-5986337682) (no requested changes).

**Claude:** no critical or problem findings. minor: the moved index comment grew to 5 lines and lists callers (`database.py:579`). minor suggestion: `PRAGMA optimize` after the first sync would cover every other query too.
**GPT (ok):** no findings.
**OHF-Sage (ok, 2):** problem `media/base.py:2801` (workaround instead of root cause, collecting statistics): **downgraded to minor**: the index is created on every start (`database.py:219`, `:584`), so the forced index cannot fail, and the targeted fix is the smaller change; the `PRAGMA optimize` idea stays an optional note. minor `database.py:579` five-line comment: **confirmed (minor)**, not posted.

Ready-to-post comment (optional):
```
Optional: running `PRAGMA optimize` after the first library sync would give the planner statistics for every other query on a new install too, so the two `INDEXED BY` hints would no longer be the only protection.
```

</details>

<details><summary><a href="https://github.com/music-assistant/server/pull/7986">server#7986</a> New Music Provider: Live Phish (XL, behind dev, not ready yet, waiting for author)</summary>

_Entry written in the 03:43 UTC, Nov 20 run._

A new paid streaming provider (Live Phish concert recordings, by a first-time-style contributor, `CONTRIBUTOR`). It uses the web player's login and a hard-coded request proof for the stream call. Three critical findings against the usage policy and playback: library sync walks the whole public catalogue every 12 h, `get_artist_albums` has no 100-release cap, and `get_track` only reads caches so saved tracks stop playing after expiry. Three problems: unthrottled stream requests that go on after a 429, the `quality` option does nothing, and the provider returns library artist mappings.

Verdict: not ready yet. Status: waiting for author. CI green on this head. The github-actions new-provider notice (community catalog) is already on the PR, and the author hasn't answered it.

**Human reviews:** none. Open points: none.

**Hardware:** not needed (music provider). **Spec:** no backlog item linked. No docs PR could be confirmed from the description (not checked).

**Feedback on the PR:** [review on this head](https://github.com/music-assistant/server/pull/7986#pullrequestreview-5987223392) with six inline comments (three [CRITICAL]).

**Blast radius:** none; no shared code changed (the only edit outside the provider is `translations/en.json`). Worktree note: the diff has no binary data, so `icon.png` (17 KB, checked via the API) wasn't in the worktree.

**Team only, per model:**

*Claude:* [critical] library sync of the catalogue ([`__init__.py:209-228`](https://github.com/music-assistant/server/blob/1cb7099aeabc686b775f79c1ea9373ef939c84ac/music_assistant/providers/livephish/__init__.py#L209)): **confirmed** (LIBRARY_ARTISTS/ALBUMS declared, sync on by default every 12 h). [critical] no cap in `get_artist_albums` ([L246](https://github.com/music-assistant/server/blob/1cb7099aeabc686b775f79c1ea9373ef939c84ac/music_assistant/providers/livephish/__init__.py#L246)): **confirmed**. [critical] `get_track` cache-only ([L272](https://github.com/music-assistant/server/blob/1cb7099aeabc686b775f79c1ea9373ef939c84ac/music_assistant/providers/livephish/__init__.py#L272)): **confirmed**. [problem] unthrottled stream link, 429 becomes `None` ([L1206](https://github.com/music-assistant/server/blob/1cb7099aeabc686b775f79c1ea9373ef939c84ac/music_assistant/providers/livephish/__init__.py#L1206)): **confirmed**. [problem] `quality` option unused ([L164](https://github.com/music-assistant/server/blob/1cb7099aeabc686b775f79c1ea9373ef939c84ac/music_assistant/providers/livephish/__init__.py#L164)): **confirmed**. [problem] library mappings returned from a provider ([L292](https://github.com/music-assistant/server/blob/1cb7099aeabc686b775f79c1ea9373ef939c84ac/music_assistant/providers/livephish/__init__.py#L292)): **confirmed**. Downgraded to minor: missing `provides` in `manifest.json` (optional; 54 of 144 manifests omit it, but similar streaming providers declare it), "Most Popular" row does 20 `shows/{id}` calls per 4 h (fixed count, throttled, cached), the test that enshrines the catalogue walk (goes away with the first fix). Other minors: no refresh token used, so a full password form login runs at every token expiry and has no lock; `IndexError` in `get_artist` for an artist without releases; `KeyError`s on missing `imageUrl`/`artistID`; the Live Phish app icon is used as every artist's thumb; `ProviderMapping(available=True)` hard-coded; `_get_search_filters` is complex; the setup form doesn't say the username is an email; no test for `setup_flow.py`; `forget_cached` should be used in `handle_async_init`; very long docstring in `constants.py`; multi-line docstrings with `:param:` on private methods; obvious `# Cache for 14 days` comments.

*For the leads (not posted):* the provider signs stream requests with a secret prefix taken from the official player (`_subplayer_proof`, `orgn=websdk`) and logs in through the web player's form with its client id; nugs calls the same endpoint without such a proof. The default `max_concurrent_streams` of 5 applies; is there a per-account stream limit? Community catalog or server route is still open.

*GPT* (ok): [critical] library artists from the public catalogue: **confirmed**; [critical] library albums walk: **confirmed**; [critical] no cap in `get_artist_albums`: **confirmed**; [critical] `get_track` cache-only: **confirmed**; [problem] `quality` unused: **confirmed**; [problem] Most Popular N+1: **downgraded** to minor (see above).

*OHF-Sage* (ok): [critical] library sync walks the catalogue: **confirmed**; [critical] no cap: **confirmed**; [critical] library from the public catalogue instead of the account: **confirmed** (same point as the first, counted once); [problem] Most Popular N+1: **downgraded** (minor); [problem] stream link unthrottled: **confirmed**; [problem] `quality`: **confirmed**; [problem] `get_track`: **confirmed**; [problem] library mappings per track: **confirmed**; [problem] new `ClientSession` per login: **rejected** (`create_clientsession` is the project's helper and the login needs its own cookie jar, closed afterwards); [minor] docstrings: **confirmed**.

Ready-to-post comment for the missing `provides` (minor, not posted):

```
`manifest.json` has no `provides`. Streaming providers declare it so the Marketplace can filter by media type, e.g. `"provides": ["artist", "album", "track", "playlist"]`.
```

</details>

<details><summary><b>server#7987</b> Report the position in the track for a squeezelite player after a seek (M, ready to merge)</summary>

_Entry written in the 05:43 UTC, Nov 20 run._

Bugfix by @lawrence-jeff. `_lookup_elapsed` now falls back to the queue's `corrected_elapsed_time` when the player plays the queue's current item, and the stream duration is always the whole track's. Blast radius: `served_duration` is unchanged and still used by other providers; only squeezelite stopped calling it. Safe because the queue item id check (`provider.py:178-188`) leaves announcements and the previous track's tail on the player's own time.

**Human reviews:** none yet.
**Posted:** [review](https://github.com/music-assistant/server/pull/7987#pullrequestreview-5988153011), no requested changes. Not auto-approved: squeezelite is excluded from auto-approval, so a maintainer approves. Hardware test confirmed (JiveLite/piCorePlayer, Squeezebox Radio, SqueezePlay, from the PR body). CI green. 1 commit behind dev.

**Models:** Claude: no critical or problem findings (self-check not needed). GPT: ok, no findings. OHF-Sage: ok, no findings. Copilot reviews are off.
Minor, not posted: the test helper `_elapsed_provider` in `tests/providers/squeezelite/test_provider.py:96` has no docstring. The rewritten test in `test_player.py` follows the intended behavior change (flow and single streams no longer differ), not a hidden regression.

</details>

<details><summary><a href="https://github.com/music-assistant/support/pull/6929">support#6929</a> Bump actions/setup-python from 7.0.0 to 7.1.0 (S, auto approved)</summary>

_Entry written in the 14:45 UTC, Nov 16 run._

A dependabot minor bump of the pinned action in 5 workflows. The release notes add mirror inputs, with no breaking changes. Only this action changed. CI (Test ma_triage) is green. GPT and OHF-Sage: ok, no findings. **Approved:** [review](https://github.com/music-assistant/support/pull/6929#pullrequestreview-5922071901) (it landed on the retry).

</details>

