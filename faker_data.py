"""
faker_data.py
─────────────
Generates realistic fake data for Users, Wishes, and WishItems
directly into the FastAPI SQLite database.

Usage (from the D:\\FASTAPI directory):
    .venv\\Scripts\\python.exe faker_data.py                          # default: 10 users, 3 wishes each
    .venv\\Scripts\\python.exe faker_data.py --users 20               # custom user count
    .venv\\Scripts\\python.exe faker_data.py --users 5 --wishes 5     # custom both
    .venv\\Scripts\\python.exe faker_data.py --seed-existing          # also add wishes to ALL existing DB users
    .venv\\Scripts\\python.exe faker_data.py --seed-existing --wishes 2  # 2 wishes per existing user

Options:
    --users         N   Number of NEW fake users to create       (default: 10)
    --wishes        N   Number of wishes per user to create      (default: 3)
    --wipe              Drop all existing faker data rows first  (keeps real admin users)
    --seed-existing     Also add wishes/items to ALL users already in the DB
    --help              Show this help message

Notes:
  • Skips usernames that already exist (safe to run multiple times).
  • Always creates 1 extra admin user called "faker_admin" (if not present).
  • Passwords are securely hashed via the same hash_password() used by the API.
  • Each wish gets between 1–3 named WishItem groups (e.g. "Birthday", "Travel").
  • --seed-existing finds every user in the DB (including your real admin / registered users)
    and seeds --wishes number of wishes+items for each of them.

Username: faker_admin/any fake user
Password: Faker@12345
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
from database import AsyncSessionLocal, Base, engine

# ── Faker instance ─────────────────────────────────────────────────────────────
fake = Faker()
Faker.seed(0)                       # reproducible results; remove for true randomness

# ── Constants ──────────────────────────────────────────────────────────────────
DEFAULT_USERS   = 10
DEFAULT_WISHES  = 3
FAKE_PASSWORD   = "Faker@12345"     # plain-text; will be hashed before storing
WISH_STATUSES   = ["pending", "completed", "cancelled"]

# ── Thematic wish-item category names (used as WishItem.name / dict key) ──────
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

# ── Astrology messages ─────────────────────────────────────────────────────────
ASTROLOGY_MESSAGES = [
    "The stars align in your favour — a great opportunity approaches.",
    "Mercury is in retrograde; tread carefully with communications today.",
    "Jupiter blesses your path with abundance and joy.",
    "A new moon signals fresh beginnings — embrace the change.",
    "Venus shines upon your relationships; love flourishes.",
    "Mars energises your ambitions — push forward with confidence.",
    "Saturn reminds you: patience and discipline lead to lasting success.",
    "Your lucky numbers are 7, 14, and 21 — act on them this week.",
    "The universe conspires in your favour; trust the process.",
    "An eclipse marks transformation — let go of what no longer serves you.",
    "Your aura radiates positivity; others are drawn to your energy.",
    "A cosmic shift brings unexpected blessings to your doorstep.",
]


# ──────────────────────────────────────────────────────────────────────────────
# Helper: generate one fake WishItem dict
# ──────────────────────────────────────────────────────────────────────────────
def _random_wish_items() -> dict:
    """
    Returns a dict matching the WishCreate.wish_list schema:
        { "Category Name": {"item1": "...", "item2": "...", "item3": "..."}, ... }
    1–3 categories per wish, each with 3 fake product/item strings.
    """
    categories = random.sample(WISH_CATEGORIES, k=random.randint(1, 3))
    wish_list = {}
    for cat in categories:
        wish_list[cat] = {
            "item1": fake.unique.bs().title(),      # business-speak → sounds like a wish item
            "item2": fake.unique.catch_phrase(),
            "item3": fake.unique.job(),
        }
    fake.unique.clear()                             # reset unique tracker per wish
    return wish_list


# ──────────────────────────────────────────────────────────────────────────────
# Helper: create WishItem ORM objects from the dict
# ──────────────────────────────────────────────────────────────────────────────
def _build_wish_items(wish_list: dict, wish_id: int) -> list[models.WishItem]:
    items = []
    for name, data in wish_list.items():
        items.append(
            models.WishItem(
                name=name,
                item1=data["item1"],
                item2=data["item2"],
                item3=data["item3"],
                wish_id=wish_id,
            )
        )
    return items


# ──────────────────────────────────────────────────────────────────────────────
# Main seeder
# ──────────────────────────────────────────────────────────────────────────────
async def seed(num_users: int, num_wishes: int, wipe: bool, seed_existing: bool) -> None:
    async with AsyncSession(engine) as session:

        # ── Optional wipe ─────────────────────────────────────────────────────
        if wipe:
            print("🗑️  Wiping all wishes and wish items …")
            await session.execute(delete(models.WishItem))
            await session.execute(delete(models.Wish))
            print("🗑️  Wiping all non-admin / faker users …")
            # Keep real admin accounts (isadmin=True) — only remove faker-seeded ones
            await session.execute(
                delete(models.User).where(models.User.username.like("faker_%"))
            )
            await session.commit()
            print("✅ Wipe complete.\n")

        # ── 1. Create one faker admin ──────────────────────────────────────────
        admin_username = "faker_admin"
        existing_admin = (await session.execute(
            select(models.User).where(models.User.username == admin_username)
        )).scalar_one_or_none()

        if existing_admin:
            print(f"⚠️  Faker admin '{admin_username}' already exists — skipping.\n")
            faker_admin = existing_admin
        else:
            hashed = hash_password(FAKE_PASSWORD)
            faker_admin = models.User(
                username=admin_username,
                firstname="Faker",
                lastname="Admin",
                password=hashed,
                confirmed_password=hashed,
                email=f"{admin_username}@faker.com",
                bio="Auto-generated faker admin account for testing.",
                isadmin=True,
                isactive=True,
            )
            session.add(faker_admin)
            await session.flush()           # get .id without full commit
            print(f"✅ Created faker admin  → username: {admin_username}")

        # ── 2. Create regular fake users ──────────────────────────────────────
        created_users: list[models.User] = []
        skipped = 0

        print(f"\n👤 Creating {num_users} fake regular users …")
        for _ in range(num_users):
            # Build a unique faker_ prefixed username (max 25 chars)
            raw_uname = fake.user_name()[:18]               # leave room for prefix + suffix
            username   = f"faker_{raw_uname}"[:25]

            # Collision check
            exists = (await session.execute(
                select(models.User).where(models.User.username == username)
            )).scalar_one_or_none()

            if exists:
                skipped += 1
                created_users.append(exists)                # still add for wish creation
                continue

            firstname = fake.first_name()
            lastname  = fake.last_name()
            # Ensure username != firstname (schema validation rule)
            if username == firstname:
                firstname = firstname + "_f"

            hashed = hash_password(FAKE_PASSWORD)
            user = models.User(
                username=username,
                firstname=firstname,
                lastname=lastname,
                password=hashed,
                confirmed_password=hashed,
                email=fake.unique.email(),
                bio=fake.sentence(nb_words=10),
                isadmin=False,
                isactive=random.choice([True, True, True, False]),  # 75% active
            )
            session.add(user)
            await session.flush()
            created_users.append(user)
            print(f"   + {username:25s}  ({firstname} {lastname})")

        if skipped:
            print(f"   ⚠️  {skipped} username(s) already existed — reused for wish seeding.")

        # ── 3. Collect existing (non-faker) users if --seed-existing is set ───
        existing_db_users: list[models.User] = []
        if seed_existing:
            print("\n🔍 Scanning for existing non-faker users in the database …")
            # IDs already handled above (faker_admin + created faker_ users)
            already_handled_ids = {faker_admin.id} | {u.id for u in created_users}

            all_db_users_result = await session.execute(
                select(models.User).where(
                    ~models.User.username.like("faker_%")   # exclude faker_ users (handled above)
                )
            )
            all_db_users = all_db_users_result.scalars().all()

            for u in all_db_users:
                if u.id not in already_handled_ids:
                    existing_db_users.append(u)
                    print(f"   📋 Found existing user → {u.username:25s}  ({u.firstname} {u.lastname})")

            if not existing_db_users:
                print("   ℹ️  No existing non-faker users found.")
            else:
                print(f"   ✅ {len(existing_db_users)} existing user(s) will also receive {num_wishes} wish(es) each.")

        # ── 4. Create fake wishes for faker users + optionally existing users ──
        all_users = [faker_admin] + created_users + existing_db_users
        total_wishes = 0

        print(f"\n🌟 Creating up to {num_wishes} wish(es) per user …")
        for user in all_users:
            for w_idx in range(num_wishes):
                wish_list_dict = _random_wish_items()

                # Build Wish row
                wish = models.Wish(
                    astrology_message=random.choice(ASTROLOGY_MESSAGES),
                    status=random.choice(WISH_STATUSES),
                    user_id=user.id,
                )
                session.add(wish)
                await session.flush()   # need wish.id for WishItem FK

                # Build WishItem rows
                wish_items = _build_wish_items(wish_list_dict, wish.id)
                session.add_all(wish_items)

                total_wishes += 1

        await session.commit()

        # ── Summary ───────────────────────────────────────────────────────────
        faker_user_count    = 1 + len(created_users)        # faker_admin + faker_ users
        existing_user_count = len(existing_db_users)
        total_users         = len(all_users)

        existing_line = f"║  Existing users seeded  : {existing_user_count:<19d}║" if seed_existing else f"║  (use --seed-existing to include real users) ║"

        print(f"""
