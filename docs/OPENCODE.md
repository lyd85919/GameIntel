# 用 OpenCode 分析研究包

云端只负责采集和汇总；分析放在本地 OpenCode 做。

## 拉取

```sh
cd ~/Work/GameIntel-cloud
git pull
```

## 文件

| 文件 | 用途 |
|---|---|
| `exports/steam-strategy.json` | Steam 研究包：游戏、标签、评价、在线、相关内容、问题、缺口 |
| `exports/steam-strategy.md` | 同一份数据的可读版 |
| `exports/minigame-match3.json` | 小程序三消/二合榜位包：微信/抖音、榜位、品类、厂商、变化 |
| `exports/minigame-match3.md` | 同一份数据的可读版 |
| `exports/steam-casual.json` | Steam 休闲包：三消/Cozy/模拟经营/二合的品类榜位、评价、在线 |
| `exports/steam-casual.md` | 同一份数据的可读版 |
| `reports/steam-strategy-YYYY-MM-DD.md` | 云端生成的 Steam 市场简报 |
| `reports/minigame-match3-YYYY-MM-DD.md` | 云端生成的小程序榜位简报 |
| `reports/steam-casual-YYYY-MM-DD.md` | 云端生成的 Steam 休闲品类简报 |

## 变化字段

研究包里的每款游戏都有 `change` 和 `is_new`：

- `change.rank_delta`：正数表示名次上升（5 → 3 记作 +2）；没有上期数据时为 `null`
- `change.reviews_delta`：累计评价数的差；只在上期和本期都有数字时计算
- `change.ccu_delta`：两次抓取时刻的在线差，受时段影响，不等于趋势
- `is_new`：上期不存在、本期新进榜
- 包级 `trend.previous_date` 是用于对比的快照日期；首期快照没有对比，全部为 `null`

不要用 `ccu_delta` 推断日活，也不要把首期的 `null` 当成 0。

## 分析规则

1. **只用包内字段**：游戏数字必须来自 `games[].feedback`；内容必须来自 `content[]`。
2. **区分三类信息**：
   - 事实：Steam 公开数据（评价、在线、发行日期、价格）；
   - 代理：当前在线、评价数、标签；
   - 推断：机会、风险、设计判断，必须标明是推断。
3. **不编造**销量、收入、留存、愿望单、DAU。
4. **新品和成熟作品分开看**：2026 新品不能和 2019–2024 的成熟作品直接比中位数。
5. **每条结论带证据**：引用 `game.id`、`store_url` 或 `content[].url`。
6. **样本偏差要写出来**：种子偏知名作品 + 本地新品，不代表全市场。
7. **小程序榜位**：榜位是代理指标，不是收入/DAU/留存；微信和抖音口径不同，分开分析；Top N 之外不可见。
8. **Steam 品类榜**：名次是 Valve 该标签的 Top Sellers 顺序，只有名次没有金额；标签是玩家投票，会混入相邻品类；二合样本是人工种子，不是全市场。
9. **排除名单**：休闲包按 `exclude_any` 规则排除标签噪声，被排除的游戏写在 `genres[].excluded` 里，原始快照保留，不要当作市场不存在。
10. **失败样本**：`failed_samples` 是人工录入、待复核的案例，不是市场统计；引用前先核对 `source`。
11. **厂商归一**：小程序包有 `publisher_key`；原始 `publisher` 保留，集中度按 `publisher_key` 统计，跨平台不能直接合并。
12. **数据新鲜度**：看 `collection.fetched_at` 和 `snapshot_date`；超过 2 天视为过期，站点和 CI 会标记。

## 建议输出结构

```markdown
# 卡牌/构筑赛道分析

## 结论先行
- ...

## 直接同类
| 游戏 | 机制 | 反馈 | 对我们的意义 |

## 邻近同类
...

## 市场反馈
- 只写包内有的数字，并标注快照/累计口径。

## 机会与风险
- 机会：...
- 风险：...
- 反例/失败样本：...

## 证据
- [游戏名](store_url) — 引用的字段

## 数据缺口
- ...
```

## 提示词模板

```text
读 exports/steam-strategy.json 和 docs/OPENCODE.md。
围绕“卡牌 + 构筑 + Roguelike”的 Steam 赛道做一份分析：
1) 直接/邻近同类矩阵；
2) 市场反馈（只用包内数字，标明口径）；
3) 机会、风险和反例；
4) 每条结论引用 game.id 或 content.url；
5) 单独列出数据缺口。
不要编造销量、收入、留存或愿望单。
```

## 小程序三消/二合提示词

```text
读 exports/minigame-match3.json 和 docs/OPENCODE.md。
围绕“小程序三消/二合”做一份分析：
1) 微信、抖音分开列榜位结构；
2) 消除/二合的厂商集中度、榜位变化；
3) 哪些是老产品，哪些像新游；
4) 机会、风险和反例；
5) 每条结论引用 game.id 或 content.url；
6) 单独列出数据缺口（榜位不是收入/DAU）。
不要编造下载、收入、留存或买量数据。
```

## Steam 休闲品类提示词

```text
读 exports/steam-casual.json 和 docs/OPENCODE.md。
围绕 Steam 的休闲品类做一份分析：
1) 三消、Cozy、模拟经营、二合分开看，不要合并成一个“休闲市场”；
2) 每个品类内，老游戏和新游戏的名次、评价数、在线差多少；
3) 品类之间的重叠（同一游戏出现在多个品类）说明什么；
4) 机会、风险和反例；
5) 每条结论引用 game.id 和品类 key；
6) 单独列出数据缺口：名次不是营收，标签会混入相邻品类，二合是人工种子。
不要用评价数推算销量，也不要编造收入、愿望单或留存。
```
