# this is the change in auth.py from master to push to master

import hashlib
import secrets
from datetime import UTC, datetime, timedelta
from typing import Annotated

import jwt
from fastapi import Depends, HTTPException, Request, status
from fastapi.security import OAuth2PasswordBearer
from pwdlib import PasswordHash
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

import models
from config import settings
from database import get_db

# the below line password_hash means create a new instance of the PasswordHash class from the pwdlib library and it is used to hash and verify passwords securely using recommended hashing algorithms and it provides
# methods for hashing passwords and verifying hashed passwords against plain text passwords. By using this instance, we can ensure that user passwords are stored securely in the database and can be verified during
# authentication without exposing the original password.

password_hash = PasswordHash.recommended()

# the below line oauth2_schema means create a new instance of the OAuth2PasswordBearer class from the fastapi.security module and it is used to define the security scheme for OAuth2 authentication using password flow.
# The tokenUrl parameter specifies the URL where clients can obtain an access token by providing their credentials (username and password). This instance will be used as a dependency in the API endpoints that require
# authentication, allowing FastAPI to automatically handle the extraction and validation of the access token from incoming requests.

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="api/auth/token", auto_error=False)


def hash_password(password: str) -> str:
    return password_hash.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return password_hash.verify(plain_password, hashed_password)


def generate_reset_token() -> str:
    return secrets.token_urlsafe(32)


def hash_reset_token(token: str) -> str:
    return hashlib.sha256(token.encode()).hexdigest()


# the purpose of the below function is explained line-by-line as follows:
#   1. The function create_access_token takes two parameters: data (a dictionary containing the payload to be encoded in the JWT)
#   and expires_delta (a timedelta object specifying the expiration time for the token).
#   2. Inside the function, a copy of the input data dictionary is created to avoid modifying the original data.
#   The data here means the payload that we want to include in the JWT, such as user information or any other relevant data that we want to encode in the token.
#   User information such as user ID, username, or any other relevant details can be included in the data dictionary that is passed to the
#   create_access_token function. This information will be encoded in the JWT and can be used for authentication and authorization purposes when the token is decoded
#   and verified on the server side.
#   3. The function checks if the expires_delta parameter is provided. If it is provided, it calculates the expiration time by adding the expires_delta to the current UTC time.
#   If it is not provided, it sets a default expiration time of 15 minutes from the current UTC time.
#   4. The expiration time is added to the to_encode dictionary with the key "exp", which is a standard claim in JWTs that indicates the expiration time of the token.
#   5. The jwt.encode function is called to encode the to_encode dictionary into a JWT string. It takes the to_encode dictionary, the secret key (Settings.SECRET_KEY), and the algorithm (Settings.ALGORITHM)
#   as parameters.
#   6. Finally, the encoded JWT string is returned from the function, which can be used as an access token for authentication purposes in the application.


def create_access_token(data: dict, expires_delta: timedelta = None) -> str:
    to_encode = data.copy()
    if expires_delta:  # noqa: SIM108
        expire = datetime.now(UTC) + expires_delta
    else:
        expire = datetime.now(UTC) + timedelta(minutes=30)  # default expiration time if not provided is 30 minutes
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.secret_key.get_secret_value(), algorithm=settings.algorithm)
    return encoded_jwt


##the purpose of the below function is explained line-by-line as follows:
# 1. The function verify_access_token takes a single parameter access_token, which is a string representing the JWT access token that needs to be verified.
# 2. Inside the function, a try-except block is used to handle potential exceptions that may occur during the decoding and verification process of the JWT.
# 3. The jwt.decode function is called to decode the access_token using the secret key (Settings.SECRET_KEY) and the specified algorithm (Settings.ALGORITHM). The options parameter is used to specify that the
# "exp" and "sub" claims are required in the token. If the token is valid and has not expired, the decoded payload will be stored in the payload variable.
# 4. If the token has expired, a jwt.ExpiredSignatureError exception will be raised, and the function will return False, indicating that the token is no longer valid.
# 5. If the token is invalid for any other reason (e.g., tampered token, incorrect signature), a jwt.InvalidTokenError exception will be raised, and the function will also return False, indicating that the token
# is not valid.
# 6. If the token is successfully decoded and verified without any exceptions, the function will return the value of the "sub" claim from the payload, which typically contains the subject or user identifier
# associated with the token. This value can be used for further authentication and authorization purposes in the application. the subject or user identifier means the unique identifier of the user or entity that
# the token represents, which is typically included in the "sub" claim of the JWT payload. This identifier can be used to identify the user or entity associated with the token during authentication and
# authorization processes in the application.


