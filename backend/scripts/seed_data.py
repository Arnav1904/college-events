from datetime import date, time, timedelta

from app.core.database import SessionLocal
from app.core.security import hash_password
from app.models.club import Club
from app.models.event import Event


db = SessionLocal()

clubs = [
    ("ieee", "IEEE Student Branch"),
    ("acm", "ACM Student Chapter"),
    ("gdsc", "Google Developer Student Club"),
    ("csi", "Computer Society of India"),
    ("nss", "National Service Scheme"),
]

club_map = {}

for club_code, display_name in clubs:

    club = (
        db.query(Club)
        .filter(Club.club_code == club_code)
        .first()
    )

    if club is None:

        club = Club(
            club_code=club_code,
            display_name=display_name,
            password_hash=hash_password("club123"),
        )

        db.add(club)
        db.commit()
        db.refresh(club)

    club_map[club_code] = club

    today = date.today()

events = [
    # IEEE Student Branch
    {
        "club": "ieee",
        "event_name": "Python Workshop",
        "days": -30,
        "time": time(10, 0),
        "venue": "Seminar Hall",
        "speaker": "Club Head",
        "prerequisites": "Basic Python Knowledge",
        "description": "Introduction to Python programming.",
        "registration_link": "Not updated yet",
        "payment_amount": 0,
    },
    {
        "club": "ieee",
        "event_name": "AI Basics",
        "days": 0,
        "time": time(11, 0),
        "venue": "Auditorium",
        "speaker": "Dr. Sharma",
        "prerequisites": "None",
        "description": "Introduction to Artificial Intelligence.",
        "registration_link": "https://example.com/register",
        "payment_amount": 100,
    },
    {
        "club": "ieee",
        "event_name": "Embedded Systems Seminar",
        "days": 14,
        "time": time(14, 0),
        "venue": "Lab 1",
        "speaker": "Vice Club Head",
        "prerequisites": "Basic Electronics",
        "description": "Overview of embedded systems.",
        "registration_link": "https://example.com/register",
        "payment_amount": 0,
    },

    # Code Club
    {
        "club": "acm",
        "event_name": "Competitive Coding Contest",
        "days": -15,
        "time": time(9, 30),
        "venue": "Computer Lab",
        "speaker": "Club Head",
        "prerequisites": "Basic C++",
        "description": "Practice competitive programming.",
        "registration_link": "Not updated yet",
        "payment_amount": 50,
    },
    {
        "club": "acm",
        "event_name": "Git Workshop",
        "days": 3,
        "time": time(15, 0),
        "venue": "Lab 2",
        "speaker": "Mr. Kumar",
        "prerequisites": "Laptop Required",
        "description": "Learn Git and GitHub.",
        "registration_link": "https://example.com/register",
        "payment_amount": 0,
    },
    {
        "club": "acm",
        "event_name": "Problem Solving Session",
        "days": 25,
        "time": time(16, 0),
        "venue": "Not updated yet",
        "speaker": "Not updated yet",
        "prerequisites": "None",
        "description": "Not updated yet.",
        "registration_link": "Not updated yet",
        "payment_amount": 0,
    },

    # Development Club
    {
        "club": "gdsc",
        "event_name": "Web Development Workshop",
        "days": -7,
        "time": time(11, 0),
        "venue": "Lab 1",
        "speaker": "Ms. Rao",
        "prerequisites": "HTML Basics",
        "description": "Introduction to web development.",
        "registration_link": "https://example.com/register",
        "payment_amount": 100,
    },
    {
        "club": "gdsc",
        "event_name": "Mobile App Bootcamp",
        "days": 0,
        "time": time(13, 0),
        "venue": "Seminar Hall",
        "speaker": "Club Head",
        "prerequisites": "Laptop Required",
        "description": "Build your first mobile app.",
        "registration_link": "https://example.com/register",
        "payment_amount": 200,
    },
    {
        "club": "gdsc",
        "event_name": "UI Design Session",
        "days": 8,
        "time": time(10, 30),
        "venue": "Conference Room",
        "speaker": "Vice Club Head",
        "prerequisites": "None",
        "description": "Learn UI design fundamentals.",
        "registration_link": "Not updated yet",
        "payment_amount": 0,
    },

    # Electronics Club
    {
        "club": "csi",
        "event_name": "PCB Design Workshop",
        "days": -20,
        "time": time(14, 0),
        "venue": "Electronics Lab",
        "speaker": "Prof. Mehta",
        "prerequisites": "Basic Electronics",
        "description": "PCB design fundamentals.",
        "registration_link": "https://example.com/register",
        "payment_amount": 150,
    },
    {
        "club": "csi",
        "event_name": "Robotics Demonstration",
        "days": 5,
        "time": time(12, 0),
        "venue": "Auditorium",
        "speaker": "Club Head",
        "prerequisites": "None",
        "description": "Live robotics demonstration.",
        "registration_link": "Not updated yet",
        "payment_amount": 0,
    },
    {
        "club": "csi",
        "event_name": "Circuit Design Basics",
        "days": 30,
        "time": time(15, 30),
        "venue": "Lab 2",
        "speaker": "Not updated yet",
        "prerequisites": "Not updated yet",
        "description": "Not updated yet.",
        "registration_link": "Not updated yet",
        "payment_amount": 50,
    },

    # Social Service Club
    {
        "club": "nss",
        "event_name": "Blood Donation Camp",
        "days": 0,
        "time": time(9, 0),
        "venue": "Open Ground",
        "speaker": "Vice Club Head",
        "prerequisites": "Bring Student ID",
        "description": "Blood donation drive.",
        "registration_link": "https://example.com/register",
        "payment_amount": 0,
    },
    {
        "club": "nss",
        "event_name": "Tree Plantation Drive",
        "days": 10,
        "time": time(8, 0),
        "venue": "College Campus",
        "speaker": "Club Head",
        "prerequisites": "None",
        "description": "Tree plantation activity.",
        "registration_link": "https://example.com/register",
        "payment_amount": 0,
    },
    {
        "club": "nss",
        "event_name": "Community Clean-up",
        "days": 20,
        "time": time(7, 30),
        "venue": "City Park",
        "speaker": "Not updated yet",
        "prerequisites": "Not updated yet",
        "description": "Not updated yet.",
        "registration_link": "Not updated yet",
        "payment_amount": 0,
    },
]

