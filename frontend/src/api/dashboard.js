import api from "./axios";

export async function getDashboardSummary() {

    const response = await api.get(
        "/dashboard/summary"
    );

    return response.data;

}

export async function getDashboardEvents() {

    const response = await api.get(
        "/dashboard/my-events"
    );

    return response.data;

}