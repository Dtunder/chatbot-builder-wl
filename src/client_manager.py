import sqlite3
import uuid
import json
import os

DB_PATH = os.getenv("DB_PATH", "clients.db")

def _get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.execute('''
        CREATE TABLE IF NOT EXISTS clients (
            id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            config TEXT
        )
    ''')
    conn.commit()
    return conn

def create_client(name: str, config: dict = None) -> str:
    client_id = str(uuid.uuid4())
    config_str = json.dumps(config or {})

    with _get_conn() as conn:
        conn.execute(
            "INSERT INTO clients (id, name, config) VALUES (?, ?, ?)",
            (client_id, name, config_str)
        )
        conn.commit()

    return client_id

def get_client(client_id: str) -> dict:
    with _get_conn() as conn:
        cursor = conn.execute("SELECT id, name, config FROM clients WHERE id = ?", (client_id,))
        row = cursor.fetchone()

        if not row:
            return None

        return {
            "id": row[0],
            "name": row[1],
            "config": json.loads(row[2]) if row[2] else {}
        }

def list_clients() -> list:
    with _get_conn() as conn:
        cursor = conn.execute("SELECT id, name, config FROM clients")
        return [
            {
                "id": row[0],
                "name": row[1],
                "config": json.loads(row[2]) if row[2] else {}
            }
            for row in cursor.fetchall()
        ]
