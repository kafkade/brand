"""Regression checks for walls that disappeared in the 16-pixel studies."""

import math
import unittest

from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.pointInsidePen import PointInsidePen
from fontTools.svgLib.path import parse_path

from build import CONCEPTS, CUTOUT_RADIUS


class SmallSizeGeometryTests(unittest.TestCase):
    def test_paper_surrounding_dot_survives_at_sixteen_pixels(self):
        radius = CUTOUT_RADIUS + 64
        for concept in CONCEPTS:
            cx, cy = concept["dot"]
            for step in range(72):
                angle = step * math.tau / 72
                point = (cx + radius * math.cos(angle), cy + radius * math.sin(angle))
                with self.subTest(mark=concept["name"], angle=step * 5):
                    pen = PointInsidePen(None, point, evenOdd=True)
                    parse_path(concept["path"], pen)
                    self.assertTrue(pen.getResult(), "Less than one pixel of paper at 16 px")

    def test_vertical_margins_are_balanced(self):
        for concept in CONCEPTS:
            with self.subTest(mark=concept["name"]):
                pen = BoundsPen(None)
                parse_path(concept["path"], pen)
                _, top, _, bottom = pen.bounds
                self.assertAlmostEqual((top + bottom) / 2, 512, delta=8)


if __name__ == "__main__":
    unittest.main()
