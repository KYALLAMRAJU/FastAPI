import pytest
from httpx import AsyncClient  # this is used for typehints
from sqlalchemy.ext.asyncio import AsyncSession

from tests.conftest import auth_header, create_test_user, login_user, seed_admin_user

# the use of AsyncSession and AsyncClient in the below functions is as follows:
# 1.AsyncSession is used for interacting with the database in an asynchronous manner, which allows us to perform database operations without blocking the event loop
# and it is used in the seed_admin_user function to directly insert an admin user into the database for testing purposes.
# 2.AsyncClient is used for making HTTP requests to the API endpoints in an asynchronous manner, which allows us to test the API endpoints without blocking the event
# loop and it is used in the login_user and create_test_user functions to log in and create test users via the API endpoints for testing purposes.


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
    assert data["pagination"]["has_more"] is False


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
    user = await create_test_user(
        client,
        token=token,
        username="newuser",
        email="test@gmail.com",
        firstname="New",
        lastname="User",
        password="Testpass1!",
        confirmed_password="Testpass1!",
        bio="new user bio",
        isadmin=False,
        isactive=True,
    )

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


@pytest.mark.anyio
async def test_inactive_user_cannot_login(client: AsyncClient, db_session: AsyncSession):
    """An inactive (deactivated) user must NOT receive a JWT token."""
    import models
    from auth import hash_password

    # Step 1 — create an inactive user directly in the DB
    inactive_user = models.User(
        username="inactiveuser",
        firstname="Inactive",
        lastname="User",
        password=hash_password("Testpass1!"),
        confirmed_password=hash_password("Testpass1!"),
        email="inactive@example.com",
        bio="deactivated account",
        isadmin=False,
        isactive=False,  # ← explicitly deactivated
    )
    db_session.add(inactive_user)
    await db_session.commit()

    # Step 2 — attempt to log in as the inactive user
    response = await client.post("/api/auth/token", data={"username": "inactiveuser", "password": "Testpass1!"})

    # Step 3 — must be rejected (401 Unauthorized, not 200)
    assert response.status_code == 401, (
        f"Inactive user should be blocked at login, got {response.status_code}: {response.text}"
    )


@pytest.mark.anyio
async def test_delete_user(client: AsyncClient, db_session: AsyncSession):
    """Admin can delete a user; deleted user should return 404 on lookup."""
    # Step 1 — seed admin and login
    await seed_admin_user(db_session)
    token = await login_user(client)

    # Step 2 — create a user to delete
    user = await create_test_user(
        client,
        token=token,
        username="todelete",
        email="todelete@example.com",
        password="Testpass1!",
        confirmed_password="Testpass1!",
    )
    user_id = user["id"]

    # Step 3 — delete the user
    delete_resp = await client.delete(f"/api/users/delete/{user_id}", headers={"Authorization": f"Bearer {token}"})
    assert delete_resp.status_code == 204

    # Step 4 — confirm 404 on lookup
    get_resp = await client.get("/api/users", params={"user_id": user_id}, headers={"Authorization": f"Bearer {token}"})
    assert get_resp.status_code == 404


@pytest.mark.anyio
async def test_non_admin_cannot_list_users(client: AsyncClient, db_session: AsyncSession):
    """A regular (non-admin) user must receive 403 on GET /api/users."""
    # Step 1 — seed admin and create a regular user
    await seed_admin_user(db_session)
    admin_token = await login_user(client)
    await create_test_user(
        client,
        token=admin_token,
        username="regularuser",
        email="regular@example.com",
        password="Testpass1!",
        confirmed_password="Testpass1!",
        isadmin=False,
    )

    # Step 2 — login as the regular user
    regular_token = await login_user(client, username="regularuser", password="Testpass1!")

    # Step 3 — attempt to list users — must be 403
    response = await client.get("/api/users", headers={"Authorization": f"Bearer {regular_token}"})
    assert response.status_code == 403


@pytest.mark.anyio
async def test_patch_user_own_bio(client: AsyncClient, db_session: AsyncSession):
    """A regular user can update their own bio."""
    # Step 1 — seed admin and create a regular user
    await seed_admin_user(db_session)
    admin_token = await login_user(client)
    user = await create_test_user(
        client,
        token=admin_token,
        username="patchme",
        email="patchme@example.com",
        password="Testpass1!",
        confirmed_password="Testpass1!",
        bio="old bio",
    )
    user_id = user["id"]

    # Step 2 — login as that user
    user_token = await login_user(client, username="patchme", password="Testpass1!")

    # Step 3 — patch own bio
    response = await client.patch(
        f"/api/users/{user_id}", json={"bio": "updated bio"}, headers={"Authorization": f"Bearer {user_token}"}
    )
    assert response.status_code == 200
    assert response.json()["bio"] == "updated bio"
