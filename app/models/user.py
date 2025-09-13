from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from app.db.session import Base
from sqlalchemy.orm import relationship

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)

    # ➕ Add these two new fields
    national_id = Column(String, unique=True, index=True, nullable=False)
    phone_number = Column(String, nullable=False)

    hashed_password = Column(String, nullable=False)
    role = Column(String, default="OWNER")
    created_at = Column(DateTime, default=datetime.utcnow)
    lands = relationship("Land", back_populates="owner")
