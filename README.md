# GameIntel

游戏情报资源中心。研究微信/抖音小游戏、休闲手游和 Steam 独立/中小体量游戏；积累可追溯的历史市场数据，服务品类研究和自媒体图表。

当前阶段：G0.2 云端采集底座。详见 [G0 合同](docs/G0.md)。

```sh
python -m gameintel init
python -m unittest discover -s tests -v
```

Python 3.11+，仅标准库。无 AI/API 密钥依赖。首版开放三个公开 RSS 的链接索引，其他待核验来源保持禁用；没有第三方正文转载。GitHub Actions 可执行测试；合入 main 后支持每 6 小时运行及手动触发，只有已验证且允许公开发布的来源才会采集并写入 data/history。无需常开本地电脑。

[云端工作流说明](docs/G0.md#G02-云端执行)

网页 MVP 位于 `site/`，构建命令 `python -m gameintel.site_build --output .local/site`。GitHub Pages 选择 GitHub Actions 发布方式。

## 研究简报

```sh
make research
```

生成 `reports/steam-strategy-YYYY-MM-DD.md`：Steam 卡牌/构筑/策略样本、公开评价与当前在线、样本内观察和数据缺口。单日快照不是趋势；至少连续 2–4 周才有意义。

## 本地分析包

```sh
make export       # Steam 卡牌/构筑/策略
make minigame     # 小程序三消/二合
make casual       # Steam 休闲/三消/二合/模拟经营
```

生成 `exports/steam-strategy.json`、`exports/minigame-match3.json` 和 `exports/steam-casual.json`（以及同名 `.md`）。本地 `git pull` 后交给 OpenCode 分析，规则见 [docs/OPENCODE.md](docs/OPENCODE.md)。

站点「品类榜」栏目直接读取这些研究包，每天随研究任务更新；从第二份快照开始会显示榜位和评价变化。

研究包还包含人工维护的失败样本和采集时间；快照超过 2 天未更新时，CI 会失败提醒，站点会标记数据过期。

## 每日一份报告

```sh
bin/daily-report          # git pull → 数据部分，不调用 AI
bin/daily-report --ai     # 额外调用本地 OpenCode 写分析（会新建一个对话）
```

产出 `reports/daily-YYYY-MM-DD.md`：今日新增情报、三条赛道的榜位/评价变化、小程序厂商集中度、失败样本、数据缺口。默认只有数据部分；加 `--ai` 才会追加 AI 分析。数字来自研究包，AI 只写解释。

安装每天 09:00 的定时任务：

```sh
make install-daily
systemctl --user list-timers gameintel-daily.timer
```

跑完会弹桌面通知；日志在 `reports/daily-run.log`。
