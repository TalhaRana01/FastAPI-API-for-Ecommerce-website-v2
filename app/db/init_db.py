from app.db.database import engine
from sqlmodel import SQLModel
# import models to register metadata
from app.models.user import User
from app.models.category import Category
from app.models.product import Product

def init_db():
    SQLModel.metadata.create_all(engine)
