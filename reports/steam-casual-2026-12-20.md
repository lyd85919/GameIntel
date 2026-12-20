# Steam 休闲 / 三消 / 二合 / 模拟经营 — 本地分析包

- 生成：2026-12-20T06:16:38+00:00
- 快照日期：2026-12-20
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
| 三消 / Match 3 | Valve Top Sellers | 15 | 1,781 | 879 | 93% | 64 |
| Cozy / 放松 | Valve Top Sellers | 15 | 8,993 | 5,343 | 93% | 968 |
| 模拟经营 / Management | Valve Top Sellers | 11 | 15,985 | 24,357 | 95% | 9,507 |
| 二合 / Merge（人工种子） | 人工种子 | 8 | — | 86 | 83% | 2 |

## 三消 / Match 3

Valve 标签 Top Sellers 前 15 名；该标签全量 1,781 款。
对比 2026-12-19：新进 3，掉榜 3。

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Lumines Arise | Nov 11, 2025 | $27.99 | 879 | 93% | 16 | ▲2 · +1 | Puzzle, Falling Blocks, Emotional, Singleplayer |
| 2 | Titanium Court | Apr 23, 2026 | $9.89 | 1,363 | 94% | 25 | ▼1 · +1 | Surreal, Funny, Match 3, Tower Defense |
| 3 | sobosuba | Aug 14, 2026 | $3.99 | 955 | 98% | 254 | ▲1 · +1 | Falling Blocks, Physics, Match 3, Puzzle |
| 4 | Shanhai Phantasm | Nov 24, 2026 | 免费 | 264 | 78% | 84 | — | Pixel Graphics, RPG, Match 3, Free to Play |
| 5 | Mythmatch | Mar 13, 2026 | $13.39 | 131 | 98% | 2 | — | Simulation, Match 3, Story Rich, Mythology |
| 6 | Chuzzle 2 | Dec 12, 2026 | $14.99 | 128 | 100% | 64 | ▼4 · +3 | Match 3, Casual, Puzzle, Roguelite |
| 7 | Dogpile | Dec 10, 2025 | $5.99 | 835 | 96% | 22 | ▲1 · +1 | Roguelike Deckbuilder, Physics, Card Game, Hand-drawn |
| 8 | Zuma Deluxe | Aug 30, 2006 | $0.99 | 2,874 | 95% | 612 | ▼1 · +6 | Match 3, Puzzle, Arcade, 2D |
| 9 | POPUCOM | Jun 1, 2025 | $12.99 | 363 | 93% | 89 | ▼3 · +0 | Co-op, Adventure, Platformer, Match 3 |
| 10 | Might & Magic: Clash of Heroes - Definitive Edition | Jul 20, 2023 | $8.99 | 455 | 80% | 19 | 0 · +0 | Strategy, RPG, Puzzle, Turn-Based Strategy |
| 11 | Gems of War - Puzzle RPG | Nov 20, 2014 | 免费 | 4,897 | 75% | 601 | ▼6 · +0 | Free to Play, Match 3, Puzzle, Card Game |
| 12 | Puzzle Quest: Immortal Edition | Sep 18, 2025 | $11.99 | 544 | 77% | 17 | ▲2 · +0 | Casual, Action, Puzzle, Match 3 |
| 13 | MARVEL Puzzle Quest | Dec 5, 2013 | 免费 | 2,742 | 62% | 247 | ▼4 · +0 | Puzzle, Match 3, Free to Play, Superhero |
| 14 | The Legend of Bum-Bo | Nov 12, 2019 | $14.99 | 3,599 | 78% | 7 | — | Roguelite, Indie, Strategy, Adventure |
| 15 | Bejeweled® 3 | Dec 7, 2010 | $0.99 | 4,067 | 95% | 327 | ▼4 · +1 | Puzzle, Casual, Match 3, Singleplayer |

## Cozy / 放松

Valve 标签 Top Sellers 前 15 名；该标签全量 8,993 款。
对比 2026-12-19：新进 6，掉榜 6。

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Dressmaker | Sep 21, 2026 | $11.99 | 24,357 | 99% | 11,340 | 0 · +86 | Crafting, Design & Illustration, Cozy, Job Simulator |
| 2 | Abyssal Lapidary | Dec 9, 2026 | $15.83 | 1,359 | 87% | 8,518 | 0 · +89 | Job Simulator, Lovecraftian, Crafting, Shop Keeper |
| 3 | ReStory: Chill Electronics Repairs | Aug 6, 2026 | $14.99 | 8,799 | 95% | 1,494 | 0 · +18 | Job Simulator, Cozy, Management, Economy |
| 4 | Heartopia | Jan 16, 2026 | 免费 | 8,982 | 62% | 8,110 | — | Free to Play, Life Sim, Multiplayer, Cute |
| 5 | Ski-E-O! Ski Resort Tycoon | Nov 12, 2026 | $15.99 | 1,335 | 96% | 726 | — | Early Access, Management, Simulation, Building |
| 6 | TROLLHEIM: GNOMES | Dec 7, 2026 | $19.99 | 666 | 88% | 968 | ▼1 · +28 | Early Access, Exploration, Sandbox, PvE |
| 7 | Paralives | May 25, 2026 | $31.99 | 15,616 | 90% | 634 | ▲1 · +6 | Life Sim, Character Customization, Simulation, Building |
| 8 | Sandcastle | Dec 15, 2026 | $6.99 | 590 | 95% | 629 | ▼4 · +88 | Sandbox, Casual, Relaxing, Simulation |
| 9 | Palia | Mar 25, 2024 | 免费 | 28,177 | 88% | 3,005 | ▲4 · +8 | Free to Play, Multiplayer, Life Sim, Cozy |
| 10 | Hello Kitty Island Adventure | Jan 30, 2025 | $19.99 | 6,625 | 93% | 812 | ▼4 · +7 | Cozy, Open World, Cute, Adventure |
| 11 | Lightyear Frontier | Nov 4, 2026 | $23.99 | 3,273 | 83% | 601 | — | Farming Sim, Open World Survival Craft, Automation, Base Building |
| 12 | Tiny Bookshop | Aug 7, 2025 | $11.99 | 5,343 | 96% | 438 | — | Cozy, Management, Life Sim, Relaxing |
| 13 | Dice Hoarder | Nov 13, 2026 | $4.79 | 2,550 | 97% | 1,213 | ▼3 · +22 | Casual, Organizing, Relaxing, Collectathon |
| 14 | Tiny Glade | Sep 23, 2024 | $10.49 | 14,247 | 97% | 191 | — | Building, Relaxing, Design & Illustration, Sandbox |
| 15 | Brick by Brick: Tidy Up the Small Town! | Oct 15, 2026 | $4.95 | 1,056 | 88% | 1,829 | — | Casual, Simulation, Incremental, Organizing |

