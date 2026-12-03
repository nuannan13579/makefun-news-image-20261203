#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news poster for make.fun news-image-20261203.

A newspaper front page: masthead naming the day, then six verified stories
from 3 December 2026 in a 2x3 grid, each with a small pictogram drawn in
code. Run: python3 draw_poster.py  ->  writes entry.png (1024x1024).
"""

import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 229)
INK = (22, 35, 58)
RED = (178, 34, 24)
CARD = (255, 253, 247)
MUTED = (90, 96, 110)
GOLD = (176, 132, 52)
TEAL = (18, 110, 105)
BLUE = (36, 84, 160)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(f"{FONT_DIR}/{name}", size)


F_TITLE = font("DejaVuSans-Bold.ttf", 50)
F_DATE = font("DejaVuSans-Bold.ttf", 34)
F_SUB = font("DejaVuSans.ttf", 21)
F_KICK = font("DejaVuSans-Bold.ttf", 17)
F_HEAD = font("DejaVuSans-Bold.ttf", 30)
F_BODY = font("DejaVuSans.ttf", 19)
F_FOOT = font("DejaVuSans.ttf", 17)
F_NUM = font("DejaVuSans-Bold.ttf", 15)

STORIES = [
    {
        "kicker": "HONG KONG",
        "color": RED,
        "icon": "flame",
        "headline": "Fire toll hits 159",
        "body": "Police say the toll from the Tai Po tower-block fire reached 159 after every block was searched \u2014 the city\u2019s deadliest fire in decades.",
    },
    {
        "kicker": "LEBANON \u00b7 ISRAEL",
        "color": TEAL,
        "icon": "talks",
        "headline": "First direct talks in decades",
        "body": "Civilian envoys from Lebanon and Israel met at the UN base in Naqoura, under a US-backed ceasefire mechanism.",
    },
    {
        "kicker": "SYRIA",
        "color": GOLD,
        "icon": "embassy",
        "headline": "Embassy reopens; US clears aid",
        "body": "Damascus reopened its embassy in Ankara after 14 years, as Washington cleared Syria to receive US military aid.",
    },
    {
        "kicker": "UNITED STATES",
        "color": BLUE,
        "icon": "document",
        "headline": "Epstein files bill goes to Trump",
        "body": "The Senate unanimously passed a bill letting survivors and states sue for withheld Epstein files. Trump has not said if he will sign.",
    },
    {
        "kicker": "CHINA \u00b7 NORTH KOREA",
        "color": RED,
        "icon": "train",
        "headline": "Kim\u2019s state visit rolls on",
        "body": "Kim Jong Un\u2019s first state visit to China \u2014 red carpet and 21-gun salutes \u2014 stretched into a third day in Beijing.",
    },
    {
        "kicker": "UKRAINE",
        "color": TEAL,
        "icon": "shield",
        "headline": "Kyiv pleads for Patriots",
        "body": "Ukraine appealed for more air defences as 60 Patriot interceptors awaited Pentagon approval.",
    },
]


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning lines that fit `width` pixels."""
    lines = []
    for para in text.split("\n"):
        words, cur = para.split(), ""
        for w in words:
            trial = f"{cur} {w}".strip()
            if draw.textlength(trial, font=fnt) <= width:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
    return lines


