from sqlalchemy import Column, Integer, String, Float
from .database import Base

class Electronic(Base):
    __tablename__ = "electronics"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False, index=True)
    category = Column(String, nullable=False, index=True)
    description = Column(String, nullable=True)
    price = Column(Float, nullable=True)
    quantity = Column(Integer, nullable=True, default=0)
