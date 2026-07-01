import os

os.environ["DATABASE_URL"] = "sqlite:///./test.db"

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_register_login_and_crud_flow():
    register_response = client.post(
        "/auth/register", json={"username": "alice", "password": "secret123"}
    )
    assert register_response.status_code in (201, 400)

    login_response = client.post(
        "/auth/login", data={"username": "alice", "password": "secret123"}
    )
    assert login_response.status_code == 200
    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    create_response = client.post("/todos/", json={"title": "Buy milk"}, headers=headers)
    assert create_response.status_code == 201
    todo_id = create_response.json()["id"]

    list_response = client.get("/todos/", headers=headers)
    assert list_response.status_code == 200
    assert any(t["id"] == todo_id for t in list_response.json())

    update_response = client.patch(
        f"/todos/{todo_id}", json={"completed": True}, headers=headers
    )
    assert update_response.status_code == 200
    assert update_response.json()["completed"] is True

    delete_response = client.delete(f"/todos/{todo_id}", headers=headers)
    assert delete_response.status_code == 204


def test_todos_require_auth():
    response = client.get("/todos/")
    assert response.status_code == 401


def test_login_wrong_password():
    client.post("/auth/register", json={"username": "bob", "password": "secret123"})
    response = client.post(
        "/auth/login", data={"username": "bob", "password": "wrongpass"}
    )
    assert response.status_code == 401
