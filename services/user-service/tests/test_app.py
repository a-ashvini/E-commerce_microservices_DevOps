
import pytest
from app import app, users


@pytest.fixture
def client():
    original_users = users.copy()

    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client

    users.clear()
    users.extend(original_users)


def test_health_check(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json["status"] == "healthy"


def test_get_all_users(client):
    response = client.get("/users")

    assert response.status_code == 200
    assert len(response.json) >= 2


def test_get_user_by_id(client):
    response = client.get("/users/1")

    assert response.status_code == 200
    assert response.json["name"] == "Rahul"


def test_user_not_found(client):
    response = client.get("/users/99")

    assert response.status_code == 404


def test_create_user(client):
    response = client.post(
        "/users",
        json={
            "name": "Test User",
            "email": "test@example.com"
        }
    )

    assert response.status_code == 201
    assert response.json["name"] == "Test User"

