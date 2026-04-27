// WebSocket connection
let ws = null;
let charts = {};
let alertHistory = [];
const MAX_DATA_POINTS = 30;

// Data history for charts
const dataHistory = {
    temperature: [],
    pressure: [],
    vibration: [],
    motor_speed: [],
    power_consumption: []
};

// Sensor configuration
const sensorConfig = {
    temperature:       { label: "Temperature",       unit: "°C",  warning: 75,   critical: 90,   color: "#ff6b6b" },
    pressure:          { label: "Pressure",           unit: "bar", warning: 8.5,  critical: 10,   color: "#4da6ff" },
    vibration:         { label: "Vibration",          unit: "mm/s",warning: 4.5,  critical: 6.0,  color: "#ffd93d" },
    motor_speed:       { label: "Motor Speed",        unit: "RPM", warning: 2800, critical: 3000, color: "#6bcb77" },
    power_consumption: { label: "Power Consumption",  unit: "kW",  warning: 45,   critical: 55,   color: "#c77dff" }
};

function connectWebSocket() {
    ws = new WebSocket(`ws://${window.location.host}/ws`);

    ws.onopen = () => {
        console.log("Connected to Digital Twin");
        document.getElementById("status-dot").classList.add("connected");
        document.getElementById("connection-text").textContent = "LIVE";
    };

    ws.onmessage = (event) => {
        const data = JSON.parse(event.data);
        updateDashboard(data);
    };

    ws.onclose = () => {
        document.getElementById("status-dot").classList.remove("connected");
        document.getElementById("connection-text").textContent = "RECONNECTING...";
        setTimeout(connectWebSocket, 2000);
    };

    ws.onerror = (error) => {
        console.error("WebSocket error:", error);
    };
}

function getSeverity(value, warning, critical) {
    if (value >= critical) return "CRITICAL";
    if (value >= warning) return "WARNING";
    return "NORMAL";
}

function updateSensorCard(sensorKey, value) {
    const config = sensorConfig[sensorKey];
    const severity = getSeverity(value, config.warning, config.critical);

    // Update value display
    const valueEl = document.getElementById(`${sensorKey}-value`);
    if (valueEl) valueEl.textContent = value.toFixed(1);

    // Update severity badge
    const badgeEl = document.getElementById(`${sensorKey}-severity`);
    if (badgeEl) {
        badgeEl.textContent = severity;
        badgeEl.className = `sensor-severity ${severity}`;
    }

    // Update card border colour
    const cardEl = document.getElementById(`${sensorKey}-card`);
    if (cardEl) {
        cardEl.className = `sensor-card ${severity.toLowerCase()}`;
    }

    // Update chart
    const history = dataHistory[sensorKey];
    history.push(value);
    if (history.length > MAX_DATA_POINTS) history.shift();

    if (charts[sensorKey]) {
        charts[sensorKey].data.labels = history.map((_, i) => i);
        charts[sensorKey].data.datasets[0].data = history;
        charts[sensorKey].update("none");
    }
}

function updateMachineStatus(status) {
    const badge = document.getElementById("machine-status-badge");
    if (badge) {
        badge.textContent = status.status;
        badge.className = `status-badge ${status.status}`;
    }

    const uptime = document.getElementById("uptime-value");
    if (uptime) uptime.textContent = `${status.uptime_percent}%`;

    const units = document.getElementById("units-value");
    if (units) units.textContent = status.units_produced;

    const efficiency = document.getElementById("efficiency-value");
    if (efficiency) efficiency.textContent = `${status.efficiency}%`;

    const alertCount = document.getElementById("alerts-value");
    if (alertCount) alertCount.textContent = status.active_alerts;
}

function updateAlerts(alerts) {
    const alertList = document.getElementById("alert-list");
    if (!alertList) return;

    if (alerts.length === 0 && alertHistory.length === 0) {
        alertList.innerHTML = '<div class="no-alerts">✅ All systems operating normally</div>';
        return;
    }

    // Add new alerts to history
    alerts.forEach(alert => {
        alertHistory.unshift(alert);
    });

    // Keep last 10 alerts
    alertHistory = alertHistory.slice(0, 10);

    alertList.innerHTML = alertHistory.map(alert => `
        <div class="alert-item ${alert.severity}">
            <span class="alert-time">${new Date(alert.timestamp).toLocaleTimeString()}</span>
            <span>${alert.message}</span>
        </div>
    `).join("");
}

function updateDashboard(data) {
    const { sensor_data, machine_status, alerts } = data;

    // Update each sensor
    Object.keys(sensorConfig).forEach(key => {
        updateSensorCard(key, sensor_data[key]);
    });

    // Update machine status
    updateMachineStatus(machine_status);

    // Update alerts
    updateAlerts(alerts);
}

function initCharts() {
    Object.keys(sensorConfig).forEach(key => {
        const config = sensorConfig[key];
        const canvas = document.getElementById(`${key}-chart`);
        if (!canvas) return;

        charts[key] = new Chart(canvas, {
            type: "line",
            data: {
                labels: [],
                datasets: [{
                    data: [],
                    borderColor: config.color,
                    borderWidth: 1.5,
                    fill: true,
                    backgroundColor: `${config.color}22`,
                    tension: 0.4,
                    pointRadius: 0
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: { legend: { display: false } },
                scales: {
                    x: { display: false },
                    y: { display: false }
                },
                animation: false
            }
        });
    });
}

// Initialise on page load
window.onload = () => {
    initCharts();
    connectWebSocket();
};