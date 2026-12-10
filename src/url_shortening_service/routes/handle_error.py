from flask import current_app, jsonify
from flask.typing import ResponseReturnValue
from werkzeug.exceptions import HTTPException


def handle_unexpected_error(error) -> ResponseReturnValue:
    """Return a JSON 500 response for unexpected errors."""
    if isinstance(error, HTTPException):
        return error

    current_app.logger.exception("Unexpected server error")

    return jsonify(error="Internal server error"), 500
