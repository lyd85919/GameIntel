import argparse
import json
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def initialize(path):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(path) as db:
        db.execute("PRAGMA foreign_keys=ON")
        db.executescript((ROOT / "gameintel/schema.sql").read_text(encoding="utf-8"))
        sources = json.loads((ROOT / "config/sources.json").read_text(encoding="utf-8"))
        db.executemany("""INSERT INTO sources
          (id,name,market,homepage,kind,endpoint,enabled,verification,redistribution)
          VALUES (:id,:name,:market,:homepage,:kind,:endpoint,:enabled,:verification,:redistribution)
          ON CONFLICT(id) DO NOTHING""", sources["sources"])
        taxonomy = json.loads((ROOT / "config/taxonomy.json").read_text(encoding="utf-8"))
        db.executemany("INSERT OR IGNORE INTO taxonomy VALUES (?,?,?)",
                       [(taxonomy["version"], dimension, tag)
                        for dimension, tags in taxonomy["dimensions"].items()
                        for tag in tags])

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["init"])
    parser.add_argument("--db", default=str(ROOT / ".local/gameintel.sqlite3"))
    args = parser.parse_args()
    initialize(args.db)
    print(f"Initialized: {args.db}")

if __name__ == "__main__":
    main()
