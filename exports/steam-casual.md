# Steam 休闲 / 三消 / 二合 / 模拟经营 — 本地分析包

- 生成：2026-12-16T12:22:04+00:00
- 快照日期：2026-12-16
- 品类：4 个

## 怎么用

```sh
git pull
```

把 `exports/steam-casual.json` 交给 OpenCode，按 `docs/OPENCODE.md` 分析。

## 口径

- 名次来自 Valve 商店该标签的 Top Sellers 顺序；Valve 不公布金额，名次不是收入数字。
- 评价数是累计值，好评率是累计比例；当前在线是抓取时刻快照。
- Steam 不公开单款游戏销量或收入；不要用评价数推算销量并当成事实。
- 标签由玩家投票，同一游戏可属于多个品类；跨品类重复不代表两个市场。
- 在线变化是两个抓取时刻的差，受时段和地区影响，不等于趋势。
- Management 标签包含策略、体育和经营模拟，不等于休闲经营；Cozy 也混有放置、走路模拟。
- 二合在 Steam 没有稳定标签，只有人工种子，不能当作全市场。

## 品类概览

| 品类 | 口径 | 样本 | 品类总量 | 评价中位数 | 好评率中位数 | 在线中位数 |
| --- | --- | --- | --- | --- | --- | --- |
| 三消 / Match 3 | Valve Top Sellers | 14 | 1,775 | 965 | 93% | 82 |
| Cozy / 放松 | Valve Top Sellers | 15 | 8,658 | 1,243 | 96% | 875 |
| 模拟经营 / Management | Valve Top Sellers | 13 | 15,720 | 22,222 | 95% | 4,397 |
| 二合 / Merge（人工种子） | 人工种子 | 8 | — | 85 | 83% | 2 |

## 三消 / Match 3

Valve 标签 Top Sellers 前 14 名；该标签全量 1,775 款。
对比 2026-12-15：新进 2，掉榜 3。
已排除 1 款标签噪声，原始快照未删除：Furry Adventure Club and the Holy Grail 🦁（标签：Visual Novel）

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Chuzzle 2 | Dec 12, 2026 | $9.74 | 93 | 98% | 42 | 0 · +15 | Match 3, Casual, Puzzle, Roguelite |
| 2 | Gems of War - Puzzle RPG | Nov 20, 2014 | 免费 | 4,896 | 75% | 843 | 0 · +2 | Free to Play, Match 3, Puzzle, Card Game |
| 3 | Dogpile | Dec 10, 2025 | $5.99 | 834 | 96% | 23 | ▲6 · +0 | Roguelike Deckbuilder, Physics, Card Game, Hand-drawn |
| 4 | sobosuba | Aug 14, 2026 | $3.99 | 947 | 97% | 293 | ▲1 · +2 | Falling Blocks, Physics, Match 3, Puzzle |
| 5 | Titanium Court | Apr 23, 2026 | $14.99 | 1,353 | 94% | 12 | ▲3 · +0 | Surreal, Funny, Match 3, Tower Defense |
| 6 | POPUCOM | Jun 1, 2025 | $12.99 | 362 | 93% | 102 | 0 · +0 | Co-op, Adventure, Platformer, Match 3 |
| 7 | MARVEL Puzzle Quest | Dec 5, 2013 | 免费 | 2,742 | 62% | 209 | ▼3 · +0 | Puzzle, Match 3, Free to Play, Superhero |
| 8 | Sherlock: Hidden Object & Match-3 Mystery | Jul 28, 2025 | 免费 | 364 | 66% | 146 | ▼5 · +0 | Casual, Puzzle, Hidden Object, Match 3 |
| 9 | Zuma Deluxe | Aug 30, 2006 | $4.99 | 2,860 | 95% | 751 | ▲1 · +0 | Match 3, Puzzle, Arcade, 2D |
| 10 | Chuzzle Deluxe | Aug 30, 2006 | $4.99 | 1,523 | 93% | 62 | ▼3 · +0 | Casual, Puzzle, Match 3, Cute |
| 11 | Bejeweled® 3 | Dec 7, 2010 | $4.99 | 4,064 | 95% | 329 | ▲2 · +2 | Puzzle, Casual, Match 3, Singleplayer |
| 12 | MergeCrafter | Aug 23, 2022 | 免费 | 983 | 71% | 61 | — | Idler, Free to Play, Crafting, Casual |
| 13 | Mystery Manor: hidden objects | Oct 15, 2024 | 免费 | 95 | 38% | 30 | ▼2 · +0 | Casual, Hidden Object, Match 3, Puzzle |
| 14 | Mythmatch | Mar 13, 2026 | $13.39 | 131 | 98% | 1 | — | Simulation, Match 3, Story Rich, Mythology |

