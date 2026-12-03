#!/usr/bin/env python3
"""Pure-graphic (no writings) companions for the FortiOS 8.0 series."""
import os
import math
from PIL import Image, ImageDraw

OUT = "/mnt/d/k/internetworking/owlman/FortiOS-8.0/other_images"
os.makedirs(OUT, exist_ok=True)

W, H = 1200, 675
BG = (13, 15, 20); PANEL = (24, 28, 40); PANEL2 = (32, 37, 54); GRID = (28, 33, 47)
BLUE = (96, 165, 250); CYAN = (80, 200, 230); RED = (240, 72, 62)
AMBER = (245, 184, 61); GREEN = (74, 222, 128); VIOLET = (139, 124, 246)
WHITE = (240, 242, 248); GREY = (150, 158, 178)


def new():
    img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img)
    for x in range(0, W, 40): d.line([(x, 0), (x, H)], fill=GRID, width=1)
    for y in range(0, H, 40): d.line([(0, y), (W, y)], fill=GRID, width=1)
    d.rectangle([0, 0, W, 12], fill=(20, 22, 30)); d.rectangle([0, H - 12, W, H], fill=(20, 22, 30))
    return img, d


def panel(d, x, y, w, h, fill=PANEL, outline=(52, 60, 84), width=2, radius=16):
    d.rounded_rectangle([x, y, x + w, y + h], radius=radius, fill=fill, outline=outline, width=width)


def arrow(d, x1, y1, x2, y2, col=BLUE, w=4, size=12):
    d.line([(x1, y1), (x2, y2)], fill=col, width=w)
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - size * math.cos(a - math.pi / 6), y2 - size * math.sin(a - math.pi / 6))
    p2 = (x2 - size * math.cos(a + math.pi / 6), y2 - size * math.sin(a + math.pi / 6))
    d.polygon([p1, (x2, y2), p2], fill=col)


def shield(d, cx, cy, w, h, col):
    d.polygon([(cx, cy - h / 2), (cx + w / 2, cy - h / 3), (cx + w / 2, cy + h / 6),
               (cx, cy + h / 2), (cx - w / 2, cy + h / 6), (cx - w / 2, cy - h / 3)],
              fill=PANEL2, outline=col, width=4)


def save(img, n): img.save(os.path.join(OUT, n), quality=92)


# p1 — chassis + shield + planes
img, d = new()
panel(d, 60, 100, 1080, 470)
d.rounded_rectangle([140, 180, 620, 270], radius=10, outline=CYAN, width=4, fill=PANEL2)
for i in range(10):
    d.rectangle([165 + i * 44, 240, 195 + i * 44, 255], outline=GREY, width=2)
shield(d, 840, 225, 260, 200, GREEN)
d.line([(790, 225), (830, 265), (895, 185)], fill=GREEN, width=8)
for i in range(5):
    y = 340 + i * 40
    d.rounded_rectangle([140, y, 980, y + 24], radius=6, outline=(RED if i == 2 else GREY), width=3, fill=PANEL2)
d.line([(620, 270), (740, 340)], fill=GREY, width=4)
save(img, "part1.jpg")

# p2 — installed base grid
img, d = new()
panel(d, 60, 100, 1080, 470)
for r in range(4):
    for c in range(7):
        x = 100 + c * 138; y = 150 + r * 95
        col = AMBER if (r + c) % 9 == 0 else GREY
        d.rounded_rectangle([x, y, x + 112, y + 64], radius=6, outline=col, width=3, fill=PANEL2)
        for k in range(5):
            d.rectangle([x + 12 + k * 18, y + 44, x + 24 + k * 18, y + 52], outline=GREY, width=2)
d.ellipse([830, 380, 1090, 560], outline=AMBER, width=5)
d.arc([850, 400, 1070, 540], 200, 340, fill=GREEN, width=10)
save(img, "part2.jpg")

