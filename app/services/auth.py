from sqlalchemy.orm import Session

from app.models import User
from app.repositories.users import get_user_by_login
from app.security import verify_password


def authenticate_user(db: Session, login_name: str, password: str) -> User | None:
    user = get_user_by_login(db, login_name)
    if not user or not user.is_active:
        return None
    return user if verify_password(password, user.password_hash) else None
