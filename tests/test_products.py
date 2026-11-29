import unittest
from gameintel.products import store_key,build_products,load_product_config
from gameintel.site_build import ROOT
from gameintel.radar import load_radar
from gameintel.briefs import load_issues
from gameintel.images import load_media
import json

class ProductTests(unittest.TestCase):
    def test_store_keys(self):
        self.assertEqual(store_key("https://apps.apple.com/ru/app/foo/id123?x=2"),"ios:123")
        self.assertEqual(store_key("https://play.google.com/store/apps/details?gl=us&id=com.test.app"),"android:com.test.app")
        self.assertEqual(store_key("https://store.steampowered.com/app/123/foo/"),"steam:123")
        self.assertIsNone(store_key("https://evil.example/app/123"))
        self.assertIsNone(store_key("https://play.google.com/store/apps/details?id=a.b&id=c.d"))
    def test_exact_identity_no_name_merge(self):
        a={"id":"one","title":"Same · Hook","date":"2026-11-29","market":"casual_mobile","type":"测试","summary":"A","store_url":"https://apps.apple.com/us/app/a/id123","tags":[]}
        b={**a,"id":"two","date":"2026-11-30","store_url":"https://apps.apple.com/gb/app/b/id123"}
        c={**a,"id":"three","store_url":"https://play.google.com/store/apps/details?id=com.test.app"}
        ps,links=build_products([a,b,c],[],{},{"schema_version":1})
        self.assertEqual(len(ps),2)
        self.assertEqual(links["one"],links["two"])
        self.assertNotEqual(links["one"],links["three"])
        self.assertEqual(next(p for p in ps if p["id"]=="one")["first_seen"],"2026-11-29")
        ps,links=build_products([a,b,c],[],{},{"schema_version":1,"aliases":{"android:com.test.app":"one"}})
        self.assertEqual(len(ps),1)
        self.assertEqual(len(ps[0]["stores"]),2)
    def test_actual_archive(self):
        radar=load_radar(ROOT)
        daily,_=load_issues(ROOT/"data/briefs")
        legacy=[{**r,"origin":"legacy","published_at":r["date"]} for r in json.loads((ROOT/"site/editorial.json").read_text())["items"]]
        ps,links=build_products(radar,daily+legacy,load_media(ROOT,daily+legacy),load_product_config(ROOT))
        self.assertGreaterEqual(len(ps),18)
        self.assertTrue(all(r["id"] in links for r in radar))
        self.assertTrue(any(p["name"]=="Mirrorbane" and p["cover"] for p in ps))
        self.assertTrue(all(p["release_date"] is None for p in ps))
