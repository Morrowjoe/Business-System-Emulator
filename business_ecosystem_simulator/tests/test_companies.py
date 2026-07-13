import os
import tempfile

from app import create_app
from models import Company, db


def test_seed_companies_on_app_creation():
    with tempfile.TemporaryDirectory() as tmpdir:
        db_path = os.path.join(tmpdir, "test.db")
        app = create_app("testing", test_config={"SQLALCHEMY_DATABASE_URI": f"sqlite:///{db_path}"})
        with app.app_context():
            session = db.session_factory()
            companies = session.query(Company).all()
            session.close()

        assert len(companies) == 5
        assert {company.name for company in companies} == {
            "TechCorp",
            "FoodCorp",
            "FashionCorp",
            "EnergyCorp",
            "LogisticsCorp",
        }
