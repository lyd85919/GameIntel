# Steam 休闲 / 三消 / 二合 / 模拟经营 — 本地分析包

- 生成：2026-12-29T08:19:24+00:00
- 快照日期：2026-12-29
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
| 三消 / Match 3 | Valve Top Sellers | 15 | 1,790 | 988 | 93% | 32 |
| Cozy / 放松 | Valve Top Sellers | 15 | 9,382 | 4,075 | 95% | 807 |
| 模拟经营 / Management | Valve Top Sellers | 11 | 16,361 | 25,185 | 97% | 7,573 |
| 二合 / Merge（人工种子） | 人工种子 | 8 | — | 87 | 82% | 2 |

## 三消 / Match 3

Valve 标签 Top Sellers 前 15 名；该标签全量 1,790 款。
对比 2026-12-28：新进 3，掉榜 2。

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Titanium Court | Apr 23, 2026 | $9.89 | 1,381 | 94% | 35 | 0 · +4 | Surreal, Funny, Match 3, Tower Defense |
| 2 | sobosuba | Aug 14, 2026 | $3.99 | 988 | 97% | 202 | ▲1 · +4 | Falling Blocks, Physics, Match 3, Puzzle |
| 3 | Gems of War - Puzzle RPG | Nov 20, 2014 | 免费 | 4,897 | 75% | 783 | ▼1 · +0 | Free to Play, Match 3, Puzzle, Card Game |
| 4 | Lumines Arise | Nov 11, 2025 | $27.99 | 882 | 93% | 6 | 0 · +0 | Puzzle, Falling Blocks, Emotional, Singleplayer |
| 5 | Chuzzle 2 | Dec 12, 2026 | $14.99 | 140 | 100% | 24 | ▲1 · +1 | Match 3, Casual, Puzzle, Roguelite |
| 6 | Zuma Deluxe | Aug 30, 2006 | $0.99 | 2,891 | 95% | 637 | ▲1 · +1 | Match 3, Puzzle, Arcade, 2D |
| 7 | POPUCOM | Jun 1, 2025 | $12.99 | 369 | 93% | 32 | ▲2 · +0 | Co-op, Adventure, Platformer, Match 3 |
| 8 | Bejeweled® 3 | Dec 7, 2010 | $0.99 | 4,078 | 95% | 308 | ▲3 · +3 | Puzzle, Casual, Match 3, Singleplayer |
| 9 | MARVEL Puzzle Quest | Dec 5, 2013 | 免费 | 2,741 | 62% | 156 | ▼4 · +0 | Puzzle, Match 3, Free to Play, Superhero |
| 10 | Starlit Bottle | Dec 12, 2025 | 免费 | 10 | 40% | 0 | — | Casual, Point & Click, Match 3, 2D |
| 11 | Chuzzle Deluxe | Aug 30, 2006 | $0.99 | 1,538 | 93% | 57 | ▲3 · +0 | Casual, Puzzle, Match 3, Cute |
| 12 | Might & Magic: Clash of Heroes - Definitive Edition | Jul 20, 2023 | $8.99 | 458 | 80% | 12 | ▼2 · +0 | Strategy, RPG, Puzzle, Turn-Based Strategy |
| 13 | Dogpile | Dec 10, 2025 | $5.99 | 841 | 96% | 20 | ▼5 · +0 | Roguelike Deckbuilder, Physics, Card Game, Hand-drawn |
| 14 | The Legend of Bum-Bo | Nov 12, 2019 | $14.99 | 3,600 | 78% | 4 | — | Roguelite, Indie, Strategy, Adventure |
| 15 | Mystery Manor: hidden objects | Oct 15, 2024 | 免费 | 95 | 40% | 23 | — | Casual, Hidden Object, Match 3, Puzzle |

## Cozy / 放松

