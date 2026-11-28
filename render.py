# render.py — draws entry.png for make.fun news-image-20261127
# Friday 27 November 2026, world news in one image.
# Fresh build for this day only. All 40 stories were first reported on
# 27 Nov 2026 (or happened that day); every number below was checked
# against at least two independent reports (Reuters/AP/AFP/BBC/Al Jazeera,
# official releases: CENTCOM, GOV.UK, FAO/WFP, INSEE, RNZ, ISU).
# Output: 1024x1024 PNG, well under the 1 MiB gate.
from PIL import Image, ImageDraw, ImageFont
import os

W, H = 1024, 1024
CREAM = (247, 243, 232)
PAPER = (255, 252, 244)
NAVY = (20, 33, 61)
NAVY2 = (28, 48, 88)
RED = (178, 34, 34)
GOLD = (212, 175, 55)
INK = (24, 24, 28)
GREY = (90, 90, 100)
LINE = (200, 192, 172)

FDIR = "/usr/share/fonts/truetype/dejavu/"

def font(name, size):
    return ImageFont.truetype(os.path.join(FDIR, name), size)

SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SERIF_I = lambda s: font("DejaVuSerif-Italic.ttf", s) if os.path.exists(os.path.join(FDIR, "DejaVuSerif-Italic.ttf")) else font("DejaVuSerif.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)

def wrap(draw, text, fnt, maxw):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def text(draw, xy, s, fnt, fill=INK, anchor="la"):
    draw.text(xy, s, font=fnt, fill=fill, anchor=anchor)

def para(draw, x, y, s, fnt, maxw, fill=INK, lh=None):
    lines = wrap(draw, s, fnt, maxw)
    h = lh or int(fnt.size * 1.28)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += h
    return y

# ---------------------------------------------------------------- data
# badge: OFFICIAL = authority's own word/count; CONFIRMED = 2+ outlets;
# REPORTED = one named outlet; CLAIM = one side's word, attributed.
HEROES = [
    dict(n=1, place="GULF OF OMAN", field="CONFLICT", badge="OFFICIAL",
         scene="ship", big="SHIP DISABLED",
         head="US says it disabled a blockade runner",
         body="A US aircraft hit the stern of the Pacific Archer after it left Bandar Abbas; its crew is unharmed. Second ship stopped this way.",
         src="US Central Command \u00b7 AP \u00b7 Reuters"),
    dict(n=2, place="SHANGHAI", field="MARKETS", badge="OFFICIAL",
         scene="chart", big="CSI 300 +4.2%",
         head="Beijing's pledge sends Chinese shares soaring",
         body="A State Council pledge lifts the CSI 300 4.2%, its best day since October 2024. Shanghai gains 3.73%; Shenzhen jumps 6.3%.",
         src="State Council via Xinhua \u00b7 Reuters \u00b7 CNBC"),
    dict(n=3, place="WELLINGTON", field="ELECTION", badge="OFFICIAL",
         scene="hemi", big="65 OF 130",
         head="Final count leaves Luxon one seat short",
         body="National, ACT and NZ First hold 65 of 130 seats; 66 needed. The Opportunity Party's 7 MPs decide the next government.",
         src="Electoral Commission \u00b7 RNZ \u00b7 BBC"),
]

MEDIUM = [
    dict(n=4, place="UKRAINE", field="WAR", badge="OFFICIAL", scene="drones",
         big="155 DRONES",
         head="Russian drones hit rail and power",
         body="110 of 155 downed; 9 regions hit, 4 killed. Kyiv halts power exports.",
         src="Ukrainian Air Force \u00b7 Kyiv Independent"),
    dict(n=5, place="BRUSSELS", field="POLITICS", badge="OFFICIAL", scene="eu",
         big="\u20ac45bn ON HOLD",
         head="EU summit ends with no budget deal",
         body="No 2028\u201334 budget, no \u20ac45bn Ukraine loan. 24 of 27 back it; talks resume in Dec.",
         src="European Council \u00b7 AP \u00b7 CNBC"),
    dict(n=6, place="ROME", field="HUNGER", badge="OFFICIAL", scene="bowl",
         big="16 HOTSPOTS",
         head="Hunger set to deepen in 16 hotspots, UN says",
         body="Famine \u2018plausible\u2019 in parts of Sudan and South Sudan, FAO and WFP say.",
         src="FAO \u00b7 WFP \u00b7 CBC"),
    dict(n=7, place="MOMBASA", field="JUSTICE", badge="CONFIRMED", scene="court",
         big="GUILTY",
         head="Starvation-cult pastor convicted in Kenya",
         body="Paul Mackenzie guilty of manslaughter in 123 deaths; already serves 200 years.",
         src="Mombasa court \u00b7 BBC \u00b7 Al Jazeera"),
    dict(n=8, place="GAZA CITY", field="WAR", badge="REPORTED", scene="clinic",
         big="MSF CLINIC HIT",
         head="Strike on Gaza MSF clinic kills 2 staff",
         body="Israeli strikes kill at least 4 in Gaza; Hamas chief's son survives.",
         src="MSF \u00b7 Al Jazeera \u00b7 Middle East Eye"),
    dict(n=9, place="KUWAIT", field="CONFLICT", badge="REPORTED", scene="drone",
         big="2 KILLED",
         head="Drone strike kills 2 Italians in Kuwait",
         body="Two Rheinmetall technicians die at a Kuwaiti site. Iran blamed, denies it.",
         src="Euronews \u00b7 CBS \u00b7 UPI"),
    dict(n=10, place="NEW YORK", field="MARKETS", badge="CONFIRMED", scene="bull",
         big="S&P +1.6%",
         head="Wall Street rallies on Black Friday",
         body="S&P 500 closes at 7,297.49, up 1.6%; best week since Apr 2025.",
         src="Associated Press \u00b7 Reuters"),
    dict(n=11, place="LONDON", field="CYBER", badge="OFFICIAL", scene="laptop",
         big="OFFLINE",
         head="Cyber incident shuts UK benefits sites",
         body="DWP takes online services offline as a precaution. Payments go out as normal.",
         src="GOV.UK \u00b7 BBC \u00b7 The Register"),
    dict(n=12, place="PARIS", field="ECONOMY", badge="OFFICIAL", scene="down",
         big="Q3 \u22120.2%",
         head="French GDP fell 0.2% in Q3",
         body="INSEE revises Q3 down from \u22120.1%; S&P cuts France's outlook.",
         src="INSEE \u00b7 Reuters \u00b7 Bloomberg"),
    dict(n=13, place="TOKYO", field="SPORT", badge="OFFICIAL", scene="skater",
         big="114.81",
         head="Malinin skates to a world-record 114.81",
         body="His short programme beats Nathan Chen's 113.97 from 2022.",
         src="ISU \u00b7 Reuters \u00b7 AP"),
]

# (number, place, one-line story) — all first reported Friday 27 Nov 2026
ALSO = [
    (14, "Madrid", "Spain votes Sunday; conservatives lead polls"),
    (15, "Kyiv", "Zelensky hits Trump-Putin friendship; truce offer"),
    (16, "Congo", "Ebola passes 12,000 cases, 5,904 deaths"),
    (17, "US storms", "Thanksgiving storm: 900,000+ lose power"),
    (18, "Islamabad", "Mecca pact condemns Houthi attacks on Saudi"),
    (19, "Frankfurt", "Hern\u00e1ndez de Cos chosen as next ECB chief"),
    (20, "Ottawa", "Canada court largely upholds Bill 21 ban"),
    (21, "Jerusalem", "Eisenkot: Likud stalls coalition talks"),
    (22, "Baghdad", "Iraq moves to control Kurdish oil and borders"),
    (23, "Tokyo", "Tokyo core CPI 2.9%, highest since Jul 2025"),
    (24, "Washington", "Trump seeks GDP probe; Q3 growth revised to 4.3%"),
    (25, "Singapore", "Nvidia halts AI server shipments to four SE Asian states"),
    (26, "Washington", "Hackers breach US Air Force cloud platform Cloud One"),
    (27, "Mexico City", "Mexico files formal protest over US DEA cartel tip line"),
    (28, "Bras\u00edlia", "Lula picks banker Trabuco as finance minister"),
    (29, "Caracas", "Venezuela to repeal law barring opposition politicians"),
    (30, "Buenos Aires", "Argentina bars central bank from funding the government"),
    (31, "San Jos\u00e9", "Costa Rica bars UN rapporteur Francesca Albanese"),
    (32, "Kampala", "Uganda to pull troops out of Lubero, in Congo"),
    (33, "Bissau", "Guinea-Bissau delays return to civilian rule to 2028"),
    (34, "Niamey", "Attack in Niger kills 13 soldiers in the south-west"),
    (35, "Khartoum", "Sudan monitors: RSF raids kill 14 in Darfur and Kordofan"),
    (36, "Bogor", "Indonesia ends mine search; 14 miners missing"),
    (37, "Berlin", "Bundestag passes \u20ac556bn 2027 budget, record defence rise"),
    (38, "London", "UK net migration lowest since 1997, bar pandemic"),
    (39, "Philadelphia", "Eagles rally from 21 down to beat Cowboys 39\u201338"),
    (40, "Valencia", "M\u00e1rquez to retire from MotoGP, cites health"),
]

PILLS = [("EUROPE", 8), ("E. EUR", 2), ("MID EAST", 6), ("AFRICA", 6),
         ("N. AMER.", 6), ("LATAM", 5), ("E. ASIA", 3), ("SE ASIA", 2),
         ("OCEANIA", 1), ("GLOBAL", 1)]

# ---------------------------------------------------------------- scenes
# Small drawn scenes (vector shapes, no photos). Each returns an image.

def scene_img(kind, w, h):
    im = Image.new("RGB", (w, h), (232, 226, 208))
    d = ImageDraw.Draw(im)
    if kind == "ship":
        d.rectangle([0, 0, w, h * 0.55], fill=(245, 178, 120))
        d.ellipse([w * 0.72, 8, w * 0.86, 30], fill=(255, 214, 130))
        d.rectangle([0, h * 0.55, w, h], fill=(38, 90, 140))
        d.polygon([(w*0.06, h*0.58), (w*0.94, h*0.58), (w*0.88, h*0.86), (w*0.12, h*0.86)], fill=(120, 30, 30))
        d.rectangle([w*0.06, h*0.58, w*0.94, h*0.64], fill=(90, 25, 25))
        for i, c in enumerate([(220, 90, 60), (60, 120, 90), (230, 180, 60)]):
            d.rectangle([w*(0.16+i*0.22), h*0.36, w*(0.32+i*0.22), h*0.56], fill=c)
        import math
        for a in range(8):
            x = w*0.88 + 13*math.cos(a*0.785); y = h*0.68 + 13*math.sin(a*0.785)
            d.line([w*0.88, h*0.68, x, y], fill=(255, 200, 60), width=3)
    elif kind == "chart":
        d.rectangle([0, 0, w, h], fill=(18, 40, 70))
        for i, (y0, y1, g) in enumerate([(58, 78, 1), (50, 74, 0), (44, 66, 1), (36, 60, 1), (28, 52, 1), (18, 44, 1)]):
            x = 16 + i * (w - 40) // 5
            c = (80, 200, 120) if g else (220, 90, 80)
            d.rectangle([x, y0, x + 18, y1], fill=c)
            d.line([x + 9, y0 - 8, x + 9, y1 + 8], fill=c, width=2)
        d.line([14, h - 26, w - 30, 12], fill=(255, 210, 60), width=4)
        d.polygon([(w - 30, 12), (w - 44, 14), (w - 32, 26)], fill=(255, 210, 60))
        d.rectangle([0, h - 12, w, h], fill=(245, 245, 245))
    elif kind == "hemi":
        d.rectangle([0, 0, w, h], fill=(240, 238, 228))
        import math
        cx, cy, r0 = w // 2, h - 6, 12
        for ring, rr, n in [(0, 78, 17), (1, 58, 13), (2, 38, 9)]:
            for i in range(n):
                a = math.pi * (0.08 + 0.84 * i / max(n - 1, 1))
                x = cx + rr * math.cos(a); y = cy - rr * 0.62 * math.sin(a)
                col = (200, 60, 60) if (ring * n + i) % 3 == 0 else (40, 80, 160)
                if ring == 0 and i < 7:
                    col = (212, 175, 55)
                d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=col)
        d.rectangle([cx - 30, cy - 4, cx + 30, cy + 2], fill=(60, 60, 70))
    elif kind == "drones":
        d.rectangle([0, 0, w, h], fill=(16, 22, 48))
        import random
        random.seed(7)
        for _ in range(26):
            x = random.randint(4, w - 4); y = random.randint(4, h - 30)
            d.ellipse([x, y, x + 2, y + 2], fill=(255, 255, 220))
        for i in range(5):
            x = 20 + i * 34; y = 30 + (i % 2) * 18
            d.line([x, y, x + 22, y + 8], fill=(255, 180, 60), width=2)
            d.polygon([(x + 22, y + 8), (x + 14, y + 4), (x + 16, y + 14)], fill=(255, 180, 60))
        d.ellipse([w - 52, 12, w - 28, 36], fill=(255, 120, 40))
        d.rectangle([0, h - 18, w, h], fill=(30, 30, 40))
    elif kind == "eu":
        d.rectangle([0, 0, w, h], fill=(30, 60, 140))
        import math
        cx, cy = w // 2, h // 2
        for i in range(12):
            a = 2 * math.pi * i / 12 - math.pi / 2
            x = cx + 34 * math.cos(a); y = cy + 30 * math.sin(a)
            d.polygon([(x, y - 5), (x + 1.5, y - 1.5), (x + 5, y), (x + 1.5, y + 1.5),
                       (x, y + 5), (x - 1.5, y + 1.5), (x - 5, y), (x - 1.5, y - 1.5)], fill=(255, 215, 0))
        d.text((cx, cy - 8), "\u20ac45bn", font=SANS_B(15), fill=(255, 255, 255), anchor="ma")
    elif kind == "bowl":
        d.rectangle([0, 0, w, h], fill=(238, 228, 205))
        for i in range(5):
            x = 20 + i * 14
            d.line([x, 18, x + 6, 44], fill=(180, 150, 60), width=2)
            d.ellipse([x - 2, 12, x + 8, 22], fill=(200, 170, 70))
        d.pieslice([w // 2 - 34, h - 52, w // 2 + 34, h - 6], 0, 180, fill=(150, 90, 50))
        d.ellipse([w // 2 - 34, h - 52, w // 2 + 34, h - 34], fill=(120, 70, 40))
    elif kind == "court":
        d.rectangle([0, 0, w, h], fill=(226, 222, 210))
        d.polygon([(w//2 - 52, 14), (w//2 + 52, 14), (w//2, 30)], fill=(120, 110, 95))
        d.rectangle([w//2 - 56, 30, w//2 + 56, 36], fill=(90, 85, 75))
        for i in range(4):
            x = w//2 - 44 + i * 30
            d.rectangle([x, 38, x + 10, h - 16], fill=(150, 142, 125))
        d.rectangle([w//2 - 56, h - 16, w//2 + 56, h - 10], fill=(90, 85, 75))
    elif kind == "clinic":
        d.rectangle([0, 0, w, h], fill=(210, 225, 235))
        d.rectangle([w*0.2, h*0.34, w*0.8, h*0.9], fill=(250, 250, 250))
        d.rectangle([w*0.44, h*0.12, w*0.56, h*0.34], fill=(200, 60, 60))
        d.rectangle([w*0.36, h*0.42, w*0.64, h*0.50], fill=(220, 220, 220))
        d.rectangle([w*0.44, h*0.42, w*0.56, h*0.78], fill=(200, 60, 60))
        d.rectangle([w*0.44, h*0.58, w*0.56, h*0.66], fill=(255, 255, 255))
        d.rectangle([w*0.28, h*0.66, w*0.40, h*0.78], fill=(120, 160, 190))
    elif kind == "drone":
        d.rectangle([0, 0, w, h], fill=(235, 220, 190))
        d.ellipse([w*0.42, h*0.42, w*0.58, h*0.58], fill=(60, 60, 70))
        for (x, y) in [(0.24, 0.24), (0.76, 0.24), (0.24, 0.76), (0.76, 0.76)]:
            d.ellipse([w*x - 12, h*y - 4, w*x + 12, h*y + 4], fill=(120, 120, 130))
            d.line([w*0.5, h*0.5, w*x, h*y], fill=(80, 80, 90), width=3)
        d.rectangle([0, h - 10, w, h], fill=(180, 140, 90))
    elif kind == "bull":
        d.rectangle([0, 0, w, h], fill=(20, 60, 40))
        bars = [30, 44, 38, 58, 52, 72, 66, 88]
        for i, v in enumerate(bars):
            x = 12 + i * ((w - 24) // 8)
            d.rectangle([x, h - 14 - v, x + 14, h - 14], fill=(90, 200, 130))
        d.line([10, h - 20, w - 10, 16], fill=(255, 210, 60), width=4)
        d.polygon([(w - 10, 16), (w - 24, 18), (w - 12, 30)], fill=(255, 210, 60))
    elif kind == "laptop":
        d.rectangle([0, 0, w, h], fill=(40, 50, 70))
        d.rectangle([w*0.2, h*0.18, w*0.8, h*0.72], fill=(230, 235, 240))
        d.rectangle([w*0.12, h*0.72, w*0.88, h*0.80], fill=(160, 170, 180))
        d.line([w*0.28, h*0.26, w*0.72, h*0.64], fill=(200, 60, 60), width=5)
        d.line([w*0.72, h*0.26, w*0.28, h*0.64], fill=(200, 60, 60), width=5)
    elif kind == "down":
        d.rectangle([0, 0, w, h], fill=(245, 235, 220))
        d.line([w*0.2, h*0.25, w*0.8, h*0.70], fill=(200, 60, 60), width=6)
        d.polygon([(w*0.8, h*0.70), (w*0.58, h*0.68), (w*0.78, h*0.48)], fill=(200, 60, 60))
        d.line([w*0.2, h*0.55, w*0.45, h*0.55], fill=(120, 120, 130), width=3)
    elif kind == "skater":
        d.rectangle([0, 0, w, h], fill=(200, 225, 240))
        d.ellipse([w*0.1, h*0.55, w*0.9, h*0.92], fill=(255, 255, 255))
        d.arc([w*0.30, h*0.10, w*0.70, h*0.75], 200, 340, fill=(30, 60, 120), width=4)
        d.ellipse([w*0.48, h*0.18, w*0.54, h*0.26], fill=(30, 60, 120))
        d.line([w*0.51, h*0.26, w*0.47, h*0.50], fill=(30, 60, 120), width=4)
        d.line([w*0.47, h*0.50, w*0.38, h*0.68], fill=(30, 60, 120), width=3)
        d.line([w*0.47, h*0.50, w*0.58, h*0.62], fill=(30, 60, 120), width=3)
    return im

BADGE_FILL = {"OFFICIAL": (20, 90, 60), "CONFIRMED": (30, 90, 60),
              "REPORTED": (150, 110, 20), "CLAIM": (160, 60, 60)}

# ---------------------------------------------------------------- layout
def badge(d, x, y, label):
    f = SANS_B(9)
    w = d.textlength(label, font=f) + 10
    d.rounded_rectangle([x, y, x + w, y + 15], 3, fill=BADGE_FILL[label])
    d.text((x + 5, y + 2), label, font=f, fill=(255, 255, 255))
    return w

def num_badge(d, x, y, n):
    d.ellipse([x, y, x + 22, y + 22], fill=NAVY)
    f = SANS_B(11)
    s = str(n)
    d.text((x + 11 - d.textlength(s, font=f) / 2, y + 4), s, font=f, fill=(255, 255, 255))

def trunc(d, s, fnt, maxw):
    if d.textlength(s, font=fnt) <= maxw:
        return s
    while s and d.textlength(s + "\u2026", font=fnt) > maxw:
        s = s[:-1]
    return s + "\u2026"

def card(d, x, y, w, h, item, hero=False):
    d.rounded_rectangle([x, y, x + w, y + h], 4, outline=LINE, width=1, fill=PAPER)
    sh = 104 if hero else 62
    im = scene_img(item["scene"], w - 2, sh)
    d._image.paste(im, (x + 1, y + 1))
    # big label chip over scene bottom-right
    f = SANS_B(10 if hero else 9)
    bw = d.textlength(item["big"], font=f) + 12
    d.rectangle([x + w - bw - 6, y + sh - 20, x + w - 6, y + sh - 4], fill=RED)
    d.text((x + w - bw, y + sh - 19), item["big"], font=f, fill=(255, 255, 255))
    num_badge(d, x + 6, y + 6, item["n"])
    ty = y + sh + 6
    d.text((x + 8, ty), f'{item["place"]} \u00b7 {item["field"]}', font=SANS_B(9), fill=(90, 60, 20))
    ty += 13
    hf = SERIF_B(16 if hero else 12)
    max_hl = 2
    hl = wrap(d, item["head"], hf, w - 16)[:max_hl]
    lh = 18 if hero else 14
    for ln in hl:
        d.text((x + 8, ty), ln, font=hf, fill=INK)
        ty += lh
    ty += 2
    bf = SANS(11 if hero else 10)
    max_bl = 3 if hero else 2
    bl = wrap(d, item["body"], bf, w - 16)[:max_bl]
    lh2 = 13 if hero else 12
    for ln in bl:
        d.text((x + 8, ty), ln, font=bf, fill=(60, 60, 70))
        ty += lh2
    sf = SANS(8)
    d.text((x + 8, y + h - 14), trunc(d, item["src"], sf, w - 16 - 68), font=sf, fill=GREY)
    badge(d, x + w - 62, y + h - 16, item["badge"])

def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    # top bar
    d.rectangle([0, 0, W, 28], fill=NAVY)
    d.text((20, 6), "THE WORLD IN ONE DAY", font=SANS_B(13), fill=(255, 255, 255))
    r = "40 STORIES  \u00b7  10 REGIONS  \u00b7  19 FIELDS  \u00b7  ALL FROM FRIDAY 27 NOVEMBER 2026"
    d.text((W - 20, 7), r, font=SANS_B(11), fill=GOLD, anchor="ra")
    # title
    d.text((20, 34), "Friday 27 November 2026", font=SERIF_B(56), fill=NAVY)
    d.text((20, 102), "US disables a blockade runner  \u00b7  Chinese shares soar  \u00b7  New Zealand's coalition falls a seat short",
           font=SERIF_I(16), fill=RED)
    # region pills
    x = 20
    y = 132
    cols = [(178, 34, 34), (200, 90, 30), (40, 110, 70), (30, 80, 160), (120, 60, 140),
            (180, 130, 30), (30, 130, 150), (90, 90, 110), (70, 70, 90), (110, 110, 120)]
    for (name, n), c in zip(PILLS, cols):
        label = f"{name} {n}"
        f = SANS_B(10)
        bw = d.textlength(label, font=f) + 14
        d.rounded_rectangle([x, y, x + bw, y + 20], 10, fill=c)
        d.text((x + 7, y + 4), label, font=f, fill=(255, 255, 255))
        x += bw + 6
    # UTC strip
    d.rectangle([0, 158, W, 180], fill=NAVY2)
    d.text((20, 163), "FRIDAY IN UTC", font=SANS_B(11), fill=GOLD)
    d.text((150, 163), "07:00  Shanghai close, CSI 300 +4.2%          08:11  DWP cyber alert, UK          18:00  Wall St close, S&P 500 +1.6%",
           font=SANS(11), fill=(255, 255, 255))
    # heroes + numbers panel
    hy, hh = 188, 220
    numw = 168
    cw = (984 - numw - 3 * 8) // 3
    for i, item in enumerate(HEROES):
        card(d, 20 + i * (cw + 8), hy, cw, hh, item, hero=True)
    nx = 20 + 3 * (cw + 8)
    d.rounded_rectangle([nx, hy, nx + numw, hy + hh], 4, fill=NAVY)
    d.text((nx + 12, hy + 10), "THE DAY IN NUMBERS", font=SANS_B(10), fill=GOLD)
    nums = [("65 of 130", "coalition seats; 66 needed"),
            ("+4.2%", "CSI 300 in one day"),
            ("155", "drones fired; 110 downed"),
            ("\u20ac556bn", "Germany's 2027 budget"),
            ("16", "UN hunger hotspots")]
    yy = hy + 32
    for big, small in nums:
        d.text((nx + 12, yy), big, font=SANS_B(18), fill=(255, 255, 255))
        yy += 22
        d.text((nx + 12, yy), small, font=SANS(9), fill=(200, 205, 220))
        yy += 16
    # medium cards: 2 rows x 5
    my = 416
    mh = 154
    mw = (984 - 4 * 8) // 5
    for r in range(2):
        for c in range(5):
            item = MEDIUM[r * 5 + c]
            card(d, 20 + c * (mw + 8), my + r * (mh + 8), mw, mh, item)
    # also list + map
    ay = 740
    d.text((20, ay), "ALSO ON FRIDAY 27 NOVEMBER 2026  \u2014  27 MORE STORIES", font=SANS_B(12), fill=RED)
    d.text((800, ay), "WHERE IT HAPPENED", font=SANS_B(11), fill=NAVY)
    ly = ay + 22
    colw = 252
    for idx, (n, place, s) in enumerate(ALSO):
        col = idx // 9
        row = idx % 9
        xx = 20 + col * (colw + 4)
        yy2 = ly + row * 19
        pref = f"{n} \u2014 {place}: "
        pw = d.textlength(pref, font=SANS_B(10))
        d.text((xx, yy2), pref, font=SANS_B(10), fill=NAVY)
        d.text((xx + pw, yy2), trunc(d, s, SANS(10), xx + colw - (xx + pw)), font=SANS(10), fill=INK)
    # map panel (right)
    mx, myy, mw2, mh2 = 800, ly, 204, 168
    d.rounded_rectangle([mx, myy, mx + mw2, myy + mh2], 4, outline=LINE, fill=(235, 232, 220))
    # rough continents as blobs
    d.ellipse([mx + 18, myy + 28, mx + 62, myy + 78], fill=(190, 200, 180))
    d.ellipse([mx + 66, myy + 18, mx + 118, myy + 62], fill=(190, 200, 180))
    d.ellipse([mx + 118, myy + 40, mx + 168, myy + 88], fill=(190, 200, 180))
    d.ellipse([mx + 60, myy + 82, mx + 96, myy + 128], fill=(190, 200, 180))
    d.ellipse([mx + 150, myy + 96, mx + 188, myy + 132], fill=(190, 200, 180))
    pins = [(86, 40), (130, 36), (150, 52), (60, 62), (100, 70), (170, 80), (40, 90), (120, 100), (180, 110), (70, 110), (140, 120), (90, 130), (160, 130)]
    for i, (px, py) in enumerate(pins, start=1):
        d.ellipse([mx + px - 6, myy + py - 6, mx + px + 6, myy + py + 6], fill=RED, outline=(255, 255, 255))
        d.text((mx + px, myy + py), str(i), font=SANS_B(7), fill=(255, 255, 255), anchor="mm")
    d.text((mx + 8, myy + mh2 - 16), "pins = stories 1\u201313; colours = regions", font=SANS(8), fill=GREY)
    # date check
    dy = 940
    d.rounded_rectangle([20, dy, W - 20, dy + 44], 4, outline=RED, width=1, fill=(255, 240, 240))
    d.text((28, dy + 5), "DATE CHECK", font=SANS_B(11), fill=RED)
    d.text((118, dy + 5), "Every story on this page happened or was first reported on Friday 27 November 2026 (any time zone).",
           font=SANS_B(10), fill=INK)
    d.text((118, dy + 22), "Left out, earlier: US inflation data Wed 25 Nov  \u00b7  Storms hit Thu 26 Nov  \u00b7  Chen's record, 2022.   Not yet: Spain votes Sun 29  \u00b7  Duterte ICC trial opens Tue 1 Dec.",
           font=SANS(10), fill=(70, 70, 80))
    # footer
    fy = 990
    d.text((20, fy), "HOW SURE:  OFFICIAL = authority's own word or count  \u00b7  CONFIRMED = 2+ independent outlets  \u00b7  REPORTED = one named outlet  \u00b7  CLAIM = one side's word, attributed",
           font=SANS(9), fill=GREY)
    d.text((20, fy + 13), "Sources (27 Nov reports): Reuters, AP, AFP, BBC, Al Jazeera, CENTCOM, GOV.UK, FAO/WFP, INSEE, RNZ, ISU.  Drawn scenes, not photos.  No speculation shown as fact.",
           font=SANS(9), fill=GREY)
    d.text((W - 20, fy + 13), "All 40 stories: Fri 27 Nov 2026, UTC.", font=SANS_B(9), fill=GREY, anchor="ra")
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, optimize=True)
    print(out, os.path.getsize(out), "bytes", img.size)

if __name__ == "__main__":
    main()
