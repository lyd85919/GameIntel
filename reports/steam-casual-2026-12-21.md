# Steam 休闲 / 三消 / 二合 / 模拟经营 — 本地分析包

- 生成：2026-12-21T07:15:23+00:00
- 快照日期：2026-12-21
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
| 三消 / Match 3 | Valve Top Sellers | 14 | 1,781 | 919 | 93% | 51 |
| Cozy / 放松 | Valve Top Sellers | 15 | 9,031 | 3,625 | 93% | 722 |
| 模拟经营 / Management | Valve Top Sellers | 10 | 16,025 | 18,004 | 96% | 5,637 |
| 二合 / Merge（人工种子） | 人工种子 | 8 | — | 86 | 83% | 2 |

## 三消 / Match 3

Valve 标签 Top Sellers 前 14 名；该标签全量 1,781 款。
对比 2026-12-20：新进 2，掉榜 3。
已排除 1 款标签噪声，原始快照未删除：Spirit Swap: Lofi Beats to Match-3 To（标签：Visual Novel）

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Titanium Court | Apr 23, 2026 | $9.89 | 1,364 | 94% | 26 | ▲1 · +1 | Surreal, Funny, Match 3, Tower Defense |
| 2 | Chuzzle 2 | Dec 12, 2026 | $14.99 | 131 | 100% | 42 | ▲4 · +3 | Match 3, Casual, Puzzle, Roguelite |
| 3 | Gems of War - Puzzle RPG | Nov 20, 2014 | 免费 | 4,897 | 75% | 557 | ▲8 · +0 | Free to Play, Match 3, Puzzle, Card Game |
| 4 | Lumines Arise | Nov 11, 2025 | $27.99 | 880 | 93% | 8 | ▼3 · +1 | Puzzle, Falling Blocks, Emotional, Singleplayer |
| 5 | sobosuba | Aug 14, 2026 | $3.99 | 958 | 98% | 222 | ▼2 · +3 | Falling Blocks, Physics, Match 3, Puzzle |
| 6 | MARVEL Puzzle Quest | Dec 5, 2013 | 免费 | 2,742 | 62% | 125 | ▲7 · +0 | Puzzle, Match 3, Free to Play, Superhero |
| 7 | POPUCOM | Jun 1, 2025 | $12.99 | 365 | 93% | 58 | ▲2 · +2 | Co-op, Adventure, Platformer, Match 3 |
| 8 | Zuma Deluxe | Aug 30, 2006 | $0.99 | 2,879 | 95% | 598 | 0 · +5 | Match 3, Puzzle, Arcade, 2D |
| 9 | Sherlock: Hidden Object & Match-3 Mystery | Jul 28, 2025 | 免费 | 365 | 66% | 78 | — | Casual, Puzzle, Hidden Object, Match 3 |
| 10 | Bejeweled® 3 | Dec 7, 2010 | $0.99 | 4,067 | 95% | 302 | ▲5 · +0 | Puzzle, Casual, Match 3, Singleplayer |
| 11 | Chuzzle Deluxe | Aug 30, 2006 | $0.99 | 1,529 | 93% | 45 | — | Casual, Puzzle, Match 3, Cute |
| 13 | Puzzle Quest: Immortal Edition | Sep 18, 2025 | $11.99 | 544 | 77% | 9 | ▼1 · +0 | Casual, Action, Puzzle, Match 3 |
| 14 | Dogpile | Dec 10, 2025 | $5.99 | 835 | 96% | 17 | ▼7 · +0 | Roguelike Deckbuilder, Physics, Card Game, Hand-drawn |
| 15 | Might & Magic: Clash of Heroes - Definitive Edition | Jul 20, 2023 | $8.99 | 455 | 80% | 18 | ▼5 · +0 | Strategy, RPG, Puzzle, Turn-Based Strategy |

## Cozy / 放松

Valve 标签 Top Sellers 前 15 名；该标签全量 9,031 款。
对比 2026-12-20：新进 4，掉榜 4。

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Dressmaker | Sep 21, 2026 | $11.99 | 24,450 | 99% | 8,344 | 0 · +93 | Crafting, Design & Illustration, Cozy, Job Simulator |
| 2 | Abyssal Lapidary | Dec 9, 2026 | $15.83 | 1,450 | 87% | 5,740 | 0 · +91 | Job Simulator, Lovecraftian, Crafting, Shop Keeper |
| 3 | ReStory: Chill Electronics Repairs | Aug 6, 2026 | $14.99 | 8,828 | 96% | 1,102 | 0 · +29 | Job Simulator, Cozy, Management, Economy |
| 4 | TROLLHEIM: GNOMES | Dec 7, 2026 | $19.99 | 689 | 87% | 670 | ▲2 · +23 | Early Access, Exploration, Sandbox, PvE |
| 5 | Brick by Brick: Tidy Up the Small Town! | Oct 15, 2026 | $4.95 | 1,077 | 87% | 1,769 | ▲10 · +21 | Casual, Simulation, Incremental, Organizing |
| 6 | Sandcastle | Dec 15, 2026 | $6.99 | 641 | 95% | 420 | ▲2 · +51 | Sandbox, Casual, Relaxing, Simulation |
| 7 | Hello Kitty Island Adventure | Jan 30, 2025 | $19.99 | 6,626 | 93% | 639 | ▲3 · +1 | Cozy, Open World, Cute, Adventure |
| 8 | Paralives | May 25, 2026 | $31.99 | 15,620 | 90% | 520 | ▼1 · +4 | Life Sim, Character Customization, Simulation, Building |
| 9 | Dice Hoarder | Nov 13, 2026 | $4.79 | 2,584 | 97% | 878 | ▲4 · +34 | Casual, Organizing, Relaxing, Collectathon |
| 10 | SHRED A BILLION | Nov 24, 2026 | $6.99 | 3,771 | 95% | 605 | — | Incremental, Casual, Idler, Co-op |
| 11 | Can 'Em All | Oct 30, 2026 | $5.59 | 3,625 | 97% | 831 | — | Incremental, Simulation, Action, Strategy |
| 12 | PowerWash Simulator | Jul 14, 2022 | $9.99 | 38,709 | 97% | 722 | — | Casual, Cleaning, Relaxing, Simulation |
| 13 | Lightyear Frontier | Nov 4, 2026 | $23.99 | 3,278 | 83% | 404 | ▼2 · +5 | Farming Sim, Open World Survival Craft, Automation, Base Building |
| 14 | Cozy Game Restoration | Nov 4, 2026 | $11.99 | 649 | 80% | 187 | — | Cleaning, Cozy, Inventory Management, Casual |
| 15 | Palia | Mar 25, 2024 | 免费 | 28,186 | 88% | 2,261 | ▼6 · +9 | Free to Play, Multiplayer, Life Sim, Cozy |

