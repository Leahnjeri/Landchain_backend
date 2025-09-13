from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from app.db.session import async_session
from app.models.user import User
from app.core.security import get_password_hash

async def get_user_by_email(email: str):
    async with async_session() as session:
        result = await session.execute(select(User).where(User.email == email))
        return result.scalars().first()

async def get_user_by_id(user_id: int):
    async with async_session() as session:
        return await session.get(User, user_id)

async def create_user(full_name: str, email: str, national_id: str, phone_number: str, password: str):
    user = User(
        full_name=full_name,
        email=email,
        national_id=national_id,      # ➕ Add
        phone_number=phone_number,    # ➕ Add
        hashed_password=get_password_hash(password)
    )
    async with async_session() as session:
        session.add(user)
        try:
            await session.commit()
            await session.refresh(user)
            return user
        except IntegrityError:
            await session.rollback()
            raise
