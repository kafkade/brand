# kora round 5: umber and shape colour

The owner prefers burnt umber to the previous alternatives. Orange and ember
still felt too similar despite the paper seat. Numerical contrast did not settle
that perceptual judgement.

This round fixes C's geometry, the burnt-umber tile `#63281A`, the ember
`#AF3029` and all spacing. **Only the main shape's fill changes.** Burnt umber is
the current preference, not final palette approval.

Open [the preview](preview.html) or [the rendered comparison](shape-colours.png).
From the kora checkout: `open brand/preview.html`.

## Comparisons

| Shape | Hex | Shape on umber | Ember against shape |
| --- | --- | --- | --- |
| Paper / control | `#FFFCF0` | 11.05 : 1 | 6.23 : 1 |
| Parchment | `#E6C896` | 7.07 : 1 | 3.99 : 1 |
| Pale sage | `#C5D6AF` | 7.36 : 1 | 4.15 : 1 |
| Mist blue | `#A9CCD7` | 6.66 : 1 | 3.75 : 1 |

Measured with the existing `tools.contrast.ratio`; [contrast.json](contrast.json)
is generated with exact source colours. The dot has transparent clearance, so
the last column compares the colours rather than claiming direct adjacency.
All examples include actual 60/29/16 px samples and the seven sibling icons.

Paper is the family control. The three coloured shapes are **exploratory
departures from the usual paper/ink light-icon treatment**, not a shared-rule
change. The ember is not recoloured. No tile registration, app UI colour, dark
appearance, tinted appearance or shipping asset is approved here.

**A remains retained and unassigned** in the [round-four reserve](../04-c-refinement/README.md).

## Rebuild

From the brand checkout with the existing fontTools environment and
`rsvg-convert`:

```sh
PYTHONPATH=. python3 explorations/kora/05-umber-shape-colours/build.py
python3 tools/check.py
python3 tools/contrast.py --check
```

The builder reuses the frozen round-four geometry, tile and outlined canonical
type helpers. It does not rebuild or modify round four. Edit this round's fills
in `build.py`, not the generated SVGs, comparison, preview or contrast record.
