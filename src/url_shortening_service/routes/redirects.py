from flask import Blueprint, redirect, url_for
from flask.typing import ResponseReturnValue

from ..services.statistics_service import increase_access_count
from ..services.url_service import get_url

redirects_bp = Blueprint("redirects", __name__)


@redirects_bp.get("/<short_code>")
def redirect_url_route(short_code: str) -> ResponseReturnValue:
    """Redirect to the target URL or return to the home page with an error."""
    try:
        url = get_url(short_code)

    except LookupError as exc:
        return redirect(url_for("urls.index_route", error=str(exc)))

    increase_access_count(short_code)
    return redirect(url, code=302)
