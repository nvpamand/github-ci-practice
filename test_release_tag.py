import unittest

from release_tag import next_tag


class ReleaseTagTests(unittest.TestCase):
    def test_patch_after_foundations(self):
        self.assertEqual(next_tag("v0.1.0", "patch"), "v0.1.1")

    def test_minor_resets_patch(self):
        self.assertEqual(next_tag("v0.1.9", "minor"), "v0.2.0")

    def test_invalid_tag(self):
        with self.assertRaises(ValueError):
            next_tag("0.1.0", "patch")

    def test_unknown_change(self):
        with self.assertRaises(ValueError):
            next_tag("v0.1.0", "surprise")

    def test_major_resets_minor_and_patch(self):
        self.assertEqual(
            next_tag("v1.2.3", "major"),
            "v2.0.0")