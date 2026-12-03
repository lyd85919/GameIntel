"""Day-over-day deltas for research snapshots.

Deltas are only computed when a previous snapshot exists. Missing numbers stay
null; they are never filled with zero.
"""
from __future__ import annotations

import json
from pathlib import Path


def previous_file(directory, current_date):
    paths = sorted(Path(directory).glob("????-??-??.json"))
    older = [p for p in paths if p.stem < current_date]
    return older[-1] if older else None


def load_previous(directory, current_date):
    path = previous_file(directory, current_date)
    if not path:
        return None, None
    return path.stem, json.loads(path.read_text(encoding="utf-8"))


def annotate(rows, previous_rows, key, fields, invert=()):
    """Attach ``change`` and ``is_new`` to rows in place.

    ``fields`` is a list of (name, getter). Deltas are current - previous;
    fields listed in ``invert`` are flipped (rank: previous - current, so a
    positive number means the game moved up).
    """
    previous = {}
    for row in previous_rows or []:
        value = key(row)
        if value is not None:
            previous[value] = row
    current_keys = set()
    for row in rows:
        value = key(row)
        if value is not None:
            current_keys.add(value)
        old = previous.get(value)
        row["is_new"] = bool(previous_rows) and old is None
        change = {}
        for name, getter in fields:
            cur, prev = getter(row), getter(old) if old else None
            delta = cur - prev if isinstance(cur, int) and isinstance(prev, int) else None
            if delta is not None and name in invert:
                delta = -delta
            change[name] = delta
        row["change"] = change
    dropped = [value for value in previous if value not in current_keys]
    return rows, {
        "available": bool(previous_rows),
        "new": sum(1 for row in rows if row.get("is_new")),
        "dropped": len(dropped),
        "dropped_keys": dropped,
    }


def fmt_rank(delta):
    if delta is None:
        return "—"
    if delta == 0:
        return "0"
    return ("▲" if delta > 0 else "▼") + str(abs(delta))


def fmt_delta(delta):
    if delta is None:
        return "—"
    return f"{delta:+,}"


def describe(trend):
    if not trend or not trend.get("available"):
        return "首期快照，暂无对比；下次采集后开始计算变化。"
    return f"对比 {trend.get('previous_date')}：新进 {trend.get('new', 0)}，掉榜 {trend.get('dropped', 0)}。"
