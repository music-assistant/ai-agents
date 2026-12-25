# Support

_Bot-MArley's answers on [music-assistant/support](https://github.com/music-assistant/support/issues): what waits on whom. Ages count from when an issue was opened._

## Needs a maintainer

- [support#6776 Migrate playlist skips tracks and chooses tracks from streaming provider when local matches](https://github.com/music-assistant/support/issues/6776) · FTBC_STILL_BROKEN · 69 days · Reporter confirmed the Qobuz playback fix but two tracks still fail to migrate and Qobuz remasters are selected over local originals. A maintainer is handling the retest; no reply posted.
- [support#6974 HomePod mini (OS 27.2) goes silent during long radio stream – session, metadata and volume stay healthy, no errors (PTP and RAOP)](https://github.com/music-assistant/support/issues/6974) · NOTHING_TO_SAY · 52 days · Reporter says the 2.11.0 auto-resume works but reports silent, healthy-looking sessions on two HomePods. Asks about disabling artwork pushes, replaying announcements and detecting the silence. MarvinSchenkel took over, so no reply.
- [support#7183 Sendspin over Cast: Cast speaker plays late in sync group – receiver (ma-2.9 channel, sendspin-js 3.0.3) omits player timing fields](https://github.com/music-assistant/support/issues/7183) · NOTHING_TO_SAY · 33 days · Reporter confirms resolution on 2.11.1, corrects the earlier timing variation claim and considers the issue ready to close. Maintainers retain ownership.
- [support#7423 First track of album gets 9s preview stream from Apple Music (preload during launch burst) — track skipped](https://github.com/music-assistant/support/issues/7423) · held, NEEDS_REPORTER_INFO · 14 days · Apple Music album's first track gets a 9s source. The excerpt confirms a short buffer but not its origin; asked for the full debug log of one album start

  <details><summary>The held draft</summary>

  Thanks for the detailed report and the log excerpt, ytsefab! The excerpt does point to a short source for the first track: ffmpeg reports a 9 second input, playback reuses a buffer that holds only 6 seconds, and that stream is fully read under a second after it starts. The second track's stream only starts about three minutes later, so the excerpt leaves out what happened in between, including where the short source came from. None of the release notes from 2.11.0b13 up to 2.11.0rc6 mention this.

  Could you attach the full, unfiltered debug log of one album start as a file?

  1. Keep the log level at debug and restart the server so the log starts clean.
  2. Start an Apple Music album on one player, for example Cuisine, and let it run until the second track starts.
  3. Attach the whole log from server start until the second track starts, with all the `apple_music`, `streams`, `audio_buffer`, `ffmpeg` and player lines. Please remove any tokens or addresses first.
  4. Tell us what you heard on the first track: silence, a few seconds, or the full track.

  **Before the revision:**

  Thanks for the detailed report and the analysis, ytsefab! One thing in the excerpt doesn't fit yet. The first track's buffer finishes at 07:55:27, but the second track only starts at 07:58:18, almost three minutes later. That is close to the length of a full track, not a 9 second preview. This could mean the first track's audio isn't cut short at the source, and the skip happens somewhere else. Nothing in the releases up to 2.11.0rc6 mentions this.

  To tell the two apart, could you attach the full, unfiltered debug log of one album start as a file?

  1. Keep the log level at debug and restart the server so the log starts clean.
  2. Start an Apple Music album on one player, for example Cuisine, and let it run until the second track starts.
  3. Write down what you hear: does the first track stay silent, play a few seconds, or play in full?
  4. Attach the whole log from server start to the second track. Please include all `apple_music`, `streams` and player lines, and remove any tokens or addresses first.

  **Why it was held:** The reply puts the missing origin of the 9s source in the three-minute gap before track 2. That gap is after the first source already ended; the Apple Music open is missing from the lines around 07:55:26. It also asks what was heard as well as for the full log, and the report already says the first

  </details>

- [support#7430 Merged tracks never separate after the shared MusicBrainz recording is split and the file is retagged](https://github.com/music-assistant/support/issues/7430) · held, CONFIRMED_FROM_CODE · 13 days · The workaround works but loses play history. The cause is confirmed in base.py (the provider-mapping match skips the candidate check). A maintainer needs to decide whether to accept the reporter's PR that splits the files.

  <details><summary>The held draft</summary>

  Thanks for testing that, pcc0x. Removing the track and syncing again does separate the files, as you saw. It also deletes their play history, though, so it's only a workaround, and a retag on its own still leaves the files together.

  The code matches what you describe. In `_get_library_item_by_match` (`music_assistant/controllers/music/media/base.py`), when a library item already holds the incoming file, the provider-mapping lookup returns that item straight away. It never runs the `_confirm_library_candidate` check that the external-ID and name lookups use. So when a sync runs without overwrite, as the OpenSubsonic one does, the old match stays even after the recording ID changes.

  Whether to give a file its own track when its recording ID changes is a matching-policy decision, so a maintainer will decide on that direction before a PR is the next step.

  **Why it was held:** It confirms the wrong path. An OpenSubsonic full sync of an already-mapped file uses get_library_item_sync_details and updates without overwrite; it never calls _get_library_item_by_match. No log is attached, so this cannot be CONFIRMED_FROM_CODE. Phrase the cause as likely.

  </details>

- [support#7453 Apple Music: removing a favorite sets the song to "Suggest Less" (rating -1) and does not clear the favorite on the library copy](https://github.com/music-assistant/support/issues/7453) · NOTHING_TO_SAY · 11 days · Maintainer took over and said 2.11 fixes this. Reporter suspects from the rc9 code that library-copy favorites stay and will test on 2.11. No reply posted; flagged for the team.
- [support#7485 Favourite button fails for a radio song recognised by an audio-analysis provider (stream_title is null)](https://github.com/music-assistant/support/issues/7485) · FTBC_CONFIRMED · 8 days · A maintainer identified the fix, and the reporter confirmed successful track resolution and favouriting on both 2.11.2 and 2.12.0b2.
- [support#7486 Spotify: every track ends with 20 s of silence ("Source stalled: no audio for 20s"), next track often "0s buffered" and skipped (2.10.16)](https://github.com/music-assistant/support/issues/7486) · held, ALREADY_FIXED · 8 days · Spotify 20 s stall at the end of each track on 2.10.16; pointed to music-assistant/server#8106 (2.11.0b11) and music-assistant/server#8554 (2.11.0rc2), both in 2.11.0rc11 beta, and asked for a retest

  <details><summary>The held draft</summary>

  Thanks for the detailed report, and for linking #7467. The 2.11.0 beta line has two fixes in this area. `2.11.0b11` lists "Fix Spotify going silent for 20 s at the end of a track" (music-assistant/server#8106), which matches what you see. `2.11.0rc2` lists the fix you found in #7467, "Spotify plays again after a track change or a resume on Soloist 2.0" (music-assistant/server#8554). Both are in the current beta, `2.11.0rc11`. That is an opt-in pre-release, and 2.11.0 stable isn't out yet.

  If you'd like to test before the stable release, switch to the beta channel and play the same playlist again. Please tell us whether the stall at the end of each track is gone, and whether *Gojira – Stranded* and the track after it now start. That last part could have a different cause, so it's worth checking on its own.

  **Before the revision:**

  Thanks for the detailed report, and for linking #7467. The 2.11.0 beta line has two fixes in this area. `2.11.0b11` lists "Fix Spotify going silent for 20 s at the end of a track" (music-assistant/server#8106), which matches what you see. `2.11.0rc2` lists the fix you found in #7467, "Spotify plays again after a track change or a resume on Soloist 2.0" (music-assistant/server#8554). Both are in the current beta, `2.11.0rc11`. That is an opt-in pre-release, and 2.11.0 stable isn't out yet.

  If you'd like to test before the stable release, switch to the beta channel and play the same playlist again. Please tell us whether the stall at the end of each track is gone, and whether *Gojira – Stranded* and the track after it now start. That last part could have a different cause, so it's worth checking on its own.

  **Why it was held:** The release evidence doesn't match the installed build or named upgrade. Remove the unsupported step or qualify it with a verified release.

  </details>

- [support#7490 Announcement on a player that is playing Spotify Connect ends the Spotify session; playback and volume are not restored (2.11.0)](https://github.com/music-assistant/support/issues/7490) · FTBC_CONFIRMED · 8 days · Maintainer requested a WiiM Amp test of music-assistant/server#9232. Reporter confirmed session retention, playback resumption and volume restoration in one DEV test.
- [support#7491 SiriusXM Xtra channels stop after the first track: next tracks return HTTP 404](https://github.com/music-assistant/support/issues/7491) · held, NEEDS_REPORTER_INFO · 8 days · The Bob Seger content played fine, but it's unclear what kind it was. Asked whether it was an artist station, an Xtra channel or a live channel before narrowing the Xtra 404 cause.

  <details><summary>The held draft</summary>

  Thanks for trying the Bob Seger channel. It helps to know that several tracks played in a row without a problem. SiriusXM has three kinds of Bob Seger content: an artist station, an Xtra channel and a live channel. Each reaches the player differently, so we need to know which one you played.

  Could you tell us where you started it?
  - In search results, was it listed under **Playlists** or under **Radio**? Live channels appear as radio. Artist stations and Xtra channels appear as playlists.
  - If you started it from the **Xtra Channels** section while browsing SiriusXM, it was an Xtra channel.

  Only artist-station tracks skip the stream proxy that Xtra tracks go through. If you played an artist station, that points toward the proxy, though it doesn't prove it. If you played an Xtra channel, then not every Xtra channel fails, and that also narrows the cause.

  **Before the revision:**

  Thanks for testing the Bob Seger station, that helps a lot. Artist-station tracks and Xtra tracks are queued by the same code, which fetches a batch, then fetches the next one. The difference is how they're played: an artist-station track is a plain file the player fetches straight from SiriusXM, while an Xtra track goes through a small stream proxy inside Music Assistant. Artist stations play track after track, so batch fetching alone doesn't seem to be what breaks playback. The Xtra proxy path is now the main suspect.

  Your log fits that pattern. Right after a new station starts, the first Xtra track plays. Once the next batch has been fetched, later tracks return 404. On your second Prog Rock attempt, even Toccata, which had just played, returned 404 straight away. That proxy lives in the SiriusXM library rather than in the server code we can check here, so we can't confirm the cause from here. A maintainer will look into it and decide how to handle it. You don't need to do anything else for now.

  **Why it was held:** The revision asks the right clarifying question but asserts that SiriusXM offers Bob Seger as an artist station, an Xtra channel and a live channel. Nothing in the files establishes that all three exist, and the search and browsing instructions are not verified for the installed version.

  </details>

- [support#7492 SiriusXM live channels: next song's title and artwork appear ~30 seconds before the song actually changes](https://github.com/music-assistant/support/issues/7492) · NEEDS_DECISION · 8 days · SiriusXM live metadata shows about 30 s before the audio. The provider applies now-playing as soon as it's fetched, and audio lag is a possible cause. Pinged codeowners and pointed the Xtra 404s to #7491.
- [support#7495 DLNA playback stutters after 2.11 update. Restoring from backup to 2.10.16 fixes it](https://github.com/music-assistant/support/issues/7495) · held, LIKELY_CAUSE · 8 days · DLNA stutters on 2.11 (rolled back to 2.10.16). Named the 2.11.0 default change to lossless uncompressed and the track-by-track change. Suggested testing Continuous stream and asked for the player model.

  <details><summary>The held draft</summary>

  Thanks for the detailed report, and for testing the quality levels before rolling back. You're right that 2.11.0 changed the default: "DLNA players default to lossless, uncompressed" (music-assistant/server#8239). That explains the static on your player. Setting it back to **Lossless, compressed** didn't stop the stutter, though, so quality alone doesn't seem to be the cause.

  The same release also changed how audio reaches DLNA speakers: "Play DLNA speakers track by track when they support it" (music-assistant/server#8303), and "Replace the flow mode switch with a playback method setting" (music-assistant/server#8416). Could your player be struggling with separate tracks after getting one continuous stream on 2.10.16?

  If you try 2.11.0 again, here's a quick test that needs no logs. In that player's settings, set **Playback method** to **Continuous stream** and keep **Playback quality** on **Lossless, compressed**. The [DLNA notes](https://music-assistant.io/player-support/dlna/#known-issues-notes) say a continuous stream "may solve other playback issues too", but it can stop the player's own buttons or track display from working. If the stutter goes away, that would point to the track-by-track change, but it wouldn't prove it. Either way, please also tell us the player's make and model.

  **Before the revision:**

  Thanks for the detailed report, and for already ruling out the playback quality setting by trying both FLAC and MP3. Another change in 2.11.0 hit DLNA too: "Play DLNA speakers track by track when they support it" (music-assistant/server#8303), and "Replace the flow mode switch with a playback method setting" (music-assistant/server#8416). Your player may have been getting one continuous stream on 2.10.16 and separate tracks on 2.11. Could that be what it struggles with?

  When you're ready to try 2.11 again, here's a quick test before collecting any logs. In that player's settings, set **Playback method** to **Continuous stream** and keep **Playback quality** on **Lossless, compressed**, the FLAC you had before. The [DLNA notes](https://music-assistant.io/player-support/dlna/#known-issues-notes) say a continuous stream "may solve other playback issues too", though it can stop the buttons or track info on the device itself from working. If the stutter goes away, that confirms the cause. If it doesn't, please tell us the make and model of the player and we'll take it from there.

  **Why it was held:** The revision addresses the first check, but it now states that the changed default explains the static. The reporter observed static when manually trying uncompressed playback; neither the release notes nor the available evidence establish its cause. The reply and status present that explanation as

  </details>

- [support#7499 Sidebar (Ingress) load always shows "Connecting via Home Assistant… / Reconnecting" for ~2 s (service worker remote-mode ack timeout)](https://github.com/music-assistant/support/issues/7499) · NEEDS_DECISION · 8 days · Reporter dropped the SW ack theory and showed slow Ingress startup from back-to-back init commands. Checked against frontend main (it awaits each command in turn) and left the load-order change for a maintainer to decide.
- [support#7525 Spotify Connect issue playing over DLNA to Cambridge Audio NP30](https://github.com/music-assistant/support/issues/7525) · FTBC_STILL_BROKEN · 7 days · Reporter verified partial success with pr-9361: compressed playback works, default uncompressed playback still fails, and the display counter resets on resume. Maintainer is handling the investigation.
- [support#7549 Spotify Connect volume slider goes out of sync on Sync Group Player member volume changes, potentially causing unintended volume jumps.](https://github.com/music-assistant/support/issues/7549) · NEEDS_DECISION · 6 days · Expanded diagnosis from HomePod-originated volume changes to missing Spotify Connect updates when individual group members change volume. Maintainer review needed for forwarding recalculated group volume.
- [support#7550 MusicBrainz discography incorrectly reports available Nugs.net releases as unavailable](https://github.com/music-assistant/support/issues/7550) · NEEDS_DECISION · 6 days · Reporter provided the requested MusicBrainz release URL. Identified a gap in Nugs discography matching and referred the lookup strategy to maintainers.
- [support#7552 Local files sync fails when a previously scanned directory is moved or renamed](https://github.com/music-assistant/support/issues/7552) · CONFIRMED_FROM_CODE · 6 days · The new traceback confirms a Local files missing-tag bug that aborts sync after a directory rename. Explained the failure and retained the playback-dependent reproduction steps for investigation.
- [support#7557 BBC Sounds: start_item: latest plays the oldest episode](https://github.com/music-assistant/support/issues/7557) · NEEDS_DECISION · 5 days · BBC Sounds latest selected 08:30 instead of 11:00. Explained the dev position-based selection and asked the provider owner to investigate same-day timestamp ranking.
- [support#7565 YouTube Music cookie signed out within hours since 2.11.0 (stored rotated cookies vs shared aiohttp cookie jar)](https://github.com/music-assistant/support/issues/7565) · NEEDS_DECISION · 5 days · Reporter found a browser-dependent difference on 2.10.15 and agrees to closure. Acknowledged the Safari workaround and withdrew the earlier test request. Awaiting a maintainer's closure decision.
- [support#7566 Sonos in "track by track" Mode Looping](https://github.com/music-assistant/support/issues/7566) · CONFIRMED_FROM_CODE · 5 days · Confirmed standalone Sonos radio routing and exclusion from normal queue advancement after the reporter reproduced the loop on 2.11.1 with both playback methods. Identified music-assistant/server#9007 as a regression lead for maintainer review.
- [support#7570 Gapless playback no longer gapless in 2.12.0.dev2026121903](https://github.com/music-assistant/support/issues/7570) · NEEDS_DECISION · 5 days · Reporter supplied the exact track transition and timestamp. The verbose attachment needs maintainer review because the extracted diagnostics contain no playback lines.
- [support#7574 YouTube Music: Fast stream profile options return no formats with yt-dlp 2026.12.12 (missing a URL)](https://github.com/music-assistant/support/issues/7574) · NEEDS_DECISION · 5 days · The replay matches the Fast arguments on dev and implicates skipping both webpage and config. Asked the YouTube Music owner to verify actual playback and assess the proposed change.
- [support#7580 Explicit library album linked to the clean edition on Spotify, plays edited audio](https://github.com/music-assistant/support/issues/7580) · CONFIRMED_FROM_CODE · 5 days · Reporter supplied pre-reset database rows confirming the clean MusicBrainz and Spotify mappings. Explained the matching gap and distinguished the confirmed mismatch from the unverified lookup sequence. No further reporter information needed.
- [support#7581 All sendspin sources shown as "Line-in" only in folder view](https://github.com/music-assistant/support/issues/7581) · NEEDS_DECISION · 5 days · Manual input renaming works, but negotiated Sendspin roles remain unverified. Flagged the missing documented player names in Browse for maintainer review following the 2.11.0 naming changes.
- [support#7582 (2.11.1) SMB/NFS share (Ugreen NAS) fails to remount after scheduled NAS shutdown; reverting to 2.10.16 fixes it](https://github.com/music-assistant/support/issues/7582) · NOTHING_TO_SAY · 5 days · Maintainer took over and requested Supervisor logs after a short outage recovered successfully. Reporter supplied logs showing the mount was removed before the NAS returned; awaiting maintainer investigation.
- [support#7583 AirPlay (RAOP) restores previous session volume on Denon AVR-X4000, overriding current receiver volume even with Volume Control disabled](https://github.com/music-assistant/support/issues/7583) · NEEDS_DECISION · 4 days · RAOP capture points to Denon-side volume recall. Reporter proposes an optional external-controller workaround analogous to the Edifier fix; awaiting maintainer decision.
- [support#7594 Settings → System → Streams fails to load: buffer_size default_value is a BufferSize enum (2.11.0)](https://github.com/music-assistant/support/issues/7594) · CONFIRMED_FROM_CODE · 4 days · Confirmed that the Streams settings fail to serialize because the buffer-size default is an enum rather than a plain string. The affected code remains on dev; no additional diagnostics requested.
- [support#7601 (2.11.1) HEOS players forced to AirPlay: group members muted, AVR-S650H silent, group_members empty (2.10.16 works)](https://github.com/music-assistant/support/issues/7601) · FTBC_CONFIRMED · 4 days · Reporter confirmed music-assistant/server#9319 works on 2.11.2 using the original controller reboot test. Left the follow-up with the maintainer.
- [support#7606 Artists mixup ongoing...](https://github.com/music-assistant/support/issues/7606) · CONFIRMED_FROM_CODE · 3 days · The log and artist matcher confirm an ambiguous MusicBrainz mapping. OzGav submitted the correction and answered the reporter, who acknowledged it.
- [support#7608 Multi-file audiobook keeps an old duration and mixed chapters after a library refresh](https://github.com/music-assistant/support/issues/7608) · NOTHING_TO_SAY · 3 days · Reporter confirmed OzGav's Refresh Item workaround resolves the stale audiobook data and navigation errors. The automatic sync issue remains for maintainer review.
- [support#7609 Music Assistant restarts a HEOS queue after Spotify Connect takes over](https://github.com/music-assistant/support/issues/7609) · FIXED_BY_OPEN_PR · 3 days · HEOS interrupts direct Spotify playback by restarting a paused queue. Linked open music-assistant/server#9226, which addresses this behavior.
- [support#7611 (Spotify Connect / Soloist 2.0.0.40) False seek & AirPlay 2 stream resync (~300-400 ms pause) after Spotify Mix transition](https://github.com/music-assistant/support/issues/7611) · CONFIRMED_FROM_CODE · 3 days · Confirmed that Spotify Mix position corrections trigger false seek detection and AirPlay buffer resync on 2.11.1. The reporter's manual-seek comparison provides a lead for distinguishing genuine seeks.
- [support#7614 Plex Connect: server often hangs on shutdown until it is killed](https://github.com/music-assistant/support/issues/7614) · FIXED_BY_OPEN_PR · 3 days · Reporter traced intermittent shutdown hangs to duplicate Plex Connect player startup. Pointed them to open music-assistant/server#9250, which addresses that failure.
- [support#7617 Audio analysis: files with ReplayGain tags stay pending forever](https://github.com/music-assistant/support/issues/7617) · FIXED_BY_OPEN_PR · 3 days · Explained how ReplayGain-tagged tracks could remain pending and linked the proposed fix in music-assistant/server#9253.
- [support#7621 Playlist deletes when adding a new song](https://github.com/music-assistant/support/issues/7621) · FIXED_BY_OPEN_PR · 3 days · Reporter confirmed the downgrade did not help and asked whether further action was needed. Maintainers already reproduced the bug, waived further questions and identified open music-assistant/server#9255.
- [support#7625 Overlays in desktop app on (Linux) desktop are not sharp](https://github.com/music-assistant/support/issues/7625) · NEEDS_DECISION · 3 days · Reporter supplied desktop app and WebKitGTK versions. The Linux dialog blur persists without picom and across window sizes; handed to the team for frontend/desktop investigation.
- [support#7626 Using Airplay on a MacBook](https://github.com/music-assistant/support/issues/7626) · NEEDS_DECISION · 3 days · Reporter confirmed the AirPlay password is remembered but macOS approval is required on every new session. Explained the distinction and left persistent authorization for maintainer assessment.
- [support#7633 DLNA: Linn DSM always idle and stops after one track (non-standard state variable names in SCPD)](https://github.com/music-assistant/support/issues/7633) · FIXED_BY_OPEN_PR · 2 days · Reporter supplied the requested Linn SCPD and confirmed the state-mapping failure. Linked open fix music-assistant/server#9286; awaiting maintainer review.
- [support#7635 HEOS: Continuous uncompressed playback stops reproducibly near 2 GiB (~2h 15m); lossless compressed workaround](https://github.com/music-assistant/support/issues/7635) · NEEDS_DECISION · 2 days · HEOS repeatedly disconnects near 2 GiB of continuous WAV playback. Acknowledged the verified compressed workaround and requested provider review of the default and recovery behavior.
- [support#7637 Sync Group Player won’t switch back to WiiM Line In until I play the queue again](https://github.com/music-assistant/support/issues/7637) · CONFIRMED_FROM_CODE · 2 days · The reporter supplied matching dissolution and source-selection logs. Confirmed that losing the active sync leader removes the group's native inputs and explains why playback restores Line In.
- [support#7641 WiiM Sync Group default to Ethernet / MA queue instead of Optical In after an announcement](https://github.com/music-assistant/support/issues/7641) · FIXED_BY_OPEN_PR · 2 days · Reporter clarified physical versus regression testing. Linked open PR music-assistant/server#9287 addressing Sync Group input restoration after announcements.
- [support#7647 Last.fm recommendations list items bound to another member's private streaming account as unplayable](https://github.com/music-assistant/support/issues/7647) · CONFIRMED_FROM_CODE · 1 day · Confirmed a mismatch between recommendation visibility and playback access for private streaming accounts; requested review from the Last.fm Recommendations codeowner.
- [support#7648 Plex - release track ID stored as MusicBrainz recording ID, so Plex and Apple Music copies never match](https://github.com/music-assistant/support/issues/7648) · NEEDS_DECISION · 1 day · The Plex GUID mapping likely explains why recording-based deduplication misses these copies. Asked the Plex codeowner to verify the ID pair and review how to handle new and existing library entries.
- [support#7650 (Chromecast) LG webOS Cast fails to create the WebRTC data channel for Party and Now Playing](https://github.com/music-assistant/support/issues/7650) · FTBC_CONFIRMED · 1 day · Reporter confirmed the 2.12.0b2 connection fix on LG and isolated a remaining artwork problem to service worker interception. Maintainer has taken over; no reply posted.
- [support#7657 HA restart cuts off the playing track on a Home Assistant media player; the next track starts in the same stream](https://github.com/music-assistant/support/issues/7657) · NEEDS_DECISION · 1 day · HA restart skips the current ESPHome flow track despite an uninterrupted HTTP connection. The local patch and code point to premature buffer cleanup; referred the detach behavior for a maintainer decision.
- [support#7671 AirPlay soundbar (JBL Bar 800) drops out of sync group every hour on DHCP renewal](https://github.com/music-assistant/support/issues/7671) · CONFIRMED_FROM_CODE · today · The renewal debug excerpt confirms AirPlay teardown immediately before rediscovery. Explained the silent mDNS timeout and its remaining uncertainty; ready for maintainer review.
- [support#7672 Plex Connect: Plexamp polls the server 150+ times per second, draining the phone battery](https://github.com/music-assistant/support/issues/7672) · NEEDS_DECISION · today · Plexamp's excessive polling and battery drain likely stem from Plex Connect ignoring wait=1. Requested codeowner review and validation of long-poll handling.
- [support#7675 Group volume and mute are locked when the group's leader has no volume control](https://github.com/music-assistant/support/issues/7675) · NEEDS_DECISION · today · LedFx-led Sendspin groups lose both UI controls despite working server commands. The frontend capability check matches the report; flagged for maintainer review.

## Hardware hand-offs

- [support#7544 WLED Audio Sync keeps repeating the last audio frame after the player is switched off](https://github.com/music-assistant/support/issues/7544) · NEEDS_HARDWARE_TEST · 6 days · Reporter reproduced stale WLED packets and supplied a log. Asked for a controlled TV shutdown without playback requests to distinguish group removal from the subsequent failed AirPlay start.
- [support#7553 Samsung Music Studio 7: severe crackling with 24-bit PCM over Google Cast](https://github.com/music-assistant/support/issues/7553) · NEEDS_HARDWARE_TEST · 6 days · Native 48 kHz playback still crackles, but Cast output depth was not captured. Requested a live signal-path screenshot; AirPlay disconnects do not establish a receiver limitation.
- [support#7579 HomePod AirPlay playback still drops every few minutes on 2.11.1 (follow-up to #6323, possibly #6974)](https://github.com/music-assistant/support/issues/7579) · NEEDS_HARDWARE_TEST · 5 days · HomePod playback drops on both AirPlay modes on 2.11.1. Asked for a same-VLAN playback test before attributing the failures to an AirPlay bug.
- [support#7661 Sonos: SYMFONISK Bookshelf (S21) drops every second FLAC HLS segment, then skips through the queue](https://github.com/music-assistant/support/issues/7661) · NEEDS_HARDWARE_TEST · 1 day · SYMFONISK S21 skips through albums on FLAC over HLS but plays uncompressed audio reliably. Asked the reporter to retest compressed playback on the offered Sonos firmware update.

## Waiting on reporters

- [support#7548 MPD Players: 2.11.0 Regression: Direct 24-bit WAV output (pcm_s24le) to MPD produces white noise/hiss](https://github.com/music-assistant/support/issues/7548) · ALREADY_FIXED · 6 days · A maintainer took over and reproduced the issue. Stable 2.11.2 includes the fix in music-assistant/server#9222. The reporter thanked the team but has not confirmed the fix.
- [support#7576 Problem creating lists of favorite playlists](https://github.com/music-assistant/support/issues/7576) · LIKELY_CAUSE · 5 days · Corrected local playlist test establishes that the action sees no favorite state before filtering. Explained null and disabled Plex entries; asked whether the favorite persists after reloading Music Assistant.
- [support#7615 Sendspin: Playback stutters, drops out or stops after a few seconds](https://github.com/music-assistant/support/issues/7615) · NOTHING_TO_SAY · 3 days · OzGav took over troubleshooting. The reporter confirmed Ethernet works and acknowledged the suggested ESPHome Opus test; no further reply needed.
- [support#7622 Animated Autoplay icon keeps the CPU busy in the full-screen player, even when paused](https://github.com/music-assistant/support/issues/7622) · LIKELY_CAUSE · 3 days · Continuous Autoplay animation while paused is verified in frontend code. Asked for a same-session Autoplay toggle comparison to isolate its contribution to the reported CPU load.
- [support#7629 Sendspin:](https://github.com/music-assistant/support/issues/7629) · NOTHING_TO_SAY · 2 days · OzGav is handling the unavailable Sendspin speakers and has requested additional diagnostics. No further reply needed.
- [support#7643 QQMusic reports error while fetching recommendation items](https://github.com/music-assistant/support/issues/7643) · NEEDS_REPORTER_INFO · 1 day · QQ Music recommendations are empty on 2.11.1. Requested a Music controller debug traceback because the diagnostics only captured unrelated ListenBrainz exceptions.
- [support#7653 Spotify Connect:](https://github.com/music-assistant/support/issues/7653) · LIKELY_CAUSE · 1 day · Explained the difference between Spotify Connect and the Spotify music provider and asked whether the latter is configured.
- [support#7654 Developer Client ID setup silently fails when Spotify returns HTTP 429 during account check (dev_session_active stays false)](https://github.com/music-assistant/support/issues/7654) · NEEDS_REPORTER_INFO · 1 day · Spotify developer session remains inactive after OAuth. The skipped profile check does not abort setup; requested provider reload logs to identify where activation fails.
- [support#7658 HA restart: the queue of a Home Assistant media player jumps to the stream's first track at 0:00 while the device plays on](https://github.com/music-assistant/support/issues/7658) · LIKELY_CAUSE · 1 day · Repeated HA reattachments reset the flow queue while audio continues. The missing-time fallback fits the symptoms; requested timing values across a reload to confirm.
- [support#7659 play_media with option "add" cancels a pending Next/Previous (1 s debounce): the skip is lost](https://github.com/music-assistant/support/issues/7659) · LIKELY_CAUSE · 1 day · A queue add appears to cancel the one-second Next/Previous timer. Asked for a delayed-add control test to isolate the timing dependency.
- [support#7673 sendspin player only duck](https://github.com/music-assistant/support/issues/7673) · LIKELY_CAUSE · today · Sendspin group announcements interrupt independent member playback. Asked whether the group is idle before the announcement to investigate a possible fallback and playback restoration gap.
- [support#7677 UxAir 1.3.0 on LG webOS shows a pairing PIN, but Music Assistant 2.11.2 asks for a device password](https://github.com/music-assistant/support/issues/7677) · LIKELY_CAUSE · today · UxAir shows a PIN but Music Assistant requests a password. Asked for discovery flags to check legacy RAOP pairing detection; no supported override verified for 2.11.2.

## Answered today

- [support#7677 UxAir 1.3.0 on LG webOS shows a pairing PIN, but Music Assistant 2.11.2 asks for a device password](https://github.com/music-assistant/support/issues/7677) · LIKELY_CAUSE · today · UxAir shows a PIN but Music Assistant requests a password. Asked for discovery flags to check legacy RAOP pairing detection; no supported override verified for 2.11.2.
- [support#7675 Group volume and mute are locked when the group's leader has no volume control](https://github.com/music-assistant/support/issues/7675) · NEEDS_DECISION · today · LedFx-led Sendspin groups lose both UI controls despite working server commands. The frontend capability check matches the report; flagged for maintainer review.
- [support#7549 Spotify Connect volume slider goes out of sync on Sync Group Player member volume changes, potentially causing unintended volume jumps.](https://github.com/music-assistant/support/issues/7549) · NEEDS_DECISION · 6 days · Expanded diagnosis from HomePod-originated volume changes to missing Spotify Connect updates when individual group members change volume. Maintainer review needed for forwarding recalculated group volume.
