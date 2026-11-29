PRAGMA foreign_keys=ON;
CREATE TABLE IF NOT EXISTS sources (
  id TEXT PRIMARY KEY, name TEXT NOT NULL, market TEXT NOT NULL,
  homepage TEXT NOT NULL, kind TEXT NOT NULL, endpoint TEXT,
  enabled INTEGER NOT NULL DEFAULT 0 CHECK(enabled IN (0,1)),
  verification TEXT NOT NULL, redistribution TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS news (
  id TEXT PRIMARY KEY, source_id TEXT NOT NULL REFERENCES sources(id),
  source_item_id TEXT, canonical_url TEXT NOT NULL, title TEXT,
  language TEXT, published_at TEXT, collected_at TEXT NOT NULL,
  original_summary TEXT, UNIQUE(source_id,canonical_url),
  UNIQUE(source_id,source_item_id)
);
CREATE TABLE IF NOT EXISTS games (
  id TEXT PRIMARY KEY, name TEXT NOT NULL, first_seen_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS game_platforms (
  game_id TEXT NOT NULL REFERENCES games(id), platform TEXT NOT NULL,
  platform_game_id TEXT NOT NULL, PRIMARY KEY(platform,platform_game_id)
);
CREATE TABLE IF NOT EXISTS taxonomy (
  version INTEGER NOT NULL, dimension TEXT NOT NULL, tag TEXT NOT NULL,
  PRIMARY KEY(version,dimension,tag)
);
CREATE TABLE IF NOT EXISTS game_tags (
  game_id TEXT NOT NULL REFERENCES games(id), version INTEGER NOT NULL,
  dimension TEXT NOT NULL, tag TEXT NOT NULL,
  PRIMARY KEY(game_id,version,dimension,tag),
  FOREIGN KEY(version,dimension,tag) REFERENCES taxonomy(version,dimension,tag)
);
CREATE TABLE IF NOT EXISTS snapshots (
  id INTEGER PRIMARY KEY, source_id TEXT NOT NULL REFERENCES sources(id),
  subject_type TEXT NOT NULL, subject_id TEXT NOT NULL, metric TEXT NOT NULL,
  sample_key TEXT NOT NULL, region TEXT NOT NULL, observed_at TEXT NOT NULL,
  collected_at TEXT NOT NULL, unit TEXT NOT NULL, value REAL,
  quality TEXT NOT NULL CHECK(quality IN ('observed','estimated','missing')),
  CHECK((quality='missing' AND value IS NULL) OR (quality<>'missing' AND value IS NOT NULL)),
  UNIQUE(source_id,subject_type,subject_id,metric,sample_key,region,observed_at,unit)
);
CREATE TABLE IF NOT EXISTS collection_runs (
  id TEXT PRIMARY KEY, source_id TEXT NOT NULL REFERENCES sources(id),
  started_at TEXT NOT NULL, finished_at TEXT, status TEXT NOT NULL,
  error TEXT, item_count INTEGER
);
CREATE INDEX IF NOT EXISTS idx_snapshots_query ON snapshots(metric,subject_id,observed_at);