events_created = 0
events_skipped = 0

for item in events:

    existing = (
        db.query(Event)
        .filter(
            Event.club_id == club_map[item["club"]].id,
            Event.event_name == item["event_name"],
        )
        .first()
    )

    if existing:
        events_skipped += 1
        continue

    event = Event(
        club_id=club_map[item["club"]].id,
        event_name=item["event_name"],
        event_date=today + timedelta(days=item["days"]),
        event_time=item["time"],
        venue=item["venue"],
        speaker=item["speaker"],
        prerequisites=item["prerequisites"],
        description=item["description"],
        registration_link=item["registration_link"],
        payment_amount=item["payment_amount"],
        is_deleted=False,
    )

    db.add(event)
    events_created += 1

db.commit()

deleted_event = (
    db.query(Event)
    .filter(Event.event_name == "Old Deleted Workshop")
    .first()
)

if deleted_event is None:

    deleted_event = Event(
        club_id=club_map["ieee"].id,
        event_name="Old Deleted Workshop",
        event_date=today - timedelta(days=60),
        event_time=time(10, 0),
        venue="Seminar Hall",
        speaker="Club Head",
        prerequisites="None",
        description="Used to demonstrate soft delete.",
        registration_link="Not updated yet",
        payment_amount=0,
        is_deleted=True,
    )

    db.add(deleted_event)
    db.commit()

    print("=" * 50)
print("Seeding Complete")
print("=" * 50)

print(f"Clubs available : {len(club_map)}")
print(f"Events created  : {events_created}")
print(f"Events skipped  : {events_skipped}")

print("=" * 50)