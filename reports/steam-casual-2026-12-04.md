# Steam 休闲 / 三消 / 二合 / 模拟经营 — 本地分析包

- 生成：2026-12-04T01:59:41+00:00
- 快照日期：2026-12-04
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
| 三消 / Match 3 | Valve Top Sellers | 14 | 1,754 | 1,130 | 93% | 69 |
| Cozy / 放松 | Valve Top Sellers | 15 | 7,865 | 1,929 | 93% | 1,064 |
| 模拟经营 / Management | Valve Top Sellers | 10 | 15,078 | 9,131 | 94% | 4,862 |
| 二合 / Merge（人工种子） | 人工种子 | 8 | — | 85 | 83% | 4 |

## 三消 / Match 3

Valve 标签 Top Sellers 前 14 名；该标签全量 1,754 款。
对比 2026-12-03：新进 1，掉榜 2。
已排除 1 款标签噪声，原始快照未删除：Heartspell: Horizon Academy（标签：Dating Sim、Visual Novel）

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Gems of War - Puzzle RPG | Nov 20, 2014 | 免费 | 4,889 | 75% | 597 | 0 · +0 | Free to Play, Match 3, Puzzle, Card Game |
| 2 | sobosuba | Aug 14, 2026 | $3.99 | 906 | 98% | 282 | ▲1 · +1 | Falling Blocks, Physics, Match 3, Puzzle |
| 3 | Dogpile | Dec 10, 2025 | $5.99 | 824 | 96% | 28 | — | Roguelike Deckbuilder, Physics, Card Game, Hand-drawn |
| 4 | MARVEL Puzzle Quest | Dec 5, 2013 | 免费 | 2,742 | 62% | 240 | ▲1 · +0 | Puzzle, Match 3, Free to Play, Superhero |
| 6 | Sherlock: Hidden Object & Match-3 Mystery | Jul 28, 2025 | 免费 | 362 | 66% | 79 | ▲9 · +2 | Casual, Puzzle, Hidden Object, Match 3 |
| 7 | Lumines Arise | Nov 11, 2025 | $39.99 | 877 | 93% | 13 | ▲3 · +0 | Puzzle, Falling Blocks, Emotional, Singleplayer |
| 8 | Bejeweled® 3 | Dec 7, 2010 | $4.99 | 4,041 | 95% | 423 | 0 · +5 | Puzzle, Casual, Match 3, Singleplayer |
| 9 | Titanium Court | Apr 23, 2026 | $14.99 | 1,340 | 94% | 43 | ▼3 · +3 | Surreal, Funny, Match 3, Tower Defense |
| 10 | Zuma Deluxe | Aug 30, 2006 | $4.99 | 2,847 | 95% | 599 | ▼3 · +3 | Match 3, Puzzle, Arcade, 2D |
| 11 | Puzzle Quest 3 | May 30, 2023 | 免费 | 920 | 53% | 40 | ▼2 · +0 | RPG, Match 3, Strategy, Puzzle |
| 12 | Pastry Pile Up | Nov 30, 2026 | $6.79 | 15 | 100% | 5 | 0 · +2 | Decorating, Match 3, Shop Keeper, Puzzle |
| 13 | Puzzle Quest: Immortal Edition | Sep 18, 2025 | $14.99 | 538 | 77% | 16 | ▼11 · +1 | Casual, Action, Puzzle, Match 3 |
| 14 | Chuzzle Deluxe | Aug 30, 2006 | $4.99 | 1,514 | 93% | 60 | ▼3 · +2 | Casual, Puzzle, Match 3, Cute |
| 15 | Zuma's Revenge! | Sep 15, 2009 | $4.99 | 1,563 | 94% | 179 | ▼1 · +2 | Casual, Action, Singleplayer, Puzzle |

## Cozy / 放松

Valve 标签 Top Sellers 前 15 名；该标签全量 7,865 款。
对比 2026-12-03：新进 2，掉榜 2。

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Quadrillion Carrots | Dec 3, 2026 | $5.09 | 62 | 90% | 5,615 | — | Incremental, Collectathon, First-Person, Cleaning |
| 2 | Dressmaker | Sep 21, 2026 | $11.99 | 22,470 | 99% | 12,580 | ▼1 · +135 | Crafting, Design & Illustration, Cozy, Job Simulator |
| 3 | Hello Kitty Island Adventure | Jan 30, 2025 | $19.99 | 6,562 | 93% | 1,505 | ▲1 · +7 | Cozy, Open World, Cute, Adventure |
| 4 | SHRED A BILLION | Nov 24, 2026 | $5.59 | 2,421 | 96% | 1,883 | ▼2 · +133 | Casual, Incremental, Idler, Co-op |
| 5 | Heartopia | Jan 16, 2026 | 免费 | 8,927 | 62% | 5,257 | ▲7 · +5 | Free to Play, Life Sim, Multiplayer, Cute |
| 6 | Reshine | Nov 26, 2026 | $9.99 | 1,734 | 95% | 1,064 | ▼1 · +134 | Cleaning, Relaxing, Casual, Atmospheric |
| 7 | Brick by Brick: Tidy Up the Small Town! | Oct 15, 2026 | $4.95 | 1,929 | 90% | 2,130 | ▲2 · +26 | Casual, Simulation, Incremental, Online Co-Op |
| 8 | Book Nook | Dec 1, 2026 | $7.99 | 192 | 91% | 214 | ▼5 · +70 | Casual, Puzzle, 3D, Colorful |
| 9 | ReStory: Chill Electronics Repairs | Aug 6, 2026 | $19.99 | 8,630 | 96% | 785 | ▲6 · +11 | Job Simulator, Cozy, Management, Singleplayer |
| 10 | Outbound | May 11, 2026 | $17.49 | 1,109 | 77% | 165 | — | Cozy, Exploration, Online Co-Op, Base Building |
| 11 | Ski-E-O! Ski Resort Tycoon | Nov 12, 2026 | $19.99 | 961 | 97% | 915 | ▼3 · +21 | Early Access, Management, Simulation, Building |
| 12 | Can 'Em All | Oct 30, 2026 | $6.99 | 3,150 | 97% | 979 | ▼1 · +20 | Simulation, Incremental, Action, Strategy |
| 13 | Dice Hoarder | Nov 13, 2026 | $5.99 | 2,154 | 97% | 1,153 | ▲1 · +32 | Casual, Organizing, Relaxing, Collectathon |
| 14 | Apple Crumble | Dec 2, 2026 | $8.99 | 132 | 75% | 64 | ▼8 · +86 | Adventure, Story Rich, Mystery, Walking Simulator |
| 15 | Orion Blue | Nov 29, 2026 | $15.29 | 148 | 77% | 463 | ▼8 · +23 | Cozy, Life Sim, Pixel Graphics, Fishing |

## 模拟经营 / Management

Valve 标签 Top Sellers 前 10 名；该标签全量 15,078 款。
对比 2026-12-03：新进 3，掉榜 8。
已排除 5 款标签噪声，原始快照未删除：Umamusume: Pretty Derby（标签：Sports）；NBA 2K27（标签：Sports）；Stellaris（标签：Grand Strategy）；Crusader Kings III（标签：Grand Strategy）；Victoria 3（标签：Grand Strategy）

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Barotrauma | Mar 13, 2023 | $17.49 | 29,333 | 95% | 6,783 | 0 · +44 | Co-op, Multiplayer, Survival, Submarine |
| 3 | Cities: Skylines II | Oct 24, 2023 | $49.99 | 35,478 | 58% | 6,470 | 0 · +15 | City Builder, Simulation, Building, Sandbox |
| 5 | Fantasy Blacksmith Simulator | Dec 3, 2026 | $11.04 | 53 | 79% | 816 | — | Simulation, Management, Life Sim, Immersive Sim |
| 6 | Dressmaker | Sep 21, 2026 | $11.99 | 22,470 | 99% | 12,580 | ▼1 · +128 | Crafting, Design & Illustration, Cozy, Job Simulator |
| 7 | Planet Zoo 2 | Oct 13, 2026 | $39.99 | 4,562 | 67% | 3,099 | ▲3 · +12 | Simulation, Strategy, Sandbox, Casual |
| 8 | RimWorld | Oct 17, 2018 | $27.99 | 121,079 | 97% | 20,118 | 0 · +23 | Colony Sim, Base Building, Survival, Strategy |
| 10 | Jurassic World Evolution 3 | Oct 21, 2025 | $29.99 | 7,935 | 93% | 1,108 | — | Simulation, Dinosaurs, Strategy, Sandbox |
| 11 | Zombies Aren't Real | Nov 13, 2026 | $9.99 | 3,359 | 95% | 3,254 | ▼4 · +50 | Strategy, Tower Defense, Outbreak Sim, Zombies |
| 14 | Probably Stolen - Cyberpunk Shopkeeper Sim | Oct 28, 2026 | $19.99 | 10,328 | 97% | 18,659 | ▼1 · +55 | Shop Keeper, Simulation, Trading, Cyberpunk |
| 15 | HOOD | Nov 27, 2026 | $7.99 | 619 | 88% | 846 | — | Early Access, Simulation, Crime, Co-op |

## 二合 / Merge（人工种子）

人工种子 8 款；Steam 没有稳定的二合标签，不能代表全市场。
对比 2026-12-03：新进 0，掉榜 0。

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Merge & Blade | Feb 27, 2023 | $9.99 | 122 | 76% | 0 | 0 · +0 | Strategy, Puzzle, Match 3, 2D |
| 2 | Suika Game | Jul 26, 2026 | $2.99 | 168 | 90% | 35 | 0 · +0 | Casual, Party Game, Puzzle, Falling Blocks |
| 3 | Merge Maestro | Jun 19, 2025 | $3.99 | 388 | 93% | 1 | 0 · +0 | Roguelike Deckbuilder, Strategy, Roguelike, Arcade |
| 4 | ‎My Suika – Kyo’s Fruit Merge | Nov 29, 2023 | $0.99 | 1,748 | 92% | 8 | 0 · -1 | Casual, Simulation, Strategy, Puzzle |
| 5 | Merge Donut | Aug 7, 2024 | 免费 | 48 | 47% | 124 | 0 · +0 | Simulation, Incremental, Hidden Object, 2D |
| 6 | Merge Castle: Mansion Puzzles | Dec 9, 2025 | 免费 | 15 | 66% | 9 | 0 · +0 | Casual, Adventure, Puzzle, Exploration |
| 7 | Fortress Merge | Sep 4, 2026 | 免费 | 37 | 48% | 0 | 0 · +0 | Roguelite, Tower Defense, Auto Battler, Strategy |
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
