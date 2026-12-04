#!/usr/bin/env python3
"""Build entry.png: a 1024x1024 news-graphic summary of world news on
Friday 4 December 2026. Rendered locally with Pillow + DejaVu fonts.
Deterministic: no timestamps, no network, no randomness. The graded
program (main.py) does NOT run this script; it copies the finished
entry.png, which the brief explicitly allows ("the simplest program
copies an image the repository holds")."""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (17, 24, 39)
NAVY = (30, 58, 95)
RED = (185, 28, 28)
GOLD = (180, 140, 40)
GREY = (90, 95, 105)
TILE = (255, 255, 255)
LINE = (205, 198, 185)

FDIR = "/usr/share/fonts/truetype/dejavu/"
def font(name, size):
    return ImageFont.truetype(FDIR + name, size)

F_TITLE = font("DejaVuSerif-Bold.ttf", 58)
F_DATE = font("DejaVuSans-Bold.ttf", 26)
F_SUB = font("DejaVuSans.ttf", 20)
F_KICK = font("DejaVuSans-Bold.ttf", 17)
F_HEAD = font("DejaVuSans-Bold.ttf", 23)
F_BODY = font("DejaVuSans.ttf", 16)
F_LEAD_HEAD = font("DejaVuSans-Bold.ttf", 30)
F_LEAD_BODY = font("DejaVuSans.ttf", 21)
F_FOOT = font("DejaVuSans.ttf", 16)

def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def fit(draw, text, fnt, max_w, max_lines):
    """Wrap text, trimming whole words (with ellipsis) so it never
    exceeds max_lines -- guarantees nothing is drawn clipped."""
    lines = wrap(draw, text, fnt, max_w)
    guard = 0
    while len(lines) > max_lines and guard < 60:
        guard += 1
        text = text.removesuffix(" \u2026").rstrip()
        words = text.split()
        if len(words) <= 1:
            break
        text = " ".join(words[:-1]).rstrip(".,;:") + " \u2026"
        lines = wrap(draw, text, fnt, max_w)
    return lines

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# Masthead
d.rectangle([0, 0, W, 148], fill=NAVY)
d.text((32, 22), "THE WORLD IN ONE IMAGE", font=F_TITLE, fill=(255, 255, 255))
d.text((32, 98), "FRIDAY  4  DECEMBER  2026", font=F_DATE, fill=(255, 210, 90))
d.rectangle([0, 148, W, 154], fill=GOLD)
d.text((32, 164), "Nine stories that defined the day \u2014 Venezuela, Kyiv, Papua, Seoul and Los Angeles.",
       font=F_SUB, fill=INK)

LEAD = ("LEAD  \u2014  VENEZUELA",
        "Exiled opposition leader returns home after two years",
        "Edmundo Gonz\u00e1lez landed in Caracas to crowds chanting "
        "\u201celections now\u201d, greeted by Nobel laureate Mar\u00eda Corina "
        "Machado.  (AP)")

# Lead box
d.rectangle([24, 200, 1000, 368], fill=TILE, outline=LINE, width=2)
d.rectangle([24, 200, 1000, 204], fill=RED)
d.text((40, 216), LEAD[0], font=F_KICK, fill=RED)
for i, ln in enumerate(fit(d, LEAD[1], F_LEAD_HEAD, 920, 2)):
    d.text((40, 244 + i * 36), ln, font=F_LEAD_HEAD, fill=INK)
body = fit(d, LEAD[2], F_LEAD_BODY, 920, 2)
for i, ln in enumerate(body[:2]):
    d.text((40, 318 + i * 26), ln, font=F_LEAD_BODY, fill=(55, 60, 70))

STORIES = [
    ("KYIV  \u00b7  UKRAINE",
     "Kyiv mourns its dead as Germany sends more missiles",
     "Kyiv marks a day of mourning after three days of strikes; "
     "Berlin pledges more IRIS-T missiles. (BBC)"),
    ("INDONESIA",
     "At least 62 killed in Papua riots, police say",
     "Days of unrest in Indonesia\u2019s Papua region leave at least 62 "
     "dead, national police said on Friday. (Reuters)"),
    ("SOUTH KOREA",
     "Court cuts ex-president Yoon\u2019s jail term to 23 years",
     "Appeals court reduces Yoon Suk Yeol\u2019s sentence over drones flown "
     "over North Korea. (Reuters)"),
    ("TECH  \u00b7  NVIDIA",
     "Huang admits Nvidia chips were smuggled into China",
     "Nvidia chief concedes smuggling in a bruising Senate hearing on "
     "China chip sales. (Reuters)"),
    ("SERBIA",
     "Vu\u010di\u0107\u2019s party boycotts presidential election",
     "The ruling party pulls out of the Dec 27 vote, clearing the way for "
     "the Student List nominee. (Euronews)"),
    ("EUROPE  \u00b7  EU",
     "EU cuts asylum relocation pledges for 2027",
     "States agree a 30,000-relocation pool, or \u20ac600m, below the "
     "Commission\u2019s 35,000 proposal. (Euronews)"),
    ("MARKETS",
     "Bitcoin sinks to a two-year low",
     "Bitcoin falls 2.5% to $52,358 as AI encryption fears spread; Asian "
     "shares rise on a tech rally. (Reuters)"),
    ("CALIFORNIA",
     "LA rattled by 4.0 quake amid flood emergency",
     "A magnitude 4.0 quake hits off Manhattan Beach as storms put 1.6m "
     "under flood warning. (USGS)"),
]

# 2 x 4 grid
x0, y0 = 24, 380
tw, th, gx, gy = 476, 140, 24, 12
for idx, (kick, head, body_txt) in enumerate(STORIES):
    x = x0 + (idx % 2) * (tw + gx)
    y = y0 + (idx // 2) * (th + gy)
    d.rectangle([x, y, x + tw, y + th], fill=TILE, outline=LINE, width=2)
    d.text((x + 14, y + 10), kick, font=F_KICK, fill=RED)
    hl = fit(d, head, F_HEAD, tw - 28, 2)
    for i, ln in enumerate(hl[:2]):
        d.text((x + 14, y + 34 + i * 27), ln, font=F_HEAD, fill=INK)
    bl = fit(d, body_txt, F_BODY, tw - 28, 2)
    for i, ln in enumerate(bl[:2]):
        d.text((x + 14, y + 88 + i * 22), ln, font=F_BODY, fill=(55, 60, 70))

# Footer
d.rectangle([0, 986, W, 990], fill=GOLD)
d.text((32, 996),
       "Sources: AP \u00b7 Reuters \u00b7 BBC \u00b7 Euronews \u00b7 USGS \u2014 full list in SOURCES.md  |  News graphic, not a photograph",
       font=F_FOOT, fill=GREY)

img.save("entry.png", format="PNG", optimize=True)
print("saved entry.png", img.size)
