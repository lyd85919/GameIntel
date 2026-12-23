# Steam 休闲 / 三消 / 二合 / 模拟经营 — 本地分析包

- 生成：2026-12-23T07:13:57+00:00
- 快照日期：2026-12-23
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
| 三消 / Match 3 | Valve Top Sellers | 14 | 1,787 | 924 | 93% | 41 |
| Cozy / 放松 | Valve Top Sellers | 15 | 9,117 | 3,832 | 95% | 745 |
| 模拟经营 / Management | Valve Top Sellers | 11 | 16,117 | 35,694 | 97% | 6,651 |
| 二合 / Merge（人工种子） | 人工种子 | 8 | — | 86 | 83% | 2 |

## 三消 / Match 3

Valve 标签 Top Sellers 前 14 名；该标签全量 1,787 款。
对比 2026-12-22：新进 1，掉榜 2。

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Titanium Court | Apr 23, 2026 | $9.89 | 1,368 | 94% | 31 | ▲1 · +2 | Surreal, Funny, Match 3, Tower Defense |
| 2 | sobosuba | Aug 14, 2026 | $3.99 | 967 | 98% | 214 | ▲1 · +5 | Falling Blocks, Physics, Match 3, Puzzle |
| 3 | Gems of War - Puzzle RPG | Nov 20, 2014 | 免费 | 4,897 | 75% | 590 | ▼2 · +0 | Free to Play, Match 3, Puzzle, Card Game |
| 4 | Lumines Arise | Nov 11, 2025 | $27.99 | 881 | 93% | 12 | 0 · +1 | Puzzle, Falling Blocks, Emotional, Singleplayer |
| 5 | Chuzzle 2 | Dec 12, 2026 | $14.99 | 135 | 100% | 29 | 0 · +2 | Match 3, Casual, Puzzle, Roguelite |
| 6 | MARVEL Puzzle Quest | Dec 5, 2013 | 免费 | 2,741 | 62% | 227 | 0 · -1 | Puzzle, Match 3, Free to Play, Superhero |
| 7 | POPUCOM | Jun 1, 2025 | $12.99 | 366 | 93% | 30 | ▲4 · +1 | Co-op, Adventure, Platformer, Match 3 |
| 8 | Dogpile | Dec 10, 2025 | $5.99 | 836 | 96% | 22 | ▲1 · +1 | Roguelike Deckbuilder, Physics, Card Game, Hand-drawn |
| 9 | Zuma Deluxe | Aug 30, 2006 | $0.99 | 2,881 | 95% | 638 | ▼1 · +0 | Match 3, Puzzle, Arcade, 2D |
| 10 | Bejeweled® 3 | Dec 7, 2010 | $0.99 | 4,068 | 95% | 309 | 0 · +0 | Puzzle, Casual, Match 3, Singleplayer |
| 11 | Gunspell 2 – Match 3 Puzzle RPG | Dec 11, 2020 | 免费 | 164 | 59% | 10 | ▲4 · +0 | Casual, RPG, Match 3, PvP |
| 12 | Sherlock: Hidden Object & Match-3 Mystery | Jul 28, 2025 | 免费 | 367 | 66% | 92 | ▼5 · +1 | Casual, Puzzle, Hidden Object, Match 3 |
| 13 | Chuzzle Deluxe | Aug 30, 2006 | $0.99 | 1,531 | 93% | 52 | 0 · +0 | Casual, Puzzle, Match 3, Cute |
| 14 | Puzzle Quest: Immortal Edition | Sep 18, 2025 | $11.99 | 544 | 77% | 16 | — | Casual, Action, Puzzle, Match 3 |

## Cozy / 放松

Valve 标签 Top Sellers 前 15 名；该标签全量 9,117 款。
对比 2026-12-22：新进 3，掉榜 3。

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Dressmaker | Sep 21, 2026 | $11.99 | 24,611 | 99% | 8,059 | 0 · +81 | Crafting, Design & Illustration, Cozy, Job Simulator |
| 2 | Abyssal Lapidary | Dec 9, 2026 | $15.83 | 1,609 | 87% | 5,140 | 0 · +82 | Job Simulator, Lovecraftian, Crafting, Shop Keeper |
| 3 | ReStory: Chill Electronics Repairs | Aug 6, 2026 | $14.99 | 8,874 | 96% | 1,170 | 0 · +22 | Job Simulator, Cozy, Management, Singleplayer |
| 4 | Brick by Brick: Tidy Up the Small Town! | Oct 15, 2026 | $4.95 | 1,102 | 87% | 1,916 | ▲1 · +5 | Casual, Simulation, Incremental, Organizing |
| 5 | Sandcastle | Dec 15, 2026 | $6.99 | 741 | 95% | 350 | ▼1 · +37 | Sandbox, Casual, Relaxing, Simulation |
| 6 | Paralives | May 25, 2026 | $31.99 | 15,628 | 90% | 433 | ▲2 · +5 | Life Sim, Character Customization, Simulation, Building |
| 7 | Hello Kitty Island Adventure | Jan 30, 2025 | $19.99 | 6,633 | 93% | 700 | ▼1 · +2 | Cozy, Open World, Cute, Adventure |
| 8 | Palia | Mar 25, 2024 | 免费 | 28,200 | 88% | 2,220 | ▲1 · +8 | Free to Play, Multiplayer, Life Sim, Cozy |
| 9 | TROLLHEIM: GNOMES | Dec 7, 2026 | $24.99 | 734 | 87% | 585 | ▼2 · +23 | Early Access, Exploration, Sandbox, PvE |
| 10 | Dice Hoarder | Nov 13, 2026 | $4.79 | 2,626 | 97% | 852 | ▲1 · +17 | Casual, Organizing, Relaxing, Collectathon |
| 11 | PowerWash Simulator | Jul 14, 2022 | $9.99 | 38,713 | 97% | 777 | ▼1 · +3 | Casual, Cleaning, Relaxing, Simulation |
| 12 | SHRED A BILLION | Nov 24, 2026 | $6.99 | 3,832 | 95% | 554 | — | Incremental, Casual, Idler, Co-op |
| 13 | Can 'Em All | Oct 30, 2026 | $5.59 | 3,689 | 97% | 745 | ▼1 · +32 | Incremental, Simulation, Action, Strategy |
| 14 | Ski-E-O! Ski Resort Tycoon | Nov 12, 2026 | $15.99 | 1,411 | 96% | 536 | — | Early Access, Management, Simulation, Building |
| 15 | Tiny Glade | Sep 23, 2024 | $10.49 | 14,262 | 97% | 187 | — | Building, Relaxing, Design & Illustration, Sandbox |

