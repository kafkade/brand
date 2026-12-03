"""Shared generator for kafkade app brand assets.

Each app's brand/build.py defines its glyph, colours, and copy as an App, then calls
build(app). See kafkade_brand/README.md.
"""
import math
import shutil
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

__all__ = ["App", "C", "TILE", "build", "circle_path", "squircle", "svg"]

# Installed wheels carry the fonts inside the package; a source checkout reads the
# repository's canonical fonts/ folder.
_HERE = Path(__file__).resolve().parent
FONTS = _HERE / "fonts" if (_HERE / "fonts").is_dir() else _HERE.parent / "fonts"

C = {
    "paper": "#FFFCF0", "paper2": "#F2F0E5", "hair": "#DAD8CE", "ink": "#1C1B1A",
    "ink2": "#282726", "muted": "#6F6E69",
    "ember": "#AF3029", "emberDark": "#D14D41", "night": "#100F0F", "night2": "#1C1B1A",
}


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


def circle_path(cx, cy, r):
    return (f"M{cx - r:.1f} {cy:.1f} A{r} {r} 0 1 0 {cx + r:.1f} {cy:.1f} "
            f"A{r} {r} 0 1 0 {cx - r:.1f} {cy:.1f} Z")


def svg(body, w=1024, h=1024, extra=""):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" {extra}>{body}</svg>'


@dataclass
class App:
    """Everything that differs between apps. Copy fields are inserted into the preview
    page as HTML."""
    name: str
    root: Path
    glyph: Callable[..., str]           # glyph(ink, dot, ink_opacity=1.0, shadow=False)
    tile: str                           # light tile colour
    tile_light: str                     # glyph colour on the dark tile
    tile_name: str                      # CSS and lockup name, e.g. "purple"
    dimensional: tuple                  # gradient top, bottom, lift shadow colour
    lockups: list                       # (key, icon variant, ink, sub, stacked)
    layers: dict                        # Icon Composer layer file name -> SVG body
    tinted_body: str                    # tinted preview glyph using var(--tfg)
    swatches: list                      # (name, hex, role, text colour)
    tints: list                         # (name, foreground, background)
    tagline: str
    ascender: str                       # glyph whose top sets the wordmark height
    descender: str                      # letters whose lowest point sets the baseline drop
    hero: str
    hero_alt: str
    hero_shadow: str
    clear_gradient: tuple               # three colours behind the clear appearance
    appear_lead: str
    light_caption: str
    dark_caption: str
    sizes_lead: str
    construction: str                   # the construction <svg>
    rules: str                          # <li> items
    palette_lead: str
    light: tuple = (C["paper"], C["ember"])   # glyph ink and dot on the light tile
    dark_dot: str = C["emberDark"]
    extra: dict = field(default_factory=dict)


def _font(name, weight=None):
    f = TTFont(FONTS / name)
    if weight and "fvar" in f:
        f = instancer.instantiateVariableFont(f, {"wght": weight})
    return f


