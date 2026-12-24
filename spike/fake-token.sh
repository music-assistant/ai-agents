#!/usr/bin/env bash
# Throwaway: gives the compiled probe workflow a made-up token (the secret SPIKE_FAKE_TOKEN) in place of every real secret.
# Run it after each "gh aw compile repro-probe". The variables that the steps read keep their names.
set -euo pipefail
lock=$(cd "$(dirname "$0")/.." && pwd)/.github/workflows/repro-probe.lock.yml

# gh-aw's optional secrets become null, which an expression turns into nothing
sed -E -i \
  -e 's/\bsecrets\.COPILOT_GITHUB_TOKEN\b/secrets.SPIKE_FAKE_TOKEN/g' \
  -e 's/\bsecrets\.GH_AW_[A-Z_]+/null/g' \
  -e "/^ *GH_AW_SECRET_NAMES: /s/\bCOPILOT_GITHUB_TOKEN\b/SPIKE_FAKE_TOKEN/" \
  -e 's/^( *)SECRET_COPILOT_GITHUB_TOKEN: /\1SECRET_SPIKE_FAKE_TOKEN: /' \
  "$lock"

# Any use of the secrets context but these two fails, however it is written. Left out are gh-aw's redact_secrets step and script.
left=$(grep -vE '^ *#' "$lock" | sed -E -e 's/\bsecrets\.(SPIKE_FAKE_TOKEN|GITHUB_TOKEN)\b//g' -e 's/\bredact_secrets\b//g' \
  | grep -niE '\bsecrets\b *(\.|\[|\)|,|: *inherit)' || true)
if [ -n "$left" ]; then
  echo "secrets that must not be here:" >&2
  echo "$left" >&2
  exit 1
fi
# The check of its shape, the check for OAuth tokens, the agent's step and the redaction
if [ "$(grep -c 'secrets\.SPIKE_FAKE_TOKEN' "$lock")" != 4 ]; then echo "the made-up token isn't in the four known places" >&2; exit 1; fi
echo "only the made-up token and the job's own token are left"
