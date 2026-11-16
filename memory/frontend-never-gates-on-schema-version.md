---
name: frontend-never-gates-on-schema-version
description: The frontend ships with the server, so it never checks schema_version.
scope: [server, frontend]
strength: must
source: captured
citation: https://github.com/music-assistant/server/pull/6523
added: 2026-11-16
---
The frontend is bundled with every server release. Never ask for a schema_version gate in the frontend.

**Why:** the bump exists for clients that ship separately (the Home Assistant integration, the companion apps, third parties).
