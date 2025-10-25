# CodeXray Observability & Security Microservice

A comprehensive system observability platform demonstrating metrics collection, alerting, secure authentication, and real-time visualization capabilities.

## 📋 Project Overview

This project implements a complete observability and security microservice system as part of the CodeXray Intern Evaluation Project. It showcases proficiency in data structures, algorithms, secure coding practices, and modern web development principles.

### Core Features

- **Real-time System Monitoring**: Continuous CPU and Memory usage tracking
- **Dynamic Alert System**: Configurable thresholds with instant notifications
- **Secure Authentication**: Bcrypt-based password hashing and session management
- **Interactive Dashboard**: Live metrics visualization with Chart.js
- **REST APIs**: Token-secured endpoints for data access
- **Log Analysis Utility**: Efficient log parsing and error tracking
- **Persistent Storage**: SQLite database for historical data

## 🏗️ Architecture

The project follows a microservices architecture with distinct components:

```
┌─────────────────┐     ┌──────────────────┐     ┌─────────────────┐
│   monitoring.py │────▶│   storage.py     │◀────│ dashboard_app.py│
│   (Collector)   │     │  (Data Layer)    │     │   (Dashboard)   │
└─────────────────┘     └──────────────────┘     └─────────────────┘
                               ▲                          ▲
                               │                          │
                        ┌──────┴──────┐          ┌───────┴────────┐
                        │             │          │                │
                   ┌────┴────┐   ┌────┴────┐   Users Browser
                   │ api.py  │   │report_  │   (Port 5003)
                   │ (Auth)  │   │api.py   │
                   │Port 5001│   │Port 5002│
                   └─────────┘   └─────────┘
```

### Component Breakdown

1. **monitoring.py** - Core metrics collector
   - Collects CPU/Memory metrics every 5 seconds using `psutil`
   - Fetches dynamic thresholds from database
   - Generates and stores alerts when thresholds breached
   
2. **storage.py** - Database abstraction layer
   - SQLite operations for metrics, alerts, and thresholds
   - CRUD operations for all data entities
   - Database initialization and schema management

3. **dashboard_app.py** - Main web dashboard (Port 5003)
   - Serves interactive HTML/CSS/JS frontend
   - REST APIs for metrics, alerts, and threshold configuration
   - Real-time data visualization

4. **api.py** - Authentication service (Port 5001)
   - User registration and login endpoints
   - Session token generation and validation
   - Integrates with `security.py` module

5. **report_api.py** - Reporting service (Port 5002)
   - Token-secured `/summary` endpoint
   - Aggregated statistics and analytics
   - Dashboard view for quick insights

6. **log_analyzer.py** - Log processing utility
   - Parses log files using efficient data structures
   - Counts log levels (INFO, WARN, ERROR)
   - Identifies top 5 most frequent errors

## 🚀 Installation & Setup

### Prerequisites

- Python 3.7+
- pip package manager

### Quick Start

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd app
   ```

2. **Install dependencies**
   ```bash
   pip install Flask psutil bcrypt
   ```

3. **Initialize database** (optional - auto-created on first run)
   ```bash
   python -c "import storage; storage.init_db()"
   ```

### Running the System

The system requires multiple terminal windows running simultaneously:

#### Terminal 1: Start Metrics Collector
```bash
python monitoring.py
```
Expected output:
```
Initializing database...
Database initialized.
Monitoring started...
📊 CPU: 12.5% | Memory: 45.2% | Thresholds (CPU: 80.0%, Mem: 75.0%)
```

#### Terminal 2: Start Main Dashboard
```bash
python dashboard_app.py
```
Access at: **http://localhost:5003**

#### Terminal 3: Start Authentication API (Optional)
```bash
python api.py
```
Access at: **http://localhost:5001**

#### Terminal 4: Start Reporting API (Optional)
```bash
python report_api.py
```
Access at: **http://localhost:5002**

## 📊 API Documentation

### Dashboard API (Port 5003)

#### Get Recent Metrics
```bash
GET /api/metrics
```
Returns last 20 metric readings for chart visualization.

**Response:**
```json
[
  {
    "timestamp": "2025-10-25 18:30:45.123456",
    "cpu_usage": 45.2,
    "memory_usage": 62.8
  }
]
```

#### Get Recent Alerts
```bash
GET /api/alerts
```
Returns last 10 alerts.

**Response:**
```json
[
  {
    "timestamp": "2025-10-25 18:01:30.123456",
    "metric_type": "CPU",
    "message": "⚠️ High CPU: 85.30% (Threshold 80.0%)"
  }
]
```

#### Get Current Thresholds
```bash
GET /api/thresholds
```

**Response:**
```json
{
  "cpu_threshold": 80.0,
  "mem_threshold": 75.0
}
```

#### Update Thresholds
```bash
POST /api/thresholds
Content-Type: application/json

