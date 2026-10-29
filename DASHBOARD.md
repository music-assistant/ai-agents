# Music Assistant PR triage

## Run summary

**Run:** 2026-10-29T17:45:03Z

- **Newly needs maintainer attention / SLA:** [frontend#2146](https://github.com/music-assistant/frontend/pull/2146) (marked ready for review 17:13Z; needs a maintainer's call on the hover-fade design). 🔴 [server#6901](https://github.com/music-assistant/server/pull/6901) has needed attention for 9 days. Several older ready-to-merge PRs are close to the 7-day SLA (see the matrix rows, which were not rewritten this run).
- **Verdict changes:** server#3611 stays not ready (waiting for author); server#7163 almost ready, waiting for author; frontend#3035, #2710, #2146, server#7162 and #6901 almost ready; models#447, #448, frontend#3049, #3050, #3014, #3066, server#7201 and #7235 ready to merge (second opinions now `ok` for all of them).
- **Auto-approved this run:** none (none qualified).
- **Feedback posted this run (3):** follow-ups on server#7163 (API_SCHEMA_VERSION bump) and server#6901 (duplicated `_get_font`, merge conflict), and a short note on frontend#3066 (new head is only a merge from main). All three confirmed landed. The other reviewed PRs already had a review on their head and nothing new to add.
- **Hardware testing:** nothing new.
- **Reporter replies / 7-day reminders:** the reporter check was not re-run this run; earlier entries still stand.
- **Second opinions:** GPT/OHF-Sage results now exist and are `ok` for the current head of the 15 PRs reviewed (the earlier 401 failures are gone). Dispatched `GPT review` for frontend#2146 (results arrived and were used), frontend#3072 and #3076 (waiting for results). server#7257 has GPT but no Sage result yet.
- **Not reviewed this run (15-PR cap, oldest change first), next run:** frontend#3076 (new head, author fixed review points), #3072 (head changed, stvncode's review points), #3073 (stvncode review, author reply), #3047 (stvncode reply), #3038, #3034, server#7193, server#6948 (new head aefcd31 to 405a26f).
- **Failures:** none. Copilot reviews are off. The matrix rows and older per-PR sections below were not rewritten; the PRs reviewed this run are in "Reviewed this run (17:45 UTC)" and `state.json` is current. `state.json` gained entries for several PRs the bot had already reviewed (server#3611, #7162, #7201, frontend#2710, #3014, #3049, models#447, #448).

## Matrix

| status \ verdict | ready to merge | almost ready | not ready yet | auto approved |  
|---|---|---|---|---|
| **needs maintainer attention** | [server#7297 Show song details from Italian RadioMediaset radio stations](https://github.com/music-assistant/server/pull/7297) `M` `behind dev` (no findings, CI green; posted a looks-good review)<br>[frontend#3014 Party: show skip vote progress on the guest page and dashboard](https://github.com/music-assistant/frontend/pull/3014) `L` `behind main` (13:38Z: Copilot reviewed head 4a25ff3, approval recommended, no open issues; GPT's schema-version point rejected (additive, ships with server#7081, merge together). Shows skip vote progress (Skip n/m) on the guest page and a vote badge on the dashboard's current track. New head 4a25ff31 (1 commit since 1da4b13b) removes the no_next_track / canRetrySkip retry state and its tests, matching server#7081's current head (e510bea5), which no longer returns no_next_track and drops votes when a skip goes through. The guest flow is simpler now, and…) 🔴 9d<br>[client#331 chore(main): release 1.7.1](https://github.com/music-assistant/client/pull/331) `S` `automated release` (release-please 1.7.1, changelog only, CI green)<br>[server#7288 Fix Bluesound cutting off the end of the last track of an album](https://github.com/music-assistant/server/pull/7288) `draft` `M` `backport` `open point` (Open question for a maintainer: reporter Cyanogenbot says the fix does not work on a Node N130 / Flex 2i (short files cut off early); unclear whether that is the end-of-album cut this PR fixes or the separate mid-track cut-off the author already called out, and the author has not replied. Not auto-approved: it changes the streams controller, not a single provider. Posted "looks good". A maintainer should decide whether hardware testing on a Bluesound is needed first; the hold is capped at 180 s for every forced-content-length player.)<br>[frontend#3073 Replace the Vuetify Container wrapper with plain elements](https://github.com/music-assistant/frontend/pull/3073) `L` `spec 1/1` (new; maintainer-authored, CI green, 1 minor; review posted, no requested changes; needs another maintainer)<br>[frontend#3072 Offer current device when transferring a queue](https://github.com/music-assistant/frontend/pull/3072) `M` `spec 4/4` (new; maintainer-authored, CI green, 3 minor; review posted, no requested changes; needs another maintainer)<br>[models#452 Add the artist to listening time results](https://github.com/music-assistant/models/pull/452) `S` `spec n/a` (new; optional `item` on `ListeningTimeItem`, backwards compatible, tests added, CI green, no findings; looks-good review posted; maintainer-authored, needs another maintainer; goes with server#7283)<br>[frontend#3033 Fix provider icon missing from list rows after a reload](https://github.com/music-assistant/frontend/pull/3033) `S` 🟡 6d (1 minor test nit; author declined screenshots ("Not needed"), maintainer call; needs a non-author approval)<br>[server#7300 Let the critical-review gate act on Bot-MArley's findings](https://github.com/music-assistant/server/pull/7300) `S` (maintainer-authored CI-only change: the gate now also reads Bot-MArley's `[CRITICAL]` threads; no findings; posted a looks-good review; not auto-approvable, outside `providers/`)<br>[frontend#2526 Add statistics and charts to discover page](https://github.com/music-assistant/frontend/pull/2526) `XL` `spec 1/1` (new head eb966e3: the server-side name matching and gap filling now rely on the merged server changes; only minor items left; CI green; earlier requested changes addressed; waits for a maintainer to merge) | [server#7293 Sync YouTube Music podcast progress](https://github.com/music-assistant/server/pull/7293) `L` (new head fa9fdb6 only skips the YouTube report when an episode is merely marked (un)played, which fixes the second requested change; CI green. The author answered the other one: YouTube gives only a whole percentage and no timestamp, so the higher position always wins and mark unplayed does not reset YouTube's progress. A maintainer should decide whether that limit is acceptable; nothing new to post)<br>[server#7250 Fix Snapcast queue not advancing to the next track](https://github.com/music-assistant/server/pull/7250) `S` (new; moves the playback anchor into tracked player state and refreshes players after the snapserver buffer plays out; tests added, CI green, Copilot approval recommended, GPT no findings; review posted, no requested changes; maintainer-authored, needs another maintainer; not auto-approvable: maintainer-authored, so another maintainer needs to approve)<br>[server#7249 Fix disconnected players showing as available and playing](https://github.com/music-assistant/server/pull/7249) `S` (new; two one-line guards plus regression tests; CI green, Copilot approval recommended, GPT no findings; review posted, no requested changes; maintainer-authored, needs another maintainer; core change, not auto-approvable)<br>[frontend#3049 Rework the player options page and list it in the fullscreen settings menu](https://github.com/music-assistant/frontend/pull/3049) `M` `no GPT review` (new; Copilot approval recommended, checks pass, screenshots present, 1 minor; maintainer-authored, needs another maintainer; review posted)<br>[server#7193 Fix podcast episodes failing with 403 on some hosts](https://github.com/music-assistant/server/pull/7193) `M` `backport` `no GPT review` (new; no findings, CI green, Copilot approval recommended; review posted, no requested changes; maintainer-authored, needs another maintainer; not auto-approvable: not a provider change)<br>[server#7191 Run tini as PID 1 so orphaned child processes are reaped](https://github.com/music-assistant/server/pull/7191) `S` `backport` `no GPT review` (new; Dockerfile only, CI green, Copilot approval recommended; review posted, no requested changes; first-time contributor, not auto-approvable)<br>[aioslimproto#580 Fix the Now Playing progress bar and elapsed/remaining time on JiveLite](https://github.com/music-assistant/aioslimproto/pull/580) `M` 🔴 11d (Marvin's earlier ask is done, Copilot approval recommended, GPT and Gemini only minor style nits; 2 minor; `Verify` red, most likely the missing label (`bugfix`); review posted, no requested changes; waiting for a maintainer to merge)<br>[aioslimproto#581 Let an application add its own routes to the CLI web server](https://github.com/music-assistant/aioslimproto/pull/581) `M` 🔴 11d (adds `extra_routes` to the CLI web server for the squeezelite provider; CI green, Copilot approval recommended, 2 minor; review posted, no requested changes; the author is waiting on a maintainer decision on the approach (asked again 2026-10-27); no label, should be `new-feature`)<br>[frontend#2539 Add custom genre image upload and rendering](https://github.com/music-assistant/frontend/pull/2539) `L` 🔴 19d<br>[frontend#2943 Add a volume control for Music Quiz players in Remote mode](https://github.com/music-assistant/frontend/pull/2943) `M` 🔴 17d<br>[frontend#3015 Add listing counts and seeded random sorting](https://github.com/music-assistant/frontend/pull/3015) `XL` 🔴 8d<br>[server#7162 Add playlist reorder to the Tidal provider](https://github.com/music-assistant/server/pull/7162) `L` `no GPT review` `behind dev` `spec 3/3` (head a906fb6: no problems from me; Copilot approved it, no open issues; review posted, no requested changes; stacked on server#7163, still open; CI green apart from one "Verify" run; not auto-approved: GPT review failed; maintainer-authored, needs another maintainer; repo PR check wants two template checkboxes ticked)<br>[frontend#2710 Add optional copy text button in setup dialog](https://github.com/music-assistant/frontend/pull/2710) `M` `no GPT review` (rebased, not behind, CI green, earlier points fixed; review posted, no requested changes; server#6268 still open)<br>[frontend#3038 Playlist track reordering: drag, multi-track moves, move to top/bottom](https://github.com/music-assistant/frontend/pull/3038) `XL` `no GPT review` `spec 4/4` (head 071524a: holds playlist edits across a lost removal reply and a reconnect; CI green, type check, lint and tests pass locally; no problems, 6 minor; needs #3039 and server#7163 first; maintainer-authored; review posted, no requested changes)<br>[server#7201 Stop album and track refreshes from renaming shared artists](https://github.com/music-assistant/server/pull/7201) `M` `no GPT review` `behind dev` (new; Copilot approval recommended, CI green, 0 problems, 4 minor; review posted, no requested changes; maintainer-authored, needs another maintainer)<br>[frontend#3050 Offer sleep timers that stop at the end of the current item or chapter](https://github.com/music-assistant/frontend/pull/3050) `M` `no GPT review` (new; no problems, 2 minor; Copilot: needs a closer look only because server#7209 is still draft, no open issues; CI green, screenshots present; review posted, no requested changes; maintainer-authored, needs another maintainer; merge after server#7209 and models#448)<br>[models#448 Add sleep timer modes for the end of the current item or chapter](https://github.com/music-assistant/models/pull/448) `S` `no GPT review` (new; no findings, Copilot approval recommended, CI green; review posted, no requested changes; maintainer-authored, needs another maintainer; goes with server#7209)<br>[frontend#3066 Expose selected-player volume commands to the companion app](https://github.com/music-assistant/frontend/pull/3066) `M` `behind` (new head 6087e39 fixed both Copilot points; CI green)<br>[server#6940 Add a similar artists Autoplay mode](https://github.com/music-assistant/server/pull/6940) `L` (shuffle point settled: author reverted the shuffle docs, docs and code now agree; CI green, GPT and Gemini no findings, 2 minor already raised by Copilot; review posted, no requested changes; waiting for Marvin's re-review)<br>[server#7235 Hold both queues' playback locks while a queue is transferred](https://github.com/music-assistant/server/pull/7235) `XL` `open maintainer point` (out of draft again (author replied to Copilot 13:09Z); was back in draft 23:45Z after Copilot's critical nested-lock deadlock finding; earlier: out of draft; all earlier points fixed, no problems, 5 minor; CI green; review posted, no requested changes; the author asks Marvin to decide whether serialising all queue transfers behind one turn lock is acceptable; not auto-approvable)<br>[server#7228 fix(music): honor providers and media_types filters in URL-search interception](https://github.com/music-assistant/server/pull/7228) `S` `no GPT review` (back in draft at 21:46Z, review of head 73ed9bc stands; head 73ed9bc: lint fails on one mypy error in the new test, review posted with that one requested change; first-time contributor, not eligible for auto-approval)<br>[frontend#2146 Improve waveform seek preview with 3-level brightness](https://github.com/music-assistant/frontend/pull/2146) `S` `no GPT review` 🔴 92d (new head is a merge of main; template fixed; open product question from Marvin)<br>[aioslimproto#558 Add LMS logic for player synchronisation](https://github.com/music-assistant/aioslimproto/pull/558) `L` `merge conflict` `open maintainer point` 🔴 26d **Update 10:45Z:** Responder review on request.<br>[frontend#2942 Always show the banner for start to listen also in game](https://github.com/music-assistant/frontend/pull/2942) `M` 🔴 17d<br>[server#7143 Correct the Alexa player's position from the Echo's own reports](https://github.com/music-assistant/server/pull/7143) `L` `no GPT review` 🟡 5d (head 45c6ed1: Copilot reviewed, needs a closer look; one unconfirmed point on non-flow track changes; my problem left: PLAYING to PAUSED flicker)<br>[frontend#3034 Show the played state of audiobook collections and keep their covers when filtered](https://github.com/music-assistant/frontend/pull/3034) `M` `behind main` `no GPT review` (out of draft; Copilot: no open issues; CI green; merge only after server#7170 and models#444; maintainer question: raise MIN_SERVER_SCHEMA_VERSION to 100?; 6 minor)<br>[server#7163 Add a command to move several playlist tracks as one block](https://github.com/music-assistant/server/pull/7163) `L` `no GPT review` `spec 8/9` (out of draft, head 81bc061; CI green, Copilot approval recommended; one requested change: remove/move now refuse with ResourceBusyError while busy, the spec says add and remove work as now; review posted; goes with server#7162 and frontend#3038)<br>[server#6901 Add AI generated covers and descriptions to the Playlist Metadata provider](https://github.com/music-assistant/server/pull/6901) `XL` `behind dev` `no GPT review` `open maintainer point` 🟡 6d (out of draft, head 62bc569: new commit makes a new cover wait for a running refresh and pauses previews on an unreachable image engine; no new findings, Copilot no open issues; chrisuthe's HA scope question and whether to split the XL PR still need a maintainer; review posted, no requested changes)<br>[frontend#2809 Play all of an artist's albums in the order shown](https://github.com/music-assistant/frontend/pull/2809) `M` `behind main` `open maintainer point` `open point` (Adds a 'Play all' entry to the dropdown of an artist's album listing: loads all pages, then plays every playable album in shown order with REPLACE and shuffle:false. Code is small, well-guarded (failed/disposed paging, player switch, failure toast) and well-tested; CI green; merges cleanly (12 commits behind main). Copilot on head recommends approval with no open issues. Only blocker: marcelveldt's 2026-09-28 objection (server already handles it / extra playback entry in listing menu is confusing) is unanswered after the author's reply - maintainer must decide if the feature is wanted. Bot-MArley already posted a review on this exact head (2026-10-27T05:37) saying the same; nothing new to post.)<br>[frontend#3035 Share provider links and metadata from item menus](https://github.com/music-assistant/frontend/pull/3035) `XL` `no GPT review` `behind main` `draft` `no Gemini review` `open maintainer point` `open point` (Adds a Share entry (copy link/text on desktop, native share sheet on mobile) to item, queue-item and fullscreen-player menus via a new server command music/share_item; raises MIN_SERVER_SCHEMA_VERSION to 100. Code is clean, tests are thorough, CI green, merges cleanly (21 commits behind main). Blocked on dependencies: server#7173 is still a draft (server dev is at schema 99) and models#447 is open, so merging now would lock out every current server. @OzGav asked about overlap with the competing frontend#3040 (dmoo500, + server#7172); the author left the choice to the team. Next move: maintainers pick an implementation. Only minor items (orphaned translation keys, small unrelated churn, magic strings, heavy race-guard logic).)<br>[server#7124 Keep same-name artists on one streaming provider apart via MusicBrainz](https://github.com/music-assistant/server/pull/7124) `L` `behind` `open maintainer point` (open maintainer point: MarvinSchenkel on provider-specific code in the artists controller, OzGav proposed a helper and waits for Marvin) 🟡 5d<br>[frontend#3040 Add share link previews and shared playlist import](https://github.com/music-assistant/frontend/pull/3040) `XL` `behind` `open maintainer point` (0 problems, 6 minor; depends on server#7172 (draft); OzGav's overlap question with #3035 still open)<br>[frontend#3004 Keep the scroll position when going back to an artist page](https://github.com/music-assistant/frontend/pull/3004) `M` `behind` `open maintainer point` (open point from stvncode (restore timeout jumps to the bottom); before/after screenshots still missing) `open reporter question` (dentedbread asked on support#6739 whether the fix covers other views too; no reply from the author) 🔴 12d<br>[server#7263 Fix NetEase Cloud Music bitrate unit (bps to kbps)](https://github.com/music-assistant/server/pull/7263) `S` `open maintainer point` `backport` `behind dev` (One-line fix: NetEase provider overwrote audio_format.bit_rate with the raw bps `br` after AudioFormat's own bps->kbps conversion; it now applies the same >10000 rule. Provider-only, merges cleanly (7 commits behind dev), lint/test green. Only gap: no provider-level test (Copilot, confirmed). New since last run: @OzGav pinged codeowner @xiasi0 at 12:12Z; next move is the…) **Update 10:45Z:** codeowner @xiasi0 replied.<br>[server#7220 Update Yandex Music Connect (Ynison) provider to v4.4.10: go-away handling and official-client alignment](https://github.com/music-assistant/server/pull/7220) `XL` (head 17f7a47, out of draft; delta since the last review and all tests read, clean merge, CI green, no problems. Every Copilot thread has a fix and a named test, but Copilot has not reviewed this head. GPT's shuffled-RADIO point confirmed as minor. Review posted; provider-only but XL, so not auto-approvable. Maintainers should judge the growing navigation-state complexity)<br>[server#7242 Update Yandex Station provider to v1.7.9: Alice speech API commands and report-driven playback state](https://github.com/music-assistant/server/pull/7242) `XL` `behind dev` (no change; maintainer decisions open: complexity/scope, API_SCHEMA_VERSION, `yandex_station/command` API)<br>[server#7200 [Backport to stable] 2.10.9](https://github.com/music-assistant/server/pull/7200) `XL` `automated backport` (all 11 cherry-picks faithful; Test workflow awaiting approval; #7181 is a feature in a stable backport) **Update 10:45Z:** New head 0c41c49 adds 7 more cherry-picks.<br>[server#7220 Update Yandex Music Connect (Ynison) provider to v4.4.7: Ynison go-away handling and official-client alignment](https://github.com/music-assistant/server/pull/7220) `XL` `no GPT review` `draft` `no Gemini review` (13:38Z: still draft on head 984e515, Copilot reviewed it with 3 open critical timing-race threads the author has not answered; I rate them minor. GPT problem (shuffled RADIO queues bypass the 200-item window) confirmed as minor; Gemini not delivered. Earlier summary: Syncs the Ynison plugin from v4.3.13 to v4.4.7. It honours Yandex's go-away wait instead of redialling every few seconds, uses a 1/5/30 s ladder and then retries every 300 s, dedupes status heartbeats, confirms navigation by its own echo, caps RADIO queues at 200 and cleans up tasks on unload. The whole diff is read, it merges cleanly, CI is green and there are no problems, only minor findings. No migration and no usage-policy concern. Every Copilot thread (6 passes, mostly CRITICAL races) has a fix and a test, but Copilot has not reviewed head 2c0b9b8. The sync state grew with each round, so maintainers should judge the complexity. Provider-only, but XL.)<br>[server#7256 Clear a provider's cache after it is reconfigured](https://github.com/music-assistant/server/pull/7256) `draft` `L` `open maintainer point` (Feedback posted: trim the race guards and move the provider-cache handling out of the config controller. OzGav's wording point was adopted by the author but he has not come back, so it is formally open. Out of draft.)<br>[server#7279 Improve Listenbrainz_scrobble setup failure handling](https://github.com/music-assistant/server/pull/7279) `M` (New head implements OzGav's proposal: 401/403 now raise a retryable `SetupFailedError`. No findings, CI green; waits for OzGav to confirm and approve. Review posted.)<br>[server#7256 Clear a provider's cache after it is reconfigured](https://github.com/music-assistant/server/pull/7256) `draft` `L` `behind dev` `open maintainer point` (new head d3fd200: trimmed to about 30 production lines; the earlier requests are done; OzGav's wording point was adopted but he has not accepted it yet, so it stays open and waits on him; CI green; 2 minor; review posted, no requested changes; verdict drops to almost ready until OzGav answers; not auto-approvable, outside `providers/`)<br>[server#7209 Let the sleep timer stop at the end of the current item or chapter](https://github.com/music-assistant/server/pull/7209) `L` `open maintainer point` (head bf13a9c, rebuilt as a position-based stop as Marvin asked; no critical or problem findings; CI red until models#448 is released and pinned; review posted, no requested changes; waits for Marvin to confirm the rework; schema 100 clash with #7170) **Update 10:45Z:** New head f5cc5b3 fixes Copilot's two criticals.<br>[server#6948 Add Web Kiosk browser player provider](https://github.com/music-assistant/server/pull/6948) `XL` `open maintainer point` (earlier three requests fixed, hardware tested on a Lenovo tablet; 3 new problems posted: test-double branches in production, Node tests/build docs broken, `sendspinStreaming` lost after seek; Marvin's question whether the provider is needed is still waiting for a maintainer) | [frontend#3047 Show the artwork alone, full screen, from the fullscreen player](https://github.com/music-assistant/frontend/pull/3047) `L` `open maintainer point` `behind main` (Same head, clean code and screenshots. stvncode questions the feature (overlaps the dashboard /now-playing view). culmat proposes closing this PR and adding a menu entry that opens /now-playing instead; he waits for a maintainer decision (MarvinSchenkel or stvncode).)  **Update 10:45Z:** New comment by seadowg. | [server#6882 Let synced lyrics lead the AI Radio post onset](https://github.com/music-assistant/server/pull/6882) `M` `needs a maintainer to queue` `unresolved conversations` 🔴 14d |
| **waiting for author** | - | [server#7224 Raumfeld: start a flow at least 8 s before the end of its first track](https://github.com/music-assistant/server/pull/7224) `M` `open maintainer point` `behind dev` (head 5d4668d unchanged, review already posted. Copilot now reviewed the head: approval recommended, no open issues; GPT and Gemini only minor docstring nits. OzGav's point that the fix belongs in core (clamp the start position where flow vs single is decided) is open and the author has not answered; waits for the author, then a maintainer decision)<br>[server#6368 Add support for Jellyfin Quick Connect](https://github.com/music-assistant/server/pull/6368) `L` `draft` `behind dev` (back in draft 00:11Z; earlier: out of draft; 3 requested changes: validate a saved token at startup, drop/split the `ApiKey` URL override, pass the `SetupFlowError` through; CI green; review posted)<br>[server#7172 Add provider-independent share links and playlist previews](https://github.com/music-assistant/server/pull/7172) `XL` `behind dev` `open maintainer point` (head 8bada73 only adds the requested tests for share link generation and URL validation; Copilot reviewed the head, no open issues, and asks maintainers to confirm the default share URL landing page; CI green; still open: OzGav's point to drop the per-service lookups and host tables (`links.py`); no new review posted, the earlier one stands) **Update 10:45Z:** New head 4b02b34 removes the share-side ISRC corroboration as requested.<br>[server#7204 Report Plex playback in Plex for players without Plex Connect](https://github.com/music-assistant/server/pull/7204) `L` `draft` `no GPT review` (new; 4 minor, Copilot points checked: 1 minor confirmed, 1 rejected, tests pass; review posted, no requested changes; maintainer question: reporting always on; touches two providers so not auto-approvable) (converted to draft by the critical gate at 17:49Z, unresolved Copilot CRITICAL; the review of head 3304df4 stands: 4 minor, no requested changes)<br>[frontend#2859 AI Radio: Add RSS feed support for sections (#6565)](https://github.com/music-assistant/frontend/pull/2859) `M`<br>[server#6802 Allow impersonation on item reads and recommendations](https://github.com/music-assistant/server/pull/6802) `XL` `merge conflict` **Update 10:45Z:** Responder review on request.<br>[server#6809 Allow impersonation on playlist edits, queue commands and lyrics](https://github.com/music-assistant/server/pull/6809) `L` (stacked on #6802) **Update 10:45Z:** Responder review on request.<br>[server#3611 Add DLNA Receiver plugin provider](https://github.com/music-assistant/server/pull/3611) `XL` `no GPT review` `behind dev` `open point` (New DLNA Receiver plugin (XL, +6.6k): one virtual UPnP MediaRenderer per MA player, routed through the AudioSource pipeline. CI green; merges cleanly on dev (253 behind). Head is unchanged since the 10-22 Bot-MArley review, so the volume-50 point is still open. Two new problems: non-playback players (display/light/source) get renderers by default (no PLAYBACK_TARGET_TYPES filter, and the shared connected-players helpers from #6026 aren't used), and MA's own dlna player provider will add every virtual renderer as a twin player. OzGav's 08-02 CHANGES_REQUESTED still stands formally, though all his points are fixed.)<br>[server#7076 Add optional OpenID Connect authentication](https://github.com/music-assistant/server/pull/7076) `XL` `merge conflict`<br>[server#7142 Auracast Provider](https://github.com/music-assistant/server/pull/7142) `XL` `draft` (new provider, first-time contributor; critical gate made it a draft; Copilot: 8 CRITICAL, 3 PROBLEM; 8 problems of mine; lc3py git requirement needs a maintainer decision)<br>[server#7202 Play Apple Music purchases that Apple still sells](https://github.com/music-assistant/server/pull/7202) `M` `draft` `no GPT review` `open maintainer point` (converted to draft by the critical gate 16:46Z after Copilot's 2 CRITICAL;  2 problems posted: narrow exception handling in `_resolve_purchased_ids`, and #7203 interaction with `refresh_item`; OzGav's AI-policy comment open)<br>[frontend#3010 Automate frontend backports for the stable server release](https://github.com/music-assistant/frontend/pull/3010) `L` `behind` `open maintainer point` (1 problem posted (backport PR lookup can lag the push); open point from stvncode on stable pins)<br>[frontend#2926 Merge thumbs view compact into thumbs view](https://github.com/music-assistant/frontend/pull/2926) `L` `open maintainer point` (new head 2a547d5 merges main for the new library header; clean merge, CI green, 0 problems, 2 minor; before screenshot now in the description; review posted, nothing requested. Waits for stvncode (2 threads) and marcelveldt (compact mode question))<br>[server#6268 Easier setup code copy option in setup flow for Tidal/Spotify/Audible music provider](https://github.com/music-assistant/server/pull/6268) `S` `behind dev` `no GPT review` (out of draft; no problems; Copilot's 3 open points are a stale pin, frontend#2710 sequencing and an `API_SCHEMA_VERSION` question; review posted, no requested changes; merge with frontend#2710)<br>↳ now a draft: converted by OzGav at 00:59Z (the author must mark it ready again)<br>[server#7291 Formalize LocalMusic playerstatus in const](https://github.com/music-assistant/server/pull/7291) `S` (new; review posted: the new LocalMusic entry drops next/previous, and an unexplained Radio Paradise key rename; pytest red)<br>[frontend#3076 Move genre details to shared hero](https://github.com/music-assistant/frontend/pull/3076) `L` `spec 3/3` (new; genre page moved to `DetailHero` with a rows registry for the six traditional sections; CI green; only the "After" screenshot looks like a track page; review posted; waits for the author)<br>[server#7290 Stop DLNA renderers that refuse to pause instead of leaving them playing](https://github.com/music-assistant/server/pull/7290) `M` `backport` `unresolved conversations` (code fine, 2 optional minors; chrisuthe dismissed the approval for missing real-hardware test; asked the author to test on a real renderer (draft conversion failed, see run summary))<br>[server#7289 Fix play doing nothing on a paused LinkPlay, AirPlay or other output-protocol player](https://github.com/music-assistant/server/pull/7289) `M` `backport` (code correct, minors only; needs a real-device test; hardware question posted (draft conversion failed, see run summary))<br>[server#7257 Show each item once in recently played](https://github.com/music-assistant/server/pull/7257) `L` `behind dev` (Marvin asked (Oct 29) to shrink the PR: dedupe on the resolved key but return the newest row's own id, revert `mark_item_unplayed` and `_get_playlog_aliases`, drop the four `mark_unplayed` tests; waits for the author)<br>[models#451 Add bookmarks for audiobooks and podcast episodes](https://github.com/music-assistant/models/pull/451) `S` (CI green; Marvin's inline point (use the `data` property of `MassEvent` instead of a new event payload) is open; waits for the author)<br>[frontend#2999 Show same-named artists in search results](https://github.com/music-assistant/frontend/pull/2999) `M` (pierosavi's guest-session point is open: provider icons are empty for a real guest because the manifests are never loaded; also asks for a `<span>` instead of the `<div>` inside the button; waits for the author)<br>[server#7299 test: cover Sonos reconnect delay cap, cancellation and shutdown](https://github.com/music-assistant/server/pull/7299) `S` (tests only, correct; one problem posted: PR title carries a `test:` prefix; not auto-approvable, `sonos` provider) | [server#7234 Fix AI Radio opening intro and first transition scheduling](https://github.com/music-assistant/server/pull/7234) `L` `draft` `no GPT review` `behind` (OzGav (maintainer) requested changes on the head; author agreed to narrow the PR; pytest (2/3) red only from a PyTorch index 503, needs a re-run)<br>[server#7081 Party: add configurable number of votes required to skip a song](https://github.com/music-assistant/server/pull/7081) `L` `draft` `behind dev` `open maintainer point` (MarvinSchenkel asked for a simplification at 10:41Z: keep the voter ledger on the queue item in `extra_attributes` and drop the plugin-side state and locks, which also changes frontend#3014; waits for the author; head 27d3a9b unchanged, review already posted)<br>[frontend#2617 MilkDrop visualizer on cast dashboards](https://github.com/music-assistant/frontend/pull/2617) `XL` `merge conflict` `behind main` (MilkDrop on cast dashboards (adaptive quality ladder, vsync pacing, engine-side artwork recolor, butterchurn v3). Head unchanged since last review; author says he has no time and may draft both PRs. Now conflicts with main in VisualizerCanvas.vue (#3067 isDark) and depends on draft server#5928. One confirmed problem (relay reconnects while covered), screenshots still missing,…)<br>[server#7292 Add bookmarks for audiobooks and podcast episodes](https://github.com/music-assistant/server/pull/7292) `L` (out of draft; no code problems; CI red only until the models release with the bookmark types (models#451, still open) and the pin is bumped; review posted; waits for the author)<br>[server#6944 Add optional native volume pin when UI volume is external](https://github.com/music-assistant/server/pull/6944) `L` (Marvin requested changes (Oct 29): the 20% volume reset comes from the squeezelite provider's expiring volume cache, so fix it there (persistent store) instead of a new setting and core hooks; waits for the author) | - |

### Drafts with reporter activity (not reviewed)

- New draft by fmunkes (not reviewed): [frontend#3074](https://github.com/music-assistant/frontend/pull/3074), "Add bookmarks for audiobooks and podcast episodes" (its server counterpart server#7292 is out of draft, see the matrix).

- [server#7280 Fix squeezelite position jumping ahead after resume or seek](https://github.com/music-assistant/server/pull/7280) `draft`: new draft by MarvinSchenkel (not reviewed).
- [server#7152](https://github.com/music-assistant/server/pull/7152) `draft`: reporter cooljimy84 replied on support#6845 (2026-10-28T13:01Z): can't test it right now (half-term, the server is in constant use). Needs maintainer attention only once they can test.
- New heads on drafts (not reviewed): server#7247, #7234, #7220, #7195, #7142, #7081, #6949, #6805, #6762, #6368 and frontend#2146.

- [server#7081](https://github.com/music-assistant/server/pull/7081) is back in draft (its earlier review stands). server#7273 and #7256 are out of draft (see the matrix).

[server#7172](https://github.com/music-assistant/server/pull/7172) is out of draft (see the matrix).

- [server#7195 Raumfeld: show an app cast to a room's speaker as an external source](https://github.com/music-assistant/server/pull/7195) `draft`: back in draft at 13:41Z; the author wants to move the logic into the core players controller and asked Marcel and Marvin for an OK first. The review of head 592dd59 stands, see its entry.
- [server#7115 Fix Alexa failing the first play after an idle gap](https://github.com/music-assistant/server/pull/7115) `draft`: reporter profLewis answered the form and, after testing, posted logs showing the problem still happens on the skill-service add-on 1.3.7-beta.2 (support#6828, 2026-10-21T00:18Z).
- [server#6912 Keep album artwork on AirPlay when the next track shares the cover](https://github.com/music-assistant/server/pull/6912) `draft`: reporter bdeprez tested the PR build on support#6709 and reports it only half works, attached AirPlay verbose logs
- server#7268 and #7269 (new drafts by MarvinSchenkel) are no longer open, as are server#7264, #7266 and #7267 are merged or closed.
- [server#7159 Fix Bluesound multi-zone players missing on routed networks](https://github.com/music-assistant/server/pull/7159) `draft`: new draft by MarvinSchenkel (not reviewed).
- [server#7152 Fix Home Assistant player updates failing on non-text media_content_id](https://github.com/music-assistant/server/pull/7152) `draft`: new draft by MarvinSchenkel (not reviewed).
- [server#7166 Keep ICY flow streams flowing in small writes instead of one write per metadata interval](https://github.com/music-assistant/server/pull/7166) `draft`: new draft by MarvinSchenkel (not reviewed).
- [server#7174 AirPlay: follow Apple Home groupings](https://github.com/music-assistant/server/pull/7174), [frontend#3041 Leave players managed outside of Music Assistant read-only](https://github.com/music-assistant/frontend/pull/3041), [models#445 Add a managed_externally flag to the player model](https://github.com/music-assistant/models/pull/445) `draft`: new drafts by kalebakeits (not reviewed).
- [server#7185 Add Calm music provider](https://github.com/music-assistant/server/pull/7185) `draft`: new draft by first-time contributor dcode (not reviewed).
- [server#7240 Add sendspin/pair_with_token API command](https://github.com/music-assistant/server/pull/7240) `draft`: new draft by chrisuthe (not reviewed), new head 208a2e4.
- [server#7251 Sonos: move a queue the speakers moved under both locks](https://github.com/music-assistant/server/pull/7251) `draft`: new drafts (by MarvinSchenkel and mnestrud, not reviewed).
- New heads on drafts server#7247 and server#6368 (not reviewed while in draft); server#7200 (automated backport) has a new head.
- Still in draft (not reviewed): server#6918, new head on server#6762.

## Reviewed this run (17:45 UTC)

<details><summary>[server#3611](https://github.com/music-assistant/server/pull/3611) `XL` · not ready yet · waiting for author</summary>

**Head:** `0d64308`

**Summary**
New dlna_receiver plugin: exposes each MA player as a UPnP/DLNA MediaRenderer (SSDP, SOAP, GENA) and plays the pushed URL through an AudioSource. Every earlier maintainer point (Marvin, OzGav) is fixed in code, but none were formally accepted, and OzGav's Aug 2 changes-requested review is still outstanding. Bot-MArley already posted on this head (Oct 22 + follow-up Oct 29) with 7 open problems: player-bound model, dlna provider loop-back, Stop ownership, L16, LastChange namespace, sync SCPD IO, volume. No author response yet. One new confirmed problem not posted yet: pause/resume calls the Player object directly instead of mass.players.cmd_pause/cmd_play. CI green; XL; behind dev by 304; mergeable_state blocked.

**Findings (team only)**
- `problem` music_assistant/providers/dlna_receiver/renderer.py:92 (claude, confirmed: mine) Volume/mute are hardcoded to 50/unmuted and never read from the bound player; GetVolume/GetMute/initial RenderingControl event report a wrong value, so the first sender volume step jumps a quiet player to ~51%.
- `problem` music_assistant/providers/dlna_receiver/provider.py:146 (claude, confirmed: mine) Not using the player-bound plugin model (CONF_CONNECTED_PLAYERS + get_player_audio_sources): every player lists every renderer's source, restricted users see hidden players' sources, non-playback player types get renderers by default.
- `problem` music_assistant/providers/dlna_receiver/renderer.py:251 (claude, confirmed: mine) With the dlna player provider enabled, each virtual renderer is discovered as an extra MA player that loops back into MA; the UUID filter only hides it from this plugin's own target list.
- `problem` music_assistant/providers/dlna_receiver/provider.py:638 (claude, confirmed: mine) Stop (and Pause/resume) act on the player even after this renderer lost ownership; a late SOAP Stop kills unrelated playback, and MusicAssistantError from cmd_stop surfaces as a bare 500.
- `problem` music_assistant/providers/dlna_receiver/constants.py:37 (claude, confirmed: mine) audio/L16 is advertised as a sink format but the stream is declared ContentType.UNKNOWN; headerless PCM can't be probed by ffmpeg.
- `problem` music_assistant/providers/dlna_receiver/renderer.py:729 (claude, confirmed: mine) LastChange Event namespace uses the service URN instead of urn:schemas-upnp-org:metadata-1-0/AVT/ (and /RCS/ at line 745); namespace-aware control points ignore the events.
- `problem` music_assistant/providers/dlna_receiver/renderer.py:100 (claude, confirmed: mine) SCPD files are read synchronously on the event loop in UPnPRenderer.__init__ for every renderer created (also on PLAYER_ADDED).
- `minor` music_assistant/providers/dlna_receiver/provider.py:589 (claude, confirmed: mine) StreamMetadata.uri is set to the sender's raw stream URL, which travels with StreamDetails to API clients, while the code goes out of its way to redact the same URL (tokens/signatures) in logs. Drop uri= (it isn't used for anything here).
- `minor` music_assistant/providers/dlna_receiver/provider.py:644 (claude, confirmed: mine) _on_set_volume/_on_set_mute don't catch MusicAssistantError (e.g. player unavailable), so SetVolume/SetMute return a bare 500 instead of a SOAP fault, and renderer.volume/mute are already updated before the call (renderer.py:443-447).
- `minor` tests/providers/dlna_receiver/test_provider.py:127 (claude, confirmed: mine) _make_provider helper is unused (dead test code).
- `minor` tests/providers/dlna_receiver/test_renderer.py:423 (claude, confirmed: mine) Test docstring describes history ('Previously the renderer eagerly wrote...') instead of current behaviour.
- `problem` music_assistant/providers/dlna_receiver/renderer.py:729 (gpt, confirmed: True) [GPT, critical->problem] LastChange namespace wrong. Duplicate of the already-posted point; counted once.
- `minor` music_assistant/providers/dlna_receiver/ssdp.py:172 (gpt, confirmed: True) [GPT, critical->minor] ssdp:all M-SEARCH gets one response with ST: ssdp:all / USN udn::ssdp:all instead of one response per advertised target (UDA 1.1). Real but low impact: control points normally search for MediaRenderer:1/rootdevice (answered correctly) and alive NOTIFYs are well-formed.
- `problem` music_assistant/providers/dlna_receiver/provider.py:475 (gpt, confirmed: True) [GPT, critical->problem] audio/L16 advertised but format UNKNOWN. Duplicate of posted point.
- `critical` music_assistant/providers/dlna_receiver/provider.py:395 (gpt, confirmed: False) [GPT] Stopping the previous consumer before replacing the claim lets its on_source_unselected clear the new playback state. REJECTED: same order as airplay_receiver (documented pattern), and cross-owner takeover is not a realistic flow here since each renderer always plays to its own bound player.
- `problem` music_assistant/providers/dlna_receiver/renderer.py:428 (gpt, confirmed: True) [GPT, critical->problem] GetVolume/GetMute use cached defaults. Duplicate of posted volume point.
- `problem` music_assistant/providers/dlna_receiver/renderer.py:100 (gpt, confirmed: True) [GPT] Sync SCPD reads on event loop. Duplicate of posted point.
- `minor` music_assistant/providers/dlna_receiver/renderer.py:520 (gpt, confirmed: True) [GPT] _extract_xml_value (private) has a long docstring describing parsing internals; should be one line (CLAUDE.md/AGENTS.md docstring rule).
- `problem` music_assistant/providers/dlna_receiver/provider.py:627 (sage, confirmed: True) [Sage] _on_pause and the resume path (line 567) call output.pause()/output.play() directly on the resolved Player object, bypassing the players controller (player lock, sync-group redirect, queue state). Use mass.players.cmd_pause/cmd_play like plex_connect does. Standard: https://github.com/music-assistant/server/pull/2502#discussion_r2428668195. CONFIRMED: also sidesteps the source's own can_play_pause=False; not in any posted review yet.
- `problem` music_assistant/providers/dlna_receiver/provider.py:638 (sage, confirmed: True) [Sage] Stop/Pause without ownership check. Duplicate of posted point.
- `problem` music_assistant/providers/dlna_receiver/renderer.py:92 (sage, confirmed: True) [Sage] Volume hardcoded to 50. Duplicate of posted point.
- `minor` music_assistant/providers/dlna_receiver/eventing.py:75 (sage, confirmed: True) [Sage, problem->minor] EventingManager can create its own ClientSession when none is injected. Production always injects mass.http_session, so this is a test-only fallback: dead code, not a per-provider session.
- `problem` music_assistant/providers/dlna_receiver/renderer.py:101 (sage, confirmed: True) [Sage] Sync SCPD reads. Duplicate of posted point.
- `minor` music_assistant/providers/dlna_receiver/eventing.py:283 (sage, confirmed: True) [Sage] Bare asyncio.create_task in eventing.py (80, 284) and ssdp.py (181, 261). They are tracked and cancelled on stop, so minor only.
- `minor` music_assistant/providers/dlna_receiver/provider.py:84 (sage, confirmed: True) [Sage] Module-level logging.getLogger(__name__) everywhere instead of self.logger, so the provider's log-level setting doesn't apply (the module loggers aren't children of the provider logger).
- `minor` music_assistant/providers/dlna_receiver/provider.py:683 (sage, confirmed: False) [Sage] Metadata loop wakes every 2 s. REJECTED: cheap, exits when idle, pushes are change-gated; not worth churn.
- `minor` music_assistant/providers/dlna_receiver/VERSION:1 (sage, confirmed: True) [Sage] Downstream scaffolding. VERSION part REJECTED (same author's other merged providers ship VERSION files: yandex_*, kion_music, zvuk_music, msx_bridge, fastmcp_server). Leftover downstream wording in urls.py module docstring and test_provider.py docstring ('standalone test bootstrap') is CONFIRMED as minor.
- `minor` music_assistant/providers/dlna_receiver/provider.py:155 (sage, confirmed: True) [Sage] Bind IP and HTTP base port should be advanced=True (vban_receiver does this for its network settings).
- `minor` music_assistant/providers/dlna_receiver/ssdp.py:282 (sage, confirmed: True) [Sage] Several docstrings explain internals/justify choices (_parse_mx_delay, EventingManager.__init__, redact_url, UPnPRenderer.__init__, _is_concrete_ipv4).
- `minor` music_assistant/providers/dlna_receiver/renderer.py:None (sage, confirmed: False) [Sage] Hand-written SSDP/GENA/SOAP (~1.5k lines) instead of async_upnp_client server building blocks. REJECTED as a requested change: a full rewrite isn't proportionate after months of review on this design, and marcelveldt accepted it on the condition the author maintains it. Left as a question for maintainers.
- `minor` PR description:None (sage, confirmed: True) [Sage, problem->minor] PR body is out of date: says progress goes via update_stream_metadata (code uses update_source_metadata), lists config entries in __init__.py (they're in provider.py), cites v1.2.1 while VERSION is 1.2.8.

**Ready-to-post minor comments**
```
[
 {
  "path": "music_assistant/providers/dlna_receiver/provider.py",
  "line": 589,
  "body": "`uri=inst.current_stream_url` puts the sender's raw stream URL (often signed/tokenised) into StreamMetadata, which reaches API clients, while the logs carefully redact it. It isn't used for anything here, so it can be dropped."
 },
 {
  "path": "music_assistant/providers/dlna_receiver/provider.py",
  "line": 644,
  "body": "`cmd_volume_set` / `cmd_volume_mute` can raise `MusicAssistantError` (e.g. player unavailable); the sender then gets a bare 500 and `renderer.volume`/`mute` are already changed. Catch it and return a SOAP fault (501), and only update the cached value on success."
 },
 {
  "path": "music_assistant/providers/dlna_receiver/ssdp.py",
  "line": 172,
  "body": "For `ST: ssdp:all`, UDA expects one response per advertised target (rootdevice, UDN, device type, each service) rather than echoing `ST: ssdp:all`. Low impact since specific searches are answered correctly, but cheap to fix."
 },
 {
  "path": "music_assistant/providers/dlna_receiver/provider.py",
  "line": 84,
  "body": "These module-level loggers aren't children of the provider's `self.logger`, so the provider's log-level setting doesn't apply to them. Please log through `self.logger` (pass it down to the renderer/registry/eventing helpers)."
 },
 {
  "path": "music_assistant/providers/dlna_receiver/provider.py",
  "line": 155,
  "body": "Bind IP and HTTP base port are low-level networking options; consider `advanced=True` like vban_receiver does."
 },
 {
  "path": "music_assistant/providers/dlna_receiver/eventing.py",
  "line": 75,
  "body": "The provider always injects `mass.http_session`, so the private-session fallback here is only used by tests. Make `session` required and drop the owned-session path."
 },
 {
  "path": "music_assistant/providers/dlna_receiver/renderer.py",
  "line": 520,
  "body": "Private helper docstring: keep it to one line about what it returns; the parsing details can go in an inline comment if needed."
 },
 {
  "path": "tests/providers/dlna_receiver/test_provider.py",
  "line": 127,
  "body": "`_make_provider` is unused, and the module docstring still refers to the standalone test bootstrap; both can go."
 },
 {
  "path": "tests/providers/dlna_receiver/test_renderer.py",
  "line": 423,
  "body": "Docstring describes the old behaviour ('Previously ...'); describe what the test checks now."
 },
 {
  "path": "music_assistant/providers/dlna_receiver/urls.py",
  "line": 1,
  "body": "The module docstring explains this lives in its own module for the standalone repo's tests; that doesn't apply here, please shorten it."
 }
]
```

</details>

<details><summary>[frontend#2146](https://github.com/music-assistant/frontend/pull/2146) `S` · almost ready · needs maintainer attention</summary>

**Head:** `97a909a`

**Summary**
Adds a third, mid-brightness SVG layer to WaveformTrack so the hover seek preview differs from played (1.0) and unplayed (0.3) regions; forward seek highlights progress→hover, backward seek hover→progress. Single file, 37+/5-, CI green, before/after screenshots and template now present.
Code is correct: HOVER_OVERLAY_ALPHA composites to exactly 0.5 over the dim layer, clip ranges match the description and tbrasser's requested behavior. GPT found nothing; Sage and own review only a minor KISS simplification; no tests (none existed before).
Blocker is not code: MarvinSchenkel (Team) said in July he left hover fading out on purpose and asked stvncode/marcelveldt to weigh in; no maintainer has answered since. Author re-marked ready for review today (17:13 UTC).
Verdict almost ready, needs maintainer attention: a maintainer needs to decide on the design.

**Findings (team only)**
- `minor` src/layouts/default/PlayerOSD/WaveformTrack.vue:84 (sage, confirmed: True) Both clip-path computeds branch on h >= p but express one idea: the bright layer ends at min(progress, hover) and the hover layer spans min..max. `inset(0 ${100 - Math.min(p, h)}% 0 0)` and `inset(0 ${100 - Math.max(p, h)}% 0 ${Math.min(p, h)}%)` leave only the not-hovering case as special.
- `minor` src/layouts/default/PlayerOSD/WaveformTrack.vue:84 (claude, confirmed: True) The new forward/backward clip-range logic has no test (WaveformTrack has none today). Extracting it to a small pure helper in src/helpers/ with a colocated test, as the frontend CLAUDE.md asks for pure functions, would lock in the forward/backward/no-hover cases.

**Ready-to-post minor comments**
```
[
 {
  "path": "src/layouts/default/PlayerOSD/WaveformTrack.vue",
  "line": 84,
  "start_line": 84,
  "body": "Minor: both clip paths can drop the `h >= p` branching. While hovering, the bright layer ends at `Math.min(p, h)` and the hover layer runs from `Math.min(p, h)` to `Math.max(p, h)`:\n```ts\nconst progressClipPath = computed(() => {\n  const p = clampedProgress.value;\n  const end = props.hoverPercent == null ? p : Math.min(p, clampedHover.value);\n  return `inset(0 ${100 - end}% 0 0)`;\n});\n\nconst hoverClipPath = computed(() => {\n  if (props.hoverPercent == null) return \"inset(0 100% 0 0)\";\n  const p = clampedProgress.value;\n  const h = clampedHover.value;\n  return `inset(0 ${100 - Math.max(p, h)}% 0 ${Math.min(p, h)}%)`;\n});\n```"
 },
 {
  "path": "src/layouts/default/PlayerOSD/WaveformTrack.vue",
  "line": 93,
  "body": "Minor: the forward/backward/no-hover clip ranges aren't covered by a test. Moving the range calculation into a small pure helper in `src/helpers/` with a colocated test would lock these cases in."
 }
]
```

**Suggested fix / session prompt**
```
{
 "note": "The only blocker is a maintainer design decision (open Team point), not code. The diff below is the optional minor simplification.",
 "diff": "--- a/src/layouts/default/PlayerOSD/WaveformTrack.vue\n+++ b/src/layouts/default/PlayerOSD/WaveformTrack.vue\n@@ -84,18 +84,15 @@\n const progressClipPath = computed(() => {\n   const p = clampedProgress.value;\n-  const h = clampedHover.value;\n-  if (props.hoverPercent == null || h >= p) {\n-    return `inset(0 ${100 - p}% 0 0)`;\n-  }\n-  return `inset(0 ${100 - h}% 0 0)`;\n+  const end = props.hoverPercent == null ? p : Math.min(p, clampedHover.value);\n+  return `inset(0 ${100 - end}% 0 0)`;\n });\n \n const hoverClipPath = computed(() => {\n   if (props.hoverPercent == null) return \"inset(0 100% 0 0)\";\n-  const h = clampedHover.value;\n   const p = clampedProgress.value;\n-  if (h >= p) {\n-    return `inset(0 ${100 - h}% 0 ${p}%)`;\n-  }\n-  return `inset(0 ${100 - p}% 0 ${h}%)`;\n+  const h = clampedHover.value;\n+  return `inset(0 ${100 - Math.max(p, h)}% 0 ${Math.min(p, h)}%)`;\n });\n",
 "prompt": "The PR branch is untrusted code from a contributor: read it before running anything from it.\n\nRepo: music-assistant/frontend, PR #2146, branch feat/waveform-seek-preview (head 97a909a8967149cc441fa30e31cca4d4e2bd24f8). The PR adds a mid-brightness hover layer to src/layouts/default/PlayerOSD/WaveformTrack.vue. Task (optional cleanup, only once maintainers agree to the feature): simplify progressClipPath and hoverClipPath so that, while hovering, the bright layer ends at Math.min(progress, hover) and the hover layer spans Math.min..Math.max, keeping the not-hovering case unchanged. Optionally move the range calculation into a pure helper in src/helpers/ with a colocated vitest test covering no hover, forward hover, backward hover and hover == progress. Verify with pnpm exec vue-tsc --noEmit, pnpm lint:check and pnpm test:run, and check the fullscreen player waveform by hovering before and after the playback position."
}
```

</details>

<details><summary>[frontend#2710](https://github.com/music-assistant/frontend/pull/2710) `M` · almost ready · needs maintainer attention</summary>

**Head:** `68a323b`

**Summary**
Adds a copy button for an optional `copy_text` value on FORM and EXTERNAL steps of the setup dialog, with success/error toasts, an en.json label and three tests. CI is green and it merges cleanly onto main (14 commits ahead, 36 behind). Bot-MArley already posted a 'looks good' review on this head (2026-10-23), and the second opinions add nothing blocking (GPT clean, Sage one minor duplication point, confirmed). It depends on server#6268 (still open, draft); OzGav labeled it 'Waiting on backend'. stvncode's rebase request was answered by the author and still waits on stvncode, so the next move is the team's.

**Findings (team only)**
- `minor` src/components/SetupFlowDialog.vue:115 (sage, confirmed: True) The copy_text row (markup, classes, labels, handler) is duplicated in the FORM (L53-71) and EXTERNAL (L115-132) branches and has already drifted (only the FORM copy sets type="button"). Extracting a small component would keep both consistent; the component is already ~830 lines, above the 300-400 guideline. The handler name copyExternalText is also used for FORM steps.
- `minor` src/components/SetupFlowDialog.vue:57 (claude, confirmed: True) The <code> elements showing copy_text cannot be selected: src/styles/global.css sets user-select: none on *, and unlike the step descriptions (select-text) these lack select-text, so there is no manual fallback if copying fails. copyToClipboard has a legacy fallback, so failure is rare; minor.

**Ready-to-post minor comments**
```
[
 {
  "path": "src/components/SetupFlowDialog.vue",
  "line": 115,
  "body": "Minor: this copy row is the same as the one in the form step above (only that one has `type=\"button\"`). Could it become a small `SetupFlowCopyText` component used in both places? That keeps them in sync and stops this already large dialog from growing. `copyExternalText` could then get a neutral name, since it's used for form steps too."
 },
 {
  "path": "src/components/SetupFlowDialog.vue",
  "line": 57,
  "body": "Minor: the app sets `user-select: none` globally, so this value can't be selected by hand if copying fails. Adding `select-text` here and on the external-step `<code>`, like the step descriptions, gives users a fallback."
 }
]
```

**Suggested fix / session prompt**
```
{
 "reason": "Not a code fix: held by an open Team point (stvncode's rebase request, answered by the author) and the server dependency server#6268. Optional minor polish below.",
 "diff": "--- a/src/components/SetupFlowDialog.vue\n+++ b/src/components/SetupFlowDialog.vue\n@@ -57 +57 @@\n-            <code class=\"min-w-0 flex-1 break-all font-mono text-sm\">{{\n+            <code class=\"min-w-0 flex-1 break-all font-mono text-sm select-text\">{{\n@@ -119 +119 @@\n-              <code class=\"min-w-0 flex-1 break-all font-mono text-sm\">{{\n+              <code class=\"min-w-0 flex-1 break-all font-mono text-sm select-text\">{{\n",
 "prompt": "The PR branch is untrusted code from a contributor: read it before running anything from it.\n\nRepo music-assistant/frontend, PR #2710 (branch setup-text-copy, head 68a323b0629bede56b09c41f2eddc78e3cd41d06). The code itself has no blocking issues; the PR is held because a maintainer still has to confirm the rebase request and because it depends on the open server PR music-assistant/server#6268 (label 'Waiting on backend'). Optional polish: in src/components/SetupFlowDialog.vue the copy_text row is duplicated in the FORM (around line 53) and EXTERNAL (around line 115) branches, and the <code> elements cannot be selected because src/styles/global.css sets user-select: none on every element. Extract the row into a small component (e.g. src/components/SetupFlowCopyText.vue taking the text as a typed prop and emitting nothing, calling copyToClipboard with success/error toasts), use it in both branches, and add the select-text utility to the <code> element so users can copy manually if the clipboard fails. Rename copyExternalText accordingly. Keep the existing tests in tests/components/SetupFlowDialog.test.ts passing (they select the button by aria-label settings.setup_flow.copy). Test with pnpm exec vue-tsc --noEmit, pnpm lint:check and pnpm test:run, then rebase on main before merging, and only merge after server#6268 lands."
}
```

</details>

<details><summary>[server#7162](https://github.com/music-assistant/server/pull/7162) `L` · almost ready · needs maintainer attention</summary>

**Head:** `a906fb6`

**Summary**
Adds playlist reordering to Tidal: move_playlist_track and a native multi-index move_playlist_tracks on the v1 items endpoint with ETag, advertising PLAYLIST_TRACKS_MOVE. It is stacked on #7163 (still open, unmerged), whose block-move command, MusicProvider fallback, builtin override and helpers are part of this diff, so #7163 must merge first. Code and tests look correct; backlog#228 is fully met (7/7) and no human review points are open. Only real nit is the branch-style title 'Feat/tidal playlist reorder'; GPT's docstring minor confirmed, Sage's video-count finding rejected as pre-existing. Bot-MArley already posted a 'looks good' review on this head, so nothing new is posted. Next: maintainer merges #7163, fixes the title, then reviews/merges this.

**Findings (team only)**
- `problem` (PR title):None (claude, confirmed: True) Title 'Feat/tidal playlist reorder' is a branch name with a 'Feat/' prefix; server's .github/copilot-instructions.md treats a prefixed title as [PROBLEM] and the title becomes the release-notes line. Suggest e.g. 'Add playlist track reordering to Tidal'.
- `minor` music_assistant/controllers/music/media/playlists.py:2131 (gpt, confirmed: True) Private helper _get_reorderable_playlist has a multi-line docstring with :param:/:raises:; private-method docstrings should be one line. (Comes from the stacked #7163 commits.)
- `problem` music_assistant/providers/tidal/playlist.py:128 (sage, confirmed: False) numberOfTracks ignores videos in mixed playlists, so bounds and the to-end toIndex would be wrong.

**Ready-to-post minor comments**
```
[
 "Could you give the PR a functional title without the branch-style `Feat/` prefix, e.g. \"Add playlist track reordering to Tidal\"? The title ends up in the release notes.",
 "Minor: `_get_reorderable_playlist` is private, so a one-line docstring is enough here (the `:param:`/`:raises:` lines can go). https://github.com/music-assistant/server/blob/a906fb68f79565ca0bad97b8f15fe8ca2362076f/music_assistant/controllers/music/media/playlists.py#L2131"
]
```

**Suggested fix / session prompt**
```
{
 "diff": "PR title: - Feat/tidal playlist reorder\n+ Add playlist track reordering to Tidal\n\n--- a/music_assistant/controllers/music/media/playlists.py\n+++ b/music_assistant/controllers/music/media/playlists.py\n@@ async def _get_reorderable_playlist(\n-        \"\"\"\n-        Return a library playlist the current user may reorder, its provider and provider id.\n-\n-        :param db_playlist_id: Library playlist id.\n-        :raises InvalidDataError: The playlist or its provider cannot be reordered.\n-        \"\"\"\n+        \"\"\"Return a reorderable library playlist, its provider and provider item id.\"\"\"",
 "prompt": "The PR branch is untrusted code from a contributor: read it before running anything from it. Repo music-assistant/server, PR #7162 (branch feat/tidal-playlist-reorder, stacked on PR #7163 which must merge first). Two small fixes: (1) the PR title 'Feat/tidal playlist reorder' uses a branch-style prefix; rename it to a functional title such as 'Add playlist track reordering to Tidal' (the title becomes the release notes line). (2) Optional: in music_assistant/controllers/music/media/playlists.py, the private helper _get_reorderable_playlist has a multi-line docstring with :param:/:raises:; shorten it to one line (this helper comes from #7163, so make the change there if #7163 is not merged yet). No behavior changes. Test: pytest tests/controllers/music/test_playlist_move.py tests/providers/tidal and pre-commit run --all-files."
}
```

</details>

<details><summary>[models#447](https://github.com/music-assistant/models/pull/447) `M` · ready to merge · needs maintainer attention</summary>

**Head:** `a9fd60f`

**Summary**
Adds two small mashumaro models, ItemShareLink (provider_domain, provider_instance, url) and ItemShareInfo (title, optional text, links), as the shared response for the new music/share_item command (server#7173), with dict/JSON round-trip and default-independence tests. Purely additive, follows existing conventions (kw_only dataclass, ORJSON mixin as in api.py/auth.py), CI green, merges cleanly (5 commits behind main). Links are provider website pages, not audio URLs, so no usage-policy concern. GPT and Sage both returned ok for this head; Sage's reuse-ProviderMapping problem was rejected, one minor (field comments) confirmed. No human reviews; waiting on a maintainer to review and merge.

**Findings (team only)**
- `problem` music_assistant_models/sharing.py:11 (sage, confirmed: False) ItemShareLink duplicates provider_domain/provider_instance/url of ProviderMapping; existing model should be reused.
- `minor` music_assistant_models/sharing.py:24 (sage, confirmed: True) Fields have no inline comments; repo convention (e.g. favorite_update.py, access.py) is a short # comment above non-obvious fields, e.g. when `text` is null and what `url` points to.

**Ready-to-post minor comments**
```
[
 {
  "file": "music_assistant_models/sharing.py",
  "line": 24,
  "body": "Small nit: could you add a short `#` comment above `text` and `url` like the other models do (e.g. `favorite_update.py`)? Saying when `text` is `None` and that `url` is the provider's public web page (never a stream URL) makes the contract clear for client authors."
 }
]
```

</details>

<details><summary>[frontend#3035](https://github.com/music-assistant/frontend/pull/3035) `XL` · almost ready · needs maintainer attention</summary>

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

</details>

<details><summary>[server#7201](https://github.com/music-assistant/server/pull/7201) `M` · ready to merge · needs maintainer attention</summary>

**Head:** `7dc1911`

**Summary**
Album/track refreshes (and local file rescans) no longer overwrite shared library artists: a shared helper resolves the artist by library id, provider id or match, and an existing artist only gains missing provider mappings and missing external id types, with no write when nothing is new. Logic checked against artists._update_library_item (non-overwrite keeps name/sort name); Copilot's earlier [CRITICAL] about MBID-matched artists was fixed in 7dc19112 with a test. 7 new tests, no existing tests changed, CI green. Only minor style points (private docstring length, helper placement / private cross-controller call). Ready to merge; it is outside auto-approval scope (core controllers) so needs a maintainer to approve and merge. Bot-MArley already posted on this head.

**Findings (team only)**
- `minor` music_assistant/controllers/music/media/base.py:3657 (gpt, confirmed: True) Private helper _get_library_artist_id has a multi-line docstring describing matching/merge internals; per the review style a one-line summary (e.g. 'Return the library id of the artist, adding it when it is not in the library yet.') is enough.
- `minor` music_assistant/controllers/music/media/base.py:3657 (sage, confirmed: True) Same docstring point as GPT (private-method docstring explains internals).
- `minor` music_assistant/controllers/music/media/base.py:3674 (sage, confirmed: True) The artist-only helpers live in the generic MediaControllerBase and call the artists controller's private _get_library_item_by_match on another controller instance; consider moving them to ArtistsController as a public method (e.g. get_or_add_library_artist_id) that albums and tracks call.

**Ready-to-post minor comments**
```
[
 {
  "file": "music_assistant/controllers/music/media/base.py",
  "line": 3657,
  "body": "Minor: this is a private helper, so a one-line docstring is enough, e.g. `\"\"\"Return the library id of the artist, adding it to the library when it is not there yet.\"\"\"` The matching details can go."
 },
 {
  "file": "music_assistant/controllers/music/media/base.py",
  "line": 3674,
  "body": "Minor: these two helpers are artist-specific and call the artists controller's private `_get_library_item_by_match`. Consider moving them onto `ArtistsController` as one public method (e.g. `get_or_add_library_artist_id`) that albums and tracks call."
 }
]
```

</details>

<details><summary>[frontend#3049](https://github.com/music-assistant/frontend/pull/3049) `L` · ready to merge · needs maintainer attention</summary>

**Head:** `39ed37b`

**Summary**
Reworks the player options page onto shadcn-vue (Switch/Select/Slider/Input), moves control choice, sorting, parsing and formatting into a tested helper, and re-adds the Options entry to the fullscreen player's settings submenu. Fixes per-keystroke sends and numbers sent as strings, the 0-min_value slider bug and the double error toast. The page now reads options from the reactive api.players store (server sends PLAYER_UPDATED alongside PLAYER_OPTIONS_UPDATED, so updates still arrive). GPT and Sage both returned ok with no findings; only 2 minor findings of our own. Merges cleanly (behind main by 32 commits, no overlap with changed files). Team-authored by fmunkes, so it needs another maintainer to review and merge.

**Findings (team only)**
- `minor` tests/views/PlayerOptionField.test.ts:802 (claude, confirmed: True) Component tests cover only the text/number input commit path; the switch, select (entry key to value mapping) and slider value-commit paths, and their reset on a failed command, are untested. The pure helpers are well covered.
- `minor` src/views/settings/PlayerOptionField.vue:678 (claude, confirmed: True) The catch resets the field without a toast; server errors are toasted by the API layer (handleResultMessage), but a ConnectionLostError is not. Acceptable given the reconnect indicator and consistent with other player commands.

**Ready-to-post minor comments**
```
[
 {
  "path": "tests/views/PlayerOptionField.test.ts",
  "line": 802,
  "body": "Optional: the tests cover the typed-input path well. A case each for the switch, the select (entry key mapped back to its value) and the slider's value-commit, including the reset after a failed command, would cover the rest of the field."
 }
]
```

</details>

<details><summary>[models#448](https://github.com/music-assistant/models/pull/448) `S` · ready to merge · needs maintainer attention</summary>

**Head:** `9f0ce69`

**Summary**
Adds a `SleepTimerMode` StrEnum (duration, end_of_item, end_of_chapter, unknown, with the usual `_missing_` fallback to UNKNOWN) and an optional `Player.sleep_timer_mode` field (default None), plus a test for the round trip, an unknown value and payloads without the key. Purely additive and backward compatible: older payloads deserialize to None, and the Player serialize hooks need no change. It follows the existing enum and field conventions. The companion server PR is music-assistant/server#7209. CI is green (lint, test 3.13/3.14). The PR is 5 commits behind main, but none of those commits touch these files, so it merges cleanly. No findings from any reviewer.

**Findings (team only)**
- none

</details>

<details><summary>[frontend#3050](https://github.com/music-assistant/frontend/pull/3050) `L` · ready to merge · needs maintainer attention</summary>

**Head:** `f842e48`

**Summary**
Adds 'End of track/episode/audiobook' and 'End of chapter' entries to the sleep timer menu, a SleepTimerMode enum, a `mode` argument on setSleepTimer and a `sleep_timer_mode` field on Player. The indicator now shows the item or chapter end while paused. New helper and button tests cover the menu eligibility, selection and the paused label, and CI is green. GPT and Sage results are now both ok: GPT's toast point is confirmed as minor (already raised by Copilot, declined by the Team author), and Sage's test-location point is rejected. No new critical or problem was found, so no follow-up post is needed. Merge only after server#7209 and models#448 (both still open).

**Findings (team only)**
- `minor` src/helpers/sleep_timer.ts:111 (gpt, confirmed: True) The new item and chapter actions call setSleepTimer without a success toast. CLAUDE.md asks for feedback on every user-triggered API call, but the existing duration presets and cancel in this same menu have none either, the indicator appearing gives visible feedback, and failures go through the API's global error reporting. The author (Team) declined it as out of scope, which is reasonable; a follow-up for the whole menu would fix it.
- `minor` src/helpers/sleep_timer.test.ts:1 (sage, confirmed: False) The test is colocated in src/helpers/ rather than in tests/.
- `minor` src/layouts/default/PlayerOSD/PlayerControlBtn/SleepTimerBtn.vue:20 (claude, confirmed: True) `{{ remaining || $t(modeLabel!) }}` puts a non-null assertion and logic in the template. A small `displayText` computed would be cleaner, per CLAUDE.md's guidance to move template expressions to computed properties.
- `minor` src/plugins/api/index.ts:2459 (claude, confirmed: True) MIN_SERVER_SCHEMA_VERSION (96) is not raised. The new menu entries depend only on the queue state, not on sleep_timer_mode, so the web app on the previous stable server would offer 'End of track' and similar entries that fail when used (server rejects the call without seconds/with mode). Duration presets keep working because `mode: undefined` is dropped from the payload. The standards accept small differences on the web app, so this is a maintainer call (same question as frontend#3034).

**Ready-to-post minor comments**
```
[
 {
  "file": "src/layouts/default/PlayerOSD/PlayerControlBtn/SleepTimerBtn.vue",
  "line": 20,
  "body": "Minor: `remaining || $t(modeLabel!)` could move into a small computed (e.g. `displayText`), which keeps the template simple and drops the non-null assertion."
 },
 {
  "file": "src/plugins/api/index.ts",
  "line": 2459,
  "body": "Question: on the previous stable server, the web app will offer the new 'End of ...' entries and they'll fail when picked, since the old server doesn't know `mode`. Is that acceptable as a small web-app difference, or should `MIN_SERVER_SCHEMA_VERSION` be raised with server#7209?"
 },
 {
  "file": "src/helpers/sleep_timer.ts",
  "line": 111,
  "body": "Minor, for a follow-up: the sleep timer menu (presets, new end-of-item/chapter entries, cancel) shows no success toast, which CLAUDE.md asks for on user-triggered API calls. Fine to keep out of this PR."
 }
]
```

</details>

<details><summary>[server#7163](https://github.com/music-assistant/server/pull/7163) `L` · almost ready · waiting for author</summary>

**Head:** `81bc061`

**Summary**
Adds music/playlists/move_playlist_tracks, which moves several tracks as one block; the base provider replays single moves, builtin rewrites its M3U once. Ordering helpers are covered by an exhaustive test and the code reads correct; CI is green and it merges cleanly (111 commits behind dev). Two confirmed problems: no API_SCHEMA_VERSION bump for the new command (new, from a late second opinion), and the busy refusal on remove/single move that conflicts with backlog#221's 'add and remove work as they do now' (already raised on 2026-10-26, unanswered). Spec 2/3 in scope. Author is a Team member; still needs another maintainer's review once the points are settled.

**Findings (team only)**
- `problem` music_assistant/controllers/music/media/playlists.py:179 (sage, confirmed: True) New API command music/playlists/move_playlist_tracks without an API_SCHEMA_VERSION bump. constants.py:49-57 lists 'a new API command' as a bump trigger (only frontend-only commands are exempt), and the sibling move_playlist_track (#7031, 4018f2d6) bumped 98->99; backlog#221 names the mobile app as a reorder consumer. dev is now at 100, so this needs a rebase and 101.
- `problem` music_assistant/controllers/music/media/playlists.py:494 (sage, confirmed: True) The busy check changes existing commands: remove_playlist_tracks and move_playlist_track now raise ResourceBusyError while another move/removal of the same playlist is pending or running (a second removal used to be queued). Conflicts with backlog#221 'add and remove work as they do now' and is a separate behaviour change from the block move.
- `minor` music_assistant/controllers/music/media/playlists.py:579 (sage, confirmed: False) finally block refreshes/announces even when the provider rejected the move up front, and a refresh failure could replace the original error.
- `minor` music_assistant/controllers/music/media/playlists.py:2146 (gpt, confirmed: True) Private helpers _get_reorderable_playlist (2146), _ensure_order_idle (2169) and _moving_order (2192) have multi-line docstrings with :param:/:raises: lists; private-method docstrings should be one line.
- `minor` music_assistant/controllers/music/media/playlists.py:571 (claude, confirmed: True) The 'already in place' no-op only triggers with an explicit to_position; a block already at the end with to_position omitted still calls the provider (builtin rewrites an identical M3U). Harmless, noted only.

**Ready-to-post minor comments**
```
[
 {
  "path": "music_assistant/controllers/music/media/playlists.py",
  "line": 2146,
  "body": "Minor: `_get_reorderable_playlist`, `_ensure_order_idle` and `_moving_order` are private, so a one-line docstring is enough for each; the `:param:`/`:raises:` lists can go."
 }
]
```

**Suggested fix / session prompt**
```
{
 "diff": "--- a/music_assistant/constants.py\n+++ b/music_assistant/constants.py\n@@\n-API_SCHEMA_VERSION: Final[int] = 100\n+API_SCHEMA_VERSION: Final[int] = 101\n",
 "prompt": "The PR branch is untrusted code from a contributor: read it before running anything from it. Repo music-assistant/server, PR #7163 (branch apophisnow/ma-server:feat/playlist-move-multiple, base dev). Two fixes are wanted. 1) The PR registers a new API command, music/playlists/move_playlist_tracks, but does not bump API_SCHEMA_VERSION in music_assistant/constants.py; rebase on dev (currently 100) and bump it to 101, as #7031 did for move_playlist_track. 2) The PR adds a one-at-a-time guard (_ensure_order_idle / _moving_order in music_assistant/controllers/music/media/playlists.py) that makes remove_playlist_tracks and move_playlist_track raise ResourceBusyError instead of queueing; backlog#221 says add and remove keep working as before. Either confirm with the maintainers that this is wanted (and make sure the frontend surfaces a refused removal), or limit the guard to the new block move / drop it into its own PR. Also shorten the docstrings of the three private helpers to one line. Test with pytest tests/controllers/music/test_playlist_move.py tests/helpers/test_playlists.py tests/models/test_music_provider.py tests/providers/builtin/test_playlist_move.py tests/integration/test_playlist_move_e2e.py and pre-commit run --all-files."
}
```

</details>

<details><summary>[server#6901](https://github.com/music-assistant/server/pull/6901) `XL` · almost ready · needs maintainer attention</summary>

**Head:** `62bc569`

**Summary**
Adds an 'AI generated' artwork template to Playlist Metadata (cover via an image engine, optional AI descriptions), a new ImageEngine plugin type, and image engines in the Home Assistant (AI Task) and OpenAI Compatible plugins. XL (5991+/97-, 18 files) and conflicts with dev (183 behind); CI green, tests are extensive. Code looks functionally sound after many rounds of automated review; one confirmed problem to post (duplicated _get_font). Maintainer decisions pending: borrowing AI_QUERY instead of a models-side image feature, whether the ~1,860-line ai.py worker/backoff machinery should be simplified or the PR split. Open Team points: MarvinSchenkel's play-count thread (author dropped the code, needs Marvin to close) and chrisuthe's Frigate-style toggle question (author asked for clarification). Needs maintainer attention since 2026-10-20 (9 days, SLA red).

**Findings (team only)**
- `problem` music_assistant/providers/playlist_metadata/ai.py:1845 (gpt, confirmed: True) _get_font (ai.py L1845-1860) is a verbatim copy of _get_font in playlist_metadata/__init__.py L1087 (same paths, same fallback). Move it to a small shared module in the provider and import it from both.
- `minor` music_assistant/providers/playlist_metadata/ai.py:956 (gpt, confirmed: True) Many private methods (_backing_off, _failed, _pause_if_unreachable, _paused_for, _record_failure, _reserve, _record, ...) have multi-line docstrings with :param: lists; private-method docstrings should be one line.
- `problem` music_assistant/providers/playlist_metadata/ai.py:1356 (sage, confirmed: False) Sage: provider coupling - finds smart_playlist provider by domain and calls get_smart_playlist_rules; _is_unservable calls builtin resolve_image.
- `problem` music_assistant/providers/playlist_metadata/ai.py:633 (sage, confirmed: False) Sage: description mutated in place on the passed playlist to work around the metadata controller's merge.
- `problem` music_assistant/helpers/plugin_engines.py:59 (sage, confirmed: True) Image engines are collected from plugins declaring ProviderFeature.AI_QUERY instead of a dedicated image-generation feature in the models package; hass advertises AI_QUERY when only image engines exist.
- `problem` music_assistant/providers/playlist_metadata/ai.py:1332 (sage, confirmed: False) Sage: broad except Exception blocks in track/rule reading, cover/description generation, option lists and worker loop.
- `problem` music_assistant/providers/playlist_metadata/ai.py:190 (sage, confirmed: True) ai.py is ~1,860 lines with its own worker queue, cached hourly throttle, per-engine pauses, separate failure/outage backoff ladders, store/refresh locks and refresh-ordering events: far more machinery than a cover/description feature needs, hard to maintain.
- `minor` music_assistant/providers/playlist_metadata/ai.py:309 (sage, confirmed: True) About 17 new settings (fallback template, style, custom prompt, title overlay, three preview settings + button, descriptions, scope, extra playlists, text engine, prompt-engine toggle, max per hour, regenerate). Several (fallback template, title overlay, prompt-engine toggle, preview style/prompt) could be fixed defaults.
- `minor` music_assistant/providers/playlist_metadata/ai.py:799 (sage, confirmed: False) Sage: worker waits with its own Event + asyncio.timeout loop; mass.call_later with a task_id would avoid custom timer logic.
- `minor` music_assistant/providers/playlist_metadata/ai.py:458 (sage, confirmed: True) ActionUnavailable messages shown on the settings page (pick a playlist, pick an engine, hourly limit, engine unreachable, unloading) are hard-coded English with no translation_key.
- `minor` music_assistant/providers/playlist_metadata/ai.py:190 (sage, confirmed: True) Long comments/docstrings that restate the code (class attribute comments, multi-line private docstrings).
- `minor` music_assistant/providers/playlist_metadata/ai.py:1347 (claude, confirmed: True) _smart_playlist_rules re-implements the provider's existing _get_smart_playlist_rules (__init__.py:512); reuse or replace the old one instead of keeping two readers of the same rules.
- `minor` music_assistant/providers/hass/__init__.py:1226 (claude, confirmed: True) `if ai_engines or image_engines` is redundant: every ai_task entity already becomes an AIEngine, so image_engines is always a subset of ai_engines (the matching test can never fail on this).
- `minor` music_assistant/providers/playlist_metadata/ai.py:1151 (claude, confirmed: True) _has_own_artwork calls the provider's private _is_our_image; make it public or pass it in.
- `minor` tests/providers/playlist_metadata/test_ai.py:143 (claude, confirmed: True) test_bold_prompt_matches_the_cronicle_script / 'reproduces the original prompt' refers to an external script maintainers can't see; rename to describe the behaviour.

**Ready-to-post minor comments**
```
[
 {
  "file": "music_assistant/providers/playlist_metadata/ai.py",
  "line": 956,
  "comment": "Minor: the private methods here (`_backing_off`, `_failed`, `_pause_if_unreachable`, `_record_failure`, `_reserve`, `_record`, ...) carry multi-line docstrings with `:param:` lists. One-line docstrings are enough for private methods; keep the detail for the public ones."
 },
 {
  "file": "music_assistant/providers/playlist_metadata/ai.py",
  "line": 458,
  "comment": "Minor: these `ActionUnavailable` messages are shown on the settings page but are English-only. `MusicAssistantError` takes a `translation_key` (and `translation_args`), so they can go through `strings.json` like the rest of the settings text."
 },
 {
  "file": "music_assistant/providers/playlist_metadata/ai.py",
  "line": 1347,
  "comment": "Minor: this re-implements `_get_smart_playlist_rules` in `__init__.py`. Could the provider use one of them for both (this version, which looks the provider up by instance, seems the better one to keep)?"
 },
 {
  "file": "music_assistant/providers/hass/__init__.py",
  "line": 1226,
  "comment": "Minor: every `ai_task` entity is already an AI engine, so `image_engines` is always a subset of `ai_engines` and `or image_engines` never changes the result."
 },
 {
  "file": "music_assistant/providers/playlist_metadata/ai.py",
  "line": 309,
  "comment": "Minor: this adds a lot of settings. Could some be fixed defaults (fallback template, title overlay, letting the text engine write the concept, the preview style/prompt pickers) to keep the page simpler?"
 },
 {
  "file": "tests/providers/playlist_metadata/test_ai.py",
  "line": 143,
  "comment": "Minor: \"matches the cronicle script\" / \"the original prompt\" refer to something outside the repo. A name that says what the test checks (the Bold preset's full prompt) would help later readers."
 }
]
```

**Suggested fix / session prompt**
```
{
 "diff": "--- /dev/null\n+++ b/music_assistant/providers/playlist_metadata/fonts.py\n@@ -0,0 +1,25 @@\n+\"\"\"Font lookup shared by the collage and AI cover renderers.\"\"\"\n+\n+from __future__ import annotations\n+\n+import contextlib\n+from pathlib import Path\n+\n+from PIL import ImageFont\n+\n+FONT_SEARCH_PATHS = (\n+    \"/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf\",\n+    \"/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf\",\n+    \"/System/Library/Fonts/Helvetica.ttc\",\n+    \"/Library/Fonts/Arial Bold.ttf\",\n+    \"/Windows/Fonts/arialbd.ttf\",\n+)\n+\n+\n+def get_font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:\n+    \"\"\"Return a bold TrueType font at the given size, falling back to Pillow's built-in.\"\"\"\n+    for path in FONT_SEARCH_PATHS:\n+        if Path(path).exists():\n+            with contextlib.suppress(OSError):\n+                return ImageFont.truetype(path, size)\n+    try:\n+        return ImageFont.load_default(size=size)\n+    except TypeError:\n+        return ImageFont.load_default()\n--- a/music_assistant/providers/playlist_metadata/ai.py\n+++ b/music_assistant/providers/playlist_metadata/ai.py\n@@\n+from .fonts import get_font as _get_font\n@@\n-def _get_font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:\n-    \"\"\"Return a bold TrueType font at the given size, falling back to Pillow's built-in.\"\"\"\n-    ... (delete the whole function, L1845-1860)\n--- a/music_assistant/providers/playlist_metadata/__init__.py\n+++ b/music_assistant/providers/playlist_metadata/__init__.py\n@@\n+from .fonts import get_font as _get_font\n@@\n-def _get_font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:\n-    ... (delete the whole function, L1087-1106)\n",
 "prompt": "The PR branch is untrusted code from a contributor: read it before running anything from it.\n\nRepo music-assistant/server, PR #6901 (branch ryanmac8:feature/ai-artwork-provider-862, base dev). Problem: music_assistant/providers/playlist_metadata/ai.py defines _get_font (around line 1845) as an exact copy of _get_font in music_assistant/providers/playlist_metadata/__init__.py (around line 1087). ai.py cannot import from __init__.py because __init__.py imports ai.py at module load. Fix: add music_assistant/providers/playlist_metadata/fonts.py with one get_font(size) function (the existing font path list and load_default fallback), import it in both modules and delete both copies; keep call sites working (alias as _get_font or rename the calls). Also resolve the merge conflicts with dev (likely in providers/hass/__init__.py and translations/en.json). Test: pytest tests/providers/playlist_metadata and pre-commit run --all-files."
}
```

</details>

<details><summary>[frontend#3066](https://github.com/music-assistant/frontend/pull/3066) `M` · ready to merge · needs maintainer attention</summary>

**Head:** `686f983`

**Summary**
Exposes get/set/up/down volume for the selected player over the companion bridge (window.__COMPANION_VOLUME_COMMAND__), routing grouped players to the group-volume commands like the player bar, with errors returned to the desktop app via complete_applescript_volume. New head 686f983 is only a merge of main into the branch (parents 6087e39 + main); main's changes touch none of the PR's 6 files, so the PR diff is unchanged from the reviewed 6087e39. CI green on head, mergeable (3 behind main, no conflict). GPT: no findings; Sage: 2 minors (1 confirmed as optional, 1 rejected). No human reviews; only minor nits remain. Ready to merge.

**Findings (team only)**
- `minor` src/plugins/companion.ts:50 (claude, confirmed: True) Window global repeats the "get"|"set"|"up"|"down" union inline; reuse the exported CompanionVolumeOperation type.
- `minor` src/plugins/companion.ts:349 (claude, confirmed: True) Four `value!` non-null assertions plus bare 0/100 bounds; narrow with `typeof value !== "number"` and named MIN/MAX constants (CLAUDE.md: no magic numbers).
- `minor` src/plugins/companion.ts:378 (sage, confirmed: True) `get` does an api.getPlayer round trip although api.players is kept live by server events and is what the player bar shows; reading the cached player would be simpler. Confirmed as an optional simplification only: a one-shot read on request is not polling, so the cited event-driven standard does not really apply.
- `minor` src/plugins/companion.ts:401 (claude, confirmed: True) Completion command is named complete_applescript_volume although the bridge is meant for MPRIS/Windows too; cross-repo contract with the desktop app, worth settling the name before it ships.
- `minor` src/plugins/companion.ts:401 (claude, confirmed: True) `await invoke("complete_applescript_volume", ...)` is not wrapped; if the native invoke rejects, the promise returned to the Rust eval rejects unhandled, unlike the other companion invokes that catch and warn.
- `minor` src/helpers/player_grouping.ts:3 (sage, confirmed: False) Sage: moving isPlayerGrouped to a new file and re-exporting it is needless indirection. REJECTED: players.ts imports web_player.ts, which imports companion.ts, so importing players.ts from companion.ts would create a circular import; the split is justified and the re-export keeps existing callers unchanged.

**Ready-to-post minor comments**
```
[
 {
  "path": "src/plugins/companion.ts",
  "line": 50,
  "body": "Minor: this repeats the `\"get\" | \"set\" | \"up\" | \"down\"` union; using the exported `CompanionVolumeOperation` type here keeps the bridge contract in one place."
 },
 {
  "path": "src/plugins/companion.ts",
  "line": 151,
  "body": "Minor: narrowing with `typeof value !== \"number\"` would drop the four `value!` assertions, and named min/max volume constants would replace the bare 0/100."
 },
 {
  "path": "src/plugins/companion.ts",
  "line": 178,
  "body": "Minor, optional: `api.players` is kept current by server events and is what the player bar shows, so reading the cached player could replace this extra `players/get` call."
 },
 {
  "path": "src/plugins/companion.ts",
  "line": 203,
  "body": "Minor: `complete_applescript_volume` is macOS-specific while the bridge is also meant for MPRIS/Windows; worth agreeing on a neutral name with the desktop app before it ships. Also consider catching a rejected invoke here like the other companion calls do."
 }
]
```

</details>

<details><summary>[frontend#3014](https://github.com/music-assistant/frontend/pull/3014) `L` · ready to merge · needs maintainer attention</summary>

**Head:** `4a25ff3`

**Summary**
Shows skip vote progress on the Party guest page (Skip n/m, disabled after voting, toasts for counted/repeat/song-changed votes) and a Skip n/m badge on the dashboard's current track, reading extra_attributes.party_skip_votes. Pairs with server#7081, whose new party/skip result fields it depends on. Whole diff read (7 files, +398/-21); no critical or problem findings, GPT clean, Sage's one problem rejected (older server ignores the extra arg, only a toast differs). Tests cover voting, resets and rate-limited token use; CI green; behind main but mergeable. No human reviews from the team yet; Bot-MArley already posted on this head, so nothing new to post. Waiting for a maintainer to merge together with server#7081.

**Findings (team only)**
- `problem` src/views/PartyGuestView.vue:487 (sage, confirmed: False) party/skip always sends queue_item_id and relies on vote_counted/song_changed/skipped; with the previous stable server the guest would see 'already voted' after a real skip, so MIN_SERVER_SCHEMA_VERSION should be raised.
- `minor` src/views/PartyGuestView.vue:433 (sage, confirmed: True) Skip-vote state (required/tally computeds, voted-item ref, two reset watchers) is added straight into a ~670-line view; could live in a guest composable, and skipVotesRequired is duplicated in PartyTrackCard.vue.
- `minor` src/views/PartyGuestView.vue:466 (sage, confirmed: True) The comment 'a vote is for the track the guest sees, so wait until it is known' is duplicated almost verbatim in PartyQueueSection.vue (line 57 of the diff).
- `minor` src/components/party/PartyTrackCard.vue:67 (sage, confirmed: False) Decorative SkipForward icon in the skip-vote badge isn't marked aria-hidden.
- `minor` src/views/PartyGuestView.vue:466 (claude, confirmed: True) skipCurrentSong returns silently when the current item is unknown; harmless since the button is disabled in that state, but the result shape is an inline cast rather than a named interface.

**Ready-to-post minor comments**
```
[
 "Minor, optional: the skip-vote state (required votes, tally, voted item and the two reset watchers) could move into a small guest composable so `PartyGuestView.vue` stays focused on rendering; `skipVotesRequired` is also computed the same way in `PartyTrackCard.vue`.",
 "Minor: the comment \"a vote is for the track the guest sees, so wait until it is known\" appears in both `PartyQueueSection.vue` and `PartyGuestView.vue`; keeping it in one place is enough."
]
```

</details>

<details><summary>[server#7235](https://github.com/music-assistant/server/pull/7235) `XL` · ready to merge · needs maintainer attention</summary>

**Head:** `6442a50`

**Summary**
Makes transfer_queue hold the source and target playback locks (strict) for the whole transfer via a new PlayerController.get_playback_locks, which serialises multi-player lock commands with a server-wide turn lock, orders group locks first, retakes locks after a regroup and lets the source be released early; the ad-hoc leadership handover now holds both leaders through regroup and resume. Whole diff read; no criticals or problems confirmed; GPT and Sage both ok (one Sage problem rejected); CI green; mergeable onto dev (63 commits behind, no overlap with transfer_queue). Bot-MArley already posted on this head, nothing new to post. Waiting on a maintainer: the author asked @MarvinSchenkel to accept the server-wide serialisation trade-off (up to 120 s wait, then ResourceBusyError) and declined Copilot's latest [CRITICAL] as a known, bounded limit, so the critical-gate conversation needs resolving or override-critical.

**Findings (team only)**
- `minor` music_assistant/controllers/players/controller.py:316 (gpt, confirmed: True) get_playback_locks docstring is ~20 lines explaining the turn lock, deadlock reasoning, lock order and regroup retakes. Per CLAUDE.md, keep the docstring to what a caller needs (locks the players, yields a release callback, strict semantics, ResourceBusyError) and leave the mechanics to the README Locking section.
- `minor` music_assistant/controllers/players/controller.py:316 (sage, confirmed: True) Same docstring point as above (duplicate, counted once).
- `problem` music_assistant/controllers/players/controller.py:313 (sage, confirmed: False) Locking machinery (global turn lock, retake loop, early-release callback, turn bypass) is heavier than needed; suggests taking source and target locks in a fixed order via get_group_and_player_lock.
- `minor` music_assistant/controllers/players/controller.py:4175 (sage, confirmed: True) The 4-line comment in _transfer_ad_hoc_leadership (and the 2-line comments before the lock and before release_lock in transfer_queue, player_queues/controller.py 1237 and 1340) are dense deadlock narratives; one short line each would do.
- `minor` pr.md:None (sage, confirmed: False) PR description: AI-derived content not in a quote block and conversational tone.
- `minor` music_assistant/controllers/players/controller.py:368 (claude, confirmed: True) Known limit: a transfer holding standalone `a` and waiting for `c`, while `a` is regrouped under `c` and a leadership handover on `c` (which bypasses the turn) waits for `a`, stalls both until the 120 s strict timeout; the transfer then fails with ResourceBusyError before changing anything. Rare (needs a concurrent API transfer, regroup and leader unjoin) and bounded, so acceptable, but worth a maintainer's nod.
- `minor` tests/controllers/players/test_playback_locks.py:317 (claude, confirmed: True) test_playback_locks_run_two_transfers_across_a_regroup_in_turn relies on real sleeps (0.02 / 0.075 s against a 0.1 s slow threshold) to land between two tasks' thresholds; on a loaded CI runner this can flake. Prefer events or a larger margin.
- `minor` music_assistant/controllers/player_queues/controller.py:1239 (claude, confirmed: True) The whole 120-line transfer_queue body is re-indented under the lock, which makes the diff hard to review and keeps the PLR0915 noqa. Moving the body into a private _transfer_queue_locked(...) called under the lock would keep the diff to a few lines.

**Ready-to-post minor comments**
```
[
 {
  "file": "music_assistant/controllers/players/controller.py",
  "line": 316,
  "body": "Minor: this docstring explains the turn lock, the lock order and the regroup retakes. Could it say only what a caller needs (locks these players, yields a callback that frees one player's locks early, what strict does, when ResourceBusyError is raised) and leave the mechanics to the Locking section of the README?"
 },
 {
  "file": "music_assistant/controllers/players/controller.py",
  "line": 4175,
  "body": "Minor: this comment (and the ones before the lock and before `release_lock` in `transfer_queue`) is hard to follow. One short line each would do, e.g. `# hold both leaders through regroup and resume, so a transfer between them can't deadlock`."
 },
 {
  "file": "tests/controllers/players/test_playback_locks.py",
  "line": 317,
  "body": "Minor: this test depends on real sleeps landing in a ~25 ms window between two slow thresholds, which can flake on a busy CI runner. Could it be driven by events, or use a wider margin?"
 },
 {
  "file": "music_assistant/controllers/player_queues/controller.py",
  "line": 1239,
  "body": "Minor: moving the existing body into a private `_transfer_queue_locked(...)` and calling it under the lock would keep this diff to a few lines and make the change easier to review."
 }
]
```

</details>

## Reviewed earlier

<details><summary>[frontend#2539 Add custom genre image upload and rendering](https://github.com/music-assistant/frontend/pull/2539) `L` · almost ready · needs maintainer attention</summary>

**Author:** jozefKruszynski · **Head:** `2bd8738`

**Summary**
Adds a dialog to upload/remove a custom genre image (library managers, genre details menu) and renders custom images as real cover art on genre tiles/cards. Whole diff read; merges cleanly into main (131 behind); CI green. No critical/problem findings: GPT's dialog race and Sage's server-logic concern were rejected as unrealistic/minor; 4 minors left. Blocked on server#5753 (open, conflicting, under review) since frontend ships in lockstep. Needs a maintainer review and must merge together with the server PR.

**Findings (team only)**
- `minor` src/helpers/customImage.ts:18 getCustomImage() detects a custom upload by the server's storage layout (provider 'builtin' + 'custom_images/' path prefix), and MAX_CUSTOM_IMAGE_BYTES is copied from the server. It works with server#5753 as written, but a flag or distinct provider on the image from the server would avoid the coupling. Display-only, so not a blocker.
- `minor` src/components/discover/EditorialMediaCard.vue:196 The 'genre without a custom image gets the banner' condition is duplicated from useBanner in editorialArtwork.ts:159; a small shared helper (e.g. usesGenreBanner(item)) would keep the two from drifting.
- `minor` src/components/genre/GenreImageDialog.vue:163 removeImage() has try/finally without catch. The API's global error toast does show the failure, but the rejection then escapes the click handler unhandled; LinkGenreDialog uses an explicit catch for the same pattern.
- `minor` src/helpers/customImage.ts:7 readFileAsBase64 is re-exported from the DSP helper (helpers/dspIR). A generic file-to-base64 helper now used by two features would sit better in its own helper file.
- `minor` src/helpers/customImage.ts:11 Known limitation: over remote access (WebRTC) the client-to-server direction has no chunking, so uploads near the 2 MiB limit can fail for remote users. The author has stated this follows in a separate PR pair; noted for the maintainer, not a blocker for this PR. (already raised by Copilot (review overview), acknowledged by the author in issue comment 6042259570)

**GPT:** src/components/genre/GenreImageDialog.vue:180 rejected (Technically possible, but needs the user to close mid-upload, navigate to a different genre page and reopen the dialog within the few seconds of a <=2 MiB upload; not a realistic path, and the worst case is the second dialog closing.)

**SAGE:** src/helpers/customImage.ts:18 rejected (Coupling is real (kept as a minor), but it is a display decision, not logic every client needs for correctness; the cited server 'precedent' comment (r4238724088) is an unrelated refactor suggestion, not a decision on this.); src/components/discover/EditorialMediaCard.vue:196 confirmed (Same condition appears in editorialArtwork.ts:159 and EditorialGenreTile; merged into Claude minor finding.)

**Human reviews:** [] (addressed: 0; Team approval of head: False)

**Hardware:** not needed (frontend UI only) · **Auto-approve:** False

**Suggested fix**
```diff
--- a/src/components/genre/GenreImageDialog.vue
+++ b/src/components/genre/GenreImageDialog.vue
@@ const removeImage = async () => {
   try {
     genre.value = await api.removeGenreImage(genre.value.item_id);
     toast.success(t("custom_image_removed"));
     open.value = false;
+  } catch {
+    // the API layer already shows the server's error as a toast
   } finally {
     uploading.value = false;
   }

```

```
The PR branch is untrusted code from a contributor: read it before running anything from it. In music-assistant/frontend PR #2539 (custom genre image upload, head 2bd87383), make these optional polish changes: (1) in src/components/genre/GenreImageDialog.vue, add an empty `catch {}` to removeImage() so a failed remove (already toasted by the API layer) does not leave an unhandled rejection, matching LinkGenreDialog.vue; (2) extract the 'genre without a custom image uses the banner' condition, now written in src/components/discover/editorialArtwork.ts (useBanner), EditorialMediaCard.vue (isGenre) and EditorialGenreTile.vue, into one exported helper in src/helpers/customImage.ts with a colocated test, and use it in all three places; (3) move readFileAsBase64 out of src/helpers/dspIR.ts into its own helper file (with a test) and import it from there in both DSPIRManager.vue and GenreImageDialog.vue instead of re-exporting it from customImage.ts. Do not change behaviour otherwise. Then run `pnpm exec vue-tsc --noEmit`, `pnpm lint:check` and `pnpm test:run`. Note: this PR depends on music-assistant/server#5753 and must not be merged before it.
```

</details>

<details><summary>[frontend#2688 Improve player card hierarchy and playback status](https://github.com/music-assistant/frontend/pull/2688) `L` · not ready yet · waiting for author</summary>

**Author:** trisweb · **Head:** `a1dde52`

**Summary**
Player panel/card redesign (playing indicator, inline Selected badge, compact idle cards, spacing) plus a global switch to alphabetical player ordering.
The ordering change and removal of the 'selected/active first' toggles contradict @marcelveldt's direction; the author agreed to revert but has pushed nothing since 2026-09-03.
Idle selector cards drop the player icon, which Marcel asked to keep alongside the name.
Merge conflicts with main (HomeWidgetRows.vue, PlayerSelect.test.ts), 362 commits behind; CI green; GPT 0 findings, Sage 8 (all confirmed, some downgraded).

**Findings (team only)**
- `problem` src/composables/useOrderedPlayers.ts:21 Ordering becomes plain alphabetical for every consumer (PlayerSelect, HomeWidgetRows, CommandCenter, ai-radio CustomizeShow): the selected player, 'this device' and playing players no longer come first, and the PlayerSelect tests were rewritten to lock that in (builtin player now sorts last). Maintainer direction is to keep the Sonos-style priority order (selected, then playing, then the rest A-Z) and only stop the list from jumping while the panel is open, by taking the sort order when it opens. The author agreed on 2026-09-03 but no commit followed. (already raised by @marcelveldt (r3925217049, issuecomment-5521329206), Copilot, Sage)
- `problem` src/layouts/default/PlayerSelect.vue:76 Removes the existing 'Show selected player first' / 'Show active players first' toggles and their preference keys; maintainer asked to keep these settings. Their en.json strings are left orphaned. (already raised by @marcelveldt (issuecomment-5521329206, r3925217049), Sage)
- `problem` src/components/PlayerCard.vue:67 In the stacked selector layout an idle card with no media hides the whole media row, so the player icon disappears and only the name remains (test now asserts .player-icon is absent). Maintainer asked for player icon + name to sit in the same place regardless of playback state. (already raised by @marcelveldt (issuecomment-5526803923), Sage)
- `minor` src/layouts/default/Footer.vue:118 Unrelated footer box-shadow with a hard-coded 'black' (not a theme token) widens a single-purpose PR. (already raised by Sage)
- `minor` src/components/PlayerCardTitle.vue:40 Playback indicator + Selected badge markup is duplicated in both template branches; extract once. (already raised by Sage)
- `minor` src/components/PlayerCardTitle.vue:12 Indicator uses `hidden` when not playing, so no space is reserved (despite the test name 'reserves a title slot'); the Selected badge shifts when playback starts. Use `invisible` or rename the test. (already raised by Sage)
- `minor` src/components/discover/utils/playerShelf.ts:1 New prioritizeSelectedPlayer helper only exists to re-add selected-first ordering that useOrderedPlayers already provided; it becomes unnecessary once the composable keeps priority ordering. Also `style="--ed-card-pad: 0px"` in HomeWidgetRows.vue is a static inline style (CLAUDE.md: only for dynamic values), and en.json `player_tip.selected_player` is now unused. (already raised by Sage (shelf inconsistency))

**SAGE:** src/composables/useOrderedPlayers.ts:21 confirmed (Diff replaces comparePlayers with localeCompare only; contradicts @marcelveldt direction.); src/layouts/default/PlayerSelect.vue:76 confirmed (Both DropdownMenuCheckboxItems and preference keys are deleted.); tests/layouts/PlayerSelect.test.ts:399 confirmed (Three ordering tests deleted/inverted; duplicate of the ordering finding, merged into it.); src/components/HomeWidgetRows.vue:463 confirmed (Shelf loses playing-first priority and needs a new helper only because the composable lost it; downgraded to minor, resolved by the ordering fix.); src/components/PlayerCard.vue:73 confirmed (Media row is v-if'd out when !hasStackedDetails; test asserts .player-icon absent; matches @marcelveldt's icon request.); src/layouts/default/Footer.vue:118 confirmed (Unrelated to the panel redesign; one-line, downgraded to minor.); src/components/PlayerCardTitle.vue:40 confirmed (Identical blocks at lines 12-32 and 40-59.); src/components/PlayerCardTitle.vue:12 confirmed (`hidden` is display:none; badge follows the indicator, so it moves when playback starts.)

**Human reviews:** [{"who": "marcelveldt", "link": "https://github.com/music-assistant/frontend/pull/2688#discussion_r3925217049", "waiting_on": "author", "text": "Keep Sonos-style ordering by default (selected, playing, rest A-Z) with the toggles; only stop the live jump by grabbing the sort order on open. Author agreed in issuecomment-5525305285 but pushed no commit since (last commit 2026-09-03T02:08Z, before the comment)."}, {"who": "marcelveldt", "link": "https://github.com/music-assistant/frontend/pull/2688#issuecomment-5521329206", "waiting_on": "author", "text": "Don't remove player ordering / the existing setting; with 20 players you need the selected and playing ones easy to find. Same topic as above."}, {"who": "marcelveldt", "link": "https://github.com/music-assistant/frontend/pull/2688#issuecomment-5526803923", "waiting_on": "author", "text": "Keep player icon + name in a consistent location regardless of status; favour the player icon over the now-playing thumbnail. No reply or commit yet."}, {"who": "marcelveldt", "link": "https://github.com/music-assistant/frontend/pull/2688#issuecomment-5508024960", "waiting_on": "maintainer", "text": "Idle empty cards take a lot of space; placeholder text? Author replied and later commits made idle cards one line, but Marcel has not accepted it (and his later icon comment conflicts with dropping the icon)."}] (addressed: 0; Team approval of head: False)

**Hardware:** not needed (frontend UI only) · **Auto-approve:** False

</details>

<details><summary>[frontend#2942 Always show the banner for start to listen also in game](https://github.com/music-assistant/frontend/pull/2942) `M` · almost ready · waiting for author</summary>

**Author:** TimoPtr · **Head:** `96d13ee`

**Summary**
Moves the Music Quiz ListenIn card out of the landing branch into one persistent instance at the bottom of the page, so it also shows during the game (support#6682).
The code is correct: showListenIn excludes the ended, unsupported and loading states, and one instance keeps listening state across landing->game. CI is green and the PR merges cleanly, though it is 120 commits behind.
Remaining: the transition test does not prove the instance persists, the before screenshot is missing, and some test/template comments are wrong or verbose.
This reverses #2547's deliberate removal of the toggle from the in-game view, so a maintainer should sign off on the UX. abb848's suggestion to merge it with #2943 has no reply.

**Findings (team only)**
- `problem` tests/views/MusicQuizPlayerView.test.ts:1157 The landing-to-game transition test only checks that a ListenIn node exists after joining. The whole point of moving ListenIn out of the branches is that one instance stays mounted so listening state survives the transition, and the test would still pass if it were remounted. Assert mockListenInSetup was called exactly once. (already raised by Copilot)
- `problem` None:None The repo's CLAUDE.md asks for before and after screenshots on every UI PR. The description has one image (the new state). A before screenshot is missing. Showing the landing screen is also needed, because ListenIn moved there from above the join form to below it. (already raised by Copilot (asked for an after screenshot; one image has since been added))
- `minor` tests/views/MusicQuizPlayerView.test.ts:1156 The comment says ListenIn 'hides itself' when active. That is wrong: ListenIn.vue keeps itself visible while listening (visible = shouldShowListenInToggle || isListeningIn) so the user can stop it. (already raised by Copilot)
- `minor` src/views/MusicQuizPlayerView.vue:146 The five-line template comment above <ListenIn> is longer than it needs to be. One line explaining that a single instance must stay mounted across the landing-to-game transition would do. The script comment above showListenIn mostly restates the code. (already raised by GPT, Sage)
- `minor` tests/views/MusicQuizPlayerView.test.ts:348 The test comment 'ListenIn now persists into the joined game...' describes the change rather than the current behaviour. Drop 'now'. (already raised by GPT)

**GPT:** src/views/MusicQuizPlayerView.vue:146 confirmed (Read the code: the 5-line comment restates the placement and toggle behaviour. Only the remount rationale is non-obvious.); tests/views/MusicQuizPlayerView.test.ts:348 confirmed (Both comments are phrased relative to the old behaviour ('now persists'). The line 1155 comment is also factually wrong about hiding.)

**SAGE:** src/views/MusicQuizPlayerView.vue:146 confirmed (Same finding as GPT #1 (deduped).)

**Human reviews:** [{"who": "abb848", "link": "https://github.com/music-assistant/frontend/pull/2942#issuecomment-6084981914", "waiting_on": "author", "text": "Suggests combining this with #2943: either turn their volume icon in the name card into the 'tap to listen' button, or move the volume slider into this card, so fewer cards are on screen. No reply from the author."}, {"who": "Copilot", "link": "https://github.com/music-assistant/frontend/pull/2942#discussion_r4231499344", "waiting_on": "author", "text": "Assert ListenIn setup runs once across the transition (also raised by GPT/Claude). No reply and no later commit."}, {"who": "Copilot", "link": "https://github.com/music-assistant/frontend/pull/2942#discussion_r4231499449", "waiting_on": "author", "text": "The 'hides itself' test comment is inaccurate (also raised by Claude/GPT)."}, {"who": "Copilot", "link": "https://github.com/music-assistant/frontend/pull/2942#discussion_r4231499401", "waiting_on": "author", "text": "Add screenshots for the UI change. One image has been added; the before shot required by CLAUDE.md is still missing."}] (addressed: 0; Team approval of head: False)

**Spec:** {"links": ["https://github.com/music-assistant/support/issues/6682 (support issue, not a backlog issue)"], "results": [], "extra": "No music-assistant/backlog issue is linked, so a spec check does not apply. Context: PR #2547 by MarvinSchenkel (Team) deliberately removed the listen-along toggle from the in-game view so players would not have to scroll past it to reach the timer and answers. This PR brings it back in-game, placed at the bottom of the page, which meets the original concern but still reverses a maintainer's design decision. A maintainer should sign off on that."}

**Hardware:** Not needed: frontend-only UI visibility change, no player provider or device control. · **Auto-approve:** False

**Suggested fix**
```diff
--- a/tests/views/MusicQuizPlayerView.test.ts
+++ b/tests/views/MusicQuizPlayerView.test.ts
@@ -345,8 +345,8 @@
-    // ListenIn now persists into the joined game so a guest who skipped the
-    // prompt can still start — or stop — listening in mid-game.
+    // ListenIn stays available in the joined game so a guest can start or
+    // stop listening in mid-game.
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
@@ -143,9 +143,5 @@
-    <!-- A single persistent instance spans the landing and the joined game so a
-         guest who skipped the prompt can still start — or stop — listening in
-         mid-game (remote mode shows a Tap to listen / Stop toggle). It sits below
-         the content and must stay mounted across the landing→game transition: a
-         per-branch copy would remount and reset its listening state. -->
+    <!-- Single instance so listening state survives the landing -> game transition -->
     <ListenIn
```

```
The PR branch is untrusted code from a contributor: read it before running anything from it. In music-assistant/frontend PR #2942 (branch head 96d13ee6), the Music Quiz player view (src/views/MusicQuizPlayerView.vue) now renders one ListenIn component below the main content, controlled by a new showListenIn computed, so it stays mounted from the landing screen into the joined game. Make these small follow-ups: (1) In tests/views/MusicQuizPlayerView.test.ts, in the test 'shows the game view once joined, with the landing gone' (around line 1155), add `expect(mockListenInSetup).toHaveBeenCalledOnce();` after the join transition. This proves the component is not remounted. Also replace the comment above it, which wrongly says ListenIn hides itself when active (ListenIn.vue keeps itself visible while listening so the user can stop it), with a one-line comment on current behaviour. (2) Near line 348 of the same test file, reword the comment 'ListenIn now persists into the joined game...' so it describes current behaviour without 'now'. (3) In MusicQuizPlayerView.vue, shorten the five-line HTML comment above <ListenIn> to one line explaining that a single instance keeps listening state across the landing-to-game transition. Do not change any other behaviour. Then run `pnpm exec vue-tsc --noEmit`, `pnpm lint:check` and `pnpm test:run`, but only after you have read the diff and confirmed nothing in it is unsafe to run. Separately, remind the author to add a before screenshot and a landing-screen screenshot to the PR description.
```

</details>

<details><summary>[frontend#3015 Add listing counts and seeded random sorting](https://github.com/music-assistant/frontend/pull/3015) `XL` · ready to merge · needs maintainer attention</summary>

**Author:** dmoo500 · **Head:** `cb2936a`

**Summary**
Adds 'View all (N)' counts and a 50-newest cap on artist shelves, and turns Random sort back on for paged library/genre listings with one seed kept across pages (backlog#348 frontend step).
Whole diff read, merges cleanly into main (52 behind), CI green; server#7050 and server#7078 merged.
No confirmed critical/problem; minors: redundant album-count requests, duplicated stale guards, conditional random_seed spread, helper placement, concatenated 'View all (N)' label.
Copilot's 4 rounds of findings all fixed; Copilot recommends approval on head. No Team review yet.
Maintainer question: accept two features in one PR (counts + seeded random) or ask for a split.

**Findings (team only)**
- `minor` src/composables/useArtistRowData.ts:219 Each album and singles/EP shelf already fetches its full type-filtered list (limit 0) and only slices to 50 on the client, so the list length is already the total. The extra artist_albums_count request per shelf is redundant, and splitting the one shared release request into two typed requests is not needed for that either; the edited test ('requests one list' -> two lists) records this extra fan-out. The !isSingleOrEp / isSingleOrEp filters on the typed lists are now no-ops too. Impact is small (cheap SQL count / cached provider listing), so minor. (already raised by Sage)
- `minor` src/composables/useArtistRowData.ts:45 The disposed flag and the per-request mappingsIdentity/requestIsCurrent checks in fetchReleases repeat the stale-response guard useRowRequests already applies before storing; the top-tracks fallback is also triggered from two places (loadRowData and the top-tracks loader). The composable grew from 275 to 435 lines, past the 300-400 line guideline. (already raised by Sage)
- `minor` src/plugins/api/index.ts:539 `...(random_seed === undefined ? {} : { random_seed })` (7 API wrappers plus LibraryGenres.vue:68) differs from how every other optional argument is passed; undefined keys are dropped on serialization anyway, so `random_seed,` would do. (already raised by Sage)
- `minor` src/components/artist/artistData.ts:164 New private helper artistListingSource sits between exported loaders; the file keeps its other private helpers at the bottom. (already raised by GPT)
- `minor` src/components/details/ReleaseShelf.vue:139 'View all (N)' and its aria-label are built by string concatenation around the translated text instead of a translation key with a count placeholder, so locales cannot reorder or format the count.
- `minor` src/composables/useArtistRowData.ts:None The PR bundles two independent features (artist shelf counts/50-item limit and seeded random sorting) plus a change to when the top-tracks fallback loads all artist tracks; CLAUDE.md asks for single-purpose PRs. Both trace to the same backlog epic and the author pointed the maintainer to this PR in backlog#348, so whether to split is left to a maintainer (question, not a blocker). (already raised by Sage)

**GPT:** src/components/artist/artistData.ts:164 confirmed (Verified: helper at line 164 between exported functions; other private helpers are at file bottom (291+).)

**SAGE:** src/composables/useArtistRowData.ts:None confirmed (True that it mixes counts and seeded random sort, but both belong to the same epic and the author linked this PR for backlog#348; downgraded to minor and left as a maintainer question.); src/composables/useArtistRowData.ts:None confirmed (Verified: fetchReleases passes limit 0 and slices client-side, so list length equals the count. Real cost is small (SQL count, cached provider listing), downgraded to minor.); src/composables/useArtistRowData.ts:None confirmed (Verified: fetchOnceValue already drops responses whose identity changed; the extra guard in fetchReleases is redundant.); src/plugins/api/index.ts:None confirmed (Verified in 7 wrappers and LibraryGenres.vue; other optional args are passed as undefined.)

**Human reviews:** [] (addressed: 4; Team approval of head: False)

**Spec:** {"links": ["music-assistant/backlog#348", "music-assistant/backlog#280"], "results": [{"req": "#348: frontend sends one random_seed per listing load", "result": "met", "evidence": "useItemsListing.ts sets params.randomSeed on clear/refresh/filter change or when unset, keeps it for loadNextPage; all 7 library views and GenreDetails pass it; test 'keeps a random seed across pages'."}, {"req": "#348: Random shown again on the paged library views", "result": "met", "evidence": "Filter hiding RANDOM/RANDOM_PLAY_COUNT for paged sortListing removed; server offers random only on LIBRARY_* listings (and genre contents), all of which now pass a seed."}, {"req": "#348 server-side items (seeded SQL, apply_listing, tests)", "result": "N/A", "evidence": "Server scope; server#7078 merged and on dev."}, {"req": "#280: every listing pages on the server", "result": "N/A", "evidence": "Issue closed and delivered by frontend#2998; this PR only consumes server#7050 artist listing counts that came out of that work. Counts on artist shelves are not spelled out in #280's checklist."}], "extra": "Server dependencies server#7050 (counts) and server#7078 (seeded random) are merged; server dev is at API_SCHEMA_VERSION 100 and the PR raises MIN_SERVER_SCHEMA_VERSION 96 -> 98. Scope beyond spec: shelves now cap at 50 newest items and the top-tracks row no longer loads all artist tracks unless top tracks are empty/failed (uses artist_tracks_count instead)."}

**Hardware:** not needed (frontend listing UI only) · **Auto-approve:** False

</details>

<details><summary>[frontend#3033 Fix provider icon missing from list rows after a reload](https://github.com/music-assistant/frontend/pull/3033) `S` · ready to merge · needs maintainer attention</summary>

**Author:** pierosavi · **Head:** `f094578`

**Summary**
Moves the showProvider fallback (more than one provider loaded) out of withDefaults, which was evaluated once at module load, into a computed that reacts to api.providers. This matches the existing showFavorite pattern, and the PR adds a test. The fix is correct: api.providers is reactive, and explicit :show-provider="false" callers still win through ??.
Whole diff read, merges cleanly into main, CI green, GPT and Sage both ok with no findings. Only one minor test-style note.
Open: Copilot asked for screenshots and the author (Team) declined. A maintainer should accept that or ask for them, then review and approve.

**Findings (team only)**
- `minor` tests/components/ItemsListing.test.ts:2582 The new test reads the internal computed through a cast on listing.vm instead of checking the show-provider prop passed to the rendered ListviewItem, so it is tied to the computed's name rather than the visible behaviour. Optional.

**Human reviews:** [{"who": "Copilot (bot)", "link": "https://github.com/music-assistant/frontend/pull/3033#discussion_r4327613791", "waiting_on": "maintainer", "text": "Before/after screenshots missing (frontend CLAUDE.md requires them for UI PRs); author (Team) replied 'Not needed'. A maintainer should decide whether to waive this for a load-timing fix."}] (addressed: 0; Team approval of head: False)

**Hardware:** not needed (frontend list rendering only) · **Auto-approve:** False

</details>

<details><summary>[frontend#3035 Share provider links and metadata from item menus](https://github.com/music-assistant/frontend/pull/3035) `XL` · almost ready · needs maintainer attention</summary>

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

<details><summary>[frontend#3049 Rework the player options page and list it in the fullscreen settings menu](https://github.com/music-assistant/frontend/pull/3049) `L` · ready to merge · needs maintainer attention</summary>

**Author:** fmunkes · **Head:** `39ed37b`

**Summary**
Moves the player options page from Vuetify to shadcn-vue, adds pure helpers in src/helpers/player_options.ts with colocated tests, and restores the Options entry in the fullscreen player's settings submenu.
It also fixes three bugs: values were sent on every keystroke, numbers went to the server as strings, and a 0 minimum never got a slider. The double error toast is gone too.
The server emits PLAYER_UPDATED on option changes, so it is safe to drop the PLAYER_OPTIONS_UPDATED subscription and rely on api.players reactivity.
CI is green, the test merge is clean (28 behind), GPT and Sage found nothing, and there are only 2 minor findings.
The author is a maintainer, so another maintainer needs to approve and merge.

**Findings (team only)**
- `minor` src/views/settings/PlayerOptionField.vue:130 setOption shows no success toast, which the README API-feedback rule asks for. It matches other live player controls (the control itself shows the new value) and the old page had none either, so this is a maintainer call, not a blocker.
- `minor` tests/helpers/player_menu_items.test.ts:291 The existing test was extended to include the new Options entry (not a hidden regression), but there is no case checking that the entry is left out for a player without options.

**Human reviews:** [] (addressed: 0; Team approval of head: False)

**Hardware:** Not needed: frontend settings UI only; it sends the existing players/cmd/set_option command and does not touch a player provider. · **Auto-approve:** False

</details>

<details><summary>[frontend#3050 Offer sleep timers that stop at the end of the current item or chapter](https://github.com/music-assistant/frontend/pull/3050) `L` · ready to merge · needs maintainer attention</summary>

**Author:** fmunkes · **Head:** `f842e48`

**Summary**
Adds End of track/episode/audiobook and End of chapter entries to the sleep timer menu, plus an indicator label while a paused end-of-content timer waits.
Whole diff read, merges cleanly (28 behind main), CI green, screenshots present, tests added (colocated helper test + SleepTimerBtn case).
No critical/problem findings; GPT's toast point is real but matches existing presets (minor); Sage's test-location point contradicts README and is rejected.
Only human activity is the author (Team) replying to Copilot; no maintainer approval yet.
Merge after server#7209 and models#448; maintainer to decide whether to raise MIN_SERVER_SCHEMA_VERSION.

**Findings (team only)**
- `minor` src/helpers/sleep_timer.ts:111 The new end-of-item/end-of-chapter actions give no success toast, which CLAUDE.md asks for on every user-triggered API call. The existing duration presets don't either, the indicator shows the result, and failures still reach the global error toast; the author declined to widen scope. Fine as a follow-up for the whole menu. (already raised by Copilot (inline 4372107903), GPT)
- `minor` src/plugins/api/index.ts:102 MIN_SERVER_SCHEMA_VERSION stays at 96 while server#7209 moves the API schema to 100. Against the previous stable server the new menu entries are offered (sleep_timer_mode is unchecked) but setSleepTimer without seconds would fail. Only the new entries break, so whether to bump is a maintainer call (same question as frontend#3034).

**GPT:** src/helpers/sleep_timer.ts:111 confirmed (True that no success toast is shown, but downgraded to minor: the existing presets in the same menu behave identically, the indicator reflects the result, errors still hit the global error toast; author declined scope widening.)

**SAGE:** src/helpers/sleep_timer.test.ts:1 rejected (README.md:88 and CLAUDE.md explicitly require new helper tests to be colocated (src/helpers/foo.test.ts); many src/helpers/*.test.ts already exist. The cited older precedent is superseded.)

**Human reviews:** [] (addressed: 0; Team approval of head: False)

**Hardware:** not needed (frontend UI only; no player provider or device-control code) · **Auto-approve:** False

</details>

<details><summary>[models#448 Add sleep timer modes for the end of the current item or chapter](https://github.com/music-assistant/models/pull/448) `S` · ready to merge · needs maintainer attention</summary>

**Author:** fmunkes · **Head:** `9f0ce69`

**Summary**
Adds SleepTimerMode enum (DURATION, END_OF_ITEM, END_OF_CHAPTER, UNKNOWN fallback) and optional Player.sleep_timer_mode, with a round-trip/unknown-value/legacy-payload test.
Small (32 additions), additive, backwards compatible, merges cleanly, CI green; GPT and Sage both ok with no findings.
Only a minor doc nit: the sleep_timer_expires_at comment no longer fully describes when it is None.
Goes together with server#7209 (still open); merge in lockstep. Needs a maintainer other than the author to approve and merge.

**Findings (team only)**
- `minor` music_assistant_models/player.py:469 The existing sleep_timer_expires_at comment still says it is None when no sleep timer is set, but with the new modes it is also None while paused with an end-of-item/chapter timer active. Clients that use expires_at to decide whether a timer is running would hide an active timer. Suggest updating that comment to point to sleep_timer_mode as the indicator of an active timer.

**Human reviews:** [] (addressed: 0; Team approval of head: False)

**Hardware:** not needed (models-only change, no player provider or device control code) · **Auto-approve:** False

</details>

<details><summary>[server#3611 Add DLNA Receiver plugin provider](https://github.com/music-assistant/server/pull/3611) `XL` · not ready yet · waiting for author</summary>

**Author:** trudenboy · **Head:** `0d64308`

**Summary**
New DLNA Receiver plugin (XL, +6.6k): one virtual UPnP MediaRenderer per MA player, fed through the AudioSource pipeline. CI is green and it merges cleanly on dev (304 behind); head unchanged since the 10-22 review.
Seven problems are confirmed: it doesn't use the player-bound plugin model (all N sources on every player, non-playback players included), the dlna provider adds the renderers as looping twin players, a late Stop/Pause from the sender hits unrelated playback, volume is still hardcoded at 50, L16 is advertised but can't be decoded, the LastChange namespaces are wrong, and SCPD files are read synchronously on the loop.
OzGav's 08-02 CHANGES_REQUESTED still stands and Marvin's 08-09 points await his confirmation, although the code fixes all of them.
GPT and Sage are both ok. GPT's takeover-race finding was rejected (same pattern as airplay_receiver); its other findings were confirmed with lower severity.

**Findings (team only)**
- `problem` music_assistant/providers/dlna_receiver/provider.py:146 The provider doesn't follow the player-bound plugin model that airplay_receiver and spotify_connect use on dev. It doesn't override get_player_audio_sources, so every player's source browse lists all N renderer sources and skips the player-access filter for restricted users. It also has its own target_players picker instead of CONF_CONNECTED_PLAYERS / create_connected_players_entry, so there is no per-player toggle. The picker and _eligible_all_players don't filter on PLAYBACK_TARGET_TYPES, so display, light, visualizer and source players get renderers with the default empty (all-players) selection.
- `problem` music_assistant/providers/dlna_receiver/renderer.py:251 MA's own `dlna` player provider discovers MediaRenderers via upnp_discovery, so with it enabled every virtual renderer ('Music Assistant — Kitchen', ...) becomes an extra MA player. Playing to that twin loops MA -> renderer -> MA -> Kitchen. The receiver only hides the twins from its own target list (UUID filter in lifecycle.py:156); nothing stops the dlna provider from adding them.
- `problem` music_assistant/providers/dlna_receiver/provider.py:638 _on_stop calls cmd_stop on the target player without checking that this renderer still owns playback (self._claims). Many control points send Stop before a new SetAVTransportURI, or when the user switches renderer. If the user has since started something else on that player from MA, a late Stop kills it. _on_pause/_on_play(resume) have the same issue. Also, MusicAssistantError from cmd_stop / cmd_volume_set / cmd_volume_mute is not caught, so the SOAP handler returns a bare HTTP 500 instead of a UPnP fault.
- `problem` music_assistant/providers/dlna_receiver/renderer.py:92 volume/mute start at 50/unmuted and are never read from the bound player, so GetVolume/GetMute and the initial RenderingControl event report a volume the player doesn't have. The first sender volume step jumps a quiet player to ~50%. Still open, with no reply since the 10-22 review. (already raised by Bot-MArley (review 5615533778, r4349334455), GPT, Sage)
- `problem` music_assistant/providers/dlna_receiver/constants.py:37 audio/L16 is advertised in the sink protocol info, but the stream is declared ContentType.UNKNOWN and headerless LPCM can't be probed by ffmpeg. Senders like BubbleUPnP pick L16 when a renderer offers it, and playback then fails or plays noise.
- `problem` music_assistant/providers/dlna_receiver/renderer.py:729 LastChange <Event> uses the service URN as namespace; UPnP AV requires urn:schemas-upnp-org:metadata-1-0/AVT/ (AVTransport) and urn:schemas-upnp-org:metadata-1-0/RCS/ (RenderingControl). Namespace-aware control points ignore these events and fall back to polling. (already raised by GPT)
- `problem` music_assistant/providers/dlna_receiver/renderer.py:100 The SCPD XMLs are read with Path.read_bytes() in UPnPRenderer.__init__, which runs on the event loop inside the async _create_instance, once per renderer, including on PLAYER_ADDED. That is blocking IO in async code. (already raised by GPT, Sage)
- `minor` music_assistant/providers/dlna_receiver/provider.py:627 Sender Pause/resume call output.pause()/output.play() on the Player object directly. This skips the players controller (lock, group/protocol redirect), only to get around the can_play_pause=False guard. It's worth a maintainer call on whether this should go through the controller instead. (already raised by Sage)
- `minor` music_assistant/providers/dlna_receiver/eventing.py:79 Bare asyncio.create_task remains in eventing.py:79/283 and ssdp.py:109/189. The tasks are tracked locally, but the project prefers mass.create_task. (already raised by MarvinSchenkel (review 4891109390), Sage)
- `minor` music_assistant/providers/dlna_receiver/eventing.py:55 EventingManager keeps a private aiohttp.ClientSession fallback 'for standalone/test use' that the provider never uses. Make the session required. (already raised by Sage)
- `minor` music_assistant/providers/dlna_receiver/provider.py:84 Module-level logging.getLogger(__name__) in every module isn't a child of the provider's self.logger (music_assistant.<name>), so the provider's configured log level is ignored. (already raised by Sage)
- `minor` music_assistant/providers/dlna_receiver/VERSION:1 The VERSION file (1.2.8, while the PR cites v1.2.1), the urls.py module docstring and the test_provider.py docstring ('standalone test bootstrap') are left over from the downstream repo. (already raised by OzGav (r3946534972, scaffolding), Sage)
- `minor` music_assistant/providers/dlna_receiver/provider.py:154 bind_ip and http_port are low-level networking options and should be category='advanced'. (already raised by Sage)
- `minor` music_assistant/providers/dlna_receiver/renderer.py:520 Several docstrings explain internals rather than the caller contract: _extract_xml_value, _parse_mx_delay, EventingManager.__init__, UPnPRenderer.__init__, redact_url and _is_concrete_ipv4. (already raised by GPT, Sage)
- `minor` music_assistant/providers/dlna_receiver/scpd/AVTransport.xml:None AVTransport:1 requires GetDeviceCapabilities, GetTransportSettings, Next and Previous, but the SCPD doesn't declare them and the handler returns 401 for them. Some control points call GetTransportSettings or GetDeviceCapabilities during setup.
- `minor` music_assistant/providers/dlna_receiver/ssdp.py:172 An ssdp:all M-SEARCH gets one response with 'ST: ssdp:all' instead of one response per advertised target. Periodic alive NOTIFYs cover most control points. (already raised by GPT)
- `minor` music_assistant/providers/dlna_receiver/renderer.py:None About 1,500 lines of hand-written SSDP/SOAP/GENA. async-upnp-client, already used by the dlna provider, ships server-side building blocks. Whether to reuse them is a maintainer call; it isn't a blocker. (already raised by Sage)
- `minor` PR description:None The description is long, adds sections the template doesn't have, and is partly inaccurate: it says update_stream_metadata, but the code uses update_source_metadata, and it places the config entries in __init__.py when they are in provider.py. (already raised by Sage)

**GPT:** music_assistant/providers/dlna_receiver/renderer.py:729 confirmed (Confirmed against the UPnP AV spec. Downgraded to problem because playback works and control points fall back to polling.); music_assistant/providers/dlna_receiver/ssdp.py:172 confirmed (Confirmed spec deviation. Downgraded to minor because alive NOTIFYs and specific-ST searches still discover the renderer.); music_assistant/providers/dlna_receiver/provider.py:475 confirmed (Confirmed: constants.py:37 advertises audio/L16 and _probe_audio_format declares UNKNOWN. Rated problem; the fix is to drop it or declare PCM.); music_assistant/providers/dlna_receiver/provider.py:395 rejected (Same established pattern as airplay_receiver.on_source_selected. Cross-queue takeover is rare because each source is bound to its own player and can_initiate=False, and the worst case is cleared display metadata, not broken playback.); music_assistant/providers/dlna_receiver/renderer.py:428 confirmed (Confirmed at renderer.py:92 and 428. Rated problem; duplicates the open Bot-MArley point.); music_assistant/providers/dlna_receiver/renderer.py:100 confirmed (Confirmed: read_bytes runs in __init__, called from the async _create_instance.); music_assistant/providers/dlna_receiver/renderer.py:520 confirmed (Confirmed; merged with the other docstring nits.)

**SAGE:** music_assistant/providers/dlna_receiver/provider.py:627 confirmed (Confirmed. Downgraded to minor: it's a deliberate workaround for the controller rejecting pause on a can_play_pause=False source and works for single players; a maintainer should decide.); music_assistant/providers/dlna_receiver/provider.py:638 confirmed (Confirmed: there is no _claims check, and senders routinely send Stop before a new URI or when switching renderer.); music_assistant/providers/dlna_receiver/renderer.py:92 confirmed (Confirmed; duplicates the Bot-MArley point and GPT.); music_assistant/providers/dlna_receiver/eventing.py:75 confirmed (Confirmed, but the provider always injects mass.http_session, so this path is dead in production. Downgraded to minor.); music_assistant/providers/dlna_receiver/renderer.py:101 confirmed (Confirmed; same finding as GPT's.); music_assistant/providers/dlna_receiver/eventing.py:283 confirmed (Confirmed at eventing.py:79/283 and ssdp.py:109/189. MarvinSchenkel already noted it as non-blocking.); music_assistant/providers/dlna_receiver/provider.py:84 confirmed (Confirmed: the module loggers aren't children of music_assistant.<provider name>, so the provider log level doesn't apply.); music_assistant/providers/dlna_receiver/provider.py:683 rejected (The loop is cheap, only pushes on change or every 30 s, and exits when no renderer is active. Not a real issue.); music_assistant/providers/dlna_receiver/VERSION:1 confirmed (Confirmed: VERSION 1.2.8, plus the urls.py and test_provider.py docstrings.); music_assistant/providers/dlna_receiver/provider.py:155 confirmed (Confirmed: neither entry has a category.); music_assistant/providers/dlna_receiver/ssdp.py:282 confirmed (Confirmed (_parse_mx_delay, EventingManager.__init__, redact_url).); music_assistant/providers/dlna_receiver/renderer.py:None confirmed (Valid design point and a maintainer's call; not blocking.); pr.md:None confirmed (Confirmed inaccuracies (update_source_metadata; config entries in provider.py). Downgraded to minor because it doesn't affect the code.)

**Human reviews:** [{"who": "OzGav", "link": "https://github.com/music-assistant/server/pull/3611#pullrequestreview-4838253106", "waiting_on": "OzGav", "text": "The formal CHANGES_REQUESTED review from 08-02 still stands. Its 18 inline points have author 'Fixed' replies and the fixes are in the code, but OzGav hasn't re-reviewed or dismissed it."}, {"who": "OzGav", "link": "https://github.com/music-assistant/server/pull/3611#discussion_r3946530944", "waiting_on": "OzGav", "text": "Three 09-07 points (owner_player_id rename, conftest scaffolding, deferred import). The author replied on 10-13 that they are fixed, which the code confirms, but OzGav hasn't accepted them yet."}, {"who": "MarvinSchenkel", "link": "https://github.com/music-assistant/server/pull/3611#pullrequestreview-4891109390", "waiting_on": "MarvinSchenkel", "text": "Seven 08-09 points (DIDL double-unescape, get_stream_details signature, SetupFailedError in loaded_in_mass, initial NOTIFY ordering, SSRF guard, multi-select target picker, Any typing). None has a reply, but all are fixed in later commits; Marvin needs to confirm."}, {"who": "Bot-MArley", "link": "https://github.com/music-assistant/server/pull/3611#discussion_r4349334455", "waiting_on": "trudenboy", "text": "Volume and mute are hardcoded to 50 and unmuted (renderer.py:92). There is no reply and no new commit."}] (addressed: 30; Team approval of head: False)

**Hardware:** Not required: this is a plugin provider that routes audio through MA's core playback, not a player provider. The author ticked 'tested and works locally' but hasn't explicitly confirmed testing with real sender apps. · **Auto-approve:** False

</details>

<details><summary>[server#6882 Let synced lyrics lead the AI Radio post onset](https://github.com/music-assistant/server/pull/6882) `M` · almost ready · needs maintainer attention</summary>

**Author:** jpittelkow · **Head:** `4734ce6`

**Summary**
AI Radio post onset now prefers the synced-lyrics onset and only uses the stored analysis onset when it is >5 s later; both are fetched concurrently, analysis is the fallback when lyrics fail/time out.
Code is small and correct, well tested (boundary, timeout, failure cases); the one edited existing test reflects the intended extra lyrics lookup, not a hidden regression.
Merges cleanly (106 behind dev, no overlap), CI green. Only a minor comment-length nit.
Blocking item is a maintainer decision: marcelveldt's late-lyrics concern; author answered with data and offered a guard variant, Marcel has not replied.
Prior run marked this 'ready to merge'; downgraded because the Team point is still open.

**Findings (team only)**
- `minor` music_assistant/providers/ai_radio/constants.py:173 The comment on POST_ANALYSIS_ONSET_LEAD retells the listening-test results instead of saying what the constant does; the other constants use one-line comments. One line like 'the analysed onset replaces the lyric one only when it is this much later' is enough, the data belongs in the PR description. (already raised by OHF-Sage, GPT)

**GPT:** music_assistant/providers/ai_radio/constants.py:173 confirmed (Comment is three lines of change history/experiment narrative; duplicate of the Sage minor and my own minor.)

**SAGE:** pr.md:None rejected (Rejected: maintainer marcelveldt explicitly asked to keep the data in the description ('that is exactly what a rule change needs, so keep it in the description'); template sections are all present.); music_assistant/providers/ai_radio/constants.py:173 confirmed (Same as GPT minor; deduped into one Claude minor.)

**Human reviews:** [{"who": "marcelveldt", "link": "https://github.com/music-assistant/server/pull/6882#issuecomment-6122612545", "waiting_on": "maintainer", "text": "Design concern: with lyrics present the analysis can only push the onset later, so nothing guards against late lyrics (author's 9.3s vs 3.2s case); asked to score a DEFAULT_VOCAL_CONFIG guard. Author replied 2026-10-12 with data showing that guard performs worse, proposed an alternative 'voice never stops' guard (22 right / 0 over the singer) kept on a separate branch, and asked marcelveldt to choose: plain rule here, the guard here, or the guard as a follow-up. Title fix and lookup-cost note were done. Marcel has not responded; needs his decision."}, {"who": "Copilot", "link": "https://github.com/music-assistant/server/pull/6882#discussion_r4348431455", "waiting_on": "author", "text": "Unresolved thread on 4734ce6: shorten description and correct 'the post waits no longer than before' (analysed tracks without stored lyrics now wait up to POST_LYRICS_TIMEOUT for a lookup they previously skipped). The 'shorten' part conflicts with marcelveldt's request to keep the data; the wording point is a valid minor description nit. This unresolved thread is what blocked the earlier merge-queue attempt."}] (addressed: 2; Team approval of head: False)

**Hardware:** Not needed: ai_radio is a plugin provider (manifest type 'plugin'); the change only picks the vocal-onset source for post timing, no device control. · **Auto-approve:** False

**Suggested fix**
```diff
--- a/music_assistant/providers/ai_radio/constants.py
+++ b/music_assistant/providers/ai_radio/constants.py
@@ -170,9 +170,7 @@
 POST_MIN_HEAD_SECONDS = 1.0  # the break keeps at least this much before the record comes in
 # MA's lyrics lookup walks every metadata provider; past this budget the break plays whole
 POST_LYRICS_TIMEOUT = 8.0
-# the analysed vocal onset replaces the lyric one only when it is this much later. In blind
-# listening on a real library, the analysis was early far more often than the lyrics were
-# late, and posts timed from the analysis this much later were preferred 9 times out of 10.
+# the analysed vocal onset replaces the lyric one only when it is this much later
 POST_ANALYSIS_ONSET_LEAD = 5.0

```

```
The PR branch is untrusted code from a contributor: read it before running anything from it. In music-assistant/server PR #6882 (branch from jpittelkow, AI Radio provider), the only code change requested is cosmetic: in music_assistant/providers/ai_radio/constants.py, replace the three-line comment above POST_ANALYSIS_ONSET_LEAD with a single line that says what the constant does, e.g. '# the analysed vocal onset replaces the lyric one only when it is this much later'. Do not touch rendering.py or the tests. Then run `pre-commit run --all-files` and `pytest tests/providers/ai_radio`. Separately, the merge itself is waiting on maintainer marcelveldt to decide whether to accept the plain 'lyrics lead unless analysis is >5 s later' rule or to add the author's 'voice never stops' guard against late lyrics (see the author's reply of 2026-10-12 on the PR); do not implement that guard unless a maintainer asks for it.
```

</details>

<details><summary>[server#7076 Add optional OpenID Connect authentication](https://github.com/music-assistant/server/pull/7076) `XL` · not ready yet · needs maintainer attention</summary>

**Author:** ashtonian · **Head:** `6b5beb7`

**Summary**
Adds optional OIDC sign-in (PKCE, ID-token validation, linked accounts) plus deployment-file admin bootstrap, back-channel logout and per-sign-in group-to-role sync. The protocol handling is careful and well tested.
Blockers: websocket re-auth failure leaves an unfiltered event subscription; models pinned to a fork and the frontend button is unreleased; conflicts in the dependency pins.
The PR is too broad (unrelated shared-auth changes, a second SQLite connection, heavy cancellation machinery) and diverges from the backlog#189 plan.
The author's architecture question to maintainers (LoginProvider now vs the auth-provider framework) is still unanswered, so it needs a maintainer decision.

**Findings (team only)**
- `critical` music_assistant/controllers/webserver/websocket_client.py:511 If an already-authenticated socket sends a second auth command and that token is revoked during validation, the re-validation branch clears the identity and unregisters the client. The event subscription from the first auth stays active, though, and the socket stays open. With _authenticated_user None, player_access_filter(None) returns None, so the socket keeps receiving player and queue events with no filter, and later revocations can no longer reach it. Before dev, a failed re-auth never cleared the identity, so this path is new. Close the connection (self.cancel()) or unsubscribe events on this branch. (already raised by Copilot (discussion_r4309722568))
- `problem` pyproject.toml:30 music-assistant-models is pinned to a commit in a personal fork, in pyproject.toml:30 and requirements_all.txt:56. The bundled frontend (2.17.344) has no OIDC sign-in button. models#439 and frontend#3011 must be merged and released, and both files bumped to those releases, before this can land. The pins are also the merge-conflict files. (already raised by Copilot (discussion_r4305859056), GPT, Sage)
- `problem` music_assistant/controllers/webserver/helpers/oidc_provider.py:312 Spec divergence from backlog#189 and its plan (docs/plans/sign-in-identity-providers.md). The plan calls for an `oidc` provider of the new `auth` type under providers/oidc/, with a setup flow, presets, an RFC 9207 `iss` check and test sign-in with 'link to my account'. This PR adds webserver config entries on the existing LoginProvider. The plan applies role mapping at creation only; this PR syncs roles on every sign-in, including demotion and session revocation. The plan lists back-channel logout as a later item; this PR ships it. A maintainer needs to decide whether to accept this interim design (the author asked). (already raised by author's own question (issue comment 6244803164))
- `problem` music_assistant/helpers/redirect_validation.py:63 Several unrelated shared-auth changes are bundled into this feature PR. (1) A new HTTPS-downgrade block in the shared redirect validator changes builtin and Home Assistant sign-in too, and the existing test expectation in tests/helpers/test_redirect_validation.py:85 was flipped from (True, external) to (False, blocked). (2) New last-admin guards and the role lock on disable_user and delete_user (auth.py:1050, :1542). (3) The WebSocket auth re-validation loop, which by the author's own description fixes a race that predates OIDC. Each should be its own PR so it can be reviewed and backported separately. (already raised by Bot-MArley review 5615524979, Sage)
- `problem` music_assistant/controllers/webserver/auth.py:2742 _create_linked_user opens a second raw aiosqlite connection for one user+link insert. To make that possible, auth.db is switched out of exclusive locking mode for everything (auth.py:208, helpers/database.py). A compensating delete on the shared connection would keep the DatabaseConnection helper unchanged. (already raised by Bot-MArley (inline 4349327904), Sage)
- `problem` music_assistant/helpers/util.py:2233 Too complex for the problem (KISS). Pieces: run_to_completion wrapped around many awaits, three new locks (user_link_lock, _user_role_lock, the session-store lock), monotonic sign-in deadlines rechecked at every stage, logout receipts, a session_revision counter, and a README table that is needed to explain the cancellation boundaries. Most of this exists to handle cancellation races that are very unlikely in a home media server, and it will be hard for maintainers to keep correct. (already raised by Sage)
- `problem` music_assistant/controllers/webserver/controller.py:231 MASS_OIDC_CONFIG_FILE adds a second configuration channel outside the config controller. A mounted JSON file overrides the core base_url, hides config entries and reserves first-run setup. The backlog plan does not include it, and it makes the deployment-file bootstrap a separate feature from OIDC sign-in. (already raised by Sage)
- `minor` tests/controllers/webserver/test_oidc_bootstrap.py:27 Fixtures are shared by importing them from other test modules and re-exporting them through __all__, in about 10 files. Shared fixtures belong in tests/controllers/webserver/conftest.py.
- `minor` music_assistant/controllers/webserver/README.md:236 The README gains about 150 lines. They include merge-time notes ('Publish the companion models/frontend packages and update server pins before merging', uv pip install of sibling checkouts) that go stale as soon as this merges.
- `minor` music_assistant/controllers/webserver/helpers/oidc_provider.py:52 Eleven new user-facing OIDC settings, including token auth method, scopes, groups claim and free-form JSON role mapping. Several could be defaults or derived from discovery. (already raised by Sage)
- `minor` PR description:None The description is a long essay with extra sections (Validation, Companions, Merge prerequisites, Related) on top of the template. The pr-checks bot accepted it, so this is minor. (already raised by Sage)

**GPT:** pyproject.toml:31 confirmed (Confirmed: the frontend pin is unchanged and the PR body says it lacks the button. Rated problem rather than critical because the server side works and this is a merge prerequisite; merged with the models fork-pin finding.)

**SAGE:** pr.md:None confirmed (Factually true, but the repo's pr-checks bot accepted the description, so kept as minor.); music_assistant/controllers/webserver/websocket_client.py:503 confirmed (Confirmed: the PR body says the race predates OIDC and also affected manual revocation; merged into the scope finding.); music_assistant/helpers/redirect_validation.py:64 confirmed (Confirmed: test_redirect_validation.py expectation changed from (True, external) to (False, blocked); affects builtin and HA flows.); music_assistant/controllers/webserver/auth.py:1050 confirmed (Confirmed: on dev, disable_user and delete_user did not call _ensure_not_last_admin; merged into the scope finding.); music_assistant/controllers/webserver/auth.py:2742 confirmed (Confirmed in auth.py:208 and :2742 and helpers/database.py; already raised by Bot-MArley on this head.); music_assistant/controllers/webserver/controller.py:231 confirmed (Confirmed: base_url property returns oidc_deployment.base_url and get_config_entries hides oidc_* and base_url.); pyproject.toml:30 confirmed (Confirmed in pyproject.toml:30 and requirements_all.txt:56.); music_assistant/helpers/util.py:2233 confirmed (Confirmed: cancellation shielding is spread across auth.py, oidc_sessions.py and oidc_provider.py, and the README needs a table to explain it.); music_assistant/controllers/webserver/helpers/oidc_provider.py:52 confirmed (Confirmed: oidc_config_entries returns 11 entries.)

**Human reviews:** [{"who": "ashtonian (author, question to maintainers)", "link": "https://github.com/music-assistant/server/pull/7076#issuecomment-6244803164", "waiting_on": "maintainer", "text": "Land OIDC on the current LoginProvider and migrate later, or align with the auth-provider framework (backlog#185/#189) before merging? The author offers to split bootstrap, role sync and back-channel logout into follow-ups."}] (addressed: 0; Team approval of head: False)

**Spec:** {"links": ["https://github.com/music-assistant/backlog/issues/189", "https://github.com/music-assistant/backlog/issues/183", "https://github.com/music-assistant/backlog/blob/main/docs/plans/sign-in-identity-providers.md"], "results": [{"req": "#189: provider files under providers/oidc/ (__init__, client, setup_flow, presets, constants, strings.json, icon.svg), manifest type auth", "result": "not met", "evidence": "Implemented as webserver helpers (helpers/oidc*.py) on the existing LoginProvider with webserver config entries; the PR body says it does not use ProviderType.AUTH."}, {"req": "#189: setup flow with presets (Authentik, Authelia, Keycloak, Pocket ID, Google), discovery checks, callback URLs shown, secret kept on reconfigure", "result": "not met", "evidence": "No setup flow or presets; plain config entries plus a mounted JSON file."}, {"req": "#189: login with PKCE, nonce, state, RFC 9207 iss, token endpoint auth methods, every ID token check, JWKS cache with key rotation, userinfo fallback", "result": "partly", "evidence": "PKCE S256, nonce, state, three auth methods, ID-token checks, JWKS cache and rotation retry, subject-checked UserInfo are all present (helpers/oidc.py). No RFC 9207 `iss` authorization-response parameter check."}, {"req": "#189: test sign-in step with 'link to my account' (SetupFlowContext.owner_user_id)", "result": "not met", "evidence": "No linking to existing accounts; collisions always create a separate account."}, {"req": "#189: tests against a fake IdP on a pytest-aiohttp server", "result": "met", "evidence": "tests/controllers/webserver/test_oidc.py runs a real HTTPS aiohttp IdP fixture."}, {"req": "#189: DEVELOPMENT.md notes for auth providers", "result": "not met", "evidence": "Only the webserver README was extended."}, {"req": "Plan section 7 and #183: group/role mapping applied at account creation only", "result": "not met", "evidence": "Roles re-sync on every sign-in, including demotion, and unmatched groups revoke sessions (

**Hardware:** not needed (webserver authentication only, no player provider or device control) · **Auto-approve:** False

</details>

<details><summary>[server#7143 Correct the Alexa player's position from the Echo's own reports](https://github.com/music-assistant/server/pull/7143) `L` · not ready yet · waiting for author</summary>

**Author:** nyakaspeter · **Head:** `45c6ed1`

**Summary**
Alexa now corrects its elapsed time/play state from the companion skill API's Echo reports, with supporting core queue changes. CI green, merges cleanly, whole diff read. One confirmed critical: the new resume-position block in on_player_elapsed_time_corrected also runs for non-flow players and wipes the outgoing track's played time on every track change (it is no longer marked played). One problem: the fake PLAYING-then-PAUSED update in _correct_position. Supersedes the earlier 'no requested changes' bot review on this head.

**Findings (team only)**
- `critical` music_assistant/controllers/player_queues/controller.py:1464 The new PLAYING block in on_player_elapsed_time_corrected runs for every player, not only flow-mode ones. On a normal non-flow track change the player's elapsed time drops from ~240 s to 0, which is a position jump, and that callback runs before the queue has moved current_item to the new track. prev_state still names the outgoing track, so its last_playing_elapsed_time is overwritten with ~0; the following queue update then reports the outgoing track with seconds_played < 5 and drops the report, so finished tracks (and audiobook/podcast episodes) are no longer marked played or scrobbled on non-flow players. (already raised by Copilot (review 5628321307 on 45c6ed1, 'previously missed issue'))
- `problem` music_assistant/providers/alexa/__init__.py:628 On a paused Echo report, _correct_position first publishes a fake PLAYING state with the offset, then PAUSED, to get around the rule in _get_flow_queue_stream_index that only a playing player's flow position counts. After every pause sent from MA (pause() sets PAUSED, then the Echo's STOPPED report arrives with a new observedAt) this causes a PAUSED -> PLAYING -> PAUSED blip in player and queue state events (HA, frontend, progress reports). The paused flow offset should be reconciled in the queue controller instead of faking a state. (already raised by Copilot (inline 4342698351, root cause); Sage (problem))
- `minor` music_assistant/providers/alexa/__init__.py:254 get_playback_state returns None on non-200, network errors and bad JSON without any log line, so a misconfigured skill API URL/credentials (401/404) looks identical to an older skill. A debug log before returning None would help support. (already raised by Sage)
- `minor` music_assistant/providers/alexa/__init__.py:335 _playback_generation is bumped twice per command with the same comment repeated in stop/play/pause/play_media; a small helper or context manager around the Amazon call would keep this in one place. (already raised by Sage)
- `minor` music_assistant/providers/alexa/__init__.py:598 Private method _correct_position has a multi-paragraph docstring describing flow-mode internals, and get_playback_state's docstring explains an implementation detail ('unlike api_request this is quiet'); keep them to a short caller-facing line. (already raised by Sage)
- `minor` music_assistant/providers/alexa/__init__.py:610 The generation fence only catches commands that overlap the lookup. A poll that starts after pause() returned but before the skill receives the Echo's STOPPED event can apply a newer, not-yet-applied PLAYING report and flip MA back to PLAYING until the next report (~one poll interval). Transient and self-correcting, so minor. (already raised by GPT (as critical))

**GPT:** music_assistant/providers/alexa/__init__.py:611 confirmed (Race is real in code (only overlap is fenced, observedAt check only blocks already-applied reports), but the effect is a transient wrong PLAYING state until the next Echo report a few seconds later; downgraded to minor.)

**SAGE:** music_assistant/providers/alexa/__init__.py:388 rejected (The 5 s paused poll hits the user's own companion skill API (with 60 s back-off when unreachable), Amazon volume reads stay at the 30 s idle pace, and catching Alexa's self-resume after voice requests is the point of the fix; a push channel from the skill is a design option for maintainers, not a defect.); music_assistant/providers/alexa/__init__.py:628 confirmed (Verified: _get_flow_queue_stream_index (playback_tracker.py:417) ignores non-PLAYING positions; every MA pause followed by the Echo's STOPPED report produces a PAUSED->PLAYING->PAUSED blip. Same as my problem finding.); music_assistant/controllers/player_queues/controller.py:1424 rejected (The controller/tracker changes are what make the Alexa correction work (cross-track jump, resume positions, announcements) and come with their own tests, so they are not unrelated churn; their real risk is captured by the confirmed non-flow critical.); music_assistant/providers/alexa/__init__.py:257 confirmed (Verified no log on non-200/ClientError/ValueError; quiet-by-design for older skills, so a debug log is a nice-to-have: downgraded to minor.); music_assistant/providers/alexa/__init__.py:338 confirmed (Verified in stop/play/pause/play_media.); music_assistant/providers/alexa/__init__.py:598 confirmed (Verified; violates the repo's caller-facing docstring rule and the one-line private docstring preference.)

**Human reviews:** [] (addressed: 0; Team approval of head: False)

**Hardware:** Needed (Alexa is a player provider). Author states testing with an Echo Dot and the updated skill, but on top of 2.10.7, not on dev with the new volume polling; the dev combination is only covered by unit tests. The non-flow regression affects other player providers and is not covered by that test. · **Auto-approve:** False

</details>

<details><summary>[server#7163 Add a command to move several playlist tracks as one block](https://github.com/music-assistant/server/pull/7163) `L` · almost ready · needs maintainer attention</summary>

**Author:** apophisnow · **Head:** `81bc061`

**Summary**
Adds music/playlists/move_playlist_tracks with a default that replays single moves and a one-write builtin override, plus thorough tests. CI green, merges cleanly (111 behind dev). No confirmed critical/problem findings; only minor docstring/efficiency notes. Open item: the new busy guard makes existing remove/move commands refuse concurrent edits, against backlog#221 'add and remove work as they do now'. A maintainer needs to sign off on that (already asked in the earlier bot review, no reply yet).

**Findings (team only)**
- `minor` music_assistant/controllers/music/media/playlists.py:2146 The new private helpers _get_reorderable_playlist, _ensure_order_idle and _moving_order have multi-line docstrings with :param:/:raises: lists; the review standard asks for one-line docstrings on private methods. (already raised by GPT (file ...-sage.json))
- `minor` music_assistant/models/music_provider.py:704 The default move_playlist_tracks pages through the whole provider listing only to learn the playlist length, and the controller then pages through it again (past the cache) after the move, so a replayed block move on a large playlist costs two full listings plus N single moves. Acceptable for a fallback, but worth noting for providers with slow/throttled listing APIs; a native override avoids it.

**GPT:** music_assistant/controllers/music/media/playlists.py:2149 confirmed (Verified at playlists.py:2146-2205 in head; matches the private-docstring rule (minor). Note: this file is the -sage.json one, but its model field says gpt-6.1-sol, so the two result files look mislabeled.)

**SAGE:** music_assistant/controllers/music/media/playlists.py:178 rejected (constants.py says not to bump for a command only the bundled frontend uses; the single-track move_playlist_track (#7031) set that precedent and no external client uses reordering.); music_assistant/controllers/music/media/playlists.py:494 rejected (Behaviour change is real but tied to the feature: block moves are position-based, so a concurrent removal would shift positions and move the wrong tracks. The PR body declares it, and the frontend companion (#3038) handles a refusal. The spec deviation is tracked as a maintainer question (spec item 'add and remove work as they do now'), not as a separate problem.); music_assistant/controllers/music/media/playlists.py:579 rejected (_refresh_provider_playlist_tracks already catches PROVIDER_FETCH_ERRORS and only logs them, so only an unrealistic DB-write failure in _request_metadata_refresh could mask the error; an extra refresh after a rejected move is harmless.)

**Human reviews:** [] (addressed: 2; Team approval of head: False)

**Spec:** {"links": ["music-assistant/backlog#221"], "results": [{"req": "Endpoint that accepts an ordered list of positions and moves them as one block (backlog comments by stvncode/dentedbread)", "result": "met", "evidence": "music/playlists/move_playlist_tracks(db_playlist_id, positions, to_position) registered at playlists.py:178"}, {"req": "Moved tracks keep their relative order", "result": "met", "evidence": "positions sorted before handing to provider; move_playlist_block / playlist_block_move_steps keep playlist order; exhaustive 6-track test"}, {"req": "Gated on PLAYLIST_TRACKS_MOVE, separate from PLAYLIST_TRACKS_EDIT", "result": "met", "evidence": "_get_reorderable_playlist checks the feature; test_move_tracks_without_the_feature_is_refused"}, {"req": "Positions are 1-based, to_position is where the (first) track ends up", "result": "met", "evidence": "validation in controller and validate_playlist_block_move"}, {"req": "Server refreshes cached playlist tracks after a move so all clients see the new order", "result": "met", "evidence": "_refresh_provider_playlist_tracks + _request_metadata_refresh in finally, also after partial failure"}, {"req": "Each provider maps positions to its own API", "result": "met", "evidence": "MusicProvider default replays single moves; builtin overrides with one M3U rewrite; Tidal native in companion #7162"}, {"req": "Smart/dynamic/system playlists stay read-only", "result": "met", "evidence": "is_editable and _get_editable_library_item checks reused"}, {"req": "Add and remove work as they do now", "result": "partly", "evidence": "add unchanged; remove_playlist_tracks and move_playlist_track now raise ResourceBusyError while another move/removal of the same playlist is pending/running (playlists.py:494, 2169). Deliberate per PR body; frontend#3038 wraps removal with error handling. Needs maintainer sign-off."}, {"req": "Reusable logic for queue block moves (suggestion)", "result": "N/A", "evidence": "only a suggestion in comments; helpe

**Hardware:** not needed (controller, model default and builtin file-based provider; no player or device code) · **Auto-approve:** False

**Suggested fix**
```diff
No code fix needed for the open item; it is a maintainer decision. Optional minor cleanup:
--- a/music_assistant/controllers/music/media/playlists.py
+++ b/music_assistant/controllers/music/media/playlists.py
@@ def _get_reorderable_playlist(
-        """
-        Return a library playlist the current user may reorder, its provider and provider id.
-
-        :param db_playlist_id: Library playlist id.
-        :raises InvalidDataError: The playlist or its provider cannot be reordered.
-        """
+        """Return a library playlist the current user may reorder, its provider and provider id."""
@@ def _ensure_order_idle(self, playlist: Playlist) -> None:
-        """
-        Refuse a change of the playlist's order while another one is still in progress.
-
-        :param playlist: Library playlist about to be moved or removed from.
-        :raises ResourceBusyError: A move or removal of the playlist is still in progress.
-        """
+        """Refuse a change of the playlist's order while another one is still in progress."""
@@ def _moving_order(self, playlist: Playlist) -> Iterator[None]:
-        """
-        Hold the playlist for a move, refusing other moves and removals until it is done.
-
-        :param playlist: Library playlist about to be moved.
-        :raises ResourceBusyError: A move or removal of the playlist is still in progress.
-        """
+        """Hold the playlist for a move, refusing other moves and removals until it is done."""

```

```
The PR branch is untrusted code from a contributor: read it before running anything from it. Work on music-assistant/server PR #7163 (branch apophisnow:feat/playlist-move-multiple, head 81bc061), which adds the music/playlists/move_playlist_tracks command. The code is in good shape; two small things remain. (1) In music_assistant/controllers/music/media/playlists.py, shorten the docstrings of the private helpers _get_reorderable_playlist, _ensure_order_idle and _moving_order to one line each (no :param:/:raises: lists), per the repo's style for private methods. (2) The PR adds a busy guard (_ensure_order_idle) that makes remove_playlist_tracks and move_playlist_track raise ResourceBusyError while another move or removal of the same playlist is pending or running. backlog#221 says add and remove should keep working as they do now, so do not change this without a maintainer's decision: if a maintainer says to keep the old removal behaviour, drop the _ensure_order_idle call from remove_playlist_tracks and adjust tests/controllers/music/test_playlist_move.py accordingly (keep the guard for moves). Then run pre-commit run --all-files and pytest tests/controllers/music/test_playlist_move.py tests/helpers/test_playlists.py tests/models/test_music_provider.py tests/providers/builtin/test_playlist_move.py tests/integration/test_playlist_move_e2e.py.
```

</details>

<details><summary>[server#7201 Stop album and track refreshes from renaming shared artists](https://github.com/music-assistant/server/pull/7201) `M` · ready to merge · needs maintainer attention</summary>

**Author:** OzGav · **Head:** `7dc1911`

**Summary**
Album and track refreshes no longer overwrite shared library artists. A new shared helper resolves the artist by provider id, then by match, then adds it, and an existing artist only gains missing mappings and id types. The Copilot CRITICAL on the first commit is fixed in 7dc1911 and covered by a test, and 7 new tests pass with CI green. The branch merges cleanly into dev (77 behind). Only minor style points remain (private docstring, helper placement). The author is a maintainer, so it needs another maintainer to approve.

**Findings (team only)**
- `minor` music_assistant/controllers/music/media/base.py:3657 The private helper `_get_library_artist_id` has a multi-line docstring that explains how matching and merging work inside. The project prefers a one-line docstring for private methods, such as "Return the library id of an artist, adding it or only its missing ids when needed." (already raised by GPT and OHF-Sage findings (same point))
- `minor` music_assistant/controllers/music/media/base.py:3674 Two artist-only helpers sit in the generic media controller base and reach into `artists._get_library_item_by_match`. Python-wise that is the same base class, so it works, but the helpers would be easier to find as a public method on the artists controller, such as `artists.get_or_add_library_id(artist)`, which albums and tracks then call. (already raised by OHF-Sage finding)
- `minor` music_assistant/controllers/music/media/base.py:3696 `_add_new_artist_ids` saves through the public `update_item_in_library`, which also drops the artist's cached images and calls `on_item_updated` on every music provider mapped to it, on top of the enclosing track/album write. Only the builtin provider implements `on_item_updated` today and it ignores artists, so this is harmless now, but calling the artists controller's internal update would do only the id/mapping merge.

**GPT:** music_assistant/controllers/music/media/base.py:3657 confirmed (Docstring is a summary plus a 3-line paragraph on a private method; CLAUDE.md/review rules prefer one line. Duplicate of Sage finding 2.)

**SAGE:** music_assistant/controllers/music/media/base.py:3674 confirmed (Placement point is valid (artist-only logic in the generic base). The private-access part is weaker: `_get_library_item_by_match` is defined on the same base class, so it is not truly another class's private method. Kept as minor.); music_assistant/controllers/music/media/base.py:3657 confirmed (Same as the GPT finding; deduplicated.)

**Human reviews:** [] (addressed: 1; Team approval of head: False)

**Hardware:** not needed (library/controller logic only, no player provider or device streaming) · **Auto-approve:** False

</details>

## Details per PR

<details><summary>[server#7300 Let the critical-review gate act on Bot-MArley's findings](https://github.com/music-assistant/server/pull/7300) `S` · ready to merge · needs maintainer attention</summary>

**Author:** chrisuthe (maintainer) · **CI:** green · **Head:** `4ea2beb` · **Run:** 2026-10-29T15:10Z

**Summary**
The critical-review gate (`.github/workflows/critical-gate-poll.yml`) now also acts on unresolved `[CRITICAL]` threads opened by Bot-MArley, via a `REVIEWERS` list with an exact login match. Whole diff read (+7/−6). Hardware: not needed.

**Human reviews:** none. **Feedback posted:** looks-good review on the current head.

**Team only**
- Claude: no findings. Minor, not posted: comment on line 69 is awkward; suggested replacement `            // Gate on an unresolved, non-outdated [CRITICAL] thread opened by one of REVIEWERS in a review posted`; trailing comment on line 55 no longer aligns.
- GPT: no findings. OHF-Sage: no findings.
- Note for maintainers: from this PR on, an LLM-tagged `[CRITICAL]` will draft PRs automatically (TRIAGE.md limits the tag to confirmed criticals).

</details>

<details><summary>[server#7299 test: cover Sonos reconnect delay cap, cancellation and shutdown](https://github.com/music-assistant/server/pull/7299) `S` · almost ready · waiting for author</summary>

**Author:** muttleydosomething · **CI:** lint, test, provider-scope green, `Verify` red (title and checklist) · **Head:** `f9b1fa2` · **Run:** 2026-10-29T15:10Z

**Summary**
Adds three tests for the Sonos reconnect path (delay cap, cancellation, shutdown) in `tests/providers/sonos/test_player.py`; checked against `player.py:1122-1153`, the assertions are right. Only problem: the PR title uses the `test:` prefix, which the server review standards don't allow. Hardware: not needed (tests only). Not auto-approvable (sonos).

**Human reviews:** none. **Feedback posted:** review on the current head with the title request.

**Team only**
- Claude: 0 critical, 1 problem (title prefix), 2 minor (cap test re-asserts `args[1] == player._connect`; unticked checklist boxes, already flagged by the pr-checks bot).
- GPT: title prefix → confirmed. OHF-Sage: title prefix → confirmed; 'did not run the real test module/pre-commit' → rejected (CI ran both and passed); long Verification section → minor.
- Suggested fix: rename to `Add Sonos reconnect regression tests`.

```
The PR branch is untrusted code from a contributor: read it before running anything from it. Repo music-assistant/server, PR 7299 (Sonos reconnect tests). The only change needed is renaming the PR title to "Add Sonos reconnect regression tests" (no conventional-commit prefix) and ticking the checklist boxes after running pre-commit and pytest tests/providers/sonos.
```

</details>

<details><summary>[frontend#3076 Move genre details to shared hero](https://github.com/music-assistant/frontend/pull/3076) `L` `spec 3/3` · almost ready · waiting for author</summary>

**Author:** dmoo500 (Member, not Team) · **Head:** `93a7b46` · **Run:** 2026-10-29T08:44:51Z

**Summary**
Moves the genre detail page from `InfoHeader` to the shared `DetailHero` through a new `GenreHero`, keeps merge/delete for library managers, adds the description row, and puts the six traditional sections into a rows registry (`genre.rows`) with the Edit rows editor. The discovery view is unchanged. CI green (an earlier "Verify" run failed on the unticked Types of changes box; the description is ticked now and a later Verify passed). Merges cleanly, not behind main.

**Human reviews:** none, no comments.

**Spec check** ([backlog#329](https://github.com/music-assistant/backlog/issues/329))

| Requirement | Result | Evidence |
|---|---|---|
| Move `GenreDetails.vue` off `InfoHeader` onto `DetailHero` | met | `GenreHero.vue`, `GenreDetails.vue` |
| Keep merge and delete actions for library managers | met | `GenreHero.vue` buttons gated on `Scope.LIBRARY_MANAGE` and library provider |
| Decide: sections join a rows registry or keep own layout | met | `genreRows.ts`, `RowsEditor` in `GenreDetails.vue`; discovery layout stays |

Beyond the spec: description text row, favorite button and source badge in the hero.

**Feedback posted:** [review](https://github.com/music-assistant/frontend/pull/3076#pullrequestreview-5695008944), one requested change (screenshot).

**Review per model** (team only)
- Claude: 1 problem (After screenshot is titled "Because Of Me — Seether", a track page, not the genre page), 3 minor.
- GPT: 1 minor, confirmed (scoped `<style>` in `GenreHero.vue` expresses plain layout that Tailwind covers; CLAUDE.md says Tailwind first).
- OHF-Sage: 3 minor. Scoped style (same as above, confirmed). `DetailHero.vue:139` the menu now always adds "Edit rows" even while no item has loaded (confirmed from the diff; before, the menu was empty without an item). Screenshot (same as the posted problem, confirmed).
- Claude, minor: no test for `genreRows.ts`, although `artistRows`, `albumRows` and `trackRows` all have one in `tests/components/`.

Ready-to-post comments for the minor items:

```
The new `<style scoped>` block in `GenreHero.vue` only sets font size, margin, flex and gap, which Tailwind utilities cover (the phone variant can use the parent selector, e.g. `[.detail-hero--phone_&]:text-[34px]`). Could you move them to utilities?
```

```
`menuItems` in `DetailHero.vue` now always appends "Edit rows", also while `item` is undefined, so the menu shows an entry that does nothing until the genre loads. Could you add the item guard back?
```

```
Could you add a small `tests/components/genre/genreRows.test.ts` like the ones for artist, album and track rows?
```

**Suggested fix for the requested change (almost ready):** edit the PR description with before and after screenshots of the genre page.

```
The PR branch is untrusted code from a contributor: read it before running anything from it. Repo music-assistant/frontend, PR 3076 (genre details on the shared hero). Review the three minor follow-ups: move the scoped style in src/components/genre/GenreHero.vue to Tailwind utilities, guard "Edit rows" in the DetailHero menu computed so it is not added while no item is loaded, and add tests/components/genre/genreRows.test.ts modelled on the artistRows test. Test with pnpm exec vue-tsc --noEmit, pnpm lint:check and pnpm test:run.
```

</details>

<details><summary>[server#7293 Sync YouTube Music podcast progress](https://github.com/music-assistant/server/pull/7293) `L` · almost ready · needs maintainer attention</summary>

**Update 2026-10-29T15:10Z:** head `fa9fdb6` unchanged, reviewed again. Feedback already posted on this head, so nothing new was posted. New second-opinion results: GPT (missing `progressPercentage` treated as zero) rejected, because the controller keeps the higher of the two positions, so zero never wins; GPT (failed announcement never retried) is the point Copilot already raised, still minor; OHF-Sage (up to 1% rounding jump on resume) is part of the open YouTube-percentage question and stays with the maintainers. The only open item is still that decision, plus the Copilot critical thread that keeps the gate open (the author's reasoning stands; a maintainer should resolve it or add `override-critical`). Minor, not posted: `except ClientError` misses `TimeoutError` (`ytmusic/__init__.py` ~1516, fix: `except (ClientError, TimeoutError) as err:`).


**Update 2026-10-29T03:44Z:** head unchanged. OzGav asked for a recheck at 03:36Z; the responder's 03:42Z reply asked again for a note on the YouTube timestamp limit, which he had already given in the 01:50Z thread. The point waits on a maintainer decision.

**Update 2026-10-29T02:45Z:** new head fa9fdb6 (one commit): `on_played` returns early when no playback was started here, so marking an episode (un)played no longer announces a playback to YouTube (second requested change fixed, test added). CI green. OzGav answered the timestamp point: YouTube returns only a whole percentage, so there is nothing to compare and the higher position wins; that mark unplayed does not reset YouTube's progress is a limit he accepts. Left for a maintainer. New GPT/Sage points: missing `progressPercentage` treated as position 0 (rejected: the controller keeps the higher position, 0 never wins); rounding up to 1% (about 36 s on a one-hour episode) is the same open timestamp point; catching `KeyError` and every request error as "unavailable" (minor, confirmed, same ask OzGav made on server#7281). Not posted.

**Author:** OzGav (Team) · **Head:** `fa9fdb6` · **Run:** 2026-10-29T02:45:04Z

**Summary**
Reports a podcast episode's position to YouTube Music (at most every 5 min, one playback id per play) and reads YouTube's progress percentage back as the resume point. Tested, CI green, Copilot's earlier threads answered by the author. Two problems left.

**Human reviews:** none besides the author's replies; the timestamp point is answered by the author and waits on a maintainer. **Backlog/spec:** none linked. **Feedback posted:** [review](https://github.com/music-assistant/server/pull/7293#pullrequestreview-5691560749) and two thread replies, all on the previous head.

**Team only**
- Claude: 2 problems (no timestamp from `get_resume_position`, so the higher position always wins and mark-unplayed is undone, [line 738](https://github.com/music-assistant/server/pull/7293/files); mark played/unplayed reaches `on_played` with no cached playback and announces a new YouTube playback, line 769), 1 minor (the swallowed announcement failure).
- GPT: swallowed announcement ping failure (line 1512), confirmed as minor (transient, affects only that playback). Sage: missing timestamp (confirmed, posted with the project standard link) and the same swallowed failure (minor, confirmed).
- Minor, not posted: a failed announcement ping still marks the playback as announced, which contradicts the "tried again with the next report" comment.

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


<details><summary>[server#7289 Fix play doing nothing on a paused LinkPlay, AirPlay or other output-protocol player](https://github.com/music-assistant/server/pull/7289) `M` `backport` · ready to merge · needs maintainer attention</summary>

**Update 2026-10-29 (run 13:00Z):** author states "Not tested on a real LinkPlay device" (simulated only). Hardware question and draft request posted; draft conversion failed (token). Status: waiting for author. Sage point (queue controller calls the private `_get_control_target`) to weigh: rejected as a blocker, the new code needs the target `player_id` for the wait, which the public command path does not return.

Play on a paused queue now goes to the output protocol player that received the pause; DLNA play schedules a state refresh. Right layer, tests added, CI green, merges cleanly. Only minors.

**Human reviews:** none, nothing open. **Feedback posted:** [review](https://github.com/music-assistant/server/pull/7289#pullrequestreview-5689555838). Support issue: support#6756.

**Team only:** Claude: 3 minor (new comment 3 lines, could be 2; duplicates the unpause-via-control-target step in `PlayerController._handle_cmd_play` but that is not equivalent; `assert delay < 3` magic number in the DLNA test). Sage's point (routing belongs in the players controller): rejected, there is precedent (queue `pause()` calls `mass.players._handle_cmd_pause`) and `_handle_cmd_play` checks player state not queue state.

```
Minor: shorten the comment in `_handle_play` to: "unpause the player that renders the audio (its active output protocol, as pause does), holding the action until that player confirms it resumed playback"
```

</details>

<details><summary>[server#7290 Stop DLNA renderers that refuse to pause instead of leaving them playing](https://github.com/music-assistant/server/pull/7290) `M` `backport` `needs a maintainer to queue` · ready to merge · needs maintainer attention</summary>

**Update 2026-10-29 (run 13:00Z):** chrisuthe dismissed the bot approval (no real-hardware test); author says "Not tested on real hardware". Hardware message posted; draft conversion failed (token). Two optional minors: `except UpnpActionResponseError` also catches non-701 errors and the forced Stop (Sage rated it a problem; confirmed as minor, since stopping is the user-wanted outcome); one-line docstrings for the test helpers `_player`/`_device`. Status: waiting for author.

Catches UpnpActionResponseError on Pause and stops the renderer (same outcome as replace_pause_with_stop). Small, tested, CI green, merges cleanly. Auto-approved; queue request denied, needs a maintainer to queue.

**Human reviews:** none, nothing open. **Feedback posted:** [approval](https://github.com/music-assistant/server/pull/7290#pullrequestreview-5689557116). Queue request denied; a maintainer needs to queue it. It touches the same lines of `pause()` as the author's #7273, so whichever merges second needs a rebase.

**Team only:** Claude: 2 minor (comment on `_pause_refused` restates the code; the warning could mention the 'Replace Pause with Stop' option). Sage's point (catches every `UpnpActionResponseError`, not only 701): rejected, stopping on any refused Pause is the intended outcome and a failing Stop is already caught by `@catch_request_errors`. GPT/Sage test-helper docstring nit: minor, not posted.

```
Minor: the private test helpers `_player` and `_device` in tests/providers/dlna/test_pause_refused.py can use one-line docstrings without :param: lists.
```

</details>

<details><summary>[frontend#3073 Replace the Vuetify Container wrapper with plain elements](https://github.com/music-assistant/frontend/pull/3073) `L` `spec 1/1` · ready to merge · needs maintainer attention</summary>

Replaces Container in all 14 places with plain divs and Tailwind padding; deletes Container.vue, useContainer and its test; DetailAdminCard override becomes a small provide/inject helper. Paddings match. CI green. One minor.

**Human reviews:** none, nothing open. **Feedback posted:** [review](https://github.com/music-assistant/frontend/pull/3073#pullrequestreview-5689556704).

**Spec** ([backlog#372](https://github.com/music-assistant/backlog/issues/372)): replace Container (14 importers) with plain elements: met. Delete Container.vue, useContainer.ts and its test: met. Update parent CSS targeting `.v-container`: met (`DetailAdminCard`). ListItem and Button items: not applicable to this PR. Nothing beyond the spec except the small `useDetailAdminCard` helper.

**Team only:** Claude: 1 minor (`UserProfile.vue` 156-157: `margin: 0 auto; width: 100%` is now a no-op). Sage's two "problems" (old scoped paddings overrode `px-5` and friends, so padding changed): rejected, Tailwind utilities are `!important` here, so they already won over Container's scoped padding. Sage's minors (no test for the composable): not posted.

```
Minor: in src/views/UserProfile.vue the `.profile-container` rule can drop `margin: 0 auto; width: 100%;`, which no longer do anything.
```

</details>

<details><summary>[frontend#3072 Offer current device when transferring a queue](https://github.com/music-assistant/frontend/pull/3072) `M` `spec 4/4` · ready to merge · needs maintainer attention</summary>

This browser/companion device is offered first in Transfer queue (separator, icons); other hidden players stay excluded. Spec met, CI green. Three minors.

**Human reviews:** none, nothing open. **Feedback posted:** [review](https://github.com/music-assistant/frontend/pull/3072#pullrequestreview-5689557433).

**Spec** ([backlog#364](https://github.com/music-assistant/backlog/issues/364)): offer this device as a transfer target: met. Others can't push onto your personal device: met. Player icon: met. First element with a divider: met. Nothing beyond the spec that touches what should stay.

**Team only:** Claude: 3 minor. (1) `player_menu_items.ts` ~179: this device shows a form-factor icon in Transfer queue but the generic speaker in "Play on" (`ItemContextMenu.vue` `playerSubItems`); share one helper. (2) no test for the form-factor icon fallback. (3) sort change to `localeCompare` is light churn. GPT/Sage: the `separatorAfter` comment restates the field name (minor).

```
Minor: remove the comment `// Draws a separator below this item.` in src/helpers/context_menu_item.ts; the field name `separatorAfter` already says it.
```

</details>

<details><summary>[server#7288 Fix Bluesound cutting off the end of the last track of an album](https://github.com/music-assistant/server/pull/7288) `M` `backport` `open point` · ready to merge · needs maintainer attention</summary>

Bugfix: at the end of a queue, the flow stream (forced_content_length players, e.g. Bluesound) now holds the idle connection for (seconds streamed - player's corrected elapsed time) + 8s, capped at 180s, instead of a fixed 8s, so BluOS can play out its 20-30s buffer. The hold polls every second and lets go when the session rotates or the server is closing. The calculation uses the same seconds_streamed vs. cumulative elapsed time logic the playback tracker already relies on. Tests rewritten with a fake clock. Small, focused, CI green; author notes it was not tested on a real BluOS device.

**Human reviews:** No human reviews or comments yet. Nothing open.

**Spec:** no backlog item linked. Support issues: support#{'link': 'https://github.com/music-assistant/support/issues/6872', 'title': 'Bluesound player ends final track of album prematurely', 'state': 'open', 'note': 'Fixes the Bluesound end-of-album cut. Later reporters describe tracks stopping at ~80% on Sonos/Sendspin/all sources, which the PR author (rightly) treats as a separate problem; Cyanogenbot mentioned a previous fix for this may have regressed.'}.

**Feedback posted:** [review](https://github.com/music-assistant/server/pull/7288#pullrequestreview-5688030259).

**For the team:** Claude: 2 minor (a custom 1 s polling loop for the hold; docstring of the private `_get_flow_stream_lead_out` explains internals). GPT: 2 minor (same docstring; test helper docstrings) **confirmed**. OHF-Sage: no findings beyond these.

Minor items, not posted (ready-to-post comments):

- `music_assistant/controllers/streams/controller.py:2505`

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Small style nit: the docstring of `_get_flow_stream_lead_out` explains the internals (pacing, buffer growth). Per the project's docstring guideline it could just be the one-liner "Return how long to hold a flow stream open after its last byte." with the reasoning left to the constant's comment, which already covers it.
```
- `music_assistant/controllers/streams/controller.py:2492`

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

This now applies to every player on the forced content length profile (Raumfeld, Yandex Station, universal groups too), and one with a stalled position would keep the connection open for up to 3 minutes after the queue ends instead of 8 seconds. That seems acceptable given the cap, but could you confirm it with a real BluOS device (or someone from the support issue) before we merge?
```

</details>

<details><summary>[server#7256 Clear a provider's cache after it is reconfigured](https://github.com/music-assistant/server/pull/7256) `L` `open maintainer point` · almost ready · needs maintainer attention</summary>

Trimmed version (about 30 production lines): a reconfigure unloads the instance, calls MusicController.clear_provider_cache (non-persistent cache except library snapshots, persisted recommendations, library listings), then reloads. Earlier requests (trim race guards, move cache knowledge out of the config controller) are done. CI green, merges cleanly. Only minors remain.

**Human reviews:** OzGav (Team): COMMENTED on 8d8614d. Open: [his wording suggestion](https://github.com/music-assistant/server/pull/7256#discussion_r4396047609) (comment should say why, not how). The author adopted it and replied, the comment on the current head now reads as a why-comment, but OzGav has not come back, so it waits on him (a Team member's point is only addressed when they accept it). No approval of the current head. No code change is needed from the author; no fix diff or session prompt is suggested.

**Spec:** no backlog item. Support issues: support#6878, support#6706.

**Feedback posted:** [review](https://github.com/music-assistant/server/pull/7256#pullrequestreview-5689555448).

**Team only:** Claude: 2 minor. (1) `controller.py` ~545: `exclude_category=CACHE_CATEGORY_PREV_LIBRARY_IDS` (1) is reused by other providers (audible, storytel, pandora) for their own data, so their category-1 entries survive a reconfigure; not a regression. (2) `clear_provider_cache` docstring second paragraph reads awkwardly. GPT: finding that a pending recommendation store task can write back after the delete: rejected (a tiny window, and the race guards were removed on request; stale data only until expiry). Sage: docstring minor, same as (2).

```
Minor: the `clear_provider_cache` docstring could read: "Persistent entries and the library snapshots used by the next sync are kept; the account's recommendations are removed."
```

</details>

<details><summary>[server#7279 Improve Listenbrainz_scrobble setup failure handling](https://github.com/music-assistant/server/pull/7279) `M` · almost ready · needs maintainer attention</summary>

Gives ListenBrainz scrobble setup translated, logged errors: `access_denied` for 401/403, `endpoint_not_found` for 404 and `connection_failed` for connection errors and timeouts. Only an explicit `valid: false` raises `InvalidToken`. Head 2531709 implements what OzGav proposed on the 401/403 thread; no findings.

**Human reviews:** OzGav (Team) commented on 2026-10-29T11:03Z with a middle-ground proposal for 401/403; the author agreed at 11:15Z and pushed the change. OzGav has not yet confirmed it, so the point counts as open (waiting on a maintainer); thread https://github.com/music-assistant/server/pull/7279#discussion_r4404134207. No changes requested, no approval.

**Spec:** no backlog item linked.

**Feedback posted:** a looks-good review on head 2531709 (waiting for a maintainer). The earlier review is [here](https://github.com/music-assistant/server/pull/7279#pullrequestreview-5687631184).

**For the team:** Claude: no findings. GPT: none. OHF-Sage: 2 minor, both rejected: other untranslated `SetupFailedError` paths are out of this PR's scope, and stripping a trailing `/1` from the Base URL is a new behavior nobody asked for.

Suggested fix: none needed; a maintainer confirms the open thread and approves.
</details>

<details><summary>[frontend#3047 Show the artwork alone, full screen, from the fullscreen player](https://github.com/music-assistant/frontend/pull/3047) `L` `open maintainer point` `behind main` · not ready yet · needs maintainer attention</summary>

Adds PlayerArtworkOnly.vue: clicking the cover in the fullscreen player opens a full-screen artwork-only view over a blurred, breathing backdrop with cross-fade on track change; Escape/click/Enter close it, focus is trapped and restored, covered player is inert and visualizer/timeline/lyrics loop are paused.
Code is clean, tested (11 tests), CI green, merges cleanly; before/after screenshots and template are in the PR body.
Blocking point is product direction: maintainer @stvncode (12:09Z) says it overlaps the existing dashboard/now-playing view (/now-playing, DashboardNowPlayingView.vue) and asked @MarvinSchenkel.
Author (18:39Z) proposed dropping this view in favour of a 'Now playing screen' entry in the fullscreen player's menu that opens /now-playing, and will close this PR either way pending a maintainer answer.
Waiting on maintainers (@MarvinSchenkel / @stvncode) to decide; no code change expected on this PR until then.

**Human reviews:** stvncode (Team, 12:09Z) questions whether the view should exist (overlaps the dashboard /now-playing view) and asked MarvinSchenkel to weigh in: **open**, waiting on a maintainer. culmat (author, 18:39Z) proposes dropping this PR for a menu entry opening /now-playing. seadowg (not Team): wake lock point addressed by removing the wake lock.

**Spec:** no backlog item linked.

**Feedback posted:** [review](https://github.com/music-assistant/frontend/pull/3047#pullrequestreview-5674009081).

**For the team:** Claude: 1 problem (the overlap with `/now-playing`, already raised by @stvncode), 2 minor (stacked wordy comments in `PlayerArtworkOnly.vue`). GPT: 1 minor (same comments) **confirmed**. OHF-Sage: 1 problem (the scoped `animation:` shorthand resets `animation-play-state`) **rejected**: Tailwind utilities are `!important` in this repo (`src/styles/style.css`), so the `group-[...]:[animation-play-state:paused]` utility wins.

Minor items, not posted (ready-to-post comments):

- `src/layouts/default/PlayerOSD/PlayerArtworkOnly.vue:23`

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Could the three stacked comments here be trimmed to one or two short lines next to the elements they describe? The one about clicking belongs with the root element, and 'a still backdrop says the music is too' is hard to follow.
```
- `src/layouts/default/PlayerOSD/PlayerFullscreen.vue:190`

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

The `v-if="!showArtworkOnly"` conditions already say what these comments say; could the comments above `VisualizerCanvas` and `PlayerTimeline` be dropped?
```


**Update 2026-10-29T10:45:26Z:** New comment by seadowg (10:25Z, not Team) asks @stvncode whether the /now-playing view is a 2.11 feature, since he cannot find a way to it in 2.10. Same head, no code change; still waits for a maintainer decision (MarvinSchenkel / stvncode) on the proposed menu entry. No new post.

</details>


<details><summary>[server#7242 Update Yandex Station provider to v1.7.9: Alice speech API commands and report-driven playback state](https://github.com/music-assistant/server/pull/7242) `XL` `behind dev` · almost ready · needs maintainer attention</summary>

**Author:** trudenboy · **Head:** `4c980cc` · **Run:** 2026-10-28T16:47Z · **Attention since:** 2026-10-28T05:45:00Z

**Summary**
Adds `yandex_station/say` and an opt-in `yandex_station/command` API, and moves playback state to what the Station reports with a `VoiceRecovery` state machine for resuming after Alice. Whole diff read, CI green, merges cleanly, no migration. No change since the last review (head 4c980cc). Open decisions for a maintainer: accept the size/complexity of the resume logic (14 review rounds of edge cases, mixed with the API feature), the `API_SCHEMA_VERSION` question, and sign-off on the `yandex_station/command` API.

**Human reviews:** No Team comments. Copilot's schema-bump point was declined by the author and needs a maintainer decision.
**Backlog/spec:** none linked.
**Feedback posted:** [review](https://github.com/music-assistant/server/pull/7242#pullrequestreview-5685535008) on the current head.

**Team only**
- Claude: 0 critical, 1 problem, 5 minor. problem KISS/scope: two state enums plus generation counters in `player.py`/`voice.py`, test sections named after review rounds → maintainer decision, not posted again.
- GPT: ok. problem `player.py:499` every play_media treated as part of the running resume → rejected (not verified as reachable in normal use).
- OHF-Sage: ok. problem no `API_SCHEMA_VERSION` bump → already raised by Copilot, author declined, maintainer decision. problem mixed scope → same as Claude's. problem `_unmute_station_for_alice` catches `Exception` at debug level → rejected (best-effort unmute, logged).
- Minor, not posted: file-wide mypy disable in `tests/providers/yandex_station/test_player_state.py:10-13`; round-numbered test section headers; multi-line docstrings on private helpers; duplicated debug line `glagol.py:191`; unrelated `protobuf.py:70` exception narrowing.

</details>

<details><summary>[server#7200 [Backport to stable] 2.10.9](https://github.com/music-assistant/server/pull/7200) `XL` `automated backport` · almost ready · needs maintainer attention</summary>

**Author:** github-actions[bot] · **Head:** `d9ae8ba` · **Run:** 2026-10-28T22:44Z · **Attention since:** 2026-10-28T16:47:25Z

**Summary**
Automated 2.10.9 backport, now 13 dev commits (new: #7270 and #7221, both match their dev originals line for line). Nothing new beyond the open question on #7181 (Sendspin auto-pair through Home Assistant), a `new-feature` in a patch release; already raised in the review on the previous head, so no new post. CI has not run (`Test` workflow awaits maintainer approval).

**Human reviews:** none.
**Backlog/spec:** none linked.
**Feedback posted:** [review](https://github.com/music-assistant/server/pull/7200#pullrequestreview-5686504109) on the current head.

**Team only**
- Claude: 0 critical, 1 problem, 2 minor. problem #7181 is a feature in a stable backport; minor: an existing Sendspin live-source test was rewritten to the intended #7160 behaviour (not a hidden regression), worth a release note.
- GPT: ok, no findings. OHF-Sage: ok. problem #7181 is a feature, not a bugfix → confirmed (same as Claude). problem `hass_auto_pair.py:77` couples providers directly → rejected (pre-existing design from the dev PR, unchanged by the backport).


**Update 2026-10-29T10:45:26Z:** New head 0c41c49 adds 7 more cherry-picks (#7252, #7253, #7254, #7269, #7275, #7284, #7156), each with the same files and line counts as its dev original; 20 commits, matching the PR body. Test workflow still awaits maintainer approval, no CI on any head. The #7181 (new-feature in a patch release) question is still unanswered. No new post.

</details>

<details><summary>[models#451 Add bookmarks for audiobooks and podcast episodes](https://github.com/music-assistant/models/pull/451) `S` · almost ready · waiting for author</summary>

Adds `MediaItemBookmark`, `BookmarksUpdate` with the `BOOKMARKS_UPDATED` event and four bookmark provider features, with round-trip tests. Follows the `FavoriteUpdate` pattern. CI green, merges cleanly. Companion to server#7292 (draft); ready for a maintainer to merge alongside it.

**Human reviews:** none. No open points.

**Feedback posted:** [looks-good review](https://github.com/music-assistant/models/pull/451#pullrequestreview-5693867045).

**Per model (team only):**
- Claude: no findings.
- GPT: no findings.
- OHF-Sage: problem on `bookmarks_update.py:20` (payload repeats the identity already in the uri) **rejected**: `FavoriteUpdate` does the same (uri, media_type, item_id plus user). Minor on `metadata.py:126` (`stored_by_music_assistant` is a server storage detail in the client API): plausible, not posted. Ready-to-post comment:
  ```
  Do clients need `stored_by_music_assistant`? If it's only for the server, consider keeping it server-side or omitting it from serialization.
  ```


**Update 2026-10-29T14:06Z:** Human reviews: MarvinSchenkel commented on the PR at 13:19Z (open, waits on the author): "Cant we just use the `data` property of `MassEvent` instead?" Head unchanged, nothing new to post.
</details>

<details><summary>[models#452 Add the artist to listening time results](https://github.com/music-assistant/models/pull/452) `S` · ready to merge · needs maintainer attention</summary>

Adds an optional `item: ItemMapping | None` to `ListeningTimeItem` (the artist when grouped by artist, `None` for a genre), so clients can tell same-named artists apart. Defaults to `None`, so older payloads still load; round-trip and old-payload tests added. CI green (the `Apply` label job is red, not a code check), merges cleanly. Companion to server#7283, which needs a models release and a pin bump after this. Backlog#21 is a generic umbrella issue, so the spec check is not applicable.

**Human reviews:** none. No open points.

**Feedback posted:** [looks-good review](https://github.com/music-assistant/models/pull/452#pullrequestreview-5695746777).

**Per model (team only):**
- Claude: no findings.
- Copilot: off (it reviewed anyway, approval recommended, no open issues).
- GPT: no findings.
- OHF-Sage: no findings.

</details>

<details><summary>[client#331 chore(main): release 1.7.1](https://github.com/music-assistant/client/pull/331) `S` `automated release` · ready to merge · needs maintainer attention</summary>

**Author:** musicassistant-bot[bot] · **Head:** `7c44576` · **Run:** 2026-10-28T16:47Z · **Attention since:** 2026-10-28T16:47:25Z

**Summary**
Release-please PR: adds the 1.7.1 changelog entry (one fix, #330). Only CHANGELOG.md changes, as in the previous release PR; the patch bump is right. CI green, merges cleanly. Ready for a maintainer to merge (publishes a draft release). Release PRs are not auto-approved.

**Human reviews:** none.
**Backlog/spec:** none linked.
**Feedback posted:** [review](https://github.com/music-assistant/client/pull/331#pullrequestreview-5686504521) on the current head.

**Team only**
- Claude: no findings (minor, not part of the PR: `.release-please-manifest.json` still says 1.0.0, no effect).
- GPT: ok, no findings. OHF-Sage: ok, no findings.

</details>

<details><summary>[frontend#2526 Add statistics and charts to discover page](https://github.com/music-assistant/frontend/pull/2526) `XL` `spec 1/1` · ready to merge · needs maintainer attention</summary>

**Update 2026-10-29T15:10Z:** head `eb966e3` (stvncode removed the client-side gap filling and name matching in favour of server#7282 / server#7283, both merged). All earlier requested changes verified fixed; nothing new to request. Feedback on this head was already posted by the responder at 14:45Z. Spec: backlog#21 met for the PR's scope (dynamic playlists and recommendation n/a). GPT: 'top artist share shows 0% if only plays-over-time fails' → minor (independent section failure, low impact), private `sendStatisticsCommand` above public methods (`plugins/api/index.ts:2024`) → confirmed, minor. OHF-Sage: genre 'other' share capped at 500 genres → rejected (accepted in the earlier round), `groupLongHistoryByYear` client-side → minor. Minor, not posted: unused `ChartLegendContent.vue`, dead commented code in `ChartTooltipContent.vue`, unrelated `MediaType` import removal in `useItemsListing.ts`; question for maintainers: statistics row visible by default; `MIN_SERVER_SCHEMA_VERSION` stays 96 while the data needs schema 100.


**Update 2026-10-28T17:47Z:** new head 2f1f8d1 (largely rewritten by stvncode, standards followed). Average fix addressed; server-boundary point still open on the earlier review and now answered by server#7283. Minor: donut share mixes counts, Discover row visible by default, unused `ChartLegendContent.vue`, no current mobile screenshots. Needs a second maintainer approval.


**Author:** dmoo500 · **Head:** `4233659` · **Run:** 2026-10-28T16:47Z · **Attention since:** 2026-10-28T16:47:25Z

**Summary**
Adds the `/statistics` page with a period picker, a Discover statistics row and a menu entry, built on shadcn/Unovis charts (largely rebuilt by stvncode on 2026-10-28). All 49 files read (lockfile skipped), CI green, merges cleanly. Two requested changes posted: the per-day average divides by the number of calendar buckets (8 for 7 days), and name-matching/gap-filling logic belongs on the server. For maintainers: whether `MIN_SERVER_SCHEMA_VERSION` (96) needs raising, since the statistics commands exist only on dev.

**Human reviews:** stvncode (Team): earlier points (removed Vuetify tokens, conflicts, Chart.js) addressed by his own rebuild; his 5 inline replies are fixes. No Team approval yet, no open human points.
**Backlog/spec:** [backlog#21](https://github.com/music-assistant/backlog/issues/21): 'insights in play history' met; 'basis for dynamic playlists' and 'use for recommendation' not applicable to this frontend PR; contributor RFC items (listening-time graph partly met, play history timeline not built) are not approved spec, follow-up.
**Feedback posted:** [review](https://github.com/music-assistant/frontend/pull/2526#pullrequestreview-5686504228) on the current head.

**Team only**
- Claude: 0 critical, 2 problems, ~8 minor. problem `statistics_time_series.ts:145` average = total / points.length (confirmed in code); problem server-boundary: `findByName` (`statistics_rankings.ts:74`) and client-side gap filling (confirmed against frontend CLAUDE.md).
- GPT: ok. problem average understated → confirmed (posted). minor private `sendStatisticsCommand` above public methods (`plugins/api/index.ts:2024`) → confirmed, not posted.
- OHF-Sage: ok. problems artist name matching and client-side series filling → confirmed (posted, as the 'Server boundary' rule). minor repeated chart config, `active` constant ref, unrelated `MediaType` import removal → confirmed, not posted.
- Minor, not posted: `formatHour` docstring says 9 PM but output is `09:00 PM`; unused `ChartLegendContent.vue`; commented-out code in `ChartTooltipContent.vue`; `StatisticsMostPlayed.vue:23` custom `<ol>` with a dead `ma-scroll` class instead of EditorialShelf; `StatisticsTopArtistCard.vue:87-90` non-computed chartConfig; `StatisticsPlaysChart.vue:99` raw count in the screen-reader summary; 'All Time' casing in en.json.

</details>




<details><summary>[server#7257 Show each item once in recently played](https://github.com/music-assistant/server/pull/7257) `L` · almost ready · waiting for author</summary>

**Author:** GoatsAndMonkeys (CONTRIBUTOR) · **CI:** green (lint, test, pytest 1-3 success; auto-approve and others skipped) · **Head:** `5346fcc` · merges cleanly, behind dev by 3 commits (diverged), merges cleanly · **Attention since:** 2026-10-28T11:54:31Z

**Summary**
recently_played merges plays logged under a provider id into the library item they map to (LEFT JOIN on the unique provider mapping key, newest row per entry, one streamed cursor closed at limit). mark_item_unplayed clears plays under every alias and signals only the aliases it cleared. Code is the same as last run, with no confirmed critical or problem findings. Copilot is now on head with no open issues, the author has answered every thread, CI is green and the branch merges cleanly (3 behind dev). No maintainer approval yet.

**Since last run:** Head unchanged. At 11:41Z Copilot reviewed head 5346fcc: 'No open issues', and its high finding r4396366151 (private-source URI broadcast) is listed as resolved. At 11:54Z the author replied on r4396366151 (fixed in 5346fcc: signal only the links whose rows were deleted). Every Copilot thread now has an author reply, so OzGav's ask (reply to each thread and resolve) is addressed. Resolution state can't be checked over REST.

**Human reviews:** @OzGav COMMENTED on `1f31106`. **Open points:** no open points. **Addressed:** 2. **Backlog/spec:** none linked.
**Feedback posted:** none new this run (head unchanged; the earlier review on this head stands).

**Team only**
- Copilot: on head; None [CRITICAL] library id returned breaks mark unplayed for provider-only plays → confirmed earlier, fixed (mark_item_unplayed clears all aliases via _get_playlog_aliases; tests cover it); None [PROBLEM] repeated OFFSET queries are quadratic → confirmed earlier, fixed (single iter_rows_from_query cursor with aclosing); None [CRITICAL] unplayed broadcasts every mapped provider URI incl. private ones → confirmed earlier, fixed in 5346fcc (signals only aliases with rowcount > 0); Copilot marks it resolved; None Head overview: 'needs a closer look' re alias events losing user attribution, but no open issues → rejected: userid passed is unchanged from before (None only when no user is found, the existing all-users path),…
- GPT: ok; minor `music_assistant/controllers/music/controller.py:3824` Private _get_playlog_aliases has a multi-line docstring with :param: list →  ()
- Gemini: ok; minor `music_assistant/controllers/music/controller.py:3824` Same as GPT: private helper docstring should be one line →  ()
- Own review: 0 critical, 0 problem, 1 minor.
  - minor `music_assistant/controllers/music/controller.py:3824`: _get_playlog_aliases is private but has a multi-line docstring with a :param: list; a one-line docstring is enough.

Ready to post (minor, not posted):

```text
[!NOTE] (team to post if wanted) music_assistant/controllers/music/controller.py:3824
Minor: this is a private helper, so a one-line docstring is enough, without the `:param:` list.
```


**Update 2026-10-29T14:06Z:** Human reviews: MarvinSchenkel commented at 13:58Z (open, waits on the author): dedupe on the resolved key but return the newest row's own `item_id`/`provider`; revert `mark_item_unplayed` and drop `_get_playlog_aliases`; drop the four `mark_unplayed` tests and update `test_recently_played_merges_plays_of_one_library_item`. He confirms the JOIN plus streaming loop is the right approach. OzGav's earlier points were addressed. Head unchanged, nothing new to post.
</details>




<details><summary>[frontend#3066 Expose selected-player volume commands to the companion app](https://github.com/music-assistant/frontend/pull/3066) `M` `behind` · ready to merge · needs maintainer attention</summary>

**Update 2026-10-27T19:32Z:** re-reviewed head `6087e39`.

**Summary:** Exposes get/set/up/down volume for the selected player over the companion bridge (window.__COMPANION_VOLUME_COMMAND__), routing grouped players to the group-volume commands like PlayerBarVolumeControl. Logic and gating mirror the player bar; errors are returned to the desktop app via complete_applescript_volume. Both Copilot points on 73300e5 are fixed in 6087e39 and Copilot recommends approval on head. CI green, merges cleanly (1 behind main), no human reviews yet. Only minor style nits; ready to merge.

Size M (335+/10-), 6 files, whole diff read. Author teancom (team). Behind main by 1, merges cleanly. CI green on head. No lockfiles or skipped files. The isPlayerGrouped move into helpers/player_grouping.ts (re-exported from players.ts, still covered by tests/helpers/players.test.ts) is justified: companion.ts importing players.ts would close a cycle via web_player.ts -> companion.ts.

**Human reviews:** none.

**Copilot:** latest review on head 6087e39: "Approval recommended". Its two points from 73300e5 (route grouped writes through group commands; read group_volume for grouped players) are both fixed in code on head (the first is still listed as an unresolved thread but the code addresses it).

**Findings**

Claude (minor only):
- [src/plugins/companion.ts:50](https://github.com/music-assistant/frontend/blob/6087e398e6d4c580731c0152b0812ff4d5b37b47/src/plugins/companion.ts#L50): The window global repeats the "get" | "set" | "up" | "down" union inline; reuse the exported CompanionVolumeOperation type so the bridge contract has one definition.
- [src/plugins/companion.ts:349](https://github.com/music-assistant/frontend/blob/6087e398e6d4c580731c0152b0812ff4d5b37b47/src/plugins/companion.ts#L349): Four `value!` non-null assertions plus bare 0/100 bounds; narrowing with `typeof value !== "number"` and named MIN/MAX volume constants removes the assertions and the magic numbers (CLAUDE.md: no magic numbers).
- [src/plugins/companion.ts:376](https://github.com/music-assistant/frontend/blob/6087e398e6d4c580731c0152b0812ff4d5b37b47/src/plugins/companion.ts#L376): `get` makes a players/get round trip although api.players is kept live by server events and is what the player bar shows; reading the cached player would be simpler. Optional.
- [src/plugins/companion.ts:401](https://github.com/music-assistant/frontend/blob/6087e398e6d4c580731c0152b0812ff4d5b37b47/src/plugins/companion.ts#L401): The completion command is named complete_applescript_volume while the bridge is meant for MPRIS/Windows too; it is a cross-repo contract with the desktop app, so worth settling the name before it ships.

GPT (gpt-6.1-sol, head): no findings.

Gemini (gemini-4-argon, head):
- [src/plugins/api/index.ts:2494](https://github.com/music-assistant/frontend/blob/6087e398e6d4c580731c0152b0812ff4d5b37b47/src/plugins/api/index.ts#L2494) problem: optimistic group_volume update before the command resolves. **Rejected**: The optimistic update is pre-existing on main and kept on purpose (player bar slider); the server pushes the real value on the next player event, and the companion only calls it for the active player, which is always in api.players.

**Ready-to-post minor comments**

```
src/plugins/companion.ts:50 - Could this use the exported CompanionVolumeOperation type instead of repeating the union, so the bridge contract lives in one place?
```
```
src/plugins/companion.ts:349 - Narrowing with `typeof value !== "number"` would drop the four `value!` assertions, and named MIN/MAX volume constants would replace the bare 0 and 100.
```
```
src/plugins/companion.ts:376 - api.players is kept up to date by server events and is what the player bar shows, so reading it here would save a players/get round trip. Optional.
```
```
src/plugins/companion.ts:401 - The callback is named complete_applescript_volume, but this bridge is meant for MPRIS and Windows too. Since it's a contract with the desktop app, is a neutral name (e.g. complete_volume_command) worth settling now?
```

</details>



<details><summary>[server#7250 Fix Snapcast queue not advancing to the next track](https://github.com/music-assistant/server/pull/7250) `S` · ready to merge · needs maintainer attention</summary>

**Author:** MarvinSchenkel (maintainer) · **Head:** `ee3933a` · **Attention since:** 2026-10-27T17:29Z · +142/−27, 4 files · merges cleanly, not behind dev · CI green

**Summary**
Snapcast's flow-mode playback anchor came from property overrides that the player's change detection never noticed, so the queue never advanced. The anchor is now tracked `_attr_` state in `_process_snapcast_client_state`, and a delayed `_snap_on_stream_update` refreshes the players once the snapserver buffer has played out. The music anchor is kept during a native announcement. Tests added, none changed.

**Human reviews:** none. **Backlog/spec:** none linked. **Feedback posted:** [review](https://github.com/music-assistant/server/pull/7250#pullrequestreview-5671686629), no requested changes.

**For the team only**
- Claude: 0 critical, 0 problem, 1 minor. Copilot (head): approval recommended, no open issues. GPT: no findings.
- Minor, `snapcast/ma_stream.py` ~L428 (`_wait_stream_idle` finally): after the stream ends the anchor is not republished until the next start; negligible since the player is idle. Optional: call `self._snap_on_stream_update()` after resetting `_streaming_started_at`.
```
Optional nit: after `_streaming_started_at = None` in `_wait_stream_idle`, consider calling `self._snap_on_stream_update()` so the published anchor is cleared right away.
```
</details>

<details><summary>[server#7249 Fix disconnected players showing as available and playing](https://github.com/music-assistant/server/pull/7249) `S` · ready to merge · needs maintainer attention</summary>

**Author:** MarvinSchenkel (maintainer) · **Head:** `a1d0262` · **Attention since:** 2026-10-27T17:31Z · +40/−1, 4 files · merges cleanly, not behind dev · CI green

**Summary**
A debounced `update_state` could republish an unregistered player as available and playing. `signal_player_state_update` now returns when the player is no longer the registered instance, and `_handle_stop` raises `PlayerUnavailableError` instead of a bare KeyError for a removed queue. One regression test per fix.

**Human reviews:** none. **Backlog/spec:** none linked (support#6581 mentioned as related, closed). **Feedback posted:** [review](https://github.com/music-assistant/server/pull/7249#pullrequestreview-5671686969), no requested changes.

**For the team only**
- Claude: no findings. Copilot (head): approval recommended. GPT: no findings. Not auto-approvable: core controllers, maintainer-authored.
</details>


<details><summary>[server#7247 Keep genres a provider adds after import when the genre scan runs](https://github.com/music-assistant/server/pull/7247) `S` · almost ready · waiting for author</summary>

**Author:** GoatsAndMonkeys (first-time contributor) · **Head:** `b18f46b` · +116/−3, 3 files · merges cleanly, 3 behind dev · CI green

**Summary**
Fixes support#6883. Reworked per OzGav: `sync_media_item_genres` returns the names it linked and unlinked and `_sync_item_genres` applies both to `metadata.genres` through `replace_metadata` (fires `MEDIA_ITEM_UPDATED`); the fast path is unchanged and the podcast fix is split out. 4 new tests. Open: a provider's sync now also removes genres that came from online enrichment or from another provider mapping, and that persists.

**Human reviews:** OzGav commented (4 points, all addressed in this head). Open: the author's question on removing genres of other origin ([comment](https://github.com/music-assistant/server/pull/7247#issuecomment-6448258430)), waiting on a maintainer. No approval. **Backlog/spec:** none. **Feedback posted:** [review](https://github.com/music-assistant/server/pull/7247#pullrequestreview-5671688169), 1 requested change. Copilot requested on the new head.

**For the team only**
- Claude: 1 problem, 2 minor. Copilot: no review on this head yet (earlier CRITICAL thread seems addressed). GPT: 1 problem, [`genres.py` L1251](https://github.com/music-assistant/server/blob/b18f46b03a141f8db469256ed98fefddb2beecbe/music_assistant/controllers/music/media/genres.py#L1251): two tags mapping to one genre only report one alias as removed. Rejected as a problem (narrow case), noted as minor.
- Problem: [`music_provider.py` L1407-1423](https://github.com/music-assistant/server/blob/b18f46b03a141f8db469256ed98fefddb2beecbe/music_assistant/models/music_provider.py#L1407-L1423) removal provenance (posted).
- Minor: `genres.py` L1248 uses `.lower()` while `music_provider.py` L2105 `_genre_key` mimics SQLite's ASCII `LOWER(TRIM())`; use one helper. Minor: `get_library_item` loads the whole item only to read `metadata.genres`.
```
Small consistency nit: `kept` in genres.py compares with `.lower()` while `_genre_key` in music_provider.py mimics SQLite's ASCII-only LOWER(TRIM()). One shared helper would keep the two in step for non-ASCII names.
```
**Suggested fix:** apply `removed` only when the item has a single provider mapping and no enrichment genres; the cleaner long-term fix is a provider-instance column on the genre mapping, which needs a migration (ask a maintainer).
```
Repo: music-assistant/server, PR #7247, branch of GoatsAndMonkeys. In music_provider.py _sync_item_genres (L1407-1423) the removal half deletes genres that this provider did not report, including genres merged by online enrichment or reported by another provider mapping. Limit the removal to links that came from this provider, or skip removal when the item has several mappings or enriched genres, and add a test for an item with genres from two providers. Run pytest tests/controllers/music and pre-commit run --all-files.
```
</details>

<details><summary>[server#7263 Fix NetEase Cloud Music bitrate unit (bps to kbps)](https://github.com/music-assistant/server/pull/7263) `S` · almost ready · needs maintainer attention</summary>

**Author:** lcisconl (FIRST_TIME_CONTRIBUTOR) · **CI:** lint, test, pytest, provider-scope green on head. Earlier 'PR Labels' and 'PR Checks' failures (08:03/08:17Z) were from previous PR-body edits; later reruns… · **Head:** `b8791ec` · merges cleanly, 7 commits behind dev (merges cleanly) · **Attention since:** 2026-10-28T12:12:25Z

**Summary**
One-line fix: NetEase provider overwrote audio_format.bit_rate with the raw bps `br` after AudioFormat's own bps->kbps conversion; it now applies the same >10000 rule. Provider-only, merges cleanly (7 commits behind dev), lint/test green. Only gap: no provider-level test (Copilot, confirmed). New since last run: @OzGav pinged codeowner @xiasi0 at 12:12Z; next move is the codeowner's/maintainers'. Question for maintainers: is the missing test worth blocking a 2-line fix, or merge after codeowner ack?

**Since last run:** Head unchanged. Only new activity: maintainer @OzGav posted an issue comment at 12:12Z that just pings '@xiasi0' (the NetEase provider codeowner per manifest.json), presumably asking for the codeowner's input. No new reviews, inline comments or commits.

**Human reviews:** @OzGav COMMENTED (issue comment, ping to codeowner @xiasi0) on `b8791ec`. **Open points:** [OzGav](https://github.com/music-assistant/server/pull/7263#issuecomment-6468655939) waiting on xiasi0 (provider codeowner): Maintainer pinged NetEase codeowner @xiasi0, presumably for review/ack; no reply yet.. **Addressed:** 0. **Backlog/spec:** none linked.
**Feedback posted:** none new this run (head unchanged; the earlier review on this head stands).

**Team only**
- Copilot: on head; medium Add provider-level regression test mocking /song/url/v1 asserting 3351266->3351 and 320 unchanged → confirmed; low Reword/consolidate PR description, drop Validation section → rejected
- GPT: ok
- Gemini: ok; minor (Gemini: problem) `music_assistant/providers/neteasecloudmusic/__init__.py:1954` Duplicates AudioFormat.__post_init__ >10000 conversion; pass br into the AudioFormat constructor instead → confirmed (Valid simplification (models audio_format.py:40-42 does the same conversion), but the PR's fix is behaviourally…)
- Own review: 0 critical, 1 problem, 1 minor.
  - problem `music_assistant/providers/neteasecloudmusic/__init__.py:1954`: No test covering the stream-details bitrate conversion; existing NetEase tests do not exercise get_stream_details. (already raised by Copilot https://github.com/music-assistant/server/pull/7263#discussion_r4398465855)
  - minor `music_assistant/providers/neteasecloudmusic/__init__.py:1954`: Conversion rule duplicated from AudioFormat.__post_init__; passing br into the constructor would reuse it. (already raised by Gemini (same finding))

Ready to post (minor, not posted):

```text
[!NOTE] (team to post if wanted) music_assistant/providers/neteasecloudmusic/__init__.py:1954
Minor: `AudioFormat.__post_init__` already converts values above 10000 from bps to kbps. Passing the stream `br` into the `AudioFormat(...)` call above (e.g. `bit_rate=_to_positive_int(stream_info.get("br")) or inferred_format.bit_rate`) would reuse that instead of repeating the rule here.
```

Suggested fix:

```diff
Add tests/providers/neteasecloudmusic/test_stream_details.py: using the existing conftest provider fixture, patch the provider's API call for /song/url/v1 to return [{"url": "https://example/x.flac?expire=...", "br": 3351266, "type": "flac", ...}] and assert (await provider.get_stream_details(item_id)).audio_format.bit_rate == 3351; repeat with br=320 -> 320.
```

Prompt for a new Claude Code session:

```text
In /home/user/server on the PR #7263 branch, add a pytest test file tests/providers/neteasecloudmusic/test_stream_details.py. Read tests/providers/neteasecloudmusic/conftest.py and an existing test (e.g. test_library_tracks.py) to reuse the provider fixture and the way API calls are mocked. Mock the /song/url/v1 response used by _get_track_stream_details in music_assistant/providers/neteasecloudmusic/__init__.py (around line 1900-1980) so one stream entry has br=3351266 and assert get_stream_details returns StreamDetails.audio_format.bit_rate == 3351; parametrize a second case with br=320 expecting 320. Also mock any detail/quality lookups the method needs. Run pytest tests/providers/neteasecloudmusic and pre-commit run --all-files. Do not change provider code.
```


**Update 2026-10-29T10:45:26Z:** codeowner @xiasi0 replied (10:45Z): verified locally with a real NetEase account (128000 bps becomes 128 kbps). He also says the Copilot items still stand: add the provider-level regression test (bps conversion and kbps preserved) and update the PR description. Same head, no new commits. OzGav has not come back, so his point stays open; next move is the author (test, description) and OzGav.

</details>

<details><summary>[frontend#2926 Merge thumbs view compact into thumbs view](https://github.com/music-assistant/frontend/pull/2926) `L` `open maintainer point` · almost ready · waiting for author</summary>

**Update 2026-10-28 (run 14:46Z):** New head 2a547d5 (merge of main for the new library header; slider and eye now in the sort menu). Clean merge, 0 behind, CI green (Copilot's own check errored). Review posted (https://github.com/music-assistant/frontend/pull/2926#pullrequestreview-5684725825), nothing requested. Earlier point (before screenshot) fixed. Open Team points: stvncode's two threads (hidden action button on small cards, stale view-mode menu; both answered by the author, stvncode has not come back) and marcelveldt's compact-mode question. Minor: `ItemsListing.vue:1981` repeats the literal instead of `LEGACY_COMPACT_VIEW_MODE`; `GridSizeSlider.vue:49` wrapper span always carries the aria-label (use `:aria-label="actionsFit ? undefined : actionsLabel"`). GPT's menu-snapshot problem rejected: ItemsListing's toolbar uses `enforce-overflow-menu`, so the live dropdown is rendered (already raised by stvncode, author could not reproduce); Gemini clean.

**Update 2026-10-27T19:32Z:** re-reviewed head `6f718e1`.

**Summary.** Merges the compact thumbs view into the thumbs view: cover-size slider plus an eye toggle (saved per listing) for the heart and menu buttons, disabled with a tooltip when the covers are too small. Saved `panel_compact` listings and the genres default migrate to thumbs with the buttons hidden; genre sections persist that on the first view change. Listing preference writes now merge at write time. Merges cleanly (1 behind main), CI green, `vue-tsc` and the touched test files (132 tests) pass locally. Copilot on head: approval recommended, no open issues.

**Human reviews**
- @stvncode, [keyboard loses item actions at small sizes](https://github.com/music-assistant/frontend/pull/2926#discussion_r4204092672): addressed (author: same as the old compact view; no follow-up).
- @stvncode, [desktop view-mode menu goes stale](https://github.com/music-assistant/frontend/pull/2926#discussion_r4204103590): addressed. Verified: `ItemsListing` passes `enforce-overflow-menu`, so the view-mode item always renders in Toolbar's live dropdown, not the snapshotting `ItemContextMenu`.
- @marcelveldt / remon1496 (issue comments), keep hiding buttons on large covers: addressed by the eye toggle (103fd854).
- Open: no "before" screenshot in the description (frontend CLAUDE.md). Already raised by Bot-MArley (2026-10-22 and on this head).

**Findings**
- Claude: 0 critical, 0 problem, 2 minor
  - minor [src/components/ItemsListing.vue:1785](https://github.com/music-assistant/frontend/blob/6f718e1a4a8b814608533e5424fa5032c3a5c8d8/src/components/ItemsListing.vue#L1785): literal `"panel_compact"` while `LEGACY_COMPACT_VIEW_MODE` exists.
  - minor [src/components/ItemsListing.vue:864](https://github.com/music-assistant/frontend/blob/6f718e1a4a8b814608533e5424fa5032c3a5c8d8/src/components/ItemsListing.vue#L864): the comment says the desktop menu snapshots its items, but this listing always uses the live dropdown (`enforce-overflow-menu`). The `reactive` wrapper is harmless, but the comment misleads.
- GPT: 1 problem, rejected. ItemsListing.vue:1718 stale desktop context menu: the view-mode item is `overflowAllowed` and the Toolbar is `enforce-overflow-menu`, so it never goes through `ItemContextMenu`'s snapshot (and @stvncode already raised it).
- Gemini: no findings.
- Copilot: no open issues on head.

Ready-to-post minor comments:
```
ItemsListing.vue:1785: `LEGACY_COMPACT_VIEW_MODE` from `@/helpers/grid_size` already names this value. Use it here instead of the literal `"panel_compact"`.
```
```
ItemsListing.vue:864: this listing always renders its view-mode menu in the Toolbar dropdown (`enforce-overflow-menu`), so it isn't snapshotted here. Maybe reword it to say why the props object stays the same (so the open menu keeps updating)?
```

**Fix (almost ready).** The only blocker is the before screenshot or video in the PR description. Optional code polish:
```diff
--- a/src/components/ItemsListing.vue
+++ b/src/components/ItemsListing.vue
@@
 import {
   GRID_SIZE_DEFAULT,
   gridColumns,
   defaultShowActions,
+  LEGACY_COMPACT_VIEW_MODE,
   normalizeGridSize,
   PANEL_ACTIONS_MIN_WIDTH,
 } from "@/helpers/grid_size";
@@
     viewMode.value =
-      prefs.viewMode === "panel_compact" ? "panel" : prefs.viewMode;
+      prefs.viewMode === LEGACY_COMPACT_VIEW_MODE ? "panel" : prefs.viewMode;
```

Prompt for a new Claude Code session:
```
In music-assistant/frontend, check out the branch of PR #2926 (merge-thumbs-views). In src/components/ItemsListing.vue, import LEGACY_COMPACT_VIEW_MODE from "@/helpers/grid_size" and use it instead of the literal "panel_compact" in restoreSettings. Reword the comment above `gridControlProps` ("The desktop menu snapshots its items...") to say the stable reactive object keeps an open menu's slider props live. Run pnpm exec vue-tsc --noEmit, pnpm lint:check and pnpm test:run, then commit. Separately, remind the author to add a "before" screenshot or video of the old compact thumbs view to the PR description.
```

</details>



<details><summary>[server#6368 Add support for Jellyfin Quick Connect](https://github.com/music-assistant/server/pull/6368) `L` `draft` `behind dev` · almost ready · waiting for author</summary>

**Update 2026-10-27T22:32Z:** first review (out of draft), head `bcf644a`.

**Summary.** Adds Quick Connect sign-in to the Jellyfin provider next to username/password. The access token, user id and device id are stored in setup data (new optional keys, existing password installs unchanged, no migration needed). Size L (+429/-17, 8 files, about 200 lines tests), merges cleanly, 21 commits behind dev, CI green. Copilot reviewed the head ("needs a closer look"); two of its threads are fixed in code but unresolved on GitHub, one (saved token never validated) is still open. No backlog item linked; companion frontend#2710 (copy button) is open.

**Human reviews.** OzGav's points (constants split into #7177, checklist, scope) are all addressed; Marvin's "any update?" was answered by marking the PR ready. No approvals.

**Feedback posted:** [review](https://github.com/music-assistant/server/pull/6368#pullrequestreview-5675395560) with 3 requested changes.

**Findings**

Claude
- problem: a saved token is never used at startup, a revoked token loads a failing provider instead of `LoginFailed` ([__init__.py:215](https://github.com/music-assistant/server/blob/bcf644aaa4580096ea2476cb6383d59e5e618412/music_assistant/providers/jellyfin/__init__.py#L215)). Also raised by Copilot, GPT and Gemini (confirmed).
- problem: `JellyfinConnection` overrides aiojellyfin's private `_build_url` and rewrites `authenticate_by_name`, switching stream URLs from `api_key` to `ApiKey` for every user; not needed for Quick Connect ([__init__.py:95](https://github.com/music-assistant/server/blob/bcf644aaa4580096ea2476cb6383d59e5e618412/music_assistant/providers/jellyfin/__init__.py#L95)). Gemini confirmed.
- problem (posted as requested change 3): `errors = {"base": err.translation_key or str(err)}` drops the translation owner and args ([setup_flow.py:137](https://github.com/music-assistant/server/blob/bcf644aaa4580096ea2476cb6383d59e5e618412/music_assistant/providers/jellyfin/setup_flow.py#L137)). Gemini confirmed.
- minor, not posted: two unrelated auth-manager tests renamed (`tests/test_webserver_auth.py:243`, `:356`); also GPT, confirmed.
```
These two renames in test_webserver_auth.py aren't related to Jellyfin Quick Connect, please revert them.
```
- minor, not posted: raw aiohttp/KeyError text shown as the form error ([setup_flow.py:124](https://github.com/music-assistant/server/blob/bcf644aaa4580096ea2476cb6383d59e5e618412/music_assistant/providers/jellyfin/setup_flow.py#L124)); on reconfigure the sign-in method always defaults to password even for Quick Connect setups ([setup_flow.py:53](https://github.com/music-assistant/server/blob/bcf644aaa4580096ea2476cb6383d59e5e618412/music_assistant/providers/jellyfin/setup_flow.py#L53)).

GPT: 2 findings, confirmed (token validation, test renames). Gemini: 3 findings, all confirmed.

Suggested fix for finding 1:

```diff
                 self._client = JellyfinConnection(
                     session_config,
                     str(self.get_setup_value(CONF_USER_ID)),
                     str(access_token),
                 )
+                await self._client.get_media_folders()
```

```
Repo: music-assistant/server, PR #6368 (branch of afeldman1), Jellyfin provider.
Fix: in handle_async_init after building JellyfinConnection from a saved token, make one authenticated request (e.g. get_media_folders()) and raise LoginFailed on an auth error; drop or split the ApiKey/_build_url override; use errors = {"base": err} in setup_flow.py:137. Test: pytest tests/providers/jellyfin and tests/test_webserver_auth.py.
```

</details>

<details><summary>[server#7224 Raumfeld: start a flow at least 8 s before the end of its first track](https://github.com/music-assistant/server/pull/7224) `M` · almost ready · waiting for author</summary>

**Update 13:38Z:** head unchanged (5d4668d), review already posted. Copilot reviewed the head: approval recommended. GPT and Gemini only minor docstring nits (player.py:2211, test_player.py:2481), confirmed minor. Open Team point: OzGav's [comment](https://github.com/music-assistant/server/pull/7224#issuecomment-6457662907) that the fix belongs in core, unanswered by the author, so waiting for author. Also reads core-private `mass._tracked_timers`. Verdict almost ready (a Team point is open).


**Update 2026-10-28T01:32Z:** head unchanged. OzGav (maintainer) commented at 00:50Z that the fix is in the wrong layer: the provider skips `play_media()`, fakes PLAYING and drives `play_index()` itself, copying queue internals. This matches our open question; the author hasn't replied. Status stays needs maintainer attention, an open maintainer point.


**Update 2026-10-27T22:32Z:** re-reviewed head `5d4668d`. The only new commit merges dev: the conflict from #7216 is resolved (flow announcements and the earlier start both kept, `_drop_flow()` now called on the earlier-start path), it merges cleanly, is not behind dev, CI is green. Copilot's latest review covers `8224a23`, no open issues. GPT: 1 minor (multi-line docstrings on private helpers), confirmed. Gemini: 1 problem (clamp `seek_position` instead of restarting; rejected as a design alternative, the coupling question is already open and raised earlier) and the same docstring minor. Posted: [review](https://github.com/music-assistant/server/pull/7224#pullrequestreview-5675392278). Still open for a maintainer: the provider reads `mass._tracked_timers` and the `queue_play_index_*` task id (`player.py:2280`). New minor: `_start_flow_earlier` repeats the flow-URL parsing `_is_queue_flow()` already does (`player.py:2219`).


**Update 2026-10-27T19:32Z:** re-reviewed head `8224a23`.

**Summary.** Raumfeld provider: when a flow stream would start with less than 8 s of its first track left, `play_media` reports PLAYING and spawns a task that re-runs `play_index` for the same item at `duration - 8 s` (scaled by playback speed), so the zone doesn't drop and re-request the stream. Logic is sound after six Copilot rounds and CI is green, but the branch **no longer merges onto dev**: #7216 (flow track announcements, merged 2026-10-27 19:04Z) touches the same constants, `_changes_playback`, class attributes, `on_unload` and `play_media`. Needs a rebase; nothing else blocking.

**State.** Size M (+252/-1), 29 commits behind dev, merge conflict in `music_assistant/providers/raumfeld/player.py` and `tests/providers/raumfeld/test_player.py`. CI green on head. Copilot reviewed head `8224a23a`: no open issues ("needs a closer look" by a human). Bot-MArley already posted "looks good" on this head before the conflict appeared.

**Human reviews.** No maintainer reviews or comments. Only the author (@Simanias) replying to Copilot; all 6 Copilot threads were addressed in code (fa0afcab -> 8224a23a).

**Question for maintainers.** The skip guard in `_restart_flow` reads `self.mass._tracked_timers` (private) and hard-codes the queue controller's `queue_play_index_{queue_id}` task id. Copilot suggested tracking this at the queue level ([thread](https://github.com/music-assistant/server/pull/7224#discussion_r4385125906)); the author kept it in the provider to keep the PR small. Accept that, or ask for a small public helper on the queue controller?

**Findings**

Claude
- problem: merge conflict with dev after #7216 ([player.py:80](https://github.com/music-assistant/server/blob/8224a23ac2bf43e9dbec10919afd444cc86b640c/music_assistant/providers/raumfeld/player.py#L80), [player.py:164](https://github.com/music-assistant/server/blob/8224a23ac2bf43e9dbec10919afd444cc86b640c/music_assistant/providers/raumfeld/player.py#L164), [player.py:219](https://github.com/music-assistant/server/blob/8224a23ac2bf43e9dbec10919afd444cc86b640c/music_assistant/providers/raumfeld/player.py#L219), [player.py:345](https://github.com/music-assistant/server/blob/8224a23ac2bf43e9dbec10919afd444cc86b640c/music_assistant/providers/raumfeld/player.py#L345), [player.py:644](https://github.com/music-assistant/server/blob/8224a23ac2bf43e9dbec10919afd444cc86b640c/music_assistant/providers/raumfeld/player.py#L644), tests at [test_player.py:2142](https://github.com/music-assistant/server/blob/8224a23ac2bf43e9dbec10919afd444cc86b640c/tests/providers/raumfeld/test_player.py#L2142)). After rebase, `_start_flow_earlier` can reuse dev's `_is_queue_flow(url)` instead of re-parsing the url, and the early return should sit where the new announcement state (`_flow_url`, announce timer/task) is reset or left consistent.
- minor: provider couples to core internals (`mass._tracked_timers`, `queue_play_index_*` id) at [player.py:2043](https://github.com/music-assistant/server/blob/8224a23ac2bf43e9dbec10919afd444cc86b640c/music_assistant/providers/raumfeld/player.py#L2043) (see question above; related to Copilot thread).
- minor: private helpers `_start_flow_earlier` / `_restart_flow` / test `_flow_start` have multi-line docstrings with `:param:` lists ([player.py:1980](https://github.com/music-assistant/server/blob/8224a23ac2bf43e9dbec10919afd444cc86b640c/music_assistant/providers/raumfeld/player.py#L1980), [player.py:2030](https://github.com/music-assistant/server/blob/8224a23ac2bf43e9dbec10919afd444cc86b640c/music_assistant/providers/raumfeld/player.py#L2030), [test_player.py:2172](https://github.com/music-assistant/server/blob/8224a23ac2bf43e9dbec10919afd444cc86b640c/tests/providers/raumfeld/test_player.py#L2172)).
- minor: `_restart_flow` doesn't catch `ResourceBusyError`/`PlayerCommandFailed` like the provider's other background restarts ([player.py:2036](https://github.com/music-assistant/server/blob/8224a23ac2bf43e9dbec10919afd444cc86b640c/music_assistant/providers/raumfeld/player.py#L2036)); mass logs the task exception and the next poll corrects the faked PLAYING state, so low impact.

Copilot: none open on head (6 earlier threads all addressed).

GPT (ok)
- minor, private-method docstrings with param lists ([player.py:1981](https://github.com/music-assistant/server/blob/8224a23ac2bf43e9dbec10919afd444cc86b640c/music_assistant/providers/raumfeld/player.py#L1981)): **confirmed** (same as Claude minor).

Gemini (status failed: output not parsed; findings recovered from raw output)
- problem, stale `current_media` makes the queue briefly revert `current_item` before the restart ([player.py:2028](https://github.com/music-assistant/server/blob/8224a23ac2bf43e9dbec10919afd444cc86b640c/music_assistant/providers/raumfeld/player.py#L2028)): **rejected**: already raised by Copilot ([thread](https://github.com/music-assistant/server/pull/7224#discussion_r4376049509)) and handled by restarting by `queue_item_id`; at most a brief UI flicker while the lock is released.
- problem, coupling to `_tracked_timers` / hard-coded task id + no error handling in `_restart_flow` ([player.py:2047](https://github.com/music-assistant/server/blob/8224a23ac2bf43e9dbec10919afd444cc86b640c/music_assistant/providers/raumfeld/player.py#L2047)): **partly confirmed, as minor**: coupling is real but was discussed with Copilot and is a maintainer call; exceptions are logged by `mass.create_task` and polling corrects state.
- minor, private docstrings ([player.py:1980](https://github.com/music-assistant/server/blob/8224a23ac2bf43e9dbec10919afd444cc86b640c/music_assistant/providers/raumfeld/player.py#L1980)): **confirmed** (duplicate).
- minor, `_flow_start` test helper docstring ([test_player.py:2144](https://github.com/music-assistant/server/blob/8224a23ac2bf43e9dbec10919afd444cc86b640c/tests/providers/raumfeld/test_player.py#L2172)): **confirmed** (duplicate).

**Ready-to-post minor comments**

```
Small style nit: per the docstring rules, private helpers get a one-line docstring without a `:param:` list. Could `_start_flow_earlier`, `_restart_flow` and the `_flow_start` test helper be trimmed to one line each?
```

```
The skip check reads `self.mass._tracked_timers` and the queue controller's `queue_play_index_<queue>` task id directly. That works today, but it breaks silently if the queue controller renames that task. A small public helper on the player queues controller (e.g. "is a play_index pending for this queue") would keep the provider off core internals.
```

**Fix (after rebasing onto dev)**

```diff
     def _start_flow_earlier(self, media: PlayerMedia, url: str) -> bool:
-        """
-        Start a flow that would begin in the last seconds of a track a little earlier.
-
-        :param media: The media MA asked to play.
-        :param url: The stream url MA resolved for it.
-        :return: Whether the flow is started again from an earlier position instead.
-        """
-        # the url tells a flow stream apart, also one that crossfade forces with the
-        # room's own flow setting off: <base url>/flow/<session>/<queue id>/...
-        base_url = self.mass.streams.base_url
-        parts = url.removeprefix(f"{base_url}/").split("/") if url.startswith(base_url) else []
-        if not media.source_id or len(parts) < 3 or parts[0] != "flow":
+        """Restart a flow that would begin in the last seconds of a track a little earlier."""
+        # the url also tells apart a flow that crossfade forces with the room's flow setting off
+        if not media.source_id or not self._is_queue_flow(url):
             return False
```

**Prompt for a new Claude Code session**

```
In music-assistant/server, PR #7224 (branch of @Simanias, "Raumfeld: start a flow at least 8 s before the end of its first track", head 8224a23a) no longer merges onto dev: PR #7216 (Raumfeld flow-mode track announcements) changed the same parts of music_assistant/providers/raumfeld/player.py and tests/providers/raumfeld/test_player.py. Rebase the PR branch onto origin/dev and resolve the conflicts by keeping both features:
- keep dev's FLOW_ANNOUNCE_* constants and add FLOW_MIN_FIRST_TRACK next to them;
- in _changes_playback keep dev's announcement-task cancel and the PR's cancel of player._flow_restart;
- keep dev's _flow_url/_announced_* class attributes and add _flow_restart;
- in on_unload keep dev's cancel_timer/cancel_task and the PR's _flow_restart.cancel();
- in play_media call `if self._start_flow_earlier(media, url): return` right after resolve_stream_url, but make sure dev's announcement state is not left pointing at the previous flow (reset _flow_url/_announced_* and cancel the announce timer/task before returning, or place the check after that reset);
- in _start_flow_earlier reuse dev's self._is_queue_flow(url) instead of parsing the url again, if that keeps the existing tests passing;
- trim the docstrings of _start_flow_earlier, _restart_flow and the test helper _flow_start to one line (private helpers, no :param: lists);
- keep both sets of tests in tests/providers/raumfeld/test_player.py.
Then run `pytest tests/providers/raumfeld` and `pre-commit run --all-files`, and force-push the rebased branch.
```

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


<details><summary>[server#7228 fix(music): honor providers and media_types filters in URL-search interception](https://github.com/music-assistant/server/pull/7228) `S` `no GPT review` · almost ready · needs maintainer attention</summary>

**Update 2026-10-26 21:32Z:** no new head; the activity since the last run was my own review. Copilot's last review covers an older commit (`566fe01`), so a review of `73ed9bc` was requested (accepted).

**Update 2026-10-26 20:32Z:** new head `73ed9bc` resolves the scoped call against the requested instance (fixes Copilot's open critical). CI: **lint fails** on one mypy error (`tests/controllers/music/test_search.py:908-911`, `await_args` is Optional); [review](https://github.com/music-assistant/server/pull/7228#pullrequestreview-5658610438) posted with that one change and a suggestion block. Verdict moved to almost ready until lint is green. Not posted (judgement call for a maintainer): the instance is picked from `self.mass.providers` (unfiltered, `controller.py` ~3174-3184) instead of the user-visible `self.providers` with `prov.available`; not a regression. Minor: comments in `_search_shareable_url`/`search()`/test helper are long and one describes history, dead helper `_match_by_instance_or_domain` (test_search.py:819), PR body says 3 tests, there are 4. GPT: failed (401). Copilot has no review on this head yet.

**Earlier update 2026-10-26 19:32Z:** the author rewrote the PR (head `566fe01`): `media_types` and `providers` are now passed into `_search_shareable_url`, which resolves the URL only on the scoped call whose target matches the URL's provider and returns empty for excluded types, so the frontend's per-target search works. Three tests, CI green. [Review](https://github.com/music-assistant/server/pull/7228#pullrequestreview-5657910789) posted, no requested changes. Copilot review requested on the head. Minor only: the new comments are longer than needed. GPT: failed (401). The findings below are from the earlier head `0c1a3a7` and are fixed.

Stops a pasted shareable URL from appearing once per provider in the progressive search by skipping URL interception when `providers` is set, and masks URL-resolved items by `media_types`. First-time contributor (jgruber); merges cleanly onto dev; no stored data touched. Tests pass in CI, lint fails (mypy type args, ruff format, D213 in the new test docstrings).

**Human reviews:** none (only the pr-checks bot: title prefix and unticked pre-commit box, open). **Backlog/spec:** none linked; support#6869 is not readable by the bot.

**Feedback:** review prepared (COMMENT, 2 requested changes, 1 inline comment on `controller.py:684-701`) but the Post review run stayed queued and nothing landed: `post_failed`, retried next run. Copilot review requested on the head.

**Team only:**
- Claude, critical, `controller.py:684`: `providers is None` is never true for the frontend (`useProgressiveSearch.ts:294` calls `api.search(term, types, limit, [targetId])` per target), so URL resolution no longer works in the UI. Intercept when `providers is None` or the URL's provider is one of the requested providers.
- Claude, problem, `controller.py:686-701`: the `media_types` mask misses radio and is overbuilt; pass `media_types` to `_search_shareable_url` and return `SearchResults()` after `parse_uri` when the type isn't requested.
- Claude, problem: lint fails (mypy, ruff format, D213).
- Minor: long comments (`controller.py:679-691`), one line each is enough; scoped-providers test needs to change with the fix; title should describe the user-facing change.
- GPT: failed (401). Copilot: no review yet.

</details>




<details><summary>[frontend#3040 Add share link previews and shared playlist import](https://github.com/music-assistant/frontend/pull/3040) `XL` `behind` · almost ready · needs maintainer attention</summary>

**Update 2026-10-28T01:32Z:** GPT found nothing; Gemini's two minors are confirmed: `encodeSharedTrack` in `share_links.ts` is only used by its test, and some `share.*` translation keys are unused. Not posted. Verdict unchanged.


**Update 2026-10-27T19:32Z:** re-reviewed head `e118056`.

**Summary.** Adds a "Share link…" action to item, queue-item and fullscreen-player menus, a preview dialog (artwork card + approved provider links), a `/share?payload=` view that resolves single items or previews and imports shared playlists, and builtin placeholder handling for unresolved shared tracks. The whole diff (30 files, +2376/-31) was read. It merges cleanly with `main` (24 behind), and CI is green on the head. Copilot has no open points on the head. No code problems found, only minors. It **cannot merge before server#7172**, which is still a draft. Two maintainer decisions are pending: the overlap with #3035 (OzGav), and whether the frontend should keep its own copy of the server's share-format tables (raised earlier, the author declined).

**Human reviews**
- @OzGav (team): "Do we have a clash with #3035?" (https://github.com/music-assistant/frontend/pull/3040#issuecomment-6394973410). The author replied that the two overlap and suggested keeping one Share action in #3040 with the extra entry points. OzGav has not come back. Formally addressed, but the product decision is still open (#3035 is still open).
- Earlier Bot-MArley points are all addressed, except that the unused `share.playlist_tracks` key was meant to be dropped and is still in `en.json`. The server-format duplication point was declined by the author and left for the maintainers.

**Findings**
- Claude: 0 critical, 0 problem, 6 minor
  - minor [`src/helpers/share_links.ts:99`](https://github.com/music-assistant/frontend/blob/e118056ae6690101608a97f8913b5ef97e1c02ef/src/helpers/share_links.ts#L99): `encodeSharedTrack` is exported but only used by its test (dead code).
  - minor [`src/translations/en.json:2291`](https://github.com/music-assistant/frontend/blob/e118056ae6690101608a97f8913b5ef97e1c02ef/src/translations/en.json#L2291): unused keys `share.link_copy` and `share.show_track`; `share.playlist_tracks` ([L2298](https://github.com/music-assistant/frontend/blob/e118056ae6690101608a97f8913b5ef97e1c02ef/src/translations/en.json#L2298)) is also still unused (already raised by Bot-MArley, https://github.com/music-assistant/frontend/pull/3040#discussion_r4389423764).
  - minor [`src/composables/useShareLinkPreviewMenuItem.ts:30`](https://github.com/music-assistant/frontend/blob/e118056ae6690101608a97f8913b5ef97e1c02ef/src/composables/useShareLinkPreviewMenuItem.ts#L30): not a composable (no reactive state, called from a helper). `item.uri === uri` compares the value it was just copied from, so it is always true. It could be a plain function in `src/helpers/`.
  - minor [`src/helpers/share_links.ts:9-58`](https://github.com/music-assistant/frontend/blob/e118056ae6690101608a97f8913b5ef97e1c02ef/src/helpers/share_links.ts#L9-L58): `PROVIDER_HOSTS`/`PROVIDER_BASE_URLS` and `ARTWORK_HOST_SUFFIXES`/`ARTWORK_SUFFIXES` each list the same hosts twice. One table could be derived from the other, as the server's `links.py` does.
  - minor [`src/layouts/default/ItemContextMenu.vue:695`](https://github.com/music-assistant/frontend/blob/e118056ae6690101608a97f8913b5ef97e1c02ef/src/layouts/default/ItemContextMenu.vue#L695): an owned MA playlist now shows "Share playlist" (access dialog, L1355) and "Share link…" next to each other, both with the `Share2` icon. That is easy to confuse, and different wording or a different icon would help.
  - minor [`src/views/ShareView.vue:252`](https://github.com/music-assistant/frontend/blob/e118056ae6690101608a97f8913b5ef97e1c02ef/src/views/ShareView.vue#L252): an import failure always shows the generic `share.import_failed`, while the server returns translated reasons (empty playlist, invalid payload). `ShareLinkDialog` already shows `ApiCommandError.details`.
- Copilot: covers the head (e118056a) and has no open points. Its earlier points (landing-page handoff, suppressGlobalError, stale resolution and import races, CSS-quote artwork, plugin gating, search race) are all addressed.
- GPT: ok, no findings.
- Gemini: 2 minor, both confirmed and the same as Claude's (unused `encodeSharedTrack`; unused i18n keys).

**Ready-to-post minor comments**
```
`encodeSharedTrack` isn't used outside its test; the server builds the per-track payloads. Could you drop it and its test?
```
```
`share.link_copy`, `share.show_track` and `share.playlist_tracks` aren't referenced anywhere; please remove them from `en.json`.
```
```
`useShareLinkPreviewMenuItem` has no reactive state and is called from a helper, so it reads better as a plain function in `src/helpers/`. The `item.uri === uri` check compares the value with its own copy and can go.
```
```
For an owned playlist the menu now has both "Share playlist" and "Share link…" with the same icon. Maybe give the new entry a distinct label or icon so the two aren't confused.
```

**Next step:** wait for server#7172 to leave draft and merge. A maintainer then needs to decide on #3035 and on the format-table duplication, and the branch needs a rebase.

**Suggested cleanup (minors only, optional)**
```diff
--- a/src/translations/en.json
+++ b/src/translations/en.json
@@
-        "link_copy": "Copy share link",
@@
-        "playlist_tracks": "{count} tracks",
-        "show_track": "Show {0}",
--- a/src/helpers/share_links.ts
+++ b/src/helpers/share_links.ts
@@
-export function encodeSharedTrack(track: SharedTrack): string {
-  ...
-}
--- a/src/composables/useShareLinkPreviewMenuItem.ts
+++ b/src/composables/useShareLinkPreviewMenuItem.ts
@@
-    typeof item.uri === "string" &&
-    item.uri === uri;
+    typeof uri === "string";
```

**Prompt for a new Claude Code session**
```
In music-assistant/frontend PR #3040 (branch feat/share-links, fork dmoo500/music-assistant-frontend), make these cleanups and nothing else:
1. Remove the unused translation keys share.link_copy, share.playlist_tracks and share.show_track from src/translations/en.json (only en.json).
2. Remove the unused export encodeSharedTrack from src/helpers/share_links.ts and its describe block in src/helpers/share_links.test.ts.
3. In src/composables/useShareLinkPreviewMenuItem.ts, drop the always-true `item.uri === uri` comparison (check `typeof uri === "string"` instead).
Then run `pnpm exec vue-tsc --noEmit`, `pnpm lint:check` and `pnpm test:run`, and commit with the message "Remove unused share helpers and strings".
```
</details>


<details><summary>[server#7172 Add provider-independent share links and playlist previews](https://github.com/music-assistant/server/pull/7172) `XL` `behind dev` `open maintainer point` · almost ready · waiting for author</summary>

**Update 2026-10-28T04:50Z:** Head `8bada73` (only adds 44 lines of tests: `generate_share_link` happy path and default base URL, plus `http://`, lookalike-host and userinfo negatives for `is_valid_provider_link`, which is what the earlier review asked for). CI green, 67 commits behind dev, merges cleanly. Copilot reviewed the head: no open issues, asks maintainers to confirm where the default `share.music-assistant.io` landing page is hosted and the coordinated release. No new review posted: no new confirmed problems, and the earlier review plus OzGav's open point (drop the per-service Deezer/Apple/YouTube lookups and URL tables, `links.py`) still stand with the author. GPT: 1 problem, rejected (album barcode ambiguity needs duplicate catalogue copies without MBIDs); 1 minor confirmed (trailing slash in the base URL, `__init__.py` L163). Gemini: 1 problem, rejected (`ItemMapping`/`Album` do not validate `external_ids` at construction, only `add_external_id` does); minor stale comment (L71, repeat) and trailing slash confirmed; query ignoring `payload.artists` rejected.

**Team only, minor items (not posted):** `resolver.py` L229 `_isrc_candidate_corroborated` is a second, stricter rule next to core's (already raised); direct external-ID resolution (`resolver.py` L100) uses core's `get_item_by_external_id`, which ignores the user's visible sources (judged not worth a request: core API, single-household use); `manifest.json` has no `documentation`, icon or `stage`; `__init__.py` L71 stale comment, L405 docstring says "no provider links" but stubs carry `provider_refs`, L459-481 pass-through wrappers, L162 trailing slash, L194 untranslated preview errors; `compare.py` L1245 public function among private helpers. Tests: `test_share_resolution.py` L312 passes for the wrong reason (the payload has no duration; add `duration=218`), L111/L129/L258/L348/L378 `search.assert_not_called()` cannot fail, L351/L574 docstrings claim more than the tests check, no test for the artist MB_ARTIST guard (`resolver.py` L140); `test_share_playlists.py` L367 pins a core M3U round-trip bug as expected, L175/L437 bloated or mostly testing core helpers; `test_share_payload.py` L274/L366 check a removed `"v"` field; `test_import_matching.py` L575 weak fake. The `test_import_matching.py` change only adds a test and `compare.py` is a pure rename, so no regression is hidden.


**Update 2026-10-27T21:32Z:** Head 22be284, out of draft again (an automated critical gate keeps flipping it back; it holds on Copilot's explicit-flag finding, which the author declined with reasoning). Merges cleanly onto dev. Review posted (<https://github.com/music-assistant/server/pull/7172#pullrequestreview-5674816356>): 1 requested change, add tests for `generate_share_link` (URL format, default base URL) and negative cases for `is_valid_provider_link` (`http://`, lookalike host such as `open.spotify.com.evil.com`, userinfo). Still open from earlier reviews, not repeated: private strict ISRC check `_isrc_candidate_corroborated` (`resolver.py:229`) beside the core one, and the per-service host tables in `links.py:11-43` (OzGav, needs a maintainer decision). The Deezer/Apple/YouTube Music lookups and the private matcher are gone. GPT: both findings rejected (import drops the ISRC deliberately; explicitness already raised by Copilot). Gemini: 4 minors confirmed. Minor, not posted: stale comment `__init__.py:71`, wrong docstring `__init__.py:405` ("no provider links"), pass-through wrappers `__init__.py:474-481`, `compare_track_artist_credits` placed among private helpers in `compare.py`, `share_base_url` with trailing `/` gives `//#` (`__init__.py:162`), preview errors without `translation_key` (`__init__.py:190-244`), no `limit` cap on preview (`__init__.py:185`), duplicated TrackStub-to-payload copy, `# -----` banners, one-line docstrings without `:param:`. Test-side minor: `test_trailing_pipe_corrupts_m3u_metadata_on_builtin_rewrite` pins a core bug, the importer test stubs `enrich_provider_mappings`, and several error paths are untested.

**Update 2026-10-27T18:34Z:** Head 8c84d38, 58 commits behind dev, CI green. Review posted (<https://github.com/music-assistant/server/pull/7172#pullrequestreview-5672499784>): 1 requested change, test-only wrappers in `__init__.py:443-469`. Already raised by OzGav, so not posted: the ISRC rules layered on core matching (`resolver.py:221/229`; Gemini's problem on the same lines counts once) and the hard-coded host tables in `links.py`. Not posted, for the team: `manifest.json` has no `documentation`, `stage` or icon and the codeowner is the generic `@music-assistant` (unchecked against the manifest rules); minor: duplicated TrackStub-to-payload conversion, repeated validation in `payload.py`, deprecated `library_matching=True`, a base URL ending in `/` gives `//#`, stale comment at `__init__.py:71`, `compare_track_artist_credits` public among private helpers, re-sharing an imported playlist loses metadata for unresolved entries (Copilot too); in `test_share_provider.py`: L430 passes without the version check (add `duration=218`), L1290 and L1474 overlap, the file is 1857 lines of repeated builders, a `||` in a track title fails the whole import (maintainer to confirm).


**Author:** dmoo500 · **CI:** green · **Head:** `f15955b` · 54 commits behind dev, merges cleanly · +2924/−1, 10 files

**Summary**
New `share_provider` plugin: provider-independent share links for tracks, albums, artists and playlists, a read-only playlist preview and a confirmed M3U import. The move to core matching and the removal of the Deezer/iTunes lookups address most of OzGav's separation-of-concerns points. Copilot's latest review has no open issues.

**Human reviews:** OzGav (maintainer) commented on 2026-10-26 ([comment](https://github.com/music-assistant/server/pull/7172#issuecomment-6418217269)) and agreed the plan on 22:41Z (keep M3U, use core matching, drop service-specific code); no reply since the new commits. Still open for maintainers: whether the host tables in `links.py` (six services, artwork CDNs) are acceptable, where the landing page is hosted, and an end-to-end test with frontend#3040. Earlier points are addressed. **Backlog/spec:** none linked.

**Feedback posted:** [review](https://github.com/music-assistant/server/pull/7172#pullrequestreview-5670894441) with 3 requested changes (inline).

**Team only:** Claude: 0 critical, 2 problems, 8 minor. Copilot on head: no open issues. GPT: 1 problem, confirmed (`resolver.py:161`, same item from two providers is ambiguous).
- problem (posted): `resolver.py:189` ISRC corroboration on every core match.
- problem (posted): `payload.py:106-108` unknown provider ref or art host rejects the whole link.
- problem (posted, GPT confirmed): `resolver.py:161` / `168` ambiguity per provider rather than per identity.
- minor: `__init__.py:70` stale comment about the removed enrichment; `:390` docstring says "(no provider links)"; `:1-10` module docstring omits albums.
- minor: `__init__.py:408` stubs serialize an empty `provider_refs`; use `build_provider_refs(track) or None`.
- minor: `__init__.py:161` trailing slash in the base URL gives `//#`; `.rstrip("/")`.
- minor: `__init__.py:188-195` preview raises without `translation_key` while import translates the same errors; `:432-458` pass-through wrappers exist only for tests; `:218-230` and `:295-307` duplicate TrackStub to SharePayload conversion.
- minor (tests): `test_share_provider.py:427-446` lacks `duration` so it does not test the version check; `test_import_matching.py:575-660` and `test_share_provider.py:1162-1192`, `1303-1323` test core behaviour; 1637-line test file calls private methods.
- minor: `strings.json` description differs from `manifest.json`.

**Update 2026-10-29T10:45:26Z:** New head 4b02b34 removes the share-side ISRC corroboration as requested (responder confirmed in [comments](https://github.com/music-assistant/server/pull/7172#issuecomment)); CI green. Minor, not posted: rename `compare_track_artist_credits` is now unneeded churn (compare.py:1245); test_share_resolution.py:414 stubs LOOSE where core rates LIKELY and duplicates another test; stale comment at __init__.py:71; `base_url` trailing slash gives `//#` at __init__.py:163; wrappers into private resolver methods (__init__.py:474-481). Open: OzGav's host-table point (author asked if the lists are acceptable), landing page domain and repo transfer. GPT's album-dedup point rejected as speculative.

</details>


<details><summary>[server#7204 Report Plex playback in Plex for players without Plex Connect](https://github.com/music-assistant/server/pull/7204) `L` `draft` `no GPT review` · almost ready · waiting for author</summary>

Moves Plex timeline reporting into a new `PlexPlaybackReporter` in the Plex provider so every player shows up in Plex Now Playing/history; Plex Connect only hands over play-queue params. Clean merge, ruff and 288 plex tests pass, no migration needed, no usage-policy concern.

- **Human reviews:** none. Maintainer question: reporting is now always on for every player (browser players included) with no opt-out.
- **Posted:** [review](https://github.com/music-assistant/server/pull/7204#pullrequestreview-5644433648) (no requested changes).
- **Team only:** Copilot (17:44Z, head): two high points. `playback_reporter.py:203` preloaded stream reported: rejected, `_seen_timeline` only reads `queue.current_item`. `playback_reporter.py:242` failed pause/stop report treated as delivered: confirmed minor, only a transient connection failure loses one update and the code comment says it is deliberate. GPT: failed (401). Minor findings:
  1. `playback_reporter.py:126`: `_run` ends on an unexpected exception, so reporting stays off until reload.
  2. `plex/__init__.py:444`: `stop()` sends no "stopped" for open sessions.
  3. `playback_reporter.py:160,188,218` and `plex_connect/timeline.py:234`: private docstrings too long.

```
[!NOTE]
This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

In `_run`, only `_send` catches errors, and only Plex API/request ones. Any other exception ends the task and reporting stays off for every player until the provider reloads. Wrapping `_report_queues()` in a `try/except Exception` with a debug log would keep it alive.
```

</details>

<details><summary>[frontend#3049 Rework the player options page and list it in the fullscreen settings menu](https://github.com/music-assistant/frontend/pull/3049) `M` `no GPT review` · ready to merge · needs maintainer attention</summary>

Moves the player options page to shadcn-vue and restores the Options entry in the fullscreen settings menu; fixes keystroke sends, string numbers, the 0-minimum slider and the double toast. Follows the repo standards; clean merge; type check, lint and full tests pass; screenshots now in the body.

- **Human reviews:** fmunkes answered Copilot's two points (control-only access out of scope; no toast for connection loss); all 3 points addressed.
- **Posted:** [review](https://github.com/music-assistant/frontend/pull/3049#pullrequestreview-5644433751) (no requested changes).
- **Team only:** Copilot approval recommended, no open issues. GPT: failed (401). Minor: `tests/helpers/player_menu_items.test.ts:291` no test covers a player without options; suggested test: "leaves the options shortcut out for a player without options" asserting `settings.category.options` is not in the submenu.

</details>

<details><summary>[server#7202 Play Apple Music purchases that Apple still sells](https://github.com/music-assistant/server/pull/7202) `M` `no GPT review` `open maintainer point` · not ready yet · waiting for author</summary>

Library sync promotes purchased tracks that Apple still sells (one batched catalog lookup per window); library items with a key server take the Widevine path, and the licence request uses webPlayback's `songId` as `adamId`. 6 files (+290/−18), merges cleanly, CI green. Plays only what the user's account owns, nothing stored: no usage-policy issue. Copilot review requested this run (accepted).

**Human reviews:** OzGav's [AI-policy comment](https://github.com/music-assistant/server/pull/7202#issuecomment-6399905490), no reply from the author: open, 0 addressed.

**Feedback posted:** [review](https://github.com/music-assistant/server/pull/7202#pullrequestreview-5644160977) with 2 requested changes and one inline suggestion.

**Review per model:** Claude: 0 critical, 2 problems (posted), 4 minor. GPT: failed (Copilot CLI token invalid, 401).

Problems (posted): (1) `library.py` L490-493 `_resolve_purchased_ids` catches only `MediaNotFoundError`, so a rate limit aborts the sync; (2) after #7203, `music/refresh_item` hides purchases again.

Minor (not posted):
- `streaming.py` L70-74: library items are now classified by whether a key server exists, not by ID form; confirm uploads / iTunes Match tracks still play as HTTP.
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Question: library items are now sent down the Widevine path whenever webPlayback returns an `hls-key-server-url`. Does an uploaded or iTunes Match track still play as plain HTTP, i.e. does webPlayback send no key server URL for those?
```
- Docstrings: `_resolve_purchased_ids` (L470-486), `_promote_purchase` (L504-514), `_get_decryption_key`, `_get_license` gained long docstrings / `:param:` lists on private methods.
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Private methods get a one-line docstring without a parameter list; the measurements in `_resolve_purchased_ids` fit better in the PR description.
```
- Comments: `_is_available` docstring rewritten with a library-manager cross reference (parsers.py L431-447); the 4-line comment at streaming.py L149-152 could be 1-2 lines.
</details>

<details><summary>[server#7201 Stop album and track refreshes from renaming shared artists](https://github.com/music-assistant/server/pull/7201) `M` `no GPT review` `behind dev` · ready to merge · needs maintainer attention</summary>

Album and track refreshes no longer rename existing library artists: a shared helper `_get_library_artist_id` looks the artist up by provider id or match and only adds missing mappings and id types. 4 files (+238/−48, ~70 lines of code), 7 new tests, no existing test edited, CI green, merges cleanly, Copilot (head 7dc1911): approval recommended, earlier CRITICAL fixed. Maintainer-authored (OzGav): needs another maintainer; not auto-approvable (controllers).

**Human reviews:** none besides the author's reply to Copilot. 0 open, 1 addressed.

**Feedback posted:** [review](https://github.com/music-assistant/server/pull/7201#pullrequestreview-5644161268), no requested changes. GPT: failed (Copilot CLI token invalid, 401).

Minor (not posted):
- `base.py` L3696: `_add_new_artist_ids` saves via `update_item_in_library`, which clears artwork caches and fires events on every new mapping; `_update_library_item` would avoid that churn.
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Minor: `_add_new_artist_ids` goes through `update_item_in_library`, the user-edit path, which drops cached artwork and calls `on_item_updated` on every provider just because a mapping was added. Calling `_update_library_item` (plus the event) would avoid that churn.
```
- The helpers are artist-specific but live on `MediaControllerBase` and call the private `artists._get_library_item_by_match`; a public method on `ArtistsController` would fit better.
- The new-artist path matches twice more inside `add_item_to_library` (low impact).
- Private docstring at L3657-3663 is 5 lines of internals.
</details>

<details><summary>[server#7081 Party: add configurable number of votes required to skip a song](https://github.com/music-assistant/server/pull/7081) `L` · not ready yet · waiting for author</summary>

**Author:** martinbuergi (first-time contributor) · **CI:** green · **Head:** `27d3a9b` (unchanged) · +655/−19, 4 files · merges cleanly, 164 commits behind dev · `behind dev`

**Summary**
Adds the advanced `skip_votes_required` entry (1-50, default 1) to the Party plugin; `party/skip` records one vote per guest token for the playing item and skips at the threshold. At 10:41Z MarvinSchenkel asked for a redesign: store the ledger on the queue item (`extra_attributes["party_skip_voters"]` next to `party_skip_votes`), drop the plugin-side state, listener, locks and `_has_next_track` (target about 60 lines plus tests), and accept that `next()` does nothing on the last track. The proposal holds up against the code (`next()` sets `current_item` before its first await, so the existing `queue_item_id` check rejects late votes). Frontend#3014 has to change with it (drops `no_next_track`).

**Human reviews:** MarvinSchenkel: late-vote point addressed in 9357d1e; **open, waits on the author:** [redesign request](https://github.com/music-assistant/server/pull/7081#issuecomment-6466876776). No approvals. **Backlog/spec:** none linked. **Feedback posted:** [earlier review on 27d3a9b](https://github.com/music-assistant/server/pull/7081#pullrequestreview-5644161296); no new post, the head is unchanged.

**Team only**
- Copilot: approval recommended on the head. GPT and Gemini (now both ok): one minor each, confirmed: private-method docstrings (`_get_voter_id` 1145, `_has_next_track` 1173, `_remove_stale_skip_tally` 1205, and others) are multi-line with params; most go away with the redesign.
- Observation: with repeat-all on a multi-item queue an item keeps its `queue_item_id` when the queue wraps, so a partial ledger could return; rare in party use.

</details>

<details><summary>[frontend#3014 Party: show skip vote progress on the guest page and dashboard](https://github.com/music-assistant/frontend/pull/3014) `L` · ready to merge · needs maintainer attention 🔴 9d</summary>

**Update 13:38Z:** Copilot reviewed head 4a25ff3 (approval recommended, no open issues). GPT problem rejected: server#7081 is additive and must merge together with this PR; the schema-version bump belongs with that server release. Minor: PartyGuestView.vue:508 check order, duplicated comment PartyQueueSection.vue:121. Review already posted on this head.


**Author:** martinbuergi (FIRST_TIME_CONTRIBUTOR) · **CI:** All green on head: Lint, Test shards 1-4, Build, Verify, Test and Lint (auto-approve skipped). · **Head:** `4a25ff3` · merges cleanly, 11 commits behind main (merges cleanly) · **Attention since:** 2026-10-18T12:41:17Z · (re-requested 12:50Z, accepted) · Copilot re-requested on the new head (12:50Z, accepted); merge together with server#7081

**Summary**
Shows skip vote progress (Skip n/m) on the guest page and a vote badge on the dashboard's current track. New head 4a25ff31 (1 commit since 1da4b13b) removes the no_next_track / canRetrySkip retry state and its tests, matching server#7081's current head (e510bea5), which no longer returns no_next_track and drops votes when a skip goes through. The guest flow is simpler now, and the frontend contract matches the server exactly. No confirmed problems from any source; CI green; screenshots present. Merge together with server#7081, which is still open.

**Human reviews:** none. **Open points:** no open points. **Addressed:** 4. **Backlog/spec:** none linked.

"not applicable (no linked backlog issue)"
**Feedback posted:** [review on 4a25ff3](https://github.com/music-assistant/frontend/pull/3014#pullrequestreview-5682831255).

**Team only**
- Copilot: not on head yet; None Retry eligibility lost after reload (comment 4371203677), left out by author → rejected
- GPT: ok
- Gemini: ok
- Own review: 0 critical, 0 problem, 1 minor.
  - minor `src/views/PartyGuestView.vue:518`: When enough votes land on the last track of the queue, the server returns skipped=true but next() does nothing (as when the host presses next), so the guest sees 'Song skipped!' while the song keeps playing. The commit chose this deliberately, matching host behavior. Optional UX polish only.

Ready to post (minor, not posted):

```text
[!NOTE] (team to post if wanted) src/views/PartyGuestView.vue:518
Small UX note, no need to change it here: when the deciding vote lands on the last song of the queue, the server reports `skipped` but nothing actually skips, so guests see "Song skipped!" while the song keeps playing. Fine to keep if that's the intended match with the host's next button.
```

</details>

<details><summary>[server#7195 Raumfeld: show an app cast to a room's speaker as an external source](https://github.com/music-assistant/server/pull/7195) `M` `no GPT review` `open maintainer point` `draft` · not ready yet · draft</summary>

A Raumfeld room whose host plays nothing shows an app cast to its built-in Chromecast as an external source, with title, cover, state and controls, routed to the Chromecast output. New head 592dd59 fixes the earlier problem (stale Spotify Connect flag blocking the cast fallback, now with a test) and drops the Chromecast hunks that belong to #7196. Merges cleanly (416 additions, 3 deletions in the Raumfeld provider and its tests); CI green; no stored data.

**Open point (maintainer):** OzGav [asked](https://github.com/music-assistant/server/pull/7195#issuecomment-6398045066) that all of this go through the core players controller (a provider can't reference another), with the pause-instead-of-stop rule in the Chromecast provider, to be agreed with Marcel or Marvin first; he asked to hold this PR until then. Waiting on the author.

- **Human reviews:** OzGav (maintainer): the duplicated #7196 changes are fixed in the new head (addressed); the provider-vs-core point above is open, waiting on the author. Simanias (author) replied. **Copilot:** review requested for the new head (pending); its last review (1f48268) had one open point, now fixed. **GPT:** failed (token 401).
- **Posted feedback:** [review](https://github.com/music-assistant/server/pull/7195#pullrequestreview-5643422890), only points to OzGav's open question.
- **Claude:** 0 critical, 0 problems on the current code; the design question above is the blocker. 1 minor (not posted): in `tests/providers/raumfeld/test_player.py` `test_a_play_during_the_poll_is_not_overwritten_by_cast_playback` repeats the whole patch block of `_poll_idle_room`; a parameter for the volume mock would remove the copy.
</details>


<details><summary>[server#6268 Easier setup code copy option in setup flow for Tidal/Spotify/Audible music provider](https://github.com/music-assistant/server/pull/6268) `S` `behind dev` `no GPT review` · almost ready · needs maintainer attention</summary>

**Update 2026-10-28 (run 14:46Z):** Now a draft again: converted by OzGav at 00:59Z. Head unchanged; the author must mark it ready.

Adds an optional `copy_text` to setup flow form and external steps and sets it for the Tidal device code and the Spotify and Audible URLs, with tests. The pinned models (1.1.228) already has the field. No backlog item linked. CI green.

- **Human reviews:** OzGav's title and "will you progress" points and MarvinSchenkel's draft request are all addressed. 3 addressed, 0 open.
- **Feedback posted:** [review](https://github.com/music-assistant/server/pull/6268#pullrequestreview-5642088327), no requested changes.
- **Team only:** Claude: 0 problems, 2 minor (maintainer call whether `API_SCHEMA_VERSION` (`music_assistant/constants.py:57`) needs a bump; with frontend#2710 Audible's login URL and Spotify's callback URL show twice, once in the step text and once as copy row). Copilot: needs a closer look, 3 open: stale models pin claim (rejected: dev pins 1.1.228), frontend pin lacks `copy_text` (valid, release sequencing with frontend#2710), schema bump (see above). GPT: failed (401).
- Suggested next step: merge after or with frontend#2710 is released and the frontend pin is bumped.
</details>

<details><summary>[server#7193 Fix podcast episodes failing with 403 on some hosts](https://github.com/music-assistant/server/pull/7193) `M` `backport` `no GPT review` · almost ready · needs maintainer attention</summary>

**Update 2026-10-29T15:10Z:** new head `37f1eca` only merges dev. Whole diff read again: no critical, no problem. GPT: no findings. OHF-Sage: browser user agent removed from podcastfeed → rejected (that header is what the PR replaces, and nothing shows a host needing it); comment churn across ~13 provider files → minor (comment style, author disclosed it); the others minor. Looks-good review posted. Verdict is almost ready only because @fmunkes (Team) asked for a second maintainer to look at the ffmpeg part, which is an open maintainer point. Minor, not posted: `helpers/images.py:523` comment only gained a PR number, revert to `    # such CDNs allowlist, so artwork is served on the first (and only) request.`


Adds one shared user agent (`MASS_USER_AGENT`) and sends it on every ffmpeg http input (playback, probe, overlay, tag parsing) unless the caller already sets its own, by option or inside `-headers`. Radio, HLS and mp3 pre-checks use the same agent. The RSS provider's browser override is removed; service-specific agents get a comment or TODO. Fixes Buzzsprout 403s (support#6875).

- **Human reviews:** fmunkes (maintainer) tested the new Bose SoundTouch change on a device, says the PR looks fine and asks for one more maintainer to look, since it changes every http caller of ffmpeg. Not an open point for the author; needs a second maintainer. No open points.
- **Posted feedback:** [review of head 7db6f11](https://github.com/music-assistant/server/pull/7193#pullrequestreview-5643690900), no requested changes (earlier: [f94ff24](https://github.com/music-assistant/server/pull/7193#pullrequestreview-5641859776)).
- **Team only:** Claude: no findings, tests cover defaults, overrides, probe and overlay. New commit 7db6f11 only swaps Bose SoundTouch's own `UPNP_USER_AGENT` for `MASS_USER_AGENT` and drops the TODO constant: no findings. Copilot: approval recommended on head 7db6f11, no open issues. GPT: run failed again (Copilot CLI token 401), so not auto-approvable anyway.
- Backport recommended: bugfix that should cherry-pick cleanly.
</details>

<details><summary>[server#7191 Run tini as PID 1 so orphaned child processes are reaped](https://github.com/music-assistant/server/pull/7191) `S` `backport` `no GPT review` · ready to merge · needs maintainer attention</summary>

Installs tini and runs it with `-s` before the existing entrypoint, so orphaned Soloist crash-handler children are reaped (support#6873). Dockerfile only, merges cleanly, CI green. Likely cherry-picks onto stable.

- **Human reviews:** none.
- **Feedback posted:** [review](https://github.com/music-assistant/server/pull/7191#pullrequestreview-5641362733), no requested changes.
- **Reviews (team only):** Claude: no findings. Copilot: approval recommended; its one low point (shorten the description) rejected, the template is followed. GPT: failed (401).
- **Auto-approval:** not eligible (not a provider change, first-time contributor, no GPT review).

</details>

<details><summary>[frontend#3050 Offer sleep timers that stop at the end of the current item or chapter](https://github.com/music-assistant/frontend/pull/3050) `M` `no GPT review` · ready to merge · needs maintainer attention</summary>

Adds "End of track/episode/audiobook" and "End of chapter" to the sleep timer menu (only when the queue item has a duration, chapter entry only with chapters) and shows the waited-for end in the indicator while paused. Author fmunkes (maintainer), head `f842e48`, 17 files, +291/−19, CI green. Needs server#7209 (draft) and models#448 first.
- **Human reviews:** none besides the author's own replies; Copilot's three earlier points (older-server gate, toast, screenshots) are resolved on this head, the toast point was declined by the author for the existing presets too.
- **Feedback posted:** [review](https://github.com/music-assistant/frontend/pull/3050#pullrequestreview-5645111534), no requested changes.
- **Claude:** 0 problems, 2 minor (not posted). Copilot: needs a closer look (companion still draft), no open issues. GPT: failed (auth 401).
- **For maintainers:** (1) the new menu actions give no toast, as with the existing presets; (2) `MIN_SERVER_SCHEMA_VERSION` stays 96 while server#7209 bumps the schema to 100, so a previous stable server would reject the new `mode` argument. Ready-to-post comment if wanted:
```
Should MIN_SERVER_SCHEMA_VERSION be raised to 100 here? The previous stable server doesn't know the `mode` argument of players/sleep_timer/set, so the new menu entries would fail on it.
```

</details>

<details><summary>[models#448 Add sleep timer modes for the end of the current item or chapter](https://github.com/music-assistant/models/pull/448) `S` `no GPT review` · ready to merge · needs maintainer attention</summary>

Adds `SleepTimerMode` and the optional `Player.sleep_timer_mode`, with a test for the round trip, an unknown value and a payload without the key. Author fmunkes (maintainer), head `9f0ce69`, 3 files, +32/−0, merges cleanly, CI green.
- **Human reviews:** none.
- **Feedback posted:** [review](https://github.com/music-assistant/models/pull/448#pullrequestreview-5645111681), no requested changes.
- **Claude:** 0 findings. Copilot: approval recommended, no open issues. GPT: failed (auth 401).

</details>



<details><summary>[models#447 Add shared item sharing response models](https://github.com/music-assistant/models/pull/447) `M` `no GPT review` · ready to merge · needs maintainer attention</summary>

Adds `ItemShareLink` and `ItemShareInfo` (mashumaro dataclasses) in `music_assistant_models/sharing.py` plus `tests/test_sharing.py`. Author jetersen (first-time contributor, so never auto-approved), head `a9fd60f`, 2 files, +88, merges cleanly, CI green (lint, test 3.13/3.14). Fields match server#7173's local TypedDicts and the frontend's `ItemShareInfo`; merge order is models, release, then server (which must switch to these models and pin the release), then frontend#3035. No version bump needed.
- **Human reviews:** none. Copilot: not available in this repo. GPT: failed (401).
- **Feedback posted:** [review](https://github.com/music-assistant/models/pull/447#pullrequestreview-5638097041), no requested changes.
- **Minor, for the team (not posted):** `tests/test_sharing.py` has five overlapping round-trip payloads plus a default test, more than two small dataclasses need.
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Small nit: the tests cover more than these two small dataclasses need (five round-trip payloads plus a default_factory test). One payload with links and one with null text and no links would cover the same behaviour. Fine to keep if you prefer.
```

</details>

<details><summary>[server#7206 Bump pytest-cov from 7.0.0 to 7.1.0](https://github.com/music-assistant/server/pull/7206) `S` `dependabot` · needs maintainer attention</summary>

Minor dev-dependency bump in `pyproject.toml`; changelog: consistent total coverage computation and sqlite3 ResourceWarning handling. CI green. Not auto-approved (not a provider-scoped change, not an owned package). No review posted.

</details>

<details><summary>[server#7207 Bump soco from 0.31.2 to 0.32.0](https://github.com/music-assistant/server/pull/7207) `S` `dependabot` · needs maintainer attention</summary>

Minor bump of soco in the `sonos_s1` manifest and `requirements_all.txt`. Release notes list fixes and additions (queue reordering, favorites write API, multi-port players, ZoneGroupState updates) and name no breaking change. CI green. Not auto-approved: manifest `requirements` change and `sonos` in the provider name. No review posted.

</details>

<details><summary>[server#7208 Bump fastmcp from 4.1.0 to 4.1.3](https://github.com/music-assistant/server/pull/7208) `S` `dependabot` · needs maintainer attention</summary>

Patch bump in `fastmcp_server/manifest.json` and `requirements_all.txt`; supersedes #7178. Release notes: certifi requirement raised after a CA incident, public-client OAuth, visibility and timeout fixes. CI green. Not auto-approved: manifest `requirements` change. No review posted.

</details>

<details><summary>[frontend#3038 Playlist track reordering: drag, multi-track moves, move to top/bottom](https://github.com/music-assistant/frontend/pull/3038) `XL` `no GPT review` `spec 4/4` · ready to merge · needs maintainer attention</summary>

- **Update 2026-10-24T17:40Z:** Copilot reviewed head `071524a` with one point ([usePlaylistTrackReorder.ts:124](https://github.com/music-assistant/frontend/pull/3038#discussion_r4367814279)): a move from a second tab while a removal is queued could shift positions. Rejected: it needs two sessions editing the same playlist inside the few seconds a removal is queued, and ordering position-based edits belongs to server#7163. No change to the verdict; nothing new to post.

- **Update 2026-10-24T16:43Z:** new head `071524a` holds playlist edits across a lost removal reply and a reconnect (server task tag `playlist_remove_tracks` checked against dev). No problems, 6 minor unchanged; type check, lint and 5691 tests pass on the merged tree, CI green, merges cleanly. [Review posted](https://github.com/music-assistant/frontend/pull/3038#pullrequestreview-5639008140), no requested changes. Merge only after #3039 and server#7163. Copilot's earlier points are addressed by the author. GPT: failed (401).


**Update 2026-10-24T09:32Z:** Copilot reviewed `f42ec4e` and raised one point (usePlaylistTrackReorder.ts:117: a dropped socket while a removal is queued releases the edit guard). Rejected for the team: needs a connection loss in the middle of one removal and an immediate position-based edit after reconnect, which is not a realistic path; stays on the dashboard, nothing posted. GPT retry failed again (credentials).

**Update 2026-10-24T08:32Z:** new head `f42ec4e` scrolls a moved track outside the rendered rows into view before focusing it, and holds Remove and Move edits while the API is reconnecting; both come with tests and answer Copilot's three open points on 8a24045. CI green, merges cleanly (not behind main), no new findings, the 6 minor items below stand. Feedback posted on this head, no requested changes. Copilot has not reviewed f42ec4e yet.

**Update 2026-10-24T05:31Z:** new head `8a24045` (block moves read back with focus carried over, plus removal tracking). Whole own diff over #3039 read; vue-tsc, lint and 5684 tests pass in a scratch worktree; CI green; merges cleanly. 0 critical, 0 problems, 6 minor. Spec backlog#221 (move several tracks): 7/7 in scope met (shift-click not in scope). Beyond the spec: Move to top/bottom, removal-task holding (`untilTaskEnds`, `api.getTask`), `signalEvent` dispatch fix, drag ghost. Merge order: #3039 and server#7163 first (`move_playlist_tracks` only exists there). Feedback posted: [review](https://github.com/music-assistant/frontend/pull/3038#pullrequestreview-5637050378), no requested changes. Copilot has not reviewed this head. GPT: failed (auth 401).
- **minor** `tests/composables/useListDragReorder.test.ts:54-71`: two existing tests were rewritten rather than kept; the old versions still pass, but coverage is lost. Ready to post:
  ```
  Could the two rewritten jitter/commit tests stay as they were, with the new commitsInPlace tests added next to them?
  ```
- **minor** `ItemContextMenu.vue:1114-1137`, `usePlaylistTrackReorder.ts:107`: Move to top/bottom has no success toast, and while reconnecting Remove/Move silently do nothing. Ready to post:
  ```
  CLAUDE.md asks for toast.success/toast.error on user-triggered API calls. Move to top/bottom shows no success toast, and while reconnecting these entries do nothing silently. Could they be hidden or show an error toast?
  ```
- **minor** `ItemContextMenu.vue:1068-1072`: Remove from playlist vanishes without explanation until the previous removal task ends (disabled with a hint would be clearer).
- **minor** `ItemContextMenu.vue:1125-1137`: Move to bottom offered when already at the bottom.
- **minor** `usePlaylistTrackReorder.ts:73`: redundant `as () => void` cast.
- **minor** PR body outdated (mentions a `movePlaylistItems` event not in the code; says menu moves show at once).

**Update 2026-10-24T04:32Z:** new head `93da078` releases a removal's hold on reconnect and makes every event listener run; this fixes Copilot's two points on f68c0ab. Merges cleanly, CI green, vue-tsc, lint and 164 tests pass, 0 critical or problems, spec 4/4. New minor items, ready to post: (1) Move to top/bottom show no success toast (`ItemContextMenu.vue:1114`): `Move to top/bottom give no success feedback. When the moved rows are off-screen, nothing confirms the move. Could these show a toast.success like other user-triggered API calls?` (2) `ItemsListing.vue` grows by about 110 lines of drag wiring: `Optional: the drag and selection glue could move into a composable or a track-table component so ItemsListing.vue does not grow further.` (3) The PR description is stale (mentions a removed `movePlaylistItems` event). Feedback posted: [review](https://github.com/music-assistant/frontend/pull/3038#pullrequestreview-5636858088), no requested changes. Copilot has not reviewed this head. GPT: failed (auth 401).

**Author:** apophisnow (maintainer) · **Head:** `f68c0ab` (force-pushed 01:14Z) · **Attention since:** 2026-10-24T00:31Z · **CI:** green · merges cleanly, not behind main · includes all of #3039; vue-tsc, lint and all tests (5669) pass in the merged tree.

**Summary**
Dragging the handle of a selected track moves all selected tracks as one block, and "Move to top/bottom" is added to the playlist item menu and the selection bar. Saved through the new `move_playlist_tracks` command ([server#7163](https://github.com/music-assistant/server/pull/7163), still open); a per-playlist hold stops a new edit until the rows are re-read. Needs #3039 and server#7163 merged first.

**Human reviews:** none open. apophisnow's "Will you recheck please?" (01:25Z) is on a Copilot thread that f68c0ab resolves; Copilot's review of the new head is pending (re-requested 01:50Z, accepted).

**Spec check:** [backlog#221](https://github.com/music-assistant/backlog/issues/221), multi-track part: 4/4 met in scope (block move, multi-select rows, array endpoint in server#7163, gated on `PLAYLIST_TRACKS_MOVE` in the playlist's own order). Shift-click range select (non-Team) not applicable.

**Feedback posted:** [review](https://github.com/music-assistant/frontend/pull/3038#pullrequestreview-5636267814), no requested changes.

**Team only:** Claude: 0 critical, 0 problems, 5 minor. Copilot: both findings on 78dd1bd are addressed on the head. GPT: failed (auth 401).
- **minor** `tests/composables/useListDragReorder.test.ts:54-71`: this PR deletes the two tests #3039 added in 33911e7 (jitter press, basic commit), so the guard is untested; probably a rebase leftover. Ready to post:
  ```
  This PR removes the two tests #3039 added for the jitter guard and the basic commit path (useListDragReorder.test.ts). The guard is still in the code, so could you restore them next to the new commitsInPlace tests?
  ```
- **minor** `ItemContextMenu.vue:1114-1135`: Move to top/bottom show no success toast (CLAUDE.md asks for one). Ready to post:
  ```
  Move to top / Move to bottom only toast on failure. Could you add toast.success after the edit resolves?
  ```
- **minor** `usePlaylistTrackReorder.ts:27-52` (`untilTaskEnds`): no timeout, so a missed TASKS_UPDATED event (websocket drop) leaves handles and Remove hidden until reload. Optionally also resolve when the connection returns to INITIALIZED.
- **minor** PR description lists a `movePlaylistItems` eventbus event that doesn't exist and omits that "Remove from playlist" is now held while an edit is pending.
- **minor** `ItemsListing.vue:1323-1416`: ~40 more lines of selection/drag glue in an already 2,500-line component; could move into `usePlaylistTrackReorder`.

</details>

<details><summary>[frontend#3034 Show the played state of audiobook collections and keep their covers when filtered](https://github.com/music-assistant/frontend/pull/3034) `M` `behind main` `no GPT review` · almost ready · needs maintainer attention</summary>

**Author:** fmunkes (maintainer) · **Head:** `52e1407` · **Attention since:** 2026-10-24T00:31Z · **CI:** green · merges cleanly (7 behind main) · 20 files, +426/−72. vue-tsc, lint and the changed tests pass in the merged tree. Depends on server#7170 (API schema 99→100) and models#444, both open.

**Summary**
Audiobook collections get a finished/in-progress badge in list rows and the header (new `DetailHeroPlayedState`), and keep count, duration and covers when a listing is filtered, from the server-computed `MediaCollectionMetadata`. A `useCollectionMetadata` composable keeps the badge current from live playback and playlog changes. The played-state logic moves into a shared `getPlayedState` helper.

**Human reviews:** none, no open points. **Spec:** no backlog link.

**Feedback posted:** [review](https://github.com/music-assistant/frontend/pull/3034#pullrequestreview-5635889401), no requested changes.

**Team only:** Claude: 0 critical, 0 problems, 6 minor. Copilot reviewed the head: no open issues; earlier points handled. GPT: failed (auth 401). **Open question for a maintainer:** `MIN_SERVER_SCHEMA_VERSION` stays at 96, so against a stable server collections lose covers, count and duration; CLAUDE.md says to raise it when the previous stable would break (`src/plugins/api/index.ts:101`).
- **minor** `useCollectionMetadata.ts:370-381`: the refresh reads the played state of the whole collection, but a scoped listing (author page) computes it over its own books, so the badge can flip between refresh and reload for series shared by authors. Low impact.
- **minor** `CollectionHero.vue:113` / `DetailHeroPlayedState.vue:220-223`: the `invisible` placeholder mode is unused here. Ready to post:
  ```
  DetailHeroPlayedState has an `invisible`/aria-hidden placeholder mode that nothing uses here (CollectionHero mounts it with v-if). Could it go until a caller needs it?
  ```
- **minor** the same "label from played state" computed exists in `ListviewItem.vue:482`, `EditorialMediaCard.vue:293` and `DetailHeroPlayedState.vue:247`; one `getPlayedStateLabel` next to `getPlayedState` would do.
- **minor** `EditorialMediaCard.vue:291`: Home/Discover cards never refresh collection metadata, so the badge can be stale until reload.
- **minor** (comment) `useCollectionMetadata.ts:368-369` describes the fix history; "count, duration and covers keep the listing's scope" is enough.


**Update 2026-10-29T14:06Z:** MarvinSchenkel (13:37Z): the backend is merged, ready for stvncode to have a look. Head unchanged, nothing new to post.
</details>

<details><summary>[server#7163 Add a command to move several playlist tracks as one block](https://github.com/music-assistant/server/pull/7163) `L` `no GPT review` `spec 8/9` · almost ready · needs maintainer attention</summary>

**Attention since:** 2026-10-23T04:18:54Z · **Author:** apophisnow (maintainer) · **Head:** `81bc061` · CI green · merges cleanly (behind dev, no overlap) · 9 files, +773/−24 · touches `controllers/`, so not auto-approvable

**Summary**
Adds `music/playlists/move_playlist_tracks`. The default replays the block as single moves, builtin rewrites its M3U once, and two pure helpers carry the ordering, with an exhaustive test. New commits since the last review: provider works out "move to the end", shared block validation, and a "one move or removal at a time" guard that raises `ResourceBusyError`.

**Human reviews:** apophisnow (author) only, replies on the two Copilot threads. 0 open points, 2 addressed. Copilot reviewed head `81bc061`: approval recommended, no open issues.

**Posted feedback:** [review](https://github.com/music-assistant/server/pull/7163#pullrequestreview-5646478874) with one requested change: confirm the busy refusal on `move_playlist_track` and `remove_playlist_tracks` (`playlists.py:493`), and make sure the frontend handles a refused removal.

**Spec check:** [backlog#221](https://github.com/music-assistant/backlog/issues/221)

| Requirement | Result | Evidence |
|---|---|---|
| New endpoint taking an array of positions | met | `playlists.py:543`, `LIBRARY_WRITE` |
| Moved tracks keep their order | met | `helpers/playlists.py:662`, block-move tests |
| Gated on `PLAYLIST_TRACKS_MOVE` | met | `_get_reorderable_playlist`, refusal test |
| 1-based positions, `to_position` is block start | met | `validate_playlist_block_move` |
| Cache refreshes after a move, also on partial failure | met | `playlists.py:578-586`, tests |
| Providers map to their own API | met | `music_provider.py:683`, builtin, Tidal in server#7162 |
| Smart/dynamic/system playlists read-only | met | `is_editable` check |
| Add and remove work as they do now | partly met | remove now refuses while another edit is busy |
| Drag handle, Apple Music/Nicovideo/QQ/YouSee left out | not applicable | frontend#3038 |

**Team only:** Claude: 0 problems, 2 minor. GPT: failed (token 401), `no GPT review`.
- minor: private methods `_get_reorderable_playlist`, `_ensure_order_idle`, `_moving_order` (`playlists.py:2146`, `:2169`, `:2192`) have multi-line docstrings with param lists.
```
Private method docstrings should be one line, without :param:/:raises: lists.
```
- minor: the comment at `playlists.py:493` is cryptic.
```
# refuse instead of queueing: positions go stale once another edit changes the order
```

**Suggested fix:** shorten the three docstrings and either keep the old queueing for single moves and removals or confirm the refusal with a maintainer; make the frontend remove action show a toast on `ResourceBusyError`.

```
Repo music-assistant/server, PR 7163, branch of apophisnow's move_playlist_tracks. In music_assistant/controllers/music/media/playlists.py, move_playlist_track and remove_playlist_tracks now raise ResourceBusyError while another move/removal of the same playlist runs (line ~493). Backlog#221 says add and remove work as they do now. Decide: restore queueing for those two commands or get a maintainer OK, and make sure frontend ItemContextMenu.vue (removePlaylistTracks) shows a toast.error on the error. Test: pytest tests/controllers/music/test_playlist_move.py tests/integration/test_playlist_move_e2e.py.
```
</details>

<details><summary>[server#7162 Add playlist reorder to the Tidal provider](https://github.com/music-assistant/server/pull/7162) `L` `no GPT review` `spec 3/3` · ready to merge · needs maintainer attention</summary>

**Author:** apophisnow (maintainer) · **Head:** `a906fb6` · **CI:** green except one PR-Checks "Verify" run (likely the unticked template boxes) · merges cleanly (15 behind dev) · 13 files, +761/−17: about 65 Tidal lines, the rest is server#7163 block-move plumbing and tests · no data migration

**Summary**
Tidal advertises `PLAYLIST_TRACKS_MOVE` and implements `move_playlist_track` and `move_playlist_tracks` through `POST playlists/{uuid}/items/{indices}` with `toIndex` and the playlist ETag. Positions are range-checked against `numberOfTracks` before anything is sent. Tests cover up/down/top/bottom, blocks, missing ETag, bad ranges and client errors. No confirmed problems. It depends on server#7163 only for the block command; single moves work alone. Copilot has not yet reviewed the new head (requested 17:35Z), so feedback is held until it lands. Not auto-approved because the GPT review failed (token 401); the author is a maintainer, so a different maintainer must approve anyway.

**Human reviews:** none, no open points.

**Spec check:** [backlog#228](https://github.com/music-assistant/backlog/issues/228) (part of backlog#221)

| Requirement | Status | Evidence |
|---|---|---|
| Check whether `toIndex` is the final index or insert-before | met | PR body states it was verified on a real account; `playlist.py` comment and tests use the final index |
| Implement `move_playlist_track`, advertise `PLAYLIST_TRACKS_MOVE` | met | `provider.py:329-340`, `SUPPORTED_FEATURES` |
| Tests | met | `tests/providers/tidal/test_playlist.py`, `test_provider.py` |

Beyond the spec: `move_playlist_tracks` override for server#7163 (disclosed). "Only user-owned playlists" is enforced by the controller's `is_editable` check.

**Feedback posted:** none (no requested changes).

**Feedback posted:** [review on a906fb6](https://github.com/music-assistant/server/pull/7162#pullrequestreview-5634146834), no requested changes. Copilot approved a906fb6 with no open issues (20:33Z GPT dispatch failed again, 401).

**Team only:** Claude: 0 problems, 3 minor. Copilot: approval recommended on a906fb6, no open issues (depends on server#7163). GPT: failed (token 401).
- **minor** `playlists.py:2134` `_get_reorderable_playlist`: private-method docstring has a `:param`/`:raises` list; make it one line. Ready to post:
  ```
  Nit: private helper, so a one-line docstring is enough (drop the :param/:raises block).
  ```
- **minor** `providers/tidal/playlist.py:122`: 5-line comment is longer than needed and its "indices 0-3 -> toIndex n" example reads confusingly. Ready to post:
  ```
  Nit: could this be shortened to one or two lines, e.g. "toIndex is the final 0-based index of the first moved item; the ETag guards against lost updates"?
  ```
- **minor** `playlist.py`: `numberOfTracks` defaults to 0 when the key is missing, so every move would be refused as out of range; fine for Tidal's v1 payload. Not worth a comment.
- **minor** the PR title ("Feat/tidal playlist reorder") makes a poor release note, and two checklist boxes are unticked; the repo's PR check already asks for the latter.

</details>

<details><summary>[frontend#3035 Share provider links and metadata from item menus](https://github.com/music-assistant/frontend/pull/3035) `XL` `no GPT review` `behind main` `open maintainer point` `open point` · almost ready · needs maintainer attention</summary>

**Update 2026-10-27T12:50Z:** re-reviewed head `aa7a82b`; verdict almost ready, needs maintainer attention since 2026-10-25T09:00:03Z. GPT: failed (Copilot CLI 401), so `no GPT review` and no auto-approval. Copilot on head: no. Feedback: no new review posted (head already reviewed by Bot-MArley).

Adds a Share entry (copy link/text on desktop, native share sheet on mobile) to item, queue-item and fullscreen-player menus via a new server command music/share_item; raises MIN_SERVER_SCHEMA_VERSION to 100. Code is clean, tests are thorough, CI green, merges cleanly (21 commits behind main). Blocked on dependencies: server#7173 is still a draft (server dev is at schema 99) and models#447 is open, so merging now would lock out every current server. @OzGav asked about overlap with the competing frontend#3040 (dmoo500, + server#7172); the author left the choice to the team. Next move: maintainers pick an implementation. Only minor items (orphaned translation keys, small unrelated churn, magic strings, heavy race-guard logic).

Minor (team only, not posted):
- `src/translations/en.json:1027`: `tooltip.open_provider_link` is no longer used anywhere after ProviderDetails.vue switched to `provider_links.open_on`; drop the orphaned key. `provider_links.load_failed` (en.json:1561) is added but never used since the error toast was removed.
- `src/components/ProviderDetails.vue:61`: Changing the provider-link tooltip/menu label to "Open on {provider}" is unrelated to sharing; consider a separate PR to keep this one single-purpose.
- `src/layouts/default/PlayerOSD/Player.vue:156`: Only removes a blank line (and Player.test.ts adds an unused curQueueItem reset); unrelated churn.
- `src/composables/useItemSharing.ts:148`: `["authenticated", "initialized"]` are magic strings; use `ConnectionState.AUTHENTICATED` / `ConnectionState.INITIALIZED`.
- `src/composables/useItemSharing.ts:70`: KISS: generation counters, context snapshots and re-checking scope/user/connection at click time (with getters that mutate state while rendering) is a lot of machinery for a share button; a single request token per prepare() would cover stale responses. Scope revocation while a menu is open isn't a realistic case.


**Suggested fix:**
```diff
```diff
--- a/src/composables/useItemSharing.ts
+++ b/src/composables/useItemSharing.ts
@@
-import api from "@/plugins/api";
+import api, { ConnectionState } from "@/plugins/api";
@@ function hasShareAccess(): boolean {
   return (
     authManager.hasScope(Scope.LIBRARY_READ) &&
-    ["authenticated", "initialized"].includes(api.state?.value)
+    [ConnectionState.AUTHENTICATED, ConnectionState.INITIALIZED].includes(
+      api.state?.value,
+    )
   );
 }
--- a/src/translations/en.json
+++ b/src/translations/en.json
@@
-        "open_provider_link": "Open this item on the music source's website",
@@
-        "load_failed": "Failed to load sharing details",
```
```

**Prompt for a new Claude Code session:**
```
Repo music-assistant/frontend, PR #3035 (branch feat/provider-link-sharing on jetersen/frontend). Optional minor cleanups only; the PR is blocked on server#7173 and on a maintainer choosing between it and frontend#3040. 1) In src/composables/useItemSharing.ts hasShareAccess(), replace the strings 'authenticated'/'initialized' with ConnectionState.AUTHENTICATED/INITIALIZED (exported from src/plugins/api/index.ts; check how other files import it). 2) In src/translations/en.json remove the now-unused tooltip.open_provider_link and provider_links.load_failed keys (grep src and tests first to confirm no use). 3) Revert the blank-line-only change in src/layouts/default/PlayerOSD/Player.vue. Then run pnpm exec vue-tsc --noEmit, pnpm lint:check and pnpm test:run.
```


**Update 2026-10-25T09:00Z:** the author replied to OzGav's question about frontend#3040 (went off mobile-app#1240; could merge the work or pick either). OzGav's decision is open. The review below is unchanged for head `aa7a82b`.

**Update 2026-10-24T11:31Z:** head `732856a` (3 commits ahead, 1 behind main, merges cleanly, CI all green). Adds Share to the item, queue-item and fullscreen-player menus on the server `music/share_item` command; raises `MIN_SERVER_SCHEMA_VERSION` 96 → 100. The earlier problem (error toast when a menu merely opens) is fixed and covered by tests. 0 critical, 0 problems, 4 minor. **Do not merge before server#7173 (draft, API schema 100) and models#447.** Copilot: the request on this head did not appear on the timeline, still waiting. GPT: failed (401). Human reviews: none. Feedback posted: [review](https://github.com/music-assistant/frontend/pull/3035) on 732856a, no requested changes.

Minor, for the team (not posted):

1. `src/translations/en.json`, `provider_links.load_failed` is unused now.
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

`provider_links.load_failed` is no longer used since the lookup failure is silent, could you drop it?
```
2. `src/translations/en.json`, `tooltip.open_provider_link` has no remaining users.
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

`tooltip.open_provider_link` has no users left after switching to `provider_links.open_on`, so it can be removed from en.json.
```
3. `src/composables/useItemSharing.ts` (~L321): string literals instead of the `ConnectionState` enum.
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Could you use the `ConnectionState` enum (`AUTHENTICATED`, `INITIALIZED`) instead of the string literals here?
```
4. `src/layouts/default/PlayerOSD/Player.vue:157`: unrelated blank-line removal.
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

This blank-line removal in Player.vue is unrelated, please drop the file from the PR.
```

**Review per model:** Claude: as above. Copilot: pending. GPT: failed (Copilot CLI 401).

**Earlier updates (head 3316646):** rewritten onto the server sharing API; first review posted [here](https://github.com/music-assistant/frontend/pull/3035#pullrequestreview-5635203765).
- **Update 12:39Z:** new head aa7a82b (invalidates stale sharing requests/actions); [new review](https://github.com/music-assistant/frontend/pull/3035#pullrequestreview-5638263407), no requested changes; CI green, behind main by one translations commit, merges cleanly. GPT failed (401). Copilot re-requested; the request did not show on the timeline (still no Copilot review on this PR). Minor: (1) `useItemSharing.ts:66-95` ~80 lines of race machinery with side-effecting getters, the generation guard alone would do; (2) `useItemSharing.ts:75-77` compares `store.currentUser` by identity, which is replaced on each `PROVIDERS_UPDATED`, so Share can vanish while a menu is open, compare `user_id`; (3) unused strings `provider_links.load_failed` and `tooltip.open_provider_link` in en.json; (4) unrelated blank-line deletion in `PlayerOSD/Player.vue:157`.
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

`store.currentUser` is replaced with a new object on every providers refresh, so this identity check can invalidate the menu for the same user. Comparing `user_id` avoids that.
```

</details>

<details><summary>[server#7142 Auracast Provider](https://github.com/music-assistant/server/pull/7142) `XL` `draft` · not ready yet · waiting for author</summary>

**Author:** Yagoor (first-time contributor) · **Head:** `829b144e` · **Update 21:32Z:** Copilot reviewed this head at 20:43Z (8 CRITICAL, 3 PROBLEM: missing config validators, queue resume before the player is re-registered, ISO broadcaster feature check, no elapsed-time anchor, stream-task teardown race, EOF not drained, probing the busy UART, baud rate asked after discovery, output filters ignored, pause ignored mid-chunk, stale setup data winning) and the critical gate converted the PR to draft at 20:48Z; most overlap my findings below. Verdict unchanged · **CI:** green · merges cleanly onto dev, not behind

**Summary**

New provider that broadcasts MA's PCM stream as an LE Audio (Auracast) broadcast through a UART Bluetooth controller, using `bumble` and `lc3py`. 15 files, +1595; whole diff read in two parts, 25 tests pass locally, ruff/mypy clean, no usage-policy issue (no provider audio exposed). The problems are in the setup flow, config handling and the playback lifecycle. The `lc3py @ git+https://github.com/google/liblc3.git@v1.1.3` requirement needs a maintainer decision (git-sourced, native build, no PyPI aarch64 wheel; Dockerfile already has a TODO to remove git/compilers). Copilot had not reviewed; Bot-MArley requested it at 20:34Z (accepted). Not auto-approvable: first-time contributor, adds requirements, XL.

**Copilot:** reviewed 829b144 at 20:43Z (8 CRITICAL, 3 PROBLEM, see the update above); requested 20:34:37Z by Bot-MArley.

**GPT review** (2 problems, both confirmed)

1. **problem, confirmed** ([setup_flow.py:54](https://github.com/music-assistant/server/blob/829b144e18117701e91a460f06a83b454b123c61/music_assistant/providers/auracast/setup_flow.py#L54)): reconfigure probes every serial port, including the one the running player is broadcasting on (a second HCI transport, power on/off).

````
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Reconfiguring probes the controller even while the player is broadcasting on it. Could you reuse the known capabilities or release the controller before probing?
````

2. **problem, confirmed** ([broadcaster.py:270](https://github.com/music-assistant/server/blob/829b144e18117701e91a460f06a83b454b123c61/music_assistant/providers/auracast/broadcaster.py#L270)): `_validate_controller` only checks LE Periodic Advertising; a BT 5.0 controller can have that without isochronous broadcasting, so setup accepts controllers where `create_big` fails on every play.

````
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

`_validate_controller` only checks LE Periodic Advertising support. Could you also check isochronous broadcaster support, so controllers that can't run `create_big` are rejected in setup?
````

**Claude review** (0 critical, 8 problems, 12 minor)

1. **problem**, [__init__.py:80](https://github.com/music-assistant/server/blob/829b144e18117701e91a460f06a83b454b123c61/music_assistant/providers/auracast/__init__.py#L80): `update_config` awaits the reload and then resumes the queue, but the player only returns later in the post-load discovery task, so the resume hits a missing queue/player and the settings save errors. The base `update_config` already reloads; remove the override.

````
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

`update_config` resumes the queue right after the reload, but the player is only registered again later by discovery, so the resume fails and saving a setting while playing shows an error. Could you drop the override? The base class reloads on changes and the player's `on_unload` stops playback.
````

2. **problem**, [__init__.py:68](https://github.com/music-assistant/server/blob/829b144e18117701e91a460f06a83b454b123c61/music_assistant/providers/auracast/__init__.py#L68): the `manufacturer_data` entry has no `validate=`, so an invalid value typed in provider settings makes `AuracastPlayer.__init__` raise in `discover_players` and the provider loads without a player.

````
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

The `manufacturer_data` config entry has no validation, so a bad value typed in settings makes the player fail to load. Could you add `validate=` (and one for the baudrate) here as well?
````

3. **problem**, [player.py:110](https://github.com/music-assistant/server/blob/829b144e18117701e91a460f06a83b454b123c61/music_assistant/providers/auracast/player.py#L110): every `play_media` tears down and rebuilds the broadcast (controller power cycle, new random static address), so receivers lose sync on every skip. Keep the broadcaster running until stop/unload with a stable address.

````
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Each `play_media` rebuilds the whole broadcast with a new random address, so receivers drop out on every track change. Could you keep the broadcaster running across `play_media` and tear it down only on stop/power-off/unload, with a stable address per instance?
````

4. **problem**, [player.py:222](https://github.com/music-assistant/server/blob/829b144e18117701e91a460f06a83b454b123c61/music_assistant/providers/auracast/player.py#L222): `_apply_volume` is a pure-Python loop over ~96k samples/s on the event loop; numpy is already a core dependency.

````
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

`_apply_volume` loops over every sample in Python (about 96k per second). Could you use numpy (`np.frombuffer(pcm, '<i2')`, scale, `astype`) instead?
````

5. **problem**, [setup_flow.py:52](https://github.com/music-assistant/server/blob/829b144e18117701e91a460f06a83b454b123c61/music_assistant/providers/auracast/setup_flow.py#L52): the same keys live in `setup_data` and `values`, and the merge lets the stale `setup_data` win, so reconfigure shows an old broadcast name and overwrites a later edit. Keep only setup-only data (port, `_controller_stack`) in `setup_data`.

````
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

`serial_port`, `broadcast_name`, `manufacturer_data` and `baudrate` are stored in both `setup_data` and `values`, and the merge `{**values, **setup_data}` lets the stale copy win (rename the broadcast in settings, then reconfigure: the form shows the old name and overwrites your edit). Could you keep only setup-only data in `setup_data` and leave the others as normal config entries?
````

6. **problem**, [setup_flow.py:124](https://github.com/music-assistant/server/blob/829b144e18117701e91a460f06a83b454b123c61/music_assistant/providers/auracast/setup_flow.py#L124): setup opens every serial port at 1 Mbaud and sends HCI reset/power traffic (up to 8 s per port); on HA installs this can hit in-use Zigbee/Z-Wave sticks. List ports, let the user pick one, and probe only that port.

````
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Setup probes every serial port on the host, which can disturb ports used by ZHA/zigbee2mqtt and can take long with several ports. Could you list the ports (`list_ports.comports()`), let the user choose, and probe only the selected one?
````

7. **problem**, [__init__.py:55](https://github.com/music-assistant/server/blob/829b144e18117701e91a460f06a83b454b123c61/music_assistant/providers/auracast/__init__.py#L55): `baudrate` is a free-text STRING entry, so `int(...)` raises `ValueError` on e.g. `"1M"` and breaks reconfigure and the settings page. Make it `INTEGER` with a range (changing the type after release would need a migration).

````
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

`baudrate` is a STRING entry, so a value like `1M` makes `int()` raise and breaks reconfigure and the settings page. Could you make it `ConfigEntryType.INTEGER` with a range now? Changing the type after release would need a migration.
````

8. **problem** (PR description): "New feature" is ticked instead of "New music/player/metadata/plugin provider", so the label and release notes are wrong; and `manifest.json` lacks `documentation` and `stage`.

````
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Could you tick only 'New music/player/metadata/plugin provider' in the PR description instead of 'New feature'? Also, `manifest.json` has no `documentation` link or `stage` (alpha/beta would fit a new hardware-specific provider).
````

9. **needs a maintainer decision**: the `lc3py @ git+...liblc3.git@v1.1.3` requirement (see summary).
10. **minor**: hard-coded macOS default `"/dev/cu.usbmodem112301"` (`__init__.py:36`, `player.py:87`); `default_value` built from `get_setup_value`; redundant `unload` override; three identical except branches in `broadcaster.py:193-203`; unused `sample_rate`/`frame_duration_us` fields; needless `async` on `_read_controller_stack`; `manufacturer = "Bluetooth SIG"`; undeclared `pyserial` dependency; dead `_validate_baudrate`; `except BaseException` + `isinstance` in `run_setup`; missing `strings.json` step title/description and `translation_key` for the "no controller" error; magic `timeout=8`.

**Prompt for a new Claude Code session**

```
Repo music-assistant/server, PR #7142 (Yagoor, head 829b144, base dev), provider music_assistant/providers/auracast. Fix: (1) remove the update_config and unload overrides in __init__.py; (2) validate manufacturer_data and make baudrate an INTEGER entry with a range, drop _validate_baudrate; (3) keep the broadcaster running across play_media with a stable address, stop only on stop/unload; (4) numpy for _apply_volume; (5) setup flow: keep only setup-only data in setup_data, list serial ports and probe only the chosen one, do not probe the port a running player uses, and check isochronous broadcaster support in _validate_controller; (6) add documentation and stage to manifest.json and strings for the controller step. Test: pytest tests/providers/auracast, then pre-commit run --all-files.
```

</details>


<details><summary>[server#6940 Add a similar artists Autoplay mode](https://github.com/music-assistant/server/pull/6940) `L` · almost ready · needs maintainer attention</summary>

**Update 2026-10-27T23:32Z:** re-reviewed head `74ff959` (the author reverted the shuffle docs commit; GPT and Gemini no findings; CI green; merges cleanly). Our shuffle request is settled: docs and strings no longer promise shuffling, and the code plays the artist's tracks in the same order as playing that artist. No problems. [Review posted](https://github.com/music-assistant/server/pull/6940#pullrequestreview-5675893857), no requested changes. Our inline thread 4394991918 can be resolved by a maintainer. Waiting for @MarvinSchenkel's re-review (asked by the author on Oct 27).

- Minor, already raised by Copilot ([4335531927](https://github.com/music-assistant/server/pull/6940#discussion_r4335531927), author declined), `queue_loader.py:795`: "the same way as playing that artist" is not exact when the queue already has shuffle or Smart Shuffle on, since this refill drops `plays_albums`. Defensible, maintainer call.
- Minor, already raised by Copilot ([4333307177](https://github.com/music-assistant/server/pull/6940#discussion_r4333307177), author declined with a reason), `autoplay.py:177`: queued artists are excluded by name only.


**Update 2026-10-27T22:32Z:** re-reviewed head `a3e7d07`. New commits: docs/strings now say that with shuffle on the similar artist's tracks are shuffled into the queue (`1a91cafd`), plus a dev merge (clean, not behind). **Requested change posted** ([review](https://github.com/music-assistant/server/pull/6940#pullrequestreview-5675403029)): `_fill_autoplay_similar_artist` calls `load()` without `shuffle` ([queue_loader.py:795](https://github.com/music-assistant/server/blob/a3e7d07b6690b0980e7c8e1153f36ec2fec6d467/music_assistant/controllers/player_queues/queue_loader.py#L795)), so tracks stay in resolved order, contradicting the new wording. GPT and Gemini both raised it; confirmed (the other autoplay modes at lines 594/677/746 also skip `shuffle`, so the simplest fix may be to change the wording). The earlier Copilot shuffle thread is superseded by this. CI is red on `tests/providers/sendspin/test_dsp_channel_alignment.py` (not touched by the PR, passes on dev): re-run the pytest shard. Marvin's re-review is still pending.


**Update 2026-10-27T19:32Z:** re-reviewed head `8fe7fdf`.

**Summary:** Adds a `similar_artists` Autoplay mode. When the queue runs low it takes the last track's first artist (resolved to its library copy), lists that artist's similar artists, skips any whose name already appears in the queue, and queues the first one that loads through the normal artist resolver, so the "Items to select" and "Order to play an artist in" settings apply. Disliked tracks are left out. The option is greyed out when no music provider offers similar artists. The PR was scoped down as @MarvinSchenkel asked on Oct 20 ([comment](https://github.com/music-assistant/server/pull/6940#issuecomment-6293035925)). It merges cleanly into dev (92 commits behind), CI is green, and GPT and Gemini found nothing. No confirmed critical or problem findings.

**Human reviews**
- @MarvinSchenkel (team), [Oct 20](https://github.com/music-assistant/server/pull/6940#issuecomment-6293035925): scope down to the similar-artist step and use the existing artist resolver. **Addressed**: the PR now does exactly that. The author asked for a re-review on [Oct 27 08:50Z](https://github.com/music-assistant/server/pull/6940#issuecomment-6437564972), and Marvin hasn't re-reviewed yet.
- @OzGav (team), [Oct 14](https://github.com/music-assistant/server/pull/6940#issuecomment-6157966682): merge conflicts. **Addressed** (resolved, and it merges cleanly now).

**Copilot** (latest review [on head 8fe7fdf7](https://github.com/music-assistant/server/pull/6940#pullrequestreview-5598092011)): 1 open thread.
- [CRITICAL] [Smart Shuffle can reorder the album-ordered refill](https://github.com/music-assistant/server/pull/6940#discussion_r4335531927). **Rejected**: the author replied that Autoplay leaves shuffle alone. That matches `_apply_shuffle` (`controller.py:2255`), which only settles shuffle for PLAY/REPLACE, so a manual ADD of an artist into a shuffled queue gets the same reordering. The thread is still unresolved on GitHub.
- Earlier [name-only artist match](https://github.com/music-assistant/server/pull/6940#discussion_r4333307177): the author's reasoning holds, because library and provider copies have different IDs. Accepted as is.

**Findings**
- Claude: 1 minor
  - minor, [config.py:380-383](https://github.com/music-assistant/server/blob/8fe7fdf72cee696b16fa1f4e585d6a85c1a16bd0/music_assistant/controllers/player_queues/config.py#L380-L383): the option is only enabled when a *music* provider has `SIMILAR_ARTISTS`. For library artists, `similar_artists()` falls back to metadata providers (e.g. Last.fm Recommendations), so a local-files-only setup with Last.fm would work, but the option is greyed out. This is the same pattern as the existing `similar` check, so it's minor.
- Copilot: 1 critical (rejected, see above)
- GPT: none
- Gemini: none

Ready-to-post comment (minor, optional):
```
The similar artists option is greyed out unless a music provider supports SIMILAR_ARTISTS, but for library artists `similar_artists()` also falls back to metadata providers such as Last.fm Recommendations. A local-files setup with Last.fm could use this mode, so it might be worth also counting metadata providers with that feature here (non-blocking).
```

**Next step:** a maintainer re-reviews and merges, ideally @MarvinSchenkel since he asked for the rescope. Someone also needs to resolve the open Copilot shuffle thread, which is held by the critical-gate.
</details>


<details><summary>[server#6901 Add AI generated covers and descriptions to the Playlist Metadata provider](https://github.com/music-assistant/server/pull/6901) `XL` `behind dev` `no GPT review` 🟡 5d `open maintainer point` · almost ready (reviewed on 62bc569) · needs maintainer attention</summary>

**Update 15:32Z:** new head `62bc569` (one commit, answering Copilot's last two points). `get_playlist_metadata` marks the playlist while it runs (`refreshing()`), and the worker's `_refresh_playlist` waits for those runs before applying a new cover or description; a preview style that finds the image engine unreachable or rate limited pauses it, and the other styles and later previews are skipped. Tests added; no deadlock path (the three `_refresh_playlist` callers run in the worker or hourly pass, not inside `get_playlist_metadata`). Copilot reviewed the head: no open issues, one 'previously missed' CRITICAL (`hass/__init__.py:732`, an HA image-download 429 is not mapped to `RateLimited`): **rejected**, the download is a local signed fetch from HA's media endpoint, which doesn't rate limit, and generation limits arrive on the `generate_image` service call; at most minor. GPT: failed (401). [Review posted](https://github.com/music-assistant/server/pull/6901#pullrequestreview-5654673243), no requested changes. Open for the maintainers: chrisuthe's HA 'use for AI services' question and whether to split this XL PR.

**Update 20:50Z:** out of draft again with head `055f1c1`. The two commits since 839144b only turn a failing image download into an outage or rate limit (HA and openai_compatible, `helpers.py:121-130`: 429 raises `RateLimited` with the Retry-After backoff, 408/5xx raises `ProviderUnavailableError`, the signed link stays out of the message); `ai.py` already handles both so the engine pauses. This answers Copilot's last open point; tests added. No new findings. Still open for the maintainers: chrisuthe's question on the HA "use for AI services" scope and whether to split the descriptions part out of this XL PR. Copilot has not reviewed 055f1c1 and the review request did not take effect. GPT failed again (auth 401).

**Update 05:31Z:** converted to draft with new head 05ea062 (superseded by the update above).

**Update 04:35Z:** new head 839144b (one commit, +193/-35 in `ai.py` and its tests). A rate-limited or unreachable text engine is now paused per engine (`image`/`text`) and also holds covers that need a concept (`_paused_for`), previews skip a paused text engine, and a cover or description already made is put back at once without using a slot of the hourly limit. This answers the two "previously missed" items in Copilot's review of 38e8b7a. No new problems found. GPT: 1 minor, confirmed (multi-line docstrings with param lists on private helpers; the three it cites predate this commit but the new `_pause_if_unreachable` and `_paused_for` do the same). Copilot requested on the new head at 04:35Z (accepted, on the timeline). CI not re-checked. Verdict unchanged: almost ready.

Optional comment for the minor finding:

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

The new private helpers `_pause_if_unreachable` and `_paused_for` (and `_queue_missing_cover` / `_queue_missing_description`) have multi-line docstrings with `:param:` lists or return notes. For private methods a one-line docstring is enough.
```

**Update 00:35Z:** new head 38e8b7a (one commit). A preview that is storing its reservation when the provider unloads now asks no text engine (checks `_stopped` after the reservation, and the description and renders are cancelled together on unload); this fixes the CRITICAL Copilot raised on 30be262, with a parametrized test. CI green. Copilot requested on the new head at 00:33Z (accepted, confirmed on timeline). GPT: 1 minor, confirmed (multi-line docstrings with param lists on private helpers such as `_record_failure`, `ai.py:978`). Verdict unchanged: almost ready (open design points for the maintainers).

**Update 15:31Z:** new head 30be262 (two small commits after afccae4). The AI cover is now returned in the metadata ahead of the playlist's other images instead of mutating `playlist.metadata.images` in place (this resolves Copilot's earlier 'not saved' finding); a test and a fake-reply fix accompany it. Copilot reviewed 30be262: no open issues, plus one 'previously missed' CRITICAL in unchanged code (`ai.py:1092`, a preview description can start a paid text request after unload). That needs the user to press Preview at the moment the provider unloads, so I rate it minor (an optional `_stopped` check). CI green. Verdict unchanged; chrisuthe's scope question below is still open. No GPT review.

**Update 13:32Z:** no new commit (head afccae4). chrisuthe (maintainer) commented at 12:47Z that HA providers (e.g. Frigate's integration) now offer a per-provider option for being used as an AI service, and asked whether to explore that too. It is a scope question for the maintainers (in scope or a follow-up PR), not a changes-requested review. Copilot's agentic review of afccae4 timed out, so the head has no valid Copilot review. Verdict and status unchanged.


**Author:** ryanmac8 · **Head:** `afccae4a` · **CI:** green (All check runs on afccae4 succeeded (lint, test, pytest 1-3/3, audit, provider-scope, CodSpeed); auto-approve, re-cut and back-sync were skipped. mergeable_state is 'blocked' because a required review) · **Attention since:** 2026-10-21T04:14:15Z

**Summary**

The head is the same as at the last triage (afccae4). The author answered all of Copilot's 2026-10-20 CRITICALs on 10-20/10-21. The OpenAI image path now asks for inline b64_json and only downloads links on the exact configured origin, with no redirects followed, and I confirmed this in code. The author also dropped the tracks.py stats change, as MarvinSchenkel asked. Copilot's partial Lite review of the head has 2 findings, both not valid. CI is green, the PR merges cleanly into dev (41 commits behind), and no migration is needed: only new config keys with defaults. The previous verdict still holds: almost ready, with only minor findings, and the next move is the maintainers'.

**Next move:** MarvinSchenkel/maintainers: decide on the open design points (image engines gated on AI_QUERY with no feature of their own; whether to split the descriptions part out of this XL PR) and review. The optional _get_font dedup can go in as one commit.

**Copilot:** Copilot's latest review (2026-10-21T05:32Z) covers the head afccae4, but at 'Lite' effort and with a warning that the full agentic review timed out, so it is a partial review. It resolves the 3 CRITICALs from the 2026-10-20 reviews of 89f3b14 (mDNS, scheme enforcement, preview cancel on unload). I checked those at head: the custom resolver is gone, links are only fetched from the exact configured scheme, host and port through mass.http_session with allow_redirects=False, and stop() cancels the preview renders while render() checks _stopped. It raises 2 new findings, both not valid: (1, High) the in-place AI cover might not be saved, but the enrichment caller stores the whole mutated playlist with overwrite=True; (2, Medium) the test read mock switches between body and b"" on purpose so one response can be reused. Neither is tagged CRITICAL, so the critical-gate left the PR ready for review.

**Questions for maintainers**

- Image engines have no ProviderFeature of their own and are collected from AI_QUERY plugins (helpers/plugin_engines.py get_image_engines; models/plugin.py). Should the models package get a separate image feature first, or is this OK for now?
- This XL PR (+5544) bundles AI covers, AI descriptions, a preview UI and image engines in two plugins. Should descriptions, or the hass/openai image engines, go in a separate PR?
- The author's 2026-10-20 question (inline-only vs link download) is answered by the author's own 10-21 change, which supports both with a strict same-origin download. A maintainer may still want to confirm that LiteLLM in front of BFL/fal.ai (CDN links) failing with a clear error is acceptable.

**Review** (Claude: 0 critical, 0 problem, 3 minor)

1. **minor** (Copilot), [music_assistant/providers/playlist_metadata/__init__.py](https://github.com/music-assistant/server/blob/afccae4a2887a51d87c45e0014ad8ad51e8cf242/music_assistant/providers/playlist_metadata/__init__.py#L238): Copilot (High, on afccae4): the AI cover is set on playlist.metadata.images in place and may not be returned, so it might not be saved. Assessed as not valid: the only caller, MetadataController._update_playlist_metadata (controllers/metadata/enrichment.py:~483), mutates the same Playlist object and stores it with update_item_in_library(..., overwrite=True), so in-place changes are persisted. The worker path goes through the same update_metadata(force_refresh=True). No change needed; the thread can be resolved.

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

I checked this one against the only caller. `_update_playlist_metadata` in `controllers/metadata/enrichment.py` passes in the library playlist, applies any returned metadata to it, and then stores that whole playlist with `update_item_in_library(..., overwrite=True)`, so the in-place cover is saved. No change is needed here and the thread can be resolved. (https://github.com/music-assistant/server/pull/6901/files)
```

2. **minor** (Copilot), [tests/providers/openai_compatible/test_provider.py](https://github.com/music-assistant/server/blob/afccae4a2887a51d87c45e0014ad8ad51e8cf242/tests/providers/openai_compatible/test_provider.py#L1046): Copilot (Medium, on afccae4): the `_json_response` read mock switches between body and b"" on each call. Assessed as not a real issue: the switching is on purpose (the inline comment says so), because some tests reuse one mock response for several requests, and `_read_limited` reads each response until b"" once. It can't hide a bug in the current code.

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

The switching in `_json_response` is on purpose: some tests reuse one fake response for several requests, and `_read_limited` reads each response once until it gets `b""`. A mock that returned the body only once would break those tests without catching anything new. No change needed here. (https://github.com/music-assistant/server/pull/6901/files)
```

3. **minor** (Claude), [music_assistant/providers/playlist_metadata/ai.py](https://github.com/music-assistant/server/blob/afccae4a2887a51d87c45e0014ad8ad51e8cf242/music_assistant/providers/playlist_metadata/ai.py#L1720): `_get_font` in ai.py copies the existing `_get_font` in playlist_metadata/__init__.py line for line (same font paths and fallback). Keep one copy, for example by importing it from .ai in __init__.py, which already imports from .ai.

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

`_get_font` in `ai.py` is a copy of the `_get_font` that already exists in `playlist_metadata/__init__.py`, with the same font paths and fallback. Could you keep only one? `__init__.py` already imports from `.ai`, so it can import the helper from there and drop its own copy. (https://github.com/music-assistant/server/pull/6901/files)
```

4. **minor** (Claude), [tests/providers/playlist_metadata/test_ai.py](https://github.com/music-assistant/server/blob/afccae4a2887a51d87c45e0014ad8ad51e8cf242/tests/providers/playlist_metadata/test_ai.py#L143): Test name `test_bold_prompt_matches_the_cronicle_script` (docstring: 'reproduces the original prompt') points at the author's private Cronicle script, which means nothing in this repo.

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

`test_bold_prompt_matches_the_cronicle_script` refers to a script that isn't part of this repo, so future readers won't know what it means. A name like `test_bold_prompt_is_built_from_the_preset` would say what the test checks. (https://github.com/music-assistant/server/pull/6901/files)
```

5. **minor** (Claude), [music_assistant/providers/playlist_metadata/ai.py](https://github.com/music-assistant/server/blob/afccae4a2887a51d87c45e0014ad8ad51e8cf242/music_assistant/providers/playlist_metadata/ai.py#L1293): Many private methods carry multi-line docstrings with :param: lists, and some describe internals, e.g. `_record` ('recorded before anything is awaited, so a check ... happen as one step'), `_backing_off`, `_failed`, `_record_failure`, `_reserve`, `_throttle_delay`, `_available`, `_process`, plus `_download`/`_read_limited` in openai_compatible/helpers.py and `_fetch_image` in hass. The house style asks for one-line docstrings on private methods, with internals in inline comments.

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Several private methods in `ai.py`, such as `_record`, `_backing_off`, `_failed` and `_reserve`, have multi-line docstrings with `:param:` lists, and some explain how they work inside. The project style keeps docstrings on private methods to one line and puts details about internals in inline comments where they are needed. Trimming these would make the new module read more like the rest of the codebase. (https://github.com/music-assistant/server/pull/6901/files)
```

**Suggested fix**

```diff
--- a/music_assistant/providers/playlist_metadata/__init__.py
+++ b/music_assistant/providers/playlist_metadata/__init__.py
@@
-from .ai import PREVIEW_KEYS, AIArtwork
+from .ai import PREVIEW_KEYS, AIArtwork, _get_font
@@
-def _get_font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
-    """Return a TrueType font at the given size, falling back to Pillow's built-in."""
-    font_search_paths = [
-        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
-        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
-        "/System/Library/Fonts/Helvetica.ttc",
-        "/Library/Fonts/Arial Bold.ttf",
-        "/Windows/Fonts/arialbd.ttf",
-    ]
-    for path in font_search_paths:
-        if Path(path).exists():
-            try:
-                return ImageFont.truetype(path, size)
-            except OSError:
-                pass
-    try:
-        return ImageFont.load_default(size=size)
-    except TypeError:
-        return ImageFont.load_default()
--- a/tests/providers/playlist_metadata/test_ai.py
+++ b/tests/providers/playlist_metadata/test_ai.py
@@
-async def test_bold_prompt_matches_the_cronicle_script(
+async def test_bold_prompt_is_built_from_the_preset(
```

**Prompt for a new Claude Code session**

```
Repository: music-assistant/server, PR #6901 (branch feature/ai-artwork-provider-862 on the fork ryanmac8/server, base dev). Title: "Add AI generated covers and descriptions to the Playlist Metadata provider".

Two small cleanups, no behaviour change:
1. `music_assistant/providers/playlist_metadata/ai.py` adds a `_get_font(size)` helper that is a line-for-line copy of the existing `_get_font` in `music_assistant/providers/playlist_metadata/__init__.py` (same font paths, same fallback). Keep only one copy. Because `__init__.py` already imports from `.ai`, keep the helper in `ai.py`, delete the copy in `__init__.py`, and import it there (`from .ai import PREVIEW_KEYS, AIArtwork, _get_font`). Check that no import cycle is introduced and that every `_get_font` call site in `__init__.py` still resolves. If you prefer, rename it to a public `get_font` instead.
2. In `tests/providers/playlist_metadata/test_ai.py`, rename `test_bold_prompt_matches_the_cronicle_script` to something that does not point at a private script, for example `test_bold_prompt_is_built_from_the_preset`, and update its docstring ("reproduces the original prompt") to match.

Test it: `pytest tests/providers/playlist_metadata -q`, then `pre-commit run --all-files`. Do not push or comment on GitHub without the developer's explicit consent.
```

</details>

<details><summary>[server#7235 Hold both queues' playback locks while a queue is transferred](https://github.com/music-assistant/server/pull/7235) `XL` `draft` `open maintainer point` · almost ready · needs maintainer attention</summary>

**Update 13:38Z:** head unchanged (6442a50), out of draft again; author replied to Copilot's last critical (nested leadership handover can stall up to 120 s then ResourceBusyError) calling it a known limit. No confirmed problem from GPT/Gemini (only docstring minors, controller.py:316 and :3346). Maintainer decisions open: serialising multi-player lock commands, accepting that limit, README Locking paragraph. Verdict almost ready.


**Update 2026-10-27T23:32Z:** reviewed head `6442a50` in full (two halves). The author fixed Copilot's four lock-ordering and handover points and our mypy point; the merge is clean, CI is green, GPT and Gemini found only two minor docstring points (both confirmed). No critical issues, no problems. [Review posted](https://github.com/music-assistant/server/pull/7235#pullrequestreview-5675899284), no requested changes. Copilot has not reviewed this head yet (requested 23:38Z, accepted).

**Open maintainer point:** the author asks @MarvinSchenkel whether it is acceptable that a server-wide turn lock serialises all queue transfers, so an unrelated transfer can wait up to 120 s (`PLAYER_LOCK_STRICT_TIMEOUT`) behind one stuck on a busy player, then fail with `ResourceBusyError`. Not auto-approvable (XL, core controller).

**Minor (not posted):**
1. `players/controller.py:315-339`: the `get_playback_locks` docstring explains the turn, lock order and re-take mechanics; keep what a caller needs.
2. `players/controller.py:3343-3346`: private `_playback_lock_order` docstring has a `:param:` list; one line is enough.
3. `player_queues/controller.py:1340`: hard-to-parse comment. Suggested: "release the source: a group target starts its members in separate tasks, which may need the source's lock."
4. `tests/controllers/players/test_player_grouping.py` ~1074: `test_ad_hoc_leadership_transfer_holds_both_leaders_until_the_resume` never calls `set_initialized()`, so `synced_to` stays `None` and the test does not set up the case in its docstring; also private test helpers `_with_real_locks` and `_play_action` sit between tests, and `test_playback_locks_run_two_transfers_across_a_regroup_in_turn` relies on wall-clock sleeps and repeats the ungroup test.

Ready-to-post comment for item 1:

```
The docstring explains how the turn and lock order work; callers only need what gets locked, `strict`, the release callable and what it raises. The mechanics could move to inline comments.
```

---


**Update 2026-10-27T18:34Z:** Head 964c636 (out of draft). Review of this head posted (<https://github.com/music-assistant/server/pull/7235#pullrequestreview-5672471364>): 1 requested change, the mypy error at `tests/controllers/players/test_playback_locks.py:178` (`MockPlayer` gets a `PlayerProvider`, expects `MockProvider`), which is why lint is red. Minor, not posted: the helper is generic for one caller with two players; `get_playback_locks` docstring explains internals; `_playback_lock_order` has a multi-line `:param:` docstring (GPT and Gemini confirmed); README paragraph is long. Copilot only reviewed 0fa7f83, re-requested 18:39Z; its 2 criticals look fixed with regression tests. GPT and Gemini: minor only.


**Update 2026-10-27T13:55Z:** new PR by mnestrud (contributor), head `0fa7f83`, reviewed in full: no critical issues, no problems, 3 minor. Merges cleanly (12 commits behind dev), CI green. Copilot review requested at 13:45Z (accepted, shows as a review_requested event). GPT failed (401), `no GPT review`; not auto-approvable (touches core controllers). Feedback: [review](https://github.com/music-assistant/server/pull/7235#pullrequestreview-5668044158) (looks good, no requested changes).

Adds `PlayerController.get_playback_locks` (several players' locks in a deadlock-safe order, with early release) and runs `transfer_queue` under the source and target locks; 8 new tests plus a README paragraph. No realistic deadlock found against the existing lock paths.

**Human reviews:** none. Open: the author's README question to @MarvinSchenkel in the description (waiting on Marvin).

**Minor (not posted):** the `get_playback_locks` docstring (controller.py:312-328) explains internals and could be 3 lines; the comment at controller.py:338 restates the annotation; the helper is ~70 lines for one caller (KISS note, justified by the early release).

</details>

<details><summary>[server#7124 Keep same-name artists on one streaming provider apart via MusicBrainz](https://github.com/music-assistant/server/pull/7124) `L` `behind` · almost ready · needs maintainer attention</summary>

**Update 2026-10-28T01:32Z:** GPT and Gemini results arrived. Both flag the multi-line private docstrings in `artists.py` (minor, confirmed). Gemini's `BYPASS_CACHE` point on `musicbrainz/api_client.py` `get_url_data` (manual `cache.get` ignores the contextvar) is **rejected**: nothing sets `BYPASS_CACHE` for that call, so it isn't a realistic failure. Verdict unchanged.


**Update 2026-10-27T19:32Z:** re-reviewed head `3ac44a4`.

**Keep same-name artists on one streaming provider apart via MusicBrainz** by @OzGav (team), L (884+/14-, 9 files), bugfix, 89 commits behind dev but merges cleanly, CI green.

When a name-only artist match hits a library artist that already holds a *different* id on the same streaming provider, the PR looks up the missing MBID(s) through the provider URL on the MusicBrainz mirror and rejects the match only if MusicBrainz links them to different artists. Unknown/ambiguous/failed lookups or no MusicBrainz provider keep the old name match. Adds `log_once`, `MUSICBRAINZ_WEB_URL`, `get_mbids_by_url`, and a URL lookup cache that keeps settled answers 30 days and unknown/ambiguous ones 1 day.

**Verdict: almost ready, needs maintainer attention.** No confirmed bugs. The one open point is @MarvinSchenkel's: `_artist_url` puts provider-specific code (`apple_music` storefront) in the generic artists controller (https://github.com/music-assistant/server/blob/3ac44a43d37afe3be9d5e225f292950fd46fa093/music_assistant/controllers/music/media/artists.py#L2395). @OzGav replied on 2026-10-22 with a precedent in the MusicBrainz provider and offered to move it into a `canonical_mapping_url` helper in `helpers/uri.py`. Marvin hasn't answered yet.

#### Human reviews
| Who | Point | State |
|---|---|---|
| @MarvinSchenkel | "A generic controller cannot know about any specific provider implementations" on `_artist_url` ([r4346641063](https://github.com/music-assistant/server/pull/7124#discussion_r4346641063)) | **open**: author proposed a helper and is waiting for Marvin's go-ahead |
| Bot-MArley (earlier run, this head) | drop `backport-to-stable` (depends on dev-only code) | addressed: the label has been removed |

Copilot: latest review (5600991150) covers head 3ac44a43, "Approval recommended", no open issues. Its earlier points were all fixed except "Resolve recovered MBIDs before inserting differently named artists" ([r4337197972](https://github.com/music-assistant/server/pull/7124#discussion_r4337197972)), which the author declined with reasons. I agree it's a rare case, and the result is a duplicate the user can merge, not a wrong merge.

Support issue: music-assistant/support#6832. No backlog issue.

#### Findings
**Claude:** no critical or problem findings. Minor:
- [artists.py#L115](https://github.com/music-assistant/server/blob/3ac44a43d37afe3be9d5e225f292950fd46fa093/music_assistant/controllers/music/media/artists.py#L115): the 4-line comment on `_match_lookups` repeats `_ArtistLookups`. 1 line is enough.
- [artists.py#L1993](https://github.com/music-assistant/server/blob/3ac44a43d37afe3be9d5e225f292950fd46fa093/music_assistant/controllers/music/media/artists.py#L1993), [#L2036](https://github.com/music-assistant/server/blob/3ac44a43d37afe3be9d5e225f292950fd46fa093/music_assistant/controllers/music/media/artists.py#L2036): the private `_same_provider_other_ids` and `_mbid_by_mapping` have multi-line docstrings with `:param:` lists.
- `get_mbid_by_url` (used by album/track/artist identification) now goes through `get_url_data`, so unknown URLs are re-asked after 1 day instead of 30. This is intended and only hits our own mirror. FYI only.

**GPT:** 1 minor, confirmed (private docstrings with param lists, same as above).
**Gemini:** 3 minor. `_match_lookups` comment: confirmed (same as above). Private docstrings: confirmed for the two helpers. The `_confirm_library_candidate` override can keep a short multi-line docstring like its base hook. `get_url_data` docstring explains cache expiry: rejected, because how stale an answer can be is relevant to callers.

Ready-to-post minor comments:
```
artists.py L115: This comment repeats what `_ArtistLookups` already says. Something like `# MusicBrainz lookups per artist object being added, see _ArtistLookups` is enough.
```
```
artists.py L1993 / L2036: Private helpers get a one-line docstring here. Could you drop the `:param:` lists on `_same_provider_other_ids` and `_mbid_by_mapping`?
```

#### Fix for the open point (if Marvin agrees with the helper)
```diff
--- a/music_assistant/helpers/uri.py
+++ b/music_assistant/helpers/uri.py
@@ def apple_storefront_from_url(url: str) -> str | None:
+def canonical_mapping_url(
+    provider_domain: str, media_type: MediaType, item_id: str, url: str | None
+) -> str | None:
+    """Return the public URL of a provider mapping in the form MusicBrainz links to it."""
+    storefront = apple_storefront_from_url(url) if url else None
+    return canonical_provider_url(provider_domain, media_type, item_id, storefront)
--- a/music_assistant/controllers/music/media/artists.py
+++ b/music_assistant/controllers/music/media/artists.py
-        if (url := _artist_url(mapping)) is None:
+        if (
+            url := canonical_mapping_url(
+                mapping.provider_domain, MediaType.ARTIST, mapping.item_id, mapping.url
+            )
+        ) is None:
@@
-def _artist_url(mapping: ProviderMapping) -> str | None:
-    """Return the streaming artist URL of a provider mapping, in the form MusicBrainz links it."""
-    storefront = None
-    if mapping.provider_domain == "apple_music" and mapping.url:
-        storefront = apple_storefront_from_url(mapping.url)
-    return canonical_provider_url(
-        mapping.provider_domain, MediaType.ARTIST, mapping.item_id, storefront
-    )
```
(`apple_storefront_from_url` already returns None for non-Apple hosts, so no domain check is needed. The MusicBrainz provider at `provider.py` ~L1184 can use the same helper.)

Prompt for a new Claude Code session:
```
In music-assistant/server, check out the branch of PR #7124 (claude/upbeat-babbage-z0of77). A maintainer asked that the generic artists controller not contain provider-specific code. In music_assistant/helpers/uri.py add
`canonical_mapping_url(provider_domain: str, media_type: MediaType, item_id: str, url: str | None) -> str | None`
that returns canonical_provider_url(provider_domain, media_type, item_id, apple_storefront_from_url(url) if url else None), with a one-line docstring. apple_storefront_from_url already returns None for non-Apple hosts. Replace the module-level `_artist_url` in music_assistant/controllers/music/media/artists.py with a call to it (MediaType.ARTIST, mapping.url) and drop the now-unused imports. Use the same helper in music_assistant/providers/musicbrainz/provider.py where it builds the storefront for apple_music before canonical_provider_url (around reverse URL lookup, ~line 1184). Keep the existing qobuz skip there. Add a colocated test for the helper in tests/ (Apple URL with storefront, Apple without url -> None, Deezer). Also trim the 4-line comment on `self._match_lookups` to one line and make the docstrings of `_same_provider_other_ids` and `_mbid_by_mapping` one line without :param: lists. Run pytest on tests/controllers/music/test_artists_same_name.py and tests/providers/musicbrainz, then `pre-commit run --all-files`. Commit; do not push.
```

</details>


<details><summary>[frontend#2999 Show same-named artists in search results](https://github.com/music-assistant/frontend/pull/2999) `M` 🟡 5d · almost ready · waiting for author</summary>

**Update 2026-10-29T03:44Z:** force-push at 02:46Z (rebased onto main, squashed to 2 commits); file contents are identical to the earlier head, 0 behind main. CI green. GPT: no findings. Sage: provider-icon scope point rejected (it answers stvncode's request), duplicated dedupe logic confirmed as minor. stvncode's 10-15 point still waits on his acceptance. Nothing to post.

**Update 16:33Z:** head df91f8c is a merge of main by pierosavi; PR files identical to c15df94. CI green, 0 behind main. The 3 minor findings still hold (`<div>` inside `<button>` at `MediaSearch.vue:65`, stale comment above `NAME_DEDUPE_EXEMPT_TYPES`, duplicated dedupe key across `MediaSearch.vue`/`CommandCenter.vue`). GPT: no findings. Copilot re-requested for the head; its review of c15df94 had no open issues. stvncode's earlier question was addressed by the provider icons.

**Update 05:31Z:** Copilot reviewed head c15df94 at 04:38Z: "Approval recommended", no open issues (its one earlier finding is resolved). With GPT's no findings and my 3 minor findings, the verdict is now ready to merge (behind main only; no maintainer has requested changes).

**Update 04:35Z:** new head c15df94 (one commit): the provider icon wrapper is now Tailwind (`flex shrink-0 items-center justify-center`), which resolves Copilot's only finding on b08d457; the grid keeps one scoped column rule. New test for the icons in MediaSearch, ProviderIcon mocks in the quiz setup tests. Minor leftover: a `<div>` inside a `<button>` is invalid HTML (use a `<span>`). GPT: no findings. Copilot requested on the new head at 04:35Z (accepted). Verdict unchanged: almost ready.

**Author:** NasaGeek · **Head:** `b08d457c` · **CI:** green (Verify, Lint, Test (4 shards), Build and Test and Lint all pass on b08d457. auto-approve was skipped.) · **Attention since:** 2026-10-21T04:57:19Z

**Summary**

Artists are now exempt from name-based dedupe in CommandCenter and MediaSearch, so same-named artists show as separate results. Library and provider copies of the same artist are still merged by provider mapping in useProgressiveSearch. In the second commit, MediaSearch (party guest search and music quiz) now shows a provider icon on each row, which answers stvncode's review comment about telling rows apart. This matches what CommandCenter already does. Tests cover both components, and the quiz tests only gained a ProviderIcon mock. CI is green and the PR merges cleanly into main. The remaining findings are minor: a stale comment, a <div> inside <button> with new scoped CSS, and duplicated dedupe logic.

**Next move:** Maintainer (stvncode) checks that the provider-icon follow-up resolves his comment and merges. The minor findings are optional.

**Copilot:** review on b08d457 (07:46Z) is "Changes recommended" with one low-severity finding: the new scoped `.media-search-result-provider` rule should be Tailwind utilities (`flex shrink-0 items-center justify-center`), per the frontend CLAUDE.md. It matches my own minor finding on the same CSS. The earlier review on 8f53d99 had no findings.

**Questions for maintainers**

- The PR body has a single image labeled 'Before/After', and a later comment shows only the after state of the provider icons. frontend CLAUDE.md requires both before and after screenshots. Is that enough, or should we ask for a separate before screenshot?

**Review** (Claude: 0 critical, 0 problem, 3 minor)

1. **minor** (Claude), [src/components/MediaSearch.vue](https://github.com/music-assistant/frontend/blob/b08d457c4080015e5cff1e965554113ab31ead24/src/components/MediaSearch.vue#L231): The comment above dedupeKey still says 'The results show no provider information', but this PR now adds a provider icon to every row, so the stated reason for collapsing is out of date.

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

The comment above `dedupeKey` still says the results show no provider information. Since rows now show a provider icon, that is no longer true. Could you reword it so it explains why tracks and albums are still collapsed by name? https://github.com/music-assistant/frontend/pull/2999/files
```

2. **minor** (Claude), [src/components/MediaSearch.vue](https://github.com/music-assistant/frontend/blob/b08d457c4080015e5cff1e965554113ab31ead24/src/components/MediaSearch.vue#L65): The new provider-icon wrapper is a <div> inside a <button>, and a button allows only phrasing content. It is also styled through a new scoped CSS class, where the CLAUDE.md rule is Tailwind first. CommandCenter uses `flex shrink-0 items-center` for the same thing.

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Small one: the provider-icon wrapper is a `<div>` inside a `<button>`, which is not valid HTML. A `<span class="flex shrink-0 items-center justify-center">` would fix that. It would also replace the new `.media-search-result-provider` scoped CSS, since our guidelines prefer Tailwind utilities. https://github.com/music-assistant/frontend/pull/2999/files
```

3. **minor** (Claude), [src/components/CommandCenter.vue](https://github.com/music-assistant/frontend/blob/b08d457c4080015e5cff1e965554113ab31ead24/src/components/CommandCenter.vue#L594): NAME_DEDUPE_EXEMPT_TYPES and dedupeKey are now defined identically in CommandCenter.vue and MediaSearch.vue, apart from the version suffix. The duplication was there before this PR, but CLAUDE.md asks for pure functions in src/helpers/ with a colocated test. This is optional and could be a follow-up.

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

`NAME_DEDUPE_EXEMPT_TYPES` and `dedupeKey` are now copied into both CommandCenter and MediaSearch. The duplication was already there, so this is not blocking. A shared helper in `src/helpers/` with a small test would keep the two searches from drifting apart, and that could be a follow-up. https://github.com/music-assistant/frontend/pull/2999/files
```


**Update 2026-10-29T14:06Z:** Human reviews: pierosavi (Team) commented at 13:37Z (open, waits on the author): the same-named artists look good now, but for a real guest session the provider icons are empty because only `fetchProviders()` runs and `providerManifests` is never loaded; asks to load the manifests for guests and to use a `<span>` instead of the `<div>` in the `<button>`. stvncode's earlier point is still not accepted. Head unchanged, nothing new to post.
</details>

<details><summary>[server#7076 Add optional OpenID Connect authentication](https://github.com/music-assistant/server/pull/7076) `XL` `merge conflict` · not ready yet · waiting for author</summary>

**Author:** ashtonian · **Head:** `6b5beb79` · **CI:** lint and test green · **Merge conflict:** `pyproject.toml`, `requirements_all.txt` · **Last activity:** 2026-10-21T03:51Z

**Summary**

Adds OIDC sign-in (discovery, PKCE, ID-token checks, back-channel logout, group-role mapping, deployment bootstrap): 33 files, +5664/-123, about 2.7k source lines and 3.8k test lines. Core protocol handling looks careful, but `models` is pinned to the author's fork (which also causes the merge conflict), Copilot's open websocket re-auth finding is valid, and the scope is far too broad for one PR. One existing test (`test_redirect_validation`) was changed to pass against a cross-cutting HTTPS-downgrade rule.

**Next move:** The author drops the fork pin, fixes the websocket re-auth path and splits the PR. Open question for the maintainers: land on the current LoginProvider or wait for the auth-provider framework (backlog#185/#189), and should the new auth.db tables go through DB_SCHEMA_VERSION?

**Copilot:** Review on the head has 2 open: [CRITICAL] failed websocket re-auth keeps the event subscription (valid, I agree), [PROBLEM] fork-pinned models and unreleased frontend companion (valid). No test covers the re-auth case.

**Claude review** (1 critical, 4 problem, 5 minor)

1. **critical**, [pyproject.toml](https://github.com/music-assistant/server/blob/6b5beb7936d55a2bc0bf16cac33bb28e85893e7b/pyproject.toml#L30): music-assistant-models is pinned to a commit on the author's personal fork (git+https://github.com/ashtonian/music-assistant-models@82a0865...), mirrored in requirements_all.txt. This cannot ship (supply chain + not installable from PyPI), it is the cause of the merge conflict with dev (models 1.1.226 / frontend 2.17.347), and the frontend companion (frontend#3011) is unreleased so users would not see an OIDC button. Copilot flags the same.

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

The models dependency points at a commit on a personal fork, which we can't ship. This needs music-assistant/models#439 released and pinned to that version here (and in requirements_all.txt), rebased on current dev, which also clears the merge conflict.
```

2. **problem**, [music_assistant/controllers/webserver/auth.py](https://github.com/music-assistant/server/blob/6b5beb7936d55a2bc0bf16cac33bb28e85893e7b/music_assistant/controllers/webserver/auth.py): Scope/KISS: ~2.7k non-test lines (plus ~3.8k test lines) bundle core OIDC login with a deployment-file admin bootstrap (MASS_OIDC_CONFIG_FILE overriding base_url), back-channel logout with two new durable tables, group-to-role sync, a websocket session_revision re-validation loop, an HTTPS-downgrade rule in the shared redirect helper, new last-admin guards on disable/delete user, a second sqlite connection and a locking-mode change for auth.db, and run_to_completion wrappers throughout. Much of this is generic auth hardening unrelated to OIDC. Very hard to review and maintain; the author himself asks whether to align with the planned auth-provider framework (backlog#185/#189) first. Suggest a minimal first PR: discovery + code/PKCE + ID-token validation + linked user creation, with bootstrap, back-channel logout, role mapping and the generic hardening as separate follow-ups.

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

This is a lot to land in one go: core OIDC login plus deployment bootstrap, back-channel logout, group-to-role sync and several generic auth hardening changes (websocket re-validation, redirect downgrade rule, last-admin guards, auth.db locking). Could you split it so the first PR is only the core sign-in flow and the rest follows as focused PRs? That also makes it easier to decide how it fits the planned auth-provider framework.
```

3. **problem**, [music_assistant/controllers/webserver/websocket_client.py](https://github.com/music-assistant/server/blob/6b5beb7936d55a2bc0bf16cac33bb28e85893e7b/music_assistant/controllers/webserver/websocket_client.py#L507): Agree with Copilot's latest open finding: if an already-authenticated socket sends a second auth command and that token is revoked during the new re-validation loop, the handler clears _authenticated_user/_token_id and unregisters but leaves the earlier event subscription active, and a None user means no player filter, so restricted events can leak. Narrow race, but a new privilege leak introduced here. Simplest fix: close the connection (or reject auth on an already-authenticated socket) instead of clearing state.

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

When re-validation fails here on a socket that was already authenticated, the old event subscription stays active while the user is cleared, so player filtering no longer applies. Closing the connection on this path (or refusing a second auth command) would avoid that without extra bookkeeping.
```

4. **problem**, [music_assistant/controllers/webserver/auth.py](https://github.com/music-assistant/server/blob/6b5beb7936d55a2bc0bf16cac33bb28e85893e7b/music_assistant/controllers/webserver/auth.py): _create_linked_user opens a second aiosqlite connection with BEGIN IMMEDIATE to make user+link atomic, and to allow that auth.db is switched from locking_mode=exclusive to normal for every operation (new exclusive_locking flag in helpers/database.py). That changes locking for the whole auth DB just for one insert pair. Simpler: insert both rows on the shared connection and delete the user row on failure, the same pattern this PR already uses in create_token.

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Opening a second SQLite connection here also forces auth.db out of exclusive locking mode for everything. Inserting the user and link on the normal connection and deleting the user if the link insert fails (as create_token now does) would keep this simple and leave the database helper unchanged.
```

5. **minor**, [music_assistant/helpers/redirect_validation.py](https://github.com/music-assistant/server/blob/6b5beb7936d55a2bc0bf16cac33bb28e85893e7b/music_assistant/helpers/redirect_validation.py#L64): New HTTPS-downgrade rule in the shared is_allowed_redirect_url changes behaviour for all existing sign-in/setup redirects, not just OIDC. Reasonable hardening, but it belongs in its own PR so it can be tested against existing reverse-proxy setups.

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

This downgrade check applies to every existing redirect flow, not just OIDC. It looks sensible, but please move it to its own PR so it can be checked against current reverse-proxy setups on its own.
```

6. **minor**, [music_assistant/controllers/webserver/helpers/oidc_sessions.py](https://github.com/music-assistant/server/blob/6b5beb7936d55a2bc0bf16cac33bb28e85893e7b/music_assistant/controllers/webserver/helpers/oidc_sessions.py#L54): oidc_sessions/oidc_logouts are created in a separate setup() outside the versioned _setup_database/DB_SCHEMA_VERSION (5) path. Idempotent and additive so no data migration is needed, but it bypasses the existing schema-versioning pattern; maintainers should decide whether these belong in _setup_database with a version bump. Also note the new 'oidc' provider_type rows break downgrades (README mentions backing up auth.db).

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

These tables are created outside the versioned auth schema in _setup_database. Could they move there (with a DB_SCHEMA_VERSION bump) so auth.db changes stay in one place?
```

7. **minor**, [music_assistant/controllers/webserver/README.md](https://github.com/music-assistant/server/blob/6b5beb7936d55a2bc0bf16cac33bb28e85893e7b/music_assistant/controllers/webserver/README.md): ~150 dense README lines, including dev-only notes ('Publish the companion packages ... before merging', local uv install commands) that belong in the PR description, not the README.

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

The README section is long and includes notes that only apply to this PR (publishing companions, local uv install steps). Please trim it to what a future reader needs and keep the PR-specific steps in the description.
```

8. **problem**, [tests/helpers/test_redirect_validation.py](https://github.com/music-assistant/server/blob/6b5beb7936d55a2bc0bf16cac33bb28e85893e7b/tests/helpers/test_redirect_validation.py#L85): An existing test was changed to pass against new behaviour: http://ma.example.com with external_url https://ma.example.com flipped from (True, 'external') to (False, 'blocked'). The source change in is_allowed_redirect_url applies to every login flow (builtin, Home Assistant, OIDC), and the new tests show it now also blocks http://localhost and private-IP return URLs whenever the request arrives over HTTPS or X-Forwarded-Proto https, which were unconditionally trusted before. Defensible as security hardening, but it is a cross-cutting behaviour change unrelated to adding OIDC and could break any existing client that returns to a plain-HTTP loopback/LAN URL while the server is reached over HTTPS. Should be split into its own PR (or explicitly accepted by a maintainer).

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

This flips an existing expectation: the HTTPS-downgrade check now applies to every sign-in flow, and also blocks `http://localhost` and LAN return URLs whenever the request came in over HTTPS. That is reasonable hardening, but it changes behaviour for builtin and Home Assistant login too. Could you move it to a separate PR so it can be reviewed and released on its own?
```

9. **minor**, [tests/controllers/webserver/test_oidc.py](https://github.com/music-assistant/server/blob/6b5beb7936d55a2bc0bf16cac33bb28e85893e7b/tests/controllers/webserver/test_oidc.py): Fixtures (idp, auth_manager, provider, bootstrap_server, deployment_file) and helpers (configure, sign_in, logout_token) are shared by importing them from other test modules and re-exporting via __all__ in 9 files. pytest recommends conftest.py for shared fixtures; a tests/controllers/webserver/oidc conftest (or the existing conftest.py) would remove the import/__all__ boilerplate.

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

The OIDC fixtures are shared by importing them from `test_oidc.py` and re-exporting through `__all__` in nine modules. Moving `idp`, `auth_manager`, `provider` and the sign-in helpers into a `conftest.py` would be the usual pytest way and drop that boilerplate.
```

10. **minor**, [tests/controllers/webserver/test_oidc_operation_cancellation.py](https://github.com/music-assistant/server/blob/6b5beb7936d55a2bc0bf16cac33bb28e85893e7b/tests/controllers/webserver/test_oidc_operation_cancellation.py): Around 3,800 lines of new tests, many patching private internals (_lock, _user_role_lock, _commit_linked_user, pending_logins._pending) and intercepting SQL by string prefix (startswith('DELETE FROM auth_tokens'), patching aiosqlite.Connection.execute). These lock-in the current implementation and will break on harmless refactors. Several cases also wait on real time (asyncio.wait timeout=1.1 across ~13 parametrized cases), adding ~15 s to the suite. The size of the cancellation/deadline matrix mirrors the complexity of the source and supports the KISS concern on the source side; a module named test_oidc_review_regressions also reflects review rounds rather than behaviour.

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Many of these tests pause on private locks or match SQL by string prefix, so they will break on harmless refactors, and the `timeout=1.1` waits add about 15 seconds of real time. The size of this cancellation and deadline matrix is also a sign the underlying locking may be more complex than needed. Could the deadline tests use a patched clock instead of real waits, and could the review-round module be folded into the behaviour-named files?
```

**Prompt for a new Claude Code session**

```
Repo music-assistant/server, PR #7076 (branch ashtonian:feat/oidc-login, base dev). Fixes needed: 1) Replace the git+ fork pin of music-assistant-models in pyproject.toml and requirements_all.txt with the released version from music-assistant/models#439 once published, then rebase on dev (conflicts in those two files with models 1.1.226 / frontend 2.17.347). 2) In music_assistant/controllers/webserver/websocket_client.py _handle_auth_command, when the session_revision re-validation loop finds the token invalid, close the connection (or refuse a second auth command on an already-authenticated socket) instead of clearing _authenticated_user while the old event subscription stays active. 3) In auth.py _create_linked_user, drop the second aiosqlite connection: insert user and user_auth_providers rows on self.database and delete the user row if linking fails; then revert the exclusive_locking parameter in helpers/database.py and the auth.db setup call. 4) Consider moving the HTTPS-downgrade change in helpers/redirect_validation.py, the last-admin guards in disable/delete_user and the websocket session_revision loop into separate PRs. Test: pytest tests/controllers/webserver tests/test_webserver_auth.py tests/helpers -n auto --dist loadfile; pre-commit run --all-files.
```


</details>

<details><summary>[frontend#3004 Keep the scroll position when going back to an artist page](https://github.com/music-assistant/frontend/pull/3004) `M` `behind` · almost ready · waiting for author</summary>

**Update 2026-10-27T19:32Z:** re-reviewed head `9f55d7f`.

**Summary:** Adds `useHistoryScrollRestore` so going back to an artist page lands where you left it. It saves the `.content-section` scroll position per history entry, restores it once the rows are tall enough, keeps it in place while rows above settle (cancelled by wheel, pointer or key input, 5 s cap), and `ArtistDetails` skips its scroll-to-top for that visit. Small, focused, well tested. CI is green, it merges cleanly and it's 48 commits behind main. One maintainer point is still open.

**Human reviews**
- @stvncode ([comment](https://github.com/music-assistant/frontend/pull/3004#discussion_r4375162983), on the current head): the 5 s timeout sets `scrollTop = top` unconditionally, so when the saved position can't be reached (for example a row failed to load) the page jumps to the bottom. **Open**, no reply from the author yet. I confirmed it: `tryRestore` already applies the position on every resize, so the forced write in the timeout only matters in exactly that unreachable case.
- @MarvinSchenkel (author) replied to all Copilot threads. He fixed the router mock, pointerdown cancel and late-load reset, and deliberately left the same-URL history-menu jump and the HA reconstructed-entry collisions as rare cases where the worst outcome is landing at the top. I agree those are realistic to leave.

**Findings**
- Claude: no new critical or problem findings. The open timeout point is @stvncode's (see above). I checked the entry key timing (it's taken on arrival, since history has already moved when you go back), the ArtistDetails→ArtistDetails reuse through `onBeforeRouteUpdate`, and cleanup on scope dispose. All fine.
- Copilot (covers head 9f55d7fd): no open code findings. It notes the before/after screenshots are still "to be added" in the PR body ([src/views/ArtistDetails.vue:255](https://github.com/music-assistant/frontend/pull/3004/files)), which the repo standards require for UI changes.
- GPT: ok, no findings.
- Gemini: ok, no findings.

**Fix for the open point (one commit)**
```diff
--- a/src/composables/useHistoryScrollRestore.ts
+++ b/src/composables/useHistoryScrollRestore.ts
@@ -75,4 +75,1 @@
-    const timeout = setTimeout(() => {
-      scroller.scrollTop = top;
-      stopRestore?.();
-    }, RESTORE_TIMEOUT_MS);
+    const timeout = setTimeout(() => stopRestore?.(), RESTORE_TIMEOUT_MS);
```

**Prompt for a new Claude Code session**
```
In music-assistant/frontend, check out PR #3004 (branch for "Keep the scroll position when going back to an artist page").
In src/composables/useHistoryScrollRestore.ts, the 5 s timeout in startRestore() sets scroller.scrollTop = top unconditionally.
When the saved position is no longer reachable, the browser clamps it and the page jumps to the bottom (review comment by stvncode).
tryRestore() already applies the position on every resize once the content is tall enough, so change the timeout to only stop the restore:
  const timeout = setTimeout(() => stopRestore?.(), RESTORE_TIMEOUT_MS);
Add a test in src/composables/useHistoryScrollRestore.test.ts using vi.useFakeTimers(): leave at 1200, return through history with content height 800,
advance timers past 5000 ms and expect scrollTop to stay 0. Restore real timers in afterEach.
Run pnpm exec vue-tsc --noEmit, pnpm lint:check and pnpm test:run. Also add the before/after screenshots or a short video to the PR description.
```

</details>


<details><summary>[frontend#2146 Improve waveform seek preview with 3-level brightness](https://github.com/music-assistant/frontend/pull/2146) `S` 🔴 91d · almost ready · needs maintainer attention</summary>

**Update 2026-10-22:** head `3eb65cfb` is a merge of main (code unchanged). The author switched to the PR template and Verify is green, so the earlier template problem is addressed. Copilot's new review repeats the stale backward-seek description and the ~0.65 hover alpha (both minor). No GPT review (Copilot CLI auth failed). Nothing new to post.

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

<details><summary>[aioslimproto#558 Add LMS logic for player synchronisation](https://github.com/music-assistant/aioslimproto/pull/558) `L` 🔴 26d · almost ready · needs maintainer attention</summary>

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


**Update 2026-10-29T10:45:26Z:** Responder review on request (MarvinSchenkel, 10:29Z, [review](https://github.com/music-assistant/aioslimproto/pull/558#pullrequestreview-5696234559)) on the same head: merges conflict with main (`_process_stat_stmt` in client.py); requested change is to resolve it. Still open for maintainers: no tests for `SyncGroup.resume`, AI-policy point (author does not fully understand the ported protocol), quirk-for-quirk LMS port vs clean base, 30ms vs 10ms min sync adjust for squeezeplay/controller. Verdict stays almost ready.

</details>

<details><summary>[frontend#2539 Add custom genre image upload and rendering](https://github.com/music-assistant/frontend/pull/2539) `L` 🔴 19d · ready to merge · needs maintainer attention</summary>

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

<details><summary>[frontend#2942 Always show the banner for start to listen also in game](https://github.com/music-assistant/frontend/pull/2942) `M` 🔴 17d · almost ready · needs maintainer attention</summary>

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

<details><summary>[frontend#2943 Add a volume control for Music Quiz players in Remote mode](https://github.com/music-assistant/frontend/pull/2943) `M` 🔴 17d · ready to merge · needs maintainer attention</summary>

**Author:** abb848 · **CI:** green · **Mergeable:** behind · **Head:** `35ea766f` · **Attention since:** 2026-10-09T16:31:16Z

**Summary**

Adds a mute toggle (plus a volume slider on desktop) to the Music Quiz player header, shown only in Remote mode when listen-in is supported. A new module-level reactive webPlayerOutput in web_player.ts holds volume/muted, and SendspinPlayer now uses it via toRef and applies the mute before connect. Uses shadcn Button/Slider/Separator, lucide icons, existing translation keys, aria labels, and has tests for the control, view visibility and Sendspin propagation. Small, focused and clean; no issues found.

**Next move:** No maintainer has reviewed yet. The author addressed Copilot's only finding, Copilot now recommends approval, and CI is green. The branch is behind main but has no conflicts.

**Copilot** (on head: true, blocking: False): Latest Copilot review (on head 35ea766f) says approval recommended with 0 open findings. Its one earlier low-severity finding, missing tests for webPlayerOutput reaching setVolume/setMuted, was resolved when the author added two SendspinPlayer tests.

**Claude review**

No findings.

</details>

<details><summary>[frontend#2617 MilkDrop visualizer on cast dashboards](https://github.com/music-assistant/frontend/pull/2617) `XL` · not ready yet · waiting for author</summary>

**Author:** jozefKruszynski (MEMBER) · **CI:** All green on head: Test and Lint, Verify, CodeQL, Security Checks success; auto-approve skipped. · **Head:** `843c0a3` · merge conflict (src/components/VisualizerCanvas.vue), 25 commits behind main (117 ahead, diverged)

**Summary**
MilkDrop on cast dashboards (adaptive quality ladder, vsync pacing, engine-side artwork recolor, butterchurn v3). Head unchanged since last review; author says he has no time and may draft both PRs. Now conflicts with main in VisualizerCanvas.vue (#3067 isDark) and depends on draft server#5928. One confirmed problem (relay reconnects while covered), screenshots still missing, 11 minors. Schema question resolved: no MIN_SERVER_SCHEMA_VERSION bump needed (best-effort calls).

**Since last run:** Head unchanged. 12:15Z stvncode (team) asked about the backend PR status; 12:27Z the author replied he has had no time, both PRs have drifted from main/dev, and he may put both into draft. Main also gained #3067 which now conflicts.

**Human reviews:** @jozefKruszynski COMMENTED (author replies) on `44ee8f8`. **Open points:** no open points. **Addressed:** 3. **Backlog/spec:** none linked.
**Feedback posted:** none new this run (head unchanged; the earlier review on this head stands).

**Team only**
- Copilot: on head; None Restore test global/prototype overrides after each test, not afterAll → confirmed (minor, tests/ - part 2); None Refresh-rate latch can stick at 30Hz → rejected; None No screenshots for UI changes → confirmed (problem); None Overlapping viewer preference fetches can apply stale responses (useVisualizer.ts:100) → rejected; None Palette slider aria-label not on thumb (VisualizerMenuControl.vue:49, VisualizerConfig.vue:171) → confirmed (minor); None VisualizerCanvasConstrained tests never unmount → confirmed (minor, tests/ - part 2); None config watcher for every session → addressed; None schema gate → addressed; None console.warn spy not restored → addressed; None No MilkDrop over remote connection → rejected
- GPT: ok; problem `src/helpers/visualizer/framePacing.ts:47` 40fps on 120Hz despite 30fps cap → confirmed (downgraded to minor) (intentional per tests, but contradicts the 'at or below' maxFps comment); problem `src/composables/visualizer/useVisualizerCanvasEngine.ts:276` player watcher reconnects relay while covered → confirmed (teardown leaves initialized true; main gated on engine); minor `src/helpers/visualizer/adaptiveQuality.ts:12` history comment → confirmed ()
- Gemini: ok; problem `src/composables/visualizer/useVisualizerCanvasEngine.ts:152` rebuild picks a new random preset and resets adaptive state → confirmed (downgraded to minor) (only on rebuilds to/from ladder floor; reset is the designed per-preset behaviour); problem `src/composables/visualizer/useVisualizerCanvasEngine.ts:160` superseded createEngine treated as init failure → confirmed (downgraded to minor) (needs cover/uncover or quality change during chunk load; same pattern on main); problem `src/helpers/visualizer/adaptiveQuality.ts:117` ceiling set before payoff verdict blocks revert → confirmed (downgraded to minor) (stays one level lower until the next preset change); minor `src/helpers/visualizer/adaptiveQuality.ts:11` history comments → confirmed (duplicate of GPT) ()
- Own review: 0 critical, 4 problem, 16 minor.
  - problem `src/composables/visualizer/useVisualizerCanvasEngine.ts:276`: playerId watcher reconnects the relay while covered (initialized stays true after teardown); main gated it on engine, which teardown nulls, so this is a regression: a player switch with the fullscreen player open leaves a hidden second relay socket streaming. Fix: `if (initialized && !options.covered())`.
  - problem `src/components/VisualizerCanvas.vue`: Merge conflict with main #3067 (Vuetify theme read -> isDark). New useVisualizerPalette.ts:18,49 still reads vuetify.theme.current; should switch to isDark on rebase (and its test drop the vuetify mock).
  - problem `(PR body)`: UI changes (settings slider + switch, OSD menu slider, recolored visualizer) but no before/after screenshots. (already raised by Copilot https://github.com/music-assistant/frontend/pull/2617#discussion_r4233179430)
  - problem `(dependency)`: Depends on server#5928 (draft, dirty): dashboard/viewer_preferences, milkdrop_visualizer/config, milkdrop_visualizer/report_capability do not exist on server dev. Calls are best-effort/quiet so nothing breaks, but the cast feature is inert until the server PR lands; lockstep means they should land together. No MIN_SERVER_SCHEMA_VERSION bump needed (answers last run's open question).
  - minor `src/helpers/visualizer/adaptiveQuality.ts:10`: History comment ('used to live here... removed rather than hardened'); similar in useVisualizerPalette.ts:7 and useVisualizerPalette.test.ts:2-3.
  - minor `src/composables/visualizer/useVisualizerPalette.ts:96`: paletteActive/rampActive returned but unused outside the test (dead exports).
  - minor `src/views/settings/VisualizerConfig.vue:171`: Slider label passed as aria-label (goes to SliderRoot); the wrapper's thumb-label is what names the focusable thumb. Same at VisualizerMenuControl.vue:49. (already raised by Copilot (review 5474847427, previously-missed section))
  - minor `src/composables/visualizer/useVisualizerEngine.ts:170`: maxFps comment says 'at or below it' but pacing deliberately renders 40fps under a 30fps cap on 120Hz (pacedIntervalMs test asserts it); either fix the comment or pace at <= cap.
  - minor `src/composables/visualizer/useVisualizerCanvasEngine.ts:152`: Every engine rebuild calls applyPreset(0), which in random mode picks a new preset; on adaptive displays the rebuild to/from the ladder floor swaps the preset and resets the controller's per-preset state.
  - minor `src/composables/visualizer/useVisualizerCanvasEngine.ts:160`: initialize() treats a superseded createEngine (cover/uncover or quality change during the chunk load) as a start failure: false 'failed to start' report, closes the fresh relay and resets initialized while the newer engine installs without a relay. Narrow timing window; check engineRequestId instead of engine === null.
  - minor `src/helpers/visualizer/adaptiveQuality.ts:131`: On a level's second failure ceiling is set to the next level before the payoff verdict, so a 'did not pay' revert is clamped and stays at the lower level until the next preset change.
  - minor `src/plugins/visualizer-relay.ts:100`: Docstring style mixed: Sphinx ':param:' (here, quality.ts boundedRenderSize, dashboard_viewer_access.ts, VisualizerEngine interface) next to JSDoc '@param' (reportVisualizerRender, createVisualizerEngine).
  - minor `src/plugins/visualizer-relay.ts:200`: Repeated Math.round(x * 10) / 10 / *100 rounding literals; a small round helper would do.
  - minor `src/plugins/visualizer-relay.ts:1`: File sizes over the 300-400 line guideline: visualizer-relay.ts 531, useVisualizerEngine.ts 481, VisualizerConfig.vue 480, VisualizerMenuControl.vue 432.
  - minor `(scope)`: Not single-purpose: also bundles the butterchurn v3 bump, Fully Kiosk param restore (restoreStrayViewerParams), SW auto-update for dashboard viewers (ReloadPrompt.vue) and remote error reporting.
  - minor `package.json:38` (tests/part 2): butterchurn-presets moves from 2.4.7 to the upstream 3.0.0-beta.4 (npm 'beta' tag, latest is still 2.4.7), but the PR body only mentions the butterchurn engine moving to v3. The bump is coupled to the v3 preset format change in presetLibrary.ts, so it belongs here, but it should be mentioned in the description given the 'no dependency bumps in a feature PR' rule.
  - minor `tests/components/VisualizerCanvas.test.ts:294` (tests/part 2): 'hands the engine a ramp built from the relay's palette' is the same palette and the same assertion as the ramp test in VisualizerCanvasConstrained.test.ts:249. One of the two can go.
  - minor `tests/components/VisualizerCanvasConstrained.test.ts:3` (tests/part 2): The header says a dashboard viewer 'tints in a shader instead of through the CSS compositor', but this PR removes the CSS tint for every session, so that distinction no longer exists. Drop or reword it.
  - minor `tests/composables/visualizer/useVisualizer.test.ts:2` (tests/part 2): The 7-line header says any session with no stored preference follows show_on_dashboards, but the test at the 'leaves a regular session off' case asserts the opposite for regular sessions (only dashboard viewers follow it). Shorten it and make it accurate.
  - minor `tests/composables/visualizer/useVisualizerEngine.test.ts:38` (tests/part 2): The comment says the capability flags must be present even when false, but the `default` export of the butterchurn mock has supportsPaletteColors without supportsPaletteRamp. Harmless today, but it is inconsistent with the comment.

Ready to post (minor, not posted):

```text
[!NOTE] (team to post if wanted) src/helpers/visualizer/adaptiveQuality.ts:10
History comment ('used to live here... removed rather than hardened'); similar in useVisualizerPalette.ts:7 and useVisualizerPalette.test.ts:2-3.
```

```text
[!NOTE] (team to post if wanted) src/composables/visualizer/useVisualizerPalette.ts:96
paletteActive/rampActive returned but unused outside the test (dead exports).
```

```text
[!NOTE] (team to post if wanted) src/views/settings/VisualizerConfig.vue:171
Slider label passed as aria-label (goes to SliderRoot); the wrapper's thumb-label is what names the focusable thumb. Same at VisualizerMenuControl.vue:49.
```

```text
[!NOTE] (team to post if wanted) src/composables/visualizer/useVisualizerEngine.ts:170
maxFps comment says 'at or below it' but pacing deliberately renders 40fps under a 30fps cap on 120Hz (pacedIntervalMs test asserts it); either fix the comment or pace at <= cap.
```

```text
[!NOTE] (team to post if wanted) src/composables/visualizer/useVisualizerCanvasEngine.ts:152
Every engine rebuild calls applyPreset(0), which in random mode picks a new preset; on adaptive displays the rebuild to/from the ladder floor swaps the preset and resets the controller's per-preset state.
```

```text
[!NOTE] (team to post if wanted) src/composables/visualizer/useVisualizerCanvasEngine.ts:160
initialize() treats a superseded createEngine (cover/uncover or quality change during the chunk load) as a start failure: false 'failed to start' report, closes the fresh relay and resets initialized while the newer engine installs without a relay. Narrow timing window; check engineRequestId instead of engine === null.
```

```text
[!NOTE] (team to post if wanted) src/helpers/visualizer/adaptiveQuality.ts:131
On a level's second failure ceiling is set to the next level before the payoff verdict, so a 'did not pay' revert is clamped and stays at the lower level until the next preset change.
```

```text
[!NOTE] (team to post if wanted) src/plugins/visualizer-relay.ts:100
Docstring style mixed: Sphinx ':param:' (here, quality.ts boundedRenderSize, dashboard_viewer_access.ts, VisualizerEngine interface) next to JSDoc '@param' (reportVisualizerRender, createVisualizerEngine).
```

```text
[!NOTE] (team to post if wanted) src/plugins/visualizer-relay.ts:200
Repeated Math.round(x * 10) / 10 / *100 rounding literals; a small round helper would do.
```

```text
[!NOTE] (team to post if wanted) src/plugins/visualizer-relay.ts:1
File sizes over the 300-400 line guideline: visualizer-relay.ts 531, useVisualizerEngine.ts 481, VisualizerConfig.vue 480, VisualizerMenuControl.vue 432.
```

</details>

<details><summary>[server#6882 Let synced lyrics lead the AI Radio post onset](https://github.com/music-assistant/server/pull/6882) `M` 🔴 14d · ready to merge · auto approved · `needs a maintainer to queue` · `unresolved conversations`</summary>

**Author:** jpittelkow (CONTRIBUTOR) · **Head:** `4734ce6` (a merge of dev made through GitHub's "Update branch" by the Bot-MArley account at 2026-10-22T12:16Z, before this run; the PR's own patch is identical to 7b9eed3) · **CI:** green · merges cleanly, 0 behind · single provider (ai_radio), 3 files · no linked backlog item · **Attention since:** 2026-10-12T20:30:11Z

**Summary**

Synced lyrics set the post onset unless the audio analysis onset is more than 5 s later; the two lookups run in parallel and fall back to the analysis onset on timeout. One existing test now expects a lyrics lookup, which is the documented cost (extra lookup, capped at 8 s).

**Human reviews**

- marcelveldt (maintainer), [comment](https://github.com/music-assistant/server/pull/6882#issuecomment-6122612545): late-lyrics concern. The author [answered with data](https://github.com/music-assistant/server/pull/6882#issuecomment-6132089259) and marcelveldt has not come back, so the point counts as addressed. He may still want to choose between the plain rule and the author's "voice never stops" guard.
- No changes requested. Bot-MArley's approval (2026-10-20T14:35Z, on 7b9eed3) is shown by GitHub against the current head.
- Copilot reviewed the head 4734ce6 at 12:42Z: one low open point, again about the PR description ([r4348431455](https://github.com/music-assistant/server/pull/6882#discussion_r4348431455); also notes the extra lyrics-lookup wait); no code findings. Lint and test are green. Not re-queued: the unresolved conversation persists.
- Merge-queue request failed earlier on an unresolved conversation: Copilot's thread [r4240087918](https://github.com/music-assistant/server/pull/6882#discussion_r4240087918) (shorten the PR description), which marcelveldt told the author not to do. A maintainer can resolve it and queue.

**Review: Claude**

- **minor**, `music_assistant/providers/ai_radio/constants.py:173`: the comment on `POST_ANALYSIS_ONSET_LEAD` retells the listening study.

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Small nit: the comment on `POST_ANALYSIS_ONSET_LEAD` reads like study notes. Something like `# the analysed onset replaces the lyric one only when it is this much later` is enough; the data already lives in the PR description.
```
[music_assistant/providers/ai_radio/constants.py:173](https://github.com/music-assistant/server/pull/6882/files)

**Review: Copilot**

Last review on 7b9eed3 ("needs a closer look", one open description thread, no code problems). A request by Bot-MArley at 12:39Z for the new head is pending, so it is not queued this run.

**Review: GPT (gpt-6.1-sol)**

No findings.

**Note:** the earlier approval body used the header "MArk-BotMA" and a "Generated by Claude Code" footer, which pr-triage CLAUDE.md forbids; the posting script should be checked.

</details>

<details><summary>[server#3611 Add DLNA Receiver plugin provider](https://github.com/music-assistant/server/pull/3611) `XL` `no GPT review` `behind dev` `open point` · almost ready · waiting for author</summary>

**Update 2026-10-27T12:50Z:** re-reviewed head `0d64308`; verdict almost ready, waiting for author since 2026-10-22T14:08:17Z. GPT: failed (Copilot CLI 401), so `no GPT review` and no auto-approval. Copilot on head: no. Feedback: no new review posted (head already reviewed by Bot-MArley).

New DLNA Receiver plugin (XL, +6.6k): one virtual UPnP MediaRenderer per MA player, routed through the AudioSource pipeline. CI green; merges cleanly on dev (253 behind). Head is unchanged since the 10-22 Bot-MArley review, so the volume-50 point is still open. Two new problems: non-playback players (display/light/source) get renderers by default (no PLAYBACK_TARGET_TYPES filter, and the shared connected-players helpers from #6026 aren't used), and MA's own dlna player provider will add every virtual renderer as a twin player. OzGav's 08-02 CHANGES_REQUESTED still stands formally, though all his points are fixed.

Minor (team only, not posted):
- `music_assistant/providers/dlna_receiver/provider.py:560`: Pause/resume talk to the output Player directly (`output.pause()` / `output.play()`), which skips the player controller's locking and group/protocol routing. If sender-side pause should work, consider declaring `can_play_pause=True` and handling PLAY/PAUSE in `on_source_control` so it goes through `mass.players` like the other receivers.
- `music_assistant/providers/dlna_receiver/provider.py:176`: The other receivers bind to `mass.streams.bind_ip` / advertise `mass.streams.publish_ip` and set `reload_on_streams_network_change = True`. Following that here would avoid a separate bind-IP option and keep the renderer on the interface the user picked for MA.
- `music_assistant/providers/dlna_receiver/ssdp.py:172`: For `ST: ssdp:all` the spec expects one response per type (rootdevice, UDN, device type, each service) with the concrete ST, not a single reply echoing `ssdp:all`.
- `music_assistant/providers/dlna_receiver/lifecycle.py:180`: Ports depend on the order players register and aren't persisted, so a renderer's port can change after a restart; renames also aren't picked up since only PLAYER_ADDED/REMOVED are subscribed.
- `tests/providers/dlna_receiver/test_provider.py:4`: A few docstrings still describe the downstream repo or internals (this module docstring, `UPnPRenderer.__init__`, `EventingManager.__init__`, `_parse_callback_header`, `_parse_mx_delay`, `_is_concrete_ipv4`). Trimming them to what a caller needs would match the project's docstring style.


**Suggested fix:**
```diff
--- a/music_assistant/providers/dlna_receiver/lifecycle.py
+++ b/music_assistant/providers/dlna_receiver/lifecycle.py
@@
 from music_assistant_models.enums import EventType, IdentifierType
 
+from music_assistant.helpers.config_entries import PLAYBACK_TARGET_TYPES
 from music_assistant.models.player import Player
@@ def _eligible_all_players(self) -> list[Player]:
         result: list[Player] = []
         for player in players:
+            if player.type not in PLAYBACK_TARGET_TYPES:
+                continue
             identifier = player.device_info.identifiers.get(IdentifierType.UUID)
--- a/music_assistant/providers/dlna_receiver/provider.py
+++ b/music_assistant/providers/dlna_receiver/provider.py
@@ def _target_player_options(self) -> list[ConfigValueOption]:
         available_players = [
             player
             for player in players
-            if not (
+            if player.type in PLAYBACK_TARGET_TYPES
+            and not (
                 (identifier := player.device_info.identifiers.get(IdentifierType.UUID))
                 and normalize_udn_uuid(identifier) in candidate_uuids
             )
         ]
```

**Prompt for a new Claude Code session:**
```
Repo: music-assistant/server, PR #3611 "Add DLNA Receiver plugin provider" (branch trudenboy/ma-server:upstream/dlna_receiver, base dev). Check out the PR branch and merge current dev.

Fix three review points in music_assistant/providers/dlna_receiver (plus one small change in providers/dlna):
1. Volume/mute: renderer.py:92-93 hardcode volume=50 / mute=False. Add a getter callback (like on_get_position in lifecycle.RendererCallbacks) that returns the bound player's volume_level / volume_muted, use it in GetVolume, GetMute and _get_rendering_control_vars, and override PluginProvider.on_volume_change to push a RenderingControl event when MA changes the volume.
2. Playback targets: lifecycle.py _eligible_all_players and provider.py _target_player_options must skip players whose `player.type` is not in PLAYBACK_TARGET_TYPES (music_assistant/helpers/config_entries.py). Better: switch the picker to create_connected_players_entry / CONF_CONNECTED_PLAYERS and override get_player_audio_sources(player_id) returning [source] for a bound player and [] otherwise (see providers/airplay_receiver/provider.py:252). Update the tests' SimpleNamespace players to carry `type=PlayerType.PLAYER`.
3. Twin players: providers/dlna/provider.py _device_discovered should ignore this server's own DLNA Receiver renderers (pattern: providers/airplay/provider.py _is_own_airplay_receiver). For example, compare the UDN against dlna_receiver.lifecycle.deterministic_udn(player_id) for configured receiver targets read from raw provider config, or check manufacturer "Music Assistant" + modelName "DLNA Receiver" from the device description.
Test: pytest tests/providers/dlna_receiver tests/providers/dlna -q, then pre-commit run --all-files. Don't add Co-Authored-By or "Generated with" lines.
```


**Attention since:** 2026-10-13T08:52:12Z

DLNA Receiver plugin. All earlier maintainer findings are fixed in the code and the author re-requested OzGav on 2026-10-13, but OzGav's CHANGES_REQUESTED is still formally open. Three small problems remain (Stop/Pause act on a player not playing DLNA, no icon.svg, hardcoded volume 50). Copilot has not reviewed the head although a request was made earlier.

**Next move:** OzGav re-reviews; author fixes the three problems.

**Findings and ready-to-post comments:**

- **problem** [dlna_receiver/provider.py:635](https://github.com/music-assistant/server/pull/3611/files)

```markdown
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

`_on_stop` and `_on_pause` stop/pause the player whether or not the DLNA source owns it, so a Stop from a sender app can kill unrelated playback. Could you check `self._claims` for this source first?
```

- **problem** [dlna_receiver/manifest.json:4](https://github.com/music-assistant/server/pull/3611/files)

```markdown
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

There is no `icon.svg`, so the frontend shows a blank provider icon (the mdi name isn't used there). Please add an `icon.svg` (under 5 KB).
```

- **problem** [dlna_receiver/renderer.py:92](https://github.com/music-assistant/server/pull/3611/files)

```markdown
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

`GetVolume` and the initial RenderingControl event always report 50. Could you seed `volume` and `mute` from the bound player's `volume_level` / `volume_muted`?
```

Suggested fix:
```diff
     async def _on_pause(self, inst: RendererInstance) -> bool:
         if not inst.player_id:
             return False
+        if self._source_id_for(inst) not in self._claims:
+            return False
@@
-        if inst.player_id:
+        if inst.player_id and self._source_id_for(inst) in self._claims:
             await self.mass.players.cmd_stop(inst.player_id)
```

```text
Repo: music-assistant/server, PR #3611 (branch: (author's branch)).
Finding: Stop/Pause not guarded by claim, no icon.svg, hardcoded volume 50
Fix: guard on self._claims, add icon.svg, seed volume/mute from the player
How to test: pytest tests/providers/dlna_receiver
Work on the PR branch, run the repo's lint/tests before pushing. Do not open a new PR.
```

</details>


<details><summary>[aioslimproto#580 Fix the Now Playing progress bar and elapsed/remaining time on JiveLite](https://github.com/music-assistant/aioslimproto/pull/580) `M` 🔴 11d · ready to merge · needs maintainer attention</summary>

**Update 2026-10-27T18:34Z:** Review posted (<https://github.com/music-assistant/aioslimproto/pull/580#pullrequestreview-5672466934>), no requested changes. Author pinged Marvin again on 2026-10-27. Minor, not posted: the 4-line history comment at `cli.py:910` should be one line about the current code; `_drop_empty_quality_fields` (`cli.py:1597`) has a multi-line internals docstring and sits above the public `create_player_item`. GPT and Gemini: the same two. `Verify` is red, probably the missing label.

```
Small style nits: shorten the comment at cli.py:910 to one line describing the current code, and give `_drop_empty_quality_fields` a one-line docstring and move it below `create_player_item`.
```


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

<details><summary>[aioslimproto#581 Let an application add its own routes to the CLI web server](https://github.com/music-assistant/aioslimproto/pull/581) `M` 🔴 11d · ready to merge · needs maintainer attention</summary>

**Update 2026-10-27T18:34Z:** Review posted (<https://github.com/music-assistant/aioslimproto/pull/581#pullrequestreview-5672466213>), no requested changes. Author asked again on 2026-10-27 for next steps (open point waiting on MarvinSchenkel: is this generic route hook the wanted approach?). Minor, not posted: `server.py:53` docstring is about 11 lines and repeats `cli.py`; `cli.py:224` says routes "cannot replace /jsonrpc.js or /cometd" but passing those paths makes `start()` raise `RuntimeError`; GPT: private `_started` test helper sits above the public tests (`tests/cli_test.py:1052`).

```
Two docstring nits: cut the extra_routes entry in server.py:53 to 2-3 lines, and fix the cli.py:224 wording (those paths raise a RuntimeError in start()).
```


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

<details><summary>[server#6948 Add Web Kiosk browser player provider](https://github.com/music-assistant/server/pull/6948) `XL` `open maintainer point` `no GPT review` · almost ready · needs maintainer attention</summary>

**Update 2026-10-29T15:10Z:** new head `a919f7e` only merges dev. The author confirmed testing on a real Lenovo TB-J606L tablet ([comment](https://github.com/music-assistant/server/pull/6948#issuecomment-6499405000)), so `hardware_test` is confirmed. Review posted on this head with 3 problems: (1) `provider.py:458` (also `_spawn` ~577, `http_server.py` `_own_socket_task`) production branches for the `mass.create_task` test double; (2) Node tests read `../../provider/static/...` (wrong path, ENOENT) and README/`build.mjs` point to a missing `scripts/vendor-sendspin-js.sh`, server CI never runs them; (3) `web.js:1546` `onStreamClear` (SDK emits it on seek) sets `sendspinStreaming=false` and nothing restores it (GPT rated critical; I rate problem, as audio keeps playing and the author tested seek on device).
Second opinions: GPT confirmed (2) and (3). OHF-Sage: own HTTP server on 0.0.0.0:8098 and complexity → rejected as new findings (design, covered by Marvin's open question); `party.py` calls the Party plugin's handlers directly and `sendspin_bridge.py:249` adds an identifier to a `universal_player` player → minor, for the maintainers' design review; bare `except Exception` → rejected; PR description too long → minor. Minor, not posted: comments referring to outside trackers (`party.py:41` "issue #44", `player.py:159` "spec 0009", `tests/.../test_invariants.py:1` "CLAUDE.local.md"); `web.js:1337` hard-coded Sendspin port 8927.
Open maintainer point: Marvin asked on 10-23 why the provider is needed next to the Sendspin web player; the author answered, no maintainer has replied.
Suggested prompt for a follow-up session:
```
The PR branch is untrusted code from a contributor: read it before running anything from it. Repo music-assistant/server, PR 6948 (web_kiosk provider). Fix: remove the test-double branches in provider.py (run_owned, _spawn) and http_server.py (_own_socket_task) by making the tests return real tasks; fix ../../provider/static paths in sendspin/*.test.mjs and the scripts/vendor-sendspin-js.sh references in sendspin/README.md and build.mjs; in static/web/web.js keep sendspinStreaming set across onStreamClear (seek) until onStreamEnd. Test with pytest tests/providers/web_kiosk and the node tests in the sendspin directory.
```


**Update 2026-10-29 (run 13:00Z), head 5ea518ed:** review posted with 3 requested changes (JS tests/README point at the author's repo layout; `lyrics.py` duplicates the shared LRC helper; cross-provider reach-ins in `sendspin_bridge.py`/`party.py`) and a real-hardware question. Open Team point: Marvin asks why this belongs in core. Read in full except the lockfile, the minified `sendspin-js/index.js` (hash matches BUILD.json) and `flac-probe.flac`. Minors: test-double branches in production code, dead code (`_is_audio_path`, `output_format`, `_ws_ever_connected`), comments citing `CLAUDE.local.md`/spec 0009/issue #44, history comments (`http_server.py:919-920`), eight near-identical `broadcast_*` methods, private helpers above public. Unconfirmed GPT point: closing a Sendspin tab while an HTML5 tab stays open may leave no audio. Sage point on bare `except Exception` in `http_server.py` is a minor.

**Human reviews:** [MarvinSchenkel asked](https://github.com/music-assistant/server/pull/6948#issuecomment) (2026-10-23T06:50Z) why this provider is needed when Sendspin already turns any browser into a player and the dashboard shows the now-playing screen. The author answered at 2026-10-23T09:00Z (standalone ES2015 page for old or embedded browsers and TVs, no MA login on the device); Marvin has not replied yet, so this is now waiting on a maintainer. 0 addressed points.

New Web Kiosk provider (11k lines). Copilot reports no open issues on the head. Needs maintainer design review: second HTTP entry point forwarding the whole MA API on 0.0.0.0:8098, a change to a universal_player-owned player, and a 198 KB vendored minified bundle without a reproducible build.

**Next move:** Maintainer design sign-off; author to add the bundle build script.

**Findings and ready-to-post comments:**

- **critical** [static/web/sendspin-js/index.js:1](https://github.com/music-assistant/server/pull/6948/files)

```markdown
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

This adds a ~200 KB minified bundle of sendspin-js and the noble crypto libs that we can't review or reproduce from this repo. Could you add the build script (package.json, lockfile and the esbuild command) so the bundle can be regenerated and checked against the published npm packages?
```

- **problem** [http_server.py:958](https://github.com/music-assistant/server/pull/6948/files)

```markdown
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The `/api` route makes the kiosk port a second, plain-HTTP entry point for the whole MA JSON-RPC API on 0.0.0.0, bypassing the webserver's bind address and HTTPS proxy, and all kiosk clients share one loopback rate-limit bucket. Could the page talk to the MA webserver directly, or could the kiosk expose only the few commands it needs?
```

- **problem** [sendspin_bridge.py:249](https://github.com/music-assistant/server/pull/6948/files)

```markdown
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

`prepare_player` still reaches into a player owned by `universal_player` and changes its device identity. The reply says a maintainer agreed to defer this, but we can't find that agreement on the PR. Could the maintainer confirm it here, or could the adoption move into a provider-neutral hook?
```

Plus about 25 minor findings (duplicated helpers, comments referencing `CLAUDE.local.md` / 'spec 0009', test-only branches, fixed sleeps in tests); see the review notes in state.json counts.


**Update 2026-10-29T10:45:26Z:** Responder review on request (MarvinSchenkel, 10:36Z, [review](https://github.com/music-assistant/server/pull/6948#pullrequestreview-5696315819)) on the same head: 3 requested changes (unauthenticated Party QR, unrestricted `/api` proxy, bundled Sendspin entry-point source missing). Marvin's question why this provider is needed is still open for a maintainer.


**Update 2026-10-29T14:06Z:** MarvinSchenkel asked for a recheck at 14:03Z (the responder handles it). Head unchanged (5ea518e); Marvin's design question is still open and the author's answer waits on him.
</details>

<details><summary>[frontend#3015 Add listing counts and seeded random sorting](https://github.com/music-assistant/frontend/pull/3015) `XL` 🔴 8d · ready to merge · needs maintainer attention</summary>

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

<details><summary>[frontend#3033 Fix provider icon missing from list rows after a reload](https://github.com/music-assistant/frontend/pull/3033) `S` 🟡 6d · ready to merge · needs maintainer attention</summary>

**Update 2026-10-29 (run 13:00Z), head f094578c:** only a merge of main since the last review; fix and regression test unchanged and correct, CI green, no findings. Waiting for a Team approval. Maintainer call: the frontend CLAUDE.md asks for before/after screenshots; author said not needed (reactivity fix).

**Author:** pierosavi (maintainer) · **Head:** `48a2959` · **CI:** green · merges cleanly, not behind main · **Attention since:** 2026-10-20T14:31:08Z · no linked backlog item

**Summary**

Moves the `showProvider` default of `ItemsListing` from a value frozen at import into a computed that follows the loaded providers (same pattern as `showFavorite`). 36 additions, one test.

**Human reviews**

- pierosavi (the author) answered Copilot's screenshot request with "Not needed" at 11:43Z ([thread](https://github.com/music-assistant/frontend/pull/3033#discussion_r4347889163)). Frontend `CLAUDE.md` says to always include before and after screenshots, so a maintainer has to decide whether to accept that. No other human review, no approval.

**Review: Claude**

- **minor**, `tests/components/ItemsListing.test.ts:2453`: the test reads the internal computed through a `vm` cast.

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Small nit on the test: it reads `showProviderIcon` off the vm, so renaming the computed breaks it without any behaviour change. Checking the `showProvider` prop on a rendered `ListviewItem` would be sturdier. Not blocking.
```
[tests/components/ItemsListing.test.ts:2453](https://github.com/music-assistant/frontend/pull/3033/files)

**Review: Copilot**

Reviewed the current head: needs a closer look, only because before/after screenshots are missing.

**Review: GPT (gpt-6.1-sol)**

No findings.

**For a maintainer:** accept "Not needed" for the screenshots? A backport to stable would need a manual port (cherry-pick conflicts).

</details>

<details><summary>[frontend#3010 Automate frontend backports for the stable server release](https://github.com/music-assistant/frontend/pull/3010) `L` `behind` · almost ready · waiting for author</summary>

**Update 2026-10-27T19:32Z:** re-reviewed head `3746f95`.

**Summary:** CI-only PR (548+/15-, L) that automates frontend stable backports: it adds `backport-to-stable.yml` (cherry-picks labeled main PRs onto `backport/<pin>.postN` and resets `stable` to the server's pin), `stable-release.yml` (dispatches release on merge), a `stable_release_notes.py` notes generator, and `.post` handling in `release.yml`. It is a close copy of the server workflow, but it uses the older push-path PR lookup, which the server has since hardened against association lag. CI is green and the PR merges cleanly. It is 43 commits behind main.

**Human reviews**
- @marcelveldt (author) replied to all five Copilot threads. Two were fixed (c716ffa1, fd838328) and three were declined as too unlikely (release dispatch race, version reuse in the merge window, server cycle advancing mid-release). All are addressed.
- @stvncode ([comment](https://github.com/music-assistant/frontend/pull/3010#discussion_r4375436132), `backport-to-stable.yml:130`, current head): if `stable` is reset to a pin from before this PR, the new workflows disappear from `stable` and auto-release stops without any warning. He asks for a warning or skip, or for it to be documented. **Open**: no reply from the author since 2026-10-26. (The README already mentions it partly: "a fix to the release workflows reaches the stable channel only with that reset". Today `stable` = `2.17.297.post1` = the server pin, so the bootstrap cherry-pick in the PR body works. The risk only comes back if the next server X.Y.0 pins a main release cut before this PR merges.)

**Copilot:** latest review is on 3746f956 (current head). It reports no open issues and asks for an end-to-end check by a maintainer.

**Findings**
- Claude: no new findings of its own. Confirms GPT's problem below.
- GPT (problem, confirmed): [backport-to-stable.yml:56-64](https://github.com/music-assistant/frontend/blob/3746f956343a63aeb9b8b63c5943edd1c869c0e5/.github/workflows/backport-to-stable.yml#L56-L64) uses a single `listPullRequestsAssociatedWithCommit` on push. The commit-to-PR association can lag the push, so a PR labeled before merging can be skipped without any error, and no later event retries it. The server's `backport-to-stable.yml` (lines 43-80) already parses `(#N)` from the squash subject and retries `pulls.get` up to 5 times, then calls `setFailed`. The comment there says this lag happens in practice.
- Gemini: no findings.

**Verdict:** almost ready. One commit to port the server's push lookup, plus a reply to (or fix for) @stvncode's open point.

Fix:
```diff
             if (context.eventName === 'push') {
+              const labelled = pr => pr.labels.some(l => l.name === label);
+              const unconfirmed = [];
               for (const commit of context.payload.commits) {
-                const { data: prs } = await github.rest.repos.listPullRequestsAssociatedWithCommit({
-                  owner: context.repo.owner,
-                  repo: context.repo.repo,
-                  commit_sha: commit.id,
-                });
-                const pr = prs.find(p => p.merge_commit_sha === commit.id && wanted(p));
-                if (pr) result.push(entry(pr));
+                // Squash subjects end with the PR number; the commit-to-PR association lags the push.
+                const number = commit.message.split('\n')[0].match(/\(#(\d+)\)$/)?.[1];
+                if (!number) {
+                  const { data: prs } = await github.rest.repos.listPullRequestsAssociatedWithCommit({
+                    owner: context.repo.owner,
+                    repo: context.repo.repo,
+                    commit_sha: commit.id,
+                  });
+                  const pr = prs.find(p => p.merge_commit_sha === commit.id && wanted(p));
+                  if (pr) result.push(entry(pr));
+                  continue;
+                }
+                for (let attempt = 1; ; attempt++) {
+                  const { data: pr } = await github.rest.pulls.get({
+                    owner: context.repo.owner,
+                    repo: context.repo.repo,
+                    pull_number: Number(number),
+                  });
+                  if (!labelled(pr)) break;
+                  if (wanted(pr) && pr.merge_commit_sha === commit.id) {
+                    result.push(entry(pr));
+                    break;
+                  }
+                  if (attempt === 5) {
+                    unconfirmed.push(`#${number}`);
+                    break;
+                  }
+                  await new Promise(resolve => setTimeout(resolve, 3000));
+                }
+              }
+              if (unconfirmed.length) {
+                core.setFailed(`Could not confirm the merge of labelled ${unconfirmed.join(', ')}, backport manually`);
               }
             } else if (context.payload.label?.name === label) {
```

Prompt for a new Claude Code session:
```
In music-assistant/frontend PR #3010 (branch for "Automate frontend backports for the stable server release"), edit .github/workflows/backport-to-stable.yml. In the `find` job's github-script, the push branch currently resolves each pushed commit to a PR with a single listPullRequestsAssociatedWithCommit call. That association lags the push, so labeled PRs can be silently skipped. Replace that loop with the logic from music-assistant/server .github/workflows/backport-to-stable.yml (the `if (context.eventName === 'push')` block): parse `(#N)` from the commit subject, fall back to listPullRequestsAssociatedWithCommit when there is no number, otherwise retry pulls.get up to 5 times (3s apart) until the PR is merged with merge_commit_sha === commit.id, skip PRs without the label, and core.setFailed listing unconfirmed PRs. Keep base ref 'main'. Do not change anything else. Also reply to stvncode's review comment at backport-to-stable.yml:130 (stable reset to a pre-PR pin drops the new workflows), either by adding a warning in the sync step when .github/workflows/stable-release.yml is missing on the reset commit, or by explaining why the README note is enough.
```

</details>


<details><summary>[server#6802 Allow impersonation on item reads and recommendations](https://github.com/music-assistant/server/pull/6802) `XL` · almost ready · waiting for author</summary>

**Attention since:** n/a (next move is the author's)

Impersonation on item reads and recommendations. Copilot's review of the head lists two new findings: a hidden album name leaks when a track is read by provider id (valid, minor) and an unloaded hidden account case (pre-existing, not a regression). All earlier maintainer and Copilot points are fixed.

**Next move:** Author applies the tracks.get fix with a test and answers Copilot; then a maintainer security pass.

**Findings and ready-to-post comments:**

- **minor** [music/media/tracks.py:251](https://github.com/music-assistant/server/pull/6802/files)

```markdown
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

When a track is read by its provider id, `super().get()` returns the library track, but the visible-album lookup only runs for the selector `"library"`. The ItemMapping album then goes to `albums.get(..., "library")`, which raises, and the hidden album's id and name stay on the response. Branching on `track.provider == "library"` and using `track.item_id` closes it; a regression test reading the track by provider id would pin it.
```

- **minor** [tests/helpers/test_provider_access.py:414](https://github.com/music-assistant/server/pull/6802/files)

```markdown
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

This block simulates `spotify--mine` being unavailable, but `mine.available` is still a truthy MagicMock and the `get_provider_instances` mock ignores `return_unavailable`, so the owner gets `mine` back. With the real function an unavailable `mine` is filtered out. Could you set `mine.available = False` and make the mock honour availability?
```

Suggested fix:
```diff
-            elif provider_instance_id_or_domain == "library":
+            elif track.provider == "library":
...
-                    DB_TABLE_ALBUM_TRACKS, {"track_id": int(item_id)}
+                    DB_TABLE_ALBUM_TRACKS, {"track_id": int(track.item_id)}
```

```text
Repo: music-assistant/server, PR #6802 (branch: impersonation-reads-basic).
Finding: hidden album name leaks when a track is read by provider id
Fix: branch on track.provider == 'library' in tracks.get and use track.item_id; add a provider-id regression test
How to test: pytest tests/controllers/music/test_tracks.py tests/helpers/test_provider_access.py
Work on the PR branch, run the repo's lint/tests before pushing. Do not open a new PR.
```


**Update 2026-10-29T10:45:26Z:** Responder review on request (10:34Z, [review](https://github.com/music-assistant/server/pull/6802#pullrequestreview-5696242444)) on the same head: merge conflict with dev (tracks.py, sonic_similarity/provider.py and its test) and the `tracks.py:251` album-visibility point for tracks read by provider id. Marvin has not confirmed the author's fixes.

</details>

<details><summary>[server#6809 Allow impersonation on playlist edits, queue commands and lyrics](https://github.com/music-assistant/server/pull/6809) `L` · almost ready · waiting for author</summary>

**Attention since:** n/a (next move is the author's)

Impersonation on playlist edits, queue commands and lyrics. Marvin's earlier comments are fixed. Copilot's review of the head has one valid finding: autoplay/dynamic refills keep the impersonated user. Stacked on #6802, which has to land first.

**Next move:** Author clears impersonation in the refill paths and adds a test.

**Findings and ready-to-post comments:**

- **problem** [queue_loader.py:624 (also :578)](https://github.com/music-assistant/server/pull/6809/files)

```markdown
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Now that queue commands accept `user`, a refill scheduled from an impersonated `autoplay`, `next` or `play_index` call inherits `impersonated_user` through the task context. `set_current_user(playback_user)` alone doesn't help because `get_current_user()` prefers the impersonated user. Clearing impersonation next to `set_current_user` in `_fill_autoplay_tracks` and `_fill_dynamic_tracks` fixes it; a small test with different owner and impersonated users would pin it down.
```

Suggested fix:
```diff
--- a/music_assistant/controllers/player_queues/queue_loader.py
+++ b/music_assistant/controllers/player_queues/queue_loader.py
@@ -576,6 +577,7 @@
         set_current_user(playback_user)
+        set_impersonated_user(None)
@@ -622,6 +624,7 @@
         set_current_user(playback_user)
+        set_impersonated_user(None)
```
(import `set_impersonated_user` from the auth_middleware helpers)

```text
Repo: music-assistant/server, PR #6809 (branch: base impersonation-reads-basic (stacked on #6802)).
Finding: autoplay/dynamic refills keep the impersonated user
Fix: clear impersonation next to set_current_user in _fill_autoplay_tracks and _fill_dynamic_tracks, add a test
How to test: pytest tests/controllers/player_queues
Work on the PR branch, run the repo's lint/tests before pushing. Do not open a new PR.
```


**Update 2026-10-29T10:45:26Z:** Responder review on request (10:29Z, [review](https://github.com/music-assistant/server/pull/6809#pullrequestreview-5696227429)) on the same head: no new requested changes. Open: Copilot's autoplay refill thread (impersonation kept in `_fill_autoplay_tracks`) and Marvin's three earlier points await his acceptance.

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

<details><summary>[frontend#2710 Add optional copy text button in setup dialog](https://github.com/music-assistant/frontend/pull/2710) `M` `no GPT review` · ready to merge · needs maintainer attention</summary>

**Author:** afeldman1 · **Head:** `68a323b` · **CI:** all green · merges cleanly (not behind main) · 4 files, +178/−41

**Summary**
Adds an optional `copy_text` field to setup flow steps and renders a copy-to-clipboard row on FORM and EXTERNAL steps, with success/error toasts, en.json strings and three tests. The branch was rebased after stvncode's request and the lint and Copilot points are fixed. The earlier points are fixed on the new head (unused `openLink` removed, icon class restored; the test mock reindent is forced by Prettier). Left: one minor. server#6268 (the producer) is still an open draft, so the feature is not reachable until it lands.

**Human reviews:** stvncode (maintainer) asked for a rebase on 2026-10-09; addressed by the new head. No open points.

**Feedback posted:** [review on efe3224](https://github.com/music-assistant/frontend/pull/2710#pullrequestreview-5623603105) with 3 requested changes (2 inline); a follow-up review on 68a323b with no requested changes was dispatched this run.

**Team only:** Claude: 3 problems (all posted: [unused `openLink`](https://github.com/music-assistant/frontend/pull/2710/files), unrelated `size-4.5` → `:size="18"`, test mock churn), 1 minor (copy row markup duplicated in an over-long component; could be a `SetupFlowCopyText.vue`). Copilot: its lint and interface-comment points are fixed in efe3224. GPT: failed (token 401).

````
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

The copy row is the same in the FORM and EXTERNAL branches. Could you pull it into a small sub-component (for example SetupFlowCopyText.vue that takes the text as a prop)? That keeps SetupFlowDialog, already past the 300-400 line guideline, from growing.
````

**Suggested fix**
```diff
-              <ExternalLink :size="18" />
+              <ExternalLink class="size-4.5" />
```
and delete the unused `openLink` function.

````
Repo: music-assistant/frontend, PR 2710 (branch of afeldman1, head efe3224). In src/components/SetupFlowDialog.vue delete the unused openLink function, restore `<ExternalLink class="size-4.5" />`, and in tests/components/SetupFlowDialog.test.ts keep the original vi.hoisted structure and only add copyToClipboardMock and toastMock.success. Test: pnpm exec vue-tsc --noEmit, pnpm lint:check, pnpm test:run.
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

<details><summary>[server#6944 Add optional native volume pin when UI volume is external](https://github.com/music-assistant/server/pull/6944) `L` · not ready yet · waiting for author</summary>

**Update 2026-10-29 (run 13:00Z), head da0a24fa:** the reconnect/availability point is fixed (debounced timer, cancelled on register, tests). Review posted (looks good); hardware question posted. Rejected: Sage broad `except Exception` (mirrors `handle_player_command` normalization), Sage "workaround in shared controller" (design opinion, maintainers may weigh in), GPT critical on protocol-backed Universal Players (stated scope; maintainer question). Minor: pin awaited under `_register_lock`; `volume_control_default` variable is churn; private helper docstrings multi-line. Questions for maintainers: cover protocol-backed outputs? move inline pin out of the lock?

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


**Update 2026-10-29T10:45:26Z:** Responder review on request (10:29Z, [review](https://github.com/music-assistant/server/pull/6944#pullrequestreview-5696235511)) on the same head, no own requested changes. Open: the pin is not re-applied on unavailable-to-available transitions (Chromecast, Sonos); a maintainer call whether to fix provider default volumes at the root instead of a core setting.


**Update 2026-10-29T14:06Z:** Human reviews: MarvinSchenkel requested changes at 13:54Z (open, waits on the author): the 20% volume reset is the squeezelite provider's own cache (default volume 20, entry expires after 30 days and is only refreshed by its own volume commands), so he wants the fix there (store the last volume/mute persistently, like AirPlay's `CONF_STORED_VOLUME`, plus a regression test) instead of a new setting and core hooks. Verdict moves to not ready yet since the approach changes. Head unchanged, nothing new to post; the hardware question was already asked.
</details>

<details><summary>[server#7143 Correct the Alexa player's position from the Echo's own reports](https://github.com/music-assistant/server/pull/7143) `L` · almost ready (reviewed on 45c6ed1) · needs maintainer attention · · `no GPT review`</summary>

**Update 2026-10-23 13:32Z:** Copilot reviewed 45c6ed1 (needs a closer look) and flagged one CRITICAL in code that did not change since its last review: [player_queues/controller.py ~1464](https://github.com/music-assistant/server/pull/7143/files). On a non-flow track change, a position-jump report might overwrite the outgoing track's saved position before `queue.current_item` updates, which would also suppress its final report. Not confirmed: it depends on when the jump is detected, and Alexa itself is flow-only, so other player types would have to hit it. Left for a maintainer; not counted toward the verdict. My PLAYING to PAUSED flicker problem is still open (a review is already posted on this head).

**Update 12:33Z:** ready for review again on head `45c6ed1`, re-reviewed. The last commit adds an announcement guard in `on_player_elapsed_time_corrected` and a tracker branch for item changes while not playing; both cover Copilot's last two CRITICAL threads, and CI is green. The PLAYING to PAUSED flicker problem below still stands (`_correct_position` still sets PLAYING first). A [summary-only review](https://github.com/music-assistant/server/pull/7143#pullrequestreview-5628264191) went out on this head and did not list the flicker; the comment below is still ready to post. Minor: the `_playback_generation += 1` plus its comment is repeated four times and could be a small helper. GPT failed (Copilot CLI 401). Copilot requested on the head 12:33Z.

**Update 21:32Z:** left draft with head `2a61aed`; reviewed now (the delta from d194f4c is the generation guard fix and tests in `alexa/__init__.py`). The four earlier Copilot CRITICAL points are addressed in code (generation bumped before and after each command, queue follows track crossings), but the PLAYING to PAUSED flicker problem below still stands. Copilot has not reviewed this head (request sent 21:35Z); GPT failed (Copilot CLI token returns 401). No new feedback posted: waiting for Copilot on the head.

**Update (second run, 12:33:45Z):** one problem in addition to the minors listed: `alexa/__init__.py:620` `_correct_position` fakes PLAYING and then PAUSED when the Echo reports a pause, so HA and automations see a PLAYING to PAUSED flicker on every voice request. The PR already touches the controller, so it should accept an authoritative paused position there (`on_player_elapsed_time_corrected` / `_get_flow_queue_stream_index`). GPT (gpt-6.1-sol, ok): stale STOPPED report overwriting an MA resume `:603` **confirmed, downgraded to minor**; `_correct_position` multi-line docstring **confirmed**. Copilot requested for d194f4c at 12:37Z (accepted).

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Thanks for the thorough work here. One thing: when the Echo reports STOPPED or PAUSED, `_correct_position` briefly sets the player to PLAYING and then back to PAUSED so the flow queue follows the position. That shows up as a real PLAYING to PAUSED flicker for HA and automations on every voice request. Since this PR already touches the queue controller, could the controller accept an authoritative paused position (e.g. in `on_player_elapsed_time_corrected` / `_get_flow_queue_stream_index`) so the provider can drop the fake PLAYING step?
```
[music_assistant/providers/alexa/__init__.py:620](https://github.com/music-assistant/server/pull/7143/files)


**Author:** nyakaspeter (first-time contributor) · **Head:** `d194f4c` · marked ready again at 12:16Z (the critical gate had redrafted it twice) · **CI:** green · merges cleanly, behind dev by 12 · not auto-approvable (also changes `controllers/player_queues/`) · no linked backlog item (companion PR timlaing/music-assistant-alexa-skill#38)

**Summary**

Polls the skill's `/alexa/playback-state` to correct the Alexa player's elapsed time and play/pause state, and teaches the shared `player_queues` controller to move to the right track when a flow-mode position jump crosses a track boundary. Earlier Copilot findings (stale reports, paused offset, wrong track, blocking poll) look addressed in this head. Does nothing until the skill PR ships.

**Human reviews:** none; no open points.

**Review: Claude** (4 minor)

- **minor**, `music_assistant/providers/alexa/__init__.py:620`: a paused report briefly sets the player to PLAYING so the queue accepts the offset, which emits a PLAYING blip to event listeners.

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Setting the player to PLAYING for one `update_state()` so the queue accepts the paused offset works, but it emits a short PLAYING state to every listener (HA included). Could `on_player_elapsed_time_corrected` accept the authoritative paused offset instead, or could the PLAYING step only run when the offset actually differs?
```
[music_assistant/providers/alexa/__init__.py:620](https://github.com/music-assistant/server/pull/7143/files)

- **minor**, `music_assistant/controllers/player_queues/controller.py:1459`: the track-boundary block duplicates `_update_current_index_from_player` and changes behaviour for every flow-mode player.

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

The track-boundary handling in `on_player_elapsed_time_corrected` repeats the current/next item block from `_update_current_index_from_player`, and it changes behaviour for every flow-mode player on a seek or buffer correction. A shared helper would keep them in sync, and a queue-controller maintainer should look at it.
```
[music_assistant/controllers/player_queues/controller.py:1459](https://github.com/music-assistant/server/pull/7143/files)

- **minor**, `music_assistant/providers/alexa/__init__.py:254`: a 404 from an older skill returns None without backing off, so each Echo is polled every 5 s indefinitely.

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

When the skill API answers 404 (older skill versions), we retry on every 5-second poll per Echo, indefinitely. Could the 404 case also set `_playback_state_retry_at`, with a longer delay?
```
[music_assistant/providers/alexa/__init__.py:254](https://github.com/music-assistant/server/pull/7143/files)

- **minor**, `music_assistant/providers/alexa/__init__.py:252`: `ClientTimeout(total=5)` is a magic number.

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Nit: please move the 5 s timeout of the playback-state request into a named constant next to the other timeouts.
```
[music_assistant/providers/alexa/__init__.py:252](https://github.com/music-assistant/server/pull/7143/files)

**Review: Copilot**

Last review on 492ce35 (not the head): its open CRITICAL (paused correction keeps the wrong track) is addressed by the head commit. A review of d194f4c is pending (request at 12:37:38Z). If it posts a new CRITICAL the gate redrafts the PR.

**Review: GPT (gpt-6.1-sol)**

Failed (empty error, no findings).

**Suggested fix (404 back-off)**

```diff
+PLAYBACK_STATE_UNSUPPORTED_RETRY_DELAY = 600
+PLAYBACK_STATE_TIMEOUT = 5
-            timeout=aiohttp.ClientTimeout(total=5),
+            timeout=aiohttp.ClientTimeout(total=PLAYBACK_STATE_TIMEOUT),
+            if resp.status == 404:
+                provider._playback_state_retry_at = provider.mass.loop.time() + PLAYBACK_STATE_UNSUPPORTED_RETRY_DELAY
+                return None
```

```
In music-assistant/server, PR #7143 (fork branch nyakaspeter:alexa-echo-position, base dev): in music_assistant/providers/alexa/__init__.py make a 404 from /alexa/playback-state set provider._playback_state_retry_at to loop.time() + PLAYBACK_STATE_UNSUPPORTED_RETRY_DELAY (new constant, 600 s) and replace ClientTimeout(total=5) with a PLAYBACK_STATE_TIMEOUT constant. Update tests/providers/alexa/test_echo_position.py so the 404 case backs off too. Run pytest tests/providers/alexa and pre-commit run --all-files. Do not post on GitHub.
```

**For a maintainer:** should a queue-controller owner review the shared-controller change, or should it be split out? Merge before the skill PR #38 ships?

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

<details><summary>[server#7209 Let the sleep timer stop at the end of the current item or chapter](https://github.com/music-assistant/server/pull/7209) `L` `open maintainer point` · almost ready · needs maintainer attention</summary>

**Author:** fmunkes (maintainer) · **Head:** `bf13a9c` · **Attention since:** 2026-10-28T23:02Z · merges cleanly, not behind dev · +746/−26, 15 files · CI red only because the models pin lacks `SleepTimerMode` (models#448 unreleased)

Adds END_OF_ITEM and END_OF_CHAPTER sleep timer modes, rebuilt after Marvin's request: the stop target lives on the queue data, the stop happens on playback position in the per-second update, `_get_next_index` gates the target item, and `_handle_stop`/`mark_ended` clear it. Companions: models#448, frontend#3050. The rebuilt design matches Marvin's request point by point. Tests (new `test_sleep_timer.py`, about 320 lines) cover the stop-position maths, the gate, natural end vs device skip, and clearing.

**Human reviews:** MarvinSchenkel (Team) [asked for the rework](https://github.com/music-assistant/server/pull/7209#issuecomment-6471298591); fmunkes [answered it](https://github.com/music-assistant/server/pull/7209#issuecomment-6482945239) at 23:02Z. Open point, waiting on Marvin to confirm the rework. OzGav's comment is informational.
**Feedback posted:** [review](https://github.com/music-assistant/server/pull/7209#pullrequestreview-5691221150), no requested changes.

**Team only**
- Claude: 0 critical, 0 problem, 2 minor.
  - minor `music_assistant/controllers/player_queues/controller.py:2300`: clearing the target goes through three helpers (`_forget_sleep_timer_target`, `_clear_sleep_timer`, `drop_sleep_timer_target`) and calls back and forth with the players controller's private `_clear_sleep_timer`; one public entry point would be simpler (also raised by OHF-Sage, counted once).
  - minor `music_assistant/controllers/players/helpers.py:273`: the +1 s look-ahead also applies when the timer is set in the last second of a chapter, so a whole extra chapter plays (also raised by GPT; the author declined it earlier).
- GPT: ok; minor `helpers.py:273` the look-ahead above: confirmed (same as Claude's 2nd minor).
- OHF-Sage: ok; minor `controller.py:2318` clearing back and forth: confirmed (same as Claude's 1st minor). Problem `playback_tracker.py:684` "`_handle_sleep_timer` stops on any IDLE report, which a player can send briefly during an item switch": rejected, not shown to happen. The reports are held by the queue's transition guard until `play_index` has moved the stop point, and the existing end-of-queue path debounces separately. Worth a maintainer glance on a real Sonos/Cast.
- Tests could not be run (review is read-only). Earlier Copilot threads against the old deadline design are resolved by the rebuild; 4372107289 (look-ahead) still applies as minor, 4372372164 (stale pre-seek report) is core queue behaviour and out of scope.

Ready to post (minor, not posted):

```text
[!NOTE] (team to post if wanted) music_assistant/controllers/player_queues/controller.py:2318
Clearing the sleep timer goes queue -> players controller -> back into the queue's drop_sleep_timer_target, which only works because the target is already cleared. A single public clear on one controller would be simpler.
```


**Update 2026-10-29T10:45:26Z:** New head f5cc5b3 fixes Copilot's two criticals (timer stop on the last item no longer refills the queue; short items no longer stop halfway). No findings: GPT's chapter-seek and last-second points rejected (documented limitation, unrealistic edge), Sage's private-method call rejected (precedent in stop/pause), Sage's models pin point confirmed (CI red until models#448 is released and pinned). [Review posted](https://github.com/music-assistant/server/pull/7209#pullrequestreview-5696626695) on this head, no code changes requested. Open: Marvin to confirm the rework; schema 100 clash with #7170; coordinated merge with frontend#3050.

</details>

<details><summary>[server#7297 Show song details from Italian RadioMediaset radio stations](https://github.com/music-assistant/server/pull/7297) `M` `behind dev` · ready to merge · needs maintainer attention</summary>

**Author:** OzGav (Team) · **Head:** `85cee30` · **Run:** 2026-10-29T03:44Z

**Summary**
Adds a branch to the station title parser for RadioMediaset stations (`ARTIST~TRACK~ALBUM~YEAR~...`), shown as "Artist - Track" and used for the artwork lookup with the album. The function is renamed to `parse_station_stream_title`; tests added, existing assertions unchanged. CI green, Copilot approved an earlier commit (this head only rewords a comment), 1 commit behind dev (unrelated). Not auto-approvable: it changes `controllers/` and `helpers/`, not a single provider.

**Human reviews:** none. **Feedback posted:** [review](https://github.com/music-assistant/server/pull/7297#pullrequestreview-5692611056), looks good.

**Team only**
- Claude: 0 problems; 1 minor, optional: the rename adds some churn. GPT and OHF-Sage: no findings.
</details>

<details><summary>[server#7292 Add bookmarks for audiobooks and podcast episodes](https://github.com/music-assistant/server/pull/7292) `L` · almost ready · waiting for author</summary>

Adds per-user bookmarks on audiobooks and podcast episodes: kept by the provider where it supports bookmarks, otherwise stored by Music Assistant in a new `bookmarks` table (library copies only), plus `start_position` on `play_media`. API schema 100. The table is created with `CREATE TABLE IF NOT EXISTS`, so no migration is needed. Earlier Copilot findings (another account's bookmarks, provider edits for non-library items, rows surviving user deletion) are fixed in f3b6141.

**Human reviews:** only the author (fmunkes, Team) replied on the Copilot threads. No other human review. The github-actions critical gate comment (draft until the `[CRITICAL]` thread is resolved) is still on the PR.

**Spec:** no backlog item linked. Companion PRs: models#451 (open), frontend#3074 (draft).

**CI:** `lint` (mypy) and all `pytest` jobs fail on head f3b6141 because `music_assistant_models` 1.1.231 has no `MediaItemBookmark`, `BOOKMARKS_UPDATED` or the `*_BOOKMARKS(_EDIT)` provider features. They need models#451 released and the pin bumped.

**Feedback posted:** a review on head f3b6141 asking for the pin bump once models is released.

**For the team:** Claude: 0 critical, 0 problems, 7 minor (not posted): (1) `_bookmark_storage` (bookmarks.py:233-241) builds a throwaway `ProviderMapping` to call the private `_write_target_mappings`; a public helper in `helpers/provider_access.py` would be cleaner. (2) bookmarks.py:129-133: one provider's `get_bookmarks` error blanks the whole merged list; catch and log per copy. (3) No provider implements the bookmark features yet, so the native-provider branch is dead code for now; ask whether it should land with the first provider. (4) `start_position` applies to every item when `media` is a list and is ignored for a podcast. (5) Private docstring of `_bookmark_storage` is multi-line (bookmarks.py:210-215). (6) websocket_client.py:650-651 comment reads like a patch note. (7) The parametrized test is still named `test_favorite_update_reaches_its_own_user_only`. GPT: 1 problem, confirmed as minor only: `start_position` goes through `_get_resume_position`, which rewinds 500 ms (30 s starts at 29 s), and an item with no known duration starts at 0 (media_resolver.py:1173); 1 minor docstring finding, the same as (5). OHF-Sage: 2 minor, (5) again, and a wasted `get_resume_position` fetch for episodes when `start_position` is given (media_resolver.py:1216), confirmed minor.

Ready-to-post comment for (2):

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

If one copy's provider raises in `get_bookmarks`, the whole merged listing fails, including the bookmarks Music Assistant stores for the other copies. Catching and logging per copy would keep the list usable.
```

Suggested fix: bump `music-assistant-models` in `pyproject.toml` once models#451 is released; nothing else is required.
</details>
