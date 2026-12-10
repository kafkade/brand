# kora round 2: new directions

The owner rejected every round-one concept. This is a reset, not a shortlist from
that round: cut silhouettes, square-terminal geometry and a carved disc replace
the bent-path-and-ringed-ball approach.

Open [the interactive preview](preview.html), [concept sheet](contact-sheet.png),
[colour trials](colour-study.png) or [actual-size checks](size-checks.png).
From the sibling kora checkout, `open brand/preview.html` opens a local launcher.

| Study | Construction | Dot role | Honest risk |
| --- | --- | --- | --- |
| splice | Angular continuous audio strip | The join in the strip | Abstract ribbon or audio editing |
| episode | Offset square-terminal stack | The active episode | Windows, photos or a generic library |
| chapter | Carved, asymmetric time disc | A held listening point | Dial, chart or record |

These are exploratory metaphors, not features implemented in kora. No mark or
colour is selected. Three materially different constructions replace another
10-20-option broad pass: adding filler after the rejected twelve would not help.
All seven current siblings are shown for optical comparison.

## Construction and appearances

Exact SVG on the shared 1024 grid. The ember radius is 102; a true radius-122
cut-out separates it from the glyph. No tile-coloured disc fakes transparency.
The neutral ground is temporary graphite, not a proposed third neutral app.

The same geometry appears on unassigned purple, magenta and deep-orange tiles.
Paper-on-tile contrast is respectively 7.6 : 1, 6.5 : 1 and 6.3 : 1, from the
[colour registry](../../../docs/colour-registry.md). Each hue needs paper around
the ember because dot-on-tile contrast is only 1.0-1.2 : 1.

Dark uses night `#1C1B1A`, a provisional light-purple glyph `#C4B5E5` and bright
ember `#D14D41`. Tinted uses `#D6D4CC` with the brighter dot `#F4F2EA`. These are
legibility studies, not approved Apple assets. One-ink output tests the cut-out
without a colour distinction. Its tile deliberately disappears on paper to show
the glyph alone. Exact 60/29/16 px samples remain available.

The diagonal waist and carved-disc bridge keep at least 64 units of paper around
the cut-out: one pixel at 16 px. The geometry tests sample the required clearance
and check vertical balance. These catch the pinched walls and high disc placement
found in the independent implementation review.

## Regenerating

From the central brand repository, with its existing fontTools dependency:

```sh
PYTHONPATH=. python3 explorations/kora/02-new-directions/build.py
PYTHONPATH=. python3 -m unittest discover -s explorations/kora/02-new-directions -p 'test_*.py'
```

`build.py` is the source. It uses `TILE`, `circle_path`, `svg` and the internal
`_font` helper from the current `kafkade_brand` checkout. Canonical fontTools
outlines make the boards independent of installed fonts; the HTML loads the
canonical OFL font files. `rsvg-convert` renders the PNGs at the SVG dimensions.
The shared generator is not changed. Outputs contain no generated image-model
art, downloaded pictures or external font requests.

Do not edit round one. Its rejection is recorded only in the exploration indexes.
