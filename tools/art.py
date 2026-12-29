#!/usr/bin/env python3
"""Builds the static profile artwork into assets/. Run: python tools/art.py [outdir]"""
import math, random, sys
from pathlib import Path
import design
from design import *

# =====================================================================
# HERO
# =====================================================================
def hero():
    s = Svg(1280, 600, "Ayush Aryamaan Puhan. Data and product analyst, designer and video editor.")
    s.css.append(DRAW_CSS)
    s.css.append(".rec{animation:blink 1.4s steps(1) infinite}@keyframes blink{50%{opacity:.15}}")
    s.css.append(".ph{animation:play 16s linear infinite}"
                 "@keyframes play{from{transform:translate(104px,0)}to{transform:translate(1216px,0)}}")
    s.css.append(".rise{animation:rise .9s cubic-bezier(.2,.7,.2,1) both}"
                 "@keyframes rise{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}")
    artboard(s)
    crop_marks(s)

    # top meta row
    s.text(64, 64, "README.ai", MONO, 13, PAPER, tracking=1.5)
    s.text(160, 64, "/  ARTBOARD 01  /  1280 × 600 PX", MONO, 13, DIM, tracking=1.5)
    rec = "REC  " + timecode(25 * 24 + 12)
    s.add(f'<circle class="rec" cx="{1216 - width(rec, MONO, 13, 1.5) - 14:.1f}" cy="59.5" r="5" fill="{ACCENT}"/>')
    s.text(1216, 64, "REC  " + timecode(25 * 24 + 12), MONO, 13, PAPER, anchor="end", tracking=1.5)
    s.add(f'<path d="M64 84H1216" stroke="{LINE}"/>')

    # pen-tool path behind the type
    path = "M600 330C700 330 690 150 840 150S1010 300 1110 250S1170 140 1216 132"
    s.add(f'<path class="draw" pathLength="1" d="{path}" fill="none" stroke="{SEL}" stroke-width="1.5"/>')
    handle(s, 600, 330, 662, 330, "pop")
    handle(s, 840, 150, 770, 150, "pop")
    handle(s, 840, 150, 910, 150, "pop")
    handle(s, 1110, 250, 1060, 275, "pop")
    handle(s, 1110, 250, 1160, 225, "pop")
    for i, (x, y, sel) in enumerate([(600, 330, False), (840, 150, True), (1110, 250, False), (1216, 132, False)]):
        anchor(s, x, y, sel, "pop")
    s.text(852, 136, "Anchor  840, 150", MONO, 11, SEL, tracking=1, cls="pop")

    # name
    s.text(58, 250, "Ayush Aryamaan", SG7, 118, PAPER, tracking=-5, cls="rise")
    s.rich(60, 382, [("Puhan", SERIF, ACCENT), (".", SG7, PAPER)], 156, cls="rise",
           extra='style="animation-delay:.15s"')

    # roles
    rows = [("01", "Data & product analysis"), ("02", "Interface & visual design"), ("03", "Video editing & motion")]
    for i, (n, t) in enumerate(rows):
        y = 300 + i * 34
        s.text(760, y, n, MONO, 12, ACCENT, tracking=1)
        s.text(796, y, t, SG5, 22, PAPER, tracking=-0.3)

    # ---- timeline ----
    top = 440
    s.add(f'<rect x="64" y="{top}" width="1152" height="120" fill="{PANEL}" stroke="{LINE}"/>')
    # ruler
    ticks = []
    for i, x in enumerate(range(104, 1217, 16)):
        hgt = 10 if (x - 104) % 160 == 0 else 4
        ticks.append(f"M{x} {top+24}V{top+24-hgt}")
    s.add(f'<path d="{"".join(ticks)}" stroke="{DIM}" stroke-width="1"/>')
    for k, x in enumerate(range(104, 1100, 160)):
        s.text(x + 4, top + 14, timecode(k * 25 * 4), MONO, 10, DIM, tracking=0.5)
    s.add(f'<path d="M64 {top+26}H1216" stroke="{LINE}"/>')
    # track labels
    s.text(76, top + 54, "V1", MONO, 11, SUB)
    s.text(76, top + 96, "A1", MONO, 11, SUB)
    s.add(f'<path d="M96 {top+26}V{top+120}M64 {top+72}H1216" stroke="{LINE}"/>')
    clips = [(104, 360, "DATA", "#1E2C45", SEL), (364, 620, "PRODUCT", "#2B2541", "#9A86FF"),
             (624, 900, "DESIGN", "#1F3529", "#4FC27E"), (904, 1212, "MOTION", "#41241A", ACCENT)]
    for x1, x2, label, fill, edge in clips:
        s.add(f'<rect x="{x1}" y="{top+32}" width="{x2-x1}" height="34" fill="{fill}"/>'
              f'<rect x="{x1}" y="{top+32}" width="{x2-x1}" height="2" fill="{edge}"/>')
        s.text(x1 + 10, top + 54, label, MONO, 11, PAPER, tracking=1.5)
        s.text(x2 - 10, top + 54, "fx", MONO, 10, edge, anchor="end")
    # waveform
    random.seed(7)
    bars, mid = [], top + 97
    for x in range(106, 1212, 4):
        t = (x - 104) / 1108
        env = 0.35 + 0.65 * abs(math.sin(t * math.pi * 5.3)) * (0.6 + 0.4 * random.random())
        hh = max(1.5, env * 18)
        bars.append(f"M{x} {mid-hh:.1f}V{mid+hh:.1f}")
    s.add(f'<path d="{"".join(bars)}" stroke="#4C8F68" stroke-width="2"/>')
    # playhead
    s.add(f'<g class="ph" transform="translate(690,0)">'
          f'<path d="M0 {top+120}V{top+18}" stroke="{ACCENT}" stroke-width="1.5"/>'
          f'<path d="M-6 {top+6}H6V{top+14}L0 {top+20}L-6 {top+14}Z" fill="{ACCENT}"/></g>')
    s.text(1216, top + 146 - 6, "SEQUENCE  ·  AYUSH-PUHAN  ·  25 FPS", MONO, 10, DIM, anchor="end", tracking=1.5)
    s.text(64, top + 146 - 6, "Bengaluru / Remote" if False else "github.com/ayush-puhan", MONO, 10, DIM, tracking=1.5)
    return s.save("hero.svg")


