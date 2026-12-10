#!/usr/bin/env python3
"""Unapproved round-two kora marks. Run from the central brand checkout."""

from html import escape
from pathlib import Path
import subprocess
import textwrap
import xml.etree.ElementTree as ET

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from kafkade_brand import TILE, circle_path, svg, _font

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PAPER, INK = "#FFFCF0", "#1C1B1A"
DOT_RADIUS, CUTOUT_RADIUS = 102, 122
SIBLINGS = ("brega", "toku", "fond", "ldgr", "rook", "kento", "cork")
PALETTES = {
    "neutral": ("Neutral study", "#403E3C", PAPER, "#D14D41"),
    "purple": ("Purple", "#5E409D", PAPER, "#AF3029"),
    "magenta": ("Magenta", "#A02F6F", PAPER, "#AF3029"),
    "orange": ("Deep orange", "#9D4310", PAPER, "#AF3029"),
    "dark": ("Dark study", "#1C1B1A", "#C4B5E5", "#D14D41"),
    "tinted": ("Tinted study", "#2B2A29", "#D6D4CC", "#F4F2EA"),
    "mono": ("One ink / glyph only", PAPER, INK, INK),
}
CONCEPTS = (
    {
        "name": "splice",
        "idea": "A continuous strip, joined at the listening point.",
        "risk": "An abstract ribbon; audio editing rather than listening.",
        "path": "M232 216 H600 V312 L792 504 V808 H424 V712 L232 520 Z",
        "dot": (512, 512),
    },
    {
        "name": "episode",
        "idea": "One active episode in a small stack.",
        "risk": "May read as windows, photos or a generic library.",
        "path": "M208 208 H672 V304 H304 V672 H208 Z M376 376 H816 V816 H376 Z",
        "dot": (596, 596),
    },
    {
        "name": "chapter",
        "idea": "A listening point held inside a carved time disc.",
        "risk": "May read as a dial, chart or record rather than a podcast.",
        "path": "M584 217.3 A300 300 0 1 0 822.7 456 H584 Z",
        "dot": (448, 592),
    },
)
FONTS = {
    "display": _font("space-grotesk-latin.woff2", 600),
    "body": _font("ibm-plex-sans-latin.woff2", 400),
    "mono": _font("ibm-plex-mono-400-latin.woff2"),
}
GLYPHS = {}
TILE_DEF = f'<path id="tile" d="{TILE}"/>'


def label(text, x, y, size, face="body"):
    font = FONTS[face]
    glyphs, cmap = font.getGlyphSet(), font.getBestCmap()
    upm, advance, uses = font["head"].unitsPerEm, 0, []
    for char in text:
        name, key = cmap[ord(char)], f"font-{face}-{ord(char)}"
        if key not in GLYPHS:
            pen = SVGPathPen(glyphs, ntos=lambda n: f"{n:.1f}".rstrip("0").rstrip(".") or "0")
            glyphs[name].draw(TransformPen(pen, (1, 0, 0, -1, 0, 0)))
            GLYPHS[key] = f'<path id="{key}" d="{pen.getCommands()}"/>'
        uses.append(f'<use href="#{key}" x="{advance:.1f}"/>')
        advance += font["hmtx"][name][0] - (0.02 * upm if face == "display" else 0)
    return (f'<g fill="{INK}" transform="translate({x} {y}) scale({size / upm})">'
            + "".join(uses) + "</g>")


def paragraph(text, x, y, width=38, size=16):
    return "".join(label(line, x, y + i * 23, size)
                   for i, line in enumerate(textwrap.wrap(text, width)))


def glyph(concept, ink, dot):
    x, y = concept["dot"]
    path = concept["path"] + " " + circle_path(x, y, CUTOUT_RADIUS)
    return (f'<path d="{path}" fill="{ink}" fill-rule="evenodd"/>'
            f'<circle cx="{x}" cy="{y}" r="{DOT_RADIUS}" fill="{dot}"/>')


def icon(concept, palette="neutral", inline_tile=False):
    _, tile, ink, dot = PALETTES[palette]
    background = f'<path d="{TILE}" fill="{tile}"/>' if inline_tile else (
        f'<use href="#tile" fill="{tile}"/>')
    return background + glyph(concept, ink, dot)


def placed(body, x, y, size):
    return f'<g transform="translate({x} {y}) scale({size / 1024})">{body}</g>'


def sibling(name):
    root = ET.parse(ROOT / "assets/apps" / f"{name}-icon-light.svg").getroot()
    return "".join(ET.tostring(child, encoding="unicode") for child in root)


def write_board(name, body, width, height):
    definitions = "<defs>" + TILE_DEF + "".join(GLYPHS.values()) + "</defs>"
    (HERE / f"{name}.svg").write_text(svg(definitions + body, width, height) + "\n")
    subprocess.run(["rsvg-convert", "-o", str(HERE / f"{name}.png"),
                    str(HERE / f"{name}.svg")], check=True)


