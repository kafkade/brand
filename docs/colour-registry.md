# Colour registry

Each kafkade app owns one tile colour. To give a new app a colour:

1. Shortlist colours from the candidates below; check any other with
   `python3 tools/contrast.py "#RRGGBB"`.
2. Once the mark is final, add the chosen colour to `REGISTRY` in
   [`tools/contrast.py`](../tools/contrast.py), with its glyph, dot, and dark-mode glyph
   colours, and remove it from `CANDIDATES` if it's listed there.
3. Add the app to the Assigned table here, then run `python3 tools/contrast.py` and paste
   both generated tables (measured, and candidates) into this page.

4. Update the copy of the Assigned colours in kafkade.com's
   [brand guidelines](https://github.com/kafkade/kafkade.com/blob/main/brand/brand-guidelines.md)
   ("kafkade apps"), or open an issue there. If the app is in **Now building** on the
   site, also update its `tile` in `src/data/projects.ts` and recheck white text for AA.
   Do this for any change to an assigned colour, not only a new app.

CI runs `python3 tools/contrast.py --check`, which fails if this page and the tool
disagree. When app guidelines quote contrast figures, use the tool's output.

## Assigned

| App | Tile | Glyph | Dot | Dark-mode glyph (on night `#1C1B1A`) |
| --- | --- | --- | --- | --- |
| brega | signal yellow `#D0A215` | ink `#282726` | ember `#AF3029` | signal yellow `#D0A215` |
| toku | havana `#40200D` | paper `#FFFCF0` | ember, inside a paper ring | light saddle `#E0B98A` |
| fond | deep olive `#536907` | paper `#FFFCF0` | ember, inside the paper pan | light olive `#879A39` |
| ldgr | navy `#163B66` | paper `#FFFCF0` | bright ember `#D14D41`, bare | light blue `#66A0C8` |
| rook | blue `#205EA6` | paper `#FFFCF0` | ember, inside a paper ring | light blue `#92BFDB` |
| kento | sumi `#282726` (dark neutral) | paper `#FFFCF0` | bright ember `#D14D41`, inside a paper ring | light grey `#B7B5AC` |
| cork | stone `#B7B5AC` (light neutral) | ink `#282726` | ember `#AF3029`, bare | light stone `#CECDC3` |
| kora | deep teal `#1C6C66` | paper `#FFFCF0` | ember, inside the paper fold | light teal `#3AA99F` |

Measured with `python3 tools/contrast.py`:

| App | Tile | Glyph on tile | Dot on tile | Dark glyph on night |
| --- | --- | --- | --- | --- |
| brega | `#D0A215` | 6.3 : 1 | 2.7 : 1 | 7.3 : 1 |
| toku | `#40200D` | 14.3 : 1 | 2.3 : 1 (dot sits on paper) | 9.4 : 1 |
| fond | `#536907` | 6.0 : 1 | 1.0 : 1 (dot sits on paper) | 5.5 : 1 |
| ldgr | `#163B66` | 11.0 : 1 | 2.6 : 1 | 6.1 : 1 |
| rook | `#205EA6` | 6.4 : 1 | 1.0 : 1 (dot sits on paper) | 8.8 : 1 |
| kento | `#282726` | 14.5 : 1 | 3.4 : 1 | 8.4 : 1 |
| cork | `#B7B5AC` | 7.3 : 1 | 3.1 : 1 | 10.8 : 1 |
| kora | `#1C6C66` | 6.0 : 1 | 1.0 : 1 (dot sits on paper) | 6.0 : 1 |

toku's havana is Flexoki orange-900; its dark-mode glyph, light saddle, is a custom tint. kora took
toku's former deep teal on 2026-12-16, so its earlier burnt umber `#63281A` would not sit beside havana.

## Candidates for the next app

Flexoki colours not yet assigned. *Available* means unassigned, not approved: check the
note. Ember is under 1.5 : 1 on all of them, so the dot needs paper or a ring.

| Colour | Hex | Paper glyph on tile | Ember dot on tile | Status | Note |
| --- | --- | --- | --- | --- | --- |
| Purple | `#5E409D` | 7.6 : 1 | 1.2 : 1 | available | Clearest hue gap from ember |
| Magenta | `#A02F6F` | 6.5 : 1 | 1.0 : 1 | available | Close in hue to ember, so the dot loses emphasis |
| Deep orange | `#9D4310` | 6.3 : 1 | 1.0 : 1 | available | Close in hue to ember and to toku's havana; paper glyph just passes |
| Orange | `#BC5215` | 4.7 : 1 | 1.3 : 1 | available | Too light for a paper glyph, and ink is 3.1 : 1; toku's dark-mode fill, so it would sit next to toku |

## Shared neutrals

| Name | Hex | Use |
| --- | --- | --- |
| Paper | `#FFFCF0` | Glyphs on colour, light backgrounds, wordmark on dark |
| Paper 2 | `#F2F0E5` | Secondary light surface |
| Ink | `#282726` | Glyph on light tiles (brega, cork); kento's tile (sumi) |
| Night | `#1C1B1A` | Dark tiles, wordmark on light backgrounds |
| Ember | `#AF3029` | The dot on light; kafkade's accent |
| Ember, dark | `#D14D41` | The dot on dark tiles |

## App guidelines

Each app's guidelines, which take their colours and any contrast figures from here:

- [brega](https://github.com/kafkade/brega/blob/main/brand/brand-guidelines.md)
- [toku](https://github.com/kafkade/toku/blob/main/brand/brand-guidelines.md)
- [fond](https://github.com/kafkade/fond/blob/main/brand/brand-guidelines.md)
- [ldgr](https://github.com/kafkade/ldgr/blob/main/brand/brand-guidelines.md)
- [rook](https://github.com/kafkade/rook/blob/main/brand/brand-guidelines.md)
- [kento](https://github.com/kafkade/kento/blob/main/brand/brand-guidelines.md)
- [cork](https://github.com/kafkade/cork/blob/main/brand/brand-guidelines.md)
- [kora](https://github.com/kafkade/kora/blob/main/brand/brand-guidelines.md)
