import pytest
from httpx import AsyncClient


pytestmark = pytest.mark.asyncio


async def test_list_users(test_client: AsyncClient, auth_headers, test_user):
    response = await test_client.get("/api/users", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 1


async def test_get_user(test_client: AsyncClient, auth_headers, test_user):
    user_id = test_user["id"]
    response = await test_client.get(f"/api/users/{user_id}", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == user_id
    assert data["email"] == "testuser@example.com"


async def test_get_user_not_found(test_client: AsyncClient, auth_headers, test_user):
    response = await test_client.get("/api/users/99999", headers=auth_headers)
    assert response.status_code == 404
    assert "User not found" in response.json()["detail"]


async def test_update_user(test_client: AsyncClient, auth_headers, test_user):
    user_id = test_user["id"]
    response = await test_client.put(f"/api/users/{user_id}", json={
        "full_name": "Updated Full Name",
    }, headers=auth_headers)
    assert response.status_code == 200
    assert response.json()["full_name"] == "Updated Full Name"


async def test_delete_user(test_client: AsyncClient, auth_headers, test_user, second_user):
    user_id = second_user["id"]
    response = await test_client.delete(f"/api/users/{user_id}", headers=auth_headers)
    assert response.status_code == 204
