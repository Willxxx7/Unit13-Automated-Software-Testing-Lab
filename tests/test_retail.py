import pytest

from app.main import calculate_discount


@pytest.mark.parametrize(
    ("subtotal_pence", "expected_discount_pence"),
    [
        (0, 0),
        (9999, 0),
        (10000, 1000),
        (24999, 2500),
        (25000, 5000),
        (40000, 8000),
    ],
)
@pytest.mark.test_id("TC-PY-001")
@pytest.mark.requirement("REQ-005", "REQ-006")
def test_discount_boundaries(subtotal_pence, expected_discount_pence):
    assert calculate_discount(subtotal_pence) == expected_discount_pence


@pytest.mark.test_id("TC-PY-002")
@pytest.mark.requirement("REQ-010")
def test_negative_discount_subtotal_raises_exception():
    with pytest.raises(ValueError, match="Subtotal cannot be negative"):
        calculate_discount(-1)


@pytest.mark.test_id("TC-PY-003")
@pytest.mark.requirement("REQ-003")
def test_product_catalogue(client):
    response = client.get("/api/products")
    assert response.status_code == 200
    products = response.get_json()
    assert len(products) == 5
    assert {product["name"] for product in products} >= {"Campus Hoodie", "Student Notebook"}


@pytest.mark.test_id("TC-PY-004")
@pytest.mark.requirement("REQ-001", "REQ-002")
def test_registration_login_and_logout(client):
    registration = client.post("/api/register", json={
        "email": "learner@example.test",
        "password": "password123",
        "display_name": "Synthetic Learner",
    })
    assert registration.status_code == 201

    logout = client.post("/api/logout")
    assert logout.status_code == 200

    login = client.post("/api/login", json={
        "email": "learner@example.test",
        "password": "password123",
    })
    assert login.status_code == 200


@pytest.mark.parametrize(
    ("payload", "expected_status"),
    [
        ({"email": "invalid", "password": "password123", "display_name": "Learner"}, 400),
        ({"email": "learner@example.test", "password": "short", "display_name": "Learner"}, 400),
        ({"email": "learner@example.test", "password": "password123", "display_name": ""}, 400),
    ],
)
@pytest.mark.test_id("TC-PY-005")
@pytest.mark.requirement("REQ-001", "REQ-010")
def test_registration_validation(client, payload, expected_status):
    response = client.post("/api/register", json=payload)
    assert response.status_code == expected_status


@pytest.mark.test_id("TC-PY-006")
@pytest.mark.requirement("REQ-001")
def test_duplicate_registration(client):
    payload = {"email": "same@example.test", "password": "password123", "display_name": "Learner"}
    assert client.post("/api/register", json=payload).status_code == 201
    duplicate = client.post("/api/register", json=payload)
    assert duplicate.status_code == 409


@pytest.mark.test_id("TC-PY-007")
@pytest.mark.requirement("REQ-002", "REQ-010")
def test_invalid_login(client):
    response = client.post("/api/login", json={"email": "missing@example.test", "password": "wrongpassword"})
    assert response.status_code == 401


@pytest.mark.test_id("TC-PY-008")
@pytest.mark.requirement("REQ-004", "REQ-007", "REQ-008")
def test_basket_stock_validation_and_checkout(client):
    assert client.post("/api/basket", json={"product_id": 1, "quantity": 2}).status_code == 200
    basket = client.get("/api/basket").get_json()
    assert basket["subtotal_pence"] == 7998

    over_stock = client.post("/api/basket", json={"product_id": 1, "quantity": 26})
    assert over_stock.status_code == 400

    unauthorised = client.post("/api/checkout")
    assert unauthorised.status_code == 401

    client.post("/api/register", json={
        "email": "buyer@example.test",
        "password": "password123",
        "display_name": "Synthetic Buyer",
    })
    checkout = client.post("/api/checkout")
    assert checkout.status_code == 201
    order = checkout.get_json()
    assert order["status"] == "confirmed"
    assert order["subtotal_pence"] == 7998


@pytest.mark.test_id("TC-PY-009")
@pytest.mark.requirement("REQ-004", "REQ-010")
def test_negative_basket_quantity(client):
    response = client.post("/api/basket", json={"product_id": 1, "quantity": -1})
    assert response.status_code == 400
