import pytest


@pytest.fixture()
def user_id(client):
    return client.post("/users", json={"email": "a@example.com"}).json()["id"]


def test_create_document(client, user_id):
    r = client.post("/documents", json={"user_id": user_id, "filename": "spec.pdf"})
    assert r.status_code == 201
    body = r.json()
    assert body["filename"] == "spec.pdf"
    assert body["status"] == "uploaded"


def test_create_document_for_missing_user_returns_404(client):
    r = client.post("/documents", json={"user_id": 999, "filename": "spec.pdf"})
    assert r.status_code == 404


def test_empty_filename_returns_422(client, user_id):
    r = client.post("/documents", json={"user_id": user_id, "filename": ""})
    assert r.status_code == 422


def test_list_documents_pagination(client, user_id):
    for i in range(5):
        client.post("/documents", json={"user_id": user_id, "filename": f"f{i}.pdf"})

    r = client.get("/documents", params={"limit": 2, "offset": 1})
    assert [d["filename"] for d in r.json()] == ["f1.pdf", "f2.pdf"]


def test_delete_document(client, user_id):
    doc = client.post(
        "/documents", json={"user_id": user_id, "filename": "x.pdf"}
    ).json()
    assert client.delete(f"/documents/{doc['id']}").status_code == 204
    assert client.get(f"/documents/{doc['id']}").status_code == 404
