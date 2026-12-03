"""Export a self-contained research pack for local OpenCode analysis."""
from __future__ import annotations

import argparse
import json
import re
from datetime import datetime, timezone
from pathlib import Path

from gameintel.briefs import load_issues
from gameintel.radar import load_radar
from gameintel.research import classify, latest_snapshot, load_track, safe, table
from gameintel.steam_metrics import load_snapshot
from gameintel import trends, failures

ROOT = Path(__file__).resolve().parents[1]
TERMS = re.compile(r"卡牌|构筑|牌组|策略|战术|战棋|肉鸽|骰子|deck|card|tactic|strategy|rogue|dice", re.I)


def load_content(root=ROOT):
    rows = []
    daily, _ = load_issues(Path(root) / "data/briefs")
    rows += daily
    rows += load_radar(root)
    legacy_path = Path(root) / "site/editorial.json"
    if legacy_path.exists():
        rows += json.loads(legacy_path.read_text(encoding="utf-8"))["items"]
    out, seen = [], set()
    for row in rows:
        text = " ".join(str(row.get(k, "")) for k in ("title", "summary", "type", "tags"))
        if not TERMS.search(text):
            continue
        key = row.get("id") or row.get("url")
        if not key or key in seen:
            continue
        seen.add(key)
        out.append({
            "id": key,
            "title": row.get("title", ""),
            "summary": row.get("summary", ""),
            "source": row.get("source", ""),
            "url": row.get("url", ""),
            "date": row.get("date", ""),
            "type": row.get("type", ""),
            "tags": row.get("tags", []),
            "market": row.get("market", ""),
            "origin": row.get("origin", ""),
        })
    return sorted(out, key=lambda x: (x["date"], x["id"]), reverse=True)[:80]


def build_pack(snapshot, config, content, snapshot_path, previous=None, previous_date=None, failed_samples=None):
    rows, summary = trends.annotate(
        snapshot.get("games", []),
        (previous or {}).get("games", []),
        key=lambda row: row.get("app_id"),
        fields=[
            ("reviews_delta", lambda row: row.get("total_reviews")),
            ("ccu_delta", lambda row: row.get("ccu")),
        ],
    )
    summary["previous_date"] = previous_date
    games = []
    for game in rows:
        meta = classify(game)
        games.append({
            "id": f"steam:{game['app_id']}",
            "name": game.get("name", ""),
            "market": "steam",
            "release_date": game.get("release_date", ""),
            "price": game.get("price", ""),
            "developers": game.get("developers", []),
            "publishers": game.get("publishers", []),
            "genres": game.get("genres", []),
            "tags": game.get("tags", []),
            "classification": {k: meta[k] for k in ("group", "deckbuilder", "roguelike", "tactics", "coop", "pvp")},
            "feedback": {
                "total_reviews": game.get("total_reviews"),
                "positive_pct": game.get("positive_pct"),
                "recent_reviews": game.get("recent_reviews"),
                "recent_positive_pct": game.get("recent_positive_pct"),
                "ccu": game.get("ccu"),
            },
            "store_url": game.get("store_url", ""),
            "evidence": [game.get("store_url", "")],
            "confidence": "public_snapshot",
            "change": game.get("change", {}),
            "is_new": bool(game.get("is_new")),
        })
    return {
        "schema_version": 1,
        "track": config.get("track", "steam-strategy"),
        "title": config.get("title", ""),
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "source_snapshot": str(snapshot_path),
        "snapshot_date": snapshot.get("date"),
        "trend": summary,
        "collection": {"fetched_at": snapshot.get("fetched_at"), "errors": snapshot.get("errors", [])},
        "failed_samples": failed_samples or [],
        "scope": {
            "market": "steam",
            "included": ["Card Game", "Deckbuilding", "Card Battler", "Strategy", "Tactics", "Roguelike"],
            "excluded": ["大型网游", "电竞", "主机独占"],
            "caveats": [
                "当前在线是抓取时刻快照，不是峰值，也不等于销量。",
                "评价数是累计值；近 30 天评价来自商店页摘要。",
                "没有愿望单、销量、留存、收入等非公开数据。",
                "样本由人工种子 + 本地情报中的 Steam 链接组成，不代表全市场。",
                "价格按 Steam 美区美元显示。",
            ],
        },
        "games": games,
        "content": content,
        "questions": [
            "直接同类里，哪些是长线运营，哪些是一次性内容型？",
            "Roguelike 是默认答案，还是可替换的结构？",
            "评价数高但当前在线低的样本，说明了什么？",
            "价格带与评价数/当前在线之间有没有可观察的关系？",
            "Co-op / PvP 样本很少时，这是空白还是伪需求？",
            "新品（2026）与成熟作品相比，早期信号应该怎么看？",
        ],
        "gaps": [
            "只有单日快照；趋势需要连续 2–4 周。",
            "没有失败/停运样本时，结论会偏乐观。",
            "Steam 标签不能完全代表核心玩法。",
            "缺少愿望单、销量、留存、退款率。",
        ],
    }


