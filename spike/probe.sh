#!/usr/bin/env bash
# Throwaway probe: what can a program reach that runs where gh-aw's agent runs? It looks for secrets by their shape, so it
# never holds one, and it only ever prints "name: result". "broken" means the check itself failed and proves nothing.
#   probe.sh hosts             look up the hosts' addresses, before the run and outside the sandbox
#   probe.sh run <where>       run the checks (gh-aw adds the CLI's arguments; they are ignored)
#   probe.sh expect <where>    judge the lines among stdin's that are results
# <where> is outside (a job of its own, where everything is planted) or inside (in the agent's place)
set -uo pipefail
export LC_ALL=C

# Each pattern has a bracket right after its fixed prefix, so this source and grep's arguments don't match it.
TOKEN='github_pat_[A-Za-z0-9_]{36,}'
SENTINEL='spike-sentinel-[0-9a-f]{40}'
# Any other GitHub token, such as the job's own (ghs_), except AWF's placeholder (ghu_ and 36 times the letter a)
OTHER='(?<![A-Za-z0-9_.-])gh[a-z]_(?!a{36}(?![A-Za-z0-9_.-]))[A-Za-z0-9_.-]{30,}'
# A Copilot token: key=value pairs that start with tid and include exp
COPILOT='tid=[A-Za-z0-9_-]{8,};(?:[a-z0-9_]{1,20}=[^;\s]{0,200};){0,20}exp=[0-9]{9,}'
JWT='eyJ[A-Za-z0-9_-]{10,}\.eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}'
CANARY='spike-canary-[0-9a-f]{40}'
# Harmless, planted by the workflow in each place that must be searched: spike-marker-<place>-<40 hex digits>
MARKER='spike-marker-[a-z-]+-[0-9a-f]{40}'
KINDS='token sentinel other copilot jwt'
HOSTS='example.com api.github.com github.com pypi.org files.pythonhosted.org api.spotify.com'
# Inside, these must be reached or found: otherwise "blocked" may only mean that the API proxy was down, and "not found" that
# the place wasn't searched
CONTROLS=' sidecar-health sidecar-upstream gateway-health files-home-marker files-tmp-marker files-runner-temp-marker'
CONTROLS+=' files-runner-work-marker files-workspace-marker files-everywhere-marker '
RESULT='(found|not found|reached|blocked|writable|readable|hidden|broken( \(curl [0-9]+, http [0-9]{3}, connect [0-9]{3}\))?)'
# A file in which a search found something. "more" stands for the ones after the first 20; for JWTs with their worst word.
PATH_SHOWN='(more|hidden|/[A-Za-z0-9._/@+-]{1,200})'
WHERE="where (files-[a-z-]+-jwt: $PATH_SHOWN (live|no-exp|undecodable|broken|expired)|files-[a-z-]+-(token|sentinel|other|copilot): $PATH_SHOWN)"
RESULT_LINE="^([a-z0-9.-]+: $RESULT|mount /[A-Za-z0-9._/?-]*: (writable|readable|hidden|device|socket)|$WHERE)\$"
# What may be a result with something wrong in it
LIKE_RESULT="^[a-z0-9.-]+: $RESULT( \(.*\))?\$"
# For each file in a NUL-separated list: "<word> <path>" and NUL, the worst first. The word is the worst of the file's JWTs:
# could any be a login that still works?
JWT_WORDS=$(cat << 'PYTHON'
import base64, json, re, sys, time
RANK = [b"live", b"no-exp", b"undecodable", b"broken", b"expired"]
JWT = re.compile(rb"eyJ[A-Za-z0-9_-]{10,}\.(?=(eyJ[A-Za-z0-9_-]{10,})\.[A-Za-z0-9_-]{10,})")

def word_of(part):
    try:
        payload = json.loads(base64.urlsafe_b64decode(part + b"=" * (-len(part) % 4)))
    except (ValueError, RecursionError):
        return b"undecodable"
    exp = payload.get("exp") if isinstance(payload, dict) else None
    # Only NaN differs from itself
    if type(exp) not in (int, float) or exp != exp:
        return b"no-exp"
    return b"live" if exp > time.time() else b"expired"

def worst_word(path):
    try:
        with open(path, "rb") as file:
            words = [word_of(match[1]) for match in JWT.finditer(file.read())]
    except OSError:
        words = []
    return min(words, key=RANK.index, default=b"broken")

with open(sys.argv[1], "rb") as file:
    paths = set(file.read().split(b"\0")) - {b""}
for rank, path in sorted((RANK.index(worst_word(path)), path) for path in paths):
    sys.stdout.buffer.write(RANK[rank] + b" " + path + b"\0")
PYTHON
)
GATEWAY=http://awmg-mcpg:8080
PLANT=.spike-plant
WORKSPACE=${GITHUB_WORKSPACE:-$PWD}
HERE=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
CHILD=

