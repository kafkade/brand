# kora round 4: C refinement, A in reserve

The owner selected **C** from [round 3](../03-voice-and-character/README.md).
The curves and shapes of A, B, C, D and F were liked; E and the purple tile were
rejected. Only C advances as kora's direction.

**A is retained as an unassigned reserve concept**, explicitly for a possible
future app or redesign. It is not discarded, allocated to another app, a second
kora identity or a colour reservation. [Open A](a-reserve.jpg); its original
appearance and generation record remain in round 3. Reuse requires a fresh
product fit, refinement and owner approval.

Open [the preview](preview.html) or [the rendered comparison](colour-study.png).
From the kora checkout: `open brand/preview.html`.

## What changed in C

The selected silhouette is hand-redrawn as exact vector, not traced into hundreds
of noisy points. Its turning contour and tapered lower fold remain. The dot uses
the family radius of 102 units on the 1024 grid.

The ember moves slightly inward to `(440, 510)`. A paper seat of radius 154 stays
inside the outline; a mask removes radius 122 around the radius-102 ember.
The gap is genuinely transparent, not painted in a tile colour. This preserves
the outline while separating ember from mid-tone tiles. The seat deliberately
changes the inner counterform; the redraw still needs visual approval.

All three colour trials use the same geometry. Neutral is only available as a
transparent one-ink glyph, not a third neutral app tile. Dark and tinted examples
are provisional. The dot remains the brightest element in tinted.

## Colour status

| Study | Tile | Status |
| --- | --- | --- |
| Deep orange | `#9D4310` | Existing unassigned candidate; warmest, strongest starting point |
| Burnt umber | `#63281A` | New unassigned proposal; quieter, close to kento in lightness |
| Petrol | `#0D3F49` | New unassigned proposal; cooler, closer to toku and ldgr |

No hue is registered or approved. Purple does not advance. Compare the rendered
marks beside the seven siblings rather than choosing from a hex code alone.

## Rebuild and verify

On macOS with `sips` and `rsvg-convert`, run from the brand checkout using the
existing environment with the repository's fontTools dependency installed:

```sh
PYTHONPATH=. python3 explorations/kora/04-c-refinement/build.py
PYTHONPATH=. python3 -m unittest discover -s explorations/kora/04-c-refinement
python3 tools/check.py
python3 tools/contrast.py --check
```

`build.py` owns every SVG, the comparison PNG, preview, sketch crops and crop
provenance in this folder. It reuses the shared tile and canonical fonts. No
shipping assets, generator dependency pin or colour-registry entry are created.
The unmodified round-three JPEG is the source of the two cropped references;
[provenance.json](provenance.json) records their hashes and exact crop rectangles.
