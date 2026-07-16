from flask import jsonify
from werkzeug.exceptions import HTTPException
from werkzeug.exceptions import RequestEntityTooLarge


def register_error_handlers(app):
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({
            "error": "Resource not found."
        }), 404

    @app.errorhandler(405)
    def method_not_allowed(error):
        return jsonify({
            "error": "Method not allowed."
        }), 405

    @app.errorhandler(RequestEntityTooLarge)
    def file_too_large(error):
        return jsonify({
            "error": "File size exceeds the 16MB limit."
        }), 413

    @app.errorhandler(HTTPException)
    def handle_http_exception(error):
        return jsonify({
            "error": error.description
        }), error.code

    @app.errorhandler(Exception)
    def internal_server_error(error):
        app.logger.exception(error)
        return jsonify({
            "error": "Internal server error."
        }), 500