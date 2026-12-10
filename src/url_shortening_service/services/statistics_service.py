from ..database import get_db
from .database_service import execute_update_or_raise_if_not_found


def increase_access_count(short_code: str) -> None:
    """Increase the access count for a short code by one."""
    execute_update_or_raise_if_not_found(
        "UPDATE stats SET access_count = access_count + 1 WHERE short_code = ?;",
        (short_code,),
    )


def get_url_access_count(short_code: str) -> int:
    """Return the access count for a short code."""
    db = get_db()

    row = db.execute(
        "SELECT access_count FROM stats WHERE short_code = ?;", (short_code,)
    ).fetchone()

    if row is None:
        raise LookupError("Short code not found.")

    return row["access_count"]
