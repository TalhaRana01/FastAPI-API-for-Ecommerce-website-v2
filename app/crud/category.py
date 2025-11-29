from sqlmodel import Session, select
from typing import List, Optional
from app.models.category import Category
from app.db.database import engine
from app.schemas.category import CategoryCreate

# --------------------------
# Create Category
# --------------------------
def create_category(category: CategoryCreate) -> Category:
    with Session(engine) as session:
        new_category = Category(name=category.name)
        session.add(new_category)
        session.commit()
        session.refresh(new_category)
        return new_category

# --------------------------
# Get Single Category by ID
# --------------------------
def get_category(category_id: int) -> Optional[Category]:
    with Session(engine) as session:
        category = session.get(Category, category_id)
        return category

# --------------------------
# Get All Categories (with optional filters)
# --------------------------
def get_categories(filters: dict = None) -> List[Category]:
    with Session(engine) as session:
        query = select(Category)
        if filters:
            if "name" in filters and filters["name"]:
                query = query.where(Category.name == filters["name"])
        result = session.exec(query).all()
        return result

# --------------------------
# Update Category
# --------------------------
def update_category(category_id: int, category_data: CategoryCreate) -> Optional[Category]:
    with Session(engine) as session:
        category = session.get(Category, category_id)
        if not category:
            return None
        category.name = category_data.name
        session.add(category)
        session.commit()
        session.refresh(category)
        return category

# --------------------------
# Delete Category
# --------------------------
def delete_category(category_id: int) -> bool:
    with Session(engine) as session:
        category = session.get(Category, category_id)
        if not category:
            return False
        session.delete(category)
        session.commit()
        return True
