from flask import Flask, render_template, jsonify
from datetime import datetime
import os

app = Flask(__name__)

app.config["SECRET_KEY"] = os.environ.get(
    "SECRET_KEY", "change-this-before-deployment"
)

# Temporary security monitoring data
security_events = [
    {
        "id": 1,
        "event": "Failed login attempt",
        "ip": "192.168.1.105",
        "severity": "High",
        "status": "Investigating",
        "time": "10:45 AM"
    },
    {
        "id": 2,
        "event": "Suspicious IP activity",
        "ip": "203.0.113.45",
        "severity": "Critical",
        "status": "Open",
        "time": "10:32 AM"
    },
    {
        "id": 3,
        "event": "Successful administrator login",
        "ip": "192.168.1.10",
        "severity": "Low",
        "status": "Resolved",
        "time": "09:58 AM"
    },
    {
        "id": 4,
        "event": "Multiple failed login attempts",
        "ip": "198.51.100.22",
        "severity": "Critical",
        "status": "Open",
        "time": "09:40 AM"
    }
]


@app.route("/")
def home():
    return render_template(
        "index.html",
        events=security_events,
        total_events=len(security_events),
        critical_threats=sum(
            1 for event in security_events
            if event["severity"] == "Critical"
        ),
        open_incidents=sum(
            1 for event in security_events
            if event["status"] == "Open"
        )
    )


@app.route("/api/events")
def get_events():
    return jsonify(security_events)


@app.route("/health")
def health():
    return jsonify({
        "status": "online",
        "application": "CyberShield",
        "timestamp": datetime.now().isoformat()
    })


if __name__ == "__main__":
    app.run(debug=True)
