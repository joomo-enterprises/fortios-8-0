#!/usr/bin/env python3
"""Labeled heroes for the 10-part FortiOS 8.0 disclosure."""
import os
import math
from PIL import Image, ImageDraw, ImageFont

DIR = "/mnt/d/k/internetworking/owlman/FortiOS-8.0/images"
os.makedirs(DIR, exist_ok=True)

W, H = 1200, 675
BG = (13, 15, 20); PANEL = (24, 28, 40); PANEL2 = (32, 37, 54); GRID = (28, 33, 47)
BLUE = (96, 165, 250); CYAN = (80, 200, 230); RED = (240, 72, 62)
AMBER = (245, 184, 61); GREEN = (74, 222, 128); VIOLET = (139, 124, 246)
WHITE = (240, 242, 248); GREY = (150, 158, 178); DARKGREY = (100, 108, 130)
FDIR = "/usr/share/fonts/truetype/dejavu/"


def F(s, b=True):
    p = FDIR + ("DejaVuSans-Bold.ttf" if b else "DejaVuSans.ttf")
    if not os.path.exists(p):
        p = FDIR + "DejaVuSans.ttf"
    return ImageFont.truetype(p, s)


def new():
    img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img)
    for x in range(0, W, 60): d.line([(x, 0), (x, H)], fill=GRID, width=1)
    for y in range(0, H, 60): d.line([(0, y), (W, y)], fill=GRID, width=1)
    d.rectangle([0, 0, W, 10], fill=(20, 22, 30)); d.rectangle([0, H - 10, W, H], fill=(20, 22, 30))
    return img, d


def wrap(d, t, f, mw):
    out, cur = [], ""
    for w in t.split():
        x = (cur + " " + w).strip()
        if d.textlength(x, font=f) <= mw: cur = x
        else: out.append(cur); cur = w
    if cur: out.append(cur)
    return out


def header(d, t, s, c=BLUE):
    y = 26; f = F(34)
    for ln in wrap(d, t, f, 1080):
        d.text((60, y), ln, font=f, fill=c); y += 42
    d.text((60, y + 2), s, font=F(17, False), fill=GREY)
    return y + 30


def panel(d, x, y, w, h, fill=PANEL, outline=(52, 60, 84), width=2, radius=14):
    d.rounded_rectangle([x, y, x + w, y + h], radius=radius, fill=fill, outline=outline, width=width)


def center(d, cx, y, t, s, c, b=True):
    f = F(s, b); d.text((cx - d.textlength(t, font=f) / 2, y), t, font=f, fill=c)


def arrow(d, x1, y1, x2, y2, col=BLUE, w=3, size=10):
    d.line([(x1, y1), (x2, y2)], fill=col, width=w)
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - size * math.cos(a - math.pi / 6), y2 - size * math.sin(a - math.pi / 6))
    p2 = (x2 - size * math.cos(a + math.pi / 6), y2 - size * math.sin(a + math.pi / 6))
    d.polygon([p1, (x2, y2), p2], fill=col)


def box(d, x, y, w, h, t, s=None, c=BLUE, ts=18, ss=13):
    panel(d, x, y, w, h, outline=c, width=2)
    d.text((x + 16, y + 12), t, font=F(ts), fill=c)
    if s:
        yy = y + 12 + ts + 8
        for ln in wrap(d, s, F(ss, False), w - 32):
            d.text((x + 16, yy), ln, font=F(ss, False), fill=GREY); yy += ss + 6


def save(img, n): img.save(os.path.join(DIR, n), quality=92)


# ---------------------------------------------------------------------------
# cover
# ---------------------------------------------------------------------------
img, d = new()
d.text((70, 120), "FORTIOS 8.0", font=F(64), fill=RED)
d.text((70, 205), "The .0 train that shipped", font=F(40), fill=WHITE)
d.text((70, 255), "with a kernel bug", font=F(40), fill=WHITE)
d.text((70, 325), "OwlMan disclosure series — ten parts", font=F(21, False), fill=GREY)
d.text((70, 365), "WAD proxy · kernel OOB · OSPF · sshd · version sprawl", font=F(17, False), fill=DARKGREY)
for i in range(10):
    x = 70 + i * 52
    d.rounded_rectangle([x, 470, x + 38, 478], radius=4, fill=RED if i in (6, 7) else BLUE)
