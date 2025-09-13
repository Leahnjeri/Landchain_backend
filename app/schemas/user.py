from pydantic import BaseModel, EmailStr

class UserCreate(BaseModel):
    full_name: str
    email: EmailStr
    national_id: str
    phone_number: str
    password: str

class UserRead(BaseModel):
    id: int
    full_name: str
    email: EmailStr
    national_id: str
    phone_number: str
    role: str

    class Config:
        # In Pydantic v2, `orm_mode` → `from_attributes`
        from_attributes = True


# ✅ Add this back
class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
