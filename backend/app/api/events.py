from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.dependencies.auth import get_current_club
from app.models.club import Club
from app.schemas.event import( 
    EventCreate,
    EventUpdate,
    EventResponse,
    EventDiscoverResponse)

from app.services.event_service import (
    create_event,
    get_all_events,
    get_discover_events,
    get_event,
    update_event,
    soft_delete_event,
    verify_owner,
)


router = APIRouter(
    prefix="/events",
    tags=["Events"],
)


@router.post("", response_model=EventResponse)
def create_new_event(
    event: EventCreate,
    db: Session = Depends(get_db),
    current_club: Club = Depends(get_current_club),
):
    return create_event(
        db=db,
        event_data=event,
        club_id=current_club.id,
    )


@router.get("", response_model=list[EventResponse])
def list_events(
    search: str | None = Query(
        default=None,
        description="Search by event name or club name",
    ),
    db: Session = Depends(get_db),
):
    return get_all_events(
        db=db,
        search=search,
    )

@router.get(
    "/discover",
    response_model=EventDiscoverResponse,
)
def discover_events(
    search: str | None = Query(
        default=None,
        description="Search by event name or club name",
    ),
    db: Session = Depends(get_db),
):
    return get_discover_events(
        db=db,
        search=search,
    )

@router.get("/{event_id}", response_model=EventResponse)
def get_single_event(
    event_id: int,
    db: Session = Depends(get_db),
):
    event = get_event(db, event_id)

    if event is None:
        raise HTTPException(
            status_code=404,
            detail="Event not found",
        )

    return event


@router.put("/{event_id}", response_model=EventResponse)
def edit_event(
    event_id: int,
    event_data: EventUpdate,
    db: Session = Depends(get_db),
    current_club: Club = Depends(get_current_club),
):
    event = get_event(db, event_id)

    if event is None:
        raise HTTPException(
            status_code=404,
            detail="Event not found",
        )

    verify_owner(event, current_club.id)

    return update_event(
        db=db,
        event=event,
        event_data=event_data,
    )


@router.delete("/{event_id}")
def delete_event(
    event_id: int,
    db: Session = Depends(get_db),
    current_club: Club = Depends(get_current_club),
):
    event = get_event(db, event_id)

    if event is None:
        raise HTTPException(
            status_code=404,
            detail="Event not found",
        )

    verify_owner(event, current_club.id)

    soft_delete_event(
        db=db,
        event=event,
    )

    return {
        "message": "Event deleted successfully."
    }