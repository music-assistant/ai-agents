# Support

_Bot-MArley's answers on [music-assistant/support](https://github.com/music-assistant/support/issues): what waits on whom. Ages count from when an issue was opened._

## Needs a maintainer

- [support#6776 Migrate playlist skips tracks and chooses tracks from streaming provider when local matches](https://github.com/music-assistant/support/issues/6776) · FTBC_STILL_BROKEN · 76 days · Reporter confirmed the Qobuz playback fix but two tracks still fail to migrate and Qobuz remasters are selected over local originals. A maintainer is handling the retest; no reply posted.
- [support#6974 HomePod mini (OS 27.2) goes silent during long radio stream – session, metadata and volume stay healthy, no errors (PTP and RAOP)](https://github.com/music-assistant/support/issues/6974) · NOTHING_TO_SAY · 59 days · Reporter says the 2.11.0 auto-resume works but reports silent, healthy-looking sessions on two HomePods. Asks about disabling artwork pushes, replaying announcements and detecting the silence. MarvinSchenkel took over, so no reply.
- [support#7372 MusicCast provider fails to add Yamaha NX-70A](https://github.com/music-assistant/support/issues/7372) · FTBC_CONFIRMED · 25 days · Reporter confirmed the MusicCast test branch works for NX-70A discovery and playback and noted the aiomusiccast 0.17.0 release. Maintainer is handling the fix.
- [support#7423 First track of album gets 9s preview stream from Apple Music (preload during launch burst) — track skipped](https://github.com/music-assistant/support/issues/7423) · held, NEEDS_REPORTER_INFO · 21 days · Apple Music album's first track gets a 9s source. The excerpt confirms a short buffer but not its origin; asked for the full debug log of one album start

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

- [support#7429 Samsung HW-Q990D: AirPlay 2 connect refused breaks Sendspin sync group; Chromecast connection resets every 10-25 min](https://github.com/music-assistant/support/issues/7429) · held, NEEDS_HARDWARE_TEST · 20 days · Reporter couldn't move Sendspin to Chromecast on 2.10.16 because the option is greyed out. Explained that the hand-over arrived in 2.11.0b10 and asked them to test on 2.11.0rc7 whether the soundbar stays in the group.

  <details><summary>The held draft</summary>

  Thanks for trying that and for the screenshots, qwerc. Sorry, my earlier steps depended on a change that isn't in 2.10.16. That is likely why Sendspin still says it runs via AirPlay and is greyed out once AirPlay is off.

  The change that gives a speaker a Sendspin output when its AirPlay output is switched off arrived in 2.11.0b10 (music-assistant/server#7753). It is in the current release candidate, 2.11.0rc7, but not yet in a stable release.

  If you're comfortable trying 2.11.0rc7:

  1. Install the beta version of the Music Assistant app (currently 2.11.0rc7).
  2. In the soundbar's player settings, keep AirPlay off and check whether the Sendspin section now says it runs over Chromecast.
  3. If it does, switch that Sendspin output on yourself. Sendspin over Cast is experimental, so it starts out off.
  4. Start playback on the sync group and tell us whether the soundbar stays in the group.

  This would only change which protocol carries the soundbar's Sendspin output. We don't know yet whether the soundbar can run Sendspin over Cast or whether that stops it dropping out. Some Cast firmwares can't run it, and you only find out the first time you play. You may also need to set the soundbar's playback delay by hand to keep it in sync.

  **Before the revision:**

  Thanks for trying that, and for the clear description of what you saw. qwerc, sorry: my earlier steps only work on a newer version than yours. On 2.10.16 the soundbar's Sendspin output stays tied to AirPlay, so the setting is greyed out once AirPlay is off, as you found. This isn't a bug in how 2.10.16 picks the carrier. Moving the output to another protocol when AirPlay is switched off was added in 2.11.0b10 ("Give a speaker a Sendspin output when its AirPlay output is switched off", music-assistant/server#7753). It is in the current release candidate, 2.11.0rc7, but not yet in a stable release.

  If you'd like to try it on the beta:

  1. Switch to the beta version of the Music Assistant app (currently 2.11.0rc7).
  2. In the soundbar's player settings, keep AirPlay off. The Sendspin section should now say it runs over Chromecast.
  3. Switch that Sendspin output on yourself. Sendspin over Cast is experimental, so it starts out off.
  4. Start playback on the sync group and tell us whether the soundbar stays in.

  One caveat: Sendspin over Cast is still experimental. Some Cast firmwares can't run it, and you only find out the first time you play. You may also need to set the soundbar's playback delay by hand to keep it in sync.

  **Why it was held:** The reporter mentions screenshots, but facts.md records no screenshot attachment and the thread contains none. Thank them for describing the settings and attribute the observation in status.cause to their report rather than claiming to have seen screenshots.

  </details>

- [support#7453 Apple Music: removing a favorite sets the song to "Suggest Less" (rating -1) and does not clear the favorite on the library copy](https://github.com/music-assistant/support/issues/7453) · NOTHING_TO_SAY · 18 days · Maintainer took over and said 2.11 fixes this. Reporter suspects from the rc9 code that library-copy favorites stay and will test on 2.11. No reply posted; flagged for the team.
- [support#7491 SiriusXM Xtra channels stop after the first track: next tracks return HTTP 404](https://github.com/music-assistant/support/issues/7491) · held, NEEDS_REPORTER_INFO · 15 days · The Bob Seger content played fine, but it's unclear what kind it was. Asked whether it was an artist station, an Xtra channel or a live channel before narrowing the Xtra 404 cause.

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

- [support#7495 DLNA playback stutters after 2.11 update. Restoring from backup to 2.10.16 fixes it](https://github.com/music-assistant/support/issues/7495) · held, LIKELY_CAUSE · 15 days · DLNA stutters on 2.11 (rolled back to 2.10.16). Named the 2.11.0 default change to lossless uncompressed and the track-by-track change. Suggested testing Continuous stream and asked for the player model.

  <details><summary>The held draft</summary>

  Thanks for the detailed report, and for testing the quality levels before rolling back. You're right that 2.11.0 changed the default: "DLNA players default to lossless, uncompressed" (music-assistant/server#8239). That explains the static on your player. Setting it back to **Lossless, compressed** didn't stop the stutter, though, so quality alone doesn't seem to be the cause.

  The same release also changed how audio reaches DLNA speakers: "Play DLNA speakers track by track when they support it" (music-assistant/server#8303), and "Replace the flow mode switch with a playback method setting" (music-assistant/server#8416). Could your player be struggling with separate tracks after getting one continuous stream on 2.10.16?

  If you try 2.11.0 again, here's a quick test that needs no logs. In that player's settings, set **Playback method** to **Continuous stream** and keep **Playback quality** on **Lossless, compressed**. The [DLNA notes](https://music-assistant.io/player-support/dlna/#known-issues-notes) say a continuous stream "may solve other playback issues too", but it can stop the player's own buttons or track display from working. If the stutter goes away, that would point to the track-by-track change, but it wouldn't prove it. Either way, please also tell us the player's make and model.

  **Before the revision:**

  Thanks for the detailed report, and for already ruling out the playback quality setting by trying both FLAC and MP3. Another change in 2.11.0 hit DLNA too: "Play DLNA speakers track by track when they support it" (music-assistant/server#8303), and "Replace the flow mode switch with a playback method setting" (music-assistant/server#8416). Your player may have been getting one continuous stream on 2.10.16 and separate tracks on 2.11. Could that be what it struggles with?

  When you're ready to try 2.11 again, here's a quick test before collecting any logs. In that player's settings, set **Playback method** to **Continuous stream** and keep **Playback quality** on **Lossless, compressed**, the FLAC you had before. The [DLNA notes](https://music-assistant.io/player-support/dlna/#known-issues-notes) say a continuous stream "may solve other playback issues too", though it can stop the buttons or track info on the device itself from working. If the stutter goes away, that confirms the cause. If it doesn't, please tell us the make and model of the player and we'll take it from there.

  **Why it was held:** The revision addresses the first check, but it now states that the changed default explains the static. The reporter observed static when manually trying uncompressed playback; neither the release notes nor the available evidence establish its cause. The reply and status present that explanation as

  </details>

- [support#7525 Spotify Connect issue playing over DLNA to Cambridge Audio NP30](https://github.com/music-assistant/support/issues/7525) · FTBC_CONFIRMED · 14 days · The reporter confirmed the reworked music-assistant/server#9361 test build restores Spotify Connect and radio playback on the NP30 with both lossless qualities and no manual overrides. The maintainer is handling the fix.
- [support#7549 Spotify Connect volume slider goes out of sync on Sync Group Player member volume changes, potentially causing unintended volume jumps.](https://github.com/music-assistant/support/issues/7549) · NEEDS_DECISION · 13 days · Expanded diagnosis from HomePod-originated volume changes to missing Spotify Connect updates when individual group members change volume. Maintainer review needed for forwarding recalculated group volume.
- [support#7580 Explicit library album linked to the clean edition on Spotify, plays edited audio](https://github.com/music-assistant/support/issues/7580) · CONFIRMED_FROM_CODE · 12 days · Reporter supplied pre-reset database rows confirming the clean MusicBrainz and Spotify mappings. Explained the matching gap and distinguished the confirmed mismatch from the unverified lookup sequence. No further reporter information needed.
- [support#7606 Artists mixup ongoing...](https://github.com/music-assistant/support/issues/7606) · CONFIRMED_FROM_CODE · 11 days · The log and artist matcher confirm an ambiguous MusicBrainz mapping. OzGav submitted the correction and answered the reporter, who acknowledged it.
- [support#7629 Sendspin:](https://github.com/music-assistant/support/issues/7629) · NOTHING_TO_SAY · 9 days · The reporter supplied a new log for the unavailable Housewave speakers. Maintainers are handling the investigation; no additional reply needed.
- [support#7635 HEOS: Continuous uncompressed playback stops reproducibly near 2 GiB (~2h 15m); lossless compressed workaround](https://github.com/music-assistant/support/issues/7635) · NEEDS_DECISION · 9 days · HEOS repeatedly disconnects near 2 GiB of continuous WAV playback. Acknowledged the verified compressed workaround and requested provider review of the default and recovery behavior.
- [support#7650 (Chromecast) LG webOS Cast fails to create the WebRTC data channel for Party and Now Playing](https://github.com/music-assistant/support/issues/7650) · FTBC_CONFIRMED · 8 days · Reporter confirmed the 2.12.0b2 connection fix on LG and isolated a remaining artwork problem to service worker interception. Maintainer has taken over; no reply posted.
- [support#7657 HA restart cuts off the playing track on a Home Assistant media player; the next track starts in the same stream](https://github.com/music-assistant/support/issues/7657) · NEEDS_DECISION · 8 days · HA restart skips the current ESPHome flow track despite an uninterrupted HTTP connection. The local patch and code point to premature buffer cleanup; referred the detach behavior for a maintainer decision.
- [support#7671 AirPlay soundbar (JBL Bar 800) drops out of sync group every hour on DHCP renewal](https://github.com/music-assistant/support/issues/7671) · CONFIRMED_FROM_CODE · 7 days · The renewal debug excerpt confirms AirPlay teardown immediately before rediscovery. Explained the silent mDNS timeout and its remaining uncertainty; ready for maintainer review.
- [support#7681 Sonos speakers losing connection](https://github.com/music-assistant/support/issues/7681) · NOTHING_TO_SAY · 6 days · The reporter answered the maintainer's network topology question, confirming two routers. The maintainer is handling the investigation.
- [support#7687 Track-based Endless Mix stops after seed song with Apple Music](https://github.com/music-assistant/support/issues/7687) · FIXED_BY_OPEN_PR · 6 days · Reporter isolated the recommendation diversity difference between Apple Music and Spotify. Open music-assistant/server#9460 addresses sparse mixes separately from merged playback fix #9456. Maintainer retains the conversation.
- [support#7693 Web player stutters with Opus over HTTPS (Chrome); FLAC over plain HTTP is smooth](https://github.com/music-assistant/support/issues/7693) · NOTHING_TO_SAY · 5 days · Reporter supplied the requested timed measurements, strongly supporting audio output overload rather than clock rejection. Marcel took over the sendspin-js investigation; no further reply needed.
- [support#7704 Smart Playlist with “Only favorites” shows tracks but Update metadata leaves the cover blank](https://github.com/music-assistant/support/issues/7704) · NEEDS_DECISION · 5 days · Reporter confirmed that removing only the favourites filter restores artwork. Acknowledged the comparison and left the decision about whose favourites determine shared covers with the maintainers.
- [support#7714 StreamTheWorld radio stations fail to start due to 5-second socket read timeout](https://github.com/music-assistant/support/issues/7714) · CONFIRMED_FROM_CODE · 4 days · Confirmed StreamTheWorld startup failures caused by the five-second radio probe read timeout. Reporter verified that 15 seconds restores playback; timeout handling needs maintainer attention.
- [support#7718 Apple Music: album and artist favorites are not synchronized with the native Apple Music app](https://github.com/music-assistant/support/issues/7718) · NEEDS_DECISION · 4 days · Reporter demonstrated missing Apple Music album and artist favorites on 2.11.3. Explained the likely provider limitations and requested maintainer review of Apple's native favorites endpoint.
- [support#7721 Qobuz: adding an artist to the library is not saved in Qobuz (favorite/create returns 404)](https://github.com/music-assistant/support/issues/7721) · NEEDS_DECISION · 4 days · Qobuz artist favorites fail while albums and tracks sync. Identified a parameter mismatch and explained the independent local save; provider-side verification is needed from the maintainers.
- [support#7723 Yandex Music Connect (Ynison): _PROGRESS_SYNC_INTERVAL (5s) > drift threshold / grace period (3s) triggers false "Seek detected" loop and audio stutters](https://github.com/music-assistant/support/issues/7723) · CONFIRMED_FROM_CODE · 4 days · Confirmed that stale local progress triggers repeated false Ynison seeks during normal playback. Explained the timing mismatch and requested provider-owner review.
- [support#7727 'Update metadata' option doesn't bypass medatada provider cache](https://github.com/music-assistant/support/issues/7727) · NOTHING_TO_SAY · 3 days · OzGav took over and suggested Refresh item. The reporter confirmed that it also fails to retrieve updated metadata; awaiting maintainer review.
- [support#7728 User avatar always uses the Home Assistant external URL, even when opened on the local network](https://github.com/music-assistant/support/issues/7728) · NEEDS_DECISION · 3 days · Local sidebar avatar requests trigger certificate prompts. Explained the likely external URL preference and flagged avatar handling for a maintainer decision.
- [support#7745 Samsung HW-Q990D: volume drops at AirPlay start with "follow protocol" (21 -> 3), fine with volume control set to Chromecast](https://github.com/music-assistant/support/issues/7745) · FIXED_BY_OPEN_PR · 2 days · Reporter confirmed the volume mismatch during playback. The maintainer reproduced it and took over. music-assistant/server#9598 proposes a fix; Chromecast volume control remains the workaround.
- [support#7746 Samsung HW-Q990D: first AirPlay 2 start fails while an iPhone is streaming to it, second attempt works](https://github.com/music-assistant/support/issues/7746) · NEEDS_DECISION · 2 days · Reported AirPlay 2 startup failure during iPhone handover on a Samsung HW-Q990D. Explained the observed failure and flagged a delayed automatic retry for a maintainer decision.
- [support#7750 Yoto provider: setup always fails with "Login failed" because yoto-api crashes when Yoto's token refresh omits refresh_token](https://github.com/music-assistant/support/issues/7750) · NEEDS_DECISION · 2 days · Yoto setup fails on a non-rotating refresh response. Reporter verified an upstream dependency patch locally. Asked pantsman0 to review dependency handling and misleading login errors.
- [support#7755 Sonic Analysis fails for merged tracks with differing lengths](https://github.com/music-assistant/support/issues/7755) · NEEDS_DECISION · 2 days · Reporter clarified the genuine 18-second duration gap. Explained why revised CLAP placement may mask the failure and left the source-specific duration handling for maintainer review.
- [support#7757 Embedded cover of a track played by URL never loads (imageproxy answers 404)](https://github.com/music-assistant/support/issues/7757) · NEEDS_DECISION · 2 days · Embedded covers fail for MP3s played by URL. The code supports the reporter's hypothesis that HTTP fetching bypasses artwork extraction. Decoder verification is with the team.
- [support#7759 Incorrect sort order for imported Spotify albums](https://github.com/music-assistant/support/issues/7759) · NEEDS_DECISION · 2 days · Reporter confirmed both sort directions were tested. Explained how newest-first imports without Spotify save dates can reverse the original chronology and referred date handling to the maintainers.
- [support#7770 Squeezelite: Jivelite's Now Playing is blank or won't open during Spotify Connect (null artist/album)](https://github.com/music-assistant/support/issues/7770) · NEEDS_DECISION · 1 day · Reporter isolated the radio-only metadata refresh and demonstrated that the full local patch restores Jivelite's display and timing. No further original-code test needed; ready for maintainer review.
- [support#7772 (Deezer) Long tracks (> ~5m50) cut off early with ContentLengthError / ConnectionResetError(104) when Audio Buffer is Balanced (HA Green 4 GB RAM)](https://github.com/music-assistant/support/issues/7772) · CONFIRMED_FROM_CODE · 1 day · Confirmed missing recovery from interrupted Deezer downloads and flagged it for jdaberkow. The proposed buffer-related CDN timeout remains unproven.
- [support#7776 Soundcloud feed skips 10 newest items](https://github.com/music-assistant/support/issues/7776) · NEEDS_DECISION · 1 day · SoundCloud Feed skips ten newest tracks. Reporter verified a local offset correction; asked robsonke to review whether the fix belongs upstream or in the provider.
- [support#7782 YouTube Music Premium check rejects valid Premium accounts — itag 141 is never returned](https://github.com/music-assistant/support/issues/7782) · DUPLICATE · today · Matched the Premium login rejection to #6911, distinguished the format check from the unproven DASH explanation, and requested codeowner review of the new reproduction.
- [support#7783 Keep snapserver group attached to MA stream while paused/stopped](https://github.com/music-assistant/support/issues/7783) · NEEDS_DECISION · today · Reporter wants Snapcast Play to work after Stop or Pause. Explained the likely effect of stream reassignment, asked whether MA can resume playback, and flagged the shared-stream design decision.
- [support#7790 Track sometimes skips early during Smart Fades in continuous flow](https://github.com/music-assistant/support/issues/7790) · FIXED_BY_OPEN_PR · today · Intermittent early skips during Smart Fades; acknowledged the synthetic regression and linked the reporter's open fix in music-assistant/server#9670 for maintainer review.
- [support#7793 Search panel does not search when Return pressed after context changed with the keyboard](https://github.com/music-assistant/support/issues/7793) · NEEDS_DECISION · today · Reporter clarified that Shift+Tab should not be required. Explained the separate Search button and Return handlers and referred the keyboard interaction to maintainers for review.

## Hardware hand-offs

- [support#7741 Tidal provider: tracks fail silently with no audio on quality "Max", play fine on "High" (no errors logged)](https://github.com/music-assistant/support/issues/7741) · NEEDS_HARDWARE_TEST · 2 days · Reporter confirmed the Max-only failure on an ungrouped Bluesound player. Asked for a non-Bluesound playback comparison to distinguish Tidal stream handling from BluOS delivery.
- [support#7747 AirPlay: radio stream makes LinkPlay amp report position > duration](https://github.com/music-assistant/support/issues/7747) · NEEDS_HARDWARE_TEST · 2 days · SiriusXM over AirPlay produces impossible LinkPlay positions. Asked for readings across the first song change to isolate the timing mismatch.

## Waiting on reporters

- [support#7576 Problem creating lists of favorite playlists](https://github.com/music-assistant/support/issues/7576) · LIKELY_CAUSE · 12 days · Corrected local playlist test establishes that the action sees no favorite state before filtering. Explained null and disabled Plex entries; asked whether the favorite persists after reloading Music Assistant.
- [support#7579 HomePod AirPlay playback still drops every few minutes on 2.11.1 (follow-up to #6323, possibly #6974)](https://github.com/music-assistant/support/issues/7579) · NOTHING_TO_SAY · 12 days · Reporter reports no further HomePod dropouts on the same VLAN with 2.11.3 and will monitor for a few more days. Maintainer already handled the troubleshooting.
- [support#7653 Spotify Connect:](https://github.com/music-assistant/support/issues/7653) · LIKELY_CAUSE · 8 days · Explained the difference between Spotify Connect and the Spotify music provider and asked whether the latter is configured.
- [support#7658 HA restart: the queue of a Home Assistant media player jumps to the stream's first track at 0:00 while the device plays on](https://github.com/music-assistant/support/issues/7658) · LIKELY_CAUSE · 8 days · Repeated HA reattachments reset the flow queue while audio continues. The missing-time fallback fits the symptoms; requested timing values across a reload to confirm.
- [support#7659 play_media with option "add" cancels a pending Next/Previous (1 s debounce): the skip is lost](https://github.com/music-assistant/support/issues/7659) · LIKELY_CAUSE · 8 days · A queue add appears to cancel the one-second Next/Previous timer. Asked for a delayed-add control test to isolate the timing dependency.
- [support#7673 sendspin player only duck](https://github.com/music-assistant/support/issues/7673) · LIKELY_CAUSE · 7 days · Sendspin group announcements interrupt independent member playback. Asked whether the group is idle before the announcement to investigate a possible fallback and playback restoration gap.
- [support#7677 UxAir 1.3.0 on LG webOS shows a pairing PIN, but Music Assistant 2.11.2 asks for a device password](https://github.com/music-assistant/support/issues/7677) · LIKELY_CAUSE · 7 days · UxAir shows a PIN but Music Assistant requests a password. Asked for discovery flags to check legacy RAOP pairing detection; no supported override verified for 2.11.2.
- [support#7680 Podcast episode resumes audio but timeline restarts at 0:00 and progress is overwritten when queue repeat is "all" (Sonos)](https://github.com/music-assistant/support/issues/7680) · ALREADY_FIXED · 7 days · Single-item repeat all loses podcast resume progress on Sonos 2.11.2. Pointed to matching fixes documented in 2.12.0b1 beta and requested verification on the Roam.
- [support#7686 WiiM surrounds rediscovered as DLNA only after theater master removal](https://github.com/music-assistant/support/issues/7686) · NOTHING_TO_SAY · 6 days · A maintainer explained the merged WiiM fix and requested verification. The reporter offered to recreate the issue and report back; no test result yet.
- [support#7703 (Chromecast) 2.11.2: LG Music Flow speakers report "media playback error" – Cast now gets an HLS stream (.flac/index.m3u8); 2.10.16 works](https://github.com/music-assistant/support/issues/7703) · LIKELY_CAUSE · 5 days · LG Music Flow playback regressed between 2.10.16 and 2.11.2. Suspect FLAC-over-HLS compatibility; requested diagnostics from a single-speaker failure.
- [support#7708 Sync Group drops playback when any bridged audio player (Squeezelite or Cast/AirPlay) is grouped with a Sendspin visualizer (MA 2.11.2)](https://github.com/music-assistant/support/issues/7708) · NOTHING_TO_SAY · 5 days · Reporter clarified the ESP32 board models but has not yet tested the merged change. Maintainer is handling the investigation; no reply needed.
- [support#7720 Infinite Playlist is playing same songs](https://github.com/music-assistant/support/issues/7720) · NOT_A_BUG · 4 days · Reporter questioned why only favorites are included. Explained the distinction between Deezer track and playlist synchronization and the library mix's selection criteria.
- [support#7736 gPodder wil not sync](https://github.com/music-assistant/support/issues/7736) · NEEDS_REPORTER_INFO · 3 days · The reporter confirmed only the task traceback is available. Explained provider-level debug logging and asked for the HTTP status from Nextcloud's access log.
- [support#7761 Regression: iPadOS 15.8.8 shows black screen after Reconnecting (MA 2.11.3)](https://github.com/music-assistant/support/issues/7761) · NEEDS_REPORTER_INFO · 1 day · Reporter confirmed sustained WebSocket communication during the black screen. Requested a privacy-safe DOM check to narrow down the frontend rendering failure.
- [support#7781 Sonos joined to a Sendspin player goes silent: Sendspin→AirPlay bridge stops sending audio while MA keeps reporting "playing"](https://github.com/music-assistant/support/issues/7781) · NOTHING_TO_SAY · today · The reporter's correction was already addressed in the latest reply. Awaiting the requested live Sonos volume test.
- [support#7784 Yoto provider: seek / chapter skip in audiobook produces no audio ("produced no audio data - skipping")](https://github.com/music-assistant/support/issues/7784) · LIKELY_CAUSE · today · Yoto audiobooks stop at chapter 2 even without seeking. Suspect multipart stream handling; requested the playback log across the natural transition and flagged the Yoto codeowner.
- [support#7791 No playback on roku soundbar through media assistant](https://github.com/music-assistant/support/issues/7791) · NEEDS_REPORTER_INFO · today · Reporter confirmed multiple tracks stall while TTS works. Asked whether announcements use Music Assistant’s Roku player or Home Assistant’s native Roku integration.
- [support#7792 Crash on parsing metadata](https://github.com/music-assistant/support/issues/7792) · NEEDS_REPORTER_INFO · today · Reported a restart during scanning and remote playback on 2.11.3. The Wikipedia stall and FFmpeg broken pipes do not establish the cause; requested Supervisor logs around the incident.
- [support#7794 Qobuz singles misidentified as albums](https://github.com/music-assistant/support/issues/7794) · LIKELY_CAUSE · today · Qobuz singles appear as albums in artist listings but correctly on detail pages. Suspected inconsistent release metadata; requested a specific Qobuz link to verify against #7115.

## Answered today

- [support#7793 Search panel does not search when Return pressed after context changed with the keyboard](https://github.com/music-assistant/support/issues/7793) · NEEDS_DECISION · today · Reporter clarified that Shift+Tab should not be required. Explained the separate Search button and Return handlers and referred the keyboard interaction to maintainers for review.
- [support#7791 No playback on roku soundbar through media assistant](https://github.com/music-assistant/support/issues/7791) · NEEDS_REPORTER_INFO · today · Reporter confirmed multiple tracks stall while TTS works. Asked whether announcements use Music Assistant’s Roku player or Home Assistant’s native Roku integration.
- [support#7794 Qobuz singles misidentified as albums](https://github.com/music-assistant/support/issues/7794) · LIKELY_CAUSE · today · Qobuz singles appear as albums in artist listings but correctly on detail pages. Suspected inconsistent release metadata; requested a specific Qobuz link to verify against #7115.
- [support#7793 Search panel does not search when Return pressed after context changed with the keyboard](https://github.com/music-assistant/support/issues/7793) · LIKELY_CAUSE · today · Global search does not submit on Return after keyboard filter selection. Suspect focus remains on the filter; asked the reporter to test returning focus to the search field.
- [support#7791 No playback on roku soundbar through media assistant](https://github.com/music-assistant/support/issues/7791) · NEEDS_HARDWARE_TEST · today · Reporter confirmed the song plays on PC and phone. Asked whether a different song also stalls at 0:00 on the Roku soundbar.
- [support#7791 No playback on roku soundbar through media assistant](https://github.com/music-assistant/support/issues/7791) · NEEDS_REPORTER_INFO · today · The second diagnostics report showed no exceptions. Asked for a same-song comparison on another player to isolate the Roku playback failure.
- [support#7792 Crash on parsing metadata](https://github.com/music-assistant/support/issues/7792) · NEEDS_REPORTER_INFO · today · Reported a restart during scanning and remote playback on 2.11.3. The Wikipedia stall and FFmpeg broken pipes do not establish the cause; requested Supervisor logs around the incident.
- [support#7791 No playback on roku soundbar through media assistant](https://github.com/music-assistant/support/issues/7791) · NEEDS_REPORTER_INFO · today · Manual launch does not restore Roku playback. Requested a timestamped server log excerpt to investigate why audio never starts.
- [support#7791 No playback on roku soundbar through media assistant](https://github.com/music-assistant/support/issues/7791) · NEEDS_HARDWARE_TEST · today · Reporter confirmed the Roku timer does not advance. Asked for a playback test with Media Assistant already open to isolate the app launch path.
- [support#7791 No playback on roku soundbar through media assistant](https://github.com/music-assistant/support/issues/7791) · NEEDS_HARDWARE_TEST · today · Roku soundbar displays metadata but produces no audio since 2.11.0. Asked for a playback timer check on the Roku to narrow down the failure.
- [support#7790 Track sometimes skips early during Smart Fades in continuous flow](https://github.com/music-assistant/support/issues/7790) · FIXED_BY_OPEN_PR · today · Intermittent early skips during Smart Fades; acknowledged the synthetic regression and linked the reporter's open fix in music-assistant/server#9670 for maintainer review.
- [support#7770 Squeezelite: Jivelite's Now Playing is blank or won't open during Spotify Connect (null artist/album)](https://github.com/music-assistant/support/issues/7770) · NEEDS_DECISION · 1 day · Reporter isolated the radio-only metadata refresh and demonstrated that the full local patch restores Jivelite's display and timing. No further original-code test needed; ready for maintainer review.
