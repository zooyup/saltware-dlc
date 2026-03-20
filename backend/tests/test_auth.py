from fastapi.testclient import TestClient


def test_super_admin_login_success(client: TestClient):
    response = client.post("/api/v1/auth/super-admin/login", json={
        "username": "superadmin",
        "password": "admin1234",
    })
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"


def test_super_admin_login_wrong_password(client: TestClient):
    response = client.post("/api/v1/auth/super-admin/login", json={
        "username": "superadmin",
        "password": "wrongpassword",
    })
    assert response.status_code == 401


def test_super_admin_login_wrong_username(client: TestClient):
    response = client.post("/api/v1/auth/super-admin/login", json={
        "username": "wronguser",
        "password": "admin1234",
    })
    assert response.status_code == 401


def test_health_check(client: TestClient):
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
