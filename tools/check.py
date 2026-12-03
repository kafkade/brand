#!/usr/bin/env python3
"""Repository checks for CI. No dependencies.

    python3 tools/check.py

- Relative links and <img src> in Markdown point to files or folders that exist.
  External URLs and heading fragments are not checked.
- Every SVG parses as XML.
- No file (tracked or new, not ignored) is over MAX_BYTES (a guard against committing full-size originals).
- Every font file has its OFL licence file.
"""
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
MAX_BYTES = 256 * 1024
FONT_LICENCES = {
    "space-grotesk-": "OFL-SpaceGrotesk.txt",
    "ibm-plex-": "OFL-IBMPlex.txt",
}

REF_DEF = re.compile(r"^ {0,3}\[[^\]]+\]:[ \t]*(<[^>\n]*>|\S+)", re.M)
SRC = re.compile(r"""\b(?:src|href)\s*=\s*["']([^"']+)["']""")
FENCE_OPEN = re.compile(r"^ {0,3}(`{3,}|~{3,})")


def strip_code(text):
    """Blank out fenced blocks and inline code spans so examples aren't checked."""
    out, fence = [], None
    for line in text.split("\n"):
        match = FENCE_OPEN.match(line)
        if fence is None and match:
            fence = match.group(1)
            out.append("")
        elif fence is not None:
            if match and match.group(1)[0] == fence[0] and len(match.group(1)) >= len(fence) \
                    and not line.strip().lstrip(fence[0]):
                fence = None
            out.append("")
        else:
            out.append(line)
    text = "\n".join(out)
    # An inline code span closes at the next backtick run of the same length.
    return re.sub(r"(?<!`)(`+)(?!`).*?(?<!`)\1(?!`)", "", text, flags=re.S)


def inline_destinations(text):
    """Destinations of `[text](dest)` and `![alt](dest)`, with <...> and balanced parens."""
    i = 0
    while (i := text.find("](", i)) != -1:
        i += 2
        while i < len(text) and text[i] in " \t":
            i += 1
        if text.startswith("<", i):
            end = text.find(">", i)
            if end != -1:
                yield text[i + 1:end]
            continue
        depth, start = 0, i
        while i < len(text) and not text[i].isspace():
            if text[i] == "\\":
                i += 2
                continue
            if text[i] == "(":
                depth += 1
            elif text[i] == ")":
                if depth == 0:
                    break
                depth -= 1
            i += 1
        if i > start:
            yield text[start:i]


def tracked_files():
    cmd = ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"]
    out = subprocess.run(cmd, cwd=ROOT, check=True, capture_output=True)
    return [ROOT / p for p in out.stdout.decode().split("\0") if p]


def link_targets(text):
    text = strip_code(text)
    yield from inline_destinations(text)
    for target in REF_DEF.findall(text):
        yield target[1:-1] if target.startswith("<") else target
    yield from SRC.findall(text)


def check_links(md):
    errors = []
    for target in link_targets(md.read_text(encoding="utf-8")):
        if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.I) or target.startswith(("#", "//")):
            continue
        path = unquote(re.split(r"[?#]", target, maxsplit=1)[0])
        if not path:
            continue
        resolved = (ROOT / path.lstrip("/")) if path.startswith("/") else (md.parent / path)
        if not resolved.exists():
            errors.append(f"{md.relative_to(ROOT)}: broken link '{target}'")
    return errors


def check_svg(svg):
    try:
        ET.parse(svg)
    except ET.ParseError as e:
        return [f"{svg.relative_to(ROOT)}: invalid SVG ({e})"]
    return []


def check_size(path):
    size = path.stat().st_size
    if size > MAX_BYTES:
        return [f"{path.relative_to(ROOT)}: {size // 1024} KiB is over the {MAX_BYTES // 1024} KiB limit"]
    return []


def check_font(font):
    licence = next((lic for prefix, lic in FONT_LICENCES.items() if font.name.startswith(prefix)), None)
    if licence is None:
        return [f"{font.relative_to(ROOT)}: unknown font family; add its OFL file and FONT_LICENCES entry"]
    lic = font.parent / licence
    if not lic.is_file() or lic.stat().st_size == 0:
        return [f"{font.relative_to(ROOT)}: missing or empty licence {licence}"]
    return []


def main():
    files = [f for f in tracked_files() if f.is_file()]
    errors = []
    for f in files:
        errors += check_size(f)
        if f.suffix == ".md":
            errors += check_links(f)
        elif f.suffix == ".svg":
            errors += check_svg(f)
        elif f.suffix in (".woff2", ".woff", ".ttf", ".otf"):
            errors += check_font(f)
    for e in errors:
        print(e)
    print(f"{len(files)} files checked, {len(errors)} problems")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
