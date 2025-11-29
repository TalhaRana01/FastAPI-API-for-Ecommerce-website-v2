from sqlmodel import SQLModel
from typing import Optional

class UserCreate(SQLModel):
    username: str
    email: Optional[str]
    password: str

class UserRead(SQLModel):
    id: int
    username: str
    email: Optional[str]
    role: str

class Token(SQLModel):
    access_token: str
    token_type: str = "bearer"
