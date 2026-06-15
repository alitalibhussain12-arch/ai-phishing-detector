import sqlite3
from pathlib import Path
from datetime import datetime

DB_FILE = Path(__file__).resolve().parents[1] / "phishguard_history.db"


def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn


def initialize_db() -> None:
    DB_FILE.parent.mkdir(parents=True, exist_ok=True)
    conn = get_connection()
    try:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS analysis_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT NOT NULL,
                sender TEXT,
                subject TEXT,
                result TEXT NOT NULL,
                score REAL NOT NULL,
                risk_level TEXT NOT NULL,
                reasons TEXT
            )
            """
        )
        conn.commit()
    finally:
        conn.close()


def save_analysis(sender: str, subject: str, result: str, score: float, risk_level: str, reasons: str) -> None:
    conn = get_connection()
    try:
        conn.execute(
            "INSERT INTO analysis_history (timestamp, sender, subject, result, score, risk_level, reasons) VALUES (?, ?, ?, ?, ?, ?, ?)",
            (datetime.utcnow().isoformat(), sender, subject, result, score, risk_level, reasons)
        )
        conn.commit()
    finally:
        conn.close()


def fetch_history(limit: int = 50) -> list[dict]:
    conn = get_connection()
    try:
        rows = conn.execute(
            "SELECT id, timestamp, sender, subject, result, score, risk_level, reasons FROM analysis_history ORDER BY id DESC LIMIT ?",
            (limit,)
        ).fetchall()
        return [dict(row) for row in rows]
    finally:
        conn.close()
