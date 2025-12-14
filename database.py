import sqlite3
from datetime import datetime


DB_NAME = "history.db"


def init_db():
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                time TEXT,
                city TEXT,
                description TEXT,
                temperature REAL,
                wind_speed REAL
            )
            """
        )


def save_history(city, data):
    try:
        with sqlite3.connect(DB_NAME) as conn:
            conn.execute(
                """
                INSERT INTO history (time, city, description, temperature, wind_speed)
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    city,
                    data["description"],
                    data["temperature"],
                    data["wind_speed"],
                ),
            )
    except Exception:
        raise Exception("История временно недоступна")


def get_last_requests(n):
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.execute(
            "SELECT * FROM history ORDER BY id DESC LIMIT ?", (n,)
        )
        return cursor.fetchall()
