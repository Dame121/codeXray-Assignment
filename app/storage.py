import sqlite3
import datetime

DB_FILE = "observability.db"

def get_db_connection():
    """Helper function to get a DB connection."""
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initializes the database and creates all tables if they don't exist."""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Table to store metric readings
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS metrics (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp DATETIME NOT NULL,
            cpu_usage REAL NOT NULL,
            memory_usage REAL NOT NULL
        )
    ''')
    
    # Table to store alerts
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS alerts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp DATETIME NOT NULL,
            metric_type TEXT NOT NULL,
            metric_value REAL NOT NULL,
            threshold REAL NOT NULL,
            message TEXT NOT NULL
        )
    ''')
    
    # Table to store configurable thresholds
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS thresholds (
               id INTEGER PRIMARY KEY,
               cpu_threshold REAL DEFAULT 80.0,
               mem_threshold REAL DEFAULT 75.0
           )
    ''')
    
    # Ensure the default threshold row exists
    cursor.execute("INSERT OR IGNORE INTO thresholds (id, cpu_threshold, mem_threshold) VALUES (1, 80.0, 75.0)")
    
    conn.commit()
    conn.close()
    print("Database initialized.")

def store_metrics(cpu, memory):
    """Stores a new metric reading in the database."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO metrics (timestamp, cpu_usage, memory_usage) VALUES (?, ?, ?)",
        (datetime.datetime.now(), cpu, memory)
    )
    conn.commit()
    conn.close()

def store_alert(metric_type, value, threshold, message):
    """Stores a new alert in the database."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO alerts (timestamp, metric_type, metric_value, threshold, message) VALUES (?, ?, ?, ?, ?)",
        (datetime.datetime.now(), metric_type, value, threshold, message)
    )
    conn.commit()
    conn.close()

# --- Functions for the Dashboard API ---

def get_metrics(limit=20):
    """Fetches the last N metrics for the dashboard chart."""
    conn = get_db_connection()
    rows = conn.execute(
        "SELECT timestamp, cpu_usage, memory_usage FROM metrics ORDER BY timestamp DESC LIMIT ?", (limit,)
    ).fetchall()
    conn.close()
    # Reverse for chronological order for the chart
    return list(reversed([dict(row) for row in rows]))

def get_alerts(limit=10):
    """Fetches the last N alerts for the dashboard table."""
    conn = get_db_connection()
    rows = conn.execute(
        "SELECT timestamp, metric_type, message FROM alerts ORDER BY timestamp DESC LIMIT ?", (limit,)
    ).fetchall()
    conn.close()
    return [dict(row) for row in rows]

def get_thresholds():
    """Fetches the current thresholds from the database."""
    conn = get_db_connection()
    row = conn.execute("SELECT cpu_threshold, mem_threshold FROM thresholds WHERE id=1").fetchone()
    conn.close()
    if row:
        return dict(row)
    return {"cpu_threshold": 80.0, "mem_threshold": 75.0} # Fallback

def update_thresholds(cpu, mem):
    """Updates the thresholds in the database."""
    conn = get_db_connection()
    conn.execute("UPDATE thresholds SET cpu_threshold=?, mem_threshold=? WHERE id=1", (cpu, mem))
    conn.commit()
    conn.close()