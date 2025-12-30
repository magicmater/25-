"""Simple SQLite-backed cache for recent identical user queries.

Provides exact-match lookup within a configurable time window (default 24 hours).
This is intentionally small and dependency-free (uses stdlib `sqlite3`).
"""
from __future__ import annotations
import sqlite3
import time
from pathlib import Path
from typing import Optional


class CacheDB:
    def __init__(self, db_path: str | Path = "dodam_cache.db") -> None:
        self.db_path = str(db_path)
        self.conn = sqlite3.connect(self.db_path, check_same_thread=False)
        self._ensure_tables()

    def _ensure_tables(self) -> None:
        cur = self.conn.cursor()
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS cached_responses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id TEXT NOT NULL,
                message TEXT NOT NULL,
                response TEXT NOT NULL,
                created_at INTEGER NOT NULL
            )
            """
        )
        cur.execute("CREATE INDEX IF NOT EXISTS idx_user_message_time ON cached_responses(user_id, message, created_at)")
        self.conn.commit()

    def save(self, user_id: str, message: str, response: str, created_at: Optional[int] = None) -> None:
        ts = int(created_at if created_at is not None else time.time())
        cur = self.conn.cursor()
        cur.execute(
            "INSERT INTO cached_responses (user_id, message, response, created_at) VALUES (?, ?, ?, ?)",
            (user_id, message, response, ts),
        )
        self.conn.commit()

    def get_cached_response(self, user_id: str, message: str, within_hours: int = 24) -> Optional[str]:
        cutoff = int(time.time()) - within_hours * 3600
        cur = self.conn.cursor()
        cur.execute(
            "SELECT response, created_at FROM cached_responses WHERE user_id = ? AND message = ? AND created_at >= ? ORDER BY created_at DESC LIMIT 1",
            (user_id, message, cutoff),
        )
        row = cur.fetchone()
        if row:
            return row[0]
        return None

    def close(self) -> None:
        try:
            self.conn.close()
        except Exception:
            pass


__all__ = ["CacheDB"]
