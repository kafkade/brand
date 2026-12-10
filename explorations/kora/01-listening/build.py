#!/usr/bin/env python3
"""Unapproved exact-vector kora concepts. Run from the brand repository root.

PYTHONPATH=. python3 explorations/kora/01-listening/build.py
Uses the existing shared generator's geometry and canonical font tooling.
"""

from html import escape
from pathlib import Path
import subprocess
import textwrap
import xml.etree.ElementTree as ET

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from kafkade_brand import TILE, svg, _font

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PAPER, INK, EMBER = "#FFFCF0", "#1C1B1A", "#AF3029"
NEUTRAL = "#403E3C"
COLOURS = (("Purple", "#5E409D"), ("Magenta", "#A02F6F"), ("Deep orange", "#9D4310"))
FONTS = {
    "display": _font("space-grotesk-latin.woff2", 600),
    "body": _font("ibm-plex-sans-latin.woff2", 400),
    "mono": _font("ibm-plex-mono-400-latin.woff2"),
}
FONT_GLYPHS = {}


def stroke(path):
    return (f'<path d="{path}" fill="none" stroke="{PAPER}" stroke-width="96" '
            'stroke-linecap="round" stroke-linejoin="round"/>')


def dot(x, y, seat=True):
    support = f'<circle cx="{x}" cy="{y}" r="146" fill="{PAPER}"/>' if seat else ""
    return support + f'<circle cx="{x}" cy="{y}" r="102" fill="{EMBER}"/>'


# slug, family, role of the dot, weak reading, exact glyph.
CONCEPTS = [
    ("shelter", "Listening", "The listening point held by an open ear-like enclosure.",
     "Ear or open padlock.",
     stroke("M700 300 C610 190 350 200 300 410 C250 610 360 760 520 760")
     + dot(625, 570)),
    ("cue-slot", "Control", "A cue seated in a short open playback slot.",
     "A bracket or a switch.",
     stroke("M690 270 H330 V754 H690") + dot(660, 512)),
    ("return", "Continuity", "A saved listening point at the return of a bent path.",
     "Return key or hook.",
     stroke("M720 280 V570 Q720 740 550 740 H320") + dot(320, 420)),
    ("open-loop", "Continuity", "The current point closes a deliberately incomplete loop.",
     "Power icon; category overlap.",
     stroke("M735 445 C700 220 380 200 280 410 C170 650 430 850 650 710")
     + dot(710, 650)),
    ("phrase", "Notation", "The dot is the end of one spoken phrase under a slur.",
     "Headphones or a frown.",
     stroke("M270 640 V510 C270 210 754 210 754 510 V640") + dot(512, 650)),
    ("comma", "Notation", "A large punctuation point carries a short continuation tail.",
     "A comma, quote or musical note.",
     stroke("M640 530 C640 690 540 760 390 760") + dot(570, 380)),
    ("held-line", "Notation", "The current point interrupts one continuous listening line.",
     "Slider; very abstract.",
     stroke("M250 512 H365 M659 512 H780") + dot(512, 512)),
    ("spool", "Audio object", "One reel is the active point in a stripped-back tape path.",
     "Cassette; retro rather than native.",
     stroke("M330 330 H660 Q790 330 790 512 Q790 694 660 694 H330 Q210 694 210 560")
     + dot(355, 512)),
    ("k-joint", "Typography", "The dot is the joint of an open lowercase k.",
     "Letter recognition is uncertain.",
     stroke("M290 240 V784 M710 270 L470 512 L710 760") + dot(470, 512)),
    ("cue", "Control", "A selected listening point is seated in a play wedge.",
     "Generic play button.",
     f'<path d="M310 230 L810 512 L310 794 Z" fill="{PAPER}"/>' + dot(455, 512, False)),
    ("receiver", "Audio object", "A point of sound sits inside a small speaker mouth.",
     "Speaker or sideways cup.",
     stroke("M300 340 V684 H440 L700 790 V234 L440 340 Z") + dot(560, 512)),
    ("next-turn", "Continuity", "A listening point waits after a single change of direction.",
     "Arrow, bend or map route.",
     stroke("M280 720 V380 Q280 280 390 280 H710 V420") + dot(710, 680)),
]


