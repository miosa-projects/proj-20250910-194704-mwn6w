```python
"""
pytest suite
"""
import pytest
from app import create_app
from models import db, Task

@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
    with app.test_client() as client:
        with app.app_context():
            db.create_all()
        yield client

def test_health(client):
    rv = client.get("/health")
    assert rv.status_code == 200
    assert rv.json["data"]["status"] == "ok"

def test_create_and_list_task(client):
    rv = client.post("/api/v1/tasks", json={"title": "Buy milk"})
    assert rv.status_code == 201
    assert rv.json["data"]["title"] == "Buy milk"
    rv = client.get("/api/v1/tasks")
    assert len(rv.json["data"]) == 1

def test_update_task(client):
    rv = client.post("/api/v1/tasks", json={"title": "Original"})
    tid = rv.json["data"]["id"]
    rv = client.put(f"/api/v1/tasks/{tid}", json={"done": True})
    assert rv.json["data"]["done"] is True

def test_delete_task(client):
    rv = client.post("/api/v1/tasks", json={"title": "To be deleted"})
    tid = rv.json["data"]["id"]
    rv = client.delete(f"/api/v1/tasks/{tid}")
    assert rv.status_code == 200
    rv = client.get(f"/api/v1/tasks/{tid}")
    assert rv.status_code == 404
```