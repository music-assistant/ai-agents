---
name: teardown-timeout-means-a-task-swallowed-its-cancellation
description: A test that times out in its teardown has a task that swallowed its one cancellation when the loop closed.
scope: [server]
area: [tests]
strength: note
source: learned
citation: https://github.com/music-assistant/server/pull/9727
added: 2027-01-02
---
When a test's event loop closes, asyncio cancels every task that still runs once and then waits for all of them without a limit. `AsyncProcess.close()` can swallow the cancellation of its caller, so a task that goes on after closing an ffmpeg and then waits for something nobody provides holds the test until its timeout.

**How it shows up:** a test fails with a 120 s timeout in its teardown in a PR that did not touch it, the stack ends in `_cancel_all_tasks`, and an "unraisable exception" warning names the coroutine and the line it waits at. It depends on the moment the test ends, so a re-run passes. To reproduce it, let the loop run on for 0 to 0.3 s after the test body with an ffmpeg on the `PATH` that exits 0.2 s after it closed its output. Code that waits again after such a close checks `asyncio.current_task().cancelling()` first.
