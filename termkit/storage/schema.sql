CREATE TABLE IF NOT EXISTS actions (
    id TEXT PRIMARY KEY,
    type TEXT NOT NULL,
    module TEXT NOT NULL,
    payload TEXT NOT NULL, -- JSON payload
    reversible INTEGER NOT NULL DEFAULT 0, -- boolean 0 or 1
    status TEXT NOT NULL, -- 'DONE', 'UNDONE'
    timestamp REAL NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_actions_timestamp ON actions(timestamp DESC);
