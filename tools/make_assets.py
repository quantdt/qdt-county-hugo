"""Make the QDT County brand assets from brand/tokens.json.

Usage (from the root of the repository, after `npm ci`):
    python tools/make_assets.py            # SVG files and the asset list
    python tools/make_assets.py --raster   # also PNG, WebP and ICO files (needs Microsoft Edge or Chrome)

The output is the same each time: the script uses no clock and a fixed random
seed. Text in the logos is converted to outlines from the open-source fonts in
node_modules, so the files look the same on each computer.
"""
from __future__ import annotations

import argparse
import json
import math
import os
import random
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
BRAND = ROOT / "brand"
TOKENS = json.loads((BRAND / "tokens.json").read_text(encoding="utf-8"))
C = TOKENS["color"]
FONTS = ROOT / "node_modules" / "@fontsource"
ICONS = ROOT / "node_modules" / "@tabler" / "icons" / "icons" / "outline"


def num(v: float) -> str:
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


class Font:
    """A font file, for text as SVG outlines."""

    def __init__(self, path: Path):
        self.font = TTFont(path)
        self.glyphs = self.font.getGlyphSet()
        self.cmap = self.font.getBestCmap()
        self.upm = self.font["head"].unitsPerEm
        self.hmtx = self.font["hmtx"]
        self.cap = getattr(self.font["OS/2"], "sCapHeight", 0.7 * self.upm)

    def glyph(self, ch: str) -> tuple[str, int]:
        name = self.cmap[ord(ch)]
        return name, self.hmtx[name][0]

    def outline(self, name: str, t: tuple[float, float, float, float, float, float]) -> str:
        pen = SVGPathPen(self.glyphs, ntos=num)
        self.glyphs[name].draw(TransformPen(pen, t))
        return pen.getCommands()

    def width(self, text: str, size: float, tracking: float = 0.0) -> float:
        s = size / self.upm
        return sum(self.glyph(ch)[1] * s for ch in text) + tracking * max(len(text) - 1, 0)

    def line(self, text: str, x: float, baseline: float, size: float, tracking: float = 0.0,
             anchor: str = "start") -> str:
        """Return one path for a line of text."""
        s = size / self.upm
        w = self.width(text, size, tracking)
        if anchor == "middle":
            x -= w / 2
        elif anchor == "end":
            x -= w
        parts = []
        for ch in text:
            name, adv = self.glyph(ch)
            parts.append(self.outline(name, (s, 0, 0, -s, x, baseline)))
            x += adv * s + tracking
        return " ".join(p for p in parts if p)

    def arc(self, text: str, cx: float, cy: float, r: float, size: float, tracking: float,
            bottom: bool = False) -> str:
        """Return one path for text on a circle: on the top (clockwise) or on the bottom (upright)."""
        s = size / self.upm
        total = self.width(text, size, tracking)
        u = 0.0
        parts = []
        for ch in text:
            name, adv = self.glyph(ch)
            a = adv * s
            mid = u + a / 2
            if bottom:
                th = math.pi / 2 + (total / 2 - mid) / r
                tx, ty = math.sin(th), -math.cos(th)
                nx, ny = -math.cos(th), -math.sin(th)
            else:
                th = -math.pi / 2 + (mid - total / 2) / r
                tx, ty = -math.sin(th), math.cos(th)
                nx, ny = math.cos(th), math.sin(th)
            px, py = cx + r * math.cos(th), cy + r * math.sin(th)
            dx = px - s * (adv / 2) * tx
            dy = py - s * (adv / 2) * ty
            parts.append(self.outline(name, (s * tx, s * ty, s * nx, s * ny, dx, dy)))
            u += a + tracking
        return " ".join(p for p in parts if p)


SERIF = Font(FONTS / "source-serif-4" / "files" / "source-serif-4-latin-700-normal.woff2")
SERIF_SEMI = Font(FONTS / "source-serif-4" / "files" / "source-serif-4-latin-600-normal.woff2")
SANS = Font(FONTS / "public-sans" / "files" / "public-sans-latin-600-normal.woff2")
SANS_BOLD = Font(FONTS / "public-sans" / "files" / "public-sans-latin-700-normal.woff2")


