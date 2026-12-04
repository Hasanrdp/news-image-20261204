# Friday 4 December 2026 — the world's news in one image.
# Draws a 1024x1024 front page with PIL (standard library + Pillow only),
# no network, no clock, no randomness: the same code always writes the same
# bytes. The program verifies its own output against the pinned hash and
# byte count below before it reports success.
#
# Sources (all first reported on Friday 4 December 2026, in some time zone):
# Reuters (Kim returns home), WSJ/CNN (Kim-Xi summit), Jagran / Daily Jagran /
# SelfStudys 4 December round-ups (India bills, Gukesh, UAE/Sudan, UN hunger
# appeal, Huang, El Nino, Nepal toll, tigers, Flipkart, Narang, CAT),
# The Air Media 4 December world feed (Rubio/NATO, Mauritania boat, West Bank
# churches, Gaza force, UN Lebanon report, Nidal Hasan), news-world.net
# 2026-12-04 rows (Germany EVs, UK asylum, Quebec, Romania, Ecuador,
# Russia summons envoys), Bahjom week-49 recap updated 4 Dec (Kyiv strikes,
# Sanchez probe), Morningstar/WSJ 3 Dec briefing (Bitcoin, encryption warning).

import hashlib
import os
import sys

from PIL import Image, ImageDraw, ImageFont

EXPECTED_SHA256 = "0a5e97d976c06787ec761e3d1c45918415b6ffa1080733f1d54852df32ede11a"  # pinned after the first trial run
EXPECTED_BYTES = 168210   # pinned after the first trial run

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (26, 26, 26)
RED = (179, 32, 44)
BLUE = (31, 78, 121)
GREY = (110, 106, 96)
LIGHT = (232, 226, 212)
GOLD = (176, 141, 60)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text(draw, xy, s, fnt, fill=INK):
    draw.text(xy, s, font=fnt, fill=fill)


