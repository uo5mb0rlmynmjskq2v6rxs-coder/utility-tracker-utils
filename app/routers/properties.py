from fastapi import APIRouter, Depends, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_user
from app.repositories.properties import get_property, list_properties
from app.services.properties import (
    create_property,
    delete_property,
    update_property,
)

router = APIRouter(prefix="/properties", tags=["properties"])
templates = Jinja2Templates(directory="app/templates")


@router.get("", response_class=HTMLResponse)
def property_list(request: Request, db: Session = Depends(get_db)):
    user = get_current_user(request, db)
    if not user:
        return RedirectResponse("/login", status_code=303)

    return templates.TemplateResponse(
        "properties/list.html",
        {
            "request": request,
            "user": user,
            "properties": list_properties(db),
        },
    )


@router.get("/new", response_class=HTMLResponse)
def property_new(request: Request, db: Session = Depends(get_db)):
    user = get_current_user(request, db)
    if not user:
        return RedirectResponse("/login", status_code=303)

    return templates.TemplateResponse(
        "properties/form.html",
        {"request": request, "user": user, "property": None},
    )


@router.post("/new")
def property_create(
    request: Request,
    name: str = Form(...),
    address: str = Form(""),
    timezone: str = Form("America/Puerto_Rico"),
    db: Session = Depends(get_db),
):
    if not get_current_user(request, db):
        return RedirectResponse("/login", status_code=303)

    create_property(db, name=name, address=address, timezone=timezone)
    return RedirectResponse("/properties", status_code=303)


@router.get("/{property_id}/edit", response_class=HTMLResponse)
def property_edit(
    property_id: int,
    request: Request,
    db: Session = Depends(get_db),
):
    user = get_current_user(request, db)
    if not user:
        return RedirectResponse("/login", status_code=303)

    item = get_property(db, property_id)
    if not item:
        return RedirectResponse("/properties", status_code=303)

    return templates.TemplateResponse(
        "properties/form.html",
        {"request": request, "user": user, "property": item},
    )


@router.post("/{property_id}/edit")
def property_update(
    property_id: int,
    request: Request,
    name: str = Form(...),
    address: str = Form(""),
    timezone: str = Form("America/Puerto_Rico"),
    active: str | None = Form(None),
    db: Session = Depends(get_db),
):
    if not get_current_user(request, db):
        return RedirectResponse("/login", status_code=303)

    item = get_property(db, property_id)
    if item:
        update_property(
            db,
            item,
            name=name,
            address=address,
            timezone=timezone,
            active=active == "on",
        )
    return RedirectResponse("/properties", status_code=303)


@router.post("/{property_id}/delete")
def property_delete(
    property_id: int,
    request: Request,
    db: Session = Depends(get_db),
):
    if not get_current_user(request, db):
        return RedirectResponse("/login", status_code=303)

    item = get_property(db, property_id)
    if item:
        delete_property(db, item)
    return RedirectResponse("/properties", status_code=303)
