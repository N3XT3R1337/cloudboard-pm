import pytest
from httpx import AsyncClient


pytestmark = pytest.mark.asyncio


async def test_create_sprint(test_client: AsyncClient, auth_headers, test_project):
    response = await test_client.post("/api/sprints", json={
        "name": "New Sprint",
        "project_id": test_project["id"],
        "goal": "Sprint goal",
        "start_date": "2026-04-01",
        "end_date": "2026-04-15",
    }, headers=auth_headers)
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "New Sprint"
    assert data["status"] == "planning"
    assert data["goal"] == "Sprint goal"


async def test_list_sprints(test_client: AsyncClient, auth_headers, test_sprint, test_project):
    response = await test_client.get(
        f"/api/sprints?project_id={test_project['id']}",
        headers=auth_headers,
    )
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 1


async def test_get_sprint(test_client: AsyncClient, auth_headers, test_sprint):
    sprint_id = test_sprint["id"]
    response = await test_client.get(f"/api/sprints/{sprint_id}", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == sprint_id
    assert data["name"] == "Sprint 1"


async def test_update_sprint(test_client: AsyncClient, auth_headers, test_sprint):
    sprint_id = test_sprint["id"]
    response = await test_client.put(f"/api/sprints/{sprint_id}", json={
        "name": "Updated Sprint",
        "goal": "Updated goal",
    }, headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Updated Sprint"
    assert data["goal"] == "Updated goal"


async def test_start_sprint(test_client: AsyncClient, auth_headers, test_sprint):
    sprint_id = test_sprint["id"]
    response = await test_client.post(f"/api/sprints/{sprint_id}/start", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "active"


async def test_complete_sprint(test_client: AsyncClient, auth_headers, test_sprint):
    sprint_id = test_sprint["id"]
    await test_client.post(f"/api/sprints/{sprint_id}/start", headers=auth_headers)
    response = await test_client.post(f"/api/sprints/{sprint_id}/complete", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "completed"


async def test_get_sprint_issues(test_client: AsyncClient, auth_headers, test_sprint, test_project):
    await test_client.post("/api/issues", json={
        "title": "Sprint Issue",
        "project_id": test_project["id"],
        "sprint_id": test_sprint["id"],
    }, headers=auth_headers)
    sprint_id = test_sprint["id"]
    response = await test_client.get(f"/api/sprints/{sprint_id}/issues", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 1