# =====================================================================
# BUTTONS
# =====================================================================
def button(name, label, sub, accent=False):
    w = 300
    s = Svg(w, 64, label)
    s.add(f'<rect x=".5" y=".5" width="{w-1}" height="63" fill="{ACCENT if accent else INK}" stroke="{ACCENT if accent else LINE}"/>')
    fg = INK if accent else PAPER
    s.text(22, 39, label, SG7, 20, fg, tracking=-0.3)
    s.text(w - 22, 39, sub, MONO, 13, fg if accent else DIM, anchor="end", tracking=1)
    return s.save(name)


# =====================================================================
# ABOUT
# =====================================================================
def about():
    s = Svg(1280, 490, "About Ayush")
    artboard(s, grid=4000)
    sw = [(INK, "#0D0D0F"), (PAPER, "#EDEAE3"), (ACCENT, "#FF5A1F"), (SEL, "#3B8BFF"), ("#4FC27E", "#4FC27E")]
    s.text(904, 152, "SWATCHES", MONO, 12, DIM, tracking=2)
    for k, (c, hx) in enumerate(sw):
        sx = 904 + k * 64
        s.add(f'<rect x="{sx}" y="168" width="52" height="52" fill="{c}" stroke="{LINE}"/>')
        s.text(sx, 240, hx[1:], MONO, 10, DIM, tracking=0.5)
    s.text(904, 282, "Fonts  Space Grotesk / Instrument Serif", MONO, 10, DIM, tracking=0.5)
    section_head(s, "01", "About", "WHO  /  WHAT  /  HOW")
    lines = [
        [("I turn messy funnels into ", SG5, PAPER), ("dashboards", SERIF, ACCENT), (",", SG5, PAPER)],
        [("product specs into ", SG5, PAPER), ("prototypes", SERIF, ACCENT), (",", SG5, PAPER)],
        [("and raw footage into ", SG5, PAPER), ("stories", SERIF, ACCENT), (".", SG5, PAPER)],
    ]
    for i, l in enumerate(lines):
        s.rich(64, 196 + i * 52, l, 44, extra='letter-spacing="-1"')
    cols = [
        ("NOW", ["Program Associate,", "Business Data & Analytics", "at Leap Scholar"]),
        ("STUDY", ["BS Data Science, IIT Madras", "B.Tech + M.Tech dual degree,", "NIT Rourkela"]),
        ("MAKING", ["Bharvi, a pocket panchang", "app for Android. Usually the", "PM on team projects."]),
    ]
    for i, (h, ls) in enumerate(cols):
        x = 64 + i * 384
        s.add(f'<path d="M{x} 340H{x+352}" stroke="{LINE}"/>')
        s.text(x, 366, h, MONO, 12, ACCENT, tracking=2)
        for j, t in enumerate(ls):
            s.text(x, 396 + j * 24, t, SG5, 18, SUB if j else PAPER)
    return s.save("about.svg")


