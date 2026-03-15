from unittest.mock import patch
from datetime import datetime, timedelta, timezone

import pytest
import pytest_asyncio
from httpx import AsyncClient
from jose import jwt

from app.config import settings


pytestmark = pytest.mark.asyncio


async def test_register_user(test_client: AsyncClient):
    response = await test_client.post("/api/auth/register", json={
        "email": "newuser@example.com",
        "username": "newuser",
        "full_name": "New User",
        "password": "securepass123",
    })
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == "newuser@example.com"
    assert data["username"] == "newuser"
    assert data["full_name"] == "New User"
    assert data["is_active"] is True


async def test_register_duplicate_email(test_client: AsyncClient, test_user):
    response = await test_client.post("/api/auth/register", json={
        "email": "testuser@example.com",
        "username": "anotheruser",
        "full_name": "Another User",
        "password": "securepass123",
    })
    assert response.status_code == 400
    assert "already registered" in response.json()["detail"]


async def test_login_success(test_client: AsyncClient, test_user):
    response = await test_client.post("/api/auth/login", data={
        "username": "testuser",
        "password": "testpassword123",
    })
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"


async def test_login_wrong_password(test_client: AsyncClient, test_user):
    response = await test_client.post("/api/auth/login", data={
        "username": "testuser",
        "password": "wrongpassword",
    })
    assert response.status_code == 401
    assert "Incorrect username or password" in response.json()["detail"]


async def test_get_current_user(test_client: AsyncClient, auth_headers, test_user):
    response = await test_client.get("/api/auth/me", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert data["email"] == "testuser@example.com"
    assert data["username"] == "testuser"


async def test_update_profile(test_client: AsyncClient, auth_headers, test_user):
    response = await test_client.put("/api/auth/me", json={
        "full_name": "Updated Name",
    }, headers=auth_headers)
    assert response.status_code == 200
    assert response.json()["full_name"] == "Updated Name"


async def test_register_invalid_email(test_client: AsyncClient):
    response = await test_client.post("/api/auth/register", json={
        "email": "missing@fields.com",
    })
    assert response.status_code == 422


async def test_token_expired(test_client: AsyncClient, test_user):
    expired_token = jwt.encode(
        {"sub": str(test_user["id"]), "exp": datetime.now(timezone.utc) - timedelta(hours=1)},
        settings.SECRET_KEY,
        algorithm=settings.ALGORITHM,
    )
    response = await test_client.get("/api/auth/me", headers={
        "Authorization": f"Bearer {expired_token}",
    })
    assert response.status_code == 401
