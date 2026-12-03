# Colour registry

Each kafkade app owns one tile colour. Pick a new app's colour from the candidates
below, check it with `python3 tools/contrast.py "#RRGGBB"`, then add it here and to
`REGISTRY` in [`tools/contrast.py`](../tools/contrast.py). CI runs
`python3 tools/contrast.py --check`, which fails if this page and `REGISTRY` disagree.

## Assigned

| App | Tile | Glyph | Dot | Dark-mode glyph (on night `#1C1B1A`) |
| --- | --- | --- | --- | --- |
| brega | signal yellow `#D0A215` | ink `#282726` | ember `#AF3029` | signal yellow `#D0A215` |
| toku | deep teal `#1C6C66` | paper `#FFFCF0` | ember, inside a paper ring | light teal `#3AA99F` |
| fond | deep olive `#536907` | paper `#FFFCF0` | ember, inside the paper pan | light olive `#879A39` |
| ldgr | navy `#163B66` | paper `#FFFCF0` | bright ember `#D14D41`, bare | light blue `#66A0C8` |
| rook | blue `#205EA6` | paper `#FFFCF0` | ember, inside a paper ring | light blue `#92BFDB` |

Measured with `python3 tools/contrast.py`:

| App | Tile | Glyph on tile | Dot on tile | Dark glyph on night |
| --- | --- | --- | --- | --- |
| brega | `#D0A215` | 6.3 : 1 | 2.7 : 1 | 7.3 : 1 |
| toku | `#1C6C66` | 6.0 : 1 | 1.0 : 1 (dot sits on paper) | 6.0 : 1 |
| fond | `#536907` | 6.0 : 1 | 1.0 : 1 (dot sits on paper) | 5.5 : 1 |
| ldgr | `#163B66` | 11.0 : 1 | 2.6 : 1 | 6.1 : 1 |
| rook | `#205EA6` | 6.4 : 1 | 1.0 : 1 (dot sits on paper) | 8.8 : 1 |

## Candidates for the next app

Flexoki colours not yet taken. Paper-glyph contrast in brackets; all of them need the dot
on paper or in a ring (ember on each is under 1.5 : 1).

- Purple `#5E409D` (7.6 : 1)
- Magenta `#A02F6F` (6.5 : 1); close in hue to ember, so the dot loses emphasis
- Deep orange `#9D4310` (6.3 : 1)
- Orange `#BC5215` (4.7 : 1, too light for a paper glyph; use an ink glyph or a deeper shade)

## Shared neutrals

| Name | Hex | Use |
| --- | --- | --- |
| Paper | `#FFFCF0` | Glyphs on colour, light backgrounds, wordmark on dark |
| Paper 2 | `#F2F0E5` | Secondary light surface |
| Ink | `#282726` | Glyph on light tiles (brega) |
| Night | `#1C1B1A` | Dark tiles, wordmark on light backgrounds |
| Ember | `#AF3029` | The dot on light; kafkade's accent |
| Ember, dark | `#D14D41` | The dot on dark tiles |
