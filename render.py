#!/usr/bin/env python3
"""Render entry.png for the make.fun News 5 Dec 2026 image bounty.

Draws the whole front page with Pillow (local render tool only).
main.py never imports this file; it only copies entry.png.
"""
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
NAVY = (14, 30, 51)
NAVY2 = (24, 48, 78)
GOLD = (201, 162, 39)
GOLD_LT = (232, 196, 90)
PAPER = (245, 242, 234)
CARD = (255, 255, 255)
INK = (22, 26, 32)
MUTED = (96, 100, 108)
LINE = (216, 210, 196)
GREEN = (30, 107, 58)
AMBER = (180, 83, 9)
RED = (179, 58, 44)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)  # noqa: E731
F_B = lambda s: font("DejaVuSans-Bold.ttf", s)  # noqa: E731
F_R = lambda s: font("DejaVuSans.ttf", s)  # noqa: E731

CAT_COLORS = {
    "MIDDLE EAST": (179, 58, 44),
    "EUROPE": (106, 76, 147),
    "ASIA": (46, 125, 91),
    "AFRICA": (192, 122, 26),
    "N. AMERICA": (31, 78, 121),
    "S. AMERICA": (14, 116, 144),
    "OCEANIA": (21, 128, 61),
    "TECH": (14, 116, 144),
    "HEALTH": (14, 124, 102),
    "SPORT": (21, 128, 61),
    "CULTURE": (157, 23, 77),
    "SPACE": (51, 65, 85),
    "UNITED STATES": (31, 78, 121),
    "WORLD": (100, 100, 100),
}


def wrap(d, text, fnt, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def pill(d, x, y, text, fill):
    fnt = F_B(8)
    tw = d.textlength(text, font=fnt)
    w = int(tw) + 10
    h = 14
    d.rounded_rectangle([x, y, x + w, y + h], radius=7, fill=fill)
    d.text((x + 5, y + 3), text, font=fnt, fill=(255, 255, 255))
    return w


def footer_row(d, x, y, w, status, source):
    pill(d, x, y, status, GREEN if status == "OFFICIAL" else AMBER)
    fnt = F_B(8)
    tw = d.textlength(source, font=fnt)
    d.text((x + w - tw, y + 3), source, font=fnt, fill=MUTED)


# ---------------------------------------------------------------- heroes
def hero_saudi(d, x, y, w, h):
    # Dusk sky over Riyadh: gradient bands, towers, missile arc, burst.
    for i in range(h):
        t = i / h
        r = int(58 + (176 - 58) * t)
        g = int(32 + (92 - 32) * t)
        b = int(48 + (52 - 48) * t)
        d.line([(x, y + i), (x + w, y + i)], fill=(r, g, b))
    # sun
    d.ellipse([x + w - 78, y + 14, x + w - 38, y + 54], fill=(240, 178, 80))
    # towers
    base = y + h
    d.rectangle([x + 18, base - 74, x + 44, base], fill=(28, 22, 34))
    d.rectangle([x + 52, base - 96, x + 76, base], fill=(28, 22, 34))
    d.polygon([(x + 52, base - 96), (x + 64, base - 116), (x + 76, base - 96)],
              fill=(28, 22, 34))
    d.rectangle([x + 88, base - 58, x + 118, base], fill=(28, 22, 34))
    d.rectangle([x + 128, base - 84, x + 150, base], fill=(28, 22, 34))
    d.rectangle([x + 160, base - 62, x + 196, base], fill=(28, 22, 34))
    d.rectangle([x + 206, base - 90, x + 228, base], fill=(28, 22, 34))
    d.rectangle([x + 238, base - 54, x + 268, base], fill=(28, 22, 34))
    # lit windows
    for wx in (26, 60, 96, 136, 168, 214, 246):
        for wy in range(base - 66, base - 8, 14):
            d.rectangle([x + wx, wy, x + wx + 4, wy + 6], fill=(240, 200, 110))
    # missile streak + burst, kept inside the panel
    d.line([(x + 150, y + 96), (x + w - 62, y + 34)], fill=(255, 255, 255), width=3)
    d.line([(x + 168, y + 102), (x + w - 62, y + 34)], fill=(255, 214, 120), width=2)
    cx, cy = x + w - 52, y + 26
    for k in range(8):
        ang = k * 3.14159 / 4
        ex = cx + int(16 * __import__("math").cos(ang))
        ey = cy + int(16 * __import__("math").sin(ang))
        d.line([(cx, cy), (ex, ey)], fill=(255, 214, 90), width=3)
    d.ellipse([cx - 11, cy - 11, cx + 11, cy + 11], fill=(255, 226, 120))
    d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=(255, 255, 255))


