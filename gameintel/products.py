"""Build an evidence-linked product index without mutating observation archives."""
import json
import re
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

def store_key(url):
    if not isinstance(url,str):
        return None
    try:
        u=urlsplit(url)
        if u.scheme!="https" or u.username or u.password or u.port not in (None,443):
            return None
        if u.hostname=="apps.apple.com":
            m=re.search(r"/id([1-9][0-9]*)(?:/|$)",u.path)
            return "ios:"+m.group(1) if m else None
        if u.hostname=="play.google.com" and u.path=="/store/apps/details":
            ids=parse_qs(u.query).get("id",[])
            if len(ids)==1 and re.fullmatch(r"[A-Za-z][A-Za-z0-9_]*(?:\.[A-Za-z0-9_]+)+",ids[0]):
                return "android:"+ids[0]
        if u.hostname=="store.steampowered.com":
            m=re.match(r"/app/([1-9][0-9]*)(?:/|$)",u.path)
            return "steam:"+m.group(1) if m else None
    except ValueError:
        pass
    return None

def build_products(radar, editorial, media, config):
    if config.get("schema_version")!=1:
        raise ValueError("unknown product identity schema")
    aliases=config.get("aliases",{})
    if not isinstance(aliases,dict) or any(not isinstance(k,str) or not isinstance(v,str) for k,v in aliases.items()):
        raise ValueError("invalid reviewed product aliases")
    by_id,by_store,by_observation={}, {}, {}
    def new_product(pid, name):
        return {"id":pid,"name":name,"observations":[],"stores":{}}
    def add(row, name=None, developer=None, platform=None, store=None, create=False):
        oid=row["id"]
        if oid in by_observation:
            return
        link=store or row.get("store_url")
        key=store_key(link) or store_key(row.get("url"))
        if not link and key:
            link=row["url"]
        pid=aliases.get(key) if key else None
        if pid is None and key:
            pid=by_store.get(key)
        if pid is None and create:
            pid=oid
        if pid is None:
            return
        if pid not in by_id:
            if not create:
                raise ValueError("alias references missing product")
            by_id[pid]=new_product(pid,name or row["title"].split(" · ",1)[0])
        p=by_id[pid]
        if key:
            if key in by_store and by_store[key]!=pid:
                raise ValueError("conflicting store identity")
            by_store[key]=pid
            p["stores"][key]=link
        p["observations"].append({
            **row,"developer":developer or row.get("developer"),
            "platform":platform or row.get("platform"),
        })
        by_observation[oid]=pid
    for row in sorted(radar,key=lambda r:(r["date"],r["id"])):
        add(row,create=True)
    news={r["id"]:r for r in editorial}
    for seed in config.get("editorial_seeds",[]):
        row=news.get(seed["observation_id"])
        if row is None:
            raise ValueError("missing reviewed editorial seed")
        if not store_key(seed["store_url"]) or store_key(row["url"])!=store_key(seed["store_url"]):
            raise ValueError("seed/store mismatch")
        add(row,name=seed["name"],developer=seed.get("developer"),platform=seed["platform"],store=seed["store_url"],create=True)
    if any(v not in by_id for v in aliases.values()):
        raise ValueError("alias references missing product")
    for row in sorted(editorial,key=lambda r:(r["date"],r["id"])):
        # Link only exact known store IDs or explicitly reviewed aliases; never match news by name.
        add(row)
    result=[]
    for p in by_id.values():
        obs=sorted(p.pop("observations"),key=lambda r:(r["date"],r["id"]),reverse=True)
        latest=obs[0]
        def unique(values):
            return list(dict.fromkeys(v for v in values if v))
        tags=unique(t for r in obs for t in r.get("tags",[]) if t!="海外新品雷达")
        platforms=unique(x.strip() for r in obs for x in (r.get("platform") or "").split("/") if x.strip())
        developers=unique(r.get("developer") for r in obs)
        regions=unique(x for r in obs for x in r.get("regions",[]))
        image=next((media[r["id"]] for r in obs if r["id"] in media),None)
        # Release dates and research completion are not inferred from first observation.
        result.append({
            **p,"stores":[{"key":k,"url":v} for k,v in p["stores"].items()],
            "developer":developers[0] if developers else None,"platforms":platforms,
            "market":latest["market"],"stage":latest["type"],
            "first_seen":min(r["date"] for r in obs),"last_seen":latest["date"],
            "tags":tags,"regions":regions,"release_date":None,
            "mechanism":latest["title"].split(" · ",1)[1] if " · " in latest["title"] else None,
            "summary":latest["summary"],"cover":image,
            "observations":[{k:r.get(k) for k in ("id","date","title","type","summary","source","url","published_at","stage_note","discovery_url")} for r in obs],
        })
    return sorted(result,key=lambda p:(p["last_seen"],p["name"].casefold()),reverse=True),by_observation

def load_product_config(root):
    return json.loads((Path(root)/"config/product_identity.json").read_text(encoding="utf-8"))
