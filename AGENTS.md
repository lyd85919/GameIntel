# GameIntel agent guide
- Goal: Chinese, evidence-based game industry intelligence for mini games, casual mobile and Steam indie/small games. Prioritize practical product research, not a raw link aggregator.
- Before editing read docs/G1.4.md (daily data contract), docs/G1.6.md (quality gate), docs/G1.7.md (UI/skills migration) and applicable skills under .agents/skills.
- Daily editorial agents read intel-research, intel-editor and source-audit; only create today's issue, never edit code or prior issues. Explicitly fetch these files when running remotely; automatic skill discovery is not assumed.
- UI agents read web-design and web-development; use references/GameBrief as baseline, retain static JSON, local-only preferences and existing archival workflows. Never expose unprocessed RSS, invented images/scores or credentials. Separate publication date and issue date.
- Run relevant tests and actual browser checks at 1366x768 and 390x844; report unverified checks. Preserve existing data, no breaking schema changes without an explicit migration. Prefer atomic commits and verify deployed version separately.
- Update skills only from observed failures, reproducible tests or user-approved design decisions; log changes in docs/skill-changelog.md. Daily tasks cannot self-modify skills.

- For image work read .agents/skills/image-acquisition/SKILL.md and docs/G1.8.md. Keep reviewed media separate; no automatic external image publication.

- For overseas casual game discovery read .agents/skills/game-discovery/SKILL.md and docs/G1.9-radar.md; daily task still writes only the current daily issue.

- G2.0: read docs/G2.0.md and config/radar_scope.json for discovery scope. Mechanism research uses .agents/skills/game-mechanism-research/SKILL.md. No cross-repository publication until the user specifies and approves destination.

- Product archive: read docs/G2.1.md; identity and joins must be evidence-based, preserve observations, never infer cross-platform merges by name or invent release dates. Research state is browser-local until an explicit research pipeline is implemented.

- For market research, read `exports/*.json` and `docs/OPENCODE.md`; use only pack fields, cite game ids and URLs, separate facts/proxies/inferences, and never invent sales, revenue, retention or wishlists.
