# The kafkade app system

The rules every kafkade app follows, so brega, toku, fond, ldgr, rook, kento, cork, kora, and the next app
look like one family. Each app's own `brand/brand-guidelines.md` adds its mark and colour on
top of these rules. To brand a new app, follow the [playbook](playbook.md).

## Where it comes from

The app system grew out of the kafkade identity in kafkade.com's
[brand guidelines](https://github.com/kafkade/kafkade.com/blob/main/brand/brand-guidelines.md),
which link back here. The two are related but separate: kafkade.com is the personal
brand, and its beetle seal is kafkade's own mark, never part of an app mark. Apps are
endorsed in text, **by kafkade**.

- **Taken from kafkade.com:** the [Flexoki](https://stephango.com/flexoki) palette
  (paper `#FFFCF0`, and the dark surface `#1C1B1A` that became the night tile), ember `#AF3029` as the one accent with `#D14D41`
  on dark, Space Grotesk and IBM Plex, and lowercase names.
- **Added by the apps:** the ember dot, the rounded tile, and one colour per app.

The apps took these from the site's first design. The site's interface has since moved
to two styles with their own type and accents (kafkade.com's
[`DESIGN.md`](https://github.com/kafkade/kafkade.com/blob/main/DESIGN.md)); the app
system keeps Space Grotesk, IBM Plex, and `#D14D41`. A change to the site's design
doesn't change the apps.

## Names

- **All lowercase, everywhere:** the wordmark, the app's display name, docs, and prose
  (**brega**, **toku**, **fond**, **ldgr**, **rook**, **kento**, **cork**, **kora**), including at the start of a sentence, unless
  an app's guidelines state otherwise.
- The endorsement line is **by kafkade**, set in IBM Plex Mono.

## The ember dot

The family signature. Every mark contains one ember dot, and it always does a job in
the mark rather than sitting on it as decoration.

| App | The dot is… |
| --- | --- |
| brega | where you are, before the arrow to what's next |
| toku | set into the bowl of the pilcrow (¶) |
| fond | the fond at the centre of the pan |
| ldgr | the entry before the equals sign: the books balance |
| rook | the latest attempt, done, below the open earlier one in a start-repeat sign |
| kento | the second ball of a closing quotation mark: the passage you keep |
| cork | standing in the feed's scroll, holding it still |
| kora | the voice held within a listening fold |

- **Colour:** ember `#AF3029` on light grounds, bright ember `#D14D41` on dark ones.
- **Contrast rule:** ember is almost as light as mid-tone tiles (about 1 : 1 on teal and
  olive). Where the dot on the tile is under about 2.5 : 1, it sits on paper or inside a
  cut-out ring. On dark tiles (navy, night) use the bright ember with no ring. Check
  with `python3 tools/contrast.py`.
- **Size:** radius 100–104 on the 1024 grid, about twice the stroke.

## Geometry

- **Grid:** 1024 × 1024. The tile is a superellipse (exponent 5); the glyph stays within
  roughly 180–844 on both axes and is optically centred.
- **Stroke:** 96 units for the main stroke (brega's arrow, toku's stems, ldgr's bars,
  rook's bar; fond's handle is 104). Round caps unless the mark is typographic (toku's pilcrow is
  square).
- **One or two shapes**, three at most. Flat: no gradients, textures, or shadows,
  except the optional dimensional finish for marketing.
- **Small sizes:** every mark must read correctly at 16 px and must not look like
  another common icon there (magnifying glass, remote, slider, email).

## Weight and colour

- **One colour per app**, from the [colour registry](colour-registry.md). The colour is
  the tile; the glyph is paper or ink on it.
- **Two neutral tiles at most: one dark, one light.** kento's tile is sumi, the shared
  ink `#282726`, the dark neutral; cork's is stone `#B7B5AC` (Flexoki base-300), the light
  one, chosen by its owner over the remaining hues. A second neutral of the same
  lightness would blur the family: graphite beside sumi measured 1.4 : 1, closer than any
  pair of apps. Each neutral app keeps a dark glyph of its own (kento `#B7B5AC`, cork
  `#CECDC3`), since their dark appearances share the night tile. A third neutral app
  picks a hue.
- **Glyph contrast about 6 : 1 or more**, so the icons look equally strong side by
  side.
- **Dark appearance:** night tile `#1C1B1A`, the glyph in the app's light colour, the
  dot in bright ember.
- **Tinted appearance:** drawn by the system from luminance; the dot must stay the
  brightest element.

## Type

- **Wordmark:** Space Grotesk SemiBold, tracking −0.02em, outlined in the SVGs so it
  renders without the font installed.
- **Display:** Space Grotesk. **Body:** IBM Plex Sans. **Labels and code:** IBM Plex
  Mono.
- In apps, interface text uses the platform's system fonts; the brand faces are for the
  wordmark and marketing surfaces.
- Canonical font files and their OFL licences are in [`fonts/`](../fonts/).

## What every app ships

Each app keeps a `brand/` folder with the same shape:

| Path | Contents |
| --- | --- |
| `brand-guidelines.md` | The app's mark, colour, variations, and don'ts |
| `build.py` | The app's mark, colours, and copy; generates every SVG, the preview page, and `fonts/` through [`kafkade_brand`](../kafkade_brand/README.md). Edit it, not the outputs |
| `preview.html` | All variations side by side |
| `assets/` | Icons (light, dark, tinted, dimensional), glyph, wordmark, lockups |
| `assets/app-icon/` | Full-bleed 1024 px masters (no alpha) and Icon Composer layers |
| `social/` | 1280 × 640 GitHub social preview |

## Not allowed

- Category clichés (checkmarks, chef hats, crossed cutlery, dollar signs, piggy banks,
  rising charts, open books as the whole idea).
- Cartoonish, puffy, busy, or diagram-like marks; mountains and outdoor themes;
  decorative cultural references.
- Recolouring the dot, or putting it directly on a mid-tone tile.
- Another app's colour as a tile.

## The apps

| App | Mark | Guidelines |
| --- | --- | --- |
| brega | ember dot, then an arrow, on signal yellow | [kafkade/brega `brand/`](https://github.com/kafkade/brega/blob/main/brand/brand-guidelines.md) |
| toku | a pilcrow with the dot inset in its bowl, on deep teal | [kafkade/toku `brand/`](https://github.com/kafkade/toku/blob/main/brand/brand-guidelines.md) |
| fond | a pan from above with the dot inset at its centre, on deep olive | [kafkade/fond `brand/`](https://github.com/kafkade/fond/blob/main/brand/brand-guidelines.md) |
| ldgr | ember dot, then an equals sign, on navy | [kafkade/ldgr `brand/`](https://github.com/kafkade/ldgr/blob/main/brand/brand-guidelines.md) |
| rook | a bar, then an open ring above the dot (the start-repeat sign), on blue | [kafkade/rook `brand/`](https://github.com/kafkade/rook/blob/main/brand/brand-guidelines.md) |
| kento | a closing quotation mark whose second ball holds the dot, on sumi | [kafkade/kento `brand/`](https://github.com/kafkade/kento/blob/main/brand/brand-guidelines.md) |
| cork | a vertical line interrupted by the dot (the scroll, held), on stone | [kafkade/cork `brand/`](https://github.com/kafkade/cork/blob/main/brand/brand-guidelines.md) |
| kora | a listening curve opening into a fold around the voice, on burnt umber | [kafkade/kora `brand/`](https://github.com/kafkade/kora/blob/main/brand/brand-guidelines.md) |
