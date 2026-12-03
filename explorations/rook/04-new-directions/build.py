#!/usr/bin/env python3
"""rook, round 4: new directions, and the contact sheet. No dependencies.

    python3 explorations/rook/04-new-directions/build.py

Writes NN-name.svg (paper glyph on purple #5E409D) and preview.html next to this file.
The preview recolours every concept through CSS variables, so the SVG files stay the
exact drawings and the colour study needs no extra files.
"""
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent

PAPER, EMBER, EMBER_DARK, NIGHT = "#FFFCF0", "#AF3029", "#D14D41", "#1C1B1A"
TILE_COLOUR = "#5E409D"  # purple, the user's first choice; the preview tries the rest

SW = 96      # family stroke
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


# Glyph parts use role tokens (@g glyph, @d seat, @e ember) resolved per output.
def stroke(d):
    return (f'<path d="{d}" fill="none" stroke="@g" stroke-width="{SW}" '
            'stroke-linecap="round" stroke-linejoin="round"/>')


def ring(cx, cy, r, w):
    return f'<circle cx="{cx:g}" cy="{cy:g}" r="{r:g}" fill="none" stroke="@g" stroke-width="{w:g}"/>'


def disc(cx, cy, r):
    return f'<circle cx="{cx:g}" cy="{cy:g}" r="{r:g}" fill="@g"/>'


def dot(cx, cy, seat=SEAT, r=DOT):
    return (f'<circle cx="{cx:g}" cy="{cy:g}" r="{seat:g}" fill="@d"/>'
            f'<circle cx="{cx:g}" cy="{cy:g}" r="{r:g}" fill="@e"/>')


def at(dx, dy, *parts):
    return f'<g transform="translate({dx:g} {dy:g})">' + "".join(parts) + "</g>"


def polar(cx, cy, r, deg):
    a = math.radians(deg)
    return round(cx + r * math.cos(a), 1), round(cy + r * math.sin(a), 1)


def knock(cx, cy, r):
    """A tile-coloured disc that cuts a gap round the dot where it overlaps a shape."""
    return f'<circle cx="{cx:g}" cy="{cy:g}" r="{r:g}" fill="@t"/>'


def solid(d, soften=0):
    """A filled paper shape; `soften` rounds its corners by stroking it in the same paper."""
    edge = (f' stroke="@g" stroke-width="{soften:g}" stroke-linejoin="round"' if soften else "")
    return f'<path d="{d}" fill="@g"{edge}/>'


def cut(d, w):
    """A tile-coloured line cut through a paper shape."""
    return (f'<path d="{d}" fill="none" stroke="@t" stroke-width="{w:g}" '
            'stroke-linecap="round" stroke-linejoin="round"/>')


def rrect(x0, y0, x1, y1, r):
    return (f"M{x0 + r:g},{y0:g} H{x1 - r:g} A{r:g},{r:g} 0 0 1 {x1:g},{y0 + r:g} "
            f"V{y1 - r:g} A{r:g},{r:g} 0 0 1 {x1 - r:g},{y1:g} H{x0 + r:g} "
            f"A{r:g},{r:g} 0 0 1 {x0:g},{y1 - r:g} V{y0 + r:g} A{r:g},{r:g} 0 0 1 {x0 + r:g},{y0:g} Z")


# A dot set into a paper shape: no seat is visible in light (paper on paper); in the
# dark appearance the seat becomes a cut-out ring, as the family rule asks.
def inset(cx, cy, seat=124):
    return dot(cx, cy, seat=seat)


_pb = polar(512, 232, 400, 90 - 18)   # pendulum bob, swung 18 degrees right

