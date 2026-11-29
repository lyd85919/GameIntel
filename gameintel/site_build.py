"""Build the static website from reviewed editorial and monthly public history."""
import argparse
import json
import shutil
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def load_rows(kind):
    rows = []
    for path in sorted((ROOT/"data/history"/kind).glob("????-??.json")):
        doc = json.loads(path.read_text(encoding="utf-8"))
        if doc["schema_version"] != 1:
            raise ValueError("Unsupported history version")
        rows.extend(doc["rows"])
    return sorted(rows,key=lambda row: row.get("collected_at",""),reverse=True)

def build(out):
    out = Path(out)
    out.mkdir(parents=True,exist_ok=True)
    for name in ["index.html","style.css","app.js"]:
        shutil.copyfile(ROOT/"site"/name,out/name)
    editorial=json.loads((ROOT/"site/editorial.json").read_text(encoding="utf-8"))["items"]
    sources=json.loads((ROOT/"config/sources.json").read_text(encoding="utf-8"))["sources"]
    public_sources=[{k:s[k] for k in ("id","name","market","homepage","enabled")} for s in sources]
    data={"schema_version":1,"built_at":datetime.now(timezone.utc).isoformat(timespec="seconds"),
          "editorial":sorted(editorial,key=lambda x:x["date"],reverse=True),
          "news":load_rows("news"),"snapshots":load_rows("snapshots"),"sources":public_sources}
    (out/"data.json").write_text(json.dumps(data,ensure_ascii=False,allow_nan=False),encoding="utf-8")
    (out/".nojekyll").touch()
    return data

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,default=ROOT/".local/site")
    args=p.parse_args()
    build(args.output)

if __name__=="__main__":
    main()
