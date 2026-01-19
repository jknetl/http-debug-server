#!/usr/bin/env python3
"""
HTTP Debug Server

A simple HTTP server that responds with detailed information about incoming requests.
Includes special endpoints for testing different status codes and delays.
"""

import logging
import time
from flask import Flask, request, jsonify
from werkzeug.exceptions import HTTPException


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

app = Flask(__name__)


def log_request():
    """Log incoming request details."""
    logger.info(f"{request.method} {request.host} {request.path}")

    if logger.isEnabledFor(logging.DEBUG):
        logger.debug(f"Headers: {dict(request.headers)}")
        if request.data:
            logger.debug(f"Body: {request.data.decode('utf-8', errors='replace')}")


def get_request_info():
    """Extract detailed information from the incoming request."""
    return {
        "method": request.method,
        "path": request.path,
        "full_path": request.full_path,
        "url": request.url,
        "host": request.host,
        "remote_addr": request.remote_addr,
        "headers": dict(request.headers),
        "args": dict(request.args),
        "form": dict(request.form),
        "body": request.data.decode('utf-8', errors='replace') if request.data else None,
        "content_type": request.content_type,
        "content_length": request.content_length,
    }


@app.route('/response/code/<int:code>')
def response_code(code):
    """
    Endpoint that responds with a specified HTTP status code.

    Args:
        code: HTTP status code to return

    Returns:
        JSON response with the specified status code
    """
    log_request()

    if code < 100 or code > 599:
        return jsonify({
            "error": "Invalid status code",
            "message": "Status code must be between 100 and 599"
        }), 400

    return jsonify({
        "status_code": code,
        "message": f"Responding with status code {code}"
    }), code


@app.route('/sleep/<int:seconds>')
def sleep_endpoint(seconds):
    """
    Endpoint that waits for a specified number of seconds before responding.

    Args:
        seconds: Number of seconds to wait

    Returns:
        JSON response after the specified delay
    """
    log_request()

    if seconds < 0:
        return jsonify({
            "error": "Invalid sleep duration",
            "message": "Sleep duration must be non-negative"
        }), 400

    if seconds > 300:
        return jsonify({
            "error": "Sleep duration too long",
            "message": "Maximum sleep duration is 300 seconds"
        }), 400

    time.sleep(seconds)

    return jsonify({
        "status": "ok",
        "slept_for": seconds,
        "message": f"Slept for {seconds} seconds"
    })


@app.route('/', defaults={'path': ''}, methods=['GET', 'POST', 'PUT', 'DELETE', 'PATCH', 'HEAD', 'OPTIONS'])
@app.route('/<path:path>', methods=['GET', 'POST', 'PUT', 'DELETE', 'PATCH', 'HEAD', 'OPTIONS'])
def catch_all(path):
    """
    Catch-all endpoint that responds with detailed request information.

    Args:
        path: The request path

    Returns:
        JSON response with detailed request information
    """
    log_request()

    request_info = get_request_info()

    return jsonify({
        "message": "HTTP Debug Server - Request received",
        "request": request_info
    })


@app.errorhandler(Exception)
def handle_exception(e):
    """Handle all exceptions and return JSON responses."""
    log_request()

    # Pass through HTTP errors
    if isinstance(e, HTTPException):
        return jsonify({
            "error": e.name,
            "message": e.description
        }), e.code

    # Handle non-HTTP exceptions
    logger.error(f"Unhandled exception: {str(e)}", exc_info=True)
    return jsonify({
        "error": "Internal Server Error",
        "message": str(e)
    }), 500


def main():
    """Main entry point for the server."""
    import os

    # Set log level from environment variable
    log_level = os.environ.get('LOG_LEVEL', 'INFO').upper()
    if log_level == 'DEBUG':
        logger.setLevel(logging.DEBUG)

    # Get port from environment variable
    port = int(os.environ.get('PORT', 8080))

    logger.info(f"Starting HTTP Debug Server on port {port}")
    logger.info(f"Log level: {log_level}")

    # Run the Flask app
    app.run(
        host='0.0.0.0',
        port=port,
        debug=False
    )


if __name__ == '__main__':
    main()
