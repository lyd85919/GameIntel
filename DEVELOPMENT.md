# 本地开发指南

GameIntel 云端版：Python 标准库 + GitHub Actions + GitHub Pages。
不需要常开服务器，也不需要模型/API 密钥。

## 环境

- Python **3.11+**（CI 使用 3.11；本机可以用更高版本，但不要用 3.12+ 才有的语法/标准库特性）
- 无第三方依赖，不需要 venv
- `make` 可选，只是把常用命令包了一层

## 常用命令

```bash
make test     # 运行全部单元测试
make build    # 生成静态站到 .local/site
make serve    # 构建并预览 http://localhost:8000
make check    # compileall + 测试 + 构建（提交前必跑）
make collect  # 本地跑一次采集，会写入 data/history
make media    # 给 Steam / Google Play / itch 新游补齐官方封面，写入 data/media/index.json
make candidates  # 收集 PocketGamer / MobileGamer 待审图片候选，写入 data/media/candidates.json
make research    # 生成 Steam 卡牌/构筑/策略市场简报，写入 reports/
make export      # 生成 Steam 研究包给 OpenCode，写入 exports/
make minigame    # 生成小程序三消/二合研究包给 OpenCode，写入 exports/
make casual      # 生成 Steam 休闲/三消/二合/模拟经营榜位包，写入 exports/
make clean    # 清理构建产物和 __pycache__
```

等价的原始命令：

```bash
python3 -m unittest discover -s tests -v
python3 -m gameintel.site_build --output .local/site
python3 -m http.server -d .local/site 8000
python3 -m gameintel.cloud
```

## 提交流程

```bash
git pull --rebase                 # 采集 bot 每 6 小时会提交 data/history
git switch -c feat/xxx            # 每个改动一个分支
# ... 改代码 ...
make check
git add -A && git commit -m "feat: ..."
git push -u origin feat/xxx       # 或确认后直推 main
```

- 推 `main` 会触发 `pages.yml` 自动发布；
- `collect.yml` 每 6 小时（UTC 00:23/06:23/12:23/18:23）采集并自动提交 `data/history`，所以动手前先 `pull --rebase`；
- `make collect` 也会写 `data/history`，提交前先看 `git diff`。

## 目录

| 路径 | 作用 |
|---|---|
| `gameintel/` | 采集、构建、档案、雷达等纯 Python 逻辑 |
| `site/` | 静态站源文件（`index.html` / `app.js` / `style.css`） |
| `config/` | 来源、分类、雷达范围、产品身份、媒体来源 |
| `data/` | briefs / radar / history / media |
| `docs/` | G0–G2.1 合同与说明 |
| `tests/` | `unittest` 测试与浏览器 smoke |
| `.agents/skills/` | 编辑、研究、来源审计等 agent 技能 |

## 必须遵守的约束

- **数据合同**：先读 `docs/G0.md`；来源必须 `verified` 且 `redistribution=approved` 才允许发布。
- **不提交**原始正文、密钥、SQLite 文件；只提交白名单 `data/history` 等公开数据。
- **不编造**数据：缺失保持空态，估算值与实际值分开，榜单名次不等同收入。
- **schema 变更**必须有显式迁移，不要悄悄改字段。
- **Python 3.11 兼容**：CI 跑的就是 3.11。
- UI 改动按 `AGENTS.md` 在 1366×768 和 390×844 下做浏览器检查。
- agent 改动前读 `AGENTS.md` 与相关 `docs/`、`SKILL.md`。

## 发布链路

1. 推送到 `main`；
2. `pages.yml` 用 `python -m gameintel.site_build --output _site` 构建并部署到 GitHub Pages；
3. `collect.yml` 在定时/手动触发时采集，成功才提交 `data/history`；随后 `python -m gameintel.media_sync` 给商店新游补官方封面并提交 `data/media/index.json`，`python -m gameintel.media_candidates` 收集 PocketGamer / MobileGamer 的待审图片候选并提交 `data/media/candidates.json`。这些步骤失败都不会阻断另一条。
