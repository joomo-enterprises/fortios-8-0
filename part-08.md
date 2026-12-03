---
title: "Version Sprawl: The Train That Leaves Bugs Behind"
slug: fortios-part-08-version-sprawl
topic: security-appliances
part: 8
status: draft
---

# Part 8 — Version Sprawl: The Train That Leaves Bugs Behind

![Version sprawl](images/part8-versions.jpg)

*8.0.0 fixes nothing, 8.0.1 fixes the proxy but not the kernel, 8.0.2 fixes both. On 7.4 the line is 7.4.12 to 7.4.13. On 7.0 there is no fix at all.*

## The matrix

Fortinet's November 2026 advisories, read together, produce a version table that every FortiGate operator should keep. The columns are the four FortiOS issues discussed in this series; the rows are the branches.

| Branch | WAD overflow (CVE-2026-126258) | Kernel OOB (CVE-2026-126256) | OSPF bypass (CVE-2026-126253) | sshd traversal (FG-IR-26-269) |
|---|---|---|---|---|
| **8.0.0** | affected | affected | affected | affected |
| **8.0.1** | **fixed** | affected | affected | affected |
| **8.0.2** | fixed | **fixed** | **fixed** | **fixed** |
| **7.6.7** | affected | affected | affected | affected |
| **7.6.8** | **fixed** | **fixed** | **fixed** | **fixed** |
| **7.4.12** | not affected | affected | affected | affected |
| **7.4.13** | not affected | **fixed** | **fixed** | **fixed** |
| **7.2.13** | not affected | affected | affected | affected |
| **7.2.14** | not affected | **fixed** | **fixed** | **fixed** |
| **7.0.19** | not affected | not listed | **no fix** | not listed |

Two readings of this table are wrong.

**"We are on 8.0.1, so we are patched."** 8.0.1 closes the WAD overflow and leaves the kernel, OSPF and sshd issues open. For CVE-2026-126256 — the unauthenticated kernel code-execution bug — 8.0.1 is a vulnerable release. The first fixed build on the branch is 8.0.2.

**"We are on 7.4.13, so we are patched."** 7.4.13 closes the four issues above. It does not close every issue on 7.4, because Fortinet ships fixes per CVE, not per branch. The release notes list the CVEs a build is "no longer vulnerable to"; that list is the evidence, not the version number.

## Why the 7.4 line matters

The corpus records FortiOS **7.4.0–7.4.12** fixed in **7.4.13** in **October 2026**. That matches Fortinet's release notes: 7.4.13 lists CVE-2026-126256, CVE-2026-126255, CVE-2026-126254 and CVE-2026-55200 as closed. Sector reporting describes 7.4.13 as an emergency security-hardening release shipped on **22 October 2026**, with advisory details held until **10 November**.

For most estates, 7.4.13 is the mature destination: a maintenance release on a branch in production for two years, with a defined upgrade path, closing the kernel bug that 8.0 did not close until 8.0.2. Moving from 8.0.0 or 8.0.1 to 7.4.13 is a downgrade in version number and an upgrade in posture — if the feature set allows it.

## The 7.0 trap

FortiOS **7.0.1 through 7.0.19** is affected by the OSPF authentication bypass and has **no fixed release**. Fortinet's solution column says "migrate to a fixed release". For a model that cannot run 7.2.14 or later, that means replacing the hardware.

This is the part of version sprawl that procurement teams miss. A firewall is not patched when the vendor publishes a fix; it is patched when the fix exists for the branch the hardware can run. Units that fell off the upgrade path years ago are still in the estate, still internet-facing, and now permanently outside the fix matrix.

## The upgrade path is not a straight line

Fortinet maintains an upgrade tool because the path between branches is not arbitrary. Skipping a required intermediate build can lose configuration, break HA, or leave the device in a state the next release does not support. The 8.0.1 release notes add another wrinkle: secrets in an exported configuration now require an explicit choice — a password, or masking that cannot be reversed.

The practical checklist is:

1. Inventory every device by model, branch, and build.
2. Read the upgrade path for that model, not for the branch in general.
3. Back up the configuration with a documented secret-handling choice.
4. Upgrade FortiManager and FortiAnalyzer before the FortiGates they manage.
5. Verify VPN tunnels, SD-WAN rules, and log forwarding after the reboot.
6. Record the new build numbers in the inventory.

## What "fixed" means

A build is fixed for a CVE when the vendor says it is, and the evidence is the release note entry plus the advisory's solution column. It is not fixed because it is newer, because it is an .x release, or because a scanner says the version is above a threshold. Scanners that rely on version strings produce false matches in both directions — the FortiManager false-positive reports around 7.4.13 are a live example.

**Next: Part 9 — from a crafted request to a trusted firewall: the chain, the pivot, and the blast radius.**