d.text((70, 500), "Impact 7.46 · rank 4 of 26 · C=1 · uncovered 4.97 · SEC", font=F(17, False), fill=AMBER)
d.text((70, 530), "8.0.0 → 8.0.2 · vendor fix only; no OwlMan code patch", font=F(15, False), fill=GREY)
save(img, "cover-banner.jpg")

# ---------------------------------------------------------------------------
# p1 — what it is
# ---------------------------------------------------------------------------
img, d = new()
header(d, "The firewall everyone trusts, running a .0 train",
       "FortiOS 8.0.0 → 8.0.2 · the first two releases carried an unauthenticated kernel RCE")
panel(d, 60, 150, 500, 380)
# chassis
d.rounded_rectangle([110, 205, 510, 275], radius=8, outline=CYAN, width=3, fill=PANEL2)
d.text((130, 222), "FortiGate", font=F(20), fill=CYAN)
for i in range(8):
    d.rectangle([130 + i * 44, 252, 158 + i * 44, 264], outline=GREY, width=1)
# shield
d.polygon([(200, 305), (300, 330), (300, 400), (200, 440), (100, 400), (100, 330)],
          fill=PANEL2, outline=GREEN, width=4)
d.line([(160, 365), (190, 395), (250, 330)], fill=GREEN, width=7)
d.text((330, 350), "one OS", font=F(22), fill=WHITE)
d.text((330, 382), "management · proxy", font=F(14, False), fill=GREY)
d.text((330, 404), "VPN · data · services", font=F(14, False), fill=GREY)
d.text((110, 465), "trusted on both sides of the perimeter", font=F(14, False), fill=DARKGREY)

for i, (t, s, c) in enumerate([
        ("8.0.0", "WAD overflow + kernel OOB", RED),
        ("8.0.1", "kernel OOB still open", AMBER),
        ("8.0.2", "both closed", GREEN)]):
    box(d, 610, 170 + i * 120, 530, 100, t, s, c, ts=20, ss=14)
d.text((60, 560), "A .0 firewall is a project, not a purchase.", font=F(16), fill=AMBER)
save(img, "part1-hero.jpg")

# ---------------------------------------------------------------------------
# p2 — userbase
# ---------------------------------------------------------------------------
img, d = new()
header(d, "Eight million boxes, one shared codebase",
       "8.4 million cumulative units · over one-third of all firewall shipments")
panel(d, 60, 150, 400, 370)
d.text((90, 175), "8.4M", font=F(64), fill=CYAN)
d.text((90, 255), "cumulative FortiGate units", font=F(16, False), fill=WHITE)
d.text((90, 290), "> 1/3", font=F(48), fill=AMBER)
d.text((90, 355), "of all firewall shipments", font=F(16, False), fill=WHITE)
d.text((90, 390), "vendor-reported; >50% by units", font=F(13, False), fill=GREY)
d.text((90, 412), "per third-party Q3 2025 research", font=F(13, False), fill=GREY)
# chassis grid
for r in range(4):
    for c in range(5):
        x = 520 + c * 122; y = 170 + r * 82
        d.rounded_rectangle([x, y, x + 100, y + 56], radius=5, outline=(GREY if (r + c) % 7 else AMBER), width=2, fill=PANEL2)
        for k in range(5):
            d.rectangle([x + 10 + k * 16, y + 38, x + 20 + k * 16, y + 44], outline=GREY, width=1)
d.text((520, 500), "branch · campus · data centre · MSP · OT", font=F(15, False), fill=WHITE)
d.text((60, 555), "Unit share is the amplifier: every box is an admin plane and a listener.", font=F(16), fill=AMBER)
save(img, "part2-userbase.jpg")

# ---------------------------------------------------------------------------
# p3 — uses
# ---------------------------------------------------------------------------
img, d = new()
header(d, "One appliance, every job at the edge",
       "Firewall, proxy, VPN, SD-WAN, wireless and the security stack share one kernel")
