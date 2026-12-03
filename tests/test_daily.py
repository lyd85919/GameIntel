import tempfile
import unittest
from pathlib import Path

from gameintel import daily


def base_data():
    return {
        "items": [],
        "item_day": None,
        "strategy": None,
        "casual": None,
        "minigame": None,
        "failures": [],
        "freshness": [{"track": "steam-strategy", "status": "ok", "date": "2026-12-03", "age_days": 0, "errors": 0}],
    }


class DailyTests(unittest.TestCase):
    def test_render_without_packs(self):
        text = daily.render(base_data(), "2026-12-03")
        self.assertIn("# GameIntel 日报 · 2026-12-03", text)
        self.assertIn("今天没有新增情报", text)
        self.assertIn(daily.MARKER, text)
        self.assertIn("steam-strategy：ok", text)

    def test_strategy_section_uses_change_fields(self):
        pack = {
            "trend": {"available": True, "previous_date": "2026-12-02", "new": 1, "dropped": 0},
            "games": [
                {"name": "A", "change": {"reviews_delta": 12}, "is_new": True,
                 "feedback": {"total_reviews": 2000, "ccu": 10}},
                {"name": "B", "change": {"reviews_delta": -3}, "is_new": False,
                 "feedback": {"total_reviews": 500, "ccu": 900}},
            ],
        }
        lines = daily.steam_strategy_section(pack)
        text = "\n".join(lines)
        self.assertIn("对比 2026-12-02", text)
        self.assertIn("评价增量 Top 5", text)
        self.assertIn("A +12", text)
        self.assertIn("评价过千但当前在线低于 50", text)

    def test_attach_replaces_marker(self):
        with tempfile.TemporaryDirectory() as tmp:
            report = Path(tmp) / "r.md"
            report.write_text("a\n" + daily.MARKER + "\nb\n", encoding="utf-8")
            analysis = Path(tmp) / "a.md"
            analysis.write_text("### 今日判断\n正文", encoding="utf-8")
            daily.attach(report, analysis)
            text = report.read_text(encoding="utf-8")
            self.assertNotIn(daily.MARKER, text)
            self.assertIn("### 今日判断", text)


if __name__ == "__main__":
    unittest.main()
