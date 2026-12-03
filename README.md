# FortiOS 8.0 — unpatched on a .0 train

Ten-part OwlMan disclosure series on Fortinet FortiOS 8.0: the firewall operating
system behind more than a third of all firewall shipments, the WAD proxy that
parses the web before authentication, and the release train that shipped with an
unauthenticated kernel code-execution bug.

- **Impact:** 7.46 — rank 4 of 26; product coverage C=1; uncovered 4.97;
  category SEC.
- **Corpus record:** multiple vulnerabilities including arbitrary code execution
  affecting **FortiOS 8.0.0–8.0.1**, unpatched on that train; FortiOS
  **7.4.0–7.4.12** fixed in **7.4.13** (October 2026).
- **Verified per-CVE (2026-12-04):**
  - **CVE-2026-126258** / FG-IR-26-272 — stack-based buffer overflow (CWE-121)
    in the WAD proxy; unauthenticated attacker with wad port access; affects
    8.0.0, fixed in **8.0.1**; CVSS 3.1 7.5; published 2026-11-10.
  - **CVE-2026-126256** / FG-IR-26-270 — kernel out-of-bounds read/write
    (CWE-125/CWE-787); unauthenticated code execution via crafted packets;
    affects **8.0.0–8.0.1**, fixed in **8.0.2**; also 7.6.7→7.6.8,
    7.4.12→7.4.13, 7.2.13→7.2.14.
  - **CVE-2026-126253** / FG-IR-26-267 — OSPF authentication bypass (CWE-305);
    8.0.0–8.0.1 → 8.0.2; 7.0.1–7.0.19 has **no fix**.
  - **FG-IR-26-269** — sshd path traversal (CWE-24), auth bypass; 8.0.0–8.0.1
    → 8.0.2; only when GPC OS Login is enabled.
- **Correction carried:** "8.0.0–8.0.1 unpatched" means the train carried open
  issues, **not** that no fix existed anywhere. 8.0.1 fixes the WAD overflow and
  still carries the kernel bug; 8.0.2 is the first build that closes both.
- **Patch status:** closed source. No OwlMan code patch and no vendor diff.
  `MITIGATION/` is hardening config, an upgrade matrix, detection content and a
  read-only audit script — deliverable only where a vendor fix does not exist.
- **Verified sources:** Fortinet PSIRT FG-IR-26-272 / -270 / -267 / -269 / -161,
  FortiOS 7.4.13 and 8.0.1/8.0.2 release notes, NVD/GHSA advisory data,
  Fortinet's 8.4 million-unit claim.

Series prefix **`fortios-part-`**; `security-appliances` already hosts the
NetScaler series, so the download item must carry `series: fortios-part-`.

## The series

| Part | Headline | Slug |
|---|---|---|
| 1 | The firewall everyone trusts, running a .0 train | `fortios-part-01-the-firewall-everyone-trusts` |
| 2 | Eight million boxes, one shared codebase | `fortios-part-02-eight-million-boxes` |
| 3 | One appliance, every job at the edge | `fortios-part-03-one-appliance-every-job` |
| 4 | The cheapest firewall is the largest target | `fortios-part-04-the-cheapest-firewall-is-the-largest-target` |
| 5 | Inside FortiOS: five planes, one kernel | `fortios-part-05-inside-fortios` |
| 6 | The smaller failures that point at the big one | `fortios-part-06-the-smaller-failures` |
| 7 | The first and most fundamental flaw: a stack buffer in WAD | `fortios-part-07-the-first-and-most-fundamental-flaw` |
| 8 | Version sprawl: the train that leaves bugs behind | `fortios-part-08-version-sprawl` |
| 9 | From a crafted request to a trusted firewall | `fortios-part-09-from-a-crafted-request` |
| 10 | The way out: patch the train, shrink the surface | `fortios-part-10-the-way-out` |

## Images

- Labeled heroes: `images/part1-hero.jpg`, `part2-userbase.jpg`,
  `part3-uses.jpg`, `part4-alternatives.jpg`, `part5-engine.jpg`,
  `part6-edges.jpg`, `part7-uaf.jpg`, `part8-versions.jpg`,
  `part9-chain.jpg`, `part10-fix.jpg`, plus `cover-banner.jpg`.
- Pure-graphics companions: `other_images/part1..10.jpg` (no text).
- Generators: `make-images.py`, `make-other-images.py`.

## Hometext

1. FortiOS 8.0 is the newest branch of the most-shipped firewall OS on earth. Its first two releases carry an unauthenticated kernel code-execution bug that is fixed only in 8.0.2.
2. Fortinet claims 8.4 million FortiGate units and more than a third of firewall shipments. That install base amplifies every firmware defect on the branch.
3. A FortiGate is bought as a firewall and asked to be a router, proxy, VPN concentrator and wireless controller — every added role is another parser on the same kernel.
4. FortiGate wins on price and consolidation; PAN-OS on policy precision, Cisco on estate integration, Check Point on management, pfSense on cost. Each trade has a security consequence.
5. Management, VPN, proxy, data plane and security services share one kernel. The WAD proxy is where HTTP from the internet meets C code.
6. Before the WAD overflow, the November batch carried an sshd path traversal, an OSPF auth bypass and a kernel OOB write. "Smaller" describes the conditions, not the consequences.
7. A pre-authentication HTTP parser, a fixed stack buffer, and an advisory that promises only a crash — in a daemon that has already produced code execution.
8. 8.0.0 fixes nothing, 8.0.1 fixes the proxy but not the kernel, 8.0.2 fixes both. On 7.4 the line is 7.4.12 to 7.4.13. On 7.0 there is no fix.
9. Four entry points, one destination: the configuration tree of the device both sides of the network trust. The chain is short because the firewall is already inside the perimeter.
10. No OwlMan patch for closed firmware. Vendor fixes where versions exist, and a hardening ladder for the ones that do not.

## Publication notes

- Topic: `security-appliances` (`6b05f6dcdb3012c767d50e6e`), shared with the
  NetScaler series. Dir item `series: fortios-part-`.
- Ingest: `build-ingest.py` emits the mongosh payload; two figures per article
  (labeled hero top, unlabeled companion before the closing Next).
- Published live **2026-12-04**: 10 articles under
  `https://owlman.info/article/security-appliances/fortios-part-0N-*`, two
  figures each, images 200 at root and `v1/`, sitemap carries all 10.
- GitHub: `github.com/joomo-enterprises/fortios-8-0`, release **v1.0.0**,
  asset `fortios-8-0-docs.zip` — 1,149,773 bytes, 47 files, SHA-256
  `61d516a4f3756b7d527822711d68fa2411e68bcb0d1fba771f63643b33de6858`
  (README + parts + MITIGATION + both image sets + generators).
- Download item: `6b11d8bab454e02b4df620a6` — kind `download`,
  title "Fortinet FortiOS 8.0 — documentation set", slug
  `fortios-8-0-vulnerabilities-documentation-set`, version v1.0.0,
  filesize 1.1 MB, author "Site Admin"; item page 200 with the support widget,
  exactly one module per article.