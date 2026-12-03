"""Build one daily report from the latest cloud research packs and briefs.

The report has two layers: deterministic data (this module) and an optional AI
analysis section (written by ``opencode run`` through ``bin/daily-report``).
Numbers only come from the packs.
"""
from __future__ import annotations

import argparse
import json
from datetime import date, datetime, timezone
from pathlib import Path

from gameintel import failures, freshness, trends
from gameintel.briefs import load_issues
from gameintel.radar import load_radar

ROOT = Path(__file__).resolve().parents[1]
MARKER = "<!-- AI_ANALYSIS -->"


def load_pack(name):
    path = ROOT / "exports" / name
    if not path.exists():
        return None
    return json.loads(path.read_text(encoding="utf-8"))


def latest_items(root=ROOT, limit=12):
    daily, _ = load_issues(Path(root) / "data/briefs")
    rows = list(daily)
    try:
        rows += load_radar(root)
    except Exception:
        pass
    if not rows:
        return [], None
    day = max(row.get("date", "") for row in rows)
    today = [row for row in rows if row.get("date") == day]
    return today[:limit], day


def fmt_int(value):
    return f"{value:,}" if isinstance(value, int) else "—"


def fmt_pct(value):
    return f"{value}%" if isinstance(value, int) else "—"


def fmt_delta(value):
    return trends.fmt_delta(value)


def safe(text):
    return str(text or "").replace("|", "\\|")


def table(headers, rows):
    out = ["| " + " | ".join(headers) + " |", "| " + " | ".join(["---"] * len(headers)) + " |"]
    out += ["| " + " | ".join(row) + " |" for row in rows]
    return "\n".join(out)


def link(url, label):
    if not url or not str(url).startswith("https://"):
        return safe(label)
    return f"[{safe(label)}]({url})"


def steam_strategy_section(pack):
    if not pack:
        return ["_Steam 策略研究包尚未生成。_"]
    games = pack.get("games", [])
    lines = [trends.describe(pack.get("trend"))]
    if pack.get("trend", {}).get("available"):
        moved = [g for g in games if isinstance((g.get("change") or {}).get("reviews_delta"), int)]
        moved.sort(key=lambda g: g["change"]["reviews_delta"], reverse=True)
        if moved:
            lines.append("")
            lines.append("评价增量 Top 5：" + "、".join(
                f"{g['name']} {fmt_delta(g['change']['reviews_delta'])}" for g in moved[:5]
            ))
        new = [g for g in games if g.get("is_new")]
        if new:
            lines.append("新进样本：" + "、".join(g["name"] for g in new[:5]))
    at_risk = [g for g in games if isinstance((g.get("feedback") or {}).get("total_reviews"), int)
               and g["feedback"]["total_reviews"] >= 1000 and isinstance(g["feedback"].get("ccu"), int) and g["feedback"]["ccu"] < 50]
    if at_risk:
        lines.append("")
        lines.append("评价过千但当前在线低于 50：" + "、".join(
            f"{g['name']}（{fmt_int(g['feedback']['ccu'])} 在线）" for g in at_risk[:5]
        ))
    return lines


def steam_casual_section(pack):
    if not pack:
        return ["_Steam 休闲研究包尚未生成。_"]
    lines = []
    for genre in pack.get("genres", []):
        lines.append(f"**{genre['label']}**")
        lines.append(trends.describe(genre.get("trend")))
        if genre.get("trend", {}).get("available"):
            moves = [g for g in genre.get("games", []) if isinstance((g.get("change") or {}).get("rank_delta"), int)]
            moves.sort(key=lambda g: g["change"]["rank_delta"], reverse=True)
            shown = [g for g in moves if g["change"]["rank_delta"]][:5]
            if shown:
                lines.append("榜位变化：" + "、".join(
                    f"{g['name']} {trends.fmt_rank(g['change']['rank_delta'])}" for g in shown
                ))
        if genre.get("excluded_count"):
            lines.append(f"已排除标签噪声 {genre['excluded_count']} 款：" + "、".join(
                item["name"] for item in genre.get("excluded", [])[:5]
            ))
        lines.append("")
    return lines or ["_暂无品类数据。_"]


def minigame_section(pack):
    if not pack:
        return ["_小程序研究包尚未生成。_"]
    lines = []
    for platform, meta in pack.get("platforms", {}).items():
        lines.append(f"**{meta.get('label', platform)}**")
        lines.append(trends.describe(meta.get("trend")))
        direct = [g for g in pack.get("games", [])
                  if g.get("platform") == platform and (g.get("classification") or {}).get("group") == "direct"]
        moves = [g for g in direct if isinstance((g.get("change") or {}).get("rank_delta"), int)]
        moves.sort(key=lambda g: g["change"]["rank_delta"], reverse=True)
        shown = [g for g in moves if g["change"]["rank_delta"]][:5]
        if shown:
            lines.append("榜位变化：" + "、".join(
                f"{g['name']} {trends.fmt_rank(g['change']['rank_delta'])}" for g in shown
            ))
        if meta.get("publishers"):
            lines.append("厂商集中度：" + "、".join(
                f"{p['label']} {p['count']} 款" for p in meta["publishers"][:4]
            ))
        lines.append("")
    return lines or ["_暂无小程序数据。_"]


