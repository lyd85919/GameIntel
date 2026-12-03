"""Publisher name normalization for mini-game concentration analysis.

Rank pages write the same publisher in several forms (short brand, full legal
name, with or without a city). Normalization is a display aid: the raw names
are kept in ``variants`` and never overwritten.
"""
from __future__ import annotations

import re
from collections import Counter

CITY_PREFIXES = sorted([
    "广州市", "深圳市", "北京市", "上海市", "杭州市", "厦门市", "福州市", "长沙市",
    "成都市", "武汉市", "南京市", "苏州市", "重庆市", "天津市", "西安市", "合肥市",
    "郑州市", "济南市", "青岛市", "大连市", "宁波市", "南昌市", "南宁市", "昆明市",
    "贵阳市", "石家庄市", "太原市", "沈阳市", "哈尔滨市", "长春市", "兰州市", "海口市",
    "珠海市", "东莞市", "佛山市", "无锡市", "常州市", "温州市", "嘉兴市", "泉州市",
    "烟台市", "潍坊市", "徐州市", "保定市", "洛阳市",
    "广州", "深圳", "北京", "上海", "杭州", "厦门", "福州", "长沙",
    "成都", "武汉", "南京", "苏州", "重庆", "天津", "西安", "合肥",
    "郑州", "济南", "青岛", "大连", "宁波", "南昌", "南宁", "昆明",
    "贵阳", "石家庄", "太原", "沈阳", "哈尔滨", "长春", "兰州", "海口",
    "珠海", "东莞", "佛山", "无锡", "常州", "温州", "嘉兴", "泉州",
    "烟台", "潍坊", "徐州", "保定", "洛阳",
], key=len, reverse=True)

CORPORATE_SUFFIXES = ["股份有限公司", "有限责任公司", "有限公司", "公司"]
INDUSTRY_SUFFIXES = sorted([
    "网络科技", "信息科技", "文化发展", "互动娱乐", "计算机系统", "网络技术",
    "信息技术", "数码科技", "软件开发", "电子科技", "网络", "信息", "文化",
    "传媒", "互动", "娱乐", "数码", "软件", "技术", "发展", "游戏", "计算机", "科技",
], key=len, reverse=True)


def normalize(name):
    text = re.sub(r"[（(].*?[)）]", "", name or "")
    text = re.sub(r"\s+", "", text)
    changed = bool(text)
    while changed and text:
        changed = False
        for suffix in CORPORATE_SUFFIXES:
            if text.endswith(suffix) and len(text) > len(suffix):
                text = text[:-len(suffix)]
                changed = True
                break
        if changed:
            continue
        for prefix in CITY_PREFIXES:
            if text.startswith(prefix) and len(text) > len(prefix) + 1:
                text = text[len(prefix):]
                changed = True
                break
        if changed:
            continue
        for word in INDUSTRY_SUFFIXES:
            if text.endswith(word) and len(text) > len(word) + 1:
                text = text[:-len(word)]
                changed = True
                break
    return text or (name or "").strip()


def summarize(games, limit=10):
    groups = {}
    for game in games:
        raw = (game.get("publisher") or "").strip()
        if not raw:
            continue
        groups.setdefault(normalize(raw), []).append(raw)
    rows = [
        {
            "key": key,
            "label": Counter(names).most_common(1)[0][0],
            "count": len(names),
            "variants": sorted(set(names)),
        }
        for key, names in groups.items()
    ]
    rows.sort(key=lambda row: (-row["count"], row["label"]))
    return rows[:limit]
