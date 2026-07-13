"""Flask application entry point."""

import logging
import os
from pathlib import Path

from dotenv import load_dotenv
from flask import Flask
from flask_login import LoginManager

from config import config_by_name
from models import Company, User, db
from routes.api import api_bp
from routes.auth import auth_bp
from routes.companies import companies_bp
from routes.dashboard import main_bp


def create_app(config_name=None, test_config=None):
    """Create and configure the Flask application using the application factory pattern."""
    load_dotenv()

    app = Flask(__name__, instance_relative_config=True)

    if isinstance(config_name, dict):
        test_config = config_name
        config_name = None

    config_name = config_name or os.getenv("FLASK_ENV", "development")
    app.config.from_object(config_by_name[config_name])

    if test_config:
        app.config.update(test_config)

    Path(app.instance_path).mkdir(parents=True, exist_ok=True)
    configure_logging(app)

    login_manager = LoginManager()
    login_manager.login_view = "auth.login"
    login_manager.login_message_category = "warning"
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(user_id):
        return db.session_factory().query(User).get(int(user_id))

    db.init_app(app)
    app.register_blueprint(main_bp)
    app.register_blueprint(api_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(companies_bp)

    with app.app_context():
        db.create_all()
        seed_companies(app)

    app.logger.info("Application initialized successfully")
    return app


def seed_companies(app):
    """Create starter companies if none exist yet."""
    with app.app_context():
        session = db.session_factory()
        try:
            if session.query(Company).count() > 0:
                return

            starter_companies = [
                {
                    "name": "TechCorp",
                    "industry": "Technology",
                    "cash": 120000,
                    "revenue": 90000,
                    "expenses": 65000,
                    "profit": 25000,
                    "inventory": 400,
                    "product_price": 150,
                    "employees": 80,
                    "reputation": 85,
                    "market_share": 18,
                    "marketing_budget": 10000,
                    "research_budget": 12000,
                    "risk_level": 2,
                    "loan_balance": 15000,
                },
                {
                    "name": "FoodCorp",
                    "industry": "Food",
                    "cash": 95000,
                    "revenue": 76000,
                    "expenses": 58000,
                    "profit": 18000,
                    "inventory": 700,
                    "product_price": 90,
                    "employees": 65,
                    "reputation": 72,
                    "market_share": 14,
                    "marketing_budget": 7000,
                    "research_budget": 5000,
                    "risk_level": 3,
                    "loan_balance": 10000,
                },
                {
                    "name": "FashionCorp",
                    "industry": "Fashion",
                    "cash": 88000,
                    "revenue": 71000,
                    "expenses": 59000,
                    "profit": 12000,
                    "inventory": 600,
                    "product_price": 120,
                    "employees": 60,
                    "reputation": 76,
                    "market_share": 11,
                    "marketing_budget": 8000,
                    "research_budget": 4500,
                    "risk_level": 4,
                    "loan_balance": 12000,
                },
                {
                    "name": "EnergyCorp",
                    "industry": "Energy",
                    "cash": 110000,
                    "revenue": 84000,
                    "expenses": 67000,
                    "profit": 17000,
                    "inventory": 300,
                    "product_price": 180,
                    "employees": 75,
                    "reputation": 80,
                    "market_share": 16,
                    "marketing_budget": 9000,
                    "research_budget": 10000,
                    "risk_level": 3,
                    "loan_balance": 18000,
                },
                {
                    "name": "LogisticsCorp",
                    "industry": "Logistics",
                    "cash": 102000,
                    "revenue": 81000,
                    "expenses": 63000,
                    "profit": 18000,
                    "inventory": 500,
                    "product_price": 130,
                    "employees": 70,
                    "reputation": 79,
                    "market_share": 13,
                    "marketing_budget": 6500,
                    "research_budget": 6000,
                    "risk_level": 2,
                    "loan_balance": 9000,
                },
            ]

            for data in starter_companies:
                session.add(Company(**data))

            session.commit()
        finally:
            session.close()


def configure_logging(app):
    """Configure application logging for development and production."""
    if app.logger.handlers:
        return

    log_dir = Path(app.root_path) / "logs"
    log_dir.mkdir(parents=True, exist_ok=True)

    handler = logging.FileHandler(log_dir / "app.log")
    handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(name)s %(message)s"))

    app.logger.setLevel(logging.INFO)
    app.logger.addHandler(handler)
    app.logger.propagate = False


app = create_app()