# =====================================================================
# TOOLKIT
# =====================================================================
def _ink(hexcol):
    """Brand colour, or paper when the brand colour is too dark to read on ink."""
    r, g, b = (int(hexcol[i:i+2], 16) / 255 for i in (1, 3, 5))
    lum = 0.2126 * r + 0.7152 * g + 0.0722 * b
    return PAPER if lum < 0.25 else hexcol


TOOLKIT = [
    ("DATA", [("python", "#3776AB", "Python", "https://www.python.org/"),
              ("pandas", "#150458", "pandas", "https://pandas.pydata.org/"),
              ("numpy", "#4DABCF", "NumPy", "https://numpy.org/"),
              ("scikitlearn", "#F7931E", "scikit-learn", "https://scikit-learn.org/"),
              ("jupyter", "#F37626", "Jupyter", "https://jupyter.org/"),
              ("postgresql", "#4169E1", "SQL", "https://www.postgresql.org/docs/current/sql.html"),
              ("googlebigquery", "#669DF6", "BigQuery", "https://cloud.google.com/bigquery"),
              ("metabase", "#509EE3", "Metabase", "https://www.metabase.com/"),
              ("googlesheets", "#34A853", "Google Sheets", "https://workspace.google.com/products/sheets/"),
              ("googleappsscript", "#4285F4", "Apps Script", "https://developers.google.com/apps-script")]),
    ("BUILD", [("javascript", "#F7DF1E", "JavaScript", "https://developer.mozilla.org/en-US/docs/Web/JavaScript"),
               ("typescript", "#3178C6", "TypeScript", "https://www.typescriptlang.org/"),
               ("html5", "#E34F26", "HTML & CSS", "https://developer.mozilla.org/en-US/docs/Web/HTML"),
               ("flask", "#3BABC3", "Flask", "https://flask.palletsprojects.com/"),
               ("vuedotjs", "#4FC08D", "Vue", "https://vuejs.org/"),
               ("react", "#61DAFB", "React", "https://react.dev/"),
               ("expo", "#1C2024", "React Native · Expo", "https://expo.dev/"),
               ("supabase", "#3FCF8E", "Supabase", "https://supabase.com/"),
               ("redis", "#FF4438", "Redis · Celery", "https://redis.io/"),
               ("vercel", "#000000", "Vercel", "https://vercel.com/"),
               ("git", "#F03C2E", "Git", "https://git-scm.com/")]),
    ("DESIGN", [("@Ai", "#FF9A00", "Adobe Illustrator", "https://www.adobe.com/products/illustrator.html"),
                ("figma", "#F24E1E", "Figma", "https://www.figma.com/"),
                ("@Ca", "#00C4CC", "Canva", "https://www.canva.com/"),
                (None, None, "UI & wireframes", None), (None, None, "Brand visuals", None)]),
    ("MOTION", [("@Pr", "#9999FF", "Premiere Pro", "https://www.adobe.com/products/premiere.html"),
                ("@Ae", "#9999FF", "After Effects", "https://www.adobe.com/products/aftereffects.html"),
                ("davinciresolve", "#233A51", "DaVinci Resolve", "https://www.blackmagicdesign.com/products/davinciresolve"),
                (None, None, "Reels & short-form", None)]),
]
TILE_H = 40
# column boundaries so tile content lines up with the 64px page margin
COLS = [(0, 352, 64, 272), (352, 288, 0, 272), (640, 288, 0, 272), (928, 352, 0, 288)]  # start, width, pad, content


