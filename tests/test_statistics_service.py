from conftest import fetch_row
from url_shortening_service.services.statistics_service import (
    get_url_access_count,
    increase_access_count,
)

# Short code associated with the created URL in the add_urls function from the conftest file.
SHORT_CODE = "abc123"
get_access_count_query = "SELECT access_count FROM stats WHERE short_code = ?"


def test_increase_access_count(app, add_access_counts):
    row_before_modification = fetch_row(app, get_access_count_query, (SHORT_CODE,))

    with app.app_context():
        increase_access_count(SHORT_CODE)

    row_after_modification = fetch_row(app, get_access_count_query, (SHORT_CODE,))

    assert row_before_modification is not None
    assert row_after_modification is not None
    assert (
        row_after_modification["access_count"]
        == row_before_modification["access_count"] + 1
    )


def test_get_url_access_count(app, add_access_counts):
    with app.app_context():
        access_count = get_url_access_count(SHORT_CODE)

    row = fetch_row(app, get_access_count_query, (SHORT_CODE,))

    assert row["access_count"] == access_count
