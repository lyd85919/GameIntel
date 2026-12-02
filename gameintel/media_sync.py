"""Attach reviewed Steam store header covers to daily briefs automatically.

Policy: only Steam official store header images, hotlinked from an allowlisted
Steam CDN host, with credit and a removable editorial-preview note. No binary
downloads or mirroring. Every other source stays manual/pending review.
"""
from __future__ import annotations

import argparse
import json
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

from gameintel.briefs import load_issues
from gameintel.images import looks_image, steam_app, valid_url

ROOT = Path(__file__).resolve().parents[1]
API = "https://store.steampowered.com/api/appdetails?appids={}&filters=basic&l=schinese"
USER_AGENT = "GameIntel/0.1 (public media sync)"
RIGHTS = "官方商店宣传图有限编辑性外链预览；独立转载许可未确认，不下载、不镜像，可移除。"


def steam_hosts(root=ROOT):
    doc = json.loads((Path(root) / "config/media_sources.json").read_text(encoding="utf-8"))
    return next(s["hosts"] for s in doc["sources"] if s["id"] == "steam")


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


def fetch_steam(app_id, get=urlopen):
    req = Request(API.format(app_id), headers={"User-Agent": USER_AGENT})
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


def make_entry(row, app_id, name, image, hosts, reviewed_on):
    source_url = f"https://store.steampowered.com/app/{app_id}/"
    if steam_app(row.get("url", "")) != str(app_id):
        raise ValueError("brief URL does not match Steam app")
    if not valid_url(image, hosts) or not looks_image(image):
        raise ValueError("image URL is not an allowed Steam asset")
    if f"/apps/{app_id}/" not in urlsplit(image).path:
        raise ValueError("image does not belong to app")
    return {
        "brief_id": row["id"],
        "product_id": f"steam:{app_id}",
        "image_url": image,
        "source_url": source_url,
        "credit": f"Steam 商店 · {name}",
        "display": "editorial_preview",
        "rights_note": RIGHTS,
        "reviewed_on": reviewed_on,
    }


def sync_media(doc, rows, get=urlopen, today=None, hosts=None):
    """Append missing Steam covers. Existing brief entries are never overwritten."""
    reviewed_on = (today or date.today()).isoformat()
    hosts = hosts or steam_hosts()
    existing = {item.get("brief_id") for item in doc["items"]}
    added, errors, cache = [], [], {}
    for row in rows:
        app_id = steam_app(row.get("url", ""))
        if not app_id or row["id"] in existing:
            continue
        try:
            if app_id not in cache:
                cache[app_id] = fetch_steam(app_id, get=get)
            name, image = cache[app_id]
            entry = make_entry(row, app_id, name, image, hosts, reviewed_on)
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
    doc, added, errors = sync_media(doc, rows, hosts=steam_hosts(root))
    if added and not args.dry_run:
        write_index(path, doc)
    print(json.dumps({"added": len(added), "errors": errors}, ensure_ascii=False))


if __name__ == "__main__":
    main()
