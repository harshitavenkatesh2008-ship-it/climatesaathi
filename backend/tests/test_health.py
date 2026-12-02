from fastapi.testclient import TestClient
from sqlalchemy.exc import OperationalError
from sqlalchemy.orm import Session

from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_health_when_database_is_unavailable(monkeypatch):
    def fail(*args, **kwargs):
        raise OperationalError(None, None, RuntimeError("database unavailable"))

    monkeypatch.setattr(Session, "execute", fail)

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "db": "error"}
