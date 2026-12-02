#!/usr/bin/env python3
"""make_og.py — og.png 1200x630 for Adcock's Honky Tonk demo host (t_0a41a1c7, 2026-12-02).
Design: a Broadway marquee board — ink gradient, amber bulb-dot frame drawn with ellipses,
Impact display lines, honky-red band bottom. Painter asserts: every text line measured,
centered inside the board frame before save."""
import os, sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "public", "og.png")
W, H = 1200, 630
fails = []

INK_HI = (34, 22, 17)
INK_LO = (15, 10, 7)
CREAM = (246, 240, 228)
AMBER = (223, 166, 63)
AMBER_LIT = (240, 198, 116)
RED = (184, 50, 42)
RED_DEEP = (110, 24, 20)
TAN = (201, 177, 140)

BOARD = 72          # board frame margin

def F(size, bold=False):
    for cand in (
        "/System/Library/Fonts/Supplemental/Impact.ttf",
        "/System/Library/Fonts/Supplemental/Avenir Next Heavy.ttc",
        "/System/Library/Fonts/Supplemental/Arial Black.ttf",
    ):
        if os.path.exists(cand):
            try:
                return ImageFont.truetype(cand, size, index=0)
            except Exception:
                continue
    return ImageFont.load_default()

def SERIF(size, italic=False, bold=False):
    for cand in (
        "/System/Library/Fonts/Supplemental/Georgia Bold Italic.ttf" if italic and bold else
        "/System/Library/Fonts/Supplemental/Georgia Italic.ttf" if italic else
        "/System/Library/Fonts/Supplemental/Georgia Bold.ttf" if bold else
        "/System/Library/Fonts/Supplemental/Georgia.ttf",
        "/System/Library/Fonts/Georgia.ttf",
    ):
        if cand and os.path.exists(cand):
            try:
                return ImageFont.truetype(cand, size, index=0)
            except Exception:
                continue
    return ImageFont.load_default()

img = Image.new("RGB", (W, H))
d = ImageDraw.Draw(img)
for y in range(H):
    t = y / H
    r = int(INK_HI[0] + (INK_LO[0] - INK_HI[0]) * t)
    g = int(INK_HI[1] + (INK_LO[1] - INK_HI[1]) * t)
    b = int(INK_HI[2] + (INK_LO[2] - INK_HI[2]) * t)
    d.line([(0, y), (W, y)], fill=(r, g, b))
# honky-red bottom band + thin amber rule top
d.rectangle([0, H - 46, W, H], fill=RED_DEEP)
d.rectangle([0, H - 46, W, H - 42], fill=RED)
d.rectangle([0, 0, W, 8], fill=AMBER)

# marquee bulb frame: dots along a rounded rect path (edges only)
FX0, FY0, FX1, FY1 = BOARD, BOARD, W - BOARD, H - BOARD - 30
BR = 7          # bulb radius
STEP = 34       # bulb spacing

def bulbs_x(y, x0, x1):
    n = int((x1 - x0) // STEP)
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        d.ellipse([x - BR, y - BR, x + BR, y + BR], fill=AMBER_LIT, outline=AMBER, width=2)

def bulbs_y(x, y0, y1):
    n = int((y1 - y0) // STEP)
    for i in range(n + 1):
        y = y0 + (y1 - y0) * i / n
        d.ellipse([x - BR, y - BR, x + BR, y + BR], fill=AMBER_LIT, outline=AMBER, width=2)

# board inner outline
d.rectangle([FX0 - 14, FY0 - 14, FX1 + 14, FY1 + 14], outline=AMBER, width=3)
bulbs_x(FY0, FX0 + 24, FX1 - 24)
bulbs_x(FY1, FX0 + 24, FX1 - 24)
bulbs_y(FX0, FY0 + 24, FY1 - 24)
bulbs_y(FX1, FY0 + 24, FY1 - 24)
if FX0 - 20 < 20 or FY1 + 34 > H - 46:
    fails.append("bulb frame collides edge/band")

CX = W // 2
def cline(y, font, text, col, max_half=430, letter=0):
    if letter:
        widths = [d.textlength(ch, font=font) for ch in text]
        total = sum(widths) + letter * (len(text) - 1)
        if total / 2 > max_half: fails.append(f"line too wide: {text!r} ({total/2:.0f}px half)")
        x = CX - total / 2
        for ch, w in zip(text, widths):
            d.text((x, y), ch, font=font, fill=col)
            x += w + letter
    else:
        bb = d.textbbox((CX, y), text, font=font, anchor="ma")
        if (bb[2] - CX) > max_half: fails.append(f"line too wide: {text!r} ({bb[2]-CX:.0f}px half)")
        d.text((CX, y), text, font=font, fill=col, anchor="ma")

# star row
starf = F(30)
d.text((CX - 120, 108), "★", font=starf, fill=AMBER, anchor="ma")
d.text((CX, 108), "★", font=starf, fill=AMBER, anchor="ma")
d.text((CX + 120, 108), "★", font=starf, fill=AMBER, anchor="ma")

# kick line
cline(160, F(24), "NASHVILLE'S NEWEST HONKY TONK", AMBER, 400, letter=2)
# main display lines
cline(200, F(112), "ADCOCK'S", AMBER, 430, letter=1)
cline(322, F(112), "HONKY TONK", CREAM, 430, letter=1)
# serif sub
cline(450, SERIF(30, italic=True, bold=True), "Arrives December 2026 · Gavin Adcock", AMBER_LIT, 400)
cline(492, SERIF(22), "417 Broadway, Lower Broadway, Nashville, Tennessee", TAN, 400)
# bottom tagline rides the red band itself, centered in it (no frame collision)
cline(H - 24, F(20), "MUSIC YOU REQUEST · MUSIC YOU PLAY · WESTERN HONKY TONK", CREAM, 400, letter=2)

os.makedirs(os.path.dirname(OUT), exist_ok=True)
img.save(OUT, "PNG", optimize=True)
print("wrote", OUT, os.path.getsize(OUT), "B")
if fails:
    print("FAILS:"); [print(" -", f) for f in fails]; sys.exit(1)
print("paint asserts OK")
