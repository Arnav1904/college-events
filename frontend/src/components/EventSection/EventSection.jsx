import { useState } from "react";

import EventCard from "../EventCard/EventCard";

import styles from "./EventSection.module.css";

function EventSection({
    title,
    events,
    collapsible = false,
    showActions = false,
    onEdit,
    onDelete,
})  {

    const [expanded, setExpanded] = useState(false);

    const shouldShowEvents =
        !collapsible || expanded;

    return (

        <section className={styles.section}>

            {
                collapsible ? (

                    <div
                        className={styles.header}
                        onClick={() => setExpanded(!expanded)}
                    >

                        <h2>

                            {expanded ? "▼" : "▶"} {title} ({events.length})

                        </h2>

                    </div>

                ) : (

                    <h2 className={styles.title}>

                        {title}

                    </h2>

                )
            }

            {
                shouldShowEvents && (

                    events.length === 0 ? (

                        <p className={styles.empty}>

                            No events.

                        </p>

                    ) : (

                        events.map((event) => (

                            <EventCard

    key={event.id}

    id={event.id}

    title={event.event_name}

    date={event.event_date}

    time={event.event_time}

    venue={event.venue}

>

    {
        showActions && (

            <>

                <button
                    onClick={(e) => {
                        e.stopPropagation();
                        onEdit(event.id);
                    }}
                >
                    Edit
                </button>

                <button
                    onClick={(e) => {
                        e.stopPropagation();
                        onDelete(event.id);
                    }}
                >
                    Delete
                </button>

            </>

        )

    }

</EventCard>

                        ))

                    )

                )
            }

        </section>

    );

}

export default EventSection;