def toolkit_head():
    s = Svg(1280, 292, "Toolkit: data, build, design and motion")
    s.css.append(DRAW_CSS)
    s.css.append(".kf{animation:kf 3s ease-in-out infinite}@keyframes kf{0%,100%{opacity:1}50%{opacity:.35}}")
    s.add(f'<rect width="1280" height="292" fill="{INK}"/>')
    section_head(s, "02", "Toolkit", "STACK  ·  APPS  ·  CRAFT")
    for i, (h, items) in enumerate(TOOLKIT):
        x = COLS[i][0] + COLS[i][2]
        pw = COLS[i][3]
        s.add(f'<rect x="{x}" y="132" width="{pw}" height="96" fill="{PANEL}" stroke="{LINE}"/>')
        gx, gy, iw = x + 20, 132, pw - 40
        if h == "DATA":
            vals = [28, 46, 36, 60, 52, 72, 64]
            bx = x + (pw - 148) / 2
            for k, v in enumerate(vals):
                col = ACCENT if k == 5 else "#3A3A42"
                s.add(f'<rect x="{bx + k*22:.1f}" y="{gy+80-v}" width="14" height="{v}" fill="{col}"/>')
        elif h == "BUILD":
            s.text(gx, gy + 62, "{ }", MONO, 40, DIM)
            s.text(gx + 78, gy + 44, "flask run", MONO, 13, SUB)
            s.text(gx + 78, gy + 66, "→ ready on :5000", MONO, 13, "#4FC27E")
        elif h == "DESIGN":
            m = iw / 2
            p = f"M{gx} {gy+72}C{gx+46} {gy+72} {gx+54} {gy+24} {gx+m} {gy+24}S{gx+iw-30} {gy+66} {gx+iw} {gy+50}"
            s.add(f'<path class="draw" pathLength="1" d="{p}" fill="none" stroke="{SEL}" stroke-width="1.5"/>')
            handle(s, gx + m, gy + 24, gx + m - 40, gy + 24)
            handle(s, gx + m, gy + 24, gx + m + 40, gy + 24)
            anchor(s, gx, gy + 72)
            anchor(s, gx + m, gy + 24, True)
            anchor(s, gx + iw, gy + 50)
        elif h == "MOTION":
            s.add(f'<path d="M{gx} {gy+66}H{gx+iw}" stroke="{LINE}"/>')
            ease = f"M{gx} {gy+66}C{gx+64} {gy+66} {gx+84} {gy+18} {gx+iw} {gy+18}"
            s.add(f'<path class="draw" pathLength="1" d="{ease}" fill="none" stroke="{ACCENT}" stroke-width="1.5"/>')
            for k, kx in enumerate([0, iw / 2, iw]):
                cx, cy = gx + kx, gy + 82
                s.add(f'<path class="kf" style="animation-delay:{k*.4}s" d="M{cx} {cy-6}L{cx+6} {cy}L{cx} {cy+6}L{cx-6} {cy}Z" fill="{PAPER if k != 1 else ACCENT}"/>')
        s.text(x, 268, h, MONO, 12, ACCENT, tracking=2)
        s.text(x + pw, 268, f"{len(items):02d}", MONO, 12, DIM, anchor="end")
        s.add(f'<path d="M{x} 280H{x+pw}" stroke="{LINE}"/>')
    return s.save("toolkit-head.svg")


