import api from "./axios";

export async function deleteEvent(id) {

    const response = await api.delete(
        `/events/${id}`
    );

    return response.data;

}