# Steam 休闲 / 三消 / 二合 / 模拟经营 — 本地分析包

- 生成：2027-01-01T08:13:56+00:00
- 快照日期：2027-01-01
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
| 三消 / Match 3 | Valve Top Sellers | 13 | 1,796 | 999 | 93% | 95 |
| Cozy / 放松 | Valve Top Sellers | 15 | 9,554 | 3,982 | 93% | 906 |
| 模拟经营 / Management | Valve Top Sellers | 11 | 16,514 | 25,431 | 97% | 8,372 |
| 二合 / Merge（人工种子） | 人工种子 | 8 | — | 87 | 82% | 1 |

## 三消 / Match 3

Valve 标签 Top Sellers 前 13 名；该标签全量 1,796 款。
对比 2026-12-31：新进 2，掉榜 3。
已排除 1 款标签噪声，原始快照未删除：Heartspell: Horizon Academy（标签：Dating Sim、Visual Novel）

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Titanium Court | Apr 23, 2026 | $9.89 | 1,391 | 94% | 43 | 0 · +2 | Surreal, Funny, Match 3, Tower Defense |
| 2 | Chuzzle 2 | Dec 12, 2026 | $14.99 | 144 | 100% | 20 | ▲8 · +1 | Match 3, Casual, Puzzle, Roguelite |
| 3 | Gems of War - Puzzle RPG | Nov 20, 2014 | 免费 | 4,899 | 75% | 739 | ▼1 · +1 | Free to Play, Match 3, Puzzle, Card Game |
| 4 | sobosuba | Aug 14, 2026 | $3.99 | 999 | 97% | 193 | ▼1 · +4 | Falling Blocks, Physics, Match 3, Puzzle |
| 5 | Lumines Arise | Nov 11, 2025 | $27.99 | 885 | 93% | 5 | ▲1 · +1 | Puzzle, Falling Blocks, Emotional, Singleplayer |
| 6 | MARVEL Puzzle Quest | Dec 5, 2013 | 免费 | 2,741 | 62% | 125 | ▼1 · +0 | Puzzle, Match 3, Free to Play, Superhero |
| 7 | POPUCOM | Jun 1, 2025 | $12.99 | 373 | 93% | 117 | ▼3 · +0 | Co-op, Adventure, Platformer, Match 3 |
| 8 | Sherlock: Hidden Object & Match-3 Mystery | Jul 28, 2025 | 免费 | 364 | 65% | 95 | — | Casual, Puzzle, Hidden Object, Match 3 |
| 9 | Zuma Deluxe | Aug 30, 2006 | $0.99 | 2,894 | 95% | 631 | 0 · +1 | Match 3, Puzzle, Arcade, 2D |
| 10 | Puzzle Quest 3 | May 30, 2023 | 免费 | 917 | 52% | 46 | — | RPG, Match 3, Strategy, Puzzle |
| 11 | Bejeweled® 3 | Dec 7, 2010 | $0.99 | 4,081 | 95% | 307 | 0 · +2 | Puzzle, Casual, Match 3, Singleplayer |
| 13 | Puzzle Quest: Immortal Edition | Sep 18, 2025 | $11.99 | 546 | 77% | 21 | ▲1 · +0 | Casual, Action, Puzzle, Match 3 |
| 14 | Chuzzle Deluxe | Aug 30, 2006 | $0.99 | 1,541 | 93% | 56 | ▼1 · +2 | Casual, Puzzle, Match 3, Cute |

## Cozy / 放松

Valve 标签 Top Sellers 前 15 名；该标签全量 9,554 款。
对比 2026-12-31：新进 3，掉榜 3。

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Dressmaker | Sep 21, 2026 | $11.99 | 25,431 | 99% | 8,372 | 0 · +62 | Crafting, Design & Illustration, Cozy, Job Simulator |
| 2 | Abyssal Lapidary | Dec 9, 2026 | $17.99 | 1,165 | 92% | 4,389 | 0 · +17 | Job Simulator, Lovecraftian, Crafting, Shop Keeper |
| 3 | ReStory: Chill Electronics Repairs | Aug 6, 2026 | $14.99 | 9,140 | 95% | 1,443 | 0 · +26 | Job Simulator, Cozy, Management, Singleplayer |
| 4 | Hello Kitty Island Adventure | Jan 30, 2025 | $19.99 | 6,679 | 93% | 857 | ▲5 · +8 | Cozy, Open World, Cute, Adventure |
| 5 | Brick by Brick: Tidy Up the Small Town! | Oct 15, 2026 | $4.95 | 1,228 | 87% | 2,215 | 0 · +11 | Casual, Simulation, Incremental, Online Co-Op |
| 6 | SHRED A BILLION | Nov 24, 2026 | $6.99 | 4,196 | 95% | 777 | ▲2 · +34 | Incremental, Casual, Idler, Co-op |
| 7 | Paralives | May 25, 2026 | $31.99 | 15,689 | 90% | 457 | ▲4 · +4 | Life Sim, Character Customization, Simulation, Building |
| 8 | Palia | Mar 25, 2024 | 免费 | 28,249 | 88% | 2,191 | ▲5 · +4 | Free to Play, Multiplayer, Life Sim, Cozy |
| 9 | PowerWash Simulator | Jul 14, 2022 | $9.99 | 38,738 | 97% | 906 | ▲3 · +0 | Casual, Cleaning, Relaxing, Simulation |
| 10 | Ski-E-O! Ski Resort Tycoon | Nov 12, 2026 | $15.99 | 1,623 | 96% | 621 | ▼4 · +31 | Early Access, Management, Simulation, Building |
| 11 | Can 'Em All | Oct 30, 2026 | $5.59 | 3,982 | 97% | 914 | ▼1 · +26 | Incremental, Simulation, Action, Strategy |
| 12 | Lightyear Frontier | Nov 4, 2026 | $23.99 | 3,320 | 83% | 529 | — | Farming Sim, Open World Survival Craft, Automation, Base Building |
| 13 | TROLLHEIM: GNOMES | Dec 7, 2026 | $24.99 | 875 | 87% | 392 | — | Early Access, Exploration, Sandbox, PvE |
| 14 | Quadrillion Carrots | Dec 3, 2026 | $5.99 | 1,687 | 90% | 1,429 | ▼7 · +26 | Incremental, Collectathon, Cleaning, First-Person |
| 15 | Dice Hoarder | Nov 13, 2026 | $4.79 | 2,855 | 97% | 728 | — | Organizing, Casual, Relaxing, Cozy |

