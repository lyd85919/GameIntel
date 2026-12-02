import json
import unittest
from datetime import date

from gameintel.steam_metrics import collect, parse_store_html

APP = 646570
STORE_HTML = (
    '<html><body>'
    '<span class="game_review_summary positive">Overwhelmingly Positive</span>'
    ' (97% of 77,689)'
    ' data-tooltip-html="95% of the 910 user reviews in the last 30 days are positive."'
    '<script>{"tags":["Roguelike Deckbuilder","Card Game","Deckbuilding"],"appids":[646570]}</script>'
    '</body></html>'
).encode()
DETAILS = {
    "success": True,
    "data": {
        "name": "Slay the Spire",
        "type": "game",
        "is_free": False,
        "price_overview": {"final_formatted": "¥ 88.00"},
        "developers": ["Mega Crit"],
        "publishers": ["Mega Crit"],
        "genres": [{"description": "Strategy"}],
        "release_date": {"date": "23 Jan, 2019", "coming_soon": False},
        "platforms": {"windows": True, "mac": True, "linux": True},
        "short_description": "A deckbuilding roguelike.",
    },
}
CCU = {"response": {"player_count": 6548, "result": 1}}


class Response:
    def __init__(self, body):
        self.body = body

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False

    def read(self, limit):
        return self.body


def fake_get(req, timeout):
    url = req.full_url
    if "appdetails" in url:
        return Response(json.dumps({str(APP): DETAILS}).encode())
    if "GetNumberOfCurrentPlayers" in url:
        return Response(json.dumps(CCU).encode())
    return Response(STORE_HTML)


class SteamMetricsTests(unittest.TestCase):
    def test_parse_store_html(self):
        parsed = parse_store_html(STORE_HTML, APP)
        self.assertEqual(parsed["tags"], ["Roguelike Deckbuilder", "Card Game", "Deckbuilding"])
        self.assertEqual(parsed["review_score"], "Overwhelmingly Positive")
        self.assertEqual(parsed["positive_pct"], 97)
        self.assertEqual(parsed["total_reviews"], 77689)
        self.assertEqual(parsed["recent_reviews"], 910)
        self.assertEqual(parsed["recent_positive_pct"], 95)

    def test_collect_normalizes(self):
        snapshot = collect([APP], get=fake_get, today=date(2026, 12, 2))
        self.assertEqual(snapshot["date"], "2026-12-02")
        self.assertEqual(snapshot["errors"], [])
        game = snapshot["games"][0]
        self.assertEqual(game["name"], "Slay the Spire")
        self.assertEqual(game["ccu"], 6548)
        self.assertEqual(game["price"], "¥ 88.00")
        self.assertIn("Deckbuilding", game["tags"])

    def test_failure_is_recorded(self):
        def broken(req, timeout):
            raise OSError("network down")

        snapshot = collect([APP], get=broken, today=date(2026, 12, 2))
        self.assertEqual(snapshot["games"], [])
        self.assertEqual(len(snapshot["errors"]), 1)


if __name__ == "__main__":
    unittest.main()
