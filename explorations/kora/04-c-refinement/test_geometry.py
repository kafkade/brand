import math
import unittest

from fontTools.pens.pointInsidePen import PointInsidePen
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.transformPen import TransformPen
from fontTools.svgLib.path import parse_path

import build


class EmberSeatTests(unittest.TestCase):
    def test_paper_seat_preserves_selected_outline(self):
        outline = RecordingPen()
        parse_path(build.OUTER, TransformPen(outline, build.TRANSFORM))
        for angle in range(360):
            with self.subTest(angle=angle):
                theta = math.radians(angle)
                point = (
                    build.DOT_X + build.SEAT_RADIUS * math.cos(theta),
                    build.DOT_Y + build.SEAT_RADIUS * math.sin(theta),
                )
                pen = PointInsidePen(None, point)
                outline.replay(pen)
                self.assertTrue(pen.getResult(), "paper seat must not change C's silhouette")

    def test_ember_clearance_is_a_real_hole(self):
        import xml.etree.ElementTree as ET

        root = ET.fromstring(
            "<svg>" + build.definitions() + build.glyph("#FFFCF0", "#AF3029") + "</svg>"
        )
        mask = root.find(".//mask")
        self.assertEqual(root.find("rect").get("mask"), f"url(#{mask.get('id')})")
        cutout = mask[-1]
        self.assertEqual(cutout.tag, "circle")
        self.assertEqual(cutout.get("fill"), "black")
        self.assertGreater(float(cutout.get("r")), build.DOT_RADIUS)
        self.assertLess(float(cutout.get("r")), build.SEAT_RADIUS)
        self.assertEqual(
            (float(cutout.get("cx")), float(cutout.get("cy"))),
            (build.DOT_X, build.DOT_Y),
        )


if __name__ == "__main__":
    unittest.main()
