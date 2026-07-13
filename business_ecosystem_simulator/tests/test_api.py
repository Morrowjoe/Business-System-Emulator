import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import create_app
from models import Company, db


def test_health_endpoint_returns_status(tmp_path):
    app = create_app({'TESTING': True, 'SQLALCHEMY_DATABASE_URI': f'sqlite:///{tmp_path / "test_ecosystem.db"}'})
    client = app.test_client()

    response = client.get('/api/health')

    assert response.status_code == 200
    assert response.get_json()['status'] == 'ok'


def test_company_creation_endpoint_persists_data(tmp_path):
    app = create_app({'TESTING': True, 'SQLALCHEMY_DATABASE_URI': f'sqlite:///{tmp_path / "test_ecosystem.db"}'})
    client = app.test_client()

    response = client.post('/api/companies', json={'name': 'Acme', 'industry': 'tech'})

    assert response.status_code == 201
    assert response.get_json()['name'] == 'Acme'

    with app.app_context():
        session = db.session_factory()
        company = session.query(Company).filter_by(name='Acme').first()
        assert company is not None
        assert company.industry == 'tech'
        session.close()
