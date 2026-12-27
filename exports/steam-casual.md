# Steam 休闲 / 三消 / 二合 / 模拟经营 — 本地分析包

- 生成：2026-12-27T07:10:37+00:00
- 快照日期：2026-12-27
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
| 三消 / Match 3 | Valve Top Sellers | 14 | 1,790 | 1,175 | 93% | 72 |
| Cozy / 放松 | Valve Top Sellers | 15 | 9,294 | 5,279 | 94% | 1,077 |
| 模拟经营 / Management | Valve Top Sellers | 12 | 16,281 | 27,303 | 96% | 8,189 |
| 二合 / Merge（人工种子） | 人工种子 | 8 | — | 86 | 82% | 2 |

## 三消 / Match 3

Valve 标签 Top Sellers 前 14 名；该标签全量 1,790 款。
对比 2026-12-26：新进 2，掉榜 3。

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Titanium Court | Apr 23, 2026 | $9.89 | 1,375 | 94% | 59 | 0 · +0 | Surreal, Funny, Match 3, Tower Defense |
| 2 | sobosuba | Aug 14, 2026 | $3.99 | 976 | 98% | 213 | ▲1 · +4 | Falling Blocks, Physics, Match 3, Puzzle |
| 3 | Lumines Arise | Nov 11, 2025 | $27.99 | 882 | 93% | 10 | ▲1 · +0 | Puzzle, Falling Blocks, Emotional, Singleplayer |
| 4 | Chuzzle 2 | Dec 12, 2026 | $14.99 | 139 | 100% | 39 | ▼2 · +0 | Match 3, Casual, Puzzle, Roguelite |
| 5 | Gems of War - Puzzle RPG | Nov 20, 2014 | 免费 | 4,898 | 75% | 619 | ▲8 · +1 | Free to Play, Match 3, Puzzle, Card Game |
| 6 | MARVEL Puzzle Quest | Dec 5, 2013 | 免费 | 2,741 | 62% | 249 | ▲6 · +0 | Puzzle, Match 3, Free to Play, Superhero |
| 7 | Zuma Deluxe | Aug 30, 2006 | $0.99 | 2,888 | 95% | 613 | ▼1 · +0 | Match 3, Puzzle, Arcade, 2D |
| 8 | Bejeweled® 3 | Dec 7, 2010 | $0.99 | 4,074 | 95% | 314 | ▼1 · +2 | Puzzle, Casual, Match 3, Singleplayer |
| 9 | The Legend of Bum-Bo | Nov 12, 2019 | $14.99 | 3,599 | 78% | 8 | ▼1 · +0 | Roguelite, Indie, Strategy, Adventure |
| 10 | POPUCOM | Jun 1, 2025 | $12.99 | 369 | 93% | 86 | ▼5 · +0 | Co-op, Adventure, Platformer, Match 3 |
| 11 | Chuzzle Deluxe | Aug 30, 2006 | $0.99 | 1,539 | 93% | 49 | ▼2 · +2 | Casual, Puzzle, Match 3, Cute |
| 12 | Sherlock: Hidden Object & Match-3 Mystery | Jul 28, 2025 | 免费 | 368 | 66% | 89 | — | Casual, Puzzle, Hidden Object, Match 3 |
| 13 | Dogpile | Dec 10, 2025 | $5.99 | 840 | 96% | 25 | ▼3 · +1 | Roguelike Deckbuilder, Physics, Card Game, Hand-drawn |
| 14 | Might & Magic: Clash of Heroes - Definitive Edition | Jul 20, 2023 | $8.99 | 458 | 80% | 18 | — | Strategy, RPG, Puzzle, Turn-Based Strategy |

## Cozy / 放松

Valve 标签 Top Sellers 前 15 名；该标签全量 9,294 款。
对比 2026-12-26：新进 4，掉榜 4。

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Dressmaker | Sep 21, 2026 | $11.99 | 24,967 | 99% | 10,866 | 0 · +112 | Crafting, Design & Illustration, Cozy, Job Simulator |
| 2 | Abyssal Lapidary | Dec 9, 2026 | $17.99 | 1,843 | 88% | 5,947 | 0 · +58 | Job Simulator, Lovecraftian, Crafting, Shop Keeper |
| 3 | ReStory: Chill Electronics Repairs | Aug 6, 2026 | $14.99 | 8,978 | 96% | 2,013 | 0 · +28 | Job Simulator, Cozy, Management, Singleplayer |
| 4 | Paralives | May 25, 2026 | $31.99 | 15,654 | 90% | 656 | ▲1 · +10 | Life Sim, Character Customization, Simulation, Building |
| 5 | Hello Kitty Island Adventure | Jan 30, 2025 | $19.99 | 6,652 | 93% | 850 | ▼1 · +4 | Cozy, Open World, Cute, Adventure |
| 6 | Brick by Brick: Tidy Up the Small Town! | Oct 15, 2026 | $4.95 | 1,153 | 87% | 2,753 | ▲1 · +15 | Casual, Simulation, Incremental, Online Co-Op |
| 7 | Sandcastle | Dec 15, 2026 | $6.99 | 886 | 94% | 369 | ▼1 · +27 | Sandbox, Casual, Relaxing, Simulation |
| 8 | TROLLHEIM: GNOMES | Dec 7, 2026 | $24.99 | 804 | 87% | 653 | ▲1 · +17 | Early Access, Exploration, Sandbox, PvE |
| 9 | Palia | Mar 25, 2024 | 免费 | 28,215 | 88% | 2,607 | ▲6 · +7 | Free to Play, Multiplayer, Life Sim, Cozy |
| 10 | PowerWash Simulator | Jul 14, 2022 | $9.99 | 38,719 | 97% | 1,102 | 0 · +4 | Casual, Cleaning, Relaxing, Simulation |
| 11 | Heartopia | Jan 16, 2026 | 免费 | 8,998 | 62% | 8,279 | — | Free to Play, Life Sim, Multiplayer, Cute |
| 12 | Ski-E-O! Ski Resort Tycoon | Nov 12, 2026 | $15.99 | 1,491 | 96% | 732 | — | Early Access, Management, Simulation, Building |
| 13 | SHRED A BILLION | Nov 24, 2026 | $6.99 | 3,966 | 95% | 809 | — | Incremental, Casual, Idler, Co-op |
| 14 | Cat Mail Co. | Jul 9, 2026 | $14.99 | 5,279 | 95% | 394 | ▼6 · +12 | Relaxing, Simulation, Management, Cozy |
| 15 | Dice Hoarder | Nov 13, 2026 | $4.79 | 2,739 | 97% | 1,077 | — | Casual, Organizing, Relaxing, Cozy |

