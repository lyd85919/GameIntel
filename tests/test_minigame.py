import unittest

from gameintel.minigame import build_markdown, build_pack, parse_page

HTML = """
<a href="/kb/rank/app/1?platform=wx_minigame&amp;rt=popularity&amp;pd=day&amp;rk=1&amp;dt=2026-12-01" class="kb-rankg-row fade-up">
<strong class="kb-rankg-rank">1</strong><span class="kb-rankg-title">消除游戏A</span>
<span class="kb-rankg-chip rank-genre" data-genre="消除">消除 · 3名</span>
<span class="rank-pub">厂商A</span><span class="is-up">▲2</span></a>
<a href="/kb/rank/app/2?platform=wx_minigame&amp;rt=popularity&amp;pd=day&amp;rk=2&amp;dt=2026-12-01" class="kb-rankg-row fade-up">
<strong class="kb-rankg-rank">2</strong><span class="kb-rankg-title">休闲游戏B</span>
<span class="kb-rankg-chip rank-genre" data-genre="休闲">休闲 · 2名</span>
<span class="rank-pub">厂商B</span><span class="is-down">▼1</span></a>
<a href="/kb/rank/app/3?platform=wx_minigame&amp;rt=popularity&amp;pd=day&amp;rk=3&amp;dt=2026-12-01" class="kb-rankg-row fade-up">
<strong class="kb-rankg-rank">3</strong><span class="kb-rankg-title">RPG 游戏C</span>
<span class="kb-rankg-chip rank-genre" data-genre="角色扮演">角色扮演</span>
<span class="rank-pub">厂商C</span></a>
<a href="/kb/rank?platform=wx_minigame&amp;genre=%E6%B6%88%E9%99%A4" class="kb-rankg-chip">消除 <small>24</small></a>
"""


class MiniGameTests(unittest.TestCase):
    def test_parse_page(self):
        page = parse_page(HTML, "wx_minigame", "2026-12-01")
        self.assertEqual(len(page["rows"]), 3)
        self.assertEqual(page["rows"][0]["title"], "消除游戏A")
        self.assertEqual(page["rows"][0]["genre"], "消除")
        self.assertEqual(page["rows"][0]["change_dir"], "up")
        self.assertEqual(page["genre_counts"], [{"genre": "消除", "count": 24}])

    def test_pack_and_markdown(self):
        snapshot = {
            "date": "2026-12-01",
            "platforms": {
                "wx_minigame": {
                    "label": "微信小游戏",
                    "rows": parse_page(HTML, "wx_minigame", "2026-12-01")["rows"],
                    "genre_counts": [{"genre": "消除", "count": 24}],
                }
            },
        }
        content = [{"id": "c1", "title": "消除新品", "summary": "", "source": "Test", "url": "https://example.com/a",
                    "date": "2026-12-01", "type": "新品", "tags": ["消除"], "market": "mini_game"}]
        pack = build_pack(snapshot, content)
        self.assertEqual(len(pack["games"]), 3)
        self.assertEqual(pack["platforms"]["wx_minigame"]["counts"]["direct"], 1)
        self.assertEqual(pack["platforms"]["wx_minigame"]["counts"]["adjacent"], 1)
        self.assertEqual(pack["platforms"]["wx_minigame"]["counts"]["other"], 1)
        text = build_markdown(pack)
        self.assertIn("消除游戏A", text)
        self.assertIn("品类分布", text)


if __name__ == "__main__":
    unittest.main()
