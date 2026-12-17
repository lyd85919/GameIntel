# Steam 休闲 / 三消 / 二合 / 模拟经营 — 本地分析包

- 生成：2026-12-17T07:16:31+00:00
- 快照日期：2026-12-17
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
| 三消 / Match 3 | Valve Top Sellers | 15 | 1,777 | 966 | 93% | 59 |
| Cozy / 放松 | Valve Top Sellers | 15 | 8,722 | 1,266 | 94% | 642 |
| 模拟经营 / Management | Valve Top Sellers | 12 | 15,786 | 17,179 | 96% | 3,684 |
| 二合 / Merge（人工种子） | 人工种子 | 8 | — | 85 | 83% | 1 |

## 三消 / Match 3

Valve 标签 Top Sellers 前 15 名；该标签全量 1,777 款。
对比 2026-12-16：新进 3，掉榜 3。

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Chuzzle 2 | Dec 12, 2026 | $9.74 | 106 | 98% | 54 | 0 · +13 | Match 3, Casual, Puzzle, Roguelite |
| 2 | sobosuba | Aug 14, 2026 | $3.99 | 950 | 98% | 203 | ▲2 · +3 | Falling Blocks, Physics, Match 3, Puzzle |
| 3 | Gems of War - Puzzle RPG | Nov 20, 2014 | 免费 | 4,896 | 75% | 520 | ▼1 · +0 | Free to Play, Match 3, Puzzle, Card Game |
| 4 | Dogpile | Dec 10, 2025 | $5.99 | 834 | 96% | 16 | ▼1 · +0 | Roguelike Deckbuilder, Physics, Card Game, Hand-drawn |
| 5 | Sherlock: Hidden Object & Match-3 Mystery | Jul 28, 2025 | 免费 | 364 | 66% | 100 | ▲3 · +0 | Casual, Puzzle, Hidden Object, Match 3 |
| 6 | MARVEL Puzzle Quest | Dec 5, 2013 | 免费 | 2,742 | 62% | 254 | ▲1 · +0 | Puzzle, Match 3, Free to Play, Superhero |
| 7 | Titanium Court | Apr 23, 2026 | $14.99 | 1,355 | 94% | 21 | ▼2 · +2 | Surreal, Funny, Match 3, Tower Defense |
| 8 | Chuzzle Deluxe | Aug 30, 2006 | $4.99 | 1,524 | 93% | 47 | ▲2 · +1 | Casual, Puzzle, Match 3, Cute |
| 9 | POPUCOM | Jun 1, 2025 | $12.99 | 362 | 93% | 33 | ▼3 · +0 | Co-op, Adventure, Platformer, Match 3 |
| 10 | Zuma Deluxe | Aug 30, 2006 | $4.99 | 2,863 | 95% | 592 | ▼1 · +3 | Match 3, Puzzle, Arcade, 2D |
| 11 | MergeCrafter | Aug 23, 2022 | 免费 | 983 | 71% | 59 | ▲1 · +0 | Idler, Free to Play, Crafting, Casual |
| 12 | Might & Magic: Clash of Heroes - Definitive Edition | Jul 20, 2023 | $17.99 | 455 | 80% | 14 | — | Strategy, RPG, Puzzle, Turn-Based Strategy |
| 13 | Bejeweled® 3 | Dec 7, 2010 | $4.99 | 4,064 | 95% | 291 | ▼2 · +0 | Puzzle, Casual, Match 3, Singleplayer |
| 14 | Shanhai Phantasm | Nov 24, 2026 | 免费 | 258 | 78% | 72 | — | Pixel Graphics, RPG, Match 3, Free to Play |
| 15 | Starlit Bottle | Dec 12, 2025 | 免费 | — | — | 0 | — | Casual, Point & Click, Match 3, 2D |

## Cozy / 放松

Valve 标签 Top Sellers 前 15 名；该标签全量 8,722 款。
对比 2026-12-16：新进 3，掉榜 3。

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Abyssal Lapidary | Dec 9, 2026 | $15.83 | 1,071 | 85% | 6,566 | 0 · +92 | Job Simulator, Lovecraftian, Crafting, Shop Keeper |
| 2 | Sandcastle | Dec 15, 2026 | $6.99 | 314 | 94% | 642 | 0 · +125 | Sandbox, Casual, Simulation, Relaxing |
| 3 | Dressmaker | Sep 21, 2026 | $14.99 | 24,130 | 99% | 7,004 | 0 · +63 | Crafting, Design & Illustration, Cozy, Job Simulator |
| 4 | TROLLHEIM: GNOMES | Dec 7, 2026 | $19.99 | 573 | 87% | 578 | — | Early Access, Exploration, Sandbox, PvE |
| 5 | SHRED A BILLION | Nov 24, 2026 | $6.99 | 3,568 | 96% | 691 | ▼1 · +40 | Incremental, Casual, Idler, Co-op |
| 6 | Quadrillion Carrots | Dec 3, 2026 | $5.09 | 1,180 | 88% | 2,363 | 0 · +54 | Incremental, Collectathon, First-Person, Cleaning |
| 7 | Palia | Mar 25, 2024 | 免费 | 28,157 | 88% | 2,300 | ▼2 · +7 | Free to Play, Multiplayer, Life Sim, Cozy |
| 8 | ReStory: Chill Electronics Repairs | Aug 6, 2026 | $19.99 | 8,763 | 96% | 535 | ▼1 · +2 | Job Simulator, Cozy, Management, Singleplayer |
| 9 | Drink the Ocean | Dec 11, 2026 | $6.29 | 199 | 73% | 806 | ▼1 · +15 | Incremental, Idler, Casual, Relaxing |
| 10 | The Serena Villa Files | Dec 14, 2026 | $17.99 | 561 | 96% | 173 | ▼1 · +60 | Sexual Content, Choose Your Own Adventure, Immersive Sim, Dating Sim |
| 11 | Can 'Em All | Oct 30, 2026 | $6.99 | 3,487 | 97% | 517 | ▲1 · +13 | Incremental, Simulation, Action, Strategy |
| 12 | Brick by Brick: Tidy Up the Small Town! | Oct 15, 2026 | $7.99 | 1,026 | 88% | 899 | — | Casual, Simulation, Incremental, Online Co-Op |
| 13 | Ski-E-O! Ski Resort Tycoon | Nov 12, 2026 | $19.99 | 1,266 | 97% | 405 | ▼3 · +23 | Early Access, Management, Simulation, Building |
| 14 | Dice Hoarder | Nov 13, 2026 | $5.99 | 2,494 | 97% | 606 | 0 · +22 | Casual, Organizing, Relaxing, Collectathon |
| 15 | REKA | Oct 26, 2026 | $12.99 | 2,674 | 86% | 217 | — | Building, Character Customization, Indie, Exploration |