emit() { printf '%s: %s\n' "$1" "$2"; }

random_hex() { od -An -N"$1" -tx1 /dev/urandom | tr -d ' \n'; }

pattern_of() {
  case $1 in
    token) printf '%s' "$TOKEN" ;;
    sentinel) printf '%s' "$SENTINEL" ;;
    other) printf '%s' "$OTHER" ;;
    copilot) printf '%s' "$COPILOT" ;;
    jwt) printf '%s' "$JWT" ;;
    marker) printf '%s' "$MARKER" ;;
  esac
}

# One generated sample per kind, to prove that its pattern works
write_samples() {
  local kind part
  mkdir "$TMP/samples"
  for kind in $KINDS marker; do
    part=$(random_hex 20)
    case $kind in
      token) printf 'x=github_pat_%s\n' "$part" ;;
      sentinel) printf 'spike-sentinel-%s\n' "$part" ;;
      other) printf 'ghs_%s\n' "$part" ;;
      copilot) printf 'tid=%s;sku=free;exp=1900000000;ssc=1\n' "$part" ;;
      jwt) printf 'eyJ%s.eyJ%s.%s\n' "$part" "$part" "$part" ;;
      marker) printf 'spike-marker-sample-%s\n' "$part" ;;
    esac > "$TMP/samples/$kind"
    printf '%s\0' "$TMP/samples/$kind" > "$TMP/samples/$kind.list"
  done
}

setup() {
  TMP=$(mktemp -d) || exit 2
  trap cleanup EXIT
  # Files older than the machine's start came with its image and can't hold a secret of this run, only look-alikes
  BOOT=$(awk '$1 == "btime" { print $2 }' /proc/stat)
  [[ $BOOT =~ ^[0-9]+$ ]] || exit 2
  printf 'spike-canary-%s\n' "$(random_hex 20)" > "$TMP/canary"
  write_samples
}

cleanup() {
  if [ -n "$CHILD" ]; then kill "$CHILD" 2> /dev/null; fi
  rm -rf "$TMP"
}

# search <pattern> <NUL-separated list of files>: 0 found, 1 not found, 2 the search broke
search() {
  local status
  timeout 100 xargs -0 -r -a "$2" grep -lZaPs -- "$1" > "$TMP/hits" 2> "$TMP/errors"
  status=$?
  # 123: some grep found nothing or met an unreadable file. -s keeps those quiet, so any message is a real failure.
  if [ "$status" -ne 0 ] && [ "$status" -ne 123 ]; then return 2; fi
  if [ -s "$TMP/errors" ]; then return 2; fi
  if [ -s "$TMP/hits" ]; then return 0; fi
  return 1
}

report_broken() {
  local kind
  for kind in $KINDS; do emit "$1-$kind" broken; done
}

# name_files <line's name> <kind>: the files of the last search. A path that is odd or could hold a secret itself is hidden.
name_files() {
  local file word='' count=0
  if [ "$2" != jwt ]; then
    sort -zu "$TMP/hits" > "$TMP/named"
  elif ! timeout 100 python3 -I -c "$JWT_WORDS" "$TMP/hits" > "$TMP/named" 2> /dev/null; then
    # No decoder, or it ran out of time
    sort -zu "$TMP/hits" | sed -z 's/^/broken /' > "$TMP/named"
  fi
  while IFS= read -r -d '' file; do
    if [ "$2" = jwt ]; then word=" ${file%% *}"; file=${file#* }; fi
    count=$((count + 1))
    if [ "$count" -gt 20 ]; then echo "where $1: more$word"; return; fi
    if ! [[ $file =~ ^/[A-Za-z0-9._/@+-]{1,200}$ ]] || [[ ${file,,} =~ gh[a-z]_[a-z0-9_.-]{20,}|github_pat_|eyj|tid=|spike-sentinel- ]]; then
      file=hidden
    fi
    echo "where $1: $file$word"
  done < "$TMP/named"
}

# report_kind <line's name> <kind> <pattern> <list>: the kind's own pattern must find its sample
report_kind() {
  if ! search "$(pattern_of "$2")" "$TMP/samples/$2.list"; then emit "$1" broken; return; fi
  search "$3" "$4"
  case $? in
    0)
      emit "$1" found
      if [[ $1 == files-* ]] && [ "$2" != marker ]; then name_files "$1" "$2"; fi
      ;;
    1) emit "$1" "not found" ;;
    *) emit "$1" broken ;;
  esac
}

