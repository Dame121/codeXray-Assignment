from flask import Flask, jsonify, request, send_from_directory
import storage 
import os

app = Flask(__name__, static_folder='static')

# -------------------- API ROUTES --------------------

@app.route("/api/metrics")
def api_metrics():
    try:
        return jsonify(storage.get_metrics())
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/alerts")
def api_alerts():
    try:
        return jsonify(storage.get_alerts())
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/thresholds", methods=["GET", "POST"])
def api_thresholds():
    try:
        if request.method == "POST":
            data = request.get_json()
            if not data:
                return jsonify({"error": "No data provided"}), 400
            
            cpu = float(data.get("cpu_threshold", 80))
            mem = float(data.get("mem_threshold", 75))
            
            # Validate thresholds
            if not (0 <= cpu <= 100) or not (0 <= mem <= 100):
                return jsonify({"error": "Thresholds must be between 0 and 100"}), 400
            
            storage.update_thresholds(cpu, mem)
            return jsonify({"message": "Thresholds updated successfully!"})
        
        # GET request
        return jsonify(storage.get_thresholds())
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# -------------------- SERVE STATIC FILES --------------------

@app.route("/")
def index():
    return send_from_directory('static', 'index.html')

@app.route("/<path:path>")
def static_files(path):
    return send_from_directory('static', path)

# -------------------- RUN SERVER --------------------

if __name__ == "__main__":
    # Check if static folder exists
    if not os.path.exists("static"):
        print("Creating 'static' folder...")
        os.makedirs("static")
        print("Please add index.html, style.css, and script.js to the 'static' folder")
    
    # Check if database exists, if not initialize it
    if not os.path.exists("observability.db"):
        print("Database not found. Initializing...")
        storage.init_db()
    else:
        print("Database found. Ready to start.")
    
    print("Starting System Monitoring Dashboard on http://localhost:5003")
    print("Make sure monitoring.py is running to collect metrics!")
    app.run(debug=True, port=5003, host='0.0.0.0')