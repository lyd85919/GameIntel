# Steam 休闲 / 三消 / 二合 / 模拟经营 — 本地分析包

- 生成：2026-12-19T06:11:22+00:00
- 快照日期：2026-12-19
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
| 三消 / Match 3 | Valve Top Sellers | 15 | 1,783 | 878 | 93% | 72 |
| Cozy / 放松 | Valve Top Sellers | 15 | 8,915 | 3,660 | 90% | 898 |
| 模拟经营 / Management | Valve Top Sellers | 11 | 15,933 | 22,243 | 96% | 7,727 |
| 二合 / Merge（人工种子） | 人工种子 | 8 | — | 86 | 83% | 1 |

## 三消 / Match 3

Valve 标签 Top Sellers 前 15 名；该标签全量 1,783 款。
对比 2026-12-18：新进 1，掉榜 1。

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Titanium Court | Apr 23, 2026 | $9.89 | 1,362 | 94% | 40 | ▲1 · +5 | Surreal, Funny, Match 3, Tower Defense |
| 2 | Chuzzle 2 | Dec 12, 2026 | $9.74 | 125 | 100% | 72 | ▼1 · +10 | Match 3, Casual, Puzzle, Roguelite |
| 3 | Lumines Arise | Nov 11, 2025 | $27.99 | 878 | 93% | 11 | 0 · +0 | Puzzle, Falling Blocks, Emotional, Singleplayer |
| 4 | sobosuba | Aug 14, 2026 | $3.99 | 954 | 98% | 239 | 0 · +3 | Falling Blocks, Physics, Match 3, Puzzle |
| 5 | Gems of War - Puzzle RPG | Nov 20, 2014 | 免费 | 4,897 | 75% | 610 | ▲2 · +0 | Free to Play, Match 3, Puzzle, Card Game |
| 6 | POPUCOM | Jun 1, 2025 | $12.99 | 363 | 93% | 74 | ▼1 · +0 | Co-op, Adventure, Platformer, Match 3 |
| 7 | Zuma Deluxe | Aug 30, 2006 | $0.99 | 2,868 | 95% | 616 | ▲2 · +2 | Match 3, Puzzle, Arcade, 2D |
| 8 | Dogpile | Dec 10, 2025 | $5.99 | 834 | 96% | 25 | ▲5 · +0 | Roguelike Deckbuilder, Physics, Card Game, Hand-drawn |
| 9 | MARVEL Puzzle Quest | Dec 5, 2013 | 免费 | 2,742 | 62% | 240 | ▼3 · +0 | Puzzle, Match 3, Free to Play, Superhero |
| 10 | Might & Magic: Clash of Heroes - Definitive Edition | Jul 20, 2023 | $8.99 | 455 | 80% | 16 | ▲5 · +0 | Strategy, RPG, Puzzle, Turn-Based Strategy |
| 11 | Bejeweled® 3 | Dec 7, 2010 | $0.99 | 4,066 | 95% | 334 | ▼1 · +0 | Puzzle, Casual, Match 3, Singleplayer |
| 12 | Chuzzle Deluxe | Aug 30, 2006 | $0.99 | 1,526 | 93% | 47 | ▼1 · +1 | Casual, Puzzle, Match 3, Cute |
| 13 | Sherlock: Hidden Object & Match-3 Mystery | Jul 28, 2025 | 免费 | 364 | 66% | 94 | ▼5 · +0 | Casual, Puzzle, Hidden Object, Match 3 |
| 14 | Puzzle Quest: Immortal Edition | Sep 18, 2025 | $11.99 | 544 | 77% | 13 | 0 · +0 | Casual, Action, Puzzle, Match 3 |
| 15 | Pixel Pegz | Nov 9, 2026 | $3.74 | 13 | 100% | 2 | — | Puzzle, Cozy, Casual, Desktop Companion |

## Cozy / 放松

Valve 标签 Top Sellers 前 15 名；该标签全量 8,915 款。
对比 2026-12-18：新进 2，掉榜 2。

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Dressmaker | Sep 21, 2026 | $11.99 | 24,271 | 99% | 10,509 | ▲1 · +78 | Crafting, Design & Illustration, Cozy, Job Simulator |
| 2 | Abyssal Lapidary | Dec 9, 2026 | $15.83 | 1,270 | 86% | 8,396 | ▼1 · +108 | Job Simulator, Lovecraftian, Crafting, Shop Keeper |
| 3 | ReStory: Chill Electronics Repairs | Aug 6, 2026 | $14.99 | 8,781 | 96% | 1,231 | 0 · +11 | Job Simulator, Cozy, Management, Economy |
| 4 | Sandcastle | Dec 15, 2026 | $6.99 | 502 | 95% | 681 | 0 · +80 | Sandbox, Casual, Simulation, Relaxing |
| 5 | TROLLHEIM: GNOMES | Dec 7, 2026 | $19.99 | 638 | 88% | 898 | ▲1 · +29 | Early Access, Exploration, Sandbox, PvE |
| 6 | Hello Kitty Island Adventure | Jan 30, 2025 | $19.99 | 6,618 | 93% | 754 | ▼1 · +3 | Cozy, Open World, Cute, Adventure |
| 7 | Sky: Children of the Light | Apr 10, 2024 | 免费 | 12,611 | 86% | 3,061 | — | Early Access, Multiplayer, Open World, Cozy |
| 8 | Paralives | May 25, 2026 | $31.99 | 15,610 | 90% | 543 | 0 · +7 | Life Sim, Character Customization, Simulation, Building |
| 9 | Cozy Game Restoration | Nov 4, 2026 | $11.99 | 637 | 80% | 236 | ▲3 · +0 | Cleaning, Inventory Management, Cozy, Casual |
| 10 | Dice Hoarder | Nov 13, 2026 | $4.79 | 2,528 | 97% | 1,126 | 0 · +18 | Casual, Organizing, Relaxing, Collectathon |
| 11 | PowerWash Simulator | Jul 14, 2022 | $9.99 | 38,704 | 97% | 853 | ▼2 · +3 | Casual, Cleaning, Relaxing, Simulation |
| 12 | Loftia | Nov 3, 2026 | $23.99 | 1,981 | 87% | 1,207 | ▼5 · +10 | Early Access, Life Sim, Massively Multiplayer, Cozy |
| 13 | Palia | Mar 25, 2024 | 免费 | 28,169 | 88% | 2,950 | — | Free to Play, Multiplayer, Life Sim, Cozy |
| 14 | REKA | Oct 26, 2026 | $12.99 | 2,682 | 86% | 354 | ▼1 · +6 | Building, Character Customization, Indie, Exploration |
| 15 | SHRED A BILLION | Nov 24, 2026 | $6.99 | 3,660 | 96% | 822 | 0 · +40 | Incremental, Casual, Idler, Co-op |