def svg(w: float, h: float, body: str, title: str, view: str | None = None) -> str:
    view = view or f"0 0 {num(w)} {num(h)}"
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{num(w)}" height="{num(h)}" viewBox="{view}" '
            f'role="img" aria-label="{title}">\n<title>{title}</title>\n{body}\n</svg>\n')


def star(cx: float, cy: float, r: float, fill: str) -> str:
    pts = []
    for k in range(10):
        rr = r if k % 2 == 0 else r * 0.45
        a = -math.pi / 2 + k * math.pi / 5
        pts.append(f"{num(cx + rr * math.cos(a))},{num(cy + rr * math.sin(a))}")
    return f'<polygon points="{" ".join(pts)}" fill="{fill}"/>'


def pine_tree(x: float, base: float, h: float, fill: str, trunk: str | None = None) -> str:
    """A pine tree of three tiers. x is the center, base is the ground line."""
    w = h * 0.62
    out = []
    t = trunk or fill
    out.append(f'<rect x="{num(x - h * 0.05)}" y="{num(base - h * 0.14)}" width="{num(h * 0.1)}" '
               f'height="{num(h * 0.14)}" fill="{t}"/>')
    for k, (top, bot, ww) in enumerate(((0.0, 0.45, 0.55), (0.22, 0.7, 0.8), (0.42, 0.88, 1.0))):
        y0 = base - h + top * h
        y1 = base - h + bot * h
        out.append(f'<polygon points="{num(x)},{num(y0)} {num(x - w * ww / 2)},{num(y1)} '
                   f'{num(x + w * ww / 2)},{num(y1)}" fill="{fill}"/>')
    return "\n".join(out)


def portico(cx: float, base: float, w: float, pal: dict[str, str]) -> str:
    """A courthouse portico: steps, wall, four columns, entablature, pediment and cupola."""
    s = w / 100.0
    x0 = cx - 50 * s
    out = [
        # cupola behind the pediment
        f'<rect x="{num(cx - 7 * s)}" y="{num(base - 104 * s)}" width="{num(14 * s)}" height="{num(18 * s)}" fill="{pal["dark"]}"/>',
        f'<polygon points="{num(cx - 11 * s)},{num(base - 104 * s)} {num(cx)},{num(base - 117 * s)} '
        f'{num(cx + 11 * s)},{num(base - 104 * s)}" fill="{pal["dark"]}"/>',
        # wall behind the columns
        f'<rect x="{num(x0 + 4 * s)}" y="{num(base - 58 * s)}" width="{num(92 * s)}" height="{num(50 * s)}" fill="{pal["wall"]}"/>',
    ]
    for k in range(4):
        colx = x0 + 9 * s + k * 24.5 * s
        out.append(f'<rect x="{num(colx)}" y="{num(base - 58 * s)}" width="{num(9 * s)}" height="{num(50 * s)}" '
                   f'fill="{pal["column"]}"/>')
    out += [
        f'<rect x="{num(x0)}" y="{num(base - 68 * s)}" width="{num(100 * s)}" height="{num(10 * s)}" fill="{pal["dark"]}"/>',
        f'<polygon points="{num(x0 - 4 * s)},{num(base - 68 * s)} {num(cx)},{num(base - 98 * s)} '
        f'{num(x0 + 104 * s)},{num(base - 68 * s)}" fill="{pal["dark"]}"/>',
        f'<circle cx="{num(cx)}" cy="{num(base - 79 * s)}" r="{num(5 * s)}" fill="{pal["accent"]}"/>',
        f'<rect x="{num(x0 - 2 * s)}" y="{num(base - 8 * s)}" width="{num(104 * s)}" height="{num(4 * s)}" fill="{pal["dark"]}"/>',
        f'<rect x="{num(x0 - 7 * s)}" y="{num(base - 4 * s)}" width="{num(114 * s)}" height="{num(4 * s)}" fill="{pal["dark"]}"/>',
    ]
    return "\n".join(out)


# ------------------------------------------------------------------ seal

