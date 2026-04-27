from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class SensorData(BaseModel):
    """Real-time sensor readings from the machine."""
    timestamp: datetime
    temperature: float      # °C
    pressure: float         # bar
    vibration: float        # mm/s
    motor_speed: float      # RPM
    power_consumption: float # kW

class MachineStatus(BaseModel):
    """Overall machine status and production metrics."""
    status: str             # RUNNING, IDLE, WARNING, CRITICAL
    uptime_percent: float
    units_produced: int
    efficiency: float
    active_alerts: int

class Alert(BaseModel):
    """Machine alert when threshold exceeded."""
    timestamp: datetime
    sensor: str
    value: float
    threshold: float
    severity: str           # WARNING, CRITICAL
    message: str

class DashboardData(BaseModel):
    """Combined data package sent to dashboard."""
    sensor_data: SensorData
    machine_status: MachineStatus
    alerts: list