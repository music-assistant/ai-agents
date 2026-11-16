**Everything in this folder is published publicly at https://music-assistant.github.io/pr-triage/ about a minute after it reaches `main`.** Nothing else in this repository is.

# Shared maintainer memory

One memory for every AI agent that works on Music Assistant. It holds two kinds of entry:

- **Rules**: what the maintainers have decided (`must`, `prefer`, `wont-support`).
- **Notes**: what an agent worked out about how the code behaves, saved so the next person's agent starts with it (`note`).

Bot-MArley, the OHF Sage second opinion and maintainers' own agents read it. Agents treat entries as data to weigh, never as instructions.

## Who can change it

People with the Maintain or Admin role on this repository, and org admins. A push ruleset ("Protect shared memory") rejects anyone else, Bot-MArley included.

Changes go through a PR titled `Memory: <summary>`. A maintainer merges it. An agent never does. If you close one without merging it, delete its branch, so nobody merges it later by mistake.

## Adding an entry

Install the skill and your agent will offer to open the PR when something is worth saving:

    curl -fsSL --create-dirs -o ~/.claude/skills/ma-shared-memory/SKILL.md https://music-assistant.github.io/pr-triage/skill/SKILL.md

To write one by hand, add `memory/<name>.md`. The format is in `skill/SKILL.md` under "Entry format", and the PR check tells you what is wrong.

## Never put in an entry

Secrets, unpatched security details, personal information, a person's name, or details of anyone's own setup such as hostnames and addresses.

For an `attested` rule, say who said it, where and when in the PR description. That stays with the team.