def build(app: App):
    N = app.name
    ROOT = Path(app.root)
    OUT = ROOT / "assets"
    OUT.mkdir(exist_ok=True)
    SOCIAL = ROOT / "social"
    SOCIAL.mkdir(exist_ok=True)
    glyph = app.glyph

    # Fonts are outputs: copied from the one canonical set so the folder is self-contained.
    (ROOT / "fonts").mkdir(exist_ok=True)
    for f in sorted(FONTS.iterdir()):
        if f.suffix in (".woff2", ".css", ".txt"):
            shutil.copyfile(f, ROOT / "fonts" / f.name)

    top, bottom, flood = app.dimensional
    defs_dim = (
        '<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bottom}"/></linearGradient>'
        '<linearGradient id="hl" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0" stop-color="#fff" stop-opacity=".35"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/></linearGradient>'
        '<filter id="lift" x="-20%" y="-20%" width="140%" height="150%">'
        f'<feDropShadow dx="0" dy="10" stdDeviation="12" flood-color="{flood}" flood-opacity=".4"/></filter></defs>'
    )
    ink_l, dot_l = app.light
    icons = {
        "light": f'<path d="{TILE}" fill="{app.tile}"/>' + glyph(ink_l, dot_l),
        "dark": f'<path d="{TILE}" fill="{C["night2"]}"/>' + glyph(app.tile_light, app.dark_dot),
        "tinted": f'<path d="{TILE}" fill="#2B2A29"/>' + glyph("#D6D4CC", "#F4F2EA", ink_opacity=0.82),
        "dimensional": defs_dim + f'<path d="{TILE}" fill="url(#g)"/>'
        f'<path d="{TILE}" fill="none" stroke="url(#hl)" stroke-width="6"/>'
        + glyph(ink_l, dot_l, shadow=True),
    }
    for name, body in icons.items():
        (OUT / f"{N}-icon-{name}.svg").write_text(svg(body))
    (OUT / f"{N}-glyph.svg").write_text(svg(glyph("#000", "#000")))

    # --- Outlined wordmark: Space Grotesk 600, tracking -0.02em -----------------
    font = _font("space-grotesk-latin.woff2", 600)
    gs = font.getGlyphSet()
    cmap = font.getBestCmap()
    upm = font["head"].unitsPerEm
    hmtx = font["hmtx"]
    ASC = font["OS/2"].sCapHeight

    def word_path(text, tracking=-0.02):
        pen = SVGPathPen(gs)
        x = 0.0
        for ch in text:
            g = cmap[ord(ch)]
            gs[g].draw(TransformPen(pen, (1, 0, 0, -1, x, 0)))
            x += hmtx[g][0] + tracking * upm
        x -= tracking * upm
        return pen.getCommands(), x

    WORD, WORD_W = word_path(N)
    B_TOP = font["glyf"][app.ascender].yMax if "glyf" in font else ASC
    G_BOT = min(font["glyf"][c].yMin for c in app.descender) if "glyf" in font else 0

    mono = _font("ibm-plex-mono-500-latin.woff2")
    mgs, mcmap, mhm, mupm = mono.getGlyphSet(), mono.getBestCmap(), mono["hmtx"], mono["head"].unitsPerEm

    def endorse(x, y, size, fill, anchor="start"):
        pen = SVGPathPen(mgs)
        cx = 0.0
        tr = 0.04 * mupm
        for ch in "by kafkade":
            g = mcmap[ord(ch)]
            mgs[g].draw(TransformPen(pen, (1, 0, 0, -1, cx, 0)))
            cx += mhm[g][0] + tr
        cx -= tr
        s = size / mupm
        if anchor == "middle":
            x -= cx * s / 2
        return f'<path d="{pen.getCommands()}" fill="{fill}" transform="translate({x:.1f} {y:.1f}) scale({s:.5f})"/>'

    def wordmark(fill, height=100):
        """Wordmark scaled so ascender-to-baseline == height; returns (svg-group, width)."""
        s = height / B_TOP
        g = f'<path d="{WORD}" fill="{fill}" transform="scale({s:.5f})"/>'
        return g, WORD_W * s, s

    def lockup(variant, ink, sub=None, stacked=False):
        icon = icons[variant]
        if not stacked:
            ih = 220
            wh = ih * 0.62  # ascender height relative to icon
            wm, ww, s = wordmark(ink, wh)
            gap = ih * 0.22
            base = ih / 2 + wh / 2 - (wh * 0.08)
            w = ih + gap + ww
            h = ih + (60 if sub else 0)
            body = (f'<svg x="0" y="0" width="{ih}" height="{ih}" viewBox="0 0 1024 1024">{icon}</svg>'
                    f'<g transform="translate({ih + gap:.1f} {base:.1f})">{wm}</g>')
            if sub:
                d = -G_BOT * s
                body += endorse(ih + gap + 4, base + d + 40, 26, sub)
                h = base + d + 50
            return svg(body, round(w + 4), round(h))
        ih = 260
        wh = 96
        wm, ww, s = wordmark(ink, wh)
        w = max(ih, ww)
        body = (f'<svg x="{(w - ih) / 2:.1f}" y="0" width="{ih}" height="{ih}" viewBox="0 0 1024 1024">{icon}</svg>'
                f'<g transform="translate({(w - ww) / 2:.1f} {ih + 48 + wh:.1f})">{wm}</g>')
        h = ih + 48 + wh + (-G_BOT * s) + 6
        if sub:
            body += endorse(w / 2, h + 34, 24, sub, "middle")
            h += 46
        return svg(body, round(w), round(h))

    for key, variant, ink, sub, stacked in app.lockups:
        (OUT / f"{N}-lockup-{key}.svg").write_text(lockup(variant, ink, sub, stacked=stacked))
    wm_ink, ww, _ = wordmark(C["ink"], 100)
    (OUT / f"{N}-wordmark.svg").write_text(svg(f'<g transform="translate(0 100)">{wm_ink}</g>', round(ww), 100 + 40))

    # --- App icon sources (full-bleed; the OS applies the mask) ---------------------
    APP = OUT / "app-icon"
    (APP / "layers").mkdir(parents=True, exist_ok=True)
    full = {"light": (app.tile, ink_l, dot_l, 1.0),
            "dark": (C["night2"], app.tile_light, app.dark_dot, 1.0),
            "tinted": ("#000000", "#D6D4CC", "#F4F2EA", 0.82)}
    for name, (bg, ink, dot, op) in full.items():
        (APP / f"{N}-appicon-{name}-1024.svg").write_text(
            svg(f'<rect width="1024" height="1024" fill="{bg}"/>' + glyph(ink, dot, op)))
    for fname, body in app.layers.items():
        (APP / "layers" / fname).write_text(svg(body))

    # --- Social banner (GitHub social preview, 1280x640) ---------------------------
    sans = _font("ibm-plex-sans-latin.woff2", 400)
    sgs, scmap, shm, supm = sans.getGlyphSet(), sans.getBestCmap(), sans["hmtx"], sans["head"].unitsPerEm

    def sans_line(text, x, y, size, fill):
        pen = SVGPathPen(sgs)
        cx = 0.0
        for ch in text:
            g = scmap[ord(ch)]
            sgs[g].draw(TransformPen(pen, (1, 0, 0, -1, cx, 0)))
            cx += shm[g][0]
        s = size / supm
        return f'<path d="{pen.getCommands()}" fill="{fill}" transform="translate({x - cx * s / 2:.1f} {y:.1f}) scale({s:.5f})"/>'

    BW, BH = 1280, 640
    ih = 180
    wm, ww, _ = wordmark(C["ink"], ih * 0.62)
    gap = ih * 0.22
    lx = (BW - (ih + gap + ww)) / 2
    ly = 190
    banner = (
        f'<rect width="{BW}" height="{BH}" fill="{C["paper"]}"/>'
        f'<svg x="{lx:.1f}" y="{ly}" width="{ih}" height="{ih}" viewBox="0 0 1024 1024">{icons["light"]}</svg>'
        f'<g transform="translate({lx + ih + gap:.1f} {ly + ih / 2 + ih * 0.31 - ih * 0.05:.1f})">{wm}</g>'
        + sans_line(app.tagline, BW / 2, 470, 30, "#575653")
        + endorse(BW / 2, 545, 22, C["muted"], "middle")
    )
    (SOCIAL / "banner-github-1280x640.svg").write_text(svg(banner, BW, BH))

    (ROOT / "preview.html").write_text(_page(app, OUT, SOCIAL, ROOT))
    print("ok", sorted(p.name for p in OUT.glob("*.svg")))


