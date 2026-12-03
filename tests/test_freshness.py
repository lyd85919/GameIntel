import json
import tempfile
import unittest
from datetime import date
from pathlib import Path

from gameintel import failures, freshness

ROOT = Path(__file__).resolve().parents[1]


class FailureTests(unittest.TestCase):
    def test_shipped_samples_are_valid(self):
        samples = failures.load(ROOT)
        self.assertTrue(samples)
        for sample in samples:
            self.assertTrue(sample["id"])
            self.assertTrue(sample["name"])
            self.assertTrue(sample["tracks"])
            self.assertTrue(sample["source"].startswith("https://"))

    def test_filter_by_track(self):
        samples = failures.load(ROOT)
        self.assertTrue(failures.by_track(samples, "steam-strategy"))
        self.assertTrue(failures.by_track(samples, ["steam", "steam-casual"]))
        self.assertFalse(failures.by_track(samples, "minigame"))


class FreshnessTests(unittest.TestCase):
    def test_age_days(self):
        self.assertEqual(freshness.age_days("2026-12-01", date(2026, 12, 3)), 2)

    def test_report_flags_stale_and_missing(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for track, relative in (("steam-strategy", "data/research/steam"),
                                    ("steam-casual", "data/research/steam-casual")):
                path = root / relative / "2026-12-01.json"
                path.parent.mkdir(parents=True)
                path.write_text(json.dumps({"errors": [{"x": 1}]}), encoding="utf-8")
            rows = freshness.report(root, max_age=2, today=date(2026, 12, 5))
            by_track = {row["track"]: row for row in rows}
            self.assertEqual(by_track["steam-strategy"]["status"], "stale")
            self.assertEqual(by_track["steam-strategy"]["errors"], 1)
            self.assertEqual(by_track["minigame"]["status"], "missing")
            self.assertEqual(len(freshness.problems(rows)), 3)


if __name__ == "__main__":
    unittest.main()
