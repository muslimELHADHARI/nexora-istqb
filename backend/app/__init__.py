from flask import Flask, jsonify, render_template, request
from app.config import Config
from app.db import init_db_pool
from app.seed import ensure_seeded
from app.auth import load_current_user
from app.routes_pages import pages_bp
from app.routes_api import api_bp


def create_app():
    """Application factory for NEXORA Corporate Portal."""
    app = Flask(__name__)
    app.config.from_object(Config)

    init_db_pool()
    ensure_seeded()

    @app.before_request
    def _attach_user():
        load_current_user()

    @app.context_processor
    def _inject_user():
        from flask import g
        return {"current_user": getattr(g, "current_user", None)}

    app.register_blueprint(pages_bp)
    app.register_blueprint(api_bp, url_prefix="/api")

    @app.errorhandler(404)
    def _not_found(err):
        if request.path.startswith("/api/"):
            return jsonify({"error": "Endpoint not found"}), 404
        return render_template("error.html", code=404, title="Page Not Found", message="The requested page could not be found."), 404

    @app.errorhandler(500)
    def _server_error(err):
        if request.path.startswith("/api/"):
            return jsonify({"error": "Internal server error"}), 500
        return render_template("error.html", code=500, title="Internal Server Error", message="An unexpected error occurred while processing your request."), 500

    return app
