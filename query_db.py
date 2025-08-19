import sqlite3
from typing import Dict, List, Any

DB_PATH = "music.db"

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    return conn

def get_db_info(query: str, params: tuple) -> List[Dict[str, Any]]:
    conn = get_connection()
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    c.execute(query, params)
    rows = c.fetchall()
    conn.close()
    return [dict(row) for row in rows]

def get_new_albums(limit: int = 10):
    query = "SELECT * FROM new_albums ORDER BY release_date DESC LIMIT ?"
    return get_db_info(query, (limit,))

def get_new_tracks(limit: int = 10):
    query = "SELECT * FROM new_tracks ORDER BY release_date DESC LIMIT ?"
    return get_db_info(query, (limit,))

def get_new_reissues(limit: int = 10):
    query = "SELECT * FROM new_reissues ORDER BY release_date DESC LIMIT ?"
    return get_db_info(query, (limit,))

