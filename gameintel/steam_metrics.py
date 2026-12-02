"""Public Steam store metrics and tag extraction for research reports."""
from __future__ import annotations

import json
import re
import subprocess
from datetime import date, datetime, timezone
from pathlib import Path
from urllib.request import Request

ROOT = Path(__file__).resolve().parents[1]
USER_AGENT = "GameIntel/0.1 (public research)"
APP_URL = "https://store.steampowered.com/api/appdetails?appids={}&l=english&cc=us"
STORE_URL = "https://store.steampowered.com/app/{}/"
CCU_URL = "https://api.steampowered.com/ISteamUserStats/GetNumberOfCurrentPlayers/v1/?appid={}"
EMPTY_STORE = {"tags": [], "review_score": None, "positive_pct": None, "total_reviews": None,
               "recent_positive_pct": None, "recent_reviews": None}


def _curl(url, timeout=25):
    proc = subprocess.run(
        ["curl", "-sSL", "--ipv4", "--retry", "2", "--retry-delay", "1",
         "--max-time", str(timeout), "-A", USER_AGENT, url],
        capture_output=True,
    )
    if proc.returncode != 0:
        message = proc.stderr.decode("utf-8", "replace").strip()
        raise OSError(message[:200] or f"curl exit {proc.returncode}")
    return proc.stdout


def fetch(url, get=None, limit=3_000_000):
    if get is None:
        return _curl(url)[:limit]
    req = Request(url, headers={"User-Agent": USER_AGENT, "Accept-Language": "en-US,en;q=0.9"})
    with get(req, timeout=25) as response:
        return response.read(limit)


def parse_store_html(raw, app_id):
    text = raw.decode("utf-8", "replace") if isinstance(raw, bytes) else str(raw)
    tags = []
    match = re.search(r'"tags":\[([^\]]*)\][^{}]*?"appids":\[' + str(app_id) + r'\]', text)
    if match:
        try:
            tags = json.loads("[" + match.group(1) + "]")
        except json.JSONDecodeError:
            tags = []
    if not tags:
        tags = [t.strip() for t in re.findall(r'<a[^>]+class="app_tag"[^>]*>([^<]+)</a>', text) if t.strip()]
    score = re.search(r'class="game_review_summary[^"]*">([^<]+)</span>', text)
    total = re.search(r'\((\d+)% of ([\d,]+)\)', text)
    recent = re.search(r'(\d+)% of the ([\d,]+) user reviews in the last 30 days', text)
    return {
        "tags": tags[:12],
        "review_score": score.group(1).strip() if score else None,
        "positive_pct": int(total.group(1)) if total else None,
        "total_reviews": int(total.group(2).replace(",", "")) if total else None,
        "recent_positive_pct": int(recent.group(1)) if recent else None,
        "recent_reviews": int(recent.group(2).replace(",", "")) if recent else None,
    }


def app_details(app_id, get=None):
    doc = json.loads(fetch(APP_URL.format(app_id), get))
    payload = doc.get(str(app_id), {})
    if not payload.get("success"):
        raise ValueError("Steam appdetails unavailable")
    return payload["data"]


def current_players(app_id, get=None):
    doc = json.loads(fetch(CCU_URL.format(app_id), get))
    response = doc.get("response", {})
    if response.get("result") != 1:
        raise ValueError("Steam player count unavailable")
    return int(response.get("player_count", 0))


def normalize(app_id, details, store, ccu):
    price = ""
    if details.get("is_free"):
        price = "免费"
    else:
        price = (details.get("price_overview") or {}).get("final_formatted", "")
    platforms = [name for key, name in (("windows", "Windows"), ("mac", "macOS"), ("linux", "Linux")) if details.get("platforms", {}).get(key)]
    release = details.get("release_date") or {}
    return {
        "app_id": int(app_id),
        "name": details.get("name", ""),
        "type": details.get("type", ""),
        "release_date": release.get("date", ""),
        "coming_soon": bool(release.get("coming_soon")),
        "price": price,
        "developers": details.get("developers", []),
        "publishers": details.get("publishers", []),
        "genres": [g.get("description", "") for g in details.get("genres", [])],
        "platforms": platforms,
        "short_description": details.get("short_description", ""),
        "store_url": STORE_URL.format(app_id),
        "ccu": ccu,
        **store,
    }


def collect(app_ids, get=None, today=None):
    day = (today or date.today()).isoformat()
    games, errors = [], []
    for app_id in sorted({int(x) for x in app_ids}):
        try:
            details = app_details(app_id, get)
        except Exception as exc:
            errors.append({"app_id": app_id, "error": str(exc)})
            continue
        store = dict(EMPTY_STORE)
        try:
            store = parse_store_html(fetch(STORE_URL.format(app_id), get), app_id)
        except Exception:
            pass
        ccu = None
        try:
            ccu = current_players(app_id, get)
        except Exception:
            pass
        games.append(normalize(app_id, details, store, ccu))
    return {
        "schema_version": 1,
        "date": day,
        "fetched_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "games": games,
        "errors": errors,
    }


def snapshot_path(root, day):
    return Path(root) / "data/research/steam" / f"{day}.json"


def save_snapshot(root, snapshot):
    path = snapshot_path(root, snapshot["date"])
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(snapshot, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tmp.replace(path)
    return path


def load_snapshot(path):
    doc = json.loads(Path(path).read_text(encoding="utf-8"))
    if doc.get("schema_version") != 1 or not isinstance(doc.get("games"), list):
        raise ValueError("invalid Steam snapshot")
    return doc
