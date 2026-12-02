import json
import unittest
from datetime import date

from gameintel.media_sync import make_entry, parse_itch_html, parse_play_html, sync_media

HOSTS = {
    "steam": ["shared.akamai.steamstatic.com"],
    "google_play": ["play-lh.googleusercontent.com"],
    "itch": ["img.itch.zone"],
}
APP = 4735720
STEAM_IMAGE = f"https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/{APP}/x/header.jpg?t=1"
STEAM_ROW = {
    "id": "pegs-sorcery-launch-20261201",
    "market": "steam",
    "url": f"https://store.steampowered.com/app/{APP}/Pegs_Sorcery/",
}
PLAY_ROW = {
    "id": "jiglayer-store-update-20261130",
    "market": "casual_mobile",
    "url": "https://play.google.com/store/apps/details?gl=fi&hl=en&id=com.tripledot.jiglayer",
}
PLAY_IMAGE = "https://play-lh.googleusercontent.com/abc123=w240-h480-rw"
PLAY_HTML = (
    '<html><head><title>Jiglayer - Apps on Google Play</title>'
    '<meta property="og:title" content="Jiglayer - Apps on Google Play">'
    f'<meta property="og:image" content="{PLAY_IMAGE}">'
    "</head></html>"
).encode()
ITCH_ROW = {
    "id": "some-game-release-20261202",
    "market": "steam",
    "url": "https://studio.itch.io/some-game",
}
ITCH_IMAGE = "https://img.itch.zone/abc/cover.png"
ITCH_HTML = (
    '<html><head><title>Some Game by Studio</title>'
    '<meta property="og:title" content="Some Game by Studio">'
    f'<meta property="og:image" content="{ITCH_IMAGE}">'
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


def steam_payload(success=True, image=STEAM_IMAGE):
    return json.dumps({str(APP): {"success": success, "data": {"name": "Pegs & Sorcery", "header_image": image}}}).encode()


def fake_get(steam_body=None, play_body=None, itch_body=None, calls=None):
    def get(req, timeout):
        if calls is not None:
            calls.append(req.full_url)
        if "play.google.com" in req.full_url:
            return Response(play_body if play_body is not None else PLAY_HTML)
        if "itch.io" in req.full_url:
            return Response(itch_body if itch_body is not None else ITCH_HTML)
        return Response(steam_body if steam_body is not None else steam_payload())

    return get


class MediaSyncTests(unittest.TestCase):
    def test_adds_steam_and_play(self):
        rows = [STEAM_ROW, PLAY_ROW, {"id": "other", "market": "mini_game", "url": "https://example.com/news"}]
        doc, added, errors = sync_media({"schema_version": 1, "items": []}, rows,
                                        get=fake_get(), today=date(2026, 12, 2), hosts=HOSTS)
        self.assertEqual(len(added), 2)
        self.assertEqual(errors, [])
        by_product = {entry["product_id"]: entry for entry in doc["items"]}
        self.assertEqual(by_product[f"steam:{APP}"]["display"], "editorial_preview")
        play = by_product["android:com.tripledot.jiglayer"]
        self.assertEqual(play["credit"], "Google Play 商店 · Jiglayer")
        self.assertEqual(play["reviewed_on"], "2026-12-02")
        self.assertIn("play.google.com", play["source_url"])

    def test_adds_steamdb_and_itch(self):
        steamdb = {"id": "steamdb-app-20261202", "market": "steam", "url": f"https://steamdb.info/app/{APP}/"}
        doc, added, errors = sync_media({"schema_version": 1, "items": []}, [steamdb, ITCH_ROW],
                                        get=fake_get(), today=date(2026, 12, 2), hosts=HOSTS)
        self.assertEqual(len(added), 2)
        self.assertEqual(errors, [])
        by_product = {entry["product_id"]: entry for entry in doc["items"]}
        self.assertEqual(by_product[f"steam:{APP}"]["source_url"], f"https://store.steampowered.com/app/{APP}/")
        itch = by_product["itch:studio.itch.io/some-game"]
        self.assertEqual(itch["credit"], "itch.io · Some Game by Studio")
        self.assertEqual(itch["image_url"], ITCH_IMAGE)

    def test_parses_itch_metadata(self):
        name, image = parse_itch_html(ITCH_HTML)
        self.assertEqual(name, "Some Game by Studio")
        self.assertEqual(image, ITCH_IMAGE)

    def test_second_run_is_idempotent(self):
        rows = [STEAM_ROW, PLAY_ROW]
        doc, added, _ = sync_media({"schema_version": 1, "items": []}, rows,
                                   get=fake_get(), today=date(2026, 12, 2), hosts=HOSTS)
        self.assertEqual(len(added), 2)
        doc, added, errors = sync_media(doc, rows, get=fake_get(),
                                        today=date(2026, 12, 2), hosts=HOSTS)
        self.assertEqual(added, [])
        self.assertEqual(errors, [])
        self.assertEqual(len(doc["items"]), 2)

    def test_parses_play_metadata(self):
        name, image = parse_play_html(PLAY_HTML)
        self.assertEqual(name, "Jiglayer")
        self.assertEqual(image, PLAY_IMAGE)

    def test_rejects_play_image_outside_allowlist(self):
        body = PLAY_HTML.replace(PLAY_IMAGE.encode(), b"https://evil.example/icon=w240")
        doc, added, errors = sync_media({"schema_version": 1, "items": []}, [PLAY_ROW],
                                        get=fake_get(play_body=body),
                                        today=date(2026, 12, 2), hosts=HOSTS)
        self.assertEqual(added, [])
        self.assertEqual(len(errors), 1)
        self.assertIn("allowed", errors[0]["error"])

    def test_rejects_steam_image_outside_allowlist(self):
        body = steam_payload(image="https://evil.example/steam/apps/4735720/header.jpg")
        doc, added, errors = sync_media({"schema_version": 1, "items": []}, [STEAM_ROW],
                                        get=fake_get(steam_body=body),
                                        today=date(2026, 12, 2), hosts=HOSTS)
        self.assertEqual(added, [])
        self.assertEqual(len(errors), 1)

    def test_api_failure_does_not_write(self):
        doc, added, errors = sync_media({"schema_version": 1, "items": []}, [STEAM_ROW],
                                        get=fake_get(steam_body=steam_payload(success=False)),
                                        today=date(2026, 12, 2), hosts=HOSTS)
        self.assertEqual(added, [])
        self.assertEqual(doc["items"], [])
        self.assertEqual(len(errors), 1)

    def test_same_app_in_two_briefs_is_cached(self):
        rows = [STEAM_ROW, dict(STEAM_ROW, id="pegs-sorcery-followup-20261202")]
        calls = []
        doc, added, errors = sync_media({"schema_version": 1, "items": []}, rows,
                                        get=fake_get(calls=calls),
                                        today=date(2026, 12, 2), hosts=HOSTS)
        self.assertEqual(len(added), 2)
        self.assertEqual(errors, [])
        self.assertEqual(len(calls), 1)

    def test_entry_rejects_mismatched_brief(self):
        with self.assertRaises(ValueError):
            make_entry(dict(STEAM_ROW, url="https://store.steampowered.com/app/999/Other/"),
                       "steam", APP, "Pegs", STEAM_IMAGE, HOSTS, "2026-12-02")


if __name__ == "__main__":
    unittest.main()
