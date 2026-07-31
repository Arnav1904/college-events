from sqlalchemy.orm import Session

from app.core.security import create_access_token, verify_password
from app.models.club import Club


def authenticate_club(
    db: Session,
    club_code: str,
    password: str,
):
    """
    Authenticate a club using its club code and password.

    Returns a JWT access token if authentication succeeds,
    otherwise returns None.
    """
    club = (
        db.query(Club)
        .filter(Club.club_code == club_code)
        .first()
    )

    if not club:
        return None

    if not verify_password(
        password,
        club.password_hash,
    ):
        return None

    token = create_access_token(
        {
            "club_code": club.club_code,
            "club_id": club.id,
        }
    )

    return {
        "access_token": token,
        "token_type": "bearer",
        "club_name": club.display_name,
    }


def get_club_by_code(
    db: Session,
    club_code: str,
):
    """
    Retrieve a club by its unique club code.
    """
    return (
        db.query(Club)
        .filter(Club.club_code == club_code)
        .first()
    )