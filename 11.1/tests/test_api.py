import pytest
from fastapi.testclient import TestClient
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from main import app, db

client = TestClient(app)

@pytest.fixture
def clear_db():
    db.clear()
    yield
    db.clear()

def test_create_user(clear_db):
    response = client.post("/users", json={"username": "testuser", "email": "test@example.com", "age": 25})
    assert response.status_code == 201
    data = response.json()
    assert data["username"] == "testuser"
    assert data["email"] == "test@example.com"
    assert data["age"] == 25
    assert "id" in data

def test_get_user_success(clear_db):
    create_response = client.post("/users", json={"username": "testuser", "email": "test@example.com", "age": 25})
    user_id = create_response.json()["id"]
    response = client.get(f"/users/{user_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["username"] == "testuser"
    assert data["id"] == user_id

def test_get_user_not_found(clear_db):
    response = client.get("/users/999")
    assert response.status_code == 404

def test_get_all_users(clear_db):
    client.post("/users", json={"username": "user1", "email": "user1@test.com", "age": 20})
    client.post("/users", json={"username": "user2", "email": "user2@test.com", "age": 30})
    response = client.get("/users")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2

def test_delete_user_success(clear_db):
    create_response = client.post("/users", json={"username": "testuser", "email": "test@example.com", "age": 25})
    user_id = create_response.json()["id"]
    response = client.delete(f"/users/{user_id}")
    assert response.status_code == 204
    get_response = client.get(f"/users/{user_id}")
    assert get_response.status_code == 404

def test_delete_user_not_found(clear_db):
    response = client.delete("/users/999")
    assert response.status_code == 404