def boards():
    body = f'<rect width="1260" height="940" fill="{PAPER}"/>'
    body += label("kora", 48, 100, 76, "display")
    body += label("by kafkade", 247, 94, 19, "mono")
    body += label("A reset in three directions.", 48, 151, 25)
    body += label("round 2 / unapproved / neutral study, not a colour proposal", 48, 186, 14, "mono")
    for i, concept in enumerate(CONCEPTS):
        x = 48 + i * 408
        body += placed(icon(concept), x, 232, 256)
        body += label(concept["name"], x, 546, 35, "display")
        body += paragraph(concept["idea"], x, 582, width=36)
        body += paragraph("Risk: " + concept["risk"], x, 650, width=36, size=14)
        for size, offset in ((60, 0), (29, 82), (16, 135)):
            body += placed(icon(concept), x + offset, 766 - size, size)
            body += label(str(size), x + offset, 788, 11, "mono")
    for i, name in enumerate(SIBLINGS):
        x = 48 + i * 170
        body += placed(sibling(name), x, 830, 48)
        body += label(name, x + 61, 861, 15, "display")
    body += label("The family is fixed. The mark is not. No colour has been reserved.",
                  48, 917, 15)
    write_board("contact-sheet", body, 1260, 940)

    body = f'<rect width="1100" height="780" fill="{PAPER}"/>'
    body += label("kora / colour trials", 40, 76, 43, "display")
    body += label("Same three drawings. No colour approval.", 40, 116, 19)
    for column, palette in enumerate(("purple", "magenta", "orange")):
        name, colour, _, _ = PALETTES[palette]
        x = 300 + 270 * column
        body += label(name, x, 168, 22, "display")
        body += label(colour, x, 194, 14, "mono")
        for row, concept in enumerate(CONCEPTS):
            body += placed(icon(concept, palette), x, 224 + row * 170, 128)
    for row, concept in enumerate(CONCEPTS):
        body += label(concept["name"], 40, 299 + row * 170, 25, "display")
    body += label("Ember is separated by real cut-outs; these are not final app assets.",
                  40, 749, 15)
    write_board("colour-study", body, 1100, 780)

    body = f'<rect width="760" height="520" fill="{PAPER}"/>'
    body += label("kora / actual-size checks", 32, 49, 28, "display")
    body += label("View at 100%. Provisional appearances.", 32, 80, 14)
    for column, palette in enumerate(("neutral", "dark", "tinted")):
        x = 176 + column * 190
        body += label(PALETTES[palette][0], x, 118, 13, "mono")
        for row, concept in enumerate(CONCEPTS):
            y = 158 + row * 112
            for size, offset in ((60, 0), (29, 78), (16, 123)):
                body += placed(icon(concept, palette), x + offset, y + 60 - size, size)
                body += label(str(size), x + offset, y + 79, 10, "mono")
    for row, concept in enumerate(CONCEPTS):
        body += label(concept["name"], 32, 198 + row * 112, 19, "display")
    body += label(f"60, 29 and 16 pixels. Dot radius {DOT_RADIUS}; cut-out radius {CUTOUT_RADIUS}.",
                  32, 490, 13, "mono")
    write_board("size-checks", body, 760, 520)


def preview():
    options = "".join(f'<option value="{key}">{name}</option>'
                      for key, (name, _, _, _) in PALETTES.items())
    palettes = "".join(
        f':root[data-appearance="{key}"]{{--tile:{tile};--glyph:{ink};--dot:{dot}}}'
        for key, (_, tile, ink, dot) in PALETTES.items())
    articles = []
    for number, concept in enumerate(CONCEPTS, 1):
        name = concept["name"]
        drawing = '<use href="#tile" fill="var(--tile)"/>' + glyph(
            concept, "var(--glyph)", "var(--dot)")
        large = svg(drawing, extra=f'class="large" role="img" aria-label="{name} mark"')
        samples = "".join(
            f'<div>{svg(drawing, extra=f"width={size} height={size} aria-hidden=true")}'
            f'<span>{size} px</span></div>' for size in (60, 29, 16))
        downloads = "".join(
            f'<a href="{number:02}-{name}-{mode}.svg">{escape(title)}</a>'
            for mode, (title, _, _, _) in PALETTES.items() if mode != "neutral")
        articles.append(
            f'<article><div class="art">{large}<div class="samples">{samples}</div></div>'
            f'<div class="copy"><h2>{name}</h2><p>{escape(concept["idea"])}</p>'
            f'<p class="risk">Risk: {escape(concept["risk"])}</p>'
            f'<a href="{number:02}-{name}.svg">Neutral SVG</a>'
            '<details><summary>Other SVG studies</summary>'
            f'<div class="downloads">{downloads}</div></details></div></article>')
    references = "".join(
        f'<figure><img src="../../../assets/apps/{name}-icon-light.svg" '
        f'width="60" height="60" alt="{name} reference"><figcaption>{name}</figcaption></figure>'
        for name in SIBLINGS)
    html = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>kora / round 2</title><style>
