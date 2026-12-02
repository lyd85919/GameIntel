import unittest
from datetime import date

from gameintel.media_candidates import sync_candidates

HOSTS = {
    "pocketgamer": ["media.pocketgamer.biz"],
    "mobilegamer": ["i0.wp.com"],
}
ENDPOINTS = {"pocketgamer": "https://www.pocketgamer.biz/index.rss", "mobilegamer": "https://mobilegamer.biz/feed/"}
PG_ROW = {"id": "pg-story", "market": "casual_mobile", "url": "https://www.pocketgamer.biz/story/"}
MG_ROW = {"id": "mg-story", "market": "casual_mobile", "url": "https://mobilegamer.biz/story/"}
PG_XML = (
    '<rss xmlns:media="http://search.yahoo.com/mrss/"><channel><item>'
    "<link>https://www.pocketgamer.biz/story/</link>"
    '<media:content url="https://media.pocketgamer.biz/story.jpg" medium="image"/>'
    "</item></channel></rss>"
).encode()
MG_IMAGE = "https://i0.wp.com/mobilegamer.biz/story.jpg?fit=1200%2C496&ssl=1"
MG_HTML = (
    '<html><head><title>Mobile Story</title>'
    '<meta property="og:title" content="Mobile Story">'
    f'<meta property="og:image" content="{MG_IMAGE}">'
    "</head></html>"
).encode()


class Response:
    def __init__(self, body):
        self.body = body

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False

    def read(self, limit):
        return self.body


def fake_get(pg=PG_XML, mg=MG_HTML):
    def get(req, timeout):
        if "pocketgamer" in req.full_url:
            return Response(pg)
        return Response(mg)

    return get


class MediaCandidateTests(unittest.TestCase):
    def test_collects_pending_candidates(self):
        doc, added, errors = sync_candidates({"schema_version": 1, "items": []}, [PG_ROW, MG_ROW],
                                             get=fake_get(), today=date(2026, 12, 2),
                                             hosts=HOSTS, endpoints=ENDPOINTS)
        self.assertEqual(added, ["pg-story", "mg-story"])
        self.assertEqual(errors, [])
        by_id = {item["brief_id"]: item for item in doc["items"]}
        self.assertEqual(by_id["pg-story"]["status"], "pending_review")
        self.assertEqual(by_id["pg-story"]["image_url"], "https://media.pocketgamer.biz/story.jpg")
        self.assertEqual(by_id["mg-story"]["credit"], "Mobilegamer.biz · Mobile Story")
        self.assertTrue(by_id["mg-story"]["image_url"].startswith("https://i0.wp.com/"))

    def test_second_run_is_idempotent(self):
        doc, added, _ = sync_candidates({"schema_version": 1, "items": []}, [PG_ROW, MG_ROW],
                                        get=fake_get(), today=date(2026, 12, 2), hosts=HOSTS, endpoints=ENDPOINTS)
        self.assertEqual(len(added), 2)
        doc, added, errors = sync_candidates(doc, [PG_ROW, MG_ROW], get=fake_get(),
                                             today=date(2026, 12, 2), hosts=HOSTS, endpoints=ENDPOINTS)
        self.assertEqual(added, [])
        self.assertEqual(errors, [])
        self.assertEqual(len(doc["items"]), 2)

    def test_mobilegamer_offhost_is_rejected(self):
        html = MG_HTML.replace(MG_IMAGE.encode(), b"https://evil.example/story.jpg")
        doc, added, errors = sync_candidates({"schema_version": 1, "items": []}, [MG_ROW],
                                             get=fake_get(mg=html), today=date(2026, 12, 2),
                                             hosts=HOSTS, endpoints=ENDPOINTS)
        self.assertEqual(added, [])
        self.assertEqual(len(errors), 1)

    def test_pocketgamer_missing_feed_item_is_reported(self):
        xml = PG_XML.replace(b"https://www.pocketgamer.biz/story/", b"https://www.pocketgamer.biz/other/")
        doc, added, errors = sync_candidates({"schema_version": 1, "items": []}, [PG_ROW],
                                             get=fake_get(pg=xml), today=date(2026, 12, 2),
                                             hosts=HOSTS, endpoints=ENDPOINTS)
        self.assertEqual(added, [])
        self.assertEqual(len(errors), 1)


if __name__ == "__main__":
    unittest.main()
