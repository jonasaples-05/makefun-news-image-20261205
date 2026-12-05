#!/usr/bin/env python3
"""Render the 5 December 2026 world-news front page to entry.png.

Deterministic, offline, standard library + Pillow only. All text is
hard-coded below; nothing is read from the clock or the network, so
every run writes identical bytes.
"""
import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
NAVY = (13, 27, 62)
RED = (198, 40, 40)
INK = (20, 20, 30)
GREY = (90, 90, 100)
CARD = (255, 255, 255)
BORDER = (200, 200, 205)
BG = (245, 245, 247)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
F_BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
F_REG = os.path.join(FONT_DIR, "DejaVuSans.ttf")
F_SERIF_BOLD = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Wrap text to fit `width` pixels, returning a list of lines."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_icon(draw, kind, x, y, s):
    """Draw a small flat icon of side `s` at (x, y)."""
    c = NAVY
    if kind == "island":
        # Island with a palm: simple coastline, hill and sun.
        draw.ellipse([x + s * 0.62, y + s * 0.05, x + s * 0.92, y + s * 0.35],
                     fill=(230, 170, 60))
        draw.polygon([(x + s * 0.05, y + s * 0.85), (x + s * 0.35, y + s * 0.35),
                      (x + s * 0.60, y + s * 0.85)], fill=(60, 120, 70))
        draw.polygon([(x + s * 0.35, y + s * 0.85), (x + s * 0.70, y + s * 0.45),
                      (x + s * 0.95, y + s * 0.85)], fill=(40, 95, 60))
        draw.rectangle([x, y + s * 0.85, x + s, y + s * 0.95], fill=(70, 130, 170))
    elif kind == "atom":
        # Atom: nucleus and three tilted elliptical orbits.
        import math
        cx, cy = x + s / 2, y + s / 2
        rx, ry = s * 0.40, s * 0.16
        for ang in (0, 60, 120):
            th = math.radians(ang)
            pts = []
            for k in range(49):
                t = 2 * math.pi * k / 48
                px = rx * math.cos(t)
                py = ry * math.sin(t)
                pts.append((cx + px * math.cos(th) - py * math.sin(th),
                            cy + px * math.sin(th) + py * math.cos(th)))
            draw.line(pts, fill=c, width=3)
        draw.ellipse([cx - s * 0.10, cy - s * 0.10, cx + s * 0.10, cy + s * 0.10],
                     fill=RED)
    elif kind == "dome":
        # Capitol dome: base, columns, dome, flag.
        draw.rectangle([x + s * 0.08, y + s * 0.78, x + s * 0.92, y + s * 0.88],
                       fill=c)
        for i in range(5):
            cx0 = x + s * (0.14 + i * 0.17)
            draw.rectangle([cx0, y + s * 0.55, cx0 + s * 0.07, y + s * 0.78],
                           fill=c)
        draw.rectangle([x + s * 0.08, y + s * 0.48, x + s * 0.92, y + s * 0.55],
                       fill=c)
        draw.pieslice([x + s * 0.28, y + s * 0.10, x + s * 0.72, y + s * 0.55],
                      180, 360, fill=c)
        draw.rectangle([x + s * 0.48, y + s * 0.02, x + s * 0.52, y + s * 0.12],
                       fill=c)
        draw.polygon([(x + s * 0.52, y + s * 0.02), (x + s * 0.70, y + s * 0.06),
                      (x + s * 0.52, y + s * 0.10)], fill=RED)
    elif kind == "train":
        # High-speed train front.
        draw.rounded_rectangle([x + s * 0.05, y + s * 0.20, x + s * 0.95,
                                y + s * 0.78], radius=int(s * 0.12), fill=c)
        draw.polygon([(x + s * 0.30, y + s * 0.28), (x + s * 0.70, y + s * 0.28),
                      (x + s * 0.60, y + s * 0.48), (x + s * 0.40, y + s * 0.48)],
                     fill=(255, 255, 255))
        draw.rectangle([x + s * 0.15, y + s * 0.58, x + s * 0.38, y + s * 0.68],
                       fill=(255, 255, 255))
        draw.rectangle([x + s * 0.62, y + s * 0.58, x + s * 0.85, y + s * 0.68],
                       fill=(255, 255, 255))
        draw.ellipse([x + s * 0.18, y + s * 0.80, x + s * 0.32, y + s * 0.94],
                     fill=(40, 40, 40))
        draw.ellipse([x + s * 0.68, y + s * 0.80, x + s * 0.82, y + s * 0.94],
                     fill=(40, 40, 40))
        draw.line([x, y + s * 0.94, x + s, y + s * 0.94], fill=GREY, width=3)
    elif kind == "chart":
        # Rising bar chart with an arrow.
        bars = [(0.08, 0.55), (0.30, 0.42), (0.52, 0.30), (0.74, 0.14)]
        for bx, bh in bars:
            draw.rectangle([x + s * bx, y + s * bh, x + s * (bx + 0.14),
                            y + s * 0.85], fill=c)
        draw.line([x + s * 0.05, y + s * 0.55, x + s * 0.35, y + s * 0.40,
                   x + s * 0.60, y + s * 0.28, x + s * 0.92, y + s * 0.08],
                  fill=RED, width=4)
        draw.polygon([(x + s * 0.92, y + s * 0.08), (x + s * 0.78, y + s * 0.06),
                      (x + s * 0.86, y + s * 0.20)], fill=RED)
        draw.line([x, y + s * 0.90, x + s, y + s * 0.90], fill=GREY, width=3)
    elif kind == "coin":
        # Coin with a bold B.
        draw.ellipse([x + s * 0.05, y + s * 0.05, x + s * 0.95, y + s * 0.95],
                     fill=(230, 170, 60), outline=(160, 110, 20), width=3)
        bf = font(F_BOLD, int(s * 0.58))
        draw.text((x + s * 0.5, y + s * 0.52), "B", font=bf, fill=(120, 80, 10),
                  anchor="mm")