def seal_body(pal: dict[str, str]) -> str:
    cx = cy = 256
    clip = "seal-inner"
    furrows = []
    for k in range(-5, 6):
        xb = cx + k * 30
        xt = cx + k * 30 * 0.14
        furrows.append(f'<line x1="{num(xb)}" y1="420" x2="{num(xt)}" y2="326" stroke="{pal["furrow"]}" stroke-width="3"/>')
    emblem = "\n".join([
        f'<rect x="96" y="96" width="320" height="320" fill="{pal["sky"]}"/>',
        f'<circle cx="256" cy="246" r="50" fill="{pal["sun"]}"/>',
        f'<path d="M96,306 Q176,268 256,290 T416,284 V420 H96 Z" fill="{pal["hill"]}"/>',
        f'<path d="M96,334 Q256,310 416,334 V420 H96 Z" fill="{pal["field"]}"/>',
        f'<clipPath id="seal-field"><path d="M96,334 Q256,310 416,334 V420 H96 Z"/></clipPath>',
        f'<g clip-path="url(#seal-field)">{"".join(furrows)}</g>',
        f'<path d="M96,330 Q176,318 256,326 T416,322" fill="none" stroke="{pal["river"]}" stroke-width="6"/>',
        pine_tree(152, 318, 78, pal["tree"]),
        pine_tree(184, 314, 52, pal["tree"]),
        pine_tree(360, 312, 64, pal["tree"]),
        portico(256, 314, 96, {"dark": pal["building"], "wall": pal["wall"], "column": pal["column"],
                               "accent": pal["sun"]}),
    ])
    top = SERIF.arc("QDT COUNTY", cx, cy, 192, 44, 7)
    bottom = SERIF.arc("VIRGINIA", cx, cy, 222, 44, 9, bottom=True)
    return "\n".join([
        f'<defs><clipPath id="{clip}"><circle cx="256" cy="256" r="152"/></clipPath></defs>',
        f'<circle cx="256" cy="256" r="250" fill="{pal["band"]}"/>',
        f'<circle cx="256" cy="256" r="238" fill="none" stroke="{pal["ring"]}" stroke-width="3"/>',
        f'<path d="{top}" fill="{pal["text"]}"/>',
        f'<path d="{bottom}" fill="{pal["text"]}"/>',
        star(256 - 207, 256, 10, pal["ring"]),
        star(256 + 207, 256, 10, pal["ring"]),
        f'<g clip-path="url(#{clip})">{emblem}</g>',
        f'<circle cx="256" cy="256" r="154" fill="none" stroke="{pal["ring"]}" stroke-width="4"/>',
    ])


SEAL_COLOR = {
    "band": C["pine"], "ring": C["harvest-light"], "text": C["white"], "sky": C["sky"], "sun": C["harvest-light"],
    "hill": C["pine-light"], "field": C["field"], "furrow": C["harvest"], "river": C["river"], "tree": C["pine"],
    "building": C["pine"], "wall": C["pine-dark"], "column": C["white"],
}


def mono(fg: str, bg: str) -> dict[str, str]:
    return {"band": fg, "ring": bg, "text": bg, "sky": bg, "sun": bg, "hill": fg, "field": bg, "furrow": fg,
            "river": fg, "tree": fg, "building": fg, "wall": fg, "column": bg}


# ------------------------------------------------------------- logo and icons

def logo(pal_seal: dict[str, str], name_color: str, state_color: str, title: str) -> str:
    h = 120
    seal = f'<g transform="scale({num(h / 512)})">{seal_body(pal_seal)}</g>'
    x = h + 22
    name = SERIF.line(TOKENS["county"]["name"], x, 70, 58)
    state = SANS.line(TOKENS["county"]["state"].upper(), x + 2, 104, 19, tracking=5)
    w = x + max(SERIF.width(TOKENS["county"]["name"], 58), SANS.width(TOKENS["county"]["state"].upper(), 19, 5)) + 8
    body = "\n".join([seal, f'<path d="{name}" fill="{name_color}"/>', f'<path d="{state}" fill="{state_color}"/>'])
    return svg(w, h, body, title)


