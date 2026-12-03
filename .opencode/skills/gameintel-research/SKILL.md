---
name: gameintel-research
description: Analyze GameIntel exports (Steam strategy pack, Steam casual genre leaderboards, and mini-game match3/merge pack) into a cited market and design brief. Use when asked to study a game track, compare games, or turn the research packs into opportunities and risks.
---

Read `exports/steam-strategy.json`, `exports/steam-casual.json` or `exports/minigame-match3.json` and `docs/OPENCODE.md` first. Use only fields present in the pack. Every number must come from the pack; every editorial claim must cite `content[].url` or a game URL. Separate facts (public store/rank data), proxies (current CCU, review counts, rank, tags), and inferences (opportunities, risks, design judgment). Never invent sales, revenue, retention, wishlists or DAU, and never turn review counts into a sales figure. For mini-game rank packs, keep WeChat and Douyin separate; rank is not revenue or DAU. For the Steam casual pack, keep match3, cozy, management and merge separate, say that Valve publishes rank positions but no amounts, note that tags are player-voted and leak adjacent genres, and mark the merge sample as curated rather than market-wide. Keep new releases separate from mature titles when comparing medians. Always include sample bias and data gaps.

Default output: conclusion first, then direct comparables, adjacent comparables, market-feedback table with units/date, opportunities, risks, failed/retired cases if present, evidence links, and data gaps. If the pack lacks evidence for a claim, say so instead of guessing.
