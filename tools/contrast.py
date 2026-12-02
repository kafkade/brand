#!/usr/bin/env python3
"""Contrast checks for kafkade app colours (WCAG 2.x relative luminance). No dependencies.

    python3 tools/contrast.py                 # the registry table
    python3 tools/contrast.py "#5E409D"       # check a proposed tile colour
"""
import sys

PAPER, EMBER, EMBER_DARK, NIGHT = "#FFFCF0", "#AF3029", "#D14D41", "#1C1B1A"

# app: (tile, glyph on tile, dot colour on tile, dark-mode glyph on night)
REGISTRY = {
    "brega": ("#D0A215", "#282726", EMBER, "#D0A215"),
    "toku": ("#1C6C66", PAPER, EMBER, "#3AA99F"),
    "fond": ("#536907", PAPER, EMBER, "#879A39"),
    "ldgr": ("#163B66", PAPER, EMBER_DARK, "#66A0C8"),
}


def luminance(hex_colour):
    channels = [int(hex_colour.lstrip("#")[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    linear = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def ratio(a, b):
    hi, lo = sorted((luminance(a), luminance(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def check(tile):
    print(f"tile {tile}")
    print(f"  paper glyph on tile   {ratio(PAPER, tile):5.2f} : 1   (aim for about 6 : 1 or more)")
    print(f"  ember dot on tile     {ratio(EMBER, tile):5.2f} : 1   (below 2.5 : 1, put the dot on paper or in a ring)")
    print(f"  bright ember on tile  {ratio(EMBER_DARK, tile):5.2f} : 1")
    taken = [app for app, (t, *_rest) in REGISTRY.items() if t.lower() == tile.lower()]
    if taken:
        print(f"  TAKEN by {taken[0]}")


def table():
    print("| App | Tile | Glyph on tile | Dot on tile | Dark glyph on night |")
    print("| --- | --- | --- | --- | --- |")
    for app, (tile, glyph, dot, dark) in REGISTRY.items():
        r = ratio(dot, tile)
        note = " (dot sits on paper)" if r < 2.5 else ""
        print(f"| {app} | `{tile}` | {ratio(glyph, tile):.1f} : 1 | {r:.1f} : 1{note} | {ratio(dark, NIGHT):.1f} : 1 |")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        for t in sys.argv[1:]:
            check(t)
    else:
        table()
