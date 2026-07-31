import { useEffect, useState } from "react";
import { useParams } from "react-router-dom";

import Layout from "../../components/Layout/Layout";

import { getEventDetails } from "../../api/eventDetails";

import {
    formatDate,
    formatTime,
} from "../../utils/dateUtils";

import styles from "./EventDetails.module.css";

function EventDetails() {

    const { id } = useParams();

    const [event, setEvent] = useState(null);

    const [loading, setLoading] = useState(true);

    useEffect(() => {

        loadEvent();

    }, []);

    async function loadEvent() {

        try {

            const data = await getEventDetails(id);

            setEvent(data);

        }

        catch {

            alert("Unable to load event.");

        }

        finally {

            setLoading(false);

        }

    }

    if (loading) {

        return (

            <Layout>

                <h2>⏳ Loading...</h2>

            </Layout>

        );

    }

    return (

        <Layout>

            <div className={styles.container}>

                <h1>{event.event_name}</h1>

                <p>
                    <strong>Club:</strong> {event.club_name}
                </p>

                <p>
                    <strong>Date:</strong> {formatDate(event.event_date)}
                </p>

                <p>
                    <strong>Time:</strong>{" "}
                    {event.event_time
                        ? formatTime(event.event_time)
                        : "To Be Announced"}
                </p>

                <p>
                    <strong>Venue:</strong>{" "}
                    {event.venue || "To Be Announced"}
                </p>

                <p>
                    <strong>Speaker:</strong>{" "}
                    {event.speaker || "To Be Announced"}
                </p>

                <p>
                    <strong>Prerequisites:</strong>{" "}
                    {event.prerequisites || "No prerequisites"}
                </p>

                <p>
                    <strong>Description:</strong>
                </p>

                <p>
                    {event.description || "Description not available."}
                </p>

                <p>
                    <strong>Registration:</strong>
                </p>

                {
                    event.registration_link ? (

                        <a
                            href={event.registration_link}
                            target="_blank"
                            rel="noreferrer"
                        >

                            Register Here

                        </a>

                    ) : (

                        <p>Not Added Yet.</p>

                    )
                }

                <p>

                    <strong>Payment:</strong>{" "}

                    {
                        event.payment_amount
                            ? `₹${event.payment_amount}`
                            : "Free"
                    }

                </p>

            </div>

        </Layout>

    );

}

export default EventDetails;