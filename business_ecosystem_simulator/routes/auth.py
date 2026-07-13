"""Authentication routes for registration, login, logout, and protected access."""

from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required, login_user, logout_user
from werkzeug.security import check_password_hash, generate_password_hash

from models import User, db

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    """Register a new user account."""
    if current_user.is_authenticated:
        return redirect(url_for("main.dashboard"))

    if request.method == "POST":
        full_name = request.form.get("full_name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        role = request.form.get("role", "user")

        if not full_name or not email or not password:
            flash("Please fill in all fields.", "danger")
            return render_template("register.html")

        if "@" not in email:
            flash("Please provide a valid email address.", "danger")
            return render_template("register.html")

        session = db.session_factory()
        try:
            existing_user = session.query(User).filter_by(email=email).first()
            if existing_user:
                flash("An account with that email already exists.", "warning")
                return render_template("register.html")

            user = User(
                full_name=full_name,
                email=email,
                password_hash=generate_password_hash(password),
                role=role if role in {"user", "admin"} else "user",
            )
            session.add(user)
            session.commit()
            login_user(user)
            flash("Registration successful!", "success")
            return redirect(url_for("main.dashboard"))
        finally:
            session.close()

    return render_template("register.html")


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    """Authenticate an existing user."""
    if current_user.is_authenticated:
        return redirect(url_for("main.dashboard"))

    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        session = db.session_factory()
        try:
            user = session.query(User).filter_by(email=email).first()
            if user and check_password_hash(user.password_hash, password):
                login_user(user)
                flash("Welcome back!", "success")
                return redirect(url_for("main.dashboard"))

            flash("Invalid email or password.", "danger")
        finally:
            session.close()

    return render_template("login.html")


@auth_bp.route("/logout")
@login_required
def logout():
    """Log out the current user."""
    logout_user()
    flash("You have been logged out.", "info")
    return redirect(url_for("auth.login"))


@auth_bp.route("/profile")
@login_required
def profile():
    """Show a protected profile page."""
    return render_template("profile.html", user=current_user)
