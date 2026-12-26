# Steam 休闲 / 三消 / 二合 / 模拟经营 — 本地分析包

- 生成：2026-12-26T07:15:50+00:00
- 快照日期：2026-12-26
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
| 三消 / Match 3 | Valve Top Sellers | 15 | 1,790 | 1,375 | 93% | 42 |
| Cozy / 放松 | Valve Top Sellers | 15 | 9,269 | 5,267 | 90% | 609 |
| 模拟经营 / Management | Valve Top Sellers | 12 | 16,255 | 27,238 | 96% | 7,608 |
| 二合 / Merge（人工种子） | 人工种子 | 8 | — | 86 | 82% | 3 |

## 三消 / Match 3

Valve 标签 Top Sellers 前 15 名；该标签全量 1,790 款。
对比 2026-12-25：新进 5，掉榜 5。

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Titanium Court | Apr 23, 2026 | $9.89 | 1,375 | 94% | 39 | 0 · +1 | Surreal, Funny, Match 3, Tower Defense |
| 2 | Chuzzle 2 | Dec 12, 2026 | $14.99 | 139 | 100% | 37 | 0 · +1 | Match 3, Casual, Puzzle, Roguelite |
| 3 | sobosuba | Aug 14, 2026 | $3.99 | 972 | 98% | 240 | ▲1 · +1 | Falling Blocks, Physics, Match 3, Puzzle |
| 4 | Lumines Arise | Nov 11, 2025 | $27.99 | 882 | 93% | 11 | ▲1 · +0 | Puzzle, Falling Blocks, Emotional, Singleplayer |
| 5 | POPUCOM | Jun 1, 2025 | $12.99 | 369 | 93% | 92 | — | Co-op, Adventure, Platformer, Match 3 |
| 6 | Zuma Deluxe | Aug 30, 2006 | $0.99 | 2,888 | 95% | 620 | ▲1 · +3 | Match 3, Puzzle, Arcade, 2D |
| 7 | Bejeweled® 3 | Dec 7, 2010 | $0.99 | 4,072 | 95% | 293 | ▲1 · +2 | Puzzle, Casual, Match 3, Singleplayer |
| 8 | The Legend of Bum-Bo | Nov 12, 2019 | $14.99 | 3,599 | 78% | 6 | — | Roguelite, Indie, Strategy, Adventure |
| 9 | Chuzzle Deluxe | Aug 30, 2006 | $0.99 | 1,537 | 93% | 54 | 0 · +2 | Casual, Puzzle, Match 3, Cute |
| 10 | Dogpile | Dec 10, 2025 | $5.99 | 839 | 96% | 22 | 0 · +1 | Roguelike Deckbuilder, Physics, Card Game, Hand-drawn |
| 11 | Puzzle Quest 3 | May 30, 2023 | 免费 | 920 | 53% | 42 | — | RPG, Match 3, Strategy, Puzzle |
| 12 | MARVEL Puzzle Quest | Dec 5, 2013 | 免费 | 2,741 | 62% | 249 | ▼9 · +0 | Puzzle, Match 3, Free to Play, Superhero |
| 13 | Gems of War - Puzzle RPG | Nov 20, 2014 | 免费 | 4,897 | 75% | 561 | ▼7 · -1 | Free to Play, Match 3, Puzzle, Card Game |
| 14 | Puzzle Quest: Immortal Edition | Sep 18, 2025 | $11.99 | 545 | 77% | 16 | — | Casual, Action, Puzzle, Match 3 |
| 15 | Battle Chef Brigade Deluxe | Nov 20, 2017 | $2.99 | 1,643 | 94% | 7 | — | Action, RPG, Indie, Adventure |

## Cozy / 放松

Valve 标签 Top Sellers 前 15 名；该标签全量 9,269 款。
对比 2026-12-25：新进 1，掉榜 1。

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Dressmaker | Sep 21, 2026 | $11.99 | 24,855 | 99% | 9,599 | 0 · +90 | Crafting, Design & Illustration, Cozy, Job Simulator |
| 2 | Abyssal Lapidary | Dec 9, 2026 | $17.99 | 1,785 | 88% | 5,580 | 0 · +63 | Job Simulator, Lovecraftian, Crafting, Shop Keeper |
| 3 | ReStory: Chill Electronics Repairs | Aug 6, 2026 | $14.99 | 8,950 | 96% | 1,827 | 0 · +16 | Job Simulator, Cozy, Management, Singleplayer |
| 4 | Hello Kitty Island Adventure | Jan 30, 2025 | $19.99 | 6,648 | 93% | 813 | 0 · +6 | Cozy, Open World, Cute, Adventure |
| 5 | Paralives | May 25, 2026 | $31.99 | 15,644 | 90% | 609 | 0 · +8 | Life Sim, Character Customization, Simulation, Building |
| 6 | Sandcastle | Dec 15, 2026 | $6.99 | 859 | 95% | 400 | ▲1 · +43 | Sandbox, Casual, Relaxing, Simulation |
| 7 | Brick by Brick: Tidy Up the Small Town! | Oct 15, 2026 | $4.95 | 1,138 | 87% | 2,520 | ▲1 · +11 | Casual, Simulation, Incremental, Online Co-Op |
| 8 | Cat Mail Co. | Jul 9, 2026 | $14.99 | 5,267 | 95% | 342 | ▲3 · +5 | Relaxing, Simulation, Management, Cozy |
| 9 | TROLLHEIM: GNOMES | Dec 7, 2026 | $24.99 | 787 | 87% | 565 | 0 · +14 | Early Access, Exploration, Sandbox, PvE |
| 10 | PowerWash Simulator | Jul 14, 2022 | $9.99 | 38,715 | 97% | 996 | ▲2 · +2 | Casual, Cleaning, Relaxing, Simulation |
| 11 | Lightyear Frontier | Nov 4, 2026 | $23.99 | 3,294 | 83% | 540 | ▲3 · +0 | Farming Sim, Open World Survival Craft, Automation, Base Building |
| 12 | Cozy Game Restoration | Nov 4, 2026 | $11.99 | 682 | 78% | 277 | ▲3 · +1 | Cleaning, Cozy, Inventory Management, Casual |
| 13 | Tiny Glade | Sep 23, 2024 | $10.49 | 14,273 | 97% | 227 | 0 · +4 | Building, Relaxing, Design & Illustration, Sandbox |
| 14 | REKA | Oct 26, 2026 | $12.99 | 2,717 | 86% | 284 | — | Building, Character Customization, Indie, Exploration |
| 15 | Palia | Mar 25, 2024 | 免费 | 28,208 | 88% | 2,426 | ▼5 · +7 | Free to Play, Multiplayer, Life Sim, Cozy |

