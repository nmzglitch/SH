import sqlite3
from pathlib import Path


DB_PATH = (
    Path(__file__)
    .resolve()
    .parent
    .parent
    / "smartheight.db"
)


def get_connection():

    return sqlite3.connect(
        DB_PATH
    )


def init_db():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS measurements (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            height_cm REAL NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )

    conn.commit()
    conn.close()


def save_measurement(height_cm):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO measurements (
            height_cm
        )
        VALUES (?)
        """,
        (height_cm,)
    )

    conn.commit()
    conn.close()


def get_history():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT
            id,
            height_cm,
            created_at
        FROM measurements
        ORDER BY id DESC
        """
    )

    rows = cursor.fetchall()

    conn.close()

    return [
        {
            "id": row[0],
            "height_cm": row[1],
            "created_at": row[2]
        }
        for row in rows
    ]