def label(text, x, y, size, face="body", fill=INK):
    """Outline canonical fonts so SVG/PNG comparisons don't depend on installed faces."""
    font = FONTS[face]
    glyphs, cmap = font.getGlyphSet(), font.getBestCmap()
    uses, advance = [], 0
    upm = font["head"].unitsPerEm
    for char in text:
        name = cmap[ord(char)]
        key = f"font-{face}-{ord(char)}"
        if key not in FONT_GLYPHS:
            pen = SVGPathPen(glyphs, ntos=lambda value: f"{value:.1f}".rstrip("0").rstrip(".") or "0")
            glyphs[name].draw(TransformPen(pen, (1, 0, 0, -1, 0, 0)))
            FONT_GLYPHS[key] = f'<path id="{key}" d="{pen.getCommands()}"/>'
        uses.append(f'<use href="#{key}" x="{advance:.1f}"/>')
        advance += font["hmtx"][name][0] - (0.02 * upm if face == "display" else 0)
    return (f'<g fill="{fill}" transform="translate({x} {y}) scale({size / upm})">'
            + "".join(uses) + "</g>")


def font_definitions():
    return "<defs>" + "".join(FONT_GLYPHS.values()) + "</defs>"


def tile(glyph, colour=NEUTRAL):
    return f'<use href="#family-tile" fill="{colour}"/>' + glyph


def placed(body, x, y, size):
    return f'<g transform="translate({x} {y}) scale({size / 1024})">{body}</g>'


def sibling(name):
    source = ET.parse(ROOT / "assets/apps" / f"{name}-icon-light.svg").getroot()
    return "".join(ET.tostring(child, encoding="unicode") for child in source)


