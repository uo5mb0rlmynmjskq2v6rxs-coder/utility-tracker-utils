from sqlalchemy.orm import Session

from app.models import UtilityAccount


def create_account(
    db: Session,
    *,
    property_id: int,
    provider: str,
    utility_type: str,
    account_number: str,
    meter_number: str,
    unit: str,
) -> UtilityAccount:
    item = UtilityAccount(
        property_id=property_id,
        provider=provider.strip(),
        utility_type=utility_type.strip(),
        account_number=account_number.strip() or None,
        meter_number=meter_number.strip() or None,
        unit=unit.strip() or None,
    )
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


def update_account(
    db: Session,
    item: UtilityAccount,
    *,
    property_id: int,
    provider: str,
    utility_type: str,
    account_number: str,
    meter_number: str,
    unit: str,
    active: bool,
) -> UtilityAccount:
    item.property_id = property_id
    item.provider = provider.strip()
    item.utility_type = utility_type.strip()
    item.account_number = account_number.strip() or None
    item.meter_number = meter_number.strip() or None
    item.unit = unit.strip() or None
    item.active = active
    db.commit()
    db.refresh(item)
    return item


def delete_account(db: Session, item: UtilityAccount) -> None:
    db.delete(item)
    db.commit()