## 模拟经营 / Management

Valve 标签 Top Sellers 前 10 名；该标签全量 16,025 款。
对比 2026-12-20：新进 1，掉榜 6。
已排除 5 款标签噪声，原始快照未删除：NBA 2K27（标签：Sports）；Umamusume: Pretty Derby（标签：Sports）；Stellaris（标签：Grand Strategy）；Against the Storm（标签：Grand Strategy）；Crusader Kings III（标签：Grand Strategy）

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Dressmaker | Sep 21, 2026 | $11.99 | 24,450 | 99% | 8,344 | 0 · +93 | Crafting, Design & Illustration, Cozy, Job Simulator |
| 2 | American Truck Simulator | Feb 2, 2016 | $4.99 | 96,815 | 97% | 4,615 | 0 · +26 | Automobile Sim, Driving, Open World, Simulation |
| 3 | Schedule I | Mar 24, 2025 | $11.99 | 206,823 | 97% | 6,862 | 0 · +71 | Simulation, Crime, Co-op, Management |
| 5 | RimWorld | Oct 17, 2018 | $27.99 | 121,484 | 97% | 20,616 | ▲3 · +27 | Colony Sim, Base Building, Survival, Strategy |
| 6 | Probably Stolen - Cyberpunk Shopkeeper Sim | Oct 28, 2026 | $17.99 | 10,401 | 97% | 26,693 | ▲1 · +58 | Shop Keeper, Simulation, Trading, Cyberpunk |
| 8 | Jurassic World Evolution 3 | Oct 21, 2025 | $29.99 | 8,154 | 93% | 1,181 | ▲2 · +10 | Simulation, Dinosaurs, Strategy, Sandbox |
| 10 | Cities: Skylines II | Oct 24, 2023 | $34.99 | 35,668 | 58% | 6,659 | ▼5 · +12 | City Builder, Simulation, Building, Sandbox |
| 11 | ReStory: Chill Electronics Repairs | Aug 6, 2026 | $14.99 | 8,828 | 96% | 1,091 | ▲1 · +29 | Job Simulator, Cozy, Management, Economy |
| 14 | MechWarrior 5: Mercenaries | May 26, 2021 | $7.49 | 11,559 | 85% | 1,046 | ▼3 · +4 | Mechs, Simulation, FPS, Action |
| 15 | Planet Zoo 2 | Oct 13, 2026 | $39.99 | 4,776 | 68% | 1,918 | — | Simulation, Strategy, Sandbox, Casual |

## 二合 / Merge（人工种子）

人工种子 8 款；Steam 没有稳定的二合标签，不能代表全市场。
对比 2026-12-20：新进 0，掉榜 0。

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Merge & Blade | Feb 27, 2023 | $9.99 | 122 | 76% | 0 | 0 · +0 | Strategy, Puzzle, Match 3, 2D |
| 2 | Suika Game | Jul 26, 2026 | $2.99 | 177 | 90% | 43 | 0 · +0 | Casual, Party Game, Puzzle, Falling Blocks |
| 3 | Merge Maestro | Jun 19, 2025 | $2.39 | 388 | 93% | 3 | 0 · +0 | Roguelike Deckbuilder, Roguelike, Arcade, Strategy |
| 4 | ‎My Suika – Kyo’s Fruit Merge | Nov 29, 2023 | $0.99 | 1,748 | 92% | 4 | 0 · +0 | Casual, Simulation, Strategy, Puzzle |
| 5 | Merge Donut | Aug 7, 2024 | 免费 | 50 | 50% | 0 | 0 · +0 | Simulation, Incremental, Hidden Object, 2D |
| 6 | Merge Castle: Mansion Puzzles | Dec 9, 2025 | 免费 | 16 | 62% | 7 | 0 · +0 | Casual, Adventure, Puzzle, Exploration |
| 7 | Fortress Merge | Sep 4, 2026 | 免费 | 43 | 51% | 2 | 0 · +0 | Roguelite, Tower Defense, Auto Battler, Strategy |
| 8 | Merge Together : Multiplayer Suika Game | Nov 8, 2024 | $0.99 | 28 | 92% | 0 | 0 · +1 | Racing, PvE, Incremental, Puzzle |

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