# p3 — hub and roles
img, d = new()
panel(d, 60, 100, 1080, 470)
d.ellipse([500, 245, 700, 395], outline=AMBER, width=5, fill=PANEL2)
d.ellipse([550, 285, 650, 355], outline=CYAN, width=4)
for a in range(0, 360, 60):
    x = 600 + 380 * math.cos(math.radians(a)); y = 320 + 180 * math.sin(math.radians(a))
    d.line([(600, 320), (x, y)], fill=GREY, width=3)
    d.rounded_rectangle([x - 55, y - 35, x + 55, y + 35], radius=8, outline=BLUE if a % 120 == 0 else GREY, width=4, fill=PANEL2)
    for k in range(3):
        d.line([(x - 32, y - 12 + k * 12), (x + 32, y - 12 + k * 12)], fill=GREY, width=2)
save(img, "part3.jpg")

# p4 — balance of trade
img, d = new()
panel(d, 60, 100, 1080, 470)
d.line([(600, 150), (600, 470)], fill=GREY, width=7)
d.line([(300, 220), (900, 220)], fill=BLUE, width=7)
d.polygon([(600, 470), (530, 520), (670, 520)], fill=GREY)
d.line([(300, 220), (245, 330)], fill=GREY, width=4); d.line([(300, 220), (355, 330)], fill=GREY, width=4)
d.arc([215, 300, 385, 390], 0, 180, fill=RED, width=6)
d.line([(900, 220), (845, 330)], fill=GREY, width=4); d.line([(900, 220), (955, 330)], fill=GREY, width=4)
d.arc([815, 300, 985, 390], 0, 180, fill=GREEN, width=6)
for i in range(4):
    d.rounded_rectangle([250 + i * 24, 305, 270 + i * 24, 350], radius=4, fill=BLUE)
shield(d, 900, 345, 130, 110, GREEN)
save(img, "part4.jpg")

# p5 — five planes, one kernel
img, d = new()
panel(d, 60, 100, 1080, 470)
for i in range(5):
    y = 140 + i * 72
    d.rounded_rectangle([120, y, 1080, y + 52], radius=8,
                        outline=RED if i == 2 else GREY, width=5 if i == 2 else 3, fill=PANEL2)
    for k in range(6):
        d.rectangle([145 + k * 30, y + 34, 165 + k * 30, y + 42], outline=GREY, width=2)
d.rounded_rectangle([120, 510, 1080, 555], radius=8, outline=CYAN, width=4, fill=PANEL2)
for k in range(16):
    d.line([(140 + k * 58, 520), (140 + k * 58, 545)], fill=GREY, width=2)
save(img, "part5.jpg")

# p6 — four defect glyphs
img, d = new()
panel(d, 60, 100, 1080, 470)
# keyhole
d.ellipse([130, 170, 230, 270], outline=AMBER, width=5)
d.polygon([(170, 250), (190, 250), (200, 340), (160, 340)], fill=PANEL2, outline=AMBER, width=4)
# mesh
for i in range(3):
    for j in range(3):
        x = 380 + i * 75; y = 180 + j * 65
        d.ellipse([x - 10, y - 10, x + 10, y + 10], outline=BLUE, width=3)
for i in range(3):
    for j in range(3):
        if i < 2: d.line([(380 + i * 75, 180 + j * 65), (455 + i * 75, 180 + j * 65)], fill=GREY, width=2)
        if j < 2: d.line([(380 + i * 75, 180 + j * 65), (380 + i * 75, 245 + j * 65)], fill=GREY, width=2)
# buffer overflow
for i in range(7):
    x = 720 + i * 48
    d.rectangle([x, 180, x + 36, 230], outline=RED if i == 6 else GREY, width=4, fill=PANEL2)
