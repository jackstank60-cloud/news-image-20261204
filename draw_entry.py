#!/usr/bin/env python3
"""Generate the entry image for the make.fun bounty
"Sum up 4 December's world news in one image".

Deterministic: no network, no clock, no randomness. Running this
script twice writes byte-identical PNG files.

Output: /output/entry.png when /output exists (the bounty harness),
otherwise output/entry.png next to this file.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

# Colours (fixed)
PAPER = (247, 243, 234)
NAVY = (20, 33, 61)
NAVY_LIGHT = (31, 48, 84)
INK = (24, 24, 24)
GREY = (90, 90, 90)
CARD = (255, 255, 255)
CARD_LINE = (210, 205, 192)
RED = (178, 34, 34)
TEAL = (0, 122, 110)
BLUE = (32, 90, 160)
AMBER = (176, 124, 0)
PURPLE = (104, 68, 160)
GREEN = (46, 125, 50)

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")
SERIF_B = str(FONT_DIR / "DejaVuSerif-Bold.ttf")
SANS = str(FONT_DIR / "DejaVuSans.ttf")
SANS_B = str(FONT_DIR / "DejaVuSans-Bold.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_width):
    """Greedy word wrap, deterministic."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_icon(draw, kind, cx, cy, r, colour):
    """Simple geometric icon inside a coloured circle."""
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=colour)
    w = (255, 255, 255)
    if kind == "chart":  # bars
        for i, h in enumerate((14, 24, 34)):
            x0 = cx - 18 + i * 13
            draw.rectangle([x0, cy + 16 - h, x0 + 8, cy + 16], fill=w)
    elif kind == "rain":  # drop
        draw.polygon([(cx, cy - 20), (cx + 13, cy + 2), (cx - 13, cy + 2)], fill=w)
        draw.ellipse([cx - 13, cy - 2, cx + 13, cy + 18], fill=w)
    elif kind == "burst":  # explosion / strike
        pts = []
        for i in range(12):
            ang = i * 30
            rad = 22 if i % 2 == 0 else 10
            import math

            pts.append((cx + rad * math.cos(math.radians(ang)),
                        cy + rad * math.sin(math.radians(ang))))
        draw.polygon(pts, fill=w)
    elif kind == "person":  # head + shoulders
        draw.ellipse([cx - 9, cy - 19, cx + 9, cy - 1], fill=w)
        draw.pieslice([cx - 17, cy - 2, cx + 17, cy + 24], 180, 360, fill=w)
    elif kind == "chip":  # AI chip
        draw.rectangle([cx - 14, cy - 14, cx + 14, cy + 14], outline=w, width=3)
        draw.rectangle([cx - 5, cy - 5, cx + 5, cy + 5], fill=w)
        for dx in (-18, 0, 18):
            draw.line([cx + dx, cy - 14, cx + dx, cy - 20], fill=w, width=3)
            draw.line([cx + dx, cy + 14, cx + dx, cy + 20], fill=w, width=3)
    elif kind == "market":  # falling line
        draw.line([(cx - 20, cy - 12), (cx - 6, cy + 2), (cx + 6, cy - 6),
                   (cx + 20, cy + 12)], fill=w, width=4)
        draw.polygon([(cx + 20, cy + 12), (cx + 12, cy + 12), (cx + 20, cy + 4)], fill=w)


