---
name: image-acquisition
description: Extract, review and display traceable game artwork references for GameIntel.
---
Read docs/G1.8.md and config/media_sources.json. Keep media separate from daily briefs. Match stable product ID and exact official source; never guess URLs, use unrelated roundup art, download or mirror unlicensed assets. RSS candidates are pending review, not public. Prefer explicit press permission; limited editorial preview exceptions must be curated and documented, not described as licensed. Use HTTPS allowlists, reject credentials/nonimage media, preserve exact CDN URLs and provenance. Lazy load only in new games, link to source, remove failed images without placeholder. Test matching, extraction, no-image and error fallback. Revoke entries on request.