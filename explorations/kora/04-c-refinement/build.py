#!/usr/bin/env python3
"""C refinement and A reserve. These are studies, not shipping brand assets."""

import base64
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
import xml.etree.ElementTree as ET

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from kafkade_brand import TILE, _font, svg

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SOURCE = HERE.parent / "03-voice-and-character/concepts.jpg"
PAPER, INK = "#FFFCF0", "#1C1B1A"
DOT_X, DOT_Y = 440, 510
DOT_RADIUS, CUTOUT_RADIUS, SEAT_RADIUS = 102, 122, 154
TRANSFORM = (2.28, 0, 0, 2.28, -2327, -107)
OUTER = (
    "M1296 138 C1325 121 1348 122 1350 151 L1350 320 "
    "C1350 356 1337 377 1305 396 L1262 418 "
    "C1252 424 1246 418 1245 407 C1240 363 1211 348 1179 330 "
    "C1154 316 1140 295 1141 270 C1142 243 1153 222 1175 207 Z"
)
INNER = (
    "M1262 383 C1255 355 1246 343 1223 330 L1191 311 "
    "C1171 300 1162 287 1164 267 C1166 242 1183 221 1208 220 "
    "C1243 219 1263 243 1263 277 L1263 340 C1263 359 1263 371 1262 383 Z"
)
PALETTES = {
    "orange": ("Deep orange", "#9D4310", "#ECAC80"),
    "umber": ("Burnt umber", "#63281A", "#DBAA91"),
    "petrol": ("Petrol", "#0D3F49", "#8BC1C7"),
}
SIBLINGS = ("brega", "toku", "fond", "ldgr", "rook", "kento", "cork")
FONTS = {
    "display": _font("space-grotesk-latin.woff2", 600),
    "body": _font("ibm-plex-sans-latin.woff2", 400),
    "mono": _font("ibm-plex-mono-400-latin.woff2"),
}


def definitions():
    transform = "matrix(" + " ".join(map(str, TRANSFORM)) + ")"
    return (
        f'<defs><clipPath id="c-outline"><path d="{OUTER}" transform="{transform}"/></clipPath>'
        '<mask id="c-ink" maskUnits="userSpaceOnUse" x="0" y="0" width="1024" height="1024" '
        'style="mask-type:luminance">'
        f'<g transform="{transform}" fill="white"><path d="{OUTER} {INNER}" '
        'fill-rule="evenodd"/></g>'
        f'<circle cx="{DOT_X}" cy="{DOT_Y}" r="{SEAT_RADIUS}" fill="white" '
        'clip-path="url(#c-outline)"/>'
        f'<circle cx="{DOT_X}" cy="{DOT_Y}" r="{CUTOUT_RADIUS}" fill="black"/>'
        '</mask></defs>'
    )


def glyph(ink, dot):
    return (
        f'<rect width="1024" height="1024" fill="{ink}" mask="url(#c-ink)"/>'
        f'<circle cx="{DOT_X}" cy="{DOT_Y}" r="{DOT_RADIUS}" fill="{dot}"/>'
    )


def icon(key, dark=False):
    _, tile, light = PALETTES[key]
    return (
        f'<path d="{TILE}" fill="{INK if dark else tile}"/>'
        + glyph(light if dark else PAPER, "#D14D41" if dark else "#AF3029")
    )


def tinted():
    return f'<path d="{TILE}" fill="#2B2A29"/>' + glyph("#D6D4CC", "#F4F2EA")


def placed(body, x, y, size):
    return f'<g transform="translate({x} {y}) scale({size / 1024})">{body}</g>'


def label(text, x, y, size, face="body"):
    font = FONTS[face]
    glyphs, cmap = font.getGlyphSet(), font.getBestCmap()
    upm, advance = font["head"].unitsPerEm, 0
    pen = SVGPathPen(glyphs, ntos=lambda n: f"{n:.1f}".rstrip("0").rstrip(".") or "0")
    for char in text:
        name = cmap[ord(char)]
        glyphs[name].draw(TransformPen(pen, (1, 0, 0, -1, advance, 0)))
        advance += font["hmtx"][name][0] - (0.02 * upm if face == "display" else 0)
    return (
        f'<path d="{pen.getCommands()}" fill="{INK}" '
        f'transform="translate({x} {y}) scale({size / upm})"/>'
    )


