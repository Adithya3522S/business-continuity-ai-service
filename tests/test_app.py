import pytest

from app import app


@pytest.fixture
def client():

    app.config["TESTING"] = True

    with app.test_client() as client:

        yield client


def test_home(client):

    response = client.get("/")

    assert response.status_code == 200

    data = response.get_json()

    assert "message" in data


def test_health(client):

    response = client.get("/health")

    assert response.status_code == 200

    data = response.get_json()

    assert data["status"] == "healthy"


def test_recommend(client):

    payload = {
        "incident": "Flood damaged servers"
    }

    response = client.post(
        "/recommend",
        json=payload
    )

    assert response.status_code == 200

    data = response.get_json()

    assert "recommendations" in data


def test_describe(client):

    payload = {
        "incident": "Cyberattack affected database"
    }

    response = client.post(
        "/describe",
        json=payload
    )

    assert response.status_code == 200

    data = response.get_json()

    assert "analysis" in data


def test_memory_search(client):

    payload = {
        "incident": "Flood damaged servers"
    }

    response = client.post(
        "/memory/search",
        json=payload
    )

    assert response.status_code == 200

    data = response.get_json()

    assert "similar_incidents" in data