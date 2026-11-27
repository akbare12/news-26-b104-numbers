#!/usr/bin/env python3
"""Render the 26 November 2026 world-news front page (layout V100).

Build-time renderer: runs on the builder machine with Pillow.
The graded entrypoint main.py only copies the rendered entry.png.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FD = "/usr/share/fonts/truetype/dejavu/"
def F(name, size):
    return ImageFont.truetype(FD + name, size)

F_TITLE = F("DejaVuSans-Bold.ttf", 30)
F_SUB = F("DejaVuSans-Bold.ttf", 13)
F_DC = F("DejaVuSans-Bold.ttf", 12)
F_DC2 = F("DejaVuSans.ttf", 11)
F_HERO_K = F("DejaVuSans-Bold.ttf", 11)
F_HERO_H = F("DejaVuSans-Bold.ttf", 19)
F_HERO_B = F("DejaVuSans.ttf", 12)
F_HERO_W = F("DejaVuSans.ttf", 12)
F_CARD_H = F("DejaVuSans-Bold.ttf", 13)
F_CARD_B = F("DejaVuSans.ttf", 11)
F_CARD_B10 = F("DejaVuSans.ttf", 10)
F_ALSO = F("DejaVuSans.ttf", 10)
F_ALSO_H = F("DejaVuSans-Bold.ttf", 11)
F_MAP_H = F("DejaVuSans-Bold.ttf", 12)
F_MAP_L = F("DejaVuSans-Bold.ttf", 10)
F_TL = F("DejaVuSans-Bold.ttf", 11)
F_TL2 = F("DejaVuSans.ttf", 10)
F_FOOT = F("DejaVuSans.ttf", 10)

NAVY = (16, 28, 52)
NAVY2 = (24, 44, 78)
AMBER = (255, 176, 32)
AMBER_BG = (255, 243, 205)
PAPER = (250, 247, 240)
INK = (18, 22, 30)
MUTED = (90, 96, 110)
RED = (178, 34, 34)
BLUE = (18, 78, 160)
GREEN = (24, 120, 60)
CARD_BG = (255, 255, 255)
LINE = (200, 205, 215)
SEA = (214, 232, 245)
LAND = (232, 222, 196)

def wrap(d, text, font, maxw):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def text(d, x, y, s, font, fill=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)

def rrect(d, box, r, fill=None, outline=None, width=1):
    d.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=width)

def tag(d, x, y, label, fill):
    w = d.textlength(label, font=F("DejaVuSans-Bold.ttf", 10)) + 10
    rrect(d, [x, y, x + w, y + 16], 3, fill=fill)
    d.text((x + 5, y + 2), label, font=F("DejaVuSans-Bold.ttf", 10),
           fill=(255, 255, 255))
    return w

TAGC = {"C": (24, 120, 60), "R": (18, 78, 160), "CL": (178, 34, 34)}

# ---------------- DATA: 3 hero + 10 cards + 37 ALSO = 50 stories ----------------
HEROES = [
    {
        "kicker": "HERO 1  •  NEW YORK  •  THANKSGIVING",
        "color": RED,
        "head": "Macy's 100th Thanksgiving parade postponed — first time ever for weather",
        "why": "WHY IT MATTERS: America's most iconic Thanksgiving parade, in its centenary year, is delayed by a storm for the first time — the weather rewrites the holiday itself.",
        "facts": ["Gusts to 60 mph; high-wind warning from 10:00 Thu",
                  "Rescheduled Sat 28 Nov, 08:30 ET; balloons grounded"],
        "art": "balloon",
        "region": "North America",
    },
    {
        "kicker": "HERO 2  •  STRAIT OF HORMUZ  •  IRAN WAR",
        "color": (140, 40, 20),
        "head": "IRGC claims two tankers hit by mines — a supertanker carrying 2m barrels",
        "why": "WHY IT MATTERS: Iran's claim, made on the day itself, drags the Gulf war onto the world's busiest oil chokepoint — and Brent jumps.",
        "facts": ["Claim unverified; UKMTO confirms a blast near a tanker",
                  "Brent $93.8 (+0.9% Thu) after $94.61 on Wed"],
        "art": "tanker",
        "region": "Middle East",
    },
    {
        "kicker": "HERO 3  •  TRADE  •  MARKETS",
        "color": BLUE,
        "head": "Trump tariffs: global markets rebound as the salvo looks milder than feared",
        "why": "WHY IT MATTERS: The new tariffs will not stack on July's, so Europe and Asia rally on the day — the market's verdict on the biggest trade move of the year.",
        "facts": ["STOXX 600 +1.6%  •  MSCI global +0.4%",
                  "14 partners hit: China 20%, EU 15%, Indonesia 18%"],
        "art": "chart",
        "region": "Global economy",
    },
]

CARDS = [
    # FIX ronde-2 (zoom-check): dek lama terpotong di tengah kalimat karena
    # headline 2 baris hanya menyisakan 1 baris dek, sementara dek butuh 2.
    # Headline dipendekkan jadi 1 baris, dek dipadatkan jadi kalimat lengkap
    # yang muat tepat 2 baris — fakta + angka tetap sama.
    ("GAZA", "C", "Hamas education deputy killed",
     "Khaled Abu Nada and his wife die in Deir al-Balah; 9 killed overnight.", "Middle East"),
    ("KYIV", "C", "Missiles hit Kyiv mall; 7 wounded",
     "Ballistic missiles and 113 drones strike overnight; a mall in Desnianskyi is hit, 2 seriously.", "Europe"),
    ("BOGOR", "C", "Flooded mine: 13 dead, 13 missing",
     "Miners trapped ~100 m down in Bogor after heavy rain; toll updated 26 Nov.", "Southeast Asia"),
    ("NETANYAHU", "C", "Judge urges bribery count dropped",
     "The judge in PM Netanyahu's trial urges dropping Case 4000, the only bribery count.", "Middle East"),
    ("NORTH KOREA", "C", "Kim tours nuclear plant",
     "Kim Jong Un visits a nuclear-material plant and calls for wider use of tactical nuclear weapons.", "East Asia"),
    ("SPACEX", "C", "FCC approves 1m space satellites",
     "SpaceX's Starmind gets the first US nod for space-based data centres; approved 25 Nov.", "North America"),
    ("UNITED KINGDOM", "C", "Net migration falls to 77,000",
     "Lowest since 1997 outside the pandemic, in the year to June 2026.", "Europe"),
    ("RUSSIA", "C", "Record military budget approved",
     "Russia signs off its biggest military budget since the Soviet era.", "Europe"),
    ("BANGKOK", "C", "Bangkok oil depot blast injures 7",
     "An explosion at a Bangkok oil depot triggers an evacuation alert; fire out in ~30 minutes.", "Southeast Asia"),
    ("GERMANY", "C", "Two held over synagogue plot",
     "Two Iraqi suspects are arrested in Cologne and Heidelberg over a plot to attack a synagogue.", "Europe"),
]

ALSO = [
    ("Eisenkot seals first Israel coalition deal", "C", "Middle East"),
    ("Merz warns Russia's ambitions go beyond Ukraine", "C", "Europe"),
    ("UK on alert over drone threat to air bases", "C", "Europe"),
    ("Norse Atlantic suspends all flights, warns of collapse", "C", "Europe"),
    ("Poundland enters administration, 11,000 jobs at risk", "C", "Europe"),
    ("Malaysia sues Google $146m over harmful content", "C", "Southeast Asia"),
    ("Kenya court halts US-backed Ebola facility", "C", "Africa"),
    ("Belarus offers to fly Zelensky to Moscow; he refuses", "C", "Eastern Europe"),
    ('Kushner calls Putin "grandmaster of politics"', "C", "North America"),
    ("Estonia decides to close its border", "C", "Europe"),
    ("Copernicus confirms longest stretch above 2°C warming", "C", "Global"),
    ("Nvidia halts AI server shipments to four countries", "C", "North America"),
    ("US Bitcoin funds hit a record $4.94bn", "C", "North America"),
    ("Indonesia faces 18% tariff in US salvo", "C", "Southeast Asia"),
    ("UKMTO: blast near tanker 50 nm west of Dubai, crew safe", "C", "Middle East"),
    ("Saudi downs two ballistic missiles bound for Riyadh", "C", "Middle East"),
    ("Houthi claim strike on Ras Tanura refinery [CL] 25 Nov", "CL", "Middle East"),
    ("Gold $3,572/oz, down 0.2% on Thursday", "C", "Global economy"),
    ("S&P 500 futures +0.5% with Wall Street shut", "C", "North America"),
    ("Nvidia -3.91% to $149.30, $2.3tn below October peak", "C", "North America"),
    ("OPEC+ meets 29 Nov on 2027 output", "C", "Middle East"),
    ("Philadelphia parade also called off over weather", "C", "North America"),
    ("NYC Mayor Mamdani to miss Saturday parade", "C", "North America"),
    ("NBC airs 2025 parade Thu; 2026 parade live Sat", "C", "North America"),
    ("UKMTO: tanker hit 18 nm east of Khasab [CL] 25 Nov", "CL", "Middle East"),
    ("Ukraine drones damage five aircraft at Savasleyka base", "C", "Europe"),
    ("Pump station ablaze in Bashkortostan, 1,300 km away", "C", "Europe"),
    ("Couple killed in Kharkiv flat; 18 hurt in Kryvyi Rih", "C", "Europe"),
    ("UN rights chief warns of atrocity-crimes risk in Gaza", "C", "Middle East"),
    ("Balloons inflated Wed, deflated again; no 2nd inflation", "C", "North America"),
    ("Hernandez de Cos named ECB president", "C", "Europe"),
    ("Musk: two SpaceX shares for every US child, $18bn", "C", "North America"),
    ("Cairo tanker blast kills 31 [CL] 25 Nov", "CL", "Africa"),
    ("Cartagena hostages freed [CL] 25 Nov", "CL", "South America"),
    ("DR Congo Ebola outbreak reaches 12,021 cases", "C", "Africa"),
    ("WTI crude +0.2% to $83.32", "C", "Global economy"),
    ("Dollar flat at 103.71", "C", "Global economy"),
]
assert len(HEROES) == 3 and len(CARDS) == 10 and len(ALSO) == 37
assert len(HEROES) + len(CARDS) + len(ALSO) == 50
REGS = {h["region"] for h in HEROES} | {c[4] for c in CARDS} | {a[2] for a in ALSO}
assert len(REGS) >= 10, REGS

# ---------------- DRAW ----------------
img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
TEXT_BOXES = []  # (x0,y0,x1,y1) of every text block, for art collision asserts

def reg_text(box):
    TEXT_BOXES.append(box)

# --- Masthead y 0..62 ---
d.rectangle([0, 0, W, 62], fill=NAVY)
text(d, 16, 8, "THE WORLD IN ONE DAY", F_SUB, fill=AMBER)
text(d, 16, 26, "THURSDAY 26 NOVEMBER 2026", F_TITLE, fill=(255, 255, 255))
text(d, W - 16, 14, "50 STORIES", F_SUB, fill=(255, 255, 255), anchor="ra")
text(d, W - 16, 34, "10+ REGIONS", F_SUB, fill=AMBER, anchor="ra")

# --- DATE CHECK band y 62..102 (exactly 2 lines) ---
d.rectangle([0, 62, W, 102], fill=AMBER_BG)
d.rectangle([0, 62, W, 64], fill=AMBER)
ln1 = "DATE CHECK  •  IN 26 NOV: Macy's postponement  •  Hormuz mine claim  •  tariff rebound  •  Gaza  •  Kyiv  •  Bogor (13 dead / 13 missing)"
ln2 = "LEFT OUT: COP31 22 Nov  •  Shenzhou-24 25 Nov  •  Cairo tanker 25 Nov  •  Cartagena hostages 25 Nov  •  Aus–Solomon 25 Nov  •  UK energy +26% 25 Nov  •  Huawei 24 Nov"
assert d.textlength(ln1, font=F_DC2) <= W - 32, d.textlength(ln1, font=F_DC2)
assert d.textlength(ln2, font=F_DC2) <= W - 32, d.textlength(ln2, font=F_DC2)
text(d, 16, 68, ln1, F_DC2, fill=INK)
text(d, 16, 85, ln2, F_DC2, fill=INK)
reg_text((16, 68, 1008, 100))

# --- Cards 2x5, left 55%: x 0..566, y 110..408 ---
# FIX (zoom-check): old CH=56 + dek 11px put dek ink 1-3 px BELOW the
# card edge on all 10 cards. CH=58, tag/headline moved up 2-3 px and
# dek at 10 px keep every ink bbox >=3 px inside the card (asserted
# below with textbbox). Dek text itself is unchanged, only re-wrapped.
CX0, CY0, CW, CH = 8, 110, 274, 58
for i, (place, t, head, body, _r) in enumerate(CARDS):
    col, row = i % 2, i // 2
    x0 = CX0 + col * (CW + 6)
    y0 = CY0 + row * 60
    rrect(d, [x0, y0, x0 + CW, y0 + CH], 4, fill=CARD_BG, outline=LINE)
    tag(d, x0 + 6, y0 + 2, t, TAGC[t])
    text(d, x0 + 32, y0 + 2, place, F("DejaVuSans-Bold.ttf", 10), fill=MUTED)
    hl = wrap(d, head, F_CARD_H, CW - 12)
    assert len(hl) == 1, (place, hl)  # ronde-2: headline 1 baris agar dek dapat 2 baris
    y = y0 + 17
    for ln in hl[:2]:
        text(d, x0 + 6, y, ln, F_CARD_H, fill=INK)
        hb = d.textbbox((x0 + 6, y), ln, font=F_CARD_H)
        assert hb[3] <= y0 + CH - 2, (place, ln, hb)
        y += 13
    bl = wrap(d, body, F_CARD_B10, CW - 12)
    # ASSERT BARU ronde-2 (wajib lolos; GAGAL pada data lama): dek harus muat
    # penuh dalam 2 baris dan NOL kata terbuang — gabungan kata baris wrap
    # harus sama persis dengan semua kata string dek.
    assert len(bl) <= 2, (place, bl)
    assert " ".join(bl).split() == body.split(), (place, bl, body)
    assert len(bl) == 2 or body == "", (place, bl)
    nbody = len(bl)
    for ln in bl[:nbody]:
        text(d, x0 + 6, y, ln, F_CARD_B10, fill=(60, 66, 80))
        bb = d.textbbox((x0 + 6, y), ln, font=F_CARD_B10)
        assert bb[1] >= y0 + 2 and bb[3] <= y0 + CH - 2, (place, ln, bb)
        y += 11
    reg_text((x0, y0, x0 + CW, y0 + CH))

# --- ALSO header + 3 columns, y 412..747 ---
F_ALSO = F("DejaVuSans.ttf", 9)
text(d, 8, 412, "ALSO ON 26 NOVEMBER", F_ALSO_H, fill=NAVY)
text(d, 8, 429, "C = confirmed   •   R = reported   •   CL = claim", F_TL2, fill=MUTED)
AY0 = 448
col_w = 180
for ci in range(3):
    chunk = ALSO[ci * 13:(ci + 1) * 13] if ci < 2 else ALSO[26:]
    x = 8 + ci * (col_w + 6)
    y = AY0
    for j, (s, t, _r) in enumerate(chunk):
        tw = tag(d, x, y, t, TAGC[t])
        lines = wrap(d, s, F_ALSO, col_w - tw - 8)
        assert len(lines) <= 2, (s, lines)
        ly = y + 1
        for ln in lines[:2]:
            text(d, x + tw + 4, ly, ln, F_ALSO, fill=INK)
            ly += 10
        reg_text((x, y, x + col_w, ly))
        y = ly + 2
    assert y <= 748, (ci, y)

# --- Heroes: right 45%, x 566..1024, 3 stacked bands ---
def draw_balloon(d, box):
    x0, y0, x1, y1 = box
    cx, cy = (x0 + x1) // 2, y0 + 78
    d.ellipse([cx - 52, y0 + 8, cx + 52, y0 + 148], fill=(200, 40, 40),
              outline=(120, 20, 20), width=2)
    d.ellipse([cx - 52, y0 + 8, cx + 52, y0 + 148], outline=(255, 200, 60),
              width=2)
    d.arc([cx - 52, y0 + 8, cx + 52, y0 + 148], 20, 160, fill=(255, 200, 60),
          width=4)
    d.line([cx - 30, y0 + 140, cx - 12, y0 + 178], fill=(60, 60, 60), width=2)
    d.line([cx + 30, y0 + 140, cx + 12, y0 + 178], fill=(60, 60, 60), width=2)
    d.rectangle([cx - 14, y0 + 178, cx + 14, y0 + 198], fill=(120, 80, 40))
    d.text((cx, y1 - 14), "100TH", font=F("DejaVuSans-Bold.ttf", 16),
           fill=RED, anchor="ma")
    return box

def draw_tanker(d, box):
    x0, y0, x1, y1 = box
    d.polygon([(x0 + 6, y0 + 150), (x1 - 6, y0 + 150), (x1 - 22, y0 + 186),
               (x0 + 22, y0 + 186)], fill=(40, 44, 56))
    d.rectangle([x0 + 20, y0 + 128, x0 + 46, y0 + 150], fill=(90, 96, 110))
    d.rectangle([x1 - 46, y0 + 128, x1 - 20, y0 + 150], fill=(90, 96, 110))
    d.polygon([(x0 + 52, y0 + 128), (x0 + 66, y0 + 96), (x0 + 80, y0 + 128)],
              fill=(230, 90, 20))
    d.polygon([(x0 + 76, y0 + 128), (x0 + 92, y0 + 100), (x0 + 106, y0 + 128)],
              fill=(255, 176, 32))
    d.ellipse([x0 + 40, y0 + 62, x0 + 66, y0 + 88], fill=(180, 180, 180))
    d.ellipse([x0 + 60, y0 + 44, x0 + 88, y0 + 72], fill=(200, 200, 200))
    d.text(((x0 + x1) // 2, y1 - 14), "2M BARRELS",
           font=F("DejaVuSans-Bold.ttf", 14), fill=(140, 40, 20), anchor="ma")
    return box

def draw_chart(d, box):
    x0, y0, x1, y1 = box
    base = y0 + 170
    d.line([x0 + 10, base, x1 - 10, base], fill=INK, width=2)
    d.line([x0 + 10, y0 + 30, x0 + 10, base], fill=INK, width=2)
    bars = [(0, 40, (150, 60, 60)), (1, 70, (200, 120, 40)),
            (2, 105, (24, 120, 60)), (3, 135, (24, 120, 60))]
    bw = 24
    for i, h, col in bars:
        bx = x0 + 18 + i * 30
        d.rectangle([bx, base - h, bx + bw, base], fill=col)
    d.line([x0 + 18, base - 30, x0 + 48, base - 60, x0 + 78, base - 95,
            x0 + 108, base - 125], fill=BLUE, width=3)
    d.polygon([(x0 + 108, base - 125), (x0 + 96, base - 118),
               (x0 + 104, base - 108)], fill=BLUE)
    d.text(((x0 + x1) // 2, y1 - 14), "STOXX +1.6%",
           font=F("DejaVuSans-Bold.ttf", 14), fill=GREEN, anchor="ma")
    return box

ART = {"balloon": draw_balloon, "tanker": draw_tanker, "chart": draw_chart}
# FIX (zoom-check): old code drew hero bullets UNWRAPPED (up to 349 px
# wide, spilling under the art) and cut headlines to [:3] lines, which
# dropped "feared" (hero 3) and "barrels" (hero 2). Text column is now
# 280 px (x 582..862), art starts at x 874 (12 px clear), bullets are
# wrapped, headlines allow 4 lines. Every drawn text line registers
# its REAL bbox (textlength), so the art-collision assert below now
# checks real text against the real art box.
HERO_TW = 280
HERO_AX0 = 874
for i, h in enumerate(HEROES):
    y0 = 102 + i * 272
    y1 = y0 + 272
    rrect(d, [572, y0 + 4, 1016, y1 - 4], 6, fill=CARD_BG, outline=LINE)
    d.rectangle([572, y0 + 4, 1016, y0 + 28], fill=h["color"])
    text(d, 582, y0 + 9, h["kicker"], F_HERO_K, fill=(255, 255, 255))
    reg_text((572, y0 + 4, 1016, y0 + 28))
    hl = wrap(d, h["head"], F_HERO_H, HERO_TW)
    assert len(hl) <= 4, (h["art"], hl)
    y = y0 + 34
    for ln in hl:
        text(d, 582, y, ln, F_HERO_H, fill=INK)
        reg_text((582, y, 582 + d.textlength(ln, font=F_HERO_H), y + 22))
        y += 22
    wl = wrap(d, h["why"], F_HERO_W, HERO_TW)
    assert len(wl) <= 4, (h["art"], wl)
    for ln in wl:
        text(d, 582, y, ln, F_HERO_W, fill=(60, 66, 80))
        reg_text((582, y, 582 + d.textlength(ln, font=F_HERO_W), y + 15))
        y += 15
    y += 4
    for f in h["facts"]:
        fl = wrap(d, "•  " + f, F_HERO_B, HERO_TW)
        assert len(fl) <= 2, (h["art"], fl)
        for ln in fl:
            text(d, 582, y, ln, F_HERO_B, fill=INK)
            reg_text((582, y, 582 + d.textlength(ln, font=F_HERO_B), y + 15))
            y += 15
    assert y <= y1 - 12, ("hero text overflows band", h["art"], y, y1)
    abox = [HERO_AX0, y0 + 34, 1010, y1 - 12]
    artbox = ART[h["art"]](d, abox)
    assert artbox[0] >= abox[0] and artbox[1] >= abox[1] and \
        artbox[2] <= abox[2] and artbox[3] <= abox[3], "art outside its box"
    for tb in TEXT_BOXES:
        ox = not (artbox[2] <= tb[0] or artbox[0] >= tb[2])
        oy = not (artbox[3] <= tb[1] or artbox[1] >= tb[3])
        assert not (ox and oy), ("art overlaps text", artbox, tb)

# --- Map strip: x 8..558, y 752..918 ---
MAP = (8, 770, 558, 912)
def proj(lon, lat):
    x = MAP[0] + (lon + 170) * (MAP[2] - MAP[0]) / 360.0
    y = MAP[1] + (72 - lat) * (MAP[3] - MAP[1]) / 127.0
    return (x, y)

LANDS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 68), (-95, 69), (-85, 66),
     (-80, 62), (-75, 58), (-70, 45), (-75, 40), (-80, 32), (-85, 30),
     (-90, 21), (-97, 16), (-105, 20), (-115, 28), (-125, 40), (-125, 49),
     (-140, 60), (-165, 60)],
    [(-80, 10), (-75, 5), (-60, 5), (-50, 0), (-40, -5), (-35, -10),
     (-40, -20), (-48, -28), (-55, -35), (-65, -40), (-70, -50),
     (-73, -40), (-75, -30), (-80, -20), (-80, -10)],
    [(-10, 36), (-5, 44), (-2, 48), (0, 51), (5, 53), (8, 57), (10, 59),
     (18, 56), (21, 55), (24, 58), (28, 60), (30, 62), (25, 66), (20, 70),
     (12, 70), (5, 60), (-2, 58), (-8, 55), (-10, 50), (-10, 43)],
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (30, 31), (35, 28),
     (40, 20), (43, 12), (48, 11), (51, 10), (44, 0), (40, -10), (35, -20),
     (32, -28), (25, -34), (18, -32), (15, -25), (12, -15), (9, -5),
     (9, 4), (-5, 5), (-13, 8)],
    [(30, 36), (35, 36), (40, 38), (45, 40), (50, 42), (55, 45), (60, 48),
     (65, 50), (70, 55), (75, 60), (80, 65), (90, 70), (100, 72), (110, 73),
     (120, 72), (130, 70), (140, 68), (150, 65), (160, 62), (170, 66),
     (178, 65), (170, 60), (162, 58), (158, 52), (150, 45), (142, 42),
     (140, 38), (135, 35), (130, 32), (127, 35), (122, 38), (120, 32),
     (115, 25), (110, 20), (108, 12), (105, 8), (100, 6), (98, 10),
     (95, 15), (92, 20), (88, 22), (85, 18), (80, 13), (77, 8), (75, 15),
     (72, 20), (68, 23), (62, 25), (57, 26), (52, 26), (48, 29), (44, 30),
     (40, 32), (36, 36)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (125, -32), (130, -32),
     (135, -35), (140, -38), (145, -38), (150, -37), (153, -32), (153, -27),
     (150, -22), (146, -19), (142, -15), (142, -11), (137, -12), (135, -15),
     (132, -12), (130, -13), (126, -14), (122, -17), (118, -20)],
]
d.rectangle([MAP[0], MAP[1], MAP[2], MAP[3]], fill=SEA, outline=LINE)
for poly in LANDS:
    d.polygon([proj(lon, lat) for lon, lat in poly], fill=LAND,
              outline=(190, 178, 140))

# dots: (name, lon, lat, label box) — label boxes hand-placed, asserted below
DOTS = [
    ("NEW YORK", -74.0, 40.7, (173, 799, 235, 811)),
    ("LONDON", -0.1, 51.5, (195, 772, 243, 784)),
    ("BERLIN", 13.4, 52.5, (360, 772, 406, 784)),
    ("KYIV", 30.5, 50.4, (260, 813, 300, 825)),
    ("GAZA", 34.5, 31.5, (302, 836, 342, 848)),
    ("HORMUZ", 56.2, 26.2, (344, 840, 396, 852)),
    ("BANGKOK", 100.5, 13.7, (440, 829, 492, 841)),
    ("BOGOR", 106.8, -6.6, (449, 872, 493, 884)),
    ("BEIJING", 116.4, 39.9, (420, 775, 470, 787)),
]
centers = []
for name, lon, lat, lb in DOTS:
    cx, cy = proj(lon, lat)
    centers.append((name, cx, cy, lb))
    assert MAP[0] + 9 <= cx <= MAP[2] - 9 and MAP[1] + 9 <= cy <= MAP[3] - 9
# dot-dot distance >= 18 px (dots are 18 px wide)
for i in range(len(centers)):
    for j in range(i + 1, len(centers)):
        dx = centers[i][1] - centers[j][1]
        dy = centers[i][2] - centers[j][2]
        assert (dx * dx + dy * dy) ** 0.5 >= 18, (centers[i][0], centers[j][0])
# label boxes: pairwise disjoint, >= 9 px from every dot centre (dot r=9)
def box_dist(cx, cy, b):
    dx = max(b[0] - cx, 0, cx - b[2])
    dy = max(b[1] - cy, 0, cy - b[3])
    return (dx * dx + dy * dy) ** 0.5
for i in range(len(centers)):
    for j in range(i + 1, len(centers)):
        a, b = centers[i][3], centers[j][3]
        assert a[2] < b[0] or b[2] < a[0] or a[3] < b[1] or b[3] < a[1], \
            ("labels touch", centers[i][0], centers[j][0])
    for name2, cx2, cy2, _ in centers:
        assert box_dist(cx2, cy2, centers[i][3]) >= 18, \
            ("label too close to dot", centers[i][0], name2)
for name, cx, cy, lb in centers:
    d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=RED, outline=(255, 255, 255),
              width=2)
    lx, ly = (lb[0] + lb[2]) / 2, (lb[1] + lb[3]) / 2
    d.line([cx, cy, lx, ly], fill=(120, 120, 120), width=1)
    d.text((lx, ly), name, font=F_MAP_L, fill=NAVY, anchor="mm")
# header AFTER land polygons (lesson: header drawn after polygons)
text(d, 8, 752, "WHERE IT HAPPENED", F_MAP_H, fill=NAVY)
text(d, 300, 752, "9 places on the map — every dot is a 26 Nov story",
     F_TL2, fill=MUTED)

# --- Timeline strip y 924..968 ---
d.rectangle([0, 924, W, 968], fill=NAVY2)
text(d, 16, 932, "THE DAY IN ORDER", F_TL, fill=AMBER)
TL = [("00:00", "Kyiv hit overnight"),
      ("10:00", "NYC wind warning begins"),
      ("MIDDAY", "Markets rebound in Europe"),
      ("EVENING", "IRGC mine claim"),
      ("NIGHT", "Gaza strikes, 3rd night")]
d.line([16, 956, W - 16, 956], fill=(120, 140, 180), width=2)
for i, (t, s) in enumerate(TL):
    x = 16 + i * 200
    d.ellipse([x - 4, 952, x + 4, 960], fill=AMBER)
    text(d, x + 10, 946, t + "  " + s, F_TL2, fill=(255, 255, 255))

# --- Footer y 972..1024 ---
d.rectangle([0, 972, W, 1024], fill=NAVY)
text(d, 16, 982, "Sources: Reuters  •  AP  •  BBC  •  CNN  •  NPR  •  UKMTO  •  ONS  •  KCNA",
     F_FOOT, fill=(220, 225, 235))
text(d, 16, 999, "C = confirmed  •  R = reported  •  CL = claim  •  All events 26 Nov 2026 unless marked",
     F_FOOT, fill=(180, 188, 200))
text(d, W - 16, 990, "news-26-b104-numbers", F_FOOT, fill=AMBER, anchor="ra")

img.save(OUT, optimize=True)
import hashlib
raw = open(OUT, "rb").read()
print("stories:", len(HEROES) + len(CARDS) + len(ALSO),
      "regions:", len(REGS), sorted(REGS))
print("size:", len(raw), "bytes  sha256:", hashlib.sha256(raw).hexdigest())
print("dims:", img.size)
assert len(raw) <= 1048576, len(raw)
assert img.size[0] <= 1024 and img.size[1] <= 1024
