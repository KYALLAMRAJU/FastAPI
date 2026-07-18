"""
faker_data_prod.py
------------------
Populates the PostgreSQL (production) database with realistic demo data:
Users, Wishes, and WishItems ? using the same Faker library as development.

[WARN]  FOR DEMO / STAGING USE ONLY ? do not run on a real live production database
    with real user data.

Usage (from the D:\\FASTAPI directory):
    .venv\\Scripts\\python.exe faker_data_prod.py                          # default: 10 users, 3 wishes each
    .venv\\Scripts\\python.exe faker_data_prod.py --users 20               # custom user count
    .venv\\Scripts\\python.exe faker_data_prod.py --users 5 --wishes 5     # custom both
    .venv\\Scripts\\python.exe faker_data_prod.py --seed-existing          # also add wishes to ALL existing DB users
    .venv\\Scripts\\python.exe faker_data_prod.py --wipe                   # wipe faker data first, then reseed
    .venv\\Scripts\\python.exe faker_data_prod.py --seed-existing --wishes 2

Options:
    --users         N   Number of NEW fake users to create       (default: 10)
    --wishes        N   Number of wishes per user to create      (default: 3)
    --wipe              Drop all existing faker data rows first  (keeps real admin users)
    --seed-existing     Also add wishes/items to ALL users already in the DB
    --help              Show this help message

Notes:
    ? Only runs when ENVIRONMENT=production in .env (safety guard).
    ? Skips usernames that already exist (safe to run multiple times).
    ? Creates 1 demo admin user "demo_admin" if not present.
    ? All fake users get the prefix "demo_" to distinguish from real users.
    ? Passwords are securely hashed via the same hash_password() used by the API.
    ? --wipe removes only demo_ prefixed users and all wishes/items (real users are safe).

Demo credentials:
    Username : demo_admin  (or any demo_ prefixed user)
    Password : Demo@12345
"""

import argparse
import asyncio
import random
import sys

from faker import Faker
from sqlalchemy import delete, select
from sqlalchemy.ext.asyncio import AsyncSession

import models
from auth import hash_password
from config import settings
from database import AsyncSessionLocal, engine

# -- Safety guard ---------------------------------------------------------------
def _guard_production() -> None:
    if settings.environment != "production":
        print("[ERR]  ENVIRONMENT is not 'production' in your .env file.")
        print("    Set ENVIRONMENT=production before running this script.")
        sys.exit(1)
    if "postgresql" not in settings.database_url:
        print("[ERR]  DATABASE_URL does not look like a PostgreSQL URL.")
        sys.exit(1)

# -- Faker instance -------------------------------------------------------------
fake = Faker()
Faker.seed(42)

# -- Constants ------------------------------------------------------------------
DEFAULT_USERS  = 10
DEFAULT_WISHES = 3
DEMO_PASSWORD  = "Demo@12345"
WISH_STATUSES  = ["pending", "completed", "cancelled"]

WISH_CATEGORIES = [
    "Birthday Gifts",
    "Travel Essentials",
    "Home Decor",
    "Tech Gadgets",
    "Books & Learning",
    "Sports Gear",
    "Personal Goals",
    "Career Wishes",
    "Family Desires",
    "Bucket List",
]

ASTROLOGY_MESSAGES = [
    "The stars align in your favour ? a great opportunity approaches.",
    "Mercury is in retrograde; tread carefully with communications today.",
    "Jupiter blesses your path with abundance and joy.",
    "A new moon signals fresh beginnings ? embrace the change.",
    "Venus shines upon your relationships; love flourishes.",
    "Mars energises your ambitions ? push forward with confidence.",
    "Saturn reminds you: patience and discipline lead to lasting success.",
    "Your lucky numbers are 7, 14, and 21 ? act on them this week.",
    "The universe conspires in your favour; trust the process.",
    "An eclipse marks transformation ? let go of what no longer serves you.",
    "Your aura radiates positivity; others are drawn to your energy.",
    "A cosmic shift brings unexpected blessings to your doorstep.",
]


