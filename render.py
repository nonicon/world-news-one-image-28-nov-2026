#!/usr/bin/env python3
"""Render the front page for 28 November 2026.

Paints a one-page newspaper front page with Pillow: masthead and date
line, a lead panel on the school blast in Kunar, six story cards with
small flat pictograms, and a ticker of further stories from the day.
All text is set in DejaVu fonts. No photographs or artwork from any
other source are used.
"""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
M = 28  # page margin

PAPER = (247, 243, 234)
INK = (26, 26, 26)
RED = (164, 30, 34)
NAVY = (31, 62, 96)
BLUE = (47, 92, 140)
GOLD = (198, 142, 38)
GREY = (96, 96, 92)
LIGHT = (255, 255, 255)
CARD = (255, 255, 255)
SKY = (183, 214, 232)
MOUNTAIN = (122, 138, 122)
MOUNTAIN2 = (96, 112, 100)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines fitting max_w pixels."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        if not words:
            lines.append("")
            continue
        cur = words[0]
        for w in words[1:]:
            trial = cur + " " + w
            if draw.textlength(trial, font=fnt) <= max_w:
                cur = trial
            else:
                lines.append(cur)
                cur = w
        lines.append(cur)
    return lines


def draw_text_block(draw, x, y, text, fnt, color, max_w, leading=None,
                    max_lines=None):
    """Draw wrapped text; return the y just below the last line."""
    if leading is None:
        leading = int(fnt.size * 1.28)
    lines = wrap(draw, text, fnt, max_w)
    if max_lines is not None and len(lines) > max_lines:
        lines = lines[:max_lines]
        lines[-1] = lines[-1].rstrip() + " …"
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


# ---------------------------------------------------------------- pictograms

def pic_drones(d, x, y, s):
    """Three small quadcopter drones over a horizon line."""
    d.line([(x, y + s * 0.78), (x + s, y + s * 0.78)], fill=INK, width=4)
    for cx, cy, r in ((0.22, 0.30, 0.16), (0.55, 0.16, 0.13), (0.80, 0.38, 0.15)):
        px, py = x + s * cx, y + s * cy
        d.line([(px - s * r, py), (px + s * r, py)], fill=INK, width=4)
        d.line([(px - s * 0.45 * r, py + s * 0.10), (px + s * 0.45 * r, py + s * 0.10)],
               fill=INK, width=3)
        d.ellipse([px - s * 0.10, py + s * 0.10, px + s * 0.10, py + s * 0.30],
                  fill=INK)


def pic_ballot(d, x, y, s):
    """A ballot box with a ballot paper going in."""
    d.rectangle([x + s * 0.12, y + s * 0.52, x + s * 0.88, y + s * 0.92],
                fill=NAVY)
    d.rectangle([x + s * 0.30, y + s * 0.42, x + s * 0.70, y + s * 0.52],
                fill=NAVY)
    d.polygon([(x + s * 0.38, y + s * 0.10), (x + s * 0.62, y + s * 0.10),
               (x + s * 0.58, y + s * 0.46), (x + s * 0.42, y + s * 0.46)],
              fill=LIGHT, outline=INK)
    d.line([(x + s * 0.45, y + s * 0.28), (x + s * 0.50, y + s * 0.34),
            (x + s * 0.58, y + s * 0.20)], fill=RED, width=4)


def pic_plane(d, x, y, s):
    """A jet in side view above a small island with a flag."""
    # fuselage
    d.ellipse([x + s * 0.08, y + s * 0.30, x + s * 0.92, y + s * 0.46],
              fill=INK)
    # tail fin and wing
    d.polygon([(x + s * 0.14, y + s * 0.32), (x + s * 0.22, y + s * 0.12),
               (x + s * 0.30, y + s * 0.32)], fill=INK)
    d.polygon([(x + s * 0.44, y + s * 0.42), (x + s * 0.52, y + s * 0.62),
               (x + s * 0.60, y + s * 0.42)], fill=INK)
    d.ellipse([x + s * 0.30, y + s * 0.78, x + s * 0.70, y + s * 0.90],
              fill=BLUE)
    d.line([(x + s * 0.50, y + s * 0.62), (x + s * 0.50, y + s * 0.78)],
           fill=INK, width=3)
    d.polygon([(x + s * 0.50, y + s * 0.62), (x + s * 0.68, y + s * 0.67),
               (x + s * 0.50, y + s * 0.72)], fill=RED)


