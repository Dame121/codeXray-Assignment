### Updated `README.md` (with Image Links)

Here is the updated `README.md` file. I've replaced the placeholder \`\` with the correct Markdown link. You just need to add your images to the `screenshots` folder.

# System Observability Platform

This project is a comprehensive system observability platform built in Python. It includes real-time monitoring of system metrics, persistent storage, a dynamic web dashboard, a log analyzer, and secure APIs for authentication and reporting.

## 📊 Features

  * **Real-time Metrics:** A standalone script collects and stores CPU and Memory usage in real-time.
  * **Interactive Dashboard:** A dynamic Flask-powered web dashboard visualizes live metrics using Chart.js, lists recent alerts, and allows for real-time updates to alerting thresholds. (See screenshot below\!)
  * **Dynamic Alerting:** Configure CPU and memory alert thresholds directly from the UI. The monitoring script automatically fetches these thresholds to trigger and store alerts in the database.
  * **Persistent Storage:** Uses **SQLite** (`observability.db`) to store all historical metrics, alerts, and configuration settings.
  * **Secure Auth API:** A separate Flask API provides endpoints for user registration (`/register`) and login (`/login`), using **bcrypt** for secure password hashing and session token management.
  * **Token-Secured Reporting API:** A third API provides a secured `/summary` endpoint, requiring a Bearer token, for aggregated system statistics.
  * **Log Analyzer Utility:** A standalone script to parse log files (like `sample.log`), count log levels (INFO, WARN, ERROR), and report the most frequent errors.

## 🏗️ Project Architecture

This project is built as a set of microservices and components that work together:

1.  **`monitoring.py` (The Collector):** This is the core data collection service. It runs in a continuous loop, checking system metrics via `psutil`, fetching the current thresholds from `storage.py`, and storing both metrics and any generated alerts in the SQLite database.
2.  **`storage.py` (The Database Layer):** This module acts as the single source of truth for data. It manages the SQLite database connection and provides all helper functions for creating tables (`init_db`) and performing CRUD operations on `metrics`, `alerts`, and `thresholds`.
3.  **`dashboard_app.py` (The Main Dashboard):** This Flask server (runs on port `5003`) serves the main interactive frontend (`static/index.html`) and provides the primary REST APIs that the dashboard consumes:
      * `GET /api/metrics`: Fetches recent metrics for the chart.
      * `GET /api/alerts`: Fetches recent alerts for the table.
      * `GET / POST /api/thresholds`: Gets or updates the alert thresholds.
4.  **`api.py` (The Auth Service):** This separate Flask server (runs on port `5001`) handles all user management, importing its logic from `security.py`.
5.  **`report_api.py` (The Reporting Service):** This third Flask server (runs on port `5002`) provides a simple, token-protected API endpoint (`/summary`) for high-level data aggregation.

## 🚀 Setup and Installation

### 1\. Prerequisites

Ensure you have Python 3 and `pip` installed.

### 2\. Installation

1.  Clone this repository:

    ```sh
    git clone <your-repository-url>
    cd app
    ```

2.  Install the required Python packages:

    ```sh
    pip install Flask psutil bcrypt
    ```

3.  (Optional) The database `observability.db` is already included. To create a new, empty database, simply delete the existing file. The monitoring script or dashboard app will automatically create a new one on launch by calling `storage.init_db()`.

## 🏃 How to Run

This system requires running multiple components simultaneously in separate terminal windows.

### 1\. Start the Monitoring Collector

This script will begin collecting and storing data in the database.

```sh
python monitoring.py
```

### 2\. Start the Main Dashboard Server

This serves the interactive web dashboard.

```sh
python dashboard_app.py
```

