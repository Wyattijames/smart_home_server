from flask import Flask, request, jsonify
from core.device_manager import device_manager
from core.rule_engine import rule_engine

app = Flask(__name__)

@app.route("/devices", methods=["GET"])
def get_devices():
    return jsonify(device_manager.list_devices())

@app.route("/devices/<device_id>/<command>", methods=["POST"])
def control_device(device_id, command):
    result = device_manager.control(device_id, command)
    rule_engine.evaluate_all()
    return jsonify(result)

@app.route("/rules", methods=["GET", "POST"])
def handle_rules():
    if request.method == "POST":
        rule = request.json
        rule_engine.add_rule(rule)
        return jsonify({"status": "added"}), 201
    return jsonify(rule_engine.rules)

if __name__ == "__main__":
    device_manager.load_mock_devices()
    app.run(port=8000)