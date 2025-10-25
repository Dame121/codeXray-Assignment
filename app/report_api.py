from flask import Flask, jsonify, render_template_string, request
import sqlite3

app = Flask(__name__)

DB_FILE = "observability.db"
API_TOKEN = "mysecuretoken123"  # simple token for /summary API


# ------------------ DB HELPERS ------------------
def get_db_connection():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn

def get_total_alerts():
    conn = get_db_connection()
    result = conn.execute("SELECT COUNT(*) as count FROM alerts").fetchone()
    conn.close()
    return result["count"]

def get_alert_breakdown():
    conn = get_db_connection()
    rows = conn.execute("SELECT metric_type, COUNT(*) as count FROM alerts GROUP BY metric_type").fetchall()
    conn.close()
    return {row["metric_type"]: row["count"] for row in rows}

def get_last_n_alerts(n=5):
    conn = get_db_connection()
    rows = conn.execute("SELECT timestamp FROM alerts ORDER BY timestamp DESC LIMIT ?", (n,)).fetchall()
    conn.close()
    return [row["timestamp"] for row in rows]

def get_avg_metrics():
    conn = get_db_connection()
    row = conn.execute("""
        SELECT AVG(cpu_usage) as avg_cpu, AVG(memory_usage) as avg_mem
        FROM (
            SELECT cpu_usage, memory_usage FROM metrics ORDER BY timestamp DESC LIMIT 10
        )
    """).fetchone()
    conn.close()
    return {"avg_cpu": row["avg_cpu"] or 0, "avg_mem": row["avg_mem"] or 0}


# ------------------ API ENDPOINT ------------------
@app.route("/summary", methods=["GET"])
def summary():
    token = request.headers.get("Authorization")
    if token != f"Bearer {API_TOKEN}":
        return jsonify({"error": "Unauthorized"}), 401

    n = int(request.args.get("n", 5))
    data = {
        "total_alerts": get_total_alerts(),
        "breakdown": get_alert_breakdown(),
        "last_alerts": get_last_n_alerts(n),
        "avg_metrics": get_avg_metrics()
    }
    return jsonify(data)


# ------------------ SIMPLE DASHBOARD ------------------
@app.route("/")
def dashboard():
    data = {
        "total_alerts": get_total_alerts(),
        "breakdown": get_alert_breakdown(),
        "last_alerts": get_last_n_alerts(5),
        "avg_metrics": get_avg_metrics()
    }

    return render_template_string(DASHBOARD_PAGE, data=data)


# ------------------ HTML TEMPLATE ------------------
DASHBOARD_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>System Monitor Dashboard</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body class="bg-light p-4">
    <div class="container">
        <h2 class="mb-4 text-center">📊 System Monitoring Dashboard</h2>

        <div class="row g-4">
            <div class="col-md-4">
                <div class="card p-3 shadow-sm text-center">
                    <h5>Total Alerts</h5>
                    <h2 class="text-danger">{{ data.total_alerts }}</h2>
                </div>
            </div>

            <div class="col-md-4">
                <div class="card p-3 shadow-sm text-center">
                    <h5>CPU Alerts</h5>
                    <h2 class="text-warning">{{ data.breakdown.get('CPU', 0) }}</h2>
                </div>
            </div>

            <div class="col-md-4">
                <div class="card p-3 shadow-sm text-center">
                    <h5>Memory Alerts</h5>
                    <h2 class="text-info">{{ data.breakdown.get('Memory', 0) }}</h2>
                </div>
            </div>
        </div>

        <div class="card mt-4 p-3 shadow-sm">
            <h5>Average (Last 10 Readings)</h5>
            <p>🧠 CPU: <b>{{ "%.2f"|format(data.avg_metrics.avg_cpu) }}%</b> |
               💾 Memory: <b>{{ "%.2f"|format(data.avg_metrics.avg_mem) }}%</b></p>
        </div>

        <div class="card mt-4 p-3 shadow-sm">
            <h5>Recent Alerts</h5>
            <ul class="list-group">
                {% for ts in data.last_alerts %}
                <li class="list-group-item">{{ ts }}</li>
                {% endfor %}
                {% if not data.last_alerts %}
                <li class="list-group-item text-muted">No alerts yet.</li>
                {% endif %}
            </ul>
        </div>

        <div class="text-center mt-4">
            <a href="/" class="btn btn-secondary">🔄 Refresh</a>
        </div>
    </div>
</body>
</html>
"""


# ------------------ RUN ------------------
if __name__ == "__main__":
    app.run(debug=True, port=5002)