# -- Helpers --------------------------------------------------------------------
def _random_wish_items() -> dict:
    categories = random.sample(WISH_CATEGORIES, k=random.randint(1, 3))
    wish_list = {}
    for cat in categories:
        wish_list[cat] = {
            "item1": fake.unique.bs().title(),
            "item2": fake.unique.catch_phrase(),
            "item3": fake.unique.job(),
        }
    fake.unique.clear()
    return wish_list


def _build_wish_items(wish_list: dict, wish_id: int) -> list[models.WishItem]:
    return [
        models.WishItem(
            name=name,
            item1=data["item1"],
            item2=data["item2"],
            item3=data["item3"],
            wish_id=wish_id,
        )
        for name, data in wish_list.items()
    ]


# -- Main seeder ----------------------------------------------------------------
async def seed(num_users: int, num_wishes: int, wipe: bool, seed_existing: bool) -> None:
    _guard_production()

    async with AsyncSession(engine) as session:

        # -- Optional wipe (demo_ users + all wishes) --------------------------
        if wipe:
            confirm = input(
                "[WARN]  This will DELETE all wishes/items and all demo_ users from PostgreSQL.\n"
                "    Type 'yes' to confirm: "
            ).strip().lower()
            if confirm != "yes":
                print("[ERR]  Wipe cancelled.")
                sys.exit(0)

            print("[WIPE]  Wiping all wish items ?")
            await session.execute(delete(models.WishItem))
            print("[WIPE]  Wiping all wishes ?")
            await session.execute(delete(models.Wish))
            print("[WIPE]  Wiping all demo_ users ?")
            await session.execute(
                delete(models.User).where(models.User.username.like("demo_%"))
            )
            await session.commit()
            print("[OK] Wipe complete.\n")

        # -- 1. Create demo admin -----------------------------------------------
        demo_admin_username = "demo_admin"
        existing_admin = (await session.execute(
            select(models.User).where(models.User.username == demo_admin_username)
        )).scalar_one_or_none()

        if existing_admin:
            print(f"[WARN]  Demo admin '{demo_admin_username}' already exists ? skipping.\n")
            demo_admin = existing_admin
        else:
            hashed = hash_password(DEMO_PASSWORD)
            demo_admin = models.User(
                username=demo_admin_username,
                firstname="Demo",
                lastname="Admin",
                password=hashed,
                confirmed_password=hashed,
                email="demo_admin@demo.com",
                bio="Auto-generated demo admin account for production demo data.",
                isadmin=True,
                isactive=True,
            )
            session.add(demo_admin)
            await session.flush()
            print(f"[OK] Created demo admin  -> username: {demo_admin_username}")

        # -- 2. Create demo regular users --------------------------------------
        created_users: list[models.User] = []
        skipped = 0

        print(f"\n[USERS] Creating {num_users} demo regular users ?")
        for _ in range(num_users):
            raw_uname = fake.user_name()[:18]
            username  = f"demo_{raw_uname}"[:25]

            exists = (await session.execute(
                select(models.User).where(models.User.username == username)
            )).scalar_one_or_none()

            if exists:
                skipped += 1
                created_users.append(exists)
                continue

            firstname = fake.first_name()
            lastname  = fake.last_name()
            if username == firstname:
                firstname = firstname + "_d"

            # Ensure unique email
            email_candidate = fake.unique.email()

            hashed = hash_password(DEMO_PASSWORD)
            user = models.User(
                username=username,
                firstname=firstname,
                lastname=lastname,
                password=hashed,
                confirmed_password=hashed,
                email=email_candidate,
                bio=fake.sentence(nb_words=10),
                isadmin=False,
                isactive=random.choice([True, True, True, False]),  # 75% active
            )
            session.add(user)
            await session.flush()
            created_users.append(user)
            print(f"   + {username:25s}  ({firstname} {lastname})")

        if skipped:
            print(f"   [WARN]  {skipped} username(s) already existed ? reused for wish seeding.")

        # -- 3. Collect existing users if --seed-existing ----------------------
        existing_db_users: list[models.User] = []
        if seed_existing:
            print("\n[SCAN] Scanning for existing non-demo users in the database ?")
            already_handled_ids = {demo_admin.id} | {u.id for u in created_users}

            all_db_users = (await session.execute(
                select(models.User).where(
                    ~models.User.username.like("demo_%")
                )
            )).scalars().all()

            for u in all_db_users:
                if u.id not in already_handled_ids:
                    existing_db_users.append(u)
                    print(f"   [USER] Found existing user -> {u.username:25s}  ({u.firstname} {u.lastname})")

            if not existing_db_users:
                print("   ??  No existing non-demo users found.")
            else:
                print(f"   [OK] {len(existing_db_users)} existing user(s) will also receive {num_wishes} wish(es) each.")

        # -- 4. Create wishes for all users ------------------------------------
        all_users = [demo_admin] + created_users + existing_db_users
        total_wishes = 0

        print(f"\n[WISHES] Creating up to {num_wishes} wish(es) per user ?")
        for user in all_users:
            for _ in range(num_wishes):
                wish_list_dict = _random_wish_items()

                wish = models.Wish(
                    astrology_message=random.choice(ASTROLOGY_MESSAGES),
                    status=random.choice(WISH_STATUSES),
                    user_id=user.id,
                )
                session.add(wish)
                await session.flush()

                session.add_all(_build_wish_items(wish_list_dict, wish.id))
                total_wishes += 1

        await session.commit()

        # -- Summary -----------------------------------------------------------
        demo_user_count     = 1 + len(created_users)
        existing_user_count = len(existing_db_users)
        total_users         = len(all_users)

        existing_line = (
            f"|  Existing users seeded  : {existing_user_count:<19d}|"
            if seed_existing
            else "|  (use --seed-existing to include real users) |"
        )

        print(f"""
+----------------------------------------------+
|      Production Demo Seed Complete!          |
+----------------------------------------------+
|  Environment            : PostgreSQL         |
|  Demo users (new/reused): {demo_user_count:<18d}|
{existing_line}
|  Total users seeded     : {total_users:<19d}|
|  Wishes created         : {total_wishes:<19d}|
|  Demo password (plain)  : {DEMO_PASSWORD:<19s}|
+----------------------------------------------+
""")
        print("[TIP] Log in as 'demo_admin' / 'Demo@12345' to manage demo data via the API.")


