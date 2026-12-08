-- LUT Study Site v2 D1 Initial Schema

CREATE TABLE IF NOT EXISTS dynamic_courses (
  id TEXT PRIMARY KEY,
  code TEXT NOT NULL,
  name_zh TEXT NOT NULL,
  name_en TEXT NOT NULL DEFAULT '',
  category TEXT NOT NULL,
  archetype TEXT NOT NULL DEFAULT 'stem',
  term TEXT NOT NULL DEFAULT '',
  school TEXT NOT NULL DEFAULT 'LUT',
  status TEXT NOT NULL DEFAULT 'active',
  summary TEXT NOT NULL DEFAULT '',
  author TEXT NOT NULL DEFAULT '匿名同学',
  ip_hash TEXT NOT NULL DEFAULT '',
  reviewed INTEGER NOT NULL DEFAULT 0,
  created_at TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_dynamic_courses_status ON dynamic_courses (status, created_at DESC);
CREATE INDEX IF NOT EXISTS idx_dynamic_courses_reviewed ON dynamic_courses (reviewed, created_at DESC);

CREATE TABLE IF NOT EXISTS dynamic_chapters (
  id TEXT PRIMARY KEY,
  course_id TEXT NOT NULL,
  chapter TEXT NOT NULL,
  title TEXT NOT NULL,
  tldr TEXT NOT NULL DEFAULT '',
  body_md TEXT NOT NULL DEFAULT '',
  author TEXT NOT NULL DEFAULT '匿名同学',
  ip_hash TEXT NOT NULL DEFAULT '',
  reviewed INTEGER NOT NULL DEFAULT 0,
  created_at TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_dynamic_chapters_course ON dynamic_chapters (course_id, created_at DESC);
CREATE INDEX IF NOT EXISTS idx_dynamic_chapters_reviewed ON dynamic_chapters (reviewed, created_at DESC);

CREATE TABLE IF NOT EXISTS uploads (
  id TEXT PRIMARY KEY,
  course_id TEXT NOT NULL,
  chapter TEXT NOT NULL DEFAULT '',
  title TEXT NOT NULL DEFAULT '',
  tldr TEXT NOT NULL DEFAULT '',
  body_md TEXT NOT NULL DEFAULT '',
  author TEXT NOT NULL DEFAULT '匿名同学',
  files_json TEXT NOT NULL DEFAULT '[]',
  total_bytes INTEGER NOT NULL DEFAULT 0,
  ip_hash TEXT NOT NULL DEFAULT '',
  reviewed INTEGER NOT NULL DEFAULT 0,
  created_at TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_uploads_course ON uploads (course_id, created_at DESC);
CREATE INDEX IF NOT EXISTS idx_uploads_reviewed ON uploads (reviewed, created_at DESC);
CREATE INDEX IF NOT EXISTS idx_uploads_created ON uploads (created_at);

CREATE TABLE IF NOT EXISTS comments (
  id TEXT PRIMARY KEY,
  target_key TEXT NOT NULL,
  parent_id TEXT NOT NULL DEFAULT '',
  quote_author TEXT NOT NULL DEFAULT '',
  quote_snippet TEXT NOT NULL DEFAULT '',
  author TEXT NOT NULL DEFAULT '匿名同学',
  body TEXT NOT NULL,
  delete_token_hash TEXT NOT NULL,
  ip_hash TEXT NOT NULL DEFAULT '',
  reviewed INTEGER NOT NULL DEFAULT 0,
  created_at TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_comments_target ON comments (target_key, created_at ASC);
CREATE INDEX IF NOT EXISTS idx_comments_reviewed ON comments (reviewed, created_at DESC);

CREATE TABLE IF NOT EXISTS reports (
  id TEXT PRIMARY KEY,
  item_type TEXT NOT NULL,
  item_id TEXT NOT NULL,
  reason TEXT NOT NULL,
  detail TEXT NOT NULL DEFAULT '',
  ip_hash TEXT NOT NULL DEFAULT '',
  status TEXT NOT NULL DEFAULT 'open',
  reviewed INTEGER NOT NULL DEFAULT 0,
  created_at TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_reports_status ON reports (status, created_at DESC);
CREATE INDEX IF NOT EXISTS idx_reports_reviewed ON reports (reviewed, created_at DESC);

CREATE TABLE IF NOT EXISTS sync_profiles (
  sync_key TEXT PRIMARY KEY,
  payload_json TEXT NOT NULL,
  updated_at INTEGER NOT NULL,
  created_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS rate_limits (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  ip_hash TEXT NOT NULL,
  action TEXT NOT NULL,
  created_at INTEGER NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_rate_limits_lookup ON rate_limits (ip_hash, action, created_at);

CREATE TABLE IF NOT EXISTS banned_ips (
  ip_hash TEXT PRIMARY KEY,
  reason TEXT NOT NULL DEFAULT '',
  created_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS site_settings (
  key TEXT PRIMARY KEY,
  value TEXT NOT NULL,
  updated_at TEXT NOT NULL DEFAULT ''
);

INSERT OR IGNORE INTO site_settings (key, value, updated_at) VALUES
  ('passcode_enabled', '0', '2026-12-08T00:00:00.000Z'),
  ('r2_baseline_bytes', '688905642', '2026-12-08T00:00:00.000Z'),
  ('r2_uploads_bytes', '0', '2026-12-08T00:00:00.000Z');
