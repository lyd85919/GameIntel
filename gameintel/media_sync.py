"""Attach reviewed store covers to daily briefs automatically.

Supported automatic sources: Steam official store headers and Google Play
listing images. Both are hotlinked from allowlisted store CDN hosts, credited
and removable. No binary downloads or mirroring. Other sources stay manual.
"""
from __future__ import annotations

import argparse
import json
import re
from datetime import date
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

from gameintel.briefs import load_issues
from gameintel.images import itch_target, looks_image, play_app, steam_app, steamdb_app, valid_url

ROOT = Path(__file__).resolve().parents[1]
STEAM_API = "https://store.steampowered.com/api/appdetails?appids={}&filters=basic&l=schinese"
PLAY_PAGE = "https://play.google.com/store/apps/details?id={}&hl=en"
USER_AGENT = "GameIntel/0.1 (public media sync)"
RIGHTS = "官方商店宣传图有限编辑性外链预览；独立转载许可未确认，不下载、不镜像，可移除。"
PLAY_SUFFIX = re.compile(r"\s*-\s*Apps on Google Play\s*$", re.I)
PLAY_IMAGE = re.compile(r"https://(?:play-lh\.googleusercontent\.com|lh3\.googleusercontent\.com)/[^\"'\\\s]+")
ITCH_IMAGE = re.compile(r"https://img\.itch\.zone/[^\"'\\\s]+")


def provider_hosts(root=ROOT):
    doc = json.loads((Path(root) / "config/media_sources.json").read_text(encoding="utf-8"))
    return {s["id"]: s["hosts"] for s in doc["sources"]}


def load_index(path):
    path = Path(path)
    if not path.exists():
        return {"schema_version": 1, "items": []}
    doc = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(doc, dict) or doc.get("schema_version") != 1 or not isinstance(doc.get("items"), list):
        raise ValueError("invalid media index")
    return doc


def write_index(path, doc):
    path = Path(path)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tmp.replace(path)


class PlayParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.meta = {}
        self.title = ""
        self._in_title = False

    def handle_starttag(self, tag, attrs):
        data = dict(attrs)
        if tag == "meta":
            key = (data.get("property") or data.get("name") or "").strip().lower()
            content = (data.get("content") or "").strip()
            if key and content and key not in self.meta:
                self.meta[key] = content
        elif tag == "title":
            self._in_title = True

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False

    def handle_data(self, data):
        if self._in_title:
            self.title += data


def parse_page_html(raw, suffix=None, image_pattern=None):
    text = raw.decode("utf-8", "replace") if isinstance(raw, bytes) else str(raw)
    parser = PlayParser()
    parser.feed(text)
    name = (parser.meta.get("og:title") or parser.title or "").strip()
    if suffix:
        name = suffix.sub("", name).strip()
    name = name[:80]
    image = (parser.meta.get("og:image") or parser.meta.get("twitter:image") or "").strip()
    if not image and image_pattern:
        normalized = unescape(text).replace("\\u003d", "=").replace("\\/", "/")
        match = image_pattern.search(normalized)
        image = match.group(0) if match else ""
    if not name or not image:
        raise ValueError("store page details incomplete")
    return name, image


def parse_play_html(raw):
    return parse_page_html(raw, PLAY_SUFFIX, PLAY_IMAGE)


def parse_itch_html(raw):
    return parse_page_html(raw, None, ITCH_IMAGE)


def fetch_steam(app_id, get=urlopen):
    req = Request(STEAM_API.format(app_id), headers={"User-Agent": USER_AGENT})
    with get(req, timeout=20) as response:
        raw = response.read(500_000)
    try:
        doc = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise ValueError("invalid Steam response") from exc
    payload = doc.get(str(app_id), {})
    if not payload.get("success"):
        raise ValueError("Steam app details unavailable")
    data = payload.get("data", {})
    name = str(data.get("name") or "").strip()[:80]
    image = str(data.get("header_image") or "").strip()
    if not name or not image:
        raise ValueError("Steam app details incomplete")
    return name, image


def fetch_play(package, get=urlopen):
    req = Request(PLAY_PAGE.format(package), headers={"User-Agent": USER_AGENT})
    with get(req, timeout=25) as response:
        raw = response.read(2_000_000)
    return parse_play_html(raw)


