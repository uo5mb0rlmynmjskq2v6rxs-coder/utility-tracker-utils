from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from app.models import UtilityAccount


def list_accounts(db: Session) -> list[UtilityAccount]:
    return list(
        db.scalars(
            select(UtilityAccount)
            .options(joinedload(UtilityAccount.property))
            .order_by(UtilityAccount.provider, UtilityAccount.utility_type)
        ).unique().all()
    )


def get_account(db: Session, account_id: int) -> UtilityAccount | None:
    return db.get(UtilityAccount, account_id)