def site_icon(size: int = 64, square: bool = False) -> str:
    """The seal center only, on pine: the full seal is too detailed at small sizes."""
    bg = (f'<rect width="64" height="64" rx="12" fill="{C["pine"]}"/>' if square
          else f'<circle cx="32" cy="32" r="32" fill="{C["pine"]}"/>')
    body = "\n".join([
        bg,
        f'<circle cx="32" cy="30" r="13" fill="{C["harvest-light"]}"/>',
        portico(32, 48, 34, {"dark": C["white"], "wall": C["pine"], "column": C["white"], "accent": C["pine"]}),
    ])
    return svg(size, size, body, "QDT County", view="0 0 64 64")


# -------------------------------------------------------------- illustrations

def hills(rng: random.Random, w: float, y: float, amp: float, n: int) -> str:
    pts = [(0.0, y)]
    for k in range(1, n + 1):
        pts.append((w * k / n, y + rng.uniform(-amp, amp)))
    d = f"M0,{num(y)}"
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        mx = (x0 + x1) / 2
        d += f" Q{num(x0 + (x1 - x0) * 0.25)},{num(y0)} {num(mx)},{num((y0 + y1) / 2)} T{num(x1)},{num(y1)}"
    return d


def scene_fields() -> str:
    rng = random.Random(1)
    w, h = 1600, 600
    out = [f'<rect width="{w}" height="{h}" fill="{C["sky"]}"/>',
           f'<circle cx="1220" cy="170" r="78" fill="{C["harvest-light"]}"/>',
           f'<path d="{hills(rng, w, 330, 30, 5)} V{h} H0 Z" fill="{C["pine-light"]}"/>',
           f'<path d="{hills(rng, w, 380, 18, 4)} V{h} H0 Z" fill="{C["pine"]}"/>']
    for k in range(9):
        out.append(pine_tree(80 + k * 52 + rng.uniform(-10, 10), 392 + rng.uniform(-8, 4), 60 + rng.uniform(0, 30),
                             C["pine-dark"]))
    field = "M0,430 Q800,395 1600,430 V600 H0 Z"
    out.append(f'<path d="{field}" fill="{C["field"]}"/>')
    out.append(f'<clipPath id="field-clip"><path d="{field}"/></clipPath>')
    lines = []
    for k in range(-14, 15):
        lines.append(f'<line x1="{num(800 + k * 120)}" y1="600" x2="{num(800 + k * 120 * 0.1)}" y2="405" '
                     f'stroke="{C["harvest"]}" stroke-width="5"/>')
    out.append(f'<g clip-path="url(#field-clip)">{"".join(lines)}</g>')
    # a barn
    out += [f'<rect x="1040" y="352" width="110" height="70" fill="{C["brick"]}"/>',
            f'<polygon points="1030,352 1095,310 1160,352" fill="{C["pine-dark"]}"/>',
            f'<rect x="1080" y="380" width="30" height="42" fill="{C["field"]}"/>']
    return svg(w, h, "\n".join(out), "Illustration: farm fields with a barn and a pine forest")


def scene_forest() -> str:
    rng = random.Random(2)
    w, h = 1600, 600
    out = [f'<rect width="{w}" height="{h}" fill="{C["sky"]}"/>',
           f'<circle cx="300" cy="150" r="64" fill="{C["harvest-light"]}"/>',
           f'<path d="{hills(rng, w, 300, 40, 6)} V{h} H0 Z" fill="{C["pine-light"]}"/>']
    for row, (base, hmin, color) in enumerate(((340, 70, C["pine"]), (420, 100, C["pine-dark"]))):
        x = -20.0
        while x < w + 40:
            out.append(pine_tree(x, base + rng.uniform(-6, 6), hmin + rng.uniform(0, 50), color))
            x += rng.uniform(34, 58)
    out.append(f'<path d="M0,440 Q400,410 800,450 T1600,430 V600 H0 Z" fill="{C["pine-light"]}"/>')
    river = "M-20,600 C300,520 520,560 760,500 S1200,460 1620,470 L1620,520 C1250,510 1000,560 820,560 S420,600 260,620 Z"
    out.append(f'<path d="{river}" fill="{C["river"]}"/>')
    out.append(f'<path d="M420,560 Q620,525 820,528" fill="none" stroke="{C["sky"]}" stroke-width="4"/>')
    out.append(f'<path d="M1000,500 Q1200,482 1400,486" fill="none" stroke="{C["sky"]}" stroke-width="4"/>')
    return svg(w, h, "\n".join(out), "Illustration: a pine forest and a river")


