from flask import Flask, render_template, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__, template_folder=".")

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///cybershield.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


class SecurityEvent(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    event = db.Column(db.String(150), nullable=False)
    severity = db.Column(db.String(30), nullable=False)
    source = db.Column(db.String(50), nullable=False)
    status = db.Column(db.String(50), nullable=False)


def initialize_database():
    db.create_all()

    if SecurityEvent.query.count() == 0:
        sample_events = [
            SecurityEvent(
                event="Failed Login Attempt",
                severity="High",
                source="192.168.1.10",
                status="Investigating"
            ),
            SecurityEvent(
                event="Suspicious Network Traffic",
                severity="Medium",
                source="192.168.1.15",
                status="Monitoring"
            ),
            SecurityEvent(
                event="Successful Admin Login",
                severity="Low",
                source="192.168.1.20",
                status="Resolved"
            ),
            SecurityEvent(
                event="Malware Detection",
                severity="Critical",
                source="192.168.1.25",
                status="Investigating"
            )
        ]

        db.session.add_all(sample_events)
        db.session.commit()


@app.route("/")
def home():
    events = SecurityEvent.query.all()

    return render_template(
        "templates-index.html",
        total_events=len(events),
        critical_events=sum(
            1 for e in events if e.severity == "Critical"
        ),
        high_events=sum(
            1 for e in events if e.severity == "High"
        ),
        resolved_events=sum(
            1 for e in events if e.status == "Resolved"
        )
    )

@app.route("/static-css-style.css")
def stylesheet():
    from flask import send_from_directory
    return send_from_directory(app.root_path, "static-css-style.css")


@app.route("/static-js-dashboard.js")
def javascript():
    from flask import send_from_directory
    return send_from_directory(app.root_path, "static-js-dashboard.js")


@app.route("/api/events")
def get_events():
    events = SecurityEvent.query.all()

    return jsonify([
        {
            "id": e.id,
            "event": e.event,
            "severity": e.severity,
            "source": e.source,
            "status": e.status
        }
        for e in events
    ])


@app.route("/health")
def health():
    return jsonify({"status": "CyberShield is running"})


if __name__ == "__main__":
    with app.app_context():
        initialize_database()

    app.run(debug=True)
