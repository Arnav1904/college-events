from datetime import date, time, datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class EventCreate(BaseModel):
    event_name: str = Field(..., min_length=1, max_length=200)
    event_date: date

    event_time: time | None = None
    venue: str | None = Field(default=None, max_length=200)
    speaker: str | None = Field(default=None, max_length=200)
    prerequisites: str | None = None
    description: str | None = Field(default=None, max_length=250)

    registration_link: str | None = None
    payment_amount: Decimal | None = None


class EventUpdate(BaseModel):
    event_name: str | None = Field(default=None, min_length=1, max_length=200)
    event_date: date | None = None

    event_time: time | None = None
    venue: str | None = Field(default=None, max_length=200)
    speaker: str | None = Field(default=None, max_length=200)
    prerequisites: str | None = None
    description: str | None = Field(default=None, max_length=250)

    registration_link: str | None = None
    payment_amount: Decimal | None = None


class EventResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int

    event_name: str
    event_date: date
    event_time: time | None

    venue: str | None
    speaker: str | None
    prerequisites: str | None
    description: str | None

    registration_link: str | None
    payment_amount: Decimal | None

    club_id: int
    club_name: str
    created_at: datetime
    updated_at: datetime

class EventDiscoverResponse(BaseModel):
    today: list[EventResponse]
    upcoming: list[EventResponse]
    past: list[EventResponse]