import unittest

from gameintel import trends


def row(app_id, rank, reviews, ccu):
    return {"app_id": app_id, "rank": rank, "total_reviews": reviews, "ccu": ccu}


FIELDS = [
    ("rank_delta", lambda r: r.get("rank")),
    ("reviews_delta", lambda r: r.get("total_reviews")),
    ("ccu_delta", lambda r: r.get("ccu")),
]


class TrendTests(unittest.TestCase):
    def test_annotate_moves_up(self):
        current = [row(1, 2, 130, 8)]
        previous = [row(1, 5, 100, 10)]
        rows, summary = trends.annotate(current, previous, key=lambda r: r["app_id"], fields=FIELDS, invert={"rank_delta"})
        self.assertEqual(rows[0]["change"], {"rank_delta": 3, "reviews_delta": 30, "ccu_delta": -2})
        self.assertFalse(rows[0]["is_new"])
        self.assertTrue(summary["available"])
        self.assertEqual(summary["new"], 0)
        self.assertEqual(summary["dropped"], 0)

    def test_new_and_dropped(self):
        current = [row(1, 1, 10, 1), row(2, 2, 20, 2)]
        previous = [row(1, 3, 5, 1), row(9, 4, 40, 4)]
        rows, summary = trends.annotate(current, previous, key=lambda r: r["app_id"], fields=FIELDS, invert={"rank_delta"})
        self.assertFalse(rows[0]["is_new"])
        self.assertTrue(rows[1]["is_new"])
        self.assertIsNone(rows[1]["change"]["rank_delta"])
        self.assertEqual(summary["new"], 1)
        self.assertEqual(summary["dropped"], 1)
        self.assertEqual(summary["dropped_keys"], [9])

    def test_first_snapshot_has_no_deltas(self):
        current = [row(1, 1, 10, 1)]
        rows, summary = trends.annotate(current, None, key=lambda r: r["app_id"], fields=FIELDS, invert={"rank_delta"})
        self.assertFalse(summary["available"])
        self.assertFalse(rows[0]["is_new"])
        self.assertIsNone(rows[0]["change"]["rank_delta"])

    def test_formatters(self):
        self.assertEqual(trends.fmt_rank(2), "▲2")
        self.assertEqual(trends.fmt_rank(-3), "▼3")
        self.assertEqual(trends.fmt_rank(0), "0")
        self.assertEqual(trends.fmt_rank(None), "—")
        self.assertEqual(trends.fmt_delta(15), "+15")
        self.assertEqual(trends.fmt_delta(-4), "-4")
        self.assertIn("首期", trends.describe({"available": False}))
        self.assertIn("新进 1", trends.describe({"available": True, "previous_date": "2026-12-02", "new": 1, "dropped": 2}))


if __name__ == "__main__":
    unittest.main()
