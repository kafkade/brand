# Branding a new kafkade app

The steps and lessons from brega, toku, fond, ldgr, rook, kento, and cork. Every round of those seven is
archived in [`explorations/`](../explorations/).

## 1. Product truth first

- Write or update the app's `PRODUCT.md`: users, purpose, positioning, and brand
  commitments (lowercase name, the family rules in [app-system.md](app-system.md)).
- Confirm what the mark should carry (the name's meaning, the product's core idea, or
  neither) before drawing anything. For fond, not settling this cost five rounds.
- Shortlist colours from the [registry](colour-registry.md)'s candidates before any
  concepts. Draw on a neutral tile, but try the strongest options on the shortlisted
  colours before locking the shape; the final choice comes in step 4.

## 2. Concept round

- **10–20 options, drawn as exact SVG on the 1024 grid.** Image models drift off the
  rules (stroke weights, dot size, cartoonish finish); hand-drawn SVG keeps the
  comparison fair and goes straight into the final build.
- Show every option **beside the siblings** and at **60, 29, and 16 px**.
- Mark weak options honestly and say what they read as.
- Spread the ideas across several families (objects, notation, typography, the
  product's mechanism) instead of variations of one.

## 3. Pitfalls seen so far

| Pitfall | Seen in |
| --- | --- |
| Literal concepts turn into diagrams | fond's "browned bits in a pan" round |
| A circle with a diagonal handle reads as a magnifying glass | fond's skillets, spoons |
| Ember vanishes on mid-tone tiles | toku teal, fond olive (1.0 : 1) |
| Marks read as other icons at 16 px | remote (toku tategaki), plunger, bird, dynamite, slider |
| Decorative cultural references feel touristy | brega's Latin round |
| Tilted perspective breaks the perfect-circle dot | fond's tilted pan |
| Detailed illustrative scenes are too busy for an icon | fond round 6 |
| Building on the app's initial letter reads as other letters (P, ?, T) | rook round 1 |
| Dropping the dot's ring in dark and tinted makes the mark look loose; set the dot into the glyph with a cut-out | rook's final build |
| Hue alone misjudges closeness to a sibling; compare lightness and saturation too | rook round 6 |
| A mark that needs its meaning explained (a printer's registration corner) doesn't land; reach for what the product does | kento round 1 |
| A stroke that starts inside a ringed ball covers the dot and fills the cut-out; mask it to the ring's outside | kento round 3 |
| A bottle neck or a doorway with the dot inside reads as a figure (a head and shoulders) | cork rounds 1–2 |
| A diagonal stroke through a dot reads as a "no" sign; a dot at a stroke's end reads as a magnifying glass | cork rounds 2–3 |
| A neutral tile beside sumi reads as kento's twin; measure the pair, not each tile | cork round 4 |
| A painted tile-coloured disc fakes a cut-out and breaks on glass and tinted; cut the stroke itself | cork's final build |

## 4. Refine

- Lock the shape on one neutral colour, then try colours with the same geometry.
- Check glyph contrast (about 6 : 1) and the dot rule with `tools/contrast.py`.
- Decide the dark and tinted appearances.

## 5. Build

- Copy an existing app's `brand/build.py` and `requirements.txt`, replace the glyph
  function, colours, and copy, and run it (see the app's "Regenerating" section). The
  shared parts (tile, wordmark, lockups, app icons, banner, preview, fonts) come from
  [`kafkade_brand`](../kafkade_brand/README.md), pinned by commit.
- Export PNGs: 1024 px light, dark, and tinted app icons (no alpha) and the
  1280 × 640 social banner.
- Check that two runs of `build.py` produce identical files.
- Link the app's guidelines to this repo, and its Colour section to the
  [colour registry](colour-registry.md) page, quoting figures from `tools/contrast.py`.
  Register the colour as the [registry](colour-registry.md) describes, and add the app to
  [app-system.md](app-system.md) and the registry's list of app guidelines.

## 6. Roll out

- **App repo:** issues for the app icon and accent colour, display name, and
  onboarding; README lockup; social preview uploaded in repository settings (no API).
- **kafkade/app-sites:** a milestone and issues for the app's site.
- **kafkade/kafkade.com:** add the app's tile colour to the "kafkade apps" table in
  `brand/brand-guidelines.md`. When the app joins **Now building** in
  `src/data/projects.ts`, set its `tile` (darkened if white text fails AA) and
  `icon: '/apps/<app>.svg'`, and copy `brand/assets/<app>-icon-light.svg` to
  `public/apps/<app>.svg`.
- **kafkade/github-infra:** the app's labels, and `homepage_url` once the site is live.
  A new repository created by OpenTofu needs apply, then
  `scripts/bootstrap.sh --repo <name>` (GitHub pre-creates default labels), then apply
  again.