def _page(app, OUT, SOCIAL, ROOT):
    N, T = app.name, app.tile_name
    glyph = app.glyph

    def icon_img(name, px, alt):
        return f'<img src="assets/{N}-icon-{name}.svg" width="{px}" height="{px}" alt="{alt}">'

    sizes = "".join(
        f'<li><span class="sz" style="--s:{p}px">{icon_img("light", p, f"{N} icon at {p} points")}</span><code>{p}</code></li>'
        for p in (180, 120, 64, 40, 29, 20, 16)
    )
    sw = "".join(
        f'<li><span class="chip" style="background:{h}"></span><b>{n}</b><code>{h}</code><small>{r}</small></li>'
        for n, h, r, _ in app.swatches
    )
    tint_btns = "".join(
        f'<button type="button" data-fg="{fg}" data-bg="{bg}" aria-pressed="{str(i == 0).lower()}">'
        f'<span style="background:{fg}"></span>{n}</button>' for i, (n, fg, bg) in enumerate(app.tints)
    )
    tinted_inline = svg(
        f'<path d="{TILE}" style="fill:var(--tbg,#2B2A29)"/>' + app.tinted_body,
        extra=f'role="img" aria-label="{N} icon, tinted appearance" class="tinted-svg"')
    clear_inline = svg(
        f'<path d="{TILE}" fill="rgba(255,255,255,.16)" stroke="rgba(255,255,255,.55)" stroke-width="5"/>'
        + glyph("rgba(255,252,240,.95)", "rgba(255,252,240,.95)"),
        extra=f'role="img" aria-label="{N} icon, clear appearance"')
    g1, g2, g3 = app.clear_gradient
    files = "".join(
        f'<li><a href="{p.relative_to(ROOT).as_posix()}" download>{p.relative_to(ROOT).as_posix()}</a></li>'
        for p in sorted([*OUT.rglob("*.svg"), *SOCIAL.glob("*")]))

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{N} · icon and wordmark</title>
<link rel="icon" href="assets/{N}-icon-light.svg">
<link rel="stylesheet" href="fonts/fonts.css">
<style>
:root {{
  --paper:{C["paper"]}; --paper2:{C["paper2"]}; --hair:{C["hair"]}; --ink:{C["ink"]};
  --ink2:#575653; --muted:#5F5E59; --{T}:{app.tile}; --ember:{C["ember"]};
  --night:{C["night"]}; --night2:{C["night2"]};
  --display:"Space Grotesk",ui-sans-serif,sans-serif; --body:"IBM Plex Sans",ui-sans-serif,sans-serif;
  --mono:"IBM Plex Mono",ui-monospace,monospace;
}}
* {{ box-sizing:border-box }}
html {{ background:var(--paper); color:var(--ink); scrollbar-color:var(--hair) transparent }}
body {{ margin:0; font:16px/1.6 var(--body); -webkit-font-smoothing:antialiased }}
::selection {{ background:var(--{T}); color:var(--paper) }}
:focus-visible {{ outline:2px solid var(--ember); outline-offset:3px; border-radius:4px }}
a {{ color:inherit; text-underline-offset:.2em; text-decoration-color:var(--ember) }}
code {{ font:500 12px/1 var(--mono); color:var(--muted); font-variant-numeric:tabular-nums }}
.wrap {{ max-width:1120px; margin:0 auto; padding:0 32px }}
section {{ padding:88px 0; border-top:1px solid var(--hair) }}
h1,h2 {{ font-family:var(--display); font-weight:600; letter-spacing:-.02em; text-wrap:balance; margin:0 }}
h2 {{ font-size:30px; line-height:1.15; margin-bottom:12px }}
.lead {{ color:var(--ink2); max-width:62ch; margin:0 0 40px }}

