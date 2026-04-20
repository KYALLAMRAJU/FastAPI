"""
seed_admin.py
─────────────
Run this ONCE to create the first admin user directly in the database.
This bypasses the API (no login required) — useful for bootstrapping.

Usage:
    .venv\\Scripts\\python.exe seed_admin.py

After running this script, log in with the credentials below and use
the admin account to create other users via POST /api/users/create.
"""

import asyncio

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

import models  # registers all models with Base.metadata
from auth import hash_password
from database import engine

# ── Configure your first admin here ───────────────────────────────────────────
ADMIN_USERNAME  = "admin"
ADMIN_FIRSTNAME = "Admin"
ADMIN_LASTNAME  = "User"
ADMIN_PASSWORD  = "Admin@1234"   # ← change this after first login!
ADMIN_EMAIL     = "admin@advaitam.com"
ADMIN_BIO       = "Super administrator account."
# ──────────────────────────────────────────────────────────────────────────────


async def seed():
    async with AsyncSession(engine) as session:
        # Check if admin already exists
        result = await session.execute(
            select(models.User).where(models.User.username == ADMIN_USERNAME)
        )
        existing = result.scalar_one_or_none()

        if existing:
            print(f"⚠️  Admin user '{ADMIN_USERNAME}' already exists — skipping.")
            return

        hashed = hash_password(ADMIN_PASSWORD)
        admin = models.User(
            username=ADMIN_USERNAME,
            firstname=ADMIN_FIRSTNAME,
            lastname=ADMIN_LASTNAME,
            password=hashed,
            confirmed_password=hashed,
            email=ADMIN_EMAIL,
            bio=ADMIN_BIO,
            isadmin=True,
            isactive=True,
        )
        session.add(admin)
        await session.commit()
        await session.refresh(admin)

        print("✅ Admin user created successfully!")
        print(f"   Username : {ADMIN_USERNAME}")
        print(f"   Password : {ADMIN_PASSWORD}")
        print(f"   ID       : {admin.id}")
        print()
        print("⚠️  Please change the password after your first login!")


if __name__ == "__main__":
    asyncio.run(seed())


