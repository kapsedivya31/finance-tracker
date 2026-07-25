def test_signup_creates_user(client):
    response = client.post("/signup", json={
        "username": "alice",
        "email": "alice@example.com",
        "name": "Alice",
        "password": "supersecret123",
    })
    assert response.status_code == 201


def test_signup_duplicate_username_fails(client):
    client.post("/signup", json={
        "username": "bob",
        "email": "bob@example.com",
        "name": "Bob",
        "password": "supersecret123",
    })
    response = client.post("/signup", json={
        "username": "bob",
        "email": "bob2@example.com",
        "name": "Bob",
        "password": "supersecret123",
    })
    assert response.status_code == 400


def test_login_with_valid_credentials_returns_token(client):
    client.post("/signup", json={
        "username": "carol",
        "email": "carol@example.com",
        "name": "Carol",
        "password": "supersecret123",
    })
    response = client.post("/login", data={
        "username": "carol",
        "password": "supersecret123",
    })
    assert response.status_code == 200
    body = response.json()
    assert "access_token" in body


def test_login_with_wrong_password_fails(client):
    client.post("/signup", json={
        "username": "dave",
        "email": "dave@example.com",
        "name": "Dave",
        "password": "supersecret123",
    })
    response = client.post("/login", data={
        "username": "dave",
        "password": "wrongpassword",
    })
    assert response.status_code == 401
