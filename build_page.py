#!/usr/bin/env python3
"""THE SATURDAY COMPASS - one-page world newspaper for Saturday 28 November 2026.
Original PIL front-page generator. All art is drawn with primitive shapes.
Running this file writes entry.png (1024x1024) next to it."""
import os, math, random
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER   = (246, 241, 228)
PAPER2  = (238, 231, 213)
INK     = (22, 20, 18)
SOFT    = (74, 68, 58)
RULE    = (30, 28, 25)
RED     = (164, 32, 28)
BLUE    = (30, 62, 110)
GOLD    = (176, 128, 32)
SCENE_BG= (226, 219, 198)

FD = "/usr/share/fonts/truetype/dejavu/"
def F(name, size): return ImageFont.truetype(FD + name, size)
SERIF_B = "DejaVuSerif-Bold.ttf"
SERIF   = "DejaVuSerif.ttf"
SANS    = "DejaVuSans.ttf"
SANS_B  = "DejaVuSans-Bold.ttf"
MONO    = "DejaVuSansMono.ttf"

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img, "RGBA")

def tw(font, s):
    b = d.textbbox((0, 0), s, font=font)
    return b[2] - b[0]

def wrap(text, font, width):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if tw(font, t) <= width: cur = t
        else:
            if cur: lines.append(cur)
            cur = w_
    if cur: lines.append(cur)
    return lines

def text_block(x, y, text, font, width, fill=INK, leading=1.18, max_lines=None):
    lines = wrap(text, font, width)
    if max_lines and len(lines) > max_lines:
        lines = lines[:max_lines]
        last = lines[-1]
        while last and tw(font, last + "…") > width: last = last[:-1]
        lines[-1] = last + "…"
    lh = int(font.size * leading)
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y

def fit_font(text, name, start, width, min_size=9):
    s = start
    while s > min_size and tw(F(name, s), text) > width: s -= 1
    return F(name, s)

def hline(x0, x1, y, wdt=1, fill=RULE): d.line([(x0, y), (x1, y)], fill=fill, width=wdt)
def vline(x, y0, y1, wdt=1, fill=RULE): d.line([(x, y0), (x, y1)], fill=fill, width=wdt)
def box(x0, y0, x1, y1, fill=None, outline=RULE, wdt=1):
    d.rectangle([x0, y0, x1, y1], fill=fill, outline=outline, width=wdt)

def kicker(x, y, text, fill=RED, size=11):
    d.text((x, y), text.upper(), font=F(SANS_B, size), fill=fill)
    return y + size + 5

# ---------------- SCENES (flat primitive art) ----------------
def scene_frame(x, y, w, h):
    box(x, y, x + w, y + h, fill=SCENE_BG, outline=RULE, wdt=1)
    return (x, y, w, h)

def sc_missile(x, y, w, h):
    scene_frame(x, y, w, h)
    d.rectangle([x, y + h - 16, x + w, y + h], fill=(196, 186, 158))
    for bx, bw, bh in [(0.06, 0.10, 0.34), (0.20, 0.07, 0.22), (0.32, 0.12, 0.42), (0.50, 0.08, 0.28), (0.63, 0.11, 0.38), (0.80,  0.09, 0.25)]:
        d.rectangle([x + w*bx, y + h - 16 - h*bh, x + w*bx + w*bw, y + h - 16], fill=(110, 100, 84))
    # incoming missile
    mx, my = x + w*0.16, y + h*0.20
    d.line([(mx, my), (mx + w*0.30, my + h*0.26)], fill=INK, width=3)
    d.polygon([(mx + w*0.30, my + h*0.26), (mx + w*0.26, my + h*0.20), (mx + w*0.34, my + h*0.22)], fill=RED)
    # interceptor + burst
    ix, iy = x + w*0.52, y + h*0.62
    d.line([(ix, iy), (mx + w*0.33, my + h*0.30)], fill=BLUE, width=2)
    cx, cy = mx + w*0.36, my + h*0.32
    for a in range(0, 360, 30):
        r = w*0.075
        d.line([(cx, cy), (cx + r*math.cos(math.radians(a)), cy + r*math.sin(math.radians(a)))], fill=GOLD, width=2)
    d.ellipse([cx-5, cy-5, cx+5, cy+5], fill=RED)

def sc_school(x, y, w, h, smoke=True):
    scene_frame(x, y, w, h)
    gy = y + h * 0.84
    d.rectangle([x, gy, x + w, y + h], fill=(196, 186, 158))
    hw = w * 0.44; hx = x + (w - hw) / 2
    htop = gy - h * 0.46
    d.rectangle([hx, htop, hx + hw, gy], fill=(214, 205, 182), outline=INK)
    d.polygon([(hx - 5, htop), (hx + hw + 5, htop), (hx + hw/2, htop - h*0.24)], fill=(120, 60, 44))
    d.rectangle([hx + hw*0.42, gy - h*0.20, hx + hw*0.58, gy], fill=(90, 70, 50))
    d.rectangle([hx + hw*0.10, htop + h*0.08, hx + hw*0.28, htop + h*0.24], fill=(90, 110, 130))
    d.rectangle([hx + hw*0.72, htop + h*0.08, hx + hw*0.90, htop + h*0.24], fill=(90, 110, 130))
    if smoke:
        for sx, sy, r in [(0.66, 0.20, 0.10), (0.74, 0.13, 0.13), (0.84, 0.08, 0.16)]:
            rr = h * r
            d.ellipse([x + w*sx - rr, y + h*sy - rr, x + w*sx + rr, y + h*sy + rr], fill=(105, 100, 94))

