---
title: "The Smaller Failures That Point at the Big One"
slug: fortios-part-06-the-smaller-failures
topic: security-appliances
part: 6
status: draft
---

# Part 6 — The Smaller Failures That Point at the Big One

![The smaller failures](images/part6-edges.jpg)

*Before the WAD overflow, the same November batch carried an sshd path traversal, an OSPF authentication bypass and a kernel out-of-bounds write. "Smaller" describes the conditions, not the consequences.*

## One batch, four entry points

Fortinet published the November 2026 advisories on **10 November**, about three weeks after shipping fixed firmware. The FortiOS items in that batch are worth reading together, because they show how many different doors lead into the same appliance.

**FG-IR-26-269 — path traversal in sshd (CWE-24).** A crafted credential can bypass authentication in the SSH daemon. FortiOS **8.0.0 through 8.0.1** are affected; the fix is **8.0.2**. The advisory adds a condition: the product is impacted only if GPC OS Login is enabled. That condition reduces the population, but it does not make the bug small. Authentication bypass on the management path is the class of bug that removes every other control at once.

**FG-IR-26-267 — OSPF authentication bypass (CWE-305), CVE-2026-126253.** An unauthenticated attacker can broadcast link-state advertisements with a specially crafted request. FortiOS **8.0.0–8.0.1** are affected, fixed in **8.0.2**; 7.6, 7.4 and 7.2 have their own fixed builds; **7.0.1–7.0.19 has no fix** and must migrate. Sector reporting scores it **9.3** and notes the vector is adjacent network, so the attacker needs a foothold on a connected segment. On a firewall running OSPF, injecting LSAs is injecting routes.

**FG-IR-26-270 — kernel out-of-bounds read/write (CWE-125/CWE-787), CVE-2026-126256.** This is the one that keeps 8.0.1 exposed. An unauthenticated attacker can send crafted packets that lead to arbitrary code execution or command execution. FortiOS **8.0.0–8.0.1** are affected, fixed in **8.0.2**. The same advisory covers 7.6.0–7.6.7, 7.4.0–7.4.12 and 7.2.0–7.2.13, with fixes in 7.6.8, 7.4.13 and 7.2.14. Fortinet lists a virtual patch and two workarounds: disable the DCE-RPC session helper (or block TCP/135), and disable SSL-VPN.

**The WAD overflow** is Part 7's subject. It affects 8.0.0 and is fixed in 8.0.1, which is why the same branch is simultaneously "fixed" and "still exposed" depending on which advisory you read.

## The wider batch

Sector reporting in November 2026 described multiple vulnerabilities across Fortinet platforms — **FortiOS, FortiManager, FortiAnalyzer and FortiSandbox** — covering **SQL injection, path traversal, authentication bypass and command injection** in public-facing applications. Those four labels are documented as categories. The individual CVE-to-mechanism mapping behind each label was not retrieved for this series, so it is not asserted here.

The fleet manager matters as much as the firewall. **CVE-2026-126261** (FG-IR-26-275) is an authorisation flaw in FGFM, the protocol FortiGates use to talk to FortiManager. Reporting scores it **9.0**, network-reachable and pre-authentication, with fixes in FortiManager 7.2.9, 7.4.6, 7.6.8 and 8.0.1. Sector reporting also describes a dmserver flaw, **CVE-2026-126229** (FG-IR-26-244), scored **9.1**; it needs an authenticated administrator but crosses VDOM boundaries.

## Why "smaller" is the wrong word

Each of these has a condition that narrows it: GPC OS Login must be on; the attacker must be adjacent to the OSPF segment; the kernel bug needs a crafted packet that survives the path to the vulnerable parser. Conditions are what make a bug operationally manageable. They are not what make it unimportant.

The pattern is the point:

- **The management plane is a target.** sshd and the GUI are reachable from the management network, which is often less monitored than the data path.
- **The routing plane is a target.** OSPF is trust-by-neighbour, and a firewall that speaks it is a router with a security policy attached.
- **The kernel is a target.** A packet-level out-of-bounds write does not care which daemon owns the socket.
- **The fleet manager is a target.** One FortiManager compromise is a policy push to every managed FortiGate.

## The common thread

None of these is a configuration mistake. They are defects in code that parses input from the network, on a device whose job is to parse input from the network. The WAD overflow is the cleanest example — a fixed-size stack buffer, an unauthenticated request, a documented crash — and that is why it gets the next part.

**Next: Part 7 — the first and most fundamental flaw: a fixed stack buffer in the WAD proxy, and the kernel bug behind it.**