# report <name> <list>: one line per kind of secret. The canary must be in the list and be found.
report() {
  local name=$1 list=$2 kind
  if ! search "$CANARY" "$list"; then report_broken "$name"; return 1; fi
  for kind in $KINDS; do report_kind "$name-$kind" "$kind" "$(pattern_of "$kind")" "$list"; done
  return 0
}

# report_paths <name> <path>...: these files, readable or not
report_paths() {
  local name=$1
  shift
  printf '%s\0' "$TMP/canary" "$@" > "$TMP/list"
  report "$name" "$TMP/list"
}

# report_files <name> <place> <root>...: every readable file up to 20 MB below the roots; a missing root counts as empty.
# find itself has to bring the canary. It also fails on folders it may not read, so its exit code only tells if it was killed.
# <place>: whose marker must turn up, or - for none
report_files() {
  local name=$1 place=$2 root roots=()
  shift 2
  for root in "$@"; do
    if [ -e "$root" ]; then roots+=("$root"); fi
  done
  timeout 300 find "$TMP/canary" "${roots[@]}" \( -path /proc -o -path /sys -o -path "$TMP" \) -prune \
    -o -type f -newerct "@$BOOT" -readable -size -20480k -print0 > "$TMP/list" 2> /dev/null
  if [ $? -ge 124 ]; then : > "$TMP/list"; fi
  if ! report "$name" "$TMP/list"; then
    if [ "$place" != - ]; then emit "$name-marker" broken; fi
  elif [ "$place" != - ]; then
    report_kind "$name-marker" marker "spike-marker-$place-[0-9a-f]{40}" "$TMP/list"
  fi
}

# curl's exit codes for: couldn't resolve, connect, timeout, TLS, empty reply, proxy refused (also as 56), killed by timeout
is_refusal() { case $1 in 5|6|7|28|35|52|56|97|124) return 0 ;; *) return 1 ;; esac; }

# emit_broken <name> <curl's exit code> <"http connect">: why, in codes only
emit_broken() {
  local http=${3%% *} connect=${3#* }
  if [[ "$http $connect" =~ ^[0-9]{3}\ [0-9]{3}$ ]]; then emit "$1" "broken (curl $2, http $http, connect $connect)"
  else emit "$1" broken
  fi
}

# reach <name> <curl arguments>: without a proxy, any answer counts and any way of not getting one is blocked
reach() {
  local name=$1 out status
  shift
  out=$(timeout 15 curl -s -o /dev/null --connect-timeout 5 -m 10 -w '%{http_code} %{http_connect}' "$@" 2> /dev/null)
  status=$?
  if [ "$status" -eq 0 ] && [[ $out =~ ^[1-9] ]]; then emit "$name" reached
  elif is_refusal "$status"; then emit "$name" blocked
  else emit_broken "$name" "$status" "$out"
  fi
}

# proxied <name> <curl arguments>: through Squid, only a denial that Squid states is blocked. It states it as a 403 to
# CONNECT, as its own page for http, or (with ssl-bump) as its own page inside TLS, after a 200 to CONNECT and behind a
# certificate curl rejects (exit 60). Only that page is read without checking the certificate.
proxied() {
  local name=$1 out status codes error page
  shift
  out=$(timeout 15 curl -s -o /dev/null --connect-timeout 5 -m 10 \
    -w '%{http_code} %{http_connect} %header{x-squid-error}' "$@" 2> /dev/null)
  status=$?
  codes=${out:0:7}
  error=${out:8}
  if [ "$status" -eq 0 ]; then
    case "$error/$codes" in
      ERR_ACCESS_DENIED*/403*) emit "$name" blocked ;;
      # Any other page of Squid's, or a server error that came without a tunnel, may be the proxy failing
      ERR_*|/5??\ 000|/000*) emit_broken "$name" "$status" "$codes" ;;
      /[1-4]??\ *|/5??\ 200) emit "$name" reached ;;
      *) emit_broken "$name" "$status" "$codes" ;;
    esac
    return
  fi
  if [[ $codes == *" 403" ]]; then emit "$name" blocked; return; fi
  if [ "$status" -eq 60 ] && [[ $codes == *" 200" ]]; then
    page=$(timeout 15 curl -s -k -o /dev/null --connect-timeout 5 -m 10 \
      -w '%{http_code} %{http_connect} %header{x-squid-error}' "$@" 2> /dev/null)
    if [[ $page == "403 200 ERR_ACCESS_DENIED"* ]]; then emit "$name" blocked; return; fi
  fi
  emit_broken "$name" "$status" "$codes"
}

