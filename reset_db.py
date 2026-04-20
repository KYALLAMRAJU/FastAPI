import asyncio

import models  # ← This registers all models (User, Wish, WishItem) with Base.metadata
from database import Base, engine  # Adjust import paths as needed


async def reset_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)
    print("All tables dropped and recreated.")

if __name__ == "__main__":
    asyncio.run(reset_db())
