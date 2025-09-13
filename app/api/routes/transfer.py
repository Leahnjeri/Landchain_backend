# app/api/routes/transfer.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.db.session import async_session
from app.models.user import User
from app.models.land import Land
from app.models.transfer import TransferRequest, TransferStatus
from app.schemas.transfer import LandTransferRequest, TransferResponse
from app.api.routes.auth import get_current_user

router = APIRouter(tags=["Transfer"])


@router.post("/lands/{land_id}/transfer-request", response_model=TransferResponse)
async def create_transfer_request(
    land_id: int,
    request: LandTransferRequest,
    session: AsyncSession = Depends(async_session),
    current_user: User = Depends(get_current_user),
):
    # check land ownership
    result = await session.execute(select(Land).where(Land.id == land_id))
    land = result.scalar_one_or_none()
    if not land:
        raise HTTPException(404, "Land not found")
    if land.owner_id != current_user.id:
        raise HTTPException(403, "You are not the owner")

    # get buyer
    result = await session.execute(select(User).where(User.email == request.buyer_email))
    buyer = result.scalar_one_or_none()
    if not buyer:
        raise HTTPException(404, "Buyer not found")

    transfer = TransferRequest(
        land_id=land.id,
        seller_id=current_user.id,
        buyer_id=buyer.id,
        document_url=request.document_url,
    )
    session.add(transfer)
    await session.commit()
    await session.refresh(transfer)

    return transfer


@router.post("/transfer-requests/{transfer_id}/approve")
async def approve_transfer(
    transfer_id: int,
    session: AsyncSession = Depends(async_session),
    current_user: User = Depends(get_current_user),
):
    if current_user.role != "ADMIN":
        raise HTTPException(403, "Only admin can approve")

    result = await session.execute(select(TransferRequest).where(TransferRequest.id == transfer_id))
    transfer = result.scalar_one_or_none()
    if not transfer:
        raise HTTPException(404, "Transfer request not found")

    # update land owner
    result = await session.execute(select(Land).where(Land.id == transfer.land_id))
    land = result.scalar_one()
    land.owner_id = transfer.buyer_id

    transfer.status = TransferStatus.APPROVED
    await session.commit()

    # 🚨 TODO: send notifications to buyer + seller

    return {"message": "Transfer approved and ownership updated", "land_id": land.id}


@router.post("/transfer-requests/{transfer_id}/reject")
async def reject_transfer(
    transfer_id: int,
    session: AsyncSession = Depends(async_session),
    current_user: User = Depends(get_current_user),
):
    if current_user.role != "ADMIN":
        raise HTTPException(403, "Only admin can reject")

    result = await session.execute(select(TransferRequest).where(TransferRequest.id == transfer_id))
    transfer = result.scalar_one_or_none()
    if not transfer:
        raise HTTPException(404, "Transfer request not found")

    transfer.status = TransferStatus.REJECTED
    await session.commit()

    return {"message": "Transfer rejected", "transfer_id": transfer.id}