## Cozy / 放松

Valve 标签 Top Sellers 前 15 名；该标签全量 8,658 款。
对比 2026-12-15：新进 2，掉榜 2。

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Abyssal Lapidary | Dec 9, 2026 | $15.83 | 979 | 85% | 8,471 | 0 · +71 | Job Simulator, Lovecraftian, Crafting, Shop Keeper |
| 2 | Sandcastle | Dec 15, 2026 | $6.99 | 189 | 97% | 904 | 0 · +111 | Sandbox, Casual, Simulation, Relaxing |
| 3 | Dressmaker | Sep 21, 2026 | $14.99 | 24,067 | 99% | 6,317 | 0 · +52 | Crafting, Design & Illustration, Cozy, Job Simulator |
| 4 | SHRED A BILLION | Nov 24, 2026 | $6.99 | 3,528 | 96% | 875 | 0 · +37 | Incremental, Casual, Idler, Co-op |
| 5 | Palia | Mar 25, 2024 | 免费 | 28,150 | 88% | 2,789 | ▲1 · +5 | Free to Play, Multiplayer, Life Sim, Cozy |
| 6 | Quadrillion Carrots | Dec 3, 2026 | $5.09 | 1,126 | 88% | 3,162 | ▼1 · +27 | Incremental, Collectathon, First-Person, Cleaning |
| 7 | ReStory: Chill Electronics Repairs | Aug 6, 2026 | $19.99 | 8,761 | 96% | 568 | ▲1 · +4 | Job Simulator, Cozy, Management, Singleplayer |
| 8 | Drink the Ocean | Dec 11, 2026 | $6.29 | 184 | 73% | 1,154 | ▼1 · +13 | Incremental, Idler, Casual, Relaxing |
| 9 | The Serena Villa Files | Dec 14, 2026 | $17.99 | 501 | 97% | 275 | 0 · +52 | Choose Your Own Adventure, Sexual Content, Immersive Sim, Visual Novel |
| 10 | Ski-E-O! Ski Resort Tycoon | Nov 12, 2026 | $19.99 | 1,243 | 97% | 531 | 0 · +25 | Early Access, Management, Simulation, Building |
| 11 | Carpet Daddy | Dec 11, 2026 | $8.99 | 53 | 84% | 186 | 0 · +4 | Cleaning, Job Simulator, Simulation, Relaxing |
| 12 | Can 'Em All | Oct 30, 2026 | $6.99 | 3,474 | 97% | 743 | 0 · +12 | Incremental, Simulation, Action, Strategy |
| 13 | A Place for Hue | Dec 14, 2026 | $5.39 | 31 | 100% | 196 | ▲1 · +11 | Casual, Simulation, Relaxing, Organizing |
| 14 | Dice Hoarder | Nov 13, 2026 | $5.99 | 2,472 | 97% | 547 | — | Casual, Organizing, Relaxing, Collectathon |
| 15 | Heartopia | Jan 16, 2026 | 免费 | 8,973 | 62% | 5,663 | — | Free to Play, Life Sim, Multiplayer, Cute |

## 模拟经营 / Management