## 模拟经营 / Management

Valve 标签 Top Sellers 前 11 名；该标签全量 15,985 款。
对比 2026-12-19：新进 1，掉榜 5。
已排除 4 款标签噪声，原始快照未删除：Stellaris（标签：Grand Strategy）；NBA 2K27（标签：Sports）；Against the Storm（标签：Grand Strategy）；Football Manager 27（标签：Sports）

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Dressmaker | Sep 21, 2026 | $11.99 | 24,357 | 99% | 11,340 | ▲1 · +86 | Crafting, Design & Illustration, Cozy, Job Simulator |
| 2 | American Truck Simulator | Feb 2, 2016 | $4.99 | 96,789 | 97% | 6,516 | ▲2 · +24 | Automobile Sim, Driving, Open World, Simulation |
| 3 | Schedule I | Mar 24, 2025 | $11.99 | 206,752 | 97% | 8,883 | ▲2 · +74 | Simulation, Crime, Co-op, Management |
| 5 | Cities: Skylines II | Oct 24, 2023 | $34.99 | 35,656 | 58% | 10,076 | ▲8 · +33 | City Builder, Simulation, Building, Sandbox |
| 7 | Probably Stolen - Cyberpunk Shopkeeper Sim | Oct 28, 2026 | $17.99 | 10,343 | 97% | 37,268 | 0 · +41 | Shop Keeper, Simulation, Trading, Cyberpunk |
| 8 | RimWorld | Oct 17, 2018 | $27.99 | 121,457 | 97% | 27,098 | ▼2 · +26 | Colony Sim, Base Building, Survival, Strategy |
| 10 | Jurassic World Evolution 3 | Oct 21, 2025 | $29.99 | 8,144 | 93% | 1,648 | ▲1 · +10 | Simulation, Dinosaurs, Strategy, Sandbox |
| 11 | MechWarrior 5: Mercenaries | May 26, 2021 | $7.49 | 11,555 | 85% | 1,529 | ▼1 · +3 | Mechs, Simulation, FPS, Action |
| 12 | ReStory: Chill Electronics Repairs | Aug 6, 2026 | $14.99 | 8,799 | 95% | 1,494 | 0 · +18 | Job Simulator, Cozy, Management, Economy |
| 14 | IdleOn - The Incremental MMO | Nov 6, 2025 | 免费 | 22,250 | 75% | 9,507 | ▼13 · +7 | Idler, Free to Play, Incremental, MMORPG |
| 15 | Age of Empires IV: Anniversary Edition | Oct 28, 2021 | $13.99 | 29,529 | 86% | 9,531 | — | Strategy, RTS, Base Building, War |

## 二合 / Merge（人工种子）

人工种子 8 款；Steam 没有稳定的二合标签，不能代表全市场。
对比 2026-12-19：新进 0，掉榜 0。

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Merge & Blade | Feb 27, 2023 | $9.99 | 122 | 76% | 0 | 0 · +0 | Strategy, Puzzle, Match 3, 2D |
| 2 | Suika Game | Jul 26, 2026 | $2.99 | 177 | 90% | 36 | 0 · +1 | Casual, Party Game, Puzzle, Falling Blocks |
| 3 | Merge Maestro | Jun 19, 2025 | $2.39 | 388 | 93% | 3 | 0 · +0 | Roguelike Deckbuilder, Roguelike, Arcade, Strategy |
| 4 | ‎My Suika – Kyo’s Fruit Merge | Nov 29, 2023 | $0.99 | 1,748 | 92% | 5 | 0 · +0 | Casual, Simulation, Strategy, Puzzle |
| 5 | Merge Donut | Aug 7, 2024 | 免费 | 50 | 50% | 0 | 0 · +0 | Simulation, Incremental, Hidden Object, 2D |
| 6 | Merge Castle: Mansion Puzzles | Dec 9, 2025 | 免费 | 16 | 62% | 16 | 0 · +0 | Casual, Adventure, Puzzle, Exploration |
| 7 | Fortress Merge | Sep 4, 2026 | 免费 | 43 | 51% | 1 | 0 · +0 | Roguelite, Tower Defense, Auto Battler, Strategy |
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
