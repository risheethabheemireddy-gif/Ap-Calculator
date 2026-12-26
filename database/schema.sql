-- One row per valid calculation (SQLite)
CREATE TABLE IF NOT EXISTS ap_calculations (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    num_terms  INTEGER NOT NULL CHECK (num_terms > 0),
    first_term DOUBLE  NOT NULL,
    last_term  DOUBLE  NOT NULL,
    ap_sum     DOUBLE  NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);
