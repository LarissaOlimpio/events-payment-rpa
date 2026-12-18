CREATE TABLE IF NOT EXISTS reconciliations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    payment_id TEXT NOT NULL,
    status TEXT NOT NULL,
    executed_at TEXT NOT NULL
);