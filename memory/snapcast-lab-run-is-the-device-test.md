---
name: snapcast-lab-run-is-the-device-test
description: Snapcast is a software player, so a lab run on the real snapserver and snapclient is its real-hardware test.
scope: [server]
strength: must
source: attested
added: 2026-12-24
---
Snapcast is a software player: every Snapcast player is the snapclient program on some computer. A run in the end-to-end lab against the real snapserver and snapclient programs counts as the test on real hardware for a change to the Snapcast provider. Do not ask for a physical Snapcast speaker on top of it.

**Why:** there is no Snapcast device to test on other than a computer that runs snapclient, and the lab runs that same program.
