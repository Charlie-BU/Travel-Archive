import tempfile
import unittest
from pathlib import Path

from scripts.check_trip import check


class TripTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.trip = Path(temp.name) / "海边 假日"
        sub = self.trip / "足迹"
        sub.mkdir(parents=True)
        (sub / "第一 天.md").write_text("[返回](../README.md)", encoding="utf8")
        self.home = self.trip / "README.md"
        self.home.write_text("[出发](足迹/第一%20天.md#day)\n```\n[x](no)\n```", encoding="utf8")

    def test_custom_layout(self):
        self.assertEqual(list(check(self.trip)), [])

    def test_missing_home(self):
        self.home.unlink()
        self.assertIn("Missing README.md", list(check(self.trip)))

    def test_extra_home(self):
        (self.trip / "足迹" / "README.md").touch()
        self.assertIn("Extra README", next(check(self.trip)))

    def test_broken_and_escape(self):
        self.home.write_text("![x](gone.jpg) [y](%2e%2e/private.md)", encoding="utf8")
        errors = list(check(self.trip))
        self.assertIn("Missing target", errors[0])
        self.assertIn("Outside trip", errors[1])
