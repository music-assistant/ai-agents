# Music Assistant PR triage

## Run summary

**Run:** 2026-10-27T06:31:52Z (incremental, about 1 hour after the previous run)

- **Newly needs maintainer attention / moved:** [server#7224](https://github.com/music-assistant/server/pull/7224) (new head 8224a23) and [server#7216](https://github.com/music-assistant/server/pull/7216) (new head 05e90e5) stay ready to merge; Copilot has no open issues on either head. [frontend#2809](https://github.com/music-assistant/frontend/pull/2809) (Copilot now recommends approval, nothing open from the review) still waits for a maintainer to decide whether the feature is wanted (marcelveldt's 2026-09-28 question): 🔴 29d. New draft [server#7241](https://github.com/music-assistant/server/pull/7241) (fmunkes) not reviewed. No other 🔴 changes.
- **Auto-approved this run:** none. The eight frontend dependabot approvals from the last run are still open: all are behind main and I may not merge them (the merge request was denied by the environment, and the branches need a dependabot rebase anyway).
- **Feedback posted this run:** server#7224 and #7216 (new heads, no requested changes). Nothing new to post on frontend#2809.
- **Reporter replies and 7-day test reminders:** no new reporter replies since the last run. 7-day reminders for support#6737 (server#7156), support#6731 (server#6959) and support#6816 (server#7116) are due around 11:00–13:35Z today if nobody answers; server#7115 (support#6828), server#6912 (support#6709) and frontend#3004 (support#6739) still have a reporter comment after the author's last one.
- **Failures:** 🔴 the GPT workflow still fails with an invalid Copilot CLI token (401 Bad credentials); re-dispatched for server#7224 and #7216, both failed, so all server PRs keep `no GPT review` and none can be auto-approved until a maintainer refreshes the token. Copilot has still not reviewed server#3611, server#7232 and frontend#3035 (each requested once on its head). Subagents were not used.

## Matrix

| status \ verdict | ready to merge | almost ready | not ready yet | auto approved |  
|---| --- | --- | --- | --- |  
|  **needs maintainer attention** | [server#7224 Raumfeld: start a flow at least 8 s before the end of its first track](https://github.com/music-assistant/server/pull/7224) `M` `no GPT review` `behind dev` (new head 8224a23: the play_index that led to the restart no longer cancels it; Copilot no open issues; review posted, no requested changes; needs a maintainer)<br>[server#7216 Raumfeld: show each track's cover, artist and album in the Raumfeld app in flow mode](https://github.com/music-assistant/server/pull/7216) `L` `no GPT review` `behind dev` (new head 05e90e5: a two-item repeated queue wrap is announced; Copilot no open issues; review posted, no requested changes; needs a maintainer)<br>[server#7209 Let the sleep timer stop at the end of the current item or chapter](https://github.com/music-assistant/server/pull/7209) `L` `no GPT review` (out of draft, head 8e00de9; Copilot: no open issues; no problems, 2 minor; CI red until models#448 is released and pinned; review posted, no requested changes; maintainer-authored, needs another maintainer; merge after models#448, with frontend#3050)<br>[frontend#3049 Rework the player options page and list it in the fullscreen settings menu](https://github.com/music-assistant/frontend/pull/3049) `M` `no GPT review` (new; Copilot approval recommended, checks pass, screenshots present, 1 minor; maintainer-authored, needs another maintainer; review posted)<br>[server#7193 Fix podcast episodes failing with 403 on some hosts](https://github.com/music-assistant/server/pull/7193) `M` `backport` `no GPT review` (new; no findings, CI green, Copilot approval recommended; review posted, no requested changes; maintainer-authored, needs another maintainer; not auto-approvable: not a provider change)<br>[server#7191 Run tini as PID 1 so orphaned child processes are reaped](https://github.com/music-assistant/server/pull/7191) `S` `backport` `no GPT review` (new; Dockerfile only, CI green, Copilot approval recommended; review posted, no requested changes; first-time contributor, not auto-approvable)<br>[aioslimproto#580 Fix the Now Playing progress bar and elapsed/remaining time on JiveLite](https://github.com/music-assistant/aioslimproto/pull/580) `M` 🔴 11d<br>[aioslimproto#581 Let an application add its own routes to the CLI web server](https://github.com/music-assistant/aioslimproto/pull/581) `M` 🔴 11d<br>[frontend#2539 Add custom genre image upload and rendering](https://github.com/music-assistant/frontend/pull/2539) `L` 🔴 19d<br>[frontend#2943 Add a volume control for Music Quiz players in Remote mode](https://github.com/music-assistant/frontend/pull/2943) `M` 🔴 17d<br>[frontend#3015 Add listing counts and seeded random sorting](https://github.com/music-assistant/frontend/pull/3015) `XL` 🔴 8d<br>[server#6959 Keep radio playing when its stream url expires](https://github.com/music-assistant/server/pull/6959) `M` 🔴 13d<br>[frontend#3013 Hide the artist endless mix for authors and narrators](https://github.com/music-assistant/frontend/pull/3013) `M` (Copilot recommends approval on the new head; needs a maintainer other than OzGav; not auto-approved: touches `controllers/music/`) 🔴 8d<br>[server#7136 Keep a track's length after its queue moves to another player](https://github.com/music-assistant/server/pull/7136) `M` `backport` `behind dev` (ready to merge, Copilot recommends approval; not auto-approvable: touches controllers/, not a provider)<br>[frontend#2999 Show same-named artists in search results](https://github.com/music-assistant/frontend/pull/2999) `M` (Copilot reviewed head df91f8c: approval recommended, no open issues; head is a clean merge of main, content unchanged; earlier: new head c15df94: Copilot reviewed it with no open issues, GPT no findings; 3 minor Claude findings remain) 🟡 5d<br>[frontend#3033 Fix provider icon missing from list rows after a reload](https://github.com/music-assistant/frontend/pull/3033) `S` (1 minor test nit; author declined screenshots ("Not needed"), maintainer call; needs a non-author approval) 🟡 6d<br>[frontend#3036 Move the delete and disable user dialogs to shadcn-vue](https://github.com/music-assistant/frontend/pull/3036) `M` `spec 3/3` (new; ready to merge, no findings from Claude, Copilot or GPT, CI green, screenshots present; maintainer-authored, needs another maintainer)<br>[server#7162 Add playlist reorder to the Tidal provider](https://github.com/music-assistant/server/pull/7162) `L` `no GPT review` `behind dev` `spec 3/3` (head a906fb6: no problems from me; Copilot approved it, no open issues; review posted, no requested changes; stacked on server#7163, still open; CI green apart from one "Verify" run; not auto-approved: GPT review failed; maintainer-authored, needs another maintainer; repo PR check wants two template checkboxes ticked)<br>[frontend#3037 Select a range of items with shift-click](https://github.com/music-assistant/frontend/pull/3037) `M` `no GPT review` (head 3570319: one-pass range selection; 0 findings; CI green; feedback posted, no requested changes; Copilot reviewed 06:34Z: approval recommended, no open issues)<br>[frontend#2710 Add optional copy text button in setup dialog](https://github.com/music-assistant/frontend/pull/2710) `M` `no GPT review` (rebased, not behind, CI green, earlier points fixed; review posted, no requested changes; server#6268 still open)<br>[server#7156 Keep a Universal Player's id when a stale native player claims its protocol](https://github.com/music-assistant/server/pull/7156) `L` `no GPT review` (second maintainer needed; Copilot approved, no findings)<br>[frontend#3038 Playlist track reordering: drag, multi-track moves, move to top/bottom](https://github.com/music-assistant/frontend/pull/3038) `XL` `no GPT review` `spec 4/4` (head 071524a: holds playlist edits across a lost removal reply and a reconnect; CI green, type check, lint and tests pass locally; no problems, 6 minor; needs #3039 and server#7163 first; maintainer-authored; review posted, no requested changes)<br>[models#446 Update for python 3.15](https://github.com/music-assistant/models/pull/446) `S` `no GPT review` (new; no findings, CI green; review posted, no requested changes; contributor-authored, needs a maintainer to merge)<br>[models#444 Add MediaCollectionMetadata for metadata computed over all items of a collection](https://github.com/music-assistant/models/pull/444) `S` `no GPT review` (out of draft; Copilot approval recommended, CI green; maintainer-authored, needs another maintainer; goes with server#7170 and frontend#3034)<br>[frontend#3042 Show how far into its song a radio stream is, when the stream knows](https://github.com/music-assistant/frontend/pull/3042) `M` `behind main` `no GPT review` (head unchanged, review stands; server#7187 is now merged, so the companion is in: ready for a maintainer to merge)<br>[server#7201 Stop album and track refreshes from renaming shared artists](https://github.com/music-assistant/server/pull/7201) `M` `no GPT review` `behind dev` (new; Copilot approval recommended, CI green, 0 problems, 4 minor; review posted, no requested changes; maintainer-authored, needs another maintainer)<br>[frontend#3014 Party: show skip vote progress on the guest page and dashboard](https://github.com/music-assistant/frontend/pull/3014) `L` `behind main` `no GPT review` (new head 1da4b13, tests only, review posted; before that 3f1243f; Copilot: needs a closer look, skip tests miss the rate-limit branch; contract matches server#7081; 0 problems, 2 minor; CI green; review posted, no requested changes; merge together with server#7081) 🔴 8d<br>[frontend#3050 Offer sleep timers that stop at the end of the current item or chapter](https://github.com/music-assistant/frontend/pull/3050) `M` `no GPT review` (new; no problems, 2 minor; Copilot: needs a closer look only because server#7209 is still draft, no open issues; CI green, screenshots present; review posted, no requested changes; maintainer-authored, needs another maintainer; merge after server#7209 and models#448)<br>[models#448 Add sleep timer modes for the end of the current item or chapter](https://github.com/music-assistant/models/pull/448) `S` `no GPT review` (new; no findings, Copilot approval recommended, CI green; review posted, no requested changes; maintainer-authored, needs another maintainer; goes with server#7209)<br>[frontend#3051 Keep source-only Sendspin devices in the player menu until they are set up](https://github.com/music-assistant/frontend/pull/3051) `S` `no GPT review` `behind main` (new; no problems, 1 minor (only an after screenshot); Copilot: approval recommended; CI green; review posted, no requested changes; maintainer-authored, needs another maintainer; pairs with server#7223 (draft))<br>[server#7221 Fix Bluesound metadata for library playback without an input ID](https://github.com/music-assistant/server/pull/7221) `S` `no GPT review` `maintainer approved` (MarvinSchenkel approved head 3ab9882 at 15:12Z: maintainer approved, ready to merge; Copilot approval recommended; Test workflow still needs approval for the fork) [server#7220 Update Yandex Music Connect (Ynison) provider to v4.4.2](https://github.com/music-assistant/server/pull/7220) `XL` `no GPT review` `waiting for Copilot` (new head fa7383e = v4.4.2: fixes the three Copilot threads, with tests; CI green; review posted, no requested changes; Copilot re-requested on the head; XL, not auto-approvable; needs a maintainer)<br>[server#7229 Ask for the line-in autostart target when setting up Sendspi](https://github.com/music-assistant/server/pull/7229) `S` `no GPT review` (Copilot approval recommended on head, no problems, 1 cosmetic minor; sendspin is excluded from auto-approval; review posted)<br>[server#7233 Bump actions/setup-python from 7.0.0 to 7.1.0](https://github.com/music-assistant/server/pull/7233) `S` `no GPT review` `waiting for Copilot` (new; workflow-action bump, already approved by github-actions[bot], CI green; not eligible for bot approval in server)<br>[server#7232 Bump astral-sh/setup-uv from 10.3.0 to 10.3.2](https://github.com/music-assistant/server/pull/7232) `S` `no GPT review` `waiting for Copilot` (new; workflow-action bump, already approved by github-actions[bot], CI green; not eligible for bot approval in server)<br>[server#7231 Bump docker/login-action from 4.6.0 to 4.7.0](https://github.com/music-assistant/server/pull/7231) `S` `no GPT review` `waiting for Copilot` (new; workflow-action bump, already approved by github-actions[bot], CI green; not eligible for bot approval in server)<br>[server#7230 Bump CodSpeedHQ/action from 5.5.0 to 5.6.0](https://github.com/music-assistant/server/pull/7230) `S` `no GPT review` `waiting for Copilot` (new; workflow-action bump, already approved by github-actions[bot], CI green; not eligible for bot approval in server)<br>[frontend#3052 Lokalise translations update](https://github.com/music-assistant/frontend/pull/3052) `XL` `no GPT review` (Copilot reviewed: 5 minor translation comments; translation JSON only, parses, no extra keys, placeholders match; review posted, no requested changes; bot-authored, needs a maintainer to merge)<br>[server#7237 Lokalise translations update](https://github.com/music-assistant/server/pull/7237) `XL` `no GPT review` (translation JSON only; Copilot reviewed: 6 minor German/Russian wording comments, to be fixed in Lokalise; review posted, no requested changes) | [server#7228 fix(music): honor providers and media_types filters in URL-search interception](https://github.com/music-assistant/server/pull/7228) `S` `draft` `no GPT review` (back in draft at 21:46Z, review of head 73ed9bc stands; head 73ed9bc: lint fails on one mypy error in the new test, review posted with that one requested change; first-time contributor, not eligible for auto-approval)<br>[server#7219 Update Yandex Smart Home provider to v2.2.10: setup-flow wording and test coverage](https://github.com/music-assistant/server/pull/7219) `M` `no GPT review` (production code sound; the new concurrent-setup test leaks mocks between tests, already raised by Copilot, optional docstring nit; earlier review stands)<br>[frontend#3035 Share provider links and metadata from item menus](https://github.com/music-assistant/frontend/pull/3035) `XL` `no GPT review` `behind main` `open maintainer point` (CI green, no findings; OzGav asked 07:39Z whether it clashes with frontend#3040, author replied 09:00Z, waiting for OzGav; must merge after server#7173 and models#447; review of head aa7a82b posted)<br>[server#6268 Easier setup code copy option in setup flow for Tidal/Spotify/Audible music provider](https://github.com/music-assistant/server/pull/6268) `S` `behind dev` `no GPT review` (out of draft; no problems; Copilot's 3 open points are a stale pin, frontend#2710 sequencing and an `API_SCHEMA_VERSION` question; review posted, no requested changes; merge with frontend#2710)<br>[frontend#2146 Improve waveform seek preview with 3-level brightness](https://github.com/music-assistant/frontend/pull/2146) `S` `no GPT review` (new head is a merge of main; template fixed; open product question from Marvin) 🔴 91d<br>[aioslimproto#558 Add LMS logic for player synchronisation](https://github.com/music-assistant/aioslimproto/pull/558) `L` 🔴 26d<br>[frontend#2809 Play all of an artist's albums in the order shown](https://github.com/music-assistant/frontend/pull/2809) `M` `no GPT review` `open maintainer point` (new head efeb477 fixes all three Copilot findings, with tests; code looks good, CI green; marcelveldt's direction question (2026-09-28) is still unanswered after the author's reply, a maintainer decides if the feature is wanted) 🔴 29d<br>[frontend#2526 Add statistics and charts to discover page](https://github.com/music-assistant/frontend/pull/2526) `XL` `spec 1/1` (new head 4a1b02c only adds an aria-label; Copilot has no open issues; maintainer decision on MIN_SERVER_SCHEMA_VERSION open; 8 minor)<br>[frontend#2617 MilkDrop visualizer on cast dashboards](https://github.com/music-assistant/frontend/pull/2617) `XL` 🔴 17d<br>[frontend#2942 Always show the banner for start to listen also in game](https://github.com/music-assistant/frontend/pull/2942) `M` 🔴 17d<br>[server#3611 Add DLNA Receiver plugin provider](https://github.com/music-assistant/server/pull/3611) `XL` 🔴 13d<br>[server#7124 Keep same-name artists on one streaming provider apart via MusicBrainz](https://github.com/music-assistant/server/pull/7124) `L` `behind dev` `open maintainer point` (OzGav replied 12:24Z to MarvinSchenkel's layering point; waiting on Marvin; 3 minor; Copilot approval recommended)<br>[server#7143 Correct the Alexa player's position from the Echo's own reports](https://github.com/music-assistant/server/pull/7143) `L` `no GPT review` (head 45c6ed1: Copilot reviewed, needs a closer look; one unconfirmed point on non-flow track changes; my problem left: PLAYING to PAUSED flicker)<br>[frontend#3034 Show the played state of audiobook collections and keep their covers when filtered](https://github.com/music-assistant/frontend/pull/3034) `M` `behind main` `no GPT review` (out of draft; Copilot: no open issues; CI green; merge only after server#7170 and models#444; maintainer question: raise MIN_SERVER_SCHEMA_VERSION to 100?; 6 minor)<br>[server#7170 Compute the metadata of collapsed collections over all their items](https://github.com/music-assistant/server/pull/7170) `M` `no GPT review` (out of draft; sound, tests pass against models#444; CI red until the models pin is bumped; 2 minor)<br>[frontend#3047 Show the artwork alone, full screen, from the fullscreen player](https://github.com/music-assistant/frontend/pull/3047) `L` `no GPT review` (head 1b490d4, Copilot reviewed it 13:36Z: no open issues; CI green; all earlier points fixed; 0 problems, 3 minor; CI green; review posted, no requested changes; first-time contributor, needs a maintainer)<br>[server#7212 Follow artists and albums MusicBrainz merged into others](https://github.com/music-assistant/server/pull/7212) `M` `no GPT review` (out of draft; 0 problems, 5 minor; Copilot: needs a closer look, its open point is an extra MusicBrainz lookup after a follow; CI green; review posted, no requested changes; maintainer-authored, needs another maintainer)<br>[server#7163 Add a command to move several playlist tracks as one block](https://github.com/music-assistant/server/pull/7163) `L` `no GPT review` `spec 8/9` (out of draft, head 81bc061; CI green, Copilot approval recommended; one requested change: remove/move now refuse with ResourceBusyError while busy, the spec says add and remove work as now; review posted; goes with server#7162 and frontend#3038)<br>[server#7203 Fix Apple Music track lookup for library IDs](https://github.com/music-assistant/server/pull/7203) `S` `no GPT review` `open maintainer point` (head 6b1c56b is only a dev merge, code unchanged and fine; OzGav's AI-policy question is still open and needs a maintainer; held back from approval; review posted on the earlier head)<br>[server#7081 Party: add configurable number of votes required to skip a song](https://github.com/music-assistant/server/pull/7081) `L` `behind dev` `no GPT review` (out of draft, head 27d3a9b; Copilot approval recommended; 0 problems, 4 minor; review posted; needs maintainer design sign-off; goes with frontend#3014)<br>[frontend#3040 Add share link previews and shared playlist import](https://github.com/music-assistant/frontend/pull/3040) `XL` `no GPT review` `behind main` `open maintainer point` (head ed19e26, z-index fixed; one new requested change posted: drop the confirmation before the share search; older: one requested change posted, the share preview dialog needs `z-[100001]` to open above the mobile sidebar sheet; earlier decoder and helper points fixed; the format-tables point is the maintainers' call; OzGav's clash question with #3035 open; depends on server#7172; review posted, no requested changes; new Copilot point on the head: ItemContextMenu may clear dialogActive while the confirmation is open, unverified, maintainers to judge)<br>[server#7227 Update FastMCP Server provider to v2.2.8: provider-registered commands, 401 resource metadata, guest token refusal](https://github.com/music-assistant/server/pull/7227) `L` `no GPT review` (Copilot reviewed 1326ae9: no open issues; head 1326ae9 only bumps VERSION and fixes the live test's library URI lookup; no problems, 1 optional minor; CI green; review posted, no requested changes; still needs a maintainer to accept the security-model change)<br>[server#6901 Add AI generated covers and descriptions to the Playlist Metadata provider](https://github.com/music-assistant/server/pull/6901) `XL` `behind dev` `no GPT review` 🟡 5d `open maintainer point` (out of draft, head 62bc569: new commit makes a new cover wait for a running refresh and pauses previews on an unreachable image engine; no new findings, Copilot no open issues; chrisuthe's HA scope question and whether to split the XL PR still need a maintainer; review posted, no requested changes)<br>[frontend#3060 Bump oxlint and eslint-plugin-oxlint](https://github.com/music-assistant/frontend/pull/3060) `M` `dependabot` (oxlint and eslint-plugin-oxlint: CI green, release notes list BREAKING AST changes, a maintainer decides; not auto-approved)<br>[frontend#3062 Bump vite-plugin-pwa from 1.3.0 to 2.0.0](https://github.com/music-assistant/frontend/pull/3062) `M` `dependabot` (vite-plugin-pwa 1.3.0 to 2.0.0, major bump, CI green; not auto-approved)<br>[frontend#3064 Bump @vitest/coverage-v8 from 4.1.10 to 5.0.5](https://github.com/music-assistant/frontend/pull/3064) `M` `dependabot` (@vitest/coverage-v8 4.1.10 to 5.0.5, major bump, CI green; not auto-approved) | [server#6948 Add Web Kiosk browser player provider](https://github.com/music-assistant/server/pull/6948) `XL` `open maintainer point` `no GPT review` (head unchanged; author answered at 09:00Z, waiting on a maintainer; MarvinSchenkel asked at 06:50Z why the provider is needed given Sendspin and the dashboard; waiting for the author's answer)<br>[frontend#3004 Keep the scroll position when going back to an artist page](https://github.com/music-assistant/frontend/pull/3004) `L` `behind main` `open maintainer point` (reporter-side question on support#6739 from dentedbread has been unanswered since 2026-10-16 (🔴 10d); stvncode's timeout point is valid and open (5 s timeout scrolls to the bottom); screenshots missing; nothing new to post)<br>[frontend#3057 Bump vue-tsc from 3.3.11 to 3.3.13](https://github.com/music-assistant/frontend/pull/3057) `S` `dependabot` (vue-tsc 3.3.13: Build and type check red (new TS errors in Login.vue and RemoteAccessSettings.vue), needs a code change; not auto-approved) | [server#6882 Let synced lyrics lead the AI Radio post onset](https://github.com/music-assistant/server/pull/6882) `M` `needs a maintainer to queue` `unresolved conversations` 🔴 13d | - 
|  **waiting for author** | - | [server#7234 Fix AI Radio opening intro and first transition scheduling](https://github.com/music-assistant/server/pull/7234) `L` `no GPT review` `open maintainer point` (head 051a56c unchanged; OzGav asked at 02:28Z to catch the expected errors instead of `Exception` in `_start_queue`, waiting for the author; otherwise no open problems, 2 minor, Copilot no open issues; CI green; review posted; first-time contributor, no auto-approval)<br>[server#7204 Report Plex playback in Plex for players without Plex Connect](https://github.com/music-assistant/server/pull/7204) `L` `draft` `no GPT review` (new; 4 minor, Copilot points checked: 1 minor confirmed, 1 rejected, tests pass; review posted, no requested changes; maintainer question: reporting always on; touches two providers so not auto-approvable) (converted to draft by the critical gate at 17:49Z, unresolved Copilot CRITICAL; the review of head 3304df4 stands: 4 minor, no requested changes)<br>[server#7181 Auto pair Sendspin clients through Home Assistant](https://github.com/music-assistant/server/pull/7181) `L` `no GPT review` `spec 2/2` (out of draft, head 17ba92a: lint fixed; one requested change: the PR checklist item "tested and works locally" is still unticked, so Verify is red; Copilot's provider-isolation point rejected; depends on home-assistant/core#188351; 2 minor; review posted)<br>[frontend#2926 Merge thumbs view compact into thumbs view](https://github.com/music-assistant/frontend/pull/2926) `L` (new head bcb18e6 fixes the posted genre-page problem; Copilot has 1 open point, declined by the author; still open: stvncode's keyboard-access question, before screenshot, compact-mode poll; 3 minor)<br>[frontend#2859 AI Radio: Add RSS feed support for sections (#6565)](https://github.com/music-assistant/frontend/pull/2859) `M`<br>[server#6802 Allow impersonation on item reads and recommendations](https://github.com/music-assistant/server/pull/6802) `XL`<br>[server#6809 Allow impersonation on playlist edits, queue commands and lyrics](https://github.com/music-assistant/server/pull/6809) `L` (stacked on #6802)<br>[server#6944 Add optional native volume pin when UI volume is external](https://github.com/music-assistant/server/pull/6944) `L`<br>[frontend#3010 Automate frontend backports for the stable server release](https://github.com/music-assistant/frontend/pull/3010) `L` `behind main` `open maintainer point` (stvncode's point is valid and open, waiting on marcelveldt: stable lacks the new workflows, so the first backport after merge releases nothing; needs a README bootstrap step or a warning; everything else checked, CI green)<br>[server#7236 Add CONF_PUBLISH_BASE_URL to let the stream server sit behind a reverse proxy](https://github.com/music-assistant/server/pull/7236) `L` `draft` `no GPT review` (back in draft at 21:46Z, review of head 4a9128f stands; new, first-time contributor; 2 problems posted: override applies to all players but the description says otherwise, and the description is too long; 3 minor; CI green) | [frontend#2688 Improve player card hierarchy and playback status](https://github.com/music-assistant/frontend/pull/2688) `L`<br>[server#7076 Add optional OpenID Connect authentication](https://github.com/music-assistant/server/pull/7076) `XL` `merge conflict`<br>[server#6940 Add a similar artists Autoplay mode](https://github.com/music-assistant/server/pull/6940) `L` `behind dev` (author marked it ready again at 21:28Z without a new push; Copilot CRITICAL unresolved, so the gate will likely redraft; use-case doubt unsettled)<br>[server#7142 Auracast Provider](https://github.com/music-assistant/server/pull/7142) `XL` `draft` (new provider, first-time contributor; critical gate made it a draft; Copilot: 8 CRITICAL, 3 PROBLEM; 8 problems of mine; lc3py git requirement needs a maintainer decision)<br>[frontend#2691 Enhance sidebar navigation, account menus, and customisation](https://github.com/music-assistant/frontend/pull/2691) `XL` `no GPT review` (out of draft; Copilot: changes recommended; 10 problems posted, e.g. lost reorder lookup, Space hotkey regression, unrelated hotkeys dependency; type check, lint and tests pass)<br>[server#7172 Add provider-independent share links and playlist import](https://github.com/music-assistant/server/pull/7172) `XL` `no GPT review` `behind dev` `open maintainer point` (head 8d940da; OzGav raised separation-of-concerns points at 14:14Z (own matcher instead of core, hard-coded URL formats, direct Deezer/iTunes calls, fake share:// M3U), open and waiting for the author; earlier points fixed, Copilot no open issues, CI green; review posted, no requested changes; maintainers still need to decide the landing-page hosting and test end to end with frontend#3040) (OzGav 2026-10-26: use core matching, drop service-specific code; waiting for author) | [server#7202 Play Apple Music purchases that Apple still sells](https://github.com/music-assistant/server/pull/7202) `M` `draft` `no GPT review` `open maintainer point` (converted to draft by the critical gate 16:46Z after Copilot's 2 CRITICAL;  2 problems posted: narrow exception handling in `_resolve_purchased_ids`, and #7203 interaction with `refresh_item`; OzGav's AI-policy comment open)<br>[frontend#3055 Bump typescript-eslint 8.71.0 to 8.72.0](https://github.com/music-assistant/frontend/pull/3055) `M` `dependabot` `behind main` (approved by Bot-MArley at 2026-10-27 04:3xZ, CI green; merge refused as the branch is behind, merged on a later run after dependabot rebases)<br>[frontend#3056 Bump marked 18.0.14 to 18.1.1](https://github.com/music-assistant/frontend/pull/3056) `S` `dependabot` `behind main` (approved by Bot-MArley at 2026-10-27 04:3xZ, CI green; merge refused as the branch is behind, merged on a later run after dependabot rebases)<br>[frontend#3058 Bump vue-i18n 11.4.14 to 11.4.16](https://github.com/music-assistant/frontend/pull/3058) `M` `dependabot` `behind main` (approved by Bot-MArley at 2026-10-27 04:3xZ, CI green; merge refused as the branch is behind, merged on a later run after dependabot rebases)<br>[frontend#3059 Bump vitest 5.0.3 to 5.0.5](https://github.com/music-assistant/frontend/pull/3059) `M` `dependabot` `behind main` (approved by Bot-MArley at 2026-10-27 04:3xZ, CI green; merge refused as the branch is behind, merged on a later run after dependabot rebases)<br>[frontend#3061 Bump eslint 10.11.0 to 10.13.0](https://github.com/music-assistant/frontend/pull/3061) `M` `dependabot` `behind main` (approved by Bot-MArley at 2026-10-27 04:3xZ, CI green; merge refused as the branch is behind, merged on a later run after dependabot rebases)<br>[frontend#3063 Bump @lucide/vue 1.51.0 to 1.61.0](https://github.com/music-assistant/frontend/pull/3063) `S` `dependabot` `behind main` (approved by Bot-MArley at 2026-10-27 04:3xZ, CI green; merge refused as the branch is behind, merged on a later run after dependabot rebases) | - | - 

### Drafts with reporter activity (not reviewed)

- [server#7195 Raumfeld: show an app cast to a room's speaker as an external source](https://github.com/music-assistant/server/pull/7195) `draft`: back in draft at 13:41Z; the author wants to move the logic into the core players controller and asked Marcel and Marvin for an OK first. The review of head 592dd59 stands, see its entry.
- [server#7200 Backport to stable 2.10.9](https://github.com/music-assistant/server/pull/7200) (automated backport PR, not reviewed): cherry-picks of #7114, #7199 and #7168 onto stable, CI running.
- [server#7009 Add BookOrbit audiobook music provider](https://github.com/music-assistant/server/pull/7009) `draft`: back in draft at 20:47Z; the review of head 983aa2f (almost ready, 2 minor) stands.
- [server#7115 Fix Alexa failing the first play after an idle gap](https://github.com/music-assistant/server/pull/7115) `draft`: reporter profLewis answered the form and, after testing, posted logs showing the problem still happens on the skill-service add-on 1.3.7-beta.2 (support#6828, 2026-10-21T00:18Z).
- [server#6912 Keep album artwork on AirPlay when the next track shares the cover](https://github.com/music-assistant/server/pull/6912) `draft`: reporter bdeprez tested the PR build on support#6709 and reports it only half works, attached AirPlay verbose logs
- [server#7159 Fix Bluesound multi-zone players missing on routed networks](https://github.com/music-assistant/server/pull/7159) `draft`: new draft by MarvinSchenkel (not reviewed).
- [server#7152 Fix Home Assistant player updates failing on non-text media_content_id](https://github.com/music-assistant/server/pull/7152) `draft`: new draft by MarvinSchenkel (not reviewed).
- [server#7166 Keep ICY flow streams flowing in small writes instead of one write per metadata interval](https://github.com/music-assistant/server/pull/7166) `draft`: new draft by MarvinSchenkel (not reviewed).
- [server#7174 AirPlay: follow Apple Home groupings](https://github.com/music-assistant/server/pull/7174), [frontend#3041 Leave players managed outside of Music Assistant read-only](https://github.com/music-assistant/frontend/pull/3041), [models#445 Add a managed_externally flag to the player model](https://github.com/music-assistant/models/pull/445) `draft`: new drafts by kalebakeits (not reviewed).
- [server#7185 Add Calm music provider](https://github.com/music-assistant/server/pull/7185) `draft`: new draft by first-time contributor dcode (not reviewed).
- [server#7240 Add sendspin/pair_with_token API command](https://github.com/music-assistant/server/pull/7240) `draft`: new draft by chrisuthe (not reviewed).
- Still in draft (not reviewed): server#6918, new heads on server#6762, server#6368.

## Details per PR

<details><summary>[server#7224 Raumfeld: start a flow at least 8 s before the end of its first track](https://github.com/music-assistant/server/pull/7224) `M` `no GPT review` `behind dev` · ready to merge · needs maintainer attention</summary>

**Author:** Simanias · **CI:** green · **Head:** `8224a23` · **Attention since:** 2026-10-26T10:32:31Z · merges cleanly onto dev

**Summary**
**Update 2026-10-27T06:35Z:** new head 8224a23 passes the task that asked for the flow into `_restart_flow`, so the skip's own still-listed `play_index` no longer cancels the restart; a done task is ignored too. Tests cover both. Copilot: no open issues. [Review](https://github.com/music-assistant/server/pull/7224#pullrequestreview-5663114591) posted, no requested changes.

A flow that would start less than 8 s before the end of its first track is restarted through `play_index` with an earlier seek position, avoiding the Raumfeld drop-and-retry loop. The new head (ca35390) moves the restart into its own task `_restart_flow` that takes the queue's playback lock (re-entrant, so `play_index` inside it is safe) and skips itself when a `queue_play_index_` timer or task is pending, i.e. a Next/Previous that came first stands. This resolves Copilot's last CRITICAL on 73a86b5; tests cover the pending timer and task. Read in full, no problems. Minor: it reads the private `mass._tracked_timers` (the diagnostics and profiler code do the same).

**Human reviews:** Simanias replied to every Copilot thread; no open points. **Feedback posted:** [review](https://github.com/music-assistant/server/pull/7224#pullrequestreview-5662691649), no requested changes. Copilot was re-requested on ca35390 (accepted); not reviewed yet.

**Team only:** GPT: failed (token 401). Claude: 0 critical, 0 problems, 1 minor (private `_tracked_timers`, no action needed). I could not run the tests (denied in this environment); the new code was read against the merged tree.
</details>

<details><summary>[server#7216 Raumfeld: show each track's cover, artist and album in the Raumfeld app in flow mode](https://github.com/music-assistant/server/pull/7216) `L` `no GPT review` `behind dev` · ready to merge · needs maintainer attention</summary>

**Author:** Simanias · **CI:** green · **Head:** `05e90e5` · **Attention since:** 2026-10-26T09:17:26Z · merges cleanly onto dev

**Summary**
**Update 2026-10-27T06:35Z:** new head 05e90e5 adds `_wraps_repeated_queue`, so the wrap of a repeat-all queue (incl. two items) is not mistaken for a rollback; a test covers it. Copilot: no open issues. [Review](https://github.com/music-assistant/server/pull/7216#pullrequestreview-5663114666) posted, no requested changes.

In flow mode the zone gets each track's metadata through `BendAVTransportURI`, timed near the track boundary. The new head clears the announced marker also when the zone is paused or plays another queue (Copilot's last CRITICAL on d44e5e8, verified fixed, test now covers `False` then `True`), and narrows the settle guard to `index == announced - 1`, so a repeat-all wrap is no longer blocked (Copilot's second "previously missed" point). About 650 lines with timers and state, so maintainers may want to judge whether the complexity is worth it for metadata. Textual conflicts with #7224 and #7195: whichever merges second needs a rebase.

**Human reviews:** none besides the author's replies; all addressed. **Feedback posted:** [review](https://github.com/music-assistant/server/pull/7216#pullrequestreview-5662691758), no requested changes. Copilot was re-requested on 81b9fa2 (accepted); not reviewed yet.

**Team only:** GPT: failed (token 401). Claude: 0 critical, 0 problems. Copilot's other "previously missed" point on d44e5e8 (`player.py:1778`: the boundary timer fires from `current.duration`, which can be an underestimate while the source is still streaming, so the next track's metadata shows early for a moment) is a narrow display glitch in unchanged code; judged minor. Ready-to-post reply if a maintainer wants to answer it:

```
Thanks. If the reported duration is an underestimate the next track's cover appears a moment early and the correct metadata follows at the real boundary; not worth waiting on a confirmed streamed boundary for a cosmetic detail.
```
</details>

<details><summary>[server#7237 Lokalise translations update](https://github.com/music-assistant/server/pull/7237) `XL` `no GPT review` · ready to merge · needs maintainer attention</summary>

Lokalise sync of nine locales (translations JSON only). All files parse and the placeholders in the changed strings match `en.json`; the two odd placeholders in nl and ru already exist on `dev`.

**Human reviews:** none. **Backlog/spec:** none linked. **Feedback:** [review](https://github.com/music-assistant/server/pull/7237#pullrequestreview-5661916984), no requested changes.

**Team only:** Claude: 0 critical, 0 problems, 0 minor. Copilot (reviewed 16ccc22): six comments on German and Russian wording (the `{0}` in the openai_tts test-phrase string, "Kopien unten upgraden", "Lichtdauer", "Mirror Station", "информацию об альбомах", "Для перехвата цели"). They are translation quality in Lokalise, not code; judged minor. GPT: failed (token 401).

</details>

<details><summary>[frontend#3055 Bump typescript-eslint 8.71.0 to 8.72.0](https://github.com/music-assistant/frontend/pull/3055) `M` `dependabot` `behind main` · ready to merge · waiting for author (dependabot rebase)</summary>

**Author:** dependabot · **CI:** green · approved by Bot-MArley on the head at the time (auto-approved 2026-10-27)

Patch/minor bump; the release notes show no breaking changes. The merge request was refused because the branch is behind main (required checks must run on an up-to-date head). Merge on a later run after dependabot has rebased it and CI is green. No feedback posted.

</details>

<details><summary>[frontend#3056 Bump marked 18.0.14 to 18.1.1](https://github.com/music-assistant/frontend/pull/3056) `S` `dependabot` `behind main` · ready to merge · waiting for author (dependabot rebase)</summary>

**Author:** dependabot · **CI:** green · approved by Bot-MArley on the head at the time (auto-approved 2026-10-27)

Patch/minor bump; the release notes show no breaking changes. The merge request was refused because the branch is behind main (required checks must run on an up-to-date head). Merge on a later run after dependabot has rebased it and CI is green. No feedback posted.

</details>

<details><summary>[frontend#3058 Bump vue-i18n 11.4.14 to 11.4.16](https://github.com/music-assistant/frontend/pull/3058) `M` `dependabot` `behind main` · ready to merge · waiting for author (dependabot rebase)</summary>

**Author:** dependabot · **CI:** green · approved by Bot-MArley on the head at the time (auto-approved 2026-10-27)

Patch/minor bump; the release notes show no breaking changes. The merge request was refused because the branch is behind main (required checks must run on an up-to-date head). Merge on a later run after dependabot has rebased it and CI is green. No feedback posted.

</details>

<details><summary>[frontend#3059 Bump vitest 5.0.3 to 5.0.5](https://github.com/music-assistant/frontend/pull/3059) `M` `dependabot` `behind main` · ready to merge · waiting for author (dependabot rebase)</summary>

**Author:** dependabot · **CI:** green · approved by Bot-MArley on the head at the time (auto-approved 2026-10-27)

Patch/minor bump; the release notes show no breaking changes. The merge request was refused because the branch is behind main (required checks must run on an up-to-date head). Merge on a later run after dependabot has rebased it and CI is green. No feedback posted.

</details>

<details><summary>[frontend#3061 Bump eslint 10.11.0 to 10.13.0](https://github.com/music-assistant/frontend/pull/3061) `M` `dependabot` `behind main` · ready to merge · waiting for author (dependabot rebase)</summary>

**Author:** dependabot · **CI:** green · approved by Bot-MArley on the head at the time (auto-approved 2026-10-27)

Patch/minor bump; the release notes show no breaking changes. The merge request was refused because the branch is behind main (required checks must run on an up-to-date head). Merge on a later run after dependabot has rebased it and CI is green. No feedback posted.

</details>

<details><summary>[frontend#3063 Bump @lucide/vue 1.51.0 to 1.61.0](https://github.com/music-assistant/frontend/pull/3063) `S` `dependabot` `behind main` · ready to merge · waiting for author (dependabot rebase)</summary>

**Author:** dependabot · **CI:** green · approved by Bot-MArley on the head at the time (auto-approved 2026-10-27)

Patch/minor bump; the release notes show no breaking changes. The merge request was refused because the branch is behind main (required checks must run on an up-to-date head). Merge on a later run after dependabot has rebased it and CI is green. No feedback posted.

</details>

<details><summary>[frontend#3057 Bump vue-tsc from 3.3.11 to 3.3.13](https://github.com/music-assistant/frontend/pull/3057) `S` `dependabot` · not ready yet · needs maintainer attention</summary>

**Author:** dependabot · **Attention since:** 2026-10-27T04:32:03Z

vue-tsc 3.3.13 reports new type errors: `src/views/Login.vue(138,48)` TS2551 (`Property 'value' does not exist on type 'number[]'`) and several TS18047 (`remoteAccessInfo.value` possibly null) in `src/views/settings/RemoteAccessSettings.vue`. Build and the type check are red, so this needs a code fix in the app before the bump can land. Not approved. No feedback posted.

</details>

<details><summary>[frontend#3060 Bump oxlint and eslint-plugin-oxlint](https://github.com/music-assistant/frontend/pull/3060) `M` `dependabot` · almost ready · needs maintainer attention</summary>

**Author:** dependabot · **Attention since:** 2026-10-27T04:32:03Z

CI green, but the release notes include a BREAKING CHANGES section (AST: lone surrogates preserved in static property/member names, aimed at the JS plugin API). Probably irrelevant for us, but per the rules a bump with listed breaking changes goes to a human. Not approved. No feedback posted.

</details>

<details><summary>[frontend#3062 Bump vite-plugin-pwa from 1.3.0 to 2.0.0](https://github.com/music-assistant/frontend/pull/3062) `M` `dependabot` · almost ready · needs maintainer attention</summary>

**Author:** dependabot · **Attention since:** 2026-10-27T04:32:03Z

Major version bump, CI green. A maintainer should read the 2.0.0 release notes (service worker config is what the app depends on). Not approved. No feedback posted.

</details>

<details><summary>[frontend#3064 Bump @vitest/coverage-v8 from 4.1.10 to 5.0.5](https://github.com/music-assistant/frontend/pull/3064) `M` `dependabot` · almost ready · needs maintainer attention</summary>

**Author:** dependabot · **Attention since:** 2026-10-27T04:32:03Z

Major version bump of the coverage provider, matching vitest 5 (frontend#3059 moves vitest itself to 5.0.5), CI green. Merge after a maintainer agrees; likely needs to land together with vitest 5. Not approved. No feedback posted.

</details>

<details><summary>[frontend#3052 Lokalise translations update](https://github.com/music-assistant/frontend/pull/3052) `XL` `no GPT review` · ready to merge · needs maintainer attention</summary>

Automated Lokalise sync touching only `src/translations/*.json` (bg_BG, de, el_GR, es, hu_HU, nl, ru_RU, sk_SK, sr_Latn, sv_SE; about 2,260 changed lines, most of it hu_HU). I checked every file at the head: all parse, no key exists that `en.json` lacks, none is empty, and `{placeholders}` match the English strings except for per-language plural forms (e.g. Hungarian has one form, Slavic languages three), which is expected. Copilot review requested 02:33Z (on the timeline), GPT failed (401). Clean merge state: `blocked` only on required reviews.

**Human reviews:** none. **Backlog/spec:** none linked. **Feedback:** [review](https://github.com/music-assistant/frontend/pull/3052#pullrequestreview-5661583379), no requested changes.

**Team only:** Claude: 0 critical, 0 problems, 0 minor. Copilot: 5 comments on head a1ba449, all translation content that is fixed in Lokalise or `src/plugins/i18n.ts`, not in this PR: de `review_setup` "Rezension" and sv "Recension" mean a written review (suggest "Einrichtung prüfen"/"Granska"); sk_SK and sr_Latn `n_audiobooks` have three forms but i18n.ts has no plural rule (so "1 audioknihy"); ru_RU has two forms ("2 аудиокниг"). Verified real, kept minor (cosmetic, outside the PR). GPT: failed (token 401).

</details>

<details><summary>[server#7234 Fix AI Radio opening intro and first transition scheduling](https://github.com/music-assistant/server/pull/7234) `L` `no GPT review` · almost ready · waiting for author</summary>

**Update 2026-10-27 03:32Z:** OzGav also commented generally at 02:35Z ([comment](https://github.com/music-assistant/server/pull/7234#issuecomment-6432339030)): the fix should be small (arm and plan the show DJ before `play_index`), and he asks why the PR reworks `set_queue_dj`/`_ensure_show_dj`/`_maybe_detach_show_dj` locking, adds multi-clip slots and duplicates planning instead of reusing `_replan_queue`. Open, waiting on the author. Head still `051a56c`.

**Update 2026-10-27 02:32Z:** OzGav (maintainer) left an inline comment on the current head asking to catch the expected errors in `_start_queue` instead of a bare `Exception` ([comment](https://github.com/music-assistant/server/pull/7234#discussion_r4384525934), `queue_loader.py:251`). Open, waiting for the author, so the verdict drops to almost ready. Not reposted by the bot (already a maintainer point). Ready-to-pick-up prompt for a fix: narrow the `except Exception` around `provider.on_queue_start` in `_start_queue` to the errors plugins are expected to raise (e.g. `MusicAssistantError`), still log plugin name and queue id and keep `start_index`. GPT retry failed again (401).

**Update 2026-10-26 23:32Z:** Copilot reviewed `051a56c`: no open issues, plus one previously missed medium finding that dynamic PLAY/REPLACE (`queue_loader.py:1166`, `_enter_dynamic_mode`) still calls `play_index` directly and skips the new hook. Kept as minor: only an AI Radio show combined with a dynamic mix is affected. Ready-to-post comment if a maintainer wants it: `Dynamic PLAY/REPLACE still bypasses on_queue_start; switching _enter_dynamic_mode to _start_queue would cover it.` GPT: failed (token 401).

**Update 2026-10-26 22:32Z:** new head `051a56c` ("Start playback even when plugin preparation fails") wraps each `on_queue_start` call in try/except with a log of plugin name and queue id, keeps the last `start_index`, and lets cancellation propagate; three tests cover it. My one problem is resolved, no new findings, merges cleanly onto dev. Copilot has not reviewed this head yet. GPT: failed (401). Review of this head posted: [link](https://github.com/music-assistant/server/pull/7234#pullrequestreview-5660015983), no requested changes. Not eligible for auto-approval (first-time contributor, core controller touched).

Adds a `PluginProvider.on_queue_start` hook awaited on PLAY/REPLACE and uses it in AI Radio to splice the intro, transitions and outro before playback, plus grouped multi-section slots and lock/ownership hardening. Copilot's 7 earlier points are all fixed in the code and its latest review (head e3da6c3) has no open issues. CI green, merges cleanly, not behind dev, no stored data touched. The PR body says speaker playback verification is still pending.

**Human reviews:** none. **Backlog/spec:** none linked. **Feedback:** [review](https://github.com/music-assistant/server/pull/7234#pullrequestreview-5659427177) with 1 requested change (inline on `queue_loader.py:249`). GPT: failed (401).

**Team only:**
- Claude, problem (fixed in `051a56c`), `queue_loader.py:249`, `queue_dj.py:108`/`:153`: any exception from `on_queue_start` (show queue changed, unable to prepare slot, no sections configured) propagates out of `_start_queue`, so the queue loads but never starts; before this PR DJ failures never blocked music. Posted.
- Minor, not posted (KISS): `queue_dj.py:68-171` repeats about 60 lines of `_replan_queue` (program, offsets, `_plan_sections`, splice loop); a shared helper would stop the two paths drifting.
- Minor, not posted: `queue_dj.py:651-654` merged two existing comments and dropped useful details (clips without a gap-next id are skipped by repair; shared sort index avoids renumbering).
- For the team: a new core extension point on `PluginProvider` for one alpha provider; the provider's codeowner (@swiftbird07) hasn't reviewed.
- GPT: failed (401).

Fix suggestion: in `_start_queue`, wrap each `on_queue_start` call in try/except, log with the plugin name and queue id, and keep `start_index`.

</details>

<details><summary>[server#7236 Add CONF_PUBLISH_BASE_URL to let the stream server sit behind a reverse proxy](https://github.com/music-assistant/server/pull/7236) `L` `no GPT review` · almost ready · waiting for author</summary>

New optional `publish_base_url` streams setting that replaces the IP-based base URL in stream URLs (motivated by Alexa over HTTPS behind a reverse proxy). Strict validator, invalid stored values are warned about and cleared, tests added. CI green, merges cleanly, not behind dev, no migration needed (new optional key). Copilot review requested on the head.

**Human reviews:** none. **Backlog/spec:** none linked. **Feedback:** [review](https://github.com/music-assistant/server/pull/7236#pullrequestreview-5659417646) with 2 requested changes. GPT: failed (401).

**Team only:**
- Claude, problem, `controller.py` `_resolve_publish_state`: the override is global (Sonos, Chromecast, squeezelite, group players and player image URLs all use it), so an `https://` value breaks LAN players without TLS support and sends all LAN streams through the proxy. Description only mentions HTTPS-requiring players. Posted as a request to state it clearly or scope it (the Alexa provider's `resolve_stream_url` may be a cleaner seam).
- Claude, problem, `strings.json:50`: very long description with a YAML Traefik code fence goes to Lokalise; shorten and move the example to the docs. Posted inline.
- Minor, not posted: banner duplicates the URL format to detect the override (`controller.py:697-703`) and extends an existing comment; 7-line rationale comment at `:2730-2736`; multi-paragraph docstring on private `_is_valid_publish_base_url`; odd negative assertion in `test_publish_base_url.py:151-155`.
- Question for maintainers (usage policy / security): the description tells operators to expose the stream server to the internet without authentication (`/announcement`, `/info`, imageproxy and provider routes become public). It doesn't expose a provider's own audio URL, but a maintainer should decide whether MA wants to document this setup.
- GPT: failed (401).

</details>

<details><summary>[server#7229 Ask for the line-in autostart target when setting up Sendspi](https://github.com/music-assistant/server/pull/7229) `S` `no GPT review` · ready to merge · needs maintainer attention</summary>

**Author:** maximmaxim345 (maintainer) · **CI:** green · **Head:** `7c9a01d` · **Copilot:** approval recommended on this head

**Summary**
Adds a Sendspin setup step that asks which player should start when line-in is detected (default "this device"), with strings and tests. Merges cleanly onto dev, no backlog link. No problems found.

**Human reviews:** none. **Feedback posted:** [review](https://github.com/music-assistant/server/pull/7229#pullrequestreview-5657160264), no requested changes.

**Team only:** Claude: minor (cosmetic), `music_assistant/providers/sendspin/player.py:681-683`, `last_step=not self._supports_line_sense()` labels the step "Next" although choosing "connect without input" ends the flow. GPT: failed (token 401). Not auto-approved: sendspin is excluded from the server auto-approval scope.

</details>

<details><summary>[server#7219 Update Yandex Smart Home provider to v2.2.10: setup-flow wording and test coverage](https://github.com/music-assistant/server/pull/7219) `M` `no GPT review` `waiting for Copilot` · almost ready · needs maintainer attention</summary>

**Update 2026-10-26 20:32Z:** re-reviewed with Copilot's review on `7fbf18e`. Production code sound (route ref-counting race-free, rollback sound). One valid finding, raised by Copilot already so not reposted: `tests/providers/yandex_smarthome/test_setup_flow.py` ~410-445 (`test_concurrent_direct_provisioning_keeps_routes_until_last_flow_exits`): overlapping `mock.patch` scopes restore the first worker's mocks, leaking them into later tests; no test is hurt today. Fix: one shared `_patched_pipeline` context around the `gather`. Minor: the multi-line docstring on private `_serve_direct_backend` (`setup_flow.py` ~300-310) can be one line. Verdict almost ready. GPT: failed (401).

**Author:** trudenboy · **CI:** green (one superseded label run) · **Head:** `7fbf18e` (v2.2.11)

**Update 2026-10-26 19:32Z:** the new head shares the Direct-mode setup routes between concurrent flows (refcounted, with a concurrency test) and reads `strings.json` as UTF-8, which fixes the three open Copilot issues on `6c05706`. [Review](https://github.com/music-assistant/server/pull/7219#pullrequestreview-5657911337) posted, no requested changes. Copilot review requested again; GPT: failed (401).

**Summary**
The earlier request (timeout test should use `StepExpiredError`) is fixed. The head adds a Direct-mode setup fix: temporary routes are served while the skill deploys, plus a `HEAD /` route, with tests. Merges cleanly onto dev. Copilot has not seen the new runtime code yet; a review was requested.

**Human reviews:** none open. **Feedback posted:** [review](https://github.com/music-assistant/server/pull/7219#pullrequestreview-5657173284), no requested changes.

**Team only:** Claude minor: `setup_flow.py:294-299` the private helper docstring is multi-line and explains internals; `tests/providers/yandex_smarthome/test_translations.py:33` asserts on a fragment of English copy. GPT: failed (token 401).

Ready-to-post comment:
```
Small style nit: the docstring of the private helper in setup_flow.py is multi-line and explains internals; a one-line docstring with the reasoning as an inline comment would match the house style.
```

</details>

<details><summary>[server#7233 Bump actions/setup-python from 7.0.0 to 7.1.0](https://github.com/music-assistant/server/pull/7233) `S` `no GPT review` `waiting for Copilot` · ready to merge · needs maintainer attention</summary>

**Author:** dependabot · **CI:** green · already approved by github-actions[bot]

**Summary**
Workflow action version bump with pinned SHAs, no other changes. Not eligible for Bot-MArley auto-approval in server (outside provider scope); the repo's own automation approves and merges it. Copilot review requested. No feedback posted.

</details>

<details><summary>[server#7232 Bump astral-sh/setup-uv from 10.3.0 to 10.3.2](https://github.com/music-assistant/server/pull/7232) `S` `no GPT review` `waiting for Copilot` · ready to merge · needs maintainer attention</summary>

**Author:** dependabot · **CI:** green · already approved by github-actions[bot]

**Summary**
Workflow action version bump with pinned SHAs, no other changes. Not eligible for Bot-MArley auto-approval in server (outside provider scope); the repo's own automation approves and merges it. Copilot review requested. No feedback posted.

</details>

<details><summary>[server#7231 Bump docker/login-action from 4.6.0 to 4.7.0](https://github.com/music-assistant/server/pull/7231) `S` `no GPT review` `waiting for Copilot` · ready to merge · needs maintainer attention</summary>

**Author:** dependabot · **CI:** green · already approved by github-actions[bot]

**Summary**
Workflow action version bump with pinned SHAs, no other changes. Not eligible for Bot-MArley auto-approval in server (outside provider scope); the repo's own automation approves and merges it. Copilot review requested. No feedback posted.

</details>

<details><summary>[server#7230 Bump CodSpeedHQ/action from 5.5.0 to 5.6.0](https://github.com/music-assistant/server/pull/7230) `S` `no GPT review` `waiting for Copilot` · ready to merge · needs maintainer attention</summary>

**Author:** dependabot · **CI:** green · already approved by github-actions[bot]

**Summary**
Workflow action version bump with pinned SHAs, no other changes. Not eligible for Bot-MArley auto-approval in server (outside provider scope); the repo's own automation approves and merges it. Copilot review requested. No feedback posted.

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

<details><summary>[server#7227 Update FastMCP Server provider to v2.2.7: provider-registered commands, 401 resource metadata, guest token refusal](https://github.com/music-assistant/server/pull/7227) `L` `no GPT review` · almost ready · needs maintainer attention</summary>

**Update 2026-10-26 21:32Z:** new head `1326ae9` (v2.2.8) changes only VERSION and the live test (`find_test_track_uri` now resolves the track through `music/item_by_uri`, fixing Copilot's library-URI point). Whole PR re-read: no problems; 1 optional minor (`auth.py:236-260` builds a full resource-metadata document on a route that is never served; only there to make FastMCP add `resource_metadata=` to the 401). [Review](https://github.com/music-assistant/server/pull/7227#pullrequestreview-5659439784) posted, no requested changes. Copilot has not reviewed this head yet (requested). CI green. Still needs a maintainer to accept the security-model change.

**Update 2026-10-26 20:32Z:** re-reviewed with Copilot's review on `1d2149c`. Its high finding (role as string) is not valid (`UserRole` is a StrEnum), its description finding is not valid (the security-model section was requested), its queue-URI finding is partly valid but low priority (opt-in live test). Open process problem: "Apply" (PR Labels) fails because both Bugfix and Enhancement are ticked; untick Bugfix. Still needs a maintainer to accept the security-model change. Minor: stale comment `test_live_catalog.py:412-414`, weakened `test_family_prefix_near_matches_fail_closed` (test_command_policy.py:330, scope changed to None), implicit dict-order dependency `command_policy.py:606`, long comment `test_connect_wizard.py:696-697`. No new post (the head already has a review). GPT: failed (401).

**Earlier update 2026-10-26 19:32Z:** new head `1d2149c` (v2.2.7) only changes VERSION and three tests, addressing Copilot's three points on `bb0fef9` (guest-role test covers enum and str, queue assertion uses list position, e2e URLs derive from base_url). No new findings; [review](https://github.com/music-assistant/server/pull/7227#pullrequestreview-5657911078) posted, no requested changes. CI is running and a Copilot review was requested again.

**Update 2026-10-26 18:32Z:** head `bb0fef9` (v2.2.6) fixes Copilot's critical: `command_policy.py:391-398` now requires `control:playback` for `party/skip`, `party/add_to_queue` and `party/boost_queue_item`, with regression tests; both earlier requested changes are addressed; no new findings. Still waiting for a Copilot review of this head (requested) and a maintainer to accept the security-model change. GPT: failed (token 401).

FastMCP provider sync to v2.2.5 (trudenboy). The 401 `resource_metadata` challenge and the guest-token refusal are correct, tested and match MA's own rule. Provider-registered commands are now listed in the MCP catalog and guarded by the capability matching their MA scope. 813 provider tests pass locally, CI green (one earlier label check failed on a stale body). Merges cleanly; no stored data touched. Attention since 2026-10-26T15:32Z.

**Human reviews:** none. **Backlog/spec:** none linked. **Feedback:** [review of `1d7e8df`](https://github.com/music-assistant/server/pull/7227#pullrequestreview-5655544287), no requested changes (earlier [review of `a75fa3d`](https://github.com/music-assistant/server/pull/7227#pullrequestreview-5654771120) had 2, both fixed: `party/url` pinned to `system:admin` with a test, description now documents the security change). Copilot's smart_playlists CRITICAL and queue-paging PROBLEM on `a75fa3d` are fixed in the new head (verified in `command_policy.py` and `test_live_catalog.py`); review requested on the new head. GPT: failed (401).

**Team only:**
- Claude, problem, `command_policy.py:417`, `test_command_policy.py:135` and `:260`: unknown commands used to be hard-denied; the protecting test was rewritten to assert the opposite and another had its scope changed to `None`. Defensible (MA still enforces scope in `execution.py:279`) but a maintainer must accept it.
- Claude, minor: `party/url` maps to the read-only debug capability although `get_party_url` mints a guest user and join code (posted). Suggested `EXACT_POLICIES` entry: `"party/url": _control(Capability.CONTROL_PLAYERS)`.
- Minor, not posted: the `yandex_station/command` special case belongs at the source (register with `Scope.SYSTEM_MANAGE` in the Yandex provider); the PR ticks only Bugfix although exposing provider commands is an enhancement; `get_routes` declares an unserved route to trigger FastMCP's resource metadata (fragile across FastMCP bumps, covered by an e2e test).
- GPT: failed (401).

Suggested prompt for a follow-up session is not needed: the author can apply the two requested changes.

</details>

<details><summary>[server#7221 Fix Bluesound metadata for library playback without an input ID](https://github.com/music-assistant/server/pull/7221) `S` `no GPT review` `maintainer approved` · ready to merge · needs maintainer attention</summary>

Bluesound players playing library content can report a service but no `input_id`, which created a source with a null id/name so MA exported no current media. The generic branch now falls back from `input_id` to `service` to `bluos_external` for both the active source and the source-list entry. Known sources and MA streams are unchanged; new tests cover fallbacks, known services, track changes and MA stream detection. Merges cleanly onto dev; no stored data touched. Out of draft at 12:06Z (first-time contributor, so not auto-approvable). The fork's Test workflow is `action_required`: a maintainer must approve it before CI shows green.

**Human reviews:** OzGav (maintainer) commented on `b035fc0` (13:29Z inline: tests not required for this provider, which settles my test minor; [13:31Z comment](https://github.com/music-assistant/server/pull/7226#issuecomment-6417249662)): the docs PR box is ticked but no docs PR exists, and the models and frontend boxes should be unticked. Open, waiting for the author. Nothing posted by the bot: the point is already raised.

**Maintainer approval:** MarvinSchenkel approved `3ab9882` at 15:12Z (maintainer approved, ready to merge). Copilot reviewed the head: approval recommended, no open issues.

**Feedback posted:** [review of `3ab9882`](https://github.com/music-assistant/server/pull/7221#pullrequestreview-5653717650), no requested changes. Earlier: [review of `8294f53`](https://github.com/music-assistant/server/pull/7221#pullrequestreview-5652038994).

**New commits (head `3ab9882`):** `b8746c0` sets `_attr_trusts_reported_source = True` (same opt-in as Sonos, Chromecast, Raumfeld) so a native BluOS source can take over a remembered MA queue, and `3ab9882` adds a regression test for the MA-to-library switch. This answers Copilot's earlier critical point. Open question for someone who knows Bluesound: a status with no input, no service and no MA stream URL now counts as a takeover whenever the player is not idle. Minor: `"bluos_external"` (`bluesound/player.py:306`) could be a constant in `const.py`. Copilot has not reviewed `3ab9882` yet; the Test workflow still needs maintainer approval for the fork.

**Team only:** Copilot (head): only asks to drop the extra `## Validation` section from the PR description (template): minor, not posted. GPT: failed (401). Minor: PR description has a `Validation` section and a "remains a draft" line that is stale. Suggested comment:

```
Thanks! Could you drop the extra `## Validation` section and the "remains a draft" sentence from the description, and fold the live-test note into one sentence under "What does this implement/fix?"
```

</details>

<details><summary>[server#7220 Update Yandex Music Connect (Ynison) provider to v4.4.2](https://github.com/music-assistant/server/pull/7220) `XL` `no GPT review` `waiting for Copilot` · ready to merge · needs maintainer attention</summary>

**Author:** trudenboy · **CI:** green (lint, test) · **Head:** `fa7383e` · **Attention since:** 2026-10-26T14:32:30Z · +2894/−904 across 14 files, only `yandex_ynison` and its tests

**Summary**
Syncs the externally maintained Ynison plugin to v4.4.2. It respects Yandex's `ynison-go-away-for-seconds`, reconnects on a 1/5/30 s ladder then a 300 s idle retry, deduplicates status heartbeats and cancels background tasks on unload; playback state moves into `PlaybackSession`. The v4.4.2 commit (fa7383e) fixes Copilot's three CRITICALs on be12369: pause/play send the position streamed for the current track (`_current_progress_ms`), a peer seek to an already-known position is not treated as a relay (status version kept in the baseline), and frames without a status are marked as relay so they can't trigger seeks. I read the increment, each fix has a test. No usage-policy concern, no migration. Not auto-approvable (XL, GPT review failed).

**Human reviews:** none besides the author's replies to the Copilot threads (addressed). **Feedback posted:** [review](https://github.com/music-assistant/server/pull/7220#pullrequestreview-5662691822), no requested changes. Copilot was re-requested on fa7383e (accepted); not reviewed yet.

**Team only:** GPT: failed (token 401). Claude: 0 critical, 0 problems; the minor items of the earlier review (stale comments naming removed attributes in `provider.py`, `_runner_task` never read, `_spawn` can pass `task_name` to `mass.create_task`) still stand. Ready-to-post comment:

```
Small ones: a few comments in `provider.py` (lines 608, 1118, 1261, 1313, 1330, 1482) still mention `_active_player_id`, `_externally_paused` and `_in_use_by_player`, which no longer exist; `_runner_task` is no longer read; and `_spawn` can pass `task_name` straight to `mass.create_task`.
```
</details>

<details><summary>[frontend#3040 Add share link previews and shared playlist import](https://github.com/music-assistant/frontend/pull/3040) `XL` `no GPT review` `behind main` `open maintainer point` · almost ready · needs maintainer attention</summary>

**Attention since:** 2026-10-25T14:37:55Z · **Author:** dmoo500 · **Head:** `ed19e26` · +2483/−24 · **CI:** green

**Summary**
Share link action (item, queue and fullscreen player menus) with a preview dialog and a `/share` route that resolves shared items and previews or imports shared playlists. Since the last review the single decoder `decodeSharePayload` and `isUnresolvedSharedTrack` are shared as requested, and Copilot's dialog-race point is fixed with generation tracking. Depends on the unmerged [server#7172](https://github.com/music-assistant/server/pull/7172); behind main.

**Human reviews:** OzGav asked whether it clashes with [frontend#3035](https://github.com/music-assistant/frontend/pull/3035) ([comment](https://github.com/music-assistant/frontend/pull/3040#issuecomment-6394973410)); the author replied (keep this PR's flow, fold in #3035's entry points); OzGav has not come back, so it is open and waits on a maintainer. The author declined the format-tables point ([thread](https://github.com/music-assistant/frontend/pull/3040#discussion_r4375962451)): maintainers to decide. Other points addressed.

**Feedback posted:** [review of `ed19e26`](https://github.com/music-assistant/frontend/pull/3040#pullrequestreview-5653722785 · the z-index point is fixed on this head (`z-[100001]` on dialog and overlay, with a test). New requested change: drop the confirmation before the unresolved-track search, see the inline comment in `ItemContextMenu.vue` (the read-only `share/resolve` does not need it, and the `DialogDeleteConfirmation` race handling and tests behind it would go). Earlier: [review of `17601f2`](https://github.com/music-assistant/frontend/pull/3040#pullrequestreview-5652790671), one requested change: `ShareLinkDialog.vue` needs `z-[100001]` so the preview opens above the mobile sidebar sheet (pinned item, context menu, share preview; same fix as `AddToPlaylistDialog.vue`). Earlier review: [1639155](https://github.com/music-assistant/frontend/pull/3040#pullrequestreview-5650709746).

New head `17601f2` (dialog handoff fix in `DialogDeleteConfirmation.vue`, +136 lines with tests): snapshot and flag update now run after the context menu closes, replacement and nested dialogs are handled; read in full, no problems. Copilot on `17601f2`: no open issues, one 'previously missed' point (the z-index one, confirmed above).

**Team only:** GPT: failed (token 401). Claude: 0 critical. Not posted (maintainers' call or minor):
- problem (`src/helpers/share_links.ts`): format tables mirror the server's; already raised, author declined.
- minor (`src/layouts/default/ItemContextMenu.vue:608-670`): about 60 lines of async search/confirm/navigate flow inline in an 1840-line file, the stale check repeated three times; extract a helper with a test.
- minor (`DialogDeleteConfirmation.vue`): `onDismiss`, generation tracking and `flush: "sync"` for a shared dialog add machinery for one caller; accepted since Copilot asked for the guard.
- minor (`ShareView.vue:105`): `$t("close")` on a confirm dialog's dismiss; other confirm dialogs use `cancel`.
- minor (`ShareView.vue:244-258`): after unmount or payload change a completed import shows no success toast.
- minor (`en.json`): `share.link_copy` and `share.show_track` unused; `share.playlist_tracks` not pluralised ("1 tracks").
- minor (`useShareLinkPreviewMenuItem.ts`): not a composable; `item.uri === uri` always true; `queue_item_menu_items.ts:47-50` separates a comment from its code.
- minor (`TrackTableRow.vue:184`): import alias `isUnresolvedSharedTrack as isUnresolvedShareTrack` is confusing.
- minor (`tests/views/ShareView.test.ts:294`): the 1 MiB test names a URL fragment but passes a prop; `ItemsListing.test.ts:1878` leaks store state without `afterEach`.

```
Small one: `ShareView` uses `$t("close")` for the dismiss button of the import confirmation; the other confirm dialogs use `cancel`. Also, the success toast after an import is skipped when the view unmounts mid-import; the toast could still show and only the navigation be skipped.
```
</details>

<details><summary>[server#7172 Add provider-independent share links and playlist import](https://github.com/music-assistant/server/pull/7172) `XL` `no GPT review` `behind dev` `open maintainer point` · almost ready · needs maintainer attention</summary>

**Update 2026-10-26 23:32Z:** OzGav [replied](https://github.com/music-assistant/server/pull/7172#issuecomment-6429057909): keep M3U-only import and do a core import change separately; use core matching in resolve/preview; a provider should not know about other providers, so remove the Deezer, Apple and YouTube Music lookups and URL formats. Waiting for author, verdict now not ready yet.

**Update 15:32Z:** the author (dmoo500) replied to OzGav's separation-of-concerns points at 14:50Z ([comment](https://github.com/music-assistant/server/pull/7172#issuecomment-6419039741)): provider links already use `ProviderMapping.url`, M3U import needs a core API change for structured items, Deezer/Apple lookups only enrich missing links; asks whether to handle ambiguous matches in this PR or split a broader redesign. Head unchanged; needs a maintainer answer.

**Author:** dmoo500 · **CI:** green · **Head:** `8d940da` · **Attention since:** 2026-10-26T08:00:11Z

**Summary**
New `share_provider` plugin: provider-independent share links (base64url JSON in the URL fragment) for tracks, albums, artists and playlists, with a read-only playlist preview and a confirmed import through the existing playlist importer. Both earlier points are fixed on this head (enrichment now has short retries and an overall 10 s timeout; the cache test now asserts nothing is cached on a 5xx), and Copilot's last two findings (ISRC corroboration, EP album titles) are fixed with tests. XL, 2834 additions across 9 files, new provider with empty `requirements`; merges cleanly, 16 behind dev. Not auto-approvable (XL). Share links are public web pages, not audio URLs; no usage-policy concern.

**Human reviews:** OzGav (maintainer) commented at 14:14Z ([comment](https://github.com/music-assistant/server/pull/7172#issuecomment-6418217269)) that the plugin takes on work that belongs elsewhere: its own track/album matcher instead of core's `compare_track`/`TrackMatchConfidence`, hard-coded per-service URL formats instead of `ProviderMapping.url`, direct Deezer/iTunes API calls, and M3U text with fake `share://` paths instead of structured items for the importer. Open, waiting on the author. The author's replies to Copilot and Bot-MArley are all addressed. Open (maintainers): where the share landing page is hosted (default `share_base_url` is `https://share.music-assistant.io`, the page lives in `dmoo500/music-assistant-share` and needs to move into the org) and an end-to-end check with [frontend#3040](https://github.com/music-assistant/frontend/pull/3040).

**Feedback posted:** [review](https://github.com/music-assistant/server/pull/7172#pullrequestreview-5649309574), no requested changes.

**Team only:** Copilot on head: no open issues. GPT: failed (token 401). Claude: 0 critical, 0 problems, 3 minor.
- minor (`share_provider/__init__.py:578`): in `_best_search_match` the version is already filtered above, so `version_matches` is redundant.
- minor (`share_provider/__init__.py:433`): private `_resolve_media_item` has a multi-line `:param:` docstring.
- minor (`share_provider/__init__.py:4`): module docstring omits albums.

```
Small ones: `version_matches` in `_best_search_match` is redundant after the version filter above; `_resolve_media_item` can have a one-line docstring; and the module docstring should also mention albums.
```

</details>

<details><summary>[server#7212 Follow artists and albums MusicBrainz merged into others](https://github.com/music-assistant/server/pull/7212) `M` `no GPT review` · almost ready · needs maintainer attention</summary>

**Attention since:** 2026-10-26T01:25:04Z · **Author:** OzGav (maintainer) · **Head:** `3d35559` · CI green · merges cleanly · 4 files, +260/−7 · touches `controllers/`, not auto-approvable

**Summary**
MusicBrainz answers a merged id with the surviving entry. The PR swaps the stored MB id for the new one in the external-id table, joins a followed artist with a library artist holding the new id, and never follows ids a name search just found. No migration needed (ids corrected at refresh).

**Human reviews:** only OzGav replying to Copilot threads; the concurrent-id wipe is addressed in `3d35559`, the extra lookup is low-impact and still open with Copilot. Copilot: needs a closer look.

**Posted feedback:** [review](https://github.com/music-assistant/server/pull/7212#pullrequestreview-5646472865), no requested changes.

**Team only:** Claude: 0 problems, 5 minor. GPT: failed (token 401).
- minor (`enrichment.py:803`): `_follow_merged_release` has an unused `release_id` parameter.
- minor (`enrichment.py:668`): `follow_merged` default is never used.
- minor (design question, `controller.py:409`): `reliable = bool(item.mbid)` also counts ids an earlier name search found; a later MB merge could then join namesakes (irreversible). Ask the author.
- minor: after a follow the same refresh calls `get_artist_details(new_id)`, one uncached request (already raised by Copilot); the description's "no extra requests" is inaccurate.
- minor (`enrichment.py:802-846`): private docstrings are multi-paragraph with `:param:` lists.
```
`_follow_merged_release` takes `release_id` but never uses it; please drop the parameter and update the call at line 734. Also `follow_merged` in `_link_artist_to_musicbrainz` has a default nothing uses.
```

**Suggested fix:** drop the unused parameter and default, shorten private docstrings.
```
Repo music-assistant/server, PR 7212 (OzGav, MusicBrainz merged ids). In music_assistant/controllers/metadata/enrichment.py remove the unused release_id parameter of _follow_merged_release (call at ~line 734), make follow_merged in _link_artist_to_musicbrainz required, and shorten the private docstrings to one line. Test: pytest tests/controllers/metadata.
```
</details>

<details><summary>[server#7209 Let the sleep timer stop at the end of the current item or chapter](https://github.com/music-assistant/server/pull/7209) `L` `no GPT review` · ready to merge · needs maintainer attention</summary>

Adds END_OF_ITEM and END_OF_CHAPTER sleep timer modes: the player controller keeps a stop target, re-times it from queue updates, and the queue stops repeating the item the timer ends at. Companions: models#448, frontend#3050. Clean merge onto dev; read the whole diff.

- **Human reviews:** none besides the author's replies; fmunkes answered all 9 Copilot points (fixed or documented as limitations in the description). Copilot's latest review of the head has no open issues.
- **Posted:** [review](https://github.com/music-assistant/server/pull/7209#pullrequestreview-5645432800) (no requested changes).
- **Team only:** Claude: no critical or problem findings. Tests could not be run here (the unreleased models branch could not be installed); CI lint and pytest fail only on the missing `SleepTimerMode` from the models pin. GPT: failed (401). Minor:
  1. `controllers/players/helpers.py:77`: the +1 second look-ahead picks the next chapter when the timer is set in the last second of a chapter; author says intended.
  2. `controllers/player_queues/playback_tracker.py:534`: the new `next_index != queue.current_index` check changes the idle-resume path for every repeat-one queue, not just sleep timers; covered by `test_settle_task_resumes_only_for_an_item_added_while_idle`.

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

<details><summary>[server#7203 Fix Apple Music track lookup for library IDs](https://github.com/music-assistant/server/pull/7203) `S` `no GPT review` `waiting for Copilot` `open maintainer point` · almost ready · needs maintainer attention</summary>

**Update 2026-10-26 18:32Z:** head `6b1c56b` is only a dev merge, the PR's files are identical to the reviewed head; no findings. Open maintainer point: OzGav's AI-policy question, still unanswered by a maintainer (the author ticked the AI-policy box and disclosed Claude Code use). Not auto-approved. GPT: failed (token 401).

`get_track()` sent library IDs (`i.xxx`) to `catalog/{sf}/songs/{id}` (404); it now uses `me/library/songs/{id}` like `get_album()`. 2 files (+133/−2, mostly 3 new tests), merges cleanly, CI green. Copilot review requested for the head this run (accepted). First-time-style contributor (CONTRIBUTOR), not auto-approvable: GPT review failed and the PR has an open maintainer point.

**Human reviews:** OzGav commented ["Review the AI policy again as this seems to be posted by autonomous AI"](https://github.com/music-assistant/server/pull/7203#issuecomment-6399913548); the author has not replied. Open: 1 (waiting on a maintainer decision). 0 addressed.

**Feedback posted:** [review](https://github.com/music-assistant/server/pull/7203#pullrequestreview-5644161088), no requested changes.

**Review per model:** Claude: 0 critical, 0 problems, 1 minor (interaction with #7202: with both merged, a manual refresh of a purchase writes `available=False` back; raised on #7202). GPT: failed (Copilot CLI token invalid, 401).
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

<details><summary>[server#7081 Party: add configurable number of votes required to skip a song](https://github.com/music-assistant/server/pull/7081) `L` `no GPT review` `waiting for Copilot` `behind dev` · almost ready · needs maintainer attention</summary>

New advanced config `skip_votes_required` (1-50, default 1): `party/skip` records one vote per guest token, takes an optional `queue_item_id`, skips at the threshold under the playback lock; the tally lives on the queue item (`party_skip_votes`) and is cleared on track change or reload. Out of draft with head 27d3a9b, which no longer skips the only track of a Repeat All queue (Copilot's last critical). 4 files (+655/−19), merges cleanly, CI green, no migration needed. First-time contributor: not auto-approvable. Copilot's latest review covers 9602afa; a re-review of 27d3a9b was requested this run (accepted). Goes with frontend#3014.

**Human reviews:** MarvinSchenkel's [point](https://github.com/music-assistant/server/pull/7081#discussion_r4334833676) (`queue_item_id`) is implemented; open 0, addressed 1. No approvals.

**Feedback posted:** [review](https://github.com/music-assistant/server/pull/7081#pullrequestreview-5644161296), no requested changes. GPT: failed (Copilot CLI token invalid, 401).

**Claude:** 0 critical, 0 problems, 4 minor (not posted). Question for a maintainer: is the extra machinery (~90 lines for queue-item tally cleanup) worth it for this feature?

Minor (not posted):
- Private docstrings (`_get_voter_id`, `_has_next_track`, `_remove_stale_skip_tally`, `_get_playing_item`, `_on_queue_updated`; L1145-1225) explain internals and carry `:param:` lists.
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Private methods get a one-line docstring without parameter lists, e.g. `"""Return whether a skip on the queue moves to another track."""`.
```
- `_has_next_track` (L1174) copies `PlayerQueuesController._get_next_index`; a short comment pointing to it would help.
- L945-950 duplicates `_check_player_permission` (cosmetic).
</details>

<details><summary>[frontend#3014 Party: show skip vote progress on the guest page and dashboard](https://github.com/music-assistant/frontend/pull/3014) `L` `behind main` `no GPT review` 🔴 8d · ready to merge · needs maintainer attention</summary>

Guest Skip button shows `Skip n/m`, handles every result of `party/skip` and sends `queue_item_id`; the dashboard card shows a red `Skip n/m` badge while a vote is open. The server contract matches server#7081 exactly. 7 files (+461/−21), 9 view tests, shadcn/lucide only, strings in en.json, before/after screenshots present, CI green, merges cleanly into main. New head 1da4b13 (2026-10-25T18:21Z) only adds a "with rate limiting" test group (new vote uses one token, an already counted vote none, zero-token retries), answering Copilot's last point; CI green, merges cleanly. Copilot's latest review covers 3f1243f; a review of 1da4b13 was requested this run (accepted). Merge together with server#7081. First-time contributor: not auto-approvable.

**Human reviews:** none (the author answered all 4 Copilot threads: 3 fixed, 1 declined). 0 open, 4 addressed.

**Feedback posted:** [review](https://github.com/music-assistant/frontend/pull/3014#pullrequestreview-5644673292) of 1da4b13, no requested changes ([earlier one](https://github.com/music-assistant/frontend/pull/3014#pullrequestreview-5644161374)). GPT: failed (Copilot CLI token invalid, 401).

**Claude:** 0 critical, 0 problems, 2 minor (not posted). Question for a maintainer: confirm no `MIN_SERVER_SCHEMA_VERSION` bump is wanted (stable's `party/skip` has no `queue_item_id`).

Minor:
- `PartyGuestView.vue` L436-485: about 90 lines of skip-vote state would fit a `useSkipVote` composable (view is 781 lines).
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Optional: this view is well past the 300-400 line guideline, and the skip-vote state (tally, voted marker, watchers) is self-contained. A small composable such as `useSkipVote` would keep `<script setup>` lean.
```
- `PartyGuestView.vue` L518: the `party/skip` result is an inline cast; a `PartySkipResult` interface in `interfaces.ts` would document the contract.
</details>

<details><summary>[server#7195 Raumfeld: show an app cast to a room's speaker as an external source](https://github.com/music-assistant/server/pull/7195) `M` `no GPT review` `open maintainer point` `draft` · not ready yet · draft</summary>

A Raumfeld room whose host plays nothing shows an app cast to its built-in Chromecast as an external source, with title, cover, state and controls, routed to the Chromecast output. New head 592dd59 fixes the earlier problem (stale Spotify Connect flag blocking the cast fallback, now with a test) and drops the Chromecast hunks that belong to #7196. Merges cleanly (416 additions, 3 deletions in the Raumfeld provider and its tests); CI green; no stored data.

**Open point (maintainer):** OzGav [asked](https://github.com/music-assistant/server/pull/7195#issuecomment-6398045066) that all of this go through the core players controller (a provider can't reference another), with the pause-instead-of-stop rule in the Chromecast provider, to be agreed with Marcel or Marvin first; he asked to hold this PR until then. Waiting on the author.

- **Human reviews:** OzGav (maintainer): the duplicated #7196 changes are fixed in the new head (addressed); the provider-vs-core point above is open, waiting on the author. Simanias (author) replied. **Copilot:** review requested for the new head (pending); its last review (1f48268) had one open point, now fixed. **GPT:** failed (token 401).
- **Posted feedback:** [review](https://github.com/music-assistant/server/pull/7195#pullrequestreview-5643422890), only points to OzGav's open question.
- **Claude:** 0 critical, 0 problems on the current code; the design question above is the blocker. 1 minor (not posted): in `tests/providers/raumfeld/test_player.py` `test_a_play_during_the_poll_is_not_overwritten_by_cast_playback` repeats the whole patch block of `_poll_idle_room`; a parameter for the volume mock would remove the copy.
</details>

<details><summary>[frontend#3047 Show the artwork alone, full screen, from the fullscreen player](https://github.com/music-assistant/frontend/pull/3047) `L` `no GPT review` · almost ready · needs maintainer attention</summary>

**Update 2026-10-26 21:32Z:** head unchanged (`1b490d4`), Copilot reviewed it. Only the author commented (says Copilot's earlier focus/inert points are fixed, all threads resolved); nothing new to post.

Clicking the cover in the fullscreen player opens an artwork-only view with a blurred, slowly breathing backdrop that holds still while paused, a cross-fade on cover change and a screen wake lock while playing. First-time contributor; template filled, before/after screenshots present; clean merge, not behind main; CI green. Every earlier point (including the last one, showing non-square covers in full) is fixed and covered by 13 tests. Almost ready only because Copilot hasn't reviewed this head and GPT failed. Local checks could not be run by the reviewer (install blocked); verdict relies on CI.

- **Human reviews:** none. **Copilot:** reviewed 21f14e4 (no open issues); the new head 1b490d4 (pans refused on the artwork view; +20/-4 in `PlayerArtworkOnly.vue`) has a request pending. **GPT:** failed (token 401).
- **Posted feedback:** [review](https://github.com/music-assistant/frontend/pull/3047#pullrequestreview-5643423047) on 1b490d4, no requested changes (earlier review on 18e87e4: [link](https://github.com/music-assistant/frontend/pull/3047#pullrequestreview-5643237850)). Merges cleanly onto main; CI green on the new head.
- **Claude:** 0 critical, 0 problems, 3 minor (not posted):
  1. `PlayerArtworkOnly.vue` L132-174: wake-lock logic duplicates `PartyDashboardView.vue` L775-808; a `useScreenWakeLock` composable in `src/composables/` would fit (follow-up is fine).
  2. Wordy comments (L8-9, 23-28, 85-88, 128-135).
  3. `#0b0b0f` hard-coded twice (L13, L48).

Ready-to-post comment for the wake lock:
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Optional follow-up: the wake-lock handling here is a second copy of the one in `PartyDashboardView.vue` (L775-808). A small `useScreenWakeLock` composable in `src/composables/` would let both share it and keep this component leaner.
```

</details>

<details><summary>[server#6268 Easier setup code copy option in setup flow for Tidal/Spotify/Audible music provider](https://github.com/music-assistant/server/pull/6268) `S` `behind dev` `no GPT review` · almost ready · needs maintainer attention</summary>

Adds an optional `copy_text` to setup flow form and external steps and sets it for the Tidal device code and the Spotify and Audible URLs, with tests. The pinned models (1.1.228) already has the field. No backlog item linked. CI green.

- **Human reviews:** OzGav's title and "will you progress" points and MarvinSchenkel's draft request are all addressed. 3 addressed, 0 open.
- **Feedback posted:** [review](https://github.com/music-assistant/server/pull/6268#pullrequestreview-5642088327), no requested changes.
- **Team only:** Claude: 0 problems, 2 minor (maintainer call whether `API_SCHEMA_VERSION` (`music_assistant/constants.py:57`) needs a bump; with frontend#2710 Audible's login URL and Spotify's callback URL show twice, once in the step text and once as copy row). Copilot: needs a closer look, 3 open: stale models pin claim (rejected: dev pins 1.1.228), frontend pin lacks `copy_text` (valid, release sequencing with frontend#2710), schema bump (see above). GPT: failed (401).
- Suggested next step: merge after or with frontend#2710 is released and the frontend pin is bumped.
</details>

<details><summary>[server#7193 Fix podcast episodes failing with 403 on some hosts](https://github.com/music-assistant/server/pull/7193) `M` `backport` `no GPT review` · ready to merge · needs maintainer attention</summary>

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

<details><summary>[models#446 Update for python 3.15](https://github.com/music-assistant/models/pull/446) `S` `no GPT review` · ready to merge · needs maintainer attention</summary>

Adds 3.15 to the test matrix, the classifiers and the release workflow's `PYTHON_VERSION`. Author afeldman1 (contributor), head `bce38d8`, 3 files, +3/−3, merges cleanly, CI green (test 3.13/3.14/3.15, lint). The "Apply" check failures are unrelated to the diff (same on other runs).
- **Human reviews:** none.
- **Feedback posted:** [review](https://github.com/music-assistant/models/pull/446#pullrequestreview-5637171350), no requested changes.
- **Claude:** 0 findings. Copilot: not available in this repo. GPT: failed (auth 401).
- **For maintainers:** the release job now builds on 3.15 while `requires-python` stays `>=3.13`; confirm that's intended.

</details>

<details><summary>[server#7181 Auto pair Sendspin clients through Home Assistant](https://github.com/music-assistant/server/pull/7181) `L` `no GPT review` `spec 2/2` · almost ready · waiting for author</summary>

- **Update 2026-10-24T16:43Z:** out of draft, new head `17ba92a` reviewed in full (7 files, +691/−1, merges cleanly, 5 behind dev). Lint problems fixed. One problem left: the checklist item "The code change is tested and works locally" is unticked, which keeps `Verify` red; [review posted](https://github.com/music-assistant/server/pull/7181#pullrequestreview-5639008430) with that one requested change. Copilot's provider-isolation point (new Sendspin→hass dependency) is rejected: Sendspin already uses the hass provider the same way (`provider.py:1240`, `player.py:1438`) and a controller interface with one implementer would be speculative; a maintainer may confirm. Minor: `hass_auto_pair.py:112-121` a queued retry is skipped if `_attempt` raises unexpectedly (move the `_pending` block into `finally`); `hass/__init__.py:562` docstring "(reason logged at debug level)" describes internals. Spec backlog#357: 2/2 met (server side, needs home-assistant/core#188351). GPT: failed (401). The older review notes below are for the previous head.


New `HassAutoPairer` follows the Sendspin clients Home Assistant announces and pairs a connected, encrypted, unpaired client with the HA-supplied token; two new hass provider methods; tests on both sides. Author arturpragacz (maintainer), head `b3e6323`, 5 files, +463/−1, merges cleanly. Needs home-assistant/core#188351.
- **Human reviews:** none. Copilot (13:31Z run): changes recommended, 3 open points, all checked: pairing done-callback can pop a replacement task (`hass_auto_pair.py:80`, narrow race, minor; fix: pop only if `self._tasks.get(client_id) is task`); a subscription racing teardown (`hass_auto_pair.py:49`, narrow, minor); reconnects not triggering pairing (`provider.py:1729`, rejected: `on_client_connected` runs in the add-event handler, which fires on every connection). GPT: failed (401).
- **Feedback posted:** [review](https://github.com/music-assistant/server/pull/7181#pullrequestreview-5638263230) with 3 requested changes: method order (`check_method_order`), 2 mypy errors in tests, unticked PR checklist.
- **Spec** ([backlog#357](https://github.com/music-assistant/backlog/issues/357), one-line body, no comments): auto pair HA-announced Sendspin clients: met (server side). Manual pairing unaffected: met.
- **Minor, for the team (not posted):** (1) `providers/hass/__init__.py:549,563` only catch `FailedCommand`; `NotConnected`/`OSError` would fail Sendspin setup and never retry, catch `BaseHassClientError`; (2) `hass_auto_pair.py:61-101` a rejected token could loop reconnect/pair, remember failed client ids until re-announced; (3) `hass/__init__.py:554-560` docstring lacks `:param client_id:` and describes internals, redundant `cast` at :552; (4) no timeout on the token fetch (`hass_auto_pair.py:86`).
```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

`hass.subscribe` and `send_command` can also raise `NotConnected` or `OSError`, which would fail the whole Sendspin setup for an optional feature. Catching `BaseHassClientError` here and in `subscribe_sendspin_clients` would cover it.
```
- **Suggested fix** (almost ready): move `_hass` below the public methods, remove the unused `# type: ignore`, assert on a local `Mock` in the test, tick the checklist.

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

</details>

<details><summary>[server#7170 Compute the metadata of collapsed collections over all their items](https://github.com/music-assistant/server/pull/7170) `M` `no GPT review` · almost ready · needs maintainer attention</summary>

**Author:** fmunkes (maintainer) · **Head:** `aef8f9b` · **Attention since:** 2026-10-24T00:31Z · **CI:** red (pytest, test, lint), only because the models pin (1.1.227) lacks `MediaCollectionMetadata` · merges cleanly · 8 files, +390/−32. Against models#444 the merged tree passes (1675 tests, mypy and ruff clean).

**Summary**
In collapsed audiobook and album listings with a favorites, genre or played filter, a collection now carries `MediaCollectionMetadata` computed in SQL over all books in scope (total items, duration, played state, first 3 usable covers). Duration sorting follows the collection's total. `API_SCHEMA_VERSION` 99→100 is justified. No stored data changes, so no migration. The changed Zebra/Saga duration test reflects the intended sort change, not a regression.

**Human reviews:** none, no open points. **Spec:** no backlog link.

**Feedback posted:** [review](https://github.com/music-assistant/server/pull/7170#pullrequestreview-5635890014), no requested changes.

**Team only:** Claude: 0 critical, 0 problems, 2 minor. Copilot reviewed the head: no open issues; its 4 inline points are fixed. GPT: failed (auth 401).
- **minor** `controllers/music/media/base.py:3274-3280`: private `_adapt_query_for_collections` has a multi-line docstring with a `:param:` list. Ready to post:
  ```
  Private methods get a one-line docstring without a param list, e.g. `"""Wrap a listing query so each collection comes back as one row, its metadata computed over scope_query when given."""`
  ```
- **minor** `base.py:3250-3255`: `_summary_thumb([thumb], ...)` re-runs `preferred_thumb` on a thumb `usable_thumb` already accepted; building the `MediaItemImage` directly would be simpler. Optional.

</details>

<details><summary>[models#444 Add MediaCollectionMetadata for metadata computed over all items of a collection](https://github.com/music-assistant/models/pull/444) `S` `no GPT review` · ready to merge · needs maintainer attention</summary>

**Author:** fmunkes (maintainer) · **Head:** `6f9107d` · **Attention since:** 2026-10-24T00:31Z · **CI:** green · merges cleanly · 4 files, +43/−3.

**Summary**
Adds `MediaCollectionMetadata` (`total_items`, `duration`, `fully_played`, `in_progress`, all default `None`) as the metadata of `MediaCollection`; `MediaItemMetadata.update()` now tolerates plain metadata. Round trip and update are tested. Copilot's one point (update raising on plain metadata) is fixed; Copilot recommends approval.

**Human reviews:** none, no open points. **Spec:** no backlog link. Needs another maintainer to merge, and must land before server#7170 and frontend#3034.

**Feedback posted:** [review](https://github.com/music-assistant/models/pull/444#pullrequestreview-5635889700), no requested changes.

**Team only:** Claude: no findings. Copilot: approval recommended. GPT: failed (auth 401). Minor: the PR body's "Related issue" still holds the template placeholder.

</details>

<details><summary>[server#7156 Keep a Universal Player's id when a stale native player claims its protocol](https://github.com/music-assistant/server/pull/7156) `L` `no GPT review` · ready to merge · needs maintainer attention</summary>

**Attention since:** 2026-10-23T07:34:13Z · **Author:** MarvinSchenkel (maintainer) · **Head:** `bca1687` · CI green · merges cleanly · 3 files, +335/−670 (mostly tests) · not auto-approvable (core code, maintainer author)

**Summary**
Stops the startup restore from handing a Universal Player over to a native player config that lists one of its protocols (the handover deleted the Universal Player's config before the native registered). The runtime check `_check_replace_universal_player` now also matches a registering native by its stored protocol list, with the same-domain guard moved over from the provider. A Universal Player wrapping a disabled native's protocols is no longer cascade-disabled on restore. No data migration needed. Removed restore tests were rewritten as runtime tests, not weakened.

**Human reviews:** only MarvinSchenkel (author). Both Copilot threads are answered by him (his reply: stale `linked_protocol_ids` entries only grow, and the split case needs two identifier-less natives on one host). 0 open points, 2 addressed. Needs a second maintainer to approve.

**Posted feedback:** none (nothing to request).

**Review per model:**
- Claude: no findings. One question for a maintainer, not posted: a Universal Player wrapping a *disabled* native now stays playable instead of being disabled on restore (PR body says intended).
- Copilot (current head): approval recommended, no open issues. Earlier two findings (a config-only match can take outputs another native claims) rejected by the author with a plausible reason; I agree, the case is far-fetched.
- GPT: failed (Copilot CLI 401), no review.

**Support:** support#6737 has no non-bot reply after Marvin's last comment (2026-10-20).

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

<details><summary>[frontend#3037 Select a range of items with shift-click](https://github.com/music-assistant/frontend/pull/3037) `M` `no GPT review` `behind main` · ready to merge · needs maintainer attention</summary>

**Update 2026-10-24T04:32Z:** new head `3570319` rebuilds the range selection in one pass (fixes the slow update on very large ranges). Merges cleanly (1 behind main), CI green, vue-tsc, lint and tests pass. 0 findings. Backlog#221 'select a block' is partly met by design (selection only; the move is #3038). Feedback posted: [review](https://github.com/music-assistant/frontend/pull/3037#pullrequestreview-5636858071), no requested changes. Copilot has not reviewed this head. GPT: failed (auth 401).

**Update 2026-10-23T22:32:27Z:** Copilot reviewed `a61a7fb` with no open issues; one medium note (quadratic `setSelected` loop for very large ranges, `ItemsListing.vue:1096`), judged minor and not posted. Feedback posted: [review](https://github.com/music-assistant/frontend/pull/3037#pullrequestreview-5635203955). GPT: failed (auth 401).

**Author:** apophisnow (maintainer) · **Head:** `a61a7fb` (new commit: `select-none` on the list while shift is held, so a shift-click no longer selects row text; Copilot approved 66d05ef, re-requested 21:33Z) · **CI:** green · merges cleanly (3 behind main) · 4 files, +189/−1 · before/after screenshots now in the description

**Summary**
In selection mode, shift-clicking a checkbox gives every item between it and the previously clicked one the same state, in all listing views. The range is a pure helper (`selection_range.ts`, tested) and `ItemsListing.vue` merges it into the selection in listing order. The earlier points (screenshots, upward order, component tests) are all addressed on this head. Copilot reviewed the new head: approval recommended, no open issues.

**Human reviews:** none, no open points.

**Spec check:** [backlog#221](https://github.com/music-assistant/backlog/issues/221): the Team thread suggests shift-click for selecting a block; not a formal requirement. Met.

**Feedback posted:** [review on 66d05ef](https://github.com/music-assistant/frontend/pull/3037#pullrequestreview-5631460724), no requested changes.

**Team only:** Claude: 0 problems, 0 minor. Copilot: approval recommended on 66d05ef, no open issues. GPT: failed (token 401).

</details>

<details><summary>[frontend#3035 Share provider links and metadata from item menus](https://github.com/music-assistant/frontend/pull/3035) `XL` `no GPT review` `waiting for Copilot` `behind main` `open maintainer point` · almost ready · needs maintainer attention</summary>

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

<details><summary>[frontend#3036 Move the delete and disable user dialogs to shadcn-vue](https://github.com/music-assistant/frontend/pull/3036) `M` `spec 3/3` · ready to merge · needs maintainer attention</summary>

**Author:** pierosavi (maintainer) · **Head:** `cbb8e66` · **CI:** green · merges cleanly, not behind main · 3 files, +60/−84

**Summary**
Moves `DeleteUserDialog.vue` and `DisableUserDialog.vue` from Vuetify `v-dialog` to shadcn-vue `AlertDialog` with a destructive `Button` (`:loading`), and the name box to Tailwind. It also raises the shared `AlertDialogContent` overlay and content from `z-50` to `z-9999` to match `Dialog` (disclosed in the PR body). Behaviour, toasts and emits are unchanged. No findings from Claude, Copilot (reviewed the head, no open issues) or GPT. The PR body has before/after screenshots and the template is filled in. Needs approval from a maintainer other than the author.

**Human reviews:** none, no open points.

**Spec check:** [backlog#248](https://github.com/music-assistant/backlog/issues/248) (move the login screen and user dialogs to shadcn-vue; no comments)

| Requirement | Status | Evidence |
|---|---|---|
| Convert `DisableUserDialog.vue` | met | `src/components/users/DisableUserDialog.vue:1-24` |
| Convert `DeleteUserDialog.vue` | met | `src/components/users/DeleteUserDialog.vue:1-24` |
| Use `alert-dialog` for destructive confirmations | met | both import from `@/components/ui/alert-dialog` |
| Convert `src/views/Login.vue` | not applicable to this PR | PR covers only the dialogs; #248 stays open |

Beyond the spec: the shared AlertDialog z-index change (7 users), disclosed and consistent with `Dialog`.

**Feedback posted:** none (no requested changes).

**Team only:** Claude, Copilot and GPT: no findings. Optional nit not worth posting: `z-9999` vs `z-[9999]` used by `Dialog`.

</details>

<details><summary>[server#7009 Add BookOrbit audiobook music provider](https://github.com/music-assistant/server/pull/7009) `XL` `draft` · almost ready (reviewed on 983aa2f) · needs maintainer attention · `waiting for Copilot` `no GPT review`</summary>

**Update 20:50Z:** left draft again with new head `983aa2f`; reviewed now. All four problems from the earlier review are fixed: failed book ids are re-reported when a sync reuses a catalog refreshed outside a sync (`__init__.py:292-299`), `_handle_sync_item_failure` is a normal override with a per-sync set (`:612-617`), the dead `_library_item_needs_update` branches are gone, and the duplicated setup validation is gone (`session.finish()` now loads the provider and the config is removed again when loading fails). `icon.svg` is added. Remaining, both minor: `strings.json` keeps the now unused `login_failed`, `connection_failed` and `password_required` entries, and a blank password on first setup now reaches the provider as the text "None" and ends in a generic login failure instead of "Password is required". Nothing to post. Copilot's last review (3ad5c79) had one open point on the same refresh/sync overlap that this commit addresses; it has not reviewed the new head and the review request did not take effect. GPT failed again (Copilot CLI auth 401).

**Author:** justinwoodland (first-time contributor, never auto-approved) · **Head:** `3ad5c79` · left draft this run · provider folder, tests and en.json only · merges cleanly · no data migration · no usage-policy concerns (audio is proxied through MA, token and asset URL stay server-side)

**Summary**

Self-hosted BookOrbit audiobook provider (browse, search, playback proxy, two-way progress sync). The core changes OzGav objected to are gone and his points are addressed (plain series numbers, 15 min catalog TTL, narrowed exceptions, flat monochrome icon). Left: 4 problems around sync safety and over-engineering, plus the missing `icon.svg`. Review prepared; posting failed (403 from the workflow token). Waiting for the author once feedback is posted.

**Human reviews:** OzGav (CHANGES_REQUESTED on an earlier head) and Copilot: every point is addressed at this head, none open.

**Review (confirmed findings)**
- **problem** `__init__.py:302-307`: a catalog refreshed by browse/search (no sync running) never reports failed book ids; a sync that then reuses that catalog can delete those audiobooks. (GPT critical, confirmed as a problem: narrow race.)
- **problem** `__init__.py:281-296`: runtime replacement of core's private `_handle_sync_item_failure`; use a normal override with a per-sync set.
- **problem** `__init__.py:559-584`: two branches of `_library_item_needs_update` never run (core passes lightweight sync snapshots); remove with their tests. (GPT problem on artist snapshots, line 569, is the same root cause: confirmed.)
- **problem** `setup_flow.py:70-129`: pre-validation duplicates what `session.finish()` does; other username/password providers rely on `finish()`.
- **minor** `icon.png` 5.3 KB and no `icon.svg`; `setup_flow.py:149-161` no-op copy and stored password sent to a changed URL; `client.py` unused session branch and repeated `ssl=`; dead helpers (`compare_series_indices`, `collection_sequence_key`, `PlaybackStateUpdate.percentage`, `refresh()`); file-level `# ruff: noqa: DTZ001` (parsers.py:196); private helpers above public ones (`__init__.py:112-155`, parsers.py, progress.py, helpers.py); multi-line private docstrings (`on_streamed`, `_commit_applied_mapping_details`, `_book_with_playback_order`, `_refresh`, `_paginate_all`, `_parse_chapters`); stale `_v2` cache key comment (constants.py:39); sequential author/narrator search.
- GPT: problem line 601 (changed title/duration never replaced by core's non-overwriting update) not verified, not counted; minor docstring (line 1013) confirmed.

**Feedback prepared (not posted):** body and four inline comments in the run's `/tmp/triage/server-7009/review.json`; text of the body:

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Thanks @justinwoodland, this is much closer: the core changes are gone and OzGav's earlier points look addressed. A few things are left before it's ready.

Requested changes
1. Sync can delete books after a failed detail fetch (__init__.py:302): a browse-triggered refresh that finishes while a sync waits is reused without reporting its failed book ids.
2. sync_library swaps core's private _handle_sync_item_failure at runtime (__init__.py:281-296); use a normal override.
3. Two _library_item_needs_update branches never run (__init__.py:559-584); remove them and their tests.
4. The setup flow validates before finish(), which already loads the provider (setup_flow.py:70-129).
5. icon.png is 5.3 KB and there is no icon.svg.
```

</details>

<details><summary>[frontend#2526 Add statistics and charts to discover page](https://github.com/music-assistant/frontend/pull/2526) `XL` `spec 1/1` · almost ready · needs maintainer attention</summary>

**Update 15:32Z:** new head `4a1b02c` only adds the play count to the top-item button's aria-label (with a test). Copilot reviewed it with no open issues; its headline asks to fix a day-bucket gap-fill off-by-one, which I checked and rejected: the server's `week`/`month`/`year` windows start at now minus N x 24h, so they touch N+1 calendar days and `fillPlaysOverTimeGaps` correctly yields N+1 buckets. GPT: 2 minor confirmed (`BarChartCard.vue:117` axis ticks drop the minutes above one hour, e.g. 100 min reads "1 hour"; redundant comments in `chartConfig.ts:26`), and its MIN_SERVER_SCHEMA_VERSION problem is the maintainer decision already listed. Remaining: that decision and 10 minor.

**Update 15:00Z:** new head `6d1b0a6` fixed both posted points (NativeSelect, rolling-window labels).

**Author:** dmoo500 (MEMBER) · **Head:** `4a1b02ce` · **CI:** see PR · **Not behind main, merges cleanly.** Marked ready for review at 08:13Z. No maintainer review yet; stvncode asked for news on it.

**Summary**

Adds a Statistics row to Discover: top-items charts (tracks, albums, artists, playlists) with a period filter, and six chart cards (artist distribution, listening trend, listening time, activity heatmap, listening clock, decades) built with Chart.js. The `statistics/*` commands, arguments and result shapes match the merged server API (server#5700, merged today; weekday 0 = Monday on both sides). Adds `chart.js` and `vue-chartjs`, expected for this feature. Skipped: `pnpm-lock.yaml`. Tests are additive. The PR text still says the play counts are wrong because of server#5700 and the screenshots are from 10-14, so both are outdated.

**Spec check:** [backlog#21 History / Statistics controller](https://github.com/music-assistant/backlog/issues/21). The Team-authored spec is thin (body with 3 use cases, one process comment from marcelveldt); dmoo500's RFC is context only.

| Requirement | Result | Evidence |
|---|---|---|
| Provide insights in play history | met | Top items with period filter plus six charts (`StatisticsRow.vue`, `statistics/*.vue`); data is real now that server#5700 is merged |
| Basis for dynamic playlists (skip songs played today) | not applicable to this PR | server-side feature |
| Usable for recommendation | not applicable to this PR | server-side feature |

Beyond the spec: a reorderable Discover row, listening clock, heatmap, decade chart and artist-distribution navigation. Reasonable, but they make the PR XL and stretch "small and single-purpose"; a maintainer may want to ask for a split.

**Claude**

- problem, `StatisticsRow.vue:30`: the period picker is a hand-styled native `<select>` although `ui/native-select/NativeSelect.vue` exists (CLAUDE.md: shadcn-vue components for new UI).
- minor, `statisticsRequests.ts`: pure date-bucket and gap-filling helpers belong in `src/helpers/` with a colocated test.
- minor, `PieChartCard.vue:100`: `navigateTo: "genre"` is unused; the row `aria-label` hides the play count.
- minor, magic numbers and hard-coded colours (`24`, `7`, `rgba(3, 169, 244, 0.15)`, the non-localized "k" in `ChartItem.vue`).
- minor, empty `<style scoped>` blocks, `import type` after `ChartJS.register`, comments that restate code or no longer match (clock gradient).
- minor, `createAxisConfig` called 2-3 times per axis in three cards; `ChartItem.vue:654` pointless `"clientX" in e`.
- minor, `interfaces.ts:1290`: `DailyStats` and `ListeningSummary` are unused; `en.json`: `statistics_overview` and `genre_distribution` appear unused.
- minor, `useStatistics.ts:139`: `console.error` duplicates the toast right below it.
- KISS note, `useStatistics.ts` (279 lines): three request gates plus a retry flag only so the Artist tab list doubles as the artist chart.

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

The period picker is a hand-styled native `<select>`. The repo already has `NativeSelect` in `src/components/ui/native-select/`, which gives the same styling and matches the other views. Could you switch to that? A shared `StatisticsPeriod` union type and a `PERIODS` list would also replace the repeated `"today" | "week" | ...` strings.

https://github.com/music-assistant/frontend/blob/71e1b2d30e319630bc6be14bfdc1c9539c4af4c1/src/components/statistics/StatisticsRow.vue#L30
```

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

The date-bucket and gap-filling functions are pure helpers, so per the guidelines they belong in `src/helpers/` (for example `statisticsTimeSeries.ts`) with a colocated test. `statisticsRequests.ts` would then keep only `loadStatisticsChartData` and the request gate.

https://github.com/music-assistant/frontend/blob/71e1b2d30e319630bc6be14bfdc1c9539c4af4c1/src/components/statistics/statisticsRequests.ts#L303
```

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

[`DailyStats` and `ListeningSummary`](https://github.com/music-assistant/frontend/blob/71e1b2d30e319630bc6be14bfdc1c9539c4af4c1/src/plugins/api/interfaces.ts#L1290) aren't used anywhere, and the server has no command returning them. `statistics_overview` and `genre_distribution` in `en.json` also look unused. Could you drop them from this PR?
```

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

[This `console.error`](https://github.com/music-assistant/frontend/blob/71e1b2d30e319630bc6be14bfdc1c9539c4af4c1/src/composables/useStatistics.ts#L139) duplicates the toast right below it and adds no detail, so it can go.
```

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Small cleanup: remove the empty `<style scoped></style>` blocks, move the `import type` lines up with the other imports, and drop the comments that restate the code (`// Green`, `// Shared axis configuration.`). The gradient comments in `ListeningClockCard` also no longer match the code. `navigateTo="genre"` in `PieChartCard` isn't used by anything.
```

**Maintainer question (not posted):** `statistics/*` exists only on current dev, but server#5700 did not bump `API_SCHEMA_VERSION` (99), so no number separates servers with and without it, and `MIN_SERVER_SCHEMA_VERSION` stays at 96 ([`index.ts#L101`](https://github.com/music-assistant/frontend/blob/71e1b2d30e319630bc6be14bfdc1c9539c4af4c1/src/plugins/api/index.ts#L101)). Older servers would show "Some statistics could not be loaded". Accept that, or ask the server side for a bump?

**Copilot:** reviewed the current head 71e1b2d3, approval recommended, no open issues.

**GPT (gpt-6.1-sol, ok)**

- problem at `index.ts`: `MIN_SERVER_SCHEMA_VERSION` not raised. **Confirmed as the maintainer question above**; there is no version to raise it to.
- minor at `en.json:2749`: "This Week/Month/Year" are rolling 7/30/365-day windows on the server (`today` is calendar-based). **Confirmed.**
- minor at `chartConfig.ts:25`: comments restate code. **Confirmed.**

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

The server's `week`, `month` and `year` periods are rolling windows of 7, 30 and 365 days, not calendar periods, so "This Week/Month/Year" can mislead. Labels like "Last 7 days", "Last 30 days" and "Last 365 days" would match what is shown.

https://github.com/music-assistant/frontend/blob/71e1b2d30e319630bc6be14bfdc1c9539c4af4c1/src/translations/en.json#L2749
```

**Suggested fix**

```diff
-          <select id="statistics-period" v-model="period" class="h-9 cursor-pointer ...">
+          <NativeSelect id="statistics-period" v-model="period">
 ...
-          </select>
+          </NativeSelect>
```

Prompt for a new Claude Code session:

```
Repo music-assistant/frontend, PR #2526 (author dmoo500), branch of the PR head 71e1b2d. Read CLAUDE.md first. Finding: src/components/statistics/StatisticsRow.vue (line ~30) uses a hand-styled native <select> for the period picker; use the existing NativeSelect from src/components/ui/native-select/ and a shared StatisticsPeriod type with a PERIODS list. Also: relabel period_week/month/year in src/translations/en.json to "Last 7 days"/"Last 30 days"/"Last 365 days"; remove unused DailyStats/ListeningSummary in src/plugins/api/interfaces.ts and unused en.json keys statistics_overview and genre_distribution; drop the console.error in src/composables/useStatistics.ts. Test: pnpm exec vue-tsc --noEmit, pnpm lint:check, pnpm test:run.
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

<details><summary>[server#7136 Keep a track's length after its queue moves to another player](https://github.com/music-assistant/server/pull/7136) `M` `backport` `behind dev` 🟡 5d · ready to merge · needs maintainer attention</summary>

**Author:** Simanias · **Head:** `0c1f198d` · **CI:** green (a "PR Checks / Verify" run failed once and passed on re-run) · **Attention since:** 2026-10-21T13:04:27Z

**Summary**

After a queue moves to another player (for example a group leader leaves), the stop released the source buffer in a way the stream took for a clean end, so the shortened streamed length was written back as the track's duration and seeking near the end failed. Both the flow stream and the single-item stream now keep the buffer from the first chunk and check that one ([controllers/streams/audio.py](https://github.com/music-assistant/server/pull/7136/files)). Copilot recommends approval on the head, no findings from my review, no migration or usage-policy impact, existing test edits are harmless. Merges cleanly, 1 behind dev. Backport recommended: the same code is on stable (a maintainer decides on `backport-to-stable`). Not auto-approved: not a provider path. No backlog link, no support issue.

</details>

<details><summary>[server#6940 Add a similar artists Autoplay mode](https://github.com/music-assistant/server/pull/6940) `L` `behind dev` · not ready yet · waiting for author</summary>

**Update 13:32Z:** github-actions converted the PR to draft at 10:19:33Z, 11 minutes after Copilot's 10:08Z review of 8fe7fdf ("changes recommended", one CRITICAL: `plays_albums` dropped at `queue_loader.py:768`, so Smart Shuffle with Smart Fades can reorder album tracks in an autoplay refill). My earlier view still stands that this is minor (see the comment below), but the critical gate holds the PR until the author resolves it or a maintainer adds `override-critical`. Marvin's Oct 20 doubt about the use case is unsettled. Status is waiting for author; no new comments since 10:19Z.


**Update 12:31Z:** Copilot reviewed head 8fe7fdf (10:08Z) with one HIGH: `plays_albums` is dropped in `queue_loader.py:768`, so Smart Shuffle with Smart Fades may reorder album tracks in an autoplay refill. I rate it minor: a refill is an append, and a manual add of an artist to a shuffled queue is shuffled too. At most a README wording tweak. CI green. The author has not replied to it yet.

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

We don't think this one needs a code change. An Autoplay refill is an append, and on dev an artist added to a shuffled queue keeps the shuffle too. `plays_albums` only switches shuffle off for play/replace, so letting Smart Fades reorder the refill in a shuffled queue matches adding that artist by hand. If you like, adjust the README line "the same way as playing that artist" to say that a shuffled queue keeps its shuffle.
```


**Author:** szsolt · **Head:** `8fe7fdf7` · **Update 21:32Z:** the author marked the PR ready for review at 21:28Z with no new push (CRITICAL thread still open; the gate will likely redraft it). Verdict unchanged. · **CI:** green (lint, test, pytest 1-3/3) · **Attention since:** 2026-10-21T09:04:57Z

**Summary**

Rescoped as Marvin asked: the PR only adds a 'Similar artists' Autoplay mode that queues a similar artist through the existing artist resolver (351 lines, about 235 of them new tests). The enqueue-seed guard is now below the dispatch, with a test. The name-only artist filter was kept on purpose; library and provider copies have different IDs, so that is reasonable. Merges cleanly into dev (2 commits behind), no migration needed. The critical gate moved it to draft at 05:35Z and the author marked it ready at 09:04Z.

**Next move:** A maintainer resolves the Copilot name-filter thread (or adds `override-critical`) and approves. Copilot has no review on this head; Bot-MArley's request at 09:34Z was not accepted (empty reviewer list, no timeline event), so it is retried only after the next push.

**Copilot:** last review on 70e4cdee (2 [CRITICAL]); none on 8fe7fdf7.

**Review** (Claude: 0 critical, 0 problem, 1 minor)

1. **minor**, [config.py:380](https://github.com/music-assistant/server/blob/8fe7fdf72cee696b16fa1f4e585d6a85c1a16bd0/music_assistant/controllers/player_queues/config.py#L380): the option is enabled only when a music provider has `SIMILAR_ARTISTS`, but library artists fall back to metadata providers such as Last.fm Recommendations, so a local-files plus Last.fm setup sees it greyed out. The existing `similar` option has the same gap, so it could be a follow-up.

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

The option is disabled unless a music provider has `SIMILAR_ARTISTS`, but library artists fall back to metadata providers such as Last.fm Recommendations. A local-files plus Last.fm setup would work with this mode but sees it greyed out. Could the check also look at `self.mass.get_providers(ProviderType.METADATA)`? The disabled-reason text would need a matching update. https://github.com/music-assistant/server/pull/6940
```

**Suggested fix (optional)**

```diff
--- a/music_assistant/controllers/player_queues/config.py
+++ b/music_assistant/controllers/player_queues/config.py
@@ def _autoplay_entries(
     similar_artists_available = any(
         ProviderFeature.SIMILAR_ARTISTS in provider.supported_features
-        for provider in mass.music.providers
+        for provider in (*mass.music.providers, *mass.get_providers(ProviderType.METADATA))
     )
```

```
In /home/user/server, check out PR #6940 (music-assistant/server, branch from pull/6940/head). In music_assistant/controllers/player_queues/config.py `_autoplay_entries`, make `similar_artists_available` also count metadata providers (mass.get_providers(ProviderType.METADATA)) with ProviderFeature.SIMILAR_ARTISTS, because library artists fall back to those in artists.similar_artists. Update the `similar_artists` disabled reason in controllers/player_queues/strings.json and music_assistant/translations/en.json to 'No music or metadata provider that can supply similar artists is currently available.' In tests/controllers/player_queues/test_config_entries.py set mass.get_providers = Mock(return_value=[]) in _mass() and add a case where only a metadata provider has SIMILAR_ARTISTS. Leave the existing `similar` option alone. Run pytest tests/controllers/player_queues and pre-commit run --all-files.
```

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

<details><summary>[server#7124 Keep same-name artists on one streaming provider apart via MusicBrainz](https://github.com/music-assistant/server/pull/7124) `L` · almost ready · needs maintainer attention · `behind dev` · `open maintainer point`</summary>

**Author:** OzGav (maintainer) · **Head:** `3ac44a4` (unchanged) · **CI:** green · merges cleanly, behind dev by 25 · touches `controllers/music/`, not auto-approvable · support#6832 linked (no reporter reply after the author)

**Summary**

Keeps same-name artists on one streaming provider (Deezer) apart by looking up their MusicBrainz IDs on a name clash, instead of merging by name. Lookups are rare, throttled and cached; failures fall back to the old merge. Local-file artists are left to their tags, so that part of support#6832 is only partly covered.

**Human reviews**

- MarvinSchenkel, COMMENTED on 3ac44a4: [open point](https://github.com/music-assistant/server/pull/7124#discussion_r4346641063): a generic controller must not know provider specifics (`apple_music` check in `_artist_url`). OzGav [replied at 12:24Z](https://github.com/music-assistant/server/pull/7124#discussion_r4348256815) proposing a shared `canonical_mapping_url` helper; **waiting on MarvinSchenkel** (maintainer), then the author has to push.
- No changes requested, no approval. 0 other points open.

**Review: Claude**

- **problem**, `music_assistant/controllers/music/media/artists.py:2393`: already raised by @MarvinSchenkel ([link](https://github.com/music-assistant/server/pull/7124#discussion_r4346641063)). The `apple_music` check is redundant, since `apple_storefront_from_url` already returns None for non-Apple hosts; the `MUSICBRAINZ_WEB_URL` import and hint text are the same layering concern.
- **minor**, `artists.py` ~L110: the `id(item)` + `weakref.finalize` side table is clever, and the comment on `_match_lookups` retells design history.

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

The `id(item)` + `weakref.finalize` side table works, but it is fairly clever for what it does. Could the comment on `_match_lookups` be one line saying it holds per-add MusicBrainz lookups until the artist object is gone?
```
[music_assistant/controllers/music/media/artists.py:~110](https://github.com/music-assistant/server/pull/7124/files)

- **minor**, `artists.py`: `_same_provider_other_ids` and `_mbid_by_mapping` have multi-line docstrings with `:param:` lists (GPT raised it too).

**Review: Copilot**

Reviewed the current head: approval recommended, no open issues. One declined finding (r4337197972, rare duplicate when another artist already carries the MBID) is accepted by Claude as low impact.

**Review: GPT (gpt-6.1-sol)**

1 finding: minor, private-method docstrings with param lists: **confirmed** (low value, `base.py` uses the same style).

**Suggested fix**

```diff
-    storefront = None
-    if mapping.provider_domain == "apple_music" and mapping.url:
-        storefront = apple_storefront_from_url(mapping.url)
+    storefront = apple_storefront_from_url(mapping.url) if mapping.url else None
```

```
In music-assistant/server, PR #7124 (base dev): MarvinSchenkel commented that artists.py _artist_url (controllers/music/media/artists.py) must not know specific providers. The apple_music check is redundant because helpers/uri.py::apple_storefront_from_url returns None for non-Apple hosts: replace it with storefront = apple_storefront_from_url(mapping.url) if mapping.url else None. Run pytest tests/controllers/music/test_artists_same_name.py tests/providers/musicbrainz/test_provider.py and pre-commit run --all-files. Do not post on GitHub.
```

**For a maintainer:** MarvinSchenkel to answer OzGav's proposal: (a) drop the check, (b) shared helper in `helpers/uri.py`, or (c) move the URL-to-MBID lookup into the MusicBrainz provider. Note `albums.py:1078` on dev already checks `apple_music`.

</details>

<details><summary>[frontend#2999 Show same-named artists in search results](https://github.com/music-assistant/frontend/pull/2999) `M` `behind main` 🟡 5d · ready to merge · needs maintainer attention</summary>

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

<details><summary>[frontend#3004 Keep the scroll position when going back to an artist page](https://github.com/music-assistant/frontend/pull/3004) `L` `no GPT review` `behind main` `open maintainer point` · almost ready · needs maintainer attention 🔴 10d (reporter question since 2026-10-16)</summary>

**Author:** MarvinSchenkel · **CI:** green · **Head:** `9f55d7f`

**Summary**
New `useHistoryScrollRestore` composable (colocated tests) used by `ArtistDetails`; restores the scroll position on history back. Clean and well tested; merges cleanly, 6 behind main. Copilot on head: no open code issues, only the missing before/after screenshots. Earlier Copilot points fixed or reasonably declined by the author. Nothing new for the bot to post: both open items were already raised by people.

**Human reviews:** stvncode commented on 2026-10-26 ([comment](https://github.com/music-assistant/frontend/pull/3004#discussion_r4375162983)): the 5 s timeout in `useHistoryScrollRestore.ts:75-78` sets `scrollTop` without the height check `tryRestore` uses, so when the saved offset is unreachable (a row failed to load, fewer items now) the browser clamps it and the user is pulled to the bottom. Valid and open, waiting on the author. No approvals.

**Reporter:** dentedbread on [support#6739](https://github.com/music-assistant/support/issues/6739) asked on 2026-10-16 whether the fix is global (e.g. Playlists); unanswered. Only `ArtistDetails` uses the new composable. A maintainer may want to answer there.

**Feedback posted:** none on this head (all points already raised by stvncode and Copilot).

**Team only:** GPT: failed (token 401). Claude: 0 critical, 2 problems (both already raised), 1 minor.
- problem (`useHistoryScrollRestore.ts:76`): timeout fallback scrolls to the bottom (already raised by @stvncode).
- problem: before/after screenshots still "to be added" (already raised by Copilot).
- minor (`useHistoryScrollRestore.ts:4`): the `RESTORE_TIMEOUT_MS` comment ("gives up when the page never grows tall enough") does not match what the timeout does today; accurate again after the fix.

**Suggested fix**
```diff
-    scroller.scrollTop = top;
+    tryRestore();
```
(in the timeout callback; add a fake-timer test for the unreachable-offset case)

**Prompt for a new Claude Code session**
```text
In /home/user/frontend, check out PR music-assistant/frontend#3004 (head 9f55d7f). In src/composables/useHistoryScrollRestore.ts the 5 s restore timeout (lines ~75-78) assigns scroller.scrollTop = top without the height check that tryRestore() does, so an unreachable saved offset scrolls to the bottom. Call tryRestore() in the timeout instead, and add a vitest fake-timer test where the content never grows tall enough (expect scrollTop unchanged). Run pnpm exec vue-tsc --noEmit, pnpm lint:check and pnpm test:run.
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

<details><summary>[frontend#2809 Play all of an artist's albums in the order shown](https://github.com/music-assistant/frontend/pull/2809) `M` `no GPT review` `open maintainer point` 🔴 29d · almost ready · needs maintainer attention</summary>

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

<details><summary>[frontend#2617 MilkDrop visualizer on cast dashboards](https://github.com/music-assistant/frontend/pull/2617) `XL` 🔴 17d · almost ready · needs maintainer attention</summary>

**Author:** jozefKruszynski · **Head:** `843c0a30` · **Attention since:** 2026-10-09T19:59:20Z · **Mergeable:** behind

**Summary**

MilkDrop visualizer on cast dashboards. Whole diff read (pnpm-lock.yaml skipped as lockfile). No problems, 13 minors (dead exports, history-style comments, a 530-line composable, JSDoc/`:param:` mix, repeated rounding literal). Open question: part 1 did not confirm that MIN_SERVER_SCHEMA_VERSION is raised for the new `dashboard/viewer_preferences` command. Branch is behind main.

**Next move:** Check the schema version question and update the branch.

**Copilot:** Copilot reviewed the head (comments only).

**Claude review** (0 critical, 0 problems, 13 minor) · skipped: pnpm-lock.yaml (lockfile)

1. **minor**, [src/composables/visualizer/useVisualizerPalette.ts:86](https://github.com/music-assistant/frontend/blob/843c0a3039485b1184bc2b14573639770f4fea5f/src/composables/visualizer/useVisualizerPalette.ts#L86): paletteActive and rampActive are only used by the test. Both computeds are returned but VisualizerCanvas.vue never reads them; only the new test touches paletteActive.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

paletteActive and rampActive don't seem to be used anywhere outside the test. Could we drop them (and test paletteColors directly) to keep the composable lean?
````

2. **minor**, [src/helpers/visualizer/adaptiveQuality.ts:11](https://github.com/music-assistant/frontend/blob/843c0a3039485b1184bc2b14573639770f4fea5f/src/helpers/visualizer/adaptiveQuality.ts#L11): Header comment describes removed code. The comment explains that a chain of remedies 'used to live here' and was removed; it should describe the current code only.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

This paragraph describes what used to be here rather than what the controller does now. I'd trim it to the one line that the ladder is the only mechanism.
````

3. **minor**, [src/composables/visualizer/useVisualizerPalette.test.ts:3](https://github.com/music-assistant/frontend/blob/843c0a3039485b1184bc2b14573639770f4fea5f/src/composables/visualizer/useVisualizerPalette.test.ts#L3): Test header describes history. 'it used to be covered only indirectly' is change-history wording rather than describing the tests.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Small nit: 'used to be covered only indirectly' is history, the header can just say what the tests cover.
````

4. **minor**, [src/composables/visualizer/useVisualizerPalette.ts:8](https://github.com/music-assistant/frontend/blob/843c0a3039485b1184bc2b14573639770f4fea5f/src/composables/visualizer/useVisualizerPalette.ts#L8): Comments reference the old flat tint. Header and the paletteColors comment refer to 'the old flat tint' that no longer exists, which only makes sense to someone who saw the previous version.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The references to the old/flat tint here describe what changed rather than the current code. Consider rewording to just say why on_dark/on_light are chosen for thin foreground elements.
````

5. **minor**, [src/composables/visualizer/useVisualizerEngine.ts:404](https://github.com/music-assistant/frontend/blob/843c0a3039485b1184bc2b14573639770f4fea5f/src/composables/visualizer/useVisualizerEngine.ts#L404): Comment explains history of v2 to v3 packs. The comment about packs being renamed against v2 is change history; one line saying the stored name may be missing from the packs is enough.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

This comment is about the v2 to v3 migration rather than the current behaviour. Maybe just 'a stored name can be missing from the packs, so fall back to a random one'.
````

6. **minor**, [src/composables/visualizer/useVisualizerCanvasEngine.ts:161](https://github.com/music-assistant/frontend/blob/843c0a3039485b1184bc2b14573639770f4fea5f/src/composables/visualizer/useVisualizerCanvasEngine.ts#L161): Orphaned comment in initialize(). The comment about a player resolving while the chunk downloads sits above the capability report and describes the playerId watcher, not the code beneath it.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

This comment reads like it belongs to the playerId watcher further down, and it sits directly above the capability report comment. Could be removed or moved.
````

7. **minor**, [src/composables/visualizer/useVisualizerEngine.ts:59](https://github.com/music-assistant/frontend/blob/843c0a3039485b1184bc2b14573639770f4fea5f/src/composables/visualizer/useVisualizerEngine.ts#L59): Doc uses :param: style and file is large. New JSDoc uses ':param colors:' while the rest of the file uses '@param'. useVisualizerEngine.ts is also now around 530 lines, over the 300-400 line guideline.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The new docs use `:param` where the rest of the file uses `@param`. Also this file is now well past the 300-400 line guideline, so the pacing/perf sampling part might be worth splitting out.
````

8. **minor**, [src/helpers/dashboard_viewer_access.ts:43](https://github.com/music-assistant/frontend/blob/843c0a3039485b1184bc2b14573639770f4fea5f/src/helpers/dashboard_viewer_access.ts#L43): JSDoc uses :param: style. restoreStrayViewerParams documents params with ':param x:' (server Sphinx style) instead of JSDoc '@param'; the comment is also long for what it does.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Frontend docs use `@param`, not the `:param:` form. The explanation could also be shorter, two lines on the Fully Kiosk double decoding would do.
````

9. **minor**, [src/helpers/visualizer/adaptiveQuality.ts:170](https://github.com/music-assistant/frontend/blob/843c0a3039485b1184bc2b14573639770f4fea5f/src/helpers/visualizer/adaptiveQuality.ts#L170): Second failed step down is not reverted. When a step down did not pay and the level was already failed twice (ceiling == level), Math.max(level - 1, ceiling) re-applies the current lower level, so a non-fill-bound display stays at the blurrier level instead of returning. Only on a repeated failure for the same preset.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

When a step down doesn't pay, level-1 gets clamped to the ceiling, which on the second failure equals the lower level just stepped to. So the display stays at the reduced quality although the verdict says pixels were not the problem. Is that intended?
````

10. **minor**, [package.json:38](https://github.com/music-assistant/frontend/blob/843c0a3039485b1184bc2b14573639770f4fea5f/package.json#L38): Dependency bump in feature PR. butterchurn-presets is bumped from 2.4.7 to 3.0.0-beta.4 alongside the butterchurn fork bump. CLAUDE.md asks not to bump dependencies in a feature PR, though here it is coupled to the engine change (v3 presets).

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The presets bump is needed for the v3 engine, so it looks justified, but worth a line in the PR description since it is a beta pack and renames/drops presets.
````

11. **minor**, [src/helpers/visualizer/framePacing.test.ts:21](https://github.com/music-assistant/frontend/blob/843c0a3039485b1184bc2b14573639770f4fea5f/src/helpers/visualizer/framePacing.test.ts#L21): Comment describes history instead of current behaviour. 'a seed whose windows a too-fast tick used to claim' describes what changed rather than what the seed is for.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Small nit: this comment says what a too-fast tick 'used to' do. Could be reworded to describe the seed itself, e.g. 'a seed whose jittery windows would fit a too-fast tick without the minK check'.
````

12. **minor**, [src/plugins/visualizer-relay.ts:191](https://github.com/music-assistant/frontend/blob/843c0a3039485b1184bc2b14573639770f4fea5f/src/plugins/visualizer-relay.ts#L191): Docstring style differs from sibling function. reportVisualizerRender uses JSDoc '@param x -' while sendCapabilityReport right above uses ':param x:'. The doc also explains the heartbeat internals (TV_STEADY_REPORT_EVERY) rather than what a caller needs.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The docstring here uses `@param` while `sendCapabilityReport` just above (and `boundedRenderSize` in quality.ts) use `:param name:`. Worth picking one. The heartbeat detail also reads more like internals than something callers need.
````

13. **minor**, [src/plugins/visualizer-relay.ts:208](https://github.com/music-assistant/frontend/blob/843c0a3039485b1184bc2b14573639770f4fea5f/src/plugins/visualizer-relay.ts#L208): Repeated rounding literals in render report. The report body repeats `Math.round(x * 10) / 10` and `Math.round(x * 100) / 100` about ten times with bare 10/100 values, against the no-magic-numbers rule.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

The `Math.round(x * 10) / 10` and `* 100) / 100` pattern repeats about ten times. A tiny `round(value, decimals)` helper in `src/helpers/visualizer/` (with a test) would remove the bare literals and shorten this block.
````

**Suggested fix**

No single patch; the minor findings above can be handled in one commit.

````
Repo: music-assistant/frontend. PR: #2617 (MilkDrop visualizer on cast dashboards). Check out the PR branch. Fix these findings: (1) src/composables/visualizer/useVisualizerPalette.ts: paletteActive and rampActive are only used by the test; (2) src/helpers/visualizer/adaptiveQuality.ts: Header comment describes removed code; (3) src/composables/visualizer/useVisualizerPalette.test.ts: Test header describes history; (4) src/composables/visualizer/useVisualizerPalette.ts: Comments reference the old flat tint; (5) src/composables/visualizer/useVisualizerEngine.ts: Comment explains history of v2 to v3 packs; (6) src/composables/visualizer/useVisualizerCanvasEngine.ts: Orphaned comment in initialize(). Keep the change minimal and follow the repo's CLAUDE.md. Test with the repo's test suite and linters (server: `pytest` and `pre-commit run --all-files`; frontend: `pnpm exec vue-tsc --noEmit`, `pnpm lint:check`, `pnpm test:run`).
````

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

<details><summary>[server#3611 Add DLNA Receiver plugin provider](https://github.com/music-assistant/server/pull/3611) `XL` 🔴 13d · almost ready · needs maintainer attention</summary>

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

<details><summary>[server#6959 Keep radio playing when its stream url expires](https://github.com/music-assistant/server/pull/6959) `M` 🔴 13d · ready to merge · needs maintainer attention</summary>

**Author:** MarvinSchenkel · **CI:** green · **Mergeable:** blocked · **Head:** `2ebd5016` · **Attention since:** 2026-10-13T11:56:27Z

**Summary**

Radio streams that fail after they have played now ask the same provider instance for fresh stream details, update them in place and carry on. Runs under 60 s of PCM count toward a limit of 3 restarts, and a stream that fails before any audio raises as before, so fallback is unchanged. The radio URL resolve block moved into a shared helper with no behaviour change. TuneIn's get_stream_details uses refresh=True, so a restart gets a new signed URL. The ffmpeg log in support#6731 ends with an error code ('Task finished with error code -1'), which reaches the new except branch. Four focused tests were added and no existing tests changed. I found no problems.

**Next move:** Author (maintainer MarvinSchenkel) answered both Copilot threads and pushed a fix. Copilot now recommends approval and CI is green. The PR is blocked only on a required approval from another maintainer.

**Reporter:** reporter amsound replied on support#6731 (2026-10-16T08:16Z) with a log and says the fix does not work for them

**Linked support issues:** support#6731

**Copilot** (on head: true, blocking: False): Latest review on head 2ebd501: 'Approval recommended', 0 open findings. Earlier [PROBLEM] about counting refresh latency as playtime toward the restart budget was fixed in 2ebd501 (budget now based on PCM bytes delivered). Earlier [PROBLEM] about the HLS metadata callback not being copied on refresh was declined by the author with a reasonable rationale: the same provider and station keep the same stream type, so the original callback still applies.

**Claude review**

No findings.

</details>

<details><summary>[aioslimproto#580 Fix the Now Playing progress bar and elapsed/remaining time on JiveLite](https://github.com/music-assistant/aioslimproto/pull/580) `M` 🔴 11d · ready to merge · needs maintainer attention</summary>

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

<details><summary>[server#6948 Add Web Kiosk browser player provider](https://github.com/music-assistant/server/pull/6948) `XL` `open maintainer point` `no GPT review` · not ready yet · needs maintainer attention</summary>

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

</details>

<details><summary>[frontend#3013 Hide the artist endless mix for authors and narrators](https://github.com/music-assistant/frontend/pull/3013) `M` 🔴 8d · ready to merge · needs maintainer attention</summary>

**Author:** fmunkes · **CI:** green · **Mergeable:** up to date with main · **Head:** `a4c98bf` · **Attention since:** 2026-10-18T12:41:14Z

**Summary**

Adds a shared `isAuthorOrNarrator` helper with a colocated test and uses it so `radioSupported`/`radioRelevant` hide "Go to artist radio" and the artist endless mix for authors and narrators; `ArtistDetails.isAudiobookArtist` reuses it. After the latest push (merge of main, then "Keep shuffle for authors and narrators") Play and Shuffle stay, only the endless mix is hidden. Small, focused, follows the helpers/test conventions. The PR body now has before/after screenshots. No correctness problems found.

**Next move:** a maintainer can review and merge. Both reviews are green on the current head and nobody has requested changes.

**Copilot** (on head: true, blocking: False): approval recommended, no open issues; the earlier screenshots request is resolved.

**Claude review**

No findings.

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

<details><summary>[frontend#3051 Keep source-only Sendspin devices in the player menu until they are set up](https://github.com/music-assistant/frontend/pull/3051) `S` `no GPT review` `behind main` · ready to merge · needs maintainer attention</summary>

**Author:** maximmaxim345 · **CI:** green · **Head:** `815b460` · **Attention since:** 2026-10-26T09:05:07Z

**Summary**
`playerVisible` keeps a hidden source-only device in the player menu while it needs setup (only where `allowNeedsSetup` is set, so guests and hidden speakers are unchanged). Two tests cover it. Merges cleanly onto main, 7 behind. Copilot: approval recommended. Pairs with the server change in server#7223 (draft); nothing changes for users until that lands.

**Human reviews:** none. No open points.

**Feedback posted:** [review](https://github.com/music-assistant/frontend/pull/3051#pullrequestreview-5649962451), no requested changes.

**Team only:** GPT: failed (token 401). Claude: 0 critical, 0 problems, 1 minor.
- minor (PR description): only an "after" screenshot; the frontend guidelines ask for before and after.

````markdown
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

Small thing: the frontend guidelines ask for before and after screenshots on UI changes. Could you add a "before" next to the existing one?
````

</details>

<details><summary>[frontend#3010 Automate frontend backports for the stable server release](https://github.com/music-assistant/frontend/pull/3010) `L` `behind main` `open maintainer point` · almost ready · waiting for author</summary>

**Author:** marcelveldt · **CI:** green · **Mergeable:** behind · **Head:** `3746f956`

**Summary**

CI-only PR by marcelveldt that automates frontend .post backports for the stable server channel (backport-to-stable.yml, stable-release.yml, release.yml changes, notes script, README). The workflows look sound and secure: no PR code is checked out, inputs are regex-checked, permissions are minimal. One valid open point remains.

**Human reviews:** stvncode commented on 2026-10-26 ([inline on backport-to-stable.yml](https://github.com/music-assistant/frontend/pull/3010)): a stable reset to a pin that predates this PR silently disables auto-release. **Open, waiting on marcelveldt.** It is broader than stated: `origin/stable` (pin 2.17.297.post1) has neither `stable-release.yml` nor the new `release.yml` logic, so the first backport PR merged after this lands releases nothing, with no error. Labeling this PR `backport-to-stable` does not help (the squashed diff conflicts in `release.yml`, release-drafter v7.7.0 vs v7.10.0); it needs a manual backport. Suggested: a README bootstrap step, or a `::warning::` in the stable job when the workflow is missing on `origin/stable`. The 5 Copilot threads are answered by the author (addressed).

**Feedback posted:** none this run (stvncode already raised the only problem).

**Team only:** GPT: failed (token 401). Claude: 0 critical, 1 problem (already raised by stvncode), 2 minor.

**Claude review**

- **minor**: Nothing enforces 'Rebase and merge' on the backport PR ([.github/workflows/stable-release.yml:17](https://github.com/music-assistant/frontend/blob/3746f956343a63aeb9b8b63c5943edd1c869c0e5/.github/workflows/stable-release.yml#L17)). The release notes script and the 'already on stable' check depend on the cherry-pick trailers and '(#N)' subjects that a rebase merge keeps. If someone squash-merges the backport PR with a description-based commit message, the release still dispatches, but the notes list no fixes. The PR body tells people to rebase, so this is low risk. Turning off squash merges on `stable`, or a short note in the dispatch step, would close the gap.

````
> [!NOTE]
> This comment was written by Claude and posted by MArk-BotMA on behalf of the Music Assistant maintainers.

Small thing: the .post notes and the 'already on stable' check rely on the backport PR being merged with Rebase and merge. A squash merge would still release, but the notes could end up with no fixes listed. Maybe allow only rebase merges on `stable` in the branch settings so nobody can pick the wrong button.
````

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

<details><summary>[frontend#2691 Enhance sidebar navigation, account menus, and customisation](https://github.com/music-assistant/frontend/pull/2691) `XL` `no GPT review` · not ready yet · waiting for author</summary>

**Author:** phiychai · **Head:** `cc4f947` (only a merge of main into the branch since `774db4b`; the review below stands) · back out of draft, merges cleanly · 84 files, +4406/−924 (pnpm-lock.yaml skipped as lockfile; the rest read in four parts)

**Summary**
Sidebar, account-menu and customisation rework. Most of the earlier problems are fixed (type-to-search, Ctrl+A, avatar clearing, duplicate toast, label hiding, safe-area class). Still open: the drag-reorder regression, the Space hotkey duplicate, the unrelated `@tanstack/vue-hotkeys` dependency and rewrites, logout leaving a revoked token in saved accounts, restyled shared dropdown primitives, frontend-side scrobbling detection, duplicate mute key, hard-coded English and a preference-write race. `vue-tsc`, lint and the full test suite (5675 tests) pass on the merged tree.

**Human reviews:** none besides Copilot; author replied at 16:01Z that the earlier recommendations were implemented. Copilot reviewed 774db4b (changes recommended, 11 inline comments: saved-credential isolation across servers, logout leaving the credential, safe-area `p-0`, pinned-URI lookup, duplicate Space handler, theme preference desync, dialog z-index, `getProviderConfigs` without `include_values`, among others). Several overlap with the posted points; the rest are not yet verified by us.

**Feedback posted:** [review on 774db4b](https://github.com/music-assistant/frontend/pull/2691#pullrequestreview-5631561959) with 10 requested changes and 3 inline comments.

**Team only:** Claude: 0 critical, 10 problems (all posted), ~25 minor. GPT: failed (token 401, no review).

Minor items, not posted:
- `accountMenu.ts`: pure functions belong in `src/helpers/` with a colocated test; `accountAccentButtonClass` and `ACCOUNT_BUTTON_ACCENT_CLASSES` are unused; `getConnectionStatusKey` switches on states `transportState` never holds.
- `AccountSwitcherDialog.vue` / `ProfileAvatarEditorDialog.vue`: z-index set three ways (inline `!important` style, `overlay-class`, `overlay-style`); use one Tailwind class. `avatar_url_hint` renders three times.
- `NavHeaderMenu.vue`: no-op ternary `isMobile ? 'bottom' : 'bottom'` (l.168), `"0.0.0"` version fallback makes the no-version branches unreachable, hard-coded localStorage keys in `resetLocalUi`, help URLs inline in the template, scoped margin rule overridden by utilities.
- `NavUser.vue`: submenu and dialog both offer account switching; `aria-label` on the server badge hides its text.
- `NavShortcuts.vue` / `style.css`: unused `.shortcuts-group-*` rules, no-op `.shortcut-thumb--collapsed`, unused keyframes and `shimmer`; `AppSidebar.vue` scoped menu-button rules lack `:deep`; `NavSectionHeader.vue` icon buttons lack `aria-label`; `NavMobile.vue` and `SidebarTrigger.vue` left orphaned; sidebar bottom uses `--desktop-footer-height` not `--bottom-bars-height`; `utils.ts` comment/value mismatch; placeholder comment `<!-- Search goes here. -->`; several explanatory comments removed.
- `useAccountSwitcher.ts`: `getAllUsers()` failure swallowed silently. `vite.config.ts` drops the vuetify `optimizeDeps` include (unrelated). `userPreferences.ts` rollback guard has no test. `PlayerFullscreen.vue` lyrics hotkey toggles instead of setting. Unused en.json keys (`auth.accounts`, `auth.scrobbling_attention`, `command_center.open_full_search`).
- Tests: about 25 tests assert on `.vue?raw` source strings instead of behaviour; `NavUser` has no behaviour tests left; one no-op test. Three `NavUser` tests were moved to `NavHeaderMenu.test.ts` (a move, not a regression); the `ItemsListing` Escape matrix was widened.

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

<details><summary>[frontend#2926 Merge thumbs view compact into thumbs view](https://github.com/music-assistant/frontend/pull/2926) `L` · almost ready · waiting for author</summary>

**Author:** pierosavi (a maintainer) · **Head:** `bcb18e69` (was 103fd854) · **CI:** see PR · merges cleanly · **Feedback posted:** [review on 103fd85](https://github.com/music-assistant/frontend/pull/2926#pullrequestreview-5615945385) (its one problem is fixed in the new head)

**Summary**

Removes the separate compact thumbs mode and `PanelviewItemCompact`, keeps the size slider and adds an eye toggle in the cover-size menu that shows or hides each card's actions (saved per listing as `showActions`). New head bcb18e6 fixes the genre-page problem: a saved compact genre view starts with the actions hidden (`hideActionsByDefault`), the genre sections show the cover size and eye toggle, and listing preference writes are merged when they run, with a test for overlapping writes. Not a backport.

**Human reviews:** stvncode (commented on 790ccaa: the desktop menu report was answered by the author, who checked a wide window; the question on keyboard access to card actions at small sizes got no reply, still open), remon1496 (request to keep the clean grids, addressed by the eye toggle), marcelveldt (compact preferred, poll posted on Discord, pending). 3 addressed.

**Still open:** stvncode's keyboard-access question (waiting on the author); the Discord poll on compact mode (maintainers); no before screenshot (CLAUDE.md asks for before and after; the PR has a video only). Not posted: the author knows the screenshot point from the earlier review.

**Review: Claude**

- **minor (already raised by Copilot)**, `src/views/GenreDetails.vue:248`: `wasCompact` lasts only for this component instance; after an explicit view change and a reload the saved `panel` no longer says it was compact, so the actions show again. The author declined it (each section has its own saved eye toggle); a one-click recovery, so not blocking.
- **minor**, `src/components/ItemsListing.vue` is about 2360 lines and this PR adds more (grid-actions fit logic, `gridControlProps`); it belongs in a composable. Not posted.

```
> [!NOTE]
> This comment was written by Claude and posted by Bot-MArley on behalf of the Music Assistant maintainers.

The grid-actions logic (`gridActionsFit`, `gridControlProps`, the resize observer) could live in a small composable so ItemsListing doesn't grow further; it is already far above the 300 to 400 line guideline.
```

- **minor**, `src/components/GridSizeSlider.vue`: the disabled eye button sits in a focusable span with the same `aria-label`, so a screen reader reads it twice. Not posted.

**Review: Copilot**

Reviewed bcb18e6: 1 open issue, the genre migration not persisted (same as the minor above, declined by the author). Its two earlier points (overlapping preference writes, genre migration) are resolved; its desktop-menu point was answered by the author.

**Review: GPT (gpt-6.1-sol)**

- `GenreDetails.vue:248` (migration lost after a view change): **rejected as a problem**, same as Copilot's point above, recorded as minor.
- `ItemsListing.vue:1697` (desktop menu snapshot goes stale): **rejected**, already raised by @stvncode and Copilot; the author reports the listing's View mode dropdown updates live on a wide window. I could not reproduce it from the code alone, so a maintainer may want to try it.

</details>

<details><summary>[server#6944 Add optional native volume pin when UI volume is external](https://github.com/music-assistant/server/pull/6944) `L` · almost ready · waiting for author</summary>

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

</details>

<details><summary>[server#7143 Correct the Alexa player's position from the Echo's own reports](https://github.com/music-assistant/server/pull/7143) `L` · almost ready (reviewed on 45c6ed1) · needs maintainer attention · `waiting for Copilot` · `no GPT review`</summary>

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

<details><summary>[frontend#3042 Show how far into its song a radio stream is, when the stream knows](https://github.com/music-assistant/frontend/pull/3042) `M` `behind main` `no GPT review` · ready to merge · needs maintainer attention</summary>

**Update 2026-10-26 21:32Z:** head unchanged. The author noted server#7187 is merged (merged 2026-10-25T14:46Z), so the companion this PR depends on is in; Copilot's reviewed this head with 1 open point that is now settled. Ready for a maintainer to merge.

Radio streams that report a song's duration and position now show the position in the song and its length (`activeElapsedTime.ts`, `PlayerTimeline.vue`); without both, no length shows. Author culmat (contributor), head `c72e048`, 4 files, +172/−13, merges cleanly, 2 behind main, CI green. Screenshots added and server#7187 declared as required companion, so both points of the earlier review are fixed.
- **Human reviews:** none. Copilot (22:07Z, head c72e048): one open point, the dependency on server#7187, which the description now declares; merge order is the only remaining step. GPT: failed (401).
- **Feedback posted:** [review](https://github.com/music-assistant/frontend/pull/3042#pullrequestreview-5640326284), no requested changes (earlier [review](https://github.com/music-assistant/frontend/pull/3042#pullrequestreview-5638802110) on the previous head).
- **Minor, for the team (not posted):** `src/helpers/activeElapsedTime.ts:161-169` has two stacked JSDoc blocks, and the first describes `resolveRadioSongTiming`, not `hasRadioSongTiming`. `playbackSpeed: 1` is an unexplained literal.
- **Review per model:** Claude: 0 problems, 2 minor. Copilot: 1 open (declared dependency). GPT: failed.

</details>
