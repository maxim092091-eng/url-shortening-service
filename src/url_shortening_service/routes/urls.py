from flask import Blueprint, jsonify, request
from flask.typing import ResponseReturnValue

from ..services.statistics_service import get_url_access_count
from ..services.url_service import create_url, delete_url, get_url, update_url
from .route_helper import run_service_operation

urls_bp = Blueprint("urls", __name__)


@urls_bp.get("/")
def index_route() -> ResponseReturnValue:
    """Return API information."""
    return jsonify(message="URL Shortener API"), 200


@urls_bp.get("/urls/<short_code>")
def get_url_route(short_code: str) -> ResponseReturnValue:
    """Return the destination URL for a short code."""
    return run_service_operation(get_url, "url", 200, short_code)


@urls_bp.post("/urls")
def create_url_route() -> ResponseReturnValue:
    """Create a short URL from the submitted form data."""
    url = request.form.get("url", "")

    return run_service_operation(
        create_url, "short_code", 201, url, value_error_status_code=400
    )


@urls_bp.patch("/urls/<short_code>")
def update_url_route(short_code: str) -> ResponseReturnValue:
    """Update the destination URL and return an empty response."""
    url = request.form.get("url", "")

    return run_service_operation(
        update_url, None, 204, short_code, url, value_error_status_code=400
    )


@urls_bp.delete("/urls/<short_code>")
def delete_url_route(short_code: str) -> ResponseReturnValue:
    """Delete a short URL and return an empty response."""
    return run_service_operation(delete_url, None, 204, short_code)


@urls_bp.get("/urls/<short_code>/access-count")
def get_url_access_count_route(short_code: str) -> ResponseReturnValue:
    """Return the access count for a short code."""
    return run_service_operation(get_url_access_count, "access_count", 200, short_code)
