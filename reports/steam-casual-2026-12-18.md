# Steam 休闲 / 三消 / 二合 / 模拟经营 — 本地分析包

- 生成：2026-12-18T06:33:08+00:00
- 快照日期：2026-12-18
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
| 三消 / Match 3 | Valve Top Sellers | 14 | 1,778 | 914 | 93% | 60 |
| Cozy / 放松 | Valve Top Sellers | 15 | 8,811 | 2,676 | 93% | 677 |
| 模拟经营 / Management | Valve Top Sellers | 11 | 15,858 | 11,546 | 96% | 4,580 |
| 二合 / Merge（人工种子） | 人工种子 | 8 | — | 86 | 83% | 1 |

## 三消 / Match 3

Valve 标签 Top Sellers 前 14 名；该标签全量 1,778 款。
对比 2026-12-17：新进 2，掉榜 3。
已排除 1 款标签噪声，原始快照未删除：Spirit Swap: Lofi Beats to Match-3 To（标签：Visual Novel）

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Chuzzle 2 | Dec 12, 2026 | $9.74 | 115 | 100% | 67 | 0 · +9 | Match 3, Casual, Puzzle, Roguelite |
| 2 | Titanium Court | Apr 23, 2026 | $9.89 | 1,357 | 94% | 14 | ▲5 · +2 | Surreal, Funny, Match 3, Tower Defense |
| 3 | Lumines Arise | Nov 11, 2025 | $27.99 | 878 | 93% | 10 | — | Puzzle, Falling Blocks, Emotional, Singleplayer |
| 4 | sobosuba | Aug 14, 2026 | $3.99 | 951 | 98% | 243 | ▼2 · +1 | Falling Blocks, Physics, Match 3, Puzzle |
| 5 | POPUCOM | Jun 1, 2025 | $12.99 | 363 | 93% | 22 | ▲4 · +1 | Co-op, Adventure, Platformer, Match 3 |
| 6 | MARVEL Puzzle Quest | Dec 5, 2013 | 免费 | 2,742 | 62% | 213 | 0 · +0 | Puzzle, Match 3, Free to Play, Superhero |
| 7 | Gems of War - Puzzle RPG | Nov 20, 2014 | 免费 | 4,897 | 75% | 545 | ▼4 · +1 | Free to Play, Match 3, Puzzle, Card Game |
| 8 | Sherlock: Hidden Object & Match-3 Mystery | Jul 28, 2025 | 免费 | 364 | 66% | 98 | ▼3 · +0 | Casual, Puzzle, Hidden Object, Match 3 |
| 9 | Zuma Deluxe | Aug 30, 2006 | $0.99 | 2,866 | 95% | 582 | ▲1 · +3 | Match 3, Puzzle, Arcade, 2D |
| 10 | Bejeweled® 3 | Dec 7, 2010 | $0.99 | 4,066 | 95% | 288 | ▲3 · +2 | Puzzle, Casual, Match 3, Singleplayer |
| 11 | Chuzzle Deluxe | Aug 30, 2006 | $0.99 | 1,525 | 93% | 53 | ▼3 · +1 | Casual, Puzzle, Match 3, Cute |
| 13 | Dogpile | Dec 10, 2025 | $5.99 | 834 | 96% | 24 | ▼9 · +0 | Roguelike Deckbuilder, Physics, Card Game, Hand-drawn |
| 14 | Puzzle Quest: Immortal Edition | Sep 18, 2025 | $11.99 | 544 | 77% | 10 | — | Casual, Action, Puzzle, Match 3 |
| 15 | Might & Magic: Clash of Heroes - Definitive Edition | Jul 20, 2023 | $8.99 | 455 | 80% | 10 | ▼3 · +0 | Strategy, RPG, Puzzle, Turn-Based Strategy |

## Cozy / 放松

Valve 标签 Top Sellers 前 15 名；该标签全量 8,811 款。
对比 2026-12-17：新进 7，掉榜 7。

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Abyssal Lapidary | Dec 9, 2026 | $15.83 | 1,162 | 86% | 6,670 | 0 · +91 | Job Simulator, Lovecraftian, Crafting, Shop Keeper |
| 2 | Dressmaker | Sep 21, 2026 | $11.99 | 24,193 | 99% | 8,553 | ▲1 · +63 | Crafting, Design & Illustration, Cozy, Job Simulator |
| 3 | ReStory: Chill Electronics Repairs | Aug 6, 2026 | $14.99 | 8,770 | 96% | 841 | ▲5 · +7 | Job Simulator, Cozy, Management, Singleplayer |
| 4 | Sandcastle | Dec 15, 2026 | $6.99 | 422 | 94% | 605 | ▼2 · +108 | Sandbox, Casual, Simulation, Relaxing |
| 5 | Hello Kitty Island Adventure | Jan 30, 2025 | $19.99 | 6,615 | 93% | 606 | — | Cozy, Open World, Cute, Adventure |
| 6 | TROLLHEIM: GNOMES | Dec 7, 2026 | $19.99 | 609 | 87% | 731 | ▼2 · +36 | Early Access, Exploration, Sandbox, PvE |
| 7 | Loftia | Nov 3, 2026 | $23.99 | 1,971 | 87% | 1,158 | — | Early Access, Life Sim, Massively Multiplayer, Cozy |
| 8 | Paralives | May 25, 2026 | $31.99 | 15,603 | 90% | 447 | — | Life Sim, Character Customization, Simulation, Building |
| 9 | PowerWash Simulator | Jul 14, 2022 | $9.99 | 38,701 | 97% | 620 | — | Casual, Cleaning, Relaxing, Simulation |
| 10 | Dice Hoarder | Nov 13, 2026 | $4.79 | 2,510 | 97% | 895 | ▲4 · +16 | Casual, Organizing, Relaxing, Collectathon |
| 11 | The Artisan of Glimmith | Mar 17, 2026 | $9.09 | 2,002 | 98% | 677 | — | Puzzle, Logic, Cozy, Casual |
| 12 | Cozy Game Restoration | Nov 4, 2026 | $11.99 | 637 | 80% | 159 | — | Cleaning, Inventory Management, Cozy, Casual |
| 13 | REKA | Oct 26, 2026 | $12.99 | 2,676 | 86% | 281 | ▲2 · +2 | Building, Character Customization, Indie, Exploration |
| 14 | Lightyear Frontier | Nov 4, 2026 | $23.99 | 3,266 | 83% | 340 | — | Farming Sim, Open World Survival Craft, Automation, Base Building |
| 15 | SHRED A BILLION | Nov 24, 2026 | $6.99 | 3,620 | 95% | 699 | ▼10 · +52 | Incremental, Casual, Idler, Co-op |

