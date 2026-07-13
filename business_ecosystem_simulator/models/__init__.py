"""Database models package."""

from __future__ import annotations

from datetime import datetime

from sqlalchemy import Column, DateTime, Integer, String, Text, create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

Base = declarative_base()


class DatabaseManager:
    """Simple database helper for creating tables and sessions."""

    def __init__(self):
        self.engine = None
        self.session_factory = None
        self.metadata = Base.metadata

    def init_app(self, app):
        uri = app.config.get("SQLALCHEMY_DATABASE_URI")
        if not uri:
            raise ValueError("SQLALCHEMY_DATABASE_URI is not configured")

        self.engine = create_engine(uri)
        self.session_factory = sessionmaker(bind=self.engine, expire_on_commit=False)

    def create_all(self):
        if self.engine is None:
            raise RuntimeError("Database has not been initialized")
        self.metadata.create_all(bind=self.engine)

    def drop_all(self):
        if self.engine is None:
            raise RuntimeError("Database has not been initialized")
        self.metadata.drop_all(bind=self.engine)


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    full_name = Column(String(120), nullable=False)
    email = Column(String(120), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    role = Column(String(50), default="user")
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    def is_authenticated(self):
        return True

    def is_active(self):
        return True

    def is_anonymous(self):
        return False

    def get_id(self):
        return str(self.id)


class Company(Base):
    __tablename__ = "companies"

    id = Column(Integer, primary_key=True)
    name = Column(String(120), nullable=False)
    industry = Column(String(120), default="general")
    cash = Column(Integer, default=100000)
    revenue = Column(Integer, default=0)
    expenses = Column(Integer, default=0)
    profit = Column(Integer, default=0)
    inventory = Column(Integer, default=0)
    product_price = Column(Integer, default=100)
    employees = Column(Integer, default=50)
    reputation = Column(Integer, default=50)
    market_share = Column(Integer, default=0)
    marketing_budget = Column(Integer, default=5000)
    research_budget = Column(Integer, default=5000)
    risk_level = Column(Integer, default=3)
    loan_balance = Column(Integer, default=0)


class Customer(Base):
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True)
    name = Column(String(120), nullable=False)
    segment = Column(String(80), default="general")
    budget = Column(Integer, default=1000)
    loyalty = Column(Integer, default=50)
    preferred_industry = Column(String(120), default="general")
    purchase_frequency = Column(Integer, default=2)
    satisfaction = Column(Integer, default=65)


class Bank(Base):
    __tablename__ = "banks"

    id = Column(Integer, primary_key=True)
    name = Column(String(120), nullable=False)
    balance = Column(Integer, default=0)


class Government(Base):
    __tablename__ = "governments"

    id = Column(Integer, primary_key=True)
    name = Column(String(120), nullable=False)
    policy = Column(Text, default="")


class EconomicEvent(Base):
    __tablename__ = "economic_events"

    id = Column(Integer, primary_key=True)
    name = Column(String(120), nullable=False)
    description = Column(Text, default="")


class Simulation(Base):
    __tablename__ = "simulations"

    id = Column(Integer, primary_key=True)
    name = Column(String(120), nullable=False)
    status = Column(String(50), default="draft")


class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True)
    amount = Column(Integer, nullable=False)
    description = Column(Text, default="")


class Report(Base):
    __tablename__ = "reports"

    id = Column(Integer, primary_key=True)
    title = Column(String(200), nullable=False)
    summary = Column(Text, default="")


class DecisionLog(Base):
    __tablename__ = "decision_logs"

    id = Column(Integer, primary_key=True)
    message = Column(Text, nullable=False)


db = DatabaseManager()
