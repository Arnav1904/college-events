from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    Date,
    Time,
    Numeric,
    ForeignKey,
    DateTime,
    Boolean
)

from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.core.database import Base


class Event(Base):
    __tablename__ = "events"

    id = Column(Integer, primary_key=True, index=True)

    club_id = Column(
        Integer,
        ForeignKey("clubs.id"),
        nullable=False,
    )

    event_name = Column(
        String(200),
        nullable=False,
    )

    event_date = Column(
        Date,
        nullable=False,
    )

    event_time = Column(
        Time,
        nullable=True,
    )

    venue = Column(
        String(200),
        nullable=True,
    )

    speaker = Column(
        String(200),
        nullable=True,
    )

    prerequisites = Column(
        Text,
        nullable=True,
    )

    description = Column(
        String(250),
        nullable=True,
    )

    registration_link = Column(
        Text,
        nullable=True,
    )

    payment_amount = Column(
        Numeric(10, 2),
        nullable=True,
    )

    is_deleted = Column(
        Boolean,
        default=False,
        nullable=False,
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
    )

    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
    )

    club = relationship(
        "Club",
        backref="events",
    )

    @property
    def club_name(self):
        return self.club.display_name