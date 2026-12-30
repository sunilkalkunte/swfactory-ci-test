from fastapi.testclient import TestClient

from app.main import app


def test_home_page(tmp_path, monkeypatch):
    monkeypatch.setenv("CREWBOARD_DB", str(tmp_path / "test.db"))
    with TestClient(app) as client:
        response = client.get("/")
    assert response.status_code == 200
    assert "<h1>Crewboard</h1>" in response.text
