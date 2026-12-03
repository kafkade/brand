#!/usr/bin/env python3
"""rook, round 7: the final mark on more tiles, sibling colours allowed. No dependencies.

    python3 explorations/rook/07-colour-revisited/build.py

Writes <slug>.svg (light) and <slug>-dark.svg per candidate, and preview.html.
"""
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAPER, INK, EMBER, EMBER_DARK, NIGHT = "#FFFCF0", "#282726", "#AF3029", "#D14D41", "#1C1B1A"

# slug, name, tile, glyph on tile, dark glyph on night, note
CANDIDATES = [
    ("purple", "purple 700", "#4F3685", PAPER, "#A699D0", "the current choice"),
    ("navy", "navy (ldgr's)", "#163B66", PAPER, "#66A0C8", "shared with ldgr"),
    ("blue-700", "blue 700", "#1A4F8C", PAPER, "#66A0C8", "a brighter navy, next to ldgr's"),
    ("blue-600", "blue 600", "#205EA6", PAPER, "#66A0C8", "brighter still"),
    ("teal", "deep teal (toku's)", "#1C6C66", PAPER, "#3AA99F", "shared with toku"),
    ("olive", "deep olive (fond's)", "#536907", PAPER, "#879A39", "shared with fond"),
    ("yellow", "signal yellow (brega's)", "#D0A215", INK, "#D0A215", "shared with brega; ink glyph"),
    ("orange", "deep orange", "#9D4310", PAPER, "#EC8B49", "warm, energetic"),
    ("rust", "rust", "#71320D", PAPER, "#EC8B49", "deeper orange"),
    ("magenta", "magenta 700", "#87285E", PAPER, "#E47DA8", "plum"),
    ("ink", "ink", "#282726", PAPER, "#CECDC3", "black tile; kafkade's own ground"),
    ("paper", "paper", "#FFFCF0", INK, PAPER, "white tile; ink glyph"),
]
SIBLINGS = ["brega", "toku", "fond", "ldgr"]


