---
name: web-player-is-opt-in-per-browser
description: Since 2.11 a browser is only a player after it is switched on there, so a missing one is by design.
scope: [server, frontend]
strength: must
source: captured
citation: https://github.com/music-assistant/frontend/pull/3625
added: 2026-12-23
---
Since 2.11 the browser's own web player stays off until it is switched on in that browser. A browser or phone that is gone from the player list after updating is expected, not a bug. Point to the "Play on this device" card at the top of the player list, or, when that was answered with "No thanks", to Settings → Profile → This device → Enable built-in (Sendspin) Web Player. The choice is kept per browser and per address. The desktop companion app has its own player and shows neither.

**Why:** every browser that opened Music Assistant became a player, which filled the player list with players nobody asked for.
