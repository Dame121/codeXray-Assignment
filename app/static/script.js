// ================== ERROR HANDLING ==================
function showError(message) {
    const errorBox = document.getElementById("errorBox");
    errorBox.textContent = message;
    errorBox.style.display = "block";
    setTimeout(() => errorBox.style.display = "none", 5000);
}

// ================== LOAD METRICS ==================
async function loadMetrics() {
    try {
        const res = await fetch("/api/metrics");
        if (!res.ok) throw new Error(`HTTP error! status: ${res.status}`);
        
        const data = await res.json();
        
        if (!data || data.length === 0) {
            console.log("No metrics data available yet");
            return;
        }
        
        const labels = data.map(d => new Date(d.timestamp).toLocaleTimeString());
        const cpu = data.map(d => d.cpu_usage);
        const mem = data.map(d => d.memory_usage);

        const ctx = document.getElementById("metricsChart").getContext("2d");
        
        // Only destroy if chart exists and has a destroy method
        if (window.metricsChart && typeof window.metricsChart.destroy === 'function') {
            window.metricsChart.destroy();
        }
        
        window.metricsChart = new Chart(ctx, {
            type: "line",
            data: {
                labels: labels,
                datasets: [
                    { 
                        label: "CPU (%)", 
                        data: cpu, 
                        borderColor: "#dc3545", 
                        backgroundColor: "rgba(220, 53, 69, 0.1)",
                        fill: false, 
                        tension: 0.2,
                        borderWidth: 2,
                        pointRadius: 3,
                        pointHoverRadius: 5
                    },
                    { 
                        label: "Memory (%)", 
                        data: mem, 
                        borderColor: "#0d6efd", 
                        backgroundColor: "rgba(13, 110, 253, 0.1)",
                        fill: false, 
                        tension: 0.2,
                        borderWidth: 2,
                        pointRadius: 3,
                        pointHoverRadius: 5
                    }
                ]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                scales: { 
                    y: { 
                        beginAtZero: true, 
                        max: 100,
                        ticks: {
                            callback: function(value) {
                                return value + '%';
                            }
                        },
                        grid: {
                            color: 'rgba(0, 0, 0, 0.05)'
                        }
                    },
                    x: {
                        grid: {
                            color: 'rgba(0, 0, 0, 0.05)'
                        }
                    }
                },
                plugins: { 
                    legend: { 
                        position: "bottom",
                        labels: {
                            padding: 15,
                            font: {
                                size: 12
                            }
                        }
                    },
                    tooltip: {
                        callbacks: {
                            label: function(context) {
                                return context.dataset.label + ': ' + context.parsed.y.toFixed(2) + '%';
                            }
                        },
                        backgroundColor: 'rgba(0, 0, 0, 0.8)',
                        padding: 12,
                        cornerRadius: 8
                    }
                },
                animation: {
                    duration: 750,
                    easing: 'easeInOutQuart'
                }
            }
        });
    } catch (error) {
        console.error("Error loading metrics:", error);
        showError("Failed to load metrics: " + error.message);
    }
}

// ================== LOAD ALERTS ==================
async function loadAlerts() {
    try {
        const res = await fetch("/api/alerts");
        if (!res.ok) throw new Error(`HTTP error! status: ${res.status}`);
        
        const data = await res.json();
        const tbody = document.getElementById("alertTableBody");
        tbody.innerHTML = "";
        
        if (data.length === 0) {
            tbody.innerHTML = "<tr><td colspan='3' class='text-center text-muted'>No alerts yet.</td></tr>";
            return;
        }
        
        data.forEach(alert => {
            const alertType = alert.metric_type === 'CPU' ? 'danger' : 'warning';
            const row = document.createElement('tr');
            row.innerHTML = `
                <td>${new Date(alert.timestamp).toLocaleString()}</td>
                <td><span class="badge bg-${alertType}">${alert.metric_type}</span></td>
                <td>${alert.message}</td>
            `;
            tbody.appendChild(row);
        });
    } catch (error) {
        console.error("Error loading alerts:", error);
        showError("Failed to load alerts: " + error.message);
    }
}

// ================== LOAD THRESHOLDS ==================
async function loadThresholds() {
    try {
        const res = await fetch("/api/thresholds");
        if (!res.ok) throw new Error(`HTTP error! status: ${res.status}`);
        
        const data = await res.json();
        document.getElementById("cpuThreshold").value = data.cpu_threshold;
        document.getElementById("memThreshold").value = data.mem_threshold;
    } catch (error) {
        console.error("Error loading thresholds:", error);
        showError("Failed to load thresholds: " + error.message);
    }
}

// ================== SAVE THRESHOLDS ==================
document.getElementById("thresholdForm").addEventListener("submit", async (e) => {
    e.preventDefault();
    try {
        const cpu = parseFloat(document.getElementById("cpuThreshold").value);
        const mem = parseFloat(document.getElementById("memThreshold").value);
        
        if (cpu < 0 || cpu > 100 || mem < 0 || mem > 100) {
            showError("Thresholds must be between 0 and 100");
            return;
        }
        
        const res = await fetch("/api/thresholds", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ cpu_threshold: cpu, mem_threshold: mem })
        });
        
        if (!res.ok) throw new Error(`HTTP error! status: ${res.status}`);
        
        const msg = document.getElementById("thresholdMsg");
        msg.style.display = "block";
        setTimeout(() => msg.style.display = "none", 1500);
    } catch (error) {
        console.error("Error saving thresholds:", error);
        showError("Failed to save thresholds: " + error.message);
    }
});

// ================== REFRESH ALL DATA ==================
async function refreshAll() {
    await loadMetrics();
    await loadAlerts();
}

// ================== INITIALIZATION ==================
async function initialize() {
    console.log("Initializing System Monitoring Dashboard...");
    await loadThresholds();
    await refreshAll();
    // Refresh every 10 seconds
    setInterval(refreshAll, 10000);
    console.log("Dashboard loaded successfully!");
}

// Start the dashboard when page loads
window.addEventListener('DOMContentLoaded', initialize);