# (slug, family, idea, risk, svg)
CONCEPTS = [
    ("metronome", "rookie", "Practice: the dot is the metronome's weight, set on its "
     "arm. Rhythm, repetition, keeping time between sets.",
     "A pyramid or a warning sign if the arm is lost.",
     solid("M412,232 H612 L732,812 H292 Z", 60) + cut("M512,742 L612,292", 40) + inset(566, 500)),
    ("tally-stick", "mechanism", "The oldest training log: notches cut in a stick, the "
     "dot as the latest.",
     "A thermometer or a battery.",
     solid(rrect(382, 192, 642, 832, 130)) + cut("M372,566 H512 M372,696 H512", 40) + inset(512, 322)),
    ("plumb", "mechanism", "A weight hanging true from a beam: the dot is the weight. "
     "Honest records, no judgement.",
     "A ceiling lamp or a pin.",
     at(0, 35, stroke("M352,212 H672"), stroke("M512,212 V520"), dot(512, 640))),
    ("pendulum", "mechanism", "The beat of repetitions: the dot as a pendulum's bob, "
     "mid-swing.",
     "A joystick or a lever.",
     at(-107, 45, disc(512, 232, 60), stroke(f"M512,232 L{_pb[0]:g},{_pb[1]:g}"), dot(*_pb))),
    ("weight-stack", "mechanism", "A machine's weight stack: the dot is the pin you set "
     "at your weight.",
     "A database, a server rack, or a menu.",
     solid(rrect(332, 232, 692, 792, 48)) + cut("M312,412 H712 M312,612 H712", 28) + inset(512, 512, 118)),
    ("bookmark", "mechanism", "Where you left off: an unfinished workout resumes, "
     "the dot marks it.",
     "The save icon; close to toku's territory.",
     solid("M402,212 H622 Q662,212 662,252 V812 L512,700 L362,812 V252 Q362,212 402,212 Z")
     + inset(512, 400)),
    ("notebook", "rookie", "The training journal itself: a pocket notebook with its "
     "band, the dot on the cover.",
     "A generic notes icon; toku's territory.",
     solid(rrect(302, 222, 722, 802, 56)) + cut("M636,200 V824", 36) + inset(452, 420)),
    ("record-card", "mechanism", "One entry in the record: a card with the dot pinned to "
     "its corner.",
     "A notification badge.",
     at(-15, 15, solid(rrect(232, 352, 672, 792, 72)), dot(672, 352))),
    ("platform", "rookie", "Ready on the platform: the dot set down, about to begin. "
     "Every session starts here.",
     "A rubber stamp, or a sunrise.",
     solid(rrect(212, 600, 812, 812, 64)) + dot(512, 452)),
    ("angle", "mechanism", "Range of motion: two strokes meeting at the joint, the dot "
     "where the movement turns.",
     "A less-than sign or chart axes.",
     at(-7, 21, stroke("M380,600 L700,280"), stroke("M380,600 H760"), dot(380, 600))),
]


def resolve_file(body):
    return (body.replace('stroke="@g"', f'stroke="{PAPER}"').replace('fill="@g"', f'fill="{PAPER}"')
            .replace('fill="@d"', f'fill="{PAPER}"').replace('fill="@e"', f'fill="{EMBER}"')
            .replace('fill="@t"', f'fill="{TILE_COLOUR}"').replace('stroke="@t"', f'stroke="{TILE_COLOUR}"'))


def resolve_css(body):
    body = body.replace('fill="@g" stroke="@g"', 'class="fg sg"')
    return (body.replace('stroke="@g"', 'class="sg"').replace('fill="@g"', 'class="fg"')
            .replace('fill="@d"', 'class="fd"').replace('fill="@e"', 'class="fe"').replace('fill="@t"', 'class="ft"')
            .replace('stroke="@t"', 'class="st"'))


def write_svgs():
    for i, (slug, _family, _idea, _risk, body) in enumerate(CONCEPTS, 1):
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024">'
               f'<path d="{TILE}" fill="{TILE_COLOUR}"/>{resolve_file(body)}</svg>\n')
        (HERE / f"{i:02d}-{slug}.svg").write_text(svg, encoding="utf-8")


