from sqlmodel import Session, select
from app.db.database import engine
from app.models.user import User
from app.utils.security import hash_password

def create_user(username: str, password: str, email: str = None, role: str = "user"):
    with Session(engine) as session:
        user = User(username=username, email=email, hashed_password=hash_password(password), role=role)
        session.add(user)
        session.commit()
        session.refresh(user)
        return user

def get_user_by_username(username: str):
    with Session(engine) as session:
        return session.exec(select(User).where(User.username == username)).first()

def get_user(user_id: int):
    with Session(engine) as session:
        return session.get(User, user_id)
