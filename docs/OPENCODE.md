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
| `reports/steam-strategy-YYYY-MM-DD.md` | 云端生成的 Steam 市场简报 |
| `reports/minigame-match3-YYYY-MM-DD.md` | 云端生成的小程序榜位简报 |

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