def scene_courthouse() -> str:
    rng = random.Random(3)
    w, h = 1600, 600
    out = [f'<rect width="{w}" height="{h}" fill="{C["sky"]}"/>',
           f'<path d="{hills(rng, w, 360, 20, 5)} V{h} H0 Z" fill="{C["pine-light"]}"/>']
    # round trees behind the building
    for k in range(14):
        x = 60 + k * 112 + rng.uniform(-20, 20)
        if 560 < x < 1040:
            continue
        r = rng.uniform(46, 70)
        y = 400 - r * 0.6
        out.append(f'<rect x="{num(x - 6)}" y="{num(y)}" width="12" height="{num(400 - y + 30)}" fill="{C["pine-dark"]}"/>')
        out.append(f'<circle cx="{num(x)}" cy="{num(y)}" r="{num(r)}" fill="{C["pine"]}"/>')
    out.append(f'<rect y="430" width="{w}" height="170" fill="{C["pine-light"]}"/>')
    # brick building with a white portico
    out += [f'<rect x="590" y="300" width="420" height="140" fill="{C["brick"]}"/>',
            f'<polygon points="580,300 800,250 1020,300" fill="{C["pine-dark"]}"/>']
    for k in range(6):
        xw = 612 + k * 66
        if 700 < xw < 900:
            continue
        out.append(f'<rect x="{xw}" y="330" width="34" height="56" fill="{C["sky"]}"/>')
    out.append(portico(800, 440, 190, {"dark": C["white"], "wall": C["pine-dark"], "column": C["white"],
                                       "accent": C["harvest-light"]}))
    out.append(f'<polygon points="760,440 840,440 980,600 620,600" fill="{C["field"]}"/>')
    return svg(w, h, "\n".join(out), "Illustration: a brick courthouse with white columns on a green")


def social_card() -> str:
    w, h = 1200, 630
    out = [f'<rect width="{w}" height="{h}" fill="{C["pine"]}"/>',
           '<clipPath id="card-band"><rect y="410" width="1200" height="220"/></clipPath>',
           f'<g clip-path="url(#card-band)"><g transform="translate(-40,150) scale(0.8)">{scene_inner(scene_fields())}</g></g>',
           f'<g transform="translate(80,80) scale(0.5)">{seal_body(SEAL_COLOR)}</g>',
           f'<path d="{SERIF.line("QDT County, Virginia", 370, 190, 64)}" fill="{C["white"]}"/>',
           f'<path d="{SANS.line("Model county website", 372, 250, 30)}" fill="{C["harvest-light"]}"/>',
           f'<path d="{SANS.line("A demonstration site for a fictional county", 372, 300, 26)}" fill="{C["white"]}"/>']
    return svg(w, h, "\n".join(out), "QDT County, Virginia: model county website, a demonstration site for a fictional county")


def scene_inner(doc: str) -> str:
    """The body of an SVG document, for use inside a different SVG."""
    start = doc.index("</title>") + len("</title>")
    end = doc.rindex("</svg>")
    return doc[start:end].replace('id="field-clip"', 'id="card-field-clip"').replace("#field-clip", "#card-field-clip")


# ------------------------------------------------------------------- the map

