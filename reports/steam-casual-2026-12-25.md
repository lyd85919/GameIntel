# Steam 休闲 / 三消 / 二合 / 模拟经营 — 本地分析包

- 生成：2026-12-25T07:39:42+00:00
- 快照日期：2026-12-25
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
| 三消 / Match 3 | Valve Top Sellers | 14 | 1,788 | 926 | 93% | 37 |
| Cozy / 放松 | Valve Top Sellers | 15 | 9,241 | 6,642 | 90% | 768 |
| 模拟经营 / Management | Valve Top Sellers | 11 | 16,238 | 24,765 | 97% | 7,374 |
| 二合 / Merge（人工种子） | 人工种子 | 8 | — | 86 | 83% | 3 |

## 三消 / Match 3

Valve 标签 Top Sellers 前 14 名；该标签全量 1,788 款。
对比 2026-12-24：新进 2，掉榜 3。
已排除 1 款标签噪声，原始快照未删除：Spirit Swap: Lofi Beats to Match-3 To（标签：Visual Novel）

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Titanium Court | Apr 23, 2026 | $9.89 | 1,374 | 94% | 30 | 0 · +5 | Surreal, Funny, Match 3, Tower Defense |
| 2 | Chuzzle 2 | Dec 12, 2026 | $14.99 | 138 | 100% | 33 | ▲4 · +0 | Match 3, Casual, Puzzle, Roguelite |
| 3 | MARVEL Puzzle Quest | Dec 5, 2013 | 免费 | 2,741 | 62% | 168 | ▲2 · +0 | Puzzle, Match 3, Free to Play, Superhero |
| 4 | sobosuba | Aug 14, 2026 | $3.99 | 971 | 98% | 222 | ▼2 · +3 | Falling Blocks, Physics, Match 3, Puzzle |
| 5 | Lumines Arise | Nov 11, 2025 | $27.99 | 882 | 93% | 9 | ▼2 · +1 | Puzzle, Falling Blocks, Emotional, Singleplayer |
| 6 | Gems of War - Puzzle RPG | Nov 20, 2014 | 免费 | 4,898 | 75% | 702 | ▼2 · +1 | Free to Play, Match 3, Puzzle, Card Game |
| 7 | Zuma Deluxe | Aug 30, 2006 | $0.99 | 2,885 | 95% | 599 | ▲5 · +3 | Match 3, Puzzle, Arcade, 2D |
| 8 | Bejeweled® 3 | Dec 7, 2010 | $0.99 | 4,070 | 95% | 318 | ▲3 · +1 | Puzzle, Casual, Match 3, Singleplayer |
| 9 | Chuzzle Deluxe | Aug 30, 2006 | $0.99 | 1,535 | 93% | 42 | ▲4 · +3 | Casual, Puzzle, Match 3, Cute |
| 10 | Dogpile | Dec 10, 2025 | $5.99 | 838 | 96% | 11 | ▲4 · +1 | Roguelike Deckbuilder, Physics, Card Game, Hand-drawn |
| 11 | Might & Magic: Clash of Heroes - Definitive Edition | Jul 20, 2023 | $8.99 | 456 | 80% | 13 | ▲4 · +0 | Strategy, RPG, Puzzle, Turn-Based Strategy |
| 12 | Creepy Redneck Dinosaur Mansion 3 | Apr 22, 2025 | $12.99 | 353 | 95% | 1 | — | Puzzle, Exploration, Mystery, Investigation |
| 14 | Sherlock: Hidden Object & Match-3 Mystery | Jul 28, 2025 | 免费 | 367 | 66% | 63 | ▼6 · +0 | Casual, Puzzle, Hidden Object, Match 3 |
| 15 | Jewel Quest Pack | Aug 24, 2009 | $19.99 | 60 | 86% | 2 | — | Casual, Puzzle, Match 3 |

## Cozy / 放松

Valve 标签 Top Sellers 前 15 名；该标签全量 9,241 款。
对比 2026-12-24：新进 3，掉榜 3。

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Dressmaker | Sep 21, 2026 | $11.99 | 24,765 | 99% | 7,426 | 0 · +72 | Crafting, Design & Illustration, Cozy, Job Simulator |
| 2 | Abyssal Lapidary | Dec 9, 2026 | $17.99 | 1,722 | 88% | 4,774 | 0 · +52 | Job Simulator, Lovecraftian, Crafting, Shop Keeper |
| 3 | ReStory: Chill Electronics Repairs | Aug 6, 2026 | $14.99 | 8,934 | 95% | 1,430 | 0 · +19 | Job Simulator, Cozy, Management, Singleplayer |
| 4 | Hello Kitty Island Adventure | Jan 30, 2025 | $19.99 | 6,642 | 93% | 868 | ▲2 · +4 | Cozy, Open World, Cute, Adventure |
| 5 | Paralives | May 25, 2026 | $31.99 | 15,636 | 90% | 445 | ▲2 · +4 | Life Sim, Character Customization, Simulation, Building |
| 6 | Heartopia | Jan 16, 2026 | 免费 | 8,997 | 62% | 6,441 | ▲6 · +4 | Free to Play, Life Sim, Multiplayer, Cute |
| 7 | Sandcastle | Dec 15, 2026 | $6.99 | 816 | 95% | 312 | ▼2 · +35 | Sandbox, Casual, Relaxing, Simulation |
| 8 | Brick by Brick: Tidy Up the Small Town! | Oct 15, 2026 | $4.95 | 1,127 | 87% | 2,118 | ▼4 · +12 | Casual, Simulation, Incremental, Online Co-Op |
| 9 | TROLLHEIM: GNOMES | Dec 7, 2026 | $24.99 | 773 | 86% | 563 | ▼1 · +14 | Early Access, Exploration, Sandbox, PvE |
| 10 | Palia | Mar 25, 2024 | 免费 | 28,201 | 88% | 2,161 | ▼1 · -2 | Free to Play, Multiplayer, Life Sim, Cozy |
| 11 | Cat Mail Co. | Jul 9, 2026 | $14.99 | 5,262 | 95% | 224 | ▲3 · +7 | Relaxing, Simulation, Management, Cozy |
| 12 | PowerWash Simulator | Jul 14, 2022 | $9.99 | 38,713 | 97% | 768 | ▼1 · -1 | Casual, Cleaning, Relaxing, Simulation |
| 13 | Tiny Glade | Sep 23, 2024 | $10.49 | 14,269 | 97% | 191 | — | Building, Relaxing, Design & Illustration, Sandbox |
| 14 | Lightyear Frontier | Nov 4, 2026 | $23.99 | 3,294 | 83% | 394 | — | Farming Sim, Open World Survival Craft, Automation, Base Building |
| 15 | Cozy Game Restoration | Nov 4, 2026 | $11.99 | 681 | 79% | 232 | — | Cleaning, Cozy, Inventory Management, Casual |

