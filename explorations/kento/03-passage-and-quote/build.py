#!/usr/bin/env python3
"""kento, round 3: passage and quote, refined and the contact sheet. No dependencies.

    python3 explorations/kento/03-passage-and-quote/build.py

Writes NN-name.svg (paper glyph on rust #71320D) and preview.html next to this file.
The preview recolours every concept through CSS variables, so the SVG files stay the
exact drawings and the colour study needs no extra files. Harness adapted from rook's
round 1; each glyph is centred on its bounding box automatically.
"""
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent

PAPER, EMBER, EMBER_DARK, NIGHT = "#FFFCF0", "#AF3029", "#D14D41", "#1C1B1A"
TILE_COLOUR = "#71320D"  # rust; the owner ruled out purple, deep purple, and magenta

SW = 96      # family stroke
H = SW / 2
DOT = 102    # family dot radius
SEAT = 150   # paper seat around the dot: ember is under 2.5 : 1 on every candidate tile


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


# A glyph is a list of parts; each part is (svg, bbox). Role tokens (@g glyph, @d seat,
# @e ember) are resolved per output. glyph() centres the parts on the 1024 grid.
def line(*pts, cap="square"):
    """Polyline with the family stroke. Square caps: kentō are carved, typographic marks."""
    d = "M" + " L".join(f"{x:g},{y:g}" for x, y in pts)
    join = "miter" if cap == "square" else "round"
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    return (f'<path d="{d}" fill="none" stroke="@g" stroke-width="{SW}" '
            f'stroke-linecap="{cap}" stroke-linejoin="{join}"/>',
            (min(xs) - H, min(ys) - H, max(xs) + H, max(ys) + H))


def arc(cx, cy, r, a0, a1, cap="round"):
    """Clockwise arc from angle a0 to a1 (degrees), stroked."""
    p0, p1 = polar(cx, cy, r, a0), polar(cx, cy, r, a1)
    large = 1 if (a1 - a0) % 360 > 180 else 0
    pts = [polar(cx, cy, r, a0 + (a1 - a0) * i / 64) for i in range(65)]
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    return (f'<path d="M{p0[0]:g},{p0[1]:g} A{r:g},{r:g} 0 {large} 1 {p1[0]:g},{p1[1]:g}" '
            f'fill="none" stroke="@g" stroke-width="{SW}" stroke-linecap="{cap}"/>',
            (min(xs) - H, min(ys) - H, max(xs) + H, max(ys) + H))


def rect(x, y, w, h, rx=0):
    return (f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{rx:g}" fill="@g"/>',
            (x, y, x + w, y + h))


def dot(cx, cy, seat=SEAT, r=DOT):
    return (f'<circle cx="{cx:g}" cy="{cy:g}" r="{seat:g}" fill="@d"/>'
            f'<circle cx="{cx:g}" cy="{cy:g}" r="{r:g}" fill="@e"/>',
            (cx - seat, cy - seat, cx + seat, cy + seat))


def bare_dot(cx, cy, r=DOT):
    """Ember straight on a paper shape (no seat needed)."""
    return (f'<circle cx="{cx:g}" cy="{cy:g}" r="{r:g}" fill="@e"/>', (cx - r, cy - r, cx + r, cy + r))


def polar(cx, cy, r, deg):
    a = math.radians(deg)
    return round(cx + r * math.cos(a), 1), round(cy + r * math.sin(a), 1)


def glyph(*parts):
    x0 = min(p[1][0] for p in parts); y0 = min(p[1][1] for p in parts)
    x1 = max(p[1][2] for p in parts); y1 = max(p[1][3] for p in parts)
    dx, dy = 512 - (x0 + x1) / 2, 512 - (y0 + y1) / 2
    assert x1 - x0 <= 680 and y1 - y0 <= 680, (x1 - x0, y1 - y0)
    return f'<g transform="translate({dx:g} {dy:g})">' + "".join(p[0] for p in parts) + "</g>"


GAP = 44  # clear space between a seat and a stroke

# kagi: the L-shaped corner mark, carved at the bottom right of the block (┘).
def kagi(cx, cy, arm):
    return line((cx, cy - arm), (cx, cy), (cx - arm, cy))


def in_corner(cx, cy):
    """Dot seated in the inside of a ┘ whose corner centre line is at (cx, cy)."""
    o = H + GAP + SEAT
    return dot(cx - o, cy - o)



