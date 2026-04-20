import math
from datetime import UTC, datetime, timedelta, timezone
from typing import Annotated, Optional

# ─── API IMPORTS ──────────────────────────────────────────────────────────────
from fastapi import (APIRouter, BackgroundTasks, Depends, HTTPException, Query,
                     status)
from sqlalchemy import delete as sql_delete
from sqlalchemy import func, select
# ─── ASYNC DB SESSION ─────────────────────────────────────────────────────────
from sqlalchemy.ext.asyncio import AsyncSession

import models
# ─── AUTH / DB / SCHEMAS ──────────────────────────────────────────────────────
from auth import *
from database import *
from email_utils import *
from schemas import *

router = APIRouter()
password_router = APIRouter()   # separate router — included with "Forgot Password" tag in main.py


@router.get('', response_model=PaginatedUsersResponse, status_code=status.HTTP_200_OK)
async def get_users(
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[models.User, Depends(get_current_user)],
    user_id: Optional[int] = None,
    page:      int = Query(default=1,  ge=1,       description="Page number — starts at 1"),
    page_size: int = Query(default=10, ge=1, le=100, description="Users per page (1–100, default 10)"),
):
    # ── Admin-only guard ───────────────────────────────────────────────────────
    if not current_user.isadmin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only admin users are allowed to check all users information. You do not have permission for this endpoint",
        )

    skip = (page - 1) * page_size   # e.g. page=2, page_size=10 → skip=10

    # ── Single-user lookup (no pagination needed) ─────────────────────────────
    if user_id is not None:
        # Fetch a single user by ID and wrap it in the paginated response structure
        result = await db.execute(select(models.User).where(models.User.id == user_id))
        user = result.scalar()
        if user is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"User with id {user_id} not found.")
        return PaginatedUsersResponse(
            data=[user],
            pagination=Pagination(
                total_items=1, total_pages=1, current_page=1,
                page_size=page_size, skip=0, limit=page_size, has_more=False,
            ),
        )

    # ── Get total count of all users ──────────────────────────────────────────
    total_items: int = (await db.execute(select(func.count()).select_from(models.User))).scalar() or 0

    # ── Fetch paginated users ─────────────────────────────────────────────────
    result = await db.execute(
        select(models.User)
        .order_by(models.User.id.asc())   # consistent ordering is required for pagination
        .offset(skip)
        .limit(page_size)
    )
    users = result.scalars().all()

    total_pages = math.ceil(total_items / page_size) if total_items > 0 else 1

    return PaginatedUsersResponse(
        data=list(users),
        pagination=Pagination(
            total_items=total_items,
            total_pages=total_pages,
            current_page=page,
            page_size=page_size,
            skip=skip,
            limit=page_size,
            has_more=page < total_pages,
        ),
    )

@router.post('/create', response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def create_user(
    user_data: UserCreate,
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[models.User, Depends(get_current_user)],
):
    # ── Admin-only guard ───────────────────────────────────────────────────────
    if not current_user.isadmin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only admin users are allowed to check all users information.You do not have permission for this endpoint",
        )

    result = await db.execute(select(models.User).where(func.lower(models.User.username) == user_data.username.lower()))
    exsisting_user = result.scalar()
    if exsisting_user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail=f"Username '{user_data.username}' already exists. Please choose a different username.")
    else:
        new_user = models.User(
            username=user_data.username,
            firstname=user_data.firstname,
            lastname=user_data.lastname,
            password=hash_password(user_data.password),
            confirmed_password=hash_password(user_data.confirmed_password),
            email=user_data.email,
            isadmin=user_data.isadmin,
            bio=user_data.bio,
            isactive=user_data.isactive
        )
        db.add(new_user)
        await db.commit()
        await db.refresh(new_user)
    return new_user


@router.patch('/{user_id}', response_model=UserResponse, status_code=status.HTTP_200_OK)
async def patch_user(
    user_id: int,
    user_data: UserPatch,
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[models.User, Depends(get_current_user)]
):
    # ── Guard 1: non-admin users can ONLY update their own record ─────────────
    if not current_user.isadmin and current_user.id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You can only update your own user details. You do not have permission to update other users.",
        )

    result = await db.execute(select(models.User).where(models.User.id == user_id))
    user = result.scalar()
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"User with id {user_id} not found.")

    # ── Guard 2: non-admin users cannot modify an admin user at all ───────────
    if not current_user.isadmin and user.isadmin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You do not have permission to modify an admin user's details.",
        )

    # ── Guard 3: only admins can grant or revoke admin privileges ─────────────
    if user_data.isadmin is not None and not current_user.isadmin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only admin users can change the isadmin flag.",
        )

    # ── Apply allowed updates ─────────────────────────────────────────────────
    if user_data.password is not None:
        user.password = hash_password(user_data.password)
    if user_data.confirmed_password is not None:
        user.confirmed_password = hash_password(user_data.confirmed_password)
    if user_data.email is not None:
        user.email = user_data.email
    if user_data.isadmin is not None:
        user.isadmin = user_data.isadmin
    if user_data.bio is not None:
        user.bio = user_data.bio
    if user_data.isactive is not None:
        user.isactive = user_data.isactive

    await db.commit()
    await db.refresh(user)
    return user


