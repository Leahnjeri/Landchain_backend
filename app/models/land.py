from sqlalchemy import Column, Integer, String, Float, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from app.db.session import Base
from app.models.user import User


class Land(Base):
    __tablename__ = "lands"

    id = Column(Integer, primary_key=True, index=True)
    title_number = Column(String, unique=True, index=True, nullable=False)
    size = Column(Float, nullable=False)   # size in acres/hectares
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    is_verified = Column(Boolean, default=False)

    owner_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    owner = relationship("User", back_populates="lands")
