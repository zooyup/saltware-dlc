import pytest
from fastapi.testclient import TestClient
from sqlmodel import SQLModel, Session, create_engine
from sqlmodel.pool import StaticPool
from app.main import app
from app.database import get_session


@pytest.fixture(name="session")
def session_fixture():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    SQLModel.metadata.create_all(engine)
    with Session(engine) as session:
        yield session


@pytest.fixture(name="client")
def client_fixture(session: Session):
    def get_session_override():
        yield session

    app.dependency_overrides[get_session] = get_session_override
    client = TestClient(app)
    yield client
    app.dependency_overrides.clear()


@pytest.fixture(name="super_admin_token")
def super_admin_token_fixture(client: TestClient):
    response = client.post("/api/v1/auth/super-admin/login", json={
        "username": "superadmin",
        "password": "admin1234",
    })
    return response.json()["access_token"]


@pytest.fixture(name="auth_headers")
def auth_headers_fixture(super_admin_token: str):
    return {"Authorization": f"Bearer {super_admin_token}"}
