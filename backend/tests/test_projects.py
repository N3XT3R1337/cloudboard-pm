import pytest
from httpx import AsyncClient


pytestmark = pytest.mark.asyncio


async def test_create_project(test_client: AsyncClient, auth_headers, test_team):
    response = await test_client.post("/api/projects", json={
        "name": "New Project",
        "key": "NP",
        "description": "A new project",
        "team_id": test_team["id"],
    }, headers=auth_headers)
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "New Project"
    assert data["key"] == "NP"
    assert data["status"] == "active"
    assert data["issue_counter"] == 0


async def test_list_projects(test_client: AsyncClient, auth_headers, test_project):
    response = await test_client.get("/api/projects", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 1


async def test_get_project(test_client: AsyncClient, auth_headers, test_project):
    project_id = test_project["id"]
    response = await test_client.get(f"/api/projects/{project_id}", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == project_id
    assert data["name"] == "Test Project"


async def test_update_project(test_client: AsyncClient, auth_headers, test_project):
    project_id = test_project["id"]
    response = await test_client.put(f"/api/projects/{project_id}", json={
        "name": "Updated Project",
        "description": "Updated description",
    }, headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Updated Project"
    assert data["description"] == "Updated description"


async def test_delete_project(test_client: AsyncClient, auth_headers, test_team):
    create_resp = await test_client.post("/api/projects", json={
        "name": "To Delete",
        "key": "DEL",
        "team_id": test_team["id"],
    }, headers=auth_headers)
    project_id = create_resp.json()["id"]
    response = await test_client.delete(f"/api/projects/{project_id}", headers=auth_headers)
    assert response.status_code == 204


async def test_project_stats(test_client: AsyncClient, auth_headers, test_project):
    project_id = test_project["id"]
    response = await test_client.get(f"/api/projects/{project_id}/stats", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert "total_issues" in data
    assert "open_issues" in data
    assert "closed_issues" in data
    assert "total_story_points" in data
    assert "completed_story_points" in data
    assert "active_sprints" in data
    assert "team_members" in data
