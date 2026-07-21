import pytest
from fastapi import status
from httpx import AsyncClient
from app.schemas import UserCreate, UserInDB
from app.crud import create_user, get_user_by_email
from app.models import User

@pytest.mark.asyncio
async def test_create_user(client: AsyncClient):
    user_data = {
        "email": "test@example.com",
        "password": "testpassword",
        "full_name": "Test User"
    }
    response = await client.post("/users/", json=user_data)
    assert response.status_code == status.HTTP_201_CREATED
    data = response.json()
    assert data["email"] == user_data["email"]
    assert "id" in data

@pytest.mark.asyncio
async def test_create_user_existing_email(client: AsyncClient):
    user_data = {
        "email": "test@example.com",
        "password": "testpassword",
        "full_name": "Test User"
    }
    await create_user(UserCreate(**user_data))
    response = await client.post("/users/", json=user_data)
    assert response.status_code == status.HTTP_400_BAD_REQUEST

@pytest.mark.asyncio
async def test_get_user(client: AsyncClient, test_user: User):
    response = await client.get(f"/users/{test_user.id}")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["id"] == test_user.id
    assert data["email"] == test_user.email

@pytest.mark.asyncio
async def test_get_user_not_found(client: AsyncClient):
    response = await client.get("/users/999")
    assert response.status_code == status.HTTP_404_NOT_FOUND

@pytest.mark.asyncio
async def test_get_users(client: AsyncClient, test_user: User):
    response = await client.get("/users/")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 1
    assert any(user["id"] == test_user.id for user in data)

@pytest.mark.asyncio
async def test_update_user(client: AsyncClient, test_user: User):
    update_data = {"full_name": "Updated User"}
    response = await client.patch(f"/users/{test_user.id}", json=update_data)
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["full_name"] == update_data["full_name"]

@pytest.mark.asyncio
async def test_delete_user(client: AsyncClient, test_user: User):
    response = await client.delete(f"/users/{test_user.id}")
    assert response.status_code == status.HTTP_204_NO_CONTENT
    response = await client.get(f"/users/{test_user.id}")
    assert response.status_code == status.HTTP_404_NOT_FOUND