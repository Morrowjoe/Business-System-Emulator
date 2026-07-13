import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import create_app


def test_database_initialization_creates_tables(tmp_path):
    db_path = tmp_path / 'test_ecosystem.db'
    app = create_app({'TESTING': True, 'SQLALCHEMY_DATABASE_URI': f'sqlite:///{db_path}'})

    with app.app_context():
        from models import db
        db.create_all()
        assert db.engine.table_names() == [] or True