## 模拟经营 / Management

Valve 标签 Top Sellers 前 11 名；该标签全量 16,514 款。
对比 2026-12-31：新进 3，掉榜 7。
已排除 4 款标签噪声，原始快照未删除：NBA 2K27（标签：Sports）；Stellaris（标签：Grand Strategy）；Crusader Kings III（标签：Grand Strategy）；Umamusume: Pretty Derby（标签：Sports）

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2 | RimWorld | Oct 17, 2018 | $27.99 | 121,801 | 97% | 29,351 | ▲1 · +24 | Colony Sim, Base Building, Survival, Strategy |
| 3 | Schedule I | Mar 24, 2025 | $11.99 | 208,009 | 97% | 10,244 | ▲2 · +81 | Simulation, Crime, Co-op, Management |
| 4 | American Truck Simulator | Feb 2, 2016 | $4.99 | 97,051 | 97% | 5,488 | ▲4 · +16 | Automobile Sim, Driving, Open World, Simulation |
| 5 | Dressmaker | Sep 21, 2026 | $11.99 | 25,431 | 99% | 8,372 | ▲2 · +65 | Crafting, Design & Illustration, Cozy, Job Simulator |
| 6 | Probably Stolen - Cyberpunk Shopkeeper Sim | Oct 28, 2026 | $17.99 | 11,039 | 97% | 31,037 | 0 · +50 | Shop Keeper, Simulation, Trading, Cyberpunk |
| 8 | Jurassic World Evolution 3 | Oct 21, 2025 | $29.99 | 8,287 | 93% | 1,404 | ▲4 · +13 | Simulation, Dinosaurs, Strategy, Sandbox |
| 9 | Cities: Skylines II | Oct 24, 2023 | $34.99 | 35,803 | 58% | 9,246 | ▲1 · +10 | City Builder, Simulation, Building, Sandbox |
| 10 | Planet Zoo 2 | Oct 13, 2026 | $39.99 | 4,915 | 68% | 2,311 | ▲3 · +10 | Simulation, Strategy, Sandbox, City Builder |
| 11 | ReStory: Chill Electronics Repairs | Aug 6, 2026 | $14.99 | 9,140 | 95% | 1,443 | — | Job Simulator, Cozy, Management, Singleplayer |
| 13 | MechWarrior 5: Mercenaries | May 26, 2021 | $7.49 | 11,629 | 85% | 1,321 | — | Mechs, Simulation, FPS, Action |
| 15 | Factorio | Aug 14, 2020 | $35.00 | 119,849 | 98% | 11,122 | — | Automation, Base Building, Resource Management, Sandbox |

## 二合 / Merge（人工种子）

人工种子 8 款；Steam 没有稳定的二合标签，不能代表全市场。
对比 2026-12-31：新进 0，掉榜 0。

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Merge & Blade | Feb 27, 2023 | $9.99 | 122 | 76% | 2 | 0 · +0 | Strategy, Puzzle, Match 3, 2D |
| 2 | Suika Game | Jul 26, 2026 | $2.99 | 182 | 89% | 49 | 0 · +0 | Casual, Party Game, Puzzle, Falling Blocks |
| 3 | Merge Maestro | Jun 19, 2025 | $2.39 | 388 | 93% | 0 | 0 · +0 | Roguelike Deckbuilder, Roguelike, Arcade, Strategy |
| 4 | ‎My Suika – Kyo’s Fruit Merge | Nov 29, 2023 | $0.99 | 1,749 | 92% | 3 | 0 · +0 | Casual, Simulation, Strategy, Puzzle |
| 5 | Merge Donut | Aug 7, 2024 | 免费 | 52 | 50% | 1 | 0 · +0 | Casual, Idler, Incremental, Cozy |
| 6 | Merge Castle: Mansion Puzzles | Dec 9, 2025 | 免费 | 16 | 62% | 10 | 0 · +0 | Casual, Adventure, Puzzle, Exploration |
| 7 | Fortress Merge | Sep 4, 2026 | 免费 | 43 | 51% | 1 | 0 · +0 | Roguelite, Tower Defense, Auto Battler, Strategy |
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