@font-face{font-family:Space;font-weight:300 700;src:url(../../../fonts/space-grotesk-latin.woff2)}
@font-face{font-family:Plex;src:url(../../../fonts/ibm-plex-sans-latin.woff2)}
@font-face{font-family:Mono;src:url(../../../fonts/ibm-plex-mono-400-latin.woff2)}
:root{--tile:#403E3C;--glyph:#FFFCF0;--dot:#D14D41;background:#FFFCF0;color:#1C1B1A;
font-family:Plex,sans-serif}
*{box-sizing:border-box}body{max-width:1360px;margin:auto;padding:40px 48px}
::selection{background:#E6C6C1}a{color:inherit;text-underline-offset:.2em}
a:hover{text-decoration-thickness:2px}a:focus-visible,select:focus-visible{
outline:3px solid #AF3029;outline-offset:5px}
h1,h2{font-family:Space,sans-serif;font-weight:600;letter-spacing:-.02em}
h1{font-size:clamp(3rem,7vw,5rem);line-height:1;margin:0}h2{font-size:2rem;margin:24px 0 12px}
p{line-height:1.55;max-width:65ch}.endorsement,label,.samples,figcaption{font-family:Mono,monospace}
.wordmark{display:flex;align-items:baseline;gap:28px}.endorsement{font-size:1rem}
header>p{font-size:1.25rem;margin:20px 0}.links{display:flex;flex-wrap:wrap;gap:12px 24px}
.controls{display:flex;align-items:center;gap:20px;margin-top:32px}
select{font:inherit;background:#F2F0E5;color:inherit;border:1px solid #6F6E69;padding:10px 14px}
main{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:56px;margin-top:48px}
.large{display:block;width:100%;max-width:300px;height:auto}.samples{display:flex;
align-items:end;gap:24px;margin-top:28px;font-size:11px}.samples>div{display:grid;gap:10px}
.samples svg{display:block}.copy p{min-height:3.1em}.risk{color:#575653;font-size:.925rem}
details{margin-top:16px}summary{cursor:pointer}summary:focus-visible{
outline:3px solid #AF3029;outline-offset:5px}.downloads{display:flex;flex-wrap:wrap;gap:12px 20px;
margin-top:16px;font-size:.9rem}
.family{margin-top:64px;border-top:1px solid #DAD8CE;padding-top:24px}
.family h2{font-size:1.25rem}.siblings{display:flex;flex-wrap:wrap;gap:24px 48px}
figure{margin:0}figure img{display:block}figcaption{font-size:12px;margin-top:10px}
footer{margin-top:40px;font-size:.9rem}.definitions{position:absolute;width:0;height:0}
@media(max-width:950px){main{grid-template-columns:1fr;gap:56px}article{display:grid;
grid-template-columns:minmax(0,280px) minmax(0,1fr);gap:40px}.copy h2{margin-top:0}}
@media(max-width:600px){body{padding:28px 22px}.wordmark{gap:20px}.endorsement{font-size:.875rem}
article{display:block}.copy h2{margin-top:24px}.controls{align-items:start;flex-direction:column;
gap:10px}.siblings{gap:24px 32px}.copy p{min-height:0}}
""" + palettes + "</style></head><body>"
    html += (f'<svg class="definitions" aria-hidden="true"><defs>{TILE_DEF}</defs></svg>'
             '<header><div class="wordmark"><h1>kora</h1><span class="endorsement">by kafkade</span>'
             '</div><p>A reset in three directions.</p><nav class="links" aria-label="Rendered boards">'
             '<a href="contact-sheet.png">Concept sheet</a><a href="colour-study.png">Colour trials</a>'
             '<a href="size-checks.png">Actual-size checks</a></nav></header>'
             '<div class="controls"><label for="appearance">Compare appearance</label>'
             f'<select id="appearance">{options}</select></div>'
             '<noscript><p>Appearance switching needs JavaScript. The neutral drawings and linked '
             'rendered boards remain available.</p></noscript><main>' + "".join(articles) + '</main>'
             '<section class="family"><h2>Beside the family</h2>'
             f'<div class="siblings">{references}</div></section>'
             '<footer><p>Round 2. Unapproved studies, not shipping app icons. Neutral is a '
             'comparison ground, not a colour proposal. Dark and tinted are provisional.</p>'
             '<p>Small samples are exactly 60, 29 and 16 CSS pixels. View at 100% zoom.</p>'
             '<a href="../01-listening/preview.html">Rejected round 1 archive</a></footer>'
             '<script>document.getElementById("appearance").addEventListener("change",event=>{'
             'document.documentElement.dataset.appearance=event.target.value;});</script>'
             '</body></html>\n')
    (HERE / "preview.html").write_text(html)


def main():
    GLYPHS.clear()
    for number, concept in enumerate(CONCEPTS, 1):
        for mode in PALETTES:
            suffix = "" if mode == "neutral" else f"-{mode}"
            (HERE / f'{number:02}-{concept["name"]}{suffix}.svg').write_text(
                svg(icon(concept, mode, inline_tile=True)) + "\n")
    boards()
    preview()
    print("Generated three new directions, appearance studies, three boards and local preview.")


if __name__ == "__main__":
    main()
