from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from contextlib import asynccontextmanager
from app.db.init_db import init_db
from app.api import auth, products, categories, users


@asynccontextmanager
async def lifespan(app: FastAPI):
  init_db()
  yield
  
app = FastAPI(title="Ecommerce API V3")

# import models to register metadata (if not using alembic)
from app.models.user import User
from app.models.category import Category
from app.models.product import Product



app.mount("/static", StaticFiles(directory="app/static"), name="static")

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(products.router)
app.include_router(categories.router)
# include users router if created