def board():
    body = f'<rect width="1260" height="1000" fill="{PAPER}"/>'
    body += label("kora", 48, 101, 76, "display")
    body += label("by kafkade", 247, 95, 19, "mono")
    body += label("C selected. Colour still open.", 48, 152, 26)
    body += label("Same vector geometry. No purple. These are not shipping assets.", 48, 184, 16)
    for column, (key, (name, colour, _)) in enumerate(PALETTES.items()):
        x = 48 + column * 408
        body += placed(icon(key), x, 222, 270)
        body += label(name, x, 542, 30, "display")
        body += label(colour + " / unassigned trial", x, 573, 13, "mono")
        for size, offset in ((60, 0), (29, 90), (16, 150)):
            body += placed(icon(key), x + offset, 680 - size, size)
            body += label(str(size) + " px", x + offset, 704, 10, "mono")
        body += placed(icon(key, dark=True), x, 743, 60)
        body += placed(tinted(), x + 104, 743, 60)
        body += label("dark", x, 824, 11, "mono")
        body += label("tinted", x + 104, 824, 11, "mono")
    for i, name in enumerate(SIBLINGS):
        x = 48 + i * 170
        root = ET.parse(ROOT / "assets/apps" / f"{name}-icon-light.svg").getroot()
        drawing = "".join(ET.tostring(child, encoding="unicode") for child in root)
        body += placed(drawing, x, 880, 48)
        body += label(name, x + 60, 911, 14, "display")
    body += label("A is retained as an unassigned reserve concept, not discarded.", 48, 971, 16)
    (HERE / "colour-study.svg").write_text(svg(definitions() + body, 1260, 1000) + "\n")
    subprocess.run(
        ["rsvg-convert", str(HERE / "colour-study.svg"), "-o", str(HERE / "colour-study.png")],
        check=True,
    )


def preview():
    studies = []
    for key, (name, colour, _) in PALETTES.items():
        samples = "".join(
            f'<figure><img src="c-{key}.svg" width="{size}" height="{size}" alt="">'
            f'<figcaption>{size} px</figcaption></figure>' for size in (60, 29, 16)
        )
        studies.append(
            f'<article><img class="large" src="c-{key}.svg" width="270" height="270" '
            f'alt="Refined C mark in {name.lower()}"><h2>{name}</h2><p class="hex">{colour}</p>'
            f'<div class="samples" aria-label="Actual-size checks">{samples}</div>'
            '<div class="appearances">'
            f'<figure><img src="c-{key}-dark.svg" width="60" height="60" alt="">'
            '<figcaption>dark study</figcaption></figure>'
            '<figure><img src="c-tinted.svg" width="60" height="60" alt="">'
            '<figcaption>tinted study</figcaption></figure></div>'
            f'<p><a href="c-{key}.svg">Light SVG</a> / '
            f'<a href="c-{key}-dark.svg">Dark SVG</a></p></article>'
        )
    family = "".join(
        f'<figure><img src="../../../assets/apps/{name}-icon-light.svg" width="60" height="60" '
        f'alt="{name}"><figcaption>{name}</figcaption></figure>' for name in SIBLINGS
    )
    html = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>kora / C refinement</title><style>
