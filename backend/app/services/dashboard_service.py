from sqlalchemy.orm import Session

from app.models.club import Club
from app.models.event import Event

from app.schemas.dashboard import (
    DashboardEvents,
    DashboardSummary,
    NextEvent,
)
from app.services.event_utils import group_events
"""
Generate the dashboard summary for the authenticated club.

Includes event statistics and the next upcoming event.
"""
def get_dashboard_summary(
    db: Session,
    club: Club,
):

    events = (
        db.query(Event)
        .filter(
            Event.club_id == club.id,
            Event.is_deleted.is_(False),
        )
        .all()
    )

    total_events = len(events)

    today_events, upcoming_events, past_events = group_events(events)

    next_event = None

    if upcoming_events:

        upcoming_events.sort(
            key=lambda e: (
                e.event_date,
                e.event_time,
            )
        )

        first = upcoming_events[0]

        next_event = NextEvent(
            id=first.id,
            event_name=first.event_name,
            event_date=first.event_date,
            event_time=first.event_time,
            venue=first.venue,
        )

    return DashboardSummary(
        club_name=club.display_name,

        total_events=total_events,

        upcoming_events=len(upcoming_events),
        today_events=len(today_events),
        past_events=len(past_events),

        next_event=next_event,
    )

"""
Retrieve the authenticated club's events grouped into
today, upcoming, and past categories.
"""
def get_dashboard_events(
    db: Session,
    club: Club,
):
    events = (
        db.query(Event)
        .filter(
            Event.club_id == club.id,
            Event.is_deleted.is_(False),
        )
        .all()
    )

    today_events, upcoming_events, past_events = group_events(events)

    return DashboardEvents(
        today=today_events,
        upcoming=upcoming_events,
        past=past_events,
    )