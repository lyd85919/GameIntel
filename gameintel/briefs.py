"""Strict public daily issue contract."""
import json
import re
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

MARKETS = {"mini_game", "casual_mobile", "steam"}
FIELDS = {"id","market","type","title","summary","source","url","published_at","tags"}

def iso_day(value):
    if not isinstance(value, str) or date.fromisoformat(value).isoformat() != value:
        raise ValueError("invalid ISO day")
    return value

def validate_issue(doc, expected_day):
    if not isinstance(doc, dict) or set(doc) != {"schema_version","issue_date","coverage","items"}:
        raise ValueError("unexpected daily issue fields")
    if doc["schema_version"] != 1 or iso_day(doc["issue_date"]) != expected_day:
        raise ValueError("issue date or version mismatch")
    coverage = doc["coverage"]
    if not isinstance(coverage, dict) or set(coverage) != MARKETS:
        raise ValueError("missing coverage")
    if any(not isinstance(v,str) or not v.strip() or len(v)>200 for v in coverage.values()):
        raise ValueError("invalid coverage description")
    items = doc["items"]
    if not isinstance(items,list) or len(items)>30:
        raise ValueError("invalid issue items")
    ids = set()
    for item in items:
        if not isinstance(item,dict) or set(item)!=FIELDS:
            raise ValueError("invalid brief fields")
        for field in FIELDS-{"published_at","tags"}:
            if not isinstance(item[field],str) or not item[field].strip():
                raise ValueError("empty brief field")
        if item["market"] not in MARKETS or not re.fullmatch(r"[a-z0-9][a-z0-9-]{2,119}",item["id"]):
            raise ValueError("invalid market or id")
        if item["id"] in ids:
            raise ValueError("duplicate event within issue")
        ids.add(item["id"])
        if not re.search(r"[\u3400-\u9fff]",item["title"]) or len(item["title"])>100:
            raise ValueError("Chinese title required")
        if not 35<=len(re.findall(r"[\u3400-\u9fff]",item["summary"]))<=150 or len(item["summary"])>250:
            raise ValueError("invalid Chinese summary length")
        parts = urlsplit(item["url"])
        if parts.scheme not in ("http","https") or not parts.hostname or parts.username or parts.password:
            raise ValueError("invalid source URL")
        if item["published_at"] is not None:
            if iso_day(item["published_at"]) > expected_day:
                raise ValueError("source date after issue")
        if not isinstance(item["tags"],list) or len(item["tags"])>6 or any(not isinstance(t,str) or not t.strip() or len(t)>40 for t in item["tags"]):
            raise ValueError("invalid tags")
    return doc

def load_issues(directory):
    rows, issues, seen = [], [], set()
    for path in sorted(Path(directory).glob("????-??-??.json")):
        doc = validate_issue(json.loads(path.read_text(encoding="utf-8")),path.stem)
        issues.append({"date":path.stem,"coverage":doc["coverage"]})
        for item in doc["items"]:
            if item["id"] in seen:
                continue
            seen.add(item["id"])
            rows.append({**item,"date":path.stem,"origin":"daily"})
    return rows, issues
