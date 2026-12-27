import re
import unittest
from pathlib import Path

import yaml

CFG = Path(__file__).resolve().parent.parent / "config" / "config.yaml"


class TestFluidNCConfig(unittest.TestCase):
    def setUp(self):
        self.raw = CFG.read_text(encoding="utf-8")
        self.data = yaml.safe_load(self.raw)

    def test_board_and_axes(self):
        self.assertEqual(self.data["board"], "ESP32-S3")
        for axis in ("x", "y", "z"):
            ax = self.data["axes"][axis]
            self.assertGreater(ax["steps_per_mm"], 0)
            self.assertGreater(ax["max_travel_mm"], 0)
            self.assertGreater(ax["max_rate_mm_per_min"], 0)

    def test_no_duplicate_gpios(self):
        pins = re.findall(r"gpio\.(\d+)", self.raw)
        self.assertGreaterEqual(len(pins), 14)
        self.assertEqual(len(pins), len(set(pins)), f"Duplicate GPIOs found: {pins}")

    def test_no_old_branding(self):
        self.assertNotIn("ignius", self.raw.lower())


if __name__ == "__main__":
    unittest.main()
