import api from "./axios";

export async function createEvent(eventData) {

    const response = await api.post(
        "/events",
        eventData
    );

    return response.data;

}