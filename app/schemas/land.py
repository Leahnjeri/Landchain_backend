from pydantic import BaseModel

class LandBase(BaseModel):
    title_number: str
    size: float
    latitude: float
    longitude: float

class LandCreate(LandBase):
    owner_id: int

class LandRead(LandBase):
    id: int
    is_verified: bool
    owner_id: int

    class Config:
        from_attributes = True
