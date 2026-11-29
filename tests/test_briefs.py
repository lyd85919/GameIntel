import json
import tempfile
import unittest
from pathlib import Path
from gameintel.briefs import validate_issue, load_issues

def sample(day="2026-11-29"):
    return {"schema_version":1,"issue_date":day,"coverage":{"mini_game":"暂无","casual_mobile":"已核实","steam":"暂无"},"items":[{"id":"sample-game-test","market":"casual_mobile","type":"新品测试","title":"样本游戏开始测试","summary":"这是一段仅用于验证数据结构的中文测试文本，不属于真实行业情报，也不会发布到正式网页。测试覆盖中文简讯字段及历史重复事件处理。","source":"Example","url":"https://example.com/news","published_at":"2026-11-28","tags":["测试"]}]}

class BriefTests(unittest.TestCase):
    def test_validation(self):
        doc=sample()
        self.assertEqual(validate_issue(doc,"2026-11-29"),doc)
        doc["items"][0]["summary"]="English only"
        with self.assertRaises(ValueError):
            validate_issue(doc,"2026-11-29")

    def test_duplicate_and_date(self):
        with tempfile.TemporaryDirectory() as temp:
            for day in ["2026-11-29","2026-11-30"]:
                (Path(temp)/(day+".json")).write_text(json.dumps(sample(day)),encoding="utf-8")
            rows,issues=load_issues(temp)
            self.assertEqual(len(rows),1)
            self.assertEqual(rows[0]["date"],"2026-11-29")
            self.assertEqual(len(issues),2)

    def test_reject_test_or_unsafe_fields(self):
        doc=sample()
        doc["items"][0]["test_only"]=True
        with self.assertRaises(ValueError):
            validate_issue(doc,"2026-11-29")