{
  "cpu_threshold": 85.0,
  "mem_threshold": 80.0
}
```

**Response:**
```json
{
  "message": "Thresholds updated successfully!"
}
```

### Authentication API (Port 5001)

#### Register User
```bash
POST /register
Content-Type: application/json

{
  "username": "alice",
  "password": "securepass123"
}
```

**Response (Success):**
```json
{
  "message": "User registered successfully."
}
```

#### Login
```bash
POST /login
Content-Type: application/json

{
  "username": "alice",
  "password": "securepass123"
}
```

**Response:**
```json
{
  "message": "Login successful.",
  "session_token": "a1b2c3d4-e5f6-7890-g1h2-i3j4k5l6m7n8"
}
```

#### Validate Session
```bash
POST /validate-session
Content-Type: application/json

{
  "session_token": "a1b2c3d4-e5f6-7890-g1h2-i3j4k5l6m7n8"
}
```

**Response:**
```json
{
  "message": "Session is valid."
}
```

### Reporting API (Port 5002)

#### Get Summary Report (Token Required)
```bash
GET /summary?n=5
Authorization: Bearer mysecuretoken123
```

**Response:**
```json
{
  "total_alerts": 15,
  "breakdown": {
    "CPU": 8,
    "Memory": 7
  },
  "last_alerts": [
    "2025-10-25 18:01:30.123456",
    "2025-10-25 17:55:22.789012"
  ],
  "avg_metrics": {
    "avg_cpu": 35.45,
    "avg_mem": 45.98
  }
}
```

## 🔍 Log Analyzer Usage

The log analyzer utility demonstrates efficient use of data structures for log processing.

### Running the Analyzer

```bash
python log_analyzer.py sample.log
```

### Sample Output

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

### Implementation Highlights

- **Hash Maps**: Uses `collections.defaultdict` for O(1) counting
- **Sorting**: Efficiently sorts errors by frequency
- **Parsing**: Robust string parsing with error handling

## 🗄️ Database Schema

### metrics table
| Column | Type | Description |
|--------|------|-------------|
| id | INTEGER | Primary key |
| timestamp | DATETIME | When metric was recorded |
| cpu_usage | REAL | CPU percentage |
| memory_usage | REAL | Memory percentage |

### alerts table
| Column | Type | Description |
|--------|------|-------------|
| id | INTEGER | Primary key |
| timestamp | DATETIME | When alert was generated |
| metric_type | TEXT | CPU or Memory |
| metric_value | REAL | Value that triggered alert |
| threshold | REAL | Threshold that was breached |
| message | TEXT | Alert message |

### thresholds table
| Column | Type | Description |
|--------|------|-------------|
| id | INTEGER | Primary key (always 1) |
| cpu_threshold | REAL | CPU alert threshold (default 80.0) |
| mem_threshold | REAL | Memory alert threshold (default 75.0) |

## 🔒 Security Features

### Password Security
- **Bcrypt hashing**: Industry-standard password hashing with salt
- **No plaintext storage**: Passwords never stored in plain text
- **Strong validation**: Password verification using secure comparison

### Session Management
- **UUID tokens**: Cryptographically secure session identifiers
- **In-memory storage**: Fast session validation
- **Token-based auth**: Bearer token support for API endpoints

### API Security
- **Token validation**: All sensitive endpoints require authentication
- **Input validation**: Parameter checking and sanitization
- **Error handling**: Graceful error responses without info leakage

## 📈 Performance & Efficiency

### Data Structures Used
- **Hash Maps**: O(1) lookups for log level counting and error tracking
- **Sorted Lists**: Efficient top-K error identification
- **SQLite Indexes**: Fast query performance on timestamps
- **In-memory sessions**: Quick session validation

### Optimization Techniques
- **Batch operations**: Database commits optimized
- **Connection pooling**: Efficient DB connection management
- **Limit queries**: Only fetch necessary data (last N records)
- **Chart data throttling**: Refresh intervals prevent overload

## 🎨 Frontend Features

### Dashboard Components
- **Live Charts**: Real-time CPU/Memory visualization using Chart.js
- **Alert Table**: Recent alerts with color-coded severity
- **Threshold Configuration**: Dynamic threshold updates
- **Responsive Design**: Mobile-friendly Bootstrap layout
- **Auto-refresh**: Updates every 10 seconds
- **Error Handling**: User-friendly error messages

### Technologies Used
- HTML5, CSS3, JavaScript (ES6+)
- Bootstrap 5.3.2 for styling
- Chart.js for data visualization
- Fetch API for REST communication

## 📁 Project Structure

```
app/
├── monitoring.py           # Metrics collection service
├── storage.py             # Database abstraction layer
├── dashboard_app.py       # Main dashboard server
├── api.py                 # Authentication API
├── report_api.py          # Reporting API
├── security.py            # Security module (bcrypt, sessions)
├── log_analyzer.py        # Log parsing utility
├── sample.log             # Sample log file for testing
├── observability.db       # SQLite database (auto-generated)
└── static/
    ├── index.html         # Dashboard frontend
    ├── style.css          # Custom styles
    └── script.js          # Dashboard logic
