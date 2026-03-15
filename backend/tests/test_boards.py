import pytest
from httpx import AsyncClient


pytestmark = pytest.mark.asyncio


async def test_create_board(test_client: AsyncClient, auth_headers, test_project):
    response = await test_client.post("/api/boards", json={
        "name": "New Board",
        "board_type": "kanban",
        "project_id": test_project["id"],
    }, headers=auth_headers)
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "New Board"
    assert data["board_type"] == "kanban"
    assert data["columns"] is not None


async def test_list_boards(test_client: AsyncClient, auth_headers, test_board, test_project):
    response = await test_client.get(
        f"/api/boards?project_id={test_project['id']}",
        headers=auth_headers,
    )
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 1


async def test_get_board(test_client: AsyncClient, auth_headers, test_board):
    board_id = test_board["id"]
    response = await test_client.get(f"/api/boards/{board_id}", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == board_id
    assert data["name"] == "Test Board"


async def test_update_board(test_client: AsyncClient, auth_headers, test_board):
    board_id = test_board["id"]
    response = await test_client.put(f"/api/boards/{board_id}", json={
        "name": "Updated Board",
    }, headers=auth_headers)
    assert response.status_code == 200
    assert response.json()["name"] == "Updated Board"


async def test_update_board_columns(test_client: AsyncClient, auth_headers, test_board):
    board_id = test_board["id"]
    response = await test_client.put(f"/api/boards/{board_id}/columns", json={
        "columns": [
            {"name": "Todo", "status_mapping": ["todo"], "wip_limit": None, "order": 0},
            {"name": "Done", "status_mapping": ["done"], "wip_limit": None, "order": 1},
        ],
    }, headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert len(data["columns"]) == 2
    assert data["columns"][0]["name"] == "Todo"
