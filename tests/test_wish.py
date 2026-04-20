import pytest
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession

from tests.conftest import (auth_header, create_test_user, login_user,
                            seed_admin_user)


@pytest.mark.anyio
async def test_create_wish_for_testuser(client: AsyncClient, db_session: AsyncSession):
    # Step 1 — seed admin directly into DB
    await seed_admin_user(db_session)

    # Step 2 — login as admin to get token
    admin_token = await login_user(client)

    # Step 3 — create a regular testuser via admin token
    user = await create_test_user(client, token=admin_token,
                                  username="testuser", email="testuser@example.com",
                                  password="Testpass1!", confirmed_password="Testpass1!")

    # Step 4 — login as testuser to get their token
    testuser_token = await login_user(client, username="testuser", password="Testpass1!")

    # Step 5 — create a wish as testuser (must use testuser's own id)
    response = await client.post(
        "/api/wish/create",
        json={
            "user_id": user["id"],
            "astrology_message": "my first wish",
            "status": "pending",
            "wish_list": {
                "Fitness": {"item1": "Dumbbells", "item2": "Mat", "item3": "Bottle"}
            }
        },
        headers=auth_header(testuser_token)
    )

    # Step 6 — assert the response
    assert response.status_code == 201
    data = response.json()
    assert data["astrology_message"] == "my first wish"
    assert data["status"] == "pending"
    assert data["userinfo"]["username"] == "testuser"


@pytest.mark.anyio
async def test_create_wish_nonexistent_user(client: AsyncClient, db_session: AsyncSession):
    # Seed admin and login
    await seed_admin_user(db_session)
    admin_token = await login_user(client)

    # Try to create a wish for a user_id that does not exist → 404
    response = await client.post(
        "/api/wish/create",
        json={
            "user_id": 99999,
            "astrology_message": "ghost wish",
            "status": "pending",
            "wish_list": {
                "Fitness": {"item1": "Dumbbells", "item2": "Mat", "item3": "Bottle"}
            }
        },
        headers=auth_header(admin_token)
    )
    assert response.status_code == 404


@pytest.mark.anyio
async def test_create_wish_for_another_user_forbidden(client: AsyncClient, db_session: AsyncSession):
    # Seed admin and login
    await seed_admin_user(db_session)
    admin_token = await login_user(client)

    # Create two regular users
    user1 = await create_test_user(client, token=admin_token,
                                   username="user1", email="user1@example.com",
                                   password="Testpass1!", confirmed_password="Testpass1!")
    user2 = await create_test_user(client, token=admin_token,
                                   username="user2", email="user2@example.com",
                                   password="Testpass1!", confirmed_password="Testpass1!")

    # Login as user1
    user1_token = await login_user(client, username="user1", password="Testpass1!")

    # user1 tries to create a wish for user2's id → 403
    response = await client.post(
        "/api/wish/create",
        json={
            "user_id": user2["id"],
            "astrology_message": "sneaky wish",
            "status": "pending",
            "wish_list": {
                "Fitness": {"item1": "Dumbbells", "item2": "Mat", "item3": "Bottle"}
            }
        },
        headers=auth_header(user1_token)
    )
    assert response.status_code == 403






