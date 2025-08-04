# Smart Home Server

An extensible Python-based smart home automation server with a REST API, device simulation, event-based triggers, rule engine, and plugin support. Built for IoT tinkering, home automation, and educational use.

## Features

- REST API to control lights, sensors, climate, etc.
- Event-driven rule engine with custom conditions
- Device simulation for testing (e.g., temperature, motion)
- Extensible plugin architecture
- SQLite-based device and event storage
- Dashboard-ready JSON endpoints

## Installation

```bash
pip install -r requirements.txt
python main.py
```

## REST API Examples

- `GET /devices` - List all devices
- `POST /devices/light1/on` - Turn light1 on
- `POST /rules` - Add new rule

## Rule Example

```json
{
  "trigger": {
    "device": "motion_sensor1",
    "event": "motion_detected"
  },
  "action": {
    "device": "light1",
    "command": "on"
  }
}
```