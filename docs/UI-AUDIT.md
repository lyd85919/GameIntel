# UI 审计 — 2026-12-01

## 范围与方法

- 代码：`main` @ `088d4b4`（开发脚手架之后）
- 构建：`make build`，静态站输出到 `.local/site`
- 数据：真实 `data.json`——简讯 19 条、雷达 29 条、产品 32 款、来源 21 个
- 浏览器：Chromium headless，1366×768 与 390×844，`deviceScaleFactor=1`
- 截图：
  - `docs/screenshots/ui-audit-2026-12-01-1366.png`
  - `docs/screenshots/ui-audit-2026-12-01-390.png`

## 总体判断

基础比预期扎实：布局、响应式、`aria-*`、`localStorage` 书签/已读、安全 DOM、`100dvh` 都已经处理过，**不需要重做**。主要提升空间不在“好不好看”，而在：

1. 信息层级（侧边栏分组、卡片元数据、稀疏内容）；
2. 状态设计（加载 / 空 / 错误）；
3. 移动端可发现性（横向栏目栏、筛选器）；
4. CSS 的叠加式维护成本。

## 问题清单

### P1 — 建议下一轮就改

| ID | 位置 | 现象 | 建议 |
|---|---|---|---|
| P1-1 | `style.css` `.nav-group`、`app.js:159` | “产品研究 / 专题分析 / 个人工作区”是分组标签，但视觉上和可点击的导航项几乎一样 | 分组标签改为更小、大写/字距、加顶部间距或分隔线；不可点击的标签不要用和导航项相同的左对齐缩进 |
| P1-2 | `app.js:61` | 4 张卡片全部显示“来源日期未知”，重复且占位 | `published_at` 为空时不要渲染 `.card-time`；详情面板里保留“发布：未知”即可 |
| P1-3 | `style.css` `.content` / `app.js:191` | 本期只有 4 条，1366 宽下约 60% 是空白；市场覆盖默认折叠 | 条目少时把“本期市场覆盖”展开成紧凑覆盖条（3 个市场 + 来源数）；空白区给一个到“海外新品雷达 / 产品档案库”的入口，不造数据 |
| P1-4 | `style.css` `.catbar` | 390 宽下栏目横向滚动，没有渐变/滚动提示，末尾栏目容易被忽略 | 加左右渐隐遮罩 + `scroll-snap`；当前栏目在加载时滚入可视区 |
| P1-5 | `app.js:59`、`style.css:272` | 分类颜色只出现在小标签上，卡片左侧 2px 边框仍是 `--muted` | 左侧边框使用 `--cat-color`，让列表可以按颜色快速扫读；颜色只做辅助，不替代文字 |

### P2 — 体验与维护性

| ID | 位置 | 现象 | 建议 |
|---|---|---|---|
| P2-6 | `app.js:203`、`style.css` `.empty` | 加载只有一行“读取情报中…”，空态/错误只有文字 | 加载态用 2–3 个骨架卡片；空态给图标、原因和“切换栏目/日期”入口；错误态加“重试”按钮 |
| P2-7 | `style.css:11` `--font-body` | 字体栈只有 Inter / Noto Sans SC / Source Han Sans / system-ui，Windows 可能缺前两者 | 追加 `"Microsoft YaHei", "PingFang SC", "Hiragino Sans GB"`；或自托管子集字体（会增加体积，非必须） |
| P2-8 | `style.css:1-856` 与 `857-893` | 后半段是 G1.7 覆盖层，同一个选择器多处重复；文件头注释仍写“GameBrief / 服务端注入” | 分批合并为“tokens → base → layout → components → responsive”；先删确认无用的 `.mock-*`、`.importance` 等 |
| P2-9 | `site/index.html:11` | 品牌标题里混入版本号 `G2.1` | 品牌保持 `Game Intel · 游戏情报中心`，版本移到 topbar meta 或 footer |
| P2-10 | `style.css:870-873` | 601–999px 区间三个 select + 搜索框容易换行拥挤 | ≤900px 折叠成“筛选”按钮 + 抽屉/展开层；或固定两行布局 |
| P2-11 | `style.css:884` | 书签按钮 28px、栏目 chip 30–32px，触控偏小 | 触控目标至少 36px，关键操作争取 40–44px；视觉尺寸可保持紧凑，用 padding 扩大命中区 |
| P2-12 | `site/index.html` `<head>` | 有 title/theme-color，缺 description、OG/Twitter 卡片 | 补 meta description、og:title/description/url、twitter:card，方便分享 |
| P2-13 | `app.js:159` | 计数为 0 的栏目（商业化、研究收藏）和普通栏目同样醒目 | 0 计数保留但降低对比度；或在无内容时显示“暂无”而不是数字 0 |