def tool_tile(ci, slug, col, name, url, last=False):
    _, tw, pad, cw = COLS[ci]
    h = TILE_H + (24 if last else 0)
    s = Svg(tw, h, name)
    s.add(f'<rect width="{tw}" height="{h}" fill="{INK}"/>')
    x, y = pad, 27
    if slug is None:
        s.add(f'<path d="M{x+4} {y-6}H{x+16}" stroke="{DIM}" stroke-width="1.5"/>')
    elif slug.startswith("@"):
        monogram(s, x, y - 17, 22, slug[1:], col)
    else:
        icon(s, slug, x, y - 17, 21, _ink(col))
    s.text(x + 34, y, name, SG5, 19, PAPER if slug else SUB, tracking=-0.2)
    if url:
        s.text(pad + cw, y - 1, "↗", MONO, 13, DIM, anchor="end")
    key = (slug or name).lstrip("@").lower().replace(" ", "-").replace("&", "and")
    return s.save(f"tk-{key}{'-end' if last else ''}.svg")


def blank_tile(ci, last=False):
    tw = COLS[ci][1]
    h = TILE_H + (24 if last else 0)
    s = Svg(tw, h, "")
    s.add(f'<rect width="{tw}" height="{h}" fill="{INK}"/>')
    return s.save(f"tk-blank-{tw}{'-end' if last else ''}.svg")


def toolkit():
    """Builds the toolkit header and one tile per tool; returns the README HTML for it."""
    toolkit_head()
    rows = max(len(c[1]) for c in TOOLKIT)
    html = ['<p align="center">',
            '  <picture><img src="assets/toolkit-head.svg" width="100%" alt="Toolkit: data, build, design and motion"/></picture>']
    for r in range(rows):
        last = r == rows - 1
        cells = []
        for ci, (_, items) in enumerate(TOOLKIT):
            pct = f"{COLS[ci][1] / 12.8:g}%"
            if r < len(items):
                slug, col, name, url = items[r]
                f = tool_tile(ci, slug, col, name, url, last).name
                img = f'<img src="assets/{f}" width="{pct}" alt="{esc(name)}"/>'
                cells.append(f'<a href="{url}">{img}</a>' if url else f"<picture>{img}</picture>")
            else:
                f = blank_tile(ci, last).name
                cells.append(f'<picture><img src="assets/{f}" width="{pct}" alt=""/></picture>')
        html.append("  " + "".join(cells))
    html.append("</p>")
    return "\n".join(html)


# =====================================================================
# SECTION HEADER (standalone)
# =====================================================================
def header(name, idx, title, label):
    s = Svg(1280, 130, title)
    s.add(f'<rect width="1280" height="130" fill="{INK}"/>')
    section_head(s, idx, title, label)
    return s.save(name)


