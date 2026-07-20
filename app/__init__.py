from __future__ import annotations

from flask import Flask

from app.database import init_db
from app.routes.tasks import tasks_bp


def create_app() -> Flask:
    """Application factory."""
    app = Flask(__name__)
    app.config["TESTING"] = False

    init_db()

    # Register blueprints — add new blueprints here when following the add-endpoint skill
    app.register_blueprint(tasks_bp)

    return app
