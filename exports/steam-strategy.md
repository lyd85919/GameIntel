# Steam 卡牌 / 构筑 / 策略 — 本地分析包

- 生成：2026-12-14T15:37:36+00:00
- 快照：`data/research/steam/2026-12-14.json`（2026-12-14）
- 游戏：23 款；相关内容：27 条

## 怎么用

```sh
git pull
```

把 `exports/steam-strategy.json` 交给 OpenCode，让它按 `docs/OPENCODE.md` 的规则分析；
或者直接问：**“基于这个研究包，分析卡牌/构筑赛道的机会与风险，所有数字必须引用包内字段。”**

## 口径

- 当前在线是抓取时刻快照，不是峰值，也不等于销量。
- 评价数是累计值；近 30 天评价来自商店页摘要。
- 没有愿望单、销量、留存、收入等非公开数据。
- 样本由人工种子 + 本地情报中的 Steam 链接组成，不代表全市场。
- 价格按 Steam 美区美元显示。

对比 2026-12-04：新进 0，掉榜 0。

## 失败 / 停用样本（人工录入，待复核）

| 游戏 | 结局 | 时间 | 证据 |
| --- | --- | --- | --- |
| Artifact | 停止开发 | 2021 | [来源](https://en.wikipedia.org/wiki/Artifact_(video_game)) |
| Crucible | 停运 | 2020 | [来源](https://en.wikipedia.org/wiki/Crucible_(video_game)) |
| Battleborn | 服务器关闭 | 2021 | [来源](https://en.wikipedia.org/wiki/Battleborn) |

这些是人工样本，不是市场统计；引用前先核对来源。

## 游戏

| 游戏 | 发行 | 价格 | 评价 | 好评率 | 当前在线 | 评价增量 | 标签 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Balatro | Feb 20, 2024 | $14.99 | 106,450 | 98% | 6,545 | +208 | Card Game, Roguelike, Roguelike Deckbuilder, Deckbuilding, Singleplayer |
| Slay the Spire | Jan 23, 2019 | $6.24 | 77,780 | 97% | 8,073 | +75 | Roguelike Deckbuilder, Card Game, Card Battler, Roguelike, Deckbuilding |
| Inscryption | Oct 19, 2021 | $4.99 | 77,542 | 96% | 4,469 | +140 | Card Battler, Card Game, Story Rich, Deckbuilding, Horror |
| Monster Train | May 21, 2020 | $24.99 | 12,287 | 96% | 121 | +2 | Card Battler, Roguelite, Card Game, Deckbuilding, Turn-Based Tactics |
| Dicey Dungeons | Aug 13, 2019 | $14.99 | 6,334 | 89% | 46 | +3 | Roguelike Deckbuilder, Card Battler, Deckbuilding, Roguelite, Roguelike |
| Wildfrost | Apr 12, 2023 | $19.99 | 5,385 | 91% | 49 | +5 | Card Battler, Roguelike Deckbuilder, Difficult, Card Game, Turn-Based Tactics |
| Luck be a Landlord | Jan 6, 2023 | $9.99 | 5,366 | 94% | 114 | +3 | Roguelike Deckbuilder, Deckbuilding, Roguelite, Strategy, Procedural Generation |
| Griftlands | Jun 1, 2021 | $19.99 | 5,307 | 93% | 69 | +2 | Card Battler, Roguelite, Deckbuilding, Choices Matter, RPG |
| Backpack Hero | Nov 14, 2023 | $19.99 | 4,139 | 87% | 95 | +4 | Replay Value, Inventory Management, Turn-Based, Roguelike Deckbuilder, Deckbuilding |
| Ring of Pain | Oct 15, 2020 | $19.99 | 1,510 | 92% | 24 | +0 | Dungeon Crawler, Card Game, Roguelite, Turn-Based, Roguelike |
| Attack of the Astrals | Nov 26, 2026 | $11.99 | 185 | 98% | 33 | +67 | Strategy, Turn-Based Tactics, Turn-Based Combat, Turn-Based Strategy, Roguelike |
| Plink Lab | Dec 3, 2026 | $3.24 | 170 | 75% | 56 | +122 | Incremental, Idler, Economy, Physics, Capitalism |
| Astral Throne II: Age of the Phoenix | Nov 26, 2026 | $19.99 | 46 | 82% | 2 | +7 | Tactical RPG, Turn-Based Tactics, Roguelite, Party-Based RPG, RPG |
| Mirrorbane | Nov 26, 2026 | $19.99 | 46 | 84% | 13 | +12 | Early Access, Party-Based RPG, Roguelike Deckbuilder, Card Battler, Roguelite |
| Bloomies | Dec 2, 2026 | $6.99 | 17 | 100% | 4 | — | Desktop Companion, Auto Battler, Idler, Creature Collector, Incremental |
| Tileland | Nov 30, 2026 | $3.99 | — | — | 0 | — | Action, Adventure, Strategy, Card Game, Turn-Based Strategy |
| Possessed Kingdom | Dec 3, 2026 | $12.99 | — | — | 0 | — | Roguelike Deckbuilder, Auto Battler, Turn-Based Strategy, Base Building, Strategy |
| Noblefold: Kingdoms of Chance | Dec 3, 2026 | $2.99 | — | — | 1 | — | Roguelike Deckbuilder, Card Game, Gambling, Deckbuilding, Management |
| Heroic Gambit | Dec 1, 2026 | $9.99 | — | — | 0 | — | Roguelite, Action RPG, Platformer, Procedural Generation, Philosophical |
| Pegs & Sorcery | Dec 1, 2026 | $9.59 | — | — | 0 | — | Deckbuilding, Roguelite, Roguelike, Pinball, Turn-Based Combat |
| Micro Generals | Dec 2, 2026 | $4.99 | — | — | 0 | — | Action, Strategy, Auto Battler, Tower Defense, 2D Platformer |
| Dicebound | Nov 30, 2026 | $4.79 | — | — | 0 | — | Strategy, Roguelike, Roguelike Deckbuilder, Pixel Graphics, Retro |
| unchess | Dec 1, 2026 | $4.99 | — | — | 0 | — | Casual, Strategy, Board Game, Turn-Based Strategy, Turn-Based Tactics |

## 相关内容

- [Possessed Kingdom融合卡牌经济与战术路线](https://store.steampowered.com/app/4254920/Possessed_Kingdom/) — Steam · 2026-12-04
- [Paw Fort融合二合塔防与波次构筑](https://apps.apple.com/au/app/paw-fort-merge-defense/id6836167607) — App Store · 2026-12-04
- [Noblefold将二十一点规则与王国经营结合](https://store.steampowered.com/app/4546890/Noblefold_Kingdoms_of_Chance/) — Steam · 2026-12-04
- [Micro Generals采用单线推进的横版即时战术](https://store.steampowered.com/app/5262660/Micro_Generals/) — Steam · 2026-12-03
- [独立构筑游戏移动移植收入获得新估算](https://mobilegamer.biz/the-indie-games-quietly-making-millions-on-mobile/) — Mobilegamer.biz · 2026-12-03
- [unchess将国际象棋扩展为规则变体对战](https://store.steampowered.com/app/5356700/unchess/) — Steam · 2026-12-02
- [Gemspire: Tower Defense · 宝石选取＋迷宫塔防](https://apps.apple.com/ca/app/gemspire-tower-defense/id6837476235) — App Store · 2026-12-02
- [ダンジョンストア クレーンで仕入れます！ · 抓取战斗＋经营](https://apps.apple.com/au/app/%E3%83%80%E3%83%B3%E3%82%B8%E3%83%A7%E3%83%B3%E3%82%B9%E3%83%88%E3%82%A2-%E3%82%AF%E3%83%AC%E3%83%BC%E3%83%B3%E3%81%A7%E4%BB%95%E5%85%A5%E3%82%8C%E3%81%BE%E3%81%99/id6830035729) — App Store · 2026-12-02
- [Kingdomforge: Reinos Nórdicos · 战斗预演＋命运干预](https://apps.apple.com/be/app/kingdomforge-reinos-n%C3%B3rdicos/id6829627194) — App Store · 2026-12-02
- [Basketball Club: Scout & Draft · 球员选秀＋阵容经营](https://apps.apple.com/au/app/basketball-club-scout-draft/id6822079435) — App Store · 2026-12-02
- [Kingdom Manager · 人才经营＋竞技配置](https://apps.apple.com/au/app/kingdom-manager/id6471895357) — App Store · 2026-12-02
- [Pegs & Sorcery以弹珠碰撞生成卡牌资源](https://store.steampowered.com/app/4735720/Pegs_Sorcery/) — Steam · 2026-12-02
- [Heroic Gambit提供六种职业的动作肉鸽](https://store.steampowered.com/app/4706050/Heroic_Gambit/) — Steam · 2026-12-02
- [Tileland 将骰子分配与棋盘规则构筑结合](https://store.steampowered.com/app/4192180/Tileland/) — Steam · 2026-12-01
- [Dice of the Abyss: Roguelite · 骰子牌型＋风险构筑](https://apps.apple.com/be/app/dice-of-the-abyss-roguelite/id6839053835) — App Store · 2026-12-01
- [Slab Lab: Card Grading Idle · 卡片鉴定＋放置经营](https://apps.apple.com/au/app/slab-lab-card-grading-idle/id6827618781) — App Store · 2026-12-01
- [Idle Universe Drill · 星球破坏＋装备成长](https://play.google.com/store/apps/details?gl=fi&hl=en&id=com.TechTreeGames.IdleUniverseDrill) — Google Play · 2026-12-01
- [Roll & Merge: Farm GO · 骰子走格＋农场合成](https://play.google.com/store/apps/details?id=com.outfit7.farmmerge) — Google Play · 2026-12-01
- [Dream Merge Cards 将卡片堆叠与订单合成结合](https://play.google.com/store/apps/details?id=com.hitappsgames.dmc) — Google Play · 2026-12-01
- [Dicebound 用骰子积分与护符构筑驱动风险决策](https://store.steampowered.com/app/5321090/Dicebound/) — Steam · 2026-12-01
- [SupaMerge · 方块合成＋自动防御](https://apps.apple.com/hk/app/supamerge/id6478190898?platform=ipad) — App Store · 2026-11-30
- [Sol Cesto · 概率选行＋规则构筑](https://play.google.com/store/apps/details?id=com.snapbreak.solcesto) — Google Play · 2026-11-30
- [Mirrorbane 采用五人共享牌组的战术构筑](https://store.steampowered.com/app/4679490/Mirrorbane/) — Steam · 2026-11-29
- [Field Day 全球上线并加入组队模式](https://mobilegamer.biz/new-game-digest-digimon-alysion-monster-hunter-rise-field-day-cruise-chefs-more/) — Mobilegamer.biz · 2026-11-29
- [Everything is Crab 移植移动端](https://www.pocketgamer.biz/new-release-roundup-monster-hunter-rise-netflix-digimon-alysion-field-day-and-more/) — PocketGamer.biz · 2026-11-29
- [Attack of the Astrals 用移动直接触发攻击](https://store.steampowered.com/app/3991790/Attack_of_the_Astrals/) — Steam · 2026-11-29
- [Astral Throne II 将传统战棋与局内构筑结合](https://store.steampowered.com/app/4084400/Astral_Throne_II_Age_of_the_Phoenix/) — Steam · 2026-11-29

## 建议追问

- 直接同类里，哪些是长线运营，哪些是一次性内容型？
- Roguelike 是默认答案，还是可替换的结构？
- 评价数高但当前在线低的样本，说明了什么？
- 价格带与评价数/当前在线之间有没有可观察的关系？
- Co-op / PvP 样本很少时，这是空白还是伪需求？
- 新品（2026）与成熟作品相比，早期信号应该怎么看？

## 已知缺口

- 只有单日快照；趋势需要连续 2–4 周。
- 没有失败/停运样本时，结论会偏乐观。
- Steam 标签不能完全代表核心玩法。
- 缺少愿望单、销量、留存、退款率。