def main():
    FONT_GLYPHS.clear()
    definitions = f'<defs><path id="family-tile" d="{TILE}"/></defs>'
    sheet = definitions + f'<rect width="1260" height="1410" fill="{PAPER}"/>'
    sheet += label("kora", 48, 100, 76, "display")
    sheet += label("by kafkade", 247, 94, 19, "mono")
    sheet += label("Listening, on your terms.", 48, 147, 25)
    sheet += label("Round 1 / twelve unapproved marks / neutral before colour", 48, 183, 15)
    for index, name in enumerate(("toku", "kento", "rook", "cork")):
        x = 690 + index * 138
        sheet += placed(sibling(name), x, 48, 72) + label(name, x, 146, 16, "display")
    sheet += label("Family references, not competing concepts", 690, 183, 14)
    for index, (slug, family, idea, risk, glyph) in enumerate(CONCEPTS):
        x, y = 48 + (index % 4) * 302, 230 + (index // 4) * 375
        body = tile(glyph)
        sheet += placed(body, x, y, 150)
        for size, offset in ((60, 170), (29, 240), (16, 279)):
            sheet += placed(body, x + offset, y + 134 - size, size)
        sheet += label("60   29  16 px", x + 169, y + 158, 12, "mono")
        sheet += label(f"{index + 1:02}  {slug}", x, y + 191, 23, "display")
        sheet += label(family, x, y + 220, 14, "mono")
        for line_index, line in enumerate(textwrap.wrap(risk, 32)):
            sheet += label(line, x, y + 248 + 20 * line_index, 14)
        (HERE / f"{index + 1:02}-{slug}.svg").write_text(
            svg(f'<path d="{TILE}" fill="{NEUTRAL}"/>' + glyph) + "\n"
        )
    sheet += label("No mark or colour is selected. Weak readings are intentional review notes.",
                   48, 1380, 17)
    (HERE / "contact-sheet.svg").write_text(svg(font_definitions() + sheet, 1260, 1410) + "\n")

    colours = definitions + f'<rect width="1100" height="850" fill="{PAPER}"/>'
    colours += label("kora / colour trials", 40, 76, 43, "display")
    colours += label("Identical geometry. No colour reservation.", 40, 114, 18)
    for column, (name, value) in enumerate(COLOURS):
        colours += label(name, 265 + 275 * column, 168, 22, "display")
        colours += label(value, 265 + 275 * column, 195, 15, "mono")
    for row, selected in enumerate((0, 1, 2, 5)):
        slug, _, _, _, glyph = CONCEPTS[selected]
        y = 230 + row * 145
        colours += label(slug, 40, y + 64, 22, "display")
        for column, (_, value) in enumerate(COLOURS):
            colours += placed(tile(glyph, value), 265 + 275 * column, y, 110)
    (HERE / "colour-study.svg").write_text(svg(font_definitions() + colours, 1100, 850) + "\n")

    articles = []
    for index, (slug, family, idea, risk, glyph) in enumerate(CONCEPTS):
        body = tile(glyph, "var(--tile)")
        large = svg(body, extra=f'role="img" aria-label="{slug}" class="large"')
        small = "".join(svg(body, extra=f'width="{s}" height="{s}" aria-hidden="true"')
                        for s in (60, 29, 16))
        articles.append(
            f'<article><div class="drawings">{large}<div class="sizes">{small}</div></div>'
            f'<h2>{index + 1:02} / {slug}</h2><p>{escape(idea)}</p>'
            f'<p class="risk">Weak reading: {escape(risk)}</p></article>'
        )
    options = '<option value="#403E3C">Neutral study</option>' + "".join(
        f'<option value="{v}">{n} / {v}</option>' for n, v in COLOURS
    )
    html = """<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>kora / mark exploration</title>
<style>
@font-face{font-family:Space;src:url(../../../fonts/space-grotesk-latin.woff2)}
@font-face{font-family:Plex;src:url(../../../fonts/ibm-plex-sans-latin.woff2)}
@font-face{font-family:Mono;src:url(../../../fonts/ibm-plex-mono-400-latin.woff2)}
:root{--tile:#403E3C;color:#1C1B1A;background:#FFFCF0;font-family:Plex,sans-serif}
*{box-sizing:border-box}body{max-width:1360px;margin:auto;padding:48px}
::selection{background:#E6C6C1}a{color:inherit;text-underline-offset:.2em}
h1,h2{font-family:Space,sans-serif;font-weight:600;letter-spacing:-.02em}
h1{font-size:clamp(3rem,8vw,6rem);line-height:1;margin:0 0 16px}
h2{font-size:1.5rem;margin:22px 0 10px}p{max-width:65ch;line-height:1.5}
header{display:flex;justify-content:space-between;align-items:start;gap:32px}
.siblings{display:flex;gap:20px;flex-wrap:wrap}.siblings img{width:60px;height:60px}
label,.endorsement{font-family:Mono,monospace}
label{display:block;margin:32px 0 10px}select{font:inherit;padding:12px;background:#F2F0E5;
color:inherit;border:1px solid #6F6E69}select:focus-visible,a:focus-visible{outline:3px solid #AF3029;
outline-offset:4px}main{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:48px 40px;
margin-top:48px}article{padding-bottom:24px;border-bottom:1px solid #DAD8CE}
.drawings{display:flex;align-items:end;gap:20px;flex-wrap:wrap}.large{width:160px;height:160px}
.sizes{display:flex;gap:10px;align-items:end}.risk{color:#6F6E69}footer{margin-top:56px}
@media(max-width:1150px){main{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:650px){body{padding:24px}header{display:block}.siblings{margin-top:28px}
main{grid-template-columns:1fr}}
</style><body>"""
    references = "".join(f'<img src="../../../assets/apps/{n}-icon-light.svg" alt="{n} reference">'
                         for n in ("toku", "kento", "rook", "cork"))
    html += (f'<svg width="0" height="0" aria-hidden="true">{definitions}</svg>'
             '<header><div><h1>kora</h1><p>Listening, on your terms. '
             '<span class="endorsement">by kafkade</span></p>'
             '<p>Twelve unapproved marks. Start with geometry, then compare colour.</p></div>'
             f'<div class="siblings">{references}</div></header>'
             f'<label for="colour">Tile comparison</label><select id="colour">{options}</select>'
             '<p>Small samples are exactly 60, 29 and 16 CSS pixels. Zoom at 100% to compare.</p>'
             '<main>' + "".join(articles) + '</main>'
             '<footer><a href="contact-sheet.png">Rendered contact sheet</a> / '
             '<a href="colour-study.png">Rendered colour trials</a><p>'
             'No final mark, colour, dark/tinted variant or Apple shipping asset is approved.</p></footer>'
             '<script>document.getElementById("colour").addEventListener("change",e=>'
             'document.documentElement.style.setProperty("--tile",e.target.value));</script></body></html>\n')
    (HERE / "preview.html").write_text(html)
    for name in ("contact-sheet", "colour-study"):
        subprocess.run(["rsvg-convert", "-o", str(HERE / f"{name}.png"),
                        str(HERE / f"{name}.svg")], check=True)
    print("Generated twelve exact concepts, rendered boards and responsive colour preview.")


if __name__ == "__main__":
    main()
