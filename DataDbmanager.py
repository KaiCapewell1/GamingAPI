import sqlite3
import os
from pathlib import Path

base_dir = Path(__file__).resolve().parent
db_path = base_dir / "data.db"