# -- CLI ------------------------------------------------------------------------
def parse_args():
    parser = argparse.ArgumentParser(
        description="Seed demo Users, Wishes, and WishItems into the PostgreSQL database.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    parser.add_argument("--users",  type=int, default=DEFAULT_USERS,  metavar="N",
                        help=f"Number of demo users to create (default: {DEFAULT_USERS})")
    parser.add_argument("--wishes", type=int, default=DEFAULT_WISHES, metavar="N",
                        help=f"Number of wishes per user (default: {DEFAULT_WISHES})")
    parser.add_argument("--wipe",   action="store_true",
                        help="Delete all demo_ users and all wishes/items before seeding (asks for confirmation)")
    parser.add_argument("--seed-existing", action="store_true", dest="seed_existing",
                        help="Also seed wishes for ALL non-demo users already in the DB")
    return parser.parse_args()


if __name__ == "__main__":
    import sys
    import warnings
    warnings.filterwarnings("ignore", category=DeprecationWarning)
    if sys.platform == "win32":
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    args = parse_args()
    print(f"""
--------------------------------------------
  FastAPI Production Demo Data Seeder
  Environment  : {settings.environment}
  Users        : {args.users} new demo users
  Wishes       : {args.wishes} per user
  Wipe         : {"Yes ? existing demo data will be deleted (confirmation required)" if args.wipe else "No  ? existing data preserved"}
  Seed Existing: {"Yes ? ALL existing DB users will also get wishes" if args.seed_existing else "No  ? only demo users seeded"}
--------------------------------------------
""")
    asyncio.run(seed(
        num_users=args.users,
        num_wishes=args.wishes,
        wipe=args.wipe,
        seed_existing=args.seed_existing,
    ))