def rule(draw, x0, y, x1, width=1, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def draw_masthead(d):
    f_big = font(SERIF, 62)
    f_small = font(SANS_B, 11)
    f_date = font(SANS_B, 25)
    f_sub = font(SANS, 12)
    text(d, (24, 14), "THE WORLD", f_big)
    text(d, (700, 30), "No. 338", f_small, GREY)
    text(d, (700, 48), "ONE DAY, ONE PAGE", f_small, GREY)
    rule(d, 24, 88, 1000, 3)
    rule(d, 24, 93, 1000, 1)
    text(d, (24, 102), "FRIDAY 4 DECEMBER 2026", f_date, RED)
    right = "35 STORIES  ·  7 REGIONS  ·  FIRST REPORTED TODAY"
    tw = d.textlength(right, font=f_sub)
    text(d, (1000 - tw, 108), right, f_sub, GREY)
    rule(d, 24, 136, 1000, 1)


def draw_train_scene(d, x, y, w, h):
    # Dusk sky over Beijing: Great Hall colonnade, armoured train, red flags.
    for i in range(h):
        t = i / max(h - 1, 1)
        r = int(44 + (232 - 44) * t)
        g = int(62 + (160 - 62) * t)
        b = int(80 + (76 - 80) * t)
        d.line([(x, y + i), (x + w, y + i)], fill=(r, g, b))
    d.ellipse([x + w - 78, y + 12, x + w - 38, y + 52], fill=(240, 190, 110))
    # Great Hall silhouette
    d.rectangle([x + 18, y + h - 92, x + w - 18, y + h - 52], fill=(58, 48, 40))
    d.polygon([(x + 8, y + h - 92), (x + w // 2, y + h - 118),
               (x + w - 8, y + h - 92)], fill=(48, 40, 34))
    for i in range(9):
        cx = x + 34 + i * ((w - 68) // 8)
        d.rectangle([cx, y + h - 88, cx + 7, y + h - 52], fill=(214, 200, 170))
    # Armoured train
    ty = y + h - 46
    for i in range(4):
        cx = x + 26 + i * 82
        d.rectangle([cx, ty, cx + 76, ty + 30], fill=(34, 64, 44))
        d.rectangle([cx + 6, ty + 6, cx + 70, ty + 14], fill=(210, 220, 205))
        for wx in range(4):
            d.rectangle([cx + 10 + wx * 16, ty + 17, cx + 20 + wx * 16, ty + 25],
                        fill=(240, 200, 90))
    d.rectangle([x, ty + 32, x + w, ty + 36], fill=(30, 30, 30))
    d.rectangle([x, ty + 40, x + w, ty + 42], fill=(90, 86, 76))
    # Flags
    for fx in (x + 30, x + w - 44):
        d.line([(fx, y + 14), (fx, y + 44)], fill=(220, 220, 210), width=2)
        d.polygon([(fx, y + 14), (fx + 22, y + 20), (fx, y + 26)], fill=RED)
    f_cap = font(SANS_B, 11)
    text(d, (x + 4, y + h - 16), "BEIJING — THE ARMOURED TRAIN ROLLS IN",
         f_cap, (255, 255, 255))


def draw_kyiv_scene(d, x, y, w, h):
    # Kyiv skyline at night: dark towers, orange fire glow, smoke.
    d.rectangle([x, y, x + w, y + h], fill=(24, 28, 44))
    d.ellipse([x + w - 34, y + 8, x + w - 12, y + 30], fill=(226, 220, 200))
    # Towers as fractions of the panel width, heights as fractions of h.
    towers = [(0.00, 0.45, 0.12, 0.85), (0.14, 0.32, 0.11, 0.98),
              (0.27, 0.52, 0.13, 0.78), (0.42, 0.40, 0.11, 0.92),
              (0.55, 0.58, 0.12, 0.72), (0.69, 0.34, 0.11, 0.98),
              (0.82, 0.48, 0.12, 0.82)]
    for fx, top, fw, bot in towers:
        tx, tw = x + fx * w, fw * w
        d.rectangle([tx, y + top * h, tx + tw, y + bot * h], fill=(12, 14, 24))
        for wy in range(3):
            wyy = y + top * h + 8 + wy * 14
            if wyy < y + bot * h - 6:
                d.rectangle([tx + 3, wyy, tx + 7, wyy + 6], fill=(240, 200, 90))
    # Fire glow and smoke over the opera district
    d.polygon([(x + 0.42 * w, y + h - 12), (x + 0.55 * w, y + 0.30 * h),
               (x + 0.68 * w, y + h - 12)], fill=(226, 110, 40))
    d.polygon([(x + 0.48 * w, y + h - 12), (x + 0.56 * w, y + 0.55 * h),
               (x + 0.64 * w, y + h - 12)], fill=(245, 180, 60))
    for sx, sy, sr in ((0.72, 0.28, 0.07), (0.80, 0.18, 0.09), (0.88, 0.28, 0.06)):
        cx, cy, r = x + sx * w, y + sy * h, sr * w
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(120, 118, 112))
    d.rectangle([x, y + h - 13, x + w, y + h], fill=(26, 26, 26))
    f_cap = font(SANS_B, 10)
    text(d, (x + 4, y + h - 11), "KYIV — OPERA DISTRICT HIT",
         f_cap, (255, 255, 255))


def draw_parliament_scene(d, x, y, w, h):
    # New Delhi: parliament dome, columns, tricolour flag.
    d.rectangle([x, y, x + w, y + h], fill=(214, 200, 168))
    d.ellipse([x + w // 2 - 46, y + 8, x + w // 2 + 46, y + 50], fill=(176, 120, 60))
    d.rectangle([x + w // 2 - 6, y + 2, x + w // 2 + 6, y + 12], fill=(140, 96, 50))
    d.rectangle([x + 30, y + 50, x + w - 30, y + h - 18], fill=(120, 92, 66))
    for i in range(8):
        cx = x + 44 + i * ((w - 88) // 7)
        d.rectangle([cx, y + 56, cx + 8, y + h - 18], fill=(232, 220, 196))
    d.rectangle([x + 30, y + h - 18, x + w - 30, y + h - 12], fill=(96, 74, 52))
    fx = x + w - 34
    d.line([(fx, y + 6), (fx, y + 34)], fill=(60, 60, 60), width=2)
    d.rectangle([fx, y + 6, fx + 26, y + 13], fill=(255, 153, 51))
    d.rectangle([fx, y + 13, fx + 26, y + 20], fill=(255, 255, 255))
    d.rectangle([fx, y + 20, fx + 26, y + 27], fill=(19, 136, 8))
    d.rectangle([x, y + h - 12, x + w, y + h], fill=(26, 26, 26))
    f_cap = font(SANS_B, 10)
    text(d, (x + 4, y + h - 11), "NEW DELHI — VOTE 177–65",
         f_cap, (255, 255, 255))


def draw_chess_panel(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 232, 214))
    bs = 84
    bx, by = x + 14, y + 12
    for r in range(8):
        for c in range(8):
            col = (232, 222, 196) if (r + c) % 2 == 0 else (74, 60, 44)
            d.rectangle([bx + c * (bs // 8), by + r * (bs // 8),
                         bx + (c + 1) * (bs // 8), by + (r + 1) * (bs // 8)],
                        fill=col)
    # Two kings and a rook: white king e1, black king e8, white rook a1.
    def piece(cx, cy, fill, outline):
        d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=fill, outline=outline,
                  width=2)
        d.text((cx - 3, cy - 6), "K", font=font(SANS_B, 11),
               fill=outline if fill == (255, 255, 255) else (255, 255, 255))
    cell = bs // 8
    piece(bx + 4 * cell + cell // 2, by + 7 * cell + cell // 2,
          (255, 255, 255), INK)
    piece(bx + 4 * cell + cell // 2, by + 0 * cell + cell // 2, INK, (255, 255, 255))
    d.rectangle([bx + 2, by + 7 * cell + 2, bx + cell - 2, by + 8 * cell - 2],
                fill=(255, 255, 255), outline=INK)
    f_t = font(SANS_B, 12)
    f_b = font(SANS, 11)
    text(d, (x + 112, y + 16), "GENEVA", f_t, RED)
    for i, ln in enumerate(wrap(d, "Gukesh draws Game 7 with Sindarov at the World Chess Championship.",
                                f_b, w - 126)):
        text(d, (x + 112, y + 34 + i * 14), ln, f_b)


def draw_gaza_panel(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(96, 104, 116))
    for i in range(46):
        rx = x + (i * 37) % w
        ry = y + (i * 53) % (h - 30)
        d.line([(rx, ry), (rx - 5, ry + 12)], fill=(200, 210, 225), width=1)
    gy = y + h - 44
    d.rectangle([x, gy, x + w, y + h], fill=(120, 100, 74))
    for tx in (16, 96, 176):
        d.polygon([(x + tx, gy + 26), (x + tx + 30, gy - 6), (x + tx + 60, gy + 26)],
                  fill=(226, 214, 186))
        d.rectangle([x + tx + 24, gy + 10, x + tx + 36, gy + 26], fill=(90, 80, 64))
    f_t = font(SANS_B, 12)
    f_b = font(SANS, 11)
    text(d, (x + 14, y + 10), "GAZA", f_t, (255, 255, 255))
    for i, ln in enumerate(wrap(d, "Heavy rain soaks displaced families as Israel approves a limited stabilisation force.",
                                f_b, w - 28)):
        text(d, (x + 14, y + 28 + i * 14), ln, f_b, (240, 240, 235))


def draw_markets_panel(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(18, 26, 36))
    f_t = font(SANS_B, 12)
    f_b = font(SANS, 11)
    text(d, (x + 14, y + 10), "MARKETS", f_t, (240, 190, 90))
    for i, ln in enumerate(wrap(d, "Bitcoin sinks as spy chiefs warn AI can break encryption; cyber stocks jump.",
                                f_b, w - 28)):
        text(d, (x + 14, y + 28 + i * 14), ln, f_b, (225, 225, 220))
    # Candlesticks falling left to right, under the text.
    candles = [(0, 8), (3, 12), (7, 16), (11, 20), (15, 24), (19, 28)]
    base_y = y + 62
    for i, (top, bot) in enumerate(candles):
        px = x + 22 + i * 44
        col = RED if i >= 3 else (90, 140, 90)
        d.line([(px + 9, base_y + top), (px + 9, base_y + bot)], fill=col, width=2)
        d.rectangle([px, base_y + top + 3, px + 18, base_y + bot - 3], fill=col)


# A coarse world map: land spans per row (64 columns of longitude,
# 28 rows of latitude, 72N to 56S). Each span is (first_col, last_col).
MAP_SPANS = {
    0: [(2, 6), (8, 21), (23, 27), (42, 63)],
    1: [(2, 7), (7, 22), (23, 27), (28, 29), (38, 63)],
    2: [(3, 8), (8, 22), (24, 27), (33, 37), (38, 63)],
    3: [(4, 9), (9, 23), (31, 31), (33, 38), (39, 63)],
    4: [(5, 10), (10, 24), (31, 32), (32, 40), (41, 63)],
    5: [(10, 20), (21, 24), (31, 32), (32, 41), (42, 55), (57, 58)],
    6: [(10, 20), (31, 41), (42, 48), (49, 55), (56, 58)],
    7: [(10, 19), (30, 33), (34, 41), (42, 48), (49, 56), (56, 58)],
    8: [(11, 18), (30, 32), (33, 41), (42, 45), (44, 49), (50, 56)],
    9: [(11, 16), (29, 34), (35, 42), (43, 49), (50, 55)],
    10: [(12, 16), (29, 35), (36, 42), (44, 48), (49, 52), (53, 56)],
    11: [(13, 17), (29, 36), (37, 42), (44, 47), (49, 51), (53, 55)],
    12: [(14, 17), (29, 37), (38, 42), (45, 47), (49, 51), (53, 54)],
    13: [(15, 17), (29, 38), (39, 42), (45, 46), (49, 51), (52, 55)],
    14: [(16, 19), (29, 37), (38, 41), (49, 52), (55, 57)],
    15: [(17, 21), (30, 36), (38, 41), (50, 54), (55, 58)],
    16: [(18, 22), (30, 35), (38, 40), (51, 54), (56, 59)],
    17: [(18, 23), (30, 35), (37, 40), (52, 55), (57, 60)],
    18: [(19, 24), (30, 34), (37, 39), (55, 56)],
    19: [(20, 25), (30, 34), (36, 39), (40, 41), (53, 58)],
    20: [(20, 25), (30, 33), (34, 36), (40, 41), (52, 59)],
    21: [(21, 25), (30, 35), (40, 41), (52, 58)],
    22: [(21, 24), (30, 34), (53, 57)],
    23: [(21, 24), (30, 33), (54, 57)],
    24: [(21, 23), (58, 58), (62, 63)],
    25: [(21, 23), (62, 63)],
    26: [(21, 22)],
    27: [(21, 22)],
}
# Red dots: (col, row) of the day's datelines.
MAP_DOTS = [(55, 8), (37, 5), (46, 10), (33, 5), (39, 9), (15, 7),
            (31, 12), (52, 12), (44, 11), (56, 6)]


def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(222, 232, 238))
    cw, ch = w / 64.0, h / 28.0
    for row, spans in MAP_SPANS.items():
        for c0, c1 in spans:
            d.rectangle([x + c0 * cw, y + row * ch,
                         x + (c1 + 1) * cw - 1, y + (row + 1) * ch - 1],
                        fill=(90, 110, 86))
    for col, row in MAP_DOTS:
        cx, cy = x + (col + 0.5) * cw, y + (row + 0.5) * ch
        d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=RED,
                  outline=(255, 255, 255), width=1)
    f_t = font(SANS_B, 10)
    text(d, (x + 2, y + h - 13), "WHERE THE DAY HAPPENED", f_t, BLUE)


GRID = [
    # (region, headline, summary)
    ("U.S.", "Huang grilled by US Senate",
     "Nvidia chief faces Congress over chips and China ties."),
    ("MIDDLE EAST", "UN: Israel likely committed war crimes",
     "Report finds crimes against humanity in Lebanon."),
    ("MIDDLE EAST", "Settlers torch West Bank churches",
     "Attacks on churches condemned as tensions rise."),
    ("AFRICA", "UAE quits the Quad on Sudan",
     "Abu Dhabi cites rifts over how to reach peace."),
    ("AFRICA", "UN seeks $2.8bn to fight hunger",
     "Guterres warns of famine risk in Horn of Africa."),
    ("AFRICA", "Migrant boat capsizes off Mauritania",
     "Families lost on the Senegal route to Europe."),
    ("ASIA", "Nepal flood toll reaches 5,366",
     "3,915 missing declared dead after August floods."),
    ("ASIA", "Kathmandu Valley Vision 2040",
     "Nepal unveils plan for a cleaner, safer capital."),
    ("ASIA", "ADB gives Dhaka $350m for schools",
     "Education package backs inclusive learning."),
    ("ASIA", "Hasina plans return to Bangladesh",
     "Ex-PM says she will return before or after 16 Dec."),
    ("ASIA", "Seoul bets big on electric cars",
     "Tax credits and battery plans target 2m EVs by 2030."),
    ("ASIA", "Jakarta marks Anti-Corruption Day",
     "Graft commission holds events in five provinces."),
    ("EUROPE", "Russia summons French, British envoys",
     "Moscow protests over a fake Macron call transcript."),
    ("WORLD", "Strongest El Niño on record to peak",
     "UN warns the peak will come in December–January."),
    ("EUROPE", "Norway to axe Nobel panel chief",
     "Ruling party moves against peace prize committee head."),
    ("EUROPE", "Germany's electric car boom",
     "Pure EVs outsell hybrids for the first time in November."),
    ("MIDDLE EAST", "Bennett veto bid fails in Israel",
     "MPs open coalition talks with Eisenkot."),
    ("EUROPE", "Sánchez faces first graft probe",
     "Spain's caretaker PM under direct investigation."),
    ("ASIA", "M5.5 quake hits Turkey's Çorum",
     "Tremor strikes central region, disaster agency says."),
    ("EUROPE", "UK asylum plan 'could cost £1bn'",
     "Refugee Council warns over Mahmood's new rules."),
    ("SPORT", "Haaland hits milestone for City",
     "Manchester City win again; Arsenal's lead is cut."),
]

ALSO_TODAY = [
    "Four tigers found dead in Maharashtra",
    "Flipkart names Rohit Bhagat as CEO",
    "Gagan Narang to lead Olympic body",
    "Ecuador journalist Beltrán murdered",
    "Romania's Dan rejects graft claim",
    "Québec tables eviction bill",
    "CAT 2026 answer key released",
    "Raghavan joins Royal Society",
]


def draw_grid(d, x, y, w, h):
    f_tag = font(SANS_B, 10)
    f_head = font(SANS_B, 13)
    f_body = font(SANS, 11)
    col_w = (w - 32) // 3
    row_h = h // 7
    for i, (region, headline, summary) in enumerate(GRID):
        col, row = i % 3, i // 3
        cx = x + col * (col_w + 16)
        cy = y + row * row_h
        text(d, (cx, cy), region, f_tag, RED)
        text(d, (cx, cy + 13), headline, f_head)
        text(d, (cx, cy + 29), summary, f_body, (60, 58, 50))
        if row < 6:
            d.line([(cx, cy + row_h - 6), (cx + col_w, cy + row_h - 6)],
                   fill=LIGHT, width=1)


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    f_kick = font(SANS_B, 12)
    f_lead = font(SERIF, 30)
    f_deck = font(SANS, 14)
    f_body = font(SANS, 12)
    f_cap = font(SANS_B, 11)

    draw_masthead(d)

    # ---- Lead story: Kim returns home ----
    ly = 146
    text(d, (24, ly), "ASIA  ·  DIPLOMACY", f_kick, RED)
    lead_head = ["Kim heads home after first", "state visit to China"]
    for i, ln in enumerate(lead_head):
        text(d, (24, ly + 20 + i * 34), ln, f_lead)
    deck = ("North Korea's leader leaves Beijing saying the trip took ties "
            "with China to a \u201cnew stage\u201d — the first state visit by "
            "a North Korean leader since 1982.")
    for i, ln in enumerate(wrap(d, deck, f_deck, 560)):
        text(d, (24, ly + 90 + i * 18), ln, f_deck, (50, 48, 42))
    body = ("Kim Jong Un crossed back into North Korea at dawn aboard his "
            "armoured train after talks with Xi Jinping. The two leaders "
            "pledged deeper ties and cross-border infrastructure, 65 years "
            "after their mutual defence pact.")
    for i, ln in enumerate(wrap(d, body, f_body, 560)):
        text(d, (24, ly + 128 + i * 15), ln, f_body, (60, 58, 50))
    draw_train_scene(d, 612, ly, 388, 168)
    rule(d, 24, 322, 1000, 1)

    # ---- Second row: Kyiv and Delhi ----
    ry = 332
    half = 476
    text(d, (24, ry), "EUROPE  ·  WAR", f_kick, RED)
    for i, ln in enumerate(wrap(d, "Russia strikes Kyiv for a third day",
                                font(SERIF, 21), 296)):
        text(d, (24, ry + 20 + i * 25), ln, font(SERIF, 21))
    kyiv = ("Missiles hit the capital's opera house district, killing at "
            "least ten civilians. At NATO, US Secretary of State Marco "
            "Rubio warned the war threatens to spill into a wider conflict.")
    for i, ln in enumerate(wrap(d, kyiv, f_body, 296)):
        text(d, (24, ry + 76 + i * 15), ln, f_body, (60, 58, 50))
    draw_kyiv_scene(d, 330, ry + 18, 170, 132)

    text(d, (524, ry), "ASIA  ·  INDIA", f_kick, RED)
    for i, ln in enumerate(wrap(d, "India passes women's reservation bills",
                                font(SERIF, 21), 296)):
        text(d, (524, ry + 20 + i * 25), ln, font(SERIF, 21))
    delhi = ("The Rajya Sabha cleared the Constitution (132nd Amendment) "
             "Bill 177–65, with the Delimitation Bill, opening the way to "
             "reserved seats for women in legislatures.")
    for i, ln in enumerate(wrap(d, delhi, f_body, 296)):
        text(d, (524, ry + 76 + i * 15), ln, f_body, (60, 58, 50))
    draw_parliament_scene(d, 830, ry + 18, 170, 132)
    rule(d, 24, 470, 1000, 1)

    # ---- Scenes strip ----
    sy = 480
    draw_chess_panel(d, 24, sy, 314, 118)
    draw_gaza_panel(d, 355, sy, 314, 118)
    draw_markets_panel(d, 686, sy, 314, 118)
    rule(d, 24, 608, 1000, 1)

    # ---- Story grid ----
    draw_grid(d, 24, 618, 976, 312)
    rule(d, 24, 934, 1000, 1)

    # ---- Bottom strip: map + also today ----
    by = 944
    draw_map(d, 24, by, 330, 62)
    text(d, (370, by), "ALSO TODAY", font(SANS_B, 11), RED)
    f_also = font(SANS, 11)
    for i, item in enumerate(ALSO_TODAY):
        col, row = i % 2, i // 2
        text(d, (370 + col * 315, by + 16 + row * 13), "·  " + item, f_also)
    rule(d, 24, 1010, 1000, 1)
    foot = ("All 35 stories first reported on Friday 4 December 2026  ·  "
            "Drawn in code — no photographs  ·  THE WORLD")
    text(d, (24, 1013), foot, font(SANS, 9), GREY)
    return img


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path):
            os.remove(path)
    img = build()
    out_path = os.path.join(out_dir, "entry.png")
    img.save(out_path, format="PNG", optimize=True)
    data = open(out_path, "rb").read()
    sha = hashlib.sha256(data).hexdigest()
    size = len(data)
    if size > 1048576 or img.size != (1024, 1024):
        print(f"gate: entry.png is {size} bytes, {img.size[0]}x{img.size[1]}",
              file=sys.stderr)
        sys.exit(1)
    if EXPECTED_SHA256 is not None and sha != EXPECTED_SHA256:
        print(f"hash mismatch: got {sha}, expected {EXPECTED_SHA256}",
              file=sys.stderr)
        sys.exit(1)
    if EXPECTED_BYTES is not None and size != EXPECTED_BYTES:
        print(f"size mismatch: got {size}, expected {EXPECTED_BYTES}",
              file=sys.stderr)
        sys.exit(1)
    print(f"entry.png: {size} bytes, 1024x1024, sha256 {sha}")


if __name__ == "__main__":
    main()
