import { useEffect, useState } from "react";
import { useNavigate, useParams } from "react-router-dom";

import Layout from "../../components/Layout/Layout";
import EventForm from "../../components/EventForm/EventForm";

import {
    getEvent,
    updateEvent,
} from "../../api/editEvent";

import styles from "./EditEvent.module.css";

function EditEvent() {

    const { id } = useParams();

    const navigate = useNavigate();

    const [eventData, setEventData] = useState(null);

    const [loading, setLoading] = useState(true);

    useEffect(() => {

        loadEvent();

    }, []);

    async function loadEvent() {

        try {

            const data = await getEvent(id);

            setEventData(data);

        }

        catch {

            alert("Unable to load event.");

        }

        finally {

            setLoading(false);

        }

    }

    async function handleUpdate(formData) {

        setLoading(true);

        try {

            await updateEvent(
                id,
                formData,
            );

            navigate("/dashboard");

        }

        catch {

            alert("Unable to update event.");

        }

        finally {

            setLoading(false);

        }

    }

    if (loading && !eventData) {

        return (

            <Layout>

                <h2>

                    ⏳ Loading...

                </h2>

            </Layout>

        );

    }

    return (

        <Layout>

            <h1 className={styles.title}>

                Edit Event

            </h1>

            <EventForm

                initialData={eventData}

                onSubmit={handleUpdate}

                submitLabel="Save Changes"

                loading={loading}

            />

        </Layout>

    );

}

export default EditEvent;