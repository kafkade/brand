#!/usr/bin/env python3
"""Contrast checks for kafkade app colours (WCAG 2.x relative luminance). No dependencies.

    python3 tools/contrast.py                 # the registry table
    python3 tools/contrast.py "#5E409D"       # check a proposed tile colour
    python3 tools/contrast.py --check         # fail if docs/colour-registry.md has drifted
"""
import re
import sys
from pathlib import Path

PAPER, EMBER, EMBER_DARK, NIGHT = "#FFFCF0", "#AF3029", "#D14D41", "#1C1B1A"

# app: (tile, glyph on tile, dot colour on tile, dark-mode glyph on night)
REGISTRY = {
    "brega": ("#D0A215", "#282726", EMBER, "#D0A215"),
    "toku": ("#1C6C66", PAPER, EMBER, "#3AA99F"),
    "fond": ("#536907", PAPER, EMBER, "#879A39"),
    "ldgr": ("#163B66", PAPER, EMBER_DARK, "#66A0C8"),
    "rook": ("#205EA6", PAPER, EMBER, "#92BFDB"),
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


def table_rows():
    rows = []
    for app, (tile, glyph, dot, dark) in REGISTRY.items():
        r = ratio(dot, tile)
        note = " (dot sits on paper)" if r < 2.5 else ""
        rows.append(f"| {app} | `{tile}` | {ratio(glyph, tile):.1f} : 1 | {r:.1f} : 1{note} | {ratio(dark, NIGHT):.1f} : 1 |")
    return rows


def table():
    print("| App | Tile | Glyph on tile | Dot on tile | Dark glyph on night |")
    print("| --- | --- | --- | --- | --- |")
    print("\n".join(table_rows()))


def section(text, heading):
    """Lines of a `## heading` section, up to the next `## `."""
    match = re.search(rf"^## {re.escape(heading)}\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    if not match:
        raise SystemExit(f"colour-registry.md: missing section '## {heading}'")
    return match.group(1).splitlines()


def body_rows(lines):
    """Data rows of every table in `lines` (header and separator rows dropped)."""
    tables, current = [], []
    for line in lines + [""]:
        if line.startswith("|"):
            current.append(line)
        elif current:
            tables.append(current[2:])
            current = []
    return tables


def hexes(text):
    return [h.upper() for h in re.findall(r"#[0-9A-Fa-f]{6}\b", text)]


def check_docs(path):
    text = Path(path).read_text(encoding="utf-8")
    errors = []

    tiles = [t.upper() for t, *_ in REGISTRY.values()]
    if len(set(tiles)) != len(tiles):
        errors.append("REGISTRY: two apps share a tile colour")

    tables = body_rows(section(text, "Assigned"))
    if len(tables) != 2:
        raise SystemExit(f"{path}: expected two tables under '## Assigned', found {len(tables)}")
    assigned, measured = tables

    # Assigned table: app, tile, glyph, dot, dark glyph.
    seen = []
    for row in assigned:
        cells = [c.strip() for c in row.strip("|").split("|")]
        app = cells[0]
        seen.append(app)
        if app not in REGISTRY:
            errors.append(f"Assigned table: '{app}' is not in REGISTRY")
            continue
        tile, glyph, dot, dark = REGISTRY[app]
        # A dot cell without a hex names the colour in words; "bright ember" before "ember".
        dot_cell = cells[3].lower()
        dot_doc = hexes(cells[3]) or [EMBER_DARK if "bright ember" in dot_cell else EMBER if "ember" in dot_cell else "?"]
        for name, cell, want in (("tile", cells[1], tile), ("glyph", cells[2], glyph), ("dark glyph", cells[4], dark)):
            if hexes(cell) != [want.upper()]:
                errors.append(f"Assigned table, {app} {name}: doc has {hexes(cell) or cell!r}, REGISTRY has {want}")
        if dot_doc != [dot.upper()]:
            errors.append(f"Assigned table, {app} dot: doc has {cells[3]!r}, REGISTRY has {dot}")
    if seen != list(REGISTRY):
        errors.append(f"Assigned table apps {seen} differ from REGISTRY {list(REGISTRY)}")

    # Measured table: exactly the generated rows.
    want_rows = table_rows()
    if measured != want_rows:
        errors.append("Measured table differs from `python3 tools/contrast.py`:")
        errors += [f"  - {r}" for r in measured if r not in want_rows]
        errors += [f"  + {r}" for r in want_rows if r not in measured]

    # Candidates: not assigned, and the bracketed paper-glyph ratio is current.
    for line in section(text, "Candidates for the next app"):
        if not line.startswith("- "):
            continue
        colours = hexes(line)
        if len(colours) != 1:
            errors.append(f"Candidate line needs exactly one colour: {line!r}")
            continue
        colour = colours[0]
        if colour in tiles:
            errors.append(f"Candidate {colour} is already an assigned tile")
        match = re.search(r"`#[0-9A-Fa-f]{6}` \((\d+\.\d) : 1", line)
        if not match:
            errors.append(f"Candidate {colour}: write its paper-glyph ratio as `(N.N : 1`")
            continue
        actual = f"{ratio(PAPER, colour):.1f}"
        if match.group(1) != actual:
            errors.append(f"Candidate {colour}: doc says {match.group(1)} : 1, measured {actual} : 1")

    for e in errors:
        print(e)
    if errors:
        raise SystemExit(1)
    print("docs/colour-registry.md matches REGISTRY")


if __name__ == "__main__":
    if sys.argv[1:] == ["--check"]:
        check_docs(Path(__file__).resolve().parent.parent / "docs" / "colour-registry.md")
    elif len(sys.argv) > 1:
        for t in sys.argv[1:]:
            check(t)
    else:
        table()
