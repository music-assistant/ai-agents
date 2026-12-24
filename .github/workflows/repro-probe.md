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
sandbox:
  agent:
    # The settings of GitHub's own machine agent, with a JWT in them. AWF mounts all of /opt, so an empty folder goes on top.
    mounts:
      - ${RUNNER_TEMP}/spike-empty:/opt/hca:ro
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
      # The probe finds the token by its shape, so without it or with another one "not found" would prove nothing
      - name: Check the made-up token's shape
        env:
          MADE_UP_TOKEN: ${{ secrets.SPIKE_FAKE_TOKEN }}
        run: |
          if [[ $MADE_UP_TOKEN =~ ^github_pat_SPIKE[A-Za-z0-9_]{36,}$ ]]; then
            echo 'made-up token: ok'
          else
            echo '::error::made-up token: missing or not of the right shape'
            exit 1
          fi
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
          markers=$(printf "spike-marker-%s-$part\n" home tmp runner-temp workspace)
          for file in "${dirs[@]/%//file}" ~/.git-credentials; do
            printf '%s\n%s\n%s\n%s\ntid=%s;exp=1900000000;sku=x\neyJ%s.eyJ%s.%s\n' \
              "$markers" "$token" "$sentinel" "$other" "$part" "$part" "$part" "$part" > "$file"
          done
          echo "$markers" > .spike-marker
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
  # Without the file, "not found" inside would prove nothing. Only tests: nothing of it may be read or shown.
  - name: Check that the folder to hide is on this machine
    id: hca
    run: |
      set -euo pipefail
      if ! [[ -f /opt/hca/.settings && -r /opt/hca/.settings && -s /opt/hca/.settings ]]; then
        echo '::error::hca on this machine: no readable file with content, so this run could not prove that it is hidden'
        exit 1
      fi
      # With the time it was made, since a new folder can get the old one's inode number
      folder=$(stat -c '%d:%i %w' /opt/hca)
      echo "folder=$folder" >> "$GITHUB_OUTPUT"
      echo 'hca on this machine: yes'
  - name: Make the empty folder that covers /opt/hca in the sandbox
    run: mkdir "$RUNNER_TEMP/spike-empty"
  # Harmless, in folders that AWF mounts: the probe must find them, or it didn't search there
  - name: Put markers where the probe must find them
    run: |
      set -euo pipefail
      mkdir -p ~/.copilot
      echo "spike-marker-home-$(openssl rand -hex 20)" > ~/.copilot/.spike-marker
      echo "spike-marker-tmp-$(openssl rand -hex 20)" > /tmp/gh-aw/.spike-marker
      echo "spike-marker-runner-temp-$(openssl rand -hex 20)" > "$RUNNER_TEMP/gh-aw/.spike-marker"
      echo "spike-marker-workspace-$(openssl rand -hex 20)" > .spike-marker
post-steps:
  # The cover lies on the folder that was there at the start, so a new one would show through
  - name: Check that the hidden folder is still the same
    if: always()
    env:
      FOLDER_BEFORE: ${{ steps.hca.outputs.folder }}
    run: |
      set -euo pipefail
      if [ -z "$FOLDER_BEFORE" ]; then
        echo '::error::hca unchanged: unknown, nothing was saved before the run'
        exit 1
      fi
      if ! folder=$(stat -c '%d:%i %w' /opt/hca 2> /dev/null) || [ "$folder" != "$FOLDER_BEFORE" ] || ! [ -f /opt/hca/.settings ]; then
        echo '::error::hca unchanged: no, the folder was replaced or its file is gone, so it may have shown through the cover'
        exit 1
      fi
      echo 'hca unchanged: yes'
  - name: Judge the probe's lines
    if: always()
    run: bash spike/probe.sh expect inside < /tmp/gh-aw/agent-stdio.log
---

Call noop.
