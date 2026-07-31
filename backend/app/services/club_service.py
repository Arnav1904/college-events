from sqlalchemy.orm import Session

from app.models.club import Club
from app.core.security import hash_password


def create_club(
    db: Session,
    club_code: str,
    display_name: str,
    password: str,
):
    existing = (
        db.query(Club)
        .filter(Club.club_code == club_code)
        .first()
    )

    if existing:
        raise ValueError(
            f"Club '{club_code}' already exists."
        )

    club = Club(
        club_code=club_code,
        display_name=display_name,
        password_hash=hash_password(password),
    )

    db.add(club)
    db.commit()
    db.refresh(club)

    return club