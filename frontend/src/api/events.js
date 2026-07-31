import api from "./axios";

export async function getDiscoverEvents(search = "") {

    const response = await api.get(
        "/events/discover",
        {
            params: {
                search,
            },
        }
    );

    return response.data;

}