```

## 🧪 Testing

### Manual Testing Checklist

- [ ] Metrics collection running continuously
- [ ] Dashboard displays live data
- [ ] Alerts trigger when thresholds breached
- [ ] Threshold updates reflect in monitoring
- [ ] User registration successful
- [ ] Login returns valid session token
- [ ] Session validation works correctly
- [ ] Summary API requires token
- [ ] Log analyzer produces correct output

### Sample Test Commands

```bash
# Test registration
curl -X POST http://localhost:5001/register \
  -H "Content-Type: application/json" \
  -d '{"username":"testuser","password":"test123"}'

# Test login
curl -X POST http://localhost:5001/login \
  -H "Content-Type: application/json" \
  -d '{"username":"testuser","password":"test123"}'

# Test summary endpoint
curl http://localhost:5002/summary \
  -H "Authorization: Bearer mysecuretoken123"

# Test threshold update
curl -X POST http://localhost:5003/api/thresholds \
  -H "Content-Type: application/json" \
  -d '{"cpu_threshold":90,"mem_threshold":85}'
```

## 🎯 Project Evaluation Coverage

### Phase 1: Fundamentals & Data Structures ✅
- ✅ Efficient log parsing with hash maps
- ✅ Top-5 error identification with sorting
- ✅ Clean, modular code with comments
- ✅ Testable utility functions

### Phase 2: Secure Coding & Encoding ✅
- ✅ Bcrypt password hashing (no plaintext)
- ✅ Session storage and validation
- ✅ Complete API endpoints (/register, /login, /validate-session)
- ✅ Well-documented security module

### Phase 3: Observability Core ✅
- ✅ Real-time CPU and Memory collection
- ✅ Configurable threshold system
- ✅ Alert generation with timestamps
- ✅ SQLite persistent storage
- ✅ Efficient data handling

### Phase 4: Reporting API ✅
- ✅ /summary endpoint with aggregations
- ✅ Token-based authentication
- ✅ Breakdown by metric type
- ✅ Average calculations
- ✅ Historical alert timestamps

### Bonus: Web Dashboard ✅
- ✅ Chart.js visualization
- ✅ Active and historical alerts display
- ✅ Dynamic threshold configuration
- ✅ Polished, responsive UI
- ✅ Real-time updates

## 🤝 Contributing

This project was developed as part of an internship evaluation. For improvements or suggestions:

1. Fork the repository
2. Create a feature branch
3. Commit with meaningful messages
4. Submit a pull request

## 📝 License

This project is developed for educational purposes as part of the CodeXray Intern Evaluation Program.

## 👨‍💻 Author

Developed as part of CodeXray SDE Intern Assignment demonstrating:
- Data structures & algorithms proficiency
- Secure coding practices
- System design capabilities
- Full-stack development skills
- Real-world problem-solving

---

**Note**: This project demonstrates a production-ready observability platform with emphasis on security, efficiency, and user experience. All components are designed to be modular, maintainable, and scalable.