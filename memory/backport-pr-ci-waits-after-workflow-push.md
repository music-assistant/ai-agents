---
name: backport-pr-ci-waits-after-workflow-push
description: After a workflow push the backport PR's CI waits for approval; its green checks may be of an older head.
scope: [server]
area: [.github/workflows/backport-to-stable.yml]
strength: note
source: learned
added: 2026-12-26
---
After the backport workflow pushes a pick to `backport/<version>`, the runs on the "[Backport to stable]" PR end in `action_required` and never start. The PR then shows no checks for that head, or those of an older one. Approve the `Test` run, or push from a maintainer account, before calling the PR green.

**How it shows up:** a pick that applies cleanly can still fail on stable. On 2026-12-26 a pick called a method whose type declaration exists only on dev; mypy failed and nobody saw it for hours, until a maintainer push started CI.
