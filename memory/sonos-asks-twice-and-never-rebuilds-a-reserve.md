---
name: sonos-asks-twice-and-never-rebuilds-a-reserve
description: A Sonos requests a DLNA stream twice at the start and stutters for good if the second starts without a reserve.
scope: [server]
area: [music_assistant/controllers/streams]
strength: note
source: learned
citation: https://github.com/music-assistant/server/pull/9291
added: 2026-12-23
---
At every start over DLNA a Sonos Port requested the stream twice, about 60 ms apart, and played from the second request. It started after about 130 KB, less than one second of 24-bit FLAC, and never rebuilt a reserve after audio came in late.

**How it shows up:** a gap about every second for as long as the stream plays. A simulated player that requests the stream once does not show it, so test a change to how a stream starts on a real Sonos, or with a client that requests twice.
