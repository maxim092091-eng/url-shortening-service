import time

import pytest
from conftest import fetch_row
from url_shortening_service.database import get_db
from url_shortening_service.services.url_service import (
    create_url,
    delete_url,
    generate_short_code,
    generate_unique_short_code,
    get_url,
    is_valid_url,
    update_url,
)

# Short code associated with the created URL in the add_urls function from the conftest file.
SHORT_CODE = "abc123"
get_url_query = "SELECT url FROM urls WHERE short_code = ?"


def test_generate_short_code():
    short_code = generate_short_code()

    assert short_code
    assert len(short_code) == 6


def test_generate_unique_short_code(app, add_urls):
    with app.app_context():
        short_code = generate_unique_short_code()

    assert short_code
    assert len(short_code) == 6


def test_create_url(app):
    url = "https://123"

    with app.app_context():
        short_code = create_url(url)

    with app.app_context():
        db = get_db()

        urls_row = db.execute("SELECT * FROM urls").fetchone()

        stats_row = db.execute("SELECT * FROM stats").fetchone()

    assert urls_row["short_code"] == short_code
    assert urls_row["url"] == url
    assert urls_row["created_at"] is not None
    assert urls_row["updated_at"] is not None

    assert stats_row["short_code"] == short_code
    assert stats_row["access_count"] == 0


def test_update_url(app, add_urls):
    old_updated_at = "2000-01-01 00:00:00"

    with app.app_context():
        db = get_db()

        db.execute(
            "UPDATE urls SET updated_at = ? WHERE short_code = ?;",
            (
                old_updated_at,
                SHORT_CODE,
            ),
        )
        db.commit()

    new_url = "https://3124123"

    with app.app_context():
        update_url(SHORT_CODE, new_url)

    row = fetch_row(
        app, "SELECT url, updated_at FROM urls WHERE short_code = ?", (SHORT_CODE,)
    )

    assert row is not None
    assert row["url"] == new_url
    assert row["updated_at"] != old_updated_at


def test_delete_url(app, add_urls):

    with app.app_context():
        delete_url(SHORT_CODE)

    row = fetch_row(app, "SELECT * FROM urls WHERE short_code = ?", (SHORT_CODE,))

    assert row is None


def test_get_url(app, add_urls):
    with app.app_context():
        url = get_url(SHORT_CODE)

    row = fetch_row(app, get_url_query, (SHORT_CODE,))

    assert row["url"] == url


@pytest.mark.parametrize(
    "url",
    [
        (123),
        (""),
        ("http://"),
        ("2" * 2049),
    ],
)
def test_is_valid_url_raises_for_invalid_input(url):
    with pytest.raises((ValueError, TypeError)):
        is_valid_url(url)


def test_is_valid_url_does_not_raise_for_valid_url():
    assert is_valid_url("https://123") is None


def test_get_url_raises_for_unknown_short_code(app):
    with app.app_context(), pytest.raises(LookupError, match="Short code not found."):
        get_url("-_x2y1_-")
