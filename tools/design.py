#!/usr/bin/env python3
"""Shared design system for the profile artwork: palette, type and SVG helpers.

Fonts are subset per file to the glyphs that file uses and embedded as
base64 WOFF2, so the art renders the same everywhere GitHub shows it.
"""
import base64, io, math, random, re, sys
from pathlib import Path
from fontTools import subset
from fontTools.ttLib import TTFont

FONT_DIR = Path(__file__).parent / "fonts"
ICON_DIR = Path(__file__).parent / "icons"
OUT = Path("assets")

# ---------- palette ----------
INK = "#0D1117"      # artboard (matches GitHub dark, so plates join seamlessly)
PANEL = "#141417"
GRID = "#19191D"
LINE = "#2A2A30"
DIM = "#6F6F78"
SUB = "#A6A6AE"
PAPER = "#EDEAE3"
ACCENT = "#FF5A1F"   # signal orange
SEL = "#3B8BFF"      # vector selection blue

FONTS = {
    ("Space Grotesk", 500, "normal"): "SpaceGrotesk-Medium.ttf",
    ("Space Grotesk", 700, "normal"): "SpaceGrotesk-Bold.ttf",
    ("JetBrains Mono", 400, "normal"): "JetBrainsMono-Regular.ttf",
    ("Instrument Serif", 400, "italic"): "InstrumentSerif-Italic.ttf",
}
_ttf = {k: TTFont(FONT_DIR / v) for k, v in FONTS.items()}


def width(text, key, size, tracking=0.0):
    f = _ttf[key]
    cmap, hmtx = f.getBestCmap(), f["hmtx"]
    upm = f["head"].unitsPerEm
    w = sum(hmtx[cmap.get(ord(c), cmap[32])][0] for c in text) * size / upm
    return w + tracking * max(len(text) - 1, 0)


SG5 = ("Space Grotesk", 500, "normal")
SG7 = ("Space Grotesk", 700, "normal")
MONO = ("JetBrains Mono", 400, "normal")
SERIF = ("Instrument Serif", 400, "italic")


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


class Svg:
    def __init__(self, w, h, title):
        self.w, self.h, self.title = w, h, title
        self.body, self.css = [], []
        self.used = {k: set() for k in FONTS}

    def add(self, s):
        self.body.append(s)

    def text(self, x, y, s, font, size, fill, anchor="start", tracking=0, cls="", extra=""):
        self.used[font].update(s)
        fam, wt, st = font
        attrs = f'x="{x:.1f}" y="{y:.1f}" font-family="{fam}" font-weight="{wt}" font-size="{size}" fill="{fill}"'
        if st == "italic":
            attrs += ' font-style="italic"'
        if anchor != "start":
            attrs += f' text-anchor="{anchor}"'
        if tracking:
            attrs += f' letter-spacing="{tracking}"'
        if cls:
            attrs += f' class="{cls}"'
        self.add(f"<text {attrs} {extra}>{esc(s)}</text>")

    def rich(self, x, y, runs, size, cls="", extra=""):
        """One line made of (text, font, fill) runs."""
        parts = []
        for s, font, fill in runs:
            self.used[font].update(s)
            fam, wt, st = font
            a = f'font-family="{fam}" font-weight="{wt}" fill="{fill}"'
            if st == "italic":
                a += ' font-style="italic"'
            parts.append(f"<tspan {a}>{esc(s)}</tspan>")
        c = f' class="{cls}"' if cls else ""
        self.add(f'<text x="{x}" y="{y}" font-size="{size}"{c} {extra} xml:space="preserve">{"".join(parts)}</text>')

    def font_css(self):
        out = []
        for key, chars in self.used.items():
            if not chars:
                continue
            opts = subset.Options()
            opts.flavor = "woff2"
            opts.layout_features = ["kern", "liga", "calt"]
            opts.name_IDs = []
            opts.notdef_outline = True
            sub = subset.Subsetter(opts)
            font = TTFont(FONT_DIR / FONTS[key])
            sub.populate(text="".join(chars) + " ")
            sub.subset(font)
            buf = io.BytesIO()
            font.flavor = "woff2"
            font.save(buf)
            b64 = base64.b64encode(buf.getvalue()).decode()
            fam, wt, st = key
            out.append(f"@font-face{{font-family:'{fam}';font-weight:{wt};font-style:{st};"
                       f"src:url(data:font/woff2;base64,{b64}) format('woff2');}}")
        return "".join(out)

    def save(self, name):
        css = self.font_css() + "".join(self.css) + \
            "@media (prefers-reduced-motion: reduce){*{animation:none!important}}"
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" '
               f'viewBox="0 0 {self.w} {self.h}" role="img" aria-label="{esc(self.title)}">'
               f"<title>{esc(self.title)}</title><style>{css}</style>" + "".join(self.body) + "</svg>")
        OUT.mkdir(parents=True, exist_ok=True)
        (OUT / name).write_text(svg)
        return OUT / name


