document.addEventListener("DOMContentLoaded", () => {

    console.log("CyberShield Dashboard initialized.");

    // Load security events from Flask API
    async function loadSecurityEvents() {
        try {
            const response = await fetch("/api/events");

            if (!response.ok) {
                throw new Error("Unable to retrieve security events.");
            }

            const events = await response.json();

            console.log("Security events loaded:", events);

        } catch (error) {
            console.error("Dashboard error:", error);
        }
    }

    loadSecurityEvents();

    // Update dashboard connection status
    async function checkSystemHealth() {
        try {
            const response = await fetch("/health");
            const health = await response.json();

            console.log("System health:", health.status);

        } catch (error) {
            console.error("System health check failed:", error);
        }
    }

    checkSystemHealth();

});
