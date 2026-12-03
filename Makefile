# GameIntel — 本地开发入口
# 只用 Python 标准库，不依赖第三方包。

PYTHON ?= python3
PORT ?= 8000
SITE_DIR := .local/site

.PHONY: help test build serve check clean collect media candidates research export minigame casual daily install-daily

help:
	@echo "make test       运行全部单元测试"
	@echo "make build      生成静态站到 $(SITE_DIR)"
	@echo "make serve      构建并在 http://localhost:$(PORT) 预览"
	@echo "make check      compileall + 测试 + 构建（提交前跑这个）"
	@echo "make collect    本地跑一次云端采集（会写入 data/history）"
	@echo "make media      给 Steam / Google Play / itch 新游补齐官方封面（写入 data/media/index.json）"
	@echo "make candidates 收集 PocketGamer / MobileGamer 待审图片候选（写入 data/media/candidates.json）"
	@echo "make research   生成 Steam 卡牌/构筑/策略市场简报（写入 reports/）"
	@echo "make export     生成 Steam 研究包给 OpenCode（写入 exports/）"
	@echo "make minigame   生成小程序三消/二合研究包给 OpenCode（写入 exports/）"
	@echo "make casual     生成 Steam 休闲/三消/二合/模拟经营榜位包（写入 exports/）"
	@echo "make daily      生成今日一份日报（数据部分，写入 reports/）"
	@echo "make install-daily 安装 09:00 的每日报告 timer"
	@echo "make clean      删除构建产物和 __pycache__"

test:
	$(PYTHON) -m unittest discover -s tests -v

build:
	$(PYTHON) -m gameintel.site_build --output $(SITE_DIR)

serve: build
	@echo "预览：http://localhost:$(PORT)  （Ctrl+C 停止）"
	$(PYTHON) -m http.server -d $(SITE_DIR) $(PORT)

check:
	$(PYTHON) -m compileall -q gameintel tests
	$(PYTHON) -m unittest discover -s tests
	$(PYTHON) -m gameintel.site_build --output $(SITE_DIR)

collect:
	$(PYTHON) -m gameintel.cloud

media:
	$(PYTHON) -m gameintel.media_sync

candidates:
	$(PYTHON) -m gameintel.media_candidates

research:
	$(PYTHON) -m gameintel.research --track steam-strategy

export:
	$(PYTHON) -m gameintel.export --track steam-strategy

minigame:
	$(PYTHON) -m gameintel.minigame

casual:
	$(PYTHON) -m gameintel.steam_casual

daily:
	$(PYTHON) -m gameintel.daily

install-daily:
	mkdir -p ~/.config/systemd/user
	cp deploy/systemd/gameintel-daily.* ~/.config/systemd/user/
	systemctl --user daemon-reload
	systemctl --user enable --now gameintel-daily.timer

clean:
	rm -rf $(SITE_DIR)
	find gameintel tests -name __pycache__ -type d -prune -exec rm -rf {} +
