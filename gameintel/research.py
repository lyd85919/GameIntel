"""Generate a Markdown market-feedback brief for a Steam research track."""
from __future__ import annotations

import argparse
import json
import re
import statistics
from datetime import date
from pathlib import Path

from gameintel.steam_metrics import collect, load_snapshot, save_snapshot

ROOT = Path(__file__).resolve().parents[1]
TRACKS = {"steam-strategy": "config/research/steam_strategy.json"}


def local_steam_apps(root=ROOT):
    ids = set()
    paths = list((Path(root) / "data/briefs").glob("*.json"))
    paths += list((Path(root) / "data/radar").glob("*.json"))
    paths.append(Path(root) / "site/editorial.json")
    for path in paths:
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        for pattern in (r"store\.steampowered\.com/app/([1-9][0-9]*)", r"steamdb\.info/app/([1-9][0-9]*)"):
            ids.update(int(m.group(1)) for m in re.finditer(pattern, text))
    return ids


def load_track(root, track):
    path = Path(root) / TRACKS[track]
    doc = json.loads(path.read_text(encoding="utf-8"))
    if doc.get("schema_version") != 1 or not isinstance(doc.get("app_ids"), list):
        raise ValueError("invalid research track")
    return doc


def classify(game):
    tags = {t.lower() for t in game.get("tags", [])}
    genres = {g.lower() for g in game.get("genres", [])}
    deck = any("deckbuild" in t or t in ("card game", "card battler", "card battler") for t in tags)
    rogue = any("roguelike" in t or "roguelite" in t for t in tags)
    tactics = any("tactic" in t or t == "strategy" or "turn-based" in t for t in tags | genres)
    if deck:
        group = "direct"
    elif tactics or rogue:
        group = "adjacent"
    else:
        group = "other"
    return {"deckbuilder": deck, "roguelike": rogue, "tactics": tactics, "group": group, "coop": any("co-op" in t or "multiplayer" in t for t in tags), "pvp": any("pvp" in t or "player versus player" in t for t in tags)}


def fmt_int(value):
    return f"{value:,}" if isinstance(value, int) else "—"


def fmt_pct(value):
    return f"{value}%" if isinstance(value, int) else "—"


def safe(value):
    return str(value or "—").replace("|", "\\|")


def table(headers, rows):
    out = ["| " + " | ".join(headers) + " |", "| " + " | ".join(["---"] * len(headers)) + " |"]
    out += ["| " + " | ".join(row) + " |" for row in rows]
    return "\n".join(out)


def game_row(game):
    return [
        safe(game.get("name")),
        safe(game.get("release_date")),
        safe(game.get("price")),
        fmt_int(game.get("total_reviews")),
        fmt_pct(game.get("positive_pct")),
        fmt_int(game.get("recent_reviews")),
        fmt_int(game.get("ccu")),
        safe(", ".join(game.get("tags", [])[:6])),
    ]


def median(values):
    values = [v for v in values if isinstance(v, int)]
    return int(statistics.median(values)) if values else 0


