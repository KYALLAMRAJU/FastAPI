import pytest
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession

from tests.conftest import (auth_header, create_test_user, login_user,
                            seed_admin_user)

from unittest.mock import AsyncMock,patch

#here below is line by line explanation of the test case for forgot password endpoint in terms of points wise:

#1. The test function is decorated with @pytest.mark.anyio, which allows it to run as an asynchronous test using the AsyncClient and AsyncSession fixtures. This is necessary because the endpoint being tested
# involves asynchronous operations (like sending an email).
#2. The test starts by seeding an admin user directly into the database using the seed_admin_user helper function. This is required because only an admin can create new users, and we need a user to test the
# forgot password functionality.
#3. Next, the test logs in as the admin user to obtain a JWT access token. This token will be used to authenticate the request to create a new test user.
#4. The test then creates a new regular user (user1) via the API using the admin token. This user will be the one for whom we will test the forgot password functionality.
#5. The test uses the unittest.mock.patch function to mock the send_password_reset_email function, which is responsible for sending the password reset email. By mocking this function, we can verify that it is
# called with the correct arguments without actually sending an email.
#6. The test sends a POST request to the /api/users/forgotpassword endpoint with the email of the user we just created. This simulates a user requesting a password reset.
#7. The test asserts that the response status code is 202 and that the response JSON contains a generic message indicating that if an account with that email exists, a password reset link has been sent.
# This is important for security reasons, as it prevents attackers from determining whether an email is associated with an account.
#8. Finally, the test verifies that the mocked send_password_reset_email function was called exactly once and that it was called with the correct arguments (to_email, username, and token).
# This ensures that the endpoint is correctly attempting to send a password reset email when a valid email is provided.




@pytest.mark.anyio
async def testforgotpassword_sendsemail(client: AsyncClient,db_session:AsyncSession) -> None:

    await seed_admin_user(db_session)
    admin_token= await login_user(client)

    #create user
    user = await create_test_user(client, token=admin_token,
                                   username="user1", email="user1@example.com",
                                   password="Testpass1!", confirmed_password="Testpass1!")

    with patch("routers.users.send_password_reset_email", new_callable=AsyncMock) as mock_send_email:
        response = await client.post("/api/users/forgotpassword", json={"email": "user1@example.com"})

        # endpoint returns 202 and a generic message
        assert response.status_code == 202
        assert response.json() == {"message": "If an account with that email exists, a password reset link has been sent."}

        # email is sent via background_tasks.add_task — so it is called (not awaited) once
        mock_send_email.assert_called_once()
        call_kwargs = mock_send_email.call_args.kwargs
        assert call_kwargs["to_email"] == "user1@example.com"
        assert call_kwargs["username"] == "user1"
        assert "token" in call_kwargs






