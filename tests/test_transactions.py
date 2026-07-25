def _signup_and_login(client, username):
    client.post("/signup", json={
        "username": username,
        "email": f"{username}@example.com",
        "name": username.title(),
        "password": "supersecret123",
    })
    login_resp = client.post("/login", data={
        "username": username,
        "password": "supersecret123",
    })
    token = login_resp.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def test_create_transaction_requires_existing_category(client):
    headers = _signup_and_login(client, "erin")
    response = client.post("/transactions/", json={
        "amount": 50.0,
        "category": "Groceries",
        "description": "Weekly shop",
        "transaction_type": "debit",
        "date": "2026-07-25",
    }, headers=headers)
    assert response.status_code == 400
    assert response.json()["detail"] == "Category not found"


def test_create_transaction_full_flow(client):
    headers = _signup_and_login(client, "frank")

    category_resp = client.post("/categories/", json={"name": "Groceries"}, headers=headers)
    assert category_resp.status_code == 200

    transaction_resp = client.post("/transactions/", json={
        "amount": 42.5,
        "category": "Groceries",
        "description": "Weekly shop",
        "transaction_type": "debit",
        "date": "2026-07-25",
    }, headers=headers)
    assert transaction_resp.status_code == 200
    body = transaction_resp.json()
    assert body["amount"] == 42.5
    assert body["category"] == "Groceries"

    list_resp = client.get("/transactions/", headers=headers)
    assert list_resp.status_code == 200
    assert len(list_resp.json()) == 1
