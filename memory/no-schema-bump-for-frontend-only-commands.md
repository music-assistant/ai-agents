---
name: no-schema-bump-for-frontend-only-commands
description: Never ask for an API_SCHEMA_VERSION bump for a command that only the bundled frontend uses.
scope: [server]
strength: must
source: captured
citation: https://github.com/music-assistant/server/pull/6816#discussion_r4235399158
added: 2026-11-16
---
A command used only by the bundled frontend does not need an API_SCHEMA_VERSION bump. Do not ask for one in review.

**Why:** the frontend ships with every server release, so it can never be out of step with the server. The bump exists for clients that ship separately.
