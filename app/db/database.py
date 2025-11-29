from sqlmodel import SQLModel, create_engine
from app.core.config import settings

import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

print(BASE_DIR)


db_path = os.path.join(BASE_DIR, "sqlite.db")

DATABASE_URL = f"sqlite:///{db_path}"


engine = create_engine(DATABASE_URL, echo=True, connect_args={"check_same_thread": False})

def get_engine():
    return engine