## 模拟经营 / Management

Valve 标签 Top Sellers 前 12 名；该标签全量 16,255 款。
对比 2026-12-25：新进 1，掉榜 4。
已排除 3 款标签噪声，原始快照未删除：NBA 2K27（标签：Sports）；Stellaris（标签：Grand Strategy）；Crusader Kings III（标签：Grand Strategy）

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Dressmaker | Sep 21, 2026 | $11.99 | 24,855 | 99% | 9,599 | 0 · +90 | Crafting, Design & Illustration, Cozy, Job Simulator |
| 3 | RimWorld | Oct 17, 2018 | $27.99 | 121,638 | 97% | 27,179 | 0 · +23 | Colony Sim, Base Building, Survival, Strategy |
| 4 | Schedule I | Mar 24, 2025 | $11.99 | 207,243 | 97% | 9,748 | ▲2 · +98 | Simulation, Crime, Co-op, Management |
| 5 | Jurassic World Evolution 3 | Oct 21, 2025 | $29.99 | 8,199 | 93% | 1,561 | ▲2 · +8 | Simulation, Dinosaurs, Strategy, Sandbox |
| 6 | American Truck Simulator | Feb 2, 2016 | $4.99 | 96,917 | 97% | 5,892 | ▼2 · +25 | Automobile Sim, Driving, Open World, Simulation |
| 7 | Planet Zoo 2 | Oct 13, 2026 | $39.99 | 4,830 | 68% | 2,358 | ▲1 · +10 | Simulation, Strategy, Sandbox, Casual |
| 8 | Probably Stolen - Cyberpunk Shopkeeper Sim | Oct 28, 2026 | $17.99 | 10,654 | 97% | 35,059 | ▼3 · +53 | Shop Keeper, Simulation, Trading, Cyberpunk |
| 10 | ReStory: Chill Electronics Repairs | Aug 6, 2026 | $14.99 | 8,950 | 96% | 1,832 | ▼1 · +16 | Job Simulator, Cozy, Management, Singleplayer |
| 11 | Factorio | Aug 14, 2020 | $35.00 | 119,740 | 98% | 11,024 | 0 · +11 | Automation, Base Building, Resource Management, Sandbox |
| 12 | Cities: Skylines II | Oct 24, 2023 | $34.99 | 35,732 | 58% | 9,324 | 0 · +14 | City Builder, Simulation, Building, Sandbox |
| 14 | Barotrauma | Mar 13, 2023 | $17.49 | 29,622 | 95% | 4,178 | — | Co-op, Multiplayer, Survival, Submarine |
| 15 | MechWarrior 5: Mercenaries | May 26, 2021 | $7.49 | 11,587 | 85% | 1,367 | ▼1 · +5 | Mechs, Simulation, FPS, Action |

## 二合 / Merge（人工种子）

人工种子 8 款；Steam 没有稳定的二合标签，不能代表全市场。
对比 2026-12-25：新进 0，掉榜 0。

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Merge & Blade | Feb 27, 2023 | $9.99 | 122 | 76% | 0 | 0 · +0 | Strategy, Puzzle, Match 3, 2D |
| 2 | Suika Game | Jul 26, 2026 | $2.99 | 179 | 89% | 50 | 0 · +1 | Casual, Party Game, Puzzle, Falling Blocks |
| 3 | Merge Maestro | Jun 19, 2025 | $2.39 | 388 | 93% | 2 | 0 · +0 | Roguelike Deckbuilder, Roguelike, Arcade, Strategy |
| 4 | ‎My Suika – Kyo’s Fruit Merge | Nov 29, 2023 | $0.99 | 1,749 | 92% | 11 | 0 · +0 | Casual, Simulation, Strategy, Puzzle |
| 5 | Merge Donut | Aug 7, 2024 | 免费 | 51 | 49% | 4 | 0 · +1 | Casual, Idler, Incremental, Cozy |
| 6 | Merge Castle: Mansion Puzzles | Dec 9, 2025 | 免费 | 16 | 62% | 16 | 0 · +0 | Casual, Adventure, Puzzle, Exploration |
| 7 | Fortress Merge | Sep 4, 2026 | 免费 | 43 | 51% | 2 | 0 · +0 | Roguelite, Tower Defense, Auto Battler, Strategy |
| 8 | Merge Together : Multiplayer Suika Game | Nov 8, 2024 | $0.99 | 28 | 92% | 1 | 0 · +0 | Racing, PvE, Incremental, Puzzle |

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
