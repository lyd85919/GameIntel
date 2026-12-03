# Steam 休闲 / 三消 / 二合 / 模拟经营 — 本地分析包

- 生成：2026-12-03T05:29:34+00:00
- 快照日期：2026-12-03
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
| 三消 / Match 3 | Valve Top Sellers | 15 | 1,752 | 1,128 | 93% | 73 |
| Cozy / 放松 | Valve Top Sellers | 15 | 7,828 | 2,122 | 95% | 1,131 |
| 模拟经营 / Management | Valve Top Sellers | 15 | 15,047 | 22,342 | 95% | 7,168 |
| 二合 / Merge（人工种子） | 人工种子 | 8 | — | 85 | 83% | 5 |

## 三消 / Match 3

Valve 标签 Top Sellers 前 15 名；该标签全量 1,752 款。
首期快照，暂无对比；下次采集后开始计算变化。

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Gems of War - Puzzle RPG | Nov 20, 2014 | 免费 | 4,889 | 75% | 583 | — | Free to Play, Match 3, Puzzle, Card Game |
| 2 | Puzzle Quest: Immortal Edition | Sep 18, 2025 | $11.99 | 537 | 77% | 19 | — | Casual, Action, Puzzle, Match 3 |
| 3 | sobosuba | Aug 14, 2026 | $3.99 | 905 | 98% | 230 | — | Falling Blocks, Physics, Match 3, Puzzle |
| 4 | Heartspell: Horizon Academy | Nov 21, 2025 | $9.99 | 129 | 96% | 5 | — | Story Rich, Visual Novel, Dating Sim, Romance |
| 5 | MARVEL Puzzle Quest | Dec 5, 2013 | 免费 | 2,742 | 62% | 292 | — | Puzzle, Match 3, Free to Play, Superhero |
| 6 | Titanium Court | Apr 23, 2026 | $14.99 | 1,337 | 94% | 44 | — | Surreal, Funny, Match 3, Tower Defense |
| 7 | Zuma Deluxe | Aug 30, 2006 | $0.99 | 2,844 | 95% | 586 | — | Match 3, Puzzle, Arcade, 2D |
| 8 | Bejeweled® 3 | Dec 7, 2010 | $0.99 | 4,036 | 95% | 421 | — | Puzzle, Casual, Match 3, Singleplayer |
| 9 | Puzzle Quest 3 | May 30, 2023 | 免费 | 920 | 53% | 45 | — | RPG, Match 3, Strategy, Puzzle |
| 10 | Lumines Arise | Nov 11, 2025 | $27.99 | 877 | 93% | 13 | — | Puzzle, Falling Blocks, Emotional, Singleplayer |
| 11 | Chuzzle Deluxe | Aug 30, 2006 | $0.99 | 1,512 | 93% | 73 | — | Casual, Puzzle, Match 3, Cute |
| 12 | Pastry Pile Up | Nov 30, 2026 | $6.79 | 13 | 100% | 6 | — | Decorating, Match 3, Shop Keeper, Puzzle |
| 13 | Jixo 7: Furry Friends Collector's Edition | Dec 2, 2026 | $7.99 | — | — | 4 | — | Casual, Point & Click, Puzzle, Hidden Object |
| 14 | Zuma's Revenge! | Sep 15, 2009 | $0.99 | 1,561 | 94% | 194 | — | Casual, Action, Singleplayer, Puzzle |
| 15 | Sherlock: Hidden Object & Match-3 Mystery | Jul 28, 2025 | 免费 | 360 | 66% | 78 | — | Casual, Puzzle, Hidden Object, Match 3 |

## Cozy / 放松

Valve 标签 Top Sellers 前 15 名；该标签全量 7,828 款。
首期快照，暂无对比；下次采集后开始计算变化。

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Dressmaker | Sep 21, 2026 | $11.99 | 22,335 | 99% | 11,861 | — | Crafting, Design & Illustration, Cozy, Job Simulator |
| 2 | SHRED A BILLION | Nov 24, 2026 | $5.59 | 2,288 | 96% | 1,866 | — | Casual, Incremental, Idler, Co-op |
| 3 | Book Nook | Dec 1, 2026 | $7.99 | 122 | 92% | 285 | — | Casual, Puzzle, 3D, Colorful |
| 4 | Hello Kitty Island Adventure | Jan 30, 2025 | $19.99 | 6,555 | 93% | 1,217 | — | Cozy, Open World, Cute, Adventure |
| 5 | Reshine | Nov 26, 2026 | $7.99 | 1,600 | 95% | — | — | Cleaning, Relaxing, Casual, Atmospheric |
| 6 | Apple Crumble | Dec 2, 2026 | $8.99 | 46 | 69% | 106 | — | Adventure, Story Rich, Mystery, Walking Simulator |
| 7 | Orion Blue | Nov 29, 2026 | $15.29 | 125 | 80% | 556 | — | Cozy, Life Sim, Pixel Graphics, Fishing |
| 8 | Ski-E-O! Ski Resort Tycoon | Nov 12, 2026 | $19.99 | 940 | 97% | 924 | — | Early Access, Management, Simulation, Building |
| 9 | Brick by Brick: Tidy Up the Small Town! | Oct 15, 2026 | $4.95 | 1,903 | 90% | 2,090 | — | Casual, Simulation, Incremental, Online Co-Op |
| 10 | Roll for Order: Sort Every Set! | Dec 1, 2026 | $5.39 | 23 | 100% | 340 | — | Organizing, Relaxing, Cozy, Casual |
| 11 | Can 'Em All | Oct 30, 2026 | $6.99 | 3,130 | 97% | 1,111 | — | Simulation, Incremental, Action, Strategy |
| 12 | Heartopia | Jan 16, 2026 | 免费 | 8,922 | 62% | 5,159 | — | Free to Play, Life Sim, Multiplayer, Cute |
| 13 | Palia | Mar 25, 2024 | 免费 | 28,017 | 88% | 3,289 | — | Free to Play, Multiplayer, Life Sim, Cozy |
| 14 | Dice Hoarder | Nov 13, 2026 | $5.99 | 2,122 | 97% | 1,152 | — | Casual, Organizing, Relaxing, Collectathon |
| 15 | ReStory: Chill Electronics Repairs | Aug 6, 2026 | $19.99 | 8,619 | 95% | 858 | — | Job Simulator, Cozy, Management, Singleplayer |

