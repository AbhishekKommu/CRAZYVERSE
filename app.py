"""CRAZYVERSE entry point.

Run locally:   python app.py
Production:    gunicorn --worker-class gthread --threads 100 --workers 1 app:app
"""
import os

from flask import Flask, jsonify, send_from_directory

import database
from backend import register_blueprints, register_sockets, socketio
from config import Config


def create_app(config_object=Config):
    app = Flask(
        __name__,
        static_folder=config_object.FRONTEND_DIR,
        static_url_path="",
    )
    app.config.from_object(config_object)

    database.init_app(app)
    register_blueprints(app)

    @app.route("/")
    def index():
        return send_from_directory(app.static_folder, "index.html")

    @app.route("/api/health")
    def health():
        return jsonify(status="ok", app="CRAZYVERSE")

    @app.errorhandler(404)
    def not_found(_e):
        from flask import request

        if request.path.startswith("/api/"):
            return jsonify(error="Not found"), 404
        return send_from_directory(app.static_folder, "index.html"), 404

    socketio.init_app(app, async_mode="threading", cors_allowed_origins="*")
    register_sockets()
    return app


app = create_app()

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    print(f"CRAZYVERSE running at http://localhost:{port}")
    socketio.run(app, host="0.0.0.0", port=port, allow_unsafe_werkzeug=True)