def path(d, bbox, cap="round"):
    return (f'<path d="{d}" fill="none" stroke="@g" stroke-width="{SW}" '
            f'stroke-linecap="{cap}" stroke-linejoin="round"/>', bbox)


def disc(cx, cy, r):
    return (f'<circle cx="{cx:g}" cy="{cy:g}" r="{r:g}" fill="@g"/>', (cx - r, cy - r, cx + r, cy + r))


def tail(cx, cy, r):
    """The tail of a closing quotation mark, hanging from a ball of radius r."""
    x0 = cx + r - H
    d = f"M{x0:g},{cy:g} C{x0:g},{cy + 170:g} {cx - 10:g},{cy + 250:g} {cx - 110:g},{cy + 290:g}"
    return path(d, (cx - 110 - H, cy - H, x0 + H, cy + 290 + H))


def quad_bbox(p0, c, p1):
    ts = [i / 64 for i in range(65)]
    pts = [((1-t)**2*p0[0] + 2*(1-t)*t*c[0] + t*t*p1[0], (1-t)**2*p0[1] + 2*(1-t)*t*c[1] + t*t*p1[1]) for t in ts]
    return min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)


def eye(x0, x1, cy, ctl):
    top = quad_bbox((x0, cy), ((x0 + x1) / 2, cy - ctl), (x1, cy))
    m = (x0 + x1) / 2
    d = f"M{x0:g},{cy:g} Q{m:g},{cy - ctl:g} {x1:g},{cy:g} Q{m:g},{cy + ctl:g} {x0:g},{cy:g} Z"
    h = cy - top[1]
    return path(d, (x0 - H, cy - h - H, x1 + H, cy + h + H))


def drop(cx, cy, r):
    """An ink drop: a circle drawn up to a point."""
    tip = cy - r * 2.1
    a = polar(cx, cy, r, 200); b = polar(cx, cy, r, 340)
    d = (f"M{cx:g},{tip:g} L{b[0]:g},{b[1]:g} A{r:g},{r:g} 0 1 1 {a[0]:g},{a[1]:g} Z")
    return path(d, (cx - r - H, tip - H, cx + r + H, cy + r + H))


INSET, RING_W = 20, 36          # as toku and rook: a cut-out, then a ring in the glyph colour
RING = DOT + INSET + RING_W     # 158 with DOT 102


def ring_dot(cx, cy):
    """The ember dot set into the glyph: a ring in the glyph colour, a cut-out showing the tile."""
    ring = (f'<path d="M{cx - RING:g},{cy:g} a{RING},{RING} 0 1 0 {2 * RING},0 a{RING},{RING} 0 1 0 {-2 * RING},0 '
            f'M{cx - RING + RING_W:g},{cy:g} a{RING - RING_W},{RING - RING_W} 0 1 0 {2 * (RING - RING_W)},0 '
            f'a{RING - RING_W},{RING - RING_W} 0 1 0 {-2 * (RING - RING_W)},0 Z" fill="@g" fill-rule="evenodd"/>')
    return (ring + f'<circle cx="{cx:g}" cy="{cy:g}" r="{DOT}" fill="@e"/>',
            (cx - RING, cy - RING, cx + RING, cy + RING))


_MASKS = [0]


def ring_tail(cx, cy):
    """A quotation-mark tail that grows from the ring's outer edge: masked so it never enters
    the cut-out or covers the dot."""
    _MASKS[0] += 1
    mid = f"k{_MASKS[0]}"
    inner = RING - RING_W
    svg, bbox = tail(cx, cy, RING)
    mask = (f'<mask id="{mid}" maskUnits="userSpaceOnUse" x="0" y="0" width="1024" height="1024">'
            f'<rect x="-512" y="-512" width="2048" height="2048" fill="#fff"/>'
            f'<circle cx="{cx:g}" cy="{cy:g}" r="{inner:g}" fill="#000"/></mask>')
    return (mask + svg.replace("<path ", f'<path mask="url(#{mid})" ', 1), bbox)


def bracket(top, bottom, x, arm, cap="square"):
    return line((x + arm, top), (x, top), (x, bottom), (x + arm, bottom), cap=cap)


def rotated(svg):
    return f'<g transform="rotate(180 512 512)">{svg}</g>'