def fetch_itch(url, get=urlopen):
    req = Request(url, headers={"User-Agent": USER_AGENT})
    with get(req, timeout=25) as response:
        raw = response.read(2_000_000)
    return parse_itch_html(raw)


def source_target(url):
    app = steam_app(url) or steamdb_app(url)
    if app:
        return "steam", app, f"https://store.steampowered.com/app/{app}/"
    package = play_app(url)
    if package:
        return "android", package, f"https://play.google.com/store/apps/details?id={package}"
    key = itch_target(url)
    if key:
        return "itch", key, "https://" + key[len("itch:"):]
    return None


def make_entry(row, provider, key, name, image, hosts, reviewed_on):
    if provider == "steam":
        source_url = f"https://store.steampowered.com/app/{key}/"
        if (steam_app(row.get("url", "")) or steamdb_app(row.get("url", ""))) != key:
            raise ValueError("brief URL does not match Steam app")
        if not valid_url(image, hosts["steam"]) or not looks_image(image):
            raise ValueError("image URL is not an allowed Steam asset")
        if f"/apps/{key}/" not in urlsplit(image).path:
            raise ValueError("image does not belong to Steam app")
        product_id = f"steam:{key}"
        credit = f"Steam 商店 · {name}"
    elif provider == "android":
        source_url = f"https://play.google.com/store/apps/details?id={key}"
        if play_app(row.get("url", "")) != key:
            raise ValueError("brief URL does not match Google Play package")
        if not valid_url(image, hosts["google_play"]) or not urlsplit(image).path.strip("/"):
            raise ValueError("image URL is not an allowed Google Play asset")
        product_id = f"android:{key}"
        credit = f"Google Play 商店 · {name}"
    elif provider == "itch":
        source_url = "https://" + key[len("itch:"):]
        if itch_target(row.get("url", "")) != key:
            raise ValueError("brief URL does not match itch.io page")
        if not valid_url(image, hosts["itch"]) or not looks_image(image):
            raise ValueError("image URL is not an allowed itch.io asset")
        product_id = key
        credit = f"itch.io · {name}"
    else:
        raise ValueError("unknown media provider")
    return {
        "brief_id": row["id"],
        "product_id": product_id,
        "image_url": image,
        "source_url": source_url,
        "credit": credit,
        "display": "editorial_preview",
        "rights_note": RIGHTS,
        "reviewed_on": reviewed_on,
    }


def sync_media(doc, rows, get=urlopen, today=None, hosts=None):
    """Append missing store covers. Existing brief entries are never overwritten."""
    reviewed_on = (today or date.today()).isoformat()
    hosts = hosts or provider_hosts()
    existing = {item.get("brief_id") for item in doc["items"]}
    added, errors, cache = [], [], {}
    for row in rows:
        target = source_target(row.get("url", ""))
        if not target or row["id"] in existing:
            continue
        provider, key, source_url = target
        cache_key = provider + ":" + key
        try:
            if cache_key not in cache:
                if provider == "steam":
                    cache[cache_key] = fetch_steam(key, get=get)
                elif provider == "itch":
                    cache[cache_key] = fetch_itch(source_url, get=get)
                else:
                    cache[cache_key] = fetch_play(key, get=get)
            name, image = cache[cache_key]
            entry = make_entry(row, provider, key, name, image, hosts, reviewed_on)
        except Exception as exc:
            errors.append({"brief_id": row.get("id"), "error": str(exc)})
            continue
        doc["items"].append(entry)
        existing.add(row["id"])
        added.append(entry)
    return doc, added, errors


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--root", type=Path, default=ROOT)
    p.add_argument("--dry-run", action="store_true")
    args = p.parse_args()
    root = args.root
    rows, _ = load_issues(root / "data/briefs")
    path = root / "data/media/index.json"
    doc = load_index(path)
    doc, added, errors = sync_media(doc, rows, hosts=provider_hosts(root))
    if added and not args.dry_run:
        write_index(path, doc)
    print(json.dumps({"added": len(added), "errors": errors}, ensure_ascii=False))


if __name__ == "__main__":
    main()
