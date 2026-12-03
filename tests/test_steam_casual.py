import json
import tempfile
import unittest
from pathlib import Path

from gameintel.steam_casual import build_markdown, build_pack, parse_search

SEARCH = json.dumps({
    "success": 1,
    "total_count": 1752,
    "results_html": """
<a href="https://store.steampowered.com/app/100/?snr=1" class="search_result_row">
<span class="title">Bejeweled &amp; Friends</span></a>
<a href="https://store.steampowered.com/app/200/?snr=1" class="search_result_row">
<span class="title">Zuma Clone</span></a>
""",
})


def game(app_id, name, rank, reviews, positive, ccu):
    return {
        "app_id": app_id, "name": name, "rank": rank, "release_date": "Jan 1, 2020",
        "price": "$9.99", "developers": [], "publishers": [], "tags": ["Match 3", "Point &amp; Click"],
        "total_reviews": reviews, "positive_pct": positive, "recent_reviews": None,
        "recent_positive_pct": None, "ccu": ccu,
    }


SNAPSHOT = {
    "date": "2026-12-03",
    "genres": {
        "match3": {
            "key": "match3", "label": "三消 / Match 3", "source": "valve_tag_top_sellers",
            "tag_id": 1665, "total_count": 1752,
            "rows": [game(100, "Bejeweled & Friends", 1, 4000, 95, 400), game(200, "Zuma Clone", 2, 1000, 85, 100)],
        },
        "merge": {
            "key": "merge", "label": "二合 / Merge（人工种子）", "source": "curated_seed",
            "tag_id": None, "total_count": None,
            "rows": [game(300, "Merge Test", 1, 20, 70, 1)],
        },
    },
}


class SteamCasualTests(unittest.TestCase):
    def test_parse_search(self):
        rows, total = parse_search(SEARCH)
        self.assertEqual(total, 1752)
        self.assertEqual([r["app_id"] for r in rows], [100, 200])
        self.assertEqual(rows[0]["name"], "Bejeweled & Friends")

    def test_build_pack(self):
        pack = build_pack(SNAPSHOT)
        self.assertEqual(pack["track"], "steam-casual")
        match3, merge = pack["genres"]
        self.assertEqual(match3["games"][0]["id"], "steam:100")
        self.assertEqual(match3["games"][0]["feedback"]["ccu"], 400)
        self.assertEqual(match3["medians"]["total_reviews"], 2500)
        self.assertEqual(match3["games"][0]["tags"][1], "Point & Click")
        self.assertIsNone(merge["total_count"])
        self.assertEqual(merge["game_count"], 1)

    def test_build_markdown(self):
        text = build_markdown(build_pack(SNAPSHOT))
        self.assertIn("三消 / Match 3", text)
        self.assertIn("Bejeweled & Friends", text)
        self.assertIn("人工种子", text)
        self.assertIn("不是收入", text)
        self.assertIn("品类概览", text)


    def test_pack_trend_uses_previous(self):
        previous = {"genres": {"match3": {"rows": [game(100, "Bejeweled & Friends", 3, 3900, 95, 350)]}}}
        pack = build_pack(SNAPSHOT, previous=previous, previous_date="2026-12-02")
        genre = pack["genres"][0]
        self.assertTrue(genre["trend"]["available"])
        self.assertEqual(genre["trend"]["previous_date"], "2026-12-02")
        self.assertEqual(genre["games"][0]["change"]["rank_delta"], 2)
        self.assertEqual(genre["games"][0]["change"]["reviews_delta"], 100)

    def test_exclude_rules_keep_raw_snapshot(self):
        snapshot = {
            "date": "2026-12-03",
            "genres": {
                "match3": {
                    "key": "match3", "label": "三消 / Match 3", "source": "valve_tag_top_sellers",
                    "tag_id": 1665, "total_count": 100,
                    "rows": [
                        game(1, "Pure Match", 1, 500, 90, 50),
                        {**game(2, "Dating Match", 2, 100, 80, 10), "tags": ["Match 3", "Dating Sim"]},
                    ],
                }
            },
        }
        config = {"genres": [{"key": "match3", "exclude_any": ["Dating Sim"], "exclude_note": "test"}]}
        pack = build_pack(snapshot, config=config)
        genre = pack["genres"][0]
        self.assertEqual([g["name"] for g in genre["games"]], ["Pure Match"])
        self.assertEqual(genre["excluded_count"], 1)
        self.assertIn("Dating Sim", genre["excluded"][0]["reason"])
        self.assertEqual(len(snapshot["genres"]["match3"]["rows"]), 2)

    def test_site_build_exposes_research_packs(self):
        from gameintel.site_build import build
        with tempfile.TemporaryDirectory() as tmp:
            build(tmp)
            doc = json.loads((Path(tmp) / "data.json").read_text(encoding="utf-8"))
        self.assertIn("steam_casual", doc["research"])
        self.assertEqual(doc["research"]["steam_casual"]["track"], "steam-casual")


if __name__ == "__main__":
    unittest.main()
