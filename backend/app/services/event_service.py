from datetime import date, datetime
from fastapi import HTTPException
from sqlalchemy import or_
from sqlalchemy.orm import Session

from app.models.club import Club
from app.models.event import Event
from app.schemas.event import EventCreate, EventUpdate, EventDiscoverResponse
from app.services.event_utils import group_events

"""
Create a new event for the authenticated club.
"""
def create_event(
    db: Session,
    event_data: EventCreate,
    club_id: int,
):
    event = Event(
        club_id=club_id,
        event_name=event_data.event_name,
        event_date=event_data.event_date,
        event_time=event_data.event_time,
        venue=event_data.venue,
        speaker=event_data.speaker,
        prerequisites=event_data.prerequisites,
        description=event_data.description,
        registration_link=event_data.registration_link,
        payment_amount=event_data.payment_amount,
    )

    db.add(event)
    db.commit()
    db.refresh(event)

    return event

"""
Retrieve all active events with optional search by
event name or club name.
"""
def get_all_events(
    db: Session,
    search: str | None = None,
):
    query = (
        db.query(Event)
        .join(Club)
        .filter(Event.is_deleted.is_(False))
    )

    if search:
        query = query.filter(
            or_(
                Event.event_name.ilike(f"%{search}%"),
                Club.display_name.ilike(f"%{search}%"),
            )
        )

    return (
        query
        .order_by(Event.event_date.desc())
        .all()
    )

"""
Retrieve a single active event by its ID.
"""
def get_event(db: Session, event_id: int):
    return (
        db.query(Event)
        .filter(
            Event.id == event_id,
            Event.is_deleted.is_(False),
        )
        .first()
    )

"""
Update an existing event.

Past events cannot be modified.
"""
def update_event(
    db: Session,
    event: Event,
    event_data: EventUpdate,
):
    today = date.today()
    if event.event_date < today:
        raise HTTPException(
            status_code=403,
            detail="Past events cannot be edited.",
        )

    update_data = event_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(event, key, value)

    db.commit()
    db.refresh(event)

    return event

"""
Soft delete an event by marking it as deleted.
"""
def soft_delete_event(
    db: Session,
    event: Event,
):
    event.is_deleted = True

    db.commit()

"""
Ensure that only the owning club can modify an event.
"""
def verify_owner(
    event: Event,
    club_id: int,
):
    if event.club_id != club_id:
        raise HTTPException(
            status_code=403,
            detail="You can only modify your own events.",
        )
"""
Return all active events grouped into
today, upcoming, and past categories.

Supports optional search by event name
or club name.
"""
def get_discover_events(
    db: Session,
    search: str | None = None,
):


    query = (
        db.query(Event)
        .join(Club)
        .filter(Event.is_deleted.is_(False))
    )

    if search:
        query = query.filter(
            or_(
                Event.event_name.ilike(f"%{search}%"),
                Club.display_name.ilike(f"%{search}%"),
            )
        )

    events = query.all()

    today_events, upcoming_events, past_events = group_events(events)

    return EventDiscoverResponse(
        today=today_events,
        upcoming=upcoming_events,
        past=past_events,
)