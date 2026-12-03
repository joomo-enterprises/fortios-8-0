#!/usr/bin/env python3
"""Build the mongosh ingest payload for the FortiOS 8.0 series."""
import json
import re
import os

import markdown

SRC = "/mnt/d/k/internetworking/owlman/FortiOS-8.0"
PRODUCT = "fortios"
TOPIC_ID = "6b05f6dcdb3012c767d50e6e"   # security-appliances
USER_ID = "20662f7bd5163d58b8a8cc15"

FIG1 = ('<figure class="article-fig" style="margin-top:1rem">'
        '<img src="https://owlman.info/assets/img/%s/%s" alt=""></figure>')
FIG2 = ('<figure class="article-fig">'
        '<img src="/assets/img/%s/v1/%s" alt="" loading="lazy"></figure>')

HERO = {
    1: "part1-hero.jpg", 2: "part2-userbase.jpg", 3: "part3-uses.jpg",
    4: "part4-alternatives.jpg", 5: "part5-engine.jpg", 6: "part6-edges.jpg",
    7: "part7-uaf.jpg", 8: "part8-versions.jpg", 9: "part9-chain.jpg",
    10: "part10-fix.jpg",
}

HOMETEXT = {
    1: "FortiOS 8.0 is the newest branch of the most-shipped firewall OS on earth. Its first two releases carry an unauthenticated kernel code-execution bug that is fixed only in 8.0.2.",
    2: "Fortinet claims 8.4 million FortiGate units and more than a third of firewall shipments. That install base amplifies every firmware defect on the branch.",
    3: "A FortiGate is bought as a firewall and asked to be a router, proxy, VPN concentrator and wireless controller — every added role is another parser on the same kernel.",
    4: "FortiGate wins on price and consolidation; PAN-OS on policy precision, Cisco on estate integration, Check Point on management, pfSense on cost. Each trade has a security consequence.",
    5: "Management, VPN, proxy, data plane and security services share one kernel. The WAD proxy is where HTTP from the internet meets C code.",
    6: "Before the WAD overflow, the November batch carried an sshd path traversal, an OSPF auth bypass and a kernel OOB write. Smaller describes the conditions, not the consequences.",
    7: "A pre-authentication HTTP parser, a fixed stack buffer, and an advisory that promises only a crash — in a daemon that has already produced code execution.",
    8: "8.0.0 fixes nothing, 8.0.1 fixes the proxy but not the kernel, 8.0.2 fixes both. On 7.4 the line is 7.4.12 to 7.4.13. On 7.0 there is no fix.",
    9: "Four entry points, one destination: the configuration tree of the device both sides of the network trust. The chain is short because the firewall is already inside the perimeter.",
    10: "No OwlMan patch for closed firmware. Vendor fixes where versions exist, and a hardening ladder for the ones that do not.",
}


def build_story(part_no: int) -> dict:
    path = os.path.join(SRC, f"part-{part_no:02d}.md")
    with open(path, encoding="utf-8") as fh:
        text = fh.read()

    fm = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    meta = dict(re.findall(r'^(\w+):\s*"?(.*?)"?\s*$', fm.group(1), re.M))
    body = text[fm.end():]

    body = re.sub(r"^# .*$\n", "", body, count=1, flags=re.M)
    body = re.sub(r"!\[[^\]]*\]\(images/[^)]+\)\n?", "", body, count=1)

    html = markdown.markdown(body, extensions=["tables", "fenced_code", "sane_lists", "nl2br"])

    fig1 = FIG1 % (PRODUCT, HERO[part_no])
    fig2 = FIG2 % (PRODUCT, f"part{part_no}.jpg")
    mnext = re.search(r"<p><strong>Next:", html)
    if mnext:
        html = html[:mnext.start()] + fig2 + "\n" + html[mnext.start():]
    else:
        html = html + "\n" + fig2

    bodytext = (fig1 + "\n" + html).strip()
    hometext = " ".join(HOMETEXT[part_no].split())

    print(f"part-{part_no:02d}: slug={meta['slug']} bodychars={len(bodytext)} figures={bodytext.count('article-fig')}")

    return {
        "title": meta["title"],
        "slug": meta["slug"],
        "hometext": hometext,
        "bodytext": bodytext,
        "status": "published",
        "comments_enabled": 1,
        "counter": 0,
        "rating_sum": 0,
        "rating_count": 0,
        "language": "en",
        "category_id": 413,
        "legacy_id": None,
        "author_name": "Site Admin",
    }


stories = [build_story(n) for n in range(1, 11)]

js = """const now = new Date();
const topic = ObjectId("%s");
const user = ObjectId("%s");
const stories = %s;
let inserted = 0, updated = 0;
for (const s of stories) {
  s.topic_id = topic; s.user_id = user; delete s._id;
  s.published_at = new Date(now); s.created_at = new Date(); s.updated_at = new Date();
  const r = db.stories.updateOne({slug: s.slug}, {$set: s}, {upsert: true});
  if (r.upsertedCount) inserted++; else if (r.modifiedCount) updated++;
}
print("inserted=" + inserted + " modified=" + updated);
""" % (TOPIC_ID, USER_ID, json.dumps(stories, indent=1))

out = "/home/sardius/.hermes/cache/scratch/fortios-ingest.js"
with open(out, "w", encoding="utf-8") as fh:
    fh.write(js)
print("Wrote", out, "(", len(js), "bytes )")