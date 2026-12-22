# ai-agents

This repository runs **Bot-MArley**, the AI assistant of the
[Music Assistant](https://github.com/music-assistant) maintainers. It reviews
pull requests, answers contributors and helps people who open support issues.

Music Assistant is an open-source music library manager and player, built by
volunteers across many repositories. This repository holds no part of the app
itself, only the automation that helps maintain it.

## Goals

- **Faster feedback.** Contributors get a first review without having to wait
  for a maintainer to have time.
- **Consistent standards.** Every review reads the same written rules, so the
  answer doesn't depend on who happens to look.
- **Less routine work.** Maintainers can see what needs them, and spend their
  time on decisions instead of sorting.
- **People stay in charge.** The bot advises. Maintainers set its rules, can
  overrule or mute it, and decide what it may approve or merge.

## What it does

| Job | What happens |
| --- | --- |
| Reviews | Several AI reviewers read a pull request separately. A judge weighs their findings, and one review is posted. |
| Replies | The author or a maintainer can reply to the bot, or give it commands such as `@Bot-MArley recheck`. |
| Support | New issues in [support](https://github.com/music-assistant/support) get a drafted answer that a second model checks before it's posted. |
| Follow-up | An hourly job updates the dashboards and the project board, and merges approved changes when someone with the authority has asked. |
| Shared memory | Rules and lessons the maintainers have agreed on are published for any AI agent working on Music Assistant. |

The [PR dashboard](DASHBOARD.md) and the [support dashboard](SUPPORT.md) show
what is open and who it's waiting on. The bot updates both.
Maintainers can point their own dashboards at the [to-do file](docs/todo-file.md).

## How it works

Everything runs on GitHub Actions. There is no server or database: the bot
keeps its state in files in this repository.

```mermaid
flowchart LR
    Event[New commit, comment or issue] --> Gather[Gather<br>code, discussion, rules]
    Gather --> Model[AI models<br>in a sandbox]
    Model --> Check[Check<br>plain code, no AI]
    Check --> Post[Post on GitHub<br>as Bot-MArley]
```

**The AI never acts on GitHub itself.** Pull requests and issues can contain
anything, including text meant to trick a model. So the models run in a
sandbox without write access to GitHub, and can only hand back text. Ordinary
code then checks that text against fixed rules and decides what is posted.
Code from a pull request is read, never run.

[How Bot-MArley works](docs/bot-marley.md) covers the details: every command,
who may use it, what the verdicts mean and where to look when something fails.

## Finding your way around

| Path | What's in it |
| --- | --- |
| [`.github/workflows/`](.github/workflows) | The jobs that run the bot. Most start with a comment saying what they do. |
| [`.github/prompts/`](.github/prompts) | The instructions given to the AI models |
| [`scripts/`](scripts) | The Python code around the models, with its tests (`test_*.py`) |
| [`memory/`](memory) | The shared memory, [published as a website](https://music-assistant.github.io/ai-agents/) |
| [`docs/`](docs) | Guides for people |
| [`CLAUDE.md`](CLAUDE.md) | The list of maintainers and the standards for reviews |
| [`TRIAGE.md`](TRIAGE.md), [`RESPONDER.md`](RESPONDER.md) | Instructions for the earlier version of the bot, kept as a fallback |
| `DASHBOARD.md`, `SUPPORT.md`, `state.json` | Written by the bot. Don't edit them by hand. |

Good places to start reading are [`review.yml`](.github/workflows/review.yml)
for how a review runs, and [`judge.md`](.github/prompts/judge.md) for how
findings are weighed.

Branches such as `gpt-results`, `responses` and `gate-state` aren't
development branches. They hold the bot's saved results and state.

## If the bot answered you

- **On your pull request:** reply to it like you would to a person, or comment
  `@Bot-MArley help` for the commands. If it's wrong, say so. A maintainer can
  overrule it.
- **On your support issue:** reply on the issue as usual.

Its comments say that they were written with AI. For using AI in your own
contributions, see the
[AI policy](https://github.com/music-assistant/.github/blob/main/AI_POLICY.md).

## Changing the bot

Its code, prompts and rules need approval from a Music Assistant admin, and
the shared memory from a maintainer. The bot can't approve changes to either.

The tests need no internet access or credentials. On Linux, with Python 3.12:

```bash
pip install pytest pyyaml
python -m pytest -q scripts
```
Maintainers can look up the bot's AI usage with the
[Copilot credits report](docs/copilot-credits.md).

## License

[Apache License 2.0](LICENSE).
