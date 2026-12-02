def test_create_and_get_user(client):
    r = client.post("/users", json={"email": "a@example.com"})
    assert r.status_code == 201
    user = r.json()
    assert user["email"] == "a@example.com"

    r = client.get(f"/users/{user['id']}")
    assert r.status_code == 200
    assert r.json()["id"] == user["id"]


def test_duplicate_email_returns_409(client):
    client.post("/users", json={"email": "a@example.com"})
    r = client.post("/users", json={"email": "a@example.com"})
    assert r.status_code == 409


def test_invalid_email_returns_422(client):
    r = client.post("/users", json={"email": "not-an-email"})
    assert r.status_code == 422


def test_get_missing_user_returns_404(client):
    assert client.get("/users/999").status_code == 404
