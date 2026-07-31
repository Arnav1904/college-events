import api from "./axios";

export async function getEvent(id) {

    const response = await api.get(
        `/events/${id}`
    );

    return response.data;

}

export async function updateEvent(
    id,
    eventData,
) {

    const response = await api.put(
        `/events/${id}`,
        eventData,
    );

    return response.data;

}