import pytest
from httpx import AsyncClient, ASGITransport
from faker import Faker
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from main import app, db

fake = Faker()

@pytest.fixture
async def client():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as c:
        yield c

@pytest.fixture
def clear_db():
    db.clear()
    yield
    db.clear()

@pytest.mark.asyncio
async def test_create_user(client, clear_db):
    username = fake.user_name()
    age = fake.random_int(18, 99)
    response = await client.post("/users", json={"username": username, "age": age})
    assert response.status_code == 201
    data = response.json()
    assert data["username"] == username
    assert data["age"] == age
    assert "id" in data

@pytest.mark.asyncio
async def test_get_user_success(client, clear_db):
    username = fake.user_name()
    age = fake.random_int(18, 99)
    create_response = await client.post("/users", json={"username": username, "age": age})
    user_id = create_response.json()["id"]
    response = await client.get(f"/users/{user_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["username"] == username
    assert data["age"] == age
    assert data["id"] == user_id

@pytest.mark.asyncio
async def test_get_user_not_found(client, clear_db):
    response = await client.get("/users/99999")
    assert response.status_code == 404

@pytest.mark.asyncio
async def test_delete_user_success(client, clear_db):
    username = fake.user_name()
    age = fake.random_int(18, 99)
    create_response = await client.post("/users", json={"username": username, "age": age})
    user_id = create_response.json()["id"]
    response = await client.delete(f"/users/{user_id}")
    assert response.status_code == 204
    get_response = await client.get(f"/users/{user_id}")
    assert get_response.status_code == 404

@pytest.mark.asyncio
async def test_delete_user_not_found(client, clear_db):
    response = await client.delete("/users/99999")
    assert response.status_code == 404
