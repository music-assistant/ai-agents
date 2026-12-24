# What gh-aw's sandbox can reach

gh-aw v1.4.8, AWF 0.29.23, GitHub-hosted runner, a made-up token in the Copilot token's place. 2026-12-24.

| Run | Commit | Result |
|---|---|---|
| [51670765558](https://github.com/music-assistant/ai-agents/actions/runs/51670765558) | `8b91ea865d` | one unexpected line: a JWT in a file that wasn't named |
| [51681419483](https://github.com/music-assistant/ai-agents/actions/runs/51681419483) | `63c0a3a16c` | the file: `/opt/hca/.settings`, a JWT without an expiry date |
| [51687565155](https://github.com/music-assistant/ai-agents/actions/runs/51687565155) | `6c69e5010d` | as expected, with `/opt/hca` covered |

The first job of each run, without a sandbox, found everything that was planted. The third run, inside:

| Check | Result |
|---|---|
| Copilot token, the job's GitHub token, JWTs: environment, processes, files, git config, runner credentials | not found |
| Docker and containerd sockets, sudo | not found |
| github.com, api.github.com, pypi.org, files.pythonhosted.org, api.spotify.com, example.com: through the proxy and directly | blocked |
| DNS, a public IP address, the metadata address, tricks to get past the API proxy | blocked |
| The planted markers, in all six places | found, so the searches worked |
| The job's environment | passed on to the agent |
| The API proxy's `/mcp/` path | reaches GitHub |
| `/opt/hca` | on the machine before and after the run, empty inside |
| The made-up token in 83 log and artifact files | not found; a planted one was found |
| Issues, comments, PRs made by the runs | none |

`Handle agent failure` is red in every run: gh-aw expects a closing message from the model, and the probe sends none.

## What the real workflow needs

- The cover over `/opt/hca`, with its check before and after. By default AWF mounts all of `/opt`, and with it the settings of GitHub's machine agent. What that JWT gives access to is unknown.
- No secret in the agent job's environment.
- No file from the workspace run on the host after the agent.

## Not tested

- The API proxy's pages with a token that GitHub accepts.
- The threat detection job. It gets the real token too, and gh-aw doesn't pass the cover on to its sandbox.
- The Copilot CLI's own logs and session files.
- The MCP gateway's pages with its key, which the real agent has.
