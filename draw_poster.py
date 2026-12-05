#!/usr/bin/env python3
"""Draw the 5 December 2026 world-news poster (1024x1024 PNG).

Run once, in this session, to produce entry.png. The entry program
(main.py) only copies that file to /output/entry.png; it never runs
this script, so the poster is a fixed, deterministic artifact.

Stories below were all first reported on Saturday 5 December 2026
(checked against live news wires the morning of the build):
  1. Papua unrest in Indonesia: at least 62 killed.
  2. Blast at Russia's Sarov nuclear research centre: five dead.
  3. Russian strikes on Kyiv: 25 killed, German embassy damaged.
  4. Christine Lagarde elected chair of the World Economic Forum.
  5. John Bolton sentenced to six months in prison (US).
  6. Also today: RBI lifts India's repo rate to 6%; Kim Jong Un
     returns home after his China state visit; Bitcoin slides ~14%
     on encryption worries; Ebola cases pass 12,500.
"""

import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (247, 243, 234)      # warm newsprint
INK = (20, 24, 32)           # near-black
NAVY = (18, 33, 61)          # masthead
RED = (178, 34, 34)          # kicker / rules
GOLD = (201, 162, 39)        # date line
GREY = (90, 90, 88)
CARD = (255, 255, 255)
LINE = (200, 192, 175)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_REG = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning a list of lines fitting `width` px."""
    lines, cur = [], ""
    for word in text.split():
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


def para(draw, xy, text, fnt, fill, width, leading):
    """Draw a wrapped paragraph; return the y just below it."""
    x, y = xy
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def kicker(draw, x, y, text, size=25):
    fnt = font(SANS_BOLD, size)
    draw.text((x, y), text, font=fnt, fill=RED)
    return y + size + 8


def card(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=CARD, outline=LINE, width=2)
    return x + 24, y + 20, w - 48


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead -------------------------------------------------
    d.rectangle([0, 0, W, 148], fill=NAVY)
    d.rectangle([0, 148, W, 156], fill=RED)
    title = font(SERIF, 66)
    d.text((512, 18), "THE WORLD IN ONE PAGE", font=title, fill=(255, 255, 255),
           anchor="ma")
    date_f = font(SANS_BOLD, 34)
    d.text((512, 96), "SATURDAY  •  5 DECEMBER 2026", font=date_f, fill=GOLD,
           anchor="ma")

    # ---- Lead story: Papua ---------------------------------------
    lx, ly, lw, lh = 32, 172, 960, 228
    d.rectangle([lx, ly, lx + lw, ly + lh], fill=CARD, outline=LINE, width=2)
    d.rectangle([lx, ly, lx + 14, ly + lh], fill=RED)
    x = lx + 40
    y = kicker(d, x, ly + 18, "INDONESIA  —  LEAD STORY", 26)
    head = font(SERIF, 58)
    y = para(d, (x, y), "62 killed as unrest sweeps Papua",
             head, INK, lw - 80, 64) + 6
    body = font(SERIF_REG, 29)
    para(d, (x, y),
         "At least 62 people have died in days of violence across "
         "Indonesia's Papua region, police said, as unrest flared "
         "around the independence anniversary.",
         body, (60, 60, 60), lw - 80, 38)

    # ---- 2x2 story grid ------------------------------------------
    stories = [
        ("RUSSIA",
         "Blast at nuclear centre kills five",
         "A fire at the Sarov nuclear research centre killed five "
         "staff after a charge detonated. Officials say there is "
         "no radiation risk."),
        ("UKRAINE",
         "Strikes on Kyiv kill 25",
         "Russian airstrikes killed 25 people in the Ukrainian "
         "capital and damaged the German embassy building in "
         "downtown Kyiv."),
        ("WORLD ECONOMY",
         "Lagarde to chair World Economic Forum",
         "Christine Lagarde, president of the European Central "
         "Bank, was elected chair of the WEF by its board of "
         "trustees."),
        ("UNITED STATES",
         "Bolton jailed for six months",
         "Former Trump national security adviser John Bolton was "
         "sentenced to six months in prison for mishandling "
         "classified information."),
    ]
    gx, gy, gw, gh, gap = 32, 416, 472, 224, 16
    for i, (kick, head_txt, body_txt) in enumerate(stories):
        cx = gx + (i % 2) * (gw + gap)
        cy = gy + (i // 2) * (gh + gap)
        ix, iy, iw = card(d, cx, cy, gw, gh)
        yy = kicker(d, ix, iy, kick, 23)
        yy = para(d, (ix, yy), head_txt, font(SERIF, 32), INK, iw, 36) + 4
        para(d, (ix, yy), body_txt, font(SERIF_REG, 22), (60, 60, 60), iw, 27)

    # ---- Also today strip -----------------------------------------
    ay = 892
    d.rectangle([32, ay, 992, ay + 88], fill=NAVY)
    d.text((52, ay + 10), "ALSO TODAY", font=font(SANS_BOLD, 24), fill=GOLD)
    para(d, (52, ay + 40),
         "India's central bank lifts its rate to 6%  •  Kim Jong Un "
         "returns home after his China visit  •  Bitcoin slides ~14%  "
         "•  Ebola cases pass 12,500",
         font(SANS, 21), (255, 255, 255), 920, 24)

    # ---- Footer ----------------------------------------------------
    d.text((512, 992), "THE WORLD IN ONE PAGE — 5 DECEMBER 2026",
           font=font(SANS_BOLD, 18), fill=GREY, anchor="ma")

    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, img.size, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
