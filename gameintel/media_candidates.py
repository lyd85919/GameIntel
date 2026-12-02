"""Collect pending news image candidates. Never publishes them."""
from __future__ import annotations

import argparse
import json
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

from gameintel.briefs import load_issues
from gameintel.images import looks_image, rss_image_candidates, valid_url
from gameintel.media_sync import parse_page_html, provider_hosts

ROOT = Path(__file__).resolve().parents[1]
USER_AGENT = "GameIntel/0.1 (media candidates)"


def source_endpoints(root=ROOT):
    doc = json.loads((Path(root) / "config/sources.json").read_text(encoding="utf-8"))
    return {s["id"]: s["endpoint"] for s in doc["sources"] if s.get("endpoint")}


def norm(url):
    try:
        u = urlsplit(url)
        return ((u.hostname or "").lower() + u.path.rstrip("/"))
    except ValueError:
        return url


def news_provider(url):
    host = (urlsplit(url).hostname or "").lower()
    if host in ("pocketgamer.biz", "www.pocketgamer.biz"):
        return "pocketgamer"
    if host in ("mobilegamer.biz", "www.mobilegamer.biz"):
        return "mobilegamer"
    return None


def fetch(url, get=urlopen, limit=2_000_000):
    req = Request(url, headers={"User-Agent": USER_AGENT})
    with get(req, timeout=25) as response:
        return response.read(limit)


def load_candidates(path):
    path = Path(path)
    if not path.exists():
        return {"schema_version": 1, "items": []}
    doc = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(doc, dict) or doc.get("schema_version") != 1 or not isinstance(doc.get("items"), list):
        raise ValueError("invalid media candidates")
    return doc


def write_candidates(path, doc):
    path = Path(path)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tmp.replace(path)


def pocketgamer_map(endpoint, hosts, get=urlopen):
    rows = rss_image_candidates(fetch(endpoint, get), hosts)
    return {norm(row["source_url"]): row["image_candidates"] for row in rows if row["image_candidates"]}


def sync_candidates(doc, rows, get=urlopen, today=None, hosts=None, endpoints=None):
    """Collect pending_review candidates. Existing brief entries are never overwritten."""
    captured_on = (today or date.today()).isoformat()
    hosts = hosts or provider_hosts()
    endpoints = endpoints or source_endpoints()
    existing = {item.get("brief_id") for item in doc["items"]}
    added, errors = [], []
    pocketgamer = None
    for row in rows:
        provider = news_provider(row.get("url", ""))
        if not provider or row["id"] in existing:
            continue
        try:
            if provider == "pocketgamer":
                if pocketgamer is None:
                    pocketgamer = pocketgamer_map(endpoints["pocketgamer"], hosts["pocketgamer"], get)
                images = pocketgamer.get(norm(row["url"]))
                if not images:
                    raise ValueError("no RSS image candidate")
                image = images[0]
                credit = "PocketGamer.biz"
            else:
                name, image = parse_page_html(fetch(row["url"], get))
                if not valid_url(image, hosts["mobilegamer"]) or not looks_image(image):
                    raise ValueError("image URL is not an allowed Mobilegamer asset")
                credit = f"Mobilegamer.biz · {name}"
        except Exception as exc:
            errors.append({"brief_id": row.get("id"), "error": str(exc)})
            continue
        doc["items"].append({
            "brief_id": row["id"],
            "source_id": provider,
            "source_url": row["url"],
            "image_url": image,
            "credit": credit,
            "status": "pending_review",
            "captured_on": captured_on,
        })
        existing.add(row["id"])
        added.append(row["id"])
    return doc, added, errors


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--root", type=Path, default=ROOT)
    p.add_argument("--dry-run", action="store_true")
    args = p.parse_args()
    root = args.root
    rows, _ = load_issues(root / "data/briefs")
    path = root / "data/media/candidates.json"
    doc = load_candidates(path)
    doc, added, errors = sync_candidates(doc, rows, hosts=provider_hosts(root), endpoints=source_endpoints(root))
    if added and not args.dry_run:
        write_candidates(path, doc)
    print(json.dumps({"added": added, "errors": errors}, ensure_ascii=False))


if __name__ == "__main__":
    main()
