import pytest
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession

from tests.conftest import (auth_header, create_test_user, login_user,
                            seed_admin_user)


@pytest.mark.anyio
async def test_get_users_empty(client: AsyncClient, db_session: AsyncSession):
    # Step 1 — seed an admin user directly into the DB (no API auth needed)
    await seed_admin_user(db_session)

    # Step 2 — log in and get the JWT token
    token = await login_user(client)

    # Step 3 — call the admin-only endpoint with the Authorization header
    response = await client.get("/api/users", headers=auth_header(token))
    assert response.status_code == 200
    data = response.json()
    assert "data" in data
    assert "pagination" in data

@pytest.mark.anyio
async def test_get_users_unauthorized(client: AsyncClient):
    # No token provided — should return 401 Unauthorized
    response = await client.get("/api/users")
    assert response.status_code == 401
    assert response.json() == {"detail": "Could not validate credentials. Please log in again."}


@pytest.mark.anyio
async def test_create_user(client: AsyncClient, db_session: AsyncSession):
    # Step 1 — seed admin directly into DB
    await seed_admin_user(db_session)

    # Step 2 — login as admin to get token
    token = await login_user(client)

    # Step 3 — create a new regular user via API using admin token
    user = await create_test_user(client, token=token, username="newuser",
                                  email="test@gmail.com", firstname="New", lastname="User",
                                  password="Testpass1!", confirmed_password="Testpass1!",
                                  bio="new user bio", isadmin=False, isactive=True)

    # Step 4 — assert the response data and statuscode
    assert user["username"] == "newuser"
    assert user["email"] == "test@gmail.com"
    assert user["firstname"] == "New"
    assert user["lastname"] == "User"
    assert user["bio"] == "new user bio"
    assert user["isadmin"] == False
    assert user["isactive"] == True


@pytest.mark.anyio
async def test_create_user2(client: AsyncClient, db_session: AsyncSession):
    # Step 1 — seed admin directly into DB
    await seed_admin_user(db_session)

    # Step 2 — login as admin to get token
    token = await login_user(client)

    # Step 3 — create a new regular user via API using admin token
    # create_test_user internally asserts status_code == 201
    data = await create_test_user(client, token=token)

    # Step 4 — assert the response data
    assert data["username"] == "testuser"
