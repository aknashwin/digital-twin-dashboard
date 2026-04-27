import asyncio
import json
from datetime import datetime
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from simulator import MachineSimulator
from models import DashboardData

app = FastAPI(title="Digital Twin Dashboard")

# Serve static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Single simulator instance
simulator = MachineSimulator()

# Connected WebSocket clients
connected_clients = []

@app.get("/")
async def root():
    """Serve the dashboard."""
    with open("static/index.html", "r", encoding="utf-8") as f:
        return HTMLResponse(content=f.read())

@app.get("/api/status")
async def get_status():
    """REST endpoint for current machine status."""
    sensor_data = simulator.get_sensor_data()
    machine_status = simulator.get_machine_status(sensor_data)
    alerts = simulator.check_alerts(sensor_data)
    return {
        "sensor_data": sensor_data.dict(),
        "machine_status": machine_status.dict(),
        "alerts": [a.dict() for a in alerts]
    }

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    """WebSocket endpoint for real-time data streaming."""
    await websocket.accept()
    connected_clients.append(websocket)
    print(f"Client connected. Total clients: {len(connected_clients)}")

    try:
        while True:
            # Generate new data
            sensor_data = simulator.get_sensor_data()
            machine_status = simulator.get_machine_status(sensor_data)
            alerts = simulator.check_alerts(sensor_data)

            # Package and send
            payload = {
                "sensor_data": {
                    "timestamp": sensor_data.timestamp.isoformat(),
                    "temperature": sensor_data.temperature,
                    "pressure": sensor_data.pressure,
                    "vibration": sensor_data.vibration,
                    "motor_speed": sensor_data.motor_speed,
                    "power_consumption": sensor_data.power_consumption
                },
                "machine_status": machine_status.dict(),
                "alerts": [
                    {
                        "timestamp": a.timestamp.isoformat(),
                        "sensor": a.sensor,
                        "value": a.value,
                        "threshold": a.threshold,
                        "severity": a.severity,
                        "message": a.message
                    }
                    for a in alerts
                ]
            }

            await websocket.send_text(json.dumps(payload))
            await asyncio.sleep(1)  # Update every second

    except WebSocketDisconnect:
        connected_clients.remove(websocket)
        print(f"Client disconnected. Total clients: {len(connected_clients)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)