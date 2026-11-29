import json
import tempfile
import unittest
from datetime import date
from pathlib import Path
from gameintel.brief_audit import audit

def write_issue(directory, day, ids):
    doc={"schema_version":1,"issue_date":day,
         "coverage":{"mini_game":"暂无","casual_mobile":"测试","steam":"暂无"},
         "items":[{"id":i,"market":"casual_mobile","type":"测试","title":"测试简讯标题",
                   "summary":"这是用于测试归档数据结构的中文样本文字，不代表实际行业新闻。此段文字仅供自动验收测试使用，确保正文长度符合数据合同。",
                   "source":"Example","url":"https://example.com/news","published_at":None,"tags":[]} for i in ids]}
    (Path(directory)/(day+".json")).write_text(json.dumps(doc),encoding="utf-8")

class BriefAuditTests(unittest.TestCase):
    def test_missing_day(self):
        with tempfile.TemporaryDirectory() as tmp:
            write_issue(tmp,"2026-11-29",["sample-one"])
            r=audit(tmp,date(2026,12,1))
            self.assertEqual(r["valid_days"],1)
            self.assertFalse(r["archive_gate_passed"])

    def test_shared_url_and_empty_issue(self):
        with tempfile.TemporaryDirectory() as tmp:
            write_issue(tmp,"2026-11-29",["sample-one","sample-two"])
            write_issue(tmp,"2026-11-30",[])
            write_issue(tmp,"2026-12-01",["sample-three"])
            r=audit(tmp,date(2026,12,1))
            self.assertTrue(r["archive_gate_passed"])
            self.assertEqual(r["nonempty_days"],2)
            self.assertEqual(r["days"][0]["unique_source_urls"],1)

    def test_duplicate_across_days(self):
        with tempfile.TemporaryDirectory() as tmp:
            write_issue(tmp,"2026-11-29",["sample-one"])
            write_issue(tmp,"2026-11-30",["sample-one"])
            r=audit(tmp,date(2026,11,30),2)
            self.assertFalse(r["archive_gate_passed"])
            self.assertEqual(len(r["duplicate_event_ids"]),1)
