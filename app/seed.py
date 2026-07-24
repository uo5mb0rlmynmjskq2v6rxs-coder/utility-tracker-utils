from sqlalchemy import select
from app.config import settings
from app.database import SessionLocal
from app.models import User
from app.security import hash_password
with SessionLocal() as db:
    if not db.scalar(select(User).where(User.username == settings.admin_username)):
        db.add(User(username=settings.admin_username, email=settings.admin_email,
                    password_hash=hash_password(settings.admin_password),
                    is_admin=True, is_active=True))
        db.commit()
