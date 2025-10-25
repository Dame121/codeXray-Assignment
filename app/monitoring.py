import psutil
import time
import storage

# --- Configuration ---
# Thresholds are now loaded from DB.
CHECK_INTERVAL = 5  # seconds

def collect_metrics():
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    return {"cpu": cpu, "memory": memory}

def check_for_alerts(metrics):
    # Fetch the LATEST thresholds from the database
    thresholds = storage.get_thresholds()
    cpu_threshold = thresholds['cpu_threshold']
    mem_threshold = thresholds['mem_threshold']
    
    cpu, mem = metrics['cpu'], metrics['memory']
    
    if cpu > cpu_threshold:
        msg = f"⚠️ High CPU: {cpu:.2f}% (Threshold {cpu_threshold}%)"
        print(msg)
        storage.store_alert("CPU", cpu, cpu_threshold, msg)
        
    if mem > mem_threshold:
        msg = f"⚠️ High Memory: {mem:.2f}% (Threshold {mem_threshold}%)"
        print(msg)
        storage.store_alert("Memory", mem, mem_threshold, msg)

def start_monitoring():
    print("Initializing database...")
    storage.init_db() # This will now create all tables, including 'thresholds'
    print("Monitoring started...")
    
    while True:
        metrics = collect_metrics()
        storage.store_metrics(metrics['cpu'], metrics['memory'])
        check_for_alerts(metrics) # This now uses the dynamic thresholds
        print(f"📊 CPU: {metrics['cpu']}% | Memory: {metrics['memory']}% | Thresholds (CPU: {storage.get_thresholds()['cpu_threshold']}%, Mem: {storage.get_thresholds()['mem_threshold']}%)")
        time.sleep(CHECK_INTERVAL)

if __name__ == "__main__":
    start_monitoring()