@font-face{font-family:Space;font-weight:300 700;src:url(../../../fonts/space-grotesk-latin.woff2)}
@font-face{font-family:Plex;src:url(../../../fonts/ibm-plex-sans-latin.woff2)}
@font-face{font-family:Mono;src:url(../../../fonts/ibm-plex-mono-400-latin.woff2)}
*{box-sizing:border-box}body{max-width:1360px;margin:auto;padding:40px 48px;
background:#FFFCF0;color:#1C1B1A;font-family:Plex,sans-serif;line-height:1.55}
h1,h2{font-family:Space,sans-serif;font-weight:600;letter-spacing:-.02em}
h1{font-size:clamp(3rem,7vw,5rem);line-height:1;margin:0}h2{font-size:1.75rem;margin:20px 0 0}
.wordmark{display:flex;align-items:baseline;gap:28px}.endorsement,.hex,figcaption{font-family:Mono,monospace}
header>p{font-size:1.25rem}p{max-width:70ch}a{color:inherit;text-underline-offset:.2em}
a:hover{text-decoration-thickness:2px}a:focus-visible,summary:focus-visible{
outline:3px solid #AF3029;outline-offset:5px}::selection{background:#E6C6C1}
.studies{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:56px;margin:40px 0 56px}
.large{display:block;width:100%;max-width:270px;height:auto}.hex{font-size:.875rem;margin:4px 0 28px}
.samples,.appearances,.family{display:flex;align-items:end;gap:28px}
.appearances{margin-top:32px;gap:40px}.family{flex-wrap:wrap;gap:24px 48px;margin:24px 0 40px}
figure{margin:0}figure img{display:block}figcaption{font-size:11px;margin-top:8px}
summary{cursor:pointer}details{margin:32px 0}.comparison{display:flex;gap:32px;flex-wrap:wrap;margin:24px 0}
.reserve{display:flex;align-items:center;gap:32px;margin:48px 0}.reserve>img{width:160px;height:160px}
.reserve h2{margin:0}.reserve p{margin:12px 0;max-width:60ch}
footer{margin-top:40px;font-size:.925rem}nav{display:flex;flex-wrap:wrap;gap:12px 24px}
@media(max-width:950px){.studies{gap:32px}.large{max-width:240px}}
@media(max-width:700px){body{padding:28px 22px}.wordmark{gap:20px}.endorsement{font-size:.875rem}
.studies{grid-template-columns:1fr;gap:48px}.large{max-width:270px}
.reserve{align-items:start;flex-direction:column;gap:20px}.family{gap:24px 32px}}
</style></head><body>
<header><div class="wordmark"><h1>kora</h1><span class="endorsement">by kafkade</span></div>
<p>C selected. Colour still open.</p>
<p>One chosen form, three non-purple colour trials. The silhouette is redrawn in exact vector;
the ember now has a paper seat and a real transparent clearance.</p>
<nav aria-label="Study downloads"><a href="colour-study.png">Rendered comparison</a>
<a href="#reserve">A, kept in reserve</a><a href="c-glyph.svg">One-ink glyph</a></nav></header>
<main><div class="studies">""" + "".join(studies) + """</div>
<section><h2>Beside the family</h2><div class="family">""" + family + """</div></section>
<details><summary>Compare with the selected source sketch (its purple was rejected)</summary>
<div class="comparison"><figure><img src="c-source.jpg" width="256" height="256"
alt="Original C sketch, with its rejected purple trial"><figcaption>Selected direction</figcaption></figure>
<figure><img src="c-orange.svg" width="256" height="256" alt="C vector refinement">
<figcaption>Vector refinement / colour unapproved</figcaption></figure></div></details>
<aside class="reserve" id="reserve"><img src="a-reserve.jpg" width="160" height="160"
alt="A, the listening-ear sketch retained in reserve"><div><h2>A, kept in reserve</h2>
<p>Saved for a possible future app or redesign. Not discarded, not assigned to another app,
and not a second kora identity. Its original purple is not a colour reservation.</p>
<a href="a-reserve.jpg">Open the preserved sketch</a></div></aside></main>
<footer><p>C is the chosen direction, not final approval of this vector redraw or any colour.
Deep orange is an existing unassigned candidate; umber and petrol are new proposals.
No colour registry entry, shipping icon or app UI palette has changed.</p>
<p>Samples are 60, 29 and 16 CSS pixels. Dark and tinted appearances are provisional.
Small-size resemblance still needs human review.</p>
<nav aria-label="Exploration history"><a href="../03-voice-and-character/preview.html">Original A-F sheet</a>
<a href="c-tinted.svg">Tinted SVG</a><a href="README.md">Decision and construction notes</a></nav>
</footer></body></html>
"""
    (HERE / "preview.html").write_text(html)


def main():
    for key in PALETTES:
        for dark in (False, True):
            name = f"c-{key}" + ("-dark" if dark else "") + ".svg"
            (HERE / name).write_text(svg(definitions() + icon(key, dark)) + "\n")
    (HERE / "c-tinted.svg").write_text(svg(definitions() + tinted()) + "\n")
    (HERE / "c-glyph.svg").write_text(svg(definitions() + glyph(INK, INK)) + "\n")
    crops = {"a-reserve.jpg": (0, 0), "c-source.jpg": (0, 1024)}
    image = base64.b64encode(SOURCE.read_bytes()).decode("ascii")
    with tempfile.TemporaryDirectory(prefix="kora-reference-crops-") as temporary:
        for name, (y, x) in crops.items():
            crop = svg(
                f'<image href="data:image/jpeg;base64,{image}" x="{-x}" y="{-y}" '
                'width="1536" height="1024"/>', 512, 512,
            )
            png = Path(temporary) / (Path(name).stem + ".png")
            subprocess.run(
                ["rsvg-convert", "-o", str(png)], input=crop.encode("utf-8"), check=True,
            )
            subprocess.run(
                ["sips", "-s", "format", "jpeg", "-s", "formatOptions", "82",
                 str(png), "--out", str(HERE / name)],
                check=True, stdout=subprocess.DEVNULL,
            )
    provenance = {
        "kind": "Direction-sketch crops; not shipping masters",
        "source": "../03-voice-and-character/concepts.jpg",
        "source_sha256": hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
        "generation_record": "../03-voice-and-character/provenance.json",
        "export": "SVG viewport crop via rsvg-convert, then macOS sips JPEG formatOptions 82",
        "dimensions": "512 by 512 / no resize",
        "crops": {
            name: {"top": y, "left": x, "sha256": hashlib.sha256((HERE / name).read_bytes()).hexdigest()}
            for name, (y, x) in crops.items()
        },
        "vector": "Hand-redrawn in build.py; no raster embedded in the SVGs",
    }
    (HERE / "provenance.json").write_text(json.dumps(provenance, indent=2) + "\n")
    board()
    preview()


if __name__ == "__main__":
    main()
