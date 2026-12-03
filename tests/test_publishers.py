import unittest

from gameintel import publishers


class PublisherTests(unittest.TestCase):
    def test_normalize_legal_and_brand_forms(self):
        self.assertEqual(publishers.normalize("广州尊悦"), "尊悦")
        self.assertEqual(publishers.normalize("广州尊悦文化发展有限公司"), "尊悦")
        self.assertEqual(publishers.normalize("深圳市腾讯计算机系统有限公司"), "腾讯")
        self.assertEqual(publishers.normalize("腾讯"), "腾讯")

    def test_unknown_brand_is_kept(self):
        self.assertEqual(publishers.normalize("柠檬微趣"), "柠檬微趣")
        self.assertEqual(publishers.normalize(""), "")

    def test_summarize_counts_variants(self):
        games = [
            {"publisher": "广州尊悦"},
            {"publisher": "广州尊悦文化发展有限公司"},
            {"publisher": "柠檬微趣"},
            {"publisher": ""},
        ]
        rows = publishers.summarize(games)
        self.assertEqual(rows[0]["key"], "尊悦")
        self.assertEqual(rows[0]["count"], 2)
        self.assertEqual(rows[0]["variants"], ["广州尊悦", "广州尊悦文化发展有限公司"])
        self.assertEqual(rows[1]["key"], "柠檬微趣")


if __name__ == "__main__":
    unittest.main()
