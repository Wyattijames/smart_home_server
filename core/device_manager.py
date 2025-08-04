import time
import random

class DeviceManager:
    def __init__(self):
        self.devices = {}

    def load_mock_devices(self):
        self.devices = {
            "light1": {"type": "light", "status": "off"},
            "motion_sensor1": {"type": "motion_sensor", "status": "idle"},
            "thermostat1": {"type": "thermostat", "temperature": 22}
        }

    def list_devices(self):
        return self.devices

    def control(self, device_id, command):
        if device_id not in self.devices:
            return {"error": "device not found"}

        device = self.devices[device_id]
        if device["type"] == "light":
            device["status"] = command
        elif device["type"] == "thermostat" and command.startswith("set:"):
            temp = int(command.split(":")[1])
            device["temperature"] = temp
        elif device["type"] == "motion_sensor":
            device["status"] = "motion_detected" if command == "trigger" else "idle"
        return {"status": "ok", "device": device}

device_manager = DeviceManager()