@router.delete('/delete/{user_id}', status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(
    user_id: int,
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[models.User, Depends(get_current_user)]
):
    # ── Admin-only guard ───────────────────────────────────────────────────────
    if not current_user.isadmin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only admin users are allowed to check all users information.You do not have permission for this endpoint",
        )

    result = await db.execute(select(models.User).where(models.User.id == user_id))
    user = result.scalar()
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"User with id {user_id} not found.")
    else:
        await db.delete(user)
        await db.commit()
    return None


#---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

""" 
POST /forgotpassword  ← NO auth needed (user is locked out — by design)
  Security:
  ✅ Generic response always (doesn't reveal if email exists)
  ✅ Old tokens deleted before new one is created (no token spam)
  ✅ Token expires in N minutes (set in config)

POST /resetpassword   ← NO auth needed (user uses email link — by design)  
  Security:
  ✅ Token must exist in DB (can't guess it)
  ✅ Token must not be expired
  ✅ Token is deleted after use (can't reuse it) ← just added this

PATCH /updatepassword ← REQUIRES JWT login via Depends(get_current_user)
  Security:
  ✅ Must be logged in
  ✅ Must provide correct current password
  ✅ Clears all reset tokens for user after change
"""

@password_router.post('/forgotpassword', status_code=status.HTTP_202_ACCEPTED)
async def forgot_password(
        request_data:ForgotPasswordRequest,
        background_tasks:BackgroundTasks,
        db: Annotated[AsyncSession, Depends(get_db)],
):
    result=await db.execute(select(models.User).where(func.lower(models.User.email)==request_data.email.lower()))
    user=result.scalar()
    if user:
        await db.execute(sql_delete(models.PasswordResetToken).where(models.PasswordResetToken.user_id == user.id))

        token=generate_reset_token()
        token_hash=hash_reset_token(token)
        expires_at=datetime.now(UTC)+timedelta(minutes=settings.reset_token_expire_minutes)

        reset_token=models.PasswordResetToken(user_id=user.id, token_hash=token_hash, expires_at=expires_at)
        db.add(reset_token)
        await db.commit()

        background_tasks.add_task(send_password_reset_email,
                                  to_email=request_data.email,
                                  username= user.username,
                                  token=token,)

    # Always return generic message, even if user not found
    return {"message":"If an account with that email exists, a password reset link has been sent."}


@password_router.post('/resetpassword', status_code=status.HTTP_200_OK)
async def reset_password(
    request_data:ResetPasswordRequest,
    db: Annotated[AsyncSession, Depends(get_db)],
):
    token_hash=hash_reset_token(request_data.token)

    result=await db.execute(select(models.PasswordResetToken).where(models.PasswordResetToken.token_hash==token_hash))
    reset_token=result.scalar()

    # Ensure both datetimes are aware for comparison
    now_utc = datetime.now(UTC)
    expires_at = reset_token.expires_at
    if expires_at.tzinfo is None or expires_at.tzinfo.utcoffset(expires_at) is None:
        # Make expires_at aware (assume UTC)
        expires_at = expires_at.replace(tzinfo=UTC)

    if not reset_token or expires_at < now_utc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid or expired token.")

    result=await db.execute(select(models.User).where(models.User.id==reset_token.user_id))
    user=result.scalar()

    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found.")

    user.password=hash_password(request_data.new_password)

    # ── Delete the used token so it cannot be reused ──────────────────────────
    await db.delete(reset_token)

    await db.commit()
    return {"message":"Password has been reset successfully.Please login with new password"}


@password_router.patch("/updatepassword", status_code=status.HTTP_200_OK)
async def update_password_for_loggedinuser(
        request_data:ChangePasswordRequest,
        current_user:Annotated[models.User, Depends(get_current_user)],
        db:Annotated[AsyncSession, Depends(get_db)],
):
    if not verify_password(request_data.current_password,current_user.password):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Current password is incorrect.")

    current_user.password=hash_password(request_data.new_password)

    await db.execute(sql_delete(models.PasswordResetToken).where(models.PasswordResetToken.user_id == current_user.id))

    await db.commit()
    return {"message":"Password has been updated successfully.Please login with new password"}
