"""Main application routes for the public interface."""

from flask import Blueprint, render_template

from models import Company, db

main_bp = Blueprint("main", __name__)


@main_bp.get("/")
def home():
    """Render the homepage."""
    return render_template("index.html", title="Home")


@main_bp.get("/dashboard")
def dashboard():
    """Render the dashboard with company cards."""
    session = db.session_factory()
    try:
        companies = session.query(Company).order_by(Company.id).all()
        return render_template("dashboard.html", companies=companies, title="Dashboard")
    finally:
        session.close()
