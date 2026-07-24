from sqlalchemy import or_, select
from sqlalchemy.orm import Session

from app.models import User


def get_user_by_login(db: Session, login_name: str) -> User | None:
    value = login_name.strip()
    return db.scalar(
        select(User).where(or_(User.username == value, User.email == value))
    )


def get_user_by_username(db: Session, username: str) -> User | None:
    return db.scalar(select(User).where(User.username == username))


def get_user(db: Session, user_id: int) -> User | None:
    return db.get(User, user_id)