def build_markdown(pack):
    rows = []
    for game in sorted(pack["games"], key=lambda g: (g["feedback"].get("total_reviews") or -1), reverse=True):
        f = game["feedback"]
        rows.append([
            safe(game["name"]),
            safe(game["release_date"]),
            safe(game["price"]),
            f"{f['total_reviews']:,}" if isinstance(f.get("total_reviews"), int) else "—",
            f"{f['positive_pct']}%" if isinstance(f.get("positive_pct"), int) else "—",
            f"{f['ccu']:,}" if isinstance(f.get("ccu"), int) else "—",
            trends.fmt_delta((game.get("change") or {}).get("reviews_delta")),
            safe(", ".join(game["tags"][:5])),
        ])
    lines = [
        f"# {pack['title']} — 本地分析包",
        "",
        f"- 生成：{pack['generated_at']}",
        f"- 快照：`{pack['source_snapshot']}`（{pack['snapshot_date']}）",
        f"- 游戏：{len(pack['games'])} 款；相关内容：{len(pack['content'])} 条",
        "",
        "## 怎么用",
        "",
        "```sh",
        "git pull",
        "```",
        "",
        "把 `exports/steam-strategy.json` 交给 OpenCode，让它按 `docs/OPENCODE.md` 的规则分析；",
        "或者直接问：**“基于这个研究包，分析卡牌/构筑赛道的机会与风险，所有数字必须引用包内字段。”**",
        "",
        "## 口径",
        "",
    ]
    lines += [f"- {c}" for c in pack["scope"]["caveats"]]
    lines += [
        "",
        trends.describe(pack.get("trend")),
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
    lines += [
        "",
        "## 游戏",
        "",
        table(["游戏", "发行", "价格", "评价", "好评率", "当前在线", "评价增量", "标签"], rows),
        "",
        "## 相关内容",
        "",
    ]
    for item in pack["content"][:40]:
        lines.append(f"- [{safe(item['title'])}]({item['url']}) — {safe(item['source'])} · {safe(item['date'])}")
    lines += ["", "## 建议追问", ""]
    lines += [f"- {q}" for q in pack["questions"]]
    lines += ["", "## 已知缺口", ""]
    lines += [f"- {g}" for g in pack["gaps"]]
    return "\n".join(lines) + "\n"


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--track", default="steam-strategy")
    p.add_argument("--snapshot", type=Path)
    p.add_argument("--output-dir", type=Path, default=ROOT / "exports")
    args = p.parse_args()
    config = load_track(ROOT, args.track)
    snapshot_path = args.snapshot or sorted((ROOT / "data/research/steam").glob("????-??-??.json"))[-1]
    snapshot = load_snapshot(snapshot_path)
    previous_date, previous = trends.load_previous(ROOT / "data/research/steam", snapshot.get("date"))
    pack = build_pack(
        snapshot, config, load_content(ROOT), snapshot_path.relative_to(ROOT),
        previous, previous_date,
        failures.by_track(failures.load(ROOT), ["steam", "steam-strategy"]),
    )
    args.output_dir.mkdir(parents=True, exist_ok=True)
    json_path = args.output_dir / "steam-strategy.json"
    md_path = args.output_dir / "steam-strategy.md"
    json_path.write_text(json.dumps(pack, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    md_path.write_text(build_markdown(pack), encoding="utf-8")
    print(json_path)
    print(md_path)


if __name__ == "__main__":
    main()