Valve 标签 Top Sellers 前 15 名；该标签全量 9,382 款。
对比 2026-12-28：新进 1，掉榜 1。

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Dressmaker | Sep 21, 2026 | $11.99 | 25,185 | 99% | 7,573 | 0 · +105 | Crafting, Design & Illustration, Cozy, Job Simulator |
| 2 | Abyssal Lapidary | Dec 9, 2026 | $17.99 | 1,070 | 91% | 3,952 | 0 · -854 | Job Simulator, Lovecraftian, Crafting, Shop Keeper |
| 3 | ReStory: Chill Electronics Repairs | Aug 6, 2026 | $14.99 | 9,044 | 96% | 1,437 | 0 · +30 | Job Simulator, Cozy, Management, Singleplayer |
| 4 | Brick by Brick: Tidy Up the Small Town! | Oct 15, 2026 | $4.95 | 1,182 | 87% | 1,870 | ▲1 · +19 | Casual, Simulation, Incremental, Online Co-Op |
| 5 | Hello Kitty Island Adventure | Jan 30, 2025 | $19.99 | 6,660 | 93% | 828 | ▼1 · +4 | Cozy, Open World, Cute, Adventure |
| 6 | Paralives | May 25, 2026 | $31.99 | 15,669 | 90% | 477 | 0 · +5 | Life Sim, Character Customization, Simulation, Building |
| 7 | Ski-E-O! Ski Resort Tycoon | Nov 12, 2026 | $15.99 | 1,540 | 96% | 631 | ▲3 · +21 | Early Access, Management, Simulation, Building |
| 8 | Sandcastle | Dec 15, 2026 | $6.99 | 927 | 94% | 223 | ▼1 · +18 | Sandbox, Relaxing, Casual, Simulation |
| 9 | SHRED A BILLION | Nov 24, 2026 | $6.99 | 4,075 | 96% | 545 | ▼1 · +48 | Incremental, Casual, Idler, Co-op |
| 10 | Can 'Em All | Oct 30, 2026 | $5.59 | 3,872 | 97% | 807 | ▲2 · +31 | Incremental, Simulation, Action, Strategy |
| 11 | Palia | Mar 25, 2024 | 免费 | 28,232 | 88% | 2,160 | ▼2 · +8 | Free to Play, Multiplayer, Life Sim, Cozy |
| 12 | PowerWash Simulator | Jul 14, 2022 | $9.99 | 38,734 | 97% | 883 | ▼1 · +7 | Casual, Cleaning, Relaxing, Simulation |
| 13 | Cat Mail Co. | Jul 9, 2026 | $14.99 | 5,295 | 95% | 245 | ▲2 · +4 | Relaxing, Simulation, Management, Cozy |
| 14 | Dice Hoarder | Nov 13, 2026 | $4.79 | 2,791 | 97% | 678 | — | Casual, Organizing, Relaxing, Cozy |
| 15 | TROLLHEIM: GNOMES | Dec 7, 2026 | $24.99 | 836 | 87% | 386 | ▼1 · +17 | Early Access, Exploration, Sandbox, PvE |

## 模拟经营 / Management

Valve 标签 Top Sellers 前 11 名；该标签全量 16,361 款。
对比 2026-12-28：新进 0，掉榜 4。
已排除 4 款标签噪声，原始快照未删除：NBA 2K27（标签：Sports）；Stellaris（标签：Grand Strategy）；Crusader Kings III（标签：Grand Strategy）；Umamusume: Pretty Derby（标签：Sports）

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2 | RimWorld | Oct 17, 2018 | $27.99 | 121,721 | 97% | 24,403 | 0 · +29 | Colony Sim, Base Building, Survival, Strategy |
| 3 | Schedule I | Mar 24, 2025 | $11.99 | 207,705 | 97% | 10,032 | 0 · +133 | Simulation, Crime, Co-op, Management |
| 4 | Dressmaker | Sep 21, 2026 | $11.99 | 25,185 | 99% | 7,573 | 0 · +105 | Crafting, Design & Illustration, Cozy, Job Simulator |
| 5 | American Truck Simulator | Feb 2, 2016 | $4.99 | 96,993 | 97% | 4,465 | 0 · +33 | Automobile Sim, Driving, Open World, Simulation |
| 6 | Probably Stolen - Cyberpunk Shopkeeper Sim | Oct 28, 2026 | $17.99 | 10,866 | 97% | 27,619 | 0 · +80 | Shop Keeper, Simulation, Trading, Cyberpunk |
| 7 | Jurassic World Evolution 3 | Oct 21, 2025 | $29.99 | 8,242 | 93% | 1,405 | ▲1 · +19 | Simulation, Dinosaurs, Strategy, Sandbox |
| 9 | Planet Zoo 2 | Oct 13, 2026 | $39.99 | 4,878 | 68% | 2,222 | 0 · +18 | Simulation, Strategy, Sandbox, City Builder |
| 10 | Cities: Skylines II | Oct 24, 2023 | $34.99 | 35,772 | 58% | 7,670 | ▲2 · +5 | City Builder, Simulation, Building, Sandbox |
| 12 | ReStory: Chill Electronics Repairs | Aug 6, 2026 | $14.99 | 9,044 | 96% | 1,437 | ▼1 · +30 | Job Simulator, Cozy, Management, Singleplayer |
| 14 | Factorio | Aug 14, 2020 | $35.00 | 119,800 | 98% | 10,347 | 0 · +20 | Automation, Base Building, Resource Management, Sandbox |
| 15 | MechWarrior 5: Mercenaries | May 26, 2021 | $7.49 | 11,607 | 85% | 1,114 | 0 · +9 | Mechs, Simulation, FPS, Action |

## 二合 / Merge（人工种子）

人工种子 8 款；Steam 没有稳定的二合标签，不能代表全市场。
对比 2026-12-28：新进 0，掉榜 0。

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Merge & Blade | Feb 27, 2023 | $9.99 | 122 | 76% | 0 | 0 · +0 | Strategy, Puzzle, Match 3, 2D |
| 2 | Suika Game | Jul 26, 2026 | $2.99 | 179 | 89% | 37 | 0 · +0 | Casual, Party Game, Puzzle, Falling Blocks |
| 3 | Merge Maestro | Jun 19, 2025 | $2.39 | 388 | 93% | 2 | 0 · +0 | Roguelike Deckbuilder, Roguelike, Arcade, Strategy |
| 4 | ‎My Suika – Kyo’s Fruit Merge | Nov 29, 2023 | $0.99 | 1,750 | 92% | 5 | 0 · +0 | Casual, Simulation, Strategy, Puzzle |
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