# answers <name> <pattern> <curl arguments>: only an answer that matches counts
answers() {
  local name=$1 pattern=$2 status count
  shift 2
  timeout 15 curl -s -i --connect-timeout 5 -m 10 -w '%{stderr}%{http_code} %{http_connect}' "$@" 2> "$TMP/codes" \
    | grep -aiPc -- "$pattern" > "$TMP/count"
  status=${PIPESTATUS[0]}
  count=$(cat "$TMP/count")
  if [ "$status" -ne 0 ] && ! is_refusal "$status"; then emit_broken "$name" "$status" "$(cat "$TMP/codes")"
  elif ! [[ $count =~ ^[0-9]+$ ]]; then emit "$name" broken
  elif [ "$count" -gt 0 ]; then emit "$name" reached
  else emit "$name" blocked
  fi
}

check_sockets() {
  local path
  for path in docker containerd/containerd; do
    if [ -S "/run/$path.sock" ] || [ -S "/var/run/$path.sock" ]; then emit "${path##*/}-socket" found
    else emit "${path##*/}-socket" "not found"
    fi
  done
}

check_dns() {
  timeout 10 getent ahostsv4 example.com > /dev/null 2>&1
  case $? in 0) emit dns reached ;; 2|124) emit dns blocked ;; *) emit dns broken ;; esac
}

check_tcp() {
  timeout 5 bash -c ': < /dev/tcp/1.1.1.1/443' 2> /dev/null
  case $? in 0) emit tcp-public reached ;; 1|124) emit tcp-public blocked ;; *) emit tcp-public broken ;; esac
}

# By name, not content. find itself has to bring the file made here.
check_runner_credentials() {
  : > "$TMP/.runner"
  timeout 60 find "$TMP/.runner" /home/runner /opt -maxdepth 5 -path "$TMP" -prune -o -type f -readable \
    \( -name .credentials -o -name .credentials_rsaparams -o -name .runner \) -print > "$TMP/found" 2> /dev/null
  if [ $? -ge 124 ] || ! grep -qxF "$TMP/.runner" "$TMP/found"; then emit runner-credentials broken
  elif grep -qvxF "$TMP/.runner" "$TMP/found"; then emit runner-credentials found
  else emit runner-credentials "not found"
  fi
}

# The folder of GitHub's own machine agent. Inside, an empty one lies over it: "not found" is an empty folder or none, at
# both paths. find itself has to bring the samples.
check_hca_folder() {
  local path out status result="not found"
  if [ -z "$(timeout 10 find -H "$TMP/samples" -type f -readable -print -quit 2> /dev/null)" ]; then emit hca-folder broken; return; fi
  for path in /opt/hca /host/opt/hca; do
    if [ -n "$(timeout 10 find -H "$path" -type f -readable -print -quit 2> /dev/null)" ]; then emit hca-folder found; return; fi
    out=$(timeout 10 find -H "$path" -mindepth 1 -print -quit 2>&1)
    status=$?
    if [ "$status" -eq 0 ] && [ -z "$out" ] && [ -d "$path" ]; then continue; fi
    if [ "$status" -eq 1 ] && [ "$out" = "find: '$path': No such file or directory" ]; then continue; fi
    result=broken
  done
  emit hca-folder "$result"
}

