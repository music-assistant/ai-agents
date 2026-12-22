---
name: no-support-for-downgrades
description: Going back to an older server version is not supported, so a data migration never has to survive a downgrade.
scope: [server]
strength: wont-support
source: captured
citation: https://github.com/music-assistant/server/pull/7528#discussion_r4552320838
added: 2026-12-22
---
Music Assistant does not support downgrading the server. Do not ask for a migration that survives an upgrade, a downgrade and another upgrade, or for merging what the older version wrote in between. A small, repeatable cleanup of the older version's leftovers at startup is fine. The way back is restoring the backup made before the migration.

**Why:** an older version cannot understand newer data, and supporting the round trip needs merge rules for every stored record.