╔══════════════════════════════════════════════╗
║           🎉  Faker Seed Complete!           ║
╠══════════════════════════════════════════════╣
║  Faker users (new/reused): {faker_user_count:<18d}║
{existing_line}
║  Total users seeded     : {total_users:<19d}║
║  Wishes created         : {total_wishes:<19d}║
║  Fake password (plain)  : {FAKE_PASSWORD:<19s}║
╚══════════════════════════════════════════════╝
""")
        print("💡 Tip: Log in as 'faker_admin' / 'Faker@12345' to manage fake data via the API.")


# ──────────────────────────────────────────────────────────────────────────────
# CLI entry-point
# ──────────────────────────────────────────────────────────────────────────────
def parse_args():
    parser = argparse.ArgumentParser(
        description="Seed fake Users, Wishes, and WishItems into the FastAPI database.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    parser.add_argument(
        "--users",
        type=int,
        default=DEFAULT_USERS,
        metavar="N",
        help=f"Number of regular users to create (default: {DEFAULT_USERS})",
    )
    parser.add_argument(
        "--wishes",
        type=int,
        default=DEFAULT_WISHES,
        metavar="N",
        help=f"Number of wishes per user (default: {DEFAULT_WISHES})",
    )
    parser.add_argument(
        "--wipe",
        action="store_true",
        help="Delete all faker_ users and all wishes/items before seeding",
    )
    parser.add_argument(
        "--seed-existing",
        action="store_true",
        dest="seed_existing",
        help="Also seed wishes/items for ALL non-faker users already in the DB (e.g. real admin, registered users)",
    )
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    print(f"""
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  FastAPI Faker Data Seeder
  Users        : {args.users} new faker users
  Wishes       : {args.wishes} per user
  Wipe         : {"Yes — existing faker data will be deleted" if args.wipe else "No  — existing data preserved"}
  Seed Existing: {"Yes — ALL existing DB users will also get wishes" if args.seed_existing else "No  — only faker users seeded"}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
""")
    asyncio.run(seed(
        num_users=args.users,
        num_wishes=args.wishes,
        wipe=args.wipe,
        seed_existing=args.seed_existing,
    ))

