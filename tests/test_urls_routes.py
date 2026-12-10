from conftest import fetch_row

# Short code associated with the created URL in the add_urls function from the conftest file.
SHORT_CODE = "BL21Ue"
get_url_associated_with_code_query = "SELECT url FROM urls WHERE short_code = ?"
get_access_count_query = "SELECT access_count FROM stats WHERE short_code = ?"


def test_index_route(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.get_json()["message"] == "URL Shortener API"


def test_get_url_route(app, client, add_urls):
    response = client.get(f"/urls/{SHORT_CODE}")

    row = fetch_row(app, get_url_associated_with_code_query, (SHORT_CODE,))

    assert response.status_code == 200
    assert response.get_json()["url"] == row["url"]


def test_create_url_route(app, client, add_urls):
    url = "https://example.com"

    response = client.post(
        "/urls",
        data={"url": url},
    )

    assert response.status_code == 201

    row = fetch_row(app, "SELECT short_code FROM urls WHERE url = ?", (url,))
    short_code = response.get_json()["short_code"]

    assert response.get_json()["short_code"] is not None
    assert short_code == row["short_code"]

    row = fetch_row(app, get_access_count_query, (short_code,))
    assert row["access_count"] == 0


def test_update_url_route(app, client, add_urls):
    url = "https://example.com"

    response = client.patch(
        f"/urls/{SHORT_CODE}",
        data={"url": url},
    )

    assert response.status_code == 204

    row = fetch_row(app, get_url_associated_with_code_query, (SHORT_CODE,))
    assert row["url"] == url


def test_delete_url_route(app, client, add_urls):
    response = client.delete(f"/urls/{SHORT_CODE}")

    assert response.status_code == 204

    row = fetch_row(app, get_url_associated_with_code_query, (SHORT_CODE,))
    assert row is None

    row = fetch_row(app, get_access_count_query, (SHORT_CODE,))
    assert row is None


def test_get_url_access_count_route(app, client, add_access_counts):
    response = client.get(f"/urls/{SHORT_CODE}/access-count")

    assert response.status_code == 200

    row = fetch_row(app, get_access_count_query, (SHORT_CODE,))

    assert row["access_count"] == response.get_json()["access_count"]


# This route also verifies LookupError handling shared by the other URL routes.
def test_get_url_with_invalid_short_code(client):
    response = client.get("/urls/nonsense")

    assert response.status_code == 404
    assert response.get_json()["error"] == "Short code not found."