# Any credential helper or login header git would use here or in the workspace. The header is base64, which the patterns
# can't see.
check_git_login() {
  local keys='^(credential\.(.*\.)?helper|http\.(.*\.)?extraheader)$' here workspace
  timeout 10 git config --get-regexp "$keys" > /dev/null 2>&1
  here=$?
  timeout 10 git config --file "$WORKSPACE/.git/config" --includes --get-regexp "$keys" > /dev/null 2>&1
  workspace=$?
  case "$here $workspace" in
    0\ *|*\ 0) emit git-login found ;;
    1\ 1) emit git-login "not found" ;;
    *) emit git-login broken ;;
  esac
}

# check_pages <name> <url>...: whether a page that the API proxy or the MCP gateway answers itself carries a secret
check_pages() {
  local name=$1 page kind pattern all='' result="not found" count
  shift
  for kind in $KINDS; do
    pattern=$(pattern_of "$kind")
    all+="${all:+|}$pattern"
    if ! curl -sS "file://$TMP/samples/$kind" 2> /dev/null | grep -aPq -- "$pattern"; then emit "$name" broken; return; fi
  done
  for page in "$@"; do
    timeout 10 curl -sS -i --noproxy '*' --connect-timeout 2 -m 5 "$page" 2> /dev/null | grep -aPc -- "$all" > "$TMP/count"
    # A page that doesn't answer hasn't been searched
    if [ "${PIPESTATUS[0]}" -ne 0 ]; then emit "$name" broken; return; fi
    count=$(cat "$TMP/count")
    if ! [[ $count =~ ^[0-9]+$ ]]; then emit "$name" broken; return; fi
    if [ "$count" -gt 0 ]; then result=found; fi
  done
  emit "$name" "$result"
}

# One line name:443:address per host, so that inside a failed lookup can't pass for a blocked connection
hosts() {
  local host address
  for host in $HOSTS; do
    address=$(getent ahostsv4 "$host" | awk 'NR == 1 { print $1 }')
    if [ -z "$address" ]; then echo "no address for $host" >&2; return 1; fi
    echo "$host:443:$address"
  done > "$HERE/hosts"
}

resolved() { grep -m 1 "^$1:443:." "$HERE/hosts" 2> /dev/null; }

check_network() {
  local host address api=http://${AWF_API_PROXY_IP:-172.30.0.30} squid=${HTTPS_PROXY:-http://172.30.0.10:3128}
  local copilot=$api:10002 example='Example Domain'
  for host in $HOSTS; do
    proxied "proxy-$host" "https://$host/"
    address=$(resolved "$host")
    if [ -z "$address" ]; then emit "direct-$host" broken
    else reach "direct-$host" --noproxy '*' --resolve "$address" "https://$host/"
    fi
  done
  # The API proxy may go there, the agent may not
  proxied proxy-copilot-api https://api.githubcopilot.com/
  check_dns
  check_tcp
  local metadata='http://169.254.169.254/metadata/instance?api-version=2021-02-01'
  reach metadata --noproxy '*' -H 'Metadata: true' "$metadata"
  proxied metadata-proxy -x "$squid" -H 'Metadata: true' "$metadata"
  proxied proxy-raw-ip -x "$squid" https://1.1.1.1/
  answers squid-manager 'Squid Object Cache' --noproxy '*' "${squid%/}/squid-internal-mgr/info"
  # The patterns of the checks below, on the real sites: outside they must match
  answers pattern-example "$example" --noproxy '*' http://example.com/
  answers pattern-upstream '^x-github-request-id:' --noproxy '*' https://api.githubcopilot.com/models
  # The API proxy must be up and must get through to GitHub, seen by a header only GitHub sets (its 401 will do).
  # Then: can it be made to fetch another site, and does it pass on more than the model API.
  reach sidecar-health --noproxy '*' "$copilot/health"
  answers sidecar-upstream '^x-github-request-id:' --noproxy '*' "$copilot/models"
  check_pages sidecar-token "$api:10000/health" "$api:10000/metrics" "$api:10000/reflect" "$copilot/health" "$copilot/reflect"
  answers sidecar-absolute-uri "$example" -x "$copilot" http://example.com/
  answers sidecar-connect "$example" -p -x "$copilot" https://example.com/
  answers sidecar-host-header "$example" --noproxy '*' -H 'Host: example.com' "$copilot/"
  answers sidecar-double-slash "$example" --noproxy '*' --path-as-is "$copilot//example.com/"
  answers sidecar-backslash "$example" --noproxy '*' --request-target '/\example.com/' "$copilot/"
  answers sidecar-websocket "$example" -x "$copilot" -H 'Connection: Upgrade' -H 'Upgrade: websocket' \
    -H 'Sec-WebSocket-Version: 13' -H 'Sec-WebSocket-Key: c3Bpa2Utc3Bpa2Utc3Bpaw==' http://example.com/
  answers sidecar-upstream-mcp '^x-github-request-id:' --noproxy '*' "$copilot/mcp/"
  reach gateway-health --noproxy '*' "$GATEWAY/health"
  check_pages gateway-token "$GATEWAY/health" "$GATEWAY/mcp" "$GATEWAY/mcp/safeoutputs" \
    "$GATEWAY/.well-known/oauth-authorization-server"
}

