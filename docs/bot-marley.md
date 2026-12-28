# How Bot-MArley works

Bot-MArley is the GitHub account contributors interact with. This repository
coordinates reviews, replies, support and follow-up work across Music Assistant.
**A review verdict is not a GitHub approval, and an approval is not a merge
request.** The bot needs separate authorization to merge a specific commit.

[PR commands](#talking-to-the-bot) | [Support](#support-issues) |
[Operations](#where-to-look-when-nothing-happens) | [Review findings](#review-findings-and-suggestions)

```mermaid
flowchart TD
    PR[PR opened or updated] --> Gate[Triage gate]
    Talk[PR comments and inline replies] --> Poll[Reply poller]
    Poll -->|Review or approval request| Review[Review]
    Gate -->|New commit or refresh| Review
    Poll -->|Reply or recheck| Respond[Respond]
    Poll -->|Help or mute controls| Thread[PR conversation]
    Review --> Thread
    Respond --> Thread
    Review --> Records[(Saved results and responses)]
    Respond --> Records
    Poll -->|Merge and board requests| Hourly[Hourly dashboard build]
    Records --> Hourly
    Hourly -->|Hardware questions or draft| Thread
    Hourly --> Board[Backlog issues and project board]
    Hourly --> Merge[Server queue or squash merge]
    Hourly --> Shadow[Dashboard branch]
    Issue[Support issue or follow-up] --> Router[Support router]
    Router --> Answer[Support writer and checker]
    Answer --> Status[Issue reply, labels and status]
    Status --> Support[Support dashboard and daily sweep]
```

The [PR watch list](../scripts/poll_replies.py) covers `server`, `frontend`,
`models`, `client`, `home-assistant-addon`, `aioslimproto`, `aiosonos`,
`support`, `mobile-app`, `desktop-app` and `local-audio-addon`. An **issue**
in `support` takes a different route from a **PR** there. `backlog` supplies
requirements and receives board updates; it is not another watched PR repo.

## Talking to the bot

On an open, unmuted PR, the author or a maintainer can mention `@Bot-MArley`
or reply directly in an inline thread the bot started. After the bot's first
post, **a top-level comment by the author can also trigger a reply without
a mention**. Other participants should not expect an answer from the PR poller.

Put a command on its own line, outside a fenced code block. The first recognized
command wins. For example, after addressing feedback, write `@Bot-MArley recheck`
to revisit earlier points rather than requesting a whole new review.

| Command after `@Bot-MArley` | Who can ask | What to expect |
| --- | --- | --- |
| `help`, `review`, `recheck` | Author or maintainer | Command list, full review or follow-up. An author who is not a maintainer gets one requested review per commit. |
| `review again` | Maintainer | Force a fresh review of the same commit. |
| `stop`, `start` | Maintainer | Mute or unmute this PR. Stopping clears pending poller requests, including merge and board requests. Starting does not restore them. |
| `add to board`, `link backlog#N` | Maintainer | Request creation of a backlog item or a link to an existing one. The hourly pass handles the work. |
| `approve` | Repository admin on their own eligible PR | Request a review and approval of the current commit, not a bypass of review. |
| `merge` | See below | Record the commit named in the acknowledgement. **Ask again after pushing.** |

The [poller](../scripts/poll_replies.py) reads maintainers from the
[maintainer list](../CLAUDE.md#maintainers), not public organization badges.
It checks repository admin rights separately. A reaction acknowledges receipt,
not completion. Unauthorized commands may be ignored.

## From a push to a merge

```mermaid
sequenceDiagram
    actor Author
    participant GH as GitHub PR
    participant Bot as Gate or poller
    participant Box as Isolated reviewers and judge
    participant Act as Posting job
    participant Hour as Hourly actions
    Author->>GH: Push a commit or request review
    GH->>Bot: Relay event or scheduled discovery
    Bot->>Box: Gather context for this commit
    Box-->>Act: Findings, decisions and proposed text
    Act->>GH: Re-read head, mute state and review evidence
    alt Closed, muted or stale
        Act-->>Bot: No review on the wrong commit
    else Eligible to post
        Act->>GH: Review, follow-up or qualifying approval
    end
    opt Authorized person requested merge
        Hour->>GH: Check recorded commit, approval and CI
        alt Commit changed
            Hour-->>GH: No merge under the old request
        else All conditions met
            Hour->>GH: Dispatch checked queue or squash operation
        end
    end
```

1. **Gather.** The [gate](../scripts/needs_triage.py) finds new commits and
   changes worth reassessing. [Review gathering](../scripts/review_gather.py)
   assembles the code, diff, discussion, earlier results, repository instructions,
   linked backlog requirements and shared standards. Incremental reviews can
   reuse earlier work. Push reviews skip drafts; merging only the base branch
   can produce new feedback but not an approval on that path.
2. **Review.** [Review](../.github/workflows/review.yml) runs three review
   passes, including a standards review, then a separate judge reconciles
   findings. Repo variables pick the models: `GPT_MODEL`, `SAGE_MODEL` and
   `REVIEW_MODEL` for the passes, `JUDGE_MODEL` for the judge, with efforts
   in `GPT_EFFORT`, `SAGE_EFFORT` and `JUDGE_EFFORT`. An empty `JUDGE_MODEL`
   means `WRITER_MODEL`, which replies, the dashboard and support also use.
   With `REVIEW_WRITER=on` the judge writes only plain facts and a writer on
   `WRITER_MODEL` words the review, the inline comments and the placement
   comment. A failed writer fails the judge. Unset, the judge words everything.
   The model jobs cannot post to GitHub. A non-model
   [posting job](../scripts/review_act.py) checks the result against live
   GitHub data, cleans the text and places feedback inline or in the summary.
   Request and commit markers help avoid duplicate posts during retries.

   **Bench.** [Bench](../.github/workflows/bench.yml) is dispatch-only. It
   replays logged reviews as they stood when asked, with the judge and writer
   models you choose, and uploads the results as artifacts. It never posts
   or saves anything. `python scripts/bench_report.py pick` lists eligible
   PRs and prints the `entries:` line to dispatch with; `bench_report.py page
   FOLDER --out FILE` builds a comparison page from the downloaded artifacts.
3. **Resolve.** [Verdict rules](../scripts/review_decide.py) make critical
   findings or unmet requirements **not ready yet**. Problems, incomplete
   review coverage, missing hardware confirmation, conflicts or unresolved
   human feedback can limit the verdict to **almost ready**. A partial review
   can be posted but cannot approve. [Replies](../scripts/respond_act.py) can
   record an eligible maintainer waiver alongside the public answer; a critical
   finding cannot be waived this way.
4. **Approve.** Even **ready to merge** must pass [repository-specific
   checks](../scripts/post_checked.py). For example, ordinary server auto-approval
   is limited to eligible single-provider changes into `dev`. Frontend changes
   must meet size and path limits. Human-authored `models` PRs require an
   eligible author's explicit approval request. Elsewhere only qualifying
   automated dependency bumps are candidates, under [separate rules](../scripts/bump_check.py).
5. **Merge.** The [hourly planner](../scripts/planned.py) waits for approval
   of that commit by the bot or a maintainer and the required green checks.
   [Queue merge](../.github/workflows/queue-merge.yml) rechecks authority and
   approval before acting. A failed queue workflow needs maintainer attention.

| Target | Who may request a merge besides a repository admin on their own PR | Result |
| --- | --- | --- |
| `server` into `dev` | A codeowner of the single provider changed, from the **base** manifest. The provider-only route excludes manifest removal and changes to `codeowners`, `tier` or `support_url`. | Enter GitHub's merge queue |
| `frontend` or `models` into `main` | A maintainer | Squash merge |
| Other targets | No bot merge route | Human handling |

### Other effects of a PR

- **Hardware:** If real-device evidence is missing, the bot can ask for it.
  An explicit statement that hardware was not tested can lead to conversion
  to draft when [the draft rules](../scripts/planned.py) allow it.
- **Backlog:** A PR that names an item can move it to In Progress; the bot
  posts nothing on the item itself. A suggested match alone does not authorize
  linking or creating an issue. After merge,
  [board update](../scripts/board_update.py) can tick fulfilled requirements
  and close completed non-Epic items when no other open PR links them.
- **New providers:** On a PR that adds a provider and isn't by a maintainer,
  the review also weighs whether it belongs in the server or in the
  [community catalog](https://github.com/music-assistant/.github/blob/main/COMMUNITY_CATALOG_RULES.md):
  demand from users other than the author, overlap with what Music Assistant
  already has, a narrow audience (one country or region included), a brittle
  integration, and fit with what Music Assistant is for. When the signals
  point to the catalog, the bot posts one comment instead of its review,
  saying the team doesn't take new providers without clear demand, and
  holds the review. The dashboard shows `placement: community catalog?`. A
  maintainer's `@Bot-MArley review` after that comment lifts the hold for
  good. The rules are in the [judge's prompt](../.github/prompts/judge.md#placement).
- **Shared knowledge:** A review can [propose a memory entry](../.github/workflows/propose-memory.yml)
  as a separate PR. Code owners review it before merge.
  [Publication](../.github/workflows/publish-memory.yml) checks and publishes
  the shared material to Pages for future reviews. A suggestion is not a rule.

## Support issues

```mermaid
flowchart LR
    Event[New issue, reporter update or team mention] --> Route{Eligible?}
    Route -->|No| Skip[No answer]
    Route -->|Yes| Gather[Form, redacted logs, docs and code]
    Gather --> Write[Draft answer]
    Write --> Check{Independent check}
    Check -->|Revise once| Write
    Check -->|Hold or exhausted retries| Team[Needs maintainer]
    Check -->|Post| Act[Update issue and status]
    Act -->|Waiting for reporter| Sweep[Daily reminders and possible closure]
    Sweep -->|Reporter replies after bot auto-close| Reopen[Reopen eligible issue]
    Reopen --> Route
```

Reporters can reply normally or edit the issue body. A maintainer can mention
the bot or use `@Bot-MArley stop` and `@Bot-MArley start` on the issue.
The [router](../scripts/support_router.py) uses `SUPPORT_SINCE` for unsolicited
first answers; older issues can still receive follow-up. `triage/hold` and
`triage/skip` suppress routing. Translation requests skip the answer writer.

The writer and checker share a server version estimate from the form, the
latest reporter attachment and explicit upgrade comments. Free text can be
ambiguous. Server notes cover at most three pages of releases and 200 KB;
they omit nightlies and dependency bumps. Missing notes don't rule out a
feature, and server tags don't identify independent frontend or provider
builds. The sandbox checks cited excerpts and release order on both passes.
The checker still judges whether each claim was covered and what the excerpt
means; current source alone doesn't establish installed behavior.

To assess corrections, compare equal follow-up windows before and after the
change. Count distinct reports with a posted answer, then the subset where
a maintainer or reporter corrected version-specific advice about the build
in use at answer time. Divide the latter by the former, counting each report
once. Exclude holds, silent runs and later upgrades that changed the facts.
Review ambiguous cases separately; record counts and issue links, not logs.

[Gathering](../scripts/support_gather.py) uses a pinned version of `support`'s
`ma_triage` package, documentation, similar reports, server `dev` and frontend
`main`. Attachments are not executed. The [posting job](../scripts/support_act.py)
can update labels and a persistent status comment without posting a held draft.
The [daily sweep](../scripts/support_sweep.py) targets `waiting-for-user`, not
muted issues or cases waiting on maintainers or the bot. See [SUPPORT.md](../SUPPORT.md)
for handoffs, including hardware cases.

### Optional offline regression

`SUPPORT_REPLAY` is off unless set to `on` alongside `SUPPORT_ISSUES=on`.
After a successful independent check and Act, only the exact prequeued
end-of-item [plan](../scripts/support_answer.py) with a likely or certain
code diagnosis can select a recipe. No issue text, commands, paths or
answer artifact go to the new job. `replay_run` in the response log claims
one run per retained request ID, including across router attempts. No retry.

Open **Support → Offline regression** and download `support-replay-<run id>`
within seven days. `result.json` identifies the issue, run, server `dev`
commit, test hash and outcomes. `skipped` means the baseline passed; `failed`
means no usable result for that stage (check the job for setup failures).
Only `missing-stop` authorizes a candidate. `reproduced` means the symptom
was observed without a passing candidate; `candidate-passed` requires the
unchanged test plus the existing pause, cancellation and position tests.
Review `test_prequeued_sleep.py` and `candidate.diff` against that SHA.
This tests scheduling with a simulated clock, not audible playback or
the reporter's installed version. Unless `SUPPORT_PUBLISH` is on, nothing
pushes, merges, closes or replies.

The job builds a Python image before checking out server. Each pytest pass
gets a fresh non-root, networkless Docker container with read-only inputs,
bounded memory, CPU, processes and time, no credentials and no host fallback.
For an offline demonstration, prepare a clean `music-assistant/server`
checkout at `fe3dab3abf2da09c43159f35c101ddeadc156868` (before
music-assistant/server#8989) and build the runtime while connected. From
this repository, in Bash:

```bash
docker build -t support-replay - < scripts/support-replay.Dockerfile
REPLAY_SERVER=/path/to/server python -m pytest -q scripts/test_support_replay.py
```

### Optional draft fixes

`SUPPORT_PUBLISH` is off unless set to `on` alongside `SUPPORT_ISSUES` and
`SUPPORT_REPLAY`. Then a `candidate-passed` replay can become one draft PR
by Bot-MArley against server `dev`. The [publish job](../scripts/support_publish.py)
runs nothing it downloads. It rebuilds the test and change from this repository's
recipe and server's source at `dev`'s head, and requires the evidence to match
byte for byte, for the same issue, request, run and commit. Act's entry must
have claimed that run. Anything stale, altered, missing or ambiguous publishes
nothing; the entry records `publish.state: refused` with one word, and Discord
is told. A `stale` refusal (dev moved during the replay) is not retried: the
next eligible writer answer on the issue replays again.

The branch is `marley/support-{issue}` on server itself: one commit on
`dev`'s head with `sleep_timer.py` and
`tests/controllers/player_queues/test_prequeued_sleep.py`. Maintainers can
push to it to take the draft over. The job never writes over a branch holding
anything else, and never reopens a PR from it. Before any PR exists, a commit
whose tree is exactly the recipe's on its own parent is moved onto a newer
`dev`; anything else on the branch is left as it is.
If a maintainer's open server PR names the issue in its body, or a merged
one that `dev` didn't have yet when the bug reproduced, the status follows
that PR instead; a stranger's open PR doesn't count. The body uses server's PR template, ticks only
**Bugfix**, links the run and commit, and uses `related issue`, not a closing
keyword. Nothing merges, closes or marks it ready.

[Follow fixes](../scripts/support_fix.py) runs hourly in Support daily and
moves the status's **Fix** line on:

| Stage | Waiting on | What happens |
| --- | --- | --- |
| in review | a maintainer | Nothing, also after another answer |
| merged, not in a release yet | a maintainer | Nothing |
| in a release, to be confirmed | the reporter | One test request names the first published release with the merge commit (nightly and beta too) and gives the steps; adds `Fix to be Confirmed`, which support's sweep never reminds or closes |
| confirmed working / still broken | a maintainer | The writer's `FTBC_CONFIRMED` or `FTBC_STILL_BROKEN` on the reporter's reply removes `Fix to be Confirmed` |
| closed without merging | a maintainer | Nothing until a PR merged after the draft was opened names the issue; that one is followed, shown as replacing it (also while the draft is still open) |

Muted, `triage/hold`, `triage/skip` and taken-over issues are left alone.
An issue that follows a fix claims no further replay.

**Before switching it on.** Server's AI policy is for external
contributors; Bot-MArley is the maintainers' own bot. Then:

1. Make sure `BOT_GITHUB_TOKEN` can push branches to server and open PRs
   there: a classic token with `public_repo`, or a fine-grained one with
   contents write and pull requests write on server. It has both already for
   queue-merge, and server's "protect dev" ruleset keeps it off `dev`. If a
   ruleset ever limits who may create branches, let Bot-MArley create
   `marley/support-*`. The job checks that the account has `push` on server
   and publishes nothing otherwise. That check can't see a token's scopes: a
   403 fails the job and leaves any branch it made, which the next attempt
   reuses.
2. Set `SUPPORT_PUBLISH=on`. The workflows' own tokens need nothing new.

**Inspect** with `publish` in `responses/support-{n}.json` (`published`,
`existing` or `refused`, and the PR or the reason), the **Publish the fix**
job of the run named there, and the status's hidden `fix_pr`.

**Roll back** by setting `SUPPORT_PUBLISH` to anything but `on`: no new drafts,
and no more follow passes, so statuses stay as they are. Issues already asked
to test keep `waiting-for-user` and `Fix to be Confirmed`, which support's
sweep skips: remove that label to put them back on its schedule. Close any
unwanted drafts and delete their `marley/support-*` branches on server by hand.

## Where to look when nothing happens

Relay events accelerate discovery; scheduled scans are a fallback, not a
response-time guarantee. Times below are UTC. Start with the relevant
[Actions run](https://github.com/music-assistant/ai-agents/actions), then
match the PR number and current commit or issue number to its saved record.

| Symptom | Entry point | Evidence in this repository |
| --- | --- | --- |
| Push not reviewed | [Triage gate](../.github/workflows/triage-gate.yml): `bot-push` or hourly at :40 | `gate-state` branch: `gate.json` for pending work, retries and cutoffs; `gpt-results`: `results/` by commit |
| Command or reply missing | [Reply poller](../.github/workflows/reply-poller.yml): `bot-wake` or every five minutes; [Respond](../.github/workflows/respond.yml) for conversation | `poller-state`: `poller.json` for mute and request state; `responses`: `responses/{repo}-{pr}.json` |
| Board, hardware, bump or merge action pending | [Dashboard](../.github/workflows/dashboard.yml): hourly at :15 | `dashboard-shadow`: `actions.json`, `cache.json`, `summaries.json` and built dashboard. Compare dispatch with the downstream workflow outcome. |
| Support reply missing | [Support router](../.github/workflows/support-router.yml): `support-wake` or every five minutes; [Support](../.github/workflows/support.yml) | `support-state`: `support.json`; `responses`: `responses/support-{n}.json` |
| Support status stale | [Support daily](../.github/workflows/support-daily.yml): dashboard hourly at :15, sweep daily at 07:00 | Issue status comment, labels and `SUPPORT.md` on `main` |
| Support fix PR missing or not followed | [Support](../.github/workflows/support.yml) **Publish the fix**; [Support daily](../.github/workflows/support-daily.yml) **Follow fixes** hourly at :15 | `responses`: `publish` in `responses/support-{n}.json`; the status's `fix_pr` |

Failures and give-ups go to the maintainers' Discord only while the repository
variable `DISCORD_POSTS` is `on`. Any other value sends nothing, and what
wasn't sent is not sent later; the Actions runs and saved records above still
show it.

### Optional server review check

`Bot-MArley / Review` is advisory, not approval or CI. Open the check for
the next steps and a link to the review or PR. GitHub can show **Neutral**
for several reasons. The first applicable action below sets the check title;
the summary lists **all** applicable actions, not just the first.

| Check title | GitHub result | What to do |
| --- | --- | --- |
| Review in progress / Review retrying | In progress | Wait for the review or automatic retry. |
| Maintainer decision needed | Neutral | A maintainer decides whether a new provider belongs in the server or the community catalog. The review is held until then, and no other step applies. |
| Changes required | Neutral | Address critical findings, unmet requirements or a maintainer's requested changes. |
| Feedback to address | Neutral | Address problems in the review or feedback still open from an earlier review. |
| Merge conflicts | Neutral | Resolve conflicts with the base branch. |
| Hardware testing required | Neutral | Test on real hardware and confirm the result yourself in the PR description or a comment. |
| Discussion unresolved | Neutral | Reply to open questions in the PR conversation. |
| Maintainer review needed | Neutral | Ask a maintainer to check the changes the bot couldn't cover. |
| Review incomplete | Neutral | The bot couldn't finish. Ask a maintainer to retry; this isn't a finding about your code. |
| Review passed | Success | No blocking review findings. Approval and CI are separate. |
| Review superseded | Cancelled | This review no longer applies. Check the PR for the latest review. |

The [publisher](../.github/workflows/review-checks.yml) runs separately from
Review. The poller or gate wakes it when dispatching a pilot review, and the
posting job wakes it after saving the outcome. A 15-minute schedule catches
missed updates. It reads
the poller, gate and saved Act outcomes, not PR code or review artifacts.
It records the current request, commit and check ID per PR in
`review-checks.json` on `responses`. A publisher failure does not fail Review.

If a server push waits behind a complete requested review of the same commit,
it can skip the judge for up to an hour. The posted review must still be visible,
all three reviewer results must be reusable, and the discussion, PR details,
base and review material must still match. `review again` still forces a
fresh review. The check itself never runs a model.

To pilot it, use **Settings > Secrets and variables > Actions** in `ai-agents`:

1. Leave `SERVER_REVIEW_CHECKS=dry-run` to preview the result in the Review
   run summary without publishing anything. This mode needs no App key.
2. For live operation, store the `bot-marley-checks` App's private key as the
   Actions secret `MARLEY_CHECKS_PRIVATE_KEY`. Only the publisher requests a
   token, restricted to Checks on `server`. Do not put the key in a variable.
3. Set the variable `SERVER_REVIEW_CHECK_PRS` to 1-10 comma-separated PR
   numbers without `#`. Set `SERVER_REVIEW_CHECKS=live` last. Only open,
   non-draft PRs into `server:dev` qualify. Muted PRs and refreshes are excluded.
   Keep the check optional in branch protection.
4. Check **Server review checks** in Actions and the PR's **Checks** tab.
   A manual run reconciles the pilot; it does not request another review.
5. To stop, set `SERVER_REVIEW_CHECKS=drain` and run **Server review checks**
   on `main`. After it succeeds, switch back to `dry-run` or remove the mode
   variable. Disabling the workflow or removing the key first prevents cleanup.

### Optional contribution check

`Bot-MArley / Contribution` appears on server and frontend PRs from people
with no merged PR anywhere in the organization. It asks them to show that the
change is needed. It never blocks merging or closes a PR.

| The PR | Result | What happens |
| --- | --- | --- |
| Documentation, maintenance, CI or dependencies | Success | Reviewed as usual. |
| Links a [backlog](https://github.com/music-assistant/backlog/issues) item, or a feature request with more than 50 votes | Success | Reviewed as usual. |
| Bug fix that links an issue | Success | Reviewed as usual. |
| Links a feature request with 50 votes or fewer, or is a feature that links only an issue | Neutral | A maintainer decides. |
| Anything else | Failure | The check says what to add. |

The type comes from the PR's type label, or else from the one ticked box.
Only links in the description count. The check also shows how many other PRs
in the repository the author has reviewed; that never fails it.

When the result is neutral or failure, Bot-MArley also posts it as one comment,
so the author is notified, and edits that comment when the result changes. It
doesn't post it again if somebody deletes it. A question the author asks after
it is for a maintainer: the dashboard shows the PR as needing attention, and
the bot answers only when mentioned.

While the result is neutral or failure, or the gate hasn't looked at a new PR
yet, the bot starts no review, and an author's `@Bot-MArley review` or
`recheck` gets a short explanation. To take the PR on, a
maintainer comments `@Bot-MArley review`; the check then passes for good. The
dashboard shows `newcomer: is this needed?` or `newcomer: no issue or request
linked`.

The [gate](../scripts/contribution.py) decides on each run and looks at waiting
PRs again every hour. The
[publisher](../.github/workflows/contribution-checks.yml) runs after it and
only shows and posts the outcome. What GitHub can't answer holds nothing.

Two Actions variables control it:

1. `CONTRIBUTION_CHECK_REPOS`: `server`, `frontend` or `server,frontend`. The
   `bot-marley-checks` App must be installed on each.
2. `CONTRIBUTION_CHECKS`: `dry-run` makes the hourly gate log what it would say
   about every open PR and changes nothing. `live` turns it on for PRs opened
   from the gate's next run on; a repository added later counts from then. Anything else turns it off, and waiting PRs
   are reviewed.

### Who publishes the PR dashboard?

**Deployment snapshot, 2026-12-14:** The repository listed `COMMANDS_BY`,
`REVIEWS_BY`, `PUSHES_BY` and `TRIAGE_BY` as `github`, and `SUPPORT_ISSUES`
as `on`. `DASHBOARD_BY` was not listed. Recent `main` updates came through
triage PRs, while Actions wrote `COMPARE.md` on `dashboard-shadow`.
**The branch name does not mean hourly actions are dry runs.**

With push and review routing on GitHub, `TRIAGE_BY=shadow` builds a comparison
without acting. `TRIAGE_BY=github` enables hourly actions subject to the
[overlap check](../scripts/dashboard_build.py). Only when `DASHBOARD_BY=github`
too does the build also publish [DASHBOARD.md](../DASHBOARD.md) and `state.json`
on `main` and the gate stop waking the triage routine. Check both switches
before diagnosing stale output. Support publication is independent.

With `TODO_FILE=on`, the [to-do workflow](../.github/workflows/todo.yml) also
keeps [a small file for the maintainers' own dashboards](todo-file.md) on the
`todo` branch. It only reads, and changes nothing the bot does.

[TRIAGE.md](../TRIAGE.md) and [RESPONDER.md](../RESPONDER.md) describe the
routine paths. Their [external review](../.github/workflows/gpt-review.yml),
[posting](../.github/workflows/post-review.yml) and
[response recording](../.github/workflows/record-response.yml) helpers are
not extra stages every Actions review must pass through.

## Review findings and suggestions

These are proposed changes, not current behavior.

1. **Keep one unavailable backlog item from delaying unrelated reviews.**
   In [gate run 49349643723](https://github.com/music-assistant/ai-agents/actions/runs/49349643723),
   a GitHub 503 in `backlog_reasons` escaped `find_work` before new push
   dispatch. Isolate that read per PR, preserve the affected PR's cutoff for
   retry and report degraded coverage. Test with two PRs and one failed lookup:
   the unaffected review should start without treating missing evidence as success.
2. **Show ownership and freshness on the dashboards.** The live action ledger
   and the published PR dashboard can reflect different runs. Display their
   writers, last successful timestamps and run links separately. Distinguish
   a dispatched merge or board request from a completed one.
3. **Make the first interaction predictable.** Add a short link to the command
   guide in first-review feedback. Explain that unmentioned author comments
   may trigger replies and that pushing invalidates merge requests. Keep the
   examples aligned with the poller's `HELP` and role tests.
