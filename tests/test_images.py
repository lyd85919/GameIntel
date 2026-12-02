import json
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from gameintel.images import image_candidates, rss_image_candidates, valid_url, steam_app, steamdb_app, play_app, itch_target, load_media
from gameintel.site_build import ROOT
from gameintel.briefs import load_issues

class ImageTests(unittest.TestCase):
    def test_priority_and_types(self):
        xml='<item xmlns:media="http://search.yahoo.com/mrss/"><enclosure url="https://img.itch.zone/music.mp3" type="audio/mpeg"/><media:content url="https://img.itch.zone/video.mp4" medium="video"/><media:content url="https://img.itch.zone/full.png" medium="image"/><imageurl>https://img.itch.zone/thumb.png</imageurl><description>&lt;img src="https://img.itch.zone/fallback.jpg"&gt;</description></item>'
        self.assertEqual(image_candidates(ET.fromstring(xml),["img.itch.zone"]),["https://img.itch.zone/thumb.png","https://img.itch.zone/full.png","https://img.itch.zone/fallback.jpg"])
    def test_url_restrictions(self):
        for u in ["http://img.itch.zone/a.png","https://img.itch.zone.evil/a.png","https://user@img.itch.zone/a.png","https://img.itch.zone:999/a.png"]:
            self.assertFalse(valid_url(u,["img.itch.zone"]))
        self.assertIsNone(steam_app("https://example.org/app/123"))
    def test_pending_feed(self):
        raw=b'<rss><channel><item><link>https://x.itch.io/y</link><imageurl>https://img.itch.zone/cover.png</imageurl></item></channel></rss>'
        self.assertEqual(rss_image_candidates(raw,["img.itch.zone"])[0]["display"],"pending_review")
        with self.assertRaises(ValueError):
            rss_image_candidates(b'<!DOCTYPE rss><rss/>',[])
    def test_real_index(self):
        rows,_=load_issues(ROOT/"data/briefs")
        media=load_media(ROOT,rows)
        self.assertGreaterEqual(len(media),3)
        self.assertTrue(all(m["display"]=="editorial_preview" for m in media.values()))
        self.assertTrue(set(media) <= {r["id"] for r in rows})

    def test_play_app_and_media(self):
        self.assertEqual(play_app("https://play.google.com/store/apps/details?id=com.tripledot.jiglayer"),"com.tripledot.jiglayer")
        self.assertIsNone(play_app("https://play.google.com/store/apps/details"))
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            (root/"config").mkdir()
            (root/"data/media").mkdir(parents=True)
            cfg={"schema_version":1,"sources":[
                {"id":"steam","hosts":["shared.akamai.steamstatic.com"]},
                {"id":"google_play","hosts":["play-lh.googleusercontent.com"]}]}
            media={"schema_version":1,"items":[{
                "brief_id":"x","product_id":"android:com.a.b",
                "image_url":"https://play-lh.googleusercontent.com/abc=w240",
                "source_url":"https://play.google.com/store/apps/details?id=com.a.b",
                "credit":"Google Play 商店 · A","display":"editorial_preview",
                "rights_note":"仅编辑预览","reviewed_on":"2026-12-02"}]}
            (root/"config/media_sources.json").write_text(json.dumps(cfg),encoding="utf-8")
            (root/"data/media/index.json").write_text(json.dumps(media),encoding="utf-8")
            rows=[{"id":"x","url":"https://play.google.com/store/apps/details?id=com.a.b"}]
            result=load_media(root,rows)
            self.assertIn("x",result)
            self.assertEqual(result["x"]["image_url"],"https://play-lh.googleusercontent.com/abc=w240")

    def test_steamdb_itch_targets_and_itch_media(self):
        self.assertEqual(steamdb_app("https://steamdb.info/app/123/"),"123")
        self.assertIsNone(steamdb_app("https://steamdb.info/upcoming/"))
        self.assertEqual(itch_target("https://studio.itch.io/game"),"itch:studio.itch.io/game")
        self.assertIsNone(itch_target("https://itch.io/"))
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            (root/"config").mkdir()
            (root/"data/media").mkdir(parents=True)
            cfg={"schema_version":1,"sources":[
                {"id":"steam","hosts":["shared.akamai.steamstatic.com"]},
                {"id":"google_play","hosts":["play-lh.googleusercontent.com"]},
                {"id":"itch","hosts":["img.itch.zone"]}]}
            media={"schema_version":1,"items":[{
                "brief_id":"x","product_id":"itch:studio.itch.io/game",
                "image_url":"https://img.itch.zone/abc.png",
                "source_url":"https://studio.itch.io/game",
                "credit":"itch.io · Game","display":"editorial_preview",
                "rights_note":"仅编辑预览","reviewed_on":"2026-12-02"}]}
            (root/"config/media_sources.json").write_text(json.dumps(cfg),encoding="utf-8")
            (root/"data/media/index.json").write_text(json.dumps(media),encoding="utf-8")
            rows=[{"id":"x","url":"https://studio.itch.io/game"}]
            result=load_media(root,rows)
            self.assertIn("x",result)
            self.assertEqual(result["x"]["image_url"],"https://img.itch.zone/abc.png")
