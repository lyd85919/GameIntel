"""Curated radar observations; daily briefs may independently carry the radar tag."""
import json
from pathlib import Path
from gameintel.briefs import validate_issue
from urllib.parse import urlsplit
def load_radar(root):
    rows,seen=[],set()
    base={"id","market","type","title","summary","source","url","published_at","tags"}
    extra={"developer","platform","stage_note","store_url","discovery_url","date","origin"}
    for p in sorted((Path(root)/"data/radar").glob("????-??-??.json")):
        doc=json.loads(p.read_text(encoding="utf-8"))
        if set(doc)!={"schema_version","observation_date","items"} or doc["schema_version"]!=1 or doc["observation_date"]!=p.stem:
            raise ValueError("invalid radar observation")
        for row in doc["items"]:
            if set(row)-{"regions"}!=base|extra or row["date"]!=p.stem or row["origin"]!="radar" or row["market"]!="casual_mobile" or "海外新品雷达" not in row["tags"]:
                raise ValueError("invalid radar fields")
            validate_issue({"schema_version":1,"issue_date":p.stem,"coverage":{k:"仅用于结构校验" for k in ("mini_game","casual_mobile","steam")},"items":[{k:row[k] for k in base}]},p.stem)
            for k in ("developer","platform","stage_note"):
                if not isinstance(row[k],str) or not row[k].strip():raise ValueError("missing radar detail")
            for k in ("store_url","discovery_url"):
                u=row[k]
                if k=="store_url" and u is None:continue
                if not isinstance(u,str) or urlsplit(u).scheme!="https" or not urlsplit(u).hostname or urlsplit(u).username or urlsplit(u).password:
                    raise ValueError("invalid radar link")
            if "regions" in row and (not isinstance(row["regions"],list) or any(not isinstance(x,str) or len(x)!=2 or not x.isalpha() or x!=x.upper() for x in row["regions"]) or len(row["regions"])!=len(set(row["regions"]))):
                raise ValueError("invalid radar regions")
            if row["id"] in seen:raise ValueError("duplicate radar ID")
            seen.add(row["id"]);rows.append(row)
    return rows