# (slug, family, idea, risk, svg)
CONCEPTS = [
    ("passage", "passage", "Round 2's 01 with the dot set into the glyph: a margin bracket and "
     "the passage it keeps.",
     "Reads as a code bracket.",
     glyph(bracket(250, 774, 300, 150), ring_dot(612, 512))),
    ("passage-round", "passage", "The same mark drawn with round caps and joins: softer, closer "
     "to a pen stroke than a typeset bracket.",
     "Softer forms can read as a C or a U on its side.",
     glyph(bracket(250, 774, 300, 150, cap="round"), ring_dot(612, 512))),
    ("passage-held", "passage", "The bracket's arms reach over the dot, holding it: the passage "
     "is in hand.",
     "Tighter; at 16 px the arms may touch the ring.",
     glyph(bracket(512 - RING - 44 - H, 512 + RING + 44 + H, 300, 330), ring_dot(612, 512))),
    ("passage-tall", "passage", "A tall margin mark with short arms, as a reader actually draws "
     "it, the dot beside the middle of the passage.",
     "A tall bracket alone can read as an I-beam or a rule.",
     glyph(bracket(230, 794, 330, 80), ring_dot(560, 512))),
    ("quote", "quote", "A closing quotation mark (99) whose second ball is the dot, set into "
     "its ring: both balls now the same size.",
     "Quotation marks are common in quote apps.",
     glyph(disc(330, 420, RING), tail(330, 420, RING), ring_dot(694, 420), ring_tail(694, 420))),
    ("quote-open", "quote", "An opening quotation mark (66): the start of the passage you keep. "
     "The dot is the second ball.",
     "Opening quotes read more like a speech bubble than a saved passage.",
     rotated(glyph(ring_dot(330, 420), ring_tail(330, 420), disc(694, 420, RING), tail(694, 420, RING)))),
    ("quote-single", "quote", "One quotation mark: the ball is the dot, the tail is the passage "
     "that follows it. One shape and the dot.",
     "Alone it can read as a comma or an apostrophe.",
     glyph(ring_dot(512, 420), ring_tail(512, 420))),
]


def resolve_file(body):
    return (body.replace('stroke="@g"', f'stroke="{PAPER}"').replace('fill="@g"', f'fill="{PAPER}"')
            .replace('fill="@d"', f'fill="{PAPER}"').replace('fill="@e"', f'fill="{EMBER}"'))


def resolve_css(body):
    return (body.replace('stroke="@g"', 'class="sg"').replace('fill="@g"', 'class="fg"')
            .replace('fill="@d"', 'class="fd"').replace('fill="@e"', 'class="fe"'))


def write_svgs():
    for i, (slug, _family, _idea, _risk, body) in enumerate(CONCEPTS, 1):
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024">'
               f'<path d="{TILE}" fill="{TILE_COLOUR}"/>{resolve_file(body)}</svg>\n')
        (HERE / f"{i:02d}-{slug}.svg").write_text(svg, encoding="utf-8")


# name, tile, light glyph on night (dark appearance), note. Paper-on-tile contrast from
# tools/contrast.py: purple 7.6, deep purple 9.3, magenta 6.5, deep orange 6.3.
# name, tile, dark glyph, note, light glyph, seat, dot. Orange is the only Flexoki hue no
# sibling uses; sumi and paper are neutral tiles, which the app system would have to allow.
COLOURS = [
    ("rust", "#71320D", "#EC8B49", "orange-850 · paper glyph 9.4 : 1 · ember in a paper ring", "#FFFCF0", "#FFFCF0", "#AF3029"),
    ("sumi", "#282726", "#B7B5AC", "ink tile (neutral) · paper glyph 14.5 : 1 · bright ember 3.4 : 1", "#FFFCF0", "#282726", "#D14D41"),
]
SIBLINGS = ["brega", "toku", "fond", "ldgr", "rook"]


