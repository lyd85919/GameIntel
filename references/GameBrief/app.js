/* Game Intel 前端逻辑。
   六个栏目：今日要闻 / 新游发现 / 市场趋势 / 机制研究 / 商业化 / 研究收藏。
   无框架，纯 ES2017+。 */

(function () {
  "use strict";

  var SECTIONS = [
    { key: "top",       label: "今日要闻" },
    { key: "new_games", label: "新游发现" },
    { key: "market",    label: "市场趋势" },
    { key: "mechanic",  label: "机制研究" },
    { key: "biz",       label: "商业化" },
    { key: "saved",     label: "研究收藏" }
  ];

  var SECTION_COLOR = {
    top:       "--red",
    new_games: "--green",
    market:    "--blue",
    mechanic:  "--magenta",
    biz:       "--orange"
  };

  var state = {
    section: "top",
    stats: { today: 0, bookmarked: 0, total: 0, real_items: 0 },
    sectionCounts: {},
    openIds: {},
    scrollToTop: true
  };

  var el = {
    catbar:        document.getElementById("catbar"),
    list:          document.getElementById("brief-list"),
    empty:         document.getElementById("empty"),
    loading:       document.getElementById("loading"),
    refresh:       document.getElementById("btn-refresh"),
    metaDate:      document.getElementById("meta-date"),
    metaUpdated:   document.getElementById("meta-updated"),
    settingsWrap:  document.getElementById("settings-wrap"),
    settingsBack:  document.getElementById("settings-backdrop"),
    closeSettings: document.getElementById("btn-close-settings"),
    settingsTab:   document.getElementById("settings-tab"),
    statusToday:   document.getElementById("status-today"),
    statusCollect: document.getElementById("status-collect"),
    aboutNote:     document.getElementById("about-note"),
    collectNote:   document.getElementById("collect-note"),
    collectBtn:    document.getElementById("btn-collect"),
    enrichNote:    document.getElementById("enrich-note"),
    enrichBtn:     document.getElementById("btn-enrich")
  };

  /* ---------------------------------------------------------------- utils */
  function esc(value) {
    return String(value == null ? "" : value)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;").replace(/'/g, "&#39;");
  }

  function formatTime(iso) {
    if (!iso) return "—";
    var d = new Date(iso);
    if (isNaN(d.getTime())) return iso;
    var now = new Date();
    var sameDay = d.toDateString() === now.toDateString();
    var hh = String(d.getHours()).padStart(2, "0");
    var mm = String(d.getMinutes()).padStart(2, "0");
    if (sameDay) return "今天 " + hh + ":" + mm;
    var mmdd = String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0");
    return mmdd + " " + hh + ":" + mm;
  }

  function formatDate() {
    var d = new Date();
    var week = ["日", "一", "二", "三", "四", "五", "六"][d.getDay()];
    return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" +
           String(d.getDate()).padStart(2, "0") + " 周" + week;
  }

  function relativeUpdated(iso) {
    if (!iso) return "尚未采集";
    var d = new Date(iso);
    if (isNaN(d.getTime())) return iso;
    var secs = Math.floor((Date.now() - d.getTime()) / 1000);
    if (secs < 0) return formatTime(iso);
    if (secs < 60) return secs + " 秒前";
    if (secs < 3600) return Math.floor(secs / 60) + " 分钟前";
    if (secs < 86400) return Math.floor(secs / 3600) + " 小时前";
    return formatTime(iso);
  }

  /* ---------------------------------------------------------------- fetch */
  function request(url, options) {
    return fetch(url, options).then(function (res) {
      return res.json().catch(function () { return {}; }).then(function (body) {
        if (!res.ok) {
          var msg = body && body.detail ? body.detail : ("HTTP " + res.status);
          throw new Error(typeof msg === "string" ? msg : JSON.stringify(msg));
        }
        return body;
      });
    });
  }

  function loadBriefs() {
    el.loading.hidden = false;
    var params = new URLSearchParams();
    params.set("section", state.section);
    params.set("limit", state.section === "top" ? "5" : "200");
    return request("/api/briefs?" + params.toString())
      .then(function (data) {
        el.loading.hidden = true;
        state.stats = data.stats || state.stats;
        state.sectionCounts = data.section_counts || state.sectionCounts;
        renderSections();
        renderCards(data.items || []);
        renderStats();
        if (state.scrollToTop) {
          document.getElementById("content").scrollTop = 0;
          state.scrollToTop = false;
        }
      })
      .catch(function (err) {
        el.loading.hidden = true;
        el.list.innerHTML = "";
        el.empty.hidden = false;
        el.empty.querySelector(".empty-title").textContent = "加载失败";
        el.empty.querySelector(".empty-sub").textContent = String(err.message || err);
      });
  }

  function refreshAll() {
    return loadBriefs();
  }

  /* ---------------------------------------------------------------- render */
  function renderStats() {
    var stats = state.stats || {};
    el.metaDate.textContent = formatDate();
    el.metaUpdated.textContent = "更新于 " + relativeUpdated(stats.last_updated);
    el.statusToday.textContent = "今日 " + (stats.today != null ? stats.today : 0) + " 条";
    el.statusCollect.textContent = "上次采集 " + relativeUpdated(stats.last_collect);
    el.collectNote.textContent = "上次采集：" +
      (stats.last_collect ? formatTime(stats.last_collect) + "（" + relativeUpdated(stats.last_collect) + "）" : "尚未采集");
    el.aboutNote.textContent =
      "Game Intel · D1 · 共 " + (stats.real_items || 0) + " 条真实情报" +
      (stats.mock_items ? "（另有 " + stats.mock_items + " 条 D0 模拟数据存档）" : "");
    el.enrichNote.textContent =
      "已翻译 " + (stats.enriched || 0) + " / " + (stats.real_items || 0) + " 条";
  }

  function sectionCount(key) {
    var stats = state.stats || {};
    if (key === "saved") return stats.bookmarked || 0;
    if (key === "top") return 0;
    return (state.sectionCounts && state.sectionCounts[key]) || 0;
  }

  function renderSections() {
    el.catbar.innerHTML = SECTIONS.map(function (section) {
      var count = sectionCount(section.key);
      return '<button class="cat-chip' + (state.section === section.key ? " is-active" : "") +
        '" data-section="' + section.key + '">' + esc(section.label) +
        (count ? '<span class="chip-n">' + count + "</span>" : "") + "</button>";
    }).join("");
  }

  function cardHtml(item, index) {
    var section = item.section || "";
    var colorVar = SECTION_COLOR[section] || "--accent";
    var imp = Math.max(1, Math.min(5, Number(item.importance) || 3));
    var open = !!state.openIds[item.id];
    var showCover = !!(item.image_url && (state.section === "new_games" || section === "new_games"));
    var cover = showCover
      ? '<img class="card-cover" src="' + esc(item.image_url) + '" alt="" loading="lazy" ' +
        'referrerpolicy="no-referrer" onerror="this.style.display=\'none\'">'
      : "";
    var rank = state.section === "top" ? '<span class="rank-badge">' + (index + 1) + "</span>" : "";
    var hasZh = !!item.title_zh;
    var displayTitle = hasZh ? item.title_zh : item.title;
    var displaySummary = hasZh && item.summary_zh ? item.summary_zh : item.summary;
    var origTitle = hasZh && item.title_zh !== item.title
      ? '<div class="card-title-orig">' + esc(item.title) + "</div>"
      : "";
    var tags = (item.tags || []).slice(0, 5).map(function (tag) {
      return '<span class="tag-chip">' + esc(tag) + "</span>";
    }).join("");
    var tagsRow = tags ? '<div class="tags-row">' + tags + "</div>" : "";

    var detail = "";
    if (hasZh) {
      if (item.impact_zh) {
        detail += '<div class="detail-block"><div class="detail-label">实际影响</div>' +
          '<div class="detail-text">' + esc(item.impact_zh) + "</div></div>";
      }
      if (item.summary_zh) {
        detail += '<div class="detail-block"><div class="detail-label">中文摘要</div>' +
          '<div class="detail-text">' + esc(item.summary_zh) + "</div></div>";
      }
      if (item.summary) {
        detail += '<div class="detail-block"><div class="detail-label">原文摘要</div>' +
          '<div class="detail-text">' + esc(item.summary) + "</div></div>";
      }
    } else {
      if (item.impact) {
        detail += '<div class="detail-block"><div class="detail-label">实际影响</div>' +
          '<div class="detail-text">' + esc(item.impact) + "</div></div>";
      }
      if (item.summary) {
        detail += '<div class="detail-block"><div class="detail-label">原文摘要</div>' +
          '<div class="detail-text">' + esc(item.summary) + "</div></div>";
      }
    }
    if (item.url) {
      detail += '<div class="detail-block"><div class="detail-label">原文入口</div>' +
        '<a class="detail-link" href="' + esc(item.url) + '" target="_blank" rel="noopener noreferrer">' +
        "打开原文 ↗</a></div>";
    }
    detail += '<div class="detail-meta">id: ' + esc(item.id) + "<br>published: " +
      esc(item.published_at || "—") + " · collected: " + esc(item.collected_at || "—") +
      (item.source_feed ? "<br>feed: " + esc(item.source_feed) : "") + "</div>";

    return (
      '<article class="card' + (open ? " is-open" : "") + (item.read ? " is-read" : "") +
        (showCover ? " has-cover" : "") + '" data-id="' + esc(item.id) + '">' +
        '<div class="card-body">' + cover +
          '<div class="card-main">' +
            '<div class="card-top">' + rank +
              '<span class="cat-tag" style="--cat-color: var(' + colorVar + ')">' +
                esc(item.section_label || "情报") + "</span>" +
              '<span class="importance" style="--imp-color: ' + importanceColor(imp) +
                '" title="重要程度 ' + imp + '/5">' + bars(imp) +
                '<span class="imp-label">' + imp + "/5</span></span>" +
              '<span class="card-time">' + esc(formatTime(item.published_at || item.collected_at)) + "</span>" +
            "</div>" +
            '<h2 class="card-title">' + esc(displayTitle) + "</h2>" + origTitle +
            '<p class="card-summary">' + esc(displaySummary) + "</p>" +
            tagsRow +
            '<div class="card-foot">' +
              '<span class="card-source">' + esc(item.source || "未知来源") +
                (hasZh ? ' <span class="lang-badge is-zh">译</span>' :
                  (item.lang ? ' <span class="lang-badge">' + esc(item.lang.toUpperCase()) + "</span>" : "")) +
              "</span>" +
              '<button class="bookmark-btn' + (item.bookmarked ? " is-on" : "") +
                '" data-bookmark="' + esc(item.id) + '" title="' +
                (item.bookmarked ? "取消收藏" : "收藏") + '">' +
                (item.bookmarked ? "★" : "☆") + "</button>" +
            "</div>" +
          "</div>" +
        "</div>" +
        '<div class="card-detail">' + detail + "</div>" +
      "</article>"
    );
  }

  function importanceColor(level) {
    if (level >= 5) return "var(--red)";
    if (level === 4) return "var(--orange)";
    if (level === 3) return "var(--yellow)";
    if (level === 2) return "var(--cyan)";
    return "var(--fg-dim)";
  }

  function bars(level) {
    var out = "";
    for (var i = 1; i <= 5; i++) out += '<i class="' + (i <= level ? "on" : "") + '"></i>';
    return out;
  }

  function renderCards(items) {
    if (!items.length) {
      el.list.innerHTML = "";
      el.empty.hidden = false;
      el.empty.querySelector(".empty-title").textContent = "这个栏目还没有情报";
      el.empty.querySelector(".empty-sub").innerHTML =
        '点右上角刷新，或到「设置 → 立即采集」拉一次 RSS。';
      return;
    }
    el.empty.hidden = true;
    el.list.innerHTML = items.map(cardHtml).join("");
  }

  /* ---------------------------------------------------------------- events */
  el.catbar.addEventListener("click", function (ev) {
    var chip = ev.target.closest(".cat-chip");
    if (!chip) return;
    state.section = chip.dataset.section;
    state.scrollToTop = true;
    renderSections();
    loadBriefs();
  });

  el.list.addEventListener("click", function (ev) {
    var bm = ev.target.closest("[data-bookmark]");
    if (bm) {
      ev.stopPropagation();
      toggleBookmark(bm.dataset.bookmark);
      return;
    }
    var card = ev.target.closest(".card");
    if (!card) return;
    var id = card.dataset.id;
    if (state.openIds[id]) {
      delete state.openIds[id];
      card.classList.remove("is-open");
    } else {
      state.openIds[id] = true;
      card.classList.add("is-open");
      markRead(id);
    }
  });

  function toggleBookmark(id) {
    var btn = el.list.querySelector('[data-bookmark="' + cssEscape(id) + '"]');
    if (!btn) return;
    var next = !btn.classList.contains("is-on");
    request("/api/briefs/" + encodeURIComponent(id), {
      method: "PATCH",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ bookmarked: next })
    }).then(function () {
      btn.classList.toggle("is-on", next);
      btn.textContent = next ? "★" : "☆";
      btn.title = next ? "取消收藏" : "收藏";
      loadBriefs();
    }).catch(function (err) {
      window.alert("收藏失败：" + err.message);
    });
  }

  function markRead(id) {
    request("/api/briefs/" + encodeURIComponent(id), {
      method: "PATCH",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ read: true })
    }).then(function () {
      var card = el.list.querySelector('.card[data-id="' + cssEscape(id) + '"]');
      if (card) card.classList.add("is-read");
      loadBriefs();
    }).catch(function () { /* 阅读状态失败不打断浏览 */ });
  }

  function cssEscape(value) {
    if (window.CSS && CSS.escape) return CSS.escape(value);
    return String(value).replace(/["\\]/g, "\\$&");
  }

  el.refresh.addEventListener("click", function () {
    el.refresh.classList.add("is-spinning");
    refreshAll().then(function () {
      setTimeout(function () { el.refresh.classList.remove("is-spinning"); }, 400);
    });
  });

  /* -------------------------------------------------- 设置面板 */
  function openSettings() {
    el.settingsWrap.hidden = false;
    el.settingsTab.classList.add("is-active");
    renderStats();
  }

  function closeSettings() {
    el.settingsWrap.hidden = true;
    el.settingsTab.classList.remove("is-active");
  }

  el.settingsBack.addEventListener("click", closeSettings);
  el.closeSettings.addEventListener("click", closeSettings);
  el.settingsTab.addEventListener("click", openSettings);

  document.addEventListener("keydown", function (ev) {
    if (ev.key === "Escape" && !el.settingsWrap.hidden) closeSettings();
  });

  document.getElementById("btn-reload").addEventListener("click", function () {
    window.location.reload();
  });

  el.collectBtn.addEventListener("click", function () {
    if (el.collectBtn.disabled) return;
    el.collectBtn.disabled = true;
    el.collectBtn.textContent = "采集中…";
    request("/api/collect", { method: "POST" })
      .then(function (summary) {
        var inserted = summary.inserted || 0;
        var errors = summary.errors || [];
        el.collectNote.textContent = "刚刚采集完成：新增 " + inserted + " 条" +
          (errors.length ? "，失败 " + errors.length + " 个源" : "");
        if (errors.length) window.alert("部分源采集失败：\n" + errors.join("\n"));
        return refreshAll();
      })
      .catch(function (err) {
        el.collectNote.textContent = "采集失败：" + err.message;
        window.alert("采集失败：" + err.message);
      })
      .then(function () {
        el.collectBtn.disabled = false;
        el.collectBtn.textContent = "采集";
      });
  });

  el.enrichBtn.addEventListener("click", function () {
    if (el.enrichBtn.disabled) return;
    el.enrichBtn.disabled = true;
    el.enrichBtn.textContent = "翻译中…";
    request("/api/enrich", { method: "POST" })
      .then(function (summary) {
        if (summary.skipped) {
          el.enrichNote.textContent = "未翻译：" + summary.skipped;
        } else {
          el.enrichNote.textContent = "刚刚翻译 " + (summary.translated || 0) + " 条" +
            (summary.failed_batches ? "，失败 " + summary.failed_batches + " 批" : "");
        }
        if (summary.errors && summary.errors.length) {
          window.alert("部分条目翻译失败：\n" + summary.errors.join("\n"));
        }
        return refreshAll();
      })
      .catch(function (err) {
        el.enrichNote.textContent = "翻译失败：" + err.message;
      })
      .then(function () {
        el.enrichBtn.disabled = false;
        el.enrichBtn.textContent = "翻译";
      });
  });

  document.getElementById("btn-clear").addEventListener("click", function () {
    if (!window.confirm("确认清空全部情报？此操作不可撤销。")) return;
    request("/api/briefs", { method: "DELETE" }).then(function () {
      state.openIds = {};
      refreshAll();
    });
  });

  /* -------------------------------------------------- 窗口控制（Hyprland） */
  function windowAction(action) {
    request("/api/window?action=" + encodeURIComponent(action))
      .then(function () { return refreshAll(); })
      .catch(function (err) {
        window.alert("窗口操作失败：" + err.message);
      });
  }

  document.getElementById("btn-pin").addEventListener("click", function () {
    windowAction("pin");
  });
  document.getElementById("btn-hide").addEventListener("click", function () {
    windowAction("hide");
  });
  document.getElementById("btn-close").addEventListener("click", function () {
    windowAction("close");
  });

  /* -------------------------------------------------- 启动 */
  function boot() {
    if ("scrollRestoration" in history) history.scrollRestoration = "manual";
    var initial = new URLSearchParams(window.location.search).get("section");
    if (initial && SECTIONS.some(function (s) { return s.key === initial; })) {
      state.section = initial;
    }
    renderSections();
    document.getElementById("content").scrollTop = 0;
    refreshAll();
  }

  boot();
})();
