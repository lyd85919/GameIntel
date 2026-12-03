"""Mini-game rank snapshots and a match-3 / merge research pack."""
from __future__ import annotations

import argparse
import html
import json
import re
import subprocess
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

from gameintel.briefs import load_issues
from gameintel.radar import load_radar
from gameintel import trends, publishers

ROOT = Path(__file__).resolve().parents[1]
USER_AGENT = "GameIntel/0.1 (public research)"
RANK_URL = "https://ai.xianjianwendao.com/kb/rank?date={date}&period=day&platform={platform}&rank_type=popularity"
PLATFORMS = {"wx_minigame": "微信小游戏", "dy_minigame": "抖音小游戏"}
DIRECT = re.compile(r"三消|消除|二合|合成|merge|match", re.I)
ADJACENT = re.compile(r"益智|休闲|模拟经营|经营|策略|塔防", re.I)
CONTENT = re.compile(r"三消|消除|二合|合成|merge|match", re.I)
ROW = re.compile(r'<a href="/kb/rank/app/(\d+)\?[^"]*?rk=(\d+)[^"]*"[^>]*class="kb-rankg-row[^"]*"[^>]*>(.*?)</a>', re.S)


def fetch(url):
    proc = subprocess.run(
        ["curl", "-sSL", "--ipv4", "--retry", "2", "--retry-delay", "1", "--max-time", "25", "-A", USER_AGENT, url],
        capture_output=True,
    )
    if proc.returncode != 0:
        raise OSError(proc.stderr.decode("utf-8", "replace").strip()[:200] or f"curl exit {proc.returncode}")
    return proc.stdout.decode("utf-8", "replace")


def parse_page(raw, platform, day):
    text = html.unescape(raw)
    rows = []
    for app_id, rank, body in ROW.findall(text):
        title = re.search(r'kb-rankg-title">([^<]+)', body)
        if not title:
            continue
        genre = re.search(r'data-genre="([^"]+)"', body)
        publisher = re.search(r'rank-pub[^>]*>([^<]+)', body)
        change = re.search(r'class="is-(up|down|new)"[^>]*>([^<]+)', body)
        tags = [t.strip() for t in re.findall(r'kb-rankg-chip[^>]*>([^<]+)', body) if t.strip()]
        rows.append({
            "app_id": app_id,
            "rank": int(rank),
            "title": html.unescape(title.group(1)).strip(),
            "genre": html.unescape(genre.group(1)).strip() if genre else "",
            "publisher": html.unescape(publisher.group(1)).strip() if publisher else "",
            "change": html.unescape(change.group(2)).strip() if change else "",
            "change_dir": change.group(1) if change else "",
            "tags": tags[:6],
            "url": f"https://ai.xianjianwendao.com/kb/rank/app/{app_id}?platform={platform}",
        })
    if not rows:
        raise ValueError("no rank rows")
    genres = []
    for encoded, label, count in re.findall(r'genre=([^"&]+)" class="kb-rankg-chip">([^<]+) <small>(\d+)</small>', text):
        name = html.unescape(label).strip()
        if name.isdigit():
            continue
        genres.append({"genre": name, "count": int(count)})
    return {"platform": platform, "label": PLATFORMS.get(platform, platform), "date": day, "rows": rows, "genre_counts": genres}


def collect(day, platforms=tuple(PLATFORMS)):
    snapshot = {
        "schema_version": 1,
        "date": day,
        "fetched_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "platforms": {},
        "errors": [],
    }
    for platform in platforms:
        try:
            snapshot["platforms"][platform] = parse_page(fetch(RANK_URL.format(date=day, platform=platform)), platform, day)
        except Exception as exc:
            snapshot["errors"].append({"platform": platform, "error": str(exc)})
    return snapshot


def snapshot_path(root, day):
    return Path(root) / "data/research/minigame" / f"{day}.json"


