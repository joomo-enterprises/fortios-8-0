# Upgrade matrix — fixed builds per branch

**Label: VENDOR FIX where a build exists; NO FIX where it does not.** Verified
against Fortinet PSIRT advisories and release notes on **2026-12-04**.

## The matrix

| Branch | WAD overflow<br>CVE-2026-126258 | Kernel OOB<br>CVE-2026-126256 | OSPF bypass<br>CVE-2026-126253 | sshd traversal<br>FG-IR-26-269 | Fixed build |
|---|---|---|---|---|---|
| **8.0.0** | affected | affected | affected | affected | **8.0.2** |
| **8.0.1** | fixed | affected | affected | affected | **8.0.2** |
| **8.0.2** | fixed | fixed | fixed | fixed | current |
| **7.6.0–7.6.7** | 7.6.7 affected | affected | affected | affected | **7.6.8** |
| **7.6.8** | fixed | fixed | fixed | fixed | current |
| **7.4.0–7.4.12** | not affected | affected | affected | affected | **7.4.13** |
| **7.4.13** | not affected | fixed | fixed | fixed | current |
| **7.2.0–7.2.13** | not affected | affected | affected | affected | **7.2.14** |
| **7.2.14** | not affected | fixed | fixed | fixed | current |
| **7.0.1–7.0.19** | not affected | not listed | **affected, no fix** | not listed | **none — migrate** |

## How to read it

- **8.0.0 is the worst position.** It carries both the WAD overflow and the
  kernel bug, plus the OSPF and sshd issues.
- **8.0.1 is not patched.** It fixes the WAD overflow and leaves the
  unauthenticated kernel code-execution bug open. The first fixed 8.0 build is
  8.0.2.
- **7.4.13 is the mature destination for most estates.** It closes the kernel,
  OSPF and sshd issues and was never affected by the WAD overflow. It shipped
  on 22 October 2026 as a security-hardening release; the advisories followed on
  10 November.
- **7.0 has no fix for the OSPF flaw.** Fortinet's solution is "migrate to a
  fixed release". If the model cannot run 7.2.14 or later, the complete
  remediation is replacement.
- **A fixed version is per-CVE, not per-branch.** Each build's release notes
  list the CVEs it is "no longer vulnerable to". That list is the evidence.

## Upgrade path

1. Record the model, branch, build, and enabled roles for every device.
2. Use Fortinet's upgrade tool for the model's required intermediate builds.
3. Back up the configuration. In 8.0.1 the export commands changed: secrets
   require an explicit choice — a password, or masking that cannot be reversed.
4. Upgrade FortiManager and FortiAnalyzer before the FortiGates they manage.
5. Upgrade the most exposed devices first: internet-facing, proxy/ZTNA/VPN
   enabled, 8.0.0 or 8.0.1.
6. After reboot, verify VPN tunnels, SD-WAN rules, proxy policies, log
   forwarding, and HA state.
7. Update the inventory with the new build numbers.

## Downgrade and feature caveats

- Moving from 8.0.x to 7.4.13 is a version downgrade. FortiOS does not support
  arbitrary downgrades; check the release notes and the upgrade tool. If the
  configuration depends on 8.0-only features, 8.0.2 is the path.
- 2 GB RAM models no longer support most proxy-related features in 7.4.13 and
  8.0.1. If the device relied on the explicit proxy, confirm the model and
  release support the feature before upgrading.
- HA pairs should be upgraded in the supported order; do not assume a mixed
  build is safe.

## What "no fix" means operationally

For a 7.0 device affected by the OSPF bypass:

- disable OSPF if it is not required;
- restrict OSPF adjacencies to trusted segments (the vector is adjacent
  network, not internet);
- monitor for unexpected LSA churn;
- plan migration or replacement, because no firmware will close it.

Mitigations reduce the window. They do not change the fact that the branch is
outside the fix matrix.