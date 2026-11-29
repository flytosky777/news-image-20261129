#!/usr/bin/env python3
"""Draw the 29 November 2026 newspaper front page (1024x1024 PNG).

Deterministic: fixed geometry, fixed palette, no timestamps, no randomness.
Run: python3 build_frontpage.py  ->  writes entry.png next to this file.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (18, 18, 18)
RED = (178, 34, 34)
BLUE = (28, 68, 128)
SKY = (176, 208, 228)
SEA = (64, 120, 168)
SAND = (226, 200, 148)
GREY = (90, 90, 90)

FDIR = "/usr/share/fonts/truetype/dejavu/"
def font(name, size):
    return ImageFont.truetype(FDIR + name, size)

SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def wrap(draw, text, fnt, width):
    """Greedy word wrap by pixel width."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines

def para(draw, x, y, width, text, fnt, fill=INK, leading=4):
    lines = wrap(draw, text, fnt, width)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += fnt.size + leading
    return y

def headline(draw, x, y, width, text, fnt, fill=INK, leading=2):
    lines = wrap(draw, text, fnt, width)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += fnt.size + leading
    return y

def rule(x0, y, x1, w=2, fill=INK):
    d.line([(x0, y), (x1, y)], fill=fill, width=w)

# ---------------- masthead ----------------
d.text((28, 22), "THE WORLD IN ONE DAY", font=SERIF_B(58), fill=INK)
d.text((28, 96), "SUNDAY 29 NOVEMBER 2026", font=SANS_B(22), fill=RED)
d.text((560, 100), "Six stories that defined the day", font=SERIF(20), fill=GREY)
rule(28, 132, 996, 3)
rule(28, 138, 996, 1)

# ---------------- lead: California quake ----------------
LX, LY, LW = 28, 156, 612
y = headline(d, LX, LY, LW, "M5.0 QUAKE SHAKES LOS ANGELES", SERIF_B(40))
y = headline(d, LX, y + 2, LW, "Saturday tremor felt across the city", SERIF(24), fill=GREY)
# illustration: coast, sea, buildings, refinery flare
ix, iy, iw, ih = LX, y + 8, LW, 196
d.rectangle([ix, iy, ix + iw, iy + ih], fill=SKY, outline=INK, width=2)
d.rectangle([ix, iy + 118, ix + iw, iy + ih], fill=SEA)
d.rectangle([ix, iy + 150, ix + iw, iy + ih], fill=SAND)
# sun
d.ellipse([ix + 520, iy + 14, ix + 566, iy + 60], fill=(240, 196, 80), outline=INK, width=2)
# buildings
for bx, bw, bh in [(30, 46, 78), (86, 34, 96), (130, 52, 66), (192, 40, 88), (430, 44, 70), (484, 38, 92)]:
    d.rectangle([ix + bx, iy + 118 - bh, ix + bx + bw, iy + 118], fill=(70, 74, 82), outline=INK, width=1)
    for wy in range(iy + 118 - bh + 8, iy + 112, 16):
        for wx in range(ix + bx + 7, ix + bx + bw - 6, 14):
            d.rectangle([wx, wy, wx + 6, wy + 8], fill=(250, 220, 120))
# refinery towers + flare
d.rectangle([ix + 250, iy + 58, ix + 262, iy + 118], fill=(120, 120, 120), outline=INK, width=1)
d.rectangle([ix + 272, iy + 78, ix + 282, iy + 118], fill=(120, 120, 120), outline=INK, width=1)
d.ellipse([ix + 244, iy + 30, ix + 268, iy + 54], fill=(255, 140, 30), outline=RED, width=2)
for cx, cy, r in [(300, 44, 16), (322, 30, 20), (348, 46, 14)]:
    d.ellipse([ix + cx - r, iy + cy - r, ix + cx + r, iy + cy + r], fill=(60, 60, 60))
# crack zigzag across the sand
pts = [(ix + 20, iy + 168), (ix + 90, iy + 156), (ix + 160, iy + 172), (ix + 240, iy + 158),
       (ix + 330, iy + 174), (ix + 420, iy + 160), (ix + 500, iy + 172), (ix + 590, iy + 160)]
