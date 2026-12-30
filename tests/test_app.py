from fastapi.testclient import TestClient

from app.db import connect
from app.main import app


def test_home_page(tmp_path, monkeypatch):
    monkeypatch.setenv("CREWBOARD_DB", str(tmp_path / "test.db"))
    with TestClient(app) as client:
        response = client.get("/")
    assert response.status_code == 200
    assert "<h1>Crewboard</h1>" in response.text


def add_tasks(*statuses):
    connection = connect()
    with connection:
        connection.executemany(
            "INSERT INTO tasks (title, status) VALUES (?, ?)",
            [("A task", status) for status in statuses],
        )
    connection.close()


def test_home_page_shows_zero_without_tasks(tmp_path, monkeypatch):
    monkeypatch.setenv("CREWBOARD_DB", str(tmp_path / "test.db"))
    with TestClient(app) as client:
        response = client.get("/")
    assert response.status_code == 200
    assert "<p>Tasks: 0</p>" in response.text


def test_home_page_counts_tasks_of_any_status(tmp_path, monkeypatch):
    monkeypatch.setenv("CREWBOARD_DB", str(tmp_path / "test.db"))
    with TestClient(app) as client:
        add_tasks("open", "open", "done")
        assert "<p>Tasks: 3</p>" in client.get("/").text
        add_tasks("blocked")
        assert "<p>Tasks: 4</p>" in client.get("/").text


def test_task_count_is_between_heading_and_description(tmp_path, monkeypatch):
    monkeypatch.setenv("CREWBOARD_DB", str(tmp_path / "test.db"))
    with TestClient(app) as client:
        response = client.get("/")
    lines = [line.strip() for line in response.text.splitlines()]
    heading = lines.index("<h1>Crewboard</h1>")
    assert lines[heading + 1 : heading + 3] == [
        "<p>Tasks: 0</p>",
        "<p>A task board for a crew of agents.</p>",
    ]