/* hero */
.hero {{ display:grid; grid-template-columns:minmax(0,1.1fr) minmax(0,1fr); gap:64px; align-items:center; padding:96px 0 104px }}
.hero-icon {{ width:min(100%,420px); aspect-ratio:1; justify-self:center; filter:drop-shadow(0 28px 40px {app.hero_shadow}) drop-shadow(0 4px 8px rgba(28,27,26,.12)) }}
.hero h1 img {{ height:clamp(64px,9vw,112px); width:auto; display:block }}
.hero p {{ font-size:19px; line-height:1.55; color:var(--ink2); max-width:40ch; margin:28px 0 0 }}
.hero .by {{ font:500 13px var(--mono); color:var(--muted); letter-spacing:.04em; margin-top:20px }}
.hero .by b {{ color:var(--ember); font-weight:500 }}

/* appearances */
.appear {{ display:grid; grid-template-columns:repeat(4,minmax(0,1fr)); gap:16px }}
.pane {{ border-radius:16px; padding:36px 24px 22px; display:flex; flex-direction:column; align-items:center; gap:22px; min-height:300px; justify-content:space-between }}
.pane svg, .pane img {{ width:min(100%,148px); height:auto; filter:drop-shadow(0 12px 18px rgba(0,0,0,.18)) }}
.pane figcaption {{ text-align:center }}
.pane figcaption b {{ display:block; font:600 16px var(--display) }}
.pane figcaption small {{ font-size:13px }}
.p-light {{ background:var(--paper2) }} .p-light small {{ color:var(--muted) }}
.p-dark {{ background:var(--night); color:#CECDC3 }} .p-dark small {{ color:#878580 }}
.p-tint {{ background:#161514; color:#CECDC3; transition:background .5s cubic-bezier(.16,1,.3,1) }} .p-tint small {{ color:#878580 }}
.p-clear {{ color:var(--paper); background:
   radial-gradient(120% 90% at 15% 10%, {g1} 0, transparent 55%),
   radial-gradient(90% 80% at 90% 90%, {g2} 0, transparent 60%),
   linear-gradient(160deg,{g3},#100F0F) }}
.p-clear svg {{ backdrop-filter:blur(18px) saturate(1.4); -webkit-backdrop-filter:blur(18px) saturate(1.4); border-radius:23% }}
.p-clear small {{ color:rgba(255,252,240,.75) }}
.tints {{ display:flex; flex-wrap:wrap; gap:6px; justify-content:center }}
.tints button {{ all:unset; cursor:pointer; display:inline-flex; align-items:center; gap:6px; font:500 11.5px var(--mono); color:#B7B5AC; padding:5px 9px; border-radius:999px; border:1px solid #343331; transition:border-color .2s, color .2s }}
.tints button span {{ width:9px; height:9px; border-radius:50% }}
.tints button:hover {{ color:#fff }}
.tints button[aria-pressed=true] {{ color:#fff; border-color:#878580 }}
.tints button:focus-visible {{ outline:2px solid var(--ember) }}
.tinted-svg path, .tinted-svg circle {{ transition:fill .5s cubic-bezier(.16,1,.3,1), stroke .5s cubic-bezier(.16,1,.3,1) }}

/* finish */
.finish {{ display:grid; grid-template-columns:1fr 1fr; gap:16px }}
.finish figure {{ margin:0; background:var(--paper2); border-radius:16px; padding:48px 32px 28px; text-align:center }}
.finish img {{ width:min(100%,240px); height:auto }}
.finish figcaption {{ margin-top:24px }} .finish b {{ font:600 16px var(--display); display:block }} .finish small {{ color:var(--muted); font-size:13.5px }}

/* sizes */
.sizes {{ list-style:none; padding:0; margin:0; display:flex; align-items:flex-end; gap:36px 28px; flex-wrap:wrap }}
.sizes li {{ display:flex; flex-direction:column; align-items:center; gap:12px }}
.sizes .sz {{ display:grid; place-items:end center }}
.sizes .sz img {{ width:var(--s); height:var(--s) }}

/* glyph + construction */
.construct {{ display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1fr); gap:48px; align-items:center }}
.construct figure {{ margin:0 }}
.construct svg {{ width:100%; height:auto; display:block }}
.rules {{ margin:0; padding:0; list-style:none; display:grid; gap:18px }}
.rules li {{ padding-top:18px; border-top:1px solid var(--hair) }}
.rules b {{ font:600 16px var(--display); display:block; margin-bottom:2px }}
.rules span {{ color:var(--ink2); font-size:15px }}
.glyphs {{ display:flex; gap:16px; margin-top:28px }}
.glyphs div {{ flex:1; border-radius:12px; display:grid; place-items:center; padding:26px 0 }}
.glyphs img {{ width:72px }}

/* lockups */
.lockups {{ display:grid; grid-template-columns:1.4fr 1fr; gap:16px }}
.lk {{ border-radius:16px; display:grid; place-items:center; padding:64px 40px; min-height:300px }}
.lk img {{ max-width:100%; height:auto }}
.lk.h img {{ width:min(100%,460px) }} .lk.s img {{ width:min(100%,210px) }}
.lk.paper {{ background:var(--paper2) }} .lk.night {{ background:var(--night) }} .lk.{T} {{ background:var(--{T}) }}
.lk-wide {{ grid-column:1/-1; display:grid; grid-template-columns:1fr 1fr; gap:16px }}
.lk.wm img {{ width:min(100%,300px) }}

/* palette */
.palette {{ list-style:none; padding:0; margin:0; display:grid; grid-template-columns:repeat(6,minmax(0,1fr)); gap:16px }}
.palette li {{ display:flex; flex-direction:column; gap:4px }}
.chip {{ aspect-ratio:1.2; border-radius:12px; box-shadow:inset 0 0 0 1px rgba(28,27,26,.08); margin-bottom:10px }}
.palette b {{ font:600 15px var(--display) }}
.palette small {{ color:var(--muted); font-size:13px }}

/* downloads */
.dl {{ columns:3; gap:32px; padding:0; margin:0; list-style:none }}
.dl li {{ break-inside:avoid; padding:10px 0; border-top:1px solid var(--hair); font-size:15px }}
footer {{ padding:40px 0 64px; border-top:1px solid var(--hair); font:13px var(--mono); color:var(--muted) }}

@media (max-width:900px) {{
  .hero, .construct {{ grid-template-columns:1fr }} .hero {{ padding-top:56px; gap:40px }}
  .appear {{ grid-template-columns:1fr 1fr }} .palette {{ grid-template-columns:repeat(3,1fr) }}
  .lockups, .lk-wide {{ grid-template-columns:1fr }} .dl {{ columns:1 }}
}}
@media (max-width:520px) {{ .appear, .finish {{ grid-template-columns:1fr }} .wrap {{ padding:0 20px }} .sizes {{ gap:20px }} }}

@media (prefers-reduced-motion:no-preference) {{
  .hero-icon {{ animation:arrive 1.1s cubic-bezier(.16,1,.3,1) both }}
  @keyframes arrive {{ from {{ transform:translateY(14px) scale(.97); filter:blur(6px) }} }}
}}
</style>
</head>
<body>
<div class="wrap">

<header class="hero">
  <div>
    <h1><img src="assets/{N}-wordmark.svg" alt="{N}"></h1>
    <p>{app.hero}</p>
    <p class="by">a kafkade app · the <b>ember dot</b> is the family signature</p>
  </div>
  <img class="hero-icon" src="assets/{N}-icon-light.svg" alt="{app.hero_alt}">
</header>

<section>
  <h2>iOS 26 appearances</h2>
  <p class="lead">{app.appear_lead}</p>
  <div class="appear">
    <figure class="pane p-light">{icon_img("light", 148, "Light appearance")}<figcaption><b>Light</b><small>{app.light_caption}</small></figcaption></figure>
    <figure class="pane p-dark">{icon_img("dark", 148, "Dark appearance")}<figcaption><b>Dark</b><small>{app.dark_caption}</small></figcaption></figure>
    <figure class="pane p-tint" id="tintPane">{tinted_inline}<div class="tints" role="group" aria-label="Tint colour">{tint_btns}</div><figcaption><b>Tinted</b><small>dot carries the highlight</small></figcaption></figure>
    <figure class="pane p-clear">{clear_inline}<figcaption><b>Clear</b><small>glass over the wallpaper</small></figcaption></figure>
  </div>
</section>

<section>
  <h2>Finish</h2>
  <p class="lead">Flat is the master and the source for every other size. The dimensional finish adds a soft top light and a short lift under the glyph, the way Apple's own icons sit on the Home Screen; use it only for the full-colour app icon.</p>
  <div class="finish">
    <figure>{icon_img("light", 240, "Flat finish")}<figcaption><b>Flat</b><small>master · marketing · small sizes</small></figcaption></figure>
    <figure>{icon_img("dimensional", 240, "Dimensional finish")}<figcaption><b>Dimensional</b><small>Home Screen · Dock · App Store</small></figcaption></figure>
  </div>
</section>

<section>
  <h2>Sizes</h2>
  <p class="lead">{app.sizes_lead}</p>
  <ul class="sizes">{sizes}</ul>
</section>

<section>
  <div class="construct">
    <figure>
      {app.construction}
    </figure>
    <div>
      <h2>Construction</h2>
      <ul class="rules">
        {app.rules}
        <li><b>Clear space</b><span>Keep at least one dot-diameter clear around any lockup.</span></li>
      </ul>
      <div class="glyphs">
        <div style="background:var(--paper2)"><img src="assets/{N}-glyph.svg" alt="Glyph in black, for menu bar and template use"></div>
        <div style="background:var(--night)"><img src="assets/{N}-glyph.svg" alt="Glyph reversed" style="filter:invert(1)"></div>
      </div>
    </div>
  </div>
</section>

<section>
  <h2>Wordmark lockups</h2>
  <p class="lead">Space Grotesk semibold, lowercase, tracked tight at -0.02em: the same voice as kafkade.com. The wordmark is outlined, so it renders the same everywhere. "by kafkade" is the endorsement line, set in IBM Plex Mono.</p>
  <div class="lockups">
    <div class="lk h paper"><img src="assets/{N}-lockup-horizontal-paper.svg" alt="Horizontal lockup on paper"></div>
    <div class="lk s paper"><img src="assets/{N}-lockup-stacked-paper.svg" alt="Stacked lockup on paper"></div>
    <div class="lk h night"><img src="assets/{N}-lockup-horizontal-night.svg" alt="Horizontal lockup on night"></div>
    <div class="lk s night"><img src="assets/{N}-lockup-stacked-night.svg" alt="Stacked lockup on night"></div>
    <div class="lk-wide">
      <div class="lk h {T}"><img src="assets/{N}-lockup-horizontal-{T}.svg" alt="Horizontal lockup on {T}, dark icon"></div>
      <div class="lk wm paper"><img src="assets/{N}-wordmark.svg" alt="Wordmark only"></div>
    </div>
  </div>
</section>

<section>
  <h2>Palette</h2>
  <p class="lead">{app.palette_lead}</p>
  <ul class="palette">{sw}</ul>
</section>

<section>
  <h2>Files</h2>
  <p class="lead">Every asset on this page is a standalone SVG in <code>assets/</code>, drawn on a 1024-unit grid. Usage rules: <a href="brand-guidelines.md">brand-guidelines.md</a>.</p>
  <ul class="dl">
    {files}
  </ul>
</section>

</div>
<footer><div class="wrap">{N} · a kafkade app</div></footer>
<script>
const pane = document.getElementById('tintPane');
pane.querySelectorAll('.tints button').forEach(b => b.addEventListener('click', () => {{
  pane.querySelectorAll('.tints button').forEach(x => x.setAttribute('aria-pressed', x === b));
  pane.style.setProperty('--tfg', b.dataset.fg);
  pane.style.setProperty('--tbg', b.dataset.bg);
  pane.style.background = `color-mix(in oklab, ${{b.dataset.bg}} 70%, #000)`;
}}));
</script>
</body>
</html>
"""