d.line(pts, fill=INK, width=4)
# magnitude badge
d.ellipse([ix + 18, iy + 14, ix + 98, iy + 94], fill=RED, outline=INK, width=2)
d.text((ix + 32, iy + 30), "M 5.0", font=SANS_B(26), fill=(255, 255, 255))
d.text((ix + 30, iy + 62), "USGS", font=SANS_B(14), fill=(255, 255, 255))
iy2 = iy + ih + 10
y = para(d, LX, iy2, LW,
         "A magnitude 5.0 earthquake struck off Manhattan Beach on Saturday at 9:30 a.m., "
         "followed by about 40 aftershocks, the largest 4.5. No major damage was reported, "
         "but windows broke at LAX and a Chevron refinery in El Segundo flared.",
         SANS(16), leading=4)

# ---------------- Spain election (top right) ----------------
RX, RY, RW = 664, 156, 332
d.text((RX, RY), "SPAIN VOTES", font=SERIF_B(30), fill=INK)
y = RY + 40
# illustration: ballot box with Spanish colours
bx, by, bw, bh = RX, y, RW, 168
d.rectangle([bx, by, bx + bw, by + bh], fill=(255, 255, 255), outline=INK, width=2)
d.rectangle([bx, by, bx + bw, by + 34], fill=(198, 12, 48))
d.rectangle([bx, by + 34, bx + bw, by + 68], fill=(255, 198, 0))
d.rectangle([bx, by + 68, bx + bw, by + 102], fill=(198, 12, 48))
# ballot box
d.rectangle([bx + 116, by + 112, bx + 216, by + 162], fill=(60, 90, 160), outline=INK, width=2)
d.rectangle([bx + 116, by + 112, bx + 216, by + 124], fill=(40, 60, 120), outline=INK, width=2)
d.rectangle([bx + 152, by + 88, bx + 180, by + 112], fill=(255, 255, 255), outline=INK, width=2)
d.text((bx + 14, by + 112), "38.6m", font=SANS_B(24), fill=INK)
d.text((bx + 14, by + 142), "voters", font=SANS(14), fill=GREY)
d.text((bx + 232, by + 112), "350", font=SANS_B(24), fill=INK)
d.text((bx + 232, by + 142), "seats", font=SANS(14), fill=GREY)
y = by + bh + 10
y = headline(d, RX, y, RW, "Snap election tests Sanchez", SERIF_B(21))
y = para(d, RX, y + 4, RW,
         "Polls open 9 a.m. to 8 p.m. for all 350 Congress seats. Final polls put the PP near 32%, "
         "the Socialists near 31% and Vox near 17%.",
         SANS(14), leading=3)

# ---------------- divider ----------------
rule(28, 566, 996, 2)

