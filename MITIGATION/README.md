# FortiOS 8.0 — mitigation bundle

**There is no OwlMan code patch in this folder.** FortiOS is closed source; there
is no diff, no upstream commit, and no build to reproduce. This bundle is a set
of operator controls for the vulnerabilities described in the ten-part series.

Read the scope labels before applying anything:

| Label | Meaning |
|---|---|
| **VENDOR FIX** | Fortinet ships a fixed build for the affected branch. The fix is the remediation; the mitigation is temporary cover. |
| **MITIGATION** | A configuration or detection control that reduces exposure. It does not remove the defect. |
| **NO FIX** | No fixed build exists for that branch (7.0 for the OSPF flaw). Mitigations are the whole plan; plan replacement. |
| **HEURISTIC** | Detection content that looks for the shape of an attack, not a specific CVE. Expect false positives and false negatives. |

## What is covered

| File | Purpose | Label |
|---|---|---|
| `01-management-plane.md` | Remove internet exposure from GUI/SSH, trust hosts, MFA, management VDOM | MITIGATION |
| `02-wad-ztna-exposure.md` | Disable or restrict WAD proxy, ZTNA access proxy, SSL-VPN, SOCKS/Kerberos, DCE-RPC helper | MITIGATION |
| `03-upgrade-matrix.md` | Per-branch fixed builds and the 7.0 no-fix trap | VENDOR FIX / NO FIX |
| `04-detection.md` | Crash telemetry, config-change signals, log queries, correlation | HEURISTIC |
| `05-fortios-hardening.conf` | Copy-paste CLI fragments with placeholders | MITIGATION |
| `06-audit-readonly.sh` | Read-only fleet audit over SSH; emits CSV | MITIGATION |
| `07-suricata.rules` | Example network heuristics for proxy-port abuse | HEURISTIC |
| `08-verification-checklist.md` | Post-change checks and evidence to keep | MITIGATION |

## What is not covered

- **No exploitation.** No PoC, no payload, no exploit chain is included.
- **No guarantee.** A configuration change can break a production policy. Test
  in a lab or a maintenance window, and keep a configuration backup.
- **No vendor statement.** Where the series says "inferred", this bundle does
  not upgrade it to fact. The advisory text says what it says.
- **No 7.0 fix.** For CVE-2026-126253 on 7.0.1–7.0.19, there is no fixed build.
  The only complete remediation is migration or replacement.

## Verified facts used

Checked against Fortinet PSIRT and release notes on **2026-12-04**:

- **CVE-2026-126258** (FG-IR-26-272): WAD stack buffer overflow, CWE-121,
  CVSS 7.5; 8.0.0 → 8.0.1; 7.6.7 → 7.6.8; 7.4/7.2 not affected.
- **CVE-2026-126256** (FG-IR-26-270): kernel OOB read/write, CWE-125/CWE-787,
  unauthenticated code execution; 8.0.0–8.0.1 → 8.0.2; 7.6.0–7.6.7 → 7.6.8;
  7.4.0–7.4.12 → 7.4.13; 7.2.0–7.2.13 → 7.2.14. Documented workarounds:
  disable DCE-RPC session helper / block TCP 135, disable SSL-VPN.
- **CVE-2026-126253** (FG-IR-26-267): OSPF auth bypass, CWE-305; 8.0.0–8.0.1
  → 8.0.2; 7.0.1–7.0.19 **no fix**.
- **FG-IR-26-269**: sshd path traversal, CWE-24, auth bypass; 8.0.0–8.0.1 →
  8.0.2; only when GPC OS Login is enabled.
- **FG-IR-26-161**: WAD explicit-proxy RCE under Kerberos + SOCKS; 7.6.1–7.6.6
  → 7.6.7; 8.0 not affected. Included because it proves the WAD bug class can
  reach code execution.

## Order of operations

1. Inventory builds and enabled roles (`06-audit-readonly.sh`).
2. Close management-plane exposure (`01`, `05`).
3. Remove unused proxy/ZTNA/SSL-VPN listeners (`02`, `05`).
4. Upgrade to a vendor-fixed build (`03`).
5. Turn on detection and baseline it (`04`, `07`).
6. Verify and record (`08`).