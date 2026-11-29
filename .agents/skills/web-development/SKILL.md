---
name: web-development
description: Implement and verify static GameIntel UI and deployment without a local backend.
---

Read AGENTS.md and web-design. Production site/index.html, style.css, app.js consume ./data.json from gameintel/site_build.py. No FastAPI endpoints, Hyprland controls, secret keys or external dependencies. Use textContent or safe DOM APIs; validate HTTP(S) URLs; no raw HTML from data. Saved/read state in localStorage keyed by stable event ID, graceful fallback if storage blocked; not cross-device. Preserve history/date/market/source/search, market snapshots and sources. Run Python unittest, site build, JS syntax check and browser interactions; distinguish local checks, CI, deployment. Do not edit daily archives for UI.

Product library consumes generated products/product_links, never reconstructs identity from titles in the browser. Hash routes must survive direct reload and back navigation; local research markers separate from editorial bookmarks. Verify both layouts and prior sections.
