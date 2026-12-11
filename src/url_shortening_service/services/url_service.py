import random
import re
import sqlite3
import string

from ..database import get_db
from .database_service import execute_update_or_raise_if_not_found


def create_url(url: str) -> str:
    """Create a short code and save the URL and its statistics record."""
    is_valid_url(url)

    url = url.strip()

    short_code = generate_unique_short_code()

    db = get_db()

    try:
        db.execute(
            "INSERT INTO urls (short_code, url) VALUES(?, ?);",
            (short_code, url),
        )

        db.execute(
            "INSERT INTO stats (short_code) VALUES (?);",
            (short_code,),
        )

        db.commit()

    except sqlite3.Error:
        db.rollback()
        raise

    return short_code


def generate_unique_short_code() -> str:
    """Generate and return a short code that is not already in the database."""
    db = get_db()

    rows = db.execute("SELECT short_code FROM urls;").fetchall()

    current_short_codes = {row["short_code"] for row in rows}
    while True:
        short_code = generate_short_code()

        if short_code not in current_short_codes:
            return short_code


CHARACTERS = string.ascii_letters + string.digits


def generate_short_code() -> str:
    """Generate and return a random six-character alphanumeric short code."""
    return "".join(random.choices(CHARACTERS, k=6))


def update_url(short_code: str, url: str) -> None:
    """Update the URL associated with a short code in the database."""
    is_valid_url(url)

    url = url.strip()

    execute_update_or_raise_if_not_found(
        "UPDATE urls SET url = ?, updated_at = CURRENT_TIMESTAMP WHERE short_code = ?;",
        (url, short_code),
    )


def delete_url(short_code: str) -> None:
    """Delete the URL associated with a short code."""
    execute_update_or_raise_if_not_found(
        "DELETE FROM urls WHERE short_code = ?;", (short_code,)
    )


def get_url(short_code: str) -> str:
    """Return the URL associated with a short code."""
    db = get_db()

    row = db.execute(
        "SELECT url FROM urls WHERE short_code = ?;", (short_code,)
    ).fetchone()

    if row is None:
        raise LookupError("Short code not found.")

    return row["url"]


def is_valid_url(url: str) -> None:
    """Raise ValueError if the url is not valid."""
    if not isinstance(url, str):
        raise TypeError("Url must be a string.")

    url = url.strip()

    if not url:
        raise ValueError("URL is required.")

    if len(url) > 2048:
        raise ValueError("URL is too long.")

    if not re.fullmatch(r"https://\S+", url):
        raise ValueError("Enter a valid URL starting with https://.")
