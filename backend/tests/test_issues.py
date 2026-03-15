import pytest
from httpx import AsyncClient


pytestmark = pytest.mark.asyncio


async def test_create_issue(test_client: AsyncClient, auth_headers, test_project):
    response = await test_client.post("/api/issues", json={
        "title": "New Issue",
        "description": "Issue description",
        "project_id": test_project["id"],
        "issue_type": "task",
        "priority": "high",
        "story_points": 5,
    }, headers=auth_headers)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "New Issue"
    assert data["priority"] == "high"
    assert data["status"] == "backlog"
    assert data["story_points"] == 5
    assert data["key"].startswith(test_project["key"])


async def test_list_issues(test_client: AsyncClient, auth_headers, test_issue, test_project):
    response = await test_client.get(
        f"/api/issues?project_id={test_project['id']}",
        headers=auth_headers,
    )
    assert response.status_code == 200
    data = response.json()
    assert "items" in data
    assert "total" in data
    assert data["total"] >= 1
    assert len(data["items"]) >= 1


async def test_get_issue(test_client: AsyncClient, auth_headers, test_issue):
    issue_id = test_issue["id"]
    response = await test_client.get(f"/api/issues/{issue_id}", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == issue_id
    assert data["title"] == "Test Issue"


async def test_update_issue(test_client: AsyncClient, auth_headers, test_issue):
    issue_id = test_issue["id"]
    response = await test_client.put(f"/api/issues/{issue_id}", json={
        "title": "Updated Issue",
        "priority": "critical",
    }, headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Updated Issue"
    assert data["priority"] == "critical"


async def test_delete_issue(test_client: AsyncClient, auth_headers, test_project):
    create_resp = await test_client.post("/api/issues", json={
        "title": "To Delete",
        "project_id": test_project["id"],
    }, headers=auth_headers)
    issue_id = create_resp.json()["id"]
    response = await test_client.delete(f"/api/issues/{issue_id}", headers=auth_headers)
    assert response.status_code == 204


async def test_change_status(test_client: AsyncClient, auth_headers, test_issue):
    issue_id = test_issue["id"]
    response = await test_client.put(f"/api/issues/{issue_id}/status", json={
        "status": "todo",
    }, headers=auth_headers)
    assert response.status_code == 200
    assert response.json()["status"] == "todo"


async def test_assign_issue(test_client: AsyncClient, auth_headers, test_issue, test_user):
    issue_id = test_issue["id"]
    response = await test_client.put(f"/api/issues/{issue_id}/assign", json={
        "assignee_id": test_user["id"],
    }, headers=auth_headers)
    assert response.status_code == 200
    assert response.json()["assignee_id"] == test_user["id"]


async def test_move_issue(test_client: AsyncClient, auth_headers, test_issue, test_sprint):
    issue_id = test_issue["id"]
    response = await test_client.put(f"/api/issues/{issue_id}/move", json={
        "sprint_id": test_sprint["id"],
        "position": 1,
    }, headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert data["sprint_id"] == test_sprint["id"]
    assert data["position"] == 1


async def test_create_issue_link(test_client: AsyncClient, auth_headers, test_project):
    resp1 = await test_client.post("/api/issues", json={
        "title": "Source Issue",
        "project_id": test_project["id"],
    }, headers=auth_headers)
    resp2 = await test_client.post("/api/issues", json={
        "title": "Target Issue",
        "project_id": test_project["id"],
    }, headers=auth_headers)
    source_id = resp1.json()["id"]
    target_id = resp2.json()["id"]

    response = await test_client.post(f"/api/issues/{source_id}/link", json={
        "target_issue_id": target_id,
        "link_type": "blocks",
    }, headers=auth_headers)
    assert response.status_code == 201
    data = response.json()
    assert data["source_issue_id"] == source_id
    assert data["target_issue_id"] == target_id
    assert data["link_type"] == "blocks"


async def test_get_subtasks(test_client: AsyncClient, auth_headers, test_issue, test_project):
    parent_id = test_issue["id"]
    await test_client.post("/api/issues", json={
        "title": "Subtask 1",
        "project_id": test_project["id"],
        "parent_id": parent_id,
        "issue_type": "subtask",
    }, headers=auth_headers)

    response = await test_client.get(f"/api/issues/{parent_id}/subtasks", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 1
    assert data[0]["parent_id"] == parent_id
