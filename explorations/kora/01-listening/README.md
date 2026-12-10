# kora: listening

First round, **not an approved logo**. The app keeps its name and joins the
existing kafkade visual world. Its mark should carry listening and returning to
one's place, not the musical instrument's cultural imagery or a feature checklist.

![Twelve unapproved kora marks with family references and small-size samples](contact-sheet.png)

[Interactive neutral/colour preview](preview.html) ·
[Exact vector sheet](contact-sheet.svg) · [Colour trials](colour-study.png)

## What to compare

| Mark | Dot's role | Weak reading |
| --- | --- | --- |
| 01 shelter | Listening point held by an open ear-like enclosure | Ear or open padlock |
| 02 cue-slot | A cue seated in an open slot | Bracket or switch |
| 03 return | A place retained when a listening path turns back | Return key or hook |
| 04 open-loop | The current point closes an incomplete loop | Power icon; overlap with audio-category marks |
| 05 phrase | A spoken phrase ends below a slur | Headphones or frown |
| 06 comma | A punctuation point with a short continuation | Quote or musical note |
| 07 held-line | Current position interrupts a continuous line | Slider; abstract |
| 08 spool | One reel is the active listening point | Cassette; retro |
| 09 k-joint | The joint of an open lowercase k | Letter recognition uncertain |
| 10 cue | A selected point inside a play wedge | Generic play button |
| 11 receiver | A point of sound inside a speaker mouth | Speaker or sideways cup |
| 12 next-turn | Listening point after one change of direction | Arrow, bend or map route |

Start with shelter, cue-slot and return; comma tests a more typographic reading.
The rest deliberately test the boundaries, not twelve equally strong proposals.
No option is selected by this recommendation.

## Construction and colour

Shared 1024 grid, exponent-5 tile, 96-unit strokes, 102-unit ember radius.
Paper supports the dot on mid-tone tiles. Compare beside toku/kento/rook/cork
and at 60/29/16 px; the HTML samples preserve those actual sizes at 100% zoom.
Neutral is only an exploration ground, not another app's reserved colour.

Purple `#5E409D`, magenta `#A02F6F` and deep orange `#9D4310` are trials from the
unreserved candidate list. No registry or shipping asset changes are made.
Dark/tinted appearances and final Apple sources follow shape/colour approval.

| Tile | Paper glyph contrast | Ember directly on tile |
| --- | --- | --- |
| Purple | 7.58 : 1 | 1.22 : 1 |
| Magenta | 6.53 : 1 | 1.05 : 1 |
| Deep orange | 6.30 : 1 | 1.01 : 1 |

Measured with `python3 tools/contrast.py "#5E409D" "#A02F6F" "#9D4310"`.
All three need the paper dot support; the direct ember contrast is insufficient.

## Regenerating

From the brand repository root, with the shared generator's existing dependencies
and `rsvg-convert` available:

```sh
PYTHONPATH=. python3 explorations/kora/01-listening/build.py
```

`build.py` is the source. It uses shared tile geometry and canonical fontTools
outlining, generates the exact SVGs and HTML, then renders the two PNG sheets.
Do not edit generated files. No shared generator or font file is changed.

This archived round intentionally uses the internal `_font` helper from brand
revision `b6abefffdbbda2a628f4c9b8d84f710347283b00`; a later helper API change
may require that original compatible generator revision.
