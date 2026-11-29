import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
from gameintel.__main__ import ROOT, initialize
from gameintel.cloud import approved

class FoundationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / "test.sqlite3"
        initialize(self.path)
        self.db = sqlite3.connect(self.path)
        self.addCleanup(self.db.close)
        self.db.execute("PRAGMA foreign_keys=ON")

    def test_source_configuration_and_init_idempotent(self):
        sources = json.loads((ROOT / "config/sources.json").read_text(encoding="utf-8"))["sources"]
        expected = {s["id"]: int(s["enabled"]) for s in sources}
        self.assertGreater(len(expected), 0)
        self.assertEqual(len(expected), len(sources))
        for source in sources:
            if source["enabled"]:
                self.assertTrue(approved(source), source["id"])
        self.assertEqual(dict(self.db.execute("SELECT id, enabled FROM sources")), expected)
        initialize(self.path)
        self.assertEqual(dict(self.db.execute("SELECT id, enabled FROM sources")), expected)

    def test_snapshot_identity_and_history(self):
        sql = """INSERT INTO snapshots (source_id,subject_type,subject_id,metric,sample_key,region,
                 observed_at,collected_at,unit,value,quality) VALUES
                 ('steam','game','demo','concurrent_players','app','global',?,?,'people',?,'observed')"""
        t1 = '2026-01-01T00:00:00Z'
        t2 = '2026-01-02T00:00:00Z'
        self.db.execute(sql,(t1,t1,10))
        self.db.execute(sql,(t2,t2,20))
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute(sql,(t1,t1,99))
        self.assertEqual(self.db.execute("SELECT count(*) FROM snapshots").fetchone()[0], 2)

    def test_missing_cannot_be_zero(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("""INSERT INTO snapshots
              (source_id,subject_type,subject_id,metric,sample_key,region,observed_at,collected_at,unit,value,quality)
              VALUES ('steam','game','demo','rank','test','global','2026-01-01T00:00:00Z',
              '2026-01-01T00:00:00Z','rank',0,'missing')""")

if __name__ == "__main__":
    unittest.main()