def preview():
    symbols = "".join(
        f'<symbol id="c{i:02d}" viewBox="0 0 1024 1024"><path class="ft" d="{TILE}"/>'
        f"{resolve_css(body)}</symbol>"
        for i, (*_, body) in enumerate(CONCEPTS, 1))

    def use(i, px):
        return (f'<svg class="icon" width="{px}" height="{px}" aria-hidden="true">'
                f'<use href="#c{i:02d}"/></svg>')

    swatches = "".join(
        f'<label class="swatch"><input type="radio" name="colour" value="{tile}" '
        f'data-night="{light}" data-name="{name}" data-note="{note}" data-glyph="{g}" data-seat="{s}" '
        f'data-dot="{d}"{" checked" if n == 0 else ""}>'
        f'<span class="chip" style="background:{tile};outline:1px solid #DAD8CE"></span>{name}</label>'
        for n, (name, tile, light, note, g, s, d) in enumerate(COLOURS))

    sibs = "".join(f'<img src="../../../assets/apps/{s}-icon-light.svg" width="60" height="60" alt="{s}">'
                   for s in SIBLINGS)
    items = []
    for i, (slug, family, idea, risk, _body) in enumerate(CONCEPTS, 1):
        items.append(
            f'<li class="concept" id="{i:02d}-{slug}">'
            f'<div class="hero">{use(i, 180)}</div>'
            f'<div class="text"><h2><span class="num">{i:02d}</span>{slug}</h2>'
            f'<p class="family">{family}</p><p class="idea">{idea}</p>'
            f'<p class="risk"><span>Risk</span>{risk}</p></div>'
            f'<div class="sizes" aria-label="{slug} at 60, 29 and 16 px">'
            f'<figure>{use(i, 60)}<figcaption>60</figcaption></figure>'
            f'<figure>{use(i, 29)}<figcaption>29</figcaption></figure>'
            f'<figure>{use(i, 16)}<figcaption>16</figcaption></figure></div>'
            f'<div class="family-row" aria-label="{slug} beside the siblings">{sibs}{use(i, 60)}</div>'
            "</li>")

    overview = "".join(
        f'<div class="ov-row"><span class="ov-size">{px}</span>'
        + "".join(f'<a href="#{i:02d}-{slug}" title="{i:02d} {slug}">{use(i, px)}</a>'
                  for i, (slug, *_r) in enumerate(CONCEPTS, 1))
        + "</div>"
        for px in (60, 29, 16))
    page = (TEMPLATE.replace("{{OVERVIEW}}", overview).replace("{{SYMBOLS}}", symbols).replace("{{SWATCHES}}", swatches)
            .replace("{{ITEMS}}", "\n".join(items)).replace("{{COUNT}}", str(len(CONCEPTS)))
            .replace("{{PAPER}}", PAPER).replace("{{EMBER}}", EMBER)
            .replace("{{EMBER_DARK}}", EMBER_DARK).replace("{{NIGHT}}", NIGHT))
    (HERE / "preview.html").write_text(page, encoding="utf-8")


TEMPLATE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>kento, round 3: passage and quote</title>
<link rel="stylesheet" href="../../../fonts/fonts.css">
<style>
:root {
  --paper: {{PAPER}}; --paper-2: #F2F0E5; --hair: #DAD8CE; --muted: #6F6E69;
  --ink: #1C1B1A; --ink-2: #403E3C; --ember: {{EMBER}};
  --colour: #71320D; --night-glyph: #EC8B49; --lg: var(--paper); --ls: var(--paper); --ld: var(--ember);
  --tile: var(--colour); --glyph: var(--lg); --seat: var(--ls); --dot: var(--ld);
}
:root[data-appearance="tinted"] {
  --tile: #2B2A29; --glyph: #D6D4CC; --seat: #2B2A29; --dot: #D6D4CC;
}
:root[data-appearance="tinted"] .fg, :root[data-appearance="tinted"] .sg { opacity: .82; }
:root[data-appearance="tinted"] .fe { filter: brightness(1.12); }
:root[data-appearance="dark"] {
  --tile: {{NIGHT}}; --glyph: var(--night-glyph); --seat: {{NIGHT}}; --dot: {{EMBER_DARK}};
}
* { box-sizing: border-box; }
html { background: var(--paper); color: var(--ink); }
body { margin: 0; font: 400 16px/1.55 "IBM Plex Sans", system-ui, sans-serif; }
::selection { background: var(--ember); color: var(--paper); }
:focus-visible { outline: 2px solid var(--ember); outline-offset: 3px; }
code { font: 400 0.9em "IBM Plex Mono", monospace; }
.ft { fill: var(--tile); stroke: var(--edge, none); stroke-width: 10; }
.fg { fill: var(--glyph); }
.sg { stroke: var(--glyph); }
.fd { fill: var(--seat); }
.fe { fill: var(--dot); }
.icon { display: block; }
.icon * { transition: fill .35s cubic-bezier(.16,1,.3,1), stroke .35s cubic-bezier(.16,1,.3,1); }

