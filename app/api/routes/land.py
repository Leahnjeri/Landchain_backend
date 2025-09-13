from fastapi import APIRouter, Depends, HTTPException
from app.schemas.land import LandCreate, LandRead
from app.crud.land import create_land, get_land_by_title,get_lands_by_owner
from app.schemas.user import UserRead
from app.api.routes.deps import get_current_user

router = APIRouter()

@router.post("/", response_model=LandRead)
async def register_land(land_in: LandCreate):
    land = await create_land(
        land_in.title_number,
        land_in.size,
        land_in.latitude,
        land_in.longitude,
        land_in.owner_id
    )
    return land

@router.get("/my", response_model=list[LandRead])
async def my_lands(current_user: UserRead = Depends(get_current_user)):
    return await get_lands_by_owner(current_user.id)

@router.get("/{title_number}", response_model=LandRead)
async def verify_land(title_number: str):
    land = await get_land_by_title(title_number)
    if not land:
        raise HTTPException(status_code=404, detail="Land not found")
    return land
