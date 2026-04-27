import random
import math
from datetime import datetime
from models import SensorData, MachineStatus, Alert

# Thresholds
THRESHOLDS = {
    "temperature": {"warning": 75.0, "critical": 90.0},
    "pressure":    {"warning": 8.5,  "critical": 10.0},
    "vibration":   {"warning": 4.5,  "critical": 6.0},
    "motor_speed": {"warning": 2800, "critical": 3000},
    "power_consumption": {"warning": 45.0, "critical": 55.0}
}

class MachineSimulator:
    def __init__(self):
        self.time_step = 0
        self.units_produced = 0
        self.start_time = datetime.now()
        self.alerts = []
        self.base_values = {
            "temperature": 65.0,
            "pressure": 7.0,
            "vibration": 2.5,
            "motor_speed": 2400,
            "power_consumption": 35.0
        }

    def _simulate_value(self, base, noise, drift_amplitude, drift_speed):
        """Simulate a realistic sensor value with noise and drift."""
        drift = drift_amplitude * math.sin(self.time_step * drift_speed)
        noise_val = random.uniform(-noise, noise)
        # Occasionally spike the value
        spike = random.uniform(5, 15) if random.random() < 0.03 else 0
        return round(base + drift + noise_val + spike, 2)

    def get_sensor_data(self) -> SensorData:
        """Generate simulated sensor readings."""
        self.time_step += 0.1

        temperature = self._simulate_value(
            self.base_values["temperature"], 2.0, 8.0, 0.05)
        pressure = self._simulate_value(
            self.base_values["pressure"], 0.3, 1.5, 0.03)
        vibration = self._simulate_value(
            self.base_values["vibration"], 0.5, 1.5, 0.08)
        motor_speed = self._simulate_value(
            self.base_values["motor_speed"], 50, 200, 0.02)
        power_consumption = self._simulate_value(
            self.base_values["power_consumption"], 2.0, 8.0, 0.04)

        # Increment units produced occasionally
        if random.random() < 0.1:
            self.units_produced += 1

        return SensorData(
            timestamp=datetime.now(),
            temperature=temperature,
            pressure=pressure,
            vibration=vibration,
            motor_speed=motor_speed,
            power_consumption=power_consumption
        )

    def get_machine_status(self, sensor_data: SensorData) -> MachineStatus:
        """Determine machine status based on sensor readings."""
        alerts = self.check_alerts(sensor_data)
        active_alerts = len(alerts)

        critical_alerts = [a for a in alerts if a.severity == "CRITICAL"]
        warning_alerts = [a for a in alerts if a.severity == "WARNING"]

        if critical_alerts:
            status = "CRITICAL"
        elif warning_alerts:
            status = "WARNING"
        elif random.random() < 0.05:
            status = "IDLE"
        else:
            status = "RUNNING"

        # Calculate uptime and efficiency
        uptime = round(random.uniform(94.0, 99.5), 1)
        efficiency = round(random.uniform(85.0, 97.0), 1)

        return MachineStatus(
            status=status,
            uptime_percent=uptime,
            units_produced=self.units_produced,
            efficiency=efficiency,
            active_alerts=active_alerts
        )

    def check_alerts(self, sensor_data: SensorData) -> list:
        """Check sensor readings against thresholds and generate alerts."""
        alerts = []
        readings = {
            "temperature": sensor_data.temperature,
            "pressure": sensor_data.pressure,
            "vibration": sensor_data.vibration,
            "motor_speed": sensor_data.motor_speed,
            "power_consumption": sensor_data.power_consumption
        }

        for sensor, value in readings.items():
            critical = THRESHOLDS[sensor]["critical"]
            warning = THRESHOLDS[sensor]["warning"]

            if value >= critical:
                alerts.append(Alert(
                    timestamp=datetime.now(),
                    sensor=sensor.replace("_", " ").title(),
                    value=value,
                    threshold=critical,
                    severity="CRITICAL",
                    message=f"{sensor.replace('_', ' ').title()} critically high: {value}"
                ))
            elif value >= warning:
                alerts.append(Alert(
                    timestamp=datetime.now(),
                    sensor=sensor.replace("_", " ").title(),
                    value=value,
                    threshold=warning,
                    severity="WARNING",
                    message=f"{sensor.replace('_', ' ').title()} above warning threshold: {value}"
                ))

        return alerts