def county_map() -> str:
    rng = random.Random(4)
    w, h = 800, 560
    cx, cy = 400, 280
    n = 180

    def radius(th: float) -> float:
        return 1 + 0.10 * math.sin(3 * th + 1.0) + 0.06 * math.sin(5 * th + 2.0) + 0.03 * math.sin(11 * th)

    def pt(th: float, k: float) -> tuple[float, float]:
        r = radius(th) * k
        return cx + 330 * r * math.cos(th), cy + 215 * r * math.sin(th)

    angles = [2 * math.pi * i / n for i in range(n)]
    outline = [pt(a, 1.0) for a in angles]
    center = [pt(a, 0.32) for a in angles]
    cuts = [math.radians(d) for d in (25, 115, 205, 295)]
    names = TOKENS["county"]["districts"]
    # The sectors go clockwise from the south: the River district is on the river.
    sector_names = [names[3], names[2], names[1], names[4]]
    fills = ["#E3ECE6", "#D2E1D7", "#E9E3CC", "#DCE6EE"]
    out = [f'<rect width="{w}" height="{h}" fill="{C["white"]}"/>']

    def arc_pts(points, a0, a1):
        """The points from angle a0 to angle a1, in order, also across angle 0."""
        span = (a1 - a0) % (2 * math.pi)
        sel = [((a - a0) % (2 * math.pi), p) for a, p in zip(angles, points) if (a - a0) % (2 * math.pi) < span]
        return [p for _, p in sorted(sel)]

    for i in range(4):
        a0, a1 = cuts[i], cuts[(i + 1) % 4]
        outer = [pt(a0, 1.0)] + arc_pts(outline, a0, a1) + [pt(a1, 1.0)]
        inner = [pt(a0, 0.32)] + arc_pts(center, a0, a1) + [pt(a1, 0.32)]
        poly = outer + list(reversed(inner))
        d = "M" + " L".join(f"{num(x)},{num(y)}" for x, y in poly) + " Z"
        out.append(f'<path d="{d}" fill="{fills[i]}" stroke="{C["white"]}" stroke-width="3"/>')
        mid = (a0 + ((a1 - a0) % (2 * math.pi)) / 2)
        lx, ly = pt(mid, 0.68)
        out.append(f'<path d="{SANS.line(sector_names[i], lx, ly + 7, 20, anchor="middle")}" fill="{C["ink"]}"/>')
    d = "M" + " L".join(f"{num(x)},{num(y)}" for x, y in center) + " Z"
    out.append(f'<path d="{d}" fill="{C["field"]}" stroke="{C["white"]}" stroke-width="3"/>')
    d = "M" + " L".join(f"{num(x)},{num(y)}" for x, y in outline) + " Z"
    out.append(f'<path d="{d}" fill="none" stroke="{C["pine"]}" stroke-width="4"/>')
    # the river on part of the southern border
    south = [p for a, p in zip(angles, outline) if math.radians(40) <= a <= math.radians(140)]
    d = "M" + " L".join(f"{num(x)},{num(y)}" for x, y in south)
    out.append(f'<path d="{d}" fill="none" stroke="{C["river"]}" stroke-width="8" stroke-linecap="round"/>')
    # two main roads through the county seat
    for a in (math.radians(-10), math.radians(100)):
        x0, y0 = pt(a, 1.0)
        x1, y1 = pt(a + math.pi, 1.0)
        out.append(f'<line x1="{num(x0)}" y1="{num(y0)}" x2="{num(x1)}" y2="{num(y1)}" stroke="{C["muted"]}" '
                   f'stroke-width="3" stroke-dasharray="10 6"/>')
    out.append(star(cx, cy - 12, 12, C["emergency"]))
    out.append(f'<path d="{SANS_BOLD.line(TOKENS["county"]["seat"], cx, cy + 24, 18, anchor="middle")}" fill="{C["ink"]}"/>')
    out.append(f'<path d="{SANS.line("Courthouse District", cx, cy + 46, 15, anchor="middle")}" fill="{C["muted"]}"/>')
    title = ("Map of QDT County, an invented county. It has five districts: Courthouse in the center, "
             "Mill in the north, Fields in the east, River in the south and Pine in the west. "
             "A river forms part of the southern border.")
    return svg(w, h, "\n".join(out), title)


def person() -> str:
    body = "\n".join([f'<circle cx="48" cy="48" r="48" fill="{C["mist"]}"/>',
                      f'<circle cx="48" cy="38" r="17" fill="{C["pine-light"]}"/>',
                      f'<path d="M18,84 Q20,60 48,60 Q76,60 78,84 Z" fill="{C["pine-light"]}"/>'])
    return svg(96, 96, body, "No photo")


