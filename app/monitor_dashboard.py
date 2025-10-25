from flask import Flask, render_template_string
import sqlite3

app = Flask(__name__)
DB_FILE = "observability.db"

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>System Observability Dashboard</title>
    <meta http-equiv="refresh" content="5"> <!-- Auto refresh every 5s -->
    <style>
        body { font-family: Arial; background: #f4f6f9; text-align: center; }
        h1 { color: #333; margin-top: 20px; }
        table { margin: 20px auto; border-collapse: collapse; width: 80%; background: white; box-shadow: 0 0 8px rgba(0,0,0,0.1); }
        th, td { padding: 10px; border: 1px solid #ddd; }
        th { background-color: #007bff; color: white; }
        tr:nth-child(even) { background-color: #f2f2f2; }
        .alert { color: red; font-weight: bold; }
    </style>
</head>
<body>
    <h1>🖥️ System Observability Dashboard</h1>
    <h3>Last 10 Metrics</h3>
    <table>
        <tr><th>Timestamp</th><th>CPU (%)</th><th>Memory (%)</th></tr>
        {% for row in metrics %}
        <tr>
            <td>{{ row[1] }}</td>
            <td>{{ row[2] }}</td>
            <td>{{ row[3] }}</td>
        </tr>
        {% endfor %}
    </table>

    <h3>Recent Alerts</h3>
    <table>
        <tr><th>Timestamp</th><th>Type</th><th>Value</th><th>Threshold</th><th>Message</th></tr>
        {% for alert in alerts %}
        <tr class="alert">
            <td>{{ alert[1] }}</td>
            <td>{{ alert[2] }}</td>
            <td>{{ alert[3] }}</td>
            <td>{{ alert[4] }}</td>
            <td>{{ alert[5] }}</td>
        </tr>
        {% endfor %}
    </table>
</body>
</html>
"""

def fetch_data():
    """Fetch recent metrics and alerts from the database."""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM metrics ORDER BY id DESC LIMIT 10")
    metrics = cursor.fetchall()

    cursor.execute("SELECT * FROM alerts ORDER BY id DESC LIMIT 10")
    alerts = cursor.fetchall()

    conn.close()
    return metrics, alerts

@app.route("/")
def dashboard():
    metrics, alerts = fetch_data()
    return render_template_string(HTML_TEMPLATE, metrics=metrics, alerts=alerts)

if __name__ == "__main__":
    app.run(debug=True, port=5002)