def save_snapshot(root, snapshot):
    path = snapshot_path(root, snapshot["date"])
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(snapshot, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tmp.replace(path)
    return path


def load_snapshot(path):
    doc = json.loads(Path(path).read_text(encoding="utf-8"))
    if doc.get("schema_version") != 1 or not isinstance(doc.get("platforms"), dict):
        raise ValueError("invalid mini-game snapshot")
    return doc


def classify(row):
    text = " ".join([row.get("title", ""), row.get("genre", ""), " ".join(row.get("tags", []))])
    if DIRECT.search(text):
        return "direct"
    if ADJACENT.search(text):
        return "adjacent"
    return "other"


def load_content(root=ROOT):
    rows = []
    daily, _ = load_issues(Path(root) / "data/briefs")
    rows += daily + load_radar(root)
    legacy_path = Path(root) / "site/editorial.json"
    if legacy_path.exists():
        rows += json.loads(legacy_path.read_text(encoding="utf-8"))["items"]
    out, seen = [], set()
    for row in rows:
        text = " ".join(str(row.get(k, "")) for k in ("title", "summary", "type", "tags"))
        if not CONTENT.search(text):
            continue
        key = row.get("id") or row.get("url")
        if not key or key in seen:
            continue
        seen.add(key)
        out.append({
            "id": key, "title": row.get("title", ""), "summary": row.get("summary", ""),
            "source": row.get("source", ""), "url": row.get("url", ""), "date": row.get("date", ""),
            "type": row.get("type", ""), "tags": row.get("tags", []), "market": row.get("market", ""),
        })
    return sorted(out, key=lambda x: (x["date"], x["id"]), reverse=True)[:60]


def build_pack(snapshot, content, previous=None, previous_date=None):
    games, platforms = [], {}
    previous_platforms = (previous or {}).get("platforms", {})
    for platform, data in snapshot.get("platforms", {}).items():
        rows, summary = trends.annotate(
            data.get("rows", []),
            previous_platforms.get(platform, {}).get("rows"),
            key=lambda row: row.get("app_id"),
            fields=[("rank_delta", lambda row: row.get("rank"))],
            invert={"rank_delta"},
        )
        summary["previous_date"] = previous_date
        counts = {"direct": 0, "adjacent": 0, "other": 0}
        direct_rows = []
        for row in rows:
            group = classify(row)
            counts[group] += 1
            if group == "direct":
                direct_rows.append(row)
            games.append({
                "id": f"minigame:{platform}:{row['app_id']}",
                "name": row["title"],
                "market": "minigame",
                "platform": platform,
                "platform_label": data.get("label", platform),
                "rank": row["rank"],
                "rank_change": row.get("change", ""),
                "rank_change_dir": row.get("change_dir", ""),
                "genre": row.get("genre", ""),
                "tags": row.get("tags", []),
                "publisher": row.get("publisher", ""),
                "publisher_key": publishers.normalize(row.get("publisher", "")),
                "url": row["url"],
                "classification": {"group": group},
                "feedback": {"rank": row["rank"], "rank_change": row.get("change", "")},
                "evidence": [row["url"]],
                "confidence": "public_rank_snapshot",
                "change": row.get("change", {}),
                "is_new": bool(row.get("is_new")),
            })
        platforms[platform] = {"label": data.get("label", platform), "counts": counts, "genre_counts": data.get("genre_counts", []), "trend": summary, "publishers": publishers.summarize(direct_rows)}
    return {
        "schema_version": 1,
        "track": "minigame-match3",
        "title": "小程序三消 / 二合",
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "snapshot_date": snapshot.get("date"),
        "trend": {"previous_date": previous_date, "available": previous is not None},
        "collection": {"fetched_at": snapshot.get("fetched_at"), "errors": snapshot.get("errors", [])},
        "market": "minigame",
        "platforms": platforms,
        "games": games,
        "content": content,
        "scope": {
            "included": ["消除/三消", "二合/合成", "益智/休闲（邻近）"],
            "excluded": ["重度 MMO", "电竞", "非小游戏平台"],
            "caveats": [
                "榜单是单日快照；榜位不等于收入、DAU 或留存。",
                "只覆盖榜单 Top N，不代表全市场。",
                "微信和抖音的榜单口径不同，不能直接合并。",
                "游戏身份按平台 app_id；同名/换皮需要人工确认。",
            ],
        },
        "questions": [
            "消除/二合在微信和抖音的榜位分布有什么差异？",
            "二合是否集中在少数厂商？谁在持续做？",
            "消除品类前排是老产品还是新游？",
            "榜单变化（上升/下降）能不能对应到版本或投放节奏？",
        ],
        "gaps": [
            "只有单日榜单；趋势需要连续 2–4 周。",
            "没有下载、收入、留存、买量数据。",
            "榜单 Top N 之外的尾部产品不可见。",
        ],
    }


def table(headers, rows):
    out = ["| " + " | ".join(headers) + " |", "| " + " | ".join(["---"] * len(headers)) + " |"]
    out += ["| " + " | ".join(row) + " |" for row in rows]
    return "\n".join(out)


def safe(value):
    return str(value or "—").replace("|", "\\|")


def build_markdown(pack):
    lines = [
        f"# {pack['title']} — 本地分析包",
        "",
        f"- 生成：{pack['generated_at']}",
        f"- 榜单日期：{pack['snapshot_date']}",
        f"- 游戏：{len(pack['games'])} 条榜位；相关内容：{len(pack['content'])} 条",
        "",
        "## 怎么用",
        "",
        "```sh",
        "git pull",
        "```",
        "",
        "把 `exports/minigame-match3.json` 交给 OpenCode，按 `docs/OPENCODE.md` 分析。",
        "",
        "## 口径",
        "",
    ]
    lines += [f"- {c}" for c in pack["scope"]["caveats"]]
    for platform, meta in pack["platforms"].items():
        rows = [g for g in pack["games"] if g["platform"] == platform and g["classification"]["group"] == "direct"]
        rows.sort(key=lambda g: g["rank"])
        lines += [
            "",
            f"## {meta['label']} · 消除/二合 Top {min(len(rows),30)}",
            "",
            trends.describe(meta.get("trend")),
            "",
            table(["榜位", "游戏", "品类", "厂商", "变化", "较上期"],
                  [[str(g["rank"]), safe(g["name"]), safe(g["genre"]), safe(g["publisher"]), safe(g["rank_change"]),
                    trends.fmt_rank((g.get("change") or {}).get("rank_delta"))] for g in rows[:30]]),
        ]
        counts = "、".join(f"{g['genre']} {g['count']}" for g in meta["genre_counts"][:8])
        lines += [""]
        if meta.get("publishers"):
            top = "、".join(
                f"{p['label']} {p['count']} 款（{len(p['variants'])} 个写法）" if len(p["variants"]) > 1 else f"{p['label']} {p['count']} 款"
                for p in meta["publishers"][:6]
            )
            lines.append(f"厂商集中度（消除/二合）：{top}")
        lines += ["", f"品类分布：{counts}"]
    lines += ["", "## 相关内容", ""]
    for item in pack["content"][:30]:
        lines.append(f"- [{safe(item['title'])}]({item['url']}) — {safe(item['source'])} · {safe(item['date'])}")
    lines += ["", "## 建议追问", ""] + [f"- {q}" for q in pack["questions"]]
    lines += ["", "## 已知缺口", ""] + [f"- {g}" for g in pack["gaps"]]
    return "\n".join(lines) + "\n"


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--date", default=(date.today() - timedelta(days=1)).isoformat())
    p.add_argument("--offline", action="store_true")
    p.add_argument("--output-dir", type=Path, default=ROOT / "exports")
    args = p.parse_args()
    path = snapshot_path(ROOT, args.date)
    if args.offline:
        if not path.exists():
            raise SystemExit(f"没有快照：{path}")
        snapshot = load_snapshot(path)
    else:
        snapshot = collect(args.date)
        save_snapshot(ROOT, snapshot)
    previous_date, previous = trends.load_previous(ROOT / "data/research/minigame", snapshot["date"])
    pack = build_pack(snapshot, load_content(ROOT), previous, previous_date)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    json_path = args.output_dir / "minigame-match3.json"
    md_path = args.output_dir / "minigame-match3.md"
    json_path.write_text(json.dumps(pack, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    md_path.write_text(build_markdown(pack), encoding="utf-8")
    report = ROOT / "reports" / f"minigame-match3-{snapshot['date']}.md"
    report.parent.mkdir(parents=True, exist_ok=True)
    report.write_text(build_markdown(pack), encoding="utf-8")
    print(json_path)
    print(md_path)


if __name__ == "__main__":
    main()