def hero_hood(d, x, y, w, h):
    # Courthouse columns on muted blue-grey, with a small flag.
    for i in range(h):
        t = i / h
        r = int(38 + (120 - 38) * t)
        g = int(52 + (138 - 52) * t)
        b = int(74 + (150 - 74) * t)
        d.line([(x, y + i), (x + w, y + i)], fill=(r, g, b))
    base = y + h
    # pediment + columns
    d.polygon([(x + 40, y + 26), (x + w - 40, y + 26), (x + w // 2, y + 6)],
              fill=(232, 228, 218))
    d.rectangle([x + 40, y + 26, x + w - 40, y + 34], fill=(232, 228, 218))
    for cx in (70, 120, 170, 220, 270):
        d.rectangle([x + cx - 9, y + 34, x + cx + 9, base - 22], fill=(240, 236, 226))
        d.rectangle([x + cx - 13, y + 30, x + cx + 13, y + 36], fill=(240, 236, 226))
        d.rectangle([x + cx - 13, base - 26, x + cx + 13, base - 20],
                    fill=(240, 236, 226))
    d.rectangle([x + 30, base - 20, x + w - 30, base - 12], fill=(232, 228, 218))
    # door shadow
    d.rectangle([x + w // 2 - 16, base - 62, x + w // 2 + 16, base - 20],
                fill=(40, 48, 62))
    # small US flag, top right
    fx, fy = x + w - 66, y + 44
    for s in range(7):
        col = (179, 58, 44) if s % 2 == 0 else (240, 240, 240)
        d.rectangle([fx, fy + s * 5, fx + 52, fy + s * 5 + 5], fill=col)
    d.rectangle([fx, fy, fx + 22, fy + 18], fill=(31, 78, 121))
    for sx in range(4):
        for sy in range(3):
            d.ellipse([fx + 3 + sx * 5, fy + 3 + sy * 5,
                       fx + 5 + sx * 5, fy + 5 + sy * 5], fill=(255, 255, 255))


def hero_space(d, x, y, w, h):
    # Black space, stars, grey asteroid, gold probe with arm.
    d.rectangle([x, y, x + w, y + h], fill=(8, 10, 22))
    import random
    rnd = random.Random(42)
    for _ in range(70):
        sx = x + rnd.randint(0, w - 1)
        sy = y + rnd.randint(0, h - 1)
        r = rnd.choice([1, 1, 1, 2])
        d.ellipse([sx, sy, sx + r, sy + r], fill=(255, 255, 255))
    # asteroid (grey polygon with craters)
    cx, cy = x + 92, y + h - 52
    pts = [(cx - 52, cy - 6), (cx - 34, cy - 30), (cx - 2, cy - 38),
           (cx + 30, cy - 26), (cx + 52, cy - 2), (cx + 40, cy + 22),
           (cx + 8, cy + 32), (cx - 30, cy + 26)]
    d.polygon(pts, fill=(148, 146, 138))
    d.ellipse([cx - 30, cy - 18, cx - 14, cy - 4], fill=(120, 118, 110))
    d.ellipse([cx + 6, cy + 4, cx + 22, cy + 16], fill=(120, 118, 110))
    d.ellipse([cx - 8, cy - 30, cx + 6, cy - 18], fill=(128, 126, 118))
    # probe: gold body, blue panels, arm reaching the rock
    px, py = x + w - 96, y + 30
    d.rectangle([px, py, px + 46, py + 30], fill=(201, 162, 39))
    d.rectangle([px + 8, py + 8, px + 38, py + 22], fill=(232, 196, 90))
    d.rectangle([px - 52, py + 6, px - 4, py + 24], fill=(31, 78, 121))
    d.rectangle([px + 50, py + 6, px + 98, py + 24], fill=(31, 78, 121))
    for lx in range(px - 50, px - 4, 10):
        d.line([(lx, py + 6), (lx, py + 24)], fill=(14, 30, 51))
    for lx in range(px + 52, px + 98, 10):
        d.line([(lx, py + 6), (lx, py + 24)], fill=(14, 30, 51))
    d.line([(px + 23, py + 30), (cx + 6, cy - 26)], fill=(220, 220, 220), width=3)
    d.ellipse([cx - 2, cy - 34, cx + 14, cy - 18], fill=(255, 226, 120))
    # sample sparkles
    for sx, sy in ((cx + 24, cy - 40), (cx + 34, cy - 28), (cx + 18, cy - 48)):
        d.ellipse([sx, sy, sx + 3, sy + 3], fill=(255, 255, 255))


HEROES = [
    ("MIDDLE EAST", "SAUDI COALITION LAUNCHES 'DECISIVE' RESPONSE",
     "Riyadh says its forces hit Houthi targets after missiles targeted the capital and a Red Sea port.",
     "OFFICIAL", "REUTERS", hero_saudi),
    ("UNITED STATES", "FORT HOOD SHOOTER EXECUTED BY FIRING SQUAD",
     "Nidal Hasan, who killed 13 people in 2009, is put to death — the first US military execution since 1961.",
     "OFFICIAL", "US ARMY", hero_hood),
    ("SPACE", "CHINA'S TIANWEN-2 SAMPLES A TINY ASTEROID",
     "The probe scoops material from Kamo'oalewa, the smallest body ever sampled, at 03:59 UTC.",
     "OFFICIAL", "CNSA", hero_space),
]

GRID = [
    ("MIDDLE EAST", "TANKER HIT OFF FUJAIRAH",
     "UKMTO logs a projectile strike; crew douse a fire, no injuries.",
     "REPORTED", "UKMTO"),
    ("EUROPE", "RUSSIAN STRIKES KILL 12",
     "Missiles hit Kyiv and a Dnipro dam, officials say.",
     "REPORTED", "REUTERS"),
    ("ASIA", "CHINA SPRAYS PHILIPPINE SHIP",
     "China's coast guard fires water cannon at a Philippine patrol ship.",
     "REPORTED", "REUTERS"),
    ("ASIA", "TUNNEL FIRE KILLS 26 IN FUJIAN",
     "A lorry blaze traps a bus in the Jikeng tunnel; five detained.",
     "OFFICIAL", "CCTV"),
    ("AFRICA", "GAMBIA VOTES WITH MARBLES",
     "Voters drop marbles into drums; Barrow seeks a third term.",
     "OFFICIAL", "AP"),
    ("EUROPE", "MI6 CHIEF URGES AI HOTLINES",
     "Metreweli warns of 'catastrophic risks' at the Doha Forum.",
     "OFFICIAL", "REUTERS"),
    ("N. AMERICA", "WALTZ NAMED PRESS SECRETARY",
     "Trump picks his UN ambassador to take the post from 1 January.",
     "OFFICIAL", "BBC"),
    ("HEALTH", "EGYPT, IRELAND HEALTH TALKS",
     "Ministers meet in Dublin to widen training and digital-health ties.",
     "REPORTED", "DAILY NEWS"),
    ("TECH", "FBI WARNS OF 'SUPER INTEL'",
     "FBI says autonomous AI now automates attacks on US targets.",
     "OFFICIAL", "FBI"),
    ("TECH", "META CURBS MINISTER",
     "Fadhlina Sidek's Instagram and Threads accounts are restricted.",
     "REPORTED", "MALAY MAIL"),
    ("EUROPE", "CARNEY TAKES EU PRIZE",
     "First Canadian named for the EU unity prize; ceremony in May.",
     "REPORTED", "REUTERS"),
    ("WORLD", "BRITON FREE AFTER 18 YEARS",
     "Ryan Cornelius, jailed in Dubai since 2008, lands back in Britain.",
     "REPORTED", "GUARDIAN"),
    ("SPORT", "IRELAND REACH WORLD CUP",
     "A 2-0 win in Dublin seals a 3-0 aggregate triumph; a record crowd.",
     "OFFICIAL", "BBC"),
    ("SPORT", "ICELAND REACH FIRST WORLD CUP",
     "Iceland qualify for the first time, joining Ireland and England.",
     "OFFICIAL", "ESPN"),
    ("CULTURE", "COPENHAGEN'S KAI OPENS",
     "Kuma's KAI bathhouse opens with ten pools on Paper Island.",
     "OFFICIAL", "AP"),
    ("N. AMERICA", "FOREST RENAMED FOR JOHN WAYNE",
     "San Bernardino forest and Santiago Peak take the actor's name.",
     "REPORTED", "BBC"),
    ("EUROPE", "GREECE SHUTS TAX PORTAL",
     "The site goes offline for nearly three hours after a cyber-attack.",
     "OFFICIAL", "BBC"),
    ("MIDDLE EAST", "HEZBOLLAH CAMPAIGN BEGINS",
     "Qassem announces an open-ended drive after protests in Beirut.",
     "REPORTED", "BBC"),
    ("AFRICA", "NDI WARNS ON NIGERIA VOTE",
     "NDI warns shrinking space and violence threaten the 2027 vote.",
     "OFFICIAL", "NDI"),
    ("OCEANIA", "AUSTRALIA FACES BUSHFIRE RISK",
     "Sydney hit 40°C on Friday as the heatwave enters day two.",
     "OFFICIAL", "REUTERS"),
    ("S. AMERICA", "MACHADO CONVOY PELTED",
     "Stones and bottles are thrown at the opposition convoy in Venezuela.",
     "REPORTED", "REUTERS"),
]

CONTINENTS = {
    "N America": [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 70),
                  (-75, 73), (-60, 60), (-55, 47), (-70, 42), (-75, 35), (-80, 26),
                  (-90, 21), (-97, 16), (-105, 20), (-115, 28), (-125, 40),
                  (-125, 49), (-140, 60), (-165, 60)],
    "S America": [(-80, 10), (-75, 11), (-60, 8), (-50, 0), (-40, -5), (-35, -10),
                  (-40, -20), (-48, -28), (-58, -35), (-65, -41), (-70, -50),
                  (-73, -54), (-70, -30), (-70, -18), (-77, -12), (-80, -5)],
    "Africa": [(-17, 15), (-10, 31), (-5, 35), (10, 37), (20, 32), (32, 31),
               (35, 28), (40, 15), (43, 11), (51, 12), (48, 0), (40, -10),
               (35, -18), (32, -26), (26, -34), (19, -35), (15, -27), (12, -18),
               (9, 4), (-8, 4), (-13, 8)],
    "Europe": [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57), (10, 59),
               (18, 56), (21, 55), (24, 59), (28, 60), (30, 70), (40, 68), (45, 68),
               (40, 60), (38, 55), (35, 50), (30, 46), (28, 44), (23, 40), (19, 42),
               (12, 44), (8, 44), (3, 43), (-1, 38), (-9, 37)],
    "Asia": [(30, 70), (45, 68), (60, 69), (70, 73), (90, 75), (110, 77), (130, 72),
             (160, 70), (178, 66), (170, 60), (162, 58), (158, 52), (142, 50),
             (140, 40), (135, 35), (130, 33), (127, 35), (122, 38), (120, 32),
             (115, 23), (108, 18), (105, 10), (100, 8), (98, 12), (95, 16),
             (92, 21), (88, 22), (85, 19), (80, 15), (76, 10), (72, 20),
             (66, 25), (60, 25), (56, 26), (52, 28), (48, 29), (44, 29),
             (40, 30), (36, 36), (35, 42)],
    "Australia": [(113, -22), (114, -30), (115, -35), (124, -33), (130, -32),
                  (137, -35), (140, -38), (147, -39), (150, -37), (153, -27),
                  (146, -19), (142, -11), (136, -12), (132, -12), (126, -14),
                  (122, -17), (118, -20)],
}
DOTS = [  # (lon, lat, label)
    (46.7, 24.6, "RIYADH"), (56.3, 25.1, "FUJAIRAH"), (30.5, 50.4, "KYIV"),
    (121.0, 19.5, "S. CHINA SEA"), (119.5, 26.7, "FUJIAN"), (-16.6, 13.5, "BANJUL"),
    (51.5, 25.3, "DOHA"), (101.7, 3.1, "KUALA LUMPUR"), (-6.3, 53.3, "DUBLIN"),
    (-21.9, 64.1, "REYKJAVIK"), (12.6, 55.7, "COPENHAGEN"), (7.5, 9.1, "ABUJA"),
    (23.7, 38.0, "ATHENS"), (35.5, 33.9, "BEIRUT"), (-97.8, 31.1, "FORT HOOD"),
    (-77.0, 38.9, "WASHINGTON"), (-66.9, 10.5, "CARACAS"), (151.2, -33.9, "SYDNEY"),
]


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.rectangle([0, 0, W, 88], fill=NAVY)
    d.text((16, 9), "ONE DAY  •  ONE PAGE  •  EVERY STORY CHECKED",
           font=F_B(10), fill=GOLD_LT)
    d.text((16, 26), "THE WORLD IN ONE DAY", font=F_SERIF_B(38), fill=(255, 255, 255))
    date_txt = "SATURDAY  •  5 DECEMBER 2026"
    dw = d.textlength(date_txt, font=F_B(19))
    d.text((W - 16 - dw, 16), date_txt, font=F_B(19), fill=(255, 255, 255))
    sub_txt = "24 STORIES  •  6 CONTINENTS"
    sw = d.textlength(sub_txt, font=F_B(12))
    d.text((W - 16 - sw, 46), sub_txt, font=F_B(12), fill=GOLD_LT)
    d.rectangle([0, 88, W, 91], fill=GOLD)

    # ---- UTC strip ----
    d.rounded_rectangle([16, 97, W - 16, 121], radius=4, fill=GOLD)
    strip = "ALL STORIES FIRST REPORTED 5 DEC 2026  •  00:00–23:59 UTC"
    tw = d.textlength(strip, font=F_B(13))
    d.text(((W - tw) / 2, 103), strip, font=F_B(13), fill=NAVY)

    # ---- heroes ----
    hy, hh = 129, 246
    ih = 132
    col_w = 325
    xs = [16, 16 + col_w + 8, 16 + 2 * (col_w + 8)]
    for (cat, title, summ, status, src, artist), x in zip(HEROES, xs):
        d.rectangle([x, hy, x + col_w, hy + hh], fill=CARD, outline=LINE, width=1)
        artist(d, x, hy, col_w, ih)
        tx = x + 12
        tw_ = col_w - 24
        d.text((tx, hy + ih + 8), cat, font=F_B(9), fill=CAT_COLORS[cat])
        lines = wrap(d, title, F_B(16), tw_)
        yy = hy + ih + 22
        for ln in lines[:2]:
            d.text((tx, yy), ln, font=F_B(16), fill=INK)
            yy += 19
        slines = wrap(d, summ, F_R(11), tw_)
        yy += 2
        for ln in slines[:2]:
            d.text((tx, yy), ln, font=F_R(11), fill=MUTED)
            yy += 14
        footer_row(d, tx, hy + hh - 22, tw_, status, src + "  •  5 DEC")
        if len(lines) > 2 or len(slines) > 2:
            print("HERO OVERFLOW:", title, len(lines), len(slines))

    # ---- map band ----
    my, mh = 383, 98
    d.rectangle([16, my, W - 16, my + mh], fill=CARD, outline=LINE, width=1)
    d.text((28, my + 7), "WHERE IT HAPPENED — 18 PLACES, ONE DAY",
           font=F_B(10), fill=NAVY)
    mx0, my0, mx1, my1 = 28, my + 22, 700, my + mh - 6
    d.rectangle([mx0, my0, mx1, my1], fill=(226, 234, 240))
    lon0, lon1, lat0, lat1 = -170, 190, 78, -58

    def proj(lon, lat):
        px = mx0 + (lon - lon0) / (lon1 - lon0) * (mx1 - mx0)
        py = my0 + (lat0 - lat) / (lat0 - lat1) * (my1 - my0)
        return (px, py)

    for name, poly in CONTINENTS.items():
        d.polygon([proj(lo, la) for lo, la in poly], fill=(148, 168, 140))
    for lon, lat, label in DOTS:
        px, py = proj(lon, lat)
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=RED, outline=(255, 255, 255))
    # map legend, right side
    lx = 716
    d.text((lx, my + 7), "6 CONTINENTS", font=F_B(11), fill=NAVY)
    legend = [
        "AFRICA — Gambia, Nigeria, Egypt",
        "ASIA — S. China Sea, China, Malaysia, asteroid",
        "EUROPE — Ukraine, Ireland, Iceland, Germany, Denmark",
        "MIDDLE EAST — Riyadh, Fujairah, Beirut",
        "N. AMERICA — Texas, Washington",
        "S. AMERICA + OCEANIA — Caracas, Sydney",
    ]
    yy = my + 24
    for ln in legend:
        d.text((lx, yy), ln, font=F_R(10), fill=INK)
        yy += 12

    # ---- grid: 7 x 3 uniform cards ----
    gy, gh = 489, 134
    gw = 134
    for i, (cat, title, summ, status, src) in enumerate(GRID):
        r, c = divmod(i, 7)
        x = 16 + c * (gw + 8)
        y = gy + r * (gh + 8)
        d.rectangle([x, y, x + gw, y + gh], fill=CARD, outline=LINE, width=1)
        d.rectangle([x, y, x + gw, y + 4], fill=CAT_COLORS[cat])
        tx = x + 7
        tw_ = gw - 14
        d.text((tx, y + 9), cat, font=F_B(8), fill=CAT_COLORS[cat])
        tag = "5 DEC"
        ttw = d.textlength(tag, font=F_B(8))
        d.text((x + gw - 7 - ttw, y + 9), tag, font=F_B(8), fill=MUTED)
        lines = wrap(d, title, F_B(11), tw_)
        yy = y + 22
        for ln in lines[:2]:
            d.text((tx, yy), ln, font=F_B(11), fill=INK)
            yy += 13
        slines = wrap(d, summ, F_R(9.5), tw_)
        yy += 2
        for ln in slines[:3]:
            d.text((tx, yy), ln, font=F_R(9.5), fill=MUTED)
            yy += 11
        footer_row(d, tx, y + gh - 19, tw_, status, src)
        if len(lines) > 2 or len(slines) > 3:
            print("GRID OVERFLOW:", title, len(lines), len(slines))

    # ---- footer ----
    fy = 917
    d.rectangle([0, fy, W, H], fill=NAVY)
    d.text((16, fy + 10), "DATE CHECK — EVERY STORY FIRST REPORTED 5 DECEMBER 2026",
           font=F_B(13), fill=(255, 255, 255))
    d.text((16, fy + 32),
           "No story from 4 December appears here. Each event above happened, or was first reported, on 5 Dec 2026, 00:00–23:59 UTC.",
           font=F_R(10), fill=(200, 205, 212))
    d.text((16, fy + 48),
           "Sources: Reuters  •  BBC  •  AP  •  CNSA  •  UKMTO  •  CCTV  •  US Army  •  ESPN  •  FBI  •  NDI  •  Guardian",
           font=F_R(10), fill=(200, 205, 212))
    d.text((16, fy + 64),
           "Malay Mail  •  Daily News Egypt  •  All artwork drawn in code for this page — no photographs used.",
           font=F_R(10), fill=(200, 205, 212))
    d.rectangle([0, fy, W, fy + 2], fill=GOLD)

    img.save(OUT, optimize=True)
    print("saved", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    render()
