#!/usr/bin/env python3
"""Controlled shape-colour studies using the frozen round-four C geometry."""

import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import xml.etree.ElementTree as ET

from tools.contrast import ratio

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
GEOMETRY = HERE.parent / "04-c-refinement/build.py"
spec = importlib.util.spec_from_file_location("kora_c_round_four", GEOMETRY)
c = importlib.util.module_from_spec(spec)
spec.loader.exec_module(c)
TILE, EMBER = "#63281A", "#AF3029"
COLOURS = {
    "paper": ("Paper / control", "#FFFCF0"),
    "parchment": ("Parchment", "#E6C896"),
    "sage": ("Pale sage", "#C5D6AF"),
    "blue": ("Mist blue", "#A9CCD7"),
}


def icon(colour):
    return f'<path d="{c.TILE}" fill="{TILE}"/>' + c.glyph(colour, EMBER)


def board():
    body = f'<rect width="1280" height="1120" fill="{c.PAPER}"/>'
    body += c.label("kora", 48, 101, 76, "display")
    body += c.label("by kafkade", 247, 95, 19, "mono")
    body += c.label("Burnt umber. Four shape colours.", 48, 152, 28)
    body += c.label("Tile #63281A / ember #AF3029 / same C geometry throughout", 48, 188, 14, "mono")
    for i, (name, colour) in enumerate(COLOURS.values()):
        x, y = 48 + (i % 2) * 632, 240 + (i // 2) * 370
        body += c.placed(icon(colour), x, y, 240)
        body += c.label(name, x + 268, y + 44, 27, "display")
        body += c.label(colour, x + 268, y + 76, 15, "mono")
        for size, offset in ((60, 0), (29, 90), (16, 150)):
            body += c.placed(icon(colour), x + 268 + offset, y + 184 - size, size)
            body += c.label(str(size) + " px", x + 268 + offset, y + 208, 11, "mono")
    for i, name in enumerate(c.SIBLINGS):
        x = 48 + i * 174
        root = ET.parse(ROOT / "assets/apps" / f"{name}-icon-light.svg").getroot()
        drawing = "".join(ET.tostring(child, encoding="unicode") for child in root)
        body += c.placed(drawing, x, 980, 48)
        body += c.label(name, x + 60, 1011, 14, "display")
    body += c.label("Shape-colour exploration only. No palette approval. A stays in reserve.",
                    48, 1082, 16)
    (HERE / "shape-colours.svg").write_text(c.svg(c.definitions() + body, 1280, 1120) + "\n")
    subprocess.run(
        ["rsvg-convert", str(HERE / "shape-colours.svg"), "-o", str(HERE / "shape-colours.png")],
        check=True,
    )


def preview():
    studies = []
    for key, (name, colour) in COLOURS.items():
        samples = "".join(
            f'<figure><img src="c-{key}.svg" width="{size}" height="{size}" alt="">'
            f'<figcaption>{size} px</figcaption></figure>' for size in (60, 29, 16)
        )
        studies.append(
            f'<article><img class="large" src="c-{key}.svg" width="240" height="240" '
            f'alt="C on burnt umber with a {name.lower()} shape and fixed ember dot">'
            f'<h2>{name}</h2><p class="hex">{colour}</p>'
            f'<div class="samples" aria-label="Actual-size checks">{samples}</div>'
            f'<p><a href="c-{key}.svg">Open SVG</a></p></article>'
        )
    family = "".join(
        f'<figure><img src="../../../assets/apps/{name}-icon-light.svg" width="60" height="60" '
        f'alt="{name}"><figcaption>{name}</figcaption></figure>' for name in c.SIBLINGS
    )
    (HERE / "preview.html").write_text("""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>kora / umber and shape colour</title><style>
@font-face{font-family:Space;font-weight:300 700;src:url(../../../fonts/space-grotesk-latin.woff2)}
@font-face{font-family:Plex;src:url(../../../fonts/ibm-plex-sans-latin.woff2)}
@font-face{font-family:Mono;src:url(../../../fonts/ibm-plex-mono-400-latin.woff2)}
*{box-sizing:border-box}body{max-width:1440px;margin:auto;padding:40px 48px;
background:#FFFCF0;color:#1C1B1A;font-family:Plex,sans-serif;line-height:1.55}
h1,h2{font-family:Space,sans-serif;font-weight:600;letter-spacing:-.02em}
h1{font-size:clamp(3rem,7vw,5rem);line-height:1;margin:0}h2{font-size:1.5rem;margin:20px 0 0}
.wordmark{display:flex;align-items:baseline;gap:28px}.endorsement,.hex,figcaption{font-family:Mono,monospace}
header>p{font-size:1.25rem}p{max-width:70ch}a{color:inherit;text-underline-offset:.2em}
a:hover{text-decoration-thickness:2px}a:focus-visible{outline:3px solid #AF3029;outline-offset:5px}
::selection{background:#E6C6C1}.studies{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));
gap:36px;margin:48px 0 64px}.large{display:block;width:100%;max-width:240px;height:auto}
.hex{font-size:.875rem;margin:4px 0 28px}.samples,.family{display:flex;align-items:end;gap:24px}
.family{flex-wrap:wrap;gap:24px 48px;margin:24px 0 40px}figure{margin:0}figure img{display:block}
figcaption{font-size:11px;margin-top:8px}footer{margin-top:40px;font-size:.925rem}
nav{display:flex;flex-wrap:wrap;gap:12px 24px}
@media(max-width:1050px){.studies{grid-template-columns:repeat(2,minmax(0,1fr));gap:48px}}
@media(max-width:600px){body{padding:28px 22px}.wordmark{gap:20px}.endorsement{font-size:.875rem}
.studies{grid-template-columns:1fr}.family{gap:24px 32px}}
</style></head><body>
<header><div class="wordmark"><h1>kora</h1><span class="endorsement">by kafkade</span></div>
<p>Burnt umber. Four shape colours.</p>
<p>The tile, ember, silhouette and spacing are identical. Only the main shape changes.
Paper is the control; the other three explore warmer and cooler fills.</p>
<nav aria-label="Study downloads"><a href="shape-colours.png">Rendered comparison</a>
<a href="../04-c-refinement/preview.html#reserve">A, kept in reserve</a></nav></header>
<main><div class="studies">""" + "".join(studies) + """</div>
<section><h2>Beside the family</h2><div class="family">""" + family + """</div></section>
<p>Burnt umber is the preferred starting point, not a registered colour.
The ember stays #AF3029. Its clearance remains genuinely transparent.</p>
<p>These are light-icon studies. Coloured shapes depart from the family's usual paper/ink
light-icon treatment; they are proposals, not a change to the shared rules.
Dark and tinted appearances are not being selected here.</p></main>
<footer><p>Numerical contrast is a guardrail, not proof that the colours feel distinct.
The owner found orange and ember too similar despite the previous paper seat.</p>
<nav aria-label="Exploration history"><a href="../04-c-refinement/preview.html">Earlier tile trials</a>
<a href="README.md">Notes and measured contrast</a></nav></footer></body></html>
""")


def main():
    measurements = []
    for key, (name, colour) in COLOURS.items():
        shape_ratio, dot_ratio = ratio(colour, TILE), ratio(EMBER, colour)
        if shape_ratio < 6 or dot_ratio < 2.5:
            raise ValueError(f"{name} loses the shape or ember contrast guardrail")
        (HERE / f"c-{key}.svg").write_text(c.svg(c.definitions() + icon(colour)) + "\n")
        measurements.append({
            "name": name, "shape": colour, "shape_on_tile": round(shape_ratio, 2),
            "ember_against_shape": round(dot_ratio, 2),
        })
    (HERE / "contrast.json").write_text(json.dumps({
        "tile": TILE, "ember": EMBER,
        "geometry_source": "../04-c-refinement/build.py",
        "geometry_source_sha256": hashlib.sha256(GEOMETRY.read_bytes()).hexdigest(),
        "studies": measurements,
        "note": "The ember has transparent clearance; ratios do not prove perceptual separation.",
    }, indent=2) + "\n")
    board()
    preview()


if __name__ == "__main__":
    main()
