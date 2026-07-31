from datetime import date, datetime


def group_events(events):
    today = date.today()

    today_events = []
    upcoming_events = []
    past_events = []

    for event in events:

        if event.event_date == today:
            today_events.append(event)

        elif event.event_date > today:
            upcoming_events.append(event)

        else:
            past_events.append(event)

    today_events.sort(
        key=lambda e: (
            e.event_time or datetime.min.time(),
        )
    )

    upcoming_events.sort(
        key=lambda e: (
            e.event_date,
            e.event_time or datetime.min.time(),
        )
    )

    past_events.sort(
        key=lambda e: (
            e.event_date,
            e.event_time or datetime.min.time(),
        ),
        reverse=True,
    )

    return (
        today_events,
        upcoming_events,
        past_events,
    )