## 模拟经营 / Management

Valve 标签 Top Sellers 前 15 名；该标签全量 15,047 款。
首期快照，暂无对比；下次采集后开始计算变化。

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Barotrauma | Mar 13, 2023 | $17.49 | 29,289 | 95% | 7,168 | — | Co-op, Multiplayer, Survival, Submarine |
| 2 | Umamusume: Pretty Derby | Jun 24, 2025 | 免费 | 43,845 | 93% | 12,833 | — | Anime, Horses, Cute, Free to Play |
| 3 | Cities: Skylines II | Oct 24, 2023 | $49.99 | 35,463 | 58% | 5,168 | — | City Builder, Simulation, Building, Sandbox |
| 4 | NBA 2K27 | Sep 3, 2026 | $31.50 | 2,033 | 55% | 8,059 | — | Sports, Simulation, 3D, Basketball |
| 5 | Dressmaker | Sep 21, 2026 | $11.99 | 22,342 | 99% | 11,861 | — | Crafting, Design & Illustration, Cozy, Job Simulator |
| 6 | Stellaris | May 9, 2016 | $14.99 | 77,249 | 85% | 9,550 | — | Space, Strategy, Grand Strategy, Sci-fi |
| 7 | Zombies Aren't Real | Nov 13, 2026 | $9.99 | 3,309 | 95% | 3,611 | — | Strategy, Tower Defense, Outbreak Sim, Zombies |
| 8 | RimWorld | Oct 17, 2018 | $27.99 | 121,056 | 97% | 18,773 | — | Colony Sim, Base Building, Survival, Strategy |
| 9 | Crusader Kings III | Sep 1, 2020 | $49.99 | 51,242 | 90% | 13,583 | — | Strategy, Medieval, Grand Strategy, Simulation |
| 10 | Planet Zoo 2 | Oct 13, 2026 | $49.99 | 4,550 | 67% | 3,246 | — | Simulation, Strategy, Sandbox, Casual |
| 11 | The Last Caretaker | Nov 6, 2025 | $27.99 | 9,665 | 86% | 2,789 | — | Early Access, Survival, Crafting, Base Building |
| 12 | Hotel Architect | May 14, 2026 | $20.99 | 991 | 96% | 958 | — | Simulation, Management, Building, City Builder |
| 13 | Probably Stolen - Cyberpunk Shopkeeper Sim | Oct 28, 2026 | $19.99 | 10,273 | 97% | 15,363 | — | Shop Keeper, Simulation, Trading, Cyberpunk |
| 14 | Schedule I | Mar 24, 2025 | $19.99 | 206,067 | 97% | 6,384 | — | Simulation, Crime, Co-op, Management |
| 15 | Waterpark Simulator | Jul 31, 2026 | $9.87 | 10,817 | 96% | 1,631 | — | Simulation, Multiplayer, Management, Co-op |

## 二合 / Merge（人工种子）

人工种子 8 款；Steam 没有稳定的二合标签，不能代表全市场。
首期快照，暂无对比；下次采集后开始计算变化。

| 名次 | 游戏 | 发行 | 价格 | 评价 | 好评率 | 在线 | 较上期 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Merge & Blade | Feb 27, 2023 | $9.99 | 122 | 76% | 1 | — | Strategy, Puzzle, Match 3, 2D |
| 2 | Suika Game | Jul 26, 2026 | $2.99 | 168 | 90% | 19 | — | Casual, Party Game, Puzzle, Falling Blocks |
| 3 | Merge Maestro | Jun 19, 2025 | $3.99 | 388 | 93% | 3 | — | Roguelike Deckbuilder, Strategy, Roguelike, Arcade |
| 4 | ‎My Suika – Kyo’s Fruit Merge | Nov 29, 2023 | $0.99 | 1,749 | 92% | 7 | — | Casual, Simulation, Strategy, Puzzle |
| 5 | Merge Donut | Aug 7, 2024 | 免费 | 48 | 47% | 109 | — | Simulation, Incremental, Hidden Object, 2D |
| 6 | Merge Castle: Mansion Puzzles | Dec 9, 2025 | 免费 | 15 | 66% | 8 | — | Casual, Adventure, Puzzle, Exploration |
| 7 | Fortress Merge | Sep 4, 2026 | 免费 | 37 | 48% | 1 | — | Roguelite, Tower Defense, Auto Battler, Strategy |
| 8 | Merge Together : Multiplayer Suika Game | Nov 8, 2024 | $0.99 | 27 | 92% | 0 | — | Racing, PvE, Incremental, Puzzle |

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