STORIES = [
    ("PAPUA", "island",
     "62 killed in Papua unrest",
     "Police say 62 dead, 69 hurt; worst toll in Wamena."),
    ("RUSSIA", "atom",
     "Blast kills 5 at nuclear centre",
     "Gunpowder charge detonates at Sarov; no radiation risk."),
    ("USA", "dome",
     "Bolton jailed for 6 months",
     "Ex-Trump adviser sentenced; fined $2.25 million."),
    ("CHINA", "train",
     "Kim's first state visit to China",
     "Kim travels by armoured train to meet Xi in Beijing."),
    ("INDIA", "chart",
     "India raises rates to 6%",
     "Repo rate up 50 bps as inflation tops 6%."),
    ("MARKETS", "coin",
     "Bitcoin drops below $50,000",
     "Crypto slide deepens on encryption-security fears."),
]


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # Masthead.
    d.rectangle([0, 0, W, 132], fill=NAVY)
    title_f = font(F_SERIF_BOLD, 74)
    d.text((W / 2, 62), "WORLD NEWS", font=title_f, fill=(255, 255, 255),
           anchor="mm")
    date_f = font(F_REG, 30)
    d.text((W / 2, 112), "Saturday, 5 December 2026", font=date_f,
           fill=(255, 255, 255), anchor="mm")
    d.rectangle([0, 132, W, 140], fill=RED)

    # Story grid: 2 columns x 3 rows.
    margin, gap = 32, 22
    top = 164
    card_w = (W - 2 * margin - gap) // 2
    card_h = (H - top - margin - 2 * gap) // 3
    pad = 22
    icon_s = 48

    kick_f = font(F_BOLD, 20)
    head_f = font(F_BOLD, 34)
    body_f = font(F_REG, 22)

    for i, (kicker, icon, headline, summary) in enumerate(STORIES):
        row, col = divmod(i, 2)
        x0 = margin + col * (card_w + gap)
        y0 = top + row * (card_h + gap)
        x1, y1 = x0 + card_w, y0 + card_h
        d.rectangle([x0, y0, x1, y1], fill=CARD, outline=BORDER, width=2)
        d.line([x0, y1, x1, y1], fill=RED, width=3)

        ix, iy = x0 + pad, y0 + pad - 6
        draw_icon(d, icon, ix, iy, icon_s)

        tx = x0 + pad
        ty = iy + icon_s + 8
        d.text((tx, ty), kicker, font=kick_f, fill=INK)
        d.line([tx, ty + 28, tx + d.textlength(kicker, font=kick_f),
                ty + 28], fill=RED, width=3)

        hy = ty + 38
        lines = wrap(d, headline, head_f, card_w - 2 * pad)
        for ln in lines[:2]:
            d.text((tx, hy), ln, font=head_f, fill=INK)
            hy += 41
        hy = ty + 38 + 2 * 41  # reserve two headline lines

        sy = hy + 4
        slines = wrap(d, summary, body_f, card_w - 2 * pad)
        for ln in slines[:2]:
            d.text((tx, sy), ln, font=body_f, fill=(40, 40, 50))
            sy += 28

    img.save(OUT, format="PNG", optimize=True)
    print(f"wrote {OUT} ({os.path.getsize(OUT)} bytes)")


if __name__ == "__main__":
    main()