### P3 — 可选

- `app.js:191` 的市场覆盖 `<details>` 在条目少时默认展开。
- `app.js:196` 移动端底栏文案可缩短，“收藏仅本浏览器”放到 tooltip。
- 卡片 `hover` 只有边框变化，可加 1px 位移或背景微亮（保持 `prefers-reduced-motion` 兼容）。
- 统一“来源日期未知 / 平台待核实 / 厂商待核实”的未知态视觉，不要各写各的。

## 设计 token 建议

在不改变现有暗色气质的前提下，把散落的值收拢：

| 类别 | 建议值 |
|---|---|
| 间距 | 4 / 8 / 12 / 16 / 24 |
| 字号 | 11 caption · 12 meta · 13 body · 15 card title · 17 section · 22 stat |
| 圆角 | 4 chip · 6 card · 8 panel |
| 颜色角色 | `bg` / `surface` / `surface-raised` / `border` / `text` / `text-muted` / `accent` + 分类色 |
| 状态 | hover（accent 55%）· focus-visible（2px accent）· active（accent 22%）· read（降对比）· saved（yellow） |

当前 G1.7 覆盖层的 `--fg-dim:#a0acc6` 对比度已经够用，不建议再调暗；`--muted` 只做边框，不承载正文。

## 组件清单

1. `NavGroup`：不可点击的分组标签
2. `CatChip`：栏目 + 计数 + 激活态
3. `MarketChip`
4. `BriefCard`：top meta / title / tags / foot / detail
5. `CoverageStrip`：市场覆盖 + 来源数
6. `EmptyState` / `SkeletonCard`
7. `FilterBar`：桌面一行、移动端抽屉
8. `FooterStatus`

## 实施顺序

1. **Quick wins**：P1-1、P1-2、P1-3、P1-5（不动布局，一个提交）
2. **移动端**：P1-4、P2-10（栏目栏渐隐 + 筛选折叠）
3. **状态与可访问性**：P2-6、P2-11
4. **维护性**：P2-7、P2-8、P2-9、P2-12

每一步都跑：

```bash
make check
python3 -m http.server -d .local/site 8000
```

并在 1366×768 / 390×844 重新截图，确认没有横向溢出。

## 验收标准

- 1366×768 与 390×844 截图均无明显布局破损；
- 390 宽无横向滚动（栏目栏自身滚动除外）；
- 键盘 Tab 能到达所有交互元素，`focus-visible` 可见；
- 不新增假数据、假封面、假统计；
- `make check` 通过；
- 未处理字段继续显示“未知/待核实”，不隐藏成 0。

## 实施记录

- 2026-12-02：P1-1 ~ P1-5 已实现。
  - 侧边栏分组标签改为小号、加字距、带分隔线；
  - 无 `published_at` 的卡片不再显示“来源日期未知”；
  - 新增“本期覆盖”条，以及条目较少时的“继续看看”入口；
  - 移动端栏目栏增加渐隐遮罩、scroll-snap，并自动滚入当前栏目；
  - 卡片左侧边框使用分类色。
- 验证：`make check`、`node --check site/app.js`、Chromium 1366×768 / 390×844 截图。
- 截图：
  - `docs/screenshots/ui-p1-2026-12-02-1366.png`
  - `docs/screenshots/ui-p1-2026-12-02-390.png`

