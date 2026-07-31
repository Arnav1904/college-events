import { useEffect, useState } from "react";

import Layout from "../../components/Layout/Layout";
import EventSection from "../../components/EventSection/EventSection";

import { getDiscoverEvents } from "../../api/events";

import SearchBar from "../../components/SearchBar/SearchBar";

import useDebounce from "../../hooks/useDebounce";

import styles from "./Discover.module.css";

function Discover() {

    const [events, setEvents] = useState(null);

    const [search, setSearch] = useState("");

    const debouncedSearch = useDebounce(search, 400);

    const [loading, setLoading] = useState(true);

    const [error, setError] = useState("");

    useEffect(() => {

    loadEvents(debouncedSearch);

}, [debouncedSearch]);

    async function loadEvents(searchTerm = "") {

    try {

        const data =
            await getDiscoverEvents(searchTerm);

        setEvents(data);

    }

    catch {

        setError(
            "Unable to load events."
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

                    ⏳ Loading Events...

                </h2>

            </Layout>

        );

    }

    if (error) {

        return (

            <Layout>

                <h2>

                    {error}

                </h2>

            </Layout>

        );

    }
    const hasResults =
        events.today.length > 0 ||
        events.upcoming.length > 0 ||
        events.past.length > 0;
    return (

        <Layout>

            <h1>

                Discover Events

            </h1>

            <SearchBar

    value={search}

    onChange={setSearch}

/>

            {
    !hasResults ? (

        <div className={styles.noResults}>

            <h2>

                No events found

            </h2>

            {
                search && (

                    <p>

                        No events found for "<strong>{search}</strong>"

                    </p>

                )
            }

            <p>

                Try searching with a different keyword.

            </p>

        </div>

    ) : (

        <>

            <EventSection
                title="Today's Events"
                events={events.today}
            />

            <EventSection
                title="Upcoming Events"
                events={events.upcoming}
            />

            <EventSection
                title="Past Events"
                events={events.past}
                collapsible
            />

        </>

    )
}

        </Layout>

    );

}

export default Discover;
