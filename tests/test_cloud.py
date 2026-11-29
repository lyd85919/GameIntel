import json
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from gameintel.cloud import append_monthly, run, steam_record, rss_records

NOW = datetime(2026, 1, 31, 23, 59, tzinfo=timezone.utc)
LATER = datetime(2026, 2, 1, 0, 1, tzinfo=timezone.utc)
STEAM = {"id":"steam","kind":"official_api","endpoint":"https://example.com/api","enabled":True,
         "verification":"verified","redistribution":"approved"}
RSS = {"id":"rss","kind":"rss","endpoint":"https://example.com/feed","enabled":True,
       "verification":"verified","redistribution":"approved"}

def steam_response(url):
    return b'{"response":{"result":1,"player_count":42}}'

class CloudTests(unittest.TestCase):
    def test_disabled_and_unverified_do_not_fetch(self):
        def forbidden(url):
            self.fail("unapproved source called")
        with tempfile.TemporaryDirectory() as d:
            report = run({"sources":[dict(STEAM,verification="pending"),dict(RSS,enabled=False)]},
                         {"steam":[123]},d,get=forbidden,pause=lambda n:None)
            self.assertEqual(report["enabled_sources"],0)
            self.assertEqual(list(Path(d).iterdir()),[])

    def test_monthly_append_and_dedupe(self):
        with tempfile.TemporaryDirectory() as d:
            first = steam_record(STEAM,123,NOW,steam_response)
            second = steam_record(STEAM,123,LATER,steam_response)
            self.assertEqual(append_monthly(d,"snapshots",[first,second]),2)
            self.assertEqual(append_monthly(d,"snapshots",[dict(first,value=99),second]),0)
            rows = json.loads((Path(d)/"snapshots/2026-01.json").read_text())["rows"]
            self.assertEqual(rows[0]["value"],42)
            self.assertTrue((Path(d)/"snapshots/2026-02.json").exists())

    def test_rss_links_only_and_global_dedupe(self):
        xml = b"<rss><channel><item><title>Private content</title><link>https://example.com/a</link><description>Not published</description></item></channel></rss>"
        with tempfile.TemporaryDirectory() as d:
            first = rss_records(RSS,NOW,lambda url:xml)
            second = rss_records(RSS,LATER,lambda url:xml)
            self.assertEqual(append_monthly(d,"news",first),1)
            self.assertEqual(append_monthly(d,"news",second),0)
            self.assertNotIn("title",first[0])

    def test_failure_does_not_write_zero(self):
        with tempfile.TemporaryDirectory() as d:
            result = run({"sources":[STEAM]},{"steam":[123]},d,get=lambda url:b'{}',
                         clock=lambda:NOW,pause=lambda n:None)
            self.assertEqual(result["failures"],1)
            self.assertEqual(list(Path(d).iterdir()),[])

if __name__ == "__main__":
    unittest.main()

class PublicLinkTests(unittest.TestCase):
    def test_documented_feed_only_exports_links(self):
        xml = b"<rss><channel><item><link>https://example.com/new</link><title>Do not copy</title></item></channel></rss>"
        source = dict(RSS, verification="feed_documented", redistribution="links_only")
        with tempfile.TemporaryDirectory() as d:
            report = run({"sources":[source]},{"steam":[]},d,get=lambda url:xml,
                         clock=lambda:NOW,pause=lambda n:None)
            self.assertEqual(report["news"],1)
            row = json.loads((Path(d)/"news/2026-01.json").read_text())["rows"][0]
            self.assertEqual(set(row),{"id","source_id","canonical_url","collected_at"})