.masthead {
  position: sticky; top: 0; z-index: 2; border-bottom: 1px solid var(--hair);
  background: color-mix(in srgb, var(--paper) 92%, transparent); backdrop-filter: blur(10px);
}
.masthead-inner {
  max-width: 1180px; margin: 0 auto; padding: 22px 32px 20px;
  display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 520px); gap: 10px 48px; align-items: end;
}
h1 {
  font: 600 clamp(30px, 4vw, 46px)/1 "Space Grotesk", sans-serif; letter-spacing: -0.02em;
  margin: 0; display: flex; align-items: baseline; gap: 0.3em;
}
h1 .mark {
  width: 0.34em; height: 0.34em; border-radius: 50%; background: var(--ember); display: inline-block;
  margin-left: -0.18em;
}
h1 small { font: 500 13px/1 "IBM Plex Mono", monospace; color: var(--muted); letter-spacing: 0; margin-left: 0.4em; }
.lede { grid-column: 1; margin: 0; max-width: 64ch; color: var(--ink-2); font-size: 15px; text-wrap: pretty; }
.controls { grid-row: 1 / span 2; grid-column: 2; display: grid; gap: 8px; justify-items: end; }
fieldset { border: 0; margin: 0; padding: 0; display: flex; gap: 6px; flex-wrap: wrap; justify-content: end; }
legend { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); }
.swatch, .mode {
  position: relative; display: inline-flex; gap: 8px; align-items: center;
  padding: 6px 12px 6px 7px; border: 1px solid var(--hair); border-radius: 999px;
  cursor: pointer; font-size: 13px; line-height: 1.2; background: var(--paper);
  transition: border-color .2s cubic-bezier(.16,1,.3,1), background-color .2s cubic-bezier(.16,1,.3,1);
}
.mode { padding: 6px 14px; }
.swatch:hover, .mode:hover { border-color: var(--muted); }
.swatch input, .mode input { position: absolute; opacity: 0; inset: 0; margin: 0; cursor: pointer; }
.swatch:has(input:checked), .mode:has(input:checked) { border-color: var(--ink); background: var(--paper-2); }
.swatch:has(input:focus-visible), .mode:has(input:focus-visible) { outline: 2px solid var(--ember); outline-offset: 2px; }
.chip { width: 16px; height: 16px; border-radius: 5px; }
.now { font: 400 12px/1.4 "IBM Plex Mono", monospace; color: var(--muted); margin: 2px 0 0; text-align: right; }

main { max-width: 1180px; margin: 0 auto; padding: 0 32px 96px; }
.concepts { list-style: none; margin: 0; padding: 0; }
.concept {
  display: grid; grid-template-columns: 180px minmax(0, 1fr) auto; gap: 20px 40px;
  padding: 40px 0 36px; border-bottom: 1px solid var(--hair); align-items: start;
  scroll-margin-top: calc(var(--head, 0px) + 12px);
}
.hero { grid-row: span 2; }
.hero .icon { filter: drop-shadow(0 10px 18px rgb(28 27 26 / 0.16)); }
.text h2 { font: 600 28px/1.05 "Space Grotesk", sans-serif; letter-spacing: -0.02em; margin: 4px 0 6px; }
.num { font: 500 13px/1 "IBM Plex Mono", monospace; color: var(--muted); letter-spacing: 0; margin-right: 10px; vertical-align: 0.4em; }
.family { margin: 0 0 14px; font: 500 12px/1 "IBM Plex Mono", monospace; color: var(--muted); }
.idea { margin: 0 0 8px; max-width: 54ch; text-wrap: pretty; }
.risk { margin: 0; max-width: 54ch; color: var(--ink-2); font-size: 14px; }
.risk span {
  font: 500 11px/1 "IBM Plex Mono", monospace; text-transform: uppercase; letter-spacing: .06em;
  color: var(--ember); margin-right: 8px;
}
.sizes { display: flex; gap: 22px; align-items: end; padding-top: 6px; }
figure { margin: 0; display: grid; justify-items: center; gap: 6px; }
figcaption { font: 400 11px/1 "IBM Plex Mono", monospace; color: var(--muted); }
.family-row {
  grid-column: 2 / span 2; display: flex; gap: 14px; align-items: center; padding: 14px 16px;
  background: var(--paper-2); border-radius: 14px; width: max-content; max-width: 100%;
}
.family-row img { display: block; }
.overview {
  display: grid; gap: 14px; padding: 32px 0 28px; border-bottom: 1px solid var(--hair);
  grid-template-columns: minmax(0, 1fr); overflow-x: auto;
}
.ov-row { display: grid; grid-template-columns: 28px repeat({{COUNT}}, 60px); gap: 16px; align-items: center; justify-items: center; width: max-content; }
.ov-row a { display: grid; place-items: center; border-radius: 22%; }
.ov-size { justify-self: start; font: 400 11px/1 "IBM Plex Mono", monospace; color: var(--muted); }
.foot { margin-top: 40px; color: var(--muted); font-size: 14px; max-width: 72ch; }