## 模拟经营 / Management

Valve 标签 Top Sellers 前 11 名；该标签全量 16,117 款。
对比 2026-12-22：新进 2，掉榜 6。
已排除 4 款标签噪声，原始快照未删除：NBA 2K27（标签：Sports）；Stellaris（标签：Grand Strategy）；Crusader Kings III（标签：Grand Strategy）；Umamusume: Pretty Derby（标签：Sports）

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Dressmaker | Sep 21, 2026 | $11.99 | 24,609 | 99% | 8,059 | 0 · +79 | Crafting, Design & Illustration, Cozy, Job Simulator |
| 3 | RimWorld | Oct 17, 2018 | $27.99 | 121,552 | 97% | 21,204 | ▲1 · +31 | Colony Sim, Base Building, Survival, Strategy |
| 4 | Schedule I | Mar 25, 2025 | $11.99 | 206,941 | 97% | 7,889 | ▼1 · +48 | Simulation, Crime, Co-op, Management |
| 5 | American Truck Simulator | Feb 2, 2016 | $4.99 | 96,858 | 97% | 4,687 | 0 · +23 | Automobile Sim, Driving, Open World, Simulation |
| 7 | Probably Stolen - Cyberpunk Shopkeeper Sim | Oct 28, 2026 | $17.99 | 10,483 | 97% | 26,181 | 0 · +34 | Shop Keeper, Simulation, Trading, Cyberpunk |
| 8 | Cities: Skylines II | Oct 24, 2023 | $34.99 | 35,694 | 58% | 6,651 | ▲5 · +13 | City Builder, Simulation, Building, Sandbox |
| 9 | Jurassic World Evolution 3 | Oct 21, 2025 | $29.99 | 8,175 | 93% | 1,110 | ▼1 · +13 | Simulation, Dinosaurs, Strategy, Sandbox |
| 10 | ReStory: Chill Electronics Repairs | Aug 6, 2026 | $14.99 | 8,874 | 96% | 1,170 | ▲1 · +22 | Job Simulator, Cozy, Management, Singleplayer |
| 11 | Planet Zoo 2 | Oct 13, 2026 | $39.99 | 4,802 | 68% | 1,895 | ▲1 · +12 | Simulation, Strategy, Sandbox, Casual |
| 14 | Slime Rancher | Aug 1, 2017 | $1.99 | 66,434 | 98% | 4,651 | — | Cute, Exploration, Adventure, Singleplayer |
| 15 | Factorio | Aug 14, 2020 | $35.00 | 119,701 | 98% | 8,946 | — | Automation, Base Building, Resource Management, Sandbox |

## 二合 / Merge（人工种子）

人工种子 8 款；Steam 没有稳定的二合标签，不能代表全市场。
对比 2026-12-22：新进 0，掉榜 0。

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Merge & Blade | Feb 27, 2023 | $9.99 | 122 | 76% | 0 | 0 · +0 | Strategy, Puzzle, Match 3, 2D |
| 2 | Suika Game | Jul 26, 2026 | $2.99 | 177 | 90% | 32 | 0 · +0 | Casual, Party Game, Puzzle, Falling Blocks |
| 3 | Merge Maestro | Jun 19, 2025 | $2.39 | 388 | 93% | 2 | 0 · +0 | Roguelike Deckbuilder, Roguelike, Arcade, Strategy |
| 4 | ‎My Suika – Kyo’s Fruit Merge | Nov 29, 2023 | $0.99 | 1,748 | 92% | 5 | 0 · +0 | Casual, Simulation, Strategy, Puzzle |
| 5 | Merge Donut | Aug 7, 2024 | 免费 | 50 | 50% | 0 | 0 · +0 | Simulation, Incremental, Hidden Object, 2D |
| 6 | Merge Castle: Mansion Puzzles | Dec 9, 2025 | 免费 | 16 | 62% | 3 | 0 · +0 | Casual, Adventure, Puzzle, Exploration |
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
