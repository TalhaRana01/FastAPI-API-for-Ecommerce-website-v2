from sqlmodel import Session, select
from app.db.database import engine
from app.models.product import Product

def create_product(data):
    with Session(engine) as session:
        product = Product(**data.dict())
        session.add(product)
        session.commit()
        session.refresh(product)
        return product

def get_products(skip:int=0, limit:int=10, filters:dict=None):
    with Session(engine) as session:
        query = select(Product)
        # apply filters (category, price range, search) if provided
        return session.exec(query.offset(skip).limit(limit)).all()

def get_product(product_id:int):
    with Session(engine) as session:
        return session.get(Product, product_id)
