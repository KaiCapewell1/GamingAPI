import sqlite3
import os
from pathlib import Path
import auth

base_dir = Path(__file__).resolve().parent
db_path = base_dir / "data.db"

def _get_conn():
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row  
        return conn

def searchDb():
        ...