import { useEffect, useState } from "react";

import styles from "./EventForm.module.css";

const defaultForm = {
    event_name: "",
    event_date: "",
    event_time: "",
    venue: "",
    speaker: "",
    prerequisites: "",
    description: "",
    registration_link: "",
    payment_amount: "",
};

function EventForm({
    initialData = defaultForm,
    onSubmit,
    submitLabel,
    loading = false,
}) {

    const [formData, setFormData] = useState(defaultForm);

    useEffect(() => {
        setFormData({
            ...defaultForm,
            ...initialData,
        });
    }, [initialData]);

    function handleChange(event) {

        setFormData({
            ...formData,
            [event.target.name]: event.target.value,
        });

    }

    function handleSubmit(event) {

        event.preventDefault();

        onSubmit(formData);

    }

    return (

        <form
            className={styles.form}
            onSubmit={handleSubmit}
        >

            <input
                name="event_name"
                placeholder="Event Name"
                value={formData.event_name}
                onChange={handleChange}
                required
            />

            <input
                type="date"
                name="event_date"
                value={formData.event_date}
                onChange={handleChange}
                required
            />

            <input
                type="time"
                name="event_time"
                value={formData.event_time}
                onChange={handleChange}
            />

            <input
                name="venue"
                placeholder="Venue"
                value={formData.venue}
                onChange={handleChange}
            />

            <input
                name="speaker"
                placeholder="Speaker"
                value={formData.speaker}
                onChange={handleChange}
            />

            <input
                name="prerequisites"
                placeholder="Prerequisites"
                value={formData.prerequisites}
                onChange={handleChange}
            />

            <textarea
                name="description"
                placeholder="Description"
                value={formData.description}
                onChange={handleChange}
            />

            <input
                type="url"
                name="registration_link"
                placeholder="Registration Link"
                value={formData.registration_link}
                onChange={handleChange}
            />

            <input
                type="number"
                step="0.01"
                name="payment_amount"
                placeholder="Payment Amount"
                value={formData.payment_amount}
                onChange={handleChange}
            />

            <button
                disabled={loading}
            >
                {loading ? "⏳ Saving..." : submitLabel}
            </button>

        </form>

    );

}

export default EventForm;