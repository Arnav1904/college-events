from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.dependencies.auth import get_current_club
from app.models.club import Club
from app.schemas.dashboard import (
    DashboardSummary,
    DashboardEvents,
)
from app.services.dashboard_service import (
    get_dashboard_summary,
    get_dashboard_events,
)


router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"],
)


@router.get(
    "/summary",
    response_model=DashboardSummary,
)
def dashboard_summary(
    db: Session = Depends(get_db),
    current_club: Club = Depends(get_current_club),
):
    return get_dashboard_summary(
        db=db,
        club=current_club,
    )

@router.get(
    "/my-events",
    response_model=DashboardEvents,
)
def my_events(
    db: Session = Depends(get_db),
    current_club: Club = Depends(get_current_club),
):
    return get_dashboard_events(
        db=db,
        club=current_club,
    )