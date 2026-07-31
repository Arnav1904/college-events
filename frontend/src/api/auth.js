import api from "./axios";

export async function login(clubCode, password) {
    const formData = new URLSearchParams();

    formData.append("username", clubCode);
    formData.append("password", password);

    const response = await api.post(
        "/auth/login",
        formData,
        {
            headers: {
                "Content-Type": "application/x-www-form-urlencoded",
            },
        }
    );

    return response.data;
}