# --------------------------------------------------------- department icons

DEPARTMENT_ICONS = {
    "board": "gavel", "government": "building-bank", "documents": "file-text", "calendar": "calendar-event",
    "jobs": "briefcase", "news": "news", "alert": "alert-triangle", "staff": "users", "taxes": "receipt-tax",
    "permits": "clipboard-check", "trash": "trash", "map": "map-2", "search": "search", "phone": "phone",
    "email": "mail", "sheriff": "shield", "fire-rescue": "flame", "parks": "trees", "agriculture": "tractor",
    "schools": "school", "library": "books", "social-services": "heart-handshake", "water": "droplet",
    "vehicles": "car", "elections": "checkbox", "housing": "home-2", "community": "building-community",
    "licenses": "certificate",
}


def copy_icons(out: Path) -> list[dict]:
    out.mkdir(parents=True, exist_ok=True)
    items = []
    for name, src in DEPARTMENT_ICONS.items():
        text = (ICONS / f"{src}.svg").read_text(encoding="utf-8")
        text = text.replace(f'class="icon icon-tabler icons-tabler-outline icon-tabler-{src}"', 'aria-hidden="true"')
        (out / f"{name}.svg").write_text(text, encoding="utf-8", newline="\n")
        items.append({"file": f"icons/{name}.svg", "size": "24 x 24", "alt": "",
                      "use": f"Icon for {name.replace('-', ' ')} (Tabler Icons: {src}). Decorative: the link text gives the name."})
    lic = ROOT / "node_modules" / "@tabler" / "icons" / "LICENSE"
    shutil.copyfile(lic, out / "LICENSE")
    return items


# -------------------------------------------------------------------- output

def write(rel: str, text: str) -> None:
    path = BRAND / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def browser() -> str | None:
    for p in (r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
              r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
              shutil.which("google-chrome") or "", shutil.which("chromium") or ""):
        if p and os.path.exists(p):
            return p
    return None


def render(src: Path, png: Path, w: int, h: int, exe: str, transparent: bool) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        page = Path(tmp) / "page.html"
        page.write_text(f'<!DOCTYPE html><html><body style="margin:0;background:transparent">'
                        f'<img src="{src.resolve().as_uri()}" width="{w}" height="{h}" style="display:block"></body></html>',
                        encoding="utf-8")
        args = [exe, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--window-size={w},{h}",
                f"--screenshot={png}", f"--user-data-dir={Path(tmp) / 'profile'}", page.as_uri()]
        if transparent:
            args.insert(2, "--default-background-color=00000000")
        subprocess.run(args, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)


def rasters(items: list[dict]) -> None:
    from PIL import Image

    exe = browser()
    if not exe:
        sys.exit("No Edge or Chrome found for the PNG files.")
    jobs = [
        ("seal/seal.svg", "seal/seal-512.png", 512, 512, True),
        ("site-icons/icon.svg", "site-icons/icon-192.png", 192, 192, True),
        ("site-icons/icon.svg", "site-icons/icon-512.png", 512, 512, True),
        ("site-icons/icon-square.svg", "site-icons/apple-touch-icon.png", 180, 180, False),
        ("site-icons/icon.svg", "site-icons/icon-48.png", 48, 48, True),
        ("images/social-card.svg", "images/social-card.png", 1200, 630, False),
    ] + [(f"images/{n}.svg", f"images/{n}.png", 1600, 600, False) for n in ("fields", "forest-river", "courthouse")]
    for src, dst, w, h, tr in jobs:
        render(BRAND / src, BRAND / dst, w, h, exe, tr)
    for n in ("fields", "forest-river", "courthouse"):
        png = BRAND / "images" / f"{n}.png"
        Image.open(png).convert("RGB").save(BRAND / "images" / f"{n}.webp", "WEBP", quality=80, method=6)
        png.unlink()
        items.append({"file": f"images/{n}.webp", "size": "1600 x 600", "alt": "", "use": "Hero image (WebP copy of the SVG)"})
    ico = Image.open(BRAND / "site-icons" / "icon-48.png")
    ico.save(BRAND / "site-icons" / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])
    (BRAND / "site-icons" / "icon-48.png").unlink()
    items += [{"file": "seal/seal-512.png", "size": "512 x 512", "alt": "Seal of QDT County, Virginia", "use": "Seal for documents and email"},
              {"file": "site-icons/icon-192.png", "size": "192 x 192", "alt": "", "use": "App icon"},
              {"file": "site-icons/icon-512.png", "size": "512 x 512", "alt": "", "use": "App icon"},
              {"file": "site-icons/apple-touch-icon.png", "size": "180 x 180", "alt": "", "use": "Icon for phones"},
              {"file": "site-icons/favicon.ico", "size": "16, 32 and 48", "alt": "", "use": "Browser tab icon"},
              {"file": "images/social-card.png", "size": "1200 x 630", "alt": "QDT County, Virginia: model county website",
               "use": "Image for links in social media and messages"}]


