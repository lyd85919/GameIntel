import json
import unittest
from datetime import date

from gameintel.media_sync import make_entry, sync_media

HOSTS = ["shared.akamai.steamstatic.com"]
APP = 4735720
IMAGE = f"https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/{APP}/x/header.jpg?t=1"
ROW = {
    "id": "pegs-sorcery-launch-20261201",
    "market": "steam",
    "url": f"https://store.steampowered.com/app/{APP}/Pegs_Sorcery/",
}


class Response:
    def __init__(self, body):
        self.body = body

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False

    def read(self, limit):
        return self.body


def payload(name="Pegs & Sorcery", image=IMAGE, success=True):
    return json.dumps({str(APP): {"success": success, "data": {"name": name, "header_image": image}}}).encode()


def fake_get(body, calls=None):
    def get(req, timeout):
        if calls is not None:
            calls.append(req.full_url)
        return Response(body)

    return get


class MediaSyncTests(unittest.TestCase):
    def test_adds_only_steam_briefs(self):
        rows = [ROW, {"id": "play-store", "market": "casual_mobile", "url": "https://play.google.com/store/apps/details?id=x"}]
        doc = {"schema_version": 1, "items": []}
        doc, added, errors = sync_media(doc, rows, get=fake_get(payload()),
                                        today=date(2026, 12, 2), hosts=HOSTS)
        self.assertEqual(len(added), 1)
        self.assertEqual(errors, [])
        entry = doc["items"][0]
        self.assertEqual(entry["brief_id"], ROW["id"])
        self.assertEqual(entry["product_id"], f"steam:{APP}")
        self.assertEqual(entry["display"], "editorial_preview")
        self.assertEqual(entry["reviewed_on"], "2026-12-02")
        self.assertIn("Steam 商店", entry["credit"])

    def test_second_run_is_idempotent(self):
        rows = [ROW]
        doc, added, _ = sync_media({"schema_version": 1, "items": []}, rows,
                                   get=fake_get(payload()), today=date(2026, 12, 2), hosts=HOSTS)
        self.assertEqual(len(added), 1)
        doc, added, errors = sync_media(doc, rows, get=fake_get(payload()),
                                        today=date(2026, 12, 2), hosts=HOSTS)
        self.assertEqual(added, [])
        self.assertEqual(errors, [])
        self.assertEqual(len(doc["items"]), 1)

    def test_rejects_image_outside_allowlist(self):
        body = payload(image="https://evil.example/steam/apps/4735720/header.jpg")
        doc, added, errors = sync_media({"schema_version": 1, "items": []}, [ROW],
                                        get=fake_get(body), today=date(2026, 12, 2), hosts=HOSTS)
        self.assertEqual(added, [])
        self.assertEqual(len(errors), 1)
        self.assertIn("allowed", errors[0]["error"])

    def test_api_failure_does_not_write(self):
        doc, added, errors = sync_media({"schema_version": 1, "items": []}, [ROW],
                                        get=fake_get(payload(success=False)),
                                        today=date(2026, 12, 2), hosts=HOSTS)
        self.assertEqual(added, [])
        self.assertEqual(doc["items"], [])
        self.assertEqual(len(errors), 1)

    def test_same_app_in_two_briefs_is_cached(self):
        rows = [ROW, dict(ROW, id="pegs-sorcery-followup-20261202")]
        calls = []
        doc, added, errors = sync_media({"schema_version": 1, "items": []}, rows,
                                        get=fake_get(payload(), calls),
                                        today=date(2026, 12, 2), hosts=HOSTS)
        self.assertEqual(len(added), 2)
        self.assertEqual(errors, [])
        self.assertEqual(len(calls), 1)

    def test_entry_rejects_mismatched_brief(self):
        with self.assertRaises(ValueError):
            make_entry(dict(ROW, url="https://store.steampowered.com/app/999/Other/"),
                       APP, "Pegs", IMAGE, HOSTS, "2026-12-02")


if __name__ == "__main__":
    unittest.main()
