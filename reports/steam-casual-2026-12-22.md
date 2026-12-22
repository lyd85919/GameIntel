# Steam 休闲 / 三消 / 二合 / 模拟经营 — 本地分析包

- 生成：2026-12-22T07:31:33+00:00
- 快照日期：2026-12-22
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
| 三消 / Match 3 | Valve Top Sellers | 15 | 1,787 | 880 | 93% | 54 |
| Cozy / 放松 | Valve Top Sellers | 15 | 9,084 | 3,657 | 93% | 771 |
| 模拟经营 / Management | Valve Top Sellers | 10 | 16,076 | 18,047 | 96% | 5,594 |
| 二合 / Merge（人工种子） | 人工种子 | 8 | — | 86 | 83% | 1 |

## 三消 / Match 3

Valve 标签 Top Sellers 前 15 名；该标签全量 1,787 款。
对比 2026-12-21：新进 2，掉榜 2。

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Gems of War - Puzzle RPG | Nov 20, 2014 | 免费 | 4,897 | 75% | 717 | ▲2 · +0 | Free to Play, Match 3, Puzzle, Card Game |
| 2 | Titanium Court | Apr 23, 2026 | $9.89 | 1,366 | 94% | 25 | ▼1 · +2 | Surreal, Funny, Match 3, Tower Defense |
| 3 | sobosuba | Aug 14, 2026 | $3.99 | 962 | 98% | 208 | ▲2 · +4 | Falling Blocks, Physics, Match 3, Puzzle |
| 4 | Lumines Arise | Nov 11, 2025 | $27.99 | 880 | 93% | 10 | 0 · +0 | Puzzle, Falling Blocks, Emotional, Singleplayer |
| 5 | Chuzzle 2 | Dec 12, 2026 | $14.99 | 133 | 100% | 33 | ▼3 · +2 | Match 3, Casual, Puzzle, Roguelite |
| 6 | MARVEL Puzzle Quest | Dec 5, 2013 | 免费 | 2,742 | 62% | 159 | 0 · +0 | Puzzle, Match 3, Free to Play, Superhero |
| 7 | Sherlock: Hidden Object & Match-3 Mystery | Jul 28, 2025 | 免费 | 366 | 66% | 82 | ▲2 · +1 | Casual, Puzzle, Hidden Object, Match 3 |
| 8 | Zuma Deluxe | Aug 30, 2006 | $0.99 | 2,881 | 95% | 599 | 0 · +2 | Match 3, Puzzle, Arcade, 2D |
| 9 | Dogpile | Dec 10, 2025 | $5.99 | 835 | 96% | 16 | ▲5 · +0 | Roguelike Deckbuilder, Physics, Card Game, Hand-drawn |
| 10 | Bejeweled® 3 | Dec 7, 2010 | $0.99 | 4,068 | 95% | 318 | 0 · +1 | Puzzle, Casual, Match 3, Singleplayer |
| 11 | POPUCOM | Jun 1, 2025 | $12.99 | 365 | 93% | 36 | ▼4 · +0 | Co-op, Adventure, Platformer, Match 3 |
| 12 | Might & Magic: Clash of Heroes - Definitive Edition | Jul 20, 2023 | $8.99 | 456 | 80% | 11 | ▲3 · +1 | Strategy, RPG, Puzzle, Turn-Based Strategy |
| 13 | Chuzzle Deluxe | Aug 30, 2006 | $0.99 | 1,531 | 93% | 54 | ▼2 · +2 | Casual, Puzzle, Match 3, Cute |
| 14 | Shanhai Phantasm | Nov 24, 2026 | 免费 | 269 | 78% | 54 | — | Pixel Graphics, RPG, Match 3, Free to Play |
| 15 | Gunspell 2 – Match 3 Puzzle RPG | Dec 11, 2020 | 免费 | 164 | 59% | 6 | — | Casual, RPG, Match 3, PvP |

## Cozy / 放松

