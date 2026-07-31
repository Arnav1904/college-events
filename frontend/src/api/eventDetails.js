import api from "./axios";

export async function getEventDetails(id) {

    const response = await api.get(
        `/events/${id}`
    );

    return response.data;

}