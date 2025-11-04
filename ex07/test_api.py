from fastapi.testclient import TestClient
from api import app
import pytest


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


def test_valid_account():
    """
    Test account creation
    """
    response = client.post(
        "/create", json={"name": "string", "age": 0, "email": "string", "balance": 0}
    )
    assert response.status_code == 201


@pytest.mark.parametrize(
    "request_json",
    [
        (
            {
                "name": 123,
                "age": 43,
                "email": "claramelo1982@42sp.org.br",
                "balance": 1000.00,
            }
        ),
        ({"age": "xxx", "email": "claramelo1982@42sp.org.br", "balance": 1000.00}),
        (
            {
                "name": "Clara Melo",
                "age": "xxx",
                "email": "claramelo1982@42sp.org.br",
                "balance": 1000.00,
            }
        ),
        (
            {
                "name": "Clara Melo",
                "email": "claramelo1982@42sp.org.br",
                "balance": 1000.00,
            }
        ),
        ({"name": "Clara Melo", "age": 43, "email": 0, "balance": 1000.00}),
        ({"name": "Clara Melo", "age": 43, "balance": 1000.00}),
        (
            {
                "name": "Clara Melo",
                "age": 43,
                "email": "claramelo1982@42sp.org.br",
                "balance": "abcd",
            }
        ),
        ({"name": "Clara Melo", "age": 43, "email": "claramelo1982@42sp.org.br"}),
    ],
    ids=[
        "invalid_name",
        "no_name",
        "invalid_age",
        "no_age",
        "invalid_email",
        "no_email",
        "invalid_balance",
        "no_balance",
    ],
)
def test_invalid_account(request_json):
    """
    Test invalid account
    """
    response = client.post("/create", json=request_json)
    assert response.status_code == 422
