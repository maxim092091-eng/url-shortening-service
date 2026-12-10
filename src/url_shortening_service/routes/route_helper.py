from collections.abc import Callable
from typing import Any

from flask import jsonify
from flask.typing import ResponseReturnValue


def run_service_operation(
    func: Callable,
    object_key: str | None,
    success_status_code: int = 200,
    *args: Any,
    value_error_status_code: int = 400,
) -> ResponseReturnValue:
    """Run a service operation and return its HTTP response."""
    try:
        result = func(*args)

    except ValueError as exc:
        return jsonify(error=str(exc)), value_error_status_code

    except LookupError as exc:
        return jsonify(error=str(exc)), 404

    if success_status_code == 204:
        return "", 204

    return jsonify({object_key: result}), success_status_code
