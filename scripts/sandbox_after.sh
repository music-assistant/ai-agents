#!/usr/bin/env bash
# The step after the one with the token, without it: removes AWF's containers and its folder with the compose file, and searches
# everything the step left. Until it has passed, nothing of that may be read, printed or uploaded.
# Needs BOT_OUT, BOT_LOGS, BOT_HOME and BOT_BOX, the sandbox's folders.
set -uo pipefail
bot=$(dirname "$(realpath "${BASH_SOURCE[0]}")")
# Whatever fails, the rest is still done. Only a word says what: the errors name paths the sandbox could choose.
declare -A bad=()
containers() { docker ps -aq --filter name=awf- 2> /dev/null; }

# One that's gone already makes docker rm fail. What counts is that none is left.
found=$(containers) || bad[docker]=1
xargs -r docker rm -f <<< "$found" > /dev/null 2>&1 || true
left=$(containers) && [ -z "$left" ] || bad[docker]=1
# What AWF kept is searched with the rest. What can't be moved, or isn't a folder, wouldn't be.
for kept in /tmp/awf-agent-* /tmp/awf-audit-* /tmp/awf-*-chroot-home /tmp/squid-logs-* /tmp/api-proxy-logs-*; do
  if [ -d "$kept" ] && [ ! -L "$kept" ]; then
    sudo mv "$kept" "$BOT_LOGS/" 2> /dev/null || bad[mv]=1
  elif [ -e "$kept" ] || [ -L "$kept" ]; then
    bad[kept]=1
  fi
done
sudo rm -rf /tmp/awf-* 2> /dev/null || bad[rm]=1
sudo chown -hR "$(id -u):$(id -g)" "$BOT_OUT" "$BOT_LOGS" "$BOT_HOME" "$BOT_BOX" 2> /dev/null || bad[chown]=1

python3 -I "$bot/sandbox_check.py" search "$BOT_OUT" "$BOT_LOGS" "$BOT_HOME" "$BOT_BOX"
code=$?
for word in docker mv rm chown kept; do
  if [ -n "${bad[$word]:-}" ]; then echo "sandbox-after: broken ($word)"; code=1; fi
done
exit "$code"
