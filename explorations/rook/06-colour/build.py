#!/usr/bin/env python3
"""rook, round 6: colour study for the compact repeat-start mark. No dependencies.

    python3 explorations/rook/06-colour/build.py

Writes one light SVG per candidate tile, a matching dark SVG, and preview.html with the
measurements: WCAG contrast (as tools/contrast.py) and OKLCH hue distances.
"""
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent

PAPER, EMBER, EMBER_DARK, NIGHT = "#FFFCF0", "#AF3029", "#D14D41", "#1C1B1A"
SW, CDOT, CSEAT, CRING_W, GAP = 96, 104, 126, 42, 64

SIBLINGS = {"brega": "#D0A215", "toku": "#1C6C66", "fond": "#536907", "ldgr": "#163B66"}

# slug, Flexoki name, tile, dark-appearance glyph, note
CANDIDATES = [
    ("purple-500", "purple 500", "#735EB5", "#C4B9E0", "lighter purple"),
    ("purple-600", "purple 600", "#5E409D", "#A699D0", "round 5 recommendation"),
    ("purple-700", "purple 700", "#4F3685", "#A699D0", "deeper, towards indigo"),
    ("purple-800", "purple 800", "#3C2A62", "#A699D0", "near-black aubergine"),
    ("magenta-700", "magenta 700", "#87285E", "#E47DA8", "plum"),
    ("magenta-800", "magenta 800", "#641F46", "#E47DA8", "deep plum"),
    ("orange-700", "orange 700", "#9D4310", "#EC8B49", "deep orange"),
    ("orange-800", "orange 800", "#71320D", "#EC8B49", "rust"),
    ("yellow-800", "yellow 800", "#664D01", "#ECCB60", "deep amber"),
    ("base-800", "base 800", "#403E3C", "#B7B5AC", "graphite"),
]


# --- colour maths ------------------------------------------------------------
def rgb(h):
    return [int(h.lstrip("#")[i:i + 2], 16) / 255 for i in (0, 2, 4)]


