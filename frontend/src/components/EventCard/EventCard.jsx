import { useNavigate } from "react-router-dom";

import styles from "./EventCard.module.css";

import {
    formatDate,
    formatTime,
} from "../../utils/dateUtils";

function EventCard({
    id,
    title,
    date,
    time,
    venue,
    featured = false,
    children,
}) {

    const navigate = useNavigate();

    return (

        
    <div
    className={
        featured
            ? `${styles.card} ${styles.featured}`
            : styles.card
    
    } onClick={() => navigate(`/events/${id}`)}
>


            <h2>{title}</h2>

            <p>
                📅 {formatDate(date)}            </p>

            <p>
                🕒 {formatTime(time)}
            </p>

           <p>
    📍 {venue || "Venue TBA"}
</p>

{
    children && (

        <div className={styles.actions}>

            {children}

        </div>

    )
}

</div>

    );

}

export default EventCard;