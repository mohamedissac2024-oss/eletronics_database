from pydantic import BaseModel
from typing import Optional

class ElectronicBase(BaseModel):
    name: str
    category: str
    description: Optional[str] = None
    price: Optional[float] = None
    quantity: Optional[int] = None

class ElectronicCreate(ElectronicBase):
    pass

class ElectronicUpdate(BaseModel):
    name: Optional[str] = None
    category: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = None
    quantity: Optional[int] = None

class ElectronicOut(ElectronicBase):
    id: int

    class Config:
        orm_mode = True
