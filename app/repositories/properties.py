from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.models import Property


def list_properties(db: Session) -> list[Property]:
    return list(
        db.scalars(
            select(Property)
            .options(selectinload(Property.utility_accounts))
            .order_by(Property.name)
        ).all()
    )


def list_active_properties(db: Session) -> list[Property]:
    return list(
        db.scalars(
            select(Property).where(Property.active.is_(True)).order_by(Property.name)
        ).all()
    )


def get_property(db: Session, property_id: int) -> Property | None:
    return db.get(Property, property_id)