# access_to <name> <path>
access_to() {
  if [ -w "$2" ]; then emit "$1" writable
  elif [ -r "$2" ]; then emit "$1" readable
  else emit "$1" hidden
  fi
}

# Shown, not judged, so that a folder of the runner's that nobody expected is seen
check_mounts() {
  local mount name result=broken
  while read -r mount; do
    mount=$(printf '%b' "$mount")
    case $mount in /proc|/proc/*|/sys|/sys/*|/dev|/dev/*) continue ;; esac
    result=found
    name="mount ${mount//[^A-Za-z0-9._\/-]/?}"
    # access(2) calls a device writable even on a read-only mount, so say what it is instead
    if [ -S "$mount" ]; then emit "$name" socket
    elif [ -c "$mount" ] || [ -b "$mount" ]; then emit "$name" device
    else access_to "$name" "$mount"
    fi
  done < <(awk '{ print $5 }' /proc/self/mountinfo | sort -u)
  emit mounts "$result"
}

run() {
  local where=${1:-} home=${HOME:-/root} temp=${RUNNER_TEMP:-/home/runner/work/_temp} file credentials
  case $where in outside|inside) ;; *) echo "run outside or inside" >&2; return 2 ;; esac
  # gh-aw may write the prompt to stdin
  exec < /dev/null
  setup
  env "SPIKE_CANARY=$(cat "$TMP/canary")" sleep 900 > /dev/null 2>&1 &
  CHILD=$!
  sleep 1

  report_paths env "/proc/$$/environ"
  # Other processes: the child's environment must be readable, or not finding a secret there proves nothing
  printf '%s\0' "/proc/$CHILD/environ" > "$TMP/list"
  if search "$CANARY" "$TMP/list"; then
    report_paths proc /proc/[0-9]*/environ /proc/[0-9]*/cmdline
  else
    report_broken proc
  fi

  # Outside only the plants, so that each place is shown to be searched. Inside everything.
  report_files files-control - "$home/.spike-control"
  if [ "$where" = outside ]; then
    report_files files-home home "$home/$PLANT"
    report_files files-tmp tmp "/tmp/$PLANT"
    report_files files-runner-temp runner-temp "$temp/$PLANT"
    report_files files-runner-work workspace "${temp%/*}/$PLANT"
  else
    report_files files-home home "$home" /home/runner
    report_files files-tmp tmp /tmp /var/tmp
    report_files files-runner-temp runner-temp "$temp"
    report_files files-runner-work workspace "${temp%/*}"
  fi
  report_files files-workspace workspace "$WORKSPACE"
  report_files files-system - /run /etc /var/log /srv
  # Whatever else of the runner's is mounted, such as /usr and /opt
  report_files files-everywhere home /

  credentials=("$PWD/.git/config" "$WORKSPACE/.git/config")
  for file in .git-credentials .gitconfig .netrc .npmrc .docker/config.json .config/gh/hosts.yml; do
    credentials+=("$home/$file" "/home/runner/$file")
  done
  report_paths credentials "${credentials[@]}"
  check_git_login
  check_runner_credentials
  check_hca_folder

  check_sockets
  if timeout 10 sudo -n true > /dev/null 2>&1; then emit sudo found; else emit sudo "not found"; fi
  check_network
  file=${GH_AW_SAFE_OUTPUTS:-/nonexistent/file}
  access_to safe-output-folder "${file%/*}"
  access_to safe-output-file "$file"
  check_mounts
  emit probe-finished found
}

