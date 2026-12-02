---
name: gameintel-research
description: Analyze GameIntel exports/steam-strategy.json into a cited game-market and design brief. Use when asked to study the Steam card/deckbuilding/strategy track, compare games, or turn the research pack into opportunities and risks.
---

Read `exports/steam-strategy.json` and `docs/OPENCODE.md` first. Use only fields present in the pack. Every number must come from `games[].feedback`; every editorial claim must cite `content[].url` or `games[].store_url`. Separate facts (public Steam data), proxies (current CCU, review counts, tags), and inferences (opportunities, risks, design judgment). Never invent sales, revenue, retention, wishlists or DAU. Keep 2026 new releases separate from mature 2019–2024 titles when comparing medians. Always include sample bias and data gaps.

Default output: conclusion first, then direct comparables, adjacent comparables, market-feedback table with units/date, opportunities, risks, failed/retired cases if present, evidence links, and data gaps. If the pack lacks evidence for a claim, say so instead of guessing.
