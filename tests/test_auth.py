def signup(client, username="mohan", password="mypassword123"):
    return client.post("/signup", json={"username": username, "password": password})


def test_signup_success(client):
    response = signup(client)
    assert response.status_code == 201
    data = response.json()
    assert data["username"] == "mohan"
    assert "password" not in data
    assert "hashed_password" not in data


def test_signup_duplicate_username_returns_400(client):
    signup(client)
    response = signup(client)
    assert response.status_code == 400


def test_login_with_wrong_password_returns_401(client):
    signup(client)
    response = client.post(
        "/login", data={"username": "mohan", "password": "wrongpassword"}
    )
    assert response.status_code == 401


def test_protected_route_without_token_returns_401(client):
    response = client.get("/users/me")
    assert response.status_code == 401


def test_login_and_access_protected_route(client):
    signup(client)
    login = client.post(
        "/login", data={"username": "mohan", "password": "mypassword123"}
    )
    assert login.status_code == 200
    token = login.json()["access_token"]

    response = client.get("/users/me", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    assert response.json()["username"] == "mohan"