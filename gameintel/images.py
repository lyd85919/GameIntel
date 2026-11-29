"""Reviewed image references and RSS image candidates; no binary mirroring."""
import json
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
import xml.etree.ElementTree as ET
from datetime import date

IMAGE_EXT = (".jpg", ".jpeg", ".png", ".webp", ".gif", ".avif")
MEDIA_NS = "http://search.yahoo.com/mrss/"

def valid_url(value, hosts):
    if not isinstance(value,str) or not value or any(c.isspace() or ord(c)<32 for c in value):
        return False
    try:
        u=urlsplit(value)
        return (u.scheme=="https" and u.hostname in hosts and not u.username and
                not u.password and u.port in (None,443) and not u.fragment)
    except ValueError:
        return False

def looks_image(url):
    try:
        return urlsplit(url).path.lower().endswith(IMAGE_EXT)
    except ValueError:
        return False

class ImageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls=[]
    def handle_starttag(self, tag, attrs):
        if tag.lower()=="img":
            self.urls.append(dict(attrs).get("src") or "")

def image_candidates(item, hosts):
    groups=[[],[],[],[]]
    for child in item.iter():
        local=child.tag.rsplit("}",1)[-1]
        mime=child.get("type","").lower()
        medium=child.get("medium","").lower()
        url=child.get("url") or child.get("href") or ""
        if local=="imageurl":
            groups[0].append(child.text or "")
        elif child.tag=="{"+MEDIA_NS+"}thumbnail":
            groups[0].append(url or child.text or "")
        elif child.tag=="{"+MEDIA_NS+"}content" and medium in ("","image") and (not mime or mime.startswith("image/")) and (medium=="image" or mime.startswith("image/") or looks_image(url)):
            groups[1].append(url)
        elif (local=="enclosure" or (local=="link" and child.get("rel")=="enclosure")) and (mime.startswith("image/") or (not mime and looks_image(url))):
            groups[2].append(url)
        elif local in ("description","summary","encoded","content") and child.text:
            parser=ImageParser()
            parser.feed(child.text)
            groups[3].extend(parser.urls)
    result=[]
    for group in groups:
        for url in group:
            url=url.strip()
            if valid_url(url,hosts) and url not in result:
                result.append(url)
    return result

def rss_image_candidates(raw, hosts):
    if len(raw)>2_000_000 or re.search(br"<!DOCTYPE|<!ENTITY",raw,re.I):
        raise ValueError("unsafe feed")
    root=ET.fromstring(raw)
    if root.tag=="rss":
        nodes=root.findall("./channel/item")
    elif root.tag=="{http://www.w3.org/2005/Atom}feed":
        nodes=root.findall("{http://www.w3.org/2005/Atom}entry")
    else:
        raise ValueError("unsupported feed")
    rows=[]
    for node in nodes:
        url=node.findtext("link") or ""
        if not url:
            for link in node.findall("{http://www.w3.org/2005/Atom}link"):
                if link.get("rel","alternate")=="alternate":
                    url=link.get("href","")
                    break
        urls=image_candidates(node,hosts)
        if url and urls:
            rows.append({"source_url":url.strip(),"image_candidates":urls,"display":"pending_review"})
    return rows

def steam_app(url):
    try:
        u=urlsplit(url)
        if u.scheme!="https" or u.hostname!="store.steampowered.com" or u.username or u.password or u.port not in (None,443):
            return None
        m=re.match(r"^/app/([1-9][0-9]*)(?:/|$)",u.path)
        return m.group(1) if m else None
    except ValueError:
        return None

def load_media(root, editorial):
    root=Path(root)
    path=root/"data/media/index.json"
    if not path.exists():
        return {}
    doc=json.loads(path.read_text(encoding="utf-8"))
    cfg=json.loads((root/"config/media_sources.json").read_text(encoding="utf-8"))
    if doc.get("schema_version")!=1 or cfg.get("schema_version")!=1:
        raise ValueError("invalid media schema")
    hosts=next(s["hosts"] for s in cfg["sources"] if s["id"]=="steam")
    briefs={x["id"]:x for x in editorial}
    result={}
    seen=set()
    for row in doc["items"]:
        key=row["brief_id"]
        if key in seen:
            raise ValueError("duplicate media brief")
        seen.add(key)
        brief=briefs.get(key)
        if not brief or row.get("display")!="editorial_preview":
            continue
        app=steam_app(brief["url"])
        if not app or steam_app(row["source_url"])!=app or row["product_id"]!="steam:"+app:
            raise ValueError("image and product mismatch")
        url=row["image_url"]
        if not valid_url(url,hosts) or not looks_image(url) or "/apps/"+app+"/" not in urlsplit(url).path:
            raise ValueError("invalid Steam artwork URL")
        if not row["credit"].strip() or not row["rights_note"].strip():
            raise ValueError("missing media provenance")
        date.fromisoformat(row["reviewed_on"])
        result[key]={k:row[k] for k in ("image_url","source_url","credit","display","rights_note")}
    return result
