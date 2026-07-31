import { useState } from "react";
import { useNavigate } from "react-router-dom";

import Layout from "../../components/Layout/Layout";
import EventForm from "../../components/EventForm/EventForm";

import { createEvent } from "../../api/createEvent";

import styles from "./CreateEvent.module.css";

function CreateEvent() {

    const navigate = useNavigate();

    const [loading, setLoading] = useState(false);

    async function handleCreate(formData) {

        setLoading(true);

        try {

            await createEvent(formData);

            navigate("/dashboard");

        }

        catch {

            alert("Unable to create event.");

        }

        finally {

            setLoading(false);

        }

    }

    return (

        <Layout>

            <h1 className={styles.title}>

                Create Event

            </h1>

            <EventForm
                onSubmit={handleCreate}
                submitLabel="Create Event"
                loading={loading}
            />

        </Layout>

    );

}

export default CreateEvent;