def verify_access_token(access_token: str):
    try:
        payload = jwt.decode(
            access_token,
            settings.secret_key.get_secret_value(),
            algorithms=[settings.algorithm],
            options={"require": ["exp", "sub"]},
        )
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return None
    else:
        return payload["sub"]


# ── Dependency: get the currently logged-in user from the JWT token ────────────
# This function is used as a FastAPI dependency in protected endpoints.It extracts the JWT token from the Authorization header (Bearer scheme),verifies it, and fetches the corresponding user from the database.
# If the token is invalid or the user is not found, it raises a 401 error.


###the purpose of the below function is explained line-by-line as follows:
# 1. The function get_current_user_api is defined as an asynchronous function that takes two parameters: token (a string representing the JWT access token) and db (an asynchronous database session).
# 2. Inside the function, a credentials_exception is created, which is an instance of HTTPException with a status code of 401 (Unauthorized) and a detail message indicating that the credentials could not be validated.
# This exception will be raised if the token is invalid or if the user cannot be found in the database.
# 3. The verify_access_token function is called with the provided token to verify its validity and extract the username (or user identifier) from the token's payload. If the token is invalid, the function will return None, and the credentials_exception will be raised.
# 4. If the username is successfully extracted from the token, a database query is executed using the provided db session to fetch the user from the database based on the username. The select(models.User).where(models.User.username == username) constructs a SQL query to select the user from the database where the username matches the extracted username from the token.
# 5. The result of the database query is stored in the user variable. If the user is not found in the database (i.e., user is None), the credentials_exception is raised, indicating that the credentials could not be validated.
# 6. If the user is successfully fetched from the database, the function returns the user object, which can be used in protected endpoints to access the currently logged-in user's information and perform authorization checks based on the user's identity and permissions.


async def get_current_user_api(
    request: Request, token: Annotated[str | None, Depends(oauth2_scheme)], db: Annotated[AsyncSession, Depends(get_db)]
) -> models.User:
    # ── NOTE: supports BOTH Bearer token (Authorization header) AND HTTP-only cookie.
    # Browser fetch() calls use the cookie; Swagger/Postman use the Bearer header.
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials. Please log in again.",
        headers={"WWW-Authenticate": "Bearer"},
    )
    # 1. Try Bearer token from Authorization header first (Swagger / Postman)
    if not token:
        # 2. Fall back to HTTP-only cookie (set at login for browser UI users)
        token = request.cookies.get("access_token")
    if not token:
        raise credentials_exception
    username = verify_access_token(token)
    if not username:
        raise credentials_exception
    result = await db.execute(select(models.User).where(models.User.username == username))
    user = result.scalar_one_or_none()
    if user is None:
        raise credentials_exception
    return user


# what this means is that Current_User is a type Alias annotation that indicates that the variable is of type models.User and it is obtained by using the Depends function to call the get_current_user_api function as a dependency.
# This allows FastAPI to automatically handle the extraction and verification of the JWT token from incoming requests and provide the currently logged-in user object to any endpoint that includes Current_User
# as a parameter. By using this annotation, we can easily access the current user's information in our API endpoints without having to manually extract and verify the token in each endpoint.

# Current_User=Annotated[models.User,Depends(get_current_user_api)]


# ── Cookie-based dependency (used by all UI/HTML page endpoints) ──────────────
# Reads the JWT from the "access_token" HTTP-only cookie instead of the
# Authorization header. Raises a redirect to /login if not authenticated.
# This is the single function to use for all protected UI pages.


async def get_current_user_ui(request: Request, db: Annotated[AsyncSession, Depends(get_db)]) -> models.User:
    """
    Hard dependency — reads the JWT from the 'access_token' cookie, verifies it,
    and returns the logged-in User.  Redirects to /login if the token is missing,
    invalid, or the user no longer exists in the database.
    Use this in any UI endpoint that must be protected (e.g. /homepage).
    """
    token = request.cookies.get("access_token")
    if token:
        username = verify_access_token(token)
        if username:
            result = await db.execute(select(models.User).where(models.User.username == username))
            user = result.scalar_one_or_none()
            if user:
                return user
    raise HTTPException(
        status_code=status.HTTP_307_TEMPORARY_REDIRECT,
        headers={"Location": "/login"},
        detail="Not authenticated. Redirecting to login page.",
    )
