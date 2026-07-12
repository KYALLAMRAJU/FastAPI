from datetime import timedelta
from typing import Annotated, Any

import jwt
from fastapi import APIRouter, Depends, HTTPException, Request, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

import models
from auth import create_access_token, verify_password
from config import settings
from database import get_db
from rate_limit import limiter
from schemas import TokenResponse

router = APIRouter()


# ── LOGIN — returns JWT access token ─────────────────────────────────────────
# This is the single login endpoint shared by ALL routers (users, wishes, etc.).
# Steps:
#   1. Accept username + password as form data (OAuth2PasswordRequestForm).
#   2. Look up the user in the database by username.
#   3. Verify the submitted password against the stored hashed password.
#   4. If valid, create a JWT access token with the username as the "sub" claim.
#   5. Return the token — use it as a Bearer token in the Authorization header
#      for all protected endpoints across the entire API.

# Gap #19 — Rate limiting: max 5 login attempts per minute per IP address.
# Prevents brute-force password attacks on the token endpoint.
@router.post("/token",response_model=TokenResponse,status_code=status.HTTP_200_OK,summary="Login — get JWT access token",
description=(
        "Send your **username** and **password** as form data to receive a JWT access token.\n\n"
        "Use the returned token as a **Bearer token** in the `Authorization` header "
        "to access all protected endpoints (users & wishes).\n\n"
        "Example header:\n```\nAuthorization: Bearer <your_token>\n```\n\n"
        "⚠️ **Rate limited:** maximum **5 requests per minute** per IP address."
    )
)
@limiter.limit("5/minute")
async def login_for_access_token(request: Request, form_data: Annotated[OAuth2PasswordRequestForm, Depends()],db: Annotated[AsyncSession, Depends(get_db)]) -> dict[str, str | None | Any]:
    # Step 1: Find user by username in database
    result = await db.execute(select(models.User).where(models.User.username == form_data.username))
    user = result.scalar_one_or_none()
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Incorrect username or password",headers={"WWW-Authenticate": "Bearer"},)
    # Step 2: Verify password against stored hash
    if not verify_password(form_data.password, user.password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Incorrect username or password",headers={"WWW-Authenticate": "Bearer"},)
    # Step 3: Create and return JWT access token
    access_token = create_access_token(data={"sub": user.username},expires_delta=timedelta(minutes=settings.access_token_expire_minutes))
    # Decode the token to get the expiration timestamp
    payload = jwt.decode(access_token, settings.secret_key.get_secret_value(), algorithms=[settings.algorithm])
    exp = payload.get("exp")
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "expires_at": exp,
        "user": user
    }
