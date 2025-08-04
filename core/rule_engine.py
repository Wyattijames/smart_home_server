from core.device_manager import device_manager

class RuleEngine:
    def __init__(self):
        self.rules = []

    def add_rule(self, rule):
        self.rules.append(rule)

    def evaluate_all(self):
        for rule in self.rules:
            trigger = rule["trigger"]
            action = rule["action"]
            trigger_device = device_manager.devices.get(trigger["device"])
            if trigger_device and trigger_device.get("status") == trigger["event"]:
                device_manager.control(action["device"], action["command"])

rule_engine = RuleEngine()