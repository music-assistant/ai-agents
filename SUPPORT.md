# Support

_Bot-MArley's answers on [music-assistant/support](https://github.com/music-assistant/support/issues): what waits on whom. Ages count from when an issue was opened._

## Needs a maintainer

- [support#6776 Migrate playlist skips tracks and chooses tracks from streaming provider when local matches](https://github.com/music-assistant/support/issues/6776) · FTBC_STILL_BROKEN · 73 days · Reporter confirmed the Qobuz playback fix but two tracks still fail to migrate and Qobuz remasters are selected over local originals. A maintainer is handling the retest; no reply posted.
- [support#6974 HomePod mini (OS 27.2) goes silent during long radio stream – session, metadata and volume stay healthy, no errors (PTP and RAOP)](https://github.com/music-assistant/support/issues/6974) · NOTHING_TO_SAY · 56 days · Reporter says the 2.11.0 auto-resume works but reports silent, healthy-looking sessions on two HomePods. Asks about disabling artwork pushes, replaying announcements and detecting the silence. MarvinSchenkel took over, so no reply.
- [support#7372 MusicCast provider fails to add Yamaha NX-70A](https://github.com/music-assistant/support/issues/7372) · FTBC_CONFIRMED · 22 days · Reporter confirmed the MusicCast test branch works for NX-70A discovery and playback and noted the aiomusiccast 0.17.0 release. Maintainer is handling the fix.
- [support#7423 First track of album gets 9s preview stream from Apple Music (preload during launch burst) — track skipped](https://github.com/music-assistant/support/issues/7423) · held, NEEDS_REPORTER_INFO · 18 days · Apple Music album's first track gets a 9s source. The excerpt confirms a short buffer but not its origin; asked for the full debug log of one album start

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

- [support#7453 Apple Music: removing a favorite sets the song to "Suggest Less" (rating -1) and does not clear the favorite on the library copy](https://github.com/music-assistant/support/issues/7453) · NOTHING_TO_SAY · 16 days · Maintainer took over and said 2.11 fixes this. Reporter suspects from the rc9 code that library-copy favorites stay and will test on 2.11. No reply posted; flagged for the team.
- [support#7491 SiriusXM Xtra channels stop after the first track: next tracks return HTTP 404](https://github.com/music-assistant/support/issues/7491) · held, NEEDS_REPORTER_INFO · 12 days · The Bob Seger content played fine, but it's unclear what kind it was. Asked whether it was an artist station, an Xtra channel or a live channel before narrowing the Xtra 404 cause.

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

- [support#7495 DLNA playback stutters after 2.11 update. Restoring from backup to 2.10.16 fixes it](https://github.com/music-assistant/support/issues/7495) · held, LIKELY_CAUSE · 12 days · DLNA stutters on 2.11 (rolled back to 2.10.16). Named the 2.11.0 default change to lossless uncompressed and the track-by-track change. Suggested testing Continuous stream and asked for the player model.

  <details><summary>The held draft</summary>

  Thanks for the detailed report, and for testing the quality levels before rolling back. You're right that 2.11.0 changed the default: "DLNA players default to lossless, uncompressed" (music-assistant/server#8239). That explains the static on your player. Setting it back to **Lossless, compressed** didn't stop the stutter, though, so quality alone doesn't seem to be the cause.

  The same release also changed how audio reaches DLNA speakers: "Play DLNA speakers track by track when they support it" (music-assistant/server#8303), and "Replace the flow mode switch with a playback method setting" (music-assistant/server#8416). Could your player be struggling with separate tracks after getting one continuous stream on 2.10.16?

  If you try 2.11.0 again, here's a quick test that needs no logs. In that player's settings, set **Playback method** to **Continuous stream** and keep **Playback quality** on **Lossless, compressed**. The [DLNA notes](https://music-assistant.io/player-support/dlna/#known-issues-notes) say a continuous stream "may solve other playback issues too", but it can stop the player's own buttons or track display from working. If the stutter goes away, that would point to the track-by-track change, but it wouldn't prove it. Either way, please also tell us the player's make and model.

  **Before the revision:**

  Thanks for the detailed report, and for already ruling out the playback quality setting by trying both FLAC and MP3. Another change in 2.11.0 hit DLNA too: "Play DLNA speakers track by track when they support it" (music-assistant/server#8303), and "Replace the flow mode switch with a playback method setting" (music-assistant/server#8416). Your player may have been getting one continuous stream on 2.10.16 and separate tracks on 2.11. Could that be what it struggles with?

  When you're ready to try 2.11 again, here's a quick test before collecting any logs. In that player's settings, set **Playback method** to **Continuous stream** and keep **Playback quality** on **Lossless, compressed**, the FLAC you had before. The [DLNA notes](https://music-assistant.io/player-support/dlna/#known-issues-notes) say a continuous stream "may solve other playback issues too", though it can stop the buttons or track info on the device itself from working. If the stutter goes away, that confirms the cause. If it doesn't, please tell us the make and model of the player and we'll take it from there.

  **Why it was held:** The revision addresses the first check, but it now states that the changed default explains the static. The reporter observed static when manually trying uncompressed playback; neither the release notes nor the available evidence establish its cause. The reply and status present that explanation as

  </details>

- [support#7525 Spotify Connect issue playing over DLNA to Cambridge Audio NP30](https://github.com/music-assistant/support/issues/7525) · FTBC_CONFIRMED · 11 days · The reporter confirmed the reworked music-assistant/server#9361 test build restores Spotify Connect and radio playback on the NP30 with both lossless qualities and no manual overrides. The maintainer is handling the fix.
- [support#7549 Spotify Connect volume slider goes out of sync on Sync Group Player member volume changes, potentially causing unintended volume jumps.](https://github.com/music-assistant/support/issues/7549) · NEEDS_DECISION · 10 days · Expanded diagnosis from HomePod-originated volume changes to missing Spotify Connect updates when individual group members change volume. Maintainer review needed for forwarding recalculated group volume.
- [support#7553 Samsung Music Studio 7: severe crackling with 24-bit PCM over Google Cast](https://github.com/music-assistant/support/issues/7553) · NEEDS_DECISION · 10 days · Live signal path confirms 48 kHz/24-bit Cast PCM crackling without resampling on 2.11.2. Recommended retaining clean 16-bit playback pending maintainer review.
- [support#7580 Explicit library album linked to the clean edition on Spotify, plays edited audio](https://github.com/music-assistant/support/issues/7580) · CONFIRMED_FROM_CODE · 9 days · Reporter supplied pre-reset database rows confirming the clean MusicBrainz and Spotify mappings. Explained the matching gap and distinguished the confirmed mismatch from the unverified lookup sequence. No further reporter information needed.
- [support#7606 Artists mixup ongoing...](https://github.com/music-assistant/support/issues/7606) · CONFIRMED_FROM_CODE · 8 days · The log and artist matcher confirm an ambiguous MusicBrainz mapping. OzGav submitted the correction and answered the reporter, who acknowledged it.
- [support#7629 Sendspin:](https://github.com/music-assistant/support/issues/7629) · NOTHING_TO_SAY · 7 days · The reporter supplied the requested logfile and described troubleshooting after the ESPHome update. Maintainers are handling the investigation; the log confirms a restart on 2.11.3.
- [support#7635 HEOS: Continuous uncompressed playback stops reproducibly near 2 GiB (~2h 15m); lossless compressed workaround](https://github.com/music-assistant/support/issues/7635) · NEEDS_DECISION · 6 days · HEOS repeatedly disconnects near 2 GiB of continuous WAV playback. Acknowledged the verified compressed workaround and requested provider review of the default and recovery behavior.
- [support#7650 (Chromecast) LG webOS Cast fails to create the WebRTC data channel for Party and Now Playing](https://github.com/music-assistant/support/issues/7650) · FTBC_CONFIRMED · 5 days · Reporter confirmed the 2.12.0b2 connection fix on LG and isolated a remaining artwork problem to service worker interception. Maintainer has taken over; no reply posted.
- [support#7657 HA restart cuts off the playing track on a Home Assistant media player; the next track starts in the same stream](https://github.com/music-assistant/support/issues/7657) · NEEDS_DECISION · 5 days · HA restart skips the current ESPHome flow track despite an uninterrupted HTTP connection. The local patch and code point to premature buffer cleanup; referred the detach behavior for a maintainer decision.
- [support#7671 AirPlay soundbar (JBL Bar 800) drops out of sync group every hour on DHCP renewal](https://github.com/music-assistant/support/issues/7671) · CONFIRMED_FROM_CODE · 4 days · The renewal debug excerpt confirms AirPlay teardown immediately before rediscovery. Explained the silent mDNS timeout and its remaining uncertainty; ready for maintainer review.
- [support#7675 Group volume and mute are locked when the group's leader has no volume control](https://github.com/music-assistant/support/issues/7675) · NEEDS_DECISION · 4 days · LedFx-led Sendspin groups lose both UI controls despite working server commands. The frontend capability check matches the report; flagged for maintainer review.
- [support#7681 Sonos speakers losing connection](https://github.com/music-assistant/support/issues/7681) · NOTHING_TO_SAY · 4 days · The reporter answered the maintainer's network topology question, confirming two routers. The maintainer is handling the investigation.
- [support#7687 Track-based Endless Mix stops after seed song with Apple Music](https://github.com/music-assistant/support/issues/7687) · FIXED_BY_OPEN_PR · 3 days · Reporter isolated the recommendation diversity difference between Apple Music and Spotify. Open music-assistant/server#9460 addresses sparse mixes separately from merged playback fix #9456. Maintainer retains the conversation.
- [support#7692 Mobile menu is too low to Access](https://github.com/music-assistant/support/issues/7692) · NOTHING_TO_SAY · 3 days · The maintainer took over troubleshooting. The reporter confirmed that the Home Assistant app works, Firefox improves when its toolbar disappears, and Chrome remains affected despite layout changes.
- [support#7704 Smart Playlist with “Only favorites” shows tracks but Update metadata leaves the cover blank](https://github.com/music-assistant/support/issues/7704) · NEEDS_DECISION · 2 days · Reporter confirmed that removing only the favourites filter restores artwork. Acknowledged the comparison and left the decision about whose favourites determine shared covers with the maintainers.
- [support#7714 StreamTheWorld radio stations fail to start due to 5-second socket read timeout](https://github.com/music-assistant/support/issues/7714) · CONFIRMED_FROM_CODE · 2 days · Confirmed StreamTheWorld startup failures caused by the five-second radio probe read timeout. Reporter verified that 15 seconds restores playback; timeout handling needs maintainer attention.
- [support#7718 Apple Music: album and artist favorites are not synchronized with the native Apple Music app](https://github.com/music-assistant/support/issues/7718) · NEEDS_DECISION · 1 day · Reporter demonstrated missing Apple Music album and artist favorites on 2.11.3. Explained the likely provider limitations and requested maintainer review of Apple's native favorites endpoint.
- [support#7721 Qobuz: adding an artist to the library is not saved in Qobuz (favorite/create returns 404)](https://github.com/music-assistant/support/issues/7721) · NEEDS_DECISION · 1 day · Qobuz artist favorites fail while albums and tracks sync. Identified a parameter mismatch and explained the independent local save; provider-side verification is needed from the maintainers.
- [support#7722 Yandex Music Connect (Ynison): UnauthorizedError in _prefetch_format_for_track wedges playback on target player until reload/restart](https://github.com/music-assistant/support/issues/7722) · CONFIRMED_FROM_CODE · 1 day · Confirmed stale player selection after a Ynison prefetch authorization failure and flagged the recovery path for trudenboy.
- [support#7723 Yandex Music Connect (Ynison): _PROGRESS_SYNC_INTERVAL (5s) > drift threshold / grace period (3s) triggers false "Seek detected" loop and audio stutters](https://github.com/music-assistant/support/issues/7723) · CONFIRMED_FROM_CODE · 1 day · Confirmed that stale local progress triggers repeated false Ynison seeks during normal playback. Explained the timing mismatch and requested provider-owner review.
- [support#7725 DLNA: HiFi Rose RS201 no longer plays since 2.11.0 (works on 2.10.16)](https://github.com/music-assistant/support/issues/7725) · NOTHING_TO_SAY · 1 day · Maintainer took over and requested comparative UPnP traces. Reporter supplied both, ruled against Stop and format alone, and offered to test a build without the empty next-track call.
- [support#7727 'Update metadata' option doesn't bypass medatada provider cache](https://github.com/music-assistant/support/issues/7727) · NOTHING_TO_SAY · 1 day · OzGav took over and suggested Refresh item. The reporter confirmed that it also fails to retrieve updated metadata; awaiting maintainer review.
- [support#7728 User avatar always uses the Home Assistant external URL, even when opened on the local network](https://github.com/music-assistant/support/issues/7728) · NEEDS_DECISION · 1 day · Local sidebar avatar requests trigger certificate prompts. Explained the likely external URL preference and flagged avatar handling for a maintainer decision.
- [support#7730 Party: guest requests land among already played songs when the queue has more than 500 items](https://github.com/music-assistant/support/issues/7730) · held, NEEDS_DECISION · today · The reported Party insertion bug matches the 500-item page limit in dev. Referred to maintainers with reproduction steps and separate, unverified duplicate-check and boost truncation risks.

  <details><summary>The held draft</summary>

  Thanks for the detailed investigation! Your findings match the current `dev` code: Party reads only the first 500 queue items when calculating where to insert a request. That explains why your request landed at index 500 while playback was near index 790 on 2.11.3, and why shortening the queue helped. The same code also appears to miss duplicates beyond that page and risks dropping later items when boosting an existing track, though neither effect has been verified on your installation. This is ready for the maintainers to review.

  **Before the revision:**

  Thanks for the detailed investigation! Could Party's 500-item limit explain what you're seeing? The current code reads only the first 500 items when calculating where to insert a request, so playback at index 790 would put the request at index 500 instead. The same limit affects duplicate checks and could cause boosting to discard the rest of a long queue, so we'd avoid boosting on queues over 500 items for now. Your observation that shortening the queue restores normal behavior fits this explanation.

  **Why it was held:** The revision correctly routes the issue to maintainers and distinguishes the unverified boost risk, but “That explains why” states the cause as proven on 2.11.3. The dev code supports that explanation, but no logs establish it on the installed build, and the verdict is NEEDS_DECISION rather than CON

  </details>

- [support#7731 Spotify (Soloist): after stopping a queue, all devices stay unavailable in the Spotify app](https://github.com/music-assistant/support/issues/7731) · NEEDS_DECISION · today · Reporter tested direct Soloist deactivation and it failed despite acknowledgement. Distinguished the shutdown timing hypothesis from the successful alternate-player workaround; maintainer review remains necessary.
- [support#7735 Apple Music: allow more than 1 concurrent stream (Family plan accounts support several)](https://github.com/music-assistant/support/issues/7735) · NEEDS_DECISION · today · Reporter supplied Apple's Family subscription terms. Asked the Apple Music codeowner to decide on an opt-in three-stream limit before the reporter opens a PR.
- [support#7738 Album reviews often show "&copy" instead of "©"](https://github.com/music-assistant/support/issues/7738) · NEEDS_DECISION · today · Reporter provided two concrete Qobuz comparisons confirming the display discrepancy. Acknowledged the examples and left the decoding layer and possible cache involvement for team investigation.

## Hardware hand-offs

- [support#7579 HomePod AirPlay playback still drops every few minutes on 2.11.1 (follow-up to #6323, possibly #6974)](https://github.com/music-assistant/support/issues/7579) · NEEDS_HARDWARE_TEST · 9 days · HomePod playback drops on both AirPlay modes on 2.11.1. Asked for a same-VLAN playback test before attributing the failures to an AirPlay bug.
- [support#7708 Sync Group drops playback when any bridged audio player (Squeezelite or Cast/AirPlay) is grouped with a Sendspin visualizer (MA 2.11.2)](https://github.com/music-assistant/support/issues/7708) · NEEDS_HARDWARE_TEST · 2 days · Spotify also drops Squeezelite from mixed groups while radio remains stable. Asked for controlled Spotify and radio comparisons on the reporter's planned same-type speaker pairs.
- [support#7741 Tidal provider: tracks fail silently with no audio on quality "Max", play fine on "High" (no errors logged)](https://github.com/music-assistant/support/issues/7741) · NEEDS_HARDWARE_TEST · today · The replacement server log yielded no extracted evidence. Asked for a single-player Max test to isolate the role of BluOS grouping.

## Waiting on reporters

- [support#7576 Problem creating lists of favorite playlists](https://github.com/music-assistant/support/issues/7576) · LIKELY_CAUSE · 9 days · Corrected local playlist test establishes that the action sees no favorite state before filtering. Explained null and disabled Plex entries; asked whether the favorite persists after reloading Music Assistant.
- [support#7653 Spotify Connect:](https://github.com/music-assistant/support/issues/7653) · LIKELY_CAUSE · 5 days · Explained the difference between Spotify Connect and the Spotify music provider and asked whether the latter is configured.
- [support#7658 HA restart: the queue of a Home Assistant media player jumps to the stream's first track at 0:00 while the device plays on](https://github.com/music-assistant/support/issues/7658) · LIKELY_CAUSE · 5 days · Repeated HA reattachments reset the flow queue while audio continues. The missing-time fallback fits the symptoms; requested timing values across a reload to confirm.
- [support#7659 play_media with option "add" cancels a pending Next/Previous (1 s debounce): the skip is lost](https://github.com/music-assistant/support/issues/7659) · LIKELY_CAUSE · 5 days · A queue add appears to cancel the one-second Next/Previous timer. Asked for a delayed-add control test to isolate the timing dependency.
- [support#7673 sendspin player only duck](https://github.com/music-assistant/support/issues/7673) · LIKELY_CAUSE · 4 days · Sendspin group announcements interrupt independent member playback. Asked whether the group is idle before the announcement to investigate a possible fallback and playback restoration gap.
- [support#7677 UxAir 1.3.0 on LG webOS shows a pairing PIN, but Music Assistant 2.11.2 asks for a device password](https://github.com/music-assistant/support/issues/7677) · LIKELY_CAUSE · 4 days · UxAir shows a PIN but Music Assistant requests a password. Asked for discovery flags to check legacy RAOP pairing detection; no supported override verified for 2.11.2.
- [support#7680 Podcast episode resumes audio but timeline restarts at 0:00 and progress is overwritten when queue repeat is "all" (Sonos)](https://github.com/music-assistant/support/issues/7680) · ALREADY_FIXED · 4 days · Single-item repeat all loses podcast resume progress on Sonos 2.11.2. Pointed to matching fixes documented in 2.12.0b1 beta and requested verification on the Roam.
- [support#7686 WiiM surrounds rediscovered as DLNA only after theater master removal](https://github.com/music-assistant/support/issues/7686) · NOTHING_TO_SAY · 3 days · A maintainer explained the merged WiiM fix and requested verification. The reporter offered to recreate the issue and report back; no test result yet.
- [support#7693 Web player stutters with Opus over HTTPS (Chrome); FLAC over plain HTTP is smooth](https://github.com/music-assistant/support/issues/7693) · LIKELY_CAUSE · 3 days · Chrome web player stutters with Opus over HTTPS. Explained the existing Sendspin quality setting and requested a FLAC test over the same HTTPS connection to isolate the codec.
- [support#7703 (Chromecast) 2.11.2: LG Music Flow speakers report "media playback error" – Cast now gets an HLS stream (.flac/index.m3u8); 2.10.16 works](https://github.com/music-assistant/support/issues/7703) · LIKELY_CAUSE · 2 days · LG Music Flow playback regressed between 2.10.16 and 2.11.2. Suspect FLAC-over-HLS compatibility; requested diagnostics from a single-speaker failure.
- [support#7720 Infinite Playlist is playing same songs](https://github.com/music-assistant/support/issues/7720) · NOT_A_BUG · 1 day · Reporter questioned why only favorites are included. Explained the distinction between Deezer track and playlist synchronization and the library mix's selection criteria.
- [support#7726 Sync group members missing after transferring the queue to another group (Sonos S1)](https://github.com/music-assistant/support/issues/7726) · LIKELY_CAUSE · 1 day · Direct playback confirms House can play all four speakers. Suspect stale membership during transfer; asked whether Sonos shows the missing speakers as ungrouped or grouped but silent.
- [support#7736 gPodder wil not sync](https://github.com/music-assistant/support/issues/7736) · NEEDS_REPORTER_INFO · today · The reporter confirmed only the task traceback is available. Explained provider-level debug logging and asked for the HTTP status from Nextcloud's access log.

## Answered today

- [support#7741 Tidal provider: tracks fail silently with no audio on quality "Max", play fine on "High" (no errors logged)](https://github.com/music-assistant/support/issues/7741) · NEEDS_HARDWARE_TEST · today · The replacement server log yielded no extracted evidence. Asked for a single-player Max test to isolate the role of BluOS grouping.
- [support#7741 Tidal provider: tracks fail silently with no audio on quality "Max", play fine on "High" (no errors logged)](https://github.com/music-assistant/support/issues/7741) · NEEDS_REPORTER_INFO · today · Tidal Max fails silently on selected tracks through BluOS, while High works. Requested the actual MA server log to isolate the failing stage.
- [support#7738 Album reviews often show "&copy" instead of "©"](https://github.com/music-assistant/support/issues/7738) · NEEDS_DECISION · today · Reporter provided two concrete Qobuz comparisons confirming the display discrepancy. Acknowledged the examples and left the decoding layer and possible cache involvement for team investigation.
- [support#7738 Album reviews often show "&copy" instead of "©"](https://github.com/music-assistant/support/issues/7738) · LIKELY_CAUSE · today · Literal copyright entities in reviews and biographies; asked for a specific Qobuz album to distinguish source metadata from rendering and investigate the apparent improvement.
- [support#7731 Spotify (Soloist): after stopping a queue, all devices stay unavailable in the Spotify app](https://github.com/music-assistant/support/issues/7731) · NEEDS_DECISION · today · Reporter tested direct Soloist deactivation and it failed despite acknowledgement. Distinguished the shutdown timing hypothesis from the successful alternate-player workaround; maintainer review remains necessary.
- [support#7731 Spotify (Soloist): after stopping a queue, all devices stay unavailable in the Spotify app](https://github.com/music-assistant/support/issues/7731) · NEEDS_DECISION · today · Reporter confirmed the session-release workaround succeeded in three rounds and manually restored availability after the control failed. Escalated the Soloist shutdown behavior for maintainer review.
- [support#7736 gPodder wil not sync](https://github.com/music-assistant/support/issues/7736) · NEEDS_REPORTER_INFO · today · The reporter confirmed only the task traceback is available. Explained provider-level debug logging and asked for the HTTP status from Nextcloud's access log.
- [support#7736 gPodder wil not sync](https://github.com/music-assistant/support/issues/7736) · NEEDS_REPORTER_INFO · today · Nextcloud gPodder sync fails fetching subscriptions. Asked for the HTTP response status from the server log, if available.
- [support#7735 Apple Music: allow more than 1 concurrent stream (Family plan accounts support several)](https://github.com/music-assistant/support/issues/7735) · NEEDS_DECISION · today · Reporter supplied Apple's Family subscription terms. Asked the Apple Music codeowner to decide on an opt-in three-stream limit before the reporter opens a PR.
- [support#7735 Apple Music: allow more than 1 concurrent stream (Family plan accounts support several)](https://github.com/music-assistant/support/issues/7735) · FEATURE_REQUEST · today · Family-plan concurrency feature request. Confirmed the fixed one-stream limit and requested Apple's documented allowance for a single Apple ID before considering a PR.
