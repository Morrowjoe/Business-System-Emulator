"""API routes for the business ecosystem backend."""

from flask import Blueprint, jsonify

api_bp = Blueprint("api", __name__, url_prefix="/api")


@api_bp.get("/health")
def health_check():
    """Return a simple health response for monitoring."""
    return jsonify({"status": "ok", "service": "business-ecosystem-simulator"})