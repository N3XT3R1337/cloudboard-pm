import pytest
from httpx import AsyncClient


pytestmark = pytest.mark.asyncio


async def test_create_label(test_client: AsyncClient, auth_headers, test_project):
    response = await test_client.post("/api/labels", json={
        "name": "Bug",
        "color": "#ff0000",
        "project_id": test_project["id"],
    }, headers=auth_headers)
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Bug"
    assert data["color"] == "#ff0000"
    assert data["project_id"] == test_project["id"]


async def test_list_labels(test_client: AsyncClient, auth_headers, test_project):
    await test_client.post("/api/labels", json={
        "name": "Feature",
        "color": "#00ff00",
        "project_id": test_project["id"],
    }, headers=auth_headers)

    response = await test_client.get(
        f"/api/labels?project_id={test_project['id']}",
        headers=auth_headers,
    )
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 1


async def test_update_label(test_client: AsyncClient, auth_headers, test_project):
    create_resp = await test_client.post("/api/labels", json={
        "name": "Old Label",
        "color": "#000000",
        "project_id": test_project["id"],
    }, headers=auth_headers)
    label_id = create_resp.json()["id"]

    response = await test_client.put(f"/api/labels/{label_id}", json={
        "name": "New Label",
        "color": "#ffffff",
    }, headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "New Label"
    assert data["color"] == "#ffffff"


async def test_delete_label(test_client: AsyncClient, auth_headers, test_project):
    create_resp = await test_client.post("/api/labels", json={
        "name": "To Delete",
        "color": "#123456",
        "project_id": test_project["id"],
    }, headers=auth_headers)
    label_id = create_resp.json()["id"]

    response = await test_client.delete(f"/api/labels/{label_id}", headers=auth_headers)
    assert response.status_code == 204
