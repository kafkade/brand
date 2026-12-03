"""Golden test for kafkade_brand: build a fixture app and compare every output's hash.

    pip install .            # fontTools, pinned by pyproject.toml
    python3 -m unittest discover tests

After an intended change to the shared generator, regenerate the expected hashes with
`python3 tests/test_generator.py --update` and review the diff of tests/golden.txt.
"""
import hashlib
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from kafkade_brand import App, C, build, circle_path  # noqa: E402

GOLDEN = Path(__file__).with_name("golden.txt")


def fixture(root):
    """A minimal app: a bar and a seated dot, enough to exercise every shared output."""
    bar = "M412 260 A48 48 0 0 1 508 260 V764 A48 48 0 0 1 412 764 Z"
    ring = circle_path(620, 512, 156) + " " + circle_path(620, 512, 120)
    dot = circle_path(620, 512, 100)

    def glyph(ink, dot_fill, ink_opacity=1.0, shadow=False):
        f = ' filter="url(#lift)"' if shadow else ""
        return (f'<g{f}><g fill="{ink}" opacity="{ink_opacity}"><path d="{bar}"/>'
                f'<path d="{ring}" fill-rule="evenodd"/></g><path d="{dot}" fill="{dot_fill}"/></g>')

    return App(
        name="test", root=root, glyph=glyph, tile="#4F3685", tile_light="#A699D0", tile_name="tile",
        dimensional=("#5C3F99", "#3F2D6C", "#160E2A"),
        lockups=[("horizontal-paper", "light", C["ink"], C["muted"], False),
                 ("stacked-night", "light", C["paper"], "#878580", True),
                 ("horizontal-tile", "dark", C["paper"], "#C4B9E0", False)],
        layers={"glyph.svg": f'<path d="{bar}" fill="{C["paper"]}"/>', "dot.svg": f'<path d="{dot}" fill="{C["ember"]}"/>'},
        tinted_body=f'<path d="{dot}" style="fill:var(--tfg,#D6D4CC)"/>',
        swatches=[("Tile", "#4F3685", "Light tile", "paper")],
        tints=[("Graphite", "#D6D4CC", "#2B2A29")],
        tagline="A fixture for the shared generator.",
        ascender="t", descender="test",
        hero="Hero copy.", hero_alt="Fixture icon", hero_shadow="rgba(0,0,0,.3)",
        clear_gradient=("#735EB5", "#AF3029", "#3C2A62"),
        appear_lead="Appearances.", light_caption="light", dark_caption="dark",
        sizes_lead="Sizes.", construction="<svg></svg>", rules="<li>Rule</li>", palette_lead="Palette.",
    )


def hashes():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        build(fixture(root))
        return "".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(root).as_posix()}\n"
                       for p in sorted(root.rglob("*")) if p.is_file())


class GoldenTest(unittest.TestCase):
    def test_outputs_match_golden(self):
        self.assertEqual(hashes(), GOLDEN.read_text(), "generator output changed; see the module docstring")


if __name__ == "__main__":
    if sys.argv[1:] == ["--update"]:
        GOLDEN.write_text(hashes())
        print(f"wrote {GOLDEN}")
    else:
        unittest.main()
