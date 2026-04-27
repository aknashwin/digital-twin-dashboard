# Digital Twin Dashboard

A real-time industrial manufacturing cell monitoring dashboard built with FastAPI and WebSockets. Streams live sensor telemetry to a browser-based UI with dynamic charts, KPI tiles, and a threshold-triggered alert log.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat&logo=fastapi&logoColor=white)
![WebSockets](https://img.shields.io/badge/WebSockets-Live-brightgreen?style=flat)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat&logo=javascript&logoColor=black)

## 📋 Overview

This project demonstrates an end-to-end digital twin monitoring system capable of:
- Streaming live sensor data (temperature, pressure, vibration, motor speed, power consumption) via WebSockets
- Rendering real-time sparkline charts per sensor with scrolling history
- Displaying machine status, uptime, efficiency, and units produced as live KPI tiles
- Detecting threshold breaches and logging timestamped warning and critical alerts
- Simulating realistic industrial telemetry with noise and anomaly spikes

Designed to simulate the kind of monitoring dashboards used in Industry 4.0 manufacturing environments — relevant to platforms like Beckhoff TwinCAT, Siemens MindSphere, and KUKA.Connect.

## 🖥️ Dashboard Preview

![Digital Twin Dashboard](screenshot.png)

## 📡 Sensor Monitoring

| Sensor | Unit | Warning Threshold | Critical Threshold |
|---|---|---|---|
| Temperature | °C | > 78 | > 85 |
| Pressure | bar | > 10 | > 12 |
| Vibration | mm/s | > 8 | > 15 |
| Motor Speed | RPM | > 2800 | > 3200 |
| Power Consumption | kW | > 45 | > 55 |

## 🛠️ Tech Stack

- **Python** — Core language
- **FastAPI** — Backend API and WebSocket server
- **Uvicorn** — ASGI server
- **HTML5 / CSS3 / JavaScript** — Frontend dashboard UI
- **WebSockets** — Real-time bidirectional data streaming

## 📁 Project Structure

```
digital-twin-dashboard/
│
├── main.py               # FastAPI app + WebSocket endpoint
├── simulator.py          # Sensor data simulation engine
├── static/
│   ├── index.html        # Dashboard UI layout
│   ├── style.css         # Dark industrial theme
│   └── app.js            # WebSocket client + real-time chart rendering
├── requirements.txt      # Project dependencies
└── screenshot.png        # Dashboard preview
```

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/aknashwin/digital-twin-dashboard.git
cd digital-twin-dashboard
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Start the server
```bash
uvicorn main:app --reload
```

### 4. Open the dashboard
Navigate to [http://127.0.0.1:8000](http://127.0.0.1:8000) in your browser.

## ⚙️ How It Works

```
Browser (JS Client)  →  WebSocket (/ws)  →  FastAPI Server  →  Sensor Simulator
```

1. FastAPI serves the static frontend and exposes a `/ws` WebSocket endpoint
2. On connection, the simulator streams randomised-but-realistic sensor readings every ~500ms
3. The JavaScript client updates sensor tiles, sparkline charts, and KPI counters in real time
4. Threshold logic detects breaches and appends colour-coded entries to the alert log

## 📊 Example WebSocket Payload

```json
{
  "temperature": 72.4,
  "pressure": 8.4,
  "vibration": 3.9,
  "motor_speed": 2549.5,
  "power_consumption": 41.3,
  "status": "RUNNING",
  "uptime": 94.3,
  "units_produced": 37,
  "efficiency": 96.0,
  "alerts": []
}
```

## 🔮 Future Improvements

- Connect to real PLC / OPC-UA data sources (e.g. Beckhoff TwinCAT, Siemens S7)
- Add multi-cell support — Cell B, Cell C, selectable from the dashboard
- Persist alert history and telemetry to a time-series database (InfluxDB / PostgreSQL)
- Integrate ML anomaly detection for predictive maintenance alerts
- Export telemetry logs to CSV / PDF reports