# ---------------- bottom: four stories ----------------
cols = [
    ("ISRAEL", "Netanyahu offers rival first turn as PM",
     "Netanyahu says Eisenkot should serve first in a unity government, with him as alternate. "
     "The two meet in Herzliya at 10 a.m. Sunday; the deadline is 6 Dec.",
     "building"),
    ("SAUDI ARABIA", "Missiles intercepted as Houthis claim Riyadh strikes",
     "Saudi defences stopped a cruise missile aimed at Riyadh and one fired at Al-Shuqaiq, the coalition says. "
     "The Houthis claim airport and energy hits; that is unconfirmed.",
     "shield"),
    ("UNITED STATES", "Hackers breach Air Force Cloud One",
     "Reuters reported Friday that hackers reached the flagship cloud platform's control plane. "
     "Who did it and whether data was taken are unknown; migrations are paused.",
     "cloud"),
    ("DAVIS CUP", "Alcaraz fires Spain into the final",
     "Spain beat Britain 2-0 in Bologna: Jodar won 6-2, 7-5, then Alcaraz beat Fery 6-2, 6-1. "
     "Spain face holders Italy in Sunday's final, a rematch of 2025.",
     "tennis"),
]
CX0, CY, CW, GAP = 28, 584, 238, 6
for i, (kicker, head, body, kind) in enumerate(cols):
    x = CX0 + i * (CW + GAP)
    d.text((x, CY), kicker, font=SANS_B(14), fill=RED)
    # small illustration
    ix, iy, iw, ih = x, CY + 24, CW, 148
    d.rectangle([ix, iy, ix + iw, iy + ih], outline=INK, width=2)
    if kind == "building":
        d.rectangle([ix, iy, ix + iw, iy + ih], fill=(214, 226, 240))
        d.rectangle([ix + 60, iy + 40, ix + 178, iy + ih], fill=(240, 240, 240), outline=INK, width=2)
        d.polygon([(ix + 50, iy + 42), (ix + 119, iy + 12), (ix + 188, iy + 42)], fill=RED, outline=INK)
        for wx in range(ix + 74, ix + 168, 24):
            d.rectangle([wx, iy + 62, wx + 12, iy + 96], fill=BLUE, outline=INK, width=1)
        d.ellipse([ix + 12, iy + 12, ix + 44, iy + 44], fill=(120, 180, 90), outline=INK, width=2)
        d.ellipse([ix + 194, iy + 12, ix + 226, iy + 44], fill=(120, 180, 90), outline=INK, width=2)
    elif kind == "shield":
        d.rectangle([ix, iy, ix + iw, iy + ih], fill=(16, 24, 48))
        for sx, sy in [(30, 20), (90, 34), (150, 18)]:
            d.ellipse([ix + sx, iy + sy, ix + sx + 8, iy + sy + 8], fill=(255, 200, 60))
        d.polygon([(ix + 119, iy + 22), (ix + 168, iy + 38), (ix + 168, iy + 74),
                   (ix + 119, iy + 104), (ix + 70, iy + 74), (ix + 70, iy + 38)],
                  fill=(40, 90, 180), outline=(255, 255, 255), width=2)
        d.line([(ix + 30, iy + 100), (ix + 90, iy + 60)], fill=(255, 200, 60), width=3)
        d.line([(ix + 208, iy + 100), (ix + 148, iy + 60)], fill=(255, 200, 60), width=3)
    elif kind == "cloud":
        d.rectangle([ix, iy, ix + iw, iy + ih], fill=(226, 236, 244))
        d.rectangle([ix + 20, iy + 66, ix + 218, iy + 104], fill=(70, 80, 96), outline=INK, width=2)
        for rx in range(ix + 30, ix + 210, 36):
            d.rectangle([rx, iy + 74, rx + 24, iy + 96], fill=(180, 200, 220), outline=INK, width=1)
        d.ellipse([ix + 74, iy + 16, ix + 124, iy + 56], fill=(255, 255, 255), outline=INK, width=2)
        d.ellipse([ix + 104, iy + 8, ix + 164, iy + 56], fill=(255, 255, 255), outline=INK, width=2)
        d.ellipse([ix + 134, iy + 24, ix + 174, iy + 56], fill=(255, 255, 255), outline=INK, width=2)
        d.polygon([(ix + 186, iy + 14), (ix + 206, iy + 46), (ix + 166, iy + 46)], fill=RED, outline=INK)
        d.text((ix + 192, iy + 30), "!", font=SANS_B(20), fill=(255, 255, 255))
    else:  # tennis
        d.rectangle([ix, iy, ix + iw, iy + ih], fill=(46, 139, 87))
        d.rectangle([ix + 10, iy + 10, ix + iw - 10, iy + ih - 10], outline=(255, 255, 255), width=2)
        d.line([(ix + 10, iy + ih // 2), (ix + iw - 10, iy + ih // 2)], fill=(255, 255, 255), width=2)
        d.rectangle([ix + 100, iy + 44, ix + 138, iy + 74], fill=(255, 255, 255), outline=INK, width=2)
        d.ellipse([ix + 176, iy + 76, ix + 212, iy + 112], fill=(220, 240, 60), outline=INK, width=2)
        d.arc([ix + 176, iy + 76, ix + 212, iy + 112], 300, 60, fill=INK, width=2)
        d.text((ix + 16, iy + 82), "6-2  6-1", font=SANS_B(20), fill=(255, 255, 255))
    y = iy + ih + 8
    y = headline(d, x, y, CW, head, SERIF_B(20))
    para(d, x, y + 4, CW, body, SANS(14), leading=3)
    if i < 3:
        d.line([(x + CW + 3, CY), (x + CW + 3, 900)], fill=(200, 196, 182), width=1)

# ---------------- the day in numbers ----------------
rule(28, 912, 996, 2)
d.text((28, 922), "THE DAY IN NUMBERS", font=SANS_B(14), fill=RED)
stats = [("5.0", "quake off LA"), ("38.6m", "Spaniards vote"),
         ("350", "seats in Congress"), ("6 Dec", "Eisenkot deadline"),
         ("2-0", "Spain reach final")]
sx = 28
for num, lab in stats:
    d.text((sx, 944), num, font=SERIF_B(26), fill=INK)
    d.text((sx, 974), lab, font=SANS(13), fill=GREY)
    sx += 196

# ---------------- footer ----------------
rule(28, 994, 996, 1)
d.text((28, 1002), "Sources: USGS, Reuters, BBC, ATP  |  The World in One Day  |  29 November 2026",
       font=SANS(12), fill=GREY)

img.save("entry.png", format="PNG", optimize=True)
print("saved entry.png")
