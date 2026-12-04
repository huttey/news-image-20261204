#!/usr/bin/env python3
"""Render news-image-20261204: one image summing up Friday 4 December 2026.
Local render only (Pillow). The shipped main.py is stdlib-only and copies
the pre-rendered entry.png. Nothing here runs at grade time."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (247, 243, 234)
INK = (26, 26, 26)
RED = (179, 32, 44)
BLUE = (31, 78, 121)
GREEN = (34, 120, 60)
AMBER = (176, 124, 0)
GREY = (110, 108, 100)
LINE = (200, 192, 175)
PANEL = (255, 255, 255)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_TITLE = font("DejaVuSans-Bold.ttf", 40)
F_SUB = font("DejaVuSans-Bold.ttf", 15)
F_HDR = font("DejaVuSans-Bold.ttf", 13)
F_LEAD = font("DejaVuSans-Bold.ttf", 17)
F_BODY = font("DejaVuSans.ttf", 12)
F_SMALL = font("DejaVuSans.ttf", 11)
F_STORY = font("DejaVuSans.ttf", 11)
F_STORYB = font("DejaVuSans-Bold.ttf", 11)
F_TINY = font("DejaVuSans.ttf", 10)
F_TINYB = font("DejaVuSans-Bold.ttf", 10)
F_NUM = font("DejaVuSans-Bold.ttf", 12)

TAGCOL = {"OFFICIAL": GREEN, "CONFIRMED": BLUE, "REPORTED": AMBER, "CLAIM": RED}


def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def tag(draw, x, y, label):
    c = TAGCOL[label]
    w = draw.textlength(label, font=F_TINYB) + 8
    draw.rounded_rectangle([x, y, x + w, y + 13], radius=3, outline=c, width=1)
    draw.text((x + 4, y + 1), label, font=F_TINYB, fill=c)
    return x + w + 4


img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)
MX = 24
CW = W - 2 * MX

# ---------- masthead ----------
d.rectangle([0, 0, W, 78], fill=INK)
d.text((MX, 10), "THE WORLD IN ONE DAY", font=F_SUB, fill=(232, 200, 90))
d.text((MX, 30), "FRIDAY 4 DECEMBER 2026", font=F_TITLE, fill=(255, 255, 255))
d.text((W - MX - d.textlength("ONE DAY  •  ONE IMAGE", font=F_SUB), 44),
       "ONE DAY  •  ONE IMAGE", font=F_SUB, fill=(200, 200, 200))

# ---------- how-sure legend ----------
y = 86
d.text((MX, y), "HOW SURE:", font=F_HDR, fill=INK)
x = MX + 92
for label in ("OFFICIAL", "CONFIRMED", "REPORTED", "CLAIM"):
    c = TAGCOL[label]
    d.ellipse([x, y + 2, x + 9, y + 11], fill=c)
    d.text((x + 13, y), label, font=F_TINYB, fill=INK)
    x += 13 + d.textlength(label, font=F_TINYB) + 18
d.text((MX, y + 16), "Every story below was first reported on Friday 4 December 2026 (UTC day). "
                      "Older news is in the DATE CHECK box at the foot.",
       font=F_TINY, fill=GREY)

# ---------- leads ----------
LY, LH = 122, 178
colw = (CW - 16) // 3
leads = [
    ("LEAD 1 — MARKETS", RED, "BITCOIN CRASHES TO A TWO-YEAR LOW",
     "Bitcoin dives to about $50,800, down 12-14% in a day, after the US "
     "NSA urges an urgent switch to post-quantum encryption.", "CoinDesk / Motley Fool", "CONFIRMED"),
    ("LEAD 2 — TECH", BLUE, "SENATE GRILLS NVIDIA CHIEF HUANG",
     "Jensen Huang denies lying about chips diverted to China and an alleged "
     "spy link, in 3+ hours of bipartisan grilling. Senators float a board "
     "probe; a subpoena for Commerce Sec. Lutnick is authorised.", "USA TODAY", "CONFIRMED"),
    ("LEAD 3 — INDIA", GREEN, "INDIA PASSES WOMEN'S RESERVATION BILLS",
     "Rajya Sabha clears the delimitation-linked bills 177-65, opening the "
     "way to 33% women's reservation. PM Modi hails a \"new politics\"; the "
     "special sitting ends sine die.", "The Hindu", "OFFICIAL"),
]
for i, (kicker, kc, head, body, outlet, t) in enumerate(leads):
    x0 = MX + i * (colw + 8)
    d.rectangle([x0, LY, x0 + colw, LY + LH], fill=PANEL, outline=LINE, width=1)
    d.rectangle([x0, LY, x0 + colw, LY + 20], fill=kc)
    d.text((x0 + 8, LY + 3), kicker, font=F_TINYB, fill=(255, 255, 255))
    lines = wrap(d, head, F_LEAD, colw - 16)
    yy = LY + 26
    for ln in lines[:2]:
        d.text((x0 + 8, yy), ln, font=F_LEAD, fill=INK)
        yy += 20
    blines = wrap(d, body, F_BODY, colw - 16)
    for ln in blines[:4]:
        d.text((x0 + 8, yy), ln, font=F_BODY, fill=INK)
        yy += 15
    tag(d, x0 + 8, LY + LH - 20, t)
    d.text((x0 + 8, LY + LH - 20), "", font=F_TINY, fill=GREY)
    ow = d.textlength(outlet, font=F_TINY)
    d.text((x0 + colw - 8 - ow, LY + LH - 19), outlet, font=F_TINY, fill=GREY)

# ---------- drawn chart: Bitcoin plunge (inside lead 1, below its 3-line body) ----------
cx0, cy0, cx1, cy1 = MX + 8, LY + 118, MX + colw - 8, LY + LH - 26
d.rectangle([cx0, cy0, cx1, cy1], outline=LINE, width=1)
pts = [(cx0 + 4, cy0 + 6), (cx0 + 55, cy0 + 11), (cx0 + 105, cy0 + 10),
       (cx0 + 155, cy0 + 18), (cx0 + 205, cy0 + 25), (cx0 + 252, cy0 + 31)]
d.line(pts, fill=RED, width=3)
d.ellipse([pts[-1][0] - 4, pts[-1][1] - 4, pts[-1][0] + 4, pts[-1][1] + 4], fill=RED)
d.text((cx0 + 4, cy0 + 1), "$60k", font=F_TINY, fill=GREY)
d.text((cx1 - 52, cy1 - 12), "$50,800", font=F_TINYB, fill=RED)
d.text((cx0 + 4, cy1 - 12), "BTC, 24h", font=F_TINY, fill=GREY)

# ---------- day in numbers ----------
NY = 308
d.rectangle([MX, NY, W - MX, NY + 30], fill=(232, 200, 90))
d.text((MX + 8, NY + 7), "THE DAY IN NUMBERS:", font=F_HDR, fill=INK)
nums = "BTC -14%  •  $50,800 low  •  $2.5bn liquidations  •  177-65 vote  •  M5.5 quake  •  5,366 Nepal toll  •  $2.8bn UN appeal  •  17 App Store winners"
d.text((MX + 8 + d.textlength("THE DAY IN NUMBERS:  ", font=F_HDR), NY + 8),
       nums, font=F_TINY, fill=INK)

# ---------- schematic world map with pins ----------
MY0, MY1 = 346, 496
d.rectangle([MX, MY0, W - MX, MY1], fill=(214, 232, 240), outline=LINE, width=1)
d.text((MX + 8, MY0 + 5), "WHERE IT HAPPENED — SCHEMATIC MAP (numbers = story numbers)",
       font=F_TINYB, fill=BLUE)
# rough continents (equirectangular sketch)
land = (190, 205, 180)
continents = [
    [(70, 60), (190, 48), (255, 62), (275, 108), (235, 148), (180, 138), (125, 118), (75, 92)],  # N America
    [(255, 185), (300, 178), (318, 228), (292, 288), (262, 248)],  # S America
    [(478, 58), (538, 50), (556, 88), (520, 108), (482, 94)],  # Europe
    [(492, 128), (560, 124), (588, 168), (560, 238), (522, 228), (492, 178)],  # Africa
    [(566, 54), (745, 44), (818, 78), (798, 138), (722, 158), (652, 128), (582, 98)],  # Asia
    [(758, 218), (828, 214), (838, 248), (772, 252)],  # Australia
]
ox, oy, sx, sy = MX + 10, MY0 + 18, 1.15, 0.44
for poly in continents:
    pts = [(ox + px * sx, oy + py * sy) for px, py in poly]
    d.polygon(pts, fill=land, outline=(150, 160, 150))
# pins: (story no, map x, map y) — spread so no two pins touch
pins = [("L1", 150, 100), ("L3", 680, 115), ("1", 560, 150), ("4", 560, 105),
        ("5", 725, 132), ("6", 640, 55), ("9", 500, 95), ("25", 265, 225),
        ("26", 545, 190), ("27", 540, 85), ("8", 490, 50)]
for label, px, py in pins:
    X, Y = ox + px * sx, oy + py * sy
    d.ellipse([X - 9, Y - 9, X + 9, Y + 9], fill=RED, outline=(255, 255, 255), width=1)
    tw = d.textlength(label, font=F_TINYB)
    d.text((X - tw / 2, Y - 6), label, font=F_TINYB, fill=(255, 255, 255))

# ---------- UTC timeline ----------
TY = 504
d.text((MX, TY), "UTC TIMELINE (times approximate):", font=F_HDR, fill=INK)
tl_y = TY + 22
d.line([MX, tl_y, W - MX, tl_y], fill=INK, width=2)
ticks = [("00:00", "Asia wakes: Sensex +500"), ("06:00", "Bitcoin under $52k"),
         ("09:00", "WMO: record El Nino"), ("12:00", "Rajya Sabha vote 177-65"),
         ("15:00", "Corum quake M5.5"), ("19:00", "Huang testimony"),
         ("23:00", "Nasdaq +0.3%")]
for i, (t, label) in enumerate(ticks):
    x = MX + 8 + i * ((CW - 16) // 6)
    d.ellipse([x - 3, tl_y - 3, x + 3, tl_y + 3], fill=RED)
    d.text((x - 14, tl_y + 6), t, font=F_TINYB, fill=INK)
    lx = x - 14 if i < len(ticks) - 1 else W - MX - d.textlength(label, font=F_TINY)
    d.text((lx, tl_y + 17), label, font=F_TINY, fill=GREY)

# ---------- numbered stories ----------
stories = [
    (1, "UAE quits Quad group on Sudan peace effort", "Jagran Josh", "CONFIRMED"),
    (2, "UN seeks $2.8bn to fight hunger in Horn of Africa", "UN", "OFFICIAL"),
    (3, "Strongest El Nino ever set to peak Dec-Jan, WMO says", "WMO", "OFFICIAL"),
    (4, "M5.5 quake hits Corum province, Turkey", "AFAD", "OFFICIAL"),
    (5, "Nepal flood toll rises to 5,366; missing declared dead", "Nepal govt", "OFFICIAL"),
    (6, "Russia summons French, British envoys over fake call transcript", "Reuters", "CONFIRMED"),
    (7, "Hasina puts off 16 Dec return to Bangladesh amid threats", "ABP", "REPORTED"),
    (8, "Norway party axes Nobel Peace Prize committee chief", "Just Security", "CONFIRMED"),
    (9, "Gukesh draws game 7 vs Sindarov at World Chess Ch'ship", "Jagran Josh", "CONFIRMED"),
    (10, "Apple names 17 winners of 2026 App Store Awards", "Apple", "OFFICIAL"),
    (11, "SpiceJet flies zero flights as regulator cuts schedule", "ANI", "CONFIRMED"),
    (12, "Sensex opens 500 pts up; Nifty tops 25,800", "ABP", "CONFIRMED"),
    (13, "Hyundai, Kia, Ford, VW recall 94,000 cars in S. Korea", "ABP", "REPORTED"),
    (14, "CAT 2026 provisional answer key released", "Jagran Josh", "OFFICIAL"),
    (15, "Abhishek Sharma stars as India cricket rolls on", "Jagran Josh", "REPORTED"),
    (16, "Gagan Narang confirmed as next IOA president", "Daily Jagran", "CONFIRMED"),
    (17, "Sweden PM signals deeper strategic ties with India", "Jagran Josh", "REPORTED"),
    (18, "ADB approves $350m education package for Bangladesh", "ADB", "OFFICIAL"),
    (19, "Nepal launches Kathmandu Valley Vision 2040", "Jagran Josh", "OFFICIAL"),
    (20, "Quad condemns cross-border terror at Canberra talks", "ANI", "OFFICIAL"),
    (21, "US man held over threats to Hindu temple", "ABP", "REPORTED"),
    (22, "Pakistan deploys heavy weapons in Rawalakot; LoC march threat", "ABP", "CLAIM"),
    (23, "Scientists find traces of ancient mountain range", "ABP", "REPORTED"),
    (24, "Villeneuve: Dune 3 vs Avengers Dec 18 a 'great weekend'", "NewKerala", "REPORTED"),
    (25, "Ecuador journalist Tomas Beltran murdered; CIDH condemns", "CIDH", "CONFIRMED"),
    (26, "Kenya court allows case against IEBC chair Ethekon", "News World", "REPORTED"),
    (27, "Romania president rejects corruption-speech reading", "News Romania", "REPORTED"),
    (28, "18% of Romanians plan to emigrate, Sibiu study finds", "News Romania", "REPORTED"),
    (29, "Romania orders 20 clinic inspections over fake billing", "News Romania", "OFFICIAL"),
    (30, "Ecuador board reviews 397 ballots in Guayaquil race", "News Ecuador", "REPORTED"),
    (31, "Alice Tector to captain Ireland U19 women's T20 side", "NewKerala", "OFFICIAL"),
    (32, "Roundglass top Punjab Hockey League, reach semis", "NewKerala", "CONFIRMED"),
    (33, "Four Indian boxers win silver at World Boxing Cup", "NewKerala", "CONFIRMED"),
    (34, "Matt Prior recommended as Sussex's next president", "NewKerala", "REPORTED"),
    (35, "Isha Ambani hails Nita Ambani's daily Bharatanatyam", "NewKerala", "REPORTED"),
    (36, "AI can transform fisheries research, says CMFRI expert", "NewKerala", "REPORTED"),
    (37, "Ireland pitches itself as gateway for Indian firms", "NewKerala", "REPORTED"),
    (38, "Salesforce sinks ~9% after earnings; Nasdaq ends +0.3%", "Investopedia", "CONFIRMED"),
    (39, "Cloudflare +17%, Palo Alto +14% on NSA warning", "Investopedia", "CONFIRMED"),
]
SY = 556
d.text((MX, SY), "THE REST OF THE DAY — 39 MORE STORIES", font=F_HDR, fill=INK)
d.text((W - MX - d.textlength("42 stories in all: 3 leads + 39 below", font=F_TINY), SY + 1),
       "42 stories in all: 3 leads + 39 below", font=F_TINY, fill=GREY)
row_h = 18
col_w = (CW - 12) // 2
for idx, (n, head, outlet, t) in enumerate(stories):
    col = 0 if idx < 20 else 1
    row = idx if idx < 20 else idx - 20
    x0 = MX + col * (col_w + 12)
    y0 = SY + 22 + row * row_h
    c = TAGCOL[t]
    d.text((x0, y0), f"{n}.", font=F_STORYB, fill=RED)
    nx = x0 + d.textlength(f"{n}. ", font=F_STORYB)
    # fit headline: cut at a word boundary, never mid-word
    maxw = col_w - (nx - x0) - 118
    txt = head
    while d.textlength(txt, font=F_STORY) > maxw and len(txt) > 20:
        txt = txt[:txt.rfind(" ")].rstrip() if " " in txt else txt[:-1]
    if txt != head:
        txt += "…"
    d.text((nx, y0), txt, font=F_STORY, fill=INK)
    d.text((x0 + col_w - 112, y0), outlet, font=F_TINY, fill=GREY)
    # tag dot
    d.ellipse([x0 + col_w - 12, y0 + 3, x0 + col_w - 4, y0 + 11], fill=c)

# ---------- date check box ----------
DY = 556 + 22 + 20 * row_h + 8
d.rectangle([MX, DY, W - MX, DY + 62], fill=(255, 244, 214), outline=AMBER, width=1)
d.text((MX + 8, DY + 5), "DATE CHECK — LEFT OUT AS OLDER NEWS (not 4 December):",
       font=F_TINYB, fill=AMBER)
d.text((MX + 8, DY + 22),
       "Epstein files bill II — US Senate passed it 2 Dec, now with Trump  •  Iran tanker hits a mine leaving the Strait of Hormuz (3 Dec)",
       font=F_TINY, fill=INK)
d.text((MX + 8, DY + 38),
       "Russian strike on a Kyiv shopping centre kills 4 (3 Dec)  •  US Army review of the 1 Mar Kuwait drone attack (reported 3 Dec)",
       font=F_TINY, fill=INK)
d.text((MX + 8, DY + 52), "Sources: Reuters, AP, USA TODAY, The Hindu, CoinDesk, WMO, UN, ABP, Jagran Josh, NewKerala.",
       font=F_TINY, fill=GREY)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, optimize=True)
print("saved", out, os.path.getsize(out), "bytes,", img.size)
print("stories:", 3 + len(stories))
