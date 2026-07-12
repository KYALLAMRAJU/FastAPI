"""
ui_auth_router.py
──────────
Handles browser-facing Login / Register / Logout pages.

Flow:
  GET  /login      → render login form
  POST /login      → validate credentials → set JWT in HTTP-only cookie → redirect to /homepage
  GET  /register   → render register form
  POST /register   → validate + create user → redirect to /login?registered=1
  GET  /logout     → delete JWT cookie → redirect to /login : this happens from homepage when user is logged in  and clicks "Logout"
"""

import re
from datetime import timedelta
from typing import Annotated

from fastapi import APIRouter, Depends, Form, Request, status
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

import models
from auth import create_access_token, hash_password, verify_password
from config import settings
from database import get_db

router = APIRouter()
templates = Jinja2Templates(directory="templates")

# ── Password validation pattern (same as Django forms.py) ─────────────────────
PASSWORD_PATTERN = re.compile(r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&#])[A-Za-z\d@$!%*?&#]{8,}$")
PASSWORD_ERROR = (
    "Password must be at least 8 characters and contain "
    "an uppercase letter, a lowercase letter, a digit and "
    "a special character (@$!%*?&#)."
)

# ══════════════════════════════════════════════════════════════════════════════
#  REGISTER
# ══════════════════════════════════════════════════════════════════════════════

@router.get("/register", include_in_schema=False)
async def show_register(request: Request):
    """Render the registration page."""
    return templates.TemplateResponse(request, "register.html", {"current_user": None})


@router.post("/register", include_in_schema=False)
async def do_register(request: Request,db: Annotated[AsyncSession, Depends(get_db)],
    username:           str = Form(...),
    firstname:          str = Form(...),
    lastname:           str = Form(...),
    bio:                str = Form(""),
    password:           str = Form(...),
    confirmed_password: str = Form(...),
):
    """
    Process registration form.
    On success  → redirect to /login?registered=1
    On failure  → re-render register.html with error message
    """
    form_data = {
        "username": username,
        "firstname": firstname,
        "lastname": lastname,
        "bio": bio,
    }
    ctx_base = {"current_user": None, "form_data": form_data}

    # ── Validation ────────────────────────────────────────────────────────────
    if len(username) < 3 or len(username) > 25:
        return templates.TemplateResponse(
            request, "register.html",
            {**ctx_base, "error": "Username must be between 3 and 25 characters."}
        )

    if not firstname.strip() or not lastname.strip():
        return templates.TemplateResponse(
            request, "register.html",
            {**ctx_base, "error": "First name and last name are required."}
        )

    if not PASSWORD_PATTERN.match(password):
        return templates.TemplateResponse(
            request, "register.html",
            {**ctx_base, "error": PASSWORD_ERROR}
        )

    if password != confirmed_password:
        return templates.TemplateResponse(
            request, "register.html",
            {**ctx_base, "error": "Passwords do not match."}
        )

    if username == firstname:
        return templates.TemplateResponse(
            request, "register.html",
            {**ctx_base, "error": "Username and first name cannot be the same."}
        )

    if not bio.strip():
        return templates.TemplateResponse(
            request, "register.html",
            {**ctx_base, "error": "Bio is required."}
        )

    # ── Check duplicate username ───────────────────────────────────────────────
    result = await db.execute(
        select(models.User).where(func.lower(models.User.username) == username.lower())
    )
    if result.scalar_one_or_none():
        return templates.TemplateResponse(
            request, "register.html",
            {**ctx_base, "error": f"Username '{username}' is already taken. Please choose another."}
        )

    # ── Create user ────────────────────────────────────────────────────────────
    hashed_pwd = hash_password(password)
    new_user = models.User(
        username=username,
        firstname=firstname,
        lastname=lastname,
        bio=bio,
        password=hashed_pwd,
        confirmed_password=hashed_pwd,
        isadmin=False,   # self-registered users are never admins by default
    )
    db.add(new_user)
    await db.commit()

    # Redirect to login with a success flag
    return RedirectResponse(url="/login?registered=1", status_code=status.HTTP_302_FOUND)


# ══════════════════════════════════════════════════════════════════════════════
#  LOGIN
# ══════════════════════════════════════════════════════════════════════════════

@router.get("/login", include_in_schema=False)
async def show_login(request: Request, registered: str = None):
    """Render the login page. Show success message when coming from register."""
    context = {"current_user": None}
    if registered:
        context["success"] = "Account created successfully! Please log in."
    return templates.TemplateResponse(request, "login.html", context)


@router.post("/login", include_in_schema=False)
async def do_login(
    request: Request,
    db: Annotated[AsyncSession, Depends(get_db)],
    username: str = Form(...),
    password: str = Form(...),
):
    """
    Process login form.
    On success  → set JWT in HTTP-only cookie → redirect to /homepage
    On failure  → re-render login.html with error message
    """
    form_data = {"username": username}

    # ── Validate input ─────────────────────────────────────────────────────────
    if not username.strip():
        return templates.TemplateResponse(
            request, "login.html",
            {"current_user": None, "error": "Username cannot be empty.", "form_data": form_data}
        )
    if not password.strip():
        return templates.TemplateResponse(
            request, "login.html",
            {"current_user": None, "error": "Password cannot be empty.", "form_data": form_data}
        )

    # ── Look up user ───────────────────────────────────────────────────────────
    result = await db.execute(
        select(models.User).where(models.User.username == username)
    )
    user = result.scalar_one_or_none()

    if not user or not verify_password(password, user.password):
        return templates.TemplateResponse(
            request, "login.html",
            {"current_user": None, "error": "Invalid username or password.", "form_data": form_data}
        )

    # ── Create JWT ─────────────────────────────────────────────────────────────
    access_token = create_access_token(
        data={"sub": user.username},
        expires_delta=timedelta(minutes=settings.access_token_expire_minutes),
    )

    # ── Set HTTP-only cookie and redirect ──────────────────────────────────────
    response = RedirectResponse(url="/homepage", status_code=status.HTTP_302_FOUND)
    response.set_cookie(
        key="access_token",
        value=access_token,
        httponly=True,       # JS cannot read it — prevents XSS token theft
        max_age=settings.access_token_expire_minutes * 60,
        samesite="lax",      # CSRF protection for same-site navigation
    )
    return response


# ══════════════════════════════════════════════════════════════════════════════
#  LOGOUT
# ══════════════════════════════════════════════════════════════════════════════

@router.get("/logout", include_in_schema=False)
async def logout():
    """
    Log out: delete the JWT cookie and redirect to login page.
    The token is NOT blacklisted (stateless JWT) — it simply becomes inaccessible
    to the browser once the cookie is deleted.
    """
    response = RedirectResponse(url="/login", status_code=status.HTTP_302_FOUND)
    response.delete_cookie(key="access_token")
    return response






