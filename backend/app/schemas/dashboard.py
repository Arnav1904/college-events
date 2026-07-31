from datetime import date, time

from pydantic import BaseModel
from app.schemas.event import EventResponse

class NextEvent(BaseModel):
    id: int
    event_name: str
    event_date: date
    event_time: time | None
    venue: str | None


class DashboardSummary(BaseModel):
    club_name: str

    total_events: int

    upcoming_events: int
    today_events: int
    past_events: int

    next_event: NextEvent | None

class DashboardEvents(BaseModel):
    today: list[EventResponse]
    upcoming: list[EventResponse]
    past: list[EventResponse]

