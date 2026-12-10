import sqlite3

from flask import current_app, g


def get_db() -> sqlite3.Connection:
    """Return the database connection, creating it if necessary."""
    if "db" not in g:
        db = sqlite3.connect(current_app.config["DATABASE"])
        db.row_factory = sqlite3.Row
        db.execute("PRAGMA foreign_keys = ON")
        g.db = db

    return g.db


def close_db(_error: BaseException | None = None) -> None:
    """Close the database connection and remove it from the current context."""
    db = g.pop("db", None)

    if db is not None:
        db.close()


def init_db() -> None:
    """Create the database tables if they do not already exist."""
    db = get_db()

    db.executescript(
        """
        CREATE TABLE IF NOT EXISTS urls (
            short_code TEXT PRIMARY KEY,
            url TEXT NOT NULL,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS stats (
            short_code TEXT PRIMARY KEY,
            access_count INTEGER NOT NULL DEFAULT 0
                CHECK (access_count >= 0),
            FOREIGN KEY (short_code) REFERENCES urls (short_code) ON DELETE CASCADE
        );
        """
    )
    db.commit()
