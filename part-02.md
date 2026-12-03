---
title: "Eight Million Boxes, One Shared Codebase"
slug: fortios-part-02-eight-million-boxes
topic: security-appliances
part: 2
status: draft
---

# Part 2 — Eight Million Boxes, One Shared Codebase

![Eight million boxes](images/part2-userbase.jpg)

*Fortinet claims 8.4 million cumulative FortiGate units and more than a third of all firewall shipments. That install base is the amplifier for every firmware defect on the branch.*

## The numbers

Fortinet's own marketing gives the figure plainly: **over 8.4 million cumulative FortiGate units shipped, representing over one-third of all firewall shipments**. Third-party research cited in the channel press goes further, putting Fortinet at just over **50% of the global firewall market by units shipped** (650 Group, Q3 2025). The company also claims more than a million customers, from single-office appliances to carriers.

The two measures are not the same. Revenue share favours Palo Alto Networks and Cisco in large enterprise; unit share favours Fortinet because it sells a very large number of small, cheap boxes. For a vulnerability series, unit share is the number that matters. Every unit is a management interface, a firmware updater, and usually at least one internet-facing daemon.

## Where the boxes are

The install base is unusually broad:

- **Small and branch offices** — a desktop appliance doing firewall, Wi-Fi control, and site-to-site VPN for a handful of staff.
- **Mid-market campuses** — an HA pair at the perimeter, SD-WAN to branches, SSL-VPN for remote staff.
- **Large enterprise** — chassis-class FortiGates at the data-centre edge, managed through FortiManager, logging to FortiAnalyzer.
- **Managed service providers** — hundreds of tenants on one management plane, which is exactly the consolidation Fortinet sells.
- **Operational technology** — ruggedised models in plants and remote sites, often with no regular patch window.

That spread is the commercial achievement. It is also the reason a single C code path in a proxy daemon is reachable from an enormous number of networks at once.

## The version problem that follows

A large install base is only dangerous when it is also a *heterogeneous* install base. FortiOS supports branches from 6.0 through 8.0, and each branch has its own maintenance releases. An estate assembled over a decade looks like this:

| Branch | Typical state in late 2026 | Why it is still there |
|---|---|---|
| 6.4 | end of support | hardware too old to move |
| 7.0 | 7.0.19, no OSPF fix | model cannot run 7.2 |
| 7.2 | 7.2.13 → 7.2.14 | mid-life, scheduled upgrade |
| 7.4 | 7.4.12 → 7.4.13 | the mature branch |
| 7.6 | 7.6.7 → 7.6.8 | recent, widely deployed |
| 8.0 | 8.0.0, 8.0.1, 8.0.2 | new train, early adopters |

Most estates cannot answer "which of my devices are on 8.0.0 or 8.0.1?" in minutes. They can answer "which model is at which site", because that is how the purchase was recorded. Firmware is tracked in a spreadsheet, if at all.

## Why 8.0 is different

A new major branch is not just a version number. It is a new codebase snapshot with new features, new default values, and a new attack surface that has had less production exposure and less adversarial attention than the branch it replaces.

FortiOS 8.0 arrived with a redesigned configuration-export model, changes to proxy support on low-memory models, and the usual feature expansion. It also arrived with a batch of security advisories that Fortinet published on **10 November 2026** — after shipping fixed firmware in late October. The advisory set covers the kernel, the OSPF daemon, the sshd path, and the WAD proxy. A .0 release on a perimeter appliance is a deliberate risk choice, and the first two maintenance releases are where that choice gets tested.

## The honest caveat

Fortinet has not published an installed-base breakdown by branch. Nobody outside the company knows how many of those 8.4 million units run 8.0.0 or 8.0.1 today. The corpus's framing — a widely shipped firewall on a young train — is directionally right, but the specific population at risk is **unverified**.

What is verified is the shape of the exposure: a device that is internet-facing by design, managed through a web application, running a proxy and VPN stack in C, on a branch whose first two releases each carried an unauthenticated code-execution issue. The next part looks at why so much functionality lives on that one box.

**Next: Part 3 — one appliance, every job at the edge: firewall, proxy, VPN, SD-WAN, wireless, and the security stack in one operating system.**