# =====================================================================
# WORK CARDS
# =====================================================================
def card(name, idx, title, desc, stack, status, art, role=None):
    W, H = 632, 360
    s = Svg(W, H, f"{title}. {' '.join(desc)}")
    s.css.append(DRAW_CSS)
    s.css.append(".march{animation:march 1.6s linear infinite}@keyframes march{to{stroke-dashoffset:-24}}")
    s.css.append(".spin{transform-origin:center;transform-box:fill-box;animation:spin 6s linear infinite}"
                 "@keyframes spin{to{transform:rotate(360deg)}}")
    s.css.append(".glow{animation:glow 2.4s ease-in-out infinite}@keyframes glow{50%{opacity:.4}}")
    s.add(f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" fill="{INK}" stroke="{LINE}"/>')
    # art panel
    s.add(f'<rect x="24" y="24" width="{W-48}" height="150" fill="{PANEL}"/>')
    s.add(f'<clipPath id="ap"><rect x="24" y="24" width="{W-48}" height="150"/></clipPath><g clip-path="url(#ap)">')
    art(s, 24, 24, W - 48, 150)
    s.add('</g>')
    s.text(40, 50, idx, MONO, 12, ACCENT, tracking=1.5)
    s.text(W - 40, 50, status, MONO, 11, SUB, anchor="end", tracking=1.5)
    s.text(24, 228, title, SG7, 32, PAPER, tracking=-0.8)
    if role:
        tw = width(title, SG7, 32, -0.8)
        rw = width(role, MONO, 11, 1.5) + 16
        s.add(f'<rect x="{24+tw+14:.1f}" y="206" width="{rw:.1f}" height="24" fill="none" stroke="{ACCENT}"/>')
        s.text(24 + tw + 22, 222, role, MONO, 11, ACCENT, tracking=1.5)
    for j, t in enumerate(desc):
        s.text(24, 262 + j * 24, t, SG5, 17, SUB)
    s.add(f'<path d="M24 {H-52}H{W-24}" stroke="{LINE}"/>')
    s.text(24, H - 24, "  ·  ".join(stack), MONO, 11, DIM, tracking=1.5)
    return s.save(name)


def art_hms(s, x, y, w, h):
    mid = y + 92
    pts = [(x, mid), (x + 200, mid), (x + 220, mid - 10), (x + 236, mid + 8), (x + 252, mid),
           (x + 270, mid), (x + 284, mid - 52), (x + 300, mid + 24), (x + 314, mid), (x + 350, mid),
           (x + 366, mid - 14), (x + 384, mid), (x + w, mid)]
    d = "M" + "L".join(f"{a:.0f} {b:.0f}" for a, b in pts)
    s.add(f'<path d="{d}" fill="none" stroke="{LINE}" stroke-width="1.5"/>')
    s.add(f'<path class="draw" pathLength="1" d="{d}" fill="none" stroke="{ACCENT}" stroke-width="2" stroke-linejoin="round"/>')
    cx, cy = x + w - 48, y + 62
    s.add(f'<path d="M{cx-12} {cy}H{cx+12}M{cx} {cy-12}V{cy+12}" stroke="{PAPER}" stroke-width="3"/>')
    for k, lab in enumerate(["ADMIN", "DOCTOR", "PATIENT"]):
        s.text(x + 16 + k * 92, y + h - 14, lab, MONO, 10, DIM, tracking=1.5)


def art_predictor(s, x, y, w, h):
    random.seed(3)
    ox, oy = x + 40, y + h - 22
    s.add(f'<path d="M{ox} {y+40}V{oy}H{x+w-24}" fill="none" stroke="{LINE}"/>')
    pts = []
    for i in range(46):
        px = ox + 10 + random.random() * (w - 90)
        t = (px - ox) / (w - 80)
        py = oy - 12 - t * 58 - (random.random() - .5) * 26
        pts.append((px, py))
    for px, py in pts:
        s.add(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="3" fill="{SUB}" fill-opacity=".55"/>')
    s.add(f'<path class="draw" pathLength="1" d="M{ox} {oy-8}L{x+w-40} {oy-74}" stroke="{ACCENT}" stroke-width="2"/>')
    s.text(x + w - 40, oy - 44, "R²", SG7, 14, ACCENT, anchor="end")


def art_club(s, x, y, w, h):
    hub = (x + w / 2, y + h / 2 + 6)
    nodes = []
    for i in range(8):
        a = -math.pi / 2 + i * 2 * math.pi / 8 + 0.2
        nodes.append((hub[0] + math.cos(a) * 170, hub[1] + math.sin(a) * 52))
    for nx, ny in nodes:
        s.add(f'<path class="march" d="M{hub[0]:.0f} {hub[1]:.0f}L{nx:.0f} {ny:.0f}" stroke="{LINE}" stroke-width="1.5" stroke-dasharray="6 6"/>')
    for nx, ny in nodes:
        s.add(f'<circle cx="{nx:.0f}" cy="{ny:.0f}" r="6" fill="{INK}" stroke="{SUB}" stroke-width="1.5"/>')
    s.add(f'<circle class="glow" cx="{hub[0]:.0f}" cy="{hub[1]:.0f}" r="18" fill="{ACCENT}" fill-opacity=".18"/>')
    s.add(f'<circle cx="{hub[0]:.0f}" cy="{hub[1]:.0f}" r="9" fill="{ACCENT}"/>')
    s.text(x + 16, y + h - 14, "9 CONTRIBUTORS", MONO, 10, DIM, tracking=1.5)
    s.text(x + w - 16, y + h - 14, "HUB = PM", MONO, 10, ACCENT, anchor="end", tracking=1.5)


def art_quiz(s, x, y, w, h):
    cx, cy, r = x + w / 2, y + h / 2 + 6, 46
    s.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{LINE}" stroke-width="6"/>')
    c = 2 * math.pi * r
    s.add(f'<circle class="spin" cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{ACCENT}" stroke-width="6" '
          f'stroke-dasharray="{c*0.68:.1f} {c:.1f}" stroke-linecap="butt" transform="rotate(-90 {cx} {cy})"/>')
    s.text(cx, cy + 9, "00:30", MONO, 24, PAPER, anchor="middle")
    for k, lab in enumerate(["A", "B", "C", "D"]):
        bx = x + 40 if k < 2 else x + w - 130
        by = y + 46 + (k % 2) * 52
        on = k == 2
        s.add(f'<rect x="{bx}" y="{by}" width="90" height="36" fill="{"#2A1A13" if on else INK}" stroke="{ACCENT if on else LINE}"/>')
        s.text(bx + 14, by + 23, lab, MONO, 13, ACCENT if on else SUB)


def art_overseasy(s, x, y, w, h):
    cx, cy, r = x + w / 2, y + h + 150, 260
    for k in range(-3, 4):
        rx = abs(k) * 70
        s.add(f'<ellipse cx="{cx}" cy="{cy}" rx="{max(rx,1)}" ry="{r}" fill="none" stroke="{LINE}"/>')
    for k in range(1, 4):
        s.add(f'<path d="M{x} {cy - r + k*40 - 40 + 20}H{x+w}" stroke="{GRID}"/>')
    s.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{LINE}" stroke-width="1.5"/>')
    a, b = (x + w - 120, y + 120), (x + 110, y + 106)
    arc = f"M{a[0]} {a[1]}Q{(a[0]+b[0])/2} {y-10} {b[0]} {b[1]}"
    s.add(f'<path class="march" d="{arc}" fill="none" stroke="{ACCENT}" stroke-width="2" stroke-dasharray="6 6"/>')
    for (px, py), lab in [(a, "IN"), (b, "US")]:
        s.add(f'<circle cx="{px}" cy="{py}" r="5" fill="{ACCENT}"/>')
        s.text(px, py + 24, lab, MONO, 11, PAPER, anchor="middle", tracking=1.5)


def art_bharvi(s, x, y, w, h):
    n = 9
    gap = (w - 80) / (n - 1)
    r = 17
    for i in range(n):
        cx, cy = x + 40 + i * gap, y + h / 2 + 4
        f = i / (n - 1)  # 0 new moon -> 1 full moon
        s.add(f'<circle cx="{cx:.1f}" cy="{cy}" r="{r}" fill="#1D1D22"/>')
        if f > 0:
            # lit part: right half disc + terminator ellipse
            k = 1 - 2 * f  # 1 (new) .. -1 (full)
            sweep_rx = abs(k) * r
            if f < 0.5:
                d = (f"M{cx:.1f} {cy-r}A{r} {r} 0 0 1 {cx:.1f} {cy+r}"
                     f"A{sweep_rx:.1f} {r} 0 0 0 {cx:.1f} {cy-r}Z")
            else:
                d = (f"M{cx:.1f} {cy-r}A{r} {r} 0 0 1 {cx:.1f} {cy+r}"
                     f"A{sweep_rx:.1f} {r} 0 0 1 {cx:.1f} {cy-r}Z")
            col = ACCENT if i == n - 1 else "#E9C46A"
            s.add(f'<path d="{d}" fill="{col}"/>')
        if i in (0, n - 1):
            s.text(cx, cy + 40, "AMAVASYA" if i == 0 else "PURNIMA", MONO, 9, DIM, anchor="middle", tracking=1.2)
    s.text(x + w / 2, y + 30, "TITHI", MONO, 10, DIM, anchor="middle", tracking=3)


# =====================================================================
# OUTRO
# =====================================================================
def outro():
    s = Svg(1280, 240, "Thanks for scrolling. Find me on LinkedIn.")
    s.css.append(".rec{animation:blink 1.4s steps(1) infinite}@keyframes blink{50%{opacity:.15}}")
    artboard(s)
    crop_marks(s)
    s.text(64, 70, "END OF SEQUENCE", MONO, 12, DIM, tracking=2)
    s.rich(62, 150, [("Let's make ", SG7, PAPER), ("something", SERIF, ACCENT), (".", SG7, PAPER)], 64,
           extra='letter-spacing="-2"')
    s.text(64, 196, "Data  ·  product  ·  design  ·  motion", SG5, 18, SUB)
    o = "OUT  " + timecode(25 * 134 + 8)
    s.add(f'<circle class="rec" cx="{1216 - width(o, MONO, 12, 1.5) - 14:.1f}" cy="65.5" r="5" fill="{ACCENT}"/>')
    s.text(1216, 70, "OUT  " + timecode(25 * 134 + 8), MONO, 12, PAPER, anchor="end", tracking=1.5)
    s.text(1216, 196, "© 2026  AYUSH ARYAMAAN PUHAN", MONO, 11, DIM, anchor="end", tracking=1.5)
    return s.save("outro.svg")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        design.OUT = Path(sys.argv[1])
    OUT = design.OUT
    hero()
    about()
    tk = toolkit()
    tpl = Path(__file__).parent / "README.template.md"
    (OUT.parent / "README.md").write_text(tpl.read_text().replace("{{TOOLKIT}}", tk))
    header("work.svg", "03", "Selected work", "CASE FILES  ·  2024 – 2026")
    button("btn-linkedin.svg", "LinkedIn", "CONNECT ↗", accent=True)
    button("btn-email.svg", "Email", "SAY HI ↗")
    card("work-hms.svg", "W/01", "MediConnect HMS",
         ["Hospital system with admin, doctor and patient", "roles, emailed reminders and monthly reports."],
         ["FLASK", "VUE", "REDIS", "CELERY"], "REPO ↗", art_hms)
    card("work-predictor.svg", "W/02", "Purchase Value Predictor",
         ["Predicts what a customer will spend from", "multi-session browsing behaviour."],
         ["LIGHTGBM", "XGBOOST", "SCIKIT-LEARN"], "REPO ↗", art_predictor)
    card("work-clubconnect.svg", "W/03", "ClubConnect",
         ["Team platform for running college clubs,", "with a Gemini-powered assistant."],
         ["REACT", "FLASK", "JWT", "GEMINI"], "TEAM OF 9", art_club, role="PM")
    card("work-quizmaster.svg", "W/04", "Quiz Master",
         ["Quiz platform with timed attempts", "and score tracking."],
         ["FLASK", "SQLITE", "JINJA", "BOOTSTRAP"], "REPO ↗", art_quiz)
    card("work-overseasy.svg", "W/05", "Overseasy",
         ["Shortlists MS in CS programmes in the USA", "from a short quiz. Installable web app."],
         ["HTML", "CSS", "JS", "PWA"], "TEAM PROJECT", art_overseasy)
    card("work-bharvi.svg", "W/06", "Bharvi",
         ["Daily panchang and kundli in your pocket.", "Android app, in progress."],
         ["REACT NATIVE", "EXPO", "SUPABASE"], "● IN PROGRESS", art_bharvi)
    outro()
    for p in sorted(OUT.glob("*.svg")):
        print(f"{p.name:24s} {p.stat().st_size/1024:6.1f} KB")
