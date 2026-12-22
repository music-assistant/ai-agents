---
name: one-api-schema-bump-per-release
description: One API_SCHEMA_VERSION bump covers every client-visible change since the last release, nightlies included.
scope: [server]
strength: must
source: captured
citation: https://github.com/music-assistant/server/pull/7930#issuecomment-6993863191
added: 2026-12-22
---
When dev already has a higher API_SCHEMA_VERSION than the last release (a nightly counts as one), a further client-visible change needs no new bump. Compare the number on dev with the one in the latest release tag before asking for a bump.

**Why:** no client ever saw the numbers in between, so there is nothing to gate on.