## 模拟经营 / Management

Valve 标签 Top Sellers 前 11 名；该标签全量 16,238 款。
对比 2026-12-24：新进 0，掉榜 4。
已排除 4 款标签噪声，原始快照未删除：NBA 2K27（标签：Sports）；Stellaris（标签：Grand Strategy）；Crusader Kings III（标签：Grand Strategy）；Umamusume: Pretty Derby（标签：Sports）

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Dressmaker | Sep 21, 2026 | $11.99 | 24,765 | 99% | 7,426 | ▲1 · +72 | Crafting, Design & Illustration, Cozy, Job Simulator |
| 3 | RimWorld | Oct 17, 2018 | $27.99 | 121,615 | 97% | 22,656 | 0 · +31 | Colony Sim, Base Building, Survival, Strategy |
| 4 | American Truck Simulator | Feb 2, 2016 | $4.99 | 96,892 | 97% | 5,195 | ▲1 · +17 | Automobile Sim, Driving, Open World, Simulation |
| 5 | Probably Stolen - Cyberpunk Shopkeeper Sim | Oct 28, 2026 | $17.99 | 10,601 | 97% | 28,896 | ▲1 · +51 | Shop Keeper, Simulation, Trading, Cyberpunk |
| 6 | Schedule I | Mar 24, 2025 | $11.99 | 207,145 | 97% | 7,374 | ▼2 · +129 | Simulation, Crime, Co-op, Management |
| 7 | Jurassic World Evolution 3 | Oct 21, 2025 | $29.99 | 8,191 | 93% | 1,229 | ▲1 · +9 | Simulation, Dinosaurs, Strategy, Sandbox |
| 8 | Planet Zoo 2 | Oct 13, 2026 | $39.99 | 4,820 | 68% | 1,924 | ▲4 · +8 | Simulation, Strategy, Sandbox, Casual |
| 9 | ReStory: Chill Electronics Repairs | Aug 6, 2026 | $14.99 | 8,934 | 95% | 1,417 | ▲1 · +19 | Job Simulator, Cozy, Management, Singleplayer |
| 11 | Factorio | Aug 14, 2020 | $35.00 | 119,729 | 98% | 9,337 | ▲3 · +8 | Automation, Base Building, Resource Management, Sandbox |
| 12 | Cities: Skylines II | Oct 24, 2023 | $34.99 | 35,718 | 58% | 7,480 | ▲1 · +9 | City Builder, Simulation, Building, Sandbox |
| 14 | MechWarrior 5: Mercenaries | May 26, 2021 | $7.49 | 11,582 | 85% | 1,069 | ▲1 · +9 | Mechs, Simulation, FPS, Action |

## 二合 / Merge（人工种子）

人工种子 8 款；Steam 没有稳定的二合标签，不能代表全市场。
对比 2026-12-24：新进 0，掉榜 0。

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Merge & Blade | Feb 27, 2023 | $9.99 | 122 | 76% | 0 | 0 · +0 | Strategy, Puzzle, Match 3, 2D |
| 2 | Suika Game | Jul 26, 2026 | $2.99 | 178 | 90% | 36 | 0 · +1 | Casual, Party Game, Puzzle, Falling Blocks |
| 3 | Merge Maestro | Jun 19, 2025 | $2.39 | 388 | 93% | 3 | 0 · +0 | Roguelike Deckbuilder, Roguelike, Arcade, Strategy |
| 4 | ‎My Suika – Kyo’s Fruit Merge | Nov 29, 2023 | $0.99 | 1,749 | 92% | 5 | 0 · +0 | Casual, Simulation, Strategy, Puzzle |
| 5 | Merge Donut | Aug 7, 2024 | 免费 | 50 | 50% | 0 | 0 · +0 | Simulation, Incremental, Hidden Object, 2D |
| 6 | Merge Castle: Mansion Puzzles | Dec 9, 2025 | 免费 | 16 | 62% | 4 | 0 · +0 | Casual, Adventure, Puzzle, Exploration |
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
