from fastapi import HTTPException, Request, status
from sqlalchemy.orm import Session

from app.models import User
from app.repositories.users import get_user


def get_current_user(request: Request, db: Session) -> User | None:
    user_id = request.session.get("user_id")
    if not user_id:
        return None
    return get_user(db, int(user_id))


def require_current_user(request: Request, db: Session) -> User:
    user = get_current_user(request, db)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)
    return user
