import unittest

from gameintel.research import build_report, classify


def game(name, tags, reviews=100, ccu=10):
    return {
        "name": name,
        "release_date": "2020",
        "price": "¥ 70.00",
        "total_reviews": reviews,
        "positive_pct": 95,
        "recent_reviews": 5,
        "ccu": ccu,
        "tags": tags,
        "genres": ["Strategy"],
        "store_url": "https://store.steampowered.com/app/1/",
    }


class ResearchTests(unittest.TestCase):
    def test_classify(self):
        self.assertEqual(classify(game("A", ["Deckbuilding"]))["group"], "direct")
        self.assertEqual(classify(game("B", ["Tactics"]))["group"], "adjacent")
        other = game("C", ["Puzzle"])
        other["genres"] = []
        self.assertEqual(classify(other)["group"], "other")

    def test_report_has_sections_and_rows(self):
        snapshot = {
            "date": "2026-12-02",
            "fetched_at": "2026-12-02T00:00:00+00:00",
            "games": [
                game("Deck A", ["Deckbuilding", "Roguelike"], 1000, 100),
                game("Tactics B", ["Tactics"], 500, 50),
                game("Puzzle C", ["Puzzle"], 100, 10),
            ],
            "errors": [],
        }
        report = build_report(snapshot, {"title": "Test Track"})
        self.assertIn("Test Track", report)
        self.assertIn("Deck A", report)
        self.assertIn("直接同类", report)
        self.assertIn("邻近同类", report)
        self.assertIn("样本内观察", report)
        self.assertIn("数据缺口", report)
        self.assertIn("Deck A", report.split("## 直接同类")[1].split("## 邻近同类")[0])


if __name__ == "__main__":
    unittest.main()
