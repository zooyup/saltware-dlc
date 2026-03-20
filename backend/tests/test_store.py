from fastapi.testclient import TestClient


def test_create_store(client: TestClient, auth_headers: dict):
    response = client.post("/api/v1/stores", json={
        "store_code": "test-store",
        "admin_username": "admin1",
        "admin_password": "pass1234",
    }, headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert data["store_code"] == "test-store"
    assert data["is_active"] is True


def test_create_store_duplicate(client: TestClient, auth_headers: dict):
    client.post("/api/v1/stores", json={
        "store_code": "dup-store",
        "admin_username": "admin1",
        "admin_password": "pass1234",
    }, headers=auth_headers)
    response = client.post("/api/v1/stores", json={
        "store_code": "dup-store",
        "admin_username": "admin2",
        "admin_password": "pass1234",
    }, headers=auth_headers)
    assert response.status_code == 409


def test_create_store_invalid_code(client: TestClient, auth_headers: dict):
    response = client.post("/api/v1/stores", json={
        "store_code": "INVALID CODE!",
        "admin_username": "admin1",
        "admin_password": "pass1234",
    }, headers=auth_headers)
    assert response.status_code == 422


def test_list_stores(client: TestClient, auth_headers: dict):
    client.post("/api/v1/stores", json={
        "store_code": "store-a",
        "admin_username": "admin1",
        "admin_password": "pass1234",
    }, headers=auth_headers)
    response = client.get("/api/v1/stores", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert len(data["stores"]) >= 1


def test_toggle_store(client: TestClient, auth_headers: dict):
    create_resp = client.post("/api/v1/stores", json={
        "store_code": "toggle-store",
        "admin_username": "admin1",
        "admin_password": "pass1234",
    }, headers=auth_headers)
    store_id = create_resp.json()["id"]

    response = client.patch(f"/api/v1/stores/{store_id}/toggle", headers=auth_headers)
    assert response.status_code == 200
    assert response.json()["is_active"] is False

    response = client.patch(f"/api/v1/stores/{store_id}/toggle", headers=auth_headers)
    assert response.json()["is_active"] is True


def test_delete_store(client: TestClient, auth_headers: dict):
    create_resp = client.post("/api/v1/stores", json={
        "store_code": "delete-store",
        "admin_username": "admin1",
        "admin_password": "pass1234",
    }, headers=auth_headers)
    store_id = create_resp.json()["id"]

    response = client.delete(f"/api/v1/stores/{store_id}", headers=auth_headers)
    assert response.status_code == 200

    list_resp = client.get("/api/v1/stores", headers=auth_headers)
    store_codes = [s["store_code"] for s in list_resp.json()["stores"]]
    assert "delete-store" not in store_codes


def test_store_api_requires_auth(client: TestClient):
    response = client.get("/api/v1/stores")
    assert response.status_code == 403
