
import sqlite3
from pathlib import Path

DB_PATH = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "research.db"
)


def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row

    return connection


def initialize_database():
    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS research (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT NOT NULL,
            result TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()

    print("SQLITE DATABASE INITIALIZED!")


def save_research(question, result):
    connection = get_connection()

    connection.execute(
        """
        INSERT INTO research (question, result)
        VALUES (?, ?)
        """,
        (question, result)
    )

    connection.commit()
    connection.close()

    print("RESEARCH SAVED TO SQLITE DATABASE!")


def get_all_research():
    connection = get_connection()

    cursor = connection.execute(
        """
        SELECT id, question, result, created_at
        FROM research
        ORDER BY id DESC
        """
    )

    records = cursor.fetchall()
    connection.close()

    return [dict(record) for record in records]


if __name__ == "__main__":
    initialize_database()
