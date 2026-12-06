-- Goal Tracker: SQLite schema
-- Matches the Flask app built on 28 October (goal-tracker/ folder, lowcode-project repo).
-- Dates are stored as ISO text (YYYY-MM-DD); timestamps as 'YYYY-MM-DD HH:MM:SS' (UTC).
-- Foreign keys only work when each connection runs: PRAGMA foreign_keys = ON;

-- ------------------------------------------------------------------ users
CREATE TABLE IF NOT EXISTS users (
    id            INTEGER PRIMARY KEY,
    name          TEXT NOT NULL CHECK (length(name) BETWEEN 1 AND 100),
    email         TEXT NOT NULL UNIQUE CHECK (length(email) <= 254),
    password_hash TEXT NOT NULL,            -- scrypt: "<salt hex>$<digest hex>"
    created_at    TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- ------------------------------------------------------------------ goals
CREATE TABLE IF NOT EXISTS goals (
    id             INTEGER PRIMARY KEY,
    user_id        INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    title          TEXT NOT NULL,
    description    TEXT NOT NULL,           -- max 50 words (checked in the app)
    start_date     TEXT NOT NULL,
    end_date       TEXT NOT NULL CHECK (end_date > start_date),
    acceptance_pct REAL NOT NULL DEFAULT 0 CHECK (acceptance_pct BETWEEN 0 AND 50),
    share_level    TEXT NOT NULL DEFAULT 'private'
                   CHECK (share_level IN ('private', 'summary', 'full')),
    status         TEXT NOT NULL DEFAULT 'active',
    created_at     TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_goals_user ON goals(user_id);

-- ---------------------------------------------------------------- metrics
-- A goal can track several things (e.g. weekly distance and long-run length).
CREATE TABLE IF NOT EXISTS metrics (
    id           INTEGER PRIMARY KEY,
    goal_id      INTEGER NOT NULL REFERENCES goals(id) ON DELETE CASCADE,
    name         TEXT NOT NULL,
    unit         TEXT NOT NULL,
    direction    TEXT NOT NULL CHECK (direction IN ('increase', 'decrease')),
    aggregation  TEXT NOT NULL CHECK (aggregation IN ('sum', 'latest')),
    start_value  REAL NOT NULL DEFAULT 0,
    final_target REAL NOT NULL CHECK (final_target > 0),
    is_primary   INTEGER NOT NULL DEFAULT 0 CHECK (is_primary IN (0, 1))
);
CREATE INDEX IF NOT EXISTS idx_metrics_goal ON metrics(goal_id);
-- Exactly one primary metric per goal, enforced by the database.
CREATE UNIQUE INDEX IF NOT EXISTS one_primary_per_goal
    ON metrics(goal_id) WHERE is_primary = 1;

-- ---------------------------------------------------------- plan_versions
-- Version 1 is the original plan and is never overwritten.
-- Revising a goal (new end date or target) adds version 2, 3, ...
CREATE TABLE IF NOT EXISTS plan_versions (
    id           INTEGER PRIMARY KEY,
    metric_id    INTEGER NOT NULL REFERENCES metrics(id) ON DELETE CASCADE,
    version_no   INTEGER NOT NULL CHECK (version_no >= 1),
    end_date     TEXT NOT NULL,
    final_target REAL NOT NULL CHECK (final_target > 0),
    reason       TEXT NOT NULL,
    created_at   TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    UNIQUE (metric_id, version_no)
);

-- --------------------------------------------------------- weekly_targets
CREATE TABLE IF NOT EXISTS weekly_targets (
    id              INTEGER PRIMARY KEY,
    plan_version_id INTEGER NOT NULL REFERENCES plan_versions(id) ON DELETE CASCADE,
    week_start      TEXT NOT NULL,
    target_value    REAL NOT NULL,
    description     TEXT NOT NULL DEFAULT '',  -- required when the user saves a plan
    UNIQUE (plan_version_id, week_start)
);

-- ---------------------------------------------------------------- entries
-- Daily progress. One value per metric per day; weeks are rolled up from these
-- (sum for running totals such as miles, latest for readings such as weight).
CREATE TABLE IF NOT EXISTS entries (
    id         INTEGER PRIMARY KEY,
    metric_id  INTEGER NOT NULL REFERENCES metrics(id) ON DELETE CASCADE,
    entry_date TEXT NOT NULL,
    value      REAL NOT NULL CHECK (value >= 0),
    note       TEXT NOT NULL DEFAULT '' CHECK (length(note) <= 200),
    UNIQUE (metric_id, entry_date)
);

-- ------------------------------------------------------------ friendships
-- Mutual: a friendship only counts once the addressee accepts it.
CREATE TABLE IF NOT EXISTS friendships (
    id           INTEGER PRIMARY KEY,
    requester_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    addressee_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    status       TEXT NOT NULL DEFAULT 'pending'
                 CHECK (status IN ('pending', 'accepted', 'declined', 'revoked')),
    created_at   TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CHECK (requester_id <> addressee_id),
    UNIQUE (requester_id, addressee_id)
);

-- --------------------------------------------------------------- comments
CREATE TABLE IF NOT EXISTS comments (
    id         INTEGER PRIMARY KEY,
    goal_id    INTEGER NOT NULL REFERENCES goals(id) ON DELETE CASCADE,
    author_id  INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    body       TEXT NOT NULL CHECK (length(body) BETWEEN 1 AND 1000),
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_comments_goal ON comments(goal_id);

-- --------------------------------------------------------------- feedback
-- Messages sent through the /contact form.
CREATE TABLE IF NOT EXISTS feedback (
    id         INTEGER PRIMARY KEY,
    name       TEXT NOT NULL,
    email      TEXT NOT NULL,
    message    TEXT NOT NULL,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- ------------------------------------------------------------------ views
-- Current (latest) plan version for each metric.
CREATE VIEW IF NOT EXISTS current_plans AS
SELECT pv.*
FROM plan_versions pv
WHERE pv.version_no = (SELECT MAX(version_no) FROM plan_versions
                       WHERE metric_id = pv.metric_id);

-- Target vs actual per week, on the current plan.
CREATE VIEW IF NOT EXISTS weekly_progress AS
SELECT g.id            AS goal_id,
       g.title         AS goal,
       m.id            AS metric_id,
       m.name          AS metric,
       m.unit,
       wt.week_start,
       wt.target_value AS target,
       CASE m.aggregation
         WHEN 'sum' THEN (SELECT SUM(e.value) FROM entries e
                          WHERE e.metric_id = m.id
                            AND e.entry_date BETWEEN wt.week_start
                                AND date(wt.week_start, '+6 days'))
         ELSE (SELECT e.value FROM entries e
               WHERE e.metric_id = m.id
                 AND e.entry_date BETWEEN wt.week_start
                     AND date(wt.week_start, '+6 days')
               ORDER BY e.entry_date DESC LIMIT 1)
       END             AS actual
FROM goals g
JOIN metrics m        ON m.goal_id = g.id
JOIN current_plans cp ON cp.metric_id = m.id
JOIN weekly_targets wt ON wt.plan_version_id = cp.id;
