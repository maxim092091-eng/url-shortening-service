from conftest import fetch_row

# Short code associated with the created URL in the add_urls function from the conftest file.
SHORT_CODE = "BL21Ue"


def test_redirect_url_route_with_existing_short_code(app, client, add_access_counts):
    row_before_request = fetch_row(
        app,
        "SELECT access_count FROM stats WHERE short_code = ?",
        (SHORT_CODE,),
    )

    response = client.get(f"/{SHORT_CODE}")

    assert response.status_code == 302
    assert response.headers["Location"] == "https://123"

    row_after_request = fetch_row(
        app,
        "SELECT access_count FROM stats WHERE short_code = ?",
        (SHORT_CODE,),
    )
    assert row_before_request is not None
    assert row_after_request is not None
    assert row_after_request["access_count"] == row_before_request["access_count"] + 1


def test_redirect_url_route_with_unknown_short_code(client):
    response = client.get(f"/{SHORT_CODE}")

    assert response.status_code == 302
    assert response.headers["Location"].startswith("/?error=")