## 模拟经营 / Management

Valve 标签 Top Sellers 前 11 名；该标签全量 15,858 款。
对比 2026-12-17：新进 3，掉榜 7。
已排除 4 款标签噪声，原始快照未删除：NBA 2K27（标签：Sports）；Stellaris（标签：Grand Strategy）；Against the Storm（标签：Grand Strategy）；Crusader Kings III（标签：Grand Strategy）

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Dressmaker | Sep 21, 2026 | $11.99 | 24,189 | 99% | 8,553 | ▲4 · +61 | Crafting, Design & Illustration, Cozy, Job Simulator |
| 2 | American Truck Simulator | Feb 2, 2016 | $4.99 | 96,743 | 97% | 4,580 | 0 · +10 | Automobile Sim, Driving, Open World, Transportation |
| 4 | Schedule I | Mar 24, 2025 | $11.99 | 206,627 | 97% | 5,943 | ▲3 · +42 | Simulation, Crime, Co-op, Management |
| 5 | RimWorld | Oct 17, 2018 | $27.99 | 121,413 | 97% | 19,365 | ▲5 · +14 | Colony Sim, Base Building, Survival, Strategy |
| 7 | Jurassic World Evolution 3 | Oct 21, 2025 | $29.99 | 8,126 | 93% | 1,190 | ▼4 · +16 | Simulation, Dinosaurs, Strategy, Sandbox |
| 8 | Probably Stolen - Cyberpunk Shopkeeper Sim | Oct 28, 2026 | $17.99 | 10,261 | 98% | 26,673 | ▼2 · +31 | Shop Keeper, Simulation, Trading, Cyberpunk |
| 10 | Planet Zoo 2 | Oct 13, 2026 | $39.99 | 4,751 | 68% | 1,848 | ▼2 · +9 | Simulation, Strategy, Sandbox, Zoo |
| 11 | Cities: Skylines II | Oct 24, 2023 | $34.99 | 35,597 | 58% | 6,071 | — | City Builder, Simulation, Building, Sandbox |
| 13 | MechWarrior 5: Mercenaries | May 26, 2021 | $7.49 | 11,546 | 85% | 894 | — | Mechs, Simulation, FPS, Action |
| 14 | ReStory: Chill Electronics Repairs | Aug 6, 2026 | $14.99 | 8,770 | 96% | 841 | — | Job Simulator, Cozy, Management, Singleplayer |
| 15 | Zombies Aren't Real | Nov 13, 2026 | $7.99 | 3,732 | 95% | 1,313 | ▼3 · +11 | Strategy, Tower Defense, Outbreak Sim, Zombies |

## 二合 / Merge（人工种子）

人工种子 8 款；Steam 没有稳定的二合标签，不能代表全市场。
对比 2026-12-17：新进 0，掉榜 0。

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Merge & Blade | Feb 27, 2023 | $9.99 | 122 | 76% | 0 | 0 · +0 | Strategy, Puzzle, Match 3, 2D |
| 2 | Suika Game | Jul 26, 2026 | $2.99 | 176 | 90% | 24 | 0 · +0 | Casual, Party Game, Puzzle, Falling Blocks |
| 3 | Merge Maestro | Jun 19, 2025 | $2.39 | 388 | 93% | 2 | 0 · +0 | Roguelike Deckbuilder, Roguelike, Arcade, Strategy |
| 4 | ‎My Suika – Kyo’s Fruit Merge | Nov 29, 2023 | $0.99 | 1,748 | 92% | 7 | 0 · +0 | Casual, Simulation, Strategy, Puzzle |
| 5 | Merge Donut | Aug 7, 2024 | 免费 | 50 | 50% | 0 | 0 · +1 | Simulation, Incremental, Hidden Object, 2D |
| 6 | Merge Castle: Mansion Puzzles | Dec 9, 2025 | 免费 | 16 | 62% | 4 | 0 · +0 | Casual, Adventure, Puzzle, Exploration |
| 7 | Fortress Merge | Sep 4, 2026 | 免费 | 43 | 51% | 1 | 0 · +1 | Roguelite, Tower Defense, Auto Battler, Strategy |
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
