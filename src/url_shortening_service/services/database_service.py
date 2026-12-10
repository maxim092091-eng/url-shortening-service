import sqlite3

from ..database import get_db


def execute_update_or_raise_if_not_found(query: str, parameters: tuple) -> None:
    """Execute an update query and raise an error if it affects no rows."""
    db = get_db()

    try:
        cursor = db.execute(query, parameters)

        if cursor.rowcount == 0:
            db.rollback()
            raise LookupError("Short code not found.")

        db.commit()

    except sqlite3.Error:
        db.rollback()
        raise