@media (max-width: 1100px) { .masthead { position: static; } }
@media (max-width: 860px) {
  .masthead-inner { grid-template-columns: 1fr; padding: 20px; }
  .controls { grid-row: auto; grid-column: 1; justify-items: start; }
  fieldset { justify-content: start; }
  .now { text-align: left; }
  main { padding: 0 20px 64px; }
  .concept { grid-template-columns: 120px minmax(0, 1fr); gap: 16px 20px; }
  .hero .icon { width: 120px; height: 120px; }
  .sizes, .family-row { grid-column: 1 / -1; }
  .family-row { overflow-x: auto; min-width: 0; width: auto; }
  .text { min-width: 0; }
}
@media (prefers-reduced-motion: reduce) { * { transition: none !important; } }
</style>
</head>
<body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>{{SYMBOLS}}</defs></svg>
<header class="masthead"><div class="masthead-inner">
  <h1><span>kento</span><span class="mark" aria-hidden="true"></span><small>round 3 · {{COUNT}} refinements</small></h1>
  <p class="lede">A private reading system; kentō are the printer's registration marks that make
  every pass line up. Round 3 refines the two marks the owner chose, in the two chosen
  colours. The dot is set into the glyph with a 20-unit cut-out and a 36-unit ring, as in toku
  and rook, so the same shapes hold in light, dark, and tinted. Change the tile colour or switch to the dark appearance to
  recolour them all.</p>
  <div class="controls">
    <fieldset><legend>Tile colour</legend>{{SWATCHES}}</fieldset>
    <fieldset><legend>Appearance</legend>
      <label class="mode"><input type="radio" name="appearance" value="light" checked>Light</label>
      <label class="mode"><input type="radio" name="appearance" value="dark">Dark</label>
      <label class="mode"><input type="radio" name="appearance" value="tinted">Tinted</label>
    </fieldset>
    <p class="now" aria-live="polite"></p>
  </div>
</div></header>
<main>
<section class="overview" aria-label="All concepts at 60, 29 and 16 px">{{OVERVIEW}}</section>
<ol class="concepts">
{{ITEMS}}
</ol>
<p class="foot">Generated by <code>build.py</code> in this folder. The SVG files are the rust
drawings; this page recolours the same shapes. Siblings are shown in their light appearance.</p>
</main>
<script>
const root = document.documentElement, now = document.querySelector(".now");
function apply() {
  const c = document.querySelector('input[name="colour"]:checked').dataset;
  const value = document.querySelector('input[name="colour"]:checked').value;
  const mode = document.querySelector('input[name="appearance"]:checked').value;
  const dark = mode === "dark";
  root.style.setProperty("--colour", value);
  root.style.setProperty("--night-glyph", c.night);
  root.style.setProperty("--lg", c.glyph);
  root.style.setProperty("--ls", c.seat);
  root.style.setProperty("--ld", c.dot);
  root.style.setProperty("--edge", !dark && value === "#FFFCF0" ? "#CECDC3" : "none");
  root.dataset.appearance = mode;
  now.textContent = dark ? `dark: ${c.night} on night, bright ember`
    : mode === "tinted" ? "tinted: drawn by the system from luminance; the dot stays brightest"
    : `${c.name} ${value}: ${c.note}`;
}
document.querySelectorAll("input").forEach((i) => i.addEventListener("change", apply));
// ?colour=9D4310&mode=dark selects a swatch and appearance, for sharing a view.
const q = new URLSearchParams(location.search);
const pick = (name, value) => {
  for (const el of document.querySelectorAll(`input[name="${name}"]`)) if (el.value === value) el.checked = true;
};
pick("colour", "#" + (q.get("colour") || "").replace(/^#/, "").toUpperCase());
pick("appearance", (q.get("mode") || "").toLowerCase());
// Overview links land below the sticky header, whatever its height.
const head = document.querySelector(".masthead");
const setHead = () => root.style.setProperty(
  "--head", getComputedStyle(head).position === "sticky" ? head.offsetHeight + "px" : "0px");
setHead();
new ResizeObserver(setHead).observe(head);
apply();
try {
  if (location.hash) document.getElementById(decodeURIComponent(location.hash.slice(1)))?.scrollIntoView();
} catch { /* a malformed fragment just doesn't scroll */ }
</script>
</body>
</html>
"""

if __name__ == "__main__":
    write_svgs()
    preview()
