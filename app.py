from flask import Flask, render_template, jsonify, send_from_directory

app = Flask(__name__, template_folder=".")

security_events = [
    {
        "id": 1,
        "event": "Failed Login Attempt",
        "severity": "High",
        "source": "192.168.1.10",
        "status": "Investigating"
    },
    {
        "id": 2,
        "event": "Suspicious Network Traffic",
        "severity": "Medium",
        "source": "192.168.1.15",
        "status": "Monitoring"
    },
    {
        "id": 3,
        "event": "Successful Admin Login",
        "severity": "Low",
        "source": "192.168.1.20",
        "status": "Resolved"
    },
    {
        "id": 4,
        "event": "Malware Detection",
        "severity": "Critical",
        "source": "192.168.1.25",
        "status": "Investigating"
    }
]


@app.route("/")
def home():
    return render_template(
        "templates-index.html",
        total_events=len(security_events),
        critical_events=sum(
            1 for event in security_events
            if event["severity"] == "Critical"
        ),
        high_events=sum(
            1 for event in security_events
            if event["severity"] == "High"
        ),
        resolved_events=sum(
            1 for event in security_events
            if event["status"] == "Resolved"
        )
    )


@app.route("/static-css-style.css")
def stylesheet():
    return send_from_directory(app.root_path, "static-css-style.css")


@app.route("/static-js-dashboard.js")
def javascript():
    return send_from_directory(app.root_path, "static-js-dashboard.js")


@app.route("/api/events")
def get_events():
    return jsonify(security_events)


@app.route("/health")
def health():
    return jsonify({"status": "CyberShield is running"})


if __name__ == "__main__":
    app.run(debug=True)