def draw_icon(d, kind, cx, cy, color, s=18):
    """Small pictogram centred at (cx, cy), inside a ~2*s box."""
    if kind == "flame":
        d.polygon(
            [
                (cx, cy - s),
                (cx + s * 0.62, cy - s * 0.1),
                (cx + s * 0.45, cy + s * 0.55),
                (cx + s * 0.95, cy + s * 0.35),
                (cx + s * 0.55, cy + s),
                (cx - s * 0.55, cy + s),
                (cx - s * 0.95, cy + s * 0.35),
                (cx - s * 0.45, cy + s * 0.55),
                (cx - s * 0.62, cy - s * 0.1),
            ],
            fill=(226, 88, 34),
        )
        d.polygon(
            [(cx, cy - s * 0.35), (cx + s * 0.3, cy + s * 0.25), (cx, cy + s * 0.7), (cx - s * 0.3, cy + s * 0.25)],
            fill=(245, 196, 66),
        )
    elif kind == "talks":
        d.ellipse([cx - s, cy - s * 0.45, cx - s * 0.05, cy + s * 0.5], outline=color, width=5)
        d.ellipse([cx + s * 0.05, cy - s * 0.45, cx + s, cy + s * 0.5], outline=(36, 84, 160), width=5)
        d.line([cx - s * 0.75, cy + s * 0.72, cx + s * 0.75, cy + s * 0.72], fill=color, width=5)
    elif kind == "embassy":
        d.rectangle([cx - s, cy - s * 0.1, cx + s, cy + s * 0.85], fill=color)
        d.polygon([(cx - s - 4, cy - s * 0.1), (cx, cy - s * 0.75), (cx + s + 4, cy - s * 0.1)], fill=color)
        d.rectangle([cx - s * 0.55, cy + s * 0.15, cx - s * 0.2, cy + s * 0.85], fill=PAPER)
        d.rectangle([cx + s * 0.2, cy + s * 0.15, cx + s * 0.55, cy + s * 0.85], fill=PAPER)
        d.line([cx + s * 0.7, cy - s * 0.75, cx + s * 0.7, cy - s * 1.05], fill=INK, width=3)
        d.polygon([(cx + s * 0.7, cy - s * 1.05), (cx + s * 1.15, cy - s * 0.93), (cx + s * 0.7, cy - s * 0.8)], fill=RED)
    elif kind == "document":
        d.polygon(
            [
                (cx - s * 0.7, cy - s),
                (cx + s * 0.35, cy - s),
                (cx + s * 0.75, cy - s * 0.6),
                (cx + s * 0.75, cy + s),
                (cx - s * 0.7, cy + s),
            ],
            fill=(255, 255, 255),
            outline=INK,
        )
        d.polygon(
            [(cx + s * 0.35, cy - s), (cx + s * 0.75, cy - s * 0.6), (cx + s * 0.35, cy - s * 0.6)],
            fill=(200, 205, 215),
        )
        for i, y in enumerate([-0.45, -0.05, 0.35]):
            d.line([cx - s * 0.45, cy + s * y, cx + s * 0.5, cy + s * y], fill=color, width=4)
    elif kind == "train":
        d.rounded_rectangle([cx - s, cy - s * 0.55, cx + s, cy + s * 0.45], radius=10, fill=color)
        d.rectangle([cx - s * 0.7, cy - s * 0.3, cx - s * 0.1, cy + s * 0.1], fill=PAPER)
        d.rectangle([cx + s * 0.1, cy - s * 0.3, cx + s * 0.7, cy + s * 0.1], fill=PAPER)
        d.ellipse([cx - s * 0.65, cy + s * 0.5, cx - s * 0.25, cy + s * 0.9], fill=INK)
        d.ellipse([cx + s * 0.25, cy + s * 0.5, cx + s * 0.65, cy + s * 0.9], fill=INK)
        d.line([cx - s, cy + s * 0.95, cx + s, cy + s * 0.95], fill=INK, width=4)
    elif kind == "shield":
        d.polygon(
            [
                (cx, cy - s),
                (cx + s * 0.85, cy - s * 0.6),
                (cx + s * 0.85, cy + s * 0.15),
                (cx, cy + s),
                (cx - s * 0.85, cy + s * 0.15),
                (cx - s * 0.85, cy - s * 0.6),
            ],
            fill=color,
        )
        d.line([cx - s * 0.4, cy, cx - s * 0.05, cy + s * 0.4, cx + s * 0.5, cy - s * 0.45], fill=(255, 255, 255), width=6)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.rectangle([0, 0, W, 148], fill=INK)
    d.text((W // 2, 30), "THE WORLD IN ONE PICTURE", font=F_SUB, fill=(214, 196, 150), anchor="ma")
    d.text((W // 2, 62), "THURSDAY 3 DECEMBER 2026", font=F_TITLE, fill=(255, 253, 247), anchor="ma")
    d.line([28, 140, W - 28, 140], fill=RED, width=4)
    d.text(
        (W // 2, 156),
        "Six stories that made the day \u2014 from Hong Kong to Washington",
        font=F_SUB,
        fill=MUTED,
        anchor="ma",
    )

    # ---- story grid: 2 columns x 3 rows ----
    mx, gx, gy = 28, 18, 16
    top = 196
    pw = (W - 2 * mx - gx) // 2
    ph = (H - top - 52 - 2 * gy) // 3
    for i, st in enumerate(STORIES):
        x = mx + (i % 2) * (pw + gx)
        y = top + (i // 2) * (ph + gy)
        d.rounded_rectangle([x, y, x + pw, y + ph], radius=10, fill=CARD, outline=INK, width=2)
        # kicker chip, sized to its text
        chip_w = int(d.textlength(st["kicker"], font=F_KICK)) + 24
        d.rounded_rectangle([x + 16, y + 14, x + 16 + chip_w, y + 44], radius=6, fill=st["color"])
        d.text((x + 28, y + 19), st["kicker"], font=F_KICK, fill=(255, 255, 255))
        # pictogram at the right of the kicker row, clear of the headline
        draw_icon(d, st["icon"], x + pw - 44, y + 29, st["color"])
        # headline (2 lines max)
        head_lines = wrap(d, st["headline"], F_HEAD, pw - 32)[:2]
        hy = y + 56
        for ln in head_lines:
            d.text((x + 16, hy), ln, font=F_HEAD, fill=INK)
            hy += 36
        # body
        body_lines = wrap(d, st["body"], F_BODY, pw - 32)[:4]
        by = hy + 8
        for ln in body_lines:
            d.text((x + 16, by), ln, font=F_BODY, fill=(52, 58, 74))
            by += 25
        # story number
        d.text((x + pw - 22, y + ph - 28), str(i + 1), font=F_NUM, fill=MUTED, anchor="ra")

    # ---- footer ----
    d.line([28, H - 44, W - 28, H - 44], fill=INK, width=2)
    d.text(
        (28, H - 36),
        "Reported on 3 December 2026  \u00b7  Sources: Reuters, AFP, CNN, AP",
        font=F_FOOT,
        fill=MUTED,
    )
    d.text((W - 28, H - 36), "One day. One picture.", font=F_FOOT, fill=RED, anchor="ra")

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