# name, tile, light glyph on night (dark appearance), note. Dark glyphs measured on
# night with tools/contrast.py: purple-300 6.6, orange-300 6.8, yellow-300 8.8, base-300 8.4.
COLOURS = [
    ("purple", "#5E409D", "#A699D0", "first choice"),
    ("deep purple", "#4F3685", "#A699D0", "shade control"),
    ("deep orange", "#9D4310", "#EC8B49", "second choice"),
    ("rust", "#71320D", "#EC8B49", "shade control"),
    ("deep amber", "#664D01", "#DFB431", "bridge to the app's amber"),
    ("graphite", "#403E3C", "#B7B5AC", "neutral, for shape only"),
]
SIBLINGS = ["brega", "toku", "fond", "ldgr"]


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
        f'data-night="{light}" data-name="{name}" data-note="{note}"{" checked" if n == 0 else ""}>'
        f'<span class="chip" style="background:{tile}"></span>{name}</label>'
        for n, (name, tile, light, note) in enumerate(COLOURS))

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
<title>rook, round 4: new directions</title>
<link rel="stylesheet" href="../../../fonts/fonts.css">
<style>
:root {
  --paper: {{PAPER}}; --paper-2: #F2F0E5; --hair: #DAD8CE; --muted: #6F6E69;
  --ink: #1C1B1A; --ink-2: #403E3C; --ember: {{EMBER}};
  --colour: #5E409D; --night-glyph: #A699D0;
  --tile: var(--colour); --glyph: var(--paper); --seat: var(--paper); --dot: var(--ember);
}
:root[data-appearance="dark"] {
  --tile: {{NIGHT}}; --glyph: var(--night-glyph); --seat: {{NIGHT}}; --dot: {{EMBER_DARK}};
}
* { box-sizing: border-box; }
html { background: var(--paper); color: var(--ink); }
body { margin: 0; font: 400 16px/1.55 "IBM Plex Sans", system-ui, sans-serif; }
::selection { background: var(--ember); color: var(--paper); }
:focus-visible { outline: 2px solid var(--ember); outline-offset: 3px; }
code { font: 400 0.9em "IBM Plex Mono", monospace; }
.ft { fill: var(--tile); }
.st { stroke: var(--tile); }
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
  <h1><span>rook</span><span class="mark" aria-hidden="true"></span><small>round 4 · {{COUNT}} concepts</small></h1>
  <p class="lede">A training journal for eternal rookies. New directions on the same ideas: solid paper shapes and training objects. Every concept is exact SVG on the
  1024 grid with the 96-unit stroke and one ember dot, seated on paper because ember is under
  2.5 : 1 on every candidate tile. Change the tile colour or switch to the dark appearance to
  recolour them all.</p>
  <div class="controls">
    <fieldset><legend>Tile colour</legend>{{SWATCHES}}</fieldset>
    <fieldset><legend>Appearance</legend>
      <label class="mode"><input type="radio" name="appearance" value="light" checked>Light</label>
      <label class="mode"><input type="radio" name="appearance" value="dark">Dark</label>
    </fieldset>
    <p class="now" aria-live="polite"></p>
  </div>
</div></header>
<main>
<section class="overview" aria-label="All concepts at 60, 29 and 16 px">{{OVERVIEW}}</section>
<ol class="concepts">
{{ITEMS}}
</ol>
<p class="foot">Generated by <code>build.py</code> in this folder. The SVG files are the purple
drawings; this page recolours the same shapes. Siblings are shown in their light appearance.</p>
</main>
<script>
const root = document.documentElement, now = document.querySelector(".now");
function apply() {
  const c = document.querySelector('input[name="colour"]:checked').dataset;
  const value = document.querySelector('input[name="colour"]:checked').value;
  const dark = document.querySelector('input[name="appearance"]:checked').value === "dark";
  root.style.setProperty("--colour", value);
  root.style.setProperty("--night-glyph", c.night);
  root.dataset.appearance = dark ? "dark" : "light";
  now.textContent = dark
    ? `dark: ${c.night} on night, bright ember, no ring`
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