def pic_cross(d, x, y, s):
    """A medical cross inside a circle, over a clinic roofline."""
    d.ellipse([x + s * 0.18, y + s * 0.08, x + s * 0.82, y + s * 0.72],
              fill=LIGHT, outline=RED, width=4)
    d.rectangle([x + s * 0.44, y + s * 0.20, x + s * 0.56, y + s * 0.60],
                fill=RED)
    d.rectangle([x + s * 0.30, y + s * 0.34, x + s * 0.70, y + s * 0.46],
                fill=RED)
    d.line([(x + s * 0.08, y + s * 0.88), (x + s * 0.92, y + s * 0.88)],
           fill=INK, width=4)


def pic_parliament(d, x, y, s):
    """A parliament building with a dome and columns."""
    d.polygon([(x + s * 0.30, y + s * 0.38), (x + s * 0.50, y + s * 0.10),
               (x + s * 0.70, y + s * 0.38)], fill=NAVY)
    d.rectangle([x + s * 0.46, y + s * 0.02, x + s * 0.54, y + s * 0.12],
                fill=NAVY)
    d.rectangle([x + s * 0.14, y + s * 0.38, x + s * 0.86, y + s * 0.46],
                fill=NAVY)
    for cx in (0.22, 0.38, 0.54, 0.70, 0.82):
        d.rectangle([x + s * cx - 4, y + s * 0.50, x + s * cx + 4,
                     y + s * 0.82], fill=NAVY)
    d.rectangle([x + s * 0.10, y + s * 0.84, x + s * 0.90, y + s * 0.92],
                fill=NAVY)


def pic_gavel(d, x, y, s):
    """A judge's gavel on its sounding block."""
    d.polygon([(x + s * 0.18, y + s * 0.30), (x + s * 0.62, y + s * 0.10),
               (x + s * 0.72, y + s * 0.26), (x + s * 0.28, y + s * 0.46)],
              fill=INK)
    d.line([(x + s * 0.48, y + s * 0.34), (x + s * 0.78, y + s * 0.78)],
           fill=INK, width=8)
    d.rectangle([x + s * 0.14, y + s * 0.78, x + s * 0.50, y + s * 0.90],
                fill=NAVY)


# ---------------------------------------------------------------- lead picture

def draw_lead_picture(d, x, y, w, h):
    """Schoolhouse in a mountain valley with a rising smoke plume."""
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    # sun
    d.ellipse([x + w - 78, y + 18, x + w - 28, y + 68], fill=GOLD)
    # mountains
    d.polygon([(x, y + h), (x + w * 0.28, y + h * 0.30),
               (x + w * 0.55, y + h)], fill=MOUNTAIN)
    d.polygon([(x + w * 0.35, y + h), (x + w * 0.72, y + h * 0.18),
               (x + w, y + h)], fill=MOUNTAIN2)
    # snow caps
    d.polygon([(x + w * 0.28, y + h * 0.30), (x + w * 0.20, y + h * 0.44),
               (x + w * 0.36, y + h * 0.44)], fill=LIGHT)
    d.polygon([(x + w * 0.72, y + h * 0.18), (x + w * 0.64, y + h * 0.33),
               (x + w * 0.80, y + h * 0.33)], fill=LIGHT)
    # ground
    d.rectangle([x, y + h * 0.78, x + w, y + h], fill=(141, 163, 110))
    # schoolhouse
    bx, by, bw, bh = x + w * 0.10, y + h * 0.52, w * 0.42, h * 0.26
    d.polygon([(bx - 8, by), (bx + bw / 2, by - h * 0.14),
               (bx + bw + 8, by)], fill=RED)
    d.rectangle([bx, by, bx + bw, by + bh], fill=(232, 214, 178),
                outline=INK, width=3)
    d.rectangle([bx + bw * 0.42, by + bh * 0.45, bx + bw * 0.58,
                 by + bh], fill=(92, 62, 40))
    for wx in (0.12, 0.68):
        d.rectangle([bx + bw * wx, by + bh * 0.18, bx + bw * (wx + 0.20),
                     by + bh * 0.42], fill=NAVY, outline=INK, width=2)
    # flag on the roof
    d.line([(bx + bw / 2, by - h * 0.14), (bx + bw / 2, by - h * 0.24)],
           fill=INK, width=3)
    d.polygon([(bx + bw / 2, by - h * 0.24), (bx + bw / 2 + 26, by - h * 0.21),
               (bx + bw / 2, by - h * 0.18)], fill=RED)
    # smoke plume from the depot behind the school
    sx = x + w * 0.70
    for i, (r, dy) in enumerate(((16, 0.56), (22, 0.46), (28, 0.34),
                                 (34, 0.22))):
        shade = 150 + i * 12
        d.ellipse([sx - r, y + h * dy - r, sx + r, y + h * dy + r],
                  fill=(shade, shade, shade))
    # small depot building at the plume base
    d.rectangle([sx - 34, y + h * 0.66, sx + 34, y + h * 0.78],
                fill=(110, 96, 84), outline=INK, width=2)
    d.polygon([(sx - 40, y + h * 0.66), (sx, y + h * 0.56),
               (sx + 40, y + h * 0.66)], fill=(70, 60, 52))


