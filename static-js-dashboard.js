async function loadEvents() {
    try {
        const response = await fetch("/api/events");
        const events = await response.json();

        const tableBody = document.getElementById("eventsTable");

        if (!tableBody) return;

        tableBody.innerHTML = "";

        events.forEach(event => {
            const row = document.createElement("tr");

            row.innerHTML = `
                <td>${event.id}</td>
                <td>${event.event}</td>
                <td>
                    <span class="severity ${event.severity.toLowerCase()}">
                        ${event.severity}
                    </span>
                </td>
                <td>${event.source}</td>
                <td>${event.status}</td>
            `;

            tableBody.appendChild(row);
        });

    } catch (error) {
        console.error("Unable to load security events:", error);
    }
}

document.addEventListener("DOMContentLoaded", () => {
    loadEvents();
});
