# Steam 休闲 / 三消 / 二合 / 模拟经营 — 本地分析包

- 生成：2026-12-31T07:57:35+00:00
- 快照日期：2026-12-31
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
| 三消 / Match 3 | Valve Top Sellers | 14 | 1,794 | 939 | 93% | 46 |
| Cozy / 放松 | Valve Top Sellers | 15 | 9,490 | 6,671 | 93% | 1,124 |
| 模拟经营 / Management | Valve Top Sellers | 11 | 16,460 | 35,793 | 97% | 7,909 |
| 二合 / Merge（人工种子） | 人工种子 | 8 | — | 87 | 82% | 2 |

## 三消 / Match 3

Valve 标签 Top Sellers 前 14 名；该标签全量 1,794 款。
对比 2026-12-30：新进 2，掉榜 2。

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Titanium Court | Apr 23, 2026 | $9.89 | 1,389 | 94% | 34 | 0 · +5 | Surreal, Funny, Match 3, Tower Defense |
| 2 | Gems of War - Puzzle RPG | Nov 20, 2014 | 免费 | 4,898 | 75% | 730 | 0 · +0 | Free to Play, Match 3, Puzzle, Card Game |
| 3 | sobosuba | Aug 14, 2026 | $3.99 | 995 | 97% | 217 | 0 · +1 | Falling Blocks, Physics, Match 3, Puzzle |
| 4 | POPUCOM | Jun 1, 2025 | $12.99 | 373 | 93% | 43 | ▲2 · +1 | Co-op, Adventure, Platformer, Match 3 |
| 5 | MARVEL Puzzle Quest | Dec 5, 2013 | 免费 | 2,741 | 62% | 152 | 0 · +0 | Puzzle, Match 3, Free to Play, Superhero |
| 6 | Lumines Arise | Nov 11, 2025 | $27.99 | 884 | 93% | 11 | ▼2 · +0 | Puzzle, Falling Blocks, Emotional, Singleplayer |
| 7 | Shanhai Phantasm | Nov 24, 2026 | 免费 | 287 | 80% | 61 | — | Pixel Graphics, RPG, Match 3, Free to Play |
| 8 | Starlit Bottle | Dec 12, 2025 | 免费 | 10 | 40% | 0 | — | Casual, Point & Click, Match 3, 2D |
| 9 | Zuma Deluxe | Aug 30, 2006 | $0.99 | 2,893 | 95% | 664 | ▼1 · +1 | Match 3, Puzzle, Arcade, 2D |
| 10 | Chuzzle 2 | Dec 12, 2026 | $14.99 | 143 | 100% | 26 | ▼3 · +2 | Match 3, Casual, Puzzle, Roguelite |
| 11 | Bejeweled® 3 | Dec 7, 2010 | $0.99 | 4,079 | 95% | 295 | 0 · +0 | Puzzle, Casual, Match 3, Singleplayer |
| 12 | Might & Magic: Clash of Heroes - Definitive Edition | Jul 20, 2023 | $8.99 | 458 | 80% | 26 | ▲2 · +0 | Strategy, RPG, Puzzle, Turn-Based Strategy |
| 13 | Chuzzle Deluxe | Aug 30, 2006 | $0.99 | 1,539 | 93% | 50 | ▼1 · +0 | Casual, Puzzle, Match 3, Cute |
| 14 | Puzzle Quest: Immortal Edition | Sep 18, 2025 | $11.99 | 546 | 77% | 16 | ▼1 · +0 | Casual, Action, Puzzle, Match 3 |

## Cozy / 放松

Valve 标签 Top Sellers 前 15 名；该标签全量 9,490 款。
对比 2026-12-30：新进 3，掉榜 3。

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Dressmaker | Sep 21, 2026 | $11.99 | 25,369 | 99% | 7,966 | 0 · +85 | Crafting, Design & Illustration, Cozy, Job Simulator |
| 2 | Abyssal Lapidary | Dec 9, 2026 | $17.99 | 1,148 | 92% | 3,750 | 0 · +39 | Job Simulator, Lovecraftian, Crafting, Shop Keeper |
| 3 | ReStory: Chill Electronics Repairs | Aug 6, 2026 | $14.99 | 9,114 | 95% | 1,376 | 0 · +33 | Job Simulator, Cozy, Management, Singleplayer |
| 4 | Stuck On Me | Dec 10, 2026 | $4.99 | 213 | 88% | 1,124 | — | Party Game, Social Deduction, Multiplayer, Funny |
| 5 | Brick by Brick: Tidy Up the Small Town! | Oct 15, 2026 | $4.95 | 1,217 | 86% | 2,051 | ▼1 · +14 | Casual, Simulation, Incremental, Online Co-Op |
| 6 | Ski-E-O! Ski Resort Tycoon | Nov 12, 2026 | $15.99 | 1,592 | 96% | 719 | 0 · +23 | Early Access, Management, Simulation, Building |
| 7 | Quadrillion Carrots | Dec 3, 2026 | $5.99 | 1,661 | 90% | 1,404 | ▲5 · +30 | Incremental, Collectathon, Cleaning, First-Person |
| 8 | SHRED A BILLION | Nov 24, 2026 | $6.99 | 4,162 | 96% | 630 | 0 · +44 | Incremental, Casual, Idler, Co-op |
| 9 | Hello Kitty Island Adventure | Jan 30, 2025 | $19.99 | 6,671 | 93% | 855 | ▼4 · +8 | Cozy, Open World, Cute, Adventure |
| 10 | Can 'Em All | Oct 30, 2026 | $5.59 | 3,956 | 97% | 822 | 0 · +39 | Incremental, Simulation, Action, Strategy |
| 11 | Paralives | May 25, 2026 | $31.99 | 15,685 | 90% | 448 | ▼4 · +6 | Life Sim, Character Customization, Simulation, Building |
| 12 | PowerWash Simulator | Jul 14, 2022 | $9.99 | 38,738 | 97% | 842 | ▼1 · +4 | Casual, Cleaning, Relaxing, Simulation |
| 13 | Palia | Mar 25, 2024 | 免费 | 28,245 | 88% | 2,044 | ▼4 · +10 | Free to Play, Multiplayer, Life Sim, Cozy |
| 14 | Heartopia | Jan 16, 2026 | 免费 | 9,004 | 62% | 5,607 | — | Free to Play, Life Sim, Multiplayer, Cute |
| 15 | Tiny Glade | Sep 23, 2024 | $10.49 | 14,301 | 97% | 195 | — | Building, Relaxing, Design & Illustration, Sandbox |

