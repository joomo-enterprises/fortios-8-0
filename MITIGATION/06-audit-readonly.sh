#!/usr/bin/env bash
# 06-audit-readonly.sh — read-only FortiOS exposure audit
#
# Label: MITIGATION. This script changes nothing. It runs `get` and `show`
# commands over SSH and writes a CSV summary.
#
# Requirements:
#   - bash, ssh, awk
#   - SSH key access to each device, or an ssh_config entry per host
#   - an inventory file with one host per line (user@host or an ssh alias)
#
# Usage:
#   ./06-audit-readonly.sh hosts.txt > fortios-audit.csv
#
# The inventory file may contain comments (#) and blank lines.
#
# Safety:
#   - BatchMode=yes prevents a password prompt from hanging the loop.
#   - ConnectTimeout keeps an unreachable device from stalling the run.
#   - `show system admin` is filtered to names, trust hosts and MFA so that
#     encrypted password material is not written to the CSV.
#   - The script does not call `execute`, `diagnose debug enable`, or any
#     configuration command.

set -u

INVENTORY="${1:-}"
if [[ -z "$INVENTORY" || ! -r "$INVENTORY" ]]; then
    echo "usage: $0 <inventory-file>" >&2
    echo "inventory: one user@host or ssh-alias per line" >&2
    exit 2
fi

SSH_OPTS=(-o BatchMode=yes -o ConnectTimeout=8 -o StrictHostKeyChecking=accept-new)

csv_escape() {
    local s="${1//\"/\"\"}"
    printf '"%s"' "$s"
}

# Collect a device's fields with one SSH session.
audit_host() {
    local host="$1"
    ssh "${SSH_OPTS[@]}" "$host" '
        echo "===VERSION==="
        get system status 2>/dev/null | grep -E "^(Version|Branch point|Build|Serial-Number|Model name)" || true
        echo "===INTERFACES==="
        show system interface 2>/dev/null | grep -E "^edit |set allowaccess|set explicit-web-proxy" || true
        echo "===ADMINS==="
        show system admin 2>/dev/null | grep -E "^edit |set trusthost|set two-factor" || true
        echo "===PROXY==="
        show web-proxy explicit 2>/dev/null | grep -E "set status|set socks|set http-incoming-port" || true
        echo "===SSLVPN==="
        show vpn ssl settings 2>/dev/null | grep -E "set status" || true
        echo "===ZTNA==="
        show firewall access-proxy 2>/dev/null | grep -c "^edit " || true
        echo "===DCE135==="
        show system session-helper 2>/dev/null | grep -E "set port 135" | wc -l || true
        echo "===END==="
    ' 2>/dev/null
}

printf '%s\n' \
    "host,version,model,serial,http_or_telnet_interfaces,proxy_enabled,proxy_socks,sslvpn_status,ztna_objects,dce_rpc_135_helpers,admin_mfa_disabled"

while IFS= read -r raw; do
    host="$(printf '%s' "$raw" | sed 's/[[:space:]]*$//')"
    [[ -z "$host" || "$host" == \#* ]] && continue

    block="$(audit_host "$host")"
    if [[ -z "$block" ]]; then
        printf '%s,%s\n' "$(csv_escape "$host")" "$(csv_escape "UNREACHABLE")"
        continue
    fi

    version="$(printf '%s\n' "$block" | awk '/^===VERSION===/{f=1;next}/^===INTERFACES===/{f=0}f' | tr '\n' ' ' | sed 's/  */ /g')"
    model="$(printf '%s\n' "$version" | grep -oE 'Model name: [^ ]+' | head -1 | cut -d' ' -f3)"
    serial="$(printf '%s\n' "$version" | grep -oE 'Serial-Number: [^ ]+' | head -1 | cut -d' ' -f2)"
    version_short="$(printf '%s\n' "$version" | grep -oE 'v[0-9]+\.[0-9]+\.[0-9]+' | head -1)"

    plaintext="$(printf '%s\n' "$block" | awk '/^===INTERFACES===/{f=1;next}/^===ADMINS===/{f=0}f' | grep -E 'set allowaccess.*(http|telnet)' | wc -l | tr -d ' ')"
    proxy_enabled="$(printf '%s\n' "$block" | awk '/^===PROXY===/{f=1;next}/^===SSLVPN===/{f=0}f' | grep -E 'set status enable' | wc -l | tr -d ' ')"
    proxy_socks="$(printf '%s\n' "$block" | awk '/^===PROXY===/{f=1;next}/^===SSLVPN===/{f=0}f' | grep -E 'set socks enable' | wc -l | tr -d ' ')"
    sslvpn="$(printf '%s\n' "$block" | awk '/^===SSLVPN===/{f=1;next}/^===ZTNA===/{f=0}f' | grep -E 'set status' | head -1 | awk '{print $3}')"
    ztna="$(printf '%s\n' "$block" | awk '/^===ZTNA===/{f=1;next}/^===DCE135===/{f=0}f' | tr -dc '0-9')"
    dce="$(printf '%s\n' "$block" | awk '/^===DCE135===/{f=1;next}/^===END===/{f=0}f' | tr -dc '0-9')"
    mfa_disabled="$(printf '%s\n' "$block" | awk '/^===ADMINS===/{f=1;next}/^===PROXY===/{f=0}f' | grep -c 'set two-factor disable')"

    printf '%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s\n' \
        "$(csv_escape "$host")" \
        "$(csv_escape "${version_short:-unknown}")" \
        "$(csv_escape "${model:-unknown}")" \
        "$(csv_escape "${serial:-unknown}")" \
        "$(csv_escape "${plaintext:-0}")" \
        "$(csv_escape "${proxy_enabled:-0}")" \
        "$(csv_escape "${proxy_socks:-0}")" \
        "$(csv_escape "${sslvpn:-unknown}")" \
        "$(csv_escape "${ztna:-0}")" \
        "$(csv_escape "${dce:-0}")" \
        "$(csv_escape "${mfa_disabled:-0}")"
done < "$INVENTORY"