import { useEffect, useState } from "react";

import Layout from "../../components/Layout/Layout";

import {
    getDashboardSummary,
    getDashboardEvents,
} from "../../api/dashboard";

import DashboardCard from "../../components/DashboardCard/DashboardCard";

import styles from "./Dashboard.module.css";

import EventCard from "../../components/EventCard/EventCard";

import EventSection from "../../components/EventSection/EventSection";

import { useNavigate } from "react-router-dom";

import { deleteEvent } from "../../api/deleteEvent";

function Dashboard() {

    const navigate = useNavigate();

    const [summary, setSummary] = useState(null);

    const [events, setEvents] = useState(null);

    const [loading, setLoading] = useState(true);

    const [error, setError] = useState("");

    useEffect(() => {

        loadDashboard();

    }, []);

    async function loadDashboard() {

        try {

                    const summaryData =
            await getDashboardSummary();

        const eventsData =
            await getDashboardEvents();

        setSummary(summaryData);

        setEvents(eventsData);

        }

        catch {

            setError(
                "Unable to load dashboard."
            );

        }

        finally {

            setLoading(false);

        }

    }

    if (loading) {

        return (
            <Layout>

                <h2>
                    ⏳ Loading dashboard...
                </h2>

            </Layout>
        );

    }

    if (error) {

        return (
            <Layout>

                <h2>{error}</h2>

            </Layout>
        );

    }


    if (!events) {

    return null;

}

        return (

            <Layout>

                <h1 className={styles.title}>

                    Welcome,
                    {" "}
                    {summary.club_name}

                </h1>

                <div className={styles.grid}>

                    <DashboardCard
                        title="Total Events"
                        value={summary.total_events}
                    />

                    <DashboardCard
                        title="Upcoming"
                        value={summary.upcoming_events}
                    />

                    <DashboardCard
                        title="Today's"
                        value={summary.today_events}
                    />

                    <DashboardCard
                        title="Past"
                        value={summary.past_events}
                    />

                </div>

                <h2
                    style={{
                        marginTop: "50px",
                        marginBottom: "20px",
                    }}
                >
                    ⭐ Next Event
                </h2>

                {
                    summary.next_event ? (

                    <EventCard


                     id={summary.next_event.id}

                        featured

                        title={summary.next_event.event_name}

                        date={summary.next_event.event_date}

                        time={summary.next_event.event_time}

                        venue={summary.next_event.venue}

                    />

                    ) : (

                        <p>No upcoming events.</p>

                    )
                }

                    <EventSection
                            title="Today's Events"
                            events={events.today}
                            showActions
                            onEdit={handleEdit}
                            onDelete={handleDelete}
                        />

                    <EventSection
                            title="Upcoming Events"
                            events={events.upcoming}
                            showActions
                            onEdit={handleEdit}
                            onDelete={handleDelete}
                        />


                    <EventSection
                        title="Past Events"
                        events={events.past}
                        collapsible
                        />
                        
                </Layout>

            )
            
            function handleEdit(id) {

    navigate(`/edit-event/${id}`);

}

async function handleDelete(id) {

    const confirmed = window.confirm(
        "Are you sure you want to delete this event?"
    );

    if (!confirmed) {

        return;

    }

    try {

        await deleteEvent(id);

        loadDashboard();

    }

    catch {

        alert("Unable to delete event.");

    }

}
                            



}

export default Dashboard;