Valve 标签 Top Sellers 前 15 名；该标签全量 9,084 款。
对比 2026-12-21：新进 2，掉榜 2。

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Dressmaker | Sep 21, 2026 | $11.99 | 24,530 | 99% | 7,630 | 0 · +80 | Crafting, Design & Illustration, Cozy, Job Simulator |
| 2 | Abyssal Lapidary | Dec 9, 2026 | $15.83 | 1,527 | 87% | 5,285 | 0 · +77 | Job Simulator, Lovecraftian, Crafting, Shop Keeper |
| 3 | ReStory: Chill Electronics Repairs | Aug 6, 2026 | $14.99 | 8,852 | 96% | 1,151 | 0 · +24 | Job Simulator, Cozy, Management, Economy |
| 4 | Sandcastle | Dec 15, 2026 | $6.99 | 704 | 95% | 318 | ▲2 · +63 | Sandbox, Casual, Relaxing, Simulation |
| 5 | Brick by Brick: Tidy Up the Small Town! | Oct 15, 2026 | $4.95 | 1,097 | 87% | 1,815 | 0 · +20 | Casual, Simulation, Incremental, Organizing |
| 6 | Hello Kitty Island Adventure | Jan 30, 2025 | $19.99 | 6,631 | 93% | 776 | ▲1 · +5 | Cozy, Open World, Cute, Adventure |
| 7 | TROLLHEIM: GNOMES | Dec 7, 2026 | $24.99 | 711 | 87% | 538 | ▼3 · +22 | Early Access, Exploration, Sandbox, PvE |
| 8 | Paralives | May 25, 2026 | $31.99 | 15,623 | 90% | 459 | 0 · +3 | Life Sim, Character Customization, Simulation, Building |
| 9 | Palia | Mar 25, 2024 | 免费 | 28,192 | 88% | 2,164 | ▲6 · +6 | Free to Play, Multiplayer, Life Sim, Cozy |
| 10 | PowerWash Simulator | Jul 14, 2022 | $9.99 | 38,710 | 97% | 742 | ▲2 · +1 | Casual, Cleaning, Relaxing, Simulation |
| 11 | Dice Hoarder | Nov 13, 2026 | $4.79 | 2,609 | 97% | 771 | ▼2 · +25 | Casual, Organizing, Relaxing, Collectathon |
| 12 | Can 'Em All | Oct 31, 2026 | $5.59 | 3,657 | 97% | 759 | ▼1 · +32 | Incremental, Simulation, Action, Strategy |
| 13 | Cozy Game Restoration | Nov 4, 2026 | $11.99 | 663 | 79% | 190 | ▲1 · +14 | Cleaning, Cozy, Inventory Management, Casual |
| 14 | Quadrillion Carrots | Dec 3, 2026 | $5.99 | 1,372 | 89% | 1,614 | — | Incremental, Collectathon, First-Person, Cleaning |
| 15 | Tiny Bookshop | Aug 7, 2025 | $11.99 | 5,357 | 96% | 268 | — | Cozy, Management, Life Sim, Relaxing |

## 模拟经营 / Management

Valve 标签 Top Sellers 前 10 名；该标签全量 16,076 款。
对比 2026-12-21：新进 0，掉榜 5。
已排除 5 款标签噪声，原始快照未删除：NBA 2K27（标签：Sports）；Stellaris（标签：Grand Strategy）；Crusader Kings III（标签：Grand Strategy）；Umamusume: Pretty Derby（标签：Sports）；Against the Storm（标签：Grand Strategy）

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Dressmaker | Sep 21, 2026 | $11.99 | 24,530 | 99% | 7,630 | 0 · +80 | Crafting, Design & Illustration, Cozy, Job Simulator |
| 3 | Schedule I | Mar 24, 2025 | $11.99 | 206,893 | 97% | 7,160 | 0 · +70 | Simulation, Crime, Co-op, Management |
| 4 | RimWorld | Oct 17, 2018 | $27.99 | 121,521 | 97% | 20,672 | ▲1 · +37 | Colony Sim, Base Building, Survival, Strategy |
| 5 | American Truck Simulator | Feb 2, 2016 | $4.99 | 96,835 | 97% | 4,462 | ▼3 · +20 | Automobile Sim, Driving, Open World, Simulation |
| 7 | Probably Stolen - Cyberpunk Shopkeeper Sim | Oct 28, 2026 | $17.99 | 10,449 | 97% | 27,008 | ▼1 · +48 | Shop Keeper, Simulation, Trading, Cyberpunk |
| 8 | Jurassic World Evolution 3 | Oct 21, 2025 | $29.99 | 8,162 | 93% | 1,126 | 0 · +8 | Simulation, Dinosaurs, Strategy, Sandbox |
| 11 | ReStory: Chill Electronics Repairs | Aug 6, 2026 | $14.99 | 8,852 | 96% | 1,151 | 0 · +24 | Job Simulator, Cozy, Management, Economy |
| 12 | Planet Zoo 2 | Oct 13, 2026 | $39.99 | 4,790 | 68% | 1,848 | ▲3 · +14 | Simulation, Strategy, Sandbox, Casual |
| 13 | Cities: Skylines II | Oct 24, 2023 | $34.99 | 35,681 | 58% | 6,726 | ▼3 · +13 | City Builder, Simulation, Building, Sandbox |
| 15 | MechWarrior 5: Mercenaries | May 26, 2021 | $7.49 | 11,565 | 85% | 965 | ▼1 · +6 | Mechs, Simulation, FPS, Action |

## 二合 / Merge（人工种子）

人工种子 8 款；Steam 没有稳定的二合标签，不能代表全市场。
对比 2026-12-21：新进 0，掉榜 0。

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Merge & Blade | Feb 27, 2023 | $9.99 | 122 | 76% | 0 | 0 · +0 | Strategy, Puzzle, Match 3, 2D |
| 2 | Suika Game | Jul 26, 2026 | $2.99 | 177 | 90% | 25 | 0 · +0 | Casual, Party Game, Puzzle, Falling Blocks |
| 3 | Merge Maestro | Jun 19, 2025 | $2.39 | 388 | 93% | 0 | 0 · +0 | Roguelike Deckbuilder, Roguelike, Arcade, Strategy |
| 4 | ‎My Suika – Kyo’s Fruit Merge | Nov 29, 2023 | $0.99 | 1,748 | 92% | 6 | 0 · +0 | Casual, Simulation, Strategy, Puzzle |
| 5 | Merge Donut | Aug 7, 2024 | 免费 | 50 | 50% | 0 | 0 · +0 | Simulation, Incremental, Hidden Object, 2D |
| 6 | Merge Castle: Mansion Puzzles | Dec 9, 2025 | 免费 | 16 | 62% | 6 | 0 · +0 | Casual, Adventure, Puzzle, Exploration |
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