Valve 标签 Top Sellers 前 13 名；该标签全量 15,720 款。
对比 2026-12-15：新进 2，掉榜 4。
已排除 2 款标签噪声，原始快照未删除：NBA 2K27（标签：Sports）；Umamusume: Pretty Derby（标签：Sports）

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | American Truck Simulator | Feb 2, 2016 | $19.99 | 96,717 | 97% | 4,397 | 0 · +8 | Automobile Sim, Driving, Open World, Transportation |
| 4 | Jurassic World Evolution 3 | Oct 21, 2025 | $29.99 | 8,101 | 93% | 1,375 | 0 · +6 | Simulation, Dinosaurs, Strategy, Sandbox |
| 5 | Dressmaker | Sep 21, 2026 | $14.99 | 24,067 | 99% | 6,265 | ▲3 · +52 | Crafting, Design & Illustration, Cozy, Job Simulator |
| 6 | Barotrauma | Mar 13, 2023 | $17.49 | 29,539 | 95% | 5,411 | ▲5 · +4 | Co-op, Multiplayer, Survival, Submarine |
| 7 | Probably Stolen - Cyberpunk Shopkeeper Sim | Oct 28, 2026 | $17.99 | 10,201 | 97% | 42,690 | 0 · +28 | Shop Keeper, Simulation, Trading, Cyberpunk |
| 8 | Schedule I | Mar 24, 2025 | $19.99 | 206,555 | 97% | 3,728 | ▲2 · +32 | Simulation, Crime, Co-op, Management |
| 9 | Citystate Metropolis | Dec 10, 2026 | $24.99 | 991 | 86% | 1,031 | ▼4 · +50 | Simulation, City Builder, Building, Sandbox |
| 10 | Planet Zoo 2 | Oct 13, 2026 | $39.99 | 4,734 | 68% | 2,880 | ▼1 · +4 | Simulation, Strategy, Sandbox, Zoo |
| 11 | IdleOn - The Incremental MMO | Nov 6, 2025 | 免费 | 22,222 | 75% | 7,426 | ▲1 · +6 | Idler, Free to Play, Incremental, MMORPG |
| 12 | Zombies Aren't Real | Nov 13, 2026 | $9.99 | 3,704 | 95% | 998 | — | Strategy, Tower Defense, Zombies, Outbreak Sim |
| 13 | Frostpunk 2 | Sep 20, 2024 | $20.24 | 9,957 | 78% | 2,388 | ▼7 · +3 | City Builder, Strategy, Survival, Resource Management |
| 14 | RimWorld | Oct 17, 2018 | $34.99 | 121,382 | 97% | 25,263 | — | Colony Sim, Base Building, Survival, Strategy |
| 15 | Cities: Skylines II | Oct 24, 2023 | $49.99 | 35,581 | 58% | 8,632 | ▼2 · +4 | City Builder, Simulation, Building, Sandbox |

## 二合 / Merge（人工种子）

人工种子 8 款；Steam 没有稳定的二合标签，不能代表全市场。
对比 2026-12-15：新进 0，掉榜 0。

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Merge & Blade | Feb 27, 2023 | $9.99 | 122 | 76% | 1 | 0 · +0 | Strategy, Puzzle, Match 3, 2D |
| 2 | Suika Game | Jul 26, 2026 | $2.99 | 175 | 90% | 29 | 0 · +0 | Casual, Party Game, Puzzle, Falling Blocks |
| 3 | Merge Maestro | Jun 19, 2025 | $2.39 | 388 | 93% | 2 | 0 · +0 | Roguelike Deckbuilder, Roguelike, Arcade, Strategy |
| 4 | ‎My Suika – Kyo’s Fruit Merge | Nov 29, 2023 | $0.99 | 1,748 | 92% | 8 | 0 · +0 | Casual, Simulation, Strategy, Puzzle |
| 5 | Merge Donut | Aug 7, 2024 | 免费 | 49 | 48% | 2 | 0 · +0 | Simulation, Incremental, Hidden Object, 2D |
| 6 | Merge Castle: Mansion Puzzles | Dec 9, 2025 | 免费 | 16 | 62% | 7 | 0 · +0 | Casual, Adventure, Puzzle, Exploration |
| 7 | Fortress Merge | Sep 4, 2026 | 免费 | 40 | 50% | 1 | 0 · +0 | Roguelite, Tower Defense, Auto Battler, Strategy |
| 8 | Merge Together : Multiplayer Suika Game | Nov 8, 2024 | $0.99 | 27 | 92% | 1 | 0 · +0 | Racing, PvE, Incremental, Puzzle |

## 失败 / 停用样本（人工录入，待复核）

| 游戏 | 结局 | 时间 | 证据 |
| --- | --- | --- | --- |
| Artifact | 停止开发 | 2021 | [来源](https://en.wikipedia.org/wiki/Artifact_(video_game)) |
| Crucible | 停运 | 2020 | [来源](https://en.wikipedia.org/wiki/Crucible_(video_game)) |
| Battleborn | 服务器关闭 | 2021 | [来源](https://en.wikipedia.org/wiki/Battleborn) |

这些是人工样本，不是市场统计；引用前先核对来源。

## 建议追问

- 三消在 Steam 的头部是不是被老 IP（Bejeweled/Zuma/Puzzle Quest）占据？
- Cozy 和 Management 的重合度有多高？哪些游戏两边都在榜？
- 二合样本的评价结构说明它是大众品类还是小众品类？
- 同品类里，老游戏和新游戏的名次、评价数差距有多大？

## 已知缺口

- 没有销量、收入、愿望单、留存。
- Valve Top Sellers 只有名次，没有金额和统计窗口。
- 每个品类只取前置 N 款，长尾不可见。
- 单日快照不能判断趋势，需要连续多日。
