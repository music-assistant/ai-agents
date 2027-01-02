---
name: real-time-test-limits-fail-on-garbage-collection-pauses
description: A full garbage collection can hold a pytest worker for seconds, which fails tests with a limit in real time.
scope: [server]
area: [tests]
strength: note
source: learned
citation: https://github.com/music-assistant/server/pull/9664
added: 2027-01-02
---
A full garbage collection holds a test process still while it walks every object it tracks, about 0.7 µs per object on a CI runner, and an xdist worker holds millions of objects late in a run. `tests/conftest.py` freezes the live objects at the start of every test file to keep that short; a collection still walks what the current file made, which can take over a second in a file whose tests leave their servers behind.

**How it shows up:** a test with a limit in real seconds fails once in a test the PR did not touch, with different leftovers each time and mostly in the slowest jobs, for example `ScenarioError: The loop did not get quiet in 5.0 s` from the scenario harness. Time the collections with `gc.callbacks` before raising a limit. A test that runs the real `MusicAssistant._freeze_startup_objects` gives every frozen object of the process back when that server stops.
