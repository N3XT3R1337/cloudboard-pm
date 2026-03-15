import asyncio
from datetime import date

import pytest
import pytest_asyncio
from httpx import AsyncClient, ASGITransport
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker

from app.database import Base, get_db
from app.main import app

TEST_DATABASE_URL = "sqlite+aiosqlite://"

engine = create_async_engine(TEST_DATABASE_URL, echo=False)
TestSessionLocal = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)


@pytest.fixture(scope="session")
def event_loop():
    loop = asyncio.new_event_loop()
    yield loop
    loop.close()


@pytest_asyncio.fixture(autouse=True)
async def setup_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)


@pytest_asyncio.fixture
async def async_session():
    async with TestSessionLocal() as session:
        yield session


async def override_get_db():
    async with TestSessionLocal() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()


app.dependency_overrides[get_db] = override_get_db


@pytest_asyncio.fixture
async def test_client():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        yield client


@pytest_asyncio.fixture
async def test_user(test_client: AsyncClient):
    response = await test_client.post("/api/auth/register", json={
        "email": "testuser@example.com",
        "username": "testuser",
        "full_name": "Test User",
        "password": "testpassword123",
    })
    assert response.status_code == 201
    return response.json()


@pytest_asyncio.fixture
async def auth_headers(test_client: AsyncClient, test_user):
    response = await test_client.post("/api/auth/login", data={
        "username": "testuser",
        "password": "testpassword123",
    })
    assert response.status_code == 200
    token = response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


@pytest_asyncio.fixture
async def second_user(test_client: AsyncClient):
    response = await test_client.post("/api/auth/register", json={
        "email": "second@example.com",
        "username": "seconduser",
        "full_name": "Second User",
        "password": "testpassword123",
    })
    assert response.status_code == 201
    return response.json()


@pytest_asyncio.fixture
async def test_team(test_client: AsyncClient, auth_headers, test_user):
    response = await test_client.post("/api/teams", json={
        "name": "Test Team",
        "slug": "test-team",
        "description": "A test team",
    }, headers=auth_headers)
    assert response.status_code == 201
    return response.json()


@pytest_asyncio.fixture
async def test_project(test_client: AsyncClient, auth_headers, test_team):
    response = await test_client.post("/api/projects", json={
        "name": "Test Project",
        "key": "TP",
        "description": "A test project",
        "team_id": test_team["id"],
    }, headers=auth_headers)
    assert response.status_code == 201
    return response.json()


@pytest_asyncio.fixture
async def test_board(test_client: AsyncClient, auth_headers, test_project):
    response = await test_client.post("/api/boards", json={
        "name": "Test Board",
        "board_type": "kanban",
        "project_id": test_project["id"],
    }, headers=auth_headers)
    assert response.status_code == 201
    return response.json()


@pytest_asyncio.fixture
async def test_sprint(test_client: AsyncClient, auth_headers, test_project):
    response = await test_client.post("/api/sprints", json={
        "name": "Sprint 1",
        "project_id": test_project["id"],
        "goal": "First sprint goal",
        "start_date": "2026-03-01",
        "end_date": "2026-03-15",
    }, headers=auth_headers)
    assert response.status_code == 201
    return response.json()


@pytest_asyncio.fixture
async def test_epic(test_client: AsyncClient, auth_headers, test_project):
    response = await test_client.post("/api/epics", json={
        "name": "Test Epic",
        "project_id": test_project["id"],
        "priority": "high",
    }, headers=auth_headers)
    assert response.status_code == 201
    return response.json()


@pytest_asyncio.fixture
async def test_issue(test_client: AsyncClient, auth_headers, test_project):
    response = await test_client.post("/api/issues", json={
        "title": "Test Issue",
        "description": "A test issue",
        "project_id": test_project["id"],
        "issue_type": "task",
        "priority": "medium",
    }, headers=auth_headers)
    assert response.status_code == 201
    return response.json()
