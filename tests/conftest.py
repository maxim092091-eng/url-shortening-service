import sqlite3
from pathlib import Path

import pytest
from flask import Flask
from url_shortening_service import create_app
from url_shortening_service.database import get_db


@pytest.fixture
def app(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Flask:
    monkeypatch.setenv(
        "URL_SHORTENING_SERVICE_DATA_PATH",
        str(tmp_path / "data"),
    )

    app = create_app()
    app.config["TESTING"] = True

    return app


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def add_urls(app):
    create_short_codes_query = "INSERT INTO urls (short_code, url) VALUES (?, ?);"
    urls_example = (
        ("abc123", "https://123"),
        ("132RED", "https://123"),
        ("BL21Ue", "https://123"),
    )

    with app.app_context():
        db = get_db()

        for short_code, url in urls_example:
            db.execute(
                create_short_codes_query,
                (short_code, url),
            )

        db.commit()


@pytest.fixture
def add_access_counts(app, add_urls):
    create_access_count_query = (
        "INSERT INTO stats (short_code, access_count) VALUES (?, ?);"
    )
    short_code_examples = ("abc123", "132RED", "BL21Ue")
    access_count_examples = (3, 21, 4)

    with app.app_context():
        db = get_db()

        db.executemany(
            create_access_count_query,
            [
                (code, access_count)
                for code, access_count in zip(
                    short_code_examples, access_count_examples
                )
            ],
        )
        db.commit()


def fetch_row(app, query: str, parameters: tuple) -> sqlite3.Row | None:
    with app.app_context():
        row = get_db().execute(query, parameters).fetchone()

    return row
