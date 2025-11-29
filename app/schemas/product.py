from sqlmodel import SQLModel
from typing import Optional

class ProductCreate(SQLModel):
    title: str
    description: Optional[str] = None
    price: float
    stock: int = 0
    category_id: Optional[int] = None

class ProductRead(SQLModel):
    id: int
    title: str
    description: Optional[str]
    price: float
    stock: int
    image_url: Optional[str]
    category_id: Optional[int]
