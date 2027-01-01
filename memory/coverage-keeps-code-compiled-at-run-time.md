---
name: coverage-keeps-code-compiled-at-run-time
description: Under coverage a test process keeps every code object that ran, so code compiled per call grows it.
scope: [server]
area: [tests]
strength: note
source: learned
citation: https://github.com/music-assistant/server/pull/9672
added: 2027-01-01
---
The test suite runs with coverage, and on Python 3.14 coverage keeps every code object that has started running, plus a record for it, until the process ends. Code that compiles something new on every call, such as `typing.get_type_hints()` on string annotations, therefore makes a test process grow with every call, and a test run starts about ten thousand servers.

**How it shows up:** a test process ends with hundreds of thousands of `coverage.sysmon.CodeInfo` objects whose file name is `<string>`, and grows by about 0.6 MB per server start. Resolve such things once and keep the result where it cannot reach a server instance (server#9672 keeps type hints on the method's function).