## 模拟经营 / Management

Valve 标签 Top Sellers 前 12 名；该标签全量 15,786 款。
对比 2026-12-16：新进 1，掉榜 4。
已排除 3 款标签噪声，原始快照未删除：NBA 2K27（标签：Sports）；Umamusume: Pretty Derby（标签：Sports）；Crusader Kings III（标签：Grand Strategy）

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2 | American Truck Simulator | Feb 2, 2016 | $19.99 | 96,733 | 97% | 4,006 | ▼1 · +16 | Automobile Sim, Driving, Open World, Transportation |
| 3 | Jurassic World Evolution 3 | Oct 21, 2025 | $29.99 | 8,110 | 93% | 1,093 | ▲1 · +9 | Simulation, Dinosaurs, Strategy, Sandbox |
| 5 | Dressmaker | Sep 21, 2026 | $14.99 | 24,128 | 99% | 6,770 | 0 · +61 | Crafting, Design & Illustration, Cozy, Job Simulator |
| 6 | Probably Stolen - Cyberpunk Shopkeeper Sim | Oct 28, 2026 | $17.99 | 10,230 | 98% | 27,851 | ▲1 · +29 | Shop Keeper, Simulation, Trading, Cyberpunk |
| 7 | Schedule I | Mar 24, 2025 | $19.99 | 206,585 | 97% | 4,715 | ▲1 · +30 | Simulation, Crime, Co-op, Management |
| 8 | Planet Zoo 2 | Oct 13, 2026 | $39.99 | 4,742 | 68% | 1,741 | ▲2 · +8 | Simulation, Strategy, Sandbox, Zoo |
| 9 | Citystate Metropolis | Dec 10, 2026 | $24.99 | 1,062 | 86% | 637 | 0 · +71 | Simulation, City Builder, Building, Sandbox |
| 10 | RimWorld | Oct 17, 2018 | $34.99 | 121,399 | 97% | 18,648 | ▲4 · +17 | Colony Sim, Base Building, Survival, Strategy |
| 11 | Factorio | Aug 14, 2020 | $35.00 | 119,589 | 98% | 8,195 | — | Automation, Base Building, Resource Management, Sandbox |
| 12 | Zombies Aren't Real | Nov 13, 2026 | $9.99 | 3,721 | 95% | 979 | 0 · +17 | Strategy, Tower Defense, Zombies, Outbreak Sim |
| 13 | Frostpunk 2 | Sep 20, 2024 | $20.24 | 9,964 | 77% | 1,465 | 0 · +7 | City Builder, Strategy, Survival, Resource Management |
| 14 | Barotrauma | Mar 13, 2023 | $34.99 | 29,547 | 95% | 3,362 | ▼8 · +8 | Co-op, Multiplayer, Survival, Submarine |

## 二合 / Merge（人工种子）

人工种子 8 款；Steam 没有稳定的二合标签，不能代表全市场。
对比 2026-12-16：新进 0，掉榜 0。

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Merge & Blade | Feb 27, 2023 | $9.99 | 122 | 76% | 0 | 0 · +0 | Strategy, Puzzle, Match 3, 2D |
| 2 | Suika Game | Jul 26, 2026 | $2.99 | 176 | 90% | 22 | 0 · +1 | Casual, Party Game, Puzzle, Falling Blocks |
| 3 | Merge Maestro | Jun 19, 2025 | $2.39 | 388 | 93% | 1 | 0 · +0 | Roguelike Deckbuilder, Roguelike, Arcade, Strategy |
| 4 | ‎My Suika – Kyo’s Fruit Merge | Nov 29, 2023 | $0.99 | 1,748 | 92% | 6 | 0 · +0 | Casual, Simulation, Strategy, Puzzle |
| 5 | Merge Donut | Aug 7, 2024 | 免费 | 49 | 48% | 1 | 0 · +0 | Simulation, Incremental, Hidden Object, 2D |
| 6 | Merge Castle: Mansion Puzzles | Dec 9, 2025 | 免费 | 16 | 62% | 2 | 0 · +0 | Casual, Adventure, Puzzle, Exploration |
| 7 | Fortress Merge | Sep 4, 2026 | 免费 | 42 | 50% | 4 | 0 · +2 | Roguelite, Tower Defense, Auto Battler, Strategy |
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
