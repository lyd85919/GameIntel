"""Steam casual-market track: per-genre leaderboards from public Valve ordering.

Ranking source is Valve's store search ordering (Top Sellers / tag order). Valve
publishes positions, not revenue or unit numbers, so ranks are proxies only.
"""
from __future__ import annotations

import argparse
import html
import json
import re
import statistics
import subprocess
from datetime import date, datetime, timezone
from pathlib import Path

from gameintel.steam_metrics import collect as collect_games
from gameintel import trends, failures

ROOT = Path(__file__).resolve().parents[1]
USER_AGENT = "GameIntel/0.1 (public research)"
TRACK_PATH = "config/research/steam_casual.json"
SEARCH_URL = (
    "https://store.steampowered.com/search/results/?query&start=0&count={count}"
    "&category1=998&infinite=1{extra}"
)
TAG_RANKED = "&tags={tag_id}&filter=topsellers"
TAG_TOTAL = "&tags={tag_id}"


def fetch(url, timeout=25):
    proc = subprocess.run(
        ["curl", "-sSL", "--ipv4", "--retry", "2", "--retry-delay", "1",
         "--max-time", str(timeout), "-A", USER_AGENT, url],
        capture_output=True,
    )
    if proc.returncode != 0:
        raise OSError(proc.stderr.decode("utf-8", "replace").strip()[:200] or f"curl exit {proc.returncode}")
    return proc.stdout.decode("utf-8", "replace")


def parse_search(raw):
    """Return (ranked rows, total_count) from a store search JSON payload."""
    doc = json.loads(raw)
    body = doc.get("results_html", "")
    rows, seen = [], set()
    for block in re.split(r'(?=<a href="https://store\.steampowered\.com/app/)', body)[1:]:
        app = re.search(r"/app/(\d+)/", block)
        title = re.search(r'<span class="title">([^<]+)</span>', block)
        if not app or not title:
            continue
        app_id = int(app.group(1))
        if app_id in seen:
            continue
        seen.add(app_id)
        rows.append({"app_id": app_id, "name": html.unescape(title.group(1)).strip()})
    return rows, doc.get("total_count")


def tag_ranked(tag_id, limit):
    rows, _ = parse_search(fetch(SEARCH_URL.format(count=limit, extra=TAG_RANKED.format(tag_id=tag_id))))
    return rows


def tag_total(tag_id):
    _, total = parse_search(fetch(SEARCH_URL.format(count=1, extra=TAG_TOTAL.format(tag_id=tag_id))))
    return total


def load_track(root=ROOT):
    doc = json.loads((Path(root) / TRACK_PATH).read_text(encoding="utf-8"))
    if doc.get("schema_version") != 1 or not isinstance(doc.get("genres"), list):
        raise ValueError("invalid casual research track")
    return doc


def enrich(rows):
    """Fetch public metrics for ranked rows, keeping rank order."""
    metrics = {game["app_id"]: game for game in collect_games([r["app_id"] for r in rows])["games"]}
    out = []
    for position, row in enumerate(rows, start=1):
        game = metrics.get(row["app_id"])
        if not game:
            continue
        game = dict(game)
        game["rank"] = position
        out.append(game)
    return out


def collect(config, keys=None):
    wanted = set(keys or [g["key"] for g in config["genres"]])
    snapshot = {
        "schema_version": 1,
        "date": date.today().isoformat(),
        "fetched_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "genres": {},
        "errors": [],
    }
    for genre in config["genres"]:
        key = genre["key"]
        if key not in wanted:
            continue
        try:
            if genre.get("tag_id"):
                limit = int(genre.get("limit", 20))
                rows = tag_ranked(int(genre["tag_id"]), limit)[:limit]
                total = tag_total(int(genre["tag_id"]))
                source = "valve_tag_top_sellers"
            else:
                rows = [{"app_id": int(a)} for a in genre.get("app_ids", [])]
                total = None
                source = "curated_seed"
            snapshot["genres"][key] = {
                "key": key,
                "label": genre["label"],
                "tag_id": genre.get("tag_id"),
                "source": source,
                "total_count": total,
                "rows": enrich(rows),
            }
        except Exception as exc:
            snapshot["errors"].append({"genre": key, "error": str(exc)})
    return snapshot


