from app import create_app
from app.db import db


def build_test_app():
    app = create_app(
        {
            "TESTING": True,
            "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
            "WTF_CSRF_ENABLED": False,
        }
    )

    with app.app_context():
        db.create_all()

    return app


def test_health():
    app = build_test_app()
    client = app.test_client()

    response = client.get("/health")
    assert response.status_code == 200
    assert response.json["status"] == "ok"


def test_home():
    app = build_test_app()
    client = app.test_client()

    response = client.get("/")
    assert response.status_code == 200