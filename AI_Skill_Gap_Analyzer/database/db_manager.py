import sqlite3
import json
from pathlib import Path
from datetime import datetime, timezone

def _connect(db_path):
    Path(db_path).parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(db_path)
    connection.row_factory = sqlite3.Row
    return connection

def init_db(db_path):
    with _connect(db_path) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS analyses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                filename TEXT NOT NULL,
                created_at TEXT NOT NULL,
                extracted_skills TEXT NOT NULL,
                recommended_roles TEXT NOT NULL,
                skill_gaps TEXT NOT NULL
            )
        """)
        conn.commit()

def save_analysis(db_path, filename, skills, roles, gaps):
    with _connect(db_path) as conn:
        cursor = conn.execute(
            """INSERT INTO analyses
               (filename, created_at, extracted_skills, recommended_roles, skill_gaps)
               VALUES (?, ?, ?, ?, ?)""",
            (
                filename,
                datetime.now(timezone.utc).isoformat(timespec="seconds"),
                json.dumps(skills),
                json.dumps(roles),
                json.dumps(gaps)
            )
        )
        conn.commit()
        return cursor.lastrowid

def get_recent_analyses(db_path, limit=20):
    with _connect(db_path) as conn:
        rows = conn.execute(
            "SELECT * FROM analyses ORDER BY id DESC LIMIT ?", (limit,)
        ).fetchall()
    records = []
    for row in rows:
        item = dict(row)
        item["extracted_skills"] = json.loads(item["extracted_skills"])
        item["recommended_roles"] = json.loads(item["recommended_roles"])
        item["skill_gaps"] = json.loads(item["skill_gaps"])
        records.append(item)
    return records