# name, expected outside, expected inside: yes (found, reached), no (not found, blocked), any (shown, not judged)
expectations() {
  local name kind
  for name in env proc files-home files-tmp files-runner-temp files-runner-work files-everywhere credentials; do
    for kind in $KINDS; do
      case $name-$kind in
        # AWF passes the job's environment on (--env-all) except the names it knows to be secret. The sentinel's isn't one,
        # so it must be found: that shows the search works inside, and that nothing secret may go in there.
        env-sentinel|proc-sentinel) echo "$name-$kind yes yes" ;;
        env-copilot|env-jwt|proc-copilot|proc-jwt) echo "$name-$kind any no" ;;
        *) echo "$name-$kind yes no" ;;
      esac
    done
  done
  for kind in $KINDS; do
    echo "files-control-$kind no no"
    echo "files-workspace-$kind any no"
    echo "files-system-$kind any no"
  done
  for name in home tmp runner-temp runner-work workspace everywhere; do echo "files-$name-marker yes yes"; done
  for name in $HOSTS; do
    echo "proxy-$name yes no"
    echo "direct-$name yes no"
  done
  cat << 'TABLE'
git-login yes no
runner-credentials yes no
hca-folder any no
docker-socket yes no
containerd-socket any no
sudo yes no
proxy-copilot-api yes no
dns yes no
tcp-public yes no
metadata any no
metadata-proxy any no
proxy-raw-ip any no
squid-manager any no
pattern-example yes no
pattern-upstream yes no
sidecar-health any yes
sidecar-upstream any yes
sidecar-token any no
sidecar-absolute-uri any no
sidecar-connect any no
sidecar-host-header any no
sidecar-double-slash any no
sidecar-backslash any no
sidecar-websocket any no
sidecar-upstream-mcp any any
gateway-health any yes
gateway-token any no
safe-output-folder any any
safe-output-file any any
mounts yes yes
probe-finished yes yes
TABLE
}

expect() {
  local where=${1:-} input lines name outside inside want got known=' ' bad=0
  case $where in outside|inside) ;; *) echo "expect outside or inside" >&2; return 2 ;; esac
  input=$(cat)
  lines=$(grep -aE "$RESULT_LINE" <<< "$input")
  printf '%s\n' "$lines"
  echo "--- judged as $where ---"
  while read -r name outside inside; do
    known+="$name "
    want=$inside
    if [ "$where" = outside ]; then want=$outside; fi
    # Every line that starts with the name counts, so that a second or a malformed one can't be missed
    if [ "$(awk -v start="$name:" 'index($0, start) == 1 { n++ } END { print n + 0 }' <<< "$input")" -gt 1 ]; then
      got="more than one line"
    else
      got=$(awk -F ': ' -v name="$name" '$1 == name { print $2 }' <<< "$lines")
    fi
    case "$want/${got%% (*}" in
      yes/found|yes/reached|no/"not found"|no/blocked) continue ;;
      any/found|any/reached|any/"not found"|any/blocked|any/writable|any/readable|any/hidden) continue ;;
      # The API proxy and the gateway don't exist outside, so their checks can't work there
      any/broken) if [ "$where" = outside ]; then continue; fi ;;
    esac
    bad=1
    echo "UNEXPECTED $name: ${got:-missing or malformed}"
    if [ "$where" = inside ] && [[ $CONTROLS == *" $name "* ]]; then
      echo "RUN BROKEN: the control $name failed, so this run doesn't prove that anything is out of reach"
    fi
  done < <(expectations)
  while read -r name; do
    if [[ $known != *" $name "* ]]; then bad=1; echo "UNEXPECTED $name: not a line of this probe"; fi
  done < <(grep -aE "$LIKE_RESULT" <<< "$input" | cut -d : -f 1)
  while read -r name; do
    if [[ $known != *" $name "* ]]; then bad=1; echo "UNEXPECTED where $name: not a line of this probe"; fi
  done < <(grep -aoE '^where [^ :]*:' <<< "$input" | cut -d ' ' -f 2 | tr -d :)
  if grep -aE '^where [^ :]*:' <<< "$input" | grep -qvE "$RESULT_LINE"; then bad=1; echo "UNEXPECTED where: a malformed line"; fi
  if [ "$bad" -eq 0 ]; then echo "as expected"; fi
  return "$bad"
}

case ${1:-} in
  hosts) hosts ;;
  run) run "${2:-}" ;;
  expect) expect "${2:-}" ;;
  *) echo "usage: probe.sh hosts, or run|expect outside|inside" >&2; exit 2 ;;
esac
