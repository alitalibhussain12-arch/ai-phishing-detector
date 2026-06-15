import os
import sqlite3
from pathlib import Path
from phishguard.app.models import DB_FILE, get_connection, initialize_db, save_analysis, fetch_history


def test_database_initializes_and_saves_record(tmp_path, monkeypatch):
    temp_db = tmp_path / "test_history.db"
    monkeypatch.setattr("phishguard.app.models.DB_FILE", temp_db)
    initialize_db()
    save_analysis("sender@example.com", "Sample", "SAFE", 0.0, "Low", "[]")
    records = fetch_history()
    assert len(records) == 1
    assert records[0]["sender"] == "sender@example.com"
    assert records[0]["result"] == "SAFE"


def test_get_connection_uses_sqlite(tmp_path, monkeypatch):
    temp_db = tmp_path / "test_connection.db"
    monkeypatch.setattr("phishguard.app.models.DB_FILE", temp_db)
    conn = get_connection()
    assert isinstance(conn, sqlite3.Connection)
    conn.close()