# ---------- shared pieces ----------
def artboard(s, grid=80):
    s.add(f'<rect width="{s.w}" height="{s.h}" fill="{INK}"/>')
    g = []
    for x in range(grid, s.w, grid):
        g.append(f"M{x} 0V{s.h}")
    for y in range(grid, s.h, grid):
        g.append(f"M0 {y}H{s.w}")
    s.add(f'<path d="{"".join(g)}" stroke="{GRID}" stroke-width="1"/>')


def crop_marks(s, inset=20, length=14):
    w, h, i, l = s.w, s.h, inset, length
    d = (f"M{i-l} {i}H{i-4}M{i} {i-l}V{i-4}"
         f"M{w-i+4} {i}H{w-i+l}M{w-i} {i-l}V{i-4}"
         f"M{i-l} {h-i}H{i-4}M{i} {h-i+4}V{h-i+l}"
         f"M{w-i+4} {h-i}H{w-i+l}M{w-i} {h-i+4}V{h-i+l}")
    s.add(f'<path d="{d}" stroke="{DIM}" stroke-width="1"/>')


def section_head(s, idx, title, label, y=72, x=64):
    s.add(f'<path d="M{x} 40H{s.w - x}" stroke="{LINE}"/>')
    s.text(x, y + 6, idx, MONO, 13, ACCENT, tracking=1)
    s.text(x + 44, y + 22, title, SG7, 44, PAPER, tracking=-1.2)
    s.text(s.w - x, y + 6, label, MONO, 12, DIM, anchor="end", tracking=2)


def anchor(s, x, y, selected=False, cls=""):
    fill = SEL if selected else INK
    c = f' class="{cls}"' if cls else ""
    s.add(f'<rect{c} x="{x-4.5}" y="{y-4.5}" width="9" height="9" fill="{fill}" stroke="{SEL}" stroke-width="1.5"/>')


def handle(s, x1, y1, x2, y2, cls=""):
    c = f' class="{cls}"' if cls else ""
    s.add(f'<g{c}><path d="M{x1} {y1}L{x2} {y2}" stroke="{SEL}" stroke-width="1"/>'
          f'<circle cx="{x2}" cy="{y2}" r="3.5" fill="{SEL}"/></g>')


def timecode(frames, fps=25):
    sec, f = divmod(frames, fps)
    m, sec = divmod(sec, 60)
    h, m = divmod(m, 60)
    return f"{h:02d}:{m:02d}:{sec:02d}:{f:02d}"


DRAW_CSS = (".draw{animation:draw 2.6s cubic-bezier(.65,0,.35,1) .2s both}"
            "@keyframes draw{from{stroke-dasharray:1;stroke-dashoffset:1}to{stroke-dasharray:1;stroke-dashoffset:0}}"
            ".pop{animation:pop .5s ease-out both}"
            "@keyframes pop{from{opacity:0}to{opacity:1}}")




def icon(s, slug, x, y, size, color=None):
    """Draws a Simple Icons logo (24x24 path) at x,y."""
    import re as _re
    raw = (ICON_DIR / f"{slug}.svg").read_text()
    d = _re.search(r'<path d="([^"]+)"', raw).group(1)
    s.add(f'<path transform="translate({x:.1f} {y:.1f}) scale({size/24:.4f})" d="{d}" fill="{color or PAPER}"/>')


def monogram(s, x, y, size, letters, color):
    s.add(f'<rect x="{x+.75}" y="{y+.75}" width="{size-1.5}" height="{size-1.5}" rx="4" fill="none" stroke="{color}" stroke-width="1.5"/>')
    s.text(x + size / 2, y + size * 0.68, letters, SG7, size * 0.46, color, anchor="middle")
