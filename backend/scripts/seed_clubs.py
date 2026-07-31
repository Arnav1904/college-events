from app.core.database import SessionLocal
from app.services.club_service import create_club


def main():
    db = SessionLocal()

    try:
        create_club(
            db=db,
            club_code="ieee",
            display_name="IEEE Student Branch",
            password="ieee123",
        )

        print("IEEE club created successfully!")

    except ValueError as e:
        print(e)

    finally:
        db.close()


if __name__ == "__main__":
    main()