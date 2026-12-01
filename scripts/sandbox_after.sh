#!/usr/bin/env bash
# The step after the one with the token, without it: removes AWF's containers and its folder with the compose file, and searches
# everything the step left. Until it has passed, nothing of that may be read, printed or uploaded.
# Needs BOT_OUT, BOT_LOGS, BOT_HOME and BOT_BOX, the sandbox's folders.
set -uo pipefail
bot=$(dirname "$(realpath "${BASH_SOURCE[0]}")")

docker ps -aq --filter name=awf- | xargs -r docker rm -f > /dev/null || true
# What AWF kept is searched with the rest
for kept in /tmp/awf-agent-* /tmp/awf-audit-* /tmp/awf-*-chroot-home /tmp/squid-logs-* /tmp/api-proxy-logs-*; do
  if [ -d "$kept" ] && [ ! -L "$kept" ]; then sudo mv "$kept" "$BOT_LOGS/"; fi
done
sudo rm -rf /tmp/awf-*
sudo chown -hR "$(id -u):$(id -g)" "$BOT_OUT" "$BOT_LOGS" "$BOT_HOME" "$BOT_BOX"

exec python3 -I "$bot/sandbox_check.py" search "$BOT_OUT" "$BOT_LOGS" "$BOT_HOME" "$BOT_BOX"
