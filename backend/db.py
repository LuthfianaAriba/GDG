import sqlite3

def get_conn():
    conn = sqlite3.connect("warung.db")
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_conn()
    conn.executescript("""
    CREATE TABLE IF NOT EXISTS items(
      id INTEGER PRIMARY KEY, name TEXT, stock INTEGER, price INTEGER);
    CREATE TABLE IF NOT EXISTS sales(
      id INTEGER PRIMARY KEY, item_id INTEGER, qty INTEGER, sold_at TEXT);
    CREATE TABLE IF NOT EXISTS orders(
      id INTEGER PRIMARY KEY, items_json TEXT, reason TEXT,
      status TEXT DEFAULT 'pending', created_at TEXT);
    """)
    conn.commit()