def sc_blast(x, y, w, h):
    scene_frame(x, y, w, h)
    gy = y + h - 12
    d.rectangle([x, gy, x + w, y + h], fill=(190, 178, 148))
    cx, cy = x + w*0.46, gy
    for a in range(-160, -19, 16):
        r = h*0.52
        d.line([(cx, cy), (cx + r*math.cos(math.radians(a)), cy + r*math.sin(math.radians(a)))], fill=GOLD, width=3)
    d.polygon([(cx - w*0.16, gy), (cx, gy - h*0.34), (cx + w*0.16, gy)], fill=RED)
    d.polygon([(cx - w*0.08, gy), (cx, gy - h*0.22), (cx + w*0.08, gy)], fill=(232, 160, 60))
    d.rectangle([x + w*0.68, gy - h*0.30, x + w*0.92, gy], fill=(214, 205, 182), outline=INK)
    d.polygon([(x + w*0.66, gy - h*0.30), (x + w*0.94, gy - h*0.30), (x + w*0.80, gy - h*0.44)], fill=(120, 60, 44))

def sc_ballot(x, y, w, h, stripes=None):
    scene_frame(x, y, w, h)
    bw = w * 0.52; bx = x + (w - bw) / 2
    by = y + h * 0.50; bh = h * 0.38
    # paper sheet sliding into the slot, with a bold check
    cx = x + w / 2
    d.polygon([(cx - w*0.13, y + h*0.05), (cx + w*0.11, y + h*0.09), (cx + w*0.09, y + h*0.52), (cx - w*0.15, y + h*0.48)],
              fill=(250, 248, 240), outline=INK)
    d.line([(cx - w*0.06, y + h*0.24), (cx - w*0.015, y + h*0.33), (cx + w*0.06, y + h*0.15)], fill=RED, width=3)
    d.rectangle([bx, by, bx + bw, by + bh], fill=(238, 232, 216), outline=INK, width=2)
    d.rectangle([bx + bw*0.18, by + h*0.07, bx + bw*0.82, by + h*0.13], fill=INK)
    if stripes:
        for i, c in enumerate(stripes):
            d.rectangle([x + 4 + i*((w-8)//len(stripes)), y + h - 9, x + 4 + (i+1)*((w-8)//len(stripes)), y + h - 2], fill=c)

def sc_bank(x, y, w, h):
    scene_frame(x, y, w, h)
    gy = y + h - 12
    d.polygon([(x + w*0.14, y + h*0.30), (x + w*0.86, y + h*0.30), (x + w*0.50, y + h*0.08)], fill=(120, 110, 92))
    d.rectangle([x + w*0.14, y + h*0.34, x + w*0.86, y + h*0.40], fill=(150, 140, 116))
    for i in range(4):
        cx = x + w*(0.20 + i*0.17)
        d.rectangle([cx, y + h*0.40, cx + w*0.07, gy - 6], fill=(214, 205, 182), outline=INK)
    d.rectangle([x + w*0.10, gy - 6, x + w*0.90, gy], fill=(150, 140, 116))
    d.line([(x + w*0.62, y + h*0.06), (x + w*0.62, gy)], fill=RED, width=3)
    d.rectangle([x + w*0.62, y + h*0.06, x + w*0.86, y + h*0.17], fill=(250, 246, 236), outline=RED)
    d.text((x + w*0.655, y + h*0.085), "FDIC", font=F(SANS_B, max(7, int(h*0.09))), fill=RED)

def sc_quake(x, y, w, h):
    scene_frame(x, y, w, h)
    gy = y + h*0.62
    d.rectangle([x, gy, x + w, y + h], fill=(198, 186, 156))
    pts = [(x, gy)]
    seg = 7
    for i in range(1, seg):
        pts.append((x + w*i/seg, gy + (8 if i % 2 else -3)))
    pts.append((x + w, gy))
    d.line(pts, fill=INK, width=2)
    cx = x + w*0.48
    d.line([(cx, gy), (cx - w*0.05, gy + h*0.14), (cx + w*0.03, gy + h*0.24), (cx - w*0.02, gy + h*0.36)], fill=RED, width=3)
    for bx, bh in [(0.08, 0.30), (0.70, 0.38), (0.86, 0.24)]:
        d.rectangle([x + w*bx, gy - h*bh, x + w*bx + w*0.11, gy], fill=(130, 120, 100))
    d.arc([x + w*0.30, y + h*0.06, x + w*0.70, y + h*0.40], start=200, end=340, fill=GOLD, width=2)

def sc_parade(x, y, w, h):
    scene_frame(x, y, w, h)
    cx, cy = x + w*0.38, y + h*0.38
    d.ellipse([cx - w*0.20, cy - h*0.26, cx + w*0.20, cy + h*0.26], fill=(206, 84, 60))
    d.polygon([(cx - w*0.02, cy + h*0.10), (cx + w*0.10, cy + h*0.16), (cx - w*0.01, cy + h*0.22)], fill=(240, 200, 90))
    d.ellipse([cx - w*0.10, cy - h*0.12, cx - w*0.03, cy - h*0.03], fill=(250, 246, 236))
    d.line([(cx - w*0.06, cy + h*0.26), (cx - w*0.14, y + h*0.92)], fill=INK, width=1)
    d.line([(cx + w*0.06, cy + h*0.26), (cx + w*0.02, y + h*0.92)], fill=INK, width=1)
    d.ellipse([x + w*0.68, y + h*0.12, x + w*0.86, y + h*0.34], fill=(90, 130, 180))
    for bx, bh in [(0.04, 0.34), (0.84, 0.42)]:
        d.rectangle([x + w*bx, y + h - h*bh, x + w*bx + w*0.10, y + h], fill=(120, 110, 92))

def sc_cyber(x, y, w, h):
    scene_frame(x, y, w, h)
    mx, my, mw, mh = x + w*0.18, y + h*0.14, w*0.64, h*0.56
    d.rectangle([mx, my, mx + mw, my + mh], fill=(38, 44, 54), outline=INK, width=2)
    for i, c in enumerate([(90, 200, 120), (90, 160, 220), (220, 90, 80)]):
        lx = mx + 10 + i*(mw*0.24)
        d.rectangle([lx, my + 10, lx + mw*0.16, my + 16], fill=c)
    d.rectangle([mx + 10, my + mh*0.45, mx + mw - 10, my + mh*0.55], fill=(70, 80, 96))
    d.rectangle([x + w*0.42, my + mh, x + w*0.58, my + mh + 6], fill=INK)
    lx, ly = x + w*0.50, y + h*0.40
    d.arc([lx - 9, ly - 14, lx + 9, ly + 6], start=180, end=360, fill=GOLD, width=3)
    d.rectangle([lx - 11, ly - 4, lx + 11, ly + 12], fill=GOLD, outline=INK)
    d.ellipse([lx - 2, ly, lx + 2, ly + 5], fill=INK)

def sc_gavel(x, y, w, h):
    scene_frame(x, y, w, h)
    d.line([(x + w*0.30, y + h*0.62), (x + w*0.66, y + h*0.26)], fill=(120, 84, 44), width=6)
    d.rectangle([x + w*0.58, y + h*0.14, x + w*0.76, y + h*0.30], fill=(150, 104, 54), outline=INK)
    d.rectangle([x + w*0.20, y + h*0.78, x + w*0.80, y + h*0.86], fill=(120, 84, 44))
    d.rectangle([x + w*0.30, y + h*0.70, x + w*0.70, y + h*0.78], fill=(150, 104, 54), outline=INK)
    for sx in (0.16, 0.86):
        d.line([(x + w*sx, y + h*0.30), (x + w*sx, y + h*0.52)], fill=INK, width=2)
        d.polygon([(x + w*sx - 8, y + h*0.58), (x + w*sx + 8, y + h*0.58), (x + w*sx, y + h*0.48)], fill=GOLD)

def sc_heli(x, y, w, h):
    scene_frame(x, y, w, h)
    cx, cy = x + w*0.48, y + h*0.44
    d.ellipse([cx - w*0.24, cy - h*0.16, cx + w*0.24, cy + h*0.16], fill=(84, 94, 74), outline=INK, width=2)
    d.line([(cx - w*0.46, cy - h*0.24), (cx + w*0.46, cy - h*0.24)], fill=INK, width=4)
    d.line([(cx, cy - h*0.16), (cx, cy - h*0.24)], fill=INK, width=3)
    d.polygon([(cx + w*0.24, cy - h*0.05), (cx + w*0.44, cy - h*0.20), (cx + w*0.44, cy + h*0.03)], fill=(84, 94, 74), outline=INK)
    d.rectangle([cx - w*0.12, cy - h*0.09, cx + w*0.03, cy + h*0.04], fill=(170, 200, 220), outline=INK)
    for gx in (0.10, 0.55, 0.82):
        d.polygon([(x + w*gx, y + h), (x + w*gx + w*0.07, y + h*0.72), (x + w*gx + w*0.14, y + h)], fill=(120, 130, 90))

def sc_boat(x, y, w, h):
    scene_frame(x, y, w, h)
    for i in range(3):
        wy = y + h*(0.66 + i*0.11)
        d.arc([x + w*0.04, wy, x + w*0.96, wy + h*0.16], start=0, end=180, fill=BLUE, width=2)
    d.polygon([(x + w*0.22, y + h*0.62), (x + w*0.80, y + h*0.62), (x + w*0.70, y + h*0.74), (x + w*0.32, y + h*0.74)], fill=(206, 84, 60), outline=INK)
    d.rectangle([x + w*0.40, y + h*0.44, x + w*0.62, y + h*0.62], fill=(250, 246, 236), outline=INK)
    d.rectangle([x + w*0.45, y + h*0.34, x + w*0.57, y + h*0.44], fill=(250, 246, 236), outline=INK)
    d.ellipse([x + w*0.70, y + h*0.16, x + w*0.86, y + h*0.32], fill=(240, 200, 90))

def sc_chart(x, y, w, h):
    scene_frame(x, y, w, h)
    for i in range(1, 4):
        d.line([(x + 6, y + h*i/4), (x + w - 6, y + h*i/4)], fill=(200, 192, 168), width=1)
    pts = [(x + w*0.08, y + h*0.74), (x + w*0.30, y + h*0.62), (x + w*0.46, y + h*0.68), (x + w*0.66, y + h*0.40), (x + w*0.88, y + h*0.22)]
    d.line(pts, fill=(40, 130, 70), width=3)
    ax, ay = pts[-1]
    d.polygon([(ax, ay), (ax - 10, ay + 1), (ax - 2, ay + 9)], fill=(40, 130, 70))
    d.line([(x + w*0.08, y + h*0.40), (x + w*0.88, y + h*0.52)], fill=RED, width=2)

def sc_protest(x, y, w, h):
    scene_frame(x, y, w, h)
    for i, px in enumerate((0.16, 0.36, 0.56, 0.76)):
        hx = x + w*px
        d.ellipse([hx - 5, y + h*0.52, hx + 5, y + h*0.52 + 10], fill=INK)
        d.line([(hx, y + h*0.52 + 10), (hx, y + h*0.80)], fill=INK, width=3)
    d.rectangle([x + w*0.14, y + h*0.16, x + w*0.62, y + h*0.34], fill=(250, 246, 236), outline=RED, width=2)
    d.text((x + w*0.19, y + h*0.20), "VOICE!", font=F(SANS_B, max(8, int(h*0.13))), fill=RED)
    d.line([(x + w*0.20, y + h*0.34), (x + w*0.20, y + h*0.52)], fill=INK, width=2)
    d.rectangle([x + w*0.66, y + h*0.22, x + w*0.92, y + h*0.36], fill=(250, 246, 236), outline=BLUE)

# ---------------- WORLD MAP (dot grid, hand-plotted continents) ----------------
MAP_ROWS = [
"                                                                                ",
"        oooo      ooo                                                           ",
"      oooooooo  oooooo        oo      oooooooo    oooooooooooo   ooo            ",
"     ooooooooo oooooooo      oooo   oooooooooo  ooooooooooooooooooooo           ",
"      oooooooooooooooo        oo   ooooooooooooooooooooooooooooooooooo  o       ",
"       oooooooooooooo               ooooooooooooooooooooooooooooooooooooo       ",
"        oooooooooooo                 oooooooooo  ooooooooooooooooooooooo        ",
"         oooooooooo        o        ooooooooo    ooooooooooooooooooooo          ",
"          oooooooo       ooooo      oooooooo      oooooooooooooooooo            ",
"           ooooooo      ooooooo      oooooo        oooooooooooooooo   oo        ",
"            ooooo        ooooo        oooo          ooooooooooooo    oooo       ",
"             ooo          ooo         oo             ooooooooooo      oo        ",
"             oo           oo                          ooooooooo       o         ",
"            ooo                                        ooooooo                  ",
"            oo                                          ooooo        oo         ",
"           ooo                                           ooo        oooo        ",
"           oo                                                         oooo        ",
"          ooo                                                          oo         ",
]
def draw_map(x, y, w, h, label=True):
    box(x, y, x + w, y + h, fill=(232, 226, 205), outline=RULE, wdt=1)
    rows = len(MAP_ROWS); cols = max(len(r) for r in MAP_ROWS)
    cw = (w - 16) / cols; ch = (h - 22) / rows
    for ri, row in enumerate(MAP_ROWS):
        for ci, c in enumerate(row):
            if c == "o":
                px = x + 8 + ci*cw; py = y + 6 + ri*ch
                d.ellipse([px, py, px + max(2, cw*0.72), py + max(2, ch*0.72)], fill=(96, 96, 88))
    pins = [  # (col,row) approx for story regions
        (10, 3, "N.AMERICA"), (20, 12, "LATIN AM."), (38, 3, "EUROPE"), (37, 2, "UK"),
        (44, 6, "MIDEAST"), (41, 9, "AFRICA"), (56, 5, "S.ASIA"), (62, 7, "SE ASIA"),
        (68, 4, "E.ASIA"), (71, 14, "OCEANIA"),
    ]
    for ci, ri, lab in pins:
        px = x + 8 + ci*cw; py = y + 6 + ri*ch
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=RED, outline=INK)
    if label:
        d.text((x + 10, y + h - 16), "THE DAY ON ONE MAP — PINS MARK TODAY'S DATELINES",
               font=F(SANS_B, 10), fill=SOFT)

# ---------------- CONTENT ----------------
TITLE = "THE SATURDAY COMPASS"
DATELINE = "SATURDAY 28 NOVEMBER 2026"
TICKER = ("FRIDAY'S CLOSE — DOW 50,774.94 +1.18% · S&P 500 7,297.49 +1.60% · NASDAQ 24,129.50 +2.31% · "
          "WEEK: S&P +5.6%, NASDAQ +6.7% — WALL ST'S BEST WEEK IN OVER A YEAR · BRENT $95.44 −1.2% · WTI $83.08 −0.7% · "
          "SPAIN FINAL POLL: PP 31.8% · PSOE 30.9% · VOX 17%")

HEROES = [
 dict(kick="MIDDLE EAST · RIYADH", scene="missile", w=2,
      head="Saudi Guns Down Houthi Missiles Aimed at Riyadh",
      body="Saudi air defences destroyed a cruise missile bound for Riyadh overnight and a ballistic missile "
           "fired at Shuqaiq, the Jazan desalination and power hub, the coalition said. The Houthis claimed "
           "hits on King Khalid airport and Aramco's 400,000-barrel-a-day Jazan refinery — claims Riyadh did "
           "not confirm. By evening coalition jets struck the launch network behind the attacks."),
 dict(kick="SOUTHEAST ASIA · MYANMAR", scene="school", w=1,
      head="Junta Strikes Kill Dozens at School and Wedding",
      body="Myanmar's military killed at least 30 people at a school and monastery in Magway, and residents "
           "said Saturday's strikes in Rakhine and Kayah killed 49 and wounded more than 90."),
 dict(kick="SOUTH ASIA · AFGHANISTAN", scene="blast", w=1,
      head="Depot Blast Beside School Kills 10 Pupils",
      body="A mining explosives store beside a school in Asadabad, Kunar, blew up at 10 a.m., killing 10 "
           "students and injuring 110. Officials blamed negligence at the depot."),
 dict(kick="EAST ASIA · TAIWAN", scene="ballot", w=1,
      head="Opposition Holds Taipei in Taiwan's Local Votes",
      body="Taiwan's opposition kept the Taipei mayoralty as voters chose leaders in 22 cities and counties. "
           "The ruling DPP conceded the capital but claimed 10 of the 22 races, with Beijing watching closely."),
 dict(kick="EUROPE · SPAIN", scene="spain", w=1,
      head="Spain Votes Sunday: Right Bloc Eyes Sánchez's Crown",
      body="Final polls give the PP 31.8% and Vox 17% — a right bloc near 187 of 350 seats, enough to end "
           "Pedro Sánchez's eight years in power. The snap vote was called over a housing crisis."),
]

COLUMNS = [
 ("NORTH AMERICA", [
   ("bank", "Biggest US Bank Failure Since 2024", "Regulators seized United Fidelity Bank on Friday; First Citizens takes its assets and depositors keep every dollar."),
   (None, "Magnitude 5.0 Quake Rattles Los Angeles Coast", "The offshore tremor near Manhattan Beach sparked aftershocks and forced one flight to abort its LAX landing."),
   (None, "Macy's Parade Gets Its Do-Over at Last", "The postponed 100th Thanksgiving parade marched Saturday with 100 balloons and 1,000 clowns."),
   (None, "East Coast Mops Up After Holiday Storms", "Hundreds of thousands lost power as flood watches lingered over soaked communities."),
   (None, "Air Force Cloud Breach Hit No Classified Systems", "Hackers breached the Cloud One platform, but officials say no mission-critical data was touched."),
   (None, "Two Jets Clip Wings at Reagan National", "Two American Airlines aircraft touched wings before takeoff; no injuries were reported."),
   (None, "Beach Boys Co-Founder Mike Love Dies at 85", "The voice of 'California Girls' and 'Good Vibrations' leaves a six-decade pop legacy."),
 ]),
 ("LATIN AMERICA", [
   ("heli", "Peru Air Force Helicopter Crash Kills Eight", "An Mi-17 on a night rescue in the VRAEM valley went down; the pilot was the sole survivor."),
   (None, "Honduras Bus Plunge Kills Nine", "A Tegucigalpa–La Esperanza bus fell into a ravine in Comayagua; 28 more were injured."),
   (None, "Argentina's Falklands Drilling Bid Rejected", "A UN-backed court refused to halt UK-licensed oil drilling off the islands."),
   (None, "Protesters Fill San Juan's Streets", "Puerto Ricans marched on the capital as living standards keep deteriorating."),
   (None, "Barred from Costa Rica, UN Expert Lands in Mexico", "Rapporteur Francesca Albanese was feted in Mexico City after San José denied her entry."),
 ]),
 ("EUROPE", [
   ("protest", "Student Protest Turns Violent in Albania", "Clashes marred an anti-government march in Tirana called to mark Independence Day."),
   (None, "France Slips into Technical Recession", "INSEE put Q3 GDP at −0.2%; S&P kept France at A+ but turned its outlook negative."),
   (None, "Norse Atlantic Files for Bankruptcy", "The budget long-haul carrier cancelled every flight as lessors seized its 12 Dreamliners over fuel costs."),
   (None, "Thousands March in Tbilisi, Two Years On", "Georgians marked two full years of daily anti-government protests."),
   (None, "Google Halts Belgian AI Data Centre Build", "The tech giant paused construction after a court row over its 'illegal' site works."),
   (None, "Zelenskyy Mocks 'Strange' Trump–Putin Bond", "Kyiv's leader urged Washington to pressure Putin instead of calling him a friend."),
 ]),
 ("UK & IRELAND", [
   ("cyber", "Cyberattack Knocks Out Pensions and Benefits", "The DWP confirmed a deliberate attack forced it to take its systems offline for days."),
   (None, "Rain Warnings — but the Drought Goes On", "The Met Office flagged western downpours while reservoirs stay low into winter."),
   (None, "Papers: Harry's Secret Visit to the King", "Sunday front pages lead on Prince Harry's quiet trip to see King Charles."),
   (None, "All Blacks Punish Sloppy England at Twickenham", "New Zealand's savvy display exposed England's attack in the rain."),
 ]),
 ("MIDDLE EAST", [
   (None, "Netanyahu Offers Rival First Turn as PM", "Facing ouster, he proposed a unity rotation with Eisenkot leading first; the rivals meet this week."),
   (None, "Strike Outside Gaza Clinic Kills Two MSF Staff", "Doctors Without Borders condemned the strike; the WHO joined calls for accountability."),
   (None, "Eight Nations Press Palestine to Vote by 2027", "Foreign ministers urged the PA to restore elections postponed from today."),
   (None, "Lebanon Bids to Keep UN Peacekeepers On", "Beirut's PM says a plan could extend UNIFIL past its 50-year mandate's end this year."),
   (None, "Iran Tells Iraq: Keep the US Out of Our Trade", "Tehran protested as Baghdad closed border posts under American pressure."),
 ]),
 ("AFRICA · S & SE ASIA", [
   ("gavel", "Kenya Cult Leader Guilty over 123 Deaths", "Paul Mackenzie, already serving 200 years, was convicted of manslaughter for the starvation cult killings."),
   (None, "Pakistan Sends Troops to Saudi Arabia", "Islamabad deploys under the Mecca Alliance after Houthi attacks on the kingdom."),
   (None, "Pakistan, Türkiye Vow to Defend Saudi", "The trilateral pact treats an attack on one member as an attack on all."),
   (None, "Duterte Trial Reopens Drug-War Wounds", "Manila's ex-president faces murder charges as victims' families relive the crackdown."),
 ]),
 ("ASIA-PACIFIC · WORLD", [
   ("boat", "Two Migrants Dead, 41 Saved off Crete", "Greece pulled about 1,000 people ashore in a single day of rescues around the island."),
   (None, "Victoria Landslide Ends 12 Years of Labor", "Jess Wilson, 36, will be premier as the Coalition passed 48 of 88 seats; Premier Carroll lost his own seat."),
   (None, "Kim May Meet Xi in China Within Days", "Screens rose on the Dandong rail link as Seoul called a Kim–Xi summit 'desirable'."),
   (None, "OpenAI Counter-Sues Apple over Trade Secrets", "The AI maker hit back in a fight over alleged theft of its technology."),
   (None, "FCC Clears a Million SpaceX Satellites", "US regulators authorised orbital AI data centres on an unprecedented scale."),
   (None, "Court Failed to Vet Its Own Judges, AP Finds", "The ICC skipped full checks on two nominees accused of misconduct."),
 ]),
]

SPORT = ("SPORT — OHIO STATE 45–0 MICHIGAN · BEARS 39–35 LIONS (WILLIAMS TD, 0:03 LEFT) · WISCONSIN 28–5 MINNESOTA · "
         "BRENTFORD 4–0 MAN UTD · RUSSELL TAKES QATAR GP POLE")
FOOT = ("Sources: Reuters · AP · AFP · BBC · CNN · Al Jazeera · Saudi Press Agency · Xinhua · ABC (Australia). "
        "Claims not independently verified are marked as such.")

# ---------------- LAYOUT ----------------
SCENES = {"missile": sc_missile, "school": sc_school, "blast": sc_blast,
          "bank": sc_bank, "quake": sc_quake, "parade": sc_parade, "cyber": sc_cyber,
          "gavel": sc_gavel, "heli": sc_heli, "boat": sc_boat, "chart": sc_chart,
          "protest": sc_protest}
def scene_ballot(x, y, w, h, stripes=None): sc_ballot(x, y, w, h, stripes)

MX = 18; RX = W - 18  # margins
# outer frame
d.rectangle([7, 7, W-8, H-8], outline=RULE, width=2)
d.rectangle([11, 11, W-12, H-12], outline=RULE, width=1)

# dateline strip
f_date = F(SANS_B, 12)
d.text((MX, 17), "VOL. I — No. 28", font=F(SANS, 11), fill=SOFT)
dc = DATELINE; d.text(((W - tw(f_date, dc))//2, 16), dc, font=f_date, fill=INK)
rgt = "ONE PAGE · WORLD EDITION"; d.text((RX - tw(F(SANS, 11), rgt), 17), rgt, font=F(SANS, 11), fill=SOFT)
hline(MX, RX, 33, 2)

# masthead
ft = fit_font(TITLE, SERIF_B, 66, RX - MX - 120)
d.text(((W - tw(ft, TITLE))//2, 40), TITLE, font=ft, fill=INK)
sub = "The whole of Saturday, on a single page — 35 stories · 11 regions · 12 drawn panels · Friday's markets & sport inside"
fs = fit_font(sub, SERIF, 14, RX - MX)
d.text(((W - tw(fs, sub))//2, 102), sub, font=fs, fill=SOFT)
hline(MX, RX, 122, 3); hline(MX, RX, 127, 1)

# ticker band with mini chart scene
box(MX, 133, RX, 161, fill=INK, outline=INK)
sc_chart(MX + 4, 137, 46, 20)
tf = F(SANS_B, 10.5)
tick_lines = wrap(TICKER, tf, RX - MX - 66)
d.text((MX + 60, 138), tick_lines[0], font=tf, fill=(250, 246, 236))
if len(tick_lines) > 1:
    d.text((MX + 60, 150), tick_lines[1], font=tf, fill=(250, 246, 236))

def hero_big(h, x, y, w, zone_end):
    y = kicker(x, y, h["kick"])
    hf = fit_font(h["head"], SERIF_B, 28, w)
    y = text_block(x, y, h["head"], hf, w, leading=1.08)
    y += 4
    SCENES[h["scene"]](x, y, w, 104); y += 110
    text_block(x, y, h.get("short", h["body"]), F(SANS, 12), w, leading=1.22, max_lines=5)
    return zone_end

def hero_stack(h, x, y, w, with_scene):
    y = kicker(x, y, h["kick"])
    y = text_block(x, y, h["head"], F(SERIF_B, 20), w, leading=1.1, max_lines=2)
    y += 3
    if with_scene:
        SCENES[h["scene"]](x, y, w, 40); y += 45
    y = text_block(x, y, h["body"], F(SANS, 10.5), w, leading=1.2, max_lines=4)
    return y

# hero row 1: 169..445
hero_big(HEROES[0], MX, 169, 538, 445)
vline(566, 169, 445, 1)
y2 = hero_stack(HEROES[1], 578, 169, RX - 578, True)
hline(578, RX, y2 + 8, 1)
hero_stack(HEROES[2], 578, y2 + 14, RX - 578, False)
hline(MX, RX, 449, 2)

# map strip
draw_map(MX, 455, RX - MX, 52)
hline(MX, RX, 513, 1)

# hero row 2: 519..659, three across
VICTORIA = dict(kick="OCEANIA · AUSTRALIA", scene="ballot2",
    head="Victoria Landslide Ends 12 Years of Labor",
    body="Jess Wilson, 36, will become premier after the Coalition swept past 48 of 88 seats. "
         "Labor's Ben Carroll conceded — and lost his own seat.")
row2 = [(HEROES[3], "ballot"), (HEROES[4], "spain"), (VICTORIA, "ballot2")]
colw2 = (RX - MX - 24) // 3
for i, (h, sc) in enumerate(row2):
    x = MX + i * (colw2 + 12)
    if i: vline(x - 6, 519, 659, 1)
    yy = kicker(x, 519, h["kick"], size=10)
    hf = fit_font(h["head"], SERIF_B, 19, colw2)
    yy = text_block(x, yy, h["head"], hf, colw2, leading=1.08, max_lines=2)
    yy += 3
    if sc == "spain": sc_ballot(x, yy, colw2, 46, stripes=[(170, 30, 40), (240, 196, 60), (170, 30, 40)])
    elif sc == "ballot2": sc_ballot(x, yy, colw2, 46, stripes=[(30, 90, 50), (240, 200, 60)])
    else: sc_ballot(x, yy, colw2, 46)
    yy += 50
    text_block(x, yy, h["body"], F(SANS, 10), colw2, leading=1.2, max_lines=4)
hline(MX, RX, 663, 2)

# regional columns: 669..937
COLS = [
 ("NORTH AMERICA", "bank", [
   ("Biggest US Bank Failure Since 2024", "Regulators seized United Fidelity; First Citizens takes its assets, depositors keep all."),
   ("Magnitude 5.0 Quake Rattles LA Coast", "Offshore tremor near Manhattan Beach; a flight aborted its LAX landing."),
   ("Macy's Parade Gets Its Do-Over", "The 100th parade marched at last: 100 balloons, 1,000 clowns."),
   ("East Coast Mops Up After Storms", "Hundreds of thousands lost power as flood watches lingered."),
 ]),
 ("LATIN AMERICA", "heli", [
   ("Peru Helicopter Crash Kills Eight", "An Mi-17 on a night rescue in the VRAEM valley; the pilot alone survived."),
   ("Honduras Bus Plunge Kills Nine", "Bus fell into a Comayagua ravine en route to La Esperanza; 28 injured."),
   ("Argentina's Falklands Bid Rejected", "UN-backed court refused to halt UK-licensed drilling off the islands."),
   ("Protesters Fill San Juan's Streets", "Puerto Ricans marched as living standards keep deteriorating."),
 ]),
 ("EUROPE", "protest", [
   ("Student Protest Turns Violent in Albania", "Clashes marred Tirana's Independence Day anti-government march."),
   ("France Slips into Technical Recession", "Q3 GDP −0.2%; S&P kept the A+ rating but cut its outlook."),
   ("Norse Atlantic Files for Bankruptcy", "Every flight cancelled as lessors seized its 12 Dreamliners."),
   ("Zelenskyy Mocks 'Strange' Trump–Putin Bond", "Kyiv urged Washington to pressure Putin, not call him a friend."),
 ]),
 ("UK · MIDDLE EAST", "cyber", [
   ("Cyberattack Knocks Out Benefits", "The DWP confirmed a deliberate attack took its systems offline."),
   ("Rain Warnings — but Drought Goes On", "Western downpours flagged while reservoirs stay low into winter."),
   ("Netanyahu Offers Rival First Turn as PM", "A unity rotation with Eisenkot leads his bid to survive ouster."),
   ("All Blacks Punish Sloppy England", "New Zealand's savvy exposed England's attack in Twickenham rain."),
 ]),
 ("WORLD · ASIA-PACIFIC", "boat", [
   ("Two Migrants Dead, 41 Saved off Crete", "Greece pulled about 1,000 people ashore in one day of rescues."),
   ("Kenya Cult Leader Guilty over 123", "Mackenzie, already serving 200 years, convicted of manslaughter."),
   ("Pakistan Sends Troops to Saudi Arabia", "Deployment follows Mecca Alliance defence talks in Islamabad."),
   ("OpenAI Counter-Sues Apple", "The AI maker hit back over alleged theft of its trade secrets."),
 ]),
]
colw = (RX - MX - 4*12) // 5
for i, (name, scn, briefs) in enumerate(COLS):
    x = MX + i * (colw + 12)
    if i: vline(x - 6, 669, 937, 1)
    yy = 671
    d.text((x, yy), name, font=F(SANS_B, 11), fill=RED); yy += 16
    hline(x, x + colw, yy, 1); yy += 5
    SCENES[scn](x, yy, colw, 42); yy += 47
    for head, dek in briefs:
        yy = text_block(x, yy, head, F(SANS_B, 11), colw, leading=1.12, max_lines=2)
        yy = text_block(x, yy, dek, F(SANS, 10), colw, leading=1.18, max_lines=2)
        yy += 6
hline(MX, RX, 941, 1)

# one-line world band
ONE_LINERS = [
 "MSF: STRIKE OUTSIDE GAZA CLINIC KILLS TWO STAFF",
 "EIGHT NATIONS PRESS PALESTINE TO VOTE BY 2027",
 "LEBANON BIDS TO KEEP UN PEACEKEEPERS ON",
 "PAKISTAN–TÜRKIYE PACT: AN ATTACK ON ONE IS AN ATTACK ON ALL",
 "DUTERTE TRIAL REOPENS DRUG-WAR WOUNDS IN MANILA",
 "KIM MAY MEET XI IN CHINA WITHIN DAYS",
 "THOUSANDS MARCH IN TBILISI, TWO YEARS ON",
 "PAPERS: HARRY'S SECRET VISIT TO THE KING",
 "UN EXPERT BARRED BY COSTA RICA, FETED IN MEXICO",
]
yy = 945
lab = "IN ONE LINE —"
d.text((MX, yy), lab, font=F(SANS_B, 10), fill=RED)
lab_end = MX + tw(F(SANS_B, 10), lab) + 10
for j, s in enumerate(ONE_LINERS):
    col = j % 3; row = j // 3
    x0 = MX + col * ((RX - MX)//3)
    if row == 0 and col == 0: x0 = lab_end
    d.text((x0, yy + row * 12), "· " + s, font=F(SANS, 9), fill=INK)
hline(MX, RX, 984, 2)

# sport + foot
sf = fit_font(SPORT, SANS_B, 10.5, RX - MX, min_size=8)
d.text((MX, 988), SPORT, font=sf, fill=BLUE)
ff = fit_font(FOOT, SANS, 8, RX - MX, min_size=7)
d.text((MX, 1002), FOOT, font=ff, fill=SOFT)

# paper grain (fixed seed -> deterministic output)
from PIL import ImageChops
noise = Image.effect_noise((W, H), 12).convert("RGB")
delta = noise.point(lambda v: int((v - 128) * 0.07) + 128)
img = ImageChops.add(img, delta, scale=1, offset=-128)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, optimize=True)
print("saved", out, os.path.getsize(out), "bytes; ticker lines:", len(tick_lines))
