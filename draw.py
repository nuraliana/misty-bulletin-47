#!/usr/bin/env python3
"""Broadsheet Classic — front page of THE WORLD, Saturday 5 December 2026.

Draws entry.png (1024x1024) with PIL only. Every story comes from
RESEARCH.md (36 verified stories of 5 Dec 2026); this page carries the
lead story plus 29 more, 30 stories in total, grouped by region.
Market figures are the Friday 4 December close and are labelled as such.
"""

import textwrap

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
MARGIN = 28
CONTENT_W = W - 2 * MARGIN  # 968

PAPER = (246, 241, 229)
INK = (26, 26, 26)
GREY = (90, 86, 76)
RED = (139, 26, 26)
RULE = (26, 26, 26)
LEAD_BG = (238, 231, 214)
LEAD_BORDER = (120, 110, 88)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap using real pixel widths."""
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


def draw_centered(draw, y, text, fnt, fill=INK):
    draw.text((W / 2, y), text, font=fnt, fill=fill, anchor="ma")


# ---------------------------------------------------------------- stories
# (headline, source) — all verified in RESEARCH.md, 5 December 2026.
SECTIONS = [
    ("AMERICAS", [
        ("Trump signs permitting overhaul", "Reports, 4 Dec"),
        ("Nvidia chief grilled over chip smuggling", "Reports, 4-5 Dec"),
        ("U.S. to tax most EU imports at 15%", "CFR, 4 Dec"),
        ("Four Texas deputies shot; suspect dead", "Reports, 5 Dec"),
        ("FBI arrests Indian gangster in California", "Reports, 5 Dec"),
        ("2026 World Cup draw held in Washington", "Reports, 5 Dec"),
    ]),
    ("EUROPE", [
        ("Strikes kill 25 in Ukraine; embassy hit", "AAP, 5 Dec"),
        ("Blast kills five at nuclear centre in Sarov", "AAP / Reuters, 5 Dec"),
        ("Ukraine hits chemical plant in Stavropol", "Al Jazeera, 5 Dec"),
        ("Germany sends IRIS-T missiles to Ukraine", "Reports, 4 Dec"),
        ("Belgium weighs frozen-assets plan", "Reports, 5 Dec"),
        ("M5.5 quake hits Turkiye's Central Region", "Reports, 5 Dec"),
    ]),
    ("MIDDLE EAST", [
        ("Militants seize hostages at Reko Diq mine", "Reuters, 5 Dec"),
        ("500 peacekeepers to deploy to Gaza", "AAP, 5 Dec"),
        ("Winter rain floods Gaza camps", "UN / Reports, 4-5 Dec"),
        ("Attacks surge near Hormuz route", "Reports, 4 Dec"),
        ("Houthis claim four operations on Saudi", "Reports, 4 Dec"),
        ("UAE quits Quad mediation on Sudan", "Reports, 4 Dec"),
    ]),
    ("ASIA-PACIFIC", [
        ("India's RBI hikes repo rate to 6%", "Reports, 5 Dec"),
        ("Four cheetah cubs born at Kuno Park", "Reports, 5 Dec"),
        ("Putin in India, defies U.S. pressure", "Reports, 5 Dec"),
        ("China jails U.S. researcher; Wong appeals", "Reports, 5 Dec"),
        ("Hasina plans return to Bangladesh", "Reports, 5 Dec"),
        ("India passes women's reservation bills", "Reports, 5 Dec"),
        ("Gukesh draws Game 8, still trails in match", "Reports, 5 Dec"),
    ]),
    ("AFRICA", [
        ("23 migrants die as boat sinks off Tunisia", "Reuters, 5 Dec"),
        ("UN seeks $2.8bn against Horn famine", "Reports, 5 Dec"),
    ]),
    ("WORLD", [
        ("Valverde signs Real Madrid deal to 2031", "Reports, 5 Dec"),
        ("World Soil Day; AI to create 217m jobs", "Reports, 5 Dec"),
    ]),
]

TOTAL_STORIES = 1 + sum(len(s[1]) for s in SECTIONS)
assert TOTAL_STORIES == 30, TOTAL_STORIES


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---------------------------------------------------------- masthead
    d.text((W / 2, 14), "THE WORLD", font=font(SERIF_B, 92), fill=INK, anchor="ma")
    d.line([(MARGIN, 128), (W - MARGIN, 128)], fill=RULE, width=3)
    d.line([(MARGIN, 133), (W - MARGIN, 133)], fill=RULE, width=1)

    # dateline row
    d.text((MARGIN, 142), "SATURDAY, 5 DECEMBER 2026",
           font=font(SANS_B, 15), fill=RED)
    d.text((W - MARGIN, 142), "30 STORIES  ·  ONE DAY",
           font=font(SANS_B, 15), fill=INK, anchor="ra")

    # ---------------------------------------------------------- lead story
    lead_top, lead_bottom = 158, 318
    d.rectangle([MARGIN, lead_top, W - MARGIN, lead_bottom],
                fill=LEAD_BG, outline=LEAD_BORDER, width=2)
    d.text((MARGIN + 14, lead_top + 8), "LEAD STORY — UNITED STATES",
           font=font(SANS_B, 12), fill=RED)
    d.text((W / 2, lead_top + 26), "FIRST U.S. MILITARY EXECUTION",
           font=font(SERIF_B, 39), fill=INK, anchor="ma")
    d.text((W / 2, lead_top + 66), "IN 65 YEARS: FIRING SQUAD AT FORT HOOD",
           font=font(SERIF_B, 30), fill=INK, anchor="ma")
    summary = ("Ex-Army Maj. Nidal Hasan dies by firing squad at 1 p.m. CT after the "
               "Supreme Court declined to halt the execution — the military's first "
               "execution since 1961, and its first by firing squad since World War II.")
    lines = wrap(d, summary, font(SERIF, 15), CONTENT_W - 28)
    y = lead_top + 100
    for line in lines[:2]:
        d.text((MARGIN + 14, y), line, font=font(SERIF, 15), fill=INK)
        y += 19
    d.text((MARGIN + 14, lead_bottom - 20),
           "Reuters / AP / CNN / Military.com — 4-5 Dec 2026",
           font=font(SANS, 11), fill=GREY)

    # ---------------------------------------------------------- body columns
    col_w = 312
    gap = 16
    col_x = [MARGIN, MARGIN + col_w + gap, MARGIN + 2 * (col_w + gap)]
    body_top, body_bottom = 330, 872
    head_f = font(SANS_B, 13)
    story_f = font(SERIF_B, 13)
    src_f = font(SANS, 10)

    col = 0
    y = body_top

    def section_header(x, yy, title):
        d.line([(x, yy + 2), (x + col_w, yy + 2)], fill=RULE, width=2)
        d.text((x, yy + 7), title, font=head_f, fill=RED)
        d.line([(x, yy + 26), (x + col_w, yy + 26)], fill=RULE, width=1)
        return yy + 32

    def story_height(headline):
        lines = wrap(d, headline, story_f, col_w)
        return len(lines) * 20 + 12 + 12

    for title, stories in SECTIONS:
        # move to next column if header + first story do not fit
        if y + 32 + story_height(stories[0][0]) > body_bottom:
            col += 1
            assert col < 3, "body overflow: stories do not fit in 3 columns"
            y = body_top
        y = section_header(col_x[col], y, title)
        for headline, source in stories:
            h = story_height(headline)
            if y + h > body_bottom:
                col += 1
                assert col < 3, "body overflow: stories do not fit in 3 columns"
                y = body_top
                y = section_header(col_x[col], y, title)
            ly = y
            for line in wrap(d, headline, story_f, col_w):
                d.text((col_x[col], ly), line, font=story_f, fill=INK)
                ly += 20
            d.text((col_x[col], ly), source, font=src_f, fill=GREY)
            y += h

    # ---------------------------------------------------------- markets strip
    d.line([(MARGIN, 884), (W - MARGIN, 884)], fill=RULE, width=2)
    d.text((MARGIN, 892), "MARKETS — FRIDAY 4 DECEMBER CLOSE",
           font=font(SANS_B, 13), fill=RED)
    d.text((MARGIN, 914), "Dow 50,760.79  -0.77%      S&P 500 7,297.07  -1.47%      "
                          "Nasdaq 24,186.78  -2.37%",
           font=font(SERIF_B, 16), fill=INK)
    d.text((MARGIN, 938), "Bitcoin ~$48,300  (-8% day, -19% week)      "
                          "VIX 21.73  +17.71%      Gold +0.99%",
           font=font(SERIF_B, 16), fill=INK)

    # ---------------------------------------------------------- footer / date check
    d.line([(MARGIN, 968), (W - MARGIN, 968)], fill=RULE, width=1)
    draw_centered(d, 978,
                  "Date check: this page sums up Saturday 5 December 2026. "
                  "Market figures are the Friday 4 December close.",
                  font(SANS, 11), GREY)

    img.save("entry.png", format="PNG", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
