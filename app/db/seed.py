# app/db/seed.py
import asyncio
from datetime import datetime
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy import text
from passlib.hash import bcrypt

from app.db.session import async_session
from app.models.user import User
from app.models.land import Land


async def seed():
    async with async_session() as session:
        # 🚨 Clear existing data
        await session.execute(text("TRUNCATE TABLE lands RESTART IDENTITY CASCADE;"))
        await session.execute(text("TRUNCATE TABLE users RESTART IDENTITY CASCADE;"))
        await session.commit()

        password_hash = bcrypt.hash("password123")

        # ✅ Permanent Admin
        admin = User(
            full_name="System Admin",
            email="admin@test.com",
            national_id="99999999",
            phone_number="0700000000",
            hashed_password=password_hash,
            role="ADMIN",
            created_at=datetime.utcnow()
        )

        # ✅ 20 Normal Users
        users = [
            User(
                full_name=f"User {i}",
                email=f"user{i}@test.com",
                national_id=f"12345{i:02}",
                phone_number=f"07{i:08}",
                hashed_password=password_hash,
                role="OWNER",
                created_at=datetime.utcnow()
            )
            for i in range(1, 21)
        ]

        session.add(admin)
        session.add_all(users)
        await session.commit()

        # Refresh to get IDs
        await session.refresh(admin)
        for user in users:
            await session.refresh(user)

        # ✅ Assign some demo lands to the first few users
        lands = [
            Land(title_number=f"NKR/{1000+i}", size=1.0 + i, latitude=-0.3 - i*0.01,
                 longitude=36.07 + i*0.01, owner_id=users[i % len(users)].id)
            for i in range(1, 11)
        ]

        session.add_all(lands)
        await session.commit()

        print("✅ Seeded 1 admin, 20 users, and 10 lands.")


if __name__ == "__main__":
    asyncio.run(seed())
