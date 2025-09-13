from sqlalchemy.future import select
from app.models.land import Land
from app.db.session import async_session

async def create_land(title_number: str, size: float, latitude: float, longitude: float, owner_id: int):
    land = Land(
        title_number=title_number,
        size=size,
        latitude=latitude,
        longitude=longitude,
        owner_id=owner_id
    )
    async with async_session() as session:
        session.add(land)
        await session.commit()
        await session.refresh(land)
        return land


async def get_land_by_title(title_number: str):
    async with async_session() as session:
        result = await session.execute(select(Land).where(Land.title_number == title_number))
        return result.scalars().first()


async def get_lands_by_owner(owner_id: int):
    async with async_session() as session:
        result = await session.execute(select(Land).where(Land.owner_id == owner_id))
        return result.scalars().all()
