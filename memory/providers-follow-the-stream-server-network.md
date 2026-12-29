---
name: providers-follow-the-stream-server-network
description: Providers follow the stream server's network instead of adding their own network interface setting.
scope: [server]
strength: prefer
source: attested
added: 2026-12-29
---
A provider that needs to know which network the players or devices are on asks the streams controller (`get_source_ip()`, `publish_ip`) and sets `reload_on_streams_network_change`. It does not add an interface or bind setting of its own. If a provider really needs one, its default follows the stream server or is automatic.

**Why:** network settings spread over many places are hard for users to find and to explain.
