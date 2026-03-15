import pytest
from httpx import AsyncClient


pytestmark = pytest.mark.asyncio


async def test_create_team(test_client: AsyncClient, auth_headers, test_user):
    response = await test_client.post("/api/teams", json={
        "name": "New Team",
        "slug": "new-team",
        "description": "A new team",
    }, headers=auth_headers)
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "New Team"
    assert data["slug"] == "new-team"
    assert data["owner_id"] == test_user["id"]


async def test_list_teams(test_client: AsyncClient, auth_headers, test_team):
    response = await test_client.get("/api/teams", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 1


async def test_get_team(test_client: AsyncClient, auth_headers, test_team):
    team_id = test_team["id"]
    response = await test_client.get(f"/api/teams/{team_id}", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == team_id
    assert data["name"] == "Test Team"


async def test_update_team(test_client: AsyncClient, auth_headers, test_team):
    team_id = test_team["id"]
    response = await test_client.put(f"/api/teams/{team_id}", json={
        "name": "Updated Team Name",
    }, headers=auth_headers)
    assert response.status_code == 200
    assert response.json()["name"] == "Updated Team Name"


async def test_add_team_member(test_client: AsyncClient, auth_headers, test_team, second_user):
    team_id = test_team["id"]
    response = await test_client.post(f"/api/teams/{team_id}/members", json={
        "user_id": second_user["id"],
        "role": "member",
    }, headers=auth_headers)
    assert response.status_code == 201
    data = response.json()
    assert data["user_id"] == second_user["id"]
    assert data["role"] == "member"


async def test_remove_team_member(test_client: AsyncClient, auth_headers, test_team, second_user):
    team_id = test_team["id"]
    await test_client.post(f"/api/teams/{team_id}/members", json={
        "user_id": second_user["id"],
        "role": "member",
    }, headers=auth_headers)
    response = await test_client.delete(
        f"/api/teams/{team_id}/members/{second_user['id']}",
        headers=auth_headers,
    )
    assert response.status_code == 204
