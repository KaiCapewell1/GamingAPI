import sqlite3
import os
from pathlib import Path
import auth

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
                role TEXT NOT NULL
            )
        """)
        conn.commit()

def _get_conn():
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row  
        return conn

def Search_by_username(current_username):
    query = "SELECT username FROM Users WHERE username = ?"
    with _get_conn() as conn:
        cursor = conn.cursor()
        cursor.execute(query, (current_username,))
        
        result = cursor.fetchone()

        return result is not None

def search_by_Key(api_key):
        hashed_Key =  auth.hash_api(api_key)    
        query = ("SELECT * FROM users WHERE api_key = ?")

        conn = _get_conn()
        cursor = conn.execute(query, (hashed_Key,))
        row = cursor.fetchone()

        if row is None:
             return False
        
        return row["role"]


def add_user(username, password, api_key, role):
    query = "INSERT INTO users (username, password, api_key, role) VALUES (?, ?, ? ,?)"

    try:
        with _get_conn() as conn:
            cursor = conn.cursor()
            cursor.execute(query, (username, password, api_key, role))
            conn.commit()

            return True
    except sqlite3.IntegrityError:
         return False

     
if __name__ == "__main__":
    createDb()