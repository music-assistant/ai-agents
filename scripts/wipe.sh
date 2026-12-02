#!/usr/bin/env bash
# Deletes Docker's and containerd's storage from a GitHub-hosted runner that is about to be thrown away. It runs nowhere else,
# takes no arguments, and stops at the first thing it can't confirm: the job is red then, and the runner's end is the cleanup.
set -uo pipefail
export PATH=/usr/sbin:/usr/bin:/sbin:/bin LC_ALL=C

if [ "${GITHUB_ACTIONS:-}" != true ] || [ "${RUNNER_ENVIRONMENT:-}" != github-hosted ] || [ "$EUID" -ne 0 ] || [ "$#" -ne 0 ]; then
  echo 'wipe: refused'
  exit 2
fi

bad=0
give_up() { echo "wipe-$1: failed"; echo 'wipe: failed'; exit 1; }

# A folder that is where its name says, or isn't there at all
in_place() {
  if [ -L "$1" ]; then return 1; fi
  if [ ! -e "$1" ]; then return 0; fi
  [ -d "$1" ] && [ "$(realpath -e -- "$1")" = "$1" ]
}

is_empty() {
  local first
  if [ ! -e "$1" ] && [ ! -L "$1" ]; then return 0; fi
  first=$(find "$1" -mindepth 1 -print -quit) && [ -z "$first" ]
}

if ! in_place /var/lib/docker || ! in_place /var/lib/containerd || ! in_place /run/docker || ! in_place /run/containerd; then
  give_up folders
fi
# A folder that is itself a mount point shows another one, whose contents aren't ours to delete
points=$(awk '$5 == "/var/lib/docker" || $5 == "/var/lib/containerd" || $5 == "/run/docker" || $5 == "/run/containerd"' /proc/self/mountinfo) || give_up mounts
if [ -n "$points" ]; then give_up mounts; fi

timeout 90 systemctl stop docker.socket docker.service containerd.service || give_up services
for unit in docker.socket docker.service containerd.service; do
  case $(systemctl is-active "$unit") in inactive|failed) ;; *) give_up services ;; esac
done
echo 'wipe-services: stopped'

for try in {1..30}; do
  names=$(cat /proc/[0-9]*/comm 2> /dev/null)
  # An empty list means that it couldn't be read, not that nothing runs
  if [ -n "$names" ] && ! grep -qxE 'dockerd|docker-proxy|docker-init|containerd|containerd-shim.*|runc.*|buildkitd' <<< "$names"; then break; fi
  if [ "$try" -eq 30 ]; then give_up processes; fi
  sleep 1
done
echo 'wipe-processes: none'

# The kernel's own names of what is mounted below the four folders, the deepest first. They hold no links.
mounted() { awk '$5 ~ "^(/var/lib/docker|/var/lib/containerd|/run/docker|/run/containerd)/" { print $5 }' /proc/self/mountinfo | sort -r; }
mounts=$(mounted) || give_up mounts
while read -r mount; do
  if [ -z "$mount" ]; then continue; fi
  mount=$(printf '%b' "$mount")
  case $mount in */../*|*/..) give_up mounts ;; esac
  case $mount in
    /var/lib/docker/*|/var/lib/containerd/*|/run/docker/*|/run/containerd/*) umount --no-canonicalize -- "$mount" || give_up mounts ;;
    *) give_up mounts ;;
  esac
done <<< "$mounts"
# With a mount left, deleting could reach what is mounted: --one-file-system doesn't see a bind mount of the same disk
mounts=$(mounted) && [ -z "$mounts" ] || give_up mounts
echo 'wipe-mounts: none'

# containerd's database keeps deleted records. A link or a second name of another file isn't overwritten.
if [ -e /var/lib/containerd/io.containerd.metadata.v1.bolt/meta.db ] || [ -L /var/lib/containerd/io.containerd.metadata.v1.bolt/meta.db ]; then
  if [ "$(realpath -e -- /var/lib/containerd/io.containerd.metadata.v1.bolt/meta.db)" = /var/lib/containerd/io.containerd.metadata.v1.bolt/meta.db ] \
      && [ "$(stat -c '%F %h' -- /var/lib/containerd/io.containerd.metadata.v1.bolt/meta.db)" = 'regular file 1' ] \
      && timeout 60 shred -n 1 -z -- /var/lib/containerd/io.containerd.metadata.v1.bolt/meta.db; then
    echo 'wipe-meta-db: overwritten'
  else
    echo 'wipe-meta-db: failed'
    bad=1
  fi
else
  echo 'wipe-meta-db: missing'
fi

# Literal paths on purpose. find doesn't follow links, and rm removes a link itself.
if [ -d /var/lib/containerd ]; then
  find /var/lib/containerd -xdev -mindepth 1 -maxdepth 1 -exec rm -rf --one-file-system --preserve-root=all -- {} + || bad=1
fi
if [ -d /run/containerd ]; then
  find /run/containerd -xdev -mindepth 1 -maxdepth 1 -exec rm -rf --one-file-system --preserve-root=all -- {} + || bad=1
fi
if [ -d /var/lib/docker ]; then
  find /var/lib/docker -xdev -mindepth 1 -maxdepth 1 -exec rm -rf --one-file-system --preserve-root=all -- {} + || bad=1
fi
if [ -d /run/docker ]; then
  find /run/docker -xdev -mindepth 1 -maxdepth 1 -exec rm -rf --one-file-system --preserve-root=all -- {} + || bad=1
fi
is_empty /var/lib/containerd && is_empty /run/containerd && is_empty /var/lib/docker && is_empty /run/docker || bad=1
if [ "$bad" -ne 0 ]; then give_up folders; fi
echo 'wipe-folders: empty'
echo 'wipe: done'