def manifest(items: list[dict]) -> str:
    lines = ["# Asset list of QDT County. Made by tools/make_assets.py. Do not edit.",
             "# A real county replaces each file with a file of the same name and size.",
             "# alt: the alternative text. An empty alt marks a decorative image.", ""]
    for it in sorted(items, key=lambda i: i["file"]):
        lines += ["[[asset]]", f'file = "{it["file"]}"', f'size = "{it["size"]}"',
                  f'alt = {json.dumps(it["alt"])}', f'use = {json.dumps(it["use"])}', ""]
    return "\n".join(lines)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--raster", action="store_true", help="also make the PNG, WebP and ICO files")
    args = ap.parse_args()
    items: list[dict] = []

    def add(rel, text, size, alt, use):
        write(rel, text)
        items.append({"file": rel, "size": size, "alt": alt, "use": use})

    seal_alt = "Seal of QDT County, Virginia"
    add("seal/seal.svg", svg(512, 512, seal_body(SEAL_COLOR), seal_alt), "512 x 512", seal_alt, "Seal, full color")
    add("seal/seal-mono.svg", svg(512, 512, seal_body(mono(C["pine"], C["white"])), seal_alt), "512 x 512", seal_alt,
        "Seal, one color, for print on white")
    add("seal/seal-reverse.svg", svg(512, 512, seal_body(mono(C["white"], C["pine"])), seal_alt), "512 x 512", seal_alt,
        "Seal, one color, for a pine background")
    add("logo/logo.svg", logo(SEAL_COLOR, C["pine"], C["muted"], "QDT County, Virginia"), "auto x 120",
        "QDT County, Virginia", "Header logo on a light background")
    add("logo/logo-reverse.svg", logo(SEAL_COLOR, C["white"], C["harvest-light"], "QDT County, Virginia"), "auto x 120",
        "QDT County, Virginia", "Header logo on a pine background")
    add("site-icons/icon.svg", site_icon(), "64 x 64", "", "Browser tab icon (SVG)")
    add("site-icons/icon-square.svg", site_icon(square=True), "64 x 64", "", "Source of the icon for phones")
    add("images/fields.svg", scene_fields(), "1600 x 600", "", "Hero image: farm fields")
    add("images/forest-river.svg", scene_forest(), "1600 x 600", "", "Hero image: pine forest and river")
    add("images/courthouse.svg", scene_courthouse(), "1600 x 600", "", "Hero image: courthouse green")
    add("images/social-card.svg", social_card(), "1200 x 630", "QDT County, Virginia: model county website",
        "Source of the social media image")
    add("map/county-map.svg", county_map(), "800 x 560",
        "Map of QDT County with its five districts", "About page and Board of Supervisors page")
    add("people/person.svg", person(), "96 x 96", "No photo", "Staff entry with no photo")
    items += copy_icons(BRAND / "icons")
    if args.raster:
        rasters(items)
    write("assets.toml", manifest(items))
    print(f"Wrote {len(items)} assets to {BRAND}")


if __name__ == "__main__":
    main()
