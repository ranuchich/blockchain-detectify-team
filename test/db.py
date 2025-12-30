import sqlite3
from pathlib import Path

DB_PATH = Path("idvault.db")

def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS identities (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        national_id TEXT NOT NULL,
        hash TEXT NOT NULL UNIQUE,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """)
    conn.commit()
    conn.close()

def insert_identity(name: str, national_id: str, hash_hex: str):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO identities(name, national_id, hash)
        VALUES (?, ?, ?)
    """, (name, national_id, hash_hex))
    conn.commit()
    conn.close()

def find_by_hash(hash_hex: str):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT * FROM identities WHERE hash = ?", (hash_hex,))
    row = cur.fetchone()
    conn.close()
    return row

def list_all():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT * FROM identities ORDER BY created_at DESC")
    rows = cur.fetchall()
    conn.close()
    return rows