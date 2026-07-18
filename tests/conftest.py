# first thing to do in this file is to set environment variables. This is important because the application relies on these variables for configuration,
# such as database connection strings,secret keys, and other settings. By setting these variables in the test environment, we can ensure that the tests run with
# the correct configuration and do not interfere with the development or production environments.


import os

from tornado import testing

# this is the connection string for the test database which is used for running the tests and it should point to a separate test database to avoid any potential issues with the development or production databases
os.environ["POSTGRES_URL"] = "postgresql+psycopg://postgres:Passwordtest%4012@localhost/fastapi_test"

os.environ["S3_BUCKET_NAME"] = "testbucket"
os.environ["SECRET_KEY"] = "test-secret-key-for-testing-only"

os.environ["S3_ACCESS_KEY_ID"] = "testing"
os.environ["S3_SECRET_ACCESS_KEY"] = "testing"
os.environ["S3_REGION"] = "us-east-1"

os.environ["AWS_ACCESS_KEY_ID"] = "testing"
os.environ["AWS_SECRET_ACCESS_KEY"] = "testing"
os.environ["AWS_DEFAULT_REGION"] = "us-east-1"

from collections.abc import AsyncGenerator  # this is used for type hinting the async generator function

import boto3
import pytest
from httpx import ASGITransport, AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.pool import NullPool

from database import Base, get_db
from main import app

# this line is used for enabling async tests with pytest and it allows us to use the anyio library for running async tests and it also provides
# some additional functionality for running async tests with pytest
pytest_plugins = ["anyio"]


@pytest.fixture(scope="session")
def anyio_backend():
    return "asyncio", {"loop_factory": __import__("asyncio").SelectorEventLoop}


# the use of below fixtures is as follows for test database postgres:

# 1. test_engine is used for creating a new async engine object which is responsible for managing the connection to the test database and it takes the database URL for the test database as an argument and it also
# uses NullPool to ensure that each connection is closed immediately after use, which is important for testing to avoid connection leaks. This fixture is scoped to the entire test session, meaning it will be created
# once and shared across all tests, which helps to optimize the performance of the tests by reusing the same engine for all database interactions during the test run.


@pytest.fixture(scope="session")
async def test_engine():
    engine = create_async_engine(os.environ["POSTGRES_URL"], poolclass=NullPool)
    return engine


# 2. set_db is used for setting up the database before running the tests and it creates all the tables in the test database based on the models defined in our application and it also drops all the tables after the
# tests are completed to ensure a clean state for each test run.This fixture is also scoped to the entire test session, meaning it will be executed once before any tests are run and once after all tests are completed,
# which helps to ensure that the database is properly set up and cleaned up for the entire test run.


@pytest.fixture(scope="session")
async def set_db(test_engine):
    async with test_engine.begin() as conn:
        await conn.run_sync(
            Base.metadata.create_all
        )  # create_all is a syncronous opration so we need to bridge it using run_sync and it will create all the tables in the database based on the models defined in our application
    yield
    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
    await test_engine.dispose()


# 3.db_session is used for providing a new database session for each test and it uses a transaction to ensure that any changes made to the database during the test are rolled back after the test is completed,
# which helps to maintain a clean state for each test.This fixture is scoped to each individual test, meaning it will be executed for each test function that requires a database session, which helps to ensure
# that each test has its own isolated database session and does not interfere with other tests.


@pytest.fixture()
async def db_session(test_engine, set_db) -> AsyncGenerator[AsyncSession]:
    conn = await test_engine.connect()
    transaction = await conn.begin()

    test_async_session = async_sessionmaker(
        bind=conn, expire_on_commit=False, class_=AsyncSession, join_transaction_mode="create_savepoint"
    )

    async with test_async_session() as session:
        try:
            yield session
        finally:
            await session.close()
            await transaction.rollback()
            await conn.close()


@pytest.fixture()
def mock_aws():
    with mock_aws():
        s3 = boto3.client(
            "s3",
            aws_access_key_id=os.environ["AWS_ACCESS_KEY_ID"],
            aws_secret_access_key=os.environ["AWS_SECRET_ACCESS_KEY"],
            region_name=os.environ["AWS_DEFAULT_REGION"],
        )
        s3.create_bucket(Bucket=os.environ["S3_BUCKET_NAME"])
        yield s3


# 4.client is used for providing a new HTTP client for each test and it overrides the get_db dependency to use the db_session fixture, which allows the tests to interact with the API endpoints using the same database
# session that is used for the tests.This fixture is also scoped to each individual test, meaning it will be executed for each test function that requires an HTTP client, which helps to ensure that each test has its
# own isolated client and does not interfere with other tests.


@pytest.fixture()
async def client(db_session: AsyncSession) -> AsyncGenerator[AsyncClient]:
    async def get_db_override():
        yield db_session

    app.dependency_overrides[get_db] = get_db_override

    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        yield client
    app.dependency_overrides.clear()


import models

# the use of AsyncSession and AsyncClient in the below functions is as follows:
# 1.AsyncSession is used for interacting with the database in an asynchronous manner, which allows us to perform database operations without blocking the event loop and it is used in the seed_admin_user function to directly insert an admin user into the database for testing purposes.
# 2.AsyncClient is used for making HTTP requests to the API endpoints in an asynchronous manner, which allows us to test the API endpoints without blocking the event loop and it is used in the login_user and create_test_user functions to log in and create test users via the API endpoints for testing purposes.


async def seed_admin_user(
    db: AsyncSession, username: str = "adminuser", password: str = "adminpassword", email: str = "admin@example.com"
) -> models.User:
    """Directly insert an admin user into the DB — no API call needed.
    Use this to bootstrap the first admin so tests can call admin-only endpoints."""
    from auth import hash_password

    user = models.User(
        username=username,
        firstname="Admin",
        lastname="User",
        password=hash_password(password),
        confirmed_password=hash_password(password),
        email=email,
        bio="admin user",
        isadmin=True,
        isactive=True,
    )
    db.add(user)
    await db.commit()
    await db.refresh(user)
    return user


async def login_user(client: AsyncClient, username: str = "adminuser", password: str = "adminpassword") -> str:
    """Log in and return the JWT access token."""
    response = await client.post("/api/auth/token", data={"username": username, "password": password})
    assert response.status_code == 200, f"Failed to log in user: {response.text}"
    return response.json()["access_token"]


def auth_header(token: str) -> dict[str, str]:
    return {"Authorization": f"Bearer {token}"}


async def create_test_user(
    client: AsyncClient,
    token: str,
    username: str = "testuser",
    firstname: str = "Test",
    lastname: str = "User",
    password: str = "Testpass1!",
    confirmed_password: str = "Testpass1!",
    email: str = "test@example.com",
    bio: str = "test bio",
    isadmin: bool = False,
    isactive: bool = True,
) -> dict:
    """Create a user via API — requires a valid admin JWT token."""
    response = await client.post(
        "/api/users/create",
        json={
            "username": username,
            "firstname": firstname,
            "lastname": lastname,
            "password": password,
            "confirmed_password": confirmed_password,
            "email": email,
            "bio": bio,
            "isadmin": isadmin,
            "isactive": isactive,
        },
        headers={"Authorization": f"Bearer {token}"},
    )
    assert response.status_code == 201, f"Failed to create new user: {response.text}"
    return response.json()
