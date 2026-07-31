export function formatDate(dateString) {

    if (!dateString) {
        return "Date TBA";
    }

    const date = new Date(dateString);

    return date.toLocaleDateString("en-IN", {
        day: "numeric",
        month: "short",
        year: "numeric",
    });

}


export function formatTime(timeString) {

    if (!timeString) {
        return "Time TBA";
    }

    const [hours, minutes] = timeString.split(":");

    const date = new Date();

    date.setHours(Number(hours));
    date.setMinutes(Number(minutes));

    return date.toLocaleTimeString("en-IN", {
        hour: "numeric",
        minute: "2-digit",
        hour12: true,
    });

}