from fastapi.testclient import TestClient
from api import app


client = TestClient(app)


def test_get():
    """
    Test get api /
    """
    expected = "Bem-vindo à minha API!"
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["message"] == expected


def test_post():
    """
    Test post api /
    """
    response = client.post("/", json={"text": "test"})
    assert response.status_code == 201


def test_post_empty_json():
    """
    Test post api / when send empty json
    """
    expected = "Empty request body"
    response = client.post("/", json="")
    assert response.status_code == 400
    data = response.json()
    assert data["detail"] == expected


def test_post_invalid_json():
    """
    Test post api / when send invalid json
    """
    expected = "Invalid or empty JSON body"
    response = client.post(
        "/", content="<msg>test</msg>", headers={"Content-Type": "application/json"}
    )
    assert response.status_code == 400
    data = response.json()
    assert data["detail"] == expected
