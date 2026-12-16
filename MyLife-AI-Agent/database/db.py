
import sqlite3
from pathlib import Path

# Database location
DB_PATH = Path(__file__).parent / "mylife.db"


def init_db():
    """Create the messages table if it doesn't exist."""

    with sqlite3.connect(DB_PATH) as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                role TEXT NOT NULL,
                content TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)


def save_message(role, content):
    """Save a chat message."""

    with sqlite3.connect(DB_PATH) as connection:
        connection.execute(
            "INSERT INTO messages (role, content) VALUES (?, ?)",
            (role, content)
        )


def get_messages():
    """Retrieve all saved messages."""

    with sqlite3.connect(DB_PATH) as connection:
        connection.row_factory = sqlite3.Row

        rows = connection.execute(
            "SELECT role, content FROM messages ORDER BY id"
        ).fetchall()

        return [dict(row) for row in rows]


def clear_messages():
    """Delete saved chat history."""

    with sqlite3.connect(DB_PATH) as connection:
        connection.execute("DELETE FROM messages")

def save_memory(category, content):
    """Save an important fact to long-term memory."""

    with sqlite3.connect(DB_PATH) as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS memories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                category TEXT NOT NULL,
                content TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        connection.execute(
            "INSERT INTO memories (category, content) VALUES (?, ?)",
            (category, content)
        )


def get_memories():
    """Retrieve all saved long-term memories."""

    with sqlite3.connect(DB_PATH) as connection:
        connection.row_factory = sqlite3.Row

        rows = connection.execute(
            "SELECT id, category, content FROM memories ORDER BY id"
        ).fetchall()

        return [dict(row) for row in rows]