## 模拟经营 / Management

Valve 标签 Top Sellers 前 11 名；该标签全量 15,933 款。
对比 2026-12-18：新进 1，掉榜 5。
已排除 4 款标签噪声，原始快照未删除：NBA 2K27（标签：Sports）；Stellaris（标签：Grand Strategy）；Against the Storm（标签：Grand Strategy）；Crusader Kings III（标签：Grand Strategy）

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | IdleOn - The Incremental MMO | Nov 6, 2025 | 免费 | 22,243 | 75% | 9,198 | — | Idler, Free to Play, Incremental, MMORPG |
| 2 | Dressmaker | Sep 21, 2026 | $11.99 | 24,271 | 99% | 10,509 | ▼1 · +82 | Crafting, Design & Illustration, Cozy, Job Simulator |
| 4 | American Truck Simulator | Feb 2, 2016 | $4.99 | 96,765 | 97% | 6,170 | ▼2 · +22 | Automobile Sim, Driving, Open World, Simulation |
| 5 | Schedule I | Mar 24, 2025 | $11.99 | 206,678 | 97% | 7,727 | ▼1 · +51 | Simulation, Crime, Co-op, Management |
| 6 | RimWorld | Oct 17, 2018 | $27.99 | 121,431 | 97% | 24,736 | ▼1 · +18 | Colony Sim, Base Building, Survival, Strategy |
| 7 | Probably Stolen - Cyberpunk Shopkeeper Sim | Oct 28, 2026 | $17.99 | 10,302 | 98% | 34,909 | ▲1 · +41 | Shop Keeper, Simulation, Trading, Cyberpunk |
| 10 | MechWarrior 5: Mercenaries | May 26, 2021 | $7.49 | 11,552 | 85% | 1,310 | ▲3 · +6 | Mechs, Simulation, FPS, Action |
| 11 | Jurassic World Evolution 3 | Oct 21, 2025 | $29.99 | 8,134 | 93% | 1,491 | ▼4 · +8 | Simulation, Dinosaurs, Strategy, Sandbox |
| 12 | ReStory: Chill Electronics Repairs | Aug 6, 2026 | $14.99 | 8,781 | 96% | 1,231 | ▲2 · +11 | Job Simulator, Cozy, Management, Economy |
| 13 | Cities: Skylines II | Oct 24, 2023 | $34.99 | 35,623 | 58% | 9,028 | ▼2 · +26 | City Builder, Simulation, Building, Sandbox |
| 15 | Planet Zoo 2 | Oct 13, 2026 | $39.99 | 4,761 | 68% | 2,413 | ▼5 · +10 | Simulation, Strategy, Sandbox, Casual |

## 二合 / Merge（人工种子）

人工种子 8 款；Steam 没有稳定的二合标签，不能代表全市场。
对比 2026-12-18：新进 0，掉榜 0。

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Merge & Blade | Feb 27, 2023 | $9.99 | 122 | 76% | 0 | 0 · +0 | Strategy, Puzzle, Match 3, 2D |
| 2 | Suika Game | Jul 26, 2026 | $2.99 | 176 | 90% | 32 | 0 · +0 | Casual, Party Game, Puzzle, Falling Blocks |
| 3 | Merge Maestro | Jun 19, 2025 | $2.39 | 388 | 93% | 1 | 0 · +0 | Roguelike Deckbuilder, Roguelike, Arcade, Strategy |
| 4 | ‎My Suika – Kyo’s Fruit Merge | Nov 29, 2023 | $0.99 | 1,748 | 92% | 9 | 0 · +0 | Casual, Simulation, Strategy, Puzzle |
| 5 | Merge Donut | Aug 7, 2024 | 免费 | 50 | 50% | 0 | 0 · +0 | Simulation, Incremental, Hidden Object, 2D |
| 6 | Merge Castle: Mansion Puzzles | Dec 9, 2025 | 免费 | 16 | 62% | 9 | 0 · +0 | Casual, Adventure, Puzzle, Exploration |
| 7 | Fortress Merge | Sep 4, 2026 | 免费 | 43 | 51% | 1 | 0 · +0 | Roguelite, Tower Defense, Auto Battler, Strategy |
| 8 | Merge Together : Multiplayer Suika Game | Nov 8, 2024 | $0.99 | 27 | 92% | 0 | 0 · +0 | Racing, PvE, Incremental, Puzzle |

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
