import pytest
from httpx import AsyncClient


pytestmark = pytest.mark.asyncio


async def test_create_epic(test_client: AsyncClient, auth_headers, test_project):
    response = await test_client.post("/api/epics", json={
        "name": "New Epic",
        "project_id": test_project["id"],
        "priority": "high",
        "description": "Epic description",
    }, headers=auth_headers)
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "New Epic"
    assert data["priority"] == "high"
    assert data["status"] == "todo"
    assert data["key"].startswith(test_project["key"])


async def test_list_epics(test_client: AsyncClient, auth_headers, test_epic, test_project):
    response = await test_client.get(
        f"/api/epics?project_id={test_project['id']}",
        headers=auth_headers,
    )
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 1


async def test_get_epic(test_client: AsyncClient, auth_headers, test_epic):
    epic_id = test_epic["id"]
    response = await test_client.get(f"/api/epics/{epic_id}", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == epic_id
    assert data["name"] == "Test Epic"


async def test_update_epic(test_client: AsyncClient, auth_headers, test_epic):
    epic_id = test_epic["id"]
    response = await test_client.put(f"/api/epics/{epic_id}", json={
        "name": "Updated Epic",
        "status": "in_progress",
    }, headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Updated Epic"
    assert data["status"] == "in_progress"


async def test_get_epic_issues(test_client: AsyncClient, auth_headers, test_epic, test_project):
    await test_client.post("/api/issues", json={
        "title": "Epic Issue",
        "project_id": test_project["id"],
        "epic_id": test_epic["id"],
    }, headers=auth_headers)
    epic_id = test_epic["id"]
    response = await test_client.get(f"/api/epics/{epic_id}/issues", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 1