panel(d, 450, 270, 300, 110, outline=AMBER, width=4)
center(d, 600, 292, "FortiGate", 26, AMBER)
center(d, 600, 330, "FortiOS · shared kernel", 13, GREY, False)
roles = [
    ("NGFW", "IPS · AV · app control", BLUE, 60, 160),
    ("SD-WAN", "steering · SLA probes", GREEN, 60, 360),
    ("SSL-VPN", "remote access portal", RED, 60, 500),
    ("Proxy (WAD)", "HTTP/HTTPS parser", RED, 900, 160),
    ("ZTNA", "access proxy", AMBER, 900, 360),
    ("Wireless", "FortiAP / FortiSwitch", VIOLET, 900, 500),
]
for t, s, c, x, y in roles:
    box(d, x, y, 240, 84, t, s, c, ts=17, ss=12)
for x, y in [(300, 202), (300, 402), (300, 542), (900, 202), (900, 402), (900, 542)]:
    d.line([(x, y), (450 if x < 600 else 750, 325)], fill=GREY, width=2)
d.text((60, 600), "Each role is a feature sale and a pre-authentication parser.", font=F(16), fill=WHITE)
save(img, "part3-uses.jpg")

# ---------------------------------------------------------------------------
# p4 — alternatives
# ---------------------------------------------------------------------------
img, d = new()
header(d, "The cheapest firewall is the largest target",
       "FortiGate against PAN-OS, Cisco FTD, Check Point and pfSense")
rows = [
    ("FortiGate", "price/Gbps · one OS · FortiGuard bundle", "huge pre-auth surface", RED),
    ("PAN-OS", "App-ID policy precision · tooling", "cost · separate management", CYAN),
    ("Cisco FTD", "Cisco estate integration · ISE", "complexity · FMC dependency", BLUE),
    ("Check Point", "mature management · support horizon", "price · low-end performance", AMBER),
    ("pfSense", "no licence · transparent source", "no first-party intel at scale", GREEN),
]
for i, (p, w, l, c) in enumerate(rows):
    y = 150 + i * 82
    panel(d, 60, y, 1080, 70)
    d.text((80, y + 14), p, font=F(18), fill=c)
    d.text((320, y + 14), "wins: " + w, font=F(14, False), fill=WHITE)
    d.text((320, y + 40), "trades: " + l, font=F(13, False), fill=GREY)
d.text((60, 575), "The consolidation that wins the deal is the surface that has to be patched.", font=F(16), fill=AMBER)
save(img, "part4-alternatives.jpg")

# ---------------------------------------------------------------------------
# p5 — internals
# ---------------------------------------------------------------------------
img, d = new()
header(d, "Inside FortiOS: five planes, one kernel",
       "Management, remote access, proxy, data plane and services on one base")
planes = [
    ("Management plane", "httpsd · sshd · REST · FGFM", BLUE),
    ("Remote access", "SSL-VPN · ZTNA portal", AMBER),
    ("Proxy plane — WAD", "HTTP/HTTPS · explicit proxy · ZTNA sessions", RED),
    ("Data plane", "policy · forwarding · NP/CP offload", GREEN),
    ("Security services", "IPS · AV · web/DNS filter · FortiGuard", VIOLET),
]
for i, (t, s, c) in enumerate(planes):
    y = 150 + i * 66
    panel(d, 80, y, 1040, 56, outline=c, width=3 if i == 2 else 2)
    d.text((100, y + 8), t, font=F(17), fill=c)
    d.text((470, y + 18), s, font=F(14, False), fill=GREY)
panel(d, 80, 490, 1040, 50, outline=GREY, width=3)
d.text((100, 503), "Linux kernel · shared filesystem · configuration tree (CMDB)", font=F(16), fill=WHITE)
d.text((60, 570), "WAD is pre-authentication C code on the internet-facing side.", font=F(16), fill=RED)
save(img, "part5-engine.jpg")