**Access the dashboard in your browser at: [http://localhost:5003](http://localhost:5003)**

### 3\. (Optional) Start the Other API Servers

To use the authentication and reporting endpoints, run their respective servers:

```sh
# In a new terminal, for the Auth API
python api.py

# In another terminal, for the Reporting API
python report_api.py
```

## 📸 Screenshots & Outputs

### Main Dashboard (`localhost:5003`)

Here is the main dashboard UI in action, showing the live metrics chart, recent alerts, and threshold configuration.

****

*(Note: Make sure you have an image named `dashboard.png` inside a `screenshots` folder for this to appear.)*

### Monitoring Script (Terminal Output)

When `monitoring.py` is running, you will see a continuous stream of metrics being collected. If a metric breaches a threshold, an alert message will also be printed.

```
Initializing database...
Database initialized.
Monitoring started...
📊 CPU: 12.5% | Memory: 45.2% | Thresholds (CPU: 80.0%, Mem: 75.0%)
📊 CPU: 10.1% | Memory: 45.3% | Thresholds (CPU: 80.0%, Mem: 75.0%)
⚠️ High CPU: 85.30% (Threshold 80.0%)
📊 CPU: 85.3% | Memory: 45.8% | Thresholds (CPU: 80.0%, Mem: 75.0%)
📊 CPU: 55.7% | Memory: 46.1% | Thresholds (CPU: 80.0%, Mem: 75.0%)
```

### Log Analyzer (Terminal Output)

Running the `log_analyzer.py` utility on the `sample.log` file produces a clean summary of log levels and top errors.

**Input:**

```sh
python log_analyzer.py sample.log
```

**Output:**

```
--- Log Level Counts ---
INFO: 10
WARN: 4
ERROR: 6

--- Top 5 Most Frequent Errors ---
1. [Count: 5] Failed to connect to database
2. [Count: 2] Timeout while fetching user profile
3. [Count: 1] Authentication token expired
```

## 📋 API Endpoints Reference

Here are explicit examples of how to interact with the various APIs using `curl`.

### Main Dashboard API (on `localhost:5003`)

  * **POST /api/thresholds**
      * Updates the alerting thresholds.
      * **Request:**
        ```sh
        curl -X POST http://localhost:5003/api/thresholds \
             -H "Content-Type: application/json" \
             -d '{"cpu_threshold": 85.0, "mem_threshold": 80.0}'
        ```
      * **Response:**
        ```json
        {
          "message": "Thresholds updated successfully!"
        }
        ```
  * **GET /api/alerts**
      * Fetches the most recent alerts.
      * **Request:** `curl http://localhost:5003/api/alerts`
      * **Response:**
        ```json
        [
          {
            "message": "⚠️ High CPU: 85.30% (Threshold 80.0%)",
            "metric_type": "CPU",
            "timestamp": "2025-10-25 18:01:30.123456"
          }
        ]
        ```

### Authentication API (on `localhost:5001`)

  * **POST /register**
      * Registers a new user.
      * **Request:**
        ```sh
        curl -X POST http://localhost:5001/register \
             -H "Content-Type: application/json" \
             -d '{"username": "alice", "password": "securepassword123"}'
        ```
      * **Response (Success):**
        ```json
        {
          "message": "User registered successfully."
        }
        ```
  * **POST /login**
      * Logs in a user and receives a session token.
      * **Request:**
        ```sh
        curl -X POST http://localhost:5001/login \
             -H "Content-Type: application/json" \
             -d '{"username": "alice", "password": "securepassword123"}'
        ```
      * **Response (Success):**
        ```json
        {
          "message": "Login successful.",
          "session_token": "a1b2c3d4-e5f6-7890-g1h2-i3j4k5l6m7n8"
        }
        ```

### Reporting API (on `localhost:5002`)

  * **GET /summary**
      * Returns an aggregated summary of the system.
      * **Request:**
        ```sh
        curl http://localhost:5002/summary \
             -H "Authorization: Bearer mysecuretoken123"
        ```
      * **Response:**
        ```json
        {
          "avg_metrics": {
            "avg_cpu": 35.45,
            "avg_mem": 45.98
          },
          "breakdown": {
            "CPU": 1
          },
          "last_alerts": [
            "2025-10-25 18:01:30.123456"
          ],
          "total_alerts": 1
        }
        ```