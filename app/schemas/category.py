from sqlmodel import SQLModel
from typing import Optional

class CategoryCreate(SQLModel):
    name: str

class CategoryRead(SQLModel):
    id: int
    name: str
