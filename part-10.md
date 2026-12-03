---
title: "The Way Out: Patch the Train, Shrink the Surface"
slug: fortios-part-10-the-way-out
topic: security-appliances
part: 10
status: draft
---

# Part 10 — The Way Out: Patch the Train, Shrink the Surface

![The way out](images/part10-fix.jpg)

*There is no OwlMan patch for closed-source firmware. There are vendor fixes for the versions that have them, and a hardening ladder for the ones that do not.*

## The ladder

| Rung | Action | What it buys |
|---|---|---|
| 1 | **Move to a fixed build** — 8.0.2+, 7.6.8+, 7.4.13+, 7.2.14+ | Closes the CVEs those builds list |
| 2 | **Get off 8.0.0 and 8.0.1** | Removes the WAD overflow (8.0.0) and the kernel bug (8.0.1) |
| 3 | **Disable unused daemons** — proxy, ZTNA, SSL-VPN, SOCKS | Removes the entry points entirely |
| 4 | **Segment and MFA the management plane** | Makes an auth bypass harder to reach and less useful |
| 5 | **Detect crashes and config changes** | Shortens dwell time when prevention fails |
| 6 | **Inventory every device by build** | You cannot fix what you cannot enumerate |

Rung 3 is the highest-value action that costs nothing. The WAD overflow exists only where a WAD listener is reachable, and the kernel bug's workarounds are also surface reductions: no DCE-RPC helper, no TCP/135 policy, no SSL-VPN.

## Rung 1: the upgrade matrix

| Branch | Vulnerable builds | Fixed build | Note |
|---|---|---|---|
| 8.0 | 8.0.0, 8.0.1 | **8.0.2** | 8.0.1 fixes WAD only |
| 7.6 | 7.6.0–7.6.7 | **7.6.8** | includes the WAD overflow on 7.6.7 |
| 7.4 | 7.4.0–7.4.12 | **7.4.13** | October 2026 hardening release |
| 7.2 | 7.2.0–7.2.13 | **7.2.14** | older branch, same batch |
| 7.0 | 7.0.1–7.0.19 (OSPF) | **none** | migrate or replace |

Use Fortinet's upgrade tool for the path, not the table alone. Back up with an explicit secret-handling choice; 8.0.1 changed the export commands, and a backup you cannot restore is not a backup.

## Rung 3: turn off what you do not use

If nobody configures a browser to use the FortiGate as a proxy, the listener should not exist:

```
config web-proxy explicit
    set status disable
end
```

Then remove `explicit-web-proxy` from each interface that offered it.

ZTNA is the same decision. If the access proxy is not in use, remove the `config firewall access-proxy` entries and the policies that reference them. If it is in use, restrict the published VIP to known source ranges and monitor it like the VPN.

SSL-VPN is legacy in many estates that have moved to ZTNA or an SD-WAN overlay. Where it is unused:

```
config vpn ssl settings
    set status disable
end
```

For the kernel advisory's workaround, remove the DCE-RPC session helper and make sure no policy permits TCP/135. Fortinet also lists disabling SSL-VPN. These are compensating controls, not fixes; they belong in the same change window as the upgrade, not instead of it.

## Rung 4: management plane

The GUI and SSH should never be reachable from the internet. Bind administrative access to a dedicated interface or management VDOM, restrict it with trust hosts, and require MFA:

```
config system admin
    edit "admin"
        set trusthost1 10.20.30.0 255.255.255.0
        set two-factor enable
    next
end
```

Remove `http` and `telnet` from every `allowaccess` list, and put FortiManager's FGFM reachability behind an address group of known FortiGates. An authentication bypass is only useful if the attacker can reach the authentication endpoint.

## Rung 5: detection

Watch WAD crashes, new admin/VPN/policy state, and OSPF churn. Detection content and a read-only audit script live in `MITIGATION/`.

## What this bundle is, and is not

FortiOS is closed source: there is no OwlMan code patch, no diff, and no upstream commit. `MITIGATION/` is hardening configuration, an upgrade matrix, detection content, and an audit script, each labelled with what it covers.

Where a vendor fix exists — 8.0.2, 7.6.8, 7.4.13, 7.2.14 — the fix is the remediation. Where it does not — 7.0 for the OSPF flaw, and any model that cannot reach a fixed branch — the mitigations are the whole plan, and the honest recommendation is to replace the hardware.

## The bottom line

The 8.0 branch shipped with an unauthenticated kernel code-execution bug that survived its first maintenance release. Treat a .0 firewall as a project, not a purchase. Patch to a build the vendor names. Turn off the daemons nobody uses. Put the management plane somewhere the internet cannot reach. Then check that the device you think you have is the device that is actually running.

**Next: the corpus queue continues — see the series index for what follows.**