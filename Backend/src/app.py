import logging
import os
from flask import Flask, jsonify
from flask_cors import CORS
from src.config import Config
from src.errors.handlers import register_error_handlers 
from src.database import db
from src.routes.documents import documents_bp


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    os.makedirs(
        app.config["UPLOAD_FOLDER"],
        exist_ok=True
    )

    os.makedirs(
        "logs",
        exist_ok=True
    )

    logging.basicConfig(
        filename="logs/app.log",
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
    )

    db.init_app(app)

    with app.app_context():
        db.create_all()

    CORS(app)

    @app.route("/")
    def home():
        return jsonify({
            "message":
            "AI Document Reader API"
        })

    @app.route("/health-check")
    def health():
        return jsonify({
            "status": "ok"
        })

    app.register_blueprint(
        documents_bp,
        url_prefix="/documents"
    )

    register_error_handlers(app)

    return app
