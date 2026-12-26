---
name: new-models-field-fails-the-models-pin-bump
description: A new field on a models item fails the automatic models pin bump on the provider snapshot tests.
scope: [server]
area: [tests/providers]
strength: note
source: learned
citation: https://github.com/music-assistant/server/pull/9448
added: 2026-12-26
---
The parser tests of several providers (jellyfin, nicovideo, opensubsonic, tidal, yandex_music) compare whole media items with stored snapshots (`.ambr` files). A new field on a models item therefore fails them as soon as the `music-assistant-models` pin is raised, until the snapshots are regenerated with `pytest <those test folders> --snapshot-update`.

**How it shows up:** the automatic PR that raises the pin has dozens of failing snapshot tests, and each diff holds only the new field. Open a bump PR of your own with the pin and the regenerated snapshots, and close the automatic one.