def snapshot_path(root, day):
    return Path(root) / "data/research/steam-casual" / f"{day}.json"


def save_snapshot(root, snapshot):
    path = snapshot_path(root, snapshot["date"])
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(snapshot, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tmp.replace(path)
    return path


def load_snapshot(path):
    doc = json.loads(Path(path).read_text(encoding="utf-8"))
    if doc.get("schema_version") != 1 or not isinstance(doc.get("genres"), dict):
        raise ValueError("invalid casual snapshot")
    return doc


def latest_snapshot(root):
    paths = sorted((Path(root) / "data/research/steam-casual").glob("????-??-??.json"))
    return load_snapshot(paths[-1]) if paths else None


def median(values):
    values = [v for v in values if isinstance(v, int)]
    return int(statistics.median(values)) if values else None


def apply_rules(rows, genre):
    """Split rows into kept/excluded using the genre's exclude_any tags."""
    manual = {int(app_id) for app_id in genre.get("exclude_app_ids", [])}
    exclude_any = [tag.lower() for tag in genre.get("exclude_any", [])]
    kept, excluded = [], []
    for row in rows:
        tags = [tag.lower() for tag in row.get("tags", [])]
        hit = [tag for tag in genre.get("exclude_any", []) if tag.lower() in tags]
        if int(row.get("app_id", 0)) in manual:
            reason = "人工排除"
        elif hit:
            reason = "标签：" + "、".join(hit)
        else:
            kept.append(row)
            continue
        excluded.append({
            "app_id": row.get("app_id"),
            "name": row.get("name", ""),
            "reason": reason,
            "url": row.get("store_url", ""),
        })
    return kept, excluded


def build_pack(snapshot, config=None, previous=None, previous_date=None, failed_samples=None):
    rules = {genre.get("key"): genre for genre in (config or {}).get("genres", [])}
    previous_genres = (previous or {}).get("genres", {})
    genres = []
    for key, data in snapshot.get("genres", {}).items():
        kept, excluded = apply_rules(data.get("rows", []), rules.get(key, {}))
        previous_rows = previous_genres.get(key, {}).get("rows")
        rows, summary = trends.annotate(
            kept,
            previous_rows,
            key=lambda row: row.get("app_id"),
            fields=[
                ("rank_delta", lambda row: row.get("rank")),
                ("reviews_delta", lambda row: row.get("total_reviews")),
                ("ccu_delta", lambda row: row.get("ccu")),
            ],
            invert={"rank_delta"},
        )
        summary["previous_date"] = previous_date
        games = []
        for game in rows:
            games.append({
                "id": f"steam:{game['app_id']}",
                "app_id": game["app_id"],
                "name": html.unescape(game.get("name", "")),
                "rank": game.get("rank"),
                "release_date": game.get("release_date", ""),
                "price": game.get("price", ""),
                "developers": [html.unescape(d) for d in game.get("developers", [])],
                "publishers": [html.unescape(p) for p in game.get("publishers", [])],
                "tags": [html.unescape(t) for t in game.get("tags", [])],
                "store_url": game.get("store_url", f"https://store.steampowered.com/app/{game['app_id']}/"),
                "feedback": {
                    "rank": game.get("rank"),
                    "total_reviews": game.get("total_reviews"),
                    "positive_pct": game.get("positive_pct"),
                    "recent_reviews": game.get("recent_reviews"),
                    "recent_positive_pct": game.get("recent_positive_pct"),
                    "ccu": game.get("ccu"),
                },
                "evidence": [f"https://store.steampowered.com/app/{game['app_id']}/"],
                "change": game.get("change", {}),
                "is_new": bool(game.get("is_new")),
            })
        genres.append({
            "key": key,
            "label": data.get("label", key),
            "source": data.get("source", ""),
            "tag_id": data.get("tag_id"),
            "total_count": data.get("total_count"),
            "game_count": len(games),
            "medians": {
                "total_reviews": median([g["feedback"]["total_reviews"] for g in games]),
                "positive_pct": median([g["feedback"]["positive_pct"] for g in games]),
                "ccu": median([g["feedback"]["ccu"] for g in games]),
            },
            "games": games,
            "trend": summary,
            "excluded": excluded,
            "excluded_count": len(excluded),
        })
    return {
        "schema_version": 1,
        "track": "steam-casual",
        "title": "Steam 休闲 / 三消 / 二合 / 模拟经营",
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "snapshot_date": snapshot.get("date"),
        "market": "steam",
        "collection": {"fetched_at": snapshot.get("fetched_at"), "errors": snapshot.get("errors", [])},
        "failed_samples": failed_samples or [],
        "genres": genres,
        "scope": {
            "included": ["Match 3 标签", "Cozy 标签", "Management 标签", "二合人工种子"],
            "caveats": [
                "名次来自 Valve 商店该标签的 Top Sellers 顺序；Valve 不公布金额，名次不是收入数字。",
                "评价数是累计值，好评率是累计比例；当前在线是抓取时刻快照。",
                "Steam 不公开单款游戏销量或收入；不要用评价数推算销量并当成事实。",
                "标签由玩家投票，同一游戏可属于多个品类；跨品类重复不代表两个市场。",
                "在线变化是两个抓取时刻的差，受时段和地区影响，不等于趋势。",
                "Management 标签包含策略、体育和经营模拟，不等于休闲经营；Cozy 也混有放置、走路模拟。",
                "二合在 Steam 没有稳定标签，只有人工种子，不能当作全市场。",
            ],
        },
        "questions": [
            "三消在 Steam 的头部是不是被老 IP（Bejeweled/Zuma/Puzzle Quest）占据？",
            "Cozy 和 Management 的重合度有多高？哪些游戏两边都在榜？",
            "二合样本的评价结构说明它是大众品类还是小众品类？",
            "同品类里，老游戏和新游戏的名次、评价数差距有多大？",
        ],
        "gaps": [
            "没有销量、收入、愿望单、留存。",
            "Valve Top Sellers 只有名次，没有金额和统计窗口。",
            "每个品类只取前置 N 款，长尾不可见。",
            "单日快照不能判断趋势，需要连续多日。",
        ],
    }


def table(headers, rows):
    out = ["| " + " | ".join(headers) + " |", "| " + " | ".join(["---"] * len(headers)) + " |"]
    out += ["| " + " | ".join(row) + " |" for row in rows]
    return "\n".join(out)


def safe(value):
    return str(value or "—").replace("|", "\\|")


def fmt_int(value):
    return f"{value:,}" if isinstance(value, int) else "—"


def fmt_pct(value):
    return f"{value}%" if isinstance(value, int) else "—"


def change_cell(game):
    change = game.get("change") or {}
    rank = trends.fmt_rank(change.get("rank_delta"))
    reviews = trends.fmt_delta(change.get("reviews_delta"))
    if rank == "—" and reviews == "—":
        return "—"
    if rank == "—":
        return reviews
    return f"{rank} · {reviews}"


def build_markdown(pack):
    lines = [
        f"# {pack['title']} — 本地分析包",
        "",
        f"- 生成：{pack['generated_at']}",
        f"- 快照日期：{pack['snapshot_date']}",
        f"- 品类：{len(pack['genres'])} 个",
        "",
        "## 怎么用",
        "",
        "```sh",
        "git pull",
        "```",
        "",
        "把 `exports/steam-casual.json` 交给 OpenCode，按 `docs/OPENCODE.md` 分析。",
        "",
        "## 口径",
        "",
    ]
    lines += [f"- {c}" for c in pack["scope"]["caveats"]]
    lines += [
        "",
        "## 品类概览",
        "",
        table(
            ["品类", "口径", "样本", "品类总量", "评价中位数", "好评率中位数", "在线中位数"],
            [[
                safe(g["label"]),
                "Valve Top Sellers" if g["source"] == "valve_tag_top_sellers" else "人工种子",
                str(g["game_count"]),
                fmt_int(g["total_count"]),
                fmt_int(g["medians"]["total_reviews"]),
                fmt_pct(g["medians"]["positive_pct"]),
                fmt_int(g["medians"]["ccu"]),
            ] for g in pack["genres"]],
        ),
    ]
    for genre in pack["genres"]:
        lines += [
            "",
            f"## {genre['label']}",
            "",
        ]
        if genre["source"] == "valve_tag_top_sellers":
            lines.append(f"Valve 标签 Top Sellers 前 {genre['game_count']} 名；该标签全量 {fmt_int(genre['total_count'])} 款。")
        else:
            lines.append(f"人工种子 {genre['game_count']} 款；Steam 没有稳定的二合标签，不能代表全市场。")
        lines.append(trends.describe(genre.get("trend")))
        if genre.get("excluded"):
            names = "；".join(f"{safe(item['name'])}（{item['reason']}）" for item in genre["excluded"])
            lines.append(f"已排除 {len(genre['excluded'])} 款标签噪声，原始快照未删除：{names}")
        lines += [
            "",
            table(
                ["名次", "游戏", "发行", "价格", "评价", "好评率", "在线", "较上期", "标签"],
                [[
                    safe(g["rank"]),
                    safe(g["name"]),
                    safe(g["release_date"]),
                    safe(g["price"]),
                    fmt_int(g["feedback"]["total_reviews"]),
                    fmt_pct(g["feedback"]["positive_pct"]),
                    fmt_int(g["feedback"]["ccu"]),
                    change_cell(g),
                    safe(", ".join(g["tags"][:4])),
                ] for g in genre["games"]],
            ),
        ]
    if pack.get("failed_samples"):
        lines += [
            "",
            "## 失败 / 停用样本（人工录入，待复核）",
            "",
            table(
                ["游戏", "结局", "时间", "证据"],
                [[safe(s["name"]), safe(s["outcome"]), safe(s["ended"]), f"[来源]({s['source']})" if s.get("source") else "—"]
                 for s in pack["failed_samples"]],
            ),
            "",
            "这些是人工样本，不是市场统计；引用前先核对来源。",
        ]
    lines += ["", "## 建议追问", ""] + [f"- {q}" for q in pack["questions"]]
    lines += ["", "## 已知缺口", ""] + [f"- {g}" for g in pack["gaps"]]
    return "\n".join(lines) + "\n"


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--date", help="只使用该日期的已有快照（配合 --offline）")
    p.add_argument("--offline", action="store_true")
    p.add_argument("--genres", help="逗号分隔，只跑这些品类")
    p.add_argument("--output-dir", type=Path, default=ROOT / "exports")
    args = p.parse_args()
    config = load_track(ROOT)
    if args.offline:
        path = snapshot_path(ROOT, args.date) if args.date else None
        snapshot = load_snapshot(path) if path and path.exists() else latest_snapshot(ROOT)
        if not snapshot:
            raise SystemExit("没有可用快照；先运行一次不带 --offline 的命令")
    else:
        snapshot = collect(config, [k for k in (args.genres or "").split(",") if k] or None)
        path = snapshot_path(ROOT, snapshot["date"])
        if path.exists():
            try:
                existing = load_snapshot(path)
                snapshot["genres"] = {**existing.get("genres", {}), **snapshot["genres"]}
            except ValueError:
                pass
        save_snapshot(ROOT, snapshot)
    previous_date, previous = trends.load_previous(ROOT / "data/research/steam-casual", snapshot["date"])
    pack = build_pack(snapshot, config, previous, previous_date,
                      failures.by_track(failures.load(ROOT), ["steam", "steam-casual"]))
    args.output_dir.mkdir(parents=True, exist_ok=True)
    json_path = args.output_dir / "steam-casual.json"
    md_path = args.output_dir / "steam-casual.md"
    json_path.write_text(json.dumps(pack, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    md_path.write_text(build_markdown(pack), encoding="utf-8")
    report = ROOT / "reports" / f"steam-casual-{snapshot['date']}.md"
    report.parent.mkdir(parents=True, exist_ok=True)
    report.write_text(build_markdown(pack), encoding="utf-8")
    for key, genre in snapshot["genres"].items():
        print(f"{key}: {len(genre['rows'])} 款，标签全量 {genre['total_count']}")
    for error in snapshot.get("errors", []):
        print(f"error {error['genre']}: {error['error']}")
    print(json_path)
    print(md_path)


if __name__ == "__main__":
    main()
