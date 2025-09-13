# app/schemas/transfer.py
from pydantic import BaseModel, EmailStr
from datetime import datetime
from enum import Enum


class TransferStatus(str, Enum):
    PENDING = "PENDING_ADMIN_APPROVAL"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"


class LandTransferRequest(BaseModel):
    buyer_email: EmailStr
    document_url: str | None = None


class TransferResponse(BaseModel):
    id: int
    land_id: int
    seller_id: int
    buyer_id: int
    status: TransferStatus
    document_url: str | None
    created_at: datetime

    class Config:
        orm_mode = True
