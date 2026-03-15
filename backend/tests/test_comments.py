import pytest
from httpx import AsyncClient


pytestmark = pytest.mark.asyncio


async def test_create_comment(test_client: AsyncClient, auth_headers, test_issue):
    issue_id = test_issue["id"]
    response = await test_client.post(f"/api/issues/{issue_id}/comments", json={
        "content": "This is a test comment",
    }, headers=auth_headers)
    assert response.status_code == 201
    data = response.json()
    assert data["content"] == "This is a test comment"
    assert data["issue_id"] == issue_id


async def test_list_comments(test_client: AsyncClient, auth_headers, test_issue):
    issue_id = test_issue["id"]
    await test_client.post(f"/api/issues/{issue_id}/comments", json={
        "content": "Comment for listing",
    }, headers=auth_headers)

    response = await test_client.get(f"/api/issues/{issue_id}/comments", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 1


async def test_update_comment(test_client: AsyncClient, auth_headers, test_issue):
    issue_id = test_issue["id"]
    create_resp = await test_client.post(f"/api/issues/{issue_id}/comments", json={
        "content": "Original content",
    }, headers=auth_headers)
    comment_id = create_resp.json()["id"]

    response = await test_client.put(f"/api/comments/{comment_id}", json={
        "content": "Updated content",
    }, headers=auth_headers)
    assert response.status_code == 200
    assert response.json()["content"] == "Updated content"


async def test_delete_comment(test_client: AsyncClient, auth_headers, test_issue):
    issue_id = test_issue["id"]
    create_resp = await test_client.post(f"/api/issues/{issue_id}/comments", json={
        "content": "To be deleted",
    }, headers=auth_headers)
    comment_id = create_resp.json()["id"]

    response = await test_client.delete(f"/api/comments/{comment_id}", headers=auth_headers)
    assert response.status_code == 204
