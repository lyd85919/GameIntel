"""Curated failed / discontinued samples.

Samples are entered by hand with a public source. They are never scraped and
never treated as a market census.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATH = "config/research/failed_samples.json"
DEFAULTS = {
    "tracks": ["steam"],
    "outcome": "结局待核实",
    "ended": "",
    "source": "",
    "verification": "manual_unverified",
    "note": "",
}


def load(root=ROOT):
    path = Path(root) / PATH
    if not path.exists():
        return []
    doc = json.loads(path.read_text(encoding="utf-8"))
    if doc.get("schema_version") != 1 or not isinstance(doc.get("samples"), list):
        raise ValueError("invalid failed sample file")
    samples = []
    for item in doc["samples"]:
        if not item.get("id") or not item.get("name"):
            continue
        sample = dict(DEFAULTS)
        sample.update(item)
        sample["tracks"] = [str(t) for t in sample.get("tracks") or ["steam"]]
        samples.append(sample)
    return samples


def by_track(samples, tracks):
    wanted = {tracks} if isinstance(tracks, str) else set(tracks)
    return [sample for sample in samples if wanted & set(sample["tracks"])]


def describe(sample):
    parts = [sample["name"], sample["outcome"]]
    if sample["ended"]:
        parts.append(str(sample["ended"]))
    if sample["verification"] != "verified":
        parts.append("待复核")
    return " · ".join(parts)