def render(data, day):
    items, item_day = data["items"], data["item_day"]
    lines = [
        f"# GameIntel 日报 · {day}",
        "",
        f"- 生成：{datetime.now(timezone.utc).isoformat(timespec='seconds')}",
        f"- 情报：{len(items)} 条" + (f"（{item_day}）" if item_day else ""),
        f"- 研究包：Steam 策略 {'✓' if data['strategy'] else '—'}；Steam 休闲 {'✓' if data['casual'] else '—'}；小程序 {'✓' if data['minigame'] else '—'}",
        "",
        "## 今日新增情报",
        "",
    ]
    if items:
        for item in items:
            kind = item.get("type") or item.get("market") or ""
            lines.append(f"- {link(item.get('url'), item.get('title') or '无标题')} — {safe(item.get('source'))}"
                         + (f" · {safe(kind)}" if kind else ""))
    else:
        lines.append("_今天没有新增情报。_")
    lines += ["", "## Steam 策略 / 卡牌 / 构筑", ""]
    lines += steam_strategy_section(data["strategy"])
    lines += ["", "## Steam 休闲 / 三消 / 二合 / 模拟经营", ""]
    lines += steam_casual_section(data["casual"])
    lines += ["", "## 小程序·消除 / 二合", ""]
    lines += minigame_section(data["minigame"])
    samples = data["failures"]
    if samples:
        lines += ["", "## 失败 / 停用样本（人工，待复核）", ""]
        lines += [f"- {s['name']}：{s['outcome']}（{s['ended'] or '时间未知'}）" for s in samples]
    lines += ["", "## 数据状态", ""]
    for row in data["freshness"]:
        lines.append(f"- {row['track']}：{row['status']} · 快照 {row['date'] or '缺失'} · {row['age_days'] if row['age_days'] is not None else '—'} 天 · 错误 {row['errors']}")
    gaps = []
    for pack in (data["strategy"], data["casual"], data["minigame"]):
        gaps += (pack or {}).get("gaps", [])
    if gaps:
        lines += ["", "## 已知缺口", ""] + [f"- {gap}" for gap in dict.fromkeys(gaps)]
    lines += [
        "",
        "## AI 分析",
        "",
        MARKER,
        "",
    ]
    return "\n".join(lines)


def collect(root=ROOT):
    items, item_day = latest_items(root)
    return {
        "items": items,
        "item_day": item_day,
        "strategy": load_pack("steam-strategy.json"),
        "casual": load_pack("steam-casual.json"),
        "minigame": load_pack("minigame-match3.json"),
        "failures": failures.by_track(failures.load(root), ["steam", "steam-strategy"]),
        "freshness": freshness.report(root),
    }


def prompt_for(report_text, day):
    return f"""以下是今天已经生成好的日报全文。数字由代码计算，不要改动，也不要再去读其他文件。

<report>
{report_text}
</report>

你是 GameIntel 的研究分析师。上面的内容就是全部数据。不要再读取或修改任何文件，不要调用工具。

写一份 400-600 字的中文分析，标题为 `### 今日判断`，结构固定：

1. 今天最值得注意的 2–3 个信号（优先用“变化”字段，而不是单日绝对值）
2. 对三条赛道分别意味着什么：Steam 卡牌/构筑、Steam 休闲/三消、小程序消除/二合
3. 机会 2 条、风险 2 条
4. 明确的数据缺口

要求：
- 所有数字必须来自上面的日报，引用游戏名或 game id
- 区分事实、代理指标和推断
- 不要编造销量、收入、留存、愿望单、DAU
- 如果某个变化不存在（首期快照或没有对比），直接说没有，不要猜
- 只输出分析正文，不要重复数据表格，不要写“作为 AI”
- 不要修改仓库里的任何文件
- 结尾不要写“如需进一步分析”这类客套话
"""


def attach(report_path, analysis_path):
    report = Path(report_path)
    text = report.read_text(encoding="utf-8")
    analysis = Path(analysis_path).read_text(encoding="utf-8").strip()
    if not analysis:
        raise SystemExit("AI 分析为空，保留原报告")
    report.write_text(text.replace(MARKER, analysis), encoding="utf-8")


def extract_json(path):
    """Collect the final assistant text from ``opencode run --format json``."""
    events = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            events.append(json.loads(line))
        except ValueError:
            continue
    last_tool = -1
    for index, event in enumerate(events):
        if event.get("type") == "tool_use":
            last_tool = index
    texts = []
    for index, event in enumerate(events):
        if index < last_tool:
            continue
        if event.get("type") == "text":
            text = (event.get("part") or {}).get("text")
            if text:
                texts.append(text)
    return "\n".join(texts).strip()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--date", default=date.today().isoformat())
    parser.add_argument("--attach", type=Path, help="把 AI 分析文件合并进日报")
    parser.add_argument("--extract", type=Path, help="从 opencode --format json 输出里提取正文")
    args = parser.parse_args()
    if args.extract:
        print(extract_json(args.extract))
        return
    report = ROOT / "reports" / f"daily-{args.date}.md"
    prompt = ROOT / "reports" / f"daily-{args.date}.prompt.md"
    if args.attach:
        attach(report, args.attach)
        print(report)
        return
    data = collect(ROOT)
    report.parent.mkdir(parents=True, exist_ok=True)
    text = render(data, args.date)
    report.write_text(text, encoding="utf-8")
    prompt.write_text(prompt_for(text, args.date), encoding="utf-8")
    print(report)
    print(prompt)


if __name__ == "__main__":
    main()