def luminance(h):
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
    r, g, b = (c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in (r, g, b))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    hi, lo = sorted((luminance(a), luminance(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def squircle(size=1024, n=5.0, steps=240):
    r = size / 2
    pts = []
    for i in range(steps):
        t = 2 * math.pi * i / steps
        c, s = math.cos(t), math.sin(t)
        pts.append(f"{r + r * math.copysign(abs(c) ** (2 / n), c):.1f},{r + r * math.copysign(abs(s) ** (2 / n), s):.1f}")
    return "M" + " L".join(pts) + " Z"


def circle_path(cx, cy, r):
    return (f"M{cx - r:.1f} {cy:.1f} A{r} {r} 0 1 0 {cx + r:.1f} {cy:.1f} "
            f"A{r} {r} 0 1 0 {cx - r:.1f} {cy:.1f} Z")


# The final mark, as in kafkade/rook brand/build.py.
TILE = squircle()
SW, DOT, INSET, RING_W, GAP = 96, 100, 20, 36, 56
R = DOT + INSET + RING_W
CX = 512 + (R + GAP + SW + R) / 2 - R
BX = CX - R - GAP - SW / 2
YT, YB = 512 - R - GAP / 2, 512 + R + GAP / 2
BY0, BY1 = YT - R + SW / 2, YB + R - SW / 2
h = SW / 2
BAR = (f"M{BX - h:.1f} {BY0:.1f} A{h} {h} 0 0 1 {BX + h:.1f} {BY0:.1f} V{BY1:.1f} "
       f"A{h} {h} 0 0 1 {BX - h:.1f} {BY1:.1f} Z")
RING = " ".join(circle_path(CX, y, r) for y in (YT, YB) for r in (R, R - RING_W))
DOT_PATH = circle_path(CX, YB, DOT)


def icon(tile, ink, dot, edge=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024"><path d="{TILE}" fill="{tile}"{edge}/>'
            f'<g fill="{ink}"><path d="{BAR}"/><path d="{RING}" fill-rule="evenodd"/></g>'
            f'<path d="{DOT_PATH}" fill="{dot}"/></svg>\n')


def main():
    rows = []
    for slug, name, tile, glyph, night, note in CANDIDATES:
        edge = ' stroke="#DAD8CE" stroke-width="6"' if tile == PAPER else ""
        (HERE / f"{slug}.svg").write_text(icon(tile, glyph, EMBER, edge), encoding="utf-8")
        (HERE / f"{slug}-dark.svg").write_text(icon(NIGHT, night, EMBER_DARK), encoding="utf-8")
        g, d = contrast(glyph, tile), contrast(night, NIGHT)
        sibs = "".join(f'<img src="../../../assets/apps/{s}-icon-light.svg" width="60" height="60" alt="{s}">' for s in SIBLINGS)
        rows.append(f"""<tr><th scope="row"><span class="chip" style="background:{tile}"></span><b>{name}</b><code>{tile}</code><small>{note}</small></th>
<td class="icons"><img src="{slug}.svg" width="112" height="112" alt="{name}, light"><img src="{slug}-dark.svg" width="112" height="112" alt="{name}, dark"><span class="tiny"><img src="{slug}.svg" width="29" height="29" alt=""><img src="{slug}.svg" width="16" height="16" alt=""></span></td>
<td class="home">{sibs}<img src="{slug}.svg" width="60" height="60" alt="rook"></td>
<td class="num"><span{'' if g >= 6 else ' class="low"'}>{g:.1f}</span></td><td class="num"><span{'' if d >= 6 else ' class="low"'}>{d:.1f}</span></td></tr>""")
    (HERE / "preview.html").write_text(PAGE.replace("{{ROWS}}", "\n".join(rows)), encoding="utf-8")


PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>rook, round 7: colour revisited</title>
<link rel="stylesheet" href="../../../fonts/fonts.css">
<style>
:root { --paper: #FFFCF0; --hair: #DAD8CE; --muted: #6F6E69; --ink: #1C1B1A; --ember: #AF3029; }
* { box-sizing: border-box; }
html { background: var(--paper); color: var(--ink); }
body { margin: 0; font: 400 15px/1.5 "IBM Plex Sans", system-ui, sans-serif; }
::selection { background: var(--ember); color: var(--paper); }
header, main { max-width: 1400px; margin: 0 auto; padding: 0 32px; }
header { padding-top: 28px; padding-bottom: 20px; border-bottom: 1px solid var(--hair); }
h1 { font: 600 40px/1 "Space Grotesk", sans-serif; letter-spacing: -0.02em; margin: 0 0 10px; }
header p { margin: 0; max-width: 78ch; color: #403E3C; text-wrap: pretty; }
table { border-collapse: collapse; width: 100%; margin: 8px 0 64px; }
thead th { font: 500 11px/1.3 "IBM Plex Mono", monospace; color: var(--muted); text-align: left; padding: 16px 12px 10px; border-bottom: 1px solid var(--hair); vertical-align: bottom; }
tbody th, tbody td { padding: 16px 12px; border-bottom: 1px solid var(--hair); vertical-align: middle; }
tbody th { text-align: left; font-weight: 400; width: 210px; }
tbody th b { font: 600 17px/1.15 "Space Grotesk", sans-serif; display: block; }
tbody th code, small { font: 400 11px/1.4 "IBM Plex Mono", monospace; color: var(--muted); display: block; }
tbody th small { font-family: "IBM Plex Sans", sans-serif; font-size: 12px; }
.chip { float: left; width: 14px; height: 40px; border-radius: 4px; margin: 2px 12px 0 0; box-shadow: inset 0 0 0 1px rgb(28 27 26 / .12); }
.icons, .home { white-space: nowrap; }
.icons img, .home img { vertical-align: middle; margin-right: 8px; }
.tiny { display: inline-flex; flex-direction: column; gap: 6px; align-items: center; vertical-align: middle; }
.num { font: 500 15px/1.2 "IBM Plex Mono", monospace; font-variant-numeric: tabular-nums; }
.low { color: var(--ember); }
.low::after { content: " ↓"; }
</style>
</head>
<body>
<header>
<h1>rook, colour revisited</h1>
<p>The final mark on twelve tiles; sibling colours are allowed this round. Light icon,
dark icon, 29 and 16 px, then the home-screen row after brega, toku, fond, and ldgr.
Contrast is WCAG, as in <code>tools/contrast.py</code>; ↓ misses about 6 : 1.</p>
</header>
<main>
<table>
<thead><tr><th>Tile</th><th>Light, dark, 29, 16 px</th><th>Beside the siblings</th><th>Glyph<br>on tile</th><th>Dark glyph<br>on night</th></tr></thead>
<tbody>
{{ROWS}}
</tbody>
</table>
</main>
</body>
</html>
"""

if __name__ == "__main__":
    main()
