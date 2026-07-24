from sqlalchemy.orm import Session

from app.models import Property


def create_property(db: Session, *, name: str, address: str, timezone: str) -> Property:
    item = Property(
        name=name.strip(),
        address=address.strip() or None,
        timezone=timezone.strip() or "America/Puerto_Rico",
    )
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


def update_property(
    db: Session,
    item: Property,
    *,
    name: str,
    address: str,
    timezone: str,
    active: bool,
) -> Property:
    item.name = name.strip()
    item.address = address.strip() or None
    item.timezone = timezone.strip() or "America/Puerto_Rico"
    item.active = active
    db.commit()
    db.refresh(item)
    return item


def delete_property(db: Session, item: Property) -> None:
    db.delete(item)
    db.commit()
