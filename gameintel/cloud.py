"""Scheduled collection and append-only public monthly data."""
import argparse
import hashlib
import json
import re
import time
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlencode, urlsplit
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
MAX_BYTES = 2_000_000

def utc_now():
    return datetime.now(timezone.utc)

def stamp(value):
    return value.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def bucket(value):
    return stamp(value.replace(hour=value.hour // 6 * 6, minute=0, second=0, microsecond=0))

def approved(source):
    return source.get("enabled") is True and (
        (source.get("kind") == "rss" and source.get("redistribution") == "links_only"
         and source.get("verification") in {"feed_documented", "feed_responded"})
        or (source.get("verification") == "verified" and source.get("redistribution") == "approved"
            and source.get("kind") in {"rss", "official_api"}))

def fetch(url):
    if urlsplit(url).scheme != "https":
        raise ValueError("HTTPS required")
    req = Request(url, headers={"User-Agent": "GameIntel/0.1 (public research collector)"})
    with urlopen(req, timeout=20) as response:
        if urlsplit(response.geturl()).scheme != "https":
            raise ValueError("insecure redirect")
        data = response.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise ValueError("response too large")
    return data

def steam_record(source, appid, now, get=fetch):
    if type(appid) is not int or appid <= 0:
        raise ValueError("invalid Steam appid")
    raw = json.loads(get(source["endpoint"] + "?" + urlencode({"appid": appid})))
    response = raw["response"]
    value = response["player_count"]
    if response.get("result") != 1 or type(value) is not int or value < 0:
        raise ValueError("invalid Steam observation")
    return {"source_id":source["id"], "subject_type":"game", "subject_id":f"steam:{appid}",
            "metric":"concurrent_players","sample_key":"steam_watchlist","region":"global",
            "observed_at":bucket(now),"collected_at":stamp(now),"unit":"people",
            "value":value,"quality":"observed"}

def rss_records(source, now, get=fetch):
    raw = get(source["endpoint"])
    if re.search(br"<!DOCTYPE|<!ENTITY", raw, re.I):
        raise ValueError("DTD/entities not accepted")
    root = ET.fromstring(raw)
    if root.tag == "rss":
        links = [item.findtext("link") for item in root.findall("./channel/item")]
    elif root.tag == "{http://www.w3.org/2005/Atom}feed":
        links = [link.get("href") for item in root.findall("{http://www.w3.org/2005/Atom}entry")
                 for link in item.findall("{http://www.w3.org/2005/Atom}link")
                 if link.get("rel", "alternate") == "alternate"]
    else:
        raise ValueError("unsupported feed")
    rows = []
    for link in links:
        if not link:
            continue
        link = link.strip()
        parts = urlsplit(link)
        if parts.scheme not in {"http","https"} or not parts.hostname or parts.username or parts.password:
            continue
        link = parts._replace(fragment="").geturl()
        key = hashlib.sha256((source["id"] + "\0" + link).encode()).hexdigest()
        rows.append({"id":key,"source_id":source["id"],"canonical_url":link,"collected_at":stamp(now)})
    return rows

SNAPSHOT_KEY = ("source_id","subject_type","subject_id","metric","sample_key","region","observed_at","unit")

def append_monthly(root, kind, rows):
    """Keep first recorded observation in each stable key; never overwrite old rows."""
    if kind not in {"news","snapshots"}:
        raise ValueError("unknown history kind")
    if kind == "news":
        key = lambda row: (row["id"],)
        allowed = {"id","source_id","canonical_url","collected_at"}
        timestamp = "collected_at"
    else:
        key = lambda row: tuple(row[field] for field in SNAPSHOT_KEY)
        allowed = set(SNAPSHOT_KEY) | {"collected_at","value","quality"}
        timestamp = "observed_at"
    directory = Path(root) / kind
    existing = set()
    for path in sorted(directory.glob("????-??.json")):
        payload = json.loads(path.read_text(encoding="utf-8"))
        if payload["schema_version"] != 1:
            raise ValueError("unsupported history schema")
        existing.update(key(row) for row in payload["rows"])
    groups = {}
    for row in rows:
        if set(row) != allowed:
            raise ValueError("unexpected public fields")
        if kind == "snapshots" and (row["quality"] != "observed" or type(row["value"]) is not int or row["value"] < 0):
            raise ValueError("invalid observed data")
        month = datetime.strptime(row[timestamp], "%Y-%m-%dT%H:%M:%SZ").strftime("%Y-%m")
        identity = key(row)
        if identity in existing:
            continue
        existing.add(identity)
        groups.setdefault(month, []).append(row)
    count = 0
    for month, new_rows in sorted(groups.items()):
        directory.mkdir(parents=True, exist_ok=True)
        path = directory / f"{month}.json"
        old = json.loads(path.read_text(encoding="utf-8"))["rows"] if path.exists() else []
        payload = {"schema_version":1,"rows":old + new_rows}
        tmp = path.with_suffix(".tmp")
        tmp.write_text(json.dumps(payload,ensure_ascii=False,indent=2,allow_nan=False)+"\n",encoding="utf-8")
        tmp.replace(path)
        count += len(new_rows)
    return count

def run(config, watchlist, output, get=fetch, clock=utc_now, pause=time.sleep):
    report = {"enabled_sources":0,"news":0,"snapshots":0,"failures":0,"skipped":0}
    for source in config["sources"]:
        if not approved(source):
            report["skipped"] += 1
            continue
        report["enabled_sources"] += 1
        try:
            if source["kind"] == "rss":
                report["news"] += append_monthly(output,"news",rss_records(source,clock(),get))
                pause(1)
            elif source["id"] == "steam":
                for appid in watchlist["steam"]:
                    try:
                        now = clock()
                        row = steam_record(source,appid,now,get)
                        report["snapshots"] += append_monthly(output,"snapshots",[row])
                    except Exception as exc:
                        report["failures"] += 1
                        print(f"steam app {appid}: {type(exc).__name__}")
                    finally:
                        pause(1)
            else:
                raise ValueError("unsupported API")
        except Exception as exc:
            report["failures"] += 1
            print(f"{source['id']}: {type(exc).__name__}")
    return report

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--output",type=Path,default=ROOT/"data/history")
    args = p.parse_args()
    config = json.loads((ROOT/"config/sources.json").read_text(encoding="utf-8"))
    watchlist = json.loads((ROOT/"config/watchlist.json").read_text(encoding="utf-8"))
    report = run(config,watchlist,args.output)
    print(json.dumps(report,ensure_ascii=False))
    if report["failures"]:
        raise SystemExit(1)

if __name__ == "__main__":
    main()
