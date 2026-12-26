import unittest

from depth_check import estimate_depth, fixtures


class DepthCheckTest(unittest.TestCase):
    def setUp(self):
        self.camera, self.frames = fixtures()

    def check(self, frame, x=5, y=4):
        return estimate_depth(self.frames[frame], self.camera, x, y)

    def test_deprojects_off_axis_in_meters(self):
        result = self.check("flat")
        self.assertEqual(result["status"], "usable_depth")
        self.assertEqual(result["valid_pixels"], 25)
        for actual, expected in zip(result["camera_xyz_m"], (0.008, 0, 0.8), strict=True):
            self.assertAlmostEqual(actual, expected)

    def test_rejects_missing_depth(self):
        self.assertEqual(self.check("holes"), {"status": "sparse_depth", "valid_pixels": 15})

    def test_rejects_depth_edge(self):
        self.assertEqual(self.check("depth_edge"), {
            "status": "mixed_depth", "valid_pixels": 25, "spread_mm": 450
        })

    def test_rejects_truncated_patch(self):
        self.assertEqual(self.check("flat", x=1), {"status": "patch_outside_image"})


if __name__ == "__main__":
    unittest.main()
