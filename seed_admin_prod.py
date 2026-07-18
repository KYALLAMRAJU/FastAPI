"""
seed_admin_prod.py
------------------
Run this ONCE on production to bootstrap the first admin user directly into
the PostgreSQL database. Bypasses the API entirely ? no login required.

Usage (from the D:\\FASTAPI directory):
    .venv\\Scripts\\python.exe seed_admin_prod.py

    # Override defaults via environment variables:
    set PROD_ADMIN_USERNAME=myadmin
    set PROD_ADMIN_PASSWORD=MySecret@99
    set PROD_ADMIN_EMAIL=admin@mycompany.com
    .venv\\Scripts\\python.exe seed_admin_prod.py

After running:
    [OK] Log in at /login or POST /api/token with the credentials shown.
    [WARN]  Change the password immediately after first login!

Requirements:
    ? ENVIRONMENT=production must be set in .env
    ? PostgreSQL must be running and fastapi_db must exist
    ? Run `alembic upgrade head` before this script
"""

import asyncio
import os
import sys

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

import models
from auth import hash_password
from config import settings
from database import engine

# -- Admin credentials ? override via env vars in production -------------------
ADMIN_USERNAME  = os.getenv("PROD_ADMIN_USERNAME",  "admin")
ADMIN_FIRSTNAME = os.getenv("PROD_ADMIN_FIRSTNAME", "Admin")
ADMIN_LASTNAME  = os.getenv("PROD_ADMIN_LASTNAME",  "User")
ADMIN_PASSWORD  = os.getenv("PROD_ADMIN_PASSWORD",  "Admin@1234")
ADMIN_EMAIL     = os.getenv("PROD_ADMIN_EMAIL",     "admin@advaitam.com")
ADMIN_BIO       = os.getenv("PROD_ADMIN_BIO",       "Super administrator account.")
# ------------------------------------------------------------------------------


def _guard_production() -> None:
    """Exit immediately if not pointing at PostgreSQL."""
    if settings.environment != "production":
        print("[ERR]  ENVIRONMENT is not 'production' in your .env file.")
        print("    Set ENVIRONMENT=production before running this script.")
        sys.exit(1)
    if "postgresql" not in settings.database_url:
        print("[ERR]  DATABASE_URL does not look like a PostgreSQL URL.")
        print(f"    Current URL: {settings.database_url}")
        sys.exit(1)


async def seed() -> None:
    _guard_production()

    print(f"""
--------------------------------------------
  FastAPI Production Admin Seeder
  Environment  : {settings.environment}
  Database     : PostgreSQL
  Username     : {ADMIN_USERNAME}
  Email        : {ADMIN_EMAIL}
--------------------------------------------
""")

    async with AsyncSession(engine) as session:
        # -- Check if admin already exists -------------------------------------
        result = await session.execute(
            select(models.User).where(models.User.username == ADMIN_USERNAME)
        )
        existing = result.scalar_one_or_none()

        if existing:
            print(f"[WARN]  Admin user '{ADMIN_USERNAME}' already exists ? skipping.")
            print(f"   ID       : {existing.id}")
            print(f"   Email    : {existing.email}")
            print(f"   Is Admin : {existing.isadmin}")
            return

        # -- Check if email is already taken -----------------------------------
        email_result = await session.execute(
            select(models.User).where(models.User.email == ADMIN_EMAIL.lower())
        )
        if email_result.scalar_one_or_none():
            print(f"[ERR]  Email '{ADMIN_EMAIL}' is already in use by another account.")
            print("    Set a different email via PROD_ADMIN_EMAIL env var.")
            sys.exit(1)

        # -- Create admin -------------------------------------------------------
        hashed = hash_password(ADMIN_PASSWORD)
        admin = models.User(
            username=ADMIN_USERNAME,
            firstname=ADMIN_FIRSTNAME,
            lastname=ADMIN_LASTNAME,
            password=hashed,
            confirmed_password=hashed,
            email=ADMIN_EMAIL.lower(),
            bio=ADMIN_BIO,
            isadmin=True,
            isactive=True,
        )
        session.add(admin)
        await session.commit()
        await session.refresh(admin)

        print("[OK] Production admin created successfully!")
        print(f"   ID       : {admin.id}")
        print(f"   Username : {ADMIN_USERNAME}")
        print(f"   Password : {ADMIN_PASSWORD}")
        print(f"   Email    : {ADMIN_EMAIL}")
        print()
        print("[WARN]  IMPORTANT: Change the password immediately after your first login!")


if __name__ == "__main__":
    import sys
    import warnings
    warnings.filterwarnings("ignore", category=DeprecationWarning)
    if sys.platform == "win32":
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    asyncio.run(seed())


