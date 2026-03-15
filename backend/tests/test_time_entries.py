import pytest
from httpx import AsyncClient


pytestmark = pytest.mark.asyncio


async def test_create_time_entry(test_client: AsyncClient, auth_headers, test_issue):
    response = await test_client.post("/api/time-entries", json={
        "issue_id": test_issue["id"],
        "description": "Worked on feature",
        "time_spent": 120,
        "date_logged": "2026-03-15",
    }, headers=auth_headers)
    assert response.status_code == 201
    data = response.json()
    assert data["time_spent"] == 120
    assert data["issue_id"] == test_issue["id"]
    assert data["description"] == "Worked on feature"


async def test_list_time_entries(test_client: AsyncClient, auth_headers, test_issue):
    await test_client.post("/api/time-entries", json={
        "issue_id": test_issue["id"],
        "time_spent": 60,
        "date_logged": "2026-03-14",
    }, headers=auth_headers)

    response = await test_client.get(
        f"/api/time-entries?issue_id={test_issue['id']}",
        headers=auth_headers,
    )
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 1


async def test_update_time_entry(test_client: AsyncClient, auth_headers, test_issue):
    create_resp = await test_client.post("/api/time-entries", json={
        "issue_id": test_issue["id"],
        "time_spent": 30,
        "date_logged": "2026-03-13",
    }, headers=auth_headers)
    entry_id = create_resp.json()["id"]

    response = await test_client.put(f"/api/time-entries/{entry_id}", json={
        "time_spent": 45,
        "description": "Updated work log",
    }, headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert data["time_spent"] == 45
    assert data["description"] == "Updated work log"


async def test_delete_time_entry(test_client: AsyncClient, auth_headers, test_issue):
    create_resp = await test_client.post("/api/time-entries", json={
        "issue_id": test_issue["id"],
        "time_spent": 15,
        "date_logged": "2026-03-12",
    }, headers=auth_headers)
    entry_id = create_resp.json()["id"]

    response = await test_client.delete(f"/api/time-entries/{entry_id}", headers=auth_headers)
    assert response.status_code == 204
