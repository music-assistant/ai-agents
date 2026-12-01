#!/usr/bin/env bash
# The step after the one with the token, without it: removes AWF's containers and its folder with the compose file, and searches
# everything the step left. Until it has passed, nothing of that may be read, printed or uploaded.
# Needs BOT_OUT, BOT_LOGS, BOT_HOME and BOT_BOX, the sandbox's folders.
set -uo pipefail
bot=$(dirname "$(realpath "${BASH_SOURCE[0]}")")
# Whatever fails, the rest is still done. The errors aren't shown: they name paths the sandbox could choose.
bad=0

docker ps -aq --filter name=awf- 2> /dev/null | xargs -r docker rm -f > /dev/null 2>&1 || bad=1
# What AWF kept is searched with the rest. What can't be moved, or isn't a folder, wouldn't be.
for kept in /tmp/awf-agent-* /tmp/awf-audit-* /tmp/awf-*-chroot-home /tmp/squid-logs-* /tmp/api-proxy-logs-*; do
  if [ -d "$kept" ] && [ ! -L "$kept" ]; then
    sudo mv "$kept" "$BOT_LOGS/" 2> /dev/null || bad=1
  elif [ -e "$kept" ] || [ -L "$kept" ]; then
    bad=1
  fi
done
sudo rm -rf /tmp/awf-* 2> /dev/null || bad=1
sudo chown -hR "$(id -u):$(id -g)" "$BOT_OUT" "$BOT_LOGS" "$BOT_HOME" "$BOT_BOX" 2> /dev/null || bad=1

python3 -I "$bot/sandbox_check.py" search "$BOT_OUT" "$BOT_LOGS" "$BOT_HOME" "$BOT_BOX"
code=$?
if [ "$bad" -ne 0 ]; then echo 'sandbox-after: broken'; exit 1; fi
exit "$code"