## 模拟经营 / Management

Valve 标签 Top Sellers 前 11 名；该标签全量 16,460 款。
对比 2026-12-30：新进 3，掉榜 7。
已排除 4 款标签噪声，原始快照未删除：NBA 2K27（标签：Sports）；Football Manager 27（标签：Sports）；Stellaris（标签：Grand Strategy）；Crusader Kings III（标签：Grand Strategy）

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2 | Euro Truck Simulator 2 | Oct 12, 2012 | $4.99 | 149,617 | 97% | 17,781 | — | Driving, Transportation, Simulation, Open World |
| 3 | RimWorld | Oct 17, 2018 | $27.99 | 121,777 | 97% | 25,790 | ▼1 · +24 | Colony Sim, Base Building, Survival, Strategy |
| 5 | Schedule I | Mar 24, 2025 | $11.99 | 207,928 | 97% | 10,644 | ▼2 · +114 | Simulation, Crime, Co-op, Management |
| 6 | Probably Stolen - Cyberpunk Shopkeeper Sim | Oct 28, 2026 | $17.99 | 10,989 | 97% | 26,216 | ▲1 · +57 | Shop Keeper, Simulation, Trading, Cyberpunk |
| 7 | Dressmaker | Sep 21, 2026 | $11.99 | 25,366 | 99% | 7,966 | ▼3 · +85 | Crafting, Design & Illustration, Cozy, Job Simulator |
| 8 | American Truck Simulator | Feb 2, 2016 | $4.99 | 97,035 | 97% | 5,067 | ▼3 · +22 | Automobile Sim, Driving, Open World, Simulation |
| 10 | Cities: Skylines II | Oct 24, 2023 | $34.99 | 35,793 | 58% | 7,739 | ▲2 · +12 | City Builder, Simulation, Building, Sandbox |
| 11 | DAVE THE DIVER | Jun 28, 2023 | $9.99 | 52,357 | 96% | 7,128 | — | Pixel Graphics, Management, Casual, Adventure |
| 12 | Jurassic World Evolution 3 | Oct 21, 2025 | $29.99 | 8,274 | 93% | 1,306 | ▼3 · +21 | Simulation, Dinosaurs, Strategy, Sandbox |
| 13 | Planet Zoo 2 | Oct 13, 2026 | $39.99 | 4,905 | 68% | 2,219 | ▼5 · +15 | Simulation, Strategy, Sandbox, City Builder |
| 15 | Age of Empires IV: Anniversary Edition | Oct 28, 2021 | $13.99 | 29,642 | 86% | 7,909 | — | Strategy, RTS, Base Building, War |

## 二合 / Merge（人工种子）

人工种子 8 款；Steam 没有稳定的二合标签，不能代表全市场。
对比 2026-12-30：新进 0，掉榜 0。

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Merge & Blade | Feb 27, 2023 | $9.99 | 122 | 76% | 0 | 0 · +0 | Strategy, Puzzle, Match 3, 2D |
| 2 | Suika Game | Jul 26, 2026 | $2.99 | 182 | 89% | 39 | 0 · +2 | Casual, Party Game, Puzzle, Falling Blocks |
| 3 | Merge Maestro | Jun 19, 2025 | $2.39 | 388 | 93% | 0 | 0 · +0 | Roguelike Deckbuilder, Roguelike, Arcade, Strategy |
| 4 | ‎My Suika – Kyo’s Fruit Merge | Nov 29, 2023 | $0.99 | 1,749 | 92% | 6 | 0 · +1 | Casual, Simulation, Strategy, Puzzle |
| 5 | Merge Donut | Aug 7, 2024 | 免费 | 52 | 50% | 2 | 0 · +0 | Casual, Idler, Incremental, Cozy |
| 6 | Merge Castle: Mansion Puzzles | Dec 9, 2025 | 免费 | 16 | 62% | 7 | 0 · +0 | Casual, Adventure, Puzzle, Exploration |
| 7 | Fortress Merge | Sep 4, 2026 | 免费 | 43 | 51% | 3 | 0 · +0 | Roguelite, Tower Defense, Auto Battler, Strategy |
| 8 | Merge Together : Multiplayer Suika Game | Nov 8, 2024 | $0.99 | 28 | 92% | 0 | 0 · +0 | Racing, PvE, Incremental, Puzzle |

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