# ---------------------------------------------------------------------------
# p6 — smaller failures
# ---------------------------------------------------------------------------
img, d = new()
header(d, "The smaller failures that point at the big one",
       "Four entry points in the November 2026 FortiOS advisory batch")
cards = [
    ("sshd", "CWE-24 path traversal", "auth bypass · GPC OS Login only", AMBER),
    ("OSPF", "CWE-305 auth bypass", "adjacent segment · inject LSAs", RED),
    ("WAD", "CWE-121 stack overflow", "pre-auth · proxy / ZTNA listener", RED),
    ("Kernel", "CWE-125 / CWE-787", "pre-auth · crafted packets · RCE", RED),
]
for i, (t, s, c, col) in enumerate(cards):
    x = 60 + (i % 2) * 550
    y = 165 + (i // 2) * 180
    panel(d, x, y, 520, 150, outline=col, width=3)
    d.text((x + 24, y + 18), t, font=F(26), fill=col)
    d.text((x + 24, y + 58), s, font=F(16), fill=WHITE)
    d.text((x + 24, y + 90), c, font=F(14, False), fill=GREY)
d.text((60, 550), "Every one is fixed in 8.0.2 — none is fixed in 8.0.1.", font=F(16), fill=AMBER)
d.text((60, 585), "7.0.1–7.0.19 has no OSPF fix at all.", font=F(15, False), fill=GREY)
save(img, "part6-edges.jpg")

# ---------------------------------------------------------------------------
# p7 — fundamental flaw
# ---------------------------------------------------------------------------
img, d = new()
header(d, "The first and most fundamental flaw: a stack buffer in WAD",
       "FG-IR-26-272 · CVE-2026-126258 · CVSS 7.5 · 8.0.0 → 8.0.1")
panel(d, 60, 155, 470, 340)
d.text((85, 175), "HTTP / HTTPS request", font=F(17), fill=CYAN)
for i in range(5):
    d.rounded_rectangle([90, 215 + i * 42, 500, 245 + i * 42], radius=4, outline=GREY, width=2, fill=PANEL2)
    d.text((104, 222 + i * 42), f"stack slot {i + 1}", font=F(12, False), fill=WHITE)
d.rounded_rectangle([90, 425, 500, 455], radius=4, outline=RED, width=4, fill=(52, 26, 30))
d.text((104, 432), "write past the end", font=F(13), fill=RED)
arrow(d, 275, 205, 275, 225, col=RED, w=3, size=8)
d.text((85, 468), "fixed-size buffer · no length check", font=F(12, False), fill=GREY)

panel(d, 570, 155, 570, 340)
d.text((595, 175), "What the advisory says", font=F(18), fill=WHITE)
lines = [
    "unauthenticated attacker",
    "with wad port access",
    "crafted HTTP or HTTPS",
    "→ crash proxy / ZTNA sessions",
]
for i, t in enumerate(lines):
    d.text((595, 215 + i * 38), "• " + t, font=F(15, False), fill=(GREY if i < 3 else AMBER))
d.text((595, 385), "CWE-121 is a stack write:", font=F(15), fill=RED)
d.text((595, 415), "canary → abort; no canary → hijack.", font=F(15), fill=WHITE)
d.text((595, 455), "8.0.1 closes this one — not the kernel.", font=F(14, False), fill=GREY)
d.text((60, 535), "Same daemon, same class: FG-IR-26-161 documents RCE in WAD on 7.6.x.", font=F(15), fill=AMBER)
d.text((60, 570), "The stated impact is a floor, not a ceiling.", font=F(16), fill=WHITE)
save(img, "part7-uaf.jpg")

# ---------------------------------------------------------------------------
# p8 — version sprawl
# ---------------------------------------------------------------------------
img, d = new()
header(d, "Version sprawl: the train that leaves bugs behind",
       "8.0.0 → 8.0.1 → 8.0.2 · each build closes a different subset")
d.line([(110, 220), (1090, 220)], fill=GREY, width=4)
for x, t, s, c in [(220, "8.0.0", "WAD + kernel", RED),
                   (600, "8.0.1", "kernel open", AMBER),
                   (980, "8.0.2", "both fixed", GREEN)]:
    d.ellipse([x - 16, 204, x + 16, 236], fill=c)
    center(d, x, 160, t, 22, c)
    center(d, x, 246, s, 13, GREY, False)
lanes = [
    ("7.6", "7.6.7 → 7.6.8", AMBER),
    ("7.4", "7.4.12 → 7.4.13", GREEN),
    ("7.2", "7.2.13 → 7.2.14", GREEN),
    ("7.0", "7.0.1–7.0.19 · no fix", RED),
]
for i, (b, s, c) in enumerate(lanes):
    y = 320 + i * 58
    panel(d, 80, y, 1040, 46)
    d.text((100, y + 11), b, font=F(18), fill=c)
    d.text((220, y + 14), s, font=F(15, False), fill=WHITE)
d.text((60, 590), "8.0.1 is not patched. Fixed is per-CVE, not per-version.", font=F(16), fill=AMBER)
save(img, "part8-versions.jpg")

# ---------------------------------------------------------------------------
# p9 — chain
# ---------------------------------------------------------------------------
img, d = new()
header(d, "From a crafted request to a trusted firewall",
       "Reach a listener, corrupt memory, inherit the configuration")
chain = ["reach WAD", "crafted request", "stack write", "crash / hijack",
         "code as wad", "read config & keys", "rewrite policy / pivot"]
for i, t in enumerate(chain):
    x = 60 + (i % 4) * 280
    y = 170 if i < 4 else 360
    if i >= 4: x = 60 + (i - 4) * 280
    c = RED if i >= 2 else BLUE
    panel(d, x, y, 240, 92, outline=c, width=2)
    for j, ln in enumerate(wrap(d, t, F(15, False), 200)):
        d.text((x + 18, y + 26 + j * 22), ln, font=F(15, False), fill=WHITE)
    if i in (0, 1, 2):
        arrow(d, x + 244, y + 46, x + 272, y + 46, col=GREY, w=2, size=7)
    elif i == 3:
        arrow(d, x + 120, y + 96, x + 120, y + 172, col=GREY, w=2, size=7)
    elif i in (4, 5):
        arrow(d, x + 244, y + 46, x + 272, y + 46, col=GREY, w=2, size=7)
d.text((60, 500), "The firewall is already inside the perimeter.", font=F(17), fill=WHITE)
d.text((60, 535), "One device: policy, PSKs, VPN accounts, a trusted position.", font=F(15, False), fill=AMBER)
d.text((60, 570), "The estate: SSL-VPN sessions and FortiManager's fleet.", font=F(15, False), fill=GREY)
save(img, "part9-chain.jpg")

# ---------------------------------------------------------------------------
# p10 — remediation
# ---------------------------------------------------------------------------
img, d = new()
header(d, "The way out: patch the train, shrink the surface",
       "Vendor fixes where they exist; hardening where they do not")
rungs = [
    ("1", "Fixed build", "8.0.2 · 7.6.8 · 7.4.13 · 7.2.14", GREEN),
    ("2", "Off the .0 pair", "8.0.0 and 8.0.1 both exposed", GREEN),
    ("3", "Disable unused roles", "proxy · ZTNA · SSL-VPN · SOCKS", AMBER),
    ("4", "Management segmentation", "trust hosts · MFA · no internet GUI", BLUE),
    ("5", "Detection + inventory", "crash logs · config changes · builds", VIOLET),
]
for i, (n, t, s, c) in enumerate(rungs):
    y = 150 + i * 74
    panel(d, 60, y, 1080, 62, outline=c, width=2)
    d.text((82, y + 12), n, font=F(24), fill=c)
    d.text((130, y + 10), t, font=F(18), fill=WHITE)
    d.text((470, y + 16), s, font=F(14, False), fill=GREY)
d.text((60, 545), "No OwlMan code patch: closed source, no diff, no build.", font=F(16), fill=WHITE)
d.text((60, 580), "7.0 has no OSPF fix. Replace or migrate.", font=F(15, False), fill=RED)
save(img, "part10-fix.jpg")
print("wrote", len(os.listdir(DIR)), "heroes")