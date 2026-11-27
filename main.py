#!/usr/bin/env python3
"""Render one 1024x1024 PNG summing up 26 November 2026's world news.

Deterministic: fixed layout, fixed fonts, no timestamps, no randomness.
Run:  python3 main.py [output_path]   (default: /output/entry.png)
Requires: Pillow 10.2.0, DejaVu fonts (system paths below).
"""

import os
import sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 56

BG = (13, 17, 23)          # near-black blue
PANEL = (24, 30, 40)       # card background
PANEL_LINE = (52, 63, 79)  # card border
GOLD = (214, 178, 94)      # accent
WHITE = (240, 242, 245)
MUTED = (168, 178, 190)
FAINT = (120, 130, 145)
RED = (226, 84, 66)
BLUE = (84, 150, 226)
GREEN = (94, 190, 120)
PURPLE = (178, 132, 226)
ORANGE = (232, 150, 60)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_TITLE = lambda: font("DejaVuSans-Bold.ttf", 54)
F_KICKER = lambda: font("DejaVuSans-Bold.ttf", 20)
F_TAG = lambda: font("DejaVuSans-Bold.ttf", 16)
F_HEAD = lambda: font("DejaVuSans-Bold.ttf", 28)
F_SUM = lambda: font("DejaVuSans.ttf", 20)
F_NUM = lambda: font("DejaVuSans-Bold.ttf", 36)
F_FOOT = lambda: font("DejaVuSans.ttf", 17)

STORIES = [
    {
        "num": "01",
        "tag": "DISASTER",
        "color": RED,
        "headline": "Egypt fuel tanker fire kills at least 31",
        "summary": "A fuel truck overturns and bursts into flames on Cairo's packed "
                   "Ring Road; at least 31 dead, dozens hurt. Egypt orders a probe.",
    },
    {
        "num": "02",
        "tag": "WAR IN UKRAINE",
        "color": BLUE,
        "headline": "Ukraine hits Russian airfield and two oil refineries",
        "summary": "Kyiv says it struck an airfield and two refineries in Samara Oblast; "
                   "five Russian military jets were hit in the airfield raid.",
    },
    {
        "num": "03",
        "tag": "SPACE",
        "color": PURPLE,
        "headline": "SpaceX gets FCC approval for one million satellites",
        "summary": "The FCC clears SpaceX's planned Starmind network of space-based AI "
                   "data-center satellites — a million-strong constellation.",
    },
    {
        "num": "04",
        "tag": "ISRAEL",
        "color": ORANGE,
        "headline": "Judges urge dropping gravest Netanyahu charges",
        "summary": "Israeli judges recommend removing the most severe charges against "
                   "Prime Minister Benjamin Netanyahu in his long-running trial.",
    },
    {
        "num": "05",
        "tag": "HONG KONG",
        "color": GREEN,
        "headline": "Hong Kong marks one year since fire that killed 168",
        "summary": "Survivors battle pain and loss a year after the deadly housing-complex "
                   "blaze; the city remembers the 168 victims.",
    },
]


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap using real font metrics."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_story(draw, story, x, y, w, h):
    """One story card; returns nothing, draws inside (x, y, w, h)."""
    draw.rounded_rectangle([x, y, x + w, y + h], radius=10,
                           fill=PANEL, outline=PANEL_LINE, width=1)
    # left accent bar
    draw.rounded_rectangle([x, y, x + 6, y + h], radius=3, fill=story["color"])
    pad = 20
    tx = x + pad + 14
    # big number
    draw.text((tx, y + 14), story["num"], font=F_NUM(), fill=story["color"])
    # tag chip
    tag = story["tag"]
    tag_w = draw.textlength(tag, font=F_TAG()) + 20
    tag_x = tx + 62
    tag_y = y + 18
    draw.rounded_rectangle([tag_x, tag_y, tag_x + tag_w, tag_y + 26],
                           radius=13, fill=story["color"])
    draw.text((tag_x + 10, tag_y + 4), tag, font=F_TAG(), fill=(13, 17, 23))
    # headline (single line by design; wrapped defensively to 1 line)
    max_text_w = w - (tx - x) - pad
    head_lines = wrap(draw, story["headline"], F_HEAD(), max_text_w)
    hy = y + 58
    for line in head_lines[:1]:
        draw.text((tx, hy), line, font=F_HEAD(), fill=WHITE)
        hy += 34
    # summary (max 2 lines)
    sum_lines = wrap(draw, story["summary"], F_SUM(), max_text_w)
    sy = hy + 4
    for line in sum_lines[:2]:
        draw.text((tx, sy), line, font=F_SUM(), fill=MUTED)
        sy += 26


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.png"
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)

    # ---- header ----
    y = 30
    draw.text((MARGIN, y), "THE WORLD IN ONE DAY", font=F_KICKER(), fill=GOLD)
    y += 26
    draw.text((MARGIN, y), "26 NOVEMBER 2026", font=F_TITLE(), fill=WHITE)
    y += 70
    draw.line([(MARGIN, y), (W - MARGIN, y)], fill=GOLD, width=3)
    y += 12
    draw.text((MARGIN, y), "Five stories that defined the day — from Cairo to orbit.",
              font=F_SUM(), fill=FAINT)
    y += 34

    # ---- story cards ----
    card_h = 150
    gap = 10
    for story in STORIES:
        draw_story(draw, story, MARGIN, y, W - 2 * MARGIN, card_h)
        y += card_h + gap

    # ---- footer ----
    fy = H - 36
    draw.line([(MARGIN, fy - 12), (W - MARGIN, fy - 12)], fill=PANEL_LINE, width=1)
    draw.text((MARGIN, fy), "26 November 2026",
              font=F_KICKER(), fill=GOLD)
    src = "Sources: Reuters · BBC · Dow Jones · Hong Kong Free Press"
    sw = draw.textlength(src, font=F_FOOT())
    draw.text((W - MARGIN - sw, fy + 2), src, font=F_FOOT(), fill=FAINT)

    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    img.save(out, format="PNG", optimize=True)
    print(f"wrote {out} ({W}x{H})")


if __name__ == "__main__":
    main()
