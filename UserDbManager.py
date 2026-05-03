import sqlite3
import os
from pathlib import Path

base_dir = Path(__file__).resolve().parent
db_path = base_dir / "Users.db"

def createDb():
    os.makedirs(os.path.dirname(db_path), exist_ok=True)

    with sqlite3.connect(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS Users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL,
                api_key TEXT,
                role TEXT NOT NULL DEFAULT 'user'
            )
        """)
        conn.commit()

def _get_conn():
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row  
        return conn

def Search_username(current_username):
    query = "SELECT username FROM Users WHERE username = ?"
    with _get_conn() as conn:
        cursor = conn.cursor()
        cursor.execute(query, (current_username,))
        
        result = cursor.fetchone()

        return result is not None

            
     

def add_user(username, password, api_key):
    query = "INSERT INTO users (username, password, api_key) VALUES (?, ?, ?)"

    try:
        with _get_conn() as conn:
            cursor = conn.cursor()
            cursor.execute(query, (username, password, api_key))
            conn.commit()

            return True
    except sqlite3.IntegrityError:
         return False

     
import sys

if __name__ == "__main__":
    createDb()
