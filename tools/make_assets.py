#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL only, offline, deterministic).

Draws the small-worlds shelf: orbs sized by diameter resting on violet
planks grouped by region, mirroring the real dark glass/neon UI.
"""
import math, os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ACCENT = "#c4b5fd"; ACCENT2 = "#818cf8"


def font(size, bold=False):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else \
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p, size) if os.path.exists(p) else ImageFont.load_default()


def hx(c):
    return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))


SHELVES = [
    ("PLUTINOS", [("Pluto", 2377, "#c4b5fd"), ("Orcus", 910, "#a78bfa")]),
    ("KUIPER BELT", [("Haumea", 1560, "#818cf8"), ("Makemake", 1430, "#818cf8"),
                     ("Quaoar", 1090, "#6366f1"), ("Salacia", 846, "#6366f1")]),
    ("SCATTERED + DETACHED", [("Eris", 2326, "#f472b6"), ("Gonggong", 1230, "#ec4899"),
                              ("Sedna", 995, "#38bdf8"), ("Ceres", 940, "#fbbf24")]),
]


def frame(t=0.0):
    W, H = 1200, 750
    img = Image.new("RGB", (W, H), (13, 8, 25))
    d = ImageDraw.Draw(img, "RGBA")
    for y in range(H):
        d.line([(0, y), (W, y)], fill=(int(13 + 16 * y / H), int(8 + 10 * y / H),
                                        int(25 + 34 * y / H)))
    d.ellipse([-200, -240, 420, 320], fill=hx(ACCENT) + (52,))
    d.ellipse([840, 430, 1380, 920], fill=hx(ACCENT2) + (46,))
    for i in range(70):  # fixed star field
        x = (i * 173) % W; y = (i * 97) % H
        r = 1 + (i % 3)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 90 + (i % 5) * 28))
    d.rounded_rectangle([48, 34, 620, 92], 28, fill=(255, 255, 255, 18),
                        outline=hx(ACCENT) + (120,))
    d.text((72, 48), "ARA 1454 · Dwarf Planets Atlas", font=font(25, True),
           fill=(243, 239, 255))
    for i, lab in enumerate(["EN", "PT", "ES"]):
        x = 930 + i * 72
        d.rounded_rectangle([x, 34, x + 60, 92], 28,
                            fill=hx(ACCENT) if i == 0 else (255, 255, 255, 20))
        d.text((x + 16, 50), lab, font=font(20, True),
               fill=(30, 16, 51) if i == 0 else (221, 214, 254))
    d.text((52, 112), "Small worlds shelf · diameter filter", font=font(29, True),
           fill=(243, 239, 255))
    # shelf panel
    d.rounded_rectangle([48, 168, 800, 706], 30, fill=(255, 255, 255, 14),
                        outline=hx(ACCENT) + (90,), width=2)
    for si, (label, worlds) in enumerate(SHELVES):
        top = 196 + si * 172
        plank_y = top + 118
        d.text((76, top), label, font=font(17, True), fill=hx(ACCENT))
        x = 96
        for name, diam, col in worlds:
            r = int(16 + math.sqrt(diam) * 0.78 * (0.94 + 0.06 * t))
            cx = x + r
            cy = plank_y - r
            d.ellipse([cx - r - 7, cy - r - 7, cx + r + 7, cy + r + 7],
                      fill=hx(col) + (42,))
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=hx(col),
                      outline=(255, 255, 255), width=2)
            d.ellipse([cx - r * 0.55, cy - r * 0.62, cx - r * 0.05, cy - r * 0.12],
                      fill=(255, 255, 255, 110))
            tw = d.textlength(name, font=font(17, True))
            d.text((cx - tw / 2, plank_y + 12), name, font=font(17, True),
                   fill=(243, 239, 255))
            x += 2 * r + 56
        d.rounded_rectangle([72, plank_y, 776, plank_y + 10], 5, fill=(109, 90, 168))
    cards = [("WORLDS", "10"), ("LARGEST", "Pluto"), ("MEAN", "1370 km"),
             ("MOONS", "13")]
    for i, (lab, val) in enumerate(cards):
        y = 168 + i * 138
        d.rounded_rectangle([824, y, 1152, y + 120], 28, fill=(255, 255, 255, 16),
                            outline=hx(ACCENT) + (80,))
        d.text((852, y + 18), lab, font=font(18, True), fill=hx(ACCENT))
        d.text((852, y + 50), val, font=font(40, True), fill=(255, 255, 255))
    return img


def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(0.35).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(i / 11) for i in range(12)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=140, loop=0)
    print("assets ok")


if __name__ == "__main__":
    main()
