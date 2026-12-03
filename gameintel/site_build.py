"""Build the static website from reviewed editorial and monthly public history."""
import argparse
import hashlib
import json
import shutil
from datetime import datetime, timezone
from pathlib import Path
from collections import Counter
from gameintel.briefs import load_issues
from gameintel.images import load_media
from gameintel.radar import load_radar
from gameintel.products import build_products, load_product_config

ROOT = Path(__file__).resolve().parents[1]

def load_rows(kind):
    rows = []
    for path in sorted((ROOT/"data/history"/kind).glob("????-??.json")):
        doc = json.loads(path.read_text(encoding="utf-8"))
        if doc["schema_version"] != 1:
            raise ValueError("Unsupported history version")
        rows.extend(doc["rows"])
    return sorted(rows,key=lambda row: row.get("collected_at",""),reverse=True)

def load_research():
    packs = {}
    for key, filename in (
        ("steam_casual", "steam-casual.json"),
        ("steam_strategy", "steam-strategy.json"),
        ("minigame", "minigame-match3.json"),
    ):
        path = ROOT / "exports" / filename
        if not path.exists():
            continue
        doc = json.loads(path.read_text(encoding="utf-8"))
        if doc.get("schema_version") == 1 and doc.get("track"):
            packs[key] = doc
    return packs


def build(out):
    out = Path(out)
    out.mkdir(parents=True,exist_ok=True)
    for name in ["index.html","style.css","app.js"]:
        shutil.copyfile(ROOT/"site"/name,out/name)
    editorial=json.loads((ROOT/"site/editorial.json").read_text(encoding="utf-8"))["items"]
    sources=json.loads((ROOT/"config/sources.json").read_text(encoding="utf-8"))["sources"]
    daily, issues = load_issues(ROOT/"data/briefs")
    # Keep legacy items available, while avoiding duplication with daily briefs.
    daily_urls = {row["url"] for row in daily}
    legacy = [{**row,"origin":"legacy","published_at":row["date"]}
              for row in editorial if row["url"] not in daily_urls]
    raw = load_rows("news")
    counts = Counter(row["source_id"] for row in raw)
    last = {}
    for row in raw:
        sid = row["source_id"]
        last[sid] = max(last.get(sid,""),row["collected_at"])
    public_sources=[{**{k:s[k] for k in ("id","name","market","homepage","enabled")},
                     "collected_count":counts[s["id"]],"last_discovered_at":last.get(s["id"])} for s in sources]
    radar=load_radar(ROOT)
    media=load_media(ROOT,daily+legacy)
    products,product_links=build_products(radar,daily+legacy,media,load_product_config(ROOT))
    data={"schema_version":2,"built_at":datetime.now(timezone.utc).isoformat(timespec="seconds"),
          "editorial":sorted(daily+legacy,key=lambda x:x["date"],reverse=True),
          "issues":issues,"radar":radar,"products":products,"product_links":product_links,"radar_scope":json.loads((ROOT/"config/radar_scope.json").read_text(encoding="utf-8")),"media":media,"news":[],"snapshots":load_rows("snapshots"),"sources":public_sources,"research":load_research()}
    (out/"data.json").write_text(json.dumps(data,ensure_ascii=False,allow_nan=False),encoding="utf-8")
    html = (out/"index.html").read_text(encoding="utf-8")
    for name in ("app.js","style.css"):
        digest = hashlib.sha256((out/name).read_bytes()).hexdigest()[:12]
        html = html.replace("./"+name, "./"+name+"?v="+digest)
    html = html.replace("PUBLIC BETA", "G2.1")
    html = html.replace("原创编辑摘要与公开链接索引 · 数据不代表全市场 · 无 AI 运行依赖", "中文行业简讯 · 数据不代表全市场")
    (out/"index.html").write_text(html,encoding="utf-8")
    (out/".nojekyll").touch()
    return data

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,default=ROOT/".local/site")
    args=p.parse_args()
    build(args.output)

if __name__=="__main__":
    main()
