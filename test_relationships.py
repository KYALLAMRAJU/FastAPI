"""
test_relationships.py
---------------------
Run from the FASTAPI folder:
    python test_relationships.py
Shows how to read both sides of the User <-> Wish relationship using ASYNC pattern:
  user.wishes   -> list of all Wish objects owned by a User   (one-to-many, forward)
  wish.user_id  -> the raw FK integer on the Wish row         (scalar column)
  wish.userinfo -> the full User object linked to a Wish      (many-to-one, back-populates)
"""
import asyncio

from sqlalchemy import select
from sqlalchemy.orm import selectinload

import models
from database import AsyncSessionLocal


async def main():
    async with AsyncSessionLocal() as db:

        # =============================================================================
        # 1.  user.wishes  ->  all wishes that belong to a user
        #     Accessed via the relationship defined in models.User:
        #         wishes: Mapped[list["Wish"]] = relationship("Wish", back_populates="userinfo", ...)
        # =============================================================================
        print("=" * 60)
        print("1.  user.wishes  -- forward direction (User -> Wishes)")
        print("=" * 60)

        result = await db.execute(
            select(models.User).options(
                selectinload(models.User.wishes).selectinload(models.Wish.wish_list)
            )
        )
        users = result.scalars().all()

        for user in users:
            print(f"\n  User  id={user.id}  username={user.username}")
            print(f"  Total wishes owned: {len(user.wishes)}")
            for wish in user.wishes:
                print(f"    +-- Wish id={wish.id}  status={wish.status}  msg='{wish.astrology_message}'")
                for item in wish.wish_list:
                    print(f"    |    WishItem '{item.name}': {item.item1} / {item.item2} / {item.item3}")

        # =============================================================================
        # 2.  wish.user_id  ->  raw FK integer stored in the wishes table column
        #     wish.userinfo  ->  full User ORM object (back-populates from the Wish side)
        # =============================================================================
        print("\n" + "=" * 60)
        print("2.  wish.user_id & wish.userinfo  -- reverse direction (Wish -> User)")
        print("=" * 60)

        result = await db.execute(
            select(models.Wish).options(
                selectinload(models.Wish.userinfo),
                selectinload(models.Wish.wish_list)
            )
        )
        wishes = result.scalars().all()

        for wish in wishes:
            print(f"\n  Wish  id={wish.id}  status={wish.status}")
            print(f"    wish.user_id   = {wish.user_id}")
            print(f"    wish.userinfo  = {wish.userinfo}")
            print(f"    owner username = {wish.userinfo.username}")
            print(f"    owner bio      = {wish.userinfo.bio}")

        # =============================================================================
        # 3.  Filter: get only wishes for a specific user_id
        # =============================================================================
        print("\n" + "=" * 60)
        print("3.  Filter wishes by user_id  (SQL WHERE clause)")
        print("=" * 60)

        TARGET_USER_ID = 1
        result = await db.execute(
            select(models.Wish)
            .where(models.Wish.user_id == TARGET_USER_ID)
            .options(
                selectinload(models.Wish.userinfo),
                selectinload(models.Wish.wish_list)
            )
        )
        filtered = result.scalars().all()

        print(f"\n  Wishes where user_id = {TARGET_USER_ID}  ->  {len(filtered)} found")
        for wish in filtered:
            print(f"    Wish id={wish.id}  status={wish.status}  msg='{wish.astrology_message}'")

        # =============================================================================
        # 4.  Quick one-liners you can paste into main.py endpoints
        # =============================================================================
        print("\n" + "=" * 60)
        print("4.  Quick one-liners you can paste into main.py endpoints")
        print("=" * 60)
        print("""
    # inside any async endpoint that already has `db` and a `user` or `wish` object:

    result = await db.execute(
        select(models.User)
        .where(models.User.id == 1)
        .options(selectinload(models.User.wishes))
    )
    user = result.scalar_one_or_none()
    print(user.wishes)               # -> [<Wish id=1 ...>, <Wish id=2 ...>]
    print(len(user.wishes))          # -> 2  (total wishes for this user)
    print(user.wishes[0].user_id)    # -> 1  (FK int on the first wish)

    result = await db.execute(
        select(models.Wish)
        .where(models.Wish.id == 1)
        .options(selectinload(models.Wish.userinfo))
    )
    wish = result.scalar_one_or_none()
    print(wish.user_id)              # -> 1  (raw FK column, no extra DB hit)
    print(wish.userinfo)             # -> <User id=1 username=...>  (eagerly loaded)
    print(wish.userinfo.username)    # -> "testuser1"
""")


if __name__ == "__main__":
    asyncio.run(main())
