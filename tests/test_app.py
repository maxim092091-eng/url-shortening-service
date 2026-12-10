import sqlite3
from pathlib import Path

import pytest
from url_shortening_service import create_app
from url_shortening_service.database import get_db


def table_names(database_path: Path) -> set[str]:
    try:
        with sqlite3.connect(database_path) as db:
            rows = db.execute(
                "SELECT name FROM sqlite_master "
                "WHERE type = 'table' AND name NOT LIKE 'sqlite_%'"
            )
            return {row[0] for row in rows}

    finally:
        db.close()


def test_create_app_creates_database_and_tables(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
):
    data_path = tmp_path / "data"
    monkeypatch.setenv("URL_SHORTENING_SERVICE_DATA_PATH", str(data_path))
    assert not data_path.exists()

    app = create_app()

    database_path = Path(app.config["DATABASE"])
    assert database_path.is_file()
    assert {"urls", "stats"} <= table_names(database_path)


def test_create_app_preserves_existing_database_data(app):
    first_app = create_app()
    database_path = Path(first_app.config["DATABASE"])

    try:
        with sqlite3.connect(database_path) as db:
            db.execute(
                "INSERT INTO urls (url, short_code) VALUES (?, ?)",
                ("http and http", "abc123"),
            )

    finally:
        db.close()

    second_app = create_app()

    with second_app.app_context():
        row = (
            get_db()
            .execute(
                "SELECT url FROM urls WHERE short_code = ?",
                ("abc123",),
            )
            .fetchone()
        )

    assert row["url"] == "http and http"
    assert {"urls", "stats"} <= table_names(database_path)
