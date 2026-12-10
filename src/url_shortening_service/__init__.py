import logging
import os
from pathlib import Path

from flask import Flask

from url_shortening_service.database import close_db, init_db


def create_app() -> Flask:
    """Create the Flask application, register routes, and initialize the SQLite database."""
    project_root = Path(__file__).resolve().parents[2]
    default_data_path = project_root / "data"

    data_path = Path(
        os.environ.get("URL_SHORTENING_SERVICE_DATA_PATH", default_data_path)
    )
    data_path.mkdir(parents=True, exist_ok=True)

    app = Flask(__name__)

    app.config["DATABASE"] = str(data_path / "url-shortening-service.sqlite3")

    app.teardown_appcontext(close_db)

    app.logger.setLevel(logging.INFO)

    from url_shortening_service.routes.handle_error import handle_unexpected_error

    app.register_error_handler(Exception, handle_unexpected_error)

    from url_shortening_service.routes.redirects import redirects_bp
    from url_shortening_service.routes.urls import urls_bp

    for blueprint in (urls_bp, redirects_bp):
        app.register_blueprint(blueprint)

    with app.app_context():
        init_db()

    return app
