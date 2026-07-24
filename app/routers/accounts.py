from fastapi import APIRouter, Depends, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_user
from app.repositories.accounts import get_account, list_accounts
from app.repositories.properties import list_active_properties, list_properties
from app.services.accounts import create_account, delete_account, update_account

router = APIRouter(prefix="/accounts", tags=["accounts"])
templates = Jinja2Templates(directory="app/templates")

UTILITY_TYPES = [
    "Electricity",
    "Water",
    "Gas",
    "Solar",
    "Internet",
    "HOA",
    "Garbage",
    "Propane",
    "Generator",
    "Custom",
]


@router.get("", response_class=HTMLResponse)
def account_list(request: Request, db: Session = Depends(get_db)):
    user = get_current_user(request, db)
    if not user:
        return RedirectResponse("/login", status_code=303)

    return templates.TemplateResponse(
        "accounts/list.html",
        {
            "request": request,
            "user": user,
            "accounts": list_accounts(db),
        },
    )


@router.get("/new", response_class=HTMLResponse)
def account_new(request: Request, db: Session = Depends(get_db)):
    user = get_current_user(request, db)
    if not user:
        return RedirectResponse("/login", status_code=303)

    return templates.TemplateResponse(
        "accounts/form.html",
        {
            "request": request,
            "user": user,
            "account": None,
            "properties": list_active_properties(db),
            "types": UTILITY_TYPES,
        },
    )


@router.post("/new")
def account_create(
    request: Request,
    property_id: int = Form(...),
    provider: str = Form(...),
    utility_type: str = Form(...),
    account_number: str = Form(""),
    meter_number: str = Form(""),
    unit: str = Form(""),
    db: Session = Depends(get_db),
):
    if not get_current_user(request, db):
        return RedirectResponse("/login", status_code=303)

    create_account(
        db,
        property_id=property_id,
        provider=provider,
        utility_type=utility_type,
        account_number=account_number,
        meter_number=meter_number,
        unit=unit,
    )
    return RedirectResponse("/accounts", status_code=303)


@router.get("/{account_id}/edit", response_class=HTMLResponse)
def account_edit(
    account_id: int,
    request: Request,
    db: Session = Depends(get_db),
):
    user = get_current_user(request, db)
    if not user:
        return RedirectResponse("/login", status_code=303)

    item = get_account(db, account_id)
    if not item:
        return RedirectResponse("/accounts", status_code=303)

    return templates.TemplateResponse(
        "accounts/form.html",
        {
            "request": request,
            "user": user,
            "account": item,
            "properties": list_properties(db),
            "types": UTILITY_TYPES,
        },
    )


@router.post("/{account_id}/edit")
def account_update(
    account_id: int,
    request: Request,
    property_id: int = Form(...),
    provider: str = Form(...),
    utility_type: str = Form(...),
    account_number: str = Form(""),
    meter_number: str = Form(""),
    unit: str = Form(""),
    active: str | None = Form(None),
    db: Session = Depends(get_db),
):
    if not get_current_user(request, db):
        return RedirectResponse("/login", status_code=303)

    item = get_account(db, account_id)
    if item:
        update_account(
            db,
            item,
            property_id=property_id,
            provider=provider,
            utility_type=utility_type,
            account_number=account_number,
            meter_number=meter_number,
            unit=unit,
            active=active == "on",
        )
    return RedirectResponse("/accounts", status_code=303)


@router.post("/{account_id}/delete")
def account_delete(
    account_id: int,
    request: Request,
    db: Session = Depends(get_db),
):
    if not get_current_user(request, db):
        return RedirectResponse("/login", status_code=303)

    item = get_account(db, account_id)
    if item:
        delete_account(db, item)
    return RedirectResponse("/accounts", status_code=303)
