import unittest

from gameintel.export import build_markdown, build_pack

SNAPSHOT = {
    "date": "2026-12-02",
    "games": [
        {
            "app_id": 646570,
            "name": "Slay the Spire",
            "release_date": "Jan 23, 2019",
            "price": "$24.99",
            "developers": ["Mega Crit"],
            "publishers": ["Mega Crit"],
            "genres": ["Strategy"],
            "tags": ["Roguelike Deckbuilder", "Deckbuilding"],
            "total_reviews": 77689,
            "positive_pct": 97,
            "recent_reviews": 911,
            "recent_positive_pct": 95,
            "ccu": 6829,
            "store_url": "https://store.steampowered.com/app/646570/",
        }
    ],
}
CONTENT = [
    {"id": "c1", "title": "测试情报", "summary": "卡牌构筑", "source": "Test", "url": "https://example.com/a",
     "date": "2026-12-02", "type": "新品发行", "tags": ["卡牌"], "market": "steam", "origin": "daily"}
]


class ExportTests(unittest.TestCase):
    def test_build_pack(self):
        pack = build_pack(SNAPSHOT, {"track": "steam-strategy", "title": "Test"}, CONTENT, "data/research/steam/2026-12-02.json")
        self.assertEqual(pack["schema_version"], 1)
        self.assertEqual(pack["games"][0]["id"], "steam:646570")
        self.assertTrue(pack["games"][0]["classification"]["deckbuilder"])
        self.assertEqual(pack["games"][0]["feedback"]["ccu"], 6829)
        self.assertEqual(pack["content"][0]["id"], "c1")
        self.assertIn("快照", pack["scope"]["caveats"][0])

    def test_build_markdown(self):
        pack = build_pack(SNAPSHOT, {"track": "steam-strategy", "title": "Test"}, CONTENT, "data/research/steam/2026-12-02.json")
        text = build_markdown(pack)
        self.assertIn("Test", text)
        self.assertIn("Slay the Spire", text)
        self.assertIn("怎么用", text)
        self.assertIn("测试情报", text)


if __name__ == "__main__":
    unittest.main()
