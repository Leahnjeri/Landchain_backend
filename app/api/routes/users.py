# app/api/routes/users.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from app.schemas.user import UserRead
from app.api.routes.deps import get_current_user, get_db
from app.models.user import User

router = APIRouter()

# ✅ Get current logged-in user
@router.get("/me", response_model=UserRead)
async def read_users_me(current_user: UserRead = Depends(get_current_user)):
    return current_user

# (Optional) List all users – admin only
@router.get("/", response_model=list[UserRead])
async def list_users(
    db: AsyncSession = Depends(get_db),
    current_user: UserRead = Depends(get_current_user),
):
    # Only admin can see all users
    if current_user.role != "ADMIN":
        raise HTTPException(status_code=403, detail="Not authorized")

    result = await db.execute(select(User))
    users = result.scalars().all()
    return users