## 模拟经营 / Management

Valve 标签 Top Sellers 前 12 名；该标签全量 16,281 款。
对比 2026-12-26：新进 0，掉榜 3。
已排除 3 款标签噪声，原始快照未删除：NBA 2K27（标签：Sports）；Stellaris（标签：Grand Strategy）；Crusader Kings III（标签：Grand Strategy）

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2 | RimWorld | Oct 17, 2018 | $27.99 | 121,662 | 97% | 29,242 | ▲1 · +24 | Colony Sim, Base Building, Survival, Strategy |
| 3 | Dressmaker | Sep 21, 2026 | $11.99 | 24,967 | 99% | 10,866 | ▼2 · +112 | Crafting, Design & Illustration, Cozy, Job Simulator |
| 4 | Schedule I | Mar 24, 2025 | $11.99 | 207,378 | 97% | 12,567 | 0 · +135 | Simulation, Crime, Co-op, Management |
| 5 | American Truck Simulator | Feb 2, 2016 | $4.99 | 96,933 | 97% | 6,434 | ▲1 · +16 | Automobile Sim, Driving, Open World, Simulation |
| 6 | Probably Stolen - Cyberpunk Shopkeeper Sim | Oct 28, 2026 | $17.99 | 10,709 | 97% | 37,040 | ▲2 · +55 | Shop Keeper, Simulation, Trading, Cyberpunk |
| 7 | Jurassic World Evolution 3 | Oct 21, 2025 | $29.99 | 8,208 | 93% | 1,741 | ▼2 · +9 | Simulation, Dinosaurs, Strategy, Sandbox |
| 8 | Planet Zoo 2 | Oct 13, 2026 | $39.99 | 4,847 | 68% | 2,667 | ▼1 · +17 | Simulation, Strategy, Sandbox, City Builder |
| 9 | ReStory: Chill Electronics Repairs | Aug 6, 2026 | $14.99 | 8,978 | 96% | 2,013 | ▲1 · +28 | Job Simulator, Cozy, Management, Singleplayer |
| 11 | Cities: Skylines II | Oct 24, 2023 | $34.99 | 35,747 | 58% | 9,944 | ▲1 · +15 | City Builder, Simulation, Building, Sandbox |
| 13 | Factorio | Aug 14, 2020 | $35.00 | 119,764 | 98% | 11,748 | ▼2 · +24 | Automation, Base Building, Resource Management, Sandbox |
| 14 | MechWarrior 5: Mercenaries | May 26, 2021 | $7.49 | 11,594 | 85% | 1,518 | ▲1 · +7 | Mechs, Simulation, FPS, Action |
| 15 | Barotrauma | Mar 13, 2023 | $17.49 | 29,640 | 95% | 4,493 | ▼1 · +18 | Co-op, Multiplayer, Survival, Submarine |

## 二合 / Merge（人工种子）

人工种子 8 款；Steam 没有稳定的二合标签，不能代表全市场。
对比 2026-12-26：新进 0，掉榜 0。

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Merge & Blade | Feb 27, 2023 | $9.99 | 122 | 76% | 0 | 0 · +0 | Strategy, Puzzle, Match 3, 2D |
| 2 | Suika Game | Jul 26, 2026 | $2.99 | 179 | 89% | 46 | 0 · +0 | Casual, Party Game, Puzzle, Falling Blocks |
| 3 | Merge Maestro | Jun 19, 2025 | $2.39 | 388 | 93% | 2 | 0 · +0 | Roguelike Deckbuilder, Roguelike, Arcade, Strategy |
| 4 | ‎My Suika – Kyo’s Fruit Merge | Nov 29, 2023 | $0.99 | 1,749 | 92% | 6 | 0 · +0 | Casual, Simulation, Strategy, Puzzle |
| 5 | Merge Donut | Aug 7, 2024 | 免费 | 51 | 49% | 2 | 0 · +0 | Casual, Idler, Incremental, Cozy |
| 6 | Merge Castle: Mansion Puzzles | Dec 9, 2025 | 免费 | 16 | 62% | 13 | 0 · +0 | Casual, Adventure, Puzzle, Exploration |
| 7 | Fortress Merge | Sep 4, 2026 | 免费 | 43 | 51% | 1 | 0 · +0 | Roguelite, Tower Defense, Auto Battler, Strategy |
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
