#!/usr/bin/env python3
"""Contrast checks for kafkade app colours (WCAG 2.x relative luminance). No dependencies.

    python3 tools/contrast.py                 # the registry and candidate tables
    python3 tools/contrast.py "#5E409D"       # check a proposed tile colour
    python3 tools/contrast.py --check         # fail if docs/colour-registry.md has drifted
"""
import re
import sys
from pathlib import Path

PAPER, EMBER, EMBER_DARK, NIGHT, INK = "#FFFCF0", "#AF3029", "#D14D41", "#1C1B1A", "#282726"

# app: (tile, glyph on tile, dot colour on tile, dark-mode glyph on night)
REGISTRY = {
    "brega": ("#D0A215", INK, EMBER, "#D0A215"),
    "toku": ("#40200D", PAPER, EMBER, "#E0B98A"),
    "fond": ("#536907", PAPER, EMBER, "#879A39"),
    "ldgr": ("#163B66", PAPER, EMBER_DARK, "#66A0C8"),
    "rook": ("#205EA6", PAPER, EMBER, "#92BFDB"),
    "kento": (INK, PAPER, EMBER_DARK, "#B7B5AC"),
    "cork": ("#B7B5AC", INK, EMBER, "#CECDC3"),
    "kora": ("#1C6C66", PAPER, EMBER, "#3AA99F"),
}

# Flexoki colours not yet assigned: name, hex, note. Available means unassigned, not
# approved; the note says what to watch, and "{ink}" is replaced by the measured ink-glyph
# ratio. Assigning one moves it to REGISTRY.
CANDIDATES = [
    ("Purple", "#5E409D", "Clearest hue gap from ember"),
    ("Magenta", "#A02F6F", "Close in hue to ember, so the dot loses emphasis"),
    ("Deep orange", "#9D4310", "Close in hue to ember and to toku's havana; paper glyph just passes"),
    ("Orange", "#BC5215", "Too light for a paper glyph, and ink is {ink} : 1; toku's dark-mode fill, so it would sit next to toku"),
]
CANDIDATE_HEADER = [
    "| Colour | Hex | Paper glyph on tile | Ember dot on tile | Status | Note |",
    "| --- | --- | --- | --- | --- | --- |",
]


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


def candidate_rows():
    taken = {t.upper() for t, *_ in REGISTRY.values()}
    return [f"| {name} | `{hex_}` | {ratio(PAPER, hex_):.1f} : 1 | {ratio(EMBER, hex_):.1f} : 1 | "
            f"{'assigned' if hex_.upper() in taken else 'available'} | {note.format(ink=f'{ratio(INK, hex_):.1f}')} |"
            for name, hex_, note in CANDIDATES]


def table():
    print("| App | Tile | Glyph on tile | Dot on tile | Dark glyph on night |")
    print("| --- | --- | --- | --- | --- |")
    print("\n".join(table_rows()))
    print()
    print("\n".join(CANDIDATE_HEADER + candidate_rows()))


def section(text, heading):
    """Lines of a `## heading` section, up to the next `## `."""
    match = re.search(rf"^## {re.escape(heading)}\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    if not match:
        raise SystemExit(f"colour-registry.md: missing section '## {heading}'")
    return match.group(1).splitlines()


def unfenced(text):
    """The text with fenced code blocks blanked, so headings and tables inside them don't count."""
    out, fence = [], None
    for line in text.split("\n"):
        marker = re.match(r" {0,3}(`{3,}|~{3,})", line)
        # CommonMark: a backtick fence's info string can't contain a backtick (that's an
        # inline code span), and a closing fence is followed only by spaces or tabs.
        if fence is None and marker and not (marker.group(1)[0] == "`" and "`" in line[marker.end():]):
            fence = marker.group(1)
            out.append("")
        elif fence is not None:
            if (marker and marker.group(1)[0] == fence[0] and len(marker.group(1)) >= len(fence)
                    and not line[marker.end():].strip(" \t")):
                fence = None
            out.append("")
        else:
            out.append(line)
    return "\n".join(out)


def whole_tables(lines):
    """Every table in `lines`, header and separator included."""
    tables, current = [], []
    for line in lines + [""]:
        if line.startswith("|"):
            current.append(line)
        elif current:
            tables.append(current)
            current = []
    return tables


def body_rows(lines):
    """Data rows of every table in `lines` (header and separator rows dropped)."""
    return [t[2:] for t in whole_tables(lines)]


def hexes(text):
    return [h.upper() for h in re.findall(r"#[0-9A-Fa-f]{6}\b", text)]


def check_docs(path):
    text = unfenced(Path(path).read_text(encoding="utf-8"))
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

    # Candidates: CANDIDATES is the source; the doc's table must be exactly the generated one.
    hexes_ = [h.upper() for _, h, _ in CANDIDATES]
    if len(set(hexes_)) != len(hexes_):
        errors.append("CANDIDATES: a colour is listed twice")
    for h in sorted(set(hexes_) & set(tiles)):
        errors.append(f"CANDIDATES: {h} is already an assigned tile; remove it from CANDIDATES")
    found = whole_tables(section(text, "Candidates for the next app"))
    want = CANDIDATE_HEADER + candidate_rows()
    if len(found) != 1:
        errors.append(f"Candidates: expected one table, found {len(found)}")
    elif found[0] != want:
        errors.append("Candidates table differs from `python3 tools/contrast.py`:")
        errors += [f"  - {r}" for r in found[0] if r not in want]
        errors += [f"  + {r}" for r in want if r not in found[0]]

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
