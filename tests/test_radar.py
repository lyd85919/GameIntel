import unittest
from gameintel.radar import load_radar
from gameintel.site_build import ROOT

class RadarTests(unittest.TestCase):
    def test_curated_seed(self):
        rows=load_radar(ROOT)
        self.assertGreaterEqual(len(rows),7)
        self.assertEqual(len({r["id"] for r in rows}),len(rows))
        self.assertTrue(all("海外新品雷达" in r["tags"] for r in rows))