# ---------------------------------------------------------------- page

def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead
    d.line([(M, 16), (W - M, 16)], fill=INK, width=3)
    mast = font(SERIF_B, 56)
    title = "THE WORLD IN ONE PAGE"
    tw = d.textlength(title, font=mast)
    d.text(((W - tw) / 2, 26), title, font=mast, fill=INK)
    # date band
    d.rectangle([M, 96, W - M, 140], fill=RED)
    date_f = font(SANS_B, 32)
    date = "SATURDAY, 28 NOVEMBER 2026"
    dw = d.textlength(date, font=date_f)
    d.text(((W - dw) / 2, 102), date, font=date_f, fill=LIGHT)
    # region line
    reg_f = font(SANS_B, 14)
    regions = "AFGHANISTAN  ·  UKRAINE  ·  AUSTRALIA  ·  TAIWAN  ·  GAZA  ·  GERMANY  ·  KENYA"
    rw = d.textlength(regions, font=reg_f)
    d.text(((W - rw) / 2, 150), regions, font=reg_f, fill=GREY)
    d.line([(M, 172), (W - M, 172)], fill=INK, width=2)

    # ---- lead story
    lead_y, lead_h = 184, 292
    d.rectangle([M, lead_y, W - M, lead_y + lead_h], outline=INK, width=2)
    pic_x, pic_y, pic_w, pic_h = M + 2, lead_y + 2, 372, lead_h - 4
    draw_lead_picture(d, pic_x, pic_y, pic_w, pic_h)
    d.line([(pic_x + pic_w, lead_y), (pic_x + pic_w, lead_y + lead_h)],
           fill=INK, width=2)
    tx = pic_x + pic_w + 20
    twd = W - M - tx - 16
    kicker_f = font(SANS_B, 16)
    d.text((tx, lead_y + 14), "LEAD STORY — AFGHANISTAN", font=kicker_f,
           fill=RED)
    head_f = font(SERIF_B, 40)
    y = draw_text_block(d, tx, lead_y + 42,
                        "Blast beside school kills seven pupils",
                        head_f, INK, twd, leading=46)
    body_f = font(SANS, 18)
    y = draw_text_block(
        d, tx, y + 10,
        "ASADABAD, KUNAR — An explosion at a mining explosives depot "
        "beside a middle school killed seven students and injured up to "
        "99 people on Saturday morning. Officials blamed negligence at "
        "the depot; the toll may rise.",
        body_f, INK, twd, leading=25)
    d.line([(tx, lead_y + lead_h - 40), (W - M - 16, lead_y + lead_h - 40)],
           fill=GREY, width=1)
    foot_f = font(SANS_B, 14)
    draw_text_block(d, tx, lead_y + lead_h - 30,
                    "Seven pupils dead. A depot that never belonged beside "
                    "a school.",
                    foot_f, GREY, twd, leading=18, max_lines=1)

    # ---- six story cards, 3 x 2
    cards = [
        ("UKRAINE", "Record drone night; Kyiv offers Black Sea ceasefire",
         "Russia says it downed 1,246 drones overnight. Kyiv offers a "
         "truce at sea for grain ships.",
         pic_drones, (222, 232, 240)),
        ("AUSTRALIA", "Victoria turns Liberal after 12 years of Labor",
         "Jess Wilson is set to become the first popularly elected female "
         "premier. Ben Carroll concedes.", pic_ballot, (226, 238, 226)),
        ("TAIWAN", "Taiwan votes as China sends warplanes",
         "Voters pick mayors and vote on nuclear power, as 33 Chinese "
         "warplanes circle the island.", pic_plane, (232, 226, 214)),
        ("GAZA", "Israeli strike kills two MSF staff in Gaza City",
         "The army acknowledges the strike. Doctors Without Borders says "
         "17 of its staff have died.",
         pic_cross, (240, 224, 222)),
        ("GERMANY", "Berlin passes record €556bn budget",
         "The Bundestag approves 2027 spending with €210bn of new "
         "borrowing, €12bn of it for Ukraine.",
         pic_parliament, (226, 232, 240)),
        ("KENYA", "Cult leader guilty of 123 deaths",
         "Paul Mackenzie is convicted of manslaughter for telling "
         "followers to fast to death in Shakahola forest.",
         pic_gavel, (238, 232, 222)),
    ]
    grid_y, grid_h = 486, 396
    gap = 16
    cw = (W - 2 * M - 2 * gap) // 3
    ch = (grid_h - gap) // 2
    for i, (kicker, headline, body, pic, tint) in enumerate(cards):
        cx = M + (i % 3) * (cw + gap)
        cy = grid_y + (i // 3) * (ch + gap)
        d.rectangle([cx, cy, cx + cw, cy + ch], fill=CARD, outline=INK,
                    width=2)
        # pictogram band
        d.rectangle([cx + 2, cy + 2, cx + cw - 2, cy + 64], fill=tint)
        pic(d, cx + cw - 74, cy + 8, 56)
        band_f = font(SANS_B, 14)
        d.text((cx + 14, cy + 24), kicker, font=band_f, fill=RED)
        # headline
        hf = font(SANS_B, 19)
        y = draw_text_block(d, cx + 14, cy + 76, headline, hf, INK,
                            cw - 28, leading=23)
        bf = font(SANS, 15)
        draw_text_block(d, cx + 14, y + 6, body, bf, INK, cw - 28,
                        leading=19, max_lines=3)

    # ---- ticker
    tick_y, tick_h = 894, 66
    d.rectangle([M, tick_y, W - M, tick_y + tick_h], fill=NAVY)
    ticker = ("ALSO TODAY  •  Peru: helicopter crash kills eight  •  "
              "Uganda begins Africa's first mRNA Ebola vaccine trial  •  "
              "Spain votes Sunday  •  US disables ship it says breached "
              "Iran blockade  •  Houthi missile down over Riyadh  •  "
              "S&P 500 +1.6%")
    tf = None
    tlines = []
    for size in (15, 14, 13):
        tf = font(SANS_B, size)
        tlines = wrap(d, ticker, tf, W - 2 * M - 32)
        if len(tlines) <= 2:
            break
    for i, line in enumerate(tlines[:2]):
        d.text((M + 16, tick_y + 9 + i * 28), line, font=tf, fill=LIGHT)

    # ---- footer
    d.line([(M, 976), (W - M, 976)], fill=INK, width=2)
    ff = font(SANS, 14)
    foot = ("The world's news of Saturday, 28 November 2026 — every story "
            "reported that day.  ·  make.fun · news-image-20261128")
    fw = d.textlength(foot, font=ff)
    d.text(((W - fw) / 2, 986), foot, font=ff, fill=GREY)

    return img


if __name__ == "__main__":
    img = build()
    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)
