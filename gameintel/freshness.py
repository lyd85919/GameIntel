"""Snapshot freshness checks, used by CI to fail loudly on stale data."""
from __future__ import annotations

import argparse
import json
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TRACKS = {
    "steam-strategy": "data/research/steam",
    "steam-casual": "data/research/steam-casual",
    "minigame": "data/research/minigame",
}


def latest(directory):
    paths = sorted(Path(directory).glob("????-??-??.json"))
    return paths[-1] if paths else None


def age_days(day, today=None):
    year, month, dom = (int(part) for part in day.split("-"))
    return ((today or date.today()) - date(year, month, dom)).days


def report(root=ROOT, max_age=2, today=None):
    rows = []
    for track, relative in TRACKS.items():
        path = latest(Path(root) / relative)
        if not path:
            rows.append({"track": track, "date": None, "age_days": None, "errors": 0, "status": "missing"})
            continue
        try:
            doc = json.loads(path.read_text(encoding="utf-8"))
            errors = len(doc.get("errors") or [])
        except (OSError, ValueError):
            rows.append({"track": track, "date": path.stem, "age_days": None, "errors": None, "status": "unreadable"})
            continue
        age = age_days(path.stem, today)
        status = "stale" if age > max_age else "ok"
        rows.append({
            "track": track,
            "date": path.stem,
            "age_days": age,
            "errors": errors,
            "status": status,
            "fetched_at": doc.get("fetched_at"),
        })
    return rows


def problems(rows):
    return [row for row in rows if row["status"] != "ok"]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--max-age", type=int, default=2)
    args = parser.parse_args()
    rows = report(args.root, args.max_age)
    for row in rows:
        print(f"{row['track']}: {row['status']} date={row['date']} age={row['age_days']} errors={row['errors']}")
    bad = problems(rows)
    if bad:
        raise SystemExit(f"{len(bad)} 个快照过期或缺失")


if __name__ == "__main__":
    main()
