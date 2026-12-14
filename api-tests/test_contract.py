from app.main import create_app
import pytest

@pytest.fixture
def client(tmp_path):
    return create_app({"TESTING": True, "DATABASE": str(tmp_path / "api.db")}).test_client()

def test_TC_API_001_catalogue_contract(client):
    response = client.get("/api/products")
    assert response.status_code == 200
    assert response.is_json
    for product in response.json:
        assert {"id", "name", "price_pence", "stock"} <= product.keys()

def test_TC_API_002_empty_checkout(client):
    assert client.post("/api/register", json={"email":"api@example.test","password":"Example123","display_name":"API"}).status_code == 201
    response = client.post("/api/checkout")
    assert response.status_code == 400
    assert response.json["error"] == "Basket is empty"

def test_TC_API_003_invalid_json(client):
    response = client.post("/api/basket", json=[])
    assert response.status_code == 400
    assert "error" in response.json