CARDS = [
    ("ECONOMY", "OECD lifts world growth to 3.2%",
     "Growth for 2026 was raised to 3.2%, and to 3.3% in 2027-28, "
     "despite an energy shock. AI investment is the main driver.",
     "+3.2% in 2026", "chart", BLUE),
    ("GAZA", "Storm floods Gaza shelters",
     "Winter rain flooded tents across Gaza: over 2,800 shelters hit, "
     "300,000 displaced people need shelter, and the UN urged aid access.",
     "2,800+ shelters hit", "rain", TEAL),
    ("UKRAINE", "Kyiv struck as NATO meets",
     "Russian strikes hit Kyiv, including a shopping centre, killing "
     "at least four people. NATO foreign ministers met in Brussels.",
     "4 killed in Kyiv", "burst", RED),
    ("LEADERSHIP", "Lagarde to lead World Economic Forum",
     "Christine Lagarde was elected chair of the World Economic "
     "Forum, taking over in March 2027 and stepping down early as "
     "ECB president.",
     "Takes over Mar 2027", "person", PURPLE),
    ("TECH / AI", "A busy day for new AI models",
     "MiniMax released its M4 model, Google open-sourced MedGemma 2, "
     "and China Telecom launched Xing 4.1, trained on domestic chips.",
     "3 major launches", "chip", GREEN),
    ("MARKETS", "Chips and AI stocks in focus",
     "Nvidia's CEO told the US Senate that computers with Nvidia "
     "chips are being smuggled. Oracle fell 7.8% as OpenAI missed "
     "its target.",
     "Oracle -7.8%", "market", AMBER),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # --- Masthead ---
    d.rectangle([0, 0, W, 168], fill=NAVY)
    d.text((48, 22), "THE WORLD IN ONE PAGE", font=font(SANS_B, 26),
           fill=(255, 214, 90))
    d.text((48, 54), "Friday 4 December 2026", font=font(SERIF_B, 50),
           fill=(255, 255, 255))
    d.text((48, 124), "Six stories that defined the day  |  World news, 4 Dec 2026",
           font=font(SANS, 24), fill=(200, 208, 224))
    # date badge, right side
    d.rectangle([828, 28, 976, 140], outline=(255, 214, 90), width=3)
    d.text((902, 44), "4", font=font(SERIF_B, 56), fill=(255, 255, 255),
           anchor="ma")
    d.text((902, 106), "DEC 2026", font=font(SANS_B, 20),
           fill=(255, 214, 90), anchor="ma")

    # --- Cards: 2 columns x 3 rows ---
    margin, gap = 32, 16
    cw = (W - 2 * margin - gap) // 2
    ch = 252
    top0 = 184
    for i, (tag, head, body, stat, icon, colour) in enumerate(CARDS):
        row, col = divmod(i, 2)
        x0 = margin + col * (cw + gap)
        y0 = top0 + row * (ch + gap)
        x1, y1 = x0 + cw, y0 + ch
        d.rectangle([x0, y0, x1, y1], fill=CARD, outline=CARD_LINE, width=2)
        d.rectangle([x0, y0, x1, y0 + 8], fill=colour)
        # icon
        draw_icon(d, icon, x0 + 52, y0 + 62, 30, colour)
        # tag + headline
        d.text((x0 + 96, y0 + 26), tag, font=font(SANS_B, 20), fill=colour)
        for j, line in enumerate(wrap(d, head, font(SANS_B, 27), cw - 112)):
            d.text((x0 + 96, y0 + 52 + j * 32), line, font=font(SANS_B, 27),
                   fill=INK)
        # body
        by = y0 + 118
        for j, line in enumerate(wrap(d, body, font(SANS, 20), cw - 40)):
            d.text((x0 + 20, by + j * 23), line, font=font(SANS, 20),
                   fill=(52, 52, 52))
        # stat strip
        d.rectangle([x0, y1 - 38, x1, y1], fill=(244, 241, 234))
        d.text((x0 + 20, y1 - 30), stat, font=font(SANS_B, 21), fill=colour)

    # --- Footer (single line, inside the canvas) ---
    fy = 192 + 3 * ch + 2 * gap + 18
    d.text((48, fy), "Sources: OECD  •  UN News  •  Reuters  •  Xinhua  •  Al Jazeera  —  all events Fri 4 Dec 2026",
           font=font(SANS, 18), fill=GREY)

    out_dir = Path("/output") if Path("/output").is_dir() else Path(__file__).resolve().parent / "output"
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.png"
    img.save(out, format="PNG")
    print(f"Wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