def build_report(snapshot, config):
    games = snapshot.get("games", [])
    for game in games:
        game.update(classify(game))
    direct = [g for g in games if g["group"] == "direct"]
    adjacent = [g for g in games if g["group"] == "adjacent"]
    other = [g for g in games if g["group"] == "other"]
    direct.sort(key=lambda g: (g.get("total_reviews") or 0, g.get("ccu") or 0), reverse=True)
    adjacent.sort(key=lambda g: (g.get("total_reviews") or 0, g.get("ccu") or 0), reverse=True)
    reviews = [g["total_reviews"] for g in games if isinstance(g.get("total_reviews"), int)]
    ccu = [g["ccu"] for g in games if isinstance(g.get("ccu"), int)]
    rogue_direct = sum(1 for g in direct if g["roguelike"])
    coop = sum(1 for g in games if g["coop"])
    pvp = sum(1 for g in games if g["pvp"])
    paid = sum(1 for g in games if g.get("price") and g.get("price") != "免费")
    free = sum(1 for g in games if g.get("price") == "免费")
    top_reviews = sorted(games, key=lambda g: g.get("total_reviews") or 0, reverse=True)[:3]
    top_ccu = sorted(games, key=lambda g: g.get("ccu") or 0, reverse=True)[:3]
    mature = [g for g in games if isinstance(g.get("total_reviews"), int) and g["total_reviews"] >= 1000]
    new = [g for g in games if "2026" in g.get("release_date", "")]
    new_without_reviews = sum(1 for g in new if not isinstance(g.get("total_reviews"), int))
    games.sort(key=lambda g: (g.get("total_reviews") if isinstance(g.get("total_reviews"), int) else -1, g.get("ccu") or -1), reverse=True)
    years = {}
    for game in games:
        match = re.search(r"(20\d{2})", game.get("release_date", ""))
        if match:
            years[match.group(1)] = years.get(match.group(1), 0) + 1

    lines = [
        f"# {config.get('title', 'Steam 研究')} — 市场反馈简报",
        "",
        f"- 生成日期：{snapshot.get('date')}",
        f"- 样本：**{len(games)} 款 Steam 游戏**（直接卡牌/构筑 {len(direct)}，邻近策略/战术 {len(adjacent)}，其他 {len(other)}）",
        f"- 数据抓取：{snapshot.get('fetched_at', '—')}",
        "- 数据来源：Steam appdetails、公开商店页、Steam 当前在线人数接口",
        "",
        "## 口径与限制",
        "",
        "- **当前在线**是抓取时刻的快照，不是峰值，也不等于销量。",
        "- **评价数/好评率**是累计值；近 30 天评价来自商店页摘要，可能缺失。",
        "- 公开数据没有愿望单、销量、留存、收入；本报告不做这些推断。",
        "- 价格按 Steam 美区显示（美元），不同区价格和可用性不同。",
        "- 样本由人工种子 + 本地情报中出现的 Steam 链接组成，不代表全市场。",
        "- 种子偏向知名作品 + 本地新品，样本偏差明显；中位数不能外推全市场。",
        "- 以下结论都是**样本内观察**，不是行业定论。",
        "",
        "## 总览",
        "",
        table(
            ["游戏", "发行", "价格", "评价总数", "好评率", "近30天评价", "当前在线", "标签"],
            [game_row(g) for g in games],
        ),
        "",
        "## 直接同类：卡牌 / 构筑",
        "",
        table(
            ["游戏", "发行", "价格", "评价总数", "好评率", "近30天评价", "当前在线", "标签"],
            [game_row(g) for g in direct] or [["—", "—", "—", "—", "—", "—", "—", "样本中没有直接命中"]],
        ),
        "",
        "## 邻近同类：策略 / 战术 / Roguelike",
        "",
        table(
            ["游戏", "发行", "价格", "评价总数", "好评率", "近30天评价", "当前在线", "标签"],
            [game_row(g) for g in adjacent] or [["—", "—", "—", "—", "—", "—", "—", "样本中没有邻近命中"]],
        ),
        "",
        "## 样本内观察",
        "",
        f"- 直接卡牌/构筑共 **{len(direct)}** 款，其中带 Roguelike/Roguelite 标签 **{rogue_direct}** 款。",
        f"- 样本评价数中位数 **{median(reviews):,}**，当前在线中位数 **{median(ccu):,}**。",
        f"- 评价数 ≥ 1,000 的成熟样本 **{len(mature)}** 款，评价数中位数 **{median([g.get('total_reviews') for g in mature]):,}**，当前在线中位数 **{median([g.get('ccu') for g in mature]):,}**。",
        f"- 2026 年新品 **{len(new)}** 款，其中 **{new_without_reviews}** 款暂无评价；新品早期数据不能和成熟作品直接比较。",
        f"- 付费游戏 **{paid}** 款，免费游戏 **{free}** 款。",
        f"- 带 Co-op/Multiplayer 标签 **{coop}** 款；带 PvP 标签 **{pvp}** 款。",
        f"- 评价数前三：" + "、".join(f"{safe(g.get('name'))}（{fmt_int(g.get('total_reviews'))}）" for g in top_reviews) + "。",
        f"- 当前在线前三：" + "、".join(f"{safe(g.get('name'))}（{fmt_int(g.get('ccu'))}）" for g in top_ccu) + "。",
        f"- 发行年份分布：" + "、".join(f"{year} 年 {count} 款" for year, count in sorted(years.items())) + "。",
        "",
        "## 可继续追问的问题",
        "",
        "- 直接同类里，Roguelike 进度结构是不是主流？有没有“纯构筑 + PvP/异步”的空位？",
        "- 评价数高但当前在线低的样本，是单机内容型，还是长线运营不足？",
        "- Co-op / 多人样本很少时，这是市场空白还是需求本身不存在？",
        "- 价格带与评价数的关系，需要更大样本和按发行年份分组。",
        "",
        "## 数据缺口与下一步",
        "",
        "- 当前只有单日快照；要判断趋势，至少需要连续 2–4 周的每日在线/评价快照。",
        "- 愿望单、销量、留存、退款率不是公开数据；没有授权数据源时不做推断。",
        "- 样本需要扩充：按 Steam 标签（Deckbuilding / Card Battler / Turn-Based Tactics）拉候选，再人工确认。",
        "- 下一步：把本地每日 Steam 链接自动纳入样本，并每天记录一次快照。",
        "",
        "## 来源",
        "",
    ]
    for game in sorted(games, key=lambda g: g.get("name", "")):
        lines.append(f"- [{safe(game.get('name'))}]({game.get('store_url')})")
    if snapshot.get("errors"):
        lines += ["", "## 抓取失败", "", "```json", json.dumps(snapshot["errors"], ensure_ascii=False, indent=2), "```"]
    return "\n".join(lines) + "\n"


def latest_snapshot(root):
    paths = sorted((Path(root) / "data/research/steam").glob("????-??-??.json"))
    return load_snapshot(paths[-1]) if paths else None


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--track", default="steam-strategy", choices=sorted(TRACKS))
    p.add_argument("--refresh", action="store_true", help="重新抓取 Steam 数据")
    p.add_argument("--offline", action="store_true", help="只用最新快照，不联网")
    p.add_argument("--output", type=Path)
    args = p.parse_args()
    config = load_track(ROOT, args.track)
    existing = latest_snapshot(ROOT)
    if args.offline:
        if not existing:
            raise SystemExit("没有可用快照；先运行一次不带 --offline 的命令")
        snapshot = existing
    else:
        app_ids = set(int(x) for x in config["app_ids"]) | local_steam_apps(ROOT)
        snapshot = collect(app_ids)
        if existing:
            merged = {game["app_id"]: game for game in existing.get("games", [])}
            merged.update({game["app_id"]: game for game in snapshot.get("games", [])})
            snapshot["games"] = sorted(merged.values(), key=lambda game: game["app_id"])
        if snapshot["games"] or not existing:
            save_snapshot(ROOT, snapshot)
    report = build_report(snapshot, config)
    out = args.output or (ROOT / "reports" / f"steam-strategy-{snapshot['date']}.md")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(report, encoding="utf-8")
    print(out)


if __name__ == "__main__":
    main()