def linear(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def luminance(h):
    r, g, b = (c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb(h))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    hi, lo = sorted((luminance(a), luminance(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def oklab(h):
    r, g, b = (linear(c) for c in rgb(h))
    l = 0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b
    m = 0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b
    s = 0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b
    l, m, s = (math.copysign(abs(v) ** (1 / 3), v) for v in (l, m, s))
    L = 0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s
    a = 1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s
    bb = 0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s
    return L, a, bb


def oklch(h):
    L, a, b = oklab(h)
    return L, math.hypot(a, b), math.degrees(math.atan2(b, a)) % 360


def delta_e(a, b):
    """Perceptual distance in OKLab (lightness, saturation, and hue together)."""
    return math.dist(oklab(a), oklab(b))


def nearest_sibling_de(tile):
    return min((delta_e(tile, c), name) for name, c in SIBLINGS.items())


NEUTRAL = 0.02  # OKLCH chroma below which hue is meaningless


def hue_gap(a, b):
    if oklch(a)[1] < NEUTRAL or oklch(b)[1] < NEUTRAL:
        return None
    d = abs(oklch(a)[2] - oklch(b)[2]) % 360
    return min(d, 360 - d)


def nearest_sibling(tile):
    gaps = [(hue_gap(tile, c), name) for name, c in SIBLINGS.items()]
    return min(gaps) if gaps[0][0] is not None else (None, "neutral")


# --- the mark (round 5, 02 compact) ----------------------------------------
def squircle(size=1024, n=5.0, steps=240):
    r = size / 2
    pts = []
    for i in range(steps):
        t = 2 * math.pi * i / steps
        c, s = math.cos(t), math.sin(t)
        x = r + r * math.copysign(abs(c) ** (2 / n), c)
        y = r + r * math.copysign(abs(s) ** (2 / n), s)
        pts.append(f"{x:.1f},{y:.1f}")
    return "M" + " L".join(pts) + " Z"


TILE = squircle()


def mark(tile, glyph, dot, seat):
    yt, yb = 512 - CSEAT - GAP / 2, 512 + CSEAT + GAP / 2
    reach = CSEAT + GAP + SW / 2
    half = (reach + SW / 2 + CSEAT) / 2
    cx = 512 + half - CSEAT
    y0, y1 = yt - CSEAT + SW / 2, yb + CSEAT - SW / 2
    seat_el = f'<circle cx="{cx:g}" cy="{yb:g}" r="{CSEAT}" fill="{seat}"/>' if seat else ""
    return (f'<path d="{TILE}" fill="{tile}"/>'
            f'<path d="M{cx - reach:g},{y0:g} V{y1:g}" stroke="{glyph}" stroke-width="{SW}" '
            'stroke-linecap="round" fill="none"/>'
            f'<circle cx="{cx:g}" cy="{yt:g}" r="{CSEAT - CRING_W / 2:g}" fill="none" '
            f'stroke="{glyph}" stroke-width="{CRING_W}"/>'
            f'{seat_el}<circle cx="{cx:g}" cy="{yb:g}" r="{CDOT}" fill="{dot}"/>')


def svg(body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024">{body}</svg>\n'


def light(tile):
    return svg(mark(tile, PAPER, EMBER, PAPER))


def dark(glyph):
    return svg(mark(NIGHT, glyph, EMBER_DARK, None))


# --- outputs -----------------------------------------------------------------
def rows():
    out = []
    for slug, name, tile, night, note in CANDIDATES:
        L, C, H = oklch(tile)
        gap, sib = nearest_sibling(tile)
        de, de_sib = nearest_sibling_de(tile)
        out.append(dict(
            slug=slug, name=name, tile=tile, night=night, note=note,
            paper=contrast(PAPER, tile), dark=contrast(night, NIGHT),
            ember_hue=hue_gap(tile, EMBER), dark_ember=hue_gap(night, EMBER_DARK),
            sib_gap=gap, sib=sib, de=de, de_sib=de_sib, L=L, C=C, H=H))
    return out


def write_svgs():
    for slug, _name, tile, night, _note in CANDIDATES:
        (HERE / f"{slug}.svg").write_text(light(tile), encoding="utf-8")
        (HERE / f"{slug}-dark.svg").write_text(dark(night), encoding="utf-8")


def flag(ok):
    return "" if ok else ' class="low"'


def deg(v, need=45):
    return "<span>—</span>" if v is None else f"<span{flag(v >= need)}>{v:.0f}°</span>"


def preview(data):
    sibs = "".join(f'<img src="../../../assets/apps/{s}-icon-light.svg" width="60" height="60" alt="{s}">'
                   for s in SIBLINGS)
    body = []
    for d in data:
        body.append(f"""<tr id="{d['slug']}">
<th scope="row"><span class="chip" style="background:{d['tile']}"></span><b>{d['name']}</b>
<code>{d['tile']}</code><small>{d['note']}</small></th>
<td class="icons"><img src="{d['slug']}.svg" width="96" height="96" alt="{d['name']}, light">
<img src="{d['slug']}-dark.svg" width="96" height="96" alt="{d['name']}, dark">
<span class="tiny"><img src="{d['slug']}.svg" width="29" height="29" alt=""><img src="{d['slug']}.svg" width="16" height="16" alt=""></span></td>
<td class="home">{sibs}<img src="{d['slug']}.svg" width="60" height="60" alt="rook"></td>
<td class="num"><span{flag(d['paper'] >= 6)}>{d['paper']:.1f}</span></td>
<td class="num"><span{flag(d['dark'] >= 6)}>{d['dark']:.1f}</span><small>{d['night']}</small></td>
<td class="num">{deg(d['ember_hue'])}</td>
<td class="num">{deg(d['dark_ember'])}</td>
<td class="num">{deg(d['sib_gap'], 0)}<small>{d['sib']}</small></td>
<td class="num"><span{flag(d['de'] >= 0.12)}>{d['de']:.2f}</span><small>{d['de_sib']}</small></td>
</tr>""")
    page = TEMPLATE.replace("{{ROWS}}", "\n".join(body))
    (HERE / "preview.html").write_text(page, encoding="utf-8")


TEMPLATE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>rook, round 6: colour</title>
<link rel="stylesheet" href="../../../fonts/fonts.css">
<style>
:root { --paper: #FFFCF0; --paper-2: #F2F0E5; --hair: #DAD8CE; --muted: #6F6E69; --ink: #1C1B1A; --ember: #AF3029; }
* { box-sizing: border-box; }
html { background: var(--paper); color: var(--ink); }
body { margin: 0; font: 400 15px/1.5 "IBM Plex Sans", system-ui, sans-serif; }
::selection { background: var(--ember); color: var(--paper); }
header, main { max-width: 1500px; margin: 0 auto; padding: 0 32px; }
header { padding-top: 28px; padding-bottom: 20px; border-bottom: 1px solid var(--hair); }
h1 { font: 600 40px/1 "Space Grotesk", sans-serif; letter-spacing: -0.02em; margin: 0 0 10px; }
header p { margin: 0; max-width: 78ch; color: #403E3C; text-wrap: pretty; }
table { border-collapse: collapse; width: 100%; margin: 8px 0 64px; }
thead th {
  font: 500 11px/1.3 "IBM Plex Mono", monospace; color: var(--muted); text-align: left;
  padding: 16px 12px 10px; border-bottom: 1px solid var(--hair); vertical-align: bottom;
  position: sticky; top: 0; background: var(--paper);
}
tbody th, tbody td { padding: 18px 12px; border-bottom: 1px solid var(--hair); vertical-align: middle; }
tbody th { text-align: left; font-weight: 400; width: 200px; }
tbody th b { font: 600 18px/1.1 "Space Grotesk", sans-serif; letter-spacing: -0.01em; display: block; }
tbody th code, small { font: 400 11px/1.4 "IBM Plex Mono", monospace; color: var(--muted); display: block; }
tbody th small { font-family: "IBM Plex Sans", sans-serif; font-size: 12px; }
.chip { float: left; width: 14px; height: 40px; border-radius: 4px; margin: 2px 12px 0 0; }
.icons { white-space: nowrap; }
.icons img, .home img { vertical-align: middle; }
.icons > img { margin-right: 6px; }
.tiny { display: inline-flex; flex-direction: column; gap: 6px; align-items: center; vertical-align: middle; }
.home { white-space: nowrap; }
.home img { margin-right: 8px; }
.num { font: 500 15px/1.2 "IBM Plex Mono", monospace; font-variant-numeric: tabular-nums; white-space: nowrap; }
.num small { margin-top: 3px; }
.low { color: var(--ember); }
.low::after { content: " ↓"; }
</style>
</head>
<body>
<header>
<h1>rook, colour</h1>
<p>Round 5's 02 compact on ten Flexoki tiles. Light icon, dark icon, then 29 and 16 px;
the home-screen row puts it after brega, toku, fond, and ldgr. Figures are measured:
WCAG contrast as in <code>tools/contrast.py</code>, hue distances in OKLCH degrees.
Distance is ΔE in OKLab, which also counts lightness and saturation: two
colours can share a hue and still look different. Values marked ↓ miss the family
target (about 6 : 1), a 45° gap from the dot's hue, or a distance of 0.12 (a working line, not
a standard).</p>
</header>
<main>
<table>
<thead><tr>
<th>Tile</th><th>Light, dark, 29, 16 px</th><th>Beside the siblings</th>
<th>Paper glyph<br>on tile</th><th>Dark glyph<br>on night</th><th>Hue from<br>ember</th>
<th>Dark glyph hue<br>from bright ember</th><th>Hue from nearest<br>sibling</th><th>Distance from<br>nearest sibling</th>
</tr></thead>
<tbody>
{{ROWS}}
</tbody>
</table>
</main>
</body>
</html>
"""

if __name__ == "__main__":
    data = rows()
    write_svgs()
    preview(data)
    f = lambda v: "  n/a" if v is None else f"{v:5.1f}"  # noqa: E731
    for d in data:
        print(f"{d['name']:12} {d['tile']}  paper {d['paper']:4.1f}  dark {d['dark']:4.1f}  "
              f"L {d['L']:.2f} C {d['C']:.3f}  ember {f(d['ember_hue'])}  "
              f"dark-ember {f(d['dark_ember'])}  sibling {f(d['sib_gap'])} ({d['sib']})  dE {d['de']:.3f} ({d['de_sib']})")
