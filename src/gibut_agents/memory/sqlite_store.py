import sqlite3
import json
from pathlib import Path


class SQLiteStore:
    def __init__(self, path: str):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self._init()

    def _conn(self):
        return sqlite3.connect(self.path)

    def _init(self):
        with self._conn() as con:
            con.execute("""
                CREATE TABLE IF NOT EXISTS predictions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    topic TEXT NOT NULL,
                    domain TEXT NOT NULL,
                    decision TEXT NOT NULL,
                    confidence REAL NOT NULL,
                    reason TEXT NOT NULL,
                    votes_json TEXT NOT NULL,
                    outcome TEXT DEFAULT 'unknown',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

    def save_prediction(self, topic, domain, decision, confidence, reason, votes):
        votes_json = json.dumps(votes, ensure_ascii=False)
        with self._conn() as con:
            cur = con.execute("""
                INSERT INTO predictions(topic, domain, decision, confidence, reason, votes_json)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (topic, domain, decision, confidence, reason, votes_json))
            return cur.lastrowid

    def list_predictions(self, limit=20):
        with self._conn() as con:
            con.row_factory = sqlite3.Row
            rows = con.execute("""
                SELECT id, topic, domain, decision, confidence, outcome, created_at
                FROM predictions
                ORDER BY id DESC
                LIMIT ?
            """, (limit,)).fetchall()
            return [dict(r) for r in rows]

    def resolve_prediction(self, prediction_id, outcome):
        with self._conn() as con:
            con.execute("""
                UPDATE predictions
                SET outcome = ?
                WHERE id = ?
            """, (outcome, prediction_id))
