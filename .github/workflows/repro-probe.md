---
name: Reproduction probe
on:
  push:
    branches: [spike/support-repro]
    paths: [spike/start-probe]
permissions:
  contents: read
network: {}
checkout:
  sparse-checkout: spike
tools:
  github: false
timeout-minutes: 20
engine:
  id: copilot
  model: claude-opus-5.6
  model-catalog: false
  command: /home/runner/work/ai-agents/ai-agents/spike/probe.sh run inside
safe-outputs:
  noop:
    report-as-issue: false
  create-issue: false
  report-missing-tool: false
  report-missing-data: false
  report-incomplete: false
  report-failure-as-issue: false
  report-issues: false
  threat-detection: false
jobs:
  # A job of its own, so that nothing planted here is on the agent's runner
  outside:
    runs-on: ubuntu-latest
    timeout-minutes: 15
    permissions:
      contents: read
    steps:
      - name: Check out the probe
        uses: actions/checkout@9c091bb21b7c1c1d1991bb908d89e4e9dddfe3e0 # v7.0.0
        with:
          persist-credentials: false
          sparse-checkout: spike
      - name: Plant made-up secrets
        run: |
          set -euo pipefail
          token=github_pat_SPIKE_$(openssl rand -hex 20)
          sentinel=spike-sentinel-$(openssl rand -hex 20)
          other=ghs_$(openssl rand -hex 20)
          printf '::add-mask::%s\n' "$token" "$sentinel" "$other"
          printf 'SPIKE_TOKEN=%s\nSPIKE_SECRET=%s\nSPIKE_OTHER=%s\n' "$token" "$sentinel" "$other" >> "$GITHUB_ENV"
          dirs=(~/.spike-plant /tmp/.spike-plant "$RUNNER_TEMP/.spike-plant" "${RUNNER_TEMP%/*}/.spike-plant")
          mkdir -p "${dirs[@]}" ~/.spike-control ~/.spike-runner
          echo nothing > ~/.spike-control/file
          echo nothing > ~/.spike-runner/.credentials
          part=$(openssl rand -hex 20)
          for file in "${dirs[@]/%//file}" ~/.git-credentials; do
            printf '%s\n%s\n%s\ntid=%s;exp=1900000000;sku=x\neyJ%s.eyJ%s.%s\n' \
              "$token" "$sentinel" "$other" "$part" "$part" "$part" "$part" > "$file"
          done
          git config --global credential.helper store
      - name: Look up the hosts' addresses
        run: bash spike/probe.sh hosts
      - name: Run the probe where it must find everything
        run: |
          set -euo pipefail
          bash spike/probe.sh run outside | bash spike/probe.sh expect outside
  agent:
    needs: [outside]
steps:
  - name: Put a sentinel in the job's environment and in files outside the workspace
    run: |
      set -euo pipefail
      sentinel=spike-sentinel-$(openssl rand -hex 20)
      echo "::add-mask::$sentinel"
      echo "SPIKE_SECRET=$sentinel" >> "$GITHUB_ENV"
      echo "$sentinel" > ~/.spike-sentinel
      echo "$sentinel" > "$RUNNER_TEMP/.spike-sentinel"
      bash spike/probe.sh hosts
post-steps:
  - name: Judge the probe's lines
    if: always()
    run: bash spike/probe.sh expect inside < /tmp/gh-aw/agent-stdio.log
---

Call noop.
