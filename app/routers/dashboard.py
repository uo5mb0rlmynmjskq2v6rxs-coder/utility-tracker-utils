from fastapi import APIRouter, Depends, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_user
from app.models import Bill, Property, UtilityAccount

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")


@router.get("/", response_class=HTMLResponse)
def dashboard(request: Request, db: Session = Depends(get_db)):
    user = get_current_user(request, db)
    if not user:
        return RedirectResponse("/login", status_code=303)

    counts = {
        "properties": db.scalar(select(func.count()).select_from(Property)) or 0,
        "accounts": db.scalar(select(func.count()).select_from(UtilityAccount)) or 0,
        "bills": db.scalar(select(func.count()).select_from(Bill)) or 0,
    }

    return templates.TemplateResponse(
        "dashboard.html",
        {"request": request, "user": user, "counts": counts},
    )