d.line([(1000, 230), (1060, 300)], fill=RED, width=6)
# kernel chip
d.rounded_rectangle([180, 380, 380, 520], radius=10, outline=RED, width=5, fill=PANEL2)
for k in range(5):
    d.line([(180, 400 + k * 26), (145, 400 + k * 26)], fill=GREY, width=4)
    d.line([(380, 400 + k * 26), (415, 400 + k * 26)], fill=GREY, width=4)
    d.line([(210 + k * 38, 380), (210 + k * 38, 345)], fill=GREY, width=4)
    d.line([(210 + k * 38, 520), (210 + k * 38, 555)], fill=GREY, width=4)
# shield with crack
shield(d, 850, 440, 240, 190, RED)
d.line([(850, 360), (820, 430), (870, 460), (835, 525)], fill=RED, width=7)
save(img, "part6.jpg")

# p7 — request into overflowing buffer
img, d = new()
panel(d, 60, 100, 1080, 470)
for i in range(8):
    x = 140 + i * 78
    d.rounded_rectangle([x, 300, x + 58, 360], radius=5, outline=RED if i >= 6 else BLUE, width=4, fill=PANEL2)
arrow(d, 300, 170, 300, 285, col=RED, w=5)
for k in range(4):
    d.rectangle([250 + k * 25, 175, 270 + k * 25, 195], outline=GREY, width=3)
d.line([(760, 360), (930, 480)], fill=RED, width=7)
for k in range(0, 360, 30):
    d.arc([880, 390, 1080, 540], k, k + 16, fill=RED, width=5)
save(img, "part7.jpg")

# p8 — release train + branch lanes
img, d = new()
panel(d, 60, 100, 1080, 470)
d.line([(130, 230), (1070, 230)], fill=GREY, width=5)
for x, c in [(260, RED), (600, AMBER), (940, GREEN)]:
    d.ellipse([x - 22, 208, x + 22, 252], fill=c)
d.line([(260, 230), (600, 230)], fill=RED, width=5)
d.line([(600, 230), (940, 230)], fill=AMBER, width=5)
for i, c in enumerate([AMBER, GREEN, GREEN, RED]):
    y = 330 + i * 58
    d.line([(130, y), (1070, y)], fill=c, width=4)
    d.rectangle([560, y - 18, 700, y + 18], outline=c, width=4, fill=PANEL2)
    if i == 2:
        d.polygon([(950, y), (930, y + 30), (990, y + 30)], outline=GREEN, width=4)
    if i == 3:
        d.rounded_rectangle([900, y - 22, 950, y + 22], radius=5, outline=RED, width=5)
        d.arc([918, y - 14, 938, y + 4], 180, 360, fill=RED, width=5)
save(img, "part8.jpg")

# p9 — seven-node chain
img, d = new()
panel(d, 60, 100, 1080, 470)
pts = [(160, 180), (350, 180), (540, 180), (730, 180), (860, 330), (650, 450), (400, 450)]
for i, (x, y) in enumerate(pts):
    c = RED if i >= 2 else BLUE
    d.ellipse([x - 34, y - 34, x + 34, y + 34], outline=c, width=5, fill=PANEL2)
    if i < len(pts) - 1:
        arrow(d, x + 36, y, pts[i + 1][0] - 36, pts[i + 1][1], col=GREY, w=3, size=9)
save(img, "part9.jpg")

# p10 — ladder and shield
img, d = new()
panel(d, 60, 100, 1080, 470)
for i in range(5):
    y = 500 - i * 74; x = 330 - i * 8
    d.rounded_rectangle([x, y, x + 300 + i * 18, y + 40], radius=8,
                        fill=PANEL2, outline=GREEN if i == 0 else GREY, width=4)
shield(d, 880, 300, 260, 220, GREEN)
d.line([(820, 300), (858, 342), (935, 250)], fill=GREEN, width=9)
d.line([(760, 470), (990, 470)], fill=GREY, width=4)
save(img, "part10.jpg")
print("wrote", len